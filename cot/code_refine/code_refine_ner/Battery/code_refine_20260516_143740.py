import numpy as np
import gurobipy as gp
from gurobipy import GRB


def solve_bess_bidding(boundary_conditions: dict) -> dict:
    """Refined BESS dual-market rolling-horizon bidding MILP.
    Includes rolling-horizon solve, first-interval safety margins,
    reliability-gated and bias-corrected spot revenue, risk-adjusted
    throughput penalty, and soft terminal SOC target.
    """
    bc        = boundary_conditions
    rho_hat   = bc["P_E_hat"]
    alpha_hat = bc["P_AS_hat"]
    P_d_max   = bc["P_d_max"]
    P_c_max   = bc["P_c_max"]
    E_max     = bc["E_max"]
    E_min     = bc["E_min"]
    eta_d     = bc["eta_d"]
    eta_c     = bc["eta_c"]
    E_0       = bc["E_0"]
    c_deg     = bc["c_deg"]
    LF        = bc["LF"]
    UEL       = bc["UEL"]
    LEL       = bc["LEL"]

    # [Change 1] Added refined-strategy parameters for rolling horizon,
    # robustness, terminal SOC anchoring, and first-interval safety margins.
    w_E       = bc["w_E"]
    b_rho     = bc["b_rho"]
    E_target  = bc["E_target"]
    kappa_T   = bc["kappa_T"]
    m_0_d     = bc["m_0_d"]
    m_0_c     = bc["m_0_c"]
    c_risk    = bc["c_risk"]
    H         = int(bc["H"])
    k         = int(bc.get("k", 0))
    E_init    = bc.get("E_init", E_0)

    T_full, F, dt = 48, 10, 0.5
    f_idx = range(F)

    # [Change 2] Replaced fixed full-day index set with rolling-horizon set H_k.
    horizon_end = min(k + H, T_full)
    t_idx = range(k, horizon_end)
    T_k = horizon_end - 1

    # FCAS response times tau_f [hours]
    TAU = {
        0: 1 / 3600, 1: 1 / 3600, 2: 6 / 3600, 3: 6 / 3600,
        4: 1 / 60,   5: 1 / 60,   6: 1 / 12,   7: 1 / 12,
        8: 1 / 12,   9: 1 / 12
    }
    F_RAISE = {0, 2, 4, 6, 8}
    F_LOWER = {1, 3, 5, 7, 9}

    # =========================================================================
    # Part 2 — Variables
    # =========================================================================
    m = gp.Model("BESS_Simplified")
    m.setParam("OutputFlag", 1)
    m.setParam("TimeLimit", 300)
    m.setParam("MIPGap", 0.0001)

    P_d = m.addVars(t_idx,    lb=0, ub=P_d_max, name="P_d")
    P_c = m.addVars(t_idx,    lb=0, ub=P_c_max, name="P_c")
    A   = m.addVars(t_idx, F, lb=0, name="A")
    u   = m.addVars(t_idx,    vtype=GRB.BINARY, name="u")
    E   = m.addVars(t_idx,    lb=E_min, ub=E_max, name="E")

    # [Change 3] Added positive/negative terminal SOC deviation slacks.
    s_T_pos = m.addVar(lb=0, name="s_T_pos")
    s_T_neg = m.addVar(lb=0, name="s_T_neg")

    # =========================================================================
    # Part 3 — Constraints
    # =========================================================================

    # C1: Charge/discharge mutual exclusivity
    for t in t_idx:
        m.addConstr(P_d[t] <= P_d_max * u[t])
        m.addConstr(P_c[t] <= P_c_max * (1 - u[t]))

    # C2: Power bounds (enforced via variable lb/ub)

    # C3: Joint energy-FCAS power capacity (Trapezoid model)
    for t in t_idx:
        # [Change 4] Applied opening-interval safety margins only at t = k.
        if t == k:
            m.addConstr(P_d[t] + gp.quicksum(A[t, f] for f in F_RAISE) <= P_d_max - m_0_d)
            m.addConstr(P_c[t] + gp.quicksum(A[t, f] for f in F_LOWER) <= P_c_max - m_0_c)
        else:
            m.addConstr(P_d[t] + gp.quicksum(A[t, f] for f in F_RAISE) <= P_d_max)
            m.addConstr(P_c[t] + gp.quicksum(A[t, f] for f in F_LOWER) <= P_c_max)

    # C4: FCAS enablement limits
    for t in t_idx:
        for f in F_RAISE:
            m.addConstr(A[t, f] <= UEL[f] - P_d[t])
        for f in F_LOWER:
            m.addConstr(A[t, f] <= P_c[t] - LEL[f])

    # C5: SOC dynamics
    for t in t_idx:
        # [Change 5] Re-anchored first interval to rolling initial SOC E_init.
        E_prev = E_init if t == k else E[t - 1]
        fcas_soc = gp.quicksum(A[t, f] * TAU[f] / eta_d for f in F_RAISE)
        m.addConstr(E[t] == E_prev + (eta_c * P_c[t] - P_d[t] / eta_d) * dt - fcas_soc)

    # C6: SOC bounds (enforced via variable lb/ub)

    # [Change 6] Added soft terminal SOC target deviation constraint.
    m.addConstr(E[T_k] - E_target == s_T_pos - s_T_neg)

    # =========================================================================
    # Part 4 — Objective
    # =========================================================================
    # [Change 7] Added reliability-gated, bias-corrected energy revenue.
    Pi_E = gp.quicksum(
        w_E * (P_d[t] - P_c[t]) * dt * LF * float(rho_hat[t] + b_rho)
        for t in t_idx
    )

    Pi_A = gp.quicksum(
        A[t, f] * float(alpha_hat[t, f]) * dt
        for t in t_idx for f in f_idx
    )

    # [Change 7] Replaced pure degradation penalty with effective degradation+risk penalty.
    c_deg_eff = c_deg + c_risk
    C_deg_exp = gp.quicksum(
        c_deg_eff * (P_d[t] + P_c[t]) * dt
        for t in t_idx
    )

    # [Change 7] Added terminal SOC deviation penalty.
    C_term = kappa_T * (s_T_pos + s_T_neg)

    m.setObjective(Pi_E + Pi_A - C_deg_exp - C_term, GRB.MAXIMIZE)

    # =========================================================================
    # Part 5 — Solve
    # =========================================================================
    m.optimize()

    if m.Status not in (GRB.OPTIMAL, GRB.SUBOPTIMAL):
        return {"status": m.Status, "objective": None}

    # =========================================================================
    # Part 6 — Extract Results
    # =========================================================================
    # [Change 8] Extract rolling-horizon results into full-length arrays for consistency.
    P_d_val = np.zeros(T_full)
    P_c_val = np.zeros(T_full)
    A_val   = np.zeros((T_full, F))
    E_val   = np.zeros(T_full)
    u_val   = np.zeros(T_full)

    for t in t_idx:
        P_d_val[t] = P_d[t].X
        P_c_val[t] = P_c[t].X
        E_val[t]   = E[t].X
        u_val[t]   = u[t].X
        for f in f_idx:
            A_val[t, f] = A[t, f].X

    s_T_pos_val = float(s_T_pos.X)
    s_T_neg_val = float(s_T_neg.X)

    Pi_E_val = float(sum(
        w_E * (P_d_val[t] - P_c_val[t]) * dt * LF * (rho_hat[t] + b_rho)
        for t in t_idx
    ))
    Pi_A_val = float(sum(
        A_val[t, f] * alpha_hat[t, f] * dt
        for t in t_idx for f in f_idx
    ))
    C_deg_val = float(sum(
        c_deg_eff * (P_d_val[t] + P_c_val[t]) * dt
        for t in t_idx
    ))
    C_term_val = float(kappa_T * (s_T_pos_val + s_T_neg_val))

    active_E = E_val[list(t_idx)] if len(list(t_idx)) > 0 else np.array([E_init])

    print("=" * 60)
    print(f"  Status     : {m.Status}  |  Obj: ${m.ObjVal:,.2f}")
    print(f"  Pi_E: ${Pi_E_val:,.2f}  Pi_A: ${Pi_A_val:,.2f}  C_deg_eff: ${C_deg_val:,.2f}  C_term: ${C_term_val:,.2f}")
    print(f"  SOC  [{active_E.min():.1f}, {active_E.max():.1f}] MWh  |  Throughput: {(P_d_val[list(t_idx)] + P_c_val[list(t_idx)]).sum() * dt:.1f} MWh")
    print("=" * 60)

    return {
        "status":     m.Status,
        "objective":  m.ObjVal,
        "P_d":        P_d_val,
        "P_c":        P_c_val,
        "A":          A_val,
        "E":          E_val,
        "u":          u_val,
        "s_T_pos":    s_T_pos_val,
        "s_T_neg":    s_T_neg_val,
        "k":          k,
        "T_k":        T_k,
        "E_init":     E_init,
    }