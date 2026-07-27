import gurobipy as gp
import numpy as np
from gurobipy import GRB

def solve_joint_bidding_strategy(
    P_E_hat: np.ndarray,
    P_AS_hat: np.ndarray,
    unit_params: dict,
    P_MPC: float,
    P_MFP: float,
    M_big: float = 1e6,
    time_limit: float = 300.0,
    mip_gap: float = 1e-4,
    cost_pwl_segments: int = 12,
    rho_E: np.ndarray | float = 0.0,
    lambda_clear: float = 0.0,
    lambda_mono: float = 0.0,
    epsilon_mono_max: float = 0.0,
    lambda_ramp: float = 0.0,
    h_raise: dict | None = None,
    h_lower: dict | None = None,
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

    unit_ids = list(unit_params.keys())
    if not unit_ids:
        raise ValueError("unit_params must contain at least one unit")

    # [Change 1] Refined strategy parameter initialization and validation.
    if np.isscalar(rho_E):
        rho_E_arr = np.full(T, float(rho_E), dtype=float)
    else:
        rho_E_arr = np.asarray(rho_E, dtype=float)
        if rho_E_arr.shape != (T,):
            raise ValueError("rho_E must be a scalar or shape (288,)")
    if np.any(rho_E_arr < 0):
        raise ValueError("rho_E must be nonnegative")
    if lambda_clear < 0:
        raise ValueError("lambda_clear must be nonnegative")
    if lambda_mono < 0:
        raise ValueError("lambda_mono must be nonnegative")
    if epsilon_mono_max < 0:
        raise ValueError("epsilon_mono_max must be nonnegative")
    if lambda_ramp < 0:
        raise ValueError("lambda_ramp must be nonnegative")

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

    # [Change 1] Helper for refined per-unit time-series robustness margins.
    def time_vector_map_optional(values, name):
        out = {}
        if values is None:
            for uid in unit_ids:
                out[uid] = np.zeros(T, dtype=float)
            return out
        for uid in unit_ids:
            if uid not in values:
                raise ValueError(f"{name} must contain unit {uid}")
            arr = np.asarray(values[uid], dtype=float)
            if arr.shape != (T,):
                raise ValueError(f"{name} for {uid} must be shape ({T},)")
            if np.any(arr < 0):
                raise ValueError(f"{name} for {uid} must be nonnegative")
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
    # [Change 1] FCAS-energy robustness margins as optional exogenous inputs.
    h_raise_param = time_vector_map_optional(h_raise, "h_raise")
    h_lower_param = time_vector_map_optional(h_lower, "h_lower")

    ramp_up_5min = {uid: R_up[uid] * 5.0 for uid in unit_ids}
    ramp_dn_5min = {uid: R_dn[uid] * 5.0 for uid in unit_ids}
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

    # [Change 2] Add refined soft-clearing slack variables, monotonicity slacks,
    # ramp-usage variables, and FCAS robustness margin variables.
    s_load = model.addVars(unit_ids, T_idx, P_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="s_load")
    s_off = model.addVars(unit_ids, T_idx, P_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="s_off")
    s_AS = model.addVars(unit_ids, T_idx, Q_idx, F_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="s_AS")
    epsilon_mono = model.addVars(
        unit_ids, range(P - 1), lb=0.0, ub=epsilon_mono_max, vtype=GRB.CONTINUOUS, name="epsilon_mono"
    )
    r_up = model.addVars(unit_ids, T_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="r_up")
    r_dn = model.addVars(unit_ids, T_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="r_dn")
    h_raise_var = model.addVars(unit_ids, T_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="h_raise")
    h_lower_var = model.addVars(unit_ids, T_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="h_lower")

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
            # [Change 2] Bind robustness margin variables to provided refined-strategy inputs.
            model.addConstr(h_raise_var[uid, t] == h_raise_param[uid][t], name=f"C24a_h_raise_fix_{uid}_t{t}")
            model.addConstr(h_lower_var[uid, t] == h_lower_param[uid][t], name=f"C25a_h_lower_fix_{uid}_t{t}")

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
                model.addConstr(
                    p_load[uid, p] <= (P_E_hat[t] - rho_E_arr[t]) * LF[uid] + M_big * (1 - accept_load[uid, t, p]) + s_load[uid, t, p],
                    name=f"C3c_load_price_clear_soft_{uid}_t{t}_p{p}",
                )  # [Change 3] Robust soft-clearing for load-up energy bids.
                model.addConstr(
                    p_off[uid, p] <= (P_E_hat[t] - rho_E_arr[t]) * LF[uid] + M_big * (1 - accept_off[uid, t, p]) + s_off[uid, t, p],
                    name=f"C3d_off_price_clear_soft_{uid}_t{t}_p{p}",
                )  # [Change 3] Robust soft-clearing for load-down energy bids.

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
                    Q_E_t[uid, t] <= Q_en_max[uid][f] + M_big * (1 - z_tf[uid, t, f]),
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
                        p_AS[uid, q, f] <= P_AS_hat[t, f] + M_big * (1 - accept_as[uid, t, q, f]) + s_AS[uid, t, q, f],
                        name=f"C5f_AS_price_clear_soft_{uid}_t{t}_q{q}_f{f}",
                    )  # [Change 3] Soft-clearing for FCAS bids.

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
                Q_E_t[uid, t] + gp.quicksum(Q_AS_tf[uid, t, f] for f in F_raise) + h_raise_var[uid, t]
                <= Q_E_max[uid] * u[uid, t],
                name=f"C24_raise_coopt_robust_{uid}_t{t}",
            )  # [Change 6] Raise-side FCAS-energy robustness margin.
            model.addConstr(
                Q_E_t[uid, t] - gp.quicksum(Q_AS_tf[uid, t, f] for f in F_lower) - h_lower_var[uid, t]
                >= Q_E_min[uid] * u[uid, t],
                name=f"C25_lower_coopt_robust_{uid}_t{t}",
            )  # [Change 6] Lower-side FCAS-energy robustness margin.

        for p in range(P - 1):
            model.addConstr(
                p_load[uid, p + 1] + epsilon_mono[uid, p] >= p_load[uid, p],
                name=f"C11_load_mono_soft_{uid}_p{p}",
            )  # [Change 4] Softened load-up monotonicity.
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
            model.addConstr(
                Q_E_t[uid, t] - Q_E_t[uid, t - 1] <= ramp_up_5min[uid],
                name=f"C15_ramp_up_{uid}_t{t}",
            )
            model.addConstr(
                Q_E_t[uid, t - 1] - Q_E_t[uid, t] <= ramp_dn_5min[uid],
                name=f"C16_ramp_dn_{uid}_t{t}",
            )
            model.addConstr(
                r_up[uid, t] >= Q_E_t[uid, t] - Q_E_t[uid, t - 1],
                name=f"C29_ramp_usage_up_{uid}_t{t}",
            )  # [Change 5] Upward ramp-usage definition.
            model.addConstr(
                r_dn[uid, t] >= Q_E_t[uid, t - 1] - Q_E_t[uid, t],
                name=f"C30_ramp_usage_dn_{uid}_t{t}",
            )  # [Change 5] Downward ramp-usage definition.
        # [Change 5] Anchor first interval ramp-usage variables at zero since refinement applies for t >= 2.
        model.addConstr(r_up[uid, 0] == 0.0, name=f"C29a_ramp_usage_up_init_{uid}")
        model.addConstr(r_dn[uid, 0] == 0.0, name=f"C30a_ramp_usage_dn_init_{uid}")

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

    spot_rev = gp.quicksum(
        dt * P_E_hat[t] * LF[uid] * Q_E_t[uid, t]
        for uid in unit_ids for t in T_idx
    )
    fcas_rev = gp.quicksum(
        dt * P_AS_hat[t, f] * Q_AS_tf[uid, t, f]
        for uid in unit_ids for t in T_idx for f in F_idx
    )
    var_cost = gp.quicksum(var_cost_t[uid, t] for uid in unit_ids for t in T_idx)
    startup_cost_expr = gp.quicksum(C_SU[uid] * v[uid, t] for uid in unit_ids for t in T_idx)

    # [Change 7] Add refined penalty terms to objective.
    clear_penalty_expr = lambda_clear * (
        gp.quicksum(s_load[uid, t, p] for uid in unit_ids for t in T_idx for p in P_idx) +
        gp.quicksum(s_off[uid, t, p] for uid in unit_ids for t in T_idx for p in P_idx) +
        gp.quicksum(s_AS[uid, t, q, f] for uid in unit_ids for t in T_idx for q in Q_idx for f in F_idx)
    )
    mono_penalty_expr = lambda_mono * gp.quicksum(
        epsilon_mono[uid, p] for uid in unit_ids for p in range(P - 1)
    )
    ramp_penalty_expr = lambda_ramp * gp.quicksum(
        r_up[uid, t] + r_dn[uid, t] for uid in unit_ids for t in range(1, T)
    )
    model.setObjective(
        spot_rev + fcas_rev - var_cost - startup_cost_expr - clear_penalty_expr - mono_penalty_expr - ramp_penalty_expr,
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
    # [Change 8] Aggregate refined penalty and slack outputs.
    total_clear_slack = 0.0
    total_mono_slack = 0.0
    total_ramp_usage = 0.0
    total_clear_penalty = 0.0
    total_mono_penalty = 0.0
    total_ramp_penalty = 0.0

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

        # [Change 8] Export refined variables and penalty diagnostics.
        unit["s_load"] = np.array([[s_load[uid, t, p].X for p in P_idx] for t in T_idx])
        unit["s_off"] = np.array([[s_off[uid, t, p].X for p in P_idx] for t in T_idx])
        unit["s_AS"] = np.array([[[s_AS[uid, t, q, f].X for f in F_idx] for q in Q_idx] for t in T_idx])
        unit["epsilon_mono"] = np.array([epsilon_mono[uid, p].X for p in range(P - 1)])
        unit["r_up"] = np.array([r_up[uid, t].X for t in T_idx])
        unit["r_dn"] = np.array([r_dn[uid, t].X for t in T_idx])
        unit["h_raise"] = np.array([h_raise_var[uid, t].X for t in T_idx])
        unit["h_lower"] = np.array([h_lower_var[uid, t].X for t in T_idx])

        unit["spot_revenue"] = dt * float(sum(P_E_hat[t] * LF[uid] * unit["Q_E"][t] for t in T_idx))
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
        unit["n_starts"] = int(round(unit["v"].sum()))
        unit["clear_slack_total"] = float(unit["s_load"].sum() + unit["s_off"].sum() + unit["s_AS"].sum())
        unit["mono_slack_total"] = float(unit["epsilon_mono"].sum())
        unit["ramp_usage_total"] = float(unit["r_up"][1:].sum() + unit["r_dn"][1:].sum())
        unit["clear_penalty"] = float(lambda_clear * unit["clear_slack_total"])
        unit["mono_penalty"] = float(lambda_mono * unit["mono_slack_total"])
        unit["ramp_penalty"] = float(lambda_ramp * unit["ramp_usage_total"])
        unit["profit_from_components"] = (
            unit["spot_revenue"] +
            unit["fcas_revenue"] -
            unit["variable_cost"] -
            unit["startup_cost"] -
            unit["clear_penalty"] -
            unit["mono_penalty"] -
            unit["ramp_penalty"]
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
        total_clear_slack += unit["clear_slack_total"]
        total_mono_slack += unit["mono_slack_total"]
        total_ramp_usage += unit["ramp_usage_total"]
        total_clear_penalty += unit["clear_penalty"]
        total_mono_penalty += unit["mono_penalty"]
        total_ramp_penalty += unit["ramp_penalty"]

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
        "clear_slack_total": total_clear_slack,
        "mono_slack_total": total_mono_slack,
        "ramp_usage_total": total_ramp_usage,
        "clear_penalty": total_clear_penalty,
        "mono_penalty": total_mono_penalty,
        "ramp_penalty": total_ramp_penalty,
        "n_starts": int(round(portfolio_v.sum())),
        "profit_from_components": total_spot + total_fcas - total_var - total_startup - total_clear_penalty - total_mono_penalty - total_ramp_penalty,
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
    results["rho_E"] = rho_E_arr
    results["lambda_clear"] = lambda_clear
    results["lambda_mono"] = lambda_mono
    results["epsilon_mono_max"] = epsilon_mono_max
    results["lambda_ramp"] = lambda_ramp
    results["_model"] = model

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
    print(f"  Clear penalty       : ${results['clear_penalty']:,.2f}")
    print(f"  Mono penalty        : ${results['mono_penalty']:,.2f}")
    print(f"  Ramp penalty        : ${results['ramp_penalty']:,.2f}")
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