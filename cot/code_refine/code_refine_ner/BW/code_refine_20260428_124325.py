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
    # [Change 1] Add refined forecast/robustness inputs with safe defaults consistent with original behaviour when omitted.
    b_E = float(boundary_conditions.get("b_E", 0.0))
    kappa_raw = boundary_conditions.get("kappa_t", 0.0)
    lambda_delta_q = float(boundary_conditions.get("lambda_delta_q", 0.0))
    eta_up = float(boundary_conditions.get("eta_up", 1.0))
    eta_dn = float(boundary_conditions.get("eta_dn", 1.0))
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
    # [Change 1] Validate and construct conservative energy forecast series.
    if np.isscalar(kappa_raw):
        kappa_t = np.full(T, float(kappa_raw), dtype=float)
    else:
        kappa_t = np.asarray(kappa_raw, dtype=float)
        if kappa_t.shape != (T,):
            raise ValueError("kappa_t must be scalar or shape (288,)")
    P_E_adj = np.asarray(P_E_hat, dtype=float) - b_E
    P_E_clear = P_E_adj - kappa_t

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

    # [Change 2] Apply ramp safety factors to derived ramp limits.
    ramp_up_5min = {uid: eta_up * R_up[uid] * 5.0 for uid in unit_ids}
    ramp_dn_5min = {uid: eta_dn * R_dn[uid] * 5.0 for uid in unit_ids}
    ramp_cap_raise = {uid: np.array([R_up[uid] * tau_f[uid][f] for f in range(F)]) for uid in unit_ids}
    ramp_cap_lower = {uid: np.array([R_dn[uid] * tau_f[uid][f] for f in range(F)]) for uid in unit_ids}
    # [Change 2] Precompute conservatively reduced FCAS enablement upper bounds.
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
    # [Change 3] Add dispatch-change proxy variables for robustness penalty.
    d_up = model.addVars(unit_ids, range(1, T), lb=0.0, vtype=GRB.CONTINUOUS, name="d_up")
    d_dn = model.addVars(unit_ids, range(1, T), lb=0.0, vtype=GRB.CONTINUOUS, name="d_dn")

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
                model.addConstr(
                    # [Change 4] Use conservative effective clearing price in energy acceptance logic.
                    p_load[uid, p] <= P_E_clear[t] * LF[uid] + M_big * (1 - accept_load[uid, t, p]),
                    name=f"C3c_load_price_clear_{uid}_t{t}_p{p}",
                )
                model.addConstr(
                    # [Change 4] Use conservative effective clearing price in energy acceptance logic.
                    p_off[uid, p] <= P_E_clear[t] * LF[uid] + M_big * (1 - accept_off[uid, t, p]),
                    name=f"C3d_off_price_clear_{uid}_t{t}_p{p}",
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
                    # [Change 5] Apply FCAS enablement upper safety margin.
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
            model.addConstr(
                # [Change 5] Apply ramp-up safety factor through adjusted ramp limit.
                Q_E_t[uid, t] - Q_E_t[uid, t - 1] <= ramp_up_5min[uid],
                name=f"C15_ramp_up_{uid}_t{t}",
            )
            model.addConstr(
                # [Change 5] Apply ramp-down safety factor through adjusted ramp limit.
                Q_E_t[uid, t - 1] - Q_E_t[uid, t] <= ramp_dn_5min[uid],
                name=f"C16_ramp_dn_{uid}_t{t}",
            )
            # [Change 6] Add upward/downward dispatch-change proxy constraints for robustness penalty.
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

    # [Change 7] Use bias-corrected energy forecast in energy revenue valuation.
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
    # [Change 7] Add dispatch-robustness penalty on absolute dispatch movement proxy.
    dispatch_change_penalty = lambda_delta_q * gp.quicksum(
        d_up[uid, t] + d_dn[uid, t]
        for uid in unit_ids for t in range(1, T)
    )
    model.setObjective(spot_rev + fcas_rev - var_cost - startup_cost_expr - dispatch_change_penalty, GRB.MAXIMIZE)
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
        # [Change 8] Extract dispatch-change proxy values for diagnostics.
        unit["d_up"] = np.array([0.0] + [d_up[uid, t].X for t in range(1, T)])
        unit["d_dn"] = np.array([0.0] + [d_dn[uid, t].X for t in range(1, T)])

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

        # [Change 8] Report energy revenue using the bias-corrected forecast.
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
        unit["n_starts"] = int(round(unit["v"].sum()))
        unit["profit_from_components"] = (
            unit["spot_revenue"] +
            unit["fcas_revenue"] -
            unit["variable_cost"] -
            unit["startup_cost"] -
            unit["dispatch_change_penalty"]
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
        "n_starts": int(round(portfolio_v.sum())),
        "profit_from_components": total_spot + total_fcas - total_var - total_startup - total_dispatch_penalty,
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
    # [Change 8] Return refined forecast series and robustness parameters for traceability.
    results["P_E_adj"] = P_E_adj
    results["P_E_clear"] = P_E_clear
    results["kappa_t"] = kappa_t
    results["b_E"] = b_E
    results["lambda_delta_q"] = lambda_delta_q
    results["eta_up"] = eta_up
    results["eta_dn"] = eta_dn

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