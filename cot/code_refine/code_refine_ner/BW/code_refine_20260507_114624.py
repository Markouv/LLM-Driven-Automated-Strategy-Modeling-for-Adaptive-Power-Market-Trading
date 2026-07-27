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
    # [Change 1] Refined logic uses cleaned/scenario-based prices rather than direct deterministic energy bid-clearing inputs.
    P_E_hat_raw = np.asarray(boundary_conditions["P_E_hat"], dtype=float)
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

    if cost_pwl_segments < 1:
        raise ValueError("cost_pwl_segments must be at least 1")
    if P_E_hat_raw.shape != (T,):
        raise ValueError("P_E_hat must be shape (48,)")

    # [Change 1] Parse refined forecast-correction and scenario inputs with deterministic fallback preserving runnability.
    b_E_roll = float(boundary_conditions.get("b_E_roll", 0.0))
    l_E_clip = float(boundary_conditions.get("l_E_clip", -np.inf))
    u_E_clip = float(boundary_conditions.get("u_E_clip", np.inf))
    P_E_tilde = np.clip(P_E_hat_raw + b_E_roll, P_E_hat_raw + l_E_clip, P_E_hat_raw + u_E_clip)

    P_E_scenarios_input = boundary_conditions.get("P_E_scenarios", None)
    epsilon_scenarios_input = boundary_conditions.get("epsilon_scenarios", None)
    scenario_probabilities_input = boundary_conditions.get("scenario_probabilities", None)

    if P_E_scenarios_input is not None:
        P_E_scenarios = np.asarray(P_E_scenarios_input, dtype=float)
        if P_E_scenarios.ndim != 2 or P_E_scenarios.shape[0] != T:
            raise ValueError("P_E_scenarios must be shape (48, S)")
    elif epsilon_scenarios_input is not None:
        epsilon_scenarios = np.asarray(epsilon_scenarios_input, dtype=float)
        if epsilon_scenarios.ndim != 2 or epsilon_scenarios.shape[0] != T:
            raise ValueError("epsilon_scenarios must be shape (48, S)")
        P_E_scenarios = P_E_tilde[:, None] + epsilon_scenarios
    else:
        P_E_scenarios = P_E_tilde[:, None]

    S = P_E_scenarios.shape[1]

    if scenario_probabilities_input is None:
        scenario_probabilities = np.full(S, 1.0 / S, dtype=float)
    else:
        scenario_probabilities = np.asarray(scenario_probabilities_input, dtype=float)
        if scenario_probabilities.shape != (S,):
            raise ValueError("scenario_probabilities must be shape (S,)")
        if np.any(scenario_probabilities < 0):
            raise ValueError("scenario_probabilities must be nonnegative")
        prob_sum = float(np.sum(scenario_probabilities))
        if prob_sum <= 0:
            raise ValueError("scenario_probabilities must sum to a positive value")
        scenario_probabilities = scenario_probabilities / prob_sum

    P_AS_hat_input = boundary_conditions["P_AS_hat"]
    P_AS_hat_arr = np.asarray(P_AS_hat_input, dtype=float)
    # [Change 1] Support both original deterministic FCAS forecast input and refined scenario FCAS forecasts.
    if P_AS_hat_arr.shape == (T, F):
        P_AS_forecast_for_clearing = P_AS_hat_arr
        P_AS_scenarios = P_AS_hat_arr[:, :, None]
    elif P_AS_hat_arr.ndim == 3 and P_AS_hat_arr.shape[0] == T and P_AS_hat_arr.shape[1] == F:
        if P_AS_hat_arr.shape[2] != S:
            raise ValueError("If P_AS_hat is scenario-based, its third dimension must match number of energy scenarios")
        P_AS_forecast_for_clearing = np.sum(P_AS_hat_arr * scenario_probabilities[None, None, :], axis=2)
        P_AS_scenarios = P_AS_hat_arr
    else:
        raise ValueError("P_AS_hat must be shape (48, 10) or (48, 10, S)")

    expected_P_E = np.sum(P_E_scenarios * scenario_probabilities[None, :], axis=1)
    expected_P_AS = np.sum(P_AS_scenarios * scenario_probabilities[None, None, :], axis=2)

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

    # [Change 1] Parse new ramp-buffer, derating, and bid-reconstruction parameters with safe defaults.
    eta_up = {uid: float(unit_params[uid].get("eta_up", 0.0)) for uid in unit_ids}
    eta_dn = {uid: float(unit_params[uid].get("eta_dn", 0.0)) for uid in unit_ids}
    lambda_ramp = float(boundary_conditions.get("lambda_ramp", 0.0))
    m_raise = {uid: np.asarray(unit_params[uid].get("m_raise", np.zeros(F)), dtype=float) for uid in unit_ids}
    m_lower = {uid: np.asarray(unit_params[uid].get("m_lower", np.zeros(F)), dtype=float) for uid in unit_ids}
    beta_raise = {uid: np.asarray(unit_params[uid].get("beta_raise", np.ones(F)), dtype=float) for uid in unit_ids}
    beta_lower = {uid: np.asarray(unit_params[uid].get("beta_lower", np.ones(F)), dtype=float) for uid in unit_ids}
    rho_p_input = np.asarray(boundary_conditions.get("rho_p", np.zeros(P)), dtype=float)
    if rho_p_input.shape != (P,):
        raise ValueError("rho_p must be shape (10,)")
    rho_p = rho_p_input
    Q_bar_input = boundary_conditions.get("Q_bar", None)
    Q_bar = {}
    for uid in unit_ids:
        if m_raise[uid].shape != (F,) or m_lower[uid].shape != (F,) or beta_raise[uid].shape != (F,) or beta_lower[uid].shape != (F,):
            raise ValueError(f"m_raise/m_lower/beta_raise/beta_lower for {uid} must be shape ({F},)")
        if Q_bar_input is not None and uid in Q_bar_input:
            arr = np.asarray(Q_bar_input[uid], dtype=float)
            if arr.shape != (P + 1,):
                raise ValueError(f"Q_bar[{uid}] must be shape ({P + 1},)")
            Q_bar[uid] = arr
        else:
            Q_bar[uid] = np.linspace(0.0, Q_E_max[uid], P + 1)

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

    # [Change 8] Refined post-optimization bid reconstruction uses marginal cost plus risk premium.
    def marginal_cost(uid: str, q: float) -> float:
        return (
            (c_fuel[uid] / LF[uid]) *
            (e_heat_a[uid] + 2.0 * e_heat_b[uid] * q + 3.0 * e_heat_c[uid] * q * q) +
            c_VOC[uid]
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

    # [Change 2] Remove core energy bid-band optimisation variables per refined logic.
    p_AS = model.addVars(unit_ids, Q_idx, F_idx, lb=0.0, ub=P_MPC, vtype=GRB.CONTINUOUS, name="p_AS")
    accept_as = model.addVars(unit_ids, T_idx, Q_idx, F_idx, vtype=GRB.BINARY, name="accept_as")

    Q_self = model.addVars(unit_ids, T_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_self")
    # [Change 4] Energy dispatch is now directly optimised, not built from load/off bands.
    Q_E_t = model.addVars(unit_ids, T_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_E_t")
    q_AS = model.addVars(unit_ids, T_idx, Q_idx, F_idx, lb=0.0, ub=max_q_e, vtype=GRB.INTEGER, name="q_AS")
    u = model.addVars(unit_ids, T_idx, vtype=GRB.BINARY, name="u")
    v = model.addVars(unit_ids, T_idx, vtype=GRB.BINARY, name="v")
    w = model.addVars(unit_ids, T_idx, vtype=GRB.BINARY, name="w")

    var_cost_t = model.addVars(unit_ids, T_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="var_cost_t")
    Q_AS_tf = model.addVars(unit_ids, T_idx, F_idx, lb=0.0, ub=max_r_f, vtype=GRB.CONTINUOUS, name="Q_AS_tf")
    # [Change 3] Add ramp slack variables from refined logic.
    s_up = model.addVars(unit_ids, range(1, T), lb=0.0, vtype=GRB.CONTINUOUS, name="s_up")
    s_dn = model.addVars(unit_ids, range(1, T), lb=0.0, vtype=GRB.CONTINUOUS, name="s_dn")
    # [Change 3] Add continuous FCAS derating variables replacing binary FCAS eligibility.
    H_raise = model.addVars(unit_ids, T_idx, F_raise, lb=0.0, vtype=GRB.CONTINUOUS, name="H_raise")
    H_lower = model.addVars(unit_ids, T_idx, F_lower, lb=0.0, vtype=GRB.CONTINUOUS, name="H_lower")

    for uid in unit_ids:
        for t in T_idx:
            model.addConstr(Q_self[uid, t] >= Q_E_min[uid] * u[uid, t], name=f"C4a_self_lb_{uid}_t{t}")
            model.addConstr(Q_self[uid, t] <= Q_E_max[uid] * u[uid, t], name=f"C4b_self_ub_{uid}_t{t}")

            # [Change 4] Direct energy dispatch bounds per refined logic.
            model.addConstr(Q_E_t[uid, t] >= Q_E_min[uid] * u[uid, t], name=f"C6a_QE_lb_{uid}_t{t}")
            model.addConstr(Q_E_t[uid, t] <= Q_E_max[uid] * u[uid, t], name=f"C6b_QE_ub_{uid}_t{t}")
            model.addGenConstrPWL(
                Q_E_t[uid, t],
                var_cost_t[uid, t],
                cost_breakpoints_x[uid],
                cost_breakpoints_y[uid],
                name=f"C6c_var_cost_pwl_{uid}_t{t}",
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
                for q in Q_idx:
                    model.addConstr(
                        q_AS[uid, t, q, f] <= Q_E_max[uid] * accept_as[uid, t, q, f],
                        name=f"C5e_AS_accept_{uid}_t{t}_q{q}_f{f}",
                    )
                    model.addConstr(
                        p_AS[uid, q, f] <= P_AS_forecast_for_clearing[t, f] + M_big * (1 - accept_as[uid, t, q, f]),
                        name=f"C5f_AS_price_clear_{uid}_t{t}_q{q}_f{f}",
                    )

            for f in F_raise:
                model.addConstr(
                    Q_AS_tf[uid, t, f] <= ramp_cap_raise[uid][f],
                    name=f"C23_raise_ramp_{uid}_t{t}_f{f}",
                )
                # [Change 5] Continuous raise enablement derating constraints.
                model.addConstr(
                    H_raise[uid, t, f] <= Q_en_max[uid][f] - Q_E_t[uid, t] - m_raise[uid][f],
                    name=f"C22a_raise_headroom_{uid}_t{t}_f{f}",
                )
                model.addConstr(
                    Q_AS_tf[uid, t, f] <= beta_raise[uid][f] * H_raise[uid, t, f],
                    name=f"C22b_raise_derate_{uid}_t{t}_f{f}",
                )
            for f in F_lower:
                model.addConstr(
                    Q_AS_tf[uid, t, f] <= ramp_cap_lower[uid][f],
                    name=f"C23_lower_ramp_{uid}_t{t}_f{f}",
                )
                # [Change 5] Continuous lower enablement derating constraints.
                model.addConstr(
                    H_lower[uid, t, f] <= Q_E_t[uid, t] - Q_en_min[uid][f] - m_lower[uid][f],
                    name=f"C22c_lower_footroom_{uid}_t{t}_f{f}",
                )
                model.addConstr(
                    Q_AS_tf[uid, t, f] <= beta_lower[uid][f] * H_lower[uid, t, f],
                    name=f"C22d_lower_derate_{uid}_t{t}_f{f}",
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

        for q in range(Q_bands - 1):
            for f in F_idx:
                model.addConstr(
                    p_AS[uid, q + 1, f] >= p_AS[uid, q, f],
                    name=f"C19_AS_mono_{uid}_q{q}_f{f}",
                )

        for t in range(1, T):
            # [Change 6] Buffered ramp constraints with slack penalties.
            model.addConstr(
                Q_E_t[uid, t] - Q_E_t[uid, t - 1] <= (1.0 - eta_up[uid]) * ramp_up_interval[uid] + s_up[uid, t],
                name=f"C15_ramp_up_buffered_{uid}_t{t}",
            )
            model.addConstr(
                Q_E_t[uid, t - 1] - Q_E_t[uid, t] <= (1.0 - eta_dn[uid]) * ramp_dn_interval[uid] + s_dn[uid, t],
                name=f"C16_ramp_dn_buffered_{uid}_t{t}",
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

    # [Change 7] Scenario-weighted expected revenue objective from refined logic.
    spot_rev = gp.quicksum(
        scenario_probabilities[omega] * dt * P_E_scenarios[t, omega] * LF[uid] * Q_E_t[uid, t]
        for omega in S_idx for uid in unit_ids for t in T_idx
    )
    fcas_rev = gp.quicksum(
        scenario_probabilities[omega] * dt * P_AS_scenarios[t, f, omega] * Q_AS_tf[uid, t, f]
        for omega in S_idx for uid in unit_ids for t in T_idx for f in F_idx
    )
    var_cost = gp.quicksum(var_cost_t[uid, t] for uid in unit_ids for t in T_idx)
    startup_cost_expr = gp.quicksum(C_SU[uid] * v[uid, t] for uid in unit_ids for t in T_idx)
    ramp_penalty_expr = lambda_ramp * gp.quicksum(
        s_up[uid, t] + s_dn[uid, t] for uid in unit_ids for t in range(1, T)
    )
    model.setObjective(spot_rev + fcas_rev - var_cost - startup_cost_expr - ramp_penalty_expr, GRB.MAXIMIZE)
    model.optimize()

    results = {"status": model.Status, "unit_ids": unit_ids}
    if model.Status not in (GRB.OPTIMAL, GRB.TIME_LIMIT):
        print(f"[WARNING] Model status: {model.Status}. No feasible solution found.")
        return results

    portfolio_q_e = np.zeros(T)
    portfolio_q_self = np.zeros(T)
    portfolio_q_as = np.zeros((T, F))
    portfolio_u = np.zeros(T)
    portfolio_v = np.zeros(T)
    portfolio_w = np.zeros(T)
    portfolio_s_up = np.zeros(T)
    portfolio_s_dn = np.zeros(T)
    units_out = {}
    total_spot = 0.0
    total_fcas = 0.0
    total_var = 0.0
    total_var_exact = 0.0
    total_startup = 0.0
    total_ramp_penalty = 0.0

    for uid in unit_ids:
        unit = {}
        unit["metadata"] = unit_params[uid].get("metadata", {})
        unit["Q_E"] = np.array([Q_E_t[uid, t].X for t in T_idx])
        unit["Q_self"] = np.array([Q_self[uid, t].X for t in T_idx])
        unit["u"] = np.array([u[uid, t].X for t in T_idx])
        unit["v"] = np.array([v[uid, t].X for t in T_idx])
        unit["w"] = np.array([w[uid, t].X for t in T_idx])
        unit["Q_AS"] = np.array([[Q_AS_tf[uid, t, f].X for f in F_idx] for t in T_idx])
        unit["q_AS"] = np.array([[[q_AS[uid, t, q, f].X for f in F_idx] for q in Q_idx] for t in T_idx])
        unit["s_up"] = np.array([0.0] + [s_up[uid, t].X for t in range(1, T)])
        unit["s_dn"] = np.array([0.0] + [s_dn[uid, t].X for t in range(1, T)])
        unit["H_raise"] = np.array([[H_raise[uid, t, f].X if f in F_raise else np.nan for f in F_idx] for t in T_idx])
        unit["H_lower"] = np.array([[H_lower[uid, t, f].X if f in F_lower else np.nan for f in F_idx] for t in T_idx])

        p_as_vals = np.array([[p_AS[uid, q, f].X for f in F_idx] for q in Q_idx])
        unit["p_AS"] = p_as_vals

        # [Change 8] Post-optimization energy bid reconstruction.
        p_bid = np.array([marginal_cost(uid, float(Q_bar[uid][p + 1])) + rho_p[p] for p in P_idx])
        q_bid = np.zeros((T, P))
        for t in T_idx:
            q_e_val = unit["Q_E"][t]
            for p in P_idx:
                band_width = Q_bar[uid][p + 1] - Q_bar[uid][p]
                q_bid[t, p] = max(0.0, min(band_width, q_e_val - Q_bar[uid][p]))
        unit["p_bid"] = p_bid
        unit["q_bid"] = q_bid
        unit["Q_bar"] = Q_bar[uid].copy()

        unit["spot_revenue"] = dt * float(
            sum(expected_P_E[t] * LF[uid] * unit["Q_E"][t] for t in T_idx)
        )
        unit["fcas_revenue"] = dt * float(
            sum(expected_P_AS[t, f] * unit["Q_AS"][t, f] for t in T_idx for f in F_idx)
        )
        unit["variable_cost"] = float(sum(var_cost_t[uid, t].X for t in T_idx))
        unit["variable_cost_exact"] = float(sum(interval_variable_cost_exact(uid, unit["Q_E"][t]) for t in T_idx))
        unit["variable_cost_pwl_error"] = unit["variable_cost"] - unit["variable_cost_exact"]
        unit["startup_cost"] = float(sum(C_SU[uid] * unit["v"][t] for t in T_idx))
        unit["ramp_penalty"] = float(lambda_ramp * np.sum(unit["s_up"][1:] + unit["s_dn"][1:]))
        unit["n_starts"] = int(round(unit["v"].sum()))
        unit["profit_from_components"] = (
            unit["spot_revenue"] +
            unit["fcas_revenue"] -
            unit["variable_cost"] -
            unit["startup_cost"] -
            unit["ramp_penalty"]
        )

        units_out[uid] = unit
        portfolio_q_e += unit["Q_E"]
        portfolio_q_self += unit["Q_self"]
        portfolio_q_as += unit["Q_AS"]
        portfolio_u += unit["u"]
        portfolio_v += unit["v"]
        portfolio_w += unit["w"]
        portfolio_s_up += unit["s_up"]
        portfolio_s_dn += unit["s_dn"]

        total_spot += unit["spot_revenue"]
        total_fcas += unit["fcas_revenue"]
        total_var += unit["variable_cost"]
        total_var_exact += unit["variable_cost_exact"]
        total_startup += unit["startup_cost"]
        total_ramp_penalty += unit["ramp_penalty"]

    portfolio = {
        "objective": model.ObjVal,
        "Q_E": portfolio_q_e,
        "Q_self": portfolio_q_self,
        "Q_AS": portfolio_q_as,
        "u": portfolio_u,
        "v": portfolio_v,
        "w": portfolio_w,
        "s_up": portfolio_s_up,
        "s_dn": portfolio_s_dn,
        "spot_revenue": total_spot,
        "fcas_revenue": total_fcas,
        "variable_cost": total_var,
        "variable_cost_exact": total_var_exact,
        "variable_cost_pwl_error": total_var - total_var_exact,
        "startup_cost": total_startup,
        "ramp_penalty": total_ramp_penalty,
        "n_starts": int(round(portfolio_v.sum())),
        "profit_from_components": total_spot + total_fcas - total_var - total_startup - total_ramp_penalty,
        "expected_P_E": expected_P_E,
        "expected_P_AS": expected_P_AS,
        "P_E_tilde": P_E_tilde,
        "P_E_scenarios": P_E_scenarios,
        "P_AS_scenarios": P_AS_scenarios,
        "scenario_probabilities": scenario_probabilities,
    }

    results.update(portfolio)
    results["units"] = units_out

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