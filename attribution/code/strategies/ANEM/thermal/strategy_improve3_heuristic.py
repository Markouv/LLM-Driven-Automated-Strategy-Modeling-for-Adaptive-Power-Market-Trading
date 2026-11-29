# Locate the repository from this file or the notebook working directory.
import sys as _workspace_sys
from pathlib import Path as _WorkspaceNativePath
_workspace_start = _WorkspaceNativePath(globals().get("__file__", ".")).resolve()
_workspace_candidates = (_workspace_start, *_workspace_start.parents,
                         _WorkspaceNativePath.cwd(), *_WorkspaceNativePath.cwd().parents)
_workspace_code = next(p for base in _workspace_candidates for p in (base, base / "code")
                       if (p / "rule_parsing").is_dir() and (p / "attribution").is_dir()
                       and (p / "utils" / "code" / "workspace_paths.py").is_file())
for _workspace_import_dir in (_workspace_start.parent, _workspace_code):
    if str(_workspace_import_dir) not in _workspace_sys.path:
        _workspace_sys.path.insert(0, str(_workspace_import_dir))
from utils.code import workspace_paths as _workspace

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
    L_step = int(boundary_conditions.get("L_step", 4))
    L_hor = int(boundary_conditions.get("L_hor", 48))
    if L_step < 1 or L_hor < 1:
        raise ValueError("L_step and L_hor must be positive")
    rolling_epochs = list(range(0, T, L_step))
    anchor_day_start = bool(boundary_conditions.get("anchor_day_start", True))
    day_start_min_avg_price = float(boundary_conditions.get("day_start_min_avg_price", -np.inf))
    prev_u_init_raw = boundary_conditions.get("prev_u_init", 1)
    if isinstance(prev_u_init_raw, str) and prev_u_init_raw.lower() == "auto":
        prev_u_init = 1 if float(np.mean(P_E_hat)) >= day_start_min_avg_price else 0
    else:
        prev_u_init = int(prev_u_init_raw)
    bias_term = float(boundary_conditions.get("bias_term", 0.0))
    sigma_term = float(boundary_conditions.get("sigma_term", 23.16))
    lambda_legacy = float(boundary_conditions.get("lambda_rob", 0.0))
    lambda_dispatch_rob = float(boundary_conditions.get("lambda_dispatch_rob", lambda_legacy))
    lambda_bid_rob = float(boundary_conditions.get("lambda_bid_rob", lambda_legacy))
    s_E_default = np.asarray(
        boundary_conditions.get("s_E", [0.0, 3.0, 6.0, 10.0, 15.0, 22.0, 30.0, 45.0, 70.0, 120.0]),
        dtype=float,
    )
    if s_E_default.shape != (P,):
        raise ValueError(f"s_E must be shape ({P},)")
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

    # [Change 1] Split dispatch vs bid valuation (strategy_optimal uses P_E_hat in the MILP objective).
    sigma_arr = (
        np.full(T, float(sigma_term), dtype=float)
        if np.isscalar(sigma_term)
        else np.asarray(sigma_term, dtype=float)
    )
    if sigma_arr.shape != (T,):
        raise ValueError(f"sigma_term must be scalar or shape ({T},)")
    P_E_adj = P_E_hat + bias_term
    P_E_dispatch = P_E_adj - lambda_dispatch_rob * sigma_arr
    P_E_bid = P_E_adj - lambda_bid_rob * sigma_arr
    tilde_P_E = np.maximum(P_MFP, P_E_bid)
    P_E_rob = P_E_dispatch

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
    # Warm-start at min load when online; cold-start when prev_u_init=0 (negative-price-heavy days).
    prev_u_fix = {uid: prev_u_init for uid in unit_ids}
    prev_Q_E_fix = {
        uid: (Q_E_min[uid] if prev_u_init == 1 else 0.0)
        for uid in unit_ids
    }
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
        model.setParam("OutputFlag", int(boundary_conditions.get("mip_output_flag", 1)))
        model.setParam("MIPFocus", 1)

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
            # [Change 4] Day-start commitment anchor when starting online (strategy_optimal: u_prev=1 at t=0).
            if d == 0 and anchor_day_start and prev_u_fix[uid] == 1:
                model.addConstr(
                    u[uid, d] == prev_u_fix[uid],
                    name=f"C29_day_start_u_{uid}_t{d}",
                )

            for t in H_idx:
                # [Change 2] Core physical generation bounds only.
                model.addConstr(Q_self[uid, t] >= Q_E_min[uid] * u[uid, t], name=f"C4a_self_lb_{uid}_t{t}")
                model.addConstr(Q_self[uid, t] <= Q_E_max[uid] * u[uid, t], name=f"C4b_self_ub_{uid}_t{t}")
                model.addConstr(Q_E_t[uid, t] >= Q_E_min[uid] * u[uid, t], name=f"C6a_QE_lb_{uid}_t{t}")
                model.addConstr(Q_E_t[uid, t] <= Q_E_max[uid] * u[uid, t], name=f"C6b_QE_ub_{uid}_t{t}")
                model.addConstr(Q_self[uid, t] <= Q_E_t[uid, t], name=f"C6d_self_le_QE_{uid}_t{t}")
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

            # [Change 4] Ramp link at horizon start (skip cold ramp when inheriting online state).
            if prev_u_fix[uid] == 0:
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
                # MUT/MDT within rolling horizon only (strategy_optimal-aligned; no cross-epoch gamma lock-out).
                model.addConstr(
                    gp.quicksum(v[uid, s] for s in range(lo_mut, t + 1)) <= u[uid, t],
                    name=f"C27_MUT_{uid}_t{t}",
                )
                model.addConstr(
                    gp.quicksum(w[uid, s] for s in range(lo_mdt, t + 1)) <= 1 - u[uid, t],
                    name=f"C28_MDT_{uid}_t{t}",
                )

        # [Change 5] Dispatch objective aligned with strategy_optimal when lambda_dispatch_rob=0.
        spot_rev = gp.quicksum(
            dt * P_E_dispatch[t] * LF[uid] * Q_E_t[uid, t]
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

            last_impl_t = implement_t[-1]
            prev_u_fix[uid] = int(round(committed_u[uid][last_impl_t]))
            prev_Q_E_fix[uid] = (
                float(committed_Q_E[uid][last_impl_t])
                if prev_u_fix[uid] == 1
                else 0.0
            )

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

    def allocate_evenly(total_qty: float, bands: int) -> np.ndarray:
        qty = max(0.0, float(total_qty))
        out = np.zeros(bands)
        if qty > 0.0:
            out[:] = qty / bands
        return out

    for uid in unit_ids:
        unit = {}
        unit["metadata"] = unit_params[uid].get("metadata", {})
        unit["Q_E"] = committed_Q_E[uid].copy()
        unit["Q_self"] = committed_Q_self[uid].copy()
        unit["u"] = committed_u[uid].copy()
        unit["v"] = committed_v[uid].copy()
        unit["w"] = committed_w[uid].copy()

        # [Change 6] Ex-post bids aligned with strategy_optimal / improve2_heuristic settlement structure.
        unit["Q_load"] = np.maximum(unit["Q_E"] - unit["Q_self"], 0.0)
        unit["Q_off"] = unit["Q_self"].copy()
        unit["Q_AS"] = committed_Q_AS[uid].copy()
        unit["q_AS"] = committed_q_AS[uid].copy()

        p_load_reconstructed = np.zeros((T, P))
        q_load_reconstructed = np.zeros((T, P))
        q_off_reconstructed = np.zeros((T, P))
        for t in range(T):
            mc_t = marginal_cost(uid, float(unit["Q_E"][t]))
            p_row = mc_t + s_E_default
            for i in range(1, P):
                p_row[i] = max(p_row[i], p_row[i - 1])
            ref_price = float(P_E_hat[t] * LF[uid])
            if p_row[-1] > ref_price:
                p_row = p_row * (ref_price / p_row[-1])
            p_load_reconstructed[t, :] = p_row
            q_load_reconstructed[t, :] = allocate_evenly(unit["Q_load"][t], P)
            q_off_reconstructed[t, :] = allocate_evenly(unit["Q_off"][t], P)

        unit["p_load"] = p_load_reconstructed
        unit["p_off"] = np.full((T, P), P_MFP * LF[uid])
        unit["delta_load"] = np.where(q_load_reconstructed.sum(axis=0) > 1e-6, 1.0, 0.0)
        unit["delta_off"] = np.where(q_off_reconstructed.sum(axis=0) > 1e-6, 1.0, 0.0)
        unit["q_load"] = q_load_reconstructed
        unit["q_off"] = q_off_reconstructed
        unit["p_AS"] = committed_p_AS[uid].copy()
        unit["accept_as"] = committed_accept_as[uid].copy()
        unit["z_tf"] = committed_z_tf[uid].copy()
        unit["tilde_P_E"] = tilde_P_E.copy()
        unit["P_E_dispatch"] = P_E_dispatch.copy()
        unit["P_E_rob"] = P_E_dispatch.copy()
        unit["P_E_bid"] = P_E_bid.copy()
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
            dt * sum(P_E_dispatch[t] * LF[uid] * unit["Q_E"][t] for t in range(T))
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
        sum(dt * P_E_dispatch[t] * sum(LF[uid] * committed_Q_E[uid][t] for uid in unit_ids) for t in range(T))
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
        "P_E_dispatch": P_E_dispatch.copy(),
        "P_E_rob": P_E_dispatch.copy(),
        "P_E_bid": P_E_bid.copy(),
        "P_E_adj": P_E_adj.copy(),
        "theta_p": theta_p.copy(),
        "delta_ladder": delta_ladder.copy(),
        "s_E": s_E_default.copy(),
        "rolling_epochs": np.array(rolling_epochs, dtype=int),
        "L_step": L_step,
        "L_hor": L_hor,
        "bias_term": bias_term,
        "sigma_term": sigma_term,
        "lambda_dispatch_rob": lambda_dispatch_rob,
        "lambda_bid_rob": lambda_bid_rob,
        "lambda_rob": lambda_bid_rob,
        "anchor_day_start": anchor_day_start,
        "day_start_min_avg_price": day_start_min_avg_price,
        "prev_u_init": prev_u_init,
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

import json
import re
import zipfile
import xml.etree.ElementTree as ET
Path = _workspace.WorkspacePath

def _xlsx_sheet_rows(xlsx_path: str, sheet_name: str):
    ns = {
        "a": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    }

    def col_num(col: str) -> int:
        n = 0
        for ch in col:
            n = n * 26 + ord(ch) - 64
        return n

    with zipfile.ZipFile(xlsx_path) as zf:
        workbook = ET.fromstring(zf.read("xl/workbook.xml"))
        rels = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        rel_map = {rel.attrib["Id"]: rel.attrib["Target"] for rel in rels}

        target = None
        for sheet in workbook.find("a:sheets", ns):
            if sheet.attrib["name"] == sheet_name:
                rel_id = sheet.attrib[
                    "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
                ]
                target = rel_map[rel_id]
                break
        if target is None:
            raise ValueError(f"Sheet not found: {sheet_name}")
        target = "xl/" + target if not target.startswith("xl/") else target

        shared_strings = []
        if "xl/sharedStrings.xml" in zf.namelist():
            shared = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in shared:
                text = "".join(
                    t.text or ""
                    for t in si.iter("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t")
                )
                shared_strings.append(text)

        sheet_xml = ET.fromstring(zf.read(target))
        rows = []
        for row in sheet_xml.find("a:sheetData", ns):
            values = {}
            for cell in row:
                ref = cell.attrib["r"]
                col = re.match(r"[A-Z]+", ref).group(0)
                value_node = cell.find("a:v", ns)
                cell_type = cell.attrib.get("t")
                if value_node is None:
                    value = ""
                elif cell_type == "s":
                    value = shared_strings[int(value_node.text)]
                else:
                    value = value_node.text
                values[col] = value
            rows.append({k: values[k] for k in sorted(values, key=col_num)})

    header_cols = list(rows[0].keys())
    records = []
    for row in rows[1:]:
        record = {rows[0][col]: row.get(col, "") for col in header_cols}
        records.append(record)
    return records


def load_bayswater_unit_params(
    xlsx_path: str,
    duids=("BW01", "BW02", "BW03", "BW04"),
    *,
    q_min_ratio: float,
    lf: float,
    c_fuel: float,
    e_heat: float,
    c_voc: float,
    e_heat_a: float,
    e_heat_b: float,
    e_heat_c: float,
    r_f_max: np.ndarray,
    q_en_max_scale: float,
    q_en_min_ratio: float,
    tau_f: np.ndarray,
    c_hot: float,
    c_warm: float,
    c_cold: float,
    mut: int,
    mdt: int,
):
    rows = _xlsx_sheet_rows(xlsx_path, "PU and Scheduled Loads")
    selected = {}
    for row in rows:
        duid = row.get("DUID")
        if row.get("Participant") != "AGL Macquarie Pty Limited" or duid not in duids:
            continue

        q_max = float(row["Max Cap generation (MW)"])
        reg_cap = float(row["Reg Cap generation (MW)"])

        selected[duid] = {
            "metadata": {
                "participant": row.get("Participant"),
                "station_name": row.get("Station Name"),
                "region": row.get("Region"),
                "dispatch_type": row.get("Dispatch Type"),
                "category": row.get("Category"),
                "classification": row.get("Classification"),
                "fuel_source_primary": row.get("Fuel Source - Primary"),
                "fuel_source_descriptor": row.get("Fuel Source - Descriptor"),
                "technology_type_primary": row.get("Technology Type - Primary"),
                "technology_type_descriptor": row.get("Technology Type - Descriptor"),
                "units": row.get("Units"),
                "aggregation": row.get("Aggregation"),
                "duid": duid,
                "reg_cap_generation_mw": reg_cap,
                "max_cap_generation_mw": q_max,
            },
            "Q_E_max": q_max,
            "Q_E_min": q_min_ratio * q_max,
            "R_up": 4.0,
            "R_dn": 3.0,
            "LF": lf,
            "c_fuel": c_fuel,
            "e_heat": e_heat,
            "c_VOC": c_voc,
            "e_heat_a": e_heat_a,
            "e_heat_b": e_heat_b,
            "e_heat_c": e_heat_c,
            "R_f_max": np.array(r_f_max, dtype=float),
            "Q_en_max": np.full(len(r_f_max), q_en_max_scale * q_max, dtype=float),
            "Q_en_min": np.full(len(r_f_max), q_en_min_ratio * q_max, dtype=float),
            "tau_f": np.array(tau_f, dtype=float),
            "C_hot": c_hot,
            "C_warm": c_warm,
            "C_cold": c_cold,
            "MUT": mut,
            "MDT": mdt,
        }

    missing = [duid for duid in duids if duid not in selected]
    if missing:
        raise ValueError(f"Missing units in registration workbook: {missing}")
    return {duid: selected[duid] for duid in duids}


def _to_json_serializable(obj):
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, (np.floating, np.integer)):
        return obj.item()
    if isinstance(obj, dict):
        return {k: _to_json_serializable(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_to_json_serializable(v) for v in obj]
    return obj


if __name__ == "__main__":
    import pandas as pd

    date_tag = "202601"
    real_price_path = _workspace.resolve_path(f'code/data/market_data/ANEM/PRICE/{date_tag}.csv')
    price_path = _workspace.resolve_path(f'code/data/market_data/ANEM/PRICE/{date_tag}average_forcast_bias_corrected.csv')
    # price_path = f"code/data/market_data/ANEM/PRICE/{date_tag}average_forcast.csv"
    registration_path = _workspace.resolve_path('code/data/market_data/ANEM/NEM Registration and Exemption List_new.xlsx')
    results_dir = (
        _workspace.resolve_path(f'code/attribution/results/ANEM/thermal/legacy_strategies/results_forcast_improve3_heuristic/results_forcast_improve3_heuristic_bias_corrected_{date_tag}')
    )

    # --- 202512 calibration (Dec 2025: ~24% negative bias-corrected intervals) ---
    # bias_corrected.csv already includes pooled bias; do not add bias_term again.
    bias_term = 0.0
    sigma_term = 23.16
    # Dispatch: P_E_hat (strategy_optimal-aligned ex-post settlement).
    lambda_dispatch_rob = 0.0
    lambda_bid_rob = 0.0
    s_E = np.array([0.0, 3.0, 6.0, 10.0, 15.0, 22.0, 30.0, 45.0, 70.0, 120.0], dtype=float)
    theta_p = np.full(10, 1.0 / 10.0, dtype=float)
    delta_ladder = np.arange(10, dtype=float)
    L_hor = 48
    L_step_default = 4
    # On negative-heavy or low-mean forecast days, one daily solve (L_step=48) avoids 4h myopic shutdown.
    neg_frac_threshold = 0.30
    day_mean_threshold = 30.0
    anchor_day_start = True
    day_start_min_avg_price = 20.0
    prev_u_init = "auto"

    shared_defaults = {
        "q_min_ratio": 170.0 / 685.0,
        "lf": 0.9762,
        "c_fuel": 3.5,
        "e_heat": 8.81,
        "c_voc": 4.00,
        "e_heat_a": 11.8,
        "e_heat_b": -0.0095,
        "e_heat_c": 1.5e-5,
        "r_f_max": np.array([13.0, 13.0, 100.0, 100.0, 200.0, 200.0, 34.0, 34.0, 2.0, 2.0]),
        "q_en_max_scale": 1.0,
        "q_en_min_ratio": 170.0 / 685.0,
        "tau_f": np.array([6 / 60, 6 / 60, 1.0, 1.0, 5.0, 5.0, 5.0, 5.0, 1 / 60, 1 / 60]),
        "c_hot": 298.0,
        "c_warm": 379.0,
        "c_cold": 549.0,
        "mut": 8,
        "mdt": 16,
    }

    unit_params = load_bayswater_unit_params(
        registration_path,
        q_min_ratio=shared_defaults["q_min_ratio"],
        lf=shared_defaults["lf"],
        c_fuel=shared_defaults["c_fuel"],
        e_heat=shared_defaults["e_heat"],
        c_voc=shared_defaults["c_voc"],
        e_heat_a=shared_defaults["e_heat_a"],
        e_heat_b=shared_defaults["e_heat_b"],
        e_heat_c=shared_defaults["e_heat_c"],
        r_f_max=shared_defaults["r_f_max"],
        q_en_max_scale=shared_defaults["q_en_max_scale"],
        q_en_min_ratio=shared_defaults["q_en_min_ratio"],
        tau_f=shared_defaults["tau_f"],
        c_hot=shared_defaults["c_hot"],
        c_warm=shared_defaults["c_warm"],
        c_cold=shared_defaults["c_cold"],
        mut=shared_defaults["mut"],
        mdt=shared_defaults["mdt"],
    )

    df = _workspace.mapped_call(pd.read_csv, [0], price_path)
    df_actual = _workspace.mapped_call(pd.read_csv, [0], real_price_path)
    Path(results_dir).mkdir(parents=True, exist_ok=True)
    date_list = [
        f"{date_tag}01", f"{date_tag}02", f"{date_tag}03", f"{date_tag}04", f"{date_tag}05", f"{date_tag}06", f"{date_tag}07", f"{date_tag}08",
        f"{date_tag}09", f"{date_tag}10", f"{date_tag}11", f"{date_tag}12", f"{date_tag}13", f"{date_tag}14", f"{date_tag}15", f"{date_tag}16",
        f"{date_tag}17", f"{date_tag}18", f"{date_tag}19", f"{date_tag}20", f"{date_tag}21", f"{date_tag}22", f"{date_tag}23", f"{date_tag}24",
        f"{date_tag}25", f"{date_tag}26", f"{date_tag}27", f"{date_tag}28", 
        f"{date_tag}29", f"{date_tag}30", 
        f"{date_tag}31",
    ]

    for date in date_list:
        head = 48 * (int(date[6:8]) - 1)
        tail = 48 * int(date[6:8])
        P_E_hat = pd.to_numeric(df["RRP"][head:tail], errors="coerce").to_numpy(dtype=float)
        if not np.all(np.isfinite(P_E_hat)):
            idx = np.arange(P_E_hat.size)
            good = np.isfinite(P_E_hat)
            P_E_hat[~good] = np.interp(idx[~good], idx[good], P_E_hat[good])
        P_AS_hat = (
            df_actual[[
                "RAISE6SECRRP",
                "LOWER6SECRRP",
                "RAISE60SECRRP",
                "LOWER60SECRRP",
                "RAISE5MINRRP",
                "LOWER5MINRRP",
                "RAISEREGRRP",
                "LOWERREGRRP",
                "RAISE1SECRRP",
                "LOWER1SECRRP",
            ]][head:tail]
            .apply(pd.to_numeric, errors="coerce")
            .to_numpy(dtype=float)
            .reshape(-1, 10)
        )
        neg_frac = float((P_E_hat < 0).mean())
        day_mean = float(P_E_hat.mean())
        L_step = (
            48
            if (neg_frac >= neg_frac_threshold or day_mean < day_mean_threshold)
            else L_step_default
        )
        boundary_conditions = {
            "P_E_hat": P_E_hat,
            "P_AS_hat": P_AS_hat,
            "unit_params": unit_params,
            "P_MPC": 20300.0,
            "P_MFP": -1000.0,
            "bias_term": bias_term,
            "sigma_term": sigma_term,
            "lambda_dispatch_rob": lambda_dispatch_rob,
            "lambda_bid_rob": lambda_bid_rob,
            "L_step": L_step,
            "L_hor": L_hor,
            "anchor_day_start": anchor_day_start,
            "day_start_min_avg_price": day_start_min_avg_price,
            "prev_u_init": prev_u_init,
            "neg_frac": neg_frac,
            "day_mean_forecast": day_mean,
            "s_E": s_E,
            "theta_p": theta_p,
            "delta_ladder": delta_ladder,
        }
        results = solve_joint_bidding_strategy(boundary_conditions)

        output_path = f"{results_dir}/BAYSWATER_PORTFOLIO_{date}_results_adjusted.json"
        with _workspace.open_file(output_path, "w", encoding="utf-8") as f:
            json.dump(_to_json_serializable(results), f, ensure_ascii=False, indent=2)
        print(f"Results saved to: {output_path}")
