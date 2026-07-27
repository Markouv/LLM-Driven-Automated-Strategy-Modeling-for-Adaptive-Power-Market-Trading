import gurobipy as gp
import numpy as np
from gurobipy import GRB

def solve_joint_bidding_strategy(boundary_conditions: dict) -> dict:
    """
    Joint daily bidding optimisation for a portfolio of generating units.

    Shared price forecasts are applied to every unit in the portfolio, while
    all physical, cost and FCAS parameters are supplied in `unit_params[duid]`.
    The formulation is bid-based: the optimiser chooses band prices and band
    quantities, then forecast prices clear those bids via price-taker
    acceptance constraints before dispatched energy / FCAS quantities earn
    revenue in the objective.

    Refined version: first-stage bid decisions are scenario-independent and
    second-stage dispatch / FCAS / commitment outcomes are scenario-dependent,
    with an expected-value stochastic objective.
    """
    # [Change 1] Added scenario-based parsing with backward compatibility to deterministic inputs.
    if "P_E_scenarios" in boundary_conditions:
        P_E_scenarios = np.asarray(boundary_conditions["P_E_scenarios"], dtype=float)
        if P_E_scenarios.ndim != 2:
            raise ValueError("P_E_scenarios must be shape (S, 48)")
        S = P_E_scenarios.shape[0]
        T = P_E_scenarios.shape[1]
    else:
        P_E_hat = np.asarray(boundary_conditions["P_E_hat"], dtype=float)
        if P_E_hat.ndim != 1:
            raise ValueError("P_E_hat must be shape (48,)")
        T = P_E_hat.shape[0]
        S = 1
        P_E_scenarios = P_E_hat.reshape(1, T)

    if "P_AS_scenarios" in boundary_conditions:
        P_AS_scenarios = np.asarray(boundary_conditions["P_AS_scenarios"], dtype=float)
        if P_AS_scenarios.ndim != 3:
            raise ValueError("P_AS_scenarios must be shape (S, 48, 10)")
        if P_AS_scenarios.shape[0] != S:
            raise ValueError("P_AS_scenarios scenario dimension must match P_E_scenarios")
        if P_AS_scenarios.shape[1] != T:
            raise ValueError("P_AS_scenarios time dimension must match P_E_scenarios")
        F = P_AS_scenarios.shape[2]
    else:
        P_AS_hat = np.asarray(boundary_conditions["P_AS_hat"], dtype=float)
        if P_AS_hat.ndim != 2:
            raise ValueError("P_AS_hat must be shape (48, 10)")
        if P_AS_hat.shape[0] != T:
            raise ValueError("P_AS_hat time dimension must match P_E_hat")
        F = P_AS_hat.shape[1]
        P_AS_scenarios = P_AS_hat.reshape(1, T, F)

    # Keep original variable names available for backward-compatible reporting paths.
    P_E_hat = P_E_scenarios[0]
    P_AS_hat = P_AS_scenarios[0]

    scenario_probabilities = np.asarray(
        boundary_conditions.get("scenario_probabilities", np.full(S, 1.0 / S)),
        dtype=float,
    )
    if scenario_probabilities.shape != (S,):
        raise ValueError(f"scenario_probabilities must be shape ({S},)")
    if np.any(scenario_probabilities < 0):
        raise ValueError("scenario_probabilities must be nonnegative")
    prob_sum = float(np.sum(scenario_probabilities))
    if prob_sum <= 0:
        raise ValueError("scenario_probabilities must sum to a positive value")
    scenario_probabilities = scenario_probabilities / prob_sum

    unit_params = boundary_conditions["unit_params"]
    P_MPC = boundary_conditions["P_MPC"]
    P_MFP = boundary_conditions["P_MFP"]
    time_limit = 300.0
    mip_gap = 1e-4
    cost_pwl_segments = 12
    P = 10
    Q_bands = 10
    dt = 0.5
    F_raise = [f for f in [0, 2, 4, 6, 8] if f < F]
    F_lower = [f for f in [1, 3, 5, 7, 9] if f < F]

    if cost_pwl_segments < 1:
        raise ValueError("cost_pwl_segments must be at least 1")
    if T != 48:
        raise ValueError("Price inputs must have 48 dispatch intervals")
    if F != 10:
        raise ValueError("FCAS price inputs must have 10 services")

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

    ramp_up_interval = {uid: R_up[uid] * 30.0 for uid in unit_ids}
    ramp_dn_interval = {uid: R_dn[uid] * 30.0 for uid in unit_ids}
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

    # [Change 2] Tight Big-M parameter construction per refined stochastic logic.
    M_load = {
        (uid, t, s): P_MPC * LF[uid] - P_E_scenarios[s, t] * LF[uid]
        for uid in unit_ids for t in range(T) for s in range(S)
    }
    M_off = {
        (uid, t, s): max(
            0.0,
            -1e-6 - P_E_scenarios[s, t] * LF[uid],
            P_MFP * LF[uid] - P_E_scenarios[s, t] * LF[uid],
        )
        for uid in unit_ids for t in range(T) for s in range(S)
    }
    M_AS = {
        (t, f, s): P_MPC - P_AS_scenarios[s, t, f]
        for t in range(T) for f in range(F) for s in range(S)
    }
    M_en = {uid: Q_E_max[uid] for uid in unit_ids}
    M_resp = {(uid, f): R_f_max[uid][f] for uid in unit_ids for f in range(F)}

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

    # [Change 3] Second-stage variables made scenario-dependent; first-stage bid variables remain scenario-independent.
    accept_load = model.addVars(unit_ids, S_idx, T_idx, P_idx, vtype=GRB.BINARY, name="accept_load")
    accept_off = model.addVars(unit_ids, S_idx, T_idx, P_idx, vtype=GRB.BINARY, name="accept_off")
    accept_as = model.addVars(unit_ids, S_idx, T_idx, Q_idx, F_idx, vtype=GRB.BINARY, name="accept_as")

    Q_self = model.addVars(unit_ids, S_idx, T_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_self")
    q_load = model.addVars(unit_ids, S_idx, T_idx, P_idx, lb=0.0, ub=max_q_e, vtype=GRB.INTEGER, name="q_load")
    q_off = model.addVars(unit_ids, S_idx, T_idx, P_idx, lb=0.0, ub=max_q_e, vtype=GRB.INTEGER, name="q_off")
    q_AS = model.addVars(unit_ids, S_idx, T_idx, Q_idx, F_idx, lb=0.0, ub=max_q_e, vtype=GRB.INTEGER, name="q_AS")
    u = model.addVars(unit_ids, S_idx, T_idx, vtype=GRB.BINARY, name="u")
    v = model.addVars(unit_ids, S_idx, T_idx, vtype=GRB.BINARY, name="v")
    w = model.addVars(unit_ids, S_idx, T_idx, vtype=GRB.BINARY, name="w")

    Q_load_t = model.addVars(unit_ids, S_idx, T_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_load_t")
    Q_off_t = model.addVars(unit_ids, S_idx, T_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_off_t")
    Q_E_t = model.addVars(unit_ids, S_idx, T_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_E_t")
    var_cost_t = model.addVars(unit_ids, S_idx, T_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="var_cost_t")
    Q_AS_tf = model.addVars(unit_ids, S_idx, T_idx, F_idx, lb=0.0, ub=max_r_f, vtype=GRB.CONTINUOUS, name="Q_AS_tf")
    z_tf = model.addVars(unit_ids, S_idx, T_idx, F_idx, vtype=GRB.BINARY, name="z_tf")

    # [Change 4] Constraints expanded over scenarios with tight Big-M constants.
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

        for s in S_idx:
            for t in T_idx:
                model.addConstr(Q_self[uid, s, t] >= Q_E_min[uid] * u[uid, s, t], name=f"C4a_self_lb_{uid}_s{s}_t{t}")
                model.addConstr(Q_self[uid, s, t] <= Q_E_max[uid] * u[uid, s, t], name=f"C4b_self_ub_{uid}_s{s}_t{t}")
                model.addConstr(
                    Q_load_t[uid, s, t] == gp.quicksum(q_load[uid, s, t, p] for p in P_idx),
                    name=f"C5a_Qload_{uid}_s{s}_t{t}",
                )
                model.addConstr(
                    Q_off_t[uid, s, t] == gp.quicksum(q_off[uid, s, t, p] for p in P_idx),
                    name=f"C5b_Qoff_{uid}_s{s}_t{t}",
                )
                model.addConstr(
                    Q_E_t[uid, s, t] == Q_load_t[uid, s, t] + Q_off_t[uid, s, t],
                    name=f"C5c_QE_{uid}_s{s}_t{t}",
                )
                model.addConstr(Q_E_t[uid, s, t] >= Q_E_min[uid] * u[uid, s, t], name=f"C6a_QE_lb_{uid}_s{s}_t{t}")
                model.addConstr(Q_E_t[uid, s, t] <= Q_E_max[uid] * u[uid, s, t], name=f"C6b_QE_ub_{uid}_s{s}_t{t}")
                model.addGenConstrPWL(
                    Q_E_t[uid, s, t],
                    var_cost_t[uid, s, t],
                    cost_breakpoints_x[uid],
                    cost_breakpoints_y[uid],
                    name=f"C6c_var_cost_pwl_{uid}_s{s}_t{t}",
                )
                model.addConstr(
                    Q_load_t[uid, s, t] <= Q_E_max[uid] - Q_self[uid, s, t],
                    name=f"C7_load_ub_{uid}_s{s}_t{t}",
                )
                model.addConstr(
                    Q_off_t[uid, s, t] == Q_self[uid, s, t],
                    name=f"C8_offload_eq_self_{uid}_s{s}_t{t}",
                )

                for p in P_idx:
                    model.addConstr(
                        q_load[uid, s, t, p] <= Q_E_max[uid] * delta_load[uid, p],
                        name=f"C3a_load_assign_{uid}_s{s}_t{t}_p{p}",
                    )
                    model.addConstr(
                        q_load[uid, s, t, p] <= Q_E_max[uid] * accept_load[uid, s, t, p],
                        name=f"C3b_load_accept_{uid}_s{s}_t{t}_p{p}",
                    )
                    model.addConstr(
                        q_off[uid, s, t, p] <= Q_E_max[uid] * delta_off[uid, p],
                        name=f"C3a_off_assign_{uid}_s{s}_t{t}_p{p}",
                    )
                    model.addConstr(
                        q_off[uid, s, t, p] <= Q_E_max[uid] * accept_off[uid, s, t, p],
                        name=f"C3b_off_accept_{uid}_s{s}_t{t}_p{p}",
                    )
                    model.addConstr(
                        p_load[uid, p] <= P_E_scenarios[s, t] * LF[uid] + M_load[uid, t, s] * (1 - accept_load[uid, s, t, p]),
                        name=f"C3c_load_price_clear_{uid}_s{s}_t{t}_p{p}",
                    )
                    model.addConstr(
                        p_off[uid, p] <= P_E_scenarios[s, t] * LF[uid] + M_off[uid, t, s] * (1 - accept_off[uid, s, t, p]),
                        name=f"C3d_off_price_clear_{uid}_s{s}_t{t}_p{p}",
                    )

                for f in F_idx:
                    model.addConstr(
                        Q_AS_tf[uid, s, t, f] == gp.quicksum(q_AS[uid, s, t, q, f] for q in Q_idx),
                        name=f"C5d_QAS_def_{uid}_s{s}_t{t}_f{f}",
                    )
                    model.addConstr(
                        Q_AS_tf[uid, s, t, f] <= R_f_max[uid][f] * u[uid, s, t],
                        name=f"C21_AS_cap_{uid}_s{s}_t{t}_f{f}",
                    )
                    model.addConstr(
                        Q_E_t[uid, s, t] >= Q_en_min[uid][f] - M_en[uid] * (1 - z_tf[uid, s, t, f]),
                        name=f"C22a_en_lb_{uid}_s{s}_t{t}_f{f}",
                    )
                    model.addConstr(
                        Q_E_t[uid, s, t] <= Q_en_max[uid][f] + M_en[uid] * (1 - z_tf[uid, s, t, f]),
                        name=f"C22b_en_ub_{uid}_s{s}_t{t}_f{f}",
                    )
                    model.addConstr(
                        Q_AS_tf[uid, s, t, f] <= M_resp[uid, f] * z_tf[uid, s, t, f],
                        name=f"C22c_AS_z_{uid}_s{s}_t{t}_f{f}",
                    )
                    for q in Q_idx:
                        model.addConstr(
                            q_AS[uid, s, t, q, f] <= Q_E_max[uid] * accept_as[uid, s, t, q, f],
                            name=f"C5e_AS_accept_{uid}_s{s}_t{t}_q{q}_f{f}",
                        )
                        model.addConstr(
                            p_AS[uid, q, f] <= P_AS_scenarios[s, t, f] + M_AS[t, f, s] * (1 - accept_as[uid, s, t, q, f]),
                            name=f"C5f_AS_price_clear_{uid}_s{s}_t{t}_q{q}_f{f}",
                        )

                for f in F_raise:
                    model.addConstr(
                        Q_AS_tf[uid, s, t, f] <= ramp_cap_raise[uid][f],
                        name=f"C23_raise_ramp_{uid}_s{s}_t{t}_f{f}",
                    )
                for f in F_lower:
                    model.addConstr(
                        Q_AS_tf[uid, s, t, f] <= ramp_cap_lower[uid][f],
                        name=f"C23_lower_ramp_{uid}_s{s}_t{t}_f{f}",
                    )

                model.addConstr(
                    Q_E_t[uid, s, t] + gp.quicksum(Q_AS_tf[uid, s, t, f] for f in F_raise)
                    <= Q_E_max[uid] * u[uid, s, t],
                    name=f"C24_raise_coopt_{uid}_s{s}_t{t}",
                )
                model.addConstr(
                    Q_E_t[uid, s, t] - gp.quicksum(Q_AS_tf[uid, s, t, f] for f in F_lower)
                    >= Q_E_min[uid] * u[uid, s, t],
                    name=f"C25_lower_coopt_{uid}_s{s}_t{t}",
                )

            for t in range(1, T):
                model.addConstr(
                    Q_E_t[uid, s, t] - Q_E_t[uid, s, t - 1] <= ramp_up_interval[uid],
                    name=f"C15_ramp_up_{uid}_s{s}_t{t}",
                )
                model.addConstr(
                    Q_E_t[uid, s, t - 1] - Q_E_t[uid, s, t] <= ramp_dn_interval[uid],
                    name=f"C16_ramp_dn_{uid}_s{s}_t{t}",
                )

            for t in T_idx:
                u_prev = u[uid, s, t - 1] if t > 0 else 1
                model.addConstr(v[uid, s, t] - w[uid, s, t] == u[uid, s, t] - u_prev, name=f"C26a_commit_{uid}_s{s}_t{t}")
                model.addConstr(v[uid, s, t] + w[uid, s, t] <= 1, name=f"C26b_commit_{uid}_s{s}_t{t}")

                lo_mut = max(0, t - MUT[uid] + 1)
                lo_mdt = max(0, t - MDT[uid] + 1)
                model.addConstr(
                    gp.quicksum(v[uid, s, s2] for s2 in range(lo_mut, t + 1)) <= u[uid, s, t],
                    name=f"C27_MUT_{uid}_s{s}_t{t}",
                )
                model.addConstr(
                    gp.quicksum(w[uid, s, s2] for s2 in range(lo_mdt, t + 1)) <= 1 - u[uid, s, t],
                    name=f"C28_MDT_{uid}_s{s}_t{t}",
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

    # [Change 5] Objective changed to expected-value stochastic profit.
    scenario_profit_expr = {}
    for s in S_idx:
        spot_rev_s = gp.quicksum(
            dt * P_E_scenarios[s, t] * LF[uid] * Q_E_t[uid, s, t]
            for uid in unit_ids for t in T_idx
        )
        fcas_rev_s = gp.quicksum(
            dt * P_AS_scenarios[s, t, f] * Q_AS_tf[uid, s, t, f]
            for uid in unit_ids for t in T_idx for f in F_idx
        )
        var_cost_s = gp.quicksum(var_cost_t[uid, s, t] for uid in unit_ids for t in T_idx)
        startup_cost_s = gp.quicksum(C_SU[uid] * v[uid, s, t] for uid in unit_ids for t in T_idx)
        scenario_profit_expr[s] = spot_rev_s + fcas_rev_s - var_cost_s - startup_cost_s

    expected_profit = gp.quicksum(scenario_probabilities[s] * scenario_profit_expr[s] for s in S_idx)
    model.setObjective(expected_profit, GRB.MAXIMIZE)
    model.optimize()

    results = {
        "status": model.Status,
        "unit_ids": unit_ids,
        "scenario_probabilities": scenario_probabilities.copy(),
        "n_scenarios": S,
    }
    if model.Status not in (GRB.OPTIMAL, GRB.TIME_LIMIT):
        print(f"[WARNING] Model status: {model.Status}. No feasible solution found.")
        return results

    # [Change 6] Added scenario-level extraction plus expected-value summaries.
    scenarios_out = {}
    expected_portfolio_q_e = np.zeros(T)
    expected_portfolio_q_self = np.zeros(T)
    expected_portfolio_q_load = np.zeros(T)
    expected_portfolio_q_off = np.zeros(T)
    expected_portfolio_q_as = np.zeros((T, F))
    expected_portfolio_u = np.zeros(T)
    expected_portfolio_v = np.zeros(T)
    expected_portfolio_w = np.zeros(T)
    expected_total_spot = 0.0
    expected_total_offload = 0.0
    expected_total_fcas = 0.0
    expected_total_var = 0.0
    expected_total_var_exact = 0.0
    expected_total_startup = 0.0

    units_out = {}
    for uid in unit_ids:
        unit = {}
        unit["metadata"] = unit_params[uid].get("metadata", {})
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

        expected_Q_E = np.zeros(T)
        expected_Q_self = np.zeros(T)
        expected_Q_load = np.zeros(T)
        expected_Q_off = np.zeros(T)
        expected_u = np.zeros(T)
        expected_v = np.zeros(T)
        expected_w = np.zeros(T)
        expected_Q_AS = np.zeros((T, F))
        expected_spot = 0.0
        expected_offload_cost = 0.0
        expected_fcas = 0.0
        expected_var = 0.0
        expected_var_exact = 0.0
        expected_startup = 0.0

        unit_scenarios = {}
        for s in S_idx:
            prob = scenario_probabilities[s]
            unit_s = {}
            unit_s["Q_E"] = np.array([Q_E_t[uid, s, t].X for t in T_idx])
            unit_s["Q_self"] = np.array([Q_self[uid, s, t].X for t in T_idx])
            unit_s["Q_load"] = np.array([Q_load_t[uid, s, t].X for t in T_idx])
            unit_s["Q_off"] = np.array([Q_off_t[uid, s, t].X for t in T_idx])
            unit_s["u"] = np.array([u[uid, s, t].X for t in T_idx])
            unit_s["v"] = np.array([v[uid, s, t].X for t in T_idx])
            unit_s["w"] = np.array([w[uid, s, t].X for t in T_idx])
            unit_s["Q_AS"] = np.array([[Q_AS_tf[uid, s, t, f].X for f in F_idx] for t in T_idx])
            unit_s["q_load"] = np.array([[q_load[uid, s, t, p].X for p in P_idx] for t in T_idx])
            unit_s["q_off"] = np.array([[q_off[uid, s, t, p].X for p in P_idx] for t in T_idx])
            unit_s["q_AS"] = np.array([[[q_AS[uid, s, t, q, f].X for f in F_idx] for q in Q_idx] for t in T_idx])

            unit_s["spot_revenue"] = dt * float(sum(P_E_scenarios[s, t] * LF[uid] * unit_s["Q_E"][t] for t in T_idx))
            unit_s["offload_cost"] = dt * float(
                sum(
                    p_off_vals[p] * unit_s["Q_off"][t]
                    for t in T_idx for p in P_idx
                    if delta_off_vals[p] > 0.5
                )
            )
            unit_s["fcas_revenue"] = dt * float(
                sum(P_AS_scenarios[s, t, f] * unit_s["Q_AS"][t, f] for t in T_idx for f in F_idx)
            )
            unit_s["variable_cost"] = float(sum(var_cost_t[uid, s, t].X for t in T_idx))
            unit_s["variable_cost_exact"] = float(sum(interval_variable_cost_exact(uid, unit_s["Q_E"][t]) for t in T_idx))
            unit_s["variable_cost_pwl_error"] = unit_s["variable_cost"] - unit_s["variable_cost_exact"]
            unit_s["startup_cost"] = float(sum(C_SU[uid] * unit_s["v"][t] for t in T_idx))
            unit_s["n_starts"] = int(round(unit_s["v"].sum()))
            unit_s["profit_from_components"] = (
                unit_s["spot_revenue"] +
                unit_s["fcas_revenue"] -
                unit_s["variable_cost"] -
                unit_s["startup_cost"]
            )

            unit_scenarios[s] = unit_s

            expected_Q_E += prob * unit_s["Q_E"]
            expected_Q_self += prob * unit_s["Q_self"]
            expected_Q_load += prob * unit_s["Q_load"]
            expected_Q_off += prob * unit_s["Q_off"]
            expected_u += prob * unit_s["u"]
            expected_v += prob * unit_s["v"]
            expected_w += prob * unit_s["w"]
            expected_Q_AS += prob * unit_s["Q_AS"]
            expected_spot += prob * unit_s["spot_revenue"]
            expected_offload_cost += prob * unit_s["offload_cost"]
            expected_fcas += prob * unit_s["fcas_revenue"]
            expected_var += prob * unit_s["variable_cost"]
            expected_var_exact += prob * unit_s["variable_cost_exact"]
            expected_startup += prob * unit_s["startup_cost"]

        unit["scenarios"] = unit_scenarios
        unit["Q_E"] = expected_Q_E
        unit["Q_self"] = expected_Q_self
        unit["Q_load"] = expected_Q_load
        unit["Q_off"] = expected_Q_off
        unit["u"] = expected_u
        unit["v"] = expected_v
        unit["w"] = expected_w
        unit["Q_AS"] = expected_Q_AS
        unit["spot_revenue"] = expected_spot
        unit["offload_cost"] = expected_offload_cost
        unit["fcas_revenue"] = expected_fcas
        unit["variable_cost"] = expected_var
        unit["variable_cost_exact"] = expected_var_exact
        unit["variable_cost_pwl_error"] = expected_var - expected_var_exact
        unit["startup_cost"] = expected_startup
        unit["n_starts"] = int(round(expected_v.sum()))
        unit["profit_from_components"] = (
            unit["spot_revenue"] +
            unit["fcas_revenue"] -
            unit["variable_cost"] -
            unit["startup_cost"]
        )

        units_out[uid] = unit
        expected_portfolio_q_e += unit["Q_E"]
        expected_portfolio_q_self += unit["Q_self"]
        expected_portfolio_q_load += unit["Q_load"]
        expected_portfolio_q_off += unit["Q_off"]
        expected_portfolio_q_as += unit["Q_AS"]
        expected_portfolio_u += unit["u"]
        expected_portfolio_v += unit["v"]
        expected_portfolio_w += unit["w"]

        expected_total_spot += unit["spot_revenue"]
        expected_total_offload += unit["offload_cost"]
        expected_total_fcas += unit["fcas_revenue"]
        expected_total_var += unit["variable_cost"]
        expected_total_var_exact += unit["variable_cost_exact"]
        expected_total_startup += unit["startup_cost"]

    for s in S_idx:
        scenario_q_e = np.zeros(T)
        scenario_q_self = np.zeros(T)
        scenario_q_load = np.zeros(T)
        scenario_q_off = np.zeros(T)
        scenario_q_as = np.zeros((T, F))
        scenario_u = np.zeros(T)
        scenario_v = np.zeros(T)
        scenario_w = np.zeros(T)
        scenario_spot = 0.0
        scenario_offload = 0.0
        scenario_fcas = 0.0
        scenario_var = 0.0
        scenario_var_exact = 0.0
        scenario_startup = 0.0

        for uid in unit_ids:
            us = units_out[uid]["scenarios"][s]
            scenario_q_e += us["Q_E"]
            scenario_q_self += us["Q_self"]
            scenario_q_load += us["Q_load"]
            scenario_q_off += us["Q_off"]
            scenario_q_as += us["Q_AS"]
            scenario_u += us["u"]
            scenario_v += us["v"]
            scenario_w += us["w"]
            scenario_spot += us["spot_revenue"]
            scenario_offload += us["offload_cost"]
            scenario_fcas += us["fcas_revenue"]
            scenario_var += us["variable_cost"]
            scenario_var_exact += us["variable_cost_exact"]
            scenario_startup += us["startup_cost"]

        scenarios_out[s] = {
            "probability": float(scenario_probabilities[s]),
            "Q_E": scenario_q_e,
            "Q_self": scenario_q_self,
            "Q_load": scenario_q_load,
            "Q_off": scenario_q_off,
            "Q_AS": scenario_q_as,
            "u": scenario_u,
            "v": scenario_v,
            "w": scenario_w,
            "spot_revenue": scenario_spot,
            "offload_cost": scenario_offload,
            "fcas_revenue": scenario_fcas,
            "variable_cost": scenario_var,
            "variable_cost_exact": scenario_var_exact,
            "variable_cost_pwl_error": scenario_var - scenario_var_exact,
            "startup_cost": scenario_startup,
            "n_starts": int(round(scenario_v.sum())),
            "profit_from_components": scenario_spot + scenario_fcas - scenario_var - scenario_startup,
        }

    portfolio = {
        "objective": model.ObjVal,
        "Q_E": expected_portfolio_q_e,
        "Q_self": expected_portfolio_q_self,
        "Q_load": expected_portfolio_q_load,
        "Q_off": expected_portfolio_q_off,
        "Q_AS": expected_portfolio_q_as,
        "u": expected_portfolio_u,
        "v": expected_portfolio_v,
        "w": expected_portfolio_w,
        "spot_revenue": expected_total_spot,
        "offload_cost": expected_total_offload,
        "fcas_revenue": expected_total_fcas,
        "variable_cost": expected_total_var,
        "variable_cost_exact": expected_total_var_exact,
        "variable_cost_pwl_error": expected_total_var - expected_total_var_exact,
        "startup_cost": expected_total_startup,
        "n_starts": int(round(expected_portfolio_v.sum())),
        "profit_from_components": expected_total_spot + expected_total_fcas - expected_total_var - expected_total_startup,
        "scenarios": scenarios_out,
    }

    results.update(portfolio)
    results["units"] = units_out

    print("=" * 60)
    print("  Bayswater Portfolio Optimisation — Summary")
    print("=" * 60)
    print(f"  Solver status            : {model.Status}")
    print(f"  Number of scenarios      : {S}")
    print(f"  Expected total profit    : ${results['objective']:,.2f}")
    print(f"  Expected spot revenue    : ${results['spot_revenue']:,.2f}")
    print(f"  Expected FCAS revenue    : ${results['fcas_revenue']:,.2f}")
    print(f"  Expected variable cost   : ${results['variable_cost']:,.2f} (PWL)")
    print(f"  Expected var cost exact  : ${results['variable_cost_exact']:,.2f}")
    print(f"  Expected PWL cost error  : ${results['variable_cost_pwl_error']:,.2f}")
    print(f"  Expected startup cost    : ${results['startup_cost']:,.2f}")
    print(f"  Profit from parts        : ${results['profit_from_components']:,.2f}")
    print("-" * 60)
    for uid in unit_ids:
        unit = units_out[uid]
        print(
            f"  {uid}: exp avg MW={unit['Q_E'].mean():.2f}, "
            f"exp online={unit['u'].sum():.2f}/{T}, exp starts={unit['n_starts']}, "
            f"exp profit=${unit['profit_from_components']:,.2f}"
        )
    print("=" * 60)
    return results