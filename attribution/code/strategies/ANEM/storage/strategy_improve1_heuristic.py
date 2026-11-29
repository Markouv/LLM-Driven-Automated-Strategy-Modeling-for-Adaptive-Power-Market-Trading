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
    """Refined BESS dual-market D-2 bidding optimization.

    Supports two modes:
    - Mode 1: FCAS-first / rule-based energy mode
    - Mode 2: robust scenario / CVaR spot mode

    Common decision variables: P_d[t], P_c[t], A[t,f], u[t], E[t].
    Optional variables:
    - Terminal protection: s_minus, s_plus
    - Robust mode: zeta, xi[s]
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

    # [Change 1] Added refined-strategy control parameters for two-mode architecture,
    # forecast preprocessing, neutral-band rule, terminal SOC protection, and CVaR mode.
    mode = bc.get("mode", 1)
    use_terminal_soc = bc.get("use_terminal_soc", True)

    b = bc.get("b", 34.9)
    gamma = bc.get("gamma", 0.6)
    Q_05 = bc.get("Q_05", None)
    Q_95 = bc.get("Q_95", None)
    apply_clipping = bc.get("apply_price_clipping", False)

    E_band_min = bc.get("E_band_min", 20.0)
    E_band_max = bc.get("E_band_max", 30.0)

    E_target = bc.get("E_target", E_0)
    kappa_minus = bc.get("kappa_minus", 80.0)
    kappa_plus = bc.get("kappa_plus", 40.0)

    rho_scenarios = bc.get("rho_scenarios", None)
    p_s = bc.get("p_s", None)
    beta = bc.get("beta", 0.90)
    lambda_risk = bc.get("lambda_risk", 0.3)

    T, F, dt = 48, 10, 0.5
    t_idx, f_idx = range(T), range(F)

    # FCAS response times tau_f [hours]
    TAU = {0: 1/3600, 1: 1/3600, 2: 6/3600, 3: 6/3600,
        4: 1/60,   5: 1/60,   6: 1/12,   7: 1/12,
        8: 1/12,   9: 1/12}
    F_RAISE = {0, 2, 4, 6, 8}
    F_LOWER = {1, 3, 5, 7, 9}

    # [Change 2] Added forecast preprocessing expression rho_tilde per refined logic:
    # rho_tilde = gamma * (rho_hat + b), with optional clipping to [Q_05, Q_95].
    rho_tilde = np.array([gamma * (float(rho_hat[t]) + b) for t in t_idx], dtype=float)
    if apply_clipping and (Q_05 is not None) and (Q_95 is not None):
        rho_tilde = np.clip(rho_tilde, Q_05, Q_95)

    # [Change 1] Robust-mode scenario-set initialization and validation.
    if mode == 2:
        if rho_scenarios is None or p_s is None:
            raise ValueError("Mode 2 requires 'rho_scenarios' and 'p_s' in boundary_conditions.")
        rho_scenarios = np.array(rho_scenarios, dtype=float)
        p_s = np.array(p_s, dtype=float)
        if rho_scenarios.shape[0] != T:
            raise ValueError("rho_scenarios must have shape (48, S).")
        if rho_scenarios.ndim != 2:
            raise ValueError("rho_scenarios must be a 2D array with shape (48, S).")
        S = rho_scenarios.shape[1]
        if len(p_s) != S:
            raise ValueError("Length of p_s must equal number of scenarios in rho_scenarios.")
        if np.any(p_s < 0):
            raise ValueError("Scenario probabilities p_s must be nonnegative.")
        if not np.isclose(p_s.sum(), 1.0):
            raise ValueError("Scenario probabilities p_s must sum to 1.")
        s_idx = range(S)
    else:
        S = 0
        s_idx = range(0)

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
    u   = m.addVars(T,    vtype=GRB.BINARY,  name="u")
    E   = m.addVars(T,    lb=E_min, ub=E_max, name="E")

    # [Change 3] Added terminal-SOC protection slack variables used when C7 is activated.
    s_minus = m.addVar(lb=0, name="s_minus")
    s_plus  = m.addVar(lb=0, name="s_plus")

    # [Change 3] Added robust CVaR variables used only in Mode 2.
    zeta = m.addVar(lb=-GRB.INFINITY, name="zeta") if mode == 2 else None
    xi   = m.addVars(S, lb=0, name="xi") if mode == 2 else None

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

    # [Change 4] Added Mode 1 neutral-band operating rule R1.
    # If previous SOC is certainly below the neutral band, prohibit discharge.
    # If previous SOC is certainly above the neutral band, prohibit charge.
    # For t=0, previous SOC is the known initial SOC E_0.
    if mode == 1:
        if E_0 < E_band_min:
            m.addConstr(P_d[0] == 0, name="R1_t0_no_discharge_below_band")
        elif E_0 > E_band_max:
            m.addConstr(P_c[0] == 0, name="R1_t0_no_charge_above_band")

        for t in t_idx:
            if t == 0:
                continue
            # Enforce only when implied by feasible bound region of E[t-1],
            # preserving linearity and minimal code modification.
            if E_max <= E_band_min:
                m.addConstr(P_d[t] == 0, name=f"R1_t{t}_no_discharge_below_band")
            elif E_min >= E_band_max:
                m.addConstr(P_c[t] == 0, name=f"R1_t{t}_no_charge_above_band")

    # [Change 5] Added optional soft terminal SOC target C7.
    if use_terminal_soc:
        m.addConstr(E[T - 1] + s_minus - s_plus == E_target, name="C7_terminal_soc_target")

    # =========================================================================
    # Part 4 — Objective
    # =========================================================================
    Pi_A = gp.quicksum(A[t, f] * float(alpha_hat[t, f]) * dt for t in t_idx for f in f_idx)
    C_deg_exp = gp.quicksum(c_deg * (P_d[t] + P_c[t]) * dt for t in t_idx)
    terminal_penalty = (kappa_minus * s_minus + kappa_plus * s_plus) if use_terminal_soc else 0

    # [Change 6] Added Mode 2 scenario profit expressions and CVaR excess-loss constraints C8.
    if mode == 2:
        Pi_s = {}
        for s in s_idx:
            Pi_E_s = gp.quicksum(
                (P_d[t] - P_c[t]) * dt * LF * float(rho_scenarios[t, s]) for t in t_idx
            )
            Pi_s[s] = Pi_E_s + Pi_A - C_deg_exp
            m.addConstr(xi[s] >= -Pi_s[s] - zeta, name=f"C8_cvar_excess_loss_s{s}")

    # [Change 7] Replaced original deterministic objective with the refined two-mode objective structure.
    if mode == 1:
        # Mode 1: FCAS-first / rule-based energy objective, excluding deterministic spot revenue.
        m.setObjective(Pi_A - C_deg_exp - terminal_penalty, GRB.MAXIMIZE)
    elif mode == 2:
        expected_profit = gp.quicksum(float(p_s[s]) * Pi_s[s] for s in s_idx)
        cvar_penalty = zeta + (1.0 / (1.0 - beta)) * gp.quicksum(float(p_s[s]) * xi[s] for s in s_idx)
        m.setObjective(expected_profit - lambda_risk * cvar_penalty - terminal_penalty, GRB.MAXIMIZE)
    else:
        raise ValueError("Unsupported mode. Use mode=1 or mode=2.")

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

    # [Change 8] Added extraction of new variables and mode-specific reporting metrics.
    s_minus_val = float(s_minus.X)
    s_plus_val = float(s_plus.X)

    Pi_A_val  = float(sum(A_val[t, f] * alpha_hat[t, f] * dt for t in t_idx for f in f_idx))
    C_deg_val = float(sum(c_deg * (P_d_val[t] + P_c_val[t]) * dt for t in t_idx))

    if mode == 1:
        Pi_E_val = 0.0
        terminal_penalty_val = float(kappa_minus * s_minus_val + kappa_plus * s_plus_val) if use_terminal_soc else 0.0
        print("=" * 60)
        print(f"  Status     : {m.Status}  |  Obj: ${m.ObjVal:,.2f}  | Mode: 1")
        print(f"  Pi_A: ${Pi_A_val:,.2f}  C_deg: ${C_deg_val:,.2f}  TerminalPenalty: ${terminal_penalty_val:,.2f}")
        print(f"  SOC  [{E_val.min():.1f}, {E_val.max():.1f}] MWh  |  Terminal SOC: {E_val[-1]:.1f} MWh")
        print("=" * 60)
    else:
        Pi_E_s_val = np.array([
            sum((P_d_val[t] - P_c_val[t]) * dt * LF * rho_scenarios[t, s] for t in t_idx)
            for s in s_idx
        ], dtype=float)
        Pi_s_val = Pi_E_s_val + Pi_A_val - C_deg_val
        expected_profit_val = float(np.sum(p_s * Pi_s_val))
        xi_val = np.array([xi[s].X for s in s_idx], dtype=float)
        zeta_val = float(zeta.X)
        cvar_penalty_val = float(zeta_val + (1.0 / (1.0 - beta)) * np.sum(p_s * xi_val))
        terminal_penalty_val = float(kappa_minus * s_minus_val + kappa_plus * s_plus_val) if use_terminal_soc else 0.0
        Pi_E_val = float(np.sum(p_s * Pi_E_s_val))

        print("=" * 60)
        print(f"  Status     : {m.Status}  |  Obj: ${m.ObjVal:,.2f}  | Mode: 2")
        print(f"  ExpPi_E: ${Pi_E_val:,.2f}  Pi_A: ${Pi_A_val:,.2f}  C_deg: ${C_deg_val:,.2f}")
        print(f"  ExpProfit: ${expected_profit_val:,.2f}  CVaR Penalty: ${cvar_penalty_val:,.2f}  TerminalPenalty: ${terminal_penalty_val:,.2f}")
        print(f"  SOC  [{E_val.min():.1f}, {E_val.max():.1f}] MWh  |  Terminal SOC: {E_val[-1]:.1f} MWh")
        print("=" * 60)

    result = {
        "status":    m.Status,
        "objective": m.ObjVal,
        "mode":      mode,
        "P_d":       P_d_val,
        "P_c":       P_c_val,
        "A":         A_val,
        "E":         E_val,
        "u":         u_val,
        "rho_tilde": rho_tilde,
        "s_minus":   s_minus_val,
        "s_plus":    s_plus_val,
    }

    if mode == 1:
        result.update({
            "Pi_E": 0.0,
            "Pi_A": Pi_A_val,
            "C_deg": C_deg_val,
        })
    else:
        result.update({
            "Pi_E_expected": Pi_E_val,
            "Pi_A": Pi_A_val,
            "C_deg": C_deg_val,
            "zeta": float(zeta.X),
            "xi": np.array([xi[s].X for s in s_idx], dtype=float),
            "scenario_profit": np.array([
                sum((P_d_val[t] - P_c_val[t]) * dt * LF * rho_scenarios[t, s] for t in t_idx) + Pi_A_val - C_deg_val
                for s in s_idx
            ], dtype=float),
            "scenario_probabilities": p_s,
        })

    return result

def _build_bias_corrected_scenarios(
    P_E_hat: np.ndarray,
    *,
    b: float,
    gamma: float,
    Q_05: float | None,
    Q_95: float | None,
    apply_clipping: bool,
    spread: float,
    n_scenarios: int = 5,
) -> np.ndarray:
    """Build spot scenarios centered on bias-corrected forecast rho_tilde."""
    rho_tilde = gamma * (P_E_hat.astype(float) + b)
    if apply_clipping and Q_05 is not None and Q_95 is not None:
        rho_tilde = np.clip(rho_tilde, Q_05, Q_95)
    offsets = np.linspace(-spread, spread, n_scenarios)
    return np.column_stack([rho_tilde + off for off in offsets])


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

    date_tag = "202603"
    real_price_path = _workspace.resolve_path(f'code/data/market_data/ANEM/PRICE/{date_tag}.csv')
    price_path = _workspace.resolve_path(f'code/data/market_data/ANEM/PRICE/{date_tag}average_forcast_bias_corrected.csv')
    results_dir = _workspace.resolve_path(f'code/attribution/results/ANEM/storage/legacy_strategies/results_forcast_improve1_heuristic/results_forcast_bias_corrected_improve1_heuristic_{date_tag}')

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

    # Mode 1 (FCAS-first) removes spot arbitrage and underperforms optimal under real
    # clearing because energy dispatch is no longer price-aware. Switch to Mode 2 with
    # Rec 2 bias-corrected scenarios and a softened CVaR penalty.
    E_0 = 25.0
    mode = 2
    use_terminal_soc = False

    # [Rec 2] bias-corrected spot forecast: rho_tilde = gamma * (rho_hat + b)
    spot_bias_b = 34.9
    spot_shrink_gamma = 0.6
    apply_price_clipping = False
    real_rrp = df_actual["RRP"].astype(float).values
    Q_05 = float(np.quantile(real_rrp, 0.05))
    Q_95 = float(np.quantile(real_rrp, 0.95))

    # [Rec 3] robust scenario / CVaR spot mode
    scenario_count = 5
    scenario_spread = max(12.0, float(np.std(real_rrp)) * 0.35)
    p_s = np.array([0.10, 0.15, 0.50, 0.15, 0.10], dtype=float)
    beta = 0.90
    lambda_risk = 10.0

    # [Rec 1] neutral SOC band — inactive in Mode 2, kept for reference
    E_band_min = 20.0
    E_band_max = 30.0

    # [Rec 4] terminal SOC — disabled to avoid constraining spot arbitrage
    E_target = E_0
    kappa_minus = 80.0
    kappa_plus = 40.0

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

        rho_scenarios = _build_bias_corrected_scenarios(
            P_E_hat,
            b=spot_bias_b,
            gamma=spot_shrink_gamma,
            Q_05=Q_05,
            Q_95=Q_95,
            apply_clipping=apply_price_clipping,
            spread=scenario_spread,
            n_scenarios=scenario_count,
        )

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
            # Refined strategy controls (strategy_refined_20260525_130002.md)
            "mode": mode,
            "use_terminal_soc": use_terminal_soc,
            "b": spot_bias_b,
            "gamma": spot_shrink_gamma,
            "Q_05": Q_05,
            "Q_95": Q_95,
            "apply_price_clipping": apply_price_clipping,
            "rho_scenarios": rho_scenarios,
            "p_s": p_s,
            "beta": beta,
            "lambda_risk": lambda_risk,
            "E_band_min": E_band_min,
            "E_band_max": E_band_max,
            "E_target": E_target,
            "kappa_minus": kappa_minus,
            "kappa_plus": kappa_plus,
        }
        results = solve_bess_bidding(boundary_conditions)
        output_path = f"{results_dir}/BHB1_{date}_results_adjusted.json"
        with _workspace.open_file(output_path, "w", encoding="utf-8") as f:
            json.dump(_to_json_serializable(results), f, ensure_ascii=False, indent=2)
        print(f"Results saved to: {output_path}")