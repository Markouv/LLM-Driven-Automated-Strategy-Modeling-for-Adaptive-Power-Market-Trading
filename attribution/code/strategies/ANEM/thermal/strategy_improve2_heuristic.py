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


def _sanitize_price_vector(values, name: str) -> np.ndarray:
    """Coerce to float and replace NaN/Inf via 1D interpolation along interval index."""
    flat = np.asarray(values, dtype=object).reshape(-1)
    arr = np.empty(flat.size, dtype=float)
    for i, value in enumerate(flat):
        try:
            arr[i] = float(value)
        except (TypeError, ValueError):
            arr[i] = np.nan
    bad = ~np.isfinite(arr)
    if not bad.any():
        return arr
    idx = np.arange(arr.size)
    good = np.isfinite(arr)
    if not good.any():
        raise ValueError(f"{name} has no finite price values")
    arr[bad] = np.interp(idx[bad], idx[good], arr[good])
    return arr


def _sanitize_price_matrix(values, name: str) -> np.ndarray:
    arr = np.asarray(values, dtype=object)
    if arr.ndim != 2:
        raise ValueError(f"{name} must be a 2D array")
    out = np.empty(arr.shape, dtype=float)
    for col in range(arr.shape[1]):
        out[:, col] = _sanitize_price_vector(arr[:, col], f"{name}[:,{col}]")
    return out


def solve_joint_bidding_strategy(boundary_conditions: dict) -> dict:
    """
    Joint daily bidding optimisation for a portfolio of generating units.

    Core MILP follows strategy_improve2.py: optimise physical dispatch (Q_E, FCAS)
    directly; energy bid prices/quantities are reconstructed in post-processing.
    Stochastic scenario prices and downside-risk penalty follow 124813 refinement.
    """
    # [Change 1] Support refined rolling-horizon stochastic energy inputs with fallback to original deterministic input.
    P_E_hat = boundary_conditions.get("P_E_hat", None)
    P_AS_hat = boundary_conditions["P_AS_hat"]
    unit_params = boundary_conditions["unit_params"]
    P_MPC = boundary_conditions["P_MPC"]
    P_MFP = boundary_conditions["P_MFP"]
    P_E_raw = boundary_conditions.get("P_E_raw", P_E_hat)
    b_t = np.asarray(boundary_conditions.get("b_t", np.zeros(48)), dtype=float)
    P_E_scenarios = boundary_conditions.get("P_E_scenarios", None)
    pi_s = boundary_conditions.get("pi_s", None)
    lambda_risk = float(boundary_conditions.get("lambda_risk", 0.0))
    u_fix = boundary_conditions.get("u_fix", {})
    rho_up_default = float(boundary_conditions.get("rho_up_default", 0.0))
    rho_dn_default = float(boundary_conditions.get("rho_dn_default", 0.0))
    rho_cap_default = float(boundary_conditions.get("rho_cap_default", 0.0))
    time_limit = 300.0
    mip_gap = 1e-4
    cost_pwl_segments = 12
    T = 48
    P = 10
    Q_bands = 10
    F = 10
    dt = 0.5
    s_E_default = np.asarray(
        boundary_conditions.get("s_E", [0, 3, 6, 10, 15, 22, 30, 45, 70, 120]),
        dtype=float,
    )
    if s_E_default.shape != (P,):
        raise ValueError("s_E must be shape (10,)")
    freeze_window = int(boundary_conditions.get("freeze_window", boundary_conditions.get("F_freeze", 0)))
    mip_output_flag = int(boundary_conditions.get("mip_output_flag", 1))
    F_raise = [0, 2, 4, 6, 8]
    F_lower = [1, 3, 5, 7, 9]

    if cost_pwl_segments < 1:
        raise ValueError("cost_pwl_segments must be at least 1")
    # [Change 2] Validate refined energy forecast inputs and construct bias-corrected forecast.
    if P_E_raw is None:
        raise ValueError("Either P_E_hat or P_E_raw must be provided")
    P_E_raw = _sanitize_price_vector(P_E_raw, "P_E_raw")
    if P_E_raw.shape != (T,):
        raise ValueError("P_E_raw must be shape (48,)")
    if b_t.shape != (T,):
        raise ValueError("b_t must be shape (48,)")
    if not np.all(np.isfinite(b_t)):
        raise ValueError("b_t must contain only finite values")
    P_E_tilde = P_E_raw + b_t
    if P_E_hat is not None:
        P_E_hat = _sanitize_price_vector(P_E_hat, "P_E_hat")
        if P_E_hat.shape != (T,):
            raise ValueError("P_E_hat must be shape (48,)")
    else:
        P_E_hat = P_E_tilde.copy()
    P_AS_hat = _sanitize_price_matrix(P_AS_hat, "P_AS_hat")
    if P_AS_hat.shape != (T, F):
        raise ValueError("P_AS_hat must be shape (48, 10)")
    if P_E_scenarios is None:
        P_E_scenarios = P_E_tilde.reshape(T, 1)
    else:
        P_E_scenarios = _sanitize_price_matrix(P_E_scenarios, "P_E_scenarios")
        if P_E_scenarios.shape[0] != T:
            raise ValueError("P_E_scenarios must have shape (48, S)")
    S = P_E_scenarios.shape[1]
    if pi_s is None:
        pi_s = np.full(S, 1.0 / S, dtype=float)
    else:
        pi_s = np.asarray(pi_s, dtype=float)
        if pi_s.shape != (S,):
            raise ValueError("pi_s must be shape (S,)")
    if np.any(pi_s < 0):
        raise ValueError("pi_s must be nonnegative")
    if not np.isclose(np.sum(pi_s), 1.0):
        raise ValueError("pi_s must sum to 1")
    if freeze_window < 0 or freeze_window > T:
        raise ValueError("freeze_window must be between 0 and 48")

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

    # [Change 1] Rolling inherited-state parameters with explicit defaults for backward compatibility.
    u_init = {uid: int(unit_params[uid].get("u_init", 1)) for uid in unit_ids}
    Q_E_init = {uid: float(unit_params[uid].get("Q_E_init", 0.0)) for uid in unit_ids}
    RMUT = {uid: int(unit_params[uid].get("RMUT", 0)) for uid in unit_ids}
    RMDT = {uid: int(unit_params[uid].get("RMDT", 0)) for uid in unit_ids}

    rho_up = {}
    rho_dn = {}
    rho_cap = {}
    kappa_lb = {}
    kappa_ub = {}
    kappa_up = {}
    kappa_dn = {}
    m_en = {}
    M_AS = {}
    Q_en_max_eff = {}
    for uid in unit_ids:
        rho_up[uid] = float(unit_params[uid].get("rho_up", rho_up_default))
        rho_dn[uid] = float(unit_params[uid].get("rho_dn", rho_dn_default))
        rho_cap[uid] = float(unit_params[uid].get("rho_cap", rho_cap_default))
        m_en_arr = np.asarray(
            unit_params[uid].get(
                "m_en",
                np.array([15.0 if f in {2, 4, 6} else 10.0 for f in range(F)], dtype=float),
            ),
            dtype=float,
        )
        m_en[uid] = m_en_arr
        kappa_lb[uid] = np.asarray(unit_params[uid].get("kappa_lb", np.full(F, 0.0)), dtype=float)
        kappa_ub[uid] = np.asarray(unit_params[uid].get("kappa_ub", np.full(F, 0.0)), dtype=float)
        kappa_up[uid] = float(unit_params[uid].get("kappa_up", 0.0))
        kappa_dn[uid] = float(unit_params[uid].get("kappa_dn", 1.0))
        if kappa_dn[uid] <= kappa_up[uid]:
            kappa_dn[uid] = max(kappa_up[uid] + 1.0, 1.0)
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

    Q_E_max_eff = {uid: (1.0 - rho_cap[uid]) * Q_E_max[uid] for uid in unit_ids}
    ramp_up_interval = {uid: (1.0 - rho_up[uid]) * R_up[uid] * 30.0 for uid in unit_ids}
    ramp_dn_interval = {uid: (1.0 - rho_dn[uid]) * R_dn[uid] * 30.0 for uid in unit_ids}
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
    model.setParam("OutputFlag", mip_output_flag)
    model.setParam("MIPFocus", 1)
    model.setParam("Presolve", 2)

    T_idx = range(T)
    P_idx = range(P)
    Q_idx = range(Q_bands)
    F_idx = range(F)
    S_idx = range(S)

    max_q_e = max(Q_E_max.values())
    max_r_f = max(float(np.max(R_f_max[uid])) for uid in unit_ids)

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
    s_en_lb = model.addVars(unit_ids, T_idx, F_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="s_en_lb")
    s_en_ub = model.addVars(unit_ids, T_idx, F_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="s_en_ub")
    r_up_slack = model.addVars(unit_ids, T_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="r_up_slack")
    r_dn_slack = model.addVars(unit_ids, T_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="r_dn_slack")
    d_s = model.addVars(S_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="d_s")

    for uid in unit_ids:
        for t in T_idx:
            model.addConstr(Q_self[uid, t] >= Q_E_min[uid] * u[uid, t], name=f"C4a_self_lb_{uid}_t{t}")
            model.addConstr(Q_self[uid, t] <= Q_E_max[uid] * u[uid, t], name=f"C4b_self_ub_{uid}_t{t}")
            model.addConstr(Q_E_t[uid, t] >= Q_E_min[uid] * u[uid, t], name=f"C6a_QE_lb_{uid}_t{t}")
            model.addConstr(Q_E_t[uid, t] <= Q_E_max_eff[uid] * u[uid, t], name=f"C6b_QE_ub_{uid}_t{t}")
            # Align with strategy_optimal settlement: Q_off == Q_self and Q_E = Q_load + Q_off.
            model.addConstr(Q_self[uid, t] == Q_E_t[uid, t], name=f"C8_self_eq_QE_{uid}_t{t}")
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
                    Q_E_t[uid, t] + s_en_lb[uid, t, f] >= Q_en_min[uid][f],
                    name=f"C22a_en_lb_{uid}_t{t}_f{f}",
                )
                model.addConstr(
                    Q_E_t[uid, t] - s_en_ub[uid, t, f] <= Q_en_max_eff[uid][f],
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
                Q_E_t[uid, t] + gp.quicksum(Q_AS_tf[uid, t, f] for f in F_raise)
                <= Q_E_max_eff[uid] * u[uid, t],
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

        model.addConstr(
            Q_E_t[uid, 0] - Q_E_init[uid] <= ramp_up_interval[uid],
            name=f"C15_ramp_up_init_{uid}",
        )
        model.addConstr(
            Q_E_init[uid] - Q_E_t[uid, 0] <= ramp_dn_interval[uid],
            name=f"C16_ramp_dn_init_{uid}",
        )
        model.addConstr(r_up_slack[uid, 0] == 0.0, name=f"C15a_rup_init_{uid}")
        model.addConstr(r_dn_slack[uid, 0] == 0.0, name=f"C16a_rdn_init_{uid}")
        for t in range(1, T):
            model.addConstr(
                Q_E_t[uid, t] - Q_E_t[uid, t - 1] <= ramp_up_interval[uid] + r_up_slack[uid, t],
                name=f"C15_ramp_up_{uid}_t{t}",
            )
            model.addConstr(
                Q_E_t[uid, t - 1] - Q_E_t[uid, t] <= ramp_dn_interval[uid] + r_dn_slack[uid, t],
                name=f"C16_ramp_dn_{uid}_t{t}",
            )

        for t in T_idx:
            # [Change 5] Anchor first-interval commitment transition to inherited commitment status.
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

        # [Change 5] Enforce residual minimum up/down obligations inherited into the rolling solve.
        for t in range(min(RMUT[uid], T)):
            model.addConstr(u[uid, t] == 1, name=f"C27_residual_MUT_{uid}_t{t}")
        for t in range(min(RMDT[uid], T)):
            model.addConstr(u[uid, t] == 0, name=f"C28_residual_MDT_{uid}_t{t}")

        # [Change 5] Enforce near-term commitment freeze whenever prior fixed decisions are provided.
        if uid in u_fix:
            fix_arr = np.asarray(u_fix[uid], dtype=float)
            if fix_arr.shape[0] < freeze_window:
                raise ValueError(f"u_fix for {uid} must have at least freeze_window entries")
            for t in range(freeze_window):
                model.addConstr(u[uid, t] == int(round(fix_arr[t])), name=f"C28_star_freeze_{uid}_t{t}")

    # Dispatch valuation uses P_E_hat (strategy_optimal-aligned); scenarios only for risk.
    spot_rev_expr = gp.quicksum(
        dt * P_E_hat[t] * LF[uid] * Q_E_t[uid, t]
        for uid in unit_ids for t in T_idx
    )
    R_E_s_expr = {
        s: gp.quicksum(
            dt * P_E_scenarios[t, s] * LF[uid] * Q_E_t[uid, t]
            for uid in unit_ids for t in T_idx
        )
        for s in S_idx
    }
    expected_energy_rev = gp.quicksum(pi_s[s] * R_E_s_expr[s] for s in S_idx)

    for s in S_idx:
        model.addConstr(
            d_s[s] >= spot_rev_expr - R_E_s_expr[s],
            name=f"Risk_downside_{s}",
        )

    fcas_rev = gp.quicksum(
        dt * P_AS_hat[t, f] * Q_AS_tf[uid, t, f]
        for uid in unit_ids for t in T_idx for f in F_idx
    )
    var_cost = gp.quicksum(var_cost_t[uid, t] for uid in unit_ids for t in T_idx)
    startup_cost_expr = gp.quicksum(C_SU[uid] * v[uid, t] for uid in unit_ids for t in T_idx)
    risk_penalty_expr = gp.quicksum(pi_s[s] * d_s[s] for s in S_idx)
    enablement_penalty_expr = gp.quicksum(
        kappa_lb[uid][f] * s_en_lb[uid, t, f] + kappa_ub[uid][f] * s_en_ub[uid, t, f]
        for uid in unit_ids for t in T_idx for f in F_idx
    )
    ramp_penalty_expr = gp.quicksum(
        kappa_up[uid] * r_up_slack[uid, t] + kappa_dn[uid] * r_dn_slack[uid, t]
        for uid in unit_ids for t in range(1, T)
    )
    model.setObjective(
        spot_rev_expr
        - lambda_risk * risk_penalty_expr
        + fcas_rev
        - var_cost
        - startup_cost_expr
        - enablement_penalty_expr
        - ramp_penalty_expr,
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
    total_spot = 0.0
    total_expected_spot = 0.0
    total_offload = 0.0
    total_fcas = 0.0
    total_var = 0.0
    total_var_exact = 0.0
    total_startup = 0.0
    total_enablement_penalty = 0.0
    total_ramp_penalty = 0.0

    def marginal_cost(uid: str, q: float) -> float:
        return (
            (c_fuel[uid] / LF[uid]) *
            (e_heat_a[uid] + 2.0 * e_heat_b[uid] * q + 3.0 * e_heat_c[uid] * q * q)
            + c_VOC[uid]
        )

    def allocate_evenly(total_qty: float, bands: int) -> np.ndarray:
        qty = max(0.0, float(total_qty))
        out = np.zeros(bands)
        if qty > 0.0:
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
        unit["s_en_lb"] = np.array([[s_en_lb[uid, t, f].X for f in F_idx] for t in T_idx])
        unit["s_en_ub"] = np.array([[s_en_ub[uid, t, f].X for f in F_idx] for t in T_idx])
        unit["r_up_slack"] = np.array([r_up_slack[uid, t].X for t in T_idx])
        unit["r_dn_slack"] = np.array([r_dn_slack[uid, t].X for t in T_idx])

        base_mc = np.array([marginal_cost(uid, unit["Q_E"][t]) for t in T_idx])
        p_load_reconstructed = np.zeros((T, P))
        for t in T_idx:
            p_row = base_mc[t] + s_E_default
            for i in range(1, P):
                p_row[i] = max(p_row[i], p_row[i - 1])
            ref_price = float(P_E_hat[t] * LF[uid])
            if p_row[-1] > ref_price:
                p_row = p_row * (ref_price / p_row[-1])
            p_load_reconstructed[t, :] = p_row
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

        unit["spot_revenue"] = float(
            sum(dt * P_E_hat[t] * LF[uid] * unit["Q_E"][t] for t in T_idx)
        )
        unit["expected_spot_revenue"] = float(sum(
            pi_s[s] * dt * sum(P_E_scenarios[t, s] * LF[uid] * unit["Q_E"][t] for t in T_idx)
            for s in S_idx
        ))
        unit["scenario_spot_revenue"] = np.array([
            dt * sum(P_E_scenarios[t, s] * LF[uid] * unit["Q_E"][t] for t in T_idx)
            for s in S_idx
        ])
        unit["offload_cost"] = dt * float(
            sum(np.nanmean(unit["p_off"][t, :]) * unit["Q_off"][t] for t in T_idx)
        )
        unit["fcas_revenue"] = dt * float(
            sum(P_AS_hat[t, f] * unit["Q_AS"][t, f] for t in T_idx for f in F_idx)
        )
        unit["variable_cost"] = float(sum(var_cost_t[uid, t].X for t in T_idx))
        unit["variable_cost_exact"] = float(sum(interval_variable_cost_exact(uid, unit["Q_E"][t]) for t in T_idx))
        unit["variable_cost_pwl_error"] = unit["variable_cost"] - unit["variable_cost_exact"]
        unit["startup_cost"] = float(sum(C_SU[uid] * unit["v"][t] for t in T_idx))
        unit["enablement_penalty"] = float(
            sum(
                kappa_lb[uid][f] * unit["s_en_lb"][t, f] + kappa_ub[uid][f] * unit["s_en_ub"][t, f]
                for t in T_idx for f in F_idx
            )
        )
        unit["ramp_penalty"] = float(
            sum(
                kappa_up[uid] * unit["r_up_slack"][t] + kappa_dn[uid] * unit["r_dn_slack"][t]
                for t in range(1, T)
            )
        )
        unit["n_starts"] = int(round(unit["v"].sum()))
        unit["profit_from_components"] = (
            unit["spot_revenue"] +
            unit["fcas_revenue"] -
            unit["variable_cost"] -
            unit["startup_cost"] -
            unit["enablement_penalty"] -
            unit["ramp_penalty"]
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
        total_expected_spot += unit["expected_spot_revenue"]
        total_offload += unit["offload_cost"]
        total_fcas += unit["fcas_revenue"]
        total_var += unit["variable_cost"]
        total_var_exact += unit["variable_cost_exact"]
        total_startup += unit["startup_cost"]
        total_enablement_penalty += unit["enablement_penalty"]
        total_ramp_penalty += unit["ramp_penalty"]

    scenario_revenue_vals = np.array([R_E_s_expr[s].getValue() for s in S_idx])
    downside_vals = np.array([d_s[s].X for s in S_idx])
    risk_penalty_val = float(sum(pi_s[s] * downside_vals[s] for s in S_idx))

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
        "expected_spot_revenue": total_expected_spot,
        "scenario_spot_revenue": scenario_revenue_vals,
        "offload_cost": total_offload,
        "fcas_revenue": total_fcas,
        "variable_cost": total_var,
        "variable_cost_exact": total_var_exact,
        "variable_cost_pwl_error": total_var - total_var_exact,
        "startup_cost": total_startup,
        "enablement_penalty": total_enablement_penalty,
        "ramp_penalty": total_ramp_penalty,
        "risk_penalty": risk_penalty_val,
        "downside_deviation": downside_vals,
        "n_starts": int(round(portfolio_v.sum())),
        "profit_from_components": (
            total_spot + total_fcas - total_var - total_startup
            - total_enablement_penalty - total_ramp_penalty
        ),
    }

    results.update(portfolio)
    results["units"] = units_out
    results["P_E_tilde"] = P_E_tilde
    results["pi_s"] = pi_s

    print("=" * 60)
    print("  Bayswater Portfolio Optimisation — Summary")
    print("=" * 60)
    print(f"  Solver status         : {model.Status}")
    print(f"  Total profit          : ${results['objective']:,.2f}")
    print(f"  Spot revenue          : ${results['spot_revenue']:,.2f}")
    print(f"  Expected spot revenue : ${results['expected_spot_revenue']:,.2f}")
    print(f"  FCAS revenue          : ${results['fcas_revenue']:,.2f}")
    print(f"  Variable cost         : ${results['variable_cost']:,.2f} (PWL)")
    print(f"  Variable cost exact   : ${results['variable_cost_exact']:,.2f}")
    print(f"  PWL cost error        : ${results['variable_cost_pwl_error']:,.2f}")
    print(f"  Startup cost          : ${results['startup_cost']:,.2f}")
    print(f"  Enablement penalty    : ${results['enablement_penalty']:,.2f}")
    print(f"  Ramp penalty          : ${results['ramp_penalty']:,.2f}")
    print(f"  Risk penalty          : ${results['risk_penalty']:,.2f}")
    print(f"  Profit from parts     : ${results['profit_from_components']:,.2f}")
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
    import copy

    import pandas as pd

    date_tag = "202601"
    real_price_path = _workspace.resolve_path(f'code/data/market_data/ANEM/PRICE/{date_tag}.csv')
    price_path = _workspace.resolve_path(f'code/data/market_data/ANEM/PRICE/{date_tag}average_forcast_bias_corrected.csv')
    registration_path = _workspace.resolve_path('code/data/market_data/ANEM/NEM Registration and Exemption List_new.xlsx')
    results_dir = (
        _workspace.resolve_path(f'code/attribution/results/ANEM/thermal/legacy_strategies/results_forcast_improve2_heuristic/results_forcast_improve2_heuristic_bias_corrected_{date_tag}')
    )

    # bias_corrected.csv already includes pooled bias; settlement uses P_E_hat directly.
    bias_b = 0.0
    # Single-scenario dispatch (strategy_optimal-aligned); risk penalty disabled for ex-post profit.
    lambda_risk = 0.0
    freeze_window = 0
    s_E = np.array([0.0, 3.0, 6.0, 10.0, 15.0, 22.0, 30.0, 45.0, 70.0, 120.0], dtype=float)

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

    base_unit_params = load_bayswater_unit_params(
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
    kappa_lb_default = np.zeros(10, dtype=float)
    kappa_ub_default = np.zeros(10, dtype=float)
    m_en_default = np.zeros(10, dtype=float)
    for uid in base_unit_params:
        base_unit_params[uid]["u_init"] = 1
        base_unit_params[uid]["Q_E_init"] = base_unit_params[uid]["Q_E_min"]
        base_unit_params[uid]["RMUT"] = 0
        base_unit_params[uid]["RMDT"] = 0
        base_unit_params[uid]["rho_up"] = 0.0
        base_unit_params[uid]["rho_dn"] = 0.0
        base_unit_params[uid]["rho_cap"] = 0.0
        base_unit_params[uid]["m_en"] = m_en_default.copy()
        base_unit_params[uid]["kappa_lb"] = kappa_lb_default.copy()
        base_unit_params[uid]["kappa_ub"] = kappa_ub_default.copy()
        base_unit_params[uid]["kappa_up"] = 0.0
        base_unit_params[uid]["kappa_dn"] = 0.0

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
        f"{date_tag}25", f"{date_tag}26", f"{date_tag}27", f"{date_tag}28", f"{date_tag}29", f"{date_tag}30", f"{date_tag}31",
    ]

    for date in date_list:
        head = 48 * (int(date[6:8]) - 1)
        tail = 48 * int(date[6:8])
        P_E_raw = _sanitize_price_vector(
            pd.to_numeric(df["RRP"][head:tail], errors="coerce"),
            f"P_E_raw_{date}",
        )
        P_AS_hat = _sanitize_price_matrix(
            df_actual[fcas_cols][head:tail].apply(pd.to_numeric, errors="coerce"),
            f"P_AS_hat_{date}",
        )
        b_t = np.full(48, bias_b, dtype=float)
        P_E_tilde = P_E_raw + b_t
        P_E_scenarios = P_E_tilde.reshape(48, 1)
        pi_s = np.array([1.0], dtype=float)

        unit_params = copy.deepcopy(base_unit_params)
        boundary_conditions = {
            "P_E_raw": P_E_raw,
            "P_E_hat": P_E_tilde,
            "P_AS_hat": P_AS_hat,
            "unit_params": unit_params,
            "P_MPC": 20300.0,
            "P_MFP": -1000.0,
            "b_t": b_t,
            "P_E_scenarios": P_E_scenarios,
            "pi_s": pi_s,
            "lambda_risk": lambda_risk,
            "s_E": s_E,
            "freeze_window": freeze_window,
        }
        results = solve_joint_bidding_strategy(boundary_conditions)

        output_path = f"{results_dir}/BAYSWATER_PORTFOLIO_{date}_results_adjusted.json"
        with _workspace.open_file(output_path, "w", encoding="utf-8") as f:
            json.dump(_to_json_serializable(results), f, ensure_ascii=False, indent=2)
        print(f"Results saved to: {output_path}")
