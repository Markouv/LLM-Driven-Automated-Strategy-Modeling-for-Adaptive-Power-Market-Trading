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

    Operating modes:
    - g = 0: immediate deployed FCAS-first mode
    - g = 1: future robust arbitrage mode

    Decision variables:
    Common: P_d[t], P_c[t], A[t,f], u[t], E[t]
    Robust mode only: zeta, xi[s]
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

    T, F, dt = 48, 10, 0.5
    t_idx, f_idx = range(T), range(F)

    # [Change 1] Add operating-mode and robust-arbitrage parameters from refined strategy logic.
    g = int(bc.get("g", 0))  # g=0: deployed FCAS-first mode; g=1: future robust arbitrage mode
    retain_soc_band = bool(bc.get("retain_soc_band", False))
    E_tar_min = float(bc.get("E_tar_min", 15.0))
    E_tar_max = float(bc.get("E_tar_max", 35.0))

    # [Rec 2] calibration parameters — overridable from boundary_conditions for tuning.
    bias_correction = float(bc.get("bias_correction", 110.43))
    deadband_theta = float(bc.get("deadband_theta", 237.56))
    uncertainty_haircut = float(bc.get("uncertainty_haircut", 118.78))

    # FCAS response times tau_f [hours]
    TAU = {
        0: 1/3600, 1: 1/3600, 2: 6/3600, 3: 6/3600,
        4: 1/60,   5: 1/60,   6: 1/12,   7: 1/12,
        8: 1/12,   9: 1/12
    }
    F_RAISE = {0, 2, 4, 6, 8}
    F_LOWER = {1, 3, 5, 7, 9}

    # [Change 1] Precompute scenario-calibrated price coefficients for robust mode.
    rho_cal = None
    rho_eff_diag = None
    epsilon = None
    p_s = None
    beta = None
    lambda_risk = None
    S = 0
    s_idx = range(0)
    rho_eff_scenarios = None

    if g == 1:
        epsilon = np.asarray(bc["epsilon"], dtype=float)
        p_s = np.asarray(bc["p_s"], dtype=float)
        lambda_risk = float(bc["lambda_risk"])
        beta = float(bc["beta"])

        if epsilon.ndim != 2 or epsilon.shape[0] != T:
            raise ValueError(f"epsilon must have shape ({T}, S)")
        S = epsilon.shape[1]
        if p_s.ndim != 1 or p_s.shape[0] != S:
            raise ValueError("p_s must be a 1D array with length equal to epsilon.shape[1]")
        if np.any(p_s < 0):
            raise ValueError("Scenario probabilities p_s must be nonnegative")
        if not np.isclose(p_s.sum(), 1.0):
            raise ValueError("Scenario probabilities p_s must sum to 1")
        if not (0.0 < beta < 1.0):
            raise ValueError("beta must satisfy 0 < beta < 1")

        rho_hat_arr = np.asarray(rho_hat, dtype=float)
        if rho_hat_arr.shape[0] != T:
            raise ValueError(f"P_E_hat must have length {T}")

        # Scenario construction equations implemented as deterministic coefficient preprocessing.
        rho_cal = rho_hat_arr - bias_correction

        # Diagnostic point coefficient rho_eff_t (not used in objective, per refined logic).
        rho_eff_diag = np.where(
            np.abs(rho_cal) < deadband_theta,
            0.0,
            rho_cal - uncertainty_haircut * np.sign(rho_cal)
        )

        rho_scenarios = rho_cal[:, None] + epsilon
        rho_eff_scenarios = np.where(
            np.abs(rho_scenarios) < deadband_theta,
            0.0,
            rho_scenarios - uncertainty_haircut * np.sign(rho_scenarios)
        )

        s_idx = range(S)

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
    E   = m.addVars(T,    lb=E_min, ub=E_max, name="E")

    # [Change 2] Add robust-mode-only CVaR auxiliary variables zeta and xi_s.
    zeta = None
    xi = None
    if g == 1:
        zeta = m.addVar(lb=-GRB.INFINITY, name="zeta")
        xi = m.addVars(S, lb=0, name="xi")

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

    # [Change 3] Add SOC target-band policy C7:
    # mandatory in deployed mode (g=0), optional in robust mode if retain_soc_band=True.
    if g == 0 or (g == 1 and retain_soc_band):
        for t in t_idx:
            m.addConstr(E[t] >= E_tar_min, name=f"C7_SOC_Target_LB[{t}]")
            m.addConstr(E[t] <= E_tar_max, name=f"C7_SOC_Target_UB[{t}]")

    # [Change 3] Add robust-mode CVaR linearization constraints.
    Pi_E_s_expr = None
    if g == 1:
        Pi_E_s_expr = {}
        for s in s_idx:
            Pi_E_s_expr[s] = gp.quicksum(
                (P_d[t] - P_c[t]) * dt * LF * float(rho_eff_scenarios[t, s])
                for t in t_idx
            )
            # xi_s >= -Pi^E_s - zeta
            m.addConstr(xi[s] >= -Pi_E_s_expr[s] - zeta, name=f"CVaR_xi_lb[{s}]")
            # xi_s >= 0 is enforced via variable lb

    # =========================================================================
    # Part 4 — Objective
    # =========================================================================
    # [Change 4] Replace the original deterministic energy term with a mode-dependent objective.
    Pi_A = gp.quicksum(A[t, f] * float(alpha_hat[t, f]) * dt for t in t_idx for f in f_idx)
    C_deg_exp = gp.quicksum(c_deg * (P_d[t] + P_c[t]) * dt for t in t_idx)

    if g == 0:
        # Immediate deployed FCAS-first objective: FCAS revenue - degradation cost
        m.setObjective(Pi_A - C_deg_exp, GRB.MAXIMIZE)
    else:
        # Future robust arbitrage objective:
        # expected calibrated energy value + FCAS revenue - degradation cost - lambda_risk * CVaR
        Pi_E_exp = gp.quicksum(p_s[s] * Pi_E_s_expr[s] for s in s_idx)
        CVaR_expr = zeta + (1.0 / (1.0 - beta)) * gp.quicksum(p_s[s] * xi[s] for s in s_idx)
        m.setObjective(Pi_E_exp + Pi_A - C_deg_exp - lambda_risk * CVaR_expr, GRB.MAXIMIZE)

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

    # [Change 5] Use mode-aware post-solve calculations consistent with refined objectives.
    Pi_A_val  = float(sum(A_val[t, f] * alpha_hat[t, f] * dt for t in t_idx for f in f_idx))
    C_deg_val = float(sum(c_deg * (P_d_val[t] + P_c_val[t]) * dt for t in t_idx))

    if g == 0:
        Pi_E_val = 0.0
        Pi_E_s_val = None
        Pi_E_exp_val = 0.0
        CVaR_val = None
        zeta_val = None
        xi_val = None
    else:
        Pi_E_s_val = np.array([
            sum((P_d_val[t] - P_c_val[t]) * dt * LF * rho_eff_scenarios[t, s] for t in t_idx)
            for s in s_idx
        ])
        Pi_E_exp_val = float(np.dot(p_s, Pi_E_s_val))
        zeta_val = float(zeta.X)
        xi_val = np.array([xi[s].X for s in s_idx])
        CVaR_val = float(zeta_val + (1.0 / (1.0 - beta)) * np.dot(p_s, xi_val))
        Pi_E_val = Pi_E_exp_val

    print("=" * 60)
    print(f"  Status     : {m.Status}  |  Obj: ${m.ObjVal:,.2f}  |  Mode g={g}")
    if g == 0:
        print(f"  Pi_E: ${Pi_E_val:,.2f}  Pi_A: ${Pi_A_val:,.2f}  C_deg: ${C_deg_val:,.2f}")
    else:
        risk_penalty_val = float(lambda_risk * CVaR_val)
        print(
            f"  E[Pi_E]: ${Pi_E_exp_val:,.2f}  Pi_A: ${Pi_A_val:,.2f}  "
            f"C_deg: ${C_deg_val:,.2f}  lambda*CVaR: ${risk_penalty_val:,.2f}"
        )
    print(f"  SOC  [{E_val.min():.1f}, {E_val.max():.1f}] MWh  |  Throughput: {(P_d_val + P_c_val).sum() * dt:.1f} MWh")
    print("=" * 60)

    result = {
        "status":    m.Status,
        "objective": m.ObjVal,
        "g":         g,
        "P_d":       P_d_val,
        "P_c":       P_c_val,
        "A":         A_val,
        "E":         E_val,
        "u":         u_val,
        "Pi_A":      Pi_A_val,
        "C_deg":     C_deg_val,
    }

    if g == 0:
        result["Pi_E"] = Pi_E_val
    else:
        result.update({
            "Pi_E":             Pi_E_val,
            "Pi_E_s":           Pi_E_s_val,
            "CVaR":             CVaR_val,
            "zeta":             zeta_val,
            "xi":               xi_val,
            "rho_cal":          rho_cal,
            "rho_eff_diag":     rho_eff_diag,
            "rho_eff_scenarios": rho_eff_scenarios,
            "p_s":              p_s,
            "beta":             beta,
            "lambda_risk":      lambda_risk,
        })

    return result

def _build_calibrated_residual_epsilon(
    P_E_hat: np.ndarray,
    forecast_rrp_month: np.ndarray,
    real_rrp_month: np.ndarray,
    *,
    bias_correction: float = 110.43,
    quantiles=(0.05, 0.25, 0.50, 0.75, 0.95),
) -> np.ndarray:
    """Build epsilon[t, s] = rho_cal residual quantiles for robust mode (Rec 3)."""
    rho_cal_month = forecast_rrp_month.astype(float) - bias_correction
    residuals = real_rrp_month.astype(float) - rho_cal_month
    eps_vals = np.quantile(residuals, quantiles)
    return np.tile(eps_vals, (len(P_E_hat), 1))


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

    date_tag = "202601"
    real_price_path = _workspace.resolve_path(f'code/data/market_data/ANEM/PRICE/{date_tag}.csv')
    price_path = _workspace.resolve_path(f'code/data/market_data/ANEM/PRICE/{date_tag}average_forcast_bias_corrected.csv')
    results_dir = _workspace.resolve_path(f'code/attribution/results/ANEM/storage/legacy_strategies/results_forcast_improve2/results_forcast_bias_corrected_improve2_{date_tag}')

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

    # g=0 removes spot arbitrage and underperforms optimal under real clearing.
    # Switch to g=1 with Rec 2 bias correction + Rec 3 residual scenarios.
    # Doc defaults (theta=237.56, h=118.78) zero out NSW-scale prices; soften below.
    E_0 = 25.0
    g = 1
    retain_soc_band = False

    # [Rec 2] calibration — keep bias correction, relax deadband/haircut for spot scale
    bias_correction = 110.43
    real_rrp_month = df_actual["RRP"].astype(float).values
    forecast_rrp_month = df["RRP"].astype(float).values
    deadband_theta = 0.0
    uncertainty_haircut = 0.0

    # [Rec 3] robust arbitrage mode
    lambda_risk = 0.0
    beta = 0.90
    p_s = np.array([0.05, 0.20, 0.50, 0.20, 0.05], dtype=float)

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
            # Refined strategy controls (strategy_refined_20260525_135055.md)
            "g": g,
            "retain_soc_band": retain_soc_band,
            "bias_correction": bias_correction,
            "deadband_theta": deadband_theta,
            "uncertainty_haircut": uncertainty_haircut,
        }

        if g == 1:
            boundary_conditions.update({
                "epsilon": _build_calibrated_residual_epsilon(
                    P_E_hat,
                    forecast_rrp_month,
                    real_rrp_month,
                    bias_correction=bias_correction,
                ),
                "p_s": p_s,
                "lambda_risk": lambda_risk,
                "beta": beta,
            })

        results = solve_bess_bidding(boundary_conditions)
        output_path = f"{results_dir}/BHB1_{date}_results_adjusted.json"
        with _workspace.open_file(output_path, "w", encoding="utf-8") as f:
            json.dump(_to_json_serializable(results), f, ensure_ascii=False, indent=2)
        print(f"Results saved to: {output_path}")