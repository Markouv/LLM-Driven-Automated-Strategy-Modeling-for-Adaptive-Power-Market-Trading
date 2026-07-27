import numpy as np
import gurobipy as gp
from gurobipy import GRB


def solve_bess_bidding(boundary_conditions: dict) -> dict:
    """Refined BESS dual-market D-2 bidding MILP.
    Adds scenario-wise SOC, terminal SOC penalty, downside-risk penalty,
    buffered SOC bounds, and reliability-adjusted degradation cost.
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

    # [Change 1] Added refined-strategy inputs for scenario optimization, terminal SOC control,
    # robustness penalty, buffered SOC operation, and degradation calibration.
    rho_scenarios = bc.get("P_E_scenarios", None)
    p_omega       = bc.get("p_omega", None)
    w_E           = bc.get("w_E", 0.0)
    MAE           = bc.get("MAE", 0.0)
    kappa         = bc.get("kappa", 0.0)
    lambda_rob    = bc.get("lambda_rob", 0.0)
    Pi_ref        = bc.get("Pi_ref", 0.0)
    E_term        = bc.get("E_term", E_0)
    c_term        = bc.get("c_term", 0.0)
    delta_low     = bc.get("delta_low", 0.0)
    delta_high    = bc.get("delta_high", 0.0)

    T, F, dt = 48, 10, 0.5
    t_idx, f_idx = range(T), range(F)

    # [Change 2] Added scenario preprocessing and probability normalization checks.
    if rho_scenarios is None:
        rho_scenarios = np.array(rho_hat, dtype=float).reshape(T, 1)
    else:
        rho_scenarios = np.array(rho_scenarios, dtype=float)

    if rho_scenarios.ndim == 1:
        rho_scenarios = rho_scenarios.reshape(T, 1)

    if rho_scenarios.shape[0] != T:
        raise ValueError(f"P_E_scenarios must have first dimension {T}, got {rho_scenarios.shape[0]}")

    W = rho_scenarios.shape[1]
    w_idx = range(W)

    if p_omega is None:
        p_omega = np.ones(W, dtype=float) / W
    else:
        p_omega = np.array(p_omega, dtype=float)

    if p_omega.shape[0] != W:
        raise ValueError(f"p_omega length must equal number of scenarios {W}, got {p_omega.shape[0]}")
    if np.any(p_omega < 0):
        raise ValueError("p_omega must be nonnegative")
    if not np.isclose(p_omega.sum(), 1.0):
        raise ValueError(f"p_omega must sum to 1, got {p_omega.sum()}")

    # [Change 2] Reliability-adjusted degradation coefficient from refined strategy.
    q_err = min(1.0, float(MAE) / 40.0)
    c_deg_eff = c_deg * (1.0 + float(kappa) * q_err)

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
    u   = m.addVars(T,    vtype=GRB.BINARY, name="u")

    # [Change 3] Replaced deterministic SOC with scenario-wise SOC and added
    # terminal-deviation and downside-shortfall variables.
    E       = m.addVars(T, W, lb=E_min + delta_low, ub=E_max - delta_high, name="E")
    s_plus  = m.addVars(W, lb=0, name="s_plus")
    s_minus = m.addVars(W, lb=0, name="s_minus")
    z       = m.addVars(W, lb=0, name="z")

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
            m.addConstr(A[t, f] <= UEL[f] - P_d[t])
        for f in F_LOWER:
            m.addConstr(A[t, f] <= P_c[t] - LEL[f])

    # [Change 4] Scenario-wise SOC dynamics with buffered SOC bounds enforced
    # via variable bounds.
    for w in w_idx:
        for t in t_idx:
            E_prev   = E_0 if t == 0 else E[t - 1, w]
            fcas_soc = gp.quicksum(A[t, f] * TAU[f] / eta_d for f in F_RAISE)
            m.addConstr(
                E[t, w] == E_prev + (eta_c * P_c[t] - P_d[t] / eta_d) * dt - fcas_soc
            )

    # C6: Buffered SOC bounds (enforced via variable lb/ub on E[t,w])

    # [Change 5] Added terminal SOC balance constraints with positive/negative slacks.
    for w in w_idx:
        m.addConstr(E[T - 1, w] - E_term == s_plus[w] - s_minus[w])

    # [Change 6] Added downside-risk shortfall constraints using scenario profit.
    Pi_A_expr = gp.quicksum(A[t, f] * float(alpha_hat[t, f]) * dt for t in t_idx for f in f_idx)
    C_deg_expr = gp.quicksum(c_deg_eff * (P_d[t] + P_c[t]) * dt for t in t_idx)

    for w in w_idx:
        Pi_E_w = gp.quicksum((P_d[t] - P_c[t]) * dt * LF * float(rho_scenarios[t, w]) for t in t_idx)
        C_term_w = c_term * (s_plus[w] + s_minus[w])
        Pi_w = w_E * Pi_E_w + Pi_A_expr - C_deg_expr - C_term_w
        m.addConstr(z[w] >= Pi_ref - Pi_w)

    # =========================================================================
    # Part 4 — Objective
    # =========================================================================
    # [Change 7] Replaced deterministic objective with scenario-weighted expected
    # profit and downside-risk penalty.
    Expected_Pi_E = gp.quicksum(
        p_omega[w] * gp.quicksum((P_d[t] - P_c[t]) * dt * LF * float(rho_scenarios[t, w]) for t in t_idx)
        for w in w_idx
    )
    Expected_C_term = gp.quicksum(p_omega[w] * c_term * (s_plus[w] + s_minus[w]) for w in w_idx)
    Expected_z = gp.quicksum(p_omega[w] * z[w] for w in w_idx)

    m.setObjective(
        w_E * Expected_Pi_E + Pi_A_expr - C_deg_expr - Expected_C_term - lambda_rob * Expected_z,
        GRB.MAXIMIZE
    )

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

    # [Change 8] Extract scenario-wise SOC and robustness variables.
    E_val       = np.array([[E[t, w].X for w in w_idx] for t in t_idx])
    u_val       = np.array([u[t].X for t in t_idx])
    s_plus_val  = np.array([s_plus[w].X for w in w_idx])
    s_minus_val = np.array([s_minus[w].X for w in w_idx])
    z_val       = np.array([z[w].X for w in w_idx])

    Pi_E_scen_val = np.array([
        sum((P_d_val[t] - P_c_val[t]) * dt * LF * rho_scenarios[t, w] for t in t_idx)
        for w in w_idx
    ])
    Expected_Pi_E_val = float(np.dot(p_omega, Pi_E_scen_val))
    Pi_A_val = float(sum(A_val[t, f] * alpha_hat[t, f] * dt for t in t_idx for f in f_idx))
    C_deg_val = float(sum(c_deg_eff * (P_d_val[t] + P_c_val[t]) * dt for t in t_idx))
    Expected_C_term_val = float(np.dot(p_omega, c_term * (s_plus_val + s_minus_val)))
    Expected_z_val = float(np.dot(p_omega, z_val))

    print("=" * 60)
    print(f"  Status     : {m.Status}  |  Obj: ${m.ObjVal:,.2f}")
    print(f"  E[Pi_E]: ${Expected_Pi_E_val:,.2f}  Pi_A: ${Pi_A_val:,.2f}  C_deg_eff: ${C_deg_val:,.2f}")
    print(f"  E[C_term]: ${Expected_C_term_val:,.2f}  E[z]: ${Expected_z_val:,.2f}  w_E: {w_E:.2f}")
    print(f"  SOC  [{E_val.min():.1f}, {E_val.max():.1f}] MWh  |  Throughput: {(P_d_val + P_c_val).sum() * dt:.1f} MWh")
    print("=" * 60)

    return {
        "status":         m.Status,
        "objective":      m.ObjVal,
        "P_d":            P_d_val,
        "P_c":            P_c_val,
        "A":              A_val,
        "E":              E_val,
        "u":              u_val,
        "s_plus":         s_plus_val,
        "s_minus":        s_minus_val,
        "z":              z_val,
        "Expected_Pi_E":  Expected_Pi_E_val,
        "Pi_E_scenarios": Pi_E_scen_val,
        "Pi_A":           Pi_A_val,
        "C_deg_eff":      C_deg_val,
        "Expected_C_term": Expected_C_term_val,
        "Expected_z":     Expected_z_val,
        "q_err":          q_err,
        "c_deg_eff_coef": c_deg_eff,
        "p_omega":        p_omega,
    }