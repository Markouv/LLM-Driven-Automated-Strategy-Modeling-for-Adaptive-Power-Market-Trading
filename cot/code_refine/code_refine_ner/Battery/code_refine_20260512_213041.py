import numpy as np
import gurobipy as gp
from gurobipy import GRB


def solve_bess_bidding(boundary_conditions: dict) -> dict:
    """Simplified BESS dual-market D-2 bidding MILP.
    Refined with robustified spot-price preprocessing, early-interval safety margins,
    SOC reserve-band slack penalties, and energy-risk exposure penalties.
    Decision variables: P_d[t], P_c[t], A[t,f], u[t], E[t], z[t], s_minus[t], s_plus[t].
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

    # [Change 1] Added refined-strategy parameters for robust spot preprocessing,
    # risk penalty, and SOC reserve-band penalty terms.
    b_rho        = bc["b_rho"]
    gamma_rho    = bc["gamma_rho"]
    sigma_rho    = bc["sigma_rho"]
    lambda_risk  = bc["lambda_risk"]
    r_minus      = bc["r_minus"]
    r_plus       = bc["r_plus"]
    lambda_soc   = bc["lambda_soc"]

    T, F, dt = 48, 10, 0.5
    t_idx, f_idx = range(T), range(F)

    # [Change 1] Robustified spot-price definition:
    # \tilde{\rho}_t = \gamma^\rho (\hat{\rho}_t + b^\rho)
    rho_tilde = np.array([gamma_rho * (float(rho_hat[t]) + b_rho) for t in t_idx])

    # FCAS response times tau_f [hours]
    TAU = {
        0: 1/3600, 1: 1/3600, 2: 6/3600, 3: 6/3600,
        4: 1/60,   5: 1/60,   6: 1/12,   7: 1/12,
        8: 1/12,   9: 1/12
    }
    F_RAISE = {0, 2, 4, 6, 8}
    F_LOWER = {1, 3, 5, 7, 9}

    # [Change 3] Early-interval power margins m_t^P:
    # t=1 -> 5 MW, t in {2,3,4} -> 3 MW, else 0.
    # Original code is 0-based indexed, so:
    # model t=1,2,3,4 corresponds to code t=0,1,2,3.
    m_power = {t: 0.0 for t in t_idx}
    m_power[0] = 5.0
    for t in [1, 2, 3]:
        m_power[t] = 3.0

    # [Change 4] Early-interval SOC margins m_t^E:
    # t in {1,2} -> 2 MWh, else 0.
    # 0-based mapping => code t=0,1.
    m_energy = {t: 0.0 for t in t_idx}
    for t in [0, 1]:
        m_energy[t] = 2.0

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

    # [Change 2] Added auxiliary variables for absolute energy-risk exposure
    # and SOC reserve-band slack penalties.
    z       = m.addVars(T, lb=0, name="z")
    s_minus = m.addVars(T, lb=0, name="s_minus")
    s_plus  = m.addVars(T, lb=0, name="s_plus")

    # =========================================================================
    # Part 3 — Constraints
    # =========================================================================

    # C1: Charge/discharge mutual exclusivity
    for t in t_idx:
        m.addConstr(P_d[t] <= P_d_max * u[t])
        m.addConstr(P_c[t] <= P_c_max * (1 - u[t]))

    # C2: Power bounds (enforced via variable lb/ub)

    # C3: Joint energy-FCAS power capacity (Trapezoid model) with early-interval power margin
    for t in t_idx:
        # [Change 3] Reduced usable headroom in early intervals by m_t^P.
        m.addConstr(P_d[t] + gp.quicksum(A[t, f] for f in F_RAISE) <= P_d_max - m_power[t])
        m.addConstr(P_c[t] + gp.quicksum(A[t, f] for f in F_LOWER) <= P_c_max - m_power[t])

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

    # [Change 4] C7: Early-interval startup SOC margin
    for t in t_idx:
        m.addConstr(E[t] >= E_min + m_energy[t])
        m.addConstr(E[t] <= E_max - m_energy[t])

    # [Change 5] C8: Interior SOC reserve band with penalised slack
    for t in t_idx:
        m.addConstr(E[t] + s_minus[t] >= E_min + r_minus)
        m.addConstr(E[t] - s_plus[t] <= E_max - r_plus)

    # [Change 6] C9: Energy-risk exposure linearisation
    for t in t_idx:
        exposure = sigma_rho * (P_d[t] - P_c[t]) * dt * LF
        m.addConstr(z[t] >= exposure)
        m.addConstr(z[t] >= -exposure)

    # =========================================================================
    # Part 4 — Objective
    # =========================================================================
    # [Change 7] Replaced raw spot-price energy revenue with robustified spot-price
    # term and added risk/slack penalty components.
    Pi_E_rob    = gp.quicksum((P_d[t] - P_c[t]) * dt * LF * float(rho_tilde[t]) for t in t_idx)
    Pi_A        = gp.quicksum(A[t, f] * float(alpha_hat[t, f]) * dt for t in t_idx for f in f_idx)
    C_deg_exp   = gp.quicksum(c_deg * (P_d[t] + P_c[t]) * dt for t in t_idx)
    C_risk      = gp.quicksum(lambda_risk * z[t] for t in t_idx)
    C_soc_slack = gp.quicksum(lambda_soc * (s_plus[t] + s_minus[t]) for t in t_idx)

    m.setObjective(Pi_E_rob + Pi_A - C_deg_exp - C_risk - C_soc_slack, GRB.MAXIMIZE)

    # =========================================================================
    # Part 5 — Solve
    # =========================================================================
    m.optimize()

    if m.Status not in (GRB.OPTIMAL, GRB.SUBOPTIMAL):
        return {"status": m.Status, "objective": None}

    # =========================================================================
    # Part 6 — Extract Results
    # =========================================================================
    P_d_val     = np.array([P_d[t].X for t in t_idx])
    P_c_val     = np.array([P_c[t].X for t in t_idx])
    A_val       = np.array([[A[t, f].X for f in f_idx] for t in t_idx])
    E_val       = np.array([E[t].X for t in t_idx])
    u_val       = np.array([u[t].X for t in t_idx])
    z_val       = np.array([z[t].X for t in t_idx])
    s_minus_val = np.array([s_minus[t].X for t in t_idx])
    s_plus_val  = np.array([s_plus[t].X for t in t_idx])

    # [Change 8] Added calculation of refined objective components using extracted values.
    Pi_E_rob_val    = float(sum((P_d_val[t] - P_c_val[t]) * dt * LF * rho_tilde[t] for t in t_idx))
    Pi_A_val        = float(sum(A_val[t, f] * alpha_hat[t, f] * dt for t in t_idx for f in f_idx))
    C_deg_val       = float(sum(c_deg * (P_d_val[t] + P_c_val[t]) * dt for t in t_idx))
    C_risk_val      = float(sum(lambda_risk * z_val[t] for t in t_idx))
    C_soc_slack_val = float(sum(lambda_soc * (s_plus_val[t] + s_minus_val[t]) for t in t_idx))

    print("=" * 60)
    print(f"  Status     : {m.Status}  |  Obj: ${m.ObjVal:,.2f}")
    print(
        f"  Pi_E_rob: ${Pi_E_rob_val:,.2f}  Pi_A: ${Pi_A_val:,.2f}  "
        f"C_deg: ${C_deg_val:,.2f}  C_risk: ${C_risk_val:,.2f}  "
        f"C_soc_slack: ${C_soc_slack_val:,.2f}"
    )
    print(
        f"  SOC  [{E_val.min():.1f}, {E_val.max():.1f}] MWh  |  "
        f"Throughput: {(P_d_val + P_c_val).sum() * dt:.1f} MWh"
    )
    print("=" * 60)

    return {
        "status":        m.Status,
        "objective":     m.ObjVal,
        "P_d":           P_d_val,
        "P_c":           P_c_val,
        "A":             A_val,
        "E":             E_val,
        "u":             u_val,
        "z":             z_val,
        "s_minus":       s_minus_val,
        "s_plus":        s_plus_val,
        "rho_tilde":     rho_tilde,
        "Pi_E_rob":      Pi_E_rob_val,
        "Pi_A":          Pi_A_val,
        "C_deg":         C_deg_val,
        "C_risk":        C_risk_val,
        "C_soc_slack":   C_soc_slack_val,
    }