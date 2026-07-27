import gurobipy as gp
import numpy as np
from gurobipy import GRB

def solve_joint_bidding_strategy(boundary_conditions: dict) -> dict:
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

    # [Change 1] Add refined reliability gate, interval-specific uncertainty, forecast-quality regime, INVALID-mode valuation inputs, and fallback valuation inputs.
    beta_E = float(boundary_conditions.get("beta_E", 15.0))
    g_E = str(boundary_conditions.get("g_E", "GOOD")).upper()
    sigma_E_input = boundary_conditions.get("sigma_E", np.full(T, 44.27))
    sigma_E = np.asarray(sigma_E_input, dtype=float)
    if sigma_E.shape == ():
        sigma_E = np.full(T, float(sigma_E))
    if sigma_E.shape != (T,):
        raise ValueError("sigma_E must be scalar or shape (48,)")

    # [Change 1] Apply regime-specific defaults recommended by refined strategy logic.
    lambda_E_default = 0.8 if g_E == "GOOD" else 0.9
    m_E_default = 50.0 if g_E == "GOOD" else 55.0
    lambda_E = float(boundary_conditions.get("lambda_E", lambda_E_default))
    m_E = float(boundary_conditions.get("m_E", m_E_default))

    gamma_E = float(boundary_conditions.get("gamma_E", 0.0))
    P_rule = np.asarray(boundary_conditions.get("P_rule", np.zeros(T)), dtype=float)
    if P_rule.shape != (T,):
        raise ValueError("P_rule must be shape (48,)")
    eta_rule = float(boundary_conditions.get("eta_rule", 0.35))

    # [Change 1] Add INVALID-regime operating mode and floor-only valuation inputs.
    m_inv = str(boundary_conditions.get("m_inv", "NO_ARBITRAGE")).upper()
    P_floor_input = boundary_conditions.get("P_floor", np.zeros(T))
    P_floor = np.asarray(P_floor_input, dtype=float)
    if P_floor.shape == ():
        P_floor = np.full(T, float(P_floor))
    if P_floor.shape != (T,):
        raise ValueError("P_floor must be scalar or shape (48,)")

    rho_up_default = float(boundary_conditions.get("rho_up_default", 0.10))
    rho_dn_default = float(boundary_conditions.get("rho_dn_default", 0.10))
    rho_cap_default = float(boundary_conditions.get("rho_cap_default", 0.0))
    s_E_default = np.asarray(
        boundary_conditions.get("s_E", [0, 3, 6, 10, 15, 22, 30, 45, 70, 120]),
        dtype=float,
    )
    if s_E_default.shape != (P,):
        raise ValueError("s_E must be shape (10,)")
    if not (0.0 <= gamma_E <= 1.0):
        raise ValueError("gamma_E must be in [0,1]")
    if not (0.0 <= eta_rule <= 1.0):
        raise ValueError("eta_rule must be in [0,1]")
    if g_E not in {"GOOD", "NORMAL", "INVALID"}:
        raise ValueError("g_E must be one of {'GOOD', 'NORMAL', 'INVALID'}")
    if m_inv not in {"NO_ARBITRAGE", "FLOOR_ONLY", "RULE"}:
        raise ValueError("m_inv must be one of {'NO_ARBITRAGE', 'FLOOR_ONLY', 'RULE'}")

    # [Change 1] Add optional INVALID-regime dispatch cap input \bar Q^{rule}_{i,t}.
    Q_rule_max = {}
    for uid in unit_ids:
        q_rule_input = unit_params[uid].get("Q_rule_max", boundary_conditions.get("Q_rule_max", None))
        if q_rule_input is None:
            Q_rule_max[uid] = None
        else:
            q_rule_arr = np.asarray(q_rule_input, dtype=float)
            if q_rule_arr.shape == ():
                q_rule_arr = np.full(T, float(q_rule_arr))
            if q_rule_arr.shape != (T,):
                raise ValueError(f"Q_rule_max for {uid} must be scalar or shape (48,)")
            Q_rule_max[uid] = q_rule_arr

    rho_up = {}
    rho_dn = {}
    rho_cap = {}
    m_en = {}
    kappa_lb = {}
    kappa_ub = {}
    kappa_up = {}
    kappa_dn = {}
    # [Change 3] Add new diagnostic penalty parameters for recourse family slacks.
    kappa_cap = {}
    kappa_share_raise = {}
    kappa_share_lower = {}
    for uid in unit_ids:
        rho_up[uid] = float(unit_params[uid].get("rho_up", rho_up_default))
        rho_dn[uid] = float(unit_params[uid].get("rho_dn", rho_dn_default))
        rho_cap[uid] = float(unit_params[uid].get("rho_cap", rho_cap_default))
        if not (0.0 <= rho_up[uid] < 1.0):
            raise ValueError(f"rho_up for {uid} must be in [0,1)")
        if not (0.0 <= rho_dn[uid] < 1.0):
            raise ValueError(f"rho_dn for {uid} must be in [0,1)")
        if not (0.0 <= rho_cap[uid] < 1.0):
            raise ValueError(f"rho_cap for {uid} must be in [0,1)")

        if "m_en" in unit_params[uid]:
            m_en_arr = np.asarray(unit_params[uid]["m_en"], dtype=float)
            if m_en_arr.shape != (F,):
                raise ValueError(f"m_en for {uid} must be shape ({F},)")
        else:
            # Recommended initial values:
            # 15 for service indices {3,5,7} in 1-based indexing -> {2,4,6} in 0-based.
            m_en_arr = np.array([15.0 if f in {2, 4, 6} else 10.0 for f in range(F)], dtype=float)
        m_en[uid] = m_en_arr

        kappa_lb_arr = np.asarray(unit_params[uid].get("kappa_lb", np.full(F, 1e4)), dtype=float)
        kappa_ub_arr = np.asarray(unit_params[uid].get("kappa_ub", np.full(F, 1e4)), dtype=float)
        if kappa_lb_arr.shape != (F,):
            raise ValueError(f"kappa_lb for {uid} must be shape ({F},)")
        if kappa_ub_arr.shape != (F,):
            raise ValueError(f"kappa_ub for {uid} must be shape ({F},)")
        kappa_lb[uid] = kappa_lb_arr
        kappa_ub[uid] = kappa_ub_arr

        kappa_up[uid] = float(unit_params[uid].get("kappa_up", 1e3))
        kappa_dn[uid] = float(unit_params[uid].get("kappa_dn", 2e3))
        if kappa_up[uid] < 0.0:
            raise ValueError(f"kappa_up for {uid} must be nonnegative")
        if kappa_dn[uid] < 0.0:
            raise ValueError(f"kappa_dn for {uid} must be nonnegative")
        if kappa_dn[uid] <= kappa_up[uid]:
            raise ValueError(f"kappa_dn for {uid} must be greater than kappa_up")

        # [Change 3] Per refined recourse attribution, add penalties for capability/share diagnostic slacks.
        kappa_cap_arr = np.asarray(unit_params[uid].get("kappa_cap", np.full(F, 1e4)), dtype=float)
        if kappa_cap_arr.shape != (F,):
            raise ValueError(f"kappa_cap for {uid} must be shape ({F},)")
        if np.any(kappa_cap_arr < 0.0):
            raise ValueError(f"kappa_cap for {uid} must be nonnegative")
        kappa_cap[uid] = kappa_cap_arr

        kappa_share_raise[uid] = float(unit_params[uid].get("kappa_share_raise", 1e4))
        kappa_share_lower[uid] = float(unit_params[uid].get("kappa_share_lower", 1e4))
        if kappa_share_raise[uid] < 0.0:
            raise ValueError(f"kappa_share_raise for {uid} must be nonnegative")
        if kappa_share_lower[uid] < 0.0:
            raise ValueError(f"kappa_share_lower for {uid} must be nonnegative")

    # [Change 2] Use refined derated effective capacity, derated ramps, and tight service-specific FCAS activation bounds.
    Q_E_max_eff = {uid: (1.0 - rho_cap[uid]) * Q_E_max[uid] for uid in unit_ids}
    ramp_up_interval = {uid: (1.0 - rho_up[uid]) * R_up[uid] * 30.0 for uid in unit_ids}
    ramp_dn_interval = {uid: (1.0 - rho_dn[uid]) * R_dn[uid] * 30.0 for uid in unit_ids}
    ramp_cap_raise = {uid: np.array([R_up[uid] * tau_f[uid][f] for f in range(F)]) for uid in unit_ids}
    ramp_cap_lower = {uid: np.array([R_dn[uid] * tau_f[uid][f] for f in range(F)]) for uid in unit_ids}

    # [Change 2] Apply FCAS upper enablement derating margins and build tight M_AS bounds.
    Q_en_max_eff = {uid: Q_en_max[uid] - m_en[uid] for uid in unit_ids}
    M_AS = {}
    for uid in unit_ids:
        M_AS_arr = np.zeros(F, dtype=float)
        for f in range(F):
            if f in F_raise:
                M_AS_arr[f] = min(R_f_max[uid][f], R_up[uid] * tau_f[uid][f], Q_E_max[uid] - Q_E_min[uid])
            else:
                M_AS_arr[f] = min(R_f_max[uid][f], R_dn[uid] * tau_f[uid][f], Q_E_max[uid] - Q_E_min[uid])
        M_AS[uid] = M_AS_arr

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

    # [Change 1] Construct regime-switched internal energy valuation used in the master objective with refined INVALID modes.
    P_E_base = P_E_hat + beta_E - lambda_E * sigma_E - m_E
    if g_E in {"GOOD", "NORMAL"}:
        P_E_tilde = gamma_E * P_E_base
    else:
        if m_inv == "NO_ARBITRAGE":
            P_E_tilde = np.zeros(T)
        elif m_inv == "FLOOR_ONLY":
            P_E_tilde = P_floor.copy()
        else:  # RULE
            P_E_tilde = eta_rule * P_rule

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

    # [Change 2] Remove energy bid price variables and energy/FCAS clearing binaries from the core optimization.
    # FCAS bid prices are retained only because refined logic keeps FCAS price monotonicity.
    p_AS = model.addVars(unit_ids, Q_idx, F_idx, lb=0.0, ub=P_MPC, vtype=GRB.CONTINUOUS, name="p_AS")

    Q_self = model.addVars(unit_ids, T_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_self")
    q_AS = model.addVars(unit_ids, T_idx, Q_idx, F_idx, lb=0.0, ub=max_q_e, vtype=GRB.INTEGER, name="q_AS")
    u = model.addVars(unit_ids, T_idx, vtype=GRB.BINARY, name="u")
    v = model.addVars(unit_ids, T_idx, vtype=GRB.BINARY, name="v")
    w = model.addVars(unit_ids, T_idx, vtype=GRB.BINARY, name="w")

    # [Change 3] Add soft enablement slacks and ramp recourse slacks required by refined constraints/objective.
    Q_E_t = model.addVars(unit_ids, T_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_E_t")
    var_cost_t = model.addVars(unit_ids, T_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="var_cost_t")
    Q_AS_tf = model.addVars(unit_ids, T_idx, F_idx, lb=0.0, ub=max_r_f, vtype=GRB.CONTINUOUS, name="Q_AS_tf")
    z_tf = model.addVars(unit_ids, T_idx, F_idx, vtype=GRB.BINARY, name="z_tf")
    s_en_lb = model.addVars(unit_ids, T_idx, F_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="s_en_lb")
    s_en_ub = model.addVars(unit_ids, T_idx, F_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="s_en_ub")
    r_up_slack = model.addVars(unit_ids, T_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="r_up_slack")
    r_dn_slack = model.addVars(unit_ids, T_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="r_dn_slack")

    for uid in unit_ids:
        c_mc_min = (
            (c_fuel[uid] / LF[uid]) *
            (e_heat_a[uid] + 2 * e_heat_b[uid] * Q_E_min[uid] + 3 * e_heat_c[uid] * Q_E_min[uid] ** 2) +
            c_VOC[uid]
        )

        for t in T_idx:
            # [Change 2] Refined core model keeps self-dispatch and dispatch directly, with derated effective energy upper bound.
            model.addConstr(Q_self[uid, t] >= Q_E_min[uid] * u[uid, t], name=f"C2a_self_lb_{uid}_t{t}")
            model.addConstr(Q_self[uid, t] <= Q_E_max[uid] * u[uid, t], name=f"C2b_self_ub_{uid}_t{t}")

            model.addConstr(Q_E_t[uid, t] >= Q_E_min[uid] * u[uid, t], name=f"C1a_QE_lb_{uid}_t{t}")
            model.addConstr(Q_E_t[uid, t] <= Q_E_max_eff[uid] * u[uid, t], name=f"C1b_QE_ub_{uid}_t{t}")

            # [Change 2] Add optional INVALID-regime dispatch cap when provided by desk policy.
            if g_E == "INVALID" and Q_rule_max[uid] is not None:
                model.addConstr(
                    Q_E_t[uid, t] <= Q_rule_max[uid][t] * u[uid, t],
                    name=f"C1c_QE_rule_cap_{uid}_t{t}",
                )

            model.addGenConstrPWL(
                Q_E_t[uid, t],
                var_cost_t[uid, t],
                cost_breakpoints_x[uid],
                cost_breakpoints_y[uid],
                name=f"C20_var_cost_pwl_{uid}_t{t}",
            )

            for f in F_idx:
                model.addConstr(
                    Q_AS_tf[uid, t, f] == gp.quicksum(q_AS[uid, t, q, f] for q in Q_idx),
                    name=f"C10_QAS_def_{uid}_t{t}_f{f}",
                )
                model.addConstr(
                    Q_AS_tf[uid, t, f] <= R_f_max[uid][f] * u[uid, t],
                    name=f"C12_AS_cap_{uid}_t{t}_f{f}",
                )
                # [Change 2] Replace hard FCAS enablement gating by soft lower/upper enablement constraints with penalties.
                model.addConstr(
                    Q_E_t[uid, t] + s_en_lb[uid, t, f] >= Q_en_min[uid][f],
                    name=f"C13_en_lb_soft_{uid}_t{t}_f{f}",
                )
                model.addConstr(
                    Q_E_t[uid, t] - s_en_ub[uid, t, f] <= Q_en_max_eff[uid][f],
                    name=f"C14_en_ub_soft_{uid}_t{t}_f{f}",
                )
                model.addConstr(
                    Q_AS_tf[uid, t, f] <= M_AS[uid][f] * z_tf[uid, t, f],
                    name=f"C15_AS_z_tight_{uid}_t{t}_f{f}",
                )

            for f in F_raise:
                model.addConstr(
                    Q_AS_tf[uid, t, f] <= ramp_cap_raise[uid][f],
                    name=f"C16_raise_ramp_{uid}_t{t}_f{f}",
                )
            for f in F_lower:
                model.addConstr(
                    Q_AS_tf[uid, t, f] <= ramp_cap_lower[uid][f],
                    name=f"C17_lower_ramp_{uid}_t{t}_f{f}",
                )

            model.addConstr(
                Q_E_t[uid, t] + gp.quicksum(Q_AS_tf[uid, t, f] for f in F_raise)
                <= Q_E_max_eff[uid] * u[uid, t],
                name=f"C18_raise_coopt_{uid}_t{t}",
            )
            model.addConstr(
                Q_E_t[uid, t] - gp.quicksum(Q_AS_tf[uid, t, f] for f in F_lower)
                >= Q_E_min[uid] * u[uid, t],
                name=f"C19_lower_coopt_{uid}_t{t}",
            )

        for q in range(Q_bands - 1):
            for f in F_idx:
                model.addConstr(
                    p_AS[uid, q + 1, f] >= p_AS[uid, q, f],
                    name=f"C11_AS_mono_{uid}_q{q}_f{f}",
                )

        for t in range(1, T):
            # [Change 2] Add ramp recourse slack variables to refined ramp constraints.
            model.addConstr(
                Q_E_t[uid, t] - Q_E_t[uid, t - 1] <= ramp_up_interval[uid] + r_up_slack[uid, t],
                name=f"C3_ramp_up_{uid}_t{t}",
            )
            model.addConstr(
                Q_E_t[uid, t - 1] - Q_E_t[uid, t] <= ramp_dn_interval[uid] + r_dn_slack[uid, t],
                name=f"C4_ramp_dn_{uid}_t{t}",
            )

        # [Change 3] Keep ramp slack at zero in the first interval since recourse applies for t >= 1 only.
        model.addConstr(r_up_slack[uid, 0] == 0.0, name=f"C3a_rup_init_{uid}")
        model.addConstr(r_dn_slack[uid, 0] == 0.0, name=f"C4a_rdn_init_{uid}")

        for t in T_idx:
            # [Change 2] Preserve initial commitment condition u_{i,0}=1 via inherited prior-state assumption.
            u_prev = u[uid, t - 1] if t > 0 else 1
            model.addConstr(v[uid, t] - w[uid, t] == u[uid, t] - u_prev, name=f"C5_commit_{uid}_t{t}")
            model.addConstr(v[uid, t] + w[uid, t] <= 1, name=f"C6_commit_{uid}_t{t}")

            lo_mut = max(0, t - MUT[uid] + 1)
            lo_mdt = max(0, t - MDT[uid] + 1)
            model.addConstr(
                gp.quicksum(v[uid, s] for s in range(lo_mut, t + 1)) <= u[uid, t],
                name=f"C7_MUT_{uid}_t{t}",
            )
            model.addConstr(
                gp.quicksum(w[uid, s] for s in range(lo_mdt, t + 1)) <= 1 - u[uid, t],
                name=f"C8_MDT_{uid}_t{t}",
            )

    # [Change 2] Use regime-switched energy valuation and add soft-enablement / ramp-slack penalties to the objective.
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
    enablement_penalty = gp.quicksum(
        kappa_lb[uid][f] * s_en_lb[uid, t, f] + kappa_ub[uid][f] * s_en_ub[uid, t, f]
        for uid in unit_ids for t in T_idx for f in F_idx
    )
    ramp_penalty = gp.quicksum(
        kappa_up[uid] * r_up_slack[uid, t] + kappa_dn[uid] * r_dn_slack[uid, t]
        for uid in unit_ids for t in range(1, T)
    )
    model.setObjective(
        spot_rev + fcas_rev - var_cost - startup_cost_expr - enablement_penalty - ramp_penalty,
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
    portfolio_s_en_lb = np.zeros((T, F))
    portfolio_s_en_ub = np.zeros((T, F))
    portfolio_r_up_slack = np.zeros(T)
    portfolio_r_dn_slack = np.zeros(T)
    units_out = {}
    total_spot = 0.0
    total_offload = 0.0
    total_fcas = 0.0
    total_var = 0.0
    total_var_exact = 0.0
    total_startup = 0.0
    total_enablement_penalty = 0.0
    total_ramp_penalty = 0.0

    # [Change 4] Helper functions for post-solve reconstruction of energy bids and quantities.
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
        base = qty / bands
        out[:] = base
        return out

    for uid in unit_ids:
        unit = {}
        unit["metadata"] = unit_params[uid].get("metadata", {})
        unit["Q_E"] = np.array([Q_E_t[uid, t].X for t in T_idx])
        unit["Q_self"] = np.array([Q_self[uid, t].X for t in T_idx])
        # [Change 4] Reconstruct load/off quantities from solved dispatch and self-dispatch.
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

        # [Change 4] Reconstruct monotone energy bid prices from solved dispatch and fixed spread template.
        base_mc = np.array([marginal_cost(uid, unit["Q_E"][t]) for t in T_idx])
        p_load_reconstructed = np.array([base_mc[t] + s_E_default for t in T_idx])

        # [Change 4] Reconstruct energy bid quantities outside the core optimization.
        q_load_reconstructed = np.zeros((T, P))
        q_off_reconstructed = np.zeros((T, P))
        for t in T_idx:
            q_load_reconstructed[t, :] = allocate_evenly(unit["Q_load"][t], P)
            q_off_reconstructed[t, :] = allocate_evenly(unit["Q_off"][t], P)

        p_as_vals = np.array([[p_AS[uid, q, f].X for f in F_idx] for q in Q_idx])

        # Preserve original-style output keys as closely as possible.
        unit["p_load"] = p_load_reconstructed
        unit["p_off"] = np.full((T, P), P_MFP * LF[uid])
        unit["delta_load"] = np.where(q_load_reconstructed.sum(axis=0) > 1e-6, 1.0, 0.0)
        unit["delta_off"] = np.where(q_off_reconstructed.sum(axis=0) > 1e-6, 1.0, 0.0)
        unit["p_AS"] = p_as_vals
        unit["q_load"] = q_load_reconstructed
        unit["q_off"] = q_off_reconstructed

        # [Change 4] Report regime-switched energy revenue and new penalty components from the refined objective.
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
        portfolio_s_en_lb += unit["s_en_lb"]
        portfolio_s_en_ub += unit["s_en_ub"]
        portfolio_r_up_slack += unit["r_up_slack"]
        portfolio_r_dn_slack += unit["r_dn_slack"]

        total_spot += unit["spot_revenue"]
        total_offload += unit["offload_cost"]
        total_fcas += unit["fcas_revenue"]
        total_var += unit["variable_cost"]
        total_var_exact += unit["variable_cost_exact"]
        total_startup += unit["startup_cost"]
        total_enablement_penalty += unit["enablement_penalty"]
        total_ramp_penalty += unit["ramp_penalty"]

    # [Change 3] Add diagnostic recourse attribution LP with fixed commitment and scenario-indexed continuous operating variables.
    recourse_results = {
        "status": None,
        "objective": None,
        "scenario_profits": {},
        "weighted_profit": None,
        "deviation_penalty": None,
        "scenarios": {},
        "scenario_weights": {},
        "chi": None,
        # [Change 4] Expose diagnostic family definitions and reporting inputs.
        "diagnostic_families": [
            "RAMP_UP",
            "RAMP_DN",
            "ENABLEMENT_LB",
            "ENABLEMENT_UB",
            "RAISE_SHARE",
            "LOWER_SHARE",
            "FCAS_CAP",
        ],
        "family_score_weights": None,
        "family_rank_threshold": None,
    }
    omega_names = boundary_conditions.get("omega_names", ["forecast", "actual", "P10", "P50", "P90"])
    omega_names = [str(x) for x in omega_names]
    n_omega = len(omega_names)
    if n_omega > 0:
        pi_omega_input = boundary_conditions.get("pi_omega", np.full(n_omega, 1.0 / n_omega))
        pi_omega = np.asarray(pi_omega_input, dtype=float)
        if pi_omega.shape != (n_omega,):
            raise ValueError("pi_omega must have length equal to len(omega_names)")
        if np.any(pi_omega < 0.0):
            raise ValueError("pi_omega must be nonnegative")
        chi = float(boundary_conditions.get("chi", 0.0))
        if chi < 0.0:
            raise ValueError("chi must be nonnegative")

        # [Change 4] Reporting-only family attribution score parameters.
        alpha_fam = float(boundary_conditions.get("alpha", 0.0))
        beta_fam = float(boundary_conditions.get("beta", 0.0))
        gamma_fam = float(boundary_conditions.get("gamma", 0.0))
        delta_rank = float(boundary_conditions.get("delta_rank", 0.0))
        if alpha_fam < 0.0 or beta_fam < 0.0 or gamma_fam < 0.0 or delta_rank < 0.0:
            raise ValueError("alpha, beta, gamma, and delta_rank must be nonnegative")

        P_E_omega_input = boundary_conditions.get("P_E_omega", None)
        if P_E_omega_input is None:
            P_E_omega = np.tile(P_E_hat.reshape(1, T), (n_omega, 1))
        else:
            P_E_omega = np.asarray(P_E_omega_input, dtype=float)
            if P_E_omega.shape != (n_omega, T):
                raise ValueError("P_E_omega must be shape (n_omega, 48)")

        P_AS_omega_input = boundary_conditions.get("P_AS_omega", None)
        if P_AS_omega_input is None:
            P_AS_omega = np.tile(P_AS_hat.reshape(1, T, F), (n_omega, 1, 1))
        else:
            P_AS_omega = np.asarray(P_AS_omega_input, dtype=float)
            if P_AS_omega.shape != (n_omega, T, F):
                raise ValueError("P_AS_omega must be shape (n_omega, 48, 10)")

        fix_z_in_recourse = bool(boundary_conditions.get("fix_z_in_recourse", False))

        rec_model = gp.Model("NEM_Joint_Bidding_Recourse_Attribution")
        rec_model.setParam("TimeLimit", time_limit)
        rec_model.setParam("MIPGap", mip_gap)
        rec_model.setParam("OutputFlag", 1)

        O_idx = range(n_omega)

        Q_E_rec = rec_model.addVars(unit_ids, O_idx, T_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_E_rec")
        var_cost_rec = rec_model.addVars(unit_ids, O_idx, T_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="var_cost_rec")
        Q_AS_rec = rec_model.addVars(unit_ids, O_idx, T_idx, F_idx, lb=0.0, ub=max_r_f, vtype=GRB.CONTINUOUS, name="Q_AS_rec")
        s_en_lb_rec = rec_model.addVars(unit_ids, O_idx, T_idx, F_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="s_en_lb_rec")
        s_en_ub_rec = rec_model.addVars(unit_ids, O_idx, T_idx, F_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="s_en_ub_rec")
        r_up_rec = rec_model.addVars(unit_ids, O_idx, T_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="r_up_rec")
        r_dn_rec = rec_model.addVars(unit_ids, O_idx, T_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="r_dn_rec")
        d_plus = rec_model.addVars(unit_ids, O_idx, T_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="d_plus")
        d_minus = rec_model.addVars(unit_ids, O_idx, T_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="d_minus")
        # [Change 3] Add explicit diagnostic recourse slack variables for capability and sharing families.
        xi_cap = rec_model.addVars(unit_ids, O_idx, T_idx, F_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="xi_cap")
        xi_share_raise = rec_model.addVars(unit_ids, O_idx, T_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="xi_share_raise")
        xi_share_lower = rec_model.addVars(unit_ids, O_idx, T_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="xi_share_lower")

        for uid in unit_ids:
            for o in O_idx:
                for t in T_idx:
                    # [Change 3] Fix commitment structure to master solution and impose scenario-indexed continuous analogues of master constraints.
                    u_fix = float(round(u[uid, t].X))
                    rec_model.addConstr(Q_E_rec[uid, o, t] >= Q_E_min[uid] * u_fix, name=f"RC1a_QE_lb_{uid}_o{o}_t{t}")
                    rec_model.addConstr(Q_E_rec[uid, o, t] <= Q_E_max_eff[uid] * u_fix, name=f"RC1b_QE_ub_{uid}_o{o}_t{t}")

                    # [Change 2] Add optional INVALID-regime dispatch cap to recourse analog as a continuous operational constraint.
                    if g_E == "INVALID" and Q_rule_max[uid] is not None:
                        rec_model.addConstr(
                            Q_E_rec[uid, o, t] <= Q_rule_max[uid][t] * u_fix,
                            name=f"RC1c_QE_rule_cap_{uid}_o{o}_t{t}",
                        )

                    rec_model.addGenConstrPWL(
                        Q_E_rec[uid, o, t],
                        var_cost_rec[uid, o, t],
                        cost_breakpoints_x[uid],
                        cost_breakpoints_y[uid],
                        name=f"RC20_var_cost_pwl_{uid}_o{o}_t{t}",
                    )
                    rec_model.addConstr(
                        Q_E_rec[uid, o, t] - Q_E_t[uid, t].X == d_plus[uid, o, t] - d_minus[uid, o, t],
                        name=f"RR2_dev_{uid}_o{o}_t{t}",
                    )

                    for f in F_idx:
                        z_fix = float(round(z_tf[uid, t, f].X)) if fix_z_in_recourse else 1.0
                        # [Change 3] Replace hard FCAS capability family with explicit diagnostic slack.
                        rec_model.addConstr(
                            Q_AS_rec[uid, o, t, f] <= R_f_max[uid][f] * u_fix + xi_cap[uid, o, t, f],
                            name=f"RC12_AS_cap_diag_{uid}_o{o}_t{t}_f{f}",
                        )
                        rec_model.addConstr(
                            Q_E_rec[uid, o, t] + s_en_lb_rec[uid, o, t, f] >= Q_en_min[uid][f],
                            name=f"RC13_en_lb_soft_{uid}_o{o}_t{t}_f{f}",
                        )
                        rec_model.addConstr(
                            Q_E_rec[uid, o, t] - s_en_ub_rec[uid, o, t, f] <= Q_en_max_eff[uid][f],
                            name=f"RC14_en_ub_soft_{uid}_o{o}_t{t}_f{f}",
                        )
                        rec_model.addConstr(
                            Q_AS_rec[uid, o, t, f] <= M_AS[uid][f] * z_fix,
                            name=f"RC15_AS_z_tight_{uid}_o{o}_t{t}_f{f}",
                        )

                    for f in F_raise:
                        rec_model.addConstr(
                            Q_AS_rec[uid, o, t, f] <= ramp_cap_raise[uid][f],
                            name=f"RC16_raise_ramp_{uid}_o{o}_t{t}_f{f}",
                        )
                    for f in F_lower:
                        rec_model.addConstr(
                            Q_AS_rec[uid, o, t, f] <= ramp_cap_lower[uid][f],
                            name=f"RC17_lower_ramp_{uid}_o{o}_t{t}_f{f}",
                        )

                    # [Change 3] Add explicit diagnostic slack to raise-sharing family.
                    rec_model.addConstr(
                        Q_E_rec[uid, o, t] + gp.quicksum(Q_AS_rec[uid, o, t, f] for f in F_raise)
                        <= Q_E_max_eff[uid] * u_fix + xi_share_raise[uid, o, t],
                        name=f"RC18_raise_coopt_diag_{uid}_o{o}_t{t}",
                    )
                    # [Change 3] Add explicit diagnostic slack to lower-sharing family.
                    rec_model.addConstr(
                        Q_E_min[uid] * u_fix - (Q_E_rec[uid, o, t] - gp.quicksum(Q_AS_rec[uid, o, t, f] for f in F_lower))
                        <= xi_share_lower[uid, o, t],
                        name=f"RC19_lower_coopt_diag_{uid}_o{o}_t{t}",
                    )

                for t in range(1, T):
                    rec_model.addConstr(
                        Q_E_rec[uid, o, t] - Q_E_rec[uid, o, t - 1] <= ramp_up_interval[uid] + r_up_rec[uid, o, t],
                        name=f"RC3_ramp_up_{uid}_o{o}_t{t}",
                    )
                    rec_model.addConstr(
                        Q_E_rec[uid, o, t - 1] - Q_E_rec[uid, o, t] <= ramp_dn_interval[uid] + r_dn_rec[uid, o, t],
                        name=f"RC4_ramp_dn_{uid}_o{o}_t{t}",
                    )

                rec_model.addConstr(r_up_rec[uid, o, 0] == 0.0, name=f"RC3a_rup_init_{uid}_o{o}")
                rec_model.addConstr(r_dn_rec[uid, o, 0] == 0.0, name=f"RC4a_rdn_init_{uid}_o{o}")

        scenario_profit_expr = {}
        for o in O_idx:
            scenario_profit_expr[o] = gp.quicksum(
                dt * P_E_omega[o, t] * LF[uid] * Q_E_rec[uid, o, t]
                for uid in unit_ids for t in T_idx
            ) + gp.quicksum(
                dt * P_AS_omega[o, t, f] * Q_AS_rec[uid, o, t, f]
                for uid in unit_ids for t in T_idx for f in F_idx
            ) - gp.quicksum(
                var_cost_rec[uid, o, t] for uid in unit_ids for t in T_idx
            ) - gp.quicksum(
                kappa_lb[uid][f] * s_en_lb_rec[uid, o, t, f]
                + kappa_ub[uid][f] * s_en_ub_rec[uid, o, t, f]
                + kappa_cap[uid][f] * xi_cap[uid, o, t, f]
                for uid in unit_ids for t in T_idx for f in F_idx
            ) - gp.quicksum(
                kappa_up[uid] * r_up_rec[uid, o, t]
                + kappa_dn[uid] * r_dn_rec[uid, o, t]
                + kappa_share_raise[uid] * xi_share_raise[uid, o, t]
                + kappa_share_lower[uid] * xi_share_lower[uid, o, t]
                for uid in unit_ids for t in range(1, T)
            )

        weighted_profit_expr = gp.quicksum(pi_omega[o] * scenario_profit_expr[o] for o in O_idx)
        deviation_penalty_expr = chi * gp.quicksum(
            d_plus[uid, o, t] + d_minus[uid, o, t]
            for uid in unit_ids for o in O_idx for t in T_idx
        )
        rec_model.setObjective(weighted_profit_expr - deviation_penalty_expr, GRB.MAXIMIZE)
        rec_model.optimize()

        recourse_results["status"] = rec_model.Status
        recourse_results["chi"] = chi
        recourse_results["scenario_weights"] = {omega_names[o]: float(pi_omega[o]) for o in O_idx}
        recourse_results["family_score_weights"] = {"alpha": alpha_fam, "beta": beta_fam, "gamma": gamma_fam}
        recourse_results["family_rank_threshold"] = delta_rank

        if rec_model.Status in (GRB.OPTIMAL, GRB.TIME_LIMIT):
            recourse_results["objective"] = float(rec_model.ObjVal)
            recourse_results["weighted_profit"] = float(sum(pi_omega[o] * scenario_profit_expr[o].getValue() for o in O_idx))
            recourse_results["deviation_penalty"] = float(deviation_penalty_expr.getValue())

            for o in O_idx:
                scen_name = omega_names[o]
                recourse_results["scenario_profits"][scen_name] = float(scenario_profit_expr[o].getValue())
                scen_out = {
                    "P_E": P_E_omega[o].copy(),
                    "P_AS": P_AS_omega[o].copy(),
                    "units": {},
                    "Q_E": np.zeros(T),
                    "Q_AS": np.zeros((T, F)),
                    "s_en_lb": np.zeros((T, F)),
                    "s_en_ub": np.zeros((T, F)),
                    "r_up_slack": np.zeros(T),
                    "r_dn_slack": np.zeros(T),
                    "d_plus": np.zeros(T),
                    "d_minus": np.zeros(T),
                    # [Change 4] Aggregate new family-level diagnostic slacks by scenario.
                    "xi_cap": np.zeros((T, F)),
                    "xi_share_raise": np.zeros(T),
                    "xi_share_lower": np.zeros(T),
                    "profit": float(scenario_profit_expr[o].getValue()),
                }
                for uid in unit_ids:
                    uo = {
                        "Q_E": np.array([Q_E_rec[uid, o, t].X for t in T_idx]),
                        "Q_AS": np.array([[Q_AS_rec[uid, o, t, f].X for f in F_idx] for t in T_idx]),
                        "s_en_lb": np.array([[s_en_lb_rec[uid, o, t, f].X for f in F_idx] for t in T_idx]),
                        "s_en_ub": np.array([[s_en_ub_rec[uid, o, t, f].X for f in F_idx] for t in T_idx]),
                        "r_up_slack": np.array([r_up_rec[uid, o, t].X for t in T_idx]),
                        "r_dn_slack": np.array([r_dn_rec[uid, o, t].X for t in T_idx]),
                        "d_plus": np.array([d_plus[uid, o, t].X for t in T_idx]),
                        "d_minus": np.array([d_minus[uid, o, t].X for t in T_idx]),
                        # [Change 4] Expose per-unit diagnostic family slacks.
                        "xi_cap": np.array([[xi_cap[uid, o, t, f].X for f in F_idx] for t in T_idx]),
                        "xi_share_raise": np.array([xi_share_raise[uid, o, t].X for t in T_idx]),
                        "xi_share_lower": np.array([xi_share_lower[uid, o, t].X for t in T_idx]),
                        "variable_cost": float(sum(var_cost_rec[uid, o, t].X for t in T_idx)),
                    }
                    scen_out["units"][uid] = uo
                    scen_out["Q_E"] += uo["Q_E"]
                    scen_out["Q_AS"] += uo["Q_AS"]
                    scen_out["s_en_lb"] += uo["s_en_lb"]
                    scen_out["s_en_ub"] += uo["s_en_ub"]
                    scen_out["r_up_slack"] += uo["r_up_slack"]
                    scen_out["r_dn_slack"] += uo["r_dn_slack"]
                    scen_out["d_plus"] += uo["d_plus"]
                    scen_out["d_minus"] += uo["d_minus"]
                    scen_out["xi_cap"] += uo["xi_cap"]
                    scen_out["xi_share_raise"] += uo["xi_share_raise"]
                    scen_out["xi_share_lower"] += uo["xi_share_lower"]
                recourse_results["scenarios"][scen_name] = scen_out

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
        "s_en_lb": portfolio_s_en_lb,
        "s_en_ub": portfolio_s_en_ub,
        "r_up_slack": portfolio_r_up_slack,
        "r_dn_slack": portfolio_r_dn_slack,
        "spot_revenue": total_spot,
        "offload_cost": total_offload,
        "fcas_revenue": total_fcas,
        "variable_cost": total_var,
        "variable_cost_exact": total_var_exact,
        "variable_cost_pwl_error": total_var - total_var_exact,
        "startup_cost": total_startup,
        "enablement_penalty": total_enablement_penalty,
        "ramp_penalty": total_ramp_penalty,
        "n_starts": int(round(portfolio_v.sum())),
        "profit_from_components": (
            total_spot + total_fcas - total_var - total_startup - total_enablement_penalty - total_ramp_penalty
        ),
        # [Change 4] Expose base valuation, regime-switched valuation, INVALID-mode inputs, and regime inputs used by the refined objective.
        "P_E_base": P_E_base,
        "P_E_tilde": P_E_tilde,
        "gamma_E": gamma_E,
        "g_E": g_E,
        "m_inv": m_inv,
        "P_rule": P_rule,
        "P_floor": P_floor,
        "eta_rule": eta_rule,
        "sigma_E": sigma_E,
        "Q_rule_max": Q_rule_max,
        # [Change 4] Expose diagnostic penalty inputs.
        "kappa_cap": kappa_cap,
        "kappa_share_raise": kappa_share_raise,
        "kappa_share_lower": kappa_share_lower,
        # [Change 4] Expose diagnostic recourse attribution outputs.
        "recourse": recourse_results,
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
    print(f"  Enablement penalty  : ${results['enablement_penalty']:,.2f}")
    print(f"  Ramp penalty        : ${results['ramp_penalty']:,.2f}")
    print(f"  Profit from parts   : ${results['profit_from_components']:,.2f}")
    if results["recourse"]["status"] is not None:
        print("-" * 60)
        print("  Recourse attribution")
        print(f"  Recourse status     : {results['recourse']['status']}")
        if results["recourse"]["objective"] is not None:
            print(f"  Recourse objective  : ${results['recourse']['objective']:,.2f}")
            print(f"  Weighted scen value : ${results['recourse']['weighted_profit']:,.2f}")
            print(f"  Deviation penalty   : ${results['recourse']['deviation_penalty']:,.2f}")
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