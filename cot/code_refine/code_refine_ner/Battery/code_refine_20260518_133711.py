import numpy as np
import gurobipy as gp
from gurobipy import GRB


def solve_bess_bidding(boundary_conditions: dict) -> dict:
    """Simplified BESS dual-market D-2 bidding MILP.
    Refined to include:
    - robust spot-price scenarios,
    - reliability-weighted energy revenue,
    - internal SOC operating margins,
    - early-interval SOC reserve floor,
    - FCAS SOC reserve buffers,
    - worst-case profit protection.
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
    t_idx, f_idx = range(T), range(F)

    # FCAS response times tau_f [hours]
    TAU = {
        0: 1 / 3600, 1: 1 / 3600, 2: 6 / 3600, 3: 6 / 3600,
        4: 1 / 60,   5: 1 / 60,   6: 1 / 12,   7: 1 / 12,
        8: 1 / 12,   9: 1 / 12
    }
    F_RAISE = {0, 2, 4, 6, 8}
    F_LOWER = {1, 3, 5, 7, 9}

    # [Change 1] Refined-strategy parameters with explicit initialization/defaults
    # Robust spot-price scenarios
    rho_scenarios = bc.get("rho_scenarios", None)
    if rho_scenarios is None:
        # Fall back to a single deterministic scenario based on raw point forecast
        rho_scenarios = np.array(rho_hat, dtype=float).reshape(T, 1)
    else:
        rho_scenarios = np.array(rho_scenarios, dtype=float)
        if rho_scenarios.ndim == 1:
            rho_scenarios = rho_scenarios.reshape(T, 1)

    S = rho_scenarios.shape[1]
    s_idx = range(S)

    # Recommended/default preprocessing parameters from refined logic
    bias_correction = np.array(bc.get("bias_correction", np.full(T, -7.39, dtype=float)), dtype=float)
    q_rho_low = float(bc.get("q_rho_low", -34.91))
    q_rho_high = float(bc.get("q_rho_high", 29.63))

    # Process scenario prices: clip(raw - bias, low, high)
    # [Change 1] Use scenario version \tilde\rho_{t,s} in optimization
    rho_tilde_s = np.clip(rho_scenarios - bias_correction.reshape(T, 1), q_rho_low, q_rho_high)

    # Reliability weights w_t^E
    w_E = np.array(bc.get("w_E", np.ones(T, dtype=float)), dtype=float)

    # Scenario probabilities
    pi_s = np.array(bc.get("pi_s", np.full(S, 1.0 / S, dtype=float)), dtype=float)
    pi_sum = float(pi_s.sum())
    if pi_sum <= 0:
        pi_s = np.full(S, 1.0 / S, dtype=float)
    else:
        pi_s = pi_s / pi_sum

    # Robustness weight beta
    beta = float(bc.get("beta", 0.3))

    # Internal SOC margins and operating band
    m_low = float(bc.get("m_low", 5.0))
    m_high = float(bc.get("m_high", 5.0))
    E_op_min = E_min + m_low
    E_op_max = E_max - m_high

    # Early-interval reserve floor
    H_init = int(bc.get("H_init", 4))
    E_reserve_init = float(bc.get("E_reserve_init", 15.0))

    # FCAS SOC reservation coefficients
    gamma_raise_input = bc.get("gamma_raise", {f: 0.0 for f in F_RAISE})
    gamma_lower_input = bc.get("gamma_lower", {f: 0.0 for f in F_LOWER})
    gamma_raise = {f: float(gamma_raise_input.get(f, 0.0)) for f in F_RAISE}
    gamma_lower = {f: float(gamma_lower_input.get(f, 0.0)) for f in F_LOWER}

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
    # [Change 3] Use internal SOC operating-band bounds instead of physical bounds
    E   = m.addVars(T,    lb=E_op_min, ub=E_op_max, name="E")

    # [Change 2] Add explicit FCAS reserve buffers and robust-profit variables
    R_raise = m.addVars(T, lb=0, name="R_raise")
    R_lower = m.addVars(T, lb=0, name="R_lower")
    Pi_s_var = m.addVars(S, lb=-GRB.INFINITY, name="Pi_s")
    Pi_wc = m.addVar(lb=-GRB.INFINITY, name="Pi_wc")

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

    # C5: SOC dynamics
    for t in t_idx:
        E_prev = E_0 if t == 0 else E[t - 1]
        fcas_soc = gp.quicksum(A[t, f] * TAU[f] / eta_d for f in F_RAISE)
        m.addConstr(E[t] == E_prev + (eta_c * P_c[t] - P_d[t] / eta_d) * dt - fcas_soc)

    # C6: Internal SOC operating-band bounds (enforced via variable lb/ub)

    # [Change 5] C7: Early-interval SOC reserve floor
    for t in t_idx:
        if t < H_init:
            m.addConstr(E[t] >= E_reserve_init)

    # [Change 6] C8: Raise-FCAS reserve-buffer linkage
    for t in t_idx:
        m.addConstr(R_raise[t] >= gp.quicksum(gamma_raise[f] * A[t, f] for f in F_RAISE))

    # [Change 6] C9: Lower-FCAS reserve-buffer linkage
    for t in t_idx:
        m.addConstr(R_lower[t] >= gp.quicksum(gamma_lower[f] * A[t, f] for f in F_LOWER))

    # [Change 6] C10: SOC feasibility with FCAS reserve buffers
    for t in t_idx:
        m.addConstr(E[t] >= E_op_min + R_raise[t])
        m.addConstr(E[t] <= E_op_max - R_lower[t])

    # [Change 4] Profit-definition constraints for each spot-price scenario
    for s in s_idx:
        Pi_E_s = gp.quicksum(
            w_E[t] * (P_d[t] - P_c[t]) * dt * LF * float(rho_tilde_s[t, s])
            for t in t_idx
        )
        Pi_A = gp.quicksum(
            A[t, f] * float(alpha_hat[t, f]) * dt
            for t in t_idx for f in f_idx
        )
        C_deg_exp = gp.quicksum(
            c_deg * (P_d[t] + P_c[t]) * dt
            for t in t_idx
        )
        m.addConstr(Pi_s_var[s] == Pi_E_s + Pi_A - C_deg_exp)

    # [Change 4] Worst-case profit-floor constraints
    for s in s_idx:
        m.addConstr(Pi_wc <= Pi_s_var[s])

    # =========================================================================
    # Part 4 — Objective
    # =========================================================================
    # [Change 7] Robust objective: maximize expected scenario profit plus worst-case protection
    expected_profit = gp.quicksum(float(pi_s[s]) * Pi_s_var[s] for s in s_idx)
    m.setObjective((1 - beta) * expected_profit + beta * Pi_wc, GRB.MAXIMIZE)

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

    # [Change 8] Extract new reserve-buffer and robust-profit results
    R_raise_val = np.array([R_raise[t].X for t in t_idx])
    R_lower_val = np.array([R_lower[t].X for t in t_idx])
    Pi_s_val = np.array([Pi_s_var[s].X for s in s_idx])
    Pi_wc_val = float(Pi_wc.X)

    # [Change 8] Compute reporting components consistent with refined robust formulation
    Pi_E_s_val = np.array([
        sum(w_E[t] * (P_d_val[t] - P_c_val[t]) * dt * LF * rho_tilde_s[t, s] for t in t_idx)
        for s in s_idx
    ], dtype=float)
    Pi_A_val = float(sum(A_val[t, f] * alpha_hat[t, f] * dt for t in t_idx for f in f_idx))
    C_deg_val = float(sum(c_deg * (P_d_val[t] + P_c_val[t]) * dt for t in t_idx))
    expected_profit_val = float(np.dot(pi_s, Pi_s_val))
    robust_obj_val = float((1 - beta) * expected_profit_val + beta * Pi_wc_val)

    print("=" * 60)
    print(f"  Status     : {m.Status}  |  Obj: ${m.ObjVal:,.2f}")
    print(f"  ExpProfit: ${expected_profit_val:,.2f}  WorstCase: ${Pi_wc_val:,.2f}")
    print(f"  FCAS Rev: ${Pi_A_val:,.2f}  C_deg: ${C_deg_val:,.2f}")
    print(f"  Scenario Pi_E range: [${Pi_E_s_val.min():,.2f}, ${Pi_E_s_val.max():,.2f}]")
    print(f"  SOC  [{E_val.min():.1f}, {E_val.max():.1f}] MWh  |  Throughput: {(P_d_val + P_c_val).sum() * dt:.1f} MWh")
    print("=" * 60)

    return {
        "status": m.Status,
        "objective": m.ObjVal,
        "robust_objective": robust_obj_val,
        "expected_profit": expected_profit_val,
        "worst_case_profit": Pi_wc_val,
        "scenario_profit": Pi_s_val,
        "scenario_energy_profit": Pi_E_s_val,
        "fcas_profit": Pi_A_val,
        "degradation_cost": C_deg_val,
        "rho_tilde_s": rho_tilde_s,
        "P_d": P_d_val,
        "P_c": P_c_val,
        "A": A_val,
        "E": E_val,
        "u": u_val,
        "R_raise": R_raise_val,
        "R_lower": R_lower_val,
    }