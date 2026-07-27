import numpy as np
import gurobipy as gp
from gurobipy import GRB


def solve_bess_bidding(boundary_conditions: dict) -> dict:
    """Refined BESS dual-market D-2 bidding MILP.
    Adds net-power representation, buffered SOC bounds, explicit FCAS energy
    reservation, reliability-gated spot revenue, and switching penalties.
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

    # [Change 1] Added refined-strategy parameters required by the new model.
    P_0            = bc["P_0"]
    rho_bias       = bc["rho_bias"]
    gamma          = bc["gamma"]
    m_low          = bc["m_low"]
    m_high         = bc["m_high"]
    beta_raise     = bc["beta_raise"]
    beta_lower     = bc["beta_lower"]
    phi            = bc["phi"]
    lambda_sw      = bc["lambda_sw"]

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

    # [Change 2] Derived effective parameters from refined strategy logic.
    rho_eff = np.array([float(gamma[t]) * (float(rho_hat[t]) - float(rho_bias)) for t in t_idx])
    E_op_min = np.array([float(E_min) + float(m_low[t]) for t in t_idx])
    E_op_max = np.array([float(E_max) - float(m_high[t]) for t in t_idx])
    c_deg_eff = np.array([float(c_deg) + float(phi[t]) for t in t_idx])

    # =========================================================================
    # Part 2 — Variables
    # =========================================================================
    m = gp.Model("BESS_Refined")
    m.setParam("OutputFlag", 1)
    m.setParam("TimeLimit", 300)
    m.setParam("MIPGap", 0.0001)

    P_d = m.addVars(T,    lb=0, ub=P_d_max, name="P_d")
    P_c = m.addVars(T,    lb=0, ub=P_c_max, name="P_c")
    # [Change 3] Added net-power variable per refined formulation.
    P   = m.addVars(T,    lb=-P_c_max, ub=P_d_max, name="P")
    A   = m.addVars(T, F, lb=0, name="A")
    E   = m.addVars(T,    lb=-GRB.INFINITY, ub=GRB.INFINITY, name="E")
    # [Change 3] Added switching proxy and explicit reserve variables.
    dP      = m.addVars(T, lb=0, name="dP")
    R_raise = m.addVars(T, lb=0, name="R_raise")
    R_lower = m.addVars(T, lb=0, name="R_lower")

    # =========================================================================
    # Part 3 — Constraints
    # =========================================================================

    # [Change 4] Net-power representation and bounds replace mutual exclusivity.
    for t in t_idx:
        m.addConstr(P[t] == P_d[t] - P_c[t], name=f"net_power_def[{t}]")

    # C2: Power bounds (enforced via variable lb/ub)

    # C3: Joint energy-FCAS power capacity (Trapezoid model)
    for t in t_idx:
        m.addConstr(P_d[t] + gp.quicksum(A[t, f] for f in F_RAISE) <= P_d_max, name=f"joint_raise[{t}]")
        m.addConstr(P_c[t] + gp.quicksum(A[t, f] for f in F_LOWER) <= P_c_max, name=f"joint_lower[{t}]")

    # C4: FCAS enablement limits
    for t in t_idx:
        for f in F_RAISE:
            m.addConstr(A[t, f] <= UEL[f] - P_d[t], name=f"enable_raise[{t},{f}]")
        for f in F_LOWER:
            m.addConstr(A[t, f] <= P_c[t] - LEL[f], name=f"enable_lower[{t},{f}]")

    # C5: SOC dynamics
    for t in t_idx:
        E_prev = E_0 if t == 0 else E[t - 1]
        fcas_soc = gp.quicksum(A[t, f] * TAU[f] / eta_d for f in F_RAISE)
        m.addConstr(
            E[t] == E_prev + (eta_c * P_c[t] - P_d[t] / eta_d) * dt - fcas_soc,
            name=f"soc_dyn[{t}]"
        )

    # [Change 5] Buffered operating SOC bounds replace physical variable bounds.
    for t in t_idx:
        m.addConstr(E[t] >= E_op_min[t], name=f"soc_min_buffered[{t}]")
        m.addConstr(E[t] <= E_op_max[t], name=f"soc_max_buffered[{t}]")

    # [Change 6] Explicit FCAS energy reservation constraints and reserve-feasible SOC.
    for t in t_idx:
        m.addConstr(
            R_raise[t] >= gp.quicksum(beta_raise[f] * TAU[f] / eta_d * A[t, f] for f in F_RAISE),
            name=f"raise_reserve_def[{t}]"
        )
        m.addConstr(
            R_lower[t] >= gp.quicksum(beta_lower[f] * eta_c * TAU[f] * A[t, f] for f in F_LOWER),
            name=f"lower_reserve_def[{t}]"
        )
        m.addConstr(E[t] >= E_op_min[t] + R_raise[t], name=f"soc_raise_reserve[{t}]")
        m.addConstr(E[t] <= E_op_max[t] - R_lower[t], name=f"soc_lower_reserve[{t}]")

    # [Change 7] Switching-penalty linearization for absolute net-power changes.
    for t in t_idx:
        P_prev = P_0 if t == 0 else P[t - 1]
        m.addConstr(dP[t] >= P[t] - P_prev, name=f"dp_pos[{t}]")
        m.addConstr(dP[t] >= -(P[t] - P_prev), name=f"dp_neg[{t}]")

    # =========================================================================
    # Part 4 — Objective
    # =========================================================================
    # [Change 8] Robust objective with reliability-gated spot revenue,
    # effective degradation cost, and switching penalty.
    Pi_E = gp.quicksum((P_d[t] - P_c[t]) * dt * LF * float(rho_eff[t]) for t in t_idx)
    Pi_A = gp.quicksum(A[t, f] * float(alpha_hat[t, f]) * dt for t in t_idx for f in f_idx)
    C_deg_exp = gp.quicksum(c_deg_eff[t] * (P_d[t] + P_c[t]) * dt for t in t_idx)
    C_sw = gp.quicksum(float(lambda_sw) * dP[t] for t in t_idx)
    m.setObjective(Pi_E + Pi_A - C_deg_exp - C_sw, GRB.MAXIMIZE)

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
    # [Change 9] Extract newly introduced variables.
    P_val = np.array([P[t].X for t in t_idx])
    A_val = np.array([[A[t, f].X for f in f_idx] for t in t_idx])
    E_val = np.array([E[t].X for t in t_idx])
    dP_val = np.array([dP[t].X for t in t_idx])
    R_raise_val = np.array([R_raise[t].X for t in t_idx])
    R_lower_val = np.array([R_lower[t].X for t in t_idx])

    Pi_E_val = float(sum((P_d_val[t] - P_c_val[t]) * dt * LF * rho_eff[t] for t in t_idx))
    Pi_A_val = float(sum(A_val[t, f] * alpha_hat[t, f] * dt for t in t_idx for f in f_idx))
    C_deg_val = float(sum(c_deg_eff[t] * (P_d_val[t] + P_c_val[t]) * dt for t in t_idx))
    C_sw_val = float(sum(float(lambda_sw) * dP_val[t] for t in t_idx))

    print("=" * 60)
    print(f"  Status     : {m.Status}  |  Obj: ${m.ObjVal:,.2f}")
    print(f"  Pi_E: ${Pi_E_val:,.2f}  Pi_A: ${Pi_A_val:,.2f}  C_deg: ${C_deg_val:,.2f}  C_sw: ${C_sw_val:,.2f}")
    print(f"  SOC  [{E_val.min():.1f}, {E_val.max():.1f}] MWh  |  Throughput: {(P_d_val + P_c_val).sum() * dt:.1f} MWh")
    print("=" * 60)

    return {
        "status": m.Status,
        "objective": m.ObjVal,
        "P_d": P_d_val,
        "P_c": P_c_val,
        "P": P_val,
        "A": A_val,
        "E": E_val,
        "dP": dP_val,
        "R_raise": R_raise_val,
        "R_lower": R_lower_val,
    }