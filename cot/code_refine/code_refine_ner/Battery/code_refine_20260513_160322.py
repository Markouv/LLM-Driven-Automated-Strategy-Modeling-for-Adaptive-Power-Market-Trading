import numpy as np
import gurobipy as gp
from gurobipy import GRB


def solve_bess_bidding(boundary_conditions: dict) -> dict:
    """Simplified BESS dual-market D-2 bidding MILP.
    No price-band structure, no ramp-rate constraints.
    Decision variables: P_d[t], P_c[t], A[t,f], u[t], E[t].
    """
    bc       = boundary_conditions
    rho_hat  = bc["P_E_hat"]
    alpha_hat= bc["P_AS_hat"]
    P_d_max  = bc["P_d_max"]
    P_c_max  = bc["P_c_max"]
    E_max    = bc["E_max"]
    E_min    = bc["E_min"]
    eta_d    = bc["eta_d"]
    eta_c    = bc["eta_c"]
    E_0      = bc["E_0"]
    c_deg    = bc["c_deg"]
    LF       = bc["LF"]
    UEL      = bc["UEL"]
    LEL      = bc["LEL"]

    # [Change 1] Add refined-strategy parameters for gated energy objective,
    # effective throughput penalty, buffered SOC limits, and preserved headroom.
    rho_tilde = bc["P_E_tilde"]
    w_e       = bc["w_E"]
    c_rob     = bc["c_rob"]
    delta_low = bc["delta_low"]
    delta_high= bc["delta_high"]
    delta_0   = bc["delta_0"]
    h_plus    = bc["h_plus"]
    h_minus   = bc["h_minus"]

    # [Change 1] Effective throughput penalty coefficient from refined logic.
    c_deg_eff = c_deg + c_rob

    T, F, dt = 48, 10, 0.5
    t_idx, f_idx = range(T), range(F)
    
    # FCAS response times tau_f [hours]
    TAU = {0: 1/3600, 1: 1/3600, 2: 6/3600, 3: 6/3600,
        4: 1/60,   5: 1/60,   6: 1/12,   7: 1/12,
        8: 1/12,   9: 1/12}
    F_RAISE = {0, 2, 4, 6, 8}
    F_LOWER = {1, 3, 5, 7, 9}

    # =========================================================================
    # Part 2 — Variables
    # =========================================================================
    m = gp.Model("BESS_Simplified")
    m.setParam("OutputFlag", 1)
    m.setParam("TimeLimit", 300)
    m.setParam("MIPGap", 0.0001)

    P_d = m.addVars(T,    lb=0, ub=P_d_max, name="P_d")
    P_c = m.addVars(T,    lb=0, ub=P_c_max, name="P_c")
    A   = m.addVars(T, F, lb=0, name="A")
    u   = m.addVars(T,    vtype=GRB.BINARY,  name="u")
    # [Change 4] Tightened operational SOC bounds applied at variable definition level.
    E   = m.addVars(T,    lb=E_min + delta_low, ub=E_max - delta_high, name="E")
    # [Change 2] Add preserved headroom decision variables, explicitly nonnegative.
    H_plus  = m.addVars(T, lb=0, name="H_plus")
    H_minus = m.addVars(T, lb=0, name="H_minus")

    # =========================================================================
    # Part 3 — Constraints
    # =========================================================================

    # C1: Charge/discharge mutual exclusivity
    for t in t_idx:
        m.addConstr(P_d[t] <= P_d_max * u[t])
        m.addConstr(P_c[t] <= P_c_max * (1 - u[t]))

    # C2: Power bounds (enforced via variable lb/ub)

    # C3: Joint energy-FCAS-headroom power capacity (refined trapezoid model)
    for t in t_idx:
        # [Change 3] Include preserved discharge-side headroom in joint discharge capacity.
        m.addConstr(P_d[t] + gp.quicksum(A[t, f] for f in F_RAISE) + H_plus[t] <= P_d_max)
        # [Change 3] Include preserved charge-side headroom in joint charge capacity.
        m.addConstr(P_c[t] + gp.quicksum(A[t, f] for f in F_LOWER) + H_minus[t] <= P_c_max)

    # [Change 3] C4: Minimum preserved headroom constraints.
    for t in t_idx:
        m.addConstr(H_plus[t] >= h_plus)
        m.addConstr(H_minus[t] >= h_minus)

    # C5: FCAS enablement limits
    for t in t_idx:
        for f in F_RAISE:
            m.addConstr(A[t, f] <= UEL[f] - P_d[t])
        for f in F_LOWER:
            m.addConstr(A[t, f] <= P_c[t] - LEL[f])

    # C6: SOC dynamics
    for t in t_idx:
        E_prev   = E_0 if t == 0 else E[t - 1]
        fcas_soc = gp.quicksum(A[t, f] * TAU[f] / eta_d for f in F_RAISE)
        m.addConstr(E[t] == E_prev + (eta_c * P_c[t] - P_d[t] / eta_d) * dt - fcas_soc)

    # C7: Tightened operational SOC bounds (enforced via variable lb/ub)

    # [Change 4] C8: Stricter first-interval SOC protection.
    m.addConstr(E[0] >= E_min + delta_0)
    m.addConstr(E[0] <= E_max - delta_0)

    # C9: Headroom non-negativity (enforced via variable lb=0)
    # C10: Binary domain (enforced via variable type)

    # =========================================================================
    # Part 4 — Objective
    # =========================================================================
    # [Change 5] Use gated filtered-price energy term from refined logic.
    Pi_E      = gp.quicksum(float(w_e[t]) * (P_d[t] - P_c[t]) * dt * LF * float(rho_tilde[t]) for t in t_idx)
    Pi_A      = gp.quicksum(A[t, f] * float(alpha_hat[t, f]) * dt                              for t in t_idx for f in f_idx)
    # [Change 5] Replace base degradation cost with effective throughput penalty.
    C_deg_exp = gp.quicksum(c_deg_eff * (P_d[t] + P_c[t]) * dt                                 for t in t_idx)
    m.setObjective(Pi_E + Pi_A - C_deg_exp, GRB.MAXIMIZE)

    # =========================================================================
    # Part 5 — Solve
    # =========================================================================
    m.optimize()

    if m.Status not in (GRB.OPTIMAL, GRB.SUBOPTIMAL):
        return {"status": m.Status, "objective": None}

    # =========================================================================
    # Part 6 — Extract Results
    # =========================================================================
    P_d_val = np.array([P_d[t].X for t in t_idx])
    P_c_val = np.array([P_c[t].X for t in t_idx])
    A_val   = np.array([[A[t, f].X for f in f_idx] for t in t_idx])
    E_val   = np.array([E[t].X for t in t_idx])
    u_val   = np.array([u[t].X for t in t_idx])
    # [Change 6] Extract preserved headroom results.
    H_plus_val  = np.array([H_plus[t].X for t in t_idx])
    H_minus_val = np.array([H_minus[t].X for t in t_idx])

    # [Change 6] Recompute objective decomposition using refined terms.
    Pi_E_val  = float(sum(float(w_e[t]) * (P_d_val[t] - P_c_val[t]) * dt * LF * rho_tilde[t] for t in t_idx))
    Pi_A_val  = float(sum(A_val[t, f] * alpha_hat[t, f] * dt                                  for t in t_idx for f in f_idx))
    C_deg_val = float(sum(c_deg_eff * (P_d_val[t] + P_c_val[t]) * dt                          for t in t_idx))

    print("=" * 60)
    print(f"  Status     : {m.Status}  |  Obj: ${m.ObjVal:,.2f}")
    print(f"  Pi_E: ${Pi_E_val:,.2f}  Pi_A: ${Pi_A_val:,.2f}  C_deg_eff: ${C_deg_val:,.2f}")
    print(f"  SOC  [{E_val.min():.1f}, {E_val.max():.1f}] MWh  |  Throughput: {(P_d_val + P_c_val).sum() * dt:.1f} MWh")
    print(f"  Headroom+ [{H_plus_val.min():.1f}, {H_plus_val.max():.1f}] MW  |  Headroom- [{H_minus_val.min():.1f}, {H_minus_val.max():.1f}] MW")
    print("=" * 60)

    return {
        "status":    m.Status,
        "objective": m.ObjVal,
        "P_d":       P_d_val,
        "P_c":       P_c_val,
        "A":         A_val,
        "E":         E_val,
        "u":         u_val,
        "H_plus":    H_plus_val,
        "H_minus":   H_minus_val,
    }