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
    # [Change 1] Add refined-strategy stochastic/CVaR and safeguard inputs with explicit initialization.
    b = np.asarray(boundary_conditions.get("b", np.zeros(48)), dtype=float)
    epsilon = np.asarray(boundary_conditions["epsilon"], dtype=float)
    pi = np.asarray(boundary_conditions["pi"], dtype=float)
    lambda_risk = float(boundary_conditions.get("lambda_risk", 0.0))
    beta = float(boundary_conditions.get("beta", 0.95))
    W_clr = float(boundary_conditions.get("W_clr", 1.0))
    Gamma_use = boundary_conditions.get("Gamma_use", "VALID")
    kappa_SU = float(boundary_conditions.get("kappa_SU", 1.0))
    A_start_input = boundary_conditions.get("A_start", None)
    GM_rob_input = boundary_conditions.get("GM_rob", None)

    M_big = 1e6
    time_limit = float(boundary_conditions.get("time_limit", 300.0))
    mip_gap = float(boundary_conditions.get("mip_gap", 1e-4))
    cost_pwl_segments = int(boundary_conditions.get("cost_pwl_segments", 8))
    s_E_default = np.asarray(
        boundary_conditions.get("s_E", [0, 3, 6, 10, 15, 22, 30, 45, 70, 120]),
        dtype=float,
    )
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
    # [Change 2] Validate refined-strategy scenario and risk inputs.
    if b.shape != (T,):
        raise ValueError("b must be shape (48,)")
    if epsilon.ndim != 2 or epsilon.shape[0] != T:
        raise ValueError("epsilon must be shape (48, S)")
    S = int(epsilon.shape[1])
    if pi.shape != (S,):
        raise ValueError("pi must be shape (S,)")
    if not np.isclose(float(np.sum(pi)), 1.0, atol=1e-8):
        raise ValueError("scenario probabilities pi must sum to 1")
    if np.any(pi < 0):
        raise ValueError("scenario probabilities pi must be nonnegative")
    if not (0.0 < beta < 1.0):
        raise ValueError("beta must be in (0, 1)")
    if W_clr <= 0.0:
        raise ValueError("W_clr must be > 0")
    if s_E_default.shape != (P,):
        raise ValueError("s_E must be shape (10,)")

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

    kappa_lb = {}
    kappa_ub = {}
    m_en = {}
    M_AS = {}
    Q_en_max_eff = {}
    for uid in unit_ids:
        m_en[uid] = np.asarray(
            unit_params[uid].get(
                "m_en",
                np.array([15.0 if f in {2, 4, 6} else 10.0 for f in range(F)], dtype=float),
            ),
            dtype=float,
        )
        kappa_lb[uid] = np.asarray(unit_params[uid].get("kappa_lb", np.full(F, 1e4)), dtype=float)
        kappa_ub[uid] = np.asarray(unit_params[uid].get("kappa_ub", np.full(F, 1e4)), dtype=float)
        Q_en_max_eff[uid] = Q_en_max[uid] - m_en[uid]
        M_AS_arr = np.zeros(F, dtype=float)
        for f in range(F):
            if f in F_raise:
                M_AS_arr[f] = min(
                    R_f_max[uid][f],
                    R_up[uid] * tau_f[uid][f],
                    Q_E_max[uid] - Q_E_min[uid],
                )
            else:
                M_AS_arr[f] = min(
                    R_f_max[uid][f],
                    R_dn[uid] * tau_f[uid][f],
                    Q_E_max[uid] - Q_E_min[uid],
                )
        M_AS[uid] = M_AS_arr

    # [Change 2] Construct calibrated and scenario energy prices from refined strategy logic.
    P_E_cal = np.asarray(P_E_hat, dtype=float) + b
    P_E_scen = P_E_cal[:, None] + epsilon

    # [Change 1] Build start-allowance map, using explicit A_start if supplied, otherwise exogenous GM_rob rule.
    A_start = {}
    if A_start_input is not None:
        for uid in unit_ids:
            arr = np.asarray(A_start_input[uid], dtype=float)
            if arr.shape != (T,):
                raise ValueError(f"A_start for {uid} must be shape ({T},)")
            A_start[uid] = arr
    elif GM_rob_input is not None:
        for uid in unit_ids:
            arr = np.asarray(GM_rob_input[uid], dtype=float)
            if arr.shape != (T,):
                raise ValueError(f"GM_rob for {uid} must be shape ({T},)")
            A_start[uid] = (arr >= kappa_SU * C_SU[uid]).astype(float)
    else:
        for uid in unit_ids:
            A_start[uid] = np.ones(T, dtype=float)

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
    model.setParam("MIPFocus", 1)
    model.setParam("Presolve", 2)
    model.setParam("Threads", 0)
    model.setParam("Heuristics", 0.15)
    model.setParam("Cuts", 1)

    T_idx = range(T)
    P_idx = range(P)
    Q_idx = range(Q_bands)
    F_idx = range(F)
    S_idx = range(S)

    max_q_e = max(Q_E_max.values())
    max_r_f = max(float(np.max(R_f_max[uid])) for uid in unit_ids)

    # Direct scenario dispatch (strategy_improve1-style): skip bid-band / soft-clearing MILP.
    p_AS = model.addVars(unit_ids, Q_idx, F_idx, lb=0.0, ub=P_MPC, vtype=GRB.CONTINUOUS, name="p_AS")
    Q_self = model.addVars(unit_ids, T_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_self")
    q_AS = model.addVars(unit_ids, T_idx, Q_idx, F_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="q_AS")
    u = model.addVars(unit_ids, T_idx, vtype=GRB.BINARY, name="u")
    v = model.addVars(unit_ids, T_idx, vtype=GRB.BINARY, name="v")
    w = model.addVars(unit_ids, T_idx, vtype=GRB.BINARY, name="w")

    Q_load_ts = model.addVars(unit_ids, T_idx, S_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_load_ts")
    Q_off_ts = model.addVars(unit_ids, T_idx, S_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_off_ts")
    Q_E_ts = model.addVars(unit_ids, T_idx, S_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_E_ts")
    var_cost_ts = model.addVars(unit_ids, T_idx, S_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="var_cost_ts")
    Q_AS_tf = model.addVars(unit_ids, T_idx, F_idx, lb=0.0, ub=max_r_f, vtype=GRB.CONTINUOUS, name="Q_AS_tf")
    Q_E_max_rob = model.addVars(unit_ids, T_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_E_max_rob")
    Q_E_min_rob = model.addVars(unit_ids, T_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_E_min_rob")
    z_tf = model.addVars(unit_ids, T_idx, F_idx, vtype=GRB.BINARY, name="z_tf")
    s_en_lb = model.addVars(unit_ids, T_idx, F_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="s_en_lb")
    s_en_ub = model.addVars(unit_ids, T_idx, F_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="s_en_ub")
    Pi_s = model.addVars(S_idx, lb=-GRB.INFINITY, vtype=GRB.CONTINUOUS, name="Pi_s")
    eta = model.addVar(lb=-GRB.INFINITY, vtype=GRB.CONTINUOUS, name="eta")
    xi = model.addVars(S_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="xi")

    for uid in unit_ids:
        for t in T_idx:
            model.addConstr(Q_self[uid, t] >= Q_E_min[uid] * u[uid, t], name=f"C4a_self_lb_{uid}_t{t}")
            model.addConstr(Q_self[uid, t] <= Q_E_max[uid] * u[uid, t], name=f"C4b_self_ub_{uid}_t{t}")

            for s in S_idx:
                model.addConstr(
                    Q_load_ts[uid, t, s] == Q_E_ts[uid, t, s] - Q_self[uid, t],
                    name=f"C5a_Qload_{uid}_t{t}_s{s}",
                )
                model.addConstr(
                    Q_off_ts[uid, t, s] == Q_self[uid, t],
                    name=f"C8_offload_eq_self_{uid}_t{t}_s{s}",
                )
                model.addConstr(Q_E_ts[uid, t, s] >= Q_E_min[uid] * u[uid, t], name=f"C6a_QE_lb_{uid}_t{t}_s{s}")
                model.addConstr(Q_E_ts[uid, t, s] <= Q_E_max[uid] * u[uid, t], name=f"C6b_QE_ub_{uid}_t{t}_s{s}")
                model.addConstr(
                    Q_load_ts[uid, t, s] <= Q_E_max[uid] - Q_self[uid, t],
                    name=f"C7_load_ub_{uid}_t{t}_s{s}",
                )
                model.addGenConstrPWL(
                    Q_E_ts[uid, t, s],
                    var_cost_ts[uid, t, s],
                    cost_breakpoints_x[uid],
                    cost_breakpoints_y[uid],
                    name=f"C6c_var_cost_pwl_{uid}_t{t}_s{s}",
                )
                model.addConstr(
                    Q_E_max_rob[uid, t] >= Q_E_ts[uid, t, s],
                    name=f"C24a_QE_max_env_{uid}_t{t}_s{s}",
                )
                model.addConstr(
                    Q_E_min_rob[uid, t] <= Q_E_ts[uid, t, s],
                    name=f"C25a_QE_min_env_{uid}_t{t}_s{s}",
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
                    Q_E_min_rob[uid, t] + s_en_lb[uid, t, f] >= Q_en_min[uid][f],
                    name=f"C22a_en_lb_{uid}_t{t}_f{f}",
                )
                model.addConstr(
                    Q_E_max_rob[uid, t] - s_en_ub[uid, t, f] <= Q_en_max_eff[uid][f],
                    name=f"C22b_en_ub_{uid}_t{t}_f{f}",
                )
                model.addConstr(
                    Q_AS_tf[uid, t, f] <= M_AS[uid][f] * z_tf[uid, t, f],
                    name=f"C22c_AS_z_{uid}_t{t}_f{f}",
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
                Q_E_max_rob[uid, t] + gp.quicksum(Q_AS_tf[uid, t, f] for f in F_raise)
                <= Q_E_max[uid] * u[uid, t],
                name=f"C24_raise_coopt_{uid}_t{t}",
            )
            model.addConstr(
                Q_E_min_rob[uid, t] - gp.quicksum(Q_AS_tf[uid, t, f] for f in F_lower)
                >= Q_E_min[uid] * u[uid, t],
                name=f"C25_lower_coopt_{uid}_t{t}",
            )

        for q in range(Q_bands - 1):
            for f in F_idx:
                model.addConstr(
                    p_AS[uid, q + 1, f] >= p_AS[uid, q, f],
                    name=f"C19_AS_mono_{uid}_q{q}_f{f}",
                )

        for s in S_idx:
            for t in range(1, T):
                model.addConstr(
                    Q_E_ts[uid, t, s] - Q_E_ts[uid, t - 1, s] <= ramp_up_interval[uid],
                    name=f"C15_ramp_up_{uid}_t{t}_s{s}",
                )
                model.addConstr(
                    Q_E_ts[uid, t - 1, s] - Q_E_ts[uid, t, s] <= ramp_dn_interval[uid],
                    name=f"C16_ramp_dn_{uid}_t{t}_s{s}",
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
            if str(Gamma_use).upper() == "INVALID":
                model.addConstr(
                    v[uid, t] <= float(A_start[uid][t]),
                    name=f"C29_start_gate_{uid}_t{t}",
                )

    startup_cost_expr = gp.quicksum(C_SU[uid] * v[uid, t] for uid in unit_ids for t in T_idx)
    fcas_rev_expr = gp.quicksum(
        dt * P_AS_hat[t, f] * Q_AS_tf[uid, t, f]
        for uid in unit_ids for t in T_idx for f in F_idx
    )
    enablement_penalty_expr = gp.quicksum(
        kappa_lb[uid][f] * s_en_lb[uid, t, f] + kappa_ub[uid][f] * s_en_ub[uid, t, f]
        for uid in unit_ids for t in T_idx for f in F_idx
    )

    for s in S_idx:
        spot_rev_s = gp.quicksum(
            dt * P_E_scen[t, s] * LF[uid] * Q_E_ts[uid, t, s]
            for uid in unit_ids for t in T_idx
        )
        var_cost_s = gp.quicksum(var_cost_ts[uid, t, s] for uid in unit_ids for t in T_idx)
        model.addConstr(
            Pi_s[s] == spot_rev_s + fcas_rev_expr - var_cost_s - startup_cost_expr - enablement_penalty_expr,
            name=f"C30_profit_def_s{s}",
        )
        model.addConstr(
            xi[s] >= -Pi_s[s] - eta,
            name=f"C31_cvar_excess_s{s}",
        )

    expected_profit_expr = gp.quicksum(float(pi[s]) * Pi_s[s] for s in S_idx)
    cvar_penalty_expr = lambda_risk * (
        eta + (1.0 / (1.0 - beta)) * gp.quicksum(float(pi[s]) * xi[s] for s in S_idx)
    )
    model.setObjective(expected_profit_expr - cvar_penalty_expr, GRB.MAXIMIZE)
    model.optimize()

    results = {"status": model.Status, "unit_ids": unit_ids}
    if model.Status not in (GRB.OPTIMAL, GRB.TIME_LIMIT):
        print(f"[WARNING] Model status: {model.Status}. No feasible solution found.")
        if model.Status in (GRB.INFEASIBLE, GRB.INF_OR_UNBD):
            try:
                model.computeIIS()
                iis_constr = [c.ConstrName for c in model.getConstrs() if c.IISConstr]
                print(f"[IIS] {len(iis_constr)} conflicting constraints (showing up to 15):")
                for name in iis_constr[:15]:
                    print(f"  {name}")
            except gp.GurobiError as exc:
                print(f"[IIS] computeIIS failed: {exc}")
        return results

    # [Change 8] Use expected scenario energy outputs for portfolio summary and expose scenario details.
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

    Pi_s_vals = np.array([Pi_s[s].X for s in S_idx], dtype=float)
    xi_vals = np.array([xi[s].X for s in S_idx], dtype=float)
    eta_val = float(eta.X)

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
        unit["Q_E_scenarios"] = np.array([[Q_E_ts[uid, t, s].X for t in T_idx] for s in S_idx]).T
        unit["Q_load_scenarios"] = np.array([[Q_load_ts[uid, t, s].X for t in T_idx] for s in S_idx]).T
        unit["Q_off_scenarios"] = np.array([[Q_off_ts[uid, t, s].X for t in T_idx] for s in S_idx]).T
        unit["Q_E"] = np.array([sum(pi[s] * Q_E_ts[uid, t, s].X for s in S_idx) for t in T_idx])
        unit["Q_self"] = np.array([Q_self[uid, t].X for t in T_idx])
        unit["Q_load"] = np.array([sum(pi[s] * Q_load_ts[uid, t, s].X for s in S_idx) for t in T_idx])
        unit["Q_off"] = np.array([sum(pi[s] * Q_off_ts[uid, t, s].X for s in S_idx) for t in T_idx])
        unit["u"] = np.array([u[uid, t].X for t in T_idx])
        unit["v"] = np.array([v[uid, t].X for t in T_idx])
        unit["w"] = np.array([w[uid, t].X for t in T_idx])
        unit["Q_AS"] = np.array([[Q_AS_tf[uid, t, f].X for f in F_idx] for t in T_idx])
        unit["q_AS"] = np.array([[[q_AS[uid, t, q, f].X for f in F_idx] for q in Q_idx] for t in T_idx])
        unit["s_en_lb"] = np.array([[s_en_lb[uid, t, f].X for f in F_idx] for t in T_idx])
        unit["s_en_ub"] = np.array([[s_en_ub[uid, t, f].X for f in F_idx] for t in T_idx])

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

        unit["spot_revenue"] = float(sum(
            pi[s] * dt * sum(P_E_scen[t, s] * LF[uid] * Q_E_ts[uid, t, s].X for t in T_idx)
            for s in S_idx
        ))
        unit["offload_cost"] = dt * float(
            sum(np.nanmean(unit["p_off"][t, :]) * unit["Q_off"][t] for t in T_idx)
        )
        unit["enablement_penalty"] = float(
            sum(
                kappa_lb[uid][f] * unit["s_en_lb"][t, f] + kappa_ub[uid][f] * unit["s_en_ub"][t, f]
                for t in T_idx for f in F_idx
            )
        )
        unit["fcas_revenue"] = dt * float(
            sum(P_AS_hat[t, f] * unit["Q_AS"][t, f] for t in T_idx for f in F_idx)
        )
        unit["variable_cost"] = float(sum(
            pi[s] * sum(var_cost_ts[uid, t, s].X for t in T_idx) for s in S_idx
        ))
        unit["variable_cost_exact"] = float(sum(
            pi[s] * sum(interval_variable_cost_exact(uid, Q_E_ts[uid, t, s].X) for t in T_idx) for s in S_idx
        ))
        unit["variable_cost_pwl_error"] = unit["variable_cost"] - unit["variable_cost_exact"]
        unit["startup_cost"] = float(sum(C_SU[uid] * unit["v"][t] for t in T_idx))
        unit["n_starts"] = int(round(unit["v"].sum()))
        unit["profit_from_components"] = (
            unit["spot_revenue"] +
            unit["fcas_revenue"] -
            unit["variable_cost"] -
            unit["startup_cost"] -
            unit["enablement_penalty"]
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
        # [Change 8] Add stochastic/CVaR outputs.
        "P_E_cal": P_E_cal,
        "P_E_scenarios": P_E_scen,
        "scenario_probabilities": pi,
        "scenario_profit": Pi_s_vals,
        "eta": eta_val,
        "xi": xi_vals,
        "expected_profit": float(np.dot(pi, Pi_s_vals)),
        "cvar_penalty": float(lambda_risk * (eta_val + (1.0 / (1.0 - beta)) * np.dot(pi, xi_vals))),
        "Gamma_use": Gamma_use,
    }

    results.update(portfolio)
    results["units"] = units_out

    print("=" * 60)
    print("  Bayswater Portfolio Optimisation — Summary")
    print("=" * 60)
    print(f"  Solver status       : {model.Status}")
    print(f"  Total objective     : ${results['objective']:,.2f}")
    print(f"  Expected profit     : ${results['expected_profit']:,.2f}")
    print(f"  CVaR penalty        : ${results['cvar_penalty']:,.2f}")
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
            "R_dn": 4.0,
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
    price_path = _workspace.resolve_path(f'code/data/market_data/ANEM/PRICE/{date_tag}average_forcast_bias_corrected.csv')
    # price_path = f"code/data/market_data/ANEM/PRICE/{date_tag}average_forcast.csv"
    real_price_path = _workspace.resolve_path(f'code/data/market_data/ANEM/PRICE/{date_tag}.csv')
    registration_path = _workspace.resolve_path('code/data/market_data/ANEM/NEM Registration and Exemption List_new.xlsx')
    results_dir = _workspace.resolve_path(f'code/attribution/results/ANEM/thermal/legacy_strategies/results_forcast_improve1_heuristic/results_forcast_improve1_heuristic_bias_corrected_{date_tag}')

    # strategy_refined_20260526_111830.md
    bias_b = 0.0  # CSV already bias-corrected; use 34.90 with raw average_forcast.csv
    mbe = -34.90
    epsilon_anchors = np.array(
        [
            -79.98 - mbe,
            0.5 * (-79.98 + -34.64) - mbe,
            -34.64 - mbe,
            0.5 * (-34.64 + 5.58) - mbe,
            5.58 - mbe,
        ],
        dtype=float,
    )
    epsilon = np.tile(epsilon_anchors, (48, 1))
    pi = np.array([0.10, 0.20, 0.40, 0.20, 0.10], dtype=float)
    beta = 0.90
    lambda_risk = 0.20
    W_clr = 15.0
    Gamma_use = "VALID"
    kappa_SU = 1.3
    L_GA_floor = 6
    dt_interval = 0.5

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

    fcas_cols = [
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
    ]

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
        P_E_hat = df["RRP"][head:tail].values
        P_AS_hat = df_actual[fcas_cols][head:tail].values.reshape(-1, 10)
        b = np.full(48, bias_b, dtype=float)
        P_E_scen = (P_E_hat + b)[:, None] + epsilon
        GM_rob = {}
        for uid in unit_params:
            lf = float(unit_params[uid]["LF"])
            q_max = float(unit_params[uid]["Q_E_max"])
            L = max(int(unit_params[uid]["MUT"]), L_GA_floor)
            gm = np.zeros(48, dtype=float)
            for t in range(48):
                end = min(t + L, 48)
                gm[t] = dt_interval * lf * q_max * sum(
                    float(np.min(P_E_scen[tau, :])) for tau in range(t, end)
                )
            GM_rob[uid] = gm
        boundary_conditions = {
            "P_E_hat": P_E_hat,
            "P_AS_hat": P_AS_hat,
            "unit_params": unit_params,
            "P_MPC": 20300.0,
            "P_MFP": -1000.0,
            "b": b,
            "epsilon": epsilon,
            "pi": pi,
            "lambda_risk": lambda_risk,
            "beta": beta,
            "W_clr": W_clr,
            "Gamma_use": Gamma_use,
            "kappa_SU": kappa_SU,
            "GM_rob": GM_rob,
        }
        results = solve_joint_bidding_strategy(boundary_conditions)

        output_path = f"{results_dir}/BAYSWATER_PORTFOLIO_{date}_results_adjusted.json"
        with _workspace.open_file(output_path, "w", encoding="utf-8") as f:
            json.dump(_to_json_serializable(results), f, ensure_ascii=False, indent=2)
        print(f"Results saved to: {output_path}")
