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

    # [Change 1] Add exogenous spot-regime inputs and preprocessing parameters with refined-logic defaults.
    rmse_spot        = bc.get("RMSE_spot", 0.0)
    mbe_spot         = bc.get("MBE_spot", 0.0)
    htr_spot         = bc.get("HTR_spot", 0.0)
    spot_valid       = bc.get("spot_valid", True)
    b_spot           = bc.get("b_spot", 7.39)
    kappa_spot       = bc.get("kappa_spot", 0.7)
    k_spot_input     = bc.get("k_spot", 15.0)
    lambda_thr       = bc.get("lambda_thr", 100.0)
    delta_E          = bc.get("delta_E", 4.5)
    Theta_thr        = bc.get("Theta_thr", 25.0)

    T, F, dt = 48, 10, 0.5
    t_idx, f_idx = range(T), range(F)

    # [Change 1] Determine exogenous spot usability gate exactly as specified by refined strategy logic.
    if (not spot_valid) or (rmse_spot > 20) or (abs(mbe_spot) > 5) or (htr_spot > 0.20):
        g_spot = 0
    else:
        g_spot = 1

    # [Change 1] Compute processed spot forecast coefficients: bias correction, daily mean, and shrinkage.
    rho_bc = np.array([float(rho_hat[t]) + b_spot for t in t_idx], dtype=float)
    rho_bc_mean = float(np.mean(rho_bc))
    rho_tilde = np.array(
        [rho_bc_mean + kappa_spot * (rho_bc[t] - rho_bc_mean) for t in t_idx],
        dtype=float
    )

    # [Change 1] Support scalar or time-varying uncertainty buffer k_t^{spot}; default is 15 for all intervals.
    if np.isscalar(k_spot_input):
        k_spot = np.array([float(k_spot_input) for _ in t_idx], dtype=float)
    else:
        k_spot = np.array([float(k_spot_input[t]) for t in t_idx], dtype=float)

    # [Change 1] Compute fallback mid-SOC anchor.
    E_mid = 0.5 * (E_max + E_min)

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
    A   = m.addVars(T, F, lb=0,name="A")
    u   = m.addVars(T,    vtype=GRB.BINARY,  name="u")
    E   = m.addVars(T,    lb=E_min, ub=E_max, name="E")
    s_thr = m.addVar(lb=0, name="s_thr")  # [Change 2] Fallback daily throughput slack variable.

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

    # [Change 3] Add fallback mid-SOC anchoring band only when spot participation is disabled.
    if g_spot == 0:
        for t in t_idx:
            m.addConstr(E[t] >= E_mid - delta_E)
            m.addConstr(E[t] <= E_mid + delta_E)

    # [Change 4] Add fallback daily throughput cap with nonnegative slack only when spot participation is disabled.
    if g_spot == 0:
        m.addConstr(
            gp.quicksum((P_d[t] + P_c[t]) * dt for t in t_idx) <= Theta_thr + s_thr
        )

    # =========================================================================
    # Part 4 — Objective
    # =========================================================================
    # [Change 5] Replace original spot revenue with gated, processed, uncertainty-buffered spot objective.
    Pi_E = gp.quicksum(
        g_spot * (
            P_d[t] * dt * LF * float(rho_tilde[t] - k_spot[t]) -
            P_c[t] * dt * LF * float(rho_tilde[t] + k_spot[t])
        )
        for t in t_idx
    )
    Pi_A = gp.quicksum(A[t, f] * float(alpha_hat[t, f]) * dt for t in t_idx for f in f_idx)
    C_deg_exp = gp.quicksum(c_deg * (P_d[t] + P_c[t]) * dt for t in t_idx)
    Slack_penalty = (1 - g_spot) * lambda_thr * s_thr  # [Change 5] Fallback throughput slack penalty.
    m.setObjective(Pi_E + Pi_A - C_deg_exp - Slack_penalty, GRB.MAXIMIZE)

    # =========================================================================
    # Part 5 — Solve
    # =========================================================================
    m.optimize()

    if m.Status not in (GRB.OPTIMAL, GRB.SUBOPTIMAL):
        return {
            "status": m.Status,
            "objective": None,
            "g_spot": g_spot,
            "rho_bc": rho_bc,
            "rho_tilde": rho_tilde,
            "k_spot": k_spot,
        }

    # =========================================================================
    # Part 6 — Extract Results
    # =========================================================================
    P_d_val = np.array([P_d[t].X for t in t_idx])
    P_c_val = np.array([P_c[t].X for t in t_idx])
    A_val   = np.array([[A[t, f].X for f in f_idx] for t in t_idx])
    E_val   = np.array([E[t].X for t in t_idx])
    u_val   = np.array([u[t].X for t in t_idx])
    s_thr_val = float(s_thr.X)  # [Change 6] Extract fallback throughput slack value.

    # [Change 6] Update objective decomposition to match refined logic.
    Pi_E_val = float(sum(
        g_spot * (
            P_d_val[t] * dt * LF * (rho_tilde[t] - k_spot[t]) -
            P_c_val[t] * dt * LF * (rho_tilde[t] + k_spot[t])
        )
        for t in t_idx
    ))
    Pi_A_val = float(sum(A_val[t, f] * alpha_hat[t, f] * dt for t in t_idx for f in f_idx))
    C_deg_val = float(sum(c_deg * (P_d_val[t] + P_c_val[t]) * dt for t in t_idx))
    Slack_penalty_val = float((1 - g_spot) * lambda_thr * s_thr_val)
    throughput_val = float((P_d_val + P_c_val).sum() * dt)

    print("=" * 60)
    print(f"  Status     : {m.Status}  |  Obj: ${m.ObjVal:,.2f}")
    print(f"  g_spot: {g_spot}  |  rho_bc_mean: {rho_bc_mean:,.2f}  |  s_thr: {s_thr_val:,.2f}")
    print(f"  Pi_E: ${Pi_E_val:,.2f}  Pi_A: ${Pi_A_val:,.2f}  C_deg: ${C_deg_val:,.2f}  SlackPen: ${Slack_penalty_val:,.2f}")
    print(f"  SOC  [{E_val.min():.1f}, {E_val.max():.1f}] MWh  |  Throughput: {throughput_val:.1f} MWh")
    print("=" * 60)

    return {
        "status":    m.Status,
        "objective": m.ObjVal,
        "P_d":       P_d_val,
        "P_c":       P_c_val,
        "A":         A_val,
        "E":         E_val,
        "u":         u_val,
        "s_thr":     s_thr_val,      # [Change 6] Return fallback throughput slack.
        "g_spot":    g_spot,         # [Change 6] Return exogenous regime gate.
        "rho_bc":    rho_bc,         # [Change 6] Return bias-corrected spot forecast.
        "rho_tilde": rho_tilde,      # [Change 6] Return processed spot forecast.
        "k_spot":    k_spot,         # [Change 6] Return spot uncertainty buffer.
        "E_mid":     E_mid,          # [Change 6] Return fallback SOC anchor.
    }