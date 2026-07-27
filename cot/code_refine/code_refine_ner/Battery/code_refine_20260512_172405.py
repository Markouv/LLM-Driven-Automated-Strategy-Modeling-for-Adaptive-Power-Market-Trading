import numpy as np
import gurobipy as gp
from gurobipy import GRB


def solve_bess_bidding(boundary_conditions: dict) -> dict:
    """Refined BESS dual-market D-2 bidding MILP.

    Supports:
    - Rolling remaining-horizon optimization over T_k
    - Mode A: invalid-forecast FCAS-first optimization
    - Mode B: robust scenario-based optimization with CVaR penalty
    - Buffered SOC bounds and lower-side derating
    - Fallback rule-based metadata for invalid-forecast operation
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
    full_t_idx, f_idx = range(T), range(F)

    # FCAS response times tau_f [hours]
    TAU = {
        0: 1 / 3600, 1: 1 / 3600, 2: 6 / 3600, 3: 6 / 3600,
        4: 1 / 60,   5: 1 / 60,   6: 1 / 12,   7: 1 / 12,
        8: 1 / 12,   9: 1 / 12
    }
    F_RAISE = {0, 2, 4, 6, 8}
    F_LOWER = {1, 3, 5, 7, 9}

    # [Change 1] Add refined-strategy parameters with explicit initialization/defaults
    G_E = bc.get("G_E", "VALID")
    w_E_bar = float(bc.get("w_E_bar", 1.0))
    rho_bias = float(bc.get("rho_bias", 0.0))
    beta = float(bc.get("beta", 0.9))
    lambda_risk = float(bc.get("lambda_risk", 0.0))
    delta_low = float(bc.get("delta_low", 5.0))
    kappa_low = float(bc.get("kappa_low", 0.85))
    theta_chg = float(bc.get("theta_chg", -20.0))
    theta_dis = float(bc.get("theta_dis", 80.0))
    s_tar_low = float(bc.get("s_tar_low", 0.35))
    s_tar_high = float(bc.get("s_tar_high", 0.65))
    k_epoch_1based = int(bc.get("k", 1))
    E_real_prev = float(bc.get("E_real_prev", E_0))

    # [Change 2] Rolling-epoch remaining horizon T_k
    k_epoch_1based = max(1, min(T, k_epoch_1based))
    start_idx = k_epoch_1based - 1
    t_idx = range(start_idx, T)

    # [Change 1] Forecast gating and bias-corrected point forecast
    w_E = 0.0 if G_E == "INVALID" else w_E_bar
    rho_tilde = np.asarray(rho_hat, dtype=float) + rho_bias

    # [Change 1] Buffered SOC safety margins
    m_low = np.array([5.0 if t < 6 else 2.5 for t in full_t_idx], dtype=float)
    m_high = np.array([5.0 if t < 6 else 2.5 for t in full_t_idx], dtype=float)
    if "m_low" in bc:
        m_low = np.asarray(bc["m_low"], dtype=float)
    if "m_high" in bc:
        m_high = np.asarray(bc["m_high"], dtype=float)

    # [Change 1] Scenario inputs for Mode B robust optimization
    rho_scenarios = bc.get("rho_scenarios", None)
    p_s = bc.get("p_s", None)
    scenario_mode = (G_E != "INVALID")

    if scenario_mode:
        if rho_scenarios is None or p_s is None:
            # [Change 1] Fallback to single-scenario robust representation using point forecast
            rho_scenarios = np.asarray(rho_hat, dtype=float).reshape(T, 1)
            p_s = np.array([1.0], dtype=float)
        else:
            rho_scenarios = np.asarray(rho_scenarios, dtype=float)
            p_s = np.asarray(p_s, dtype=float)

        if rho_scenarios.ndim != 2 or rho_scenarios.shape[0] != T:
            raise ValueError("rho_scenarios must have shape (48, S)")
        if p_s.ndim != 1 or p_s.shape[0] != rho_scenarios.shape[1]:
            raise ValueError("p_s must have length equal to number of scenarios")
        if np.any(p_s < 0):
            raise ValueError("Scenario probabilities p_s must be nonnegative")
        p_sum = float(p_s.sum())
        if p_sum <= 0:
            raise ValueError("Scenario probabilities must sum to a positive value")
        p_s = p_s / p_sum
        S = rho_scenarios.shape[1]
        s_idx = range(S)
    else:
        rho_scenarios = None
        p_s = None
        S = 0
        s_idx = range(0)

    # =========================================================================
    # Part 2 — Variables
    # =========================================================================
    m = gp.Model("BESS_Simplified")
    m.setParam("OutputFlag", 1)
    m.setParam("TimeLimit", 300)
    m.setParam("MIPGap", 0.0001)

    P_d = m.addVars(t_idx, lb=0, ub=P_d_max, name="P_d")
    P_c = m.addVars(t_idx, lb=0, ub=P_c_max, name="P_c")
    A = m.addVars(t_idx, F, lb=0, name="A")
    u = m.addVars(t_idx, vtype=GRB.BINARY, name="u")

    # [Change 3] Buffered SOC variable bounds based on safety margins
    E_lb = {t: E_min + float(m_low[t]) for t in t_idx}
    E_ub = {t: E_max - float(m_high[t]) for t in t_idx}
    for t in t_idx:
        if E_lb[t] > E_ub[t]:
            raise ValueError(f"Buffered SOC bounds infeasible at interval {t}: lb={E_lb[t]}, ub={E_ub[t]}")
    E = m.addVars(t_idx, lb=E_lb, ub=E_ub, name="E")

    # [Change 3] Robust-risk variables for Mode B only
    Pi_s_var = None
    zeta = None
    xi_s = None
    if scenario_mode:
        Pi_s_var = m.addVars(s_idx, lb=-GRB.INFINITY, name="Pi_s")
        zeta = m.addVar(lb=-GRB.INFINITY, name="zeta")
        xi_s = m.addVars(s_idx, lb=0, name="xi_s")

    # =========================================================================
    # Part 3 — Constraints
    # =========================================================================

    # C1: Charge/discharge mutual exclusivity
    for t in t_idx:
        m.addConstr(P_d[t] <= P_d_max * u[t])
        m.addConstr(P_c[t] <= P_c_max * (1 - u[t]))

    # C2: Power bounds (enforced via variable lb/ub)

    # [Change 4] C3: Joint energy-FCAS power capacity with lower-side derating
    for t in t_idx:
        m.addConstr(P_d[t] + gp.quicksum(A[t, f] for f in F_RAISE) <= P_d_max)
        m.addConstr(P_c[t] + gp.quicksum(A[t, f] for f in F_LOWER) <= P_c_max - delta_low)

    # [Change 4] C4: FCAS enablement limits with lower-side derating
    for t in t_idx:
        for f in F_RAISE:
            m.addConstr(A[t, f] <= UEL[f] - P_d[t])
        for f in F_LOWER:
            m.addConstr(A[t, f] <= kappa_low * (P_c[t] - LEL[f]))

    # [Change 4] C5: SOC dynamics with rolling initial-condition reset E_{k-1}=E_real_prev
    for t in t_idx:
        E_prev = E_real_prev if t == start_idx else E[t - 1]
        fcas_soc = gp.quicksum(A[t, f] * TAU[f] / eta_d for f in F_RAISE)
        m.addConstr(E[t] == E_prev + (eta_c * P_c[t] - P_d[t] / eta_d) * dt - fcas_soc)

    # C6: SOC bounds (enforced via variable lb/ub as buffered bounds)

    # [Change 5] Mode B: scenario profit definition and CVaR linearization
    if scenario_mode:
        Pi_A_expr = gp.quicksum(A[t, f] * float(alpha_hat[t, f]) * dt for t in t_idx for f in f_idx)
        C_deg_expr = gp.quicksum(c_deg * (P_d[t] + P_c[t]) * dt for t in t_idx)

        for s in s_idx:
            energy_profit_s = gp.quicksum(
                w_E * (P_d[t] - P_c[t]) * dt * LF * float(rho_scenarios[t, s])
                for t in t_idx
            )
            m.addConstr(Pi_s_var[s] == energy_profit_s + Pi_A_expr - C_deg_expr)
            m.addConstr(xi_s[s] >= -Pi_s_var[s] - zeta)
            # xi_s nonnegativity enforced in variable bounds

    # =========================================================================
    # Part 4 — Objective
    # =========================================================================
    # [Change 6] Mode-dependent objective
    if scenario_mode:
        expected_profit = gp.quicksum(float(p_s[s]) * Pi_s_var[s] for s in s_idx)
        cvar_penalty = zeta + (1.0 / (1.0 - beta)) * gp.quicksum(float(p_s[s]) * xi_s[s] for s in s_idx)
        m.setObjective(expected_profit - lambda_risk * cvar_penalty, GRB.MAXIMIZE)
    else:
        Pi_A = gp.quicksum(A[t, f] * float(alpha_hat[t, f]) * dt for t in t_idx for f in f_idx)
        C_deg_exp = gp.quicksum(c_deg * (P_d[t] + P_c[t]) * dt for t in t_idx)
        m.setObjective(Pi_A - C_deg_exp, GRB.MAXIMIZE)

    # =========================================================================
    # Part 5 — Solve
    # =========================================================================
    m.optimize()

    if m.Status not in (GRB.OPTIMAL, GRB.SUBOPTIMAL):
        return {"status": m.Status, "objective": None}

    # =========================================================================
    # Part 6 — Extract Results
    # =========================================================================
    P_d_val = np.full(T, np.nan)
    P_c_val = np.full(T, np.nan)
    A_val = np.full((T, F), np.nan)
    E_val = np.full(T, np.nan)
    u_val = np.full(T, np.nan)

    for t in t_idx:
        P_d_val[t] = P_d[t].X
        P_c_val[t] = P_c[t].X
        E_val[t] = E[t].X
        u_val[t] = u[t].X
        for f in f_idx:
            A_val[t, f] = A[t, f].X

    # [Change 7] Fallback target band and posture indicators for invalid-forecast operation
    E_tar_low = s_tar_low * E_max
    E_tar_high = s_tar_high * E_max
    fallback_charge_permitted = np.full(T, False)
    fallback_discharge_permitted = np.full(T, False)
    if G_E == "INVALID":
        for t in t_idx:
            fallback_charge_permitted[t] = (rho_tilde[t] <= theta_chg) and (E_val[t] < E_tar_high)
            fallback_discharge_permitted[t] = (rho_tilde[t] >= theta_dis) and (E_val[t] > E_tar_low)

    # [Change 8] Mode-consistent objective value breakdown
    Pi_A_val = float(sum(A_val[t, f] * alpha_hat[t, f] * dt for t in t_idx for f in f_idx))
    C_deg_val = float(sum(c_deg * (P_d_val[t] + P_c_val[t]) * dt for t in t_idx))
    Pi_E_point_val = float(sum(w_E * (P_d_val[t] - P_c_val[t]) * dt * LF * rho_tilde[t] for t in t_idx))

    expected_profit_val = None
    cvar_penalty_val = None
    Pi_s_val = None
    xi_s_val = None
    zeta_val = None

    if scenario_mode:
        Pi_s_val = np.array([Pi_s_var[s].X for s in s_idx], dtype=float)
        xi_s_val = np.array([xi_s[s].X for s in s_idx], dtype=float)
        zeta_val = float(zeta.X)
        expected_profit_val = float(np.sum(p_s * Pi_s_val))
        cvar_penalty_val = float(zeta_val + (1.0 / (1.0 - beta)) * np.sum(p_s * xi_s_val))
    else:
        expected_profit_val = None
        cvar_penalty_val = None

    print("=" * 60)
    print(f"  Status     : {m.Status}  |  Obj: ${m.ObjVal:,.2f}")
    print(f"  Mode       : {'A_INVALID_FCAS_FIRST' if G_E == 'INVALID' else 'B_ROBUST'}")
    if scenario_mode:
        print(f"  E[profit]: ${expected_profit_val:,.2f}  CVaR_penalty: ${cvar_penalty_val:,.2f}")
    else:
        print(f"  Pi_A: ${Pi_A_val:,.2f}  C_deg: ${C_deg_val:,.2f}")
    print(f"  SOC  [{np.nanmin(E_val):.1f}, {np.nanmax(E_val):.1f}] MWh  |  Throughput: {np.nansum(P_d_val + P_c_val) * dt:.1f} MWh")
    print("=" * 60)

    return {
        "status": m.Status,
        "objective": m.ObjVal,
        "mode": "A_INVALID_FCAS_FIRST" if G_E == "INVALID" else "B_ROBUST",
        "k": k_epoch_1based,
        "start_idx": start_idx,
        "t_idx": list(t_idx),
        "w_E": w_E,
        "rho_tilde": rho_tilde,
        "P_d": P_d_val,
        "P_c": P_c_val,
        "A": A_val,
        "E": E_val,
        "u": u_val,
        "Pi_A": Pi_A_val,
        "Pi_E_point": Pi_E_point_val,
        "C_deg": C_deg_val,
        "expected_profit": expected_profit_val,
        "cvar_penalty": cvar_penalty_val,
        "Pi_s": Pi_s_val,
        "zeta": zeta_val,
        "xi_s": xi_s_val,
        "E_tar_low": E_tar_low,
        "E_tar_high": E_tar_high,
        "fallback_charge_permitted": fallback_charge_permitted,
        "fallback_discharge_permitted": fallback_discharge_permitted,
    }