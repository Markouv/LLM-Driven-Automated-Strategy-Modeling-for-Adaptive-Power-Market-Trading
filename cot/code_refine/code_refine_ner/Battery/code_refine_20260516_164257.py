import numpy as np
import gurobipy as gp
from gurobipy import GRB


def solve_bess_bidding(boundary_conditions: dict) -> dict:
    """Simplified BESS dual-market D-2 bidding MILP.
    Refined to support rolling-horizon optimisation, robust spot-price treatment,
    operational SOC reserves, FCAS safety margins, absolute net exposure penalty,
    and commitment/freeze constraints.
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

    T, F, dt = 48, 10, 0.5
    f_idx = range(F)
    full_t_idx = range(T)

    # [Change 1] Added rolling-horizon, robust-price, reserve, safety-margin,
    # and commitment parameters required by refined strategy logic.
    k = int(bc.get("k", 1))
    H = int(bc.get("H", T))
    s = int(bc.get("s", 1))  # kept for traceability/input completeness
    L = int(bc.get("L", 0))

    MBE_rho    = float(bc.get("MBE_rho", 0.0))
    gamma_rho  = float(bc.get("gamma_rho", 1.0))
    b_rho      = float(bc.get("b_rho", 0.0))
    sigma_rho  = float(bc.get("sigma_rho", 0.0))
    kappa_rho  = float(bc.get("kappa_rho", 0.0))
    lambda_rob = float(bc.get("lambda_rob", 0.0))

    r_base_down = float(bc.get("r_base_down", 0.0))
    r_base_up   = float(bc.get("r_base_up", 0.0))
    r0_down     = float(bc.get("r0_down", 0.0))
    r0_up       = float(bc.get("r0_up", 0.0))

    m_base_raise = float(bc.get("m_base_raise", 0.0))
    m_base_lower = float(bc.get("m_base_lower", 0.0))
    m0_raise     = float(bc.get("m0_raise", 0.0))
    m0_lower     = float(bc.get("m0_lower", 0.0))

    E_real_prev = float(bc.get("E_real_prev", E_0))

    P_d_comm = bc.get("P_d_comm", np.zeros(T))
    P_c_comm = bc.get("P_c_comm", np.zeros(T))
    A_comm   = bc.get("A_comm", np.zeros((T, F)))
    u_comm   = bc.get("u_comm", np.zeros(T))

    # FCAS response times tau_f [hours]
    TAU = {
        0: 1 / 3600, 1: 1 / 3600, 2: 6 / 3600, 3: 6 / 3600,
        4: 1 / 60,   5: 1 / 60,   6: 1 / 12,   7: 1 / 12,
        8: 1 / 12,   9: 1 / 12
    }
    F_RAISE = {0, 2, 4, 6, 8}
    F_LOWER = {1, 3, 5, 7, 9}

    # [Change 2] Rolling-horizon index set T(k) = {k, ..., min(k+H-1, 48)}.
    # Convert 1-based refined-logic indexing to 0-based Python indexing.
    start_t = max(0, k - 1)
    end_t = min(T - 1, start_t + H - 1)
    t_idx = list(range(start_t, end_t + 1))

    # [Change 3] Precompute robust spot-price coefficients and interval-dependent
    # reserve/margin terms over the rolling horizon.
    rho_corr = {}
    rho_rob = {}
    R_down = {}
    R_up = {}
    m_raise = {}
    m_lower = {}
    freeze_end_t = min(T - 1, start_t + max(L, 0) - 1)

    for t in t_idx:
        rho_corr[t] = gamma_rho * (float(rho_hat[t]) - MBE_rho)
        rho_sign = np.sign(rho_corr[t])
        rho_rob[t] = rho_corr[t] - b_rho - kappa_rho * sigma_rho * rho_sign

        is_first_interval = 1 if t == start_t else 0
        R_down[t] = r_base_down + r0_down * is_first_interval
        R_up[t] = r_base_up + r0_up * is_first_interval
        m_raise[t] = m_base_raise + m0_raise * is_first_interval
        m_lower[t] = m_base_lower + m0_lower * is_first_interval

    # =========================================================================
    # Part 2 — Variables
    # =========================================================================
    m = gp.Model("BESS_Simplified")
    m.setParam("OutputFlag", 1)
    m.setParam("TimeLimit", 300)
    m.setParam("MIPGap", 0.0001)

    P_d = m.addVars(t_idx,    lb=0, ub=P_d_max, name="P_d")
    P_c = m.addVars(t_idx,    lb=0, ub=P_c_max, name="P_c")
    A   = m.addVars(t_idx, F, lb=0,             name="A")
    u   = m.addVars(t_idx,    vtype=GRB.BINARY, name="u")
    E   = m.addVars(t_idx,    lb=E_min, ub=E_max, name="E")
    # [Change 4] Add absolute net exposure variable N_t >= 0.
    N   = m.addVars(t_idx,    lb=0, name="N")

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
        m.addConstr(P_d[t] + gp.quicksum(A[t, f] for f in F_RAISE) <= P_d_max)
        m.addConstr(P_c[t] + gp.quicksum(A[t, f] for f in F_LOWER) <= P_c_max)

    # C4: FCAS enablement limits
    for t in t_idx:
        for f in F_RAISE:
            # [Change 5] Tightened raise FCAS enablement with safety margin.
            m.addConstr(A[t, f] <= UEL[f] - P_d[t] - m_raise[t])
        for f in F_LOWER:
            # [Change 5] Tightened lower FCAS enablement with safety margin.
            m.addConstr(A[t, f] <= P_c[t] - LEL[f] - m_lower[t])

    # C5: SOC dynamics
    for t in t_idx:
        # [Change 6] Use realised SOC immediately before rolling solve as initial SOC.
        E_prev = E_real_prev if t == start_t else E[t - 1]
        fcas_soc = gp.quicksum(A[t, f] * TAU[f] / eta_d for f in F_RAISE)
        m.addConstr(E[t] == E_prev + (eta_c * P_c[t] - P_d[t] / eta_d) * dt - fcas_soc)

    # C6: SOC bounds (enforced via variable lb/ub)

    # [Change 6] C7: Operational SOC reserve-capacity constraints.
    for t in t_idx:
        m.addConstr(E[t] >= E_min + R_down[t])
        m.addConstr(E[t] <= E_max - R_up[t])

    # [Change 7] C8: Absolute net-position constraints N_t = |P_d - P_c| via epigraph.
    for t in t_idx:
        m.addConstr(N[t] >= P_d[t] - P_c[t])
        m.addConstr(N[t] >= P_c[t] - P_d[t])

    # [Change 8] C9: Rolling-horizon commitment/freeze constraints for committed intervals.
    if L > 0:
        for t in t_idx:
            if t <= freeze_end_t:
                m.addConstr(P_d[t] == float(P_d_comm[t]))
                m.addConstr(P_c[t] == float(P_c_comm[t]))
                for f in f_idx:
                    m.addConstr(A[t, f] == float(A_comm[t, f]))
                m.addConstr(u[t] == float(u_comm[t]))

    # =========================================================================
    # Part 4 — Objective
    # =========================================================================
    # [Change 9] Use robustified spot-price coefficient and add net-position penalty.
    Pi_E_rob  = gp.quicksum((P_d[t] - P_c[t]) * dt * LF * rho_rob[t] for t in t_idx)
    Pi_A      = gp.quicksum(A[t, f] * float(alpha_hat[t, f]) * dt for t in t_idx for f in f_idx)
    C_deg_exp = gp.quicksum(c_deg * (P_d[t] + P_c[t]) * dt for t in t_idx)
    C_rob_exp = gp.quicksum(lambda_rob * N[t] * dt for t in t_idx)
    m.setObjective(Pi_E_rob + Pi_A - C_deg_exp - C_rob_exp, GRB.MAXIMIZE)

    # =========================================================================
    # Part 5 — Solve
    # =========================================================================
    m.optimize()

    if m.Status not in (GRB.OPTIMAL, GRB.SUBOPTIMAL):
        return {"status": m.Status, "objective": None}

    # =========================================================================
    # Part 6 — Extract Results
    # =========================================================================
    # [Change 10] Extract rolling-horizon values then map back to full-day arrays.
    P_d_val = np.zeros(T)
    P_c_val = np.zeros(T)
    A_val   = np.zeros((T, F))
    E_val   = np.full(T, np.nan)
    u_val   = np.zeros(T)
    N_val   = np.zeros(T)

    for t in t_idx:
        P_d_val[t] = P_d[t].X
        P_c_val[t] = P_c[t].X
        E_val[t]   = E[t].X
        u_val[t]   = u[t].X
        N_val[t]   = N[t].X
        for f in f_idx:
            A_val[t, f] = A[t, f].X

    Pi_E_rob_val = float(sum((P_d_val[t] - P_c_val[t]) * dt * LF * rho_rob[t] for t in t_idx))
    Pi_A_val     = float(sum(A_val[t, f] * alpha_hat[t, f] * dt for t in t_idx for f in f_idx))
    C_deg_val    = float(sum(c_deg * (P_d_val[t] + P_c_val[t]) * dt for t in t_idx))
    C_rob_val    = float(sum(lambda_rob * N_val[t] * dt for t in t_idx))

    E_horizon = E_val[t_idx]

    print("=" * 60)
    print(f"  Status     : {m.Status}  |  Obj: ${m.ObjVal:,.2f}")
    print(
        f"  Pi_E_rob: ${Pi_E_rob_val:,.2f}  Pi_A: ${Pi_A_val:,.2f}  "
        f"C_deg: ${C_deg_val:,.2f}  C_rob: ${C_rob_val:,.2f}"
    )
    print(
        f"  Horizon    : t={start_t + 1}..{end_t + 1}  |  "
        f"SOC [{np.nanmin(E_horizon):.1f}, {np.nanmax(E_horizon):.1f}] MWh  |  "
        f"Throughput: {sum((P_d_val[t] + P_c_val[t]) * dt for t in t_idx):.1f} MWh"
    )
    print("=" * 60)

    return {
        "status":      m.Status,
        "objective":   m.ObjVal,
        "P_d":         P_d_val,
        "P_c":         P_c_val,
        "A":           A_val,
        "E":           E_val,
        "u":           u_val,
        "N":           N_val,
        "rho_corr":    rho_corr,
        "rho_rob":     rho_rob,
        "horizon_t":   t_idx,
        "k":           k,
        "H":           H,
        "s":           s,
        "L":           L,
    }