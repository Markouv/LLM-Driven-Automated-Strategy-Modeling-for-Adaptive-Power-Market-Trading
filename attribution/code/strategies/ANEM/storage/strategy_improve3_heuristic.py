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

import numpy as np
import gurobipy as gp
from gurobipy import GRB


def solve_bess_bidding(boundary_conditions: dict) -> dict:
    """Simplified BESS dual-market D-2 bidding MILP.
    Refined to include:
    - robust spot-price scenarios,
    - reliability-weighted energy revenue,
    - internal SOC operating margins,
    - early-interval SOC reserve floor,
    - FCAS SOC reserve buffers,
    - worst-case profit protection.
    """
    bc        = boundary_conditions
    rho_hat   = bc["P_E_hat"]
    alpha_hat = bc["P_AS_hat"]
    P_d_max   = bc["P_d_max"]
    P_c_max   = bc["P_c_max"]
    E_max     = bc["E_max"]
    E_min     = bc["E_min"]
    eta_d     = bc["eta_d"]
    eta_c     = bc["eta_c"]
    E_0       = bc["E_0"]
    c_deg     = bc["c_deg"]
    LF        = bc["LF"]
    UEL       = bc["UEL"]
    LEL       = bc["LEL"]

    T, F, dt = 48, 10, 0.5
    t_idx, f_idx = range(T), range(F)

    # FCAS response times tau_f [hours]
    TAU = {
        0: 1 / 3600, 1: 1 / 3600, 2: 6 / 3600, 3: 6 / 3600,
        4: 1 / 60,   5: 1 / 60,   6: 1 / 12,   7: 1 / 12,
        8: 1 / 12,   9: 1 / 12
    }
    F_RAISE = {0, 2, 4, 6, 8}
    F_LOWER = {1, 3, 5, 7, 9}

    # [Change 1] Refined-strategy parameters with explicit initialization/defaults
    # Robust spot-price scenarios
    rho_scenarios = bc.get("rho_scenarios", None)
    if rho_scenarios is None:
        # Fall back to a single deterministic scenario based on raw point forecast
        rho_scenarios = np.array(rho_hat, dtype=float).reshape(T, 1)
    else:
        rho_scenarios = np.array(rho_scenarios, dtype=float)
        if rho_scenarios.ndim == 1:
            rho_scenarios = rho_scenarios.reshape(T, 1)

    S = rho_scenarios.shape[1]
    s_idx = range(S)

    # Recommended/default preprocessing parameters from refined logic
    bias_correction = np.array(bc.get("bias_correction", np.full(T, -7.39, dtype=float)), dtype=float)
    q_rho_low = float(bc.get("q_rho_low", -34.91))
    q_rho_high = float(bc.get("q_rho_high", 29.63))

    # Process scenario prices: clip(raw - bias, low, high)
    # [Change 1] Use scenario version \tilde\rho_{t,s} in optimization
    rho_tilde_s = np.clip(rho_scenarios - bias_correction.reshape(T, 1), q_rho_low, q_rho_high)

    # Reliability weights w_t^E
    w_E = np.array(bc.get("w_E", np.ones(T, dtype=float)), dtype=float)

    # Scenario probabilities
    pi_s = np.array(bc.get("pi_s", np.full(S, 1.0 / S, dtype=float)), dtype=float)
    pi_sum = float(pi_s.sum())
    if pi_sum <= 0:
        pi_s = np.full(S, 1.0 / S, dtype=float)
    else:
        pi_s = pi_s / pi_sum

    # Robustness weight beta
    beta = float(bc.get("beta", 0.3))

    # Internal SOC margins and operating band
    m_low = float(bc.get("m_low", 5.0))
    m_high = float(bc.get("m_high", 5.0))
    E_op_min = E_min + m_low
    E_op_max = E_max - m_high

    # Early-interval reserve floor
    H_init = int(bc.get("H_init", 4))
    E_reserve_init = float(bc.get("E_reserve_init", 15.0))

    # FCAS SOC reservation coefficients
    gamma_raise_input = bc.get("gamma_raise", {f: 0.0 for f in F_RAISE})
    gamma_lower_input = bc.get("gamma_lower", {f: 0.0 for f in F_LOWER})
    gamma_raise = {f: float(gamma_raise_input.get(f, 0.0)) for f in F_RAISE}
    gamma_lower = {f: float(gamma_lower_input.get(f, 0.0)) for f in F_LOWER}

    # =========================================================================
    # Part 2 — Variables
    # =========================================================================
    m = gp.Model("BESS_Simplified")
    m.setParam("OutputFlag", 1)
    m.setParam("TimeLimit", 300)
    m.setParam("MIPGap", 0.0001)

    P_d = m.addVars(T,    lb=0, ub=P_d_max, name="P_d")
    P_c = m.addVars(T,    lb=0, ub=P_c_max, name="P_c")
    A   = m.addVars(T, F, lb=0, name="A")
    u   = m.addVars(T,    vtype=GRB.BINARY, name="u")
    # [Change 3] Use internal SOC operating-band bounds instead of physical bounds
    E   = m.addVars(T,    lb=E_op_min, ub=E_op_max, name="E")

    # [Change 2] Add explicit FCAS reserve buffers and robust-profit variables
    R_raise = m.addVars(T, lb=0, name="R_raise")
    R_lower = m.addVars(T, lb=0, name="R_lower")
    Pi_s_var = m.addVars(S, lb=-GRB.INFINITY, name="Pi_s")
    Pi_wc = m.addVar(lb=-GRB.INFINITY, name="Pi_wc")

    # =========================================================================
    # Part 3 — Constraints
    # =========================================================================

    # C1: Charge/discharge mutual exclusivity
    for t in t_idx:
        m.addConstr(P_d[t] <= P_d_max * u[t])
        m.addConstr(P_c[t] <= P_c_max * (1 - u[t]))

    # C2: Power bounds (enforced via variable lb/ub)

    # C3: Joint energy-FCAS power capacity (Trapezoid model)
    for t in t_idx:
        m.addConstr(P_d[t] + gp.quicksum(A[t, f] for f in F_RAISE) <= P_d_max)
        m.addConstr(P_c[t] + gp.quicksum(A[t, f] for f in F_LOWER) <= P_c_max)

    # C4: FCAS enablement limits
    for t in t_idx:
        for f in F_RAISE:
            m.addConstr(A[t, f] <= UEL[f] - P_d[t])
        for f in F_LOWER:
            m.addConstr(A[t, f] <= P_c[t] - LEL[f])

    # C5: SOC dynamics
    for t in t_idx:
        E_prev = E_0 if t == 0 else E[t - 1]
        fcas_soc = gp.quicksum(A[t, f] * TAU[f] / eta_d for f in F_RAISE)
        m.addConstr(E[t] == E_prev + (eta_c * P_c[t] - P_d[t] / eta_d) * dt - fcas_soc)

    # C6: Internal SOC operating-band bounds (enforced via variable lb/ub)

    # [Change 5] C7: Early-interval SOC reserve floor
    for t in t_idx:
        if t < H_init:
            m.addConstr(E[t] >= E_reserve_init)

    # [Change 6] C8: Raise-FCAS reserve-buffer linkage
    for t in t_idx:
        m.addConstr(R_raise[t] >= gp.quicksum(gamma_raise[f] * A[t, f] for f in F_RAISE))

    # [Change 6] C9: Lower-FCAS reserve-buffer linkage
    for t in t_idx:
        m.addConstr(R_lower[t] >= gp.quicksum(gamma_lower[f] * A[t, f] for f in F_LOWER))

    # [Change 6] C10: SOC feasibility with FCAS reserve buffers
    for t in t_idx:
        m.addConstr(E[t] >= E_op_min + R_raise[t])
        m.addConstr(E[t] <= E_op_max - R_lower[t])

    # [Change 4] Profit-definition constraints for each spot-price scenario
    for s in s_idx:
        Pi_E_s = gp.quicksum(
            w_E[t] * (P_d[t] - P_c[t]) * dt * LF * float(rho_tilde_s[t, s])
            for t in t_idx
        )
        Pi_A = gp.quicksum(
            A[t, f] * float(alpha_hat[t, f]) * dt
            for t in t_idx for f in f_idx
        )
        C_deg_exp = gp.quicksum(
            c_deg * (P_d[t] + P_c[t]) * dt
            for t in t_idx
        )
        m.addConstr(Pi_s_var[s] == Pi_E_s + Pi_A - C_deg_exp)

    # [Change 4] Worst-case profit-floor constraints
    for s in s_idx:
        m.addConstr(Pi_wc <= Pi_s_var[s])

    # =========================================================================
    # Part 4 — Objective
    # =========================================================================
    # [Change 7] Robust objective: maximize expected scenario profit plus worst-case protection
    expected_profit = gp.quicksum(float(pi_s[s]) * Pi_s_var[s] for s in s_idx)
    m.setObjective((1 - beta) * expected_profit + beta * Pi_wc, GRB.MAXIMIZE)

    # =========================================================================
    # Part 5 — Solve
    # =========================================================================
    m.optimize()

    if m.Status not in (GRB.OPTIMAL, GRB.SUBOPTIMAL):
        return {"status": m.Status, "objective": None}

    # =========================================================================
    # Part 6 — Extract Results
    # =========================================================================
    P_d_val = np.array([P_d[t].X for t in t_idx])
    P_c_val = np.array([P_c[t].X for t in t_idx])
    A_val   = np.array([[A[t, f].X for f in f_idx] for t in t_idx])
    E_val   = np.array([E[t].X for t in t_idx])
    u_val   = np.array([u[t].X for t in t_idx])

    # [Change 8] Extract new reserve-buffer and robust-profit results
    R_raise_val = np.array([R_raise[t].X for t in t_idx])
    R_lower_val = np.array([R_lower[t].X for t in t_idx])
    Pi_s_val = np.array([Pi_s_var[s].X for s in s_idx])
    Pi_wc_val = float(Pi_wc.X)

    # [Change 8] Compute reporting components consistent with refined robust formulation
    Pi_E_s_val = np.array([
        sum(w_E[t] * (P_d_val[t] - P_c_val[t]) * dt * LF * rho_tilde_s[t, s] for t in t_idx)
        for s in s_idx
    ], dtype=float)
    Pi_A_val = float(sum(A_val[t, f] * alpha_hat[t, f] * dt for t in t_idx for f in f_idx))
    C_deg_val = float(sum(c_deg * (P_d_val[t] + P_c_val[t]) * dt for t in t_idx))
    expected_profit_val = float(np.dot(pi_s, Pi_s_val))
    robust_obj_val = float((1 - beta) * expected_profit_val + beta * Pi_wc_val)

    print("=" * 60)
    print(f"  Status     : {m.Status}  |  Obj: ${m.ObjVal:,.2f}")
    print(f"  ExpProfit: ${expected_profit_val:,.2f}  WorstCase: ${Pi_wc_val:,.2f}")
    print(f"  FCAS Rev: ${Pi_A_val:,.2f}  C_deg: ${C_deg_val:,.2f}")
    print(f"  Scenario Pi_E range: [${Pi_E_s_val.min():,.2f}, ${Pi_E_s_val.max():,.2f}]")
    print(f"  SOC  [{E_val.min():.1f}, {E_val.max():.1f}] MWh  |  Throughput: {(P_d_val + P_c_val).sum() * dt:.1f} MWh")
    print("=" * 60)

    return {
        "status": m.Status,
        "objective": m.ObjVal,
        "robust_objective": robust_obj_val,
        "expected_profit": expected_profit_val,
        "worst_case_profit": Pi_wc_val,
        "scenario_profit": Pi_s_val,
        "scenario_energy_profit": Pi_E_s_val,
        "fcas_profit": Pi_A_val,
        "degradation_cost": C_deg_val,
        "rho_tilde_s": rho_tilde_s,
        "P_d": P_d_val,
        "P_c": P_c_val,
        "A": A_val,
        "E": E_val,
        "u": u_val,
        "R_raise": R_raise_val,
        "R_lower": R_lower_val,
    }
    
def _to_json_serializable(obj):
    if isinstance(obj, np.ndarray):   return obj.tolist()
    if isinstance(obj, (np.floating, np.integer)): return obj.item()
    if isinstance(obj, dict):         return {k: _to_json_serializable(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):return [_to_json_serializable(v) for v in obj]
    return obj

# =============================================================================
# Entry point
# =============================================================================
if __name__ == "__main__":
    import pandas as pd
    import json
    Path = _workspace.WorkspacePath

    date_tag = "202512"
    real_price_path = _workspace.resolve_path(f'code/data/market_data/ANEM/PRICE/{date_tag}.csv')
    price_path = _workspace.resolve_path(f'code/data/market_data/ANEM/PRICE/{date_tag}average_forcast_bias_corrected.csv')
    results_dir = _workspace.resolve_path(f'code/attribution/results/ANEM/storage/legacy_strategies/results_forcast_improve3/results_forcast_bias_corrected_improve3_{date_tag}')
    # results_dir = f"code/attribution/results/ANEM/storage/legacy_strategies/results_price_taker_bids/results_price_taker_bids_{date_tag}"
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
    # Refined-strategy defaults from strategy_refined_20260518_133711.md.
    bias_correction = np.full(48, -18, dtype=float)
    q_rho_low = -1000
    q_rho_high = 20300
    w_E = np.full(48, 0.95, dtype=float)
    beta = 0.1
    scenario_spread = 8.0
    pi_s = np.array([0.10, 0.80, 0.10], dtype=float)
    m_low = 0.0
    m_high = 0.0
    H_init = 2
    E_reserve_init = 0.0
    # Use response-time energy equivalents as a practical initial FCAS SOC reservation.
    gamma_raise = {
        0: 0,
        2: 0,
        4: 0,
        6: 0,
        8: 0,
    }
    gamma_lower = {
        1: 0,
        3: 0,
        5: 0,
        7: 0,
        9: 0,
    }

    for date in date_list:
        head = 48 * (int(date[6:8]) - 1)
        tail = 48 * int(date[6:8])
        P_E_base = df["RRP"][head:tail].values.astype(float)
        rho_scenarios = np.column_stack([
            P_E_base - scenario_spread,
            P_E_base,
            P_E_base + scenario_spread,
        ])
        P_E_hat = P_E_base
        P_AS_hat = df_actual[[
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
        ]][head:tail].values.reshape(-1, 10)
        boundary_conditions = {
            "P_E_hat": P_E_hat,
            "P_AS_hat": P_AS_hat,
            "P_d_max": 50.0,
            "P_c_max": 50.0,
            "E_max": 50.0,
            "E_min": 5.0,
            "eta_d": 0.93,
            "eta_c": 0.93,
            "E_0": 25.0,
            "c_deg": 20.0,
            "LF": 0.9762,
            "lambda_bar": 20300.0,
            "lambda_under": -1000.0,
            "UEL": np.full(10, 50.0),
            "LEL": np.zeros(10),
            "rho_scenarios": rho_scenarios,
            "bias_correction": bias_correction,
            "q_rho_low": q_rho_low,
            "q_rho_high": q_rho_high,
            "w_E": w_E,
            "pi_s": pi_s,
            "beta": beta,
            "m_low": m_low,
            "m_high": m_high,
            "H_init": H_init,
            "E_reserve_init": E_reserve_init,
            "gamma_raise": gamma_raise,
            "gamma_lower": gamma_lower,
        }
        results = solve_bess_bidding(boundary_conditions)
        output_path = f"{results_dir}/BHB1_{date}_results_adjusted.json"
        with _workspace.open_file(output_path, "w", encoding="utf-8") as f:
            json.dump(_to_json_serializable(results), f, ensure_ascii=False, indent=2)
        print(f"Results saved to: {output_path}")