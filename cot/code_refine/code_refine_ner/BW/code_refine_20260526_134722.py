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

    # [Change 1] Add rolling-horizon and robust valuation parameters required by the refined logic.
    L_step = 4
    L_hor = 16
    rolling_epochs = list(range(0, T, L_step))
    bias_term = float(boundary_conditions.get("bias_term", 7.39))
    sigma_term = float(boundary_conditions.get("sigma_term", 23.16))
    lambda_rob = float(boundary_conditions.get("lambda_rob", 0.5))
    theta_default = np.full(P, 1.0 / P)
    theta_p = np.asarray(boundary_conditions.get("theta_p", theta_default), dtype=float)
    if theta_p.shape != (P,):
        raise ValueError(f"theta_p must be shape ({P},)")
    if np.any(theta_p < -1e-12):
        raise ValueError("theta_p must be nonnegative")
    if not np.isclose(theta_p.sum(), 1.0, atol=1e-8):
        raise ValueError("theta_p must sum to 1")
    delta_ladder_default = np.arange(P, dtype=float)
    delta_ladder = np.asarray(boundary_conditions.get("delta_ladder", delta_ladder_default), dtype=float)
    if delta_ladder.shape != (P,):
        raise ValueError(f"delta_ladder must be shape ({P},)")
    if np.any(np.diff(delta_ladder) < -1e-12):
        raise ValueError("delta_ladder must be nondecreasing")

    if cost_pwl_segments < 1:
        raise ValueError("cost_pwl_segments must be at least 1")
    if P_E_hat.shape != (T,):
        raise ValueError("P_E_hat must be shape (48,)")
    if P_AS_hat.shape != (T, F):
        raise ValueError("P_AS_hat must be shape (48, 10)")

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

    # [Change 6] Add marginal cost function for ex-post bid price construction.
    def marginal_cost(uid: str, q: float) -> float:
        return (
            (c_fuel[uid] / LF[uid]) * (
                e_heat_a[uid] +
                2.0 * e_heat_b[uid] * q +
                3.0 * e_heat_c[uid] * q * q
            ) +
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

    # [Change 1] Robust internal energy valuation used in the rolling objective.
    P_E_adj = P_E_hat + bias_term
    tilde_P_E = np.maximum(P_MFP, P_E_adj - lambda_rob * sigma_term)

    # [Change 3] Rolling implementation state containers.
    committed_Q_E = {uid: np.zeros(T) for uid in unit_ids}
    committed_Q_self = {uid: np.zeros(T) for uid in unit_ids}
    committed_Q_AS = {uid: np.zeros((T, F)) for uid in unit_ids}
    committed_u = {uid: np.zeros(T) for uid in unit_ids}
    committed_v = {uid: np.zeros(T) for uid in unit_ids}
    committed_w = {uid: np.zeros(T) for uid in unit_ids}
    committed_var_cost = {uid: np.zeros(T) for uid in unit_ids}
    committed_z_tf = {uid: np.zeros((T, F)) for uid in unit_ids}
    committed_q_AS = {uid: np.zeros((T, Q_bands, F)) for uid in unit_ids}
    committed_accept_as = {uid: np.zeros((T, Q_bands, F)) for uid in unit_ids}
    committed_p_AS = {uid: np.full((Q_bands, F), np.nan) for uid in unit_ids}

    # [Change 3] Maintain rolling state from implemented history.
    prev_u_fix = {uid: 1 for uid in unit_ids}
    prev_Q_E_fix = {uid: 0.0 for uid in unit_ids}
    startup_history = {uid: [] for uid in unit_ids}
    shutdown_history = {uid: [] for uid in unit_ids}

    for d in rolling_epochs:
        horizon_end = min(d + L_hor, T)
        horizon_t = list(range(d, horizon_end))
        if not horizon_t:
            continue
        implement_end = min(d + L_step, T)
        implement_t = list(range(d, implement_end))

        model = gp.Model(f"NEM_Joint_Bidding_Portfolio_d{d+1}")
        model.setParam("TimeLimit", time_limit)
        model.setParam("MIPGap", mip_gap)
        model.setParam("OutputFlag", 1)

        H_idx = horizon_t
        Q_idx = range(Q_bands)
        F_idx = range(F)

        max_q_e = max(Q_E_max.values())
        max_r_f = max(float(np.max(R_f_max[uid])) for uid in unit_ids)

        # [Change 2] Remove endogenous energy bid variables from the core optimisation.
        p_AS = model.addVars(unit_ids, Q_idx, F_idx, lb=0.0, ub=P_MPC, vtype=GRB.CONTINUOUS, name="p_AS")
        accept_as = model.addVars(unit_ids, H_idx, Q_idx, F_idx, vtype=GRB.BINARY, name="accept_as")

        Q_self = model.addVars(unit_ids, H_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_self")
        q_AS = model.addVars(unit_ids, H_idx, Q_idx, F_idx, lb=0.0, ub=max_q_e, vtype=GRB.INTEGER, name="q_AS")
        u = model.addVars(unit_ids, H_idx, vtype=GRB.BINARY, name="u")
        v = model.addVars(unit_ids, H_idx, vtype=GRB.BINARY, name="v")
        w = model.addVars(unit_ids, H_idx, vtype=GRB.BINARY, name="w")

        Q_E_t = model.addVars(unit_ids, H_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_E_t")
        var_cost_t = model.addVars(unit_ids, H_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="var_cost_t")
        Q_AS_tf = model.addVars(unit_ids, H_idx, F_idx, lb=0.0, ub=max_r_f, vtype=GRB.CONTINUOUS, name="Q_AS_tf")
        z_tf = model.addVars(unit_ids, H_idx, F_idx, vtype=GRB.BINARY, name="z_tf")

        for uid in unit_ids:
            # [Change 4] Rolling carry-over terms for MUT/MDT.
            gamma_up = {}
            gamma_dn = {}
            for t in H_idx:
                gamma_up[t] = sum(1 for s in startup_history[uid] if s <= t and t - s < MUT[uid])
                gamma_dn[t] = sum(1 for s in shutdown_history[uid] if s <= t and t - s < MDT[uid])

            for t in H_idx:
                # [Change 2] Core physical generation bounds only.
                model.addConstr(Q_self[uid, t] >= Q_E_min[uid] * u[uid, t], name=f"C4a_self_lb_{uid}_t{t}")
                model.addConstr(Q_self[uid, t] <= Q_E_max[uid] * u[uid, t], name=f"C4b_self_ub_{uid}_t{t}")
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

            for q in range(Q_bands - 1):
                for f in F_idx:
                    model.addConstr(
                        p_AS[uid, q + 1, f] >= p_AS[uid, q, f],
                        name=f"C19_AS_mono_{uid}_q{q}_f{f}",
                    )

            # [Change 4] Ramp initialization at first interval of rolling horizon.
            model.addConstr(
                Q_E_t[uid, d] - prev_Q_E_fix[uid] <= ramp_up_interval[uid],
                name=f"C15_init_ramp_up_{uid}_t{d}",
            )
            model.addConstr(
                prev_Q_E_fix[uid] - Q_E_t[uid, d] <= ramp_dn_interval[uid],
                name=f"C16_init_ramp_dn_{uid}_t{d}",
            )

            for t in H_idx:
                if t > d:
                    model.addConstr(
                        Q_E_t[uid, t] - Q_E_t[uid, t - 1] <= ramp_up_interval[uid],
                        name=f"C15_ramp_up_{uid}_t{t}",
                    )
                    model.addConstr(
                        Q_E_t[uid, t - 1] - Q_E_t[uid, t] <= ramp_dn_interval[uid],
                        name=f"C16_ramp_dn_{uid}_t{t}",
                    )

            for t in H_idx:
                # [Change 4] Rolling commitment transition logic with fixed previous state.
                u_prev = prev_u_fix[uid] if t == d else u[uid, t - 1]
                model.addConstr(v[uid, t] - w[uid, t] == u[uid, t] - u_prev, name=f"C26a_commit_{uid}_t{t}")
                model.addConstr(v[uid, t] + w[uid, t] <= 1, name=f"C26b_commit_{uid}_t{t}")

                lo_mut = max(d, t - MUT[uid] + 1)
                lo_mdt = max(d, t - MDT[uid] + 1)
                model.addConstr(
                    gp.quicksum(v[uid, s] for s in range(lo_mut, t + 1)) + gamma_up[t] <= u[uid, t],
                    name=f"C27_MUT_{uid}_t{t}",
                )
                model.addConstr(
                    gp.quicksum(w[uid, s] for s in range(lo_mdt, t + 1)) + gamma_dn[t] <= 1 - u[uid, t],
                    name=f"C28_MDT_{uid}_t{t}",
                )

        # [Change 5] Use robust internal energy valuation in the rolling objective.
        spot_rev = gp.quicksum(
            dt * tilde_P_E[t] * LF[uid] * Q_E_t[uid, t]
            for uid in unit_ids for t in H_idx
        )
        fcas_rev = gp.quicksum(
            dt * P_AS_hat[t, f] * Q_AS_tf[uid, t, f]
            for uid in unit_ids for t in H_idx for f in F_idx
        )
        var_cost = gp.quicksum(var_cost_t[uid, t] for uid in unit_ids for t in H_idx)
        startup_cost_expr = gp.quicksum(C_SU[uid] * v[uid, t] for uid in unit_ids for t in H_idx)
        model.setObjective(spot_rev + fcas_rev - var_cost - startup_cost_expr, GRB.MAXIMIZE)
        model.optimize()

        if model.Status not in (GRB.OPTIMAL, GRB.TIME_LIMIT):
            results = {"status": model.Status, "unit_ids": unit_ids}
            print(f"[WARNING] Model status at rolling epoch {d + 1}: {model.Status}. No feasible solution found.")
            return results

        # [Change 3] Implement only the first 4 intervals of each rolling solution.
        for uid in unit_ids:
            committed_p_AS[uid] = np.array([[p_AS[uid, q, f].X for f in F_idx] for q in Q_idx])

            for t in implement_t:
                committed_Q_E[uid][t] = Q_E_t[uid, t].X
                committed_Q_self[uid][t] = Q_self[uid, t].X
                committed_u[uid][t] = u[uid, t].X
                committed_v[uid][t] = v[uid, t].X
                committed_w[uid][t] = w[uid, t].X
                committed_var_cost[uid][t] = var_cost_t[uid, t].X

                for f in F_idx:
                    committed_Q_AS[uid][t, f] = Q_AS_tf[uid, t, f].X
                    committed_z_tf[uid][t, f] = z_tf[uid, t, f].X
                    for q in Q_idx:
                        committed_q_AS[uid][t, q, f] = q_AS[uid, t, q, f].X
                        committed_accept_as[uid][t, q, f] = accept_as[uid, t, q, f].X

                if committed_v[uid][t] > 0.5:
                    startup_history[uid].append(t)
                if committed_w[uid][t] > 0.5:
                    shutdown_history[uid].append(t)

            last_impl_t = implement_t[-1]
            prev_u_fix[uid] = int(round(committed_u[uid][last_impl_t]))
            prev_Q_E_fix[uid] = float(committed_Q_E[uid][last_impl_t])

    results = {"status": GRB.OPTIMAL, "unit_ids": unit_ids}

    portfolio_q_e = np.zeros(T)
    portfolio_q_self = np.zeros(T)
    portfolio_q_load = np.zeros(T)
    portfolio_q_off = np.zeros(T)
    portfolio_q_as = np.zeros((T, F))
    portfolio_u = np.zeros(T)
    portfolio_v = np.zeros(T)
    portfolio_w = np.zeros(T)
    units_out = {}
    total_spot = 0.0
    total_offload = 0.0
    total_fcas = 0.0
    total_var = 0.0
    total_var_exact = 0.0
    total_startup = 0.0

    for uid in unit_ids:
        unit = {}
        unit["metadata"] = unit_params[uid].get("metadata", {})
        unit["Q_E"] = committed_Q_E[uid].copy()
        unit["Q_self"] = committed_Q_self[uid].copy()

        # [Change 6] Ex-post energy bid construction from optimized dispatch.
        q_up = np.maximum(0.0, Q_E_max[uid] * unit["u"] if "u" in unit else 0.0)  # placeholder initialization
        unit["u"] = committed_u[uid].copy()
        unit["v"] = committed_v[uid].copy()
        unit["w"] = committed_w[uid].copy()
        q_up = np.maximum(0.0, Q_E_max[uid] * unit["u"] - unit["Q_E"])
        q_dn = unit["Q_E"].copy()

        unit["Q_load"] = q_up.copy()
        unit["Q_off"] = q_dn.copy()
        unit["Q_AS"] = committed_Q_AS[uid].copy()
        unit["q_load"] = np.array([theta_p * q_up[t] for t in range(T)])
        unit["q_off"] = np.array([theta_p * q_dn[t] for t in range(T)])
        unit["q_AS"] = committed_q_AS[uid].copy()

        p_load_expost = np.full((T, P), np.nan)
        p_off_expost = np.full((T, P), np.nan)
        for t in range(T):
            mc_t = marginal_cost(uid, float(unit["Q_E"][t]))
            base_load = max(mc_t, float(tilde_P_E[t])) * LF[uid]
            base_off = float(tilde_P_E[t]) * LF[uid]
            for p in range(P):
                p_load_expost[t, p] = base_load + delta_ladder[p]
                p_off_expost[t, p] = min(-1e-6, base_off - delta_ladder[p])

        unit["p_load"] = p_load_expost
        unit["p_off"] = p_off_expost
        unit["delta_load"] = np.ones(P)
        unit["delta_off"] = np.ones(P)
        unit["p_AS"] = committed_p_AS[uid].copy()
        unit["accept_as"] = committed_accept_as[uid].copy()
        unit["z_tf"] = committed_z_tf[uid].copy()
        unit["tilde_P_E"] = tilde_P_E.copy()
        unit["P_E_adj"] = P_E_adj.copy()

        # [Change 7] Keep revenue reporting structure; offload cost is now ex-post informational only.
        unit["spot_revenue"] = dt * float(sum(P_E_hat[t] * LF[uid] * unit["Q_E"][t] for t in range(T)))
        unit["offload_cost"] = dt * float(
            sum(
                unit["p_off"][t, p] * unit["q_off"][t, p]
                for t in range(T) for p in range(P)
            )
        )
        unit["fcas_revenue"] = dt * float(
            sum(P_AS_hat[t, f] * unit["Q_AS"][t, f] for t in range(T) for f in range(F))
        )
        unit["variable_cost"] = float(committed_var_cost[uid].sum())
        unit["variable_cost_exact"] = float(sum(interval_variable_cost_exact(uid, unit["Q_E"][t]) for t in range(T)))
        unit["variable_cost_pwl_error"] = unit["variable_cost"] - unit["variable_cost_exact"]
        unit["startup_cost"] = float(sum(C_SU[uid] * unit["v"][t] for t in range(T)))
        unit["n_starts"] = int(round(unit["v"].sum()))
        unit["profit_from_components"] = (
            unit["spot_revenue"] +
            unit["fcas_revenue"] -
            unit["variable_cost"] -
            unit["startup_cost"]
        )
        unit["profit_from_robust_objective"] = float(
            dt * sum(tilde_P_E[t] * LF[uid] * unit["Q_E"][t] for t in range(T))
            + unit["fcas_revenue"]
            - unit["variable_cost"]
            - unit["startup_cost"]
        )

        units_out[uid] = unit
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

    robust_objective_total = (
        sum(dt * tilde_P_E[t] * sum(LF[uid] * committed_Q_E[uid][t] for uid in unit_ids) for t in range(T))
        + total_fcas
        - total_var
        - total_startup
    )

    portfolio = {
        "objective": robust_objective_total,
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
        "n_starts": int(round(portfolio_v.sum())),
        "profit_from_components": total_spot + total_fcas - total_var - total_startup,
        "profit_from_robust_objective": robust_objective_total,
        "tilde_P_E": tilde_P_E.copy(),
        "P_E_adj": P_E_adj.copy(),
        "theta_p": theta_p.copy(),
        "delta_ladder": delta_ladder.copy(),
        "rolling_epochs": np.array(rolling_epochs, dtype=int),
        "L_step": L_step,
        "L_hor": L_hor,
        "bias_term": bias_term,
        "sigma_term": sigma_term,
        "lambda_rob": lambda_rob,
    }

    results.update(portfolio)
    results["units"] = units_out

    print("=" * 60)
    print("  Bayswater Portfolio Optimisation — Summary")
    print("=" * 60)
    print(f"  Solver status       : {results['status']}")
    print(f"  Total profit        : ${results['objective']:,.2f}")
    print(f"  Spot revenue        : ${results['spot_revenue']:,.2f}")
    print(f"  FCAS revenue        : ${results['fcas_revenue']:,.2f}")
    print(f"  Variable cost       : ${results['variable_cost']:,.2f} (PWL)")
    print(f"  Variable cost exact : ${results['variable_cost_exact']:,.2f}")
    print(f"  PWL cost error      : ${results['variable_cost_pwl_error']:,.2f}")
    print(f"  Startup cost        : ${results['startup_cost']:,.2f}")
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