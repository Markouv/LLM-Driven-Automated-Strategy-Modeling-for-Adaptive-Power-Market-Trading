import gurobipy as gp
import numpy as np
from gurobipy import GRB

def solve_joint_bidding_strategy(boundary_conditions: dict) -> dict:
    """
    Joint daily bidding optimisation for a portfolio of generating units.

    Shared FCAS price forecasts are applied to every unit in the portfolio, while
    all physical, cost and FCAS parameters are supplied in `unit_params[duid]`.

    Refined core model:
    - energy bid construction / energy forecast-clearing variables are removed
      from the optimisation core and handled outside this function;
    - commitment variables are first-stage and shared across robust scenarios;
    - energy dispatch and FCAS quantities are scenario-dependent recourse
      variables;
    - objective maximises worst-case scenario profit.
    """
    P_E_hat = boundary_conditions["P_E_hat"]
    P_AS_hat = boundary_conditions["P_AS_hat"]
    unit_params = boundary_conditions["unit_params"]
    P_MPC = boundary_conditions["P_MPC"]
    P_MFP = boundary_conditions["P_MFP"]
    # [Change 1] Add robust scenario input required by refined strategy logic.
    V_E_robust = np.asarray(boundary_conditions["V_E_robust"], dtype=float)
    # [Change 1] Scenario probabilities are retained as optional inputs although
    # not used in the max–min core objective, per refined strategy logic.
    pi_scen = boundary_conditions.get("pi_omega", None)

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
    # [Change 1] Validate robust scenario tensor shape (unit, time, scenario).
    if V_E_robust.ndim != 3:
        raise ValueError("V_E_robust must be a 3D array with shape (n_units, 48, S)")

    unit_ids = list(unit_params.keys())
    if not unit_ids:
        raise ValueError("unit_params must contain at least one unit")
    if V_E_robust.shape[0] != len(unit_ids) or V_E_robust.shape[1] != T:
        raise ValueError("V_E_robust must have shape (len(unit_ids), 48, S)")
    S = int(V_E_robust.shape[2])
    if S < 1:
        raise ValueError("V_E_robust must contain at least one scenario")
    if pi_scen is not None:
        pi_scen = np.asarray(pi_scen, dtype=float)
        if pi_scen.shape != (S,):
            raise ValueError("pi_omega must be shape (S,)")
        if np.any(pi_scen < 0):
            raise ValueError("pi_omega must be nonnegative")
        if not np.isclose(pi_scen.sum(), 1.0):
            raise ValueError("pi_omega must sum to 1")

    uid_to_idx = {uid: i for i, uid in enumerate(unit_ids)}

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

    model = gp.Model("NEM_Joint_Bidding_Portfolio")
    model.setParam("TimeLimit", time_limit)
    model.setParam("MIPGap", mip_gap)
    model.setParam("OutputFlag", 1)

    T_idx = range(T)
    P_idx = range(P)
    Q_idx = range(Q_bands)
    F_idx = range(F)
    Omega_idx = range(S)

    max_q_e = max(Q_E_max.values())
    max_r_f = max(float(np.max(R_f_max[uid])) for uid in unit_ids)
    max_lf = max(LF.values())

    # [Change 2] Energy bid variables remain removed from the refined core
    # optimisation; only FCAS bid prices remain endogenous.
    p_load = model.addVars(unit_ids, P_idx, lb=0.0, ub=P_MPC * max_lf, vtype=GRB.CONTINUOUS, name="p_load")
    p_off = model.addVars(unit_ids, P_idx, lb=P_MFP * max_lf, ub=-1e-6, vtype=GRB.CONTINUOUS, name="p_off")
    p_AS = model.addVars(unit_ids, Q_idx, F_idx, lb=0.0, ub=P_MPC, vtype=GRB.CONTINUOUS, name="p_AS")
    delta_load = model.addVars(unit_ids, P_idx, vtype=GRB.BINARY, name="delta_load")
    delta_off = model.addVars(unit_ids, P_idx, vtype=GRB.BINARY, name="delta_off")

    # [Change 2] Remove energy-clearing binaries/quantities and self/offload
    # variables from the optimisation core per refined logic.
    # [Change 3] Add scenario-dependent recourse variables and robust-profit variables.
    accept_as = model.addVars(unit_ids, T_idx, Q_idx, F_idx, Omega_idx, vtype=GRB.BINARY, name="accept_as")
    Q_E_t = model.addVars(unit_ids, T_idx, Omega_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_E_t")
    var_cost_t = model.addVars(unit_ids, T_idx, Omega_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="var_cost_t")
    q_AS = model.addVars(unit_ids, T_idx, Q_idx, F_idx, Omega_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="q_AS")
    Q_AS_tf = model.addVars(unit_ids, T_idx, F_idx, Omega_idx, lb=0.0, ub=max_r_f, vtype=GRB.CONTINUOUS, name="Q_AS_tf")
    z_tf = model.addVars(unit_ids, T_idx, F_idx, Omega_idx, vtype=GRB.BINARY, name="z_tf")
    u = model.addVars(unit_ids, T_idx, vtype=GRB.BINARY, name="u")
    v = model.addVars(unit_ids, T_idx, vtype=GRB.BINARY, name="v")
    w = model.addVars(unit_ids, T_idx, vtype=GRB.BINARY, name="w")
    Pi = model.addVars(Omega_idx, lb=-GRB.INFINITY, vtype=GRB.CONTINUOUS, name="Pi")
    eta = model.addVar(lb=-GRB.INFINITY, vtype=GRB.CONTINUOUS, name="eta")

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

        # [Change 4] Scenario-index physical energy dispatch, FCAS, enablement,
        # response feasibility, and co-optimisation constraints.
        for t in T_idx:
            for omega in Omega_idx:
                model.addConstr(
                    Q_E_t[uid, t, omega] >= Q_E_min[uid] * u[uid, t],
                    name=f"C6a_QE_lb_{uid}_t{t}_w{omega}",
                )
                model.addConstr(
                    Q_E_t[uid, t, omega] <= Q_E_max[uid] * u[uid, t],
                    name=f"C6b_QE_ub_{uid}_t{t}_w{omega}",
                )
                model.addGenConstrPWL(
                    Q_E_t[uid, t, omega],
                    var_cost_t[uid, t, omega],
                    cost_breakpoints_x[uid],
                    cost_breakpoints_y[uid],
                    name=f"C6c_var_cost_pwl_{uid}_t{t}_w{omega}",
                )

                for f in F_idx:
                    model.addConstr(
                        Q_AS_tf[uid, t, f, omega] == gp.quicksum(q_AS[uid, t, q, f, omega] for q in Q_idx),
                        name=f"C5d_QAS_def_{uid}_t{t}_f{f}_w{omega}",
                    )
                    model.addConstr(
                        Q_AS_tf[uid, t, f, omega] <= R_f_max[uid][f] * u[uid, t],
                        name=f"C21_AS_cap_{uid}_t{t}_f{f}_w{omega}",
                    )
                    model.addConstr(
                        Q_E_t[uid, t, omega] >= Q_en_min[uid][f] - M_big * (1 - z_tf[uid, t, f, omega]),
                        name=f"C22a_en_lb_{uid}_t{t}_f{f}_w{omega}",
                    )
                    model.addConstr(
                        Q_E_t[uid, t, omega] <= Q_en_max[uid][f] + M_big * (1 - z_tf[uid, t, f, omega]),
                        name=f"C22b_en_ub_{uid}_t{t}_f{f}_w{omega}",
                    )
                    model.addConstr(
                        Q_AS_tf[uid, t, f, omega] <= M_big * z_tf[uid, t, f, omega],
                        name=f"C22c_AS_z_{uid}_t{t}_f{f}_w{omega}",
                    )
                    for q in Q_idx:
                        model.addConstr(
                            q_AS[uid, t, q, f, omega] <= Q_E_max[uid] * accept_as[uid, t, q, f, omega],
                            name=f"C5e_AS_accept_{uid}_t{t}_q{q}_f{f}_w{omega}",
                        )
                        model.addConstr(
                            p_AS[uid, q, f] <= P_AS_hat[t, f] + M_big * (1 - accept_as[uid, t, q, f, omega]),
                            name=f"C5f_AS_price_clear_{uid}_t{t}_q{q}_f{f}_w{omega}",
                        )

                for f in F_raise:
                    model.addConstr(
                        Q_AS_tf[uid, t, f, omega] <= ramp_cap_raise[uid][f],
                        name=f"C23_raise_ramp_{uid}_t{t}_f{f}_w{omega}",
                    )
                for f in F_lower:
                    model.addConstr(
                        Q_AS_tf[uid, t, f, omega] <= ramp_cap_lower[uid][f],
                        name=f"C23_lower_ramp_{uid}_t{t}_f{f}_w{omega}",
                    )

                model.addConstr(
                    Q_E_t[uid, t, omega] + gp.quicksum(Q_AS_tf[uid, t, f, omega] for f in F_raise)
                    <= Q_E_max[uid] * u[uid, t],
                    name=f"C24_raise_coopt_{uid}_t{t}_w{omega}",
                )
                model.addConstr(
                    Q_E_t[uid, t, omega] - gp.quicksum(Q_AS_tf[uid, t, f, omega] for f in F_lower)
                    >= Q_E_min[uid] * u[uid, t],
                    name=f"C25_lower_coopt_{uid}_t{t}_w{omega}",
                )

        for q in range(Q_bands - 1):
            for f in F_idx:
                model.addConstr(
                    p_AS[uid, q + 1, f] >= p_AS[uid, q, f],
                    name=f"C19_AS_mono_{uid}_q{q}_f{f}",
                )

        for t in range(1, T):
            for omega in Omega_idx:
                model.addConstr(
                    Q_E_t[uid, t, omega] - Q_E_t[uid, t - 1, omega] <= ramp_up_interval[uid],
                    name=f"C15_ramp_up_{uid}_t{t}_w{omega}",
                )
                model.addConstr(
                    Q_E_t[uid, t - 1, omega] - Q_E_t[uid, t, omega] <= ramp_dn_interval[uid],
                    name=f"C16_ramp_dn_{uid}_t{t}_w{omega}",
                )

        for t in T_idx:
            # [Change 4] Preserve refined logic initial condition u_{i,0}=1.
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

    # [Change 5] Define scenario profits and worst-case guarantee constraints.
    startup_cost_expr = gp.quicksum(C_SU[uid] * v[uid, t] for uid in unit_ids for t in T_idx)
    for omega in Omega_idx:
        energy_value_expr = gp.quicksum(
            dt * V_E_robust[uid_to_idx[uid], t, omega] * Q_E_t[uid, t, omega]
            for uid in unit_ids for t in T_idx
        )
        fcas_rev_expr = gp.quicksum(
            dt * P_AS_hat[t, f] * Q_AS_tf[uid, t, f, omega]
            for uid in unit_ids for t in T_idx for f in F_idx
        )
        var_cost_expr = gp.quicksum(
            var_cost_t[uid, t, omega] for uid in unit_ids for t in T_idx
        )
        model.addConstr(
            Pi[omega] == energy_value_expr + fcas_rev_expr - var_cost_expr - startup_cost_expr,
            name=f"C_profit_def_w{omega}",
        )
        model.addConstr(
            eta <= Pi[omega],
            name=f"C_worst_case_w{omega}",
        )

    model.setObjective(eta, GRB.MAXIMIZE)
    model.optimize()

    results = {"status": model.Status, "unit_ids": unit_ids, "n_scenarios": S}
    if model.Status not in (GRB.OPTIMAL, GRB.TIME_LIMIT):
        print(f"[WARNING] Model status: {model.Status}. No feasible solution found.")
        return results

    # [Change 6] Portfolio outputs are scenario-dependent in the refined model.
    portfolio_q_e = np.zeros((T, S))
    portfolio_q_as = np.zeros((T, F, S))
    portfolio_u = np.zeros(T)
    portfolio_v = np.zeros(T)
    portfolio_w = np.zeros(T)
    units_out = {}
    scenario_profit = np.zeros(S)
    scenario_energy_value = np.zeros(S)
    scenario_fcas = np.zeros(S)
    scenario_var = np.zeros(S)
    total_startup = 0.0

    for omega in Omega_idx:
        scenario_profit[omega] = Pi[omega].X
        scenario_energy_value[omega] = float(sum(
            dt * V_E_robust[uid_to_idx[uid], t, omega] * Q_E_t[uid, t, omega].X
            for uid in unit_ids for t in T_idx
        ))
        scenario_fcas[omega] = float(sum(
            dt * P_AS_hat[t, f] * Q_AS_tf[uid, t, f, omega].X
            for uid in unit_ids for t in T_idx for f in F_idx
        ))
        scenario_var[omega] = float(sum(
            var_cost_t[uid, t, omega].X for uid in unit_ids for t in T_idx
        ))

    for uid in unit_ids:
        unit = {}
        unit["metadata"] = unit_params[uid].get("metadata", {})
        unit["u"] = np.array([u[uid, t].X for t in T_idx])
        unit["v"] = np.array([v[uid, t].X for t in T_idx])
        unit["w"] = np.array([w[uid, t].X for t in T_idx])

        unit["Q_E"] = np.array([[Q_E_t[uid, t, omega].X for omega in Omega_idx] for t in T_idx])
        unit["Q_AS"] = np.array(
            [[[Q_AS_tf[uid, t, f, omega].X for omega in Omega_idx] for f in F_idx] for t in T_idx]
        )
        unit["q_AS"] = np.array(
            [[[[q_AS[uid, t, q, f, omega].X for omega in Omega_idx] for f in F_idx] for q in Q_idx] for t in T_idx]
        )

        p_as_vals = np.array([[p_AS[uid, q, f].X for f in F_idx] for q in Q_idx])
        unit["p_AS"] = p_as_vals

        unit["energy_value_by_scenario"] = np.array([
            sum(dt * V_E_robust[uid_to_idx[uid], t, omega] * Q_E_t[uid, t, omega].X for t in T_idx)
            for omega in Omega_idx
        ])
        unit["fcas_revenue_by_scenario"] = np.array([
            sum(dt * P_AS_hat[t, f] * Q_AS_tf[uid, t, f, omega].X for t in T_idx for f in F_idx)
            for omega in Omega_idx
        ])
        unit["variable_cost_by_scenario"] = np.array([
            sum(var_cost_t[uid, t, omega].X for t in T_idx)
            for omega in Omega_idx
        ])
        unit["variable_cost_exact_by_scenario"] = np.array([
            sum(interval_variable_cost_exact(uid, Q_E_t[uid, t, omega].X) for t in T_idx)
            for omega in Omega_idx
        ])
        unit["variable_cost_pwl_error_by_scenario"] = (
            unit["variable_cost_by_scenario"] - unit["variable_cost_exact_by_scenario"]
        )
        unit["startup_cost"] = float(sum(C_SU[uid] * unit["v"][t] for t in T_idx))
        unit["n_starts"] = int(round(unit["v"].sum()))
        unit["profit_from_components_by_scenario"] = (
            unit["energy_value_by_scenario"] +
            unit["fcas_revenue_by_scenario"] -
            unit["variable_cost_by_scenario"] -
            unit["startup_cost"]
        )

        units_out[uid] = unit
        portfolio_q_e += unit["Q_E"]
        portfolio_q_as += unit["Q_AS"]
        portfolio_u += unit["u"]
        portfolio_v += unit["v"]
        portfolio_w += unit["w"]
        total_startup += unit["startup_cost"]

    portfolio = {
        "objective": model.ObjVal,
        "eta": eta.X,
        "Pi": scenario_profit,
        "Q_E": portfolio_q_e,
        "Q_AS": portfolio_q_as,
        "u": portfolio_u,
        "v": portfolio_v,
        "w": portfolio_w,
        "energy_value_by_scenario": scenario_energy_value,
        "fcas_revenue_by_scenario": scenario_fcas,
        "variable_cost_by_scenario": scenario_var,
        "startup_cost": total_startup,
        "n_starts": int(round(portfolio_v.sum())),
        "profit_from_components_by_scenario": scenario_energy_value + scenario_fcas - scenario_var - total_startup,
    }

    results.update(portfolio)
    results["units"] = units_out
    if pi_scen is not None:
        results["pi_omega"] = pi_scen

    # [Change 7] Update summary to robust worst-case reporting.
    print("=" * 60)
    print("  Bayswater Portfolio Optimisation — Robust Summary")
    print("=" * 60)
    print(f"  Solver status            : {model.Status}")
    print(f"  Worst-case profit (eta)  : ${results['eta']:,.2f}")
    print(f"  Objective                : ${results['objective']:,.2f}")
    print(f"  Startup cost             : ${results['startup_cost']:,.2f}")
    print(f"  Number of scenarios      : {S}")
    print("-" * 60)
    for omega in Omega_idx:
        print(
            f"  Scenario {omega}: profit=${results['Pi'][omega]:,.2f}, "
            f"energy_value=${results['energy_value_by_scenario'][omega]:,.2f}, "
            f"FCAS=${results['fcas_revenue_by_scenario'][omega]:,.2f}, "
            f"var_cost=${results['variable_cost_by_scenario'][omega]:,.2f}"
        )
    print("-" * 60)
    for uid in unit_ids:
        unit = units_out[uid]
        print(
            f"  {uid}: avg MW worst-scn={unit['Q_E'][:, int(np.argmin(results['Pi']))].mean():.2f}, "
            f"online={int(unit['u'].sum())}/{T}, starts={unit['n_starts']}, "
            f"worst_profit=${unit['profit_from_components_by_scenario'].min():,.2f}"
        )
    print("=" * 60)
    return results