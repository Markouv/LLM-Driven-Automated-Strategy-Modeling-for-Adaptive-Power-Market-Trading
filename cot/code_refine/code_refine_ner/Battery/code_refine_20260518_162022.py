import numpy as np
import gurobipy as gp
from gurobipy import GRB


def solve_bess_bidding(boundary_conditions: dict) -> dict:
    """Refined BESS dual-market D-2 bidding MILP with:
    - explicit robust headroom reservation,
    - buffered early-horizon SOC bounds,
    - scenario-based profit representation,
    - CVaR downside-risk penalty,
    - immediate-deployment settings w_t^E = 0 and c_eff_deg = 2.0 * c_deg.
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

    # [Change 1] Add scenario-risk inputs and fixed immediate-deployment parameters required by refined strategy logic.
    rho_scen = np.array(bc.get("rho_scenarios", np.array(rho_hat).reshape(48, 1)), dtype=float)
    if rho_scen.ndim != 2 or rho_scen.shape[0] != 48:
        raise ValueError("rho_scenarios must have shape (48, S)")
    S = rho_scen.shape[1]

    p_s = np.array(bc.get("scenario_probabilities", np.full(S, 1.0 / S)), dtype=float)
    if p_s.shape != (S,):
        raise ValueError("scenario_probabilities must have shape (S,)")
    if np.any(p_s < 0):
        raise ValueError("scenario_probabilities must be nonnegative")
    p_sum = p_s.sum()
    if p_sum <= 0:
        raise ValueError("scenario_probabilities must sum to a positive value")
    p_s = p_s / p_sum

    beta = float(bc.get("beta", 0.95))
    lambda_rob = float(bc.get("lambda_rob", 0.0))
    if not (0 < beta < 1):
        raise ValueError("beta must be in (0, 1)")
    if lambda_rob < 0:
        raise ValueError("lambda_rob must be nonnegative")

    T, F, dt = 48, 10, 0.5
    t_idx, f_idx, s_idx = range(T), range(F), range(S)

    # [Change 1] Immediate-deployment settings from refined strategy logic.
    w_E = np.zeros(T, dtype=float)  # w_t^E = 0, forall t
    kappa = 2.0
    c_eff_deg = kappa * c_deg

    # [Change 1] Recommended buffered SOC margins and minimum headroom reserves.
    m_low = np.zeros(T, dtype=float)
    m_up = np.zeros(T, dtype=float)
    h = np.zeros(T, dtype=float)
    m_low[0:4] = 5.0
    m_up[0:4] = 5.0
    h[0:4] = 5.0
    m_low[4:8] = 2.5
    m_up[4:8] = 2.5
    h[4:8] = 2.5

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

    P_d = m.addVars(T,    lb=0, ub=P_d_max, name="P_d")
    P_c = m.addVars(T,    lb=0, ub=P_c_max, name="P_c")
    A   = m.addVars(T, F, lb=0, name="A")
    u   = m.addVars(T,    vtype=GRB.BINARY, name="u")
    E   = m.addVars(T,    lb=E_min, ub=E_max, name="E")

    # [Change 2] Add robust headroom reservation variables.
    H_plus  = m.addVars(T, lb=0, name="H_plus")
    H_minus = m.addVars(T, lb=0, name="H_minus")

    # [Change 2] Add scenario-profit and CVaR variables.
    Pi   = m.addVars(S, lb=-GRB.INFINITY, name="Pi")
    zeta = m.addVar(lb=-GRB.INFINITY, name="zeta")
    xi   = m.addVars(S, lb=0, name="xi")

    # =========================================================================
    # Part 3 — Constraints
    # =========================================================================

    # C1: Charge/discharge mutual exclusivity
    for t in t_idx:
        m.addConstr(P_d[t] <= P_d_max * u[t])
        m.addConstr(P_c[t] <= P_c_max * (1 - u[t]))

    # C2: Power bounds (enforced via variable lb/ub)

    # C3: Joint energy-FCAS power capacity with explicit robust headroom
    for t in t_idx:
        # [Change 3] Add explicit headroom reservation to discharge and charge coupling constraints.
        m.addConstr(P_d[t] + gp.quicksum(A[t, f] for f in F_RAISE) + H_plus[t] <= P_d_max)
        m.addConstr(P_c[t] + gp.quicksum(A[t, f] for f in F_LOWER) + H_minus[t] <= P_c_max)
        # [Change 3] Enforce minimum headroom reserve h_t on both sides.
        m.addConstr(H_plus[t] >= h[t])
        m.addConstr(H_minus[t] >= h[t])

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

    # C6: SOC bounds (enforced via variable lb/ub)

    # [Change 4] Add buffered early-horizon SOC operating bounds.
    for t in t_idx:
        m.addConstr(E[t] >= E_min + m_low[t])
        m.addConstr(E[t] <= E_max - m_up[t])

    # [Change 5] Add scenario profit definition constraints.
    Pi_A_expr = gp.quicksum(A[t, f] * float(alpha_hat[t, f]) * dt for t in t_idx for f in f_idx)
    C_deg_expr = gp.quicksum(c_eff_deg * (P_d[t] + P_c[t]) * dt for t in t_idx)

    for s in s_idx:
        Pi_E_s_expr = gp.quicksum(
            w_E[t] * (P_d[t] - P_c[t]) * dt * LF * float(rho_scen[t, s])
            for t in t_idx
        )
        m.addConstr(Pi[s] == Pi_E_s_expr + Pi_A_expr - C_deg_expr)

    # [Change 5] Add CVaR loss representation constraints.
    for s in s_idx:
        m.addConstr(xi[s] >= -Pi[s] - zeta)
        # xi[s] >= 0 enforced by variable lower bound

    # =========================================================================
    # Part 4 — Objective
    # =========================================================================
    # [Change 6] Replace deterministic objective with expected scenario profit minus CVaR downside-risk penalty.
    Exp_Pi = gp.quicksum(p_s[s] * Pi[s] for s in s_idx)
    CVaR_loss = zeta + (1.0 / (1.0 - beta)) * gp.quicksum(p_s[s] * xi[s] for s in s_idx)
    m.setObjective(Exp_Pi - lambda_rob * CVaR_loss, GRB.MAXIMIZE)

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

    # [Change 7] Extract new robust and risk variable values.
    H_plus_val  = np.array([H_plus[t].X for t in t_idx])
    H_minus_val = np.array([H_minus[t].X for t in t_idx])
    Pi_val      = np.array([Pi[s].X for s in s_idx])
    xi_val      = np.array([xi[s].X for s in s_idx])
    zeta_val    = float(zeta.X)

    # [Change 7] Update decomposition using refined strategy logic and immediate-deployment settings.
    Pi_E_s_val = np.array([
        sum(w_E[t] * (P_d_val[t] - P_c_val[t]) * dt * LF * rho_scen[t, s] for t in t_idx)
        for s in s_idx
    ])
    Pi_A_val = float(sum(A_val[t, f] * alpha_hat[t, f] * dt for t in t_idx for f in f_idx))
    C_deg_val = float(sum(c_eff_deg * (P_d_val[t] + P_c_val[t]) * dt for t in t_idx))
    Exp_Pi_val = float(np.dot(p_s, Pi_val))
    CVaR_loss_val = float(zeta_val + (1.0 / (1.0 - beta)) * np.dot(p_s, xi_val))

    print("=" * 60)
    print(f"  Status     : {m.Status}  |  Obj: ${m.ObjVal:,.2f}")
    print(f"  Exp_Pi: ${Exp_Pi_val:,.2f}  Pi_A: ${Pi_A_val:,.2f}  C_deg_eff: ${C_deg_val:,.2f}")
    print(f"  CVaR_loss: ${CVaR_loss_val:,.2f}  zeta: ${zeta_val:,.2f}")
    print(f"  Spot term disabled (w_E=0); mean scenario spot contribution: ${Pi_E_s_val.mean():,.2f}")
    print(f"  SOC  [{E_val.min():.1f}, {E_val.max():.1f}] MWh  |  Throughput: {(P_d_val + P_c_val).sum() * dt:.1f} MWh")
    print(f"  Headroom+ min/max: [{H_plus_val.min():.1f}, {H_plus_val.max():.1f}]  "
          f"Headroom- min/max: [{H_minus_val.min():.1f}, {H_minus_val.max():.1f}]")
    print("=" * 60)

    return {
        "status": m.Status,
        "objective": m.ObjVal,
        "P_d": P_d_val,
        "P_c": P_c_val,
        "A": A_val,
        "E": E_val,
        "u": u_val,
        "H_plus": H_plus_val,
        "H_minus": H_minus_val,
        "Pi": Pi_val,
        "xi": xi_val,
        "zeta": zeta_val,
        "scenario_probabilities": p_s,
        "beta": beta,
        "lambda_rob": lambda_rob,
        "w_E": w_E,
        "m_low": m_low,
        "m_up": m_up,
        "h": h,
        "c_eff_deg": c_eff_deg,
        "expected_profit": Exp_Pi_val,
        "cvar_loss": CVaR_loss_val,
        "fcas_revenue": Pi_A_val,
        "degradation_cost": C_deg_val,
        "scenario_spot_profit": Pi_E_s_val,
    }