import numpy as np
import gurobipy as gp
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
    # [Change 1] Add refined forecast preprocessing, scenario support, and ramp-slack penalty inputs with defaults preserving original behaviour when omitted.
    b_E = float(boundary_conditions.get("b_E", 0.0))
    kappa_0 = float(boundary_conditions.get("kappa_0", boundary_conditions.get("kappa_t", 0.0)))
    gamma_kappa = float(boundary_conditions.get("gamma_kappa", 0.0))
    sigma_err_raw = boundary_conditions.get("sigma_err_t", np.zeros(288))
    lambda_delta_q = float(boundary_conditions.get("lambda_delta_q", 0.0))
    lambda_ramp = float(boundary_conditions.get("lambda_ramp", 0.0))
    rho = float(boundary_conditions.get("rho", 1.0))
    P_E_scenarios_raw = boundary_conditions.get("P_E_scenarios", None)
    pi_s_raw = boundary_conditions.get("pi_s", None)
    block_map_raw = boundary_conditions.get("block_map", np.zeros(288, dtype=int))
    M_big = 1e6
    time_limit = 300.0
    mip_gap = 1e-4
    cost_pwl_segments = 12
    T = 288
    P = 10
    Q_bands = 10
    F = 10
    dt = 1.0 / 12.0
    F_raise = [0, 2, 4, 6, 8]
    F_lower = [1, 3, 5, 7, 9]

    if cost_pwl_segments < 1:
        raise ValueError("cost_pwl_segments must be at least 1")
    if P_E_hat.shape != (T,):
        raise ValueError("P_E_hat must be shape (288,)")
    if P_AS_hat.shape != (T, F):
        raise ValueError("P_AS_hat must be shape (288, 10)")
    # [Change 1] Validate refined forecast preprocessing inputs and construct conservative threshold series.
    sigma_err_t = np.asarray(sigma_err_raw, dtype=float)
    if sigma_err_t.shape != (T,):
        raise ValueError("sigma_err_t must be shape (288,)")
    block_map = np.asarray(block_map_raw, dtype=int)
    if block_map.shape != (T,):
        raise ValueError("block_map must be shape (288,)")
    P_E_adj = np.asarray(P_E_hat, dtype=float) - b_E
    kappa_t = kappa_0 + gamma_kappa * sigma_err_t
    P_E_clear = P_E_adj - kappa_t

    # [Change 1] Construct scenario inputs with defaults that reproduce deterministic acceptance when scenarios are omitted.
    if P_E_scenarios_raw is None:
        P_E_scenarios = P_E_clear.reshape(T, 1)
        pi_s = np.array([1.0], dtype=float)
    else:
        P_E_scenarios = np.asarray(P_E_scenarios_raw, dtype=float)
        if P_E_scenarios.ndim != 2 or P_E_scenarios.shape[0] != T:
            raise ValueError("P_E_scenarios must be shape (288, S)")
        S = P_E_scenarios.shape[1]
        if pi_s_raw is None:
            pi_s = np.full(S, 1.0 / S, dtype=float)
        else:
            pi_s = np.asarray(pi_s_raw, dtype=float)
            if pi_s.shape != (S,):
                raise ValueError("pi_s must be shape (S,)")
            if np.any(pi_s < 0):
                raise ValueError("pi_s must be nonnegative")
            if not np.isclose(pi_s.sum(), 1.0, atol=1e-8):
                raise ValueError("pi_s must sum to 1")
    S = P_E_scenarios.shape[1]
    if not (0.0 <= rho <= 1.0):
        raise ValueError("rho must lie in [0, 1]")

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
    # [Change 1] FCAS enablement upper safety margin input, defaulting to zero.
    m_en = {}
    for uid in unit_ids:
        if "m_en" in unit_params[uid]:
            arr = np.asarray(unit_params[uid]["m_en"], dtype=float)
            if arr.shape != (F,):
                raise ValueError(f"m_en for {uid} must be shape ({F},)")
            m_en[uid] = arr
        else:
            m_en[uid] = np.zeros(F, dtype=float)

    # [Change 1] Parse unit/block-specific ramp safety factors with scalar fallback preserving original prior behaviour.
    block_ids = np.unique(block_map).tolist()
    B = len(block_ids)
    block_pos = {b: idx for idx, b in enumerate(block_ids)}
    block_idx_of_t = np.array([block_pos[int(b)] for b in block_map], dtype=int)

    eta_up_block = {}
    eta_dn_block = {}
    for uid in unit_ids:
        eta_up_raw = unit_params[uid].get("eta_up", boundary_conditions.get("eta_up", 1.0))
        eta_dn_raw = unit_params[uid].get("eta_dn", boundary_conditions.get("eta_dn", 1.0))

        eta_up_arr = np.asarray(eta_up_raw, dtype=float)
        eta_dn_arr = np.asarray(eta_dn_raw, dtype=float)

        if eta_up_arr.ndim == 0:
            eta_up_block[uid] = np.full(B, float(eta_up_arr), dtype=float)
        elif eta_up_arr.shape == (B,):
            eta_up_block[uid] = eta_up_arr.astype(float)
        else:
            raise ValueError(f"eta_up for {uid} must be scalar or shape ({B},)")

        if eta_dn_arr.ndim == 0:
            eta_dn_block[uid] = np.full(B, float(eta_dn_arr), dtype=float)
        elif eta_dn_arr.shape == (B,):
            eta_dn_block[uid] = eta_dn_arr.astype(float)
        else:
            raise ValueError(f"eta_dn for {uid} must be scalar or shape ({B},)")

    ramp_cap_raise = {uid: np.array([R_up[uid] * tau_f[uid][f] for f in range(F)]) for uid in unit_ids}
    ramp_cap_lower = {uid: np.array([R_dn[uid] * tau_f[uid][f] for f in range(F)]) for uid in unit_ids}
    # [Change 1] Precompute conservatively reduced FCAS enablement upper bounds.
    Q_en_max_safe = {uid: Q_en_max[uid] - m_en[uid] for uid in unit_ids}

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
    accept_load = model.addVars(unit_ids, T_idx, P_idx, vtype=GRB.BINARY, name="accept_load")
    accept_off = model.addVars(unit_ids, T_idx, P_idx, vtype=GRB.BINARY, name="accept_off")
    accept_as = model.addVars(unit_ids, T_idx, Q_idx, F_idx, vtype=GRB.BINARY, name="accept_as")
    # [Change 2] Add scenario-support acceptance binaries for uncertainty-aware energy clearing.
    y_load = model.addVars(unit_ids, T_idx, P_idx, S_idx, vtype=GRB.BINARY, name="y_load")
    y_off = model.addVars(unit_ids, T_idx, P_idx, S_idx, vtype=GRB.BINARY, name="y_off")

    Q_self = model.addVars(unit_ids, T_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_self")
    q_load = model.addVars(unit_ids, T_idx, P_idx, lb=0.0, ub=max_q_e, vtype=GRB.INTEGER, name="q_load")
    q_off = model.addVars(unit_ids, T_idx, P_idx, lb=0.0, ub=max_q_e, vtype=GRB.INTEGER, name="q_off")
    q_AS = model.addVars(unit_ids, T_idx, Q_idx, F_idx, lb=0.0, ub=max_q_e, vtype=GRB.INTEGER, name="q_AS")
    u = model.addVars(unit_ids, T_idx, vtype=GRB.BINARY, name="u")
    v = model.addVars(unit_ids, T_idx, vtype=GRB.BINARY, name="v")
    w = model.addVars(unit_ids, T_idx, vtype=GRB.BINARY, name="w")

    Q_load_t = model.addVars(unit_ids, T_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_load_t")
    Q_off_t = model.addVars(unit_ids, T_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_off_t")
    Q_E_t = model.addVars(unit_ids, T_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_E_t")
    var_cost_t = model.addVars(unit_ids, T_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="var_cost_t")
    Q_AS_tf = model.addVars(unit_ids, T_idx, F_idx, lb=0.0, ub=max_r_f, vtype=GRB.CONTINUOUS, name="Q_AS_tf")
    z_tf = model.addVars(unit_ids, T_idx, F_idx, vtype=GRB.BINARY, name="z_tf")
    # [Change 2] Add dispatch-change proxy variables for robustness penalty.
    d_up = model.addVars(unit_ids, range(1, T), lb=0.0, vtype=GRB.CONTINUOUS, name="d_up")
    d_dn = model.addVars(unit_ids, range(1, T), lb=0.0, vtype=GRB.CONTINUOUS, name="d_dn")
    # [Change 2] Add soft-ramp recourse slack variables.
    s_up = model.addVars(unit_ids, range(1, T), lb=0.0, vtype=GRB.CONTINUOUS, name="s_up")
    s_dn = model.addVars(unit_ids, range(1, T), lb=0.0, vtype=GRB.CONTINUOUS, name="s_dn")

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
            model.addConstr(Q_self[uid, t] >= Q_E_min[uid] * u[uid, t], name=f"C4a_self_lb_{uid}_t{t}")
            model.addConstr(Q_self[uid, t] <= Q_E_max[uid] * u[uid, t], name=f"C4b_self_ub_{uid}_t{t}")
            model.addConstr(
                Q_load_t[uid, t] == gp.quicksum(q_load[uid, t, p] for p in P_idx),
                name=f"C5a_Qload_{uid}_t{t}",
            )
            model.addConstr(
                Q_off_t[uid, t] == gp.quicksum(q_off[uid, t, p] for p in P_idx),
                name=f"C5b_Qoff_{uid}_t{t}",
            )
            model.addConstr(
                Q_E_t[uid, t] == Q_load_t[uid, t] + Q_off_t[uid, t],
                name=f"C5c_QE_{uid}_t{t}",
            )
            model.addConstr(Q_E_t[uid, t] >= Q_E_min[uid] * u[uid, t], name=f"C6a_QE_lb_{uid}_t{t}")
            model.addConstr(Q_E_t[uid, t] <= Q_E_max[uid] * u[uid, t], name=f"C6b_QE_ub_{uid}_t{t}")
            model.addGenConstrPWL(
                Q_E_t[uid, t],
                var_cost_t[uid, t],
                cost_breakpoints_x[uid],
                cost_breakpoints_y[uid],
                name=f"C6c_var_cost_pwl_{uid}_t{t}",
            )
            model.addConstr(Q_load_t[uid, t] <= Q_E_max[uid] - Q_self[uid, t], name=f"C7_load_ub_{uid}_t{t}")
            model.addConstr(Q_off_t[uid, t] == Q_self[uid, t], name=f"C8_offload_eq_self_{uid}_t{t}")

            for p in P_idx:
                model.addConstr(
                    q_load[uid, t, p] <= Q_E_max[uid] * delta_load[uid, p],
                    name=f"C3a_load_assign_{uid}_t{t}_p{p}",
                )
                model.addConstr(
                    q_load[uid, t, p] <= Q_E_max[uid] * accept_load[uid, t, p],
                    name=f"C3a_load_accept_{uid}_t{t}_p{p}",
                )
                model.addConstr(
                    q_off[uid, t, p] <= Q_E_max[uid] * delta_off[uid, p],
                    name=f"C3b_off_assign_{uid}_t{t}_p{p}",
                )
                model.addConstr(
                    q_off[uid, t, p] <= Q_E_max[uid] * accept_off[uid, t, p],
                    name=f"C3b_off_accept_{uid}_t{t}_p{p}",
                )
                for s in S_idx:
                    model.addConstr(
                        # [Change 3] Replace deterministic energy acceptance with scenario-specific support for load-up bands.
                        p_load[uid, p] <= P_E_scenarios[t, s] * LF[uid] + M_big * (1 - y_load[uid, t, p, s]),
                        name=f"C3c_load_price_support_{uid}_t{t}_p{p}_s{s}",
                    )
                    model.addConstr(
                        # [Change 3] Replace deterministic energy acceptance with scenario-specific support for load-down bands.
                        p_off[uid, p] <= P_E_scenarios[t, s] * LF[uid] + M_big * (1 - y_off[uid, t, p, s]),
                        name=f"C3d_off_price_support_{uid}_t{t}_p{p}_s{s}",
                    )
                model.addConstr(
                    # [Change 3] Require probability-weighted scenario support for cleared load-up bands.
                    gp.quicksum(pi_s[s] * y_load[uid, t, p, s] for s in S_idx) >= rho * accept_load[uid, t, p],
                    name=f"C3e_load_prob_support_{uid}_t{t}_p{p}",
                )
                model.addConstr(
                    # [Change 3] Require probability-weighted scenario support for cleared load-down bands.
                    gp.quicksum(pi_s[s] * y_off[uid, t, p, s] for s in S_idx) >= rho * accept_off[uid, t, p],
                    name=f"C3f_off_prob_support_{uid}_t{t}_p{p}",
                )

            for f in F_idx:
                model.addConstr(
                    Q_AS_tf[uid, t, f] == gp.quicksum(q_AS[uid, t, q, f] for q in Q_idx),
                    name=f"C5d_QAS_def_{uid}_t{t}_f{f}",
                )
                model.addConstr(
                    Q_AS_tf[uid, t, f] <= R_f_max[uid][f] * u[uid, t],
                    name=f"C21_AS_cap_{uid}_t{t}_f{f}",
                )
                model.addConstr(
                    Q_E_t[uid, t] >= Q_en_min[uid][f] - M_big * (1 - z_tf[uid, t, f]),
                    name=f"C22a_en_lb_{uid}_t{t}_f{f}",
                )
                model.addConstr(
                    # [Change 1] Apply FCAS enablement upper safety margin.
                    Q_E_t[uid, t] <= Q_en_max_safe[uid][f] + M_big * (1 - z_tf[uid, t, f]),
                    name=f"C22b_en_ub_{uid}_t{t}_f{f}",
                )
                model.addConstr(
                    Q_AS_tf[uid, t, f] <= M_big * z_tf[uid, t, f],
                    name=f"C22c_AS_z_{uid}_t{t}_f{f}",
                )
                for q in Q_idx:
                    model.addConstr(
                        q_AS[uid, t, q, f] <= Q_E_max[uid] * accept_as[uid, t, q, f],
                        name=f"C5e_AS_accept_{uid}_t{t}_q{q}_f{f}",
                    )
                    model.addConstr(
                        p_AS[uid, q, f] <= P_AS_hat[t, f] + M_big * (1 - accept_as[uid, t, q, f]),
                        name=f"C5f_AS_price_clear_{uid}_t{t}_q{q}_f{f}",
                    )

            for f in F_raise:
                model.addConstr(
                    Q_AS_tf[uid, t, f] <= ramp_cap_raise[uid][f],
                    name=f"C23_raise_ramp_{uid}_t{t}_f{f}",
                )
            for f in F_lower:
                model.addConstr(
                    Q_AS_tf[uid, t, f] <= ramp_cap_lower[uid][f],
                    name=f"C23_lower_ramp_{uid}_t{t}_f{f}",
                )

            model.addConstr(
                Q_E_t[uid, t] + gp.quicksum(Q_AS_tf[uid, t, f] for f in F_raise)
                <= Q_E_max[uid] * u[uid, t],
                name=f"C24_raise_coopt_{uid}_t{t}",
            )
            model.addConstr(
                Q_E_t[uid, t] - gp.quicksum(Q_AS_tf[uid, t, f] for f in F_lower)
                >= Q_E_min[uid] * u[uid, t],
                name=f"C25_lower_coopt_{uid}_t{t}",
            )

        for p in range(P - 1):
            model.addConstr(p_load[uid, p + 1] >= p_load[uid, p], name=f"C11_load_mono_{uid}_p{p}")
            model.addConstr(p_off[uid, p + 1] >= p_off[uid, p], name=f"C12_off_mono_{uid}_p{p}")
        for p in P_idx:
            model.addConstr(
                p_load[uid, p] <= P_MPC * LF[uid] * delta_load[uid, p],
                name=f"C11b_load_zero_{uid}_p{p}",
            )
            model.addConstr(
                p_load[uid, p] >= c_mc_min * LF[uid] * delta_load[uid, p],
                name=f"C13_load_floor_{uid}_p{p}",
            )
        for q in range(Q_bands - 1):
            for f in F_idx:
                model.addConstr(
                    p_AS[uid, q + 1, f] >= p_AS[uid, q, f],
                    name=f"C19_AS_mono_{uid}_q{q}_f{f}",
                )

        for t in range(1, T):
            b_idx = block_idx_of_t[t]
            ramp_up_limit = eta_up_block[uid][b_idx] * R_up[uid] * 5.0
            ramp_dn_limit = eta_dn_block[uid][b_idx] * R_dn[uid] * 5.0
            model.addConstr(
                # [Change 4] Replace hard ramp-up limit with soft unit/block-specific ramp-up constraint and slack.
                Q_E_t[uid, t] - Q_E_t[uid, t - 1] <= ramp_up_limit + s_up[uid, t],
                name=f"C15_ramp_up_{uid}_t{t}",
            )
            model.addConstr(
                # [Change 4] Replace hard ramp-down limit with soft unit/block-specific ramp-down constraint and slack.
                Q_E_t[uid, t - 1] - Q_E_t[uid, t] <= ramp_dn_limit + s_dn[uid, t],
                name=f"C16_ramp_dn_{uid}_t{t}",
            )
            # [Change 2] Add upward/downward dispatch-change proxy constraints for robustness penalty.
            model.addConstr(
                d_up[uid, t] >= Q_E_t[uid, t] - Q_E_t[uid, t - 1],
                name=f"C16a_dup_{uid}_t{t}",
            )
            model.addConstr(
                d_dn[uid, t] >= Q_E_t[uid, t - 1] - Q_E_t[uid, t],
                name=f"C16b_ddn_{uid}_t{t}",
            )

        for t in T_idx:
            u_prev = u[uid, t - 1] if t > 0 else 1
            model.addConstr(v[uid, t] - w[uid, t] == u[uid, t] - u_prev, name=f"C26a_commit_{uid}_t{t}")
            model.addConstr(v[uid, t] + w[uid, t] <= 1, name=f"C26b_commit_{uid}_t{t}")

            lo_mut = max(0, t - MUT[uid] + 1)
            lo_mdt = max(0, t - MDT[uid] + 1)
            model.addConstr(
                gp.quicksum(v[uid, s] for s in range(lo_mut, t + 1)) <= u[uid, t],
                name=f"C27_MUT_{uid}_t{t}",
            )
            model.addConstr(
                gp.quicksum(w[uid, s] for s in range(lo_mdt, t + 1)) <= 1 - u[uid, t],
                name=f"C28_MDT_{uid}_t{t}",
            )

    # [Change 5] Use bias-corrected energy forecast in energy revenue valuation.
    spot_rev = gp.quicksum(
        dt * P_E_adj[t] * LF[uid] * Q_E_t[uid, t]
        for uid in unit_ids for t in T_idx
    )
    fcas_rev = gp.quicksum(
        dt * P_AS_hat[t, f] * Q_AS_tf[uid, t, f]
        for uid in unit_ids for t in T_idx for f in F_idx
    )
    var_cost = gp.quicksum(var_cost_t[uid, t] for uid in unit_ids for t in T_idx)
    startup_cost_expr = gp.quicksum(C_SU[uid] * v[uid, t] for uid in unit_ids for t in T_idx)
    # [Change 5] Add dispatch-robustness penalty on absolute dispatch movement proxy.
    dispatch_change_penalty = lambda_delta_q * gp.quicksum(
        d_up[uid, t] + d_dn[uid, t]
        for uid in unit_ids for t in range(1, T)
    )
    # [Change 5] Add ramp-slack penalty term required by refined soft-ramp recourse formulation.
    ramp_slack_penalty = lambda_ramp * gp.quicksum(
        s_up[uid, t] + s_dn[uid, t]
        for uid in unit_ids for t in range(1, T)
    )
    model.setObjective(
        spot_rev + fcas_rev - var_cost - startup_cost_expr - dispatch_change_penalty - ramp_slack_penalty,
        GRB.MAXIMIZE,
    )
    model.optimize()

    results = {"status": model.Status, "unit_ids": unit_ids}
    if model.Status not in (GRB.OPTIMAL, GRB.TIME_LIMIT):
        print(f"[WARNING] Model status: {model.Status}. No feasible solution found.")
        return results

    portfolio_q_e = np.zeros(T)
    portfolio_q_self = np.zeros(T)
    portfolio_q_load = np.zeros(T)
    portfolio_q_off = np.zeros(T)
    portfolio_q_as = np.zeros((T, F))
    portfolio_u = np.zeros(T)
    portfolio_v = np.zeros(T)
    portfolio_w = np.zeros(T)
    units_out = {}
    p_load_out = {}
    p_off_out = {}
    p_as_out = {}
    q_load_out = {}
    q_off_out = {}
    q_as_out = {}

    total_spot = 0.0
    total_offload = 0.0
    total_fcas = 0.0
    total_var = 0.0
    total_var_exact = 0.0
    total_startup = 0.0
    total_dispatch_penalty = 0.0
    total_ramp_slack_penalty = 0.0

    for uid in unit_ids:
        unit = {}
        unit["metadata"] = unit_params[uid].get("metadata", {})
        unit["Q_E"] = np.array([Q_E_t[uid, t].X for t in T_idx])
        unit["Q_self"] = np.array([Q_self[uid, t].X for t in T_idx])
        unit["Q_load"] = np.array([Q_load_t[uid, t].X for t in T_idx])
        unit["Q_off"] = np.array([Q_off_t[uid, t].X for t in T_idx])
        unit["u"] = np.array([u[uid, t].X for t in T_idx])
        unit["v"] = np.array([v[uid, t].X for t in T_idx])
        unit["w"] = np.array([w[uid, t].X for t in T_idx])
        unit["Q_AS"] = np.array([[Q_AS_tf[uid, t, f].X for f in F_idx] for t in T_idx])
        unit["q_load"] = np.array([[q_load[uid, t, p].X for p in P_idx] for t in T_idx])
        unit["q_off"] = np.array([[q_off[uid, t, p].X for p in P_idx] for t in T_idx])
        unit["q_AS"] = np.array([[[q_AS[uid, t, q, f].X for f in F_idx] for q in Q_idx] for t in T_idx])
        # [Change 6] Extract dispatch-change and ramp-slack proxy values for diagnostics.
        unit["d_up"] = np.array([0.0] + [d_up[uid, t].X for t in range(1, T)])
        unit["d_dn"] = np.array([0.0] + [d_dn[uid, t].X for t in range(1, T)])
        unit["s_up"] = np.array([0.0] + [s_up[uid, t].X for t in range(1, T)])
        unit["s_dn"] = np.array([0.0] + [s_dn[uid, t].X for t in range(1, T)])

        p_load_vals = np.array([p_load[uid, p].X for p in P_idx])
        p_off_vals = np.array([p_off[uid, p].X for p in P_idx])
        delta_load_vals = np.array([delta_load[uid, p].X for p in P_idx])
        delta_off_vals = np.array([delta_off[uid, p].X for p in P_idx])
        p_as_vals = np.array([[p_AS[uid, q, f].X for f in F_idx] for q in Q_idx])

        unit["p_load"] = np.where(delta_load_vals > 0.5, p_load_vals, np.nan)
        unit["p_off"] = np.where(delta_off_vals > 0.5, p_off_vals, np.nan)
        unit["delta_load"] = delta_load_vals
        unit["delta_off"] = delta_off_vals
        unit["p_AS"] = p_as_vals

        # [Change 6] Report energy revenue using the bias-corrected forecast.
        unit["spot_revenue"] = dt * float(sum(P_E_adj[t] * LF[uid] * unit["Q_E"][t] for t in T_idx))
        unit["offload_cost"] = dt * float(
            sum(
                p_off_vals[p] * unit["Q_off"][t]
                for t in T_idx for p in P_idx
                if delta_off_vals[p] > 0.5
            )
        )
        unit["fcas_revenue"] = dt * float(
            sum(P_AS_hat[t, f] * unit["Q_AS"][t, f] for t in T_idx for f in F_idx)
        )
        unit["variable_cost"] = float(sum(var_cost_t[uid, t].X for t in T_idx))
        unit["variable_cost_exact"] = float(sum(interval_variable_cost_exact(uid, unit["Q_E"][t]) for t in T_idx))
        unit["variable_cost_pwl_error"] = unit["variable_cost"] - unit["variable_cost_exact"]
        unit["startup_cost"] = float(sum(C_SU[uid] * unit["v"][t] for t in T_idx))
        unit["dispatch_change_penalty"] = lambda_delta_q * float(sum(unit["d_up"][t] + unit["d_dn"][t] for t in range(1, T)))
        unit["ramp_slack_penalty"] = lambda_ramp * float(sum(unit["s_up"][t] + unit["s_dn"][t] for t in range(1, T)))
        unit["n_starts"] = int(round(unit["v"].sum()))
        unit["profit_from_components"] = (
            unit["spot_revenue"] +
            unit["fcas_revenue"] -
            unit["variable_cost"] -
            unit["startup_cost"] -
            unit["dispatch_change_penalty"] -
            unit["ramp_slack_penalty"]
        )

        units_out[uid] = unit
        p_load_out[uid] = unit["p_load"]
        p_off_out[uid] = unit["p_off"]
        p_as_out[uid] = unit["p_AS"]
        q_load_out[uid] = unit["q_load"]
        q_off_out[uid] = unit["q_off"]
        q_as_out[uid] = unit["q_AS"]

        portfolio_q_e += unit["Q_E"]
        portfolio_q_self += unit["Q_self"]
        portfolio_q_load += unit["Q_load"]
        portfolio_q_off += unit["Q_off"]
        portfolio_q_as += unit["Q_AS"]
        portfolio_u += unit["u"]
        portfolio_v += unit["v"]
        portfolio_w += unit["w"]

        total_spot += unit["spot_revenue"]
        total_offload += unit["offload_cost"]
        total_fcas += unit["fcas_revenue"]
        total_var += unit["variable_cost"]
        total_var_exact += unit["variable_cost_exact"]
        total_startup += unit["startup_cost"]
        total_dispatch_penalty += unit["dispatch_change_penalty"]
        total_ramp_slack_penalty += unit["ramp_slack_penalty"]

    portfolio = {
        "objective": model.ObjVal,
        "Q_E": portfolio_q_e,
        "Q_self": portfolio_q_self,
        "Q_load": portfolio_q_load,
        "Q_off": portfolio_q_off,
        "Q_AS": portfolio_q_as,
        "u": portfolio_u,
        "v": portfolio_v,
        "w": portfolio_w,
        "spot_revenue": total_spot,
        "offload_cost": total_offload,
        "fcas_revenue": total_fcas,
        "variable_cost": total_var,
        "variable_cost_exact": total_var_exact,
        "variable_cost_pwl_error": total_var - total_var_exact,
        "startup_cost": total_startup,
        "dispatch_change_penalty": total_dispatch_penalty,
        "ramp_slack_penalty": total_ramp_slack_penalty,
        "n_starts": int(round(portfolio_v.sum())),
        "profit_from_components": total_spot + total_fcas - total_var - total_startup - total_dispatch_penalty - total_ramp_slack_penalty,
    }

    results.update(portfolio)
    results["portfolio"] = portfolio
    results["units"] = units_out
    results["p_load"] = p_load_out
    results["p_off"] = p_off_out
    results["p_AS"] = p_as_out
    results["q_load"] = q_load_out
    results["q_off"] = q_off_out
    results["q_AS"] = q_as_out
    # [Change 6] Return refined forecast, scenario, and ramp calibration data for traceability.
    results["P_E_adj"] = P_E_adj
    results["P_E_clear"] = P_E_clear
    results["kappa_t"] = kappa_t
    results["sigma_err_t"] = sigma_err_t
    results["kappa_0"] = kappa_0
    results["gamma_kappa"] = gamma_kappa
    results["b_E"] = b_E
    results["P_E_scenarios"] = P_E_scenarios
    results["pi_s"] = pi_s
    results["rho"] = rho
    results["lambda_delta_q"] = lambda_delta_q
    results["lambda_ramp"] = lambda_ramp
    results["block_map"] = block_map
    results["block_ids"] = block_ids
    results["eta_up_block"] = eta_up_block
    results["eta_dn_block"] = eta_dn_block

    print("=" * 60)
    print("  Bayswater Portfolio Optimisation — Summary")
    print("=" * 60)
    print(f"  Solver status       : {model.Status}")
    print(f"  Total profit        : ${results['objective']:,.2f}")
    print(f"  Spot revenue        : ${results['spot_revenue']:,.2f}")
    print(f"  FCAS revenue        : ${results['fcas_revenue']:,.2f}")
    print(f"  Variable cost       : ${results['variable_cost']:,.2f} (PWL)")
    print(f"  Variable cost exact : ${results['variable_cost_exact']:,.2f}")
    print(f"  PWL cost error      : ${results['variable_cost_pwl_error']:,.2f}")
    print(f"  Startup cost        : ${results['startup_cost']:,.2f}")
    print(f"  Dispatch penalty    : ${results['dispatch_change_penalty']:,.2f}")
    print(f"  Ramp slack penalty  : ${results['ramp_slack_penalty']:,.2f}")
    print(f"  Profit from parts   : ${results['profit_from_components']:,.2f}")
    print("-" * 60)
    for uid in unit_ids:
        unit = units_out[uid]
        print(
            f"  {uid}: avg MW={unit['Q_E'].mean():.2f}, "
            f"online={int(unit['u'].sum())}/{T}, starts={unit['n_starts']}, "
            f"profit=${unit['profit_from_components']:,.2f}"
        )
    print("=" * 60)
    return results