import numpy as np
import gurobipy as gp
from gurobipy import GRB


def solve_bess_bidding(boundary_conditions: dict) -> dict:
    """Simplified BESS dual-market D-2 bidding MILP.

    Operating modes:
    - g = 0: immediate deployed FCAS-first mode
    - g = 1: future robust arbitrage mode

    Decision variables:
    Common: P_d[t], P_c[t], A[t,f], u[t], E[t]
    Robust mode only: zeta, xi[s]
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

    T, F, dt = 48, 10, 0.5
    t_idx, f_idx = range(T), range(F)

    # [Change 1] Add operating-mode and robust-arbitrage parameters from refined strategy logic.
    g = int(bc.get("g", 0))  # g=0: deployed FCAS-first mode; g=1: future robust arbitrage mode
    retain_soc_band = bool(bc.get("retain_soc_band", False))
    E_tar_min, E_tar_max = 15.0, 35.0

    # [Change 1] Calibration parameters for future arbitrage mode only.
    bias_correction = 110.43
    deadband_theta = 237.56
    uncertainty_haircut = 118.78

    # FCAS response times tau_f [hours]
    TAU = {
        0: 1/3600, 1: 1/3600, 2: 6/3600, 3: 6/3600,
        4: 1/60,   5: 1/60,   6: 1/12,   7: 1/12,
        8: 1/12,   9: 1/12
    }
    F_RAISE = {0, 2, 4, 6, 8}
    F_LOWER = {1, 3, 5, 7, 9}

    # [Change 1] Precompute scenario-calibrated price coefficients for robust mode.
    rho_cal = None
    rho_eff_diag = None
    epsilon = None
    p_s = None
    beta = None
    lambda_risk = None
    S = 0
    s_idx = range(0)
    rho_eff_scenarios = None

    if g == 1:
        epsilon = np.asarray(bc["epsilon"], dtype=float)
        p_s = np.asarray(bc["p_s"], dtype=float)
        lambda_risk = float(bc["lambda_risk"])
        beta = float(bc["beta"])

        if epsilon.ndim != 2 or epsilon.shape[0] != T:
            raise ValueError(f"epsilon must have shape ({T}, S)")
        S = epsilon.shape[1]
        if p_s.ndim != 1 or p_s.shape[0] != S:
            raise ValueError("p_s must be a 1D array with length equal to epsilon.shape[1]")
        if np.any(p_s < 0):
            raise ValueError("Scenario probabilities p_s must be nonnegative")
        if not np.isclose(p_s.sum(), 1.0):
            raise ValueError("Scenario probabilities p_s must sum to 1")
        if not (0.0 < beta < 1.0):
            raise ValueError("beta must satisfy 0 < beta < 1")

        rho_hat_arr = np.asarray(rho_hat, dtype=float)
        if rho_hat_arr.shape[0] != T:
            raise ValueError(f"P_E_hat must have length {T}")

        # Scenario construction equations implemented as deterministic coefficient preprocessing.
        rho_cal = rho_hat_arr - bias_correction

        # Diagnostic point coefficient rho_eff_t (not used in objective, per refined logic).
        rho_eff_diag = np.where(
            np.abs(rho_cal) < deadband_theta,
            0.0,
            rho_cal - uncertainty_haircut * np.sign(rho_cal)
        )

        rho_scenarios = rho_cal[:, None] + epsilon
        rho_eff_scenarios = np.where(
            np.abs(rho_scenarios) < deadband_theta,
            0.0,
            rho_scenarios - uncertainty_haircut * np.sign(rho_scenarios)
        )

        s_idx = range(S)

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
    E   = m.addVars(T,    lb=E_min, ub=E_max, name="E")

    # [Change 2] Add robust-mode-only CVaR auxiliary variables zeta and xi_s.
    zeta = None
    xi = None
    if g == 1:
        zeta = m.addVar(lb=-GRB.INFINITY, name="zeta")
        xi = m.addVars(S, lb=0, name="xi")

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
        E_prev   = E_0 if t == 0 else E[t - 1]
        fcas_soc = gp.quicksum(A[t, f] * TAU[f] / eta_d for f in F_RAISE)
        m.addConstr(E[t] == E_prev + (eta_c * P_c[t] - P_d[t] / eta_d) * dt - fcas_soc)

    # C6: SOC bounds (enforced via variable lb/ub)

    # [Change 3] Add SOC target-band policy C7:
    # mandatory in deployed mode (g=0), optional in robust mode if retain_soc_band=True.
    if g == 0 or (g == 1 and retain_soc_band):
        for t in t_idx:
            m.addConstr(E[t] >= E_tar_min, name=f"C7_SOC_Target_LB[{t}]")
            m.addConstr(E[t] <= E_tar_max, name=f"C7_SOC_Target_UB[{t}]")

    # [Change 3] Add robust-mode CVaR linearization constraints.
    Pi_E_s_expr = None
    if g == 1:
        Pi_E_s_expr = {}
        for s in s_idx:
            Pi_E_s_expr[s] = gp.quicksum(
                (P_d[t] - P_c[t]) * dt * LF * float(rho_eff_scenarios[t, s])
                for t in t_idx
            )
            # xi_s >= -Pi^E_s - zeta
            m.addConstr(xi[s] >= -Pi_E_s_expr[s] - zeta, name=f"CVaR_xi_lb[{s}]")
            # xi_s >= 0 is enforced via variable lb

    # =========================================================================
    # Part 4 — Objective
    # =========================================================================
    # [Change 4] Replace the original deterministic energy term with a mode-dependent objective.
    Pi_A = gp.quicksum(A[t, f] * float(alpha_hat[t, f]) * dt for t in t_idx for f in f_idx)
    C_deg_exp = gp.quicksum(c_deg * (P_d[t] + P_c[t]) * dt for t in t_idx)

    if g == 0:
        # Immediate deployed FCAS-first objective: FCAS revenue - degradation cost
        m.setObjective(Pi_A - C_deg_exp, GRB.MAXIMIZE)
    else:
        # Future robust arbitrage objective:
        # expected calibrated energy value + FCAS revenue - degradation cost - lambda_risk * CVaR
        Pi_E_exp = gp.quicksum(p_s[s] * Pi_E_s_expr[s] for s in s_idx)
        CVaR_expr = zeta + (1.0 / (1.0 - beta)) * gp.quicksum(p_s[s] * xi[s] for s in s_idx)
        m.setObjective(Pi_E_exp + Pi_A - C_deg_exp - lambda_risk * CVaR_expr, GRB.MAXIMIZE)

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

    # [Change 5] Use mode-aware post-solve calculations consistent with refined objectives.
    Pi_A_val  = float(sum(A_val[t, f] * alpha_hat[t, f] * dt for t in t_idx for f in f_idx))
    C_deg_val = float(sum(c_deg * (P_d_val[t] + P_c_val[t]) * dt for t in t_idx))

    if g == 0:
        Pi_E_val = 0.0
        Pi_E_s_val = None
        Pi_E_exp_val = 0.0
        CVaR_val = None
        zeta_val = None
        xi_val = None
    else:
        Pi_E_s_val = np.array([
            sum((P_d_val[t] - P_c_val[t]) * dt * LF * rho_eff_scenarios[t, s] for t in t_idx)
            for s in s_idx
        ])
        Pi_E_exp_val = float(np.dot(p_s, Pi_E_s_val))
        zeta_val = float(zeta.X)
        xi_val = np.array([xi[s].X for s in s_idx])
        CVaR_val = float(zeta_val + (1.0 / (1.0 - beta)) * np.dot(p_s, xi_val))
        Pi_E_val = Pi_E_exp_val

    print("=" * 60)
    print(f"  Status     : {m.Status}  |  Obj: ${m.ObjVal:,.2f}  |  Mode g={g}")
    if g == 0:
        print(f"  Pi_E: ${Pi_E_val:,.2f}  Pi_A: ${Pi_A_val:,.2f}  C_deg: ${C_deg_val:,.2f}")
    else:
        risk_penalty_val = float(lambda_risk * CVaR_val)
        print(
            f"  E[Pi_E]: ${Pi_E_exp_val:,.2f}  Pi_A: ${Pi_A_val:,.2f}  "
            f"C_deg: ${C_deg_val:,.2f}  lambda*CVaR: ${risk_penalty_val:,.2f}"
        )
    print(f"  SOC  [{E_val.min():.1f}, {E_val.max():.1f}] MWh  |  Throughput: {(P_d_val + P_c_val).sum() * dt:.1f} MWh")
    print("=" * 60)

    result = {
        "status":    m.Status,
        "objective": m.ObjVal,
        "g":         g,
        "P_d":       P_d_val,
        "P_c":       P_c_val,
        "A":         A_val,
        "E":         E_val,
        "u":         u_val,
        "Pi_A":      Pi_A_val,
        "C_deg":     C_deg_val,
    }

    if g == 0:
        result["Pi_E"] = Pi_E_val
    else:
        result.update({
            "Pi_E":             Pi_E_val,
            "Pi_E_s":           Pi_E_s_val,
            "CVaR":             CVaR_val,
            "zeta":             zeta_val,
            "xi":               xi_val,
            "rho_cal":          rho_cal,
            "rho_eff_diag":     rho_eff_diag,
            "rho_eff_scenarios": rho_eff_scenarios,
            "p_s":              p_s,
            "beta":             beta,
            "lambda_risk":      lambda_risk,
        })

    return result