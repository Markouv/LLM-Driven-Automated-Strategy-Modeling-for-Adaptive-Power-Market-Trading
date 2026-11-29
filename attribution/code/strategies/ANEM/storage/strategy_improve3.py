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
    No price-band structure, no ramp-rate constraints.
    Decision variables: P_d[t], P_c[t], A[t,f], u[t], E[t].
    """
    bc       = boundary_conditions
    rho_hat  = bc["P_E_hat"]
    alpha_hat= bc["P_AS_hat"]
    P_d_max  = bc["P_d_max"]
    P_c_max  = bc["P_c_max"]
    E_max    = bc["E_max"]
    E_min    = bc["E_min"]
    eta_d    = bc["eta_d"]
    eta_c    = bc["eta_c"]
    E_0      = bc["E_0"]
    c_deg    = bc["c_deg"]
    LF       = bc["LF"]
    UEL      = bc["UEL"]
    LEL      = bc["LEL"]

    # [Change 1] Add exogenous spot-regime inputs and preprocessing parameters with refined-logic defaults.
    rmse_spot        = bc.get("RMSE_spot", 0.0)
    mbe_spot         = bc.get("MBE_spot", 0.0)
    htr_spot         = bc.get("HTR_spot", 0.0)
    spot_valid       = bc.get("spot_valid", True)
    b_spot           = bc.get("b_spot", 7.39)
    kappa_spot       = bc.get("kappa_spot", 0.7)
    k_spot_input     = bc.get("k_spot", 15.0)
    lambda_thr       = bc.get("lambda_thr", 100.0)
    delta_E          = bc.get("delta_E", 4.5)
    Theta_thr        = bc.get("Theta_thr", 25.0)

    T, F, dt = 48, 10, 0.5
    t_idx, f_idx = range(T), range(F)

    # [Change 1] Determine exogenous spot usability gate exactly as specified by refined strategy logic.
    if "g_spot" in bc:
        g_spot = int(bc["g_spot"])
    elif (not spot_valid) or (rmse_spot > 20) or (abs(mbe_spot) > 5) or (htr_spot > 0.20):
        g_spot = 0
    else:
        g_spot = 1

    # [Change 1] Compute processed spot forecast coefficients: bias correction, daily mean, and shrinkage.
    rho_bc = np.array([float(rho_hat[t]) + b_spot for t in t_idx], dtype=float)
    rho_bc_mean = float(np.mean(rho_bc))
    rho_tilde = np.array(
        [rho_bc_mean + kappa_spot * (rho_bc[t] - rho_bc_mean) for t in t_idx],
        dtype=float
    )

    # [Change 1] Support scalar or time-varying uncertainty buffer k_t^{spot}; default is 15 for all intervals.
    if np.isscalar(k_spot_input):
        k_spot = np.array([float(k_spot_input) for _ in t_idx], dtype=float)
    else:
        k_spot = np.array([float(k_spot_input[t]) for t in t_idx], dtype=float)

    # [Change 1] Compute fallback mid-SOC anchor.
    E_mid = 0.5 * (E_max + E_min)

    # FCAS response times tau_f [hours]
    TAU = {0: 1/3600, 1: 1/3600, 2: 6/3600, 3: 6/3600,
        4: 1/60,   5: 1/60,   6: 1/12,   7: 1/12,
        8: 1/12,   9: 1/12}
    F_RAISE = {0, 2, 4, 6, 8}
    F_LOWER = {1, 3, 5, 7, 9}

    # =========================================================================
    # Part 2 — Variables
    # =========================================================================
    m = gp.Model("BESS_Simplified")
    m.setParam("OutputFlag", 1)
    m.setParam("TimeLimit", 300)
    m.setParam("MIPGap", 0.0001)

    P_d = m.addVars(T,    lb=0, ub=P_d_max, name="P_d")
    P_c = m.addVars(T,    lb=0, ub=P_c_max, name="P_c")
    A   = m.addVars(T, F, lb=0,name="A")
    u   = m.addVars(T,    vtype=GRB.BINARY,  name="u")
    E   = m.addVars(T,    lb=E_min, ub=E_max, name="E")
    s_thr = m.addVar(lb=0, name="s_thr")  # [Change 2] Fallback daily throughput slack variable.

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
        E_prev   = E_0 if t == 0 else E[t - 1]
        fcas_soc = gp.quicksum(A[t, f] * TAU[f] / eta_d for f in F_RAISE)
        m.addConstr(E[t] == E_prev + (eta_c * P_c[t] - P_d[t] / eta_d) * dt - fcas_soc)

    # C6: SOC bounds (enforced via variable lb/ub)

    # [Change 3] Add fallback mid-SOC anchoring band only when spot participation is disabled.
    if g_spot == 0:
        for t in t_idx:
            m.addConstr(E[t] >= E_mid - delta_E)
            m.addConstr(E[t] <= E_mid + delta_E)

    # [Change 4] Add fallback daily throughput cap with nonnegative slack only when spot participation is disabled.
    if g_spot == 0:
        m.addConstr(
            gp.quicksum((P_d[t] + P_c[t]) * dt for t in t_idx) <= Theta_thr + s_thr
        )

    # =========================================================================
    # Part 4 — Objective
    # =========================================================================
    # [Change 5] Replace original spot revenue with gated, processed, uncertainty-buffered spot objective.
    Pi_E = gp.quicksum(
        g_spot * (
            P_d[t] * dt * LF * float(rho_tilde[t] - k_spot[t]) -
            P_c[t] * dt * LF * float(rho_tilde[t] + k_spot[t])
        )
        for t in t_idx
    )
    Pi_A = gp.quicksum(A[t, f] * float(alpha_hat[t, f]) * dt for t in t_idx for f in f_idx)
    C_deg_exp = gp.quicksum(c_deg * (P_d[t] + P_c[t]) * dt for t in t_idx)
    Slack_penalty = (1 - g_spot) * lambda_thr * s_thr  # [Change 5] Fallback throughput slack penalty.
    m.setObjective(Pi_E + Pi_A - C_deg_exp - Slack_penalty, GRB.MAXIMIZE)

    # =========================================================================
    # Part 5 — Solve
    # =========================================================================
    m.optimize()

    if m.Status not in (GRB.OPTIMAL, GRB.SUBOPTIMAL):
        return {
            "status": m.Status,
            "objective": None,
            "g_spot": g_spot,
            "rho_bc": rho_bc,
            "rho_tilde": rho_tilde,
            "k_spot": k_spot,
        }

    # =========================================================================
    # Part 6 — Extract Results
    # =========================================================================
    P_d_val = np.array([P_d[t].X for t in t_idx])
    P_c_val = np.array([P_c[t].X for t in t_idx])
    A_val   = np.array([[A[t, f].X for f in f_idx] for t in t_idx])
    E_val   = np.array([E[t].X for t in t_idx])
    u_val   = np.array([u[t].X for t in t_idx])
    s_thr_val = float(s_thr.X)  # [Change 6] Extract fallback throughput slack value.

    # [Change 6] Update objective decomposition to match refined logic.
    Pi_E_val = float(sum(
        g_spot * (
            P_d_val[t] * dt * LF * (rho_tilde[t] - k_spot[t]) -
            P_c_val[t] * dt * LF * (rho_tilde[t] + k_spot[t])
        )
        for t in t_idx
    ))
    Pi_A_val = float(sum(A_val[t, f] * alpha_hat[t, f] * dt for t in t_idx for f in f_idx))
    C_deg_val = float(sum(c_deg * (P_d_val[t] + P_c_val[t]) * dt for t in t_idx))
    Slack_penalty_val = float((1 - g_spot) * lambda_thr * s_thr_val)
    throughput_val = float((P_d_val + P_c_val).sum() * dt)

    print("=" * 60)
    print(f"  Status     : {m.Status}  |  Obj: ${m.ObjVal:,.2f}")
    print(f"  g_spot: {g_spot}  |  rho_bc_mean: {rho_bc_mean:,.2f}  |  s_thr: {s_thr_val:,.2f}")
    print(f"  Pi_E: ${Pi_E_val:,.2f}  Pi_A: ${Pi_A_val:,.2f}  C_deg: ${C_deg_val:,.2f}  SlackPen: ${Slack_penalty_val:,.2f}")
    print(f"  SOC  [{E_val.min():.1f}, {E_val.max():.1f}] MWh  |  Throughput: {throughput_val:.1f} MWh")
    print("=" * 60)

    return {
        "status":    m.Status,
        "objective": m.ObjVal,
        "P_d":       P_d_val,
        "P_c":       P_c_val,
        "A":         A_val,
        "E":         E_val,
        "u":         u_val,
        "s_thr":     s_thr_val,      # [Change 6] Return fallback throughput slack.
        "g_spot":    g_spot,         # [Change 6] Return exogenous regime gate.
        "rho_bc":    rho_bc,         # [Change 6] Return bias-corrected spot forecast.
        "rho_tilde": rho_tilde,      # [Change 6] Return processed spot forecast.
        "k_spot":    k_spot,         # [Change 6] Return spot uncertainty buffer.
        "E_mid":     E_mid,          # [Change 6] Return fallback SOC anchor.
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

    date_tag = "202511"
    real_price_path = _workspace.resolve_path(f'code/data/market_data/ANEM/PRICE/{date_tag}.csv')
    price_path = _workspace.resolve_path(f'code/data/market_data/ANEM/PRICE/{date_tag}average_forcast_bias_corrected.csv')
    results_dir = _workspace.resolve_path(f'code/attribution/results/ANEM/storage/legacy_strategies/results_forcast_improve3/results_forcast_bias_corrected_improve3_{date_tag}')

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

    # strategy_refined_20260525_141851.md
    E_0 = 25.0

    # [Rec 1] ex-ante quality gate — MBE_spot is the quality metric (not b_spot).
    # Prior settings (MBE=-7.39) always triggered g_spot=0 and removed spot arbitrage.
    RMSE_spot = 18.0
    MBE_spot = -5.0
    HTR_spot = 0.18
    spot_valid = True
    g_spot = 1

    # [Rec 2] uncertainty buffer — doc default 15 is too conservative vs optimal
    k_spot = 5.0

    # [Rec 3] bias correction + shrinkage (keep b_spot, relax shrinkage)
    b_spot = 7.39
    kappa_spot = 1.0

    # [Rec 4] FCAS-led fallback (inactive while g_spot=1)
    delta_E = 4.5
    Theta_thr = 25.0
    lambda_thr = 100.0

    for date in date_list:
        head = 48 * (int(date[6:8]) - 1)
        tail = 48 * int(date[6:8])
        P_E_hat = df["RRP"][head:tail].values.astype(float)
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
            "E_0": E_0,
            "c_deg": 20.0,
            "LF": 0.9762,
            "lambda_bar": 20300.0,
            "lambda_under": -1000.0,
            "UEL": np.full(10, 50.0),
            "LEL": np.zeros(10),
            # Refined strategy controls (strategy_refined_20260525_141851.md)
            "RMSE_spot": RMSE_spot,
            "MBE_spot": MBE_spot,
            "HTR_spot": HTR_spot,
            "spot_valid": spot_valid,
            "g_spot": g_spot,
            "b_spot": b_spot,
            "kappa_spot": kappa_spot,
            "k_spot": k_spot,
            "delta_E": delta_E,
            "Theta_thr": Theta_thr,
            "lambda_thr": lambda_thr,
        }
        results = solve_bess_bidding(boundary_conditions)
        output_path = f"{results_dir}/BHB1_{date}_results_adjusted.json"
        with _workspace.open_file(output_path, "w", encoding="utf-8") as f:
            json.dump(_to_json_serializable(results), f, ensure_ascii=False, indent=2)
        print(f"Results saved to: {output_path}")