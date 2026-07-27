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
    The refined formulation optimizes physical dispatch and FCAS quantities
    directly, while energy bid prices/quantities are reconstructed in
    post-processing.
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

    # [Change 1] Add refined robustness-control and diagnostic parameters with defaults from refined strategy logic.
    beta_E = float(boundary_conditions.get("beta_E", 34.90))
    lambda_E = float(boundary_conditions.get("lambda_E", 0.5))
    sigma_E = float(boundary_conditions.get("sigma_E", 44.27))
    m_E = float(boundary_conditions.get("m_E", 10.0))
    rho_up_default = float(boundary_conditions.get("rho_up_default", 0.10))
    rho_dn_default = float(boundary_conditions.get("rho_dn_default", 0.10))
    s_E_default = np.asarray(
        boundary_conditions.get("s_E", [0, 3, 6, 10, 15, 22, 30, 45, 70, 120]),
        dtype=float,
    )
    if s_E_default.shape != (P,):
        raise ValueError("s_E must be shape (10,)")

    epsilon_bind = float(boundary_conditions.get("epsilon_bind", 1e-6))
    epsilon_dual = float(boundary_conditions.get("epsilon_dual", 1e-7))
    omega_dual = float(boundary_conditions.get("omega_dual", 0.4))
    omega_bind = float(boundary_conditions.get("omega_bind", 0.3))
    omega_dec = float(boundary_conditions.get("omega_dec", 0.3))
    attribution_on = int(boundary_conditions.get("A_on", 0))
    diagnostics_save = int(boundary_conditions.get("D_save", 0))
    fixed_lp_on = int(boundary_conditions.get("L_fix", 0))
    relax_as_on = int(boundary_conditions.get("R_AS", 0))

    rho_up = {}
    rho_dn = {}
    m_en = {}
    for uid in unit_ids:
        rho_up[uid] = float(unit_params[uid].get("rho_up", rho_up_default))
        rho_dn[uid] = float(unit_params[uid].get("rho_dn", rho_dn_default))
        if not (0.0 <= rho_up[uid] < 1.0):
            raise ValueError(f"rho_up for {uid} must be in [0,1)")
        if not (0.0 <= rho_dn[uid] < 1.0):
            raise ValueError(f"rho_dn for {uid} must be in [0,1)")

        if "m_en" in unit_params[uid]:
            m_en_arr = np.asarray(unit_params[uid]["m_en"], dtype=float)
            if m_en_arr.shape != (F,):
                raise ValueError(f"m_en for {uid} must be shape ({F},)")
        else:
            m_en_arr = np.array([15.0 if f in {2, 4, 6} else 10.0 for f in range(F)], dtype=float)
        m_en[uid] = m_en_arr

    # [Change 3] Apply refined derated ramp limits and FCAS enablement upper-limit derating.
    ramp_up_interval = {uid: (1.0 - rho_up[uid]) * R_up[uid] * 30.0 for uid in unit_ids}
    ramp_dn_interval = {uid: (1.0 - rho_dn[uid]) * R_dn[uid] * 30.0 for uid in unit_ids}
    ramp_cap_raise = {uid: np.array([R_up[uid] * tau_f[uid][f] for f in range(F)]) for uid in unit_ids}
    ramp_cap_lower = {uid: np.array([R_dn[uid] * tau_f[uid][f] for f in range(F)]) for uid in unit_ids}
    Q_en_max_eff = {uid: Q_en_max[uid] - m_en[uid] for uid in unit_ids}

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

    # [Change 5] Construct robust energy valuation used in the production objective.
    P_E_tilde = P_E_hat + beta_E - lambda_E * sigma_E - m_E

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

    # [Change 2] Preserve core production variables and retain FCAS bid prices only for monotonicity/output reconstruction.
    p_AS = model.addVars(unit_ids, Q_idx, F_idx, lb=0.0, ub=P_MPC, vtype=GRB.CONTINUOUS, name="p_AS")

    Q_self = model.addVars(unit_ids, T_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_self")
    q_AS = model.addVars(unit_ids, T_idx, Q_idx, F_idx, lb=0.0, ub=max_q_e, vtype=GRB.INTEGER, name="q_AS")
    u = model.addVars(unit_ids, T_idx, vtype=GRB.BINARY, name="u")
    v = model.addVars(unit_ids, T_idx, vtype=GRB.BINARY, name="v")
    w = model.addVars(unit_ids, T_idx, vtype=GRB.BINARY, name="w")
    Q_E_t = model.addVars(unit_ids, T_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_E_t")
    var_cost_t = model.addVars(unit_ids, T_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="var_cost_t")
    Q_AS_tf = model.addVars(unit_ids, T_idx, F_idx, lb=0.0, ub=max_r_f, vtype=GRB.CONTINUOUS, name="Q_AS_tf")
    z_tf = model.addVars(unit_ids, T_idx, F_idx, vtype=GRB.BINARY, name="z_tf")

    # [Change 4] Store selected named constraint handles for post-solve slack/binding diagnostics.
    diagnostic_constrs = {}

    for uid in unit_ids:
        for t in T_idx:
            constr = model.addConstr(Q_self[uid, t] >= Q_E_min[uid] * u[uid, t], name=f"C2a_self_lb_{uid}_t{t}")
            diagnostic_constrs[constr.ConstrName] = constr
            constr = model.addConstr(Q_self[uid, t] <= Q_E_max[uid] * u[uid, t], name=f"C2b_self_ub_{uid}_t{t}")
            diagnostic_constrs[constr.ConstrName] = constr

            constr = model.addConstr(Q_E_t[uid, t] >= Q_E_min[uid] * u[uid, t], name=f"C1a_QE_lb_{uid}_t{t}")
            diagnostic_constrs[constr.ConstrName] = constr
            constr = model.addConstr(Q_E_t[uid, t] <= Q_E_max[uid] * u[uid, t], name=f"C1b_QE_ub_{uid}_t{t}")
            diagnostic_constrs[constr.ConstrName] = constr

            model.addGenConstrPWL(
                Q_E_t[uid, t],
                var_cost_t[uid, t],
                cost_breakpoints_x[uid],
                cost_breakpoints_y[uid],
                name=f"C20_var_cost_pwl_{uid}_t{t}",
            )

            for f in F_idx:
                constr = model.addConstr(
                    Q_AS_tf[uid, t, f] == gp.quicksum(q_AS[uid, t, q, f] for q in Q_idx),
                    name=f"C10_QAS_def_{uid}_t{t}_f{f}",
                )
                diagnostic_constrs[constr.ConstrName] = constr
                constr = model.addConstr(
                    Q_AS_tf[uid, t, f] <= R_f_max[uid][f] * u[uid, t],
                    name=f"C12_AS_cap_{uid}_t{t}_f{f}",
                )
                diagnostic_constrs[constr.ConstrName] = constr
                constr = model.addConstr(
                    Q_E_t[uid, t] >= Q_en_min[uid][f] - M_big * (1 - z_tf[uid, t, f]),
                    name=f"C13_en_lb_{uid}_t{t}_f{f}",
                )
                diagnostic_constrs[constr.ConstrName] = constr
                constr = model.addConstr(
                    Q_E_t[uid, t] <= Q_en_max_eff[uid][f] + M_big * (1 - z_tf[uid, t, f]),
                    name=f"C14_en_ub_{uid}_t{t}_f{f}",
                )
                diagnostic_constrs[constr.ConstrName] = constr
                constr = model.addConstr(
                    Q_AS_tf[uid, t, f] <= M_big * z_tf[uid, t, f],
                    name=f"C15_AS_z_{uid}_t{t}_f{f}",
                )
                diagnostic_constrs[constr.ConstrName] = constr

            for f in F_raise:
                constr = model.addConstr(
                    Q_AS_tf[uid, t, f] <= ramp_cap_raise[uid][f],
                    name=f"C16_raise_ramp_{uid}_t{t}_f{f}",
                )
                diagnostic_constrs[constr.ConstrName] = constr
            for f in F_lower:
                constr = model.addConstr(
                    Q_AS_tf[uid, t, f] <= ramp_cap_lower[uid][f],
                    name=f"C17_lower_ramp_{uid}_t{t}_f{f}",
                )
                diagnostic_constrs[constr.ConstrName] = constr

            constr = model.addConstr(
                Q_E_t[uid, t] + gp.quicksum(Q_AS_tf[uid, t, f] for f in F_raise)
                <= Q_E_max[uid] * u[uid, t],
                name=f"C18_raise_coopt_{uid}_t{t}",
            )
            diagnostic_constrs[constr.ConstrName] = constr
            constr = model.addConstr(
                Q_E_t[uid, t] - gp.quicksum(Q_AS_tf[uid, t, f] for f in F_lower)
                >= Q_E_min[uid] * u[uid, t],
                name=f"C19_lower_coopt_{uid}_t{t}",
            )
            diagnostic_constrs[constr.ConstrName] = constr

        for q in range(Q_bands - 1):
            for f in F_idx:
                constr = model.addConstr(
                    p_AS[uid, q + 1, f] >= p_AS[uid, q, f],
                    name=f"C11_AS_mono_{uid}_q{q}_f{f}",
                )
                diagnostic_constrs[constr.ConstrName] = constr

        for t in range(1, T):
            constr = model.addConstr(
                Q_E_t[uid, t] - Q_E_t[uid, t - 1] <= ramp_up_interval[uid],
                name=f"C3_ramp_up_{uid}_t{t}",
            )
            diagnostic_constrs[constr.ConstrName] = constr
            constr = model.addConstr(
                Q_E_t[uid, t - 1] - Q_E_t[uid, t] <= ramp_dn_interval[uid],
                name=f"C4_ramp_dn_{uid}_t{t}",
            )
            diagnostic_constrs[constr.ConstrName] = constr

        for t in T_idx:
            u_prev = u[uid, t - 1] if t > 0 else 1
            constr = model.addConstr(v[uid, t] - w[uid, t] == u[uid, t] - u_prev, name=f"C5_commit_{uid}_t{t}")
            diagnostic_constrs[constr.ConstrName] = constr
            constr = model.addConstr(v[uid, t] + w[uid, t] <= 1, name=f"C6_commit_{uid}_t{t}")
            diagnostic_constrs[constr.ConstrName] = constr

            lo_mut = max(0, t - MUT[uid] + 1)
            lo_mdt = max(0, t - MDT[uid] + 1)
            constr = model.addConstr(
                gp.quicksum(v[uid, s] for s in range(lo_mut, t + 1)) <= u[uid, t],
                name=f"C7_MUT_{uid}_t{t}",
            )
            diagnostic_constrs[constr.ConstrName] = constr
            constr = model.addConstr(
                gp.quicksum(w[uid, s] for s in range(lo_mdt, t + 1)) <= 1 - u[uid, t],
                name=f"C8_MDT_{uid}_t{t}",
            )
            diagnostic_constrs[constr.ConstrName] = constr

    spot_rev = gp.quicksum(
        dt * P_E_tilde[t] * LF[uid] * Q_E_t[uid, t]
        for uid in unit_ids for t in T_idx
    )
    fcas_rev = gp.quicksum(
        dt * P_AS_hat[t, f] * Q_AS_tf[uid, t, f]
        for uid in unit_ids for t in T_idx for f in F_idx
    )
    var_cost = gp.quicksum(var_cost_t[uid, t] for uid in unit_ids for t in T_idx)
    startup_cost_expr = gp.quicksum(C_SU[uid] * v[uid, t] for uid in unit_ids for t in T_idx)
    model.setObjective(spot_rev + fcas_rev - var_cost - startup_cost_expr, GRB.MAXIMIZE)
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
    total_spot = 0.0
    total_offload = 0.0
    total_fcas = 0.0
    total_var = 0.0
    total_var_exact = 0.0
    total_startup = 0.0

    def marginal_cost(uid: str, q: float) -> float:
        return (
            (c_fuel[uid] / LF[uid]) *
            (e_heat_a[uid] + 2.0 * e_heat_b[uid] * q + 3.0 * e_heat_c[uid] * q * q)
            + c_VOC[uid]
        )

    def allocate_evenly(total_qty: float, bands: int) -> np.ndarray:
        qty = max(0.0, float(total_qty))
        out = np.zeros(bands)
        if qty <= 0.0:
            return out
        out[:] = qty / bands
        return out

    for uid in unit_ids:
        unit = {}
        unit["metadata"] = unit_params[uid].get("metadata", {})
        unit["Q_E"] = np.array([Q_E_t[uid, t].X for t in T_idx])
        unit["Q_self"] = np.array([Q_self[uid, t].X for t in T_idx])
        unit["Q_load"] = np.maximum(unit["Q_E"] - unit["Q_self"], 0.0)
        unit["Q_off"] = unit["Q_self"].copy()
        unit["u"] = np.array([u[uid, t].X for t in T_idx])
        unit["v"] = np.array([v[uid, t].X for t in T_idx])
        unit["w"] = np.array([w[uid, t].X for t in T_idx])
        unit["Q_AS"] = np.array([[Q_AS_tf[uid, t, f].X for f in F_idx] for t in T_idx])
        unit["q_AS"] = np.array([[[q_AS[uid, t, q, f].X for f in F_idx] for q in Q_idx] for t in T_idx])

        base_mc = np.array([marginal_cost(uid, unit["Q_E"][t]) for t in T_idx])
        p_load_reconstructed = np.array([base_mc[t] + s_E_default for t in T_idx])

        q_load_reconstructed = np.zeros((T, P))
        q_off_reconstructed = np.zeros((T, P))
        for t in T_idx:
            q_load_reconstructed[t, :] = allocate_evenly(unit["Q_load"][t], P)
            q_off_reconstructed[t, :] = allocate_evenly(unit["Q_off"][t], P)

        p_as_vals = np.array([[p_AS[uid, q, f].X for f in F_idx] for q in Q_idx])

        unit["p_load"] = p_load_reconstructed
        unit["p_off"] = np.full((T, P), P_MFP * LF[uid])
        unit["delta_load"] = np.where(q_load_reconstructed.sum(axis=0) > 1e-6, 1.0, 0.0)
        unit["delta_off"] = np.where(q_off_reconstructed.sum(axis=0) > 1e-6, 1.0, 0.0)
        unit["p_AS"] = p_as_vals
        unit["q_load"] = q_load_reconstructed
        unit["q_off"] = q_off_reconstructed

        unit["spot_revenue"] = dt * float(sum(P_E_tilde[t] * LF[uid] * unit["Q_E"][t] for t in T_idx))
        unit["offload_cost"] = dt * float(
            sum(
                np.nanmean(unit["p_off"][t, :]) * unit["Q_off"][t]
                for t in T_idx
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
        unit["profit_from_components"] = (
            unit["spot_revenue"] +
            unit["fcas_revenue"] -
            unit["variable_cost"] -
            unit["startup_cost"]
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

    # [Change 6] Add optional diagnostics aligned with refined attribution/fixed-LP reporting definitions.
    diagnostics = {
        "epsilon_bind": epsilon_bind,
        "epsilon_dual": epsilon_dual,
        "weights": {
            "omega_dual": omega_dual,
            "omega_bind": omega_bind,
            "omega_dec": omega_dec,
        },
        "flags": {
            "A_on": attribution_on,
            "D_save": diagnostics_save,
            "L_fix": fixed_lp_on,
            "R_AS": relax_as_on,
        },
        "rows": {},
        "scores": {},
    }

    row_dual_available = bool(model.IsMIP == 0)
    if not row_dual_available:
        # In a production MILP solve, duals are not directly available.
        # Refined logic places fixed-LP diagnostics in an analysis layer, so we expose
        # slacks/binding flags now and leave duals as None unless a separate LP analysis is added.
        pass

    for cname, constr in diagnostic_constrs.items():
        try:
            slack_val = float(constr.Slack)
        except gp.GurobiError:
            slack_val = np.nan

        if row_dual_available:
            try:
                dual_val = float(constr.Pi)
            except gp.GurobiError:
                dual_val = None
        else:
            dual_val = None

        bind_val = 1 if np.isfinite(slack_val) and slack_val <= epsilon_bind else 0
        diagnostics["rows"][cname] = {
            "slack_pred": slack_val,
            "bind_pred": bind_val,
            "pi_pred": dual_val,
            "delta_slack": 0.0,
            "delta_bind": 0,
            "delta_pi": 0.0 if dual_val is not None else None,
        }

    # Row-family sensitivity summaries using available single-scenario outputs.
    family_names = sorted({name.split("_")[0] for name in diagnostic_constrs.keys()})
    for family in family_names:
        family_rows = [v for k, v in diagnostics["rows"].items() if k.startswith(family)]
        bind_series = np.array([row["bind_pred"] for row in family_rows], dtype=float)
        dual_series = np.array(
            [0.0 if row["delta_pi"] is None else abs(float(row["delta_pi"])) for row in family_rows],
            dtype=float,
        )
        # [Change 6] Decision-change metric is only fully defined under pred-vs-act comparison.
        # Here we expose a zero baseline unless external scenario analysis is supplied.
        dec_series = np.zeros(len(family_rows), dtype=float)

        S_dual = float(np.mean(dual_series)) if len(dual_series) else 0.0
        S_bind = float(np.mean(np.abs(bind_series))) if len(bind_series) else 0.0
        S_dec = float(np.mean(dec_series)) if len(dec_series) else 0.0
        diagnostics["scores"][family] = {
            "S_dual": S_dual,
            "S_bind": S_bind,
            "S_dec": S_dec,
            "Score": omega_dual * S_dual + omega_bind * S_bind + omega_dec * S_dec,
        }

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
        "n_starts": int(round(portfolio_v.sum())),
        "profit_from_components": total_spot + total_fcas - total_var - total_startup,
        # [Change 5] Expose robust valuation series used by the refined objective.
        "P_E_tilde": P_E_tilde,
        # [Change 7] Expose refined robustness parameters used by the production MILP.
        "robustness_params": {
            "beta_E": beta_E,
            "lambda_E": lambda_E,
            "sigma_E": sigma_E,
            "m_E": m_E,
            "rho_up": rho_up,
            "rho_dn": rho_dn,
            "m_en": m_en,
        },
        # [Change 7] Expose optional diagnostics layer outputs without changing dispatch decisions.
        "diagnostics": diagnostics,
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