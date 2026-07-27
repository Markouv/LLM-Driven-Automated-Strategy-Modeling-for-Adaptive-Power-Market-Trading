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

    # [Change 1] Added refined-strategy parameters required by the updated logic.
    b        = bc["b"]
    kappa    = bc["kappa"]
    q_price  = bc["q_price"]
    m_low    = bc["m_low"]
    m_high   = bc["m_high"]
    E_term   = bc["E_term"]
    r_d      = bc["r_d"]
    r_c      = bc["r_c"]

    T, F, dt = 48, 10, 0.5
    t_idx, f_idx = range(T), range(F)
    
    # FCAS response times tau_f [hours]
    TAU = {0: 1/3600, 1: 1/3600, 2: 6/3600, 3: 6/3600,
        4: 1/60,   5: 1/60,   6: 1/12,   7: 1/12,
        8: 1/12,   9: 1/12}
    F_RAISE = {0, 2, 4, 6, 8}
    F_LOWER = {1, 3, 5, 7, 9}

    # [Change 2] Spot-forecast preprocessing and regime-dependent objective/SOC settings.
    rho_tilde = np.array([kappa * (float(rho_hat[t]) - b) for t in t_idx], dtype=float)

    if q_price == "INVALID":
        w_E = 0.0
        E_lb = 0.4 * E_max
        E_ub = 0.6 * E_max
    else:
        # Use exogenously supplied reliability-gated weight when forecasts are not INVALID.
        w_E = float(bc["w_E"])
        E_lb = E_min + m_low
        E_ub = E_max - m_high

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
    # [Change 3] SOC variable bounds made regime-dependent per refined logic.
    E   = m.addVars(T,    lb=E_lb, ub=E_ub, name="E")
    # [Change 3] Added protected reserve/headroom variables.
    R_d = m.addVars(T,    lb=0, ub=P_d_max, name="R_d")
    R_c = m.addVars(T,    lb=0, ub=P_c_max, name="R_c")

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
        # [Change 4] Include protected reserve/headroom in joint power-sharing constraints.
        m.addConstr(P_d[t] + gp.quicksum(A[t, f] for f in F_RAISE) + R_d[t] <= P_d_max)
        m.addConstr(P_c[t] + gp.quicksum(A[t, f] for f in F_LOWER) + R_c[t] <= P_c_max)

    # [Change 5] Minimum protected reserve/headroom constraints.
    for t in t_idx:
        m.addConstr(R_d[t] >= r_d)
        m.addConstr(R_c[t] >= r_c)

    # C4: FCAS enablement limits
    for t in t_idx:
        for f in F_RAISE:
            m.addConstr(A[t, f] <= UEL[f] - P_d[t])
        for f in F_LOWER:
            m.addConstr(A[t, f] <= P_c[t] - LEL[f])

    # C5: SOC dynamics
    for t in t_idx:
        E_prev   = E_0 if t == 0 else E[t - 1]
        fcas_soc = gp.quicksum(A[t, f] * TAU[f] / eta_d for f in F_RAISE)
        m.addConstr(E[t] == E_prev + (eta_c * P_c[t] - P_d[t] / eta_d) * dt - fcas_soc)

    # C6: SOC bounds (enforced via variable lb/ub)

    # [Change 6] Terminal SOC floor constraint.
    m.addConstr(E[T - 1] >= E_term)

    # =========================================================================
    # Part 4 — Objective
    # =========================================================================
    # [Change 7] Energy objective now uses reliability-gated, bias-corrected, shrunk spot price.
    Pi_E      = gp.quicksum(w_E * (P_d[t] - P_c[t]) * dt * LF * float(rho_tilde[t]) for t in t_idx)
    Pi_A      = gp.quicksum(A[t, f] * float(alpha_hat[t, f]) * dt                    for t in t_idx for f in f_idx)
    C_deg_exp = gp.quicksum(c_deg * (P_d[t] + P_c[t]) * dt                           for t in t_idx)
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
    # [Change 8] Extract reserve/headroom solution values.
    R_d_val = np.array([R_d[t].X for t in t_idx])
    R_c_val = np.array([R_c[t].X for t in t_idx])

    # [Change 8] Reporting uses refined energy-revenue definition.
    Pi_E_val  = float(sum(w_E * (P_d_val[t] - P_c_val[t]) * dt * LF * rho_tilde[t] for t in t_idx))
    Pi_A_val  = float(sum(A_val[t, f] * alpha_hat[t, f] * dt                        for t in t_idx for f in f_idx))
    C_deg_val = float(sum(c_deg * (P_d_val[t] + P_c_val[t]) * dt                    for t in t_idx))

    print("=" * 60)
    print(f"  Status     : {m.Status}  |  Obj: ${m.ObjVal:,.2f}")
    print(f"  Pi_E: ${Pi_E_val:,.2f}  Pi_A: ${Pi_A_val:,.2f}  C_deg: ${C_deg_val:,.2f}")
    print(f"  SOC  [{E_val.min():.1f}, {E_val.max():.1f}] MWh  |  Throughput: {(P_d_val + P_c_val).sum() * dt:.1f} MWh")
    print(f"  Reserves  R_d[min,max]=[{R_d_val.min():.1f}, {R_d_val.max():.1f}] MW  "
          f"R_c[min,max]=[{R_c_val.min():.1f}, {R_c_val.max():.1f}] MW")
    print("=" * 60)

    return {
        "status":    m.Status,
        "objective": m.ObjVal,
        "P_d":       P_d_val,
        "P_c":       P_c_val,
        "A":         A_val,
        "E":         E_val,
        "u":         u_val,
        # [Change 8] Return reserve/headroom schedules and preprocessing outputs for traceability.
        "R_d":       R_d_val,
        "R_c":       R_c_val,
        "rho_tilde": rho_tilde,
        "w_E":       w_E,
    }