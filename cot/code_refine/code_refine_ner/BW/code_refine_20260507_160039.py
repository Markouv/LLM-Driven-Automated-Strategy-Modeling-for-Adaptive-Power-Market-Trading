import gurobipy as gp
import numpy as np
from gurobipy import GRB

def solve_joint_bidding_strategy(
    boundary_conditions: dict,
) -> dict:
    """
    Joint daily bidding optimisation for a portfolio of generating units.

    Shared price forecasts are applied to every unit in the portfolio, while
    all physical, cost and FCAS parameters are supplied in `unit_params[duid]`.
    The formulation is bid-based: the optimiser chooses band prices and band
    quantities, then forecast prices clear those bids via price-taker
    acceptance constraints before dispatched energy / FCAS quantities earn
    revenue in the objective.
    """
    P_E_hat = boundary_conditions["P_E_hat"]
    P_AS_hat = boundary_conditions["P_AS_hat"]
    unit_params = boundary_conditions["unit_params"]
    P_MPC = boundary_conditions["P_MPC"]
    P_MFP = boundary_conditions["P_MFP"]
    M_big = 1e6
    time_limit = 300.0
    mip_gap = 1e-4
    cost_pwl_segments = 12
    T = 48
    P = 10
    Q_bands = 10
    F = 10
    dt = 0.5
    F_raise = [0, 2, 4, 6, 8]
    F_lower = [1, 3, 5, 7, 9]

    # [Change 1] Add refined strategy inputs with defaults for scenario-based optimisation and forecast preprocessing.
    P_E_raw = np.asarray(boundary_conditions.get("P_E_raw", P_E_hat), dtype=float)
    bias_t = np.asarray(boundary_conditions.get("bias_t", np.zeros(T)), dtype=float)
    margin_t = np.asarray(boundary_conditions.get("margin_t", np.zeros(T)), dtype=float)
    P_E_tilde = P_E_raw - bias_t - margin_t

    P_E_scenarios_in = boundary_conditions.get("P_E_scenarios", None)
    if P_E_scenarios_in is None:
        P_E_scenarios = P_E_tilde.reshape(T, 1)
    else:
        P_E_scenarios = np.asarray(P_E_scenarios_in, dtype=float)

    if P_E_scenarios.ndim != 2:
        raise ValueError("P_E_scenarios must be a 2D array with shape (48, S)")
    if P_E_scenarios.shape[0] != T:
        raise ValueError("P_E_scenarios must have shape (48, S)")
    S = P_E_scenarios.shape[1]

    pi_s = np.asarray(boundary_conditions.get("pi_s", np.full(S, 1.0 / S)), dtype=float)
    if pi_s.shape != (S,):
        raise ValueError(f"pi_s must be shape ({S},)")
    if np.any(pi_s < 0.0):
        raise ValueError("pi_s must be nonnegative")
    if not np.isclose(pi_s.sum(), 1.0, atol=1e-8):
        raise ValueError("pi_s must sum to 1")

    lambda_risk = float(boundary_conditions.get("lambda_risk", 0.0))
    beta = float(boundary_conditions.get("beta", 0.95))
    delta_p_min = float(boundary_conditions.get("delta_p_min", 0.0))
    lambda_mono = float(boundary_conditions.get("lambda_mono", 0.0))
    lambda_band = float(boundary_conditions.get("lambda_band", 0.0))
    rho_up = float(boundary_conditions.get("rho_up", 0.0))
    rho_dn = float(boundary_conditions.get("rho_dn", 0.0))
    epsilon = float(boundary_conditions.get("epsilon", 1e-6))
    lambda_en = float(boundary_conditions.get("lambda_en", 0.0))
    gamma_p = np.asarray(boundary_conditions.get("gamma_p", np.zeros(P)), dtype=float)
    m_band = np.asarray(boundary_conditions.get("m_band", np.zeros(P)), dtype=float)

    if gamma_p.shape != (P,):
        raise ValueError(f"gamma_p must be shape ({P},)")
    if m_band.shape != (P,):
        raise ValueError(f"m_band must be shape ({P},)")
    if not (0.0 < beta < 1.0):
        raise ValueError("beta must be in (0, 1)")
    if not (0.0 <= rho_up < 1.0):
        raise ValueError("rho_up must be in [0, 1)")
    if not (0.0 <= rho_dn < 1.0):
        raise ValueError("rho_dn must be in [0, 1)")
    if epsilon <= 0.0:
        raise ValueError("epsilon must be > 0")

    if cost_pwl_segments < 1:
        raise ValueError("cost_pwl_segments must be at least 1")
    if P_E_hat.shape != (T,):
        raise ValueError("P_E_hat must be shape (48,)")
    if P_AS_hat.shape != (T, F):
        raise ValueError("P_AS_hat must be shape (48, 10)")
    if P_E_raw.shape != (T,):
        raise ValueError("P_E_raw must be shape (48,)")
    if bias_t.shape != (T,):
        raise ValueError("bias_t must be shape (48,)")
    if margin_t.shape != (T,):
        raise ValueError("margin_t must be shape (48,)")

    unit_ids = list(unit_params.keys())
    if not unit_ids:
        raise ValueError("unit_params must contain at least one unit")

    def scalar_map(key):
        return {uid: float(unit_params[uid][key]) for uid in unit_ids}

    def vector_map(key):
        out = {}
        for uid in unit_ids:
            arr = np.asarray(unit_params[uid][key], dtype=float)
            if arr.shape != (F,):
                raise ValueError(f"{key} for {uid} must be shape ({F},)")
            out[uid] = arr
        return out

    Q_E_max = scalar_map("Q_E_max")
    Q_E_min = scalar_map("Q_E_min")
    R_up = scalar_map("R_up")
    R_dn = scalar_map("R_dn")
    LF = scalar_map("LF")
    c_fuel = scalar_map("c_fuel")
    c_VOC = scalar_map("c_VOC")
    e_heat = scalar_map("e_heat")
    e_heat_a = scalar_map("e_heat_a")
    e_heat_b = scalar_map("e_heat_b")
    e_heat_c = scalar_map("e_heat_c")
    C_hot = scalar_map("C_hot")
    C_warm = scalar_map("C_warm")
    C_cold = scalar_map("C_cold")
    MUT = {uid: int(unit_params[uid]["MUT"]) for uid in unit_ids}
    MDT = {uid: int(unit_params[uid]["MDT"]) for uid in unit_ids}
    R_f_max = vector_map("R_f_max")
    Q_en_max = vector_map("Q_en_max")
    Q_en_min = vector_map("Q_en_min")
    tau_f = vector_map("tau_f")

    # [Change 3] Apply ramp derating factors to energy ramp limits per refined constraints (C15)-(C16).
    ramp_up_interval = {uid: (1.0 - rho_up) * R_up[uid] * 30.0 for uid in unit_ids}
    ramp_dn_interval = {uid: (1.0 - rho_dn) * R_dn[uid] * 30.0 for uid in unit_ids}
    ramp_cap_raise = {uid: np.array([R_up[uid] * tau_f[uid][f] for f in range(F)]) for uid in unit_ids}
    ramp_cap_lower = {uid: np.array([R_dn[uid] * tau_f[uid][f] for f in range(F)]) for uid in unit_ids}

    C_SU_hot = {uid: C_hot[uid] * Q_E_max[uid] for uid in unit_ids}
    C_SU_warm = {uid: C_warm[uid] * Q_E_max[uid] for uid in unit_ids}
    C_SU_cold = {uid: C_cold[uid] * Q_E_max[uid] for uid in unit_ids}
    C_SU = {uid: C_SU_hot[uid] for uid in unit_ids}

    def interval_variable_cost_exact(uid: str, q: float) -> float:
        return dt * (
            (c_fuel[uid] / LF[uid]) * (
                e_heat_a[uid] * q +
                e_heat_b[uid] * q * q +
                e_heat_c[uid] * q * q * q
            ) +
            c_VOC[uid] * q
        )

    cost_breakpoints_x = {
        uid: np.linspace(0.0, Q_E_max[uid], cost_pwl_segments + 1).tolist()
        for uid in unit_ids
    }
    cost_breakpoints_y = {
        uid: [interval_variable_cost_exact(uid, float(x)) for x in cost_breakpoints_x[uid]]
        for uid in unit_ids
    }

    model = gp.Model("NEM_Joint_Bidding_Portfolio")
    model.setParam("TimeLimit", time_limit)
    model.setParam("MIPGap", mip_gap)
    model.setParam("OutputFlag", 1)

    T_idx = range(T)
    P_idx = range(P)
    Q_idx = range(Q_bands)
    F_idx = range(F)
    S_idx = range(S)

    max_q_e = max(Q_E_max.values())
    max_r_f = max(float(np.max(R_f_max[uid])) for uid in unit_ids)
    max_lf = max(LF.values())

    p_load = model.addVars(unit_ids, P_idx, lb=0.0, ub=P_MPC * max_lf, vtype=GRB.CONTINUOUS, name="p_load")
    p_off = model.addVars(unit_ids, P_idx, lb=P_MFP * max_lf, ub=-1e-6, vtype=GRB.CONTINUOUS, name="p_off")
    p_AS = model.addVars(unit_ids, Q_idx, F_idx, lb=0.0, ub=P_MPC, vtype=GRB.CONTINUOUS, name="p_AS")
    delta_load = model.addVars(unit_ids, P_idx, vtype=GRB.BINARY, name="delta_load")
    delta_off = model.addVars(unit_ids, P_idx, vtype=GRB.BINARY, name="delta_off")
    # [Change 2] Acceptance variables become scenario-indexed.
    accept_load = model.addVars(unit_ids, T_idx, P_idx, S_idx, vtype=GRB.BINARY, name="accept_load")
    accept_off = model.addVars(unit_ids, T_idx, P_idx, S_idx, vtype=GRB.BINARY, name="accept_off")
    accept_as = model.addVars(unit_ids, T_idx, Q_idx, F_idx, S_idx, vtype=GRB.BINARY, name="accept_as")

    # [Change 2] Scenario-indexed realised dispatch variables.
    Q_self = model.addVars(unit_ids, T_idx, S_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_self")
    # [Change 4] Submitted bid quantities are now non-anticipative and common across scenarios.
    q_load_bid = model.addVars(unit_ids, T_idx, P_idx, lb=0.0, ub=max_q_e, vtype=GRB.INTEGER, name="q_load_bid")
    q_off_bid = model.addVars(unit_ids, T_idx, P_idx, lb=0.0, ub=max_q_e, vtype=GRB.INTEGER, name="q_off_bid")
    q_AS_bid = model.addVars(unit_ids, T_idx, Q_idx, F_idx, lb=0.0, ub=max_q_e, vtype=GRB.INTEGER, name="q_AS_bid")
    # [Change 2] Cleared quantities become scenario-indexed.
    q_load = model.addVars(unit_ids, T_idx, P_idx, S_idx, lb=0.0, ub=max_q_e, vtype=GRB.INTEGER, name="q_load")
    q_off = model.addVars(unit_ids, T_idx, P_idx, S_idx, lb=0.0, ub=max_q_e, vtype=GRB.INTEGER, name="q_off")
    q_AS = model.addVars(unit_ids, T_idx, Q_idx, F_idx, S_idx, lb=0.0, ub=max_q_e, vtype=GRB.INTEGER, name="q_AS")
    u = model.addVars(unit_ids, T_idx, vtype=GRB.BINARY, name="u")
    v = model.addVars(unit_ids, T_idx, vtype=GRB.BINARY, name="v")
    w = model.addVars(unit_ids, T_idx, vtype=GRB.BINARY, name="w")

    Q_load_t = model.addVars(unit_ids, T_idx, S_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_load_t")
    Q_off_t = model.addVars(unit_ids, T_idx, S_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_off_t")
    Q_E_t = model.addVars(unit_ids, T_idx, S_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_E_t")
    var_cost_t = model.addVars(unit_ids, T_idx, S_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="var_cost_t")
    Q_AS_tf = model.addVars(unit_ids, T_idx, F_idx, S_idx, lb=0.0, ub=max_r_f, vtype=GRB.CONTINUOUS, name="Q_AS_tf")

    # [Change 2] Add refined auxiliary variables for monotonicity slack, FCAS derating/slack, and CVaR.
    s_mono = model.addVars(unit_ids, range(P - 1), lb=0.0, vtype=GRB.CONTINUOUS, name="s_mono")
    r_tf = model.addVars(unit_ids, T_idx, F_idx, S_idx, lb=0.0, ub=1.0, vtype=GRB.CONTINUOUS, name="r_tf")
    s_minus = model.addVars(unit_ids, T_idx, F_idx, S_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="s_minus")
    s_plus = model.addVars(unit_ids, T_idx, F_idx, S_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="s_plus")
    eta = model.addVar(lb=-GRB.INFINITY, vtype=GRB.CONTINUOUS, name="eta")
    xi = model.addVars(S_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="xi")
    profit_s = model.addVars(S_idx, lb=-GRB.INFINITY, vtype=GRB.CONTINUOUS, name="profit_s")
    loss_s = model.addVars(S_idx, lb=-GRB.INFINITY, vtype=GRB.CONTINUOUS, name="loss_s")

    for uid in unit_ids:
        c_mc_min = (
            (c_fuel[uid] / LF[uid]) *
            (e_heat_a[uid] + 2 * e_heat_b[uid] * Q_E_min[uid] + 3 * e_heat_c[uid] * Q_E_min[uid] ** 2) +
            c_VOC[uid]
        )

        for p in P_idx:
            model.addConstr(delta_load[uid, p] + delta_off[uid, p] <= 1, name=f"C1_band_excl_{uid}_p{p}")
        model.addConstr(
            gp.quicksum(delta_load[uid, p] for p in P_idx) +
            gp.quicksum(delta_off[uid, p] for p in P_idx) <= 10,
            name=f"C2_shared_band_limit_{uid}",
        )

        for t in T_idx:
            for s in S_idx:
                model.addConstr(Q_self[uid, t, s] >= Q_E_min[uid] * u[uid, t], name=f"C4a_self_lb_{uid}_t{t}_s{s}")
                model.addConstr(Q_self[uid, t, s] <= Q_E_max[uid] * u[uid, t], name=f"C4b_self_ub_{uid}_t{t}_s{s}")
                model.addConstr(
                    Q_load_t[uid, t, s] == gp.quicksum(q_load[uid, t, p, s] for p in P_idx),
                    name=f"C5a_Qload_{uid}_t{t}_s{s}",
                )
                model.addConstr(
                    Q_off_t[uid, t, s] == gp.quicksum(q_off[uid, t, p, s] for p in P_idx),
                    name=f"C5b_Qoff_{uid}_t{t}_s{s}",
                )
                model.addConstr(
                    Q_E_t[uid, t, s] == Q_load_t[uid, t, s] + Q_off_t[uid, t, s],
                    name=f"C5c_QE_{uid}_t{t}_s{s}",
                )
                model.addConstr(Q_E_t[uid, t, s] >= Q_E_min[uid] * u[uid, t], name=f"C6a_QE_lb_{uid}_t{t}_s{s}")
                model.addConstr(Q_E_t[uid, t, s] <= Q_E_max[uid] * u[uid, t], name=f"C6b_QE_ub_{uid}_t{t}_s{s}")
                model.addGenConstrPWL(
                    Q_E_t[uid, t, s],
                    var_cost_t[uid, t, s],
                    cost_breakpoints_x[uid],
                    cost_breakpoints_y[uid],
                    name=f"C6c_var_cost_pwl_{uid}_t{t}_s{s}",
                )
                model.addConstr(Q_load_t[uid, t, s] <= Q_E_max[uid] - Q_self[uid, t, s], name=f"C7_load_ub_{uid}_t{t}_s{s}")
                model.addConstr(Q_off_t[uid, t, s] == Q_self[uid, t, s], name=f"C8_offload_eq_self_{uid}_t{t}_s{s}")

                for p in P_idx:
                    # [Change 4] Cleared quantity is limited by submitted quantity as well as activation and acceptance.
                    model.addConstr(
                        q_load[uid, t, p, s] <= q_load_bid[uid, t, p],
                        name=f"C3a_load_bidcap_{uid}_t{t}_p{p}_s{s}",
                    )
                    model.addConstr(
                        q_load_bid[uid, t, p] <= Q_E_max[uid] * delta_load[uid, p],
                        name=f"C3a_load_submit_{uid}_t{t}_p{p}",
                    )
                    model.addConstr(
                        q_load[uid, t, p, s] <= Q_E_max[uid] * delta_load[uid, p],
                        name=f"C3a_load_assign_{uid}_t{t}_p{p}_s{s}",
                    )
                    model.addConstr(
                        q_load[uid, t, p, s] <= Q_E_max[uid] * accept_load[uid, t, p, s],
                        name=f"C3a_load_accept_{uid}_t{t}_p{p}_s{s}",
                    )
                    model.addConstr(
                        q_off[uid, t, p, s] <= q_off_bid[uid, t, p],
                        name=f"C3b_off_bidcap_{uid}_t{t}_p{p}_s{s}",
                    )
                    model.addConstr(
                        q_off_bid[uid, t, p] <= Q_E_max[uid] * delta_off[uid, p],
                        name=f"C3b_off_submit_{uid}_t{t}_p{p}",
                    )
                    model.addConstr(
                        q_off[uid, t, p, s] <= Q_E_max[uid] * delta_off[uid, p],
                        name=f"C3b_off_assign_{uid}_t{t}_p{p}_s{s}",
                    )
                    model.addConstr(
                        q_off[uid, t, p, s] <= Q_E_max[uid] * accept_off[uid, t, p, s],
                        name=f"C3b_off_accept_{uid}_t{t}_p{p}_s{s}",
                    )
                    model.addConstr(
                        p_load[uid, p] <= (P_E_scenarios[t, s] - m_band[p]) * LF[uid] + M_big * (1 - accept_load[uid, t, p, s]),
                        name=f"C3c_load_price_clear_{uid}_t{t}_p{p}_s{s}",
                    )
                    model.addConstr(
                        p_off[uid, p] <= P_E_scenarios[t, s] * LF[uid] + M_big * (1 - accept_off[uid, t, p, s]),
                        name=f"C3d_off_price_clear_{uid}_t{t}_p{p}_s{s}",
                    )

                for f in F_idx:
                    model.addConstr(
                        Q_AS_tf[uid, t, f, s] == gp.quicksum(q_AS[uid, t, q, f, s] for q in Q_idx),
                        name=f"C5d_QAS_def_{uid}_t{t}_f{f}_s{s}",
                    )
                    model.addConstr(
                        Q_AS_tf[uid, t, f, s] <= R_f_max[uid][f] * u[uid, t],
                        name=f"C21_AS_cap_{uid}_t{t}_f{f}_s{s}",
                    )
                    # [Change 5] Continuous FCAS derating and soft enablement envelope replace binary gating.
                    model.addConstr(
                        Q_AS_tf[uid, t, f, s] <= R_f_max[uid][f] * r_tf[uid, t, f, s],
                        name=f"C22a_AS_r_{uid}_t{t}_f{f}_s{s}",
                    )
                    denom = Q_en_max[uid][f] - Q_en_min[uid][f] + epsilon
                    model.addConstr(
                        r_tf[uid, t, f, s] <= (Q_E_t[uid, t, s] - Q_en_min[uid][f]) / denom + s_minus[uid, t, f, s],
                        name=f"C22b_en_lb_{uid}_t{t}_f{f}_s{s}",
                    )
                    model.addConstr(
                        r_tf[uid, t, f, s] <= (Q_en_max[uid][f] - Q_E_t[uid, t, s]) / denom + s_plus[uid, t, f, s],
                        name=f"C22c_en_ub_{uid}_t{t}_f{f}_s{s}",
                    )
                    for q in Q_idx:
                        model.addConstr(
                            q_AS[uid, t, q, f, s] <= q_AS_bid[uid, t, q, f],
                            name=f"C5e_AS_bidcap_{uid}_t{t}_q{q}_f{f}_s{s}",
                        )
                        model.addConstr(
                            q_AS_bid[uid, t, q, f] <= Q_E_max[uid],
                            name=f"C5e_AS_submit_{uid}_t{t}_q{q}_f{f}",
                        )
                        model.addConstr(
                            q_AS[uid, t, q, f, s] <= Q_E_max[uid] * accept_as[uid, t, q, f, s],
                            name=f"C5e_AS_accept_{uid}_t{t}_q{q}_f{f}_s{s}",
                        )
                        model.addConstr(
                            p_AS[uid, q, f] <= P_AS_hat[t, f] + M_big * (1 - accept_as[uid, t, q, f, s]),
                            name=f"C5f_AS_price_clear_{uid}_t{t}_q{q}_f{f}_s{s}",
                        )

                for f in F_raise:
                    model.addConstr(
                        Q_AS_tf[uid, t, f, s] <= ramp_cap_raise[uid][f],
                        name=f"C23_raise_ramp_{uid}_t{t}_f{f}_s{s}",
                    )
                for f in F_lower:
                    model.addConstr(
                        Q_AS_tf[uid, t, f, s] <= ramp_cap_lower[uid][f],
                        name=f"C23_lower_ramp_{uid}_t{t}_f{f}_s{s}",
                    )

                model.addConstr(
                    Q_E_t[uid, t, s] + gp.quicksum(Q_AS_tf[uid, t, f, s] for f in F_raise)
                    <= Q_E_max[uid] * u[uid, t],
                    name=f"C24_raise_coopt_{uid}_t{t}_s{s}",
                )
                model.addConstr(
                    Q_E_t[uid, t, s] - gp.quicksum(Q_AS_tf[uid, t, f, s] for f in F_lower)
                    >= Q_E_min[uid] * u[uid, t],
                    name=f"C25_lower_coopt_{uid}_t{t}_s{s}",
                )

        for p in range(P - 1):
            # [Change 6] Add minimum spread with slack for load-up monotonicity.
            model.addConstr(
                p_load[uid, p + 1] >= p_load[uid, p] + delta_p_min - s_mono[uid, p],
                name=f"C11_load_mono_{uid}_p{p}",
            )
            model.addConstr(p_off[uid, p + 1] >= p_off[uid, p], name=f"C12_off_mono_{uid}_p{p}")
        for p in P_idx:
            model.addConstr(
                p_load[uid, p] <= P_MPC * LF[uid] * delta_load[uid, p],
                name=f"C11b_load_zero_{uid}_p{p}",
            )
            model.addConstr(
                p_load[uid, p] >= (c_mc_min + gamma_p[p]) * LF[uid] * delta_load[uid, p],
                name=f"C13_load_floor_{uid}_p{p}",
            )
        for q in range(Q_bands - 1):
            for f in F_idx:
                model.addConstr(
                    p_AS[uid, q + 1, f] >= p_AS[uid, q, f],
                    name=f"C19_AS_mono_{uid}_q{q}_f{f}",
                )

        for t in range(1, T):
            for s in S_idx:
                model.addConstr(
                    Q_E_t[uid, t, s] - Q_E_t[uid, t - 1, s] <= ramp_up_interval[uid],
                    name=f"C15_ramp_up_{uid}_t{t}_s{s}",
                )
                model.addConstr(
                    Q_E_t[uid, t - 1, s] - Q_E_t[uid, t, s] <= ramp_dn_interval[uid],
                    name=f"C16_ramp_dn_{uid}_t{t}_s{s}",
                )

        for t in T_idx:
            u_prev = u[uid, t - 1] if t > 0 else 1
            model.addConstr(v[uid, t] - w[uid, t] == u[uid, t] - u_prev, name=f"C26a_commit_{uid}_t{t}")
            model.addConstr(v[uid, t] + w[uid, t] <= 1, name=f"C26b_commit_{uid}_t{t}")

            lo_mut = max(0, t - MUT[uid] + 1)
            lo_mdt = max(0, t - MDT[uid] + 1)
            model.addConstr(
                gp.quicksum(v[uid, s_] for s_ in range(lo_mut, t + 1)) <= u[uid, t],
                name=f"C27_MUT_{uid}_t{t}",
            )
            model.addConstr(
                gp.quicksum(w[uid, s_] for s_ in range(lo_mdt, t + 1)) <= 1 - u[uid, t],
                name=f"C28_MDT_{uid}_t{t}",
            )

    # [Change 7] Build scenario profit, loss, and CVaR auxiliary constraints.
    for s in S_idx:
        spot_rev_s = gp.quicksum(
            dt * P_E_scenarios[t, s] * LF[uid] * Q_E_t[uid, t, s]
            for uid in unit_ids for t in T_idx
        )
        fcas_rev_s = gp.quicksum(
            dt * P_AS_hat[t, f] * Q_AS_tf[uid, t, f, s]
            for uid in unit_ids for t in T_idx for f in F_idx
        )
        var_cost_s = gp.quicksum(var_cost_t[uid, t, s] for uid in unit_ids for t in T_idx)
        startup_cost_expr_s = gp.quicksum(C_SU[uid] * v[uid, t] for uid in unit_ids for t in T_idx)
        model.addConstr(
            profit_s[s] == spot_rev_s + fcas_rev_s - var_cost_s - startup_cost_expr_s,
            name=f"C_profit_def_s{s}",
        )
        model.addConstr(loss_s[s] == -profit_s[s], name=f"C_loss_def_s{s}")
        model.addConstr(xi[s] >= loss_s[s] - eta, name=f"C_cvar_xi_s{s}")

    expected_profit = gp.quicksum(pi_s[s] * profit_s[s] for s in S_idx)
    cvar_expr = eta + (1.0 / (1.0 - beta)) * gp.quicksum(pi_s[s] * xi[s] for s in S_idx)
    mono_penalty = lambda_mono * gp.quicksum(s_mono[uid, p] for uid in unit_ids for p in range(P - 1))
    band_penalty = lambda_band * gp.quicksum(delta_load[uid, p] for uid in unit_ids for p in P_idx)
    envelope_penalty = lambda_en * gp.quicksum(
        s_minus[uid, t, f, s] + s_plus[uid, t, f, s]
        for uid in unit_ids for t in T_idx for f in F_idx for s in S_idx
    )
    model.setObjective(
        expected_profit
        - lambda_risk * cvar_expr
        - mono_penalty
        - band_penalty
        - envelope_penalty,
        GRB.MAXIMIZE,
    )
    model.optimize()

    results = {"status": model.Status, "unit_ids": unit_ids}
    if model.Status not in (GRB.OPTIMAL, GRB.TIME_LIMIT):
        print(f"[WARNING] Model status: {model.Status}. No feasible solution found.")
        return results

    portfolio_q_e = np.zeros((T, S))
    portfolio_q_self = np.zeros((T, S))
    portfolio_q_load = np.zeros((T, S))
    portfolio_q_off = np.zeros((T, S))
    portfolio_q_as = np.zeros((T, F, S))
    portfolio_u = np.zeros(T)
    portfolio_v = np.zeros(T)
    portfolio_w = np.zeros(T)
    units_out = {}
    total_spot = np.zeros(S)
    total_offload = np.zeros(S)
    total_fcas = np.zeros(S)
    total_var = np.zeros(S)
    total_var_exact = np.zeros(S)
    total_startup = 0.0

    for uid in unit_ids:
        unit = {}
        unit["metadata"] = unit_params[uid].get("metadata", {})
        unit["Q_E"] = np.array([[Q_E_t[uid, t, s].X for s in S_idx] for t in T_idx])
        unit["Q_self"] = np.array([[Q_self[uid, t, s].X for s in S_idx] for t in T_idx])
        unit["Q_load"] = np.array([[Q_load_t[uid, t, s].X for s in S_idx] for t in T_idx])
        unit["Q_off"] = np.array([[Q_off_t[uid, t, s].X for s in S_idx] for t in T_idx])
        unit["u"] = np.array([u[uid, t].X for t in T_idx])
        unit["v"] = np.array([v[uid, t].X for t in T_idx])
        unit["w"] = np.array([w[uid, t].X for t in T_idx])
        unit["Q_AS"] = np.array([[[Q_AS_tf[uid, t, f, s].X for s in S_idx] for f in F_idx] for t in T_idx])
        unit["q_load_bid"] = np.array([[q_load_bid[uid, t, p].X for p in P_idx] for t in T_idx])
        unit["q_off_bid"] = np.array([[q_off_bid[uid, t, p].X for p in P_idx] for t in T_idx])
        unit["q_AS_bid"] = np.array([[[q_AS_bid[uid, t, q, f].X for f in F_idx] for q in Q_idx] for t in T_idx])
        unit["q_load"] = np.array([[[q_load[uid, t, p, s].X for s in S_idx] for p in P_idx] for t in T_idx])
        unit["q_off"] = np.array([[[q_off[uid, t, p, s].X for s in S_idx] for p in P_idx] for t in T_idx])
        unit["q_AS"] = np.array([[[[q_AS[uid, t, q, f, s].X for s in S_idx] for f in F_idx] for q in Q_idx] for t in T_idx])

        p_load_vals = np.array([p_load[uid, p].X for p in P_idx])
        p_off_vals = np.array([p_off[uid, p].X for p in P_idx])
        delta_load_vals = np.array([delta_load[uid, p].X for p in P_idx])
        delta_off_vals = np.array([delta_off[uid, p].X for p in P_idx])
        p_as_vals = np.array([[p_AS[uid, q, f].X for f in F_idx] for q in Q_idx])
        s_mono_vals = np.array([s_mono[uid, p].X for p in range(P - 1)])

        unit["p_load"] = np.where(delta_load_vals > 0.5, p_load_vals, np.nan)
        unit["p_off"] = np.where(delta_off_vals > 0.5, p_off_vals, np.nan)
        unit["delta_load"] = delta_load_vals
        unit["delta_off"] = delta_off_vals
        unit["p_AS"] = p_as_vals
        unit["s_mono"] = s_mono_vals
        unit["r_tf"] = np.array([[[r_tf[uid, t, f, s].X for s in S_idx] for f in F_idx] for t in T_idx])
        unit["s_minus"] = np.array([[[s_minus[uid, t, f, s].X for s in S_idx] for f in F_idx] for t in T_idx])
        unit["s_plus"] = np.array([[[s_plus[uid, t, f, s].X for s in S_idx] for f in F_idx] for t in T_idx])

        unit_spot = np.array([
            dt * float(sum(P_E_scenarios[t, s] * LF[uid] * unit["Q_E"][t, s] for t in T_idx))
            for s in S_idx
        ])
        unit_offload = np.array([
            dt * float(
                sum(
                    p_off_vals[p] * unit["Q_off"][t, s]
                    for t in T_idx for p in P_idx
                    if delta_off_vals[p] > 0.5
                )
            )
            for s in S_idx
        ])
        unit_fcas = np.array([
            dt * float(sum(P_AS_hat[t, f] * unit["Q_AS"][t, f, s] for t in T_idx for f in F_idx))
            for s in S_idx
        ])
        unit_var = np.array([float(sum(var_cost_t[uid, t, s].X for t in T_idx)) for s in S_idx])
        unit_var_exact = np.array([
            float(sum(interval_variable_cost_exact(uid, unit["Q_E"][t, s]) for t in T_idx))
            for s in S_idx
        ])
        unit_startup = float(sum(C_SU[uid] * unit["v"][t] for t in T_idx))

        unit["spot_revenue_s"] = unit_spot
        unit["offload_cost_s"] = unit_offload
        unit["fcas_revenue_s"] = unit_fcas
        unit["variable_cost_s"] = unit_var
        unit["variable_cost_exact_s"] = unit_var_exact
        unit["variable_cost_pwl_error_s"] = unit_var - unit_var_exact
        unit["startup_cost"] = unit_startup
        unit["n_starts"] = int(round(unit["v"].sum()))
        unit["profit_from_components_s"] = unit_spot + unit_fcas - unit_var - unit_startup
        unit["expected_profit_from_components"] = float(np.dot(pi_s, unit["profit_from_components_s"]))

        units_out[uid] = unit
        portfolio_q_e += unit["Q_E"]
        portfolio_q_self += unit["Q_self"]
        portfolio_q_load += unit["Q_load"]
        portfolio_q_off += unit["Q_off"]
        portfolio_q_as += unit["Q_AS"]
        portfolio_u += unit["u"]
        portfolio_v += unit["v"]
        portfolio_w += unit["w"]

        total_spot += unit_spot
        total_offload += unit_offload
        total_fcas += unit_fcas
        total_var += unit_var
        total_var_exact += unit_var_exact
        total_startup += unit_startup

    scenario_profit_vals = np.array([profit_s[s].X for s in S_idx])
    scenario_loss_vals = np.array([loss_s[s].X for s in S_idx])
    xi_vals = np.array([xi[s].X for s in S_idx])
    eta_val = eta.X
    cvar_val = eta_val + (1.0 / (1.0 - beta)) * float(np.dot(pi_s, xi_vals))

    portfolio = {
        "objective": model.ObjVal,
        "P_E_tilde": P_E_tilde,
        "P_E_scenarios": P_E_scenarios,
        "pi_s": pi_s,
        "Q_E": portfolio_q_e,
        "Q_self": portfolio_q_self,
        "Q_load": portfolio_q_load,
        "Q_off": portfolio_q_off,
        "Q_AS": portfolio_q_as,
        "u": portfolio_u,
        "v": portfolio_v,
        "w": portfolio_w,
        "spot_revenue_s": total_spot,
        "offload_cost_s": total_offload,
        "fcas_revenue_s": total_fcas,
        "variable_cost_s": total_var,
        "variable_cost_exact_s": total_var_exact,
        "variable_cost_pwl_error_s": total_var - total_var_exact,
        "startup_cost": total_startup,
        "n_starts": int(round(portfolio_v.sum())),
        "profit_from_components_s": total_spot + total_fcas - total_var - total_startup,
        "expected_profit_from_components": float(np.dot(pi_s, total_spot + total_fcas - total_var - total_startup)),
        "scenario_profit": scenario_profit_vals,
        "scenario_loss": scenario_loss_vals,
        "eta": eta_val,
        "xi": xi_vals,
        "cvar_beta": cvar_val,
        "lambda_risk": lambda_risk,
        "beta": beta,
        "lambda_mono": lambda_mono,
        "lambda_band": lambda_band,
        "lambda_en": lambda_en,
    }

    results.update(portfolio)
    results["units"] = units_out

    print("=" * 60)
    print("  Bayswater Portfolio Optimisation — Summary")
    print("=" * 60)
    print(f"  Solver status       : {model.Status}")
    print(f"  Total objective     : ${results['objective']:,.2f}")
    print(f"  Expected profit     : ${results['expected_profit_from_components']:,.2f}")
    print(f"  CVaR(beta={beta:.2f})   : ${results['cvar_beta']:,.2f}")
    print(f"  Startup cost        : ${results['startup_cost']:,.2f}")
    print("-" * 60)
    for uid in unit_ids:
        unit = units_out[uid]
        print(
            f"  {uid}: avg MW={unit['Q_E'].mean():.2f}, "
            f"online={int(unit['u'].sum())}/{T}, starts={unit['n_starts']}, "
            f"exp_profit=${unit['expected_profit_from_components']:,.2f}"
        )
    print("=" * 60)
    return results