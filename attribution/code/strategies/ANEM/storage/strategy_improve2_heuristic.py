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
    """Scenario-based robust BESS dual-market rolling-horizon bidding MILP.
    Includes scenario-dependent energy/FCAS bids, safety margins, robustness penalties,
    CVaR downside-risk control, and first-interval non-anticipativity.
    """
    bc = boundary_conditions
    rho_hat   = np.array(bc["P_E_hat"], dtype=float)
    alpha_hat = np.array(bc["P_AS_hat"], dtype=float)
    P_d_max   = bc["P_d_max"]
    P_c_max   = bc["P_c_max"]
    E_max     = bc["E_max"]
    E_min     = bc["E_min"]
    eta_d     = bc["eta_d"]
    eta_c     = bc["eta_c"]
    c_deg     = bc["c_deg"]
    LF        = bc["LF"]
    UEL       = bc["UEL"]
    LEL       = bc["LEL"]

    # [Change 1] Added refined-strategy inputs for scenario model, robust pricing, safety margins, and CVaR risk
    w_rho      = float(bc.get("w_rho", 1.0))
    b_rho      = float(bc.get("b_rho", 0.0))
    delta_arb  = int(bc.get("delta_arb", 1))
    lambda_exp = float(bc.get("lambda_exp", 0.0))
    lambda_sw  = float(bc.get("lambda_sw", 0.0))
    m_E        = float(bc.get("m_E", 0.0))
    m_E0       = float(bc.get("m_E0", m_E))
    m_P        = float(bc.get("m_P", 0.0))
    Gamma      = float(bc.get("Gamma", 0.0))
    beta       = float(bc.get("beta", 0.95))
    is_first_optimisation_of_day = bool(bc.get("is_first_optimisation_of_day", False))
    E_carry_in = float(bc.get("E_k_minus_1", bc.get("E_0")))

    # [Change 2] Scenario-based horizon dimensions per refined rolling-horizon formulation
    dt = float(bc.get("dt", 0.5))
    if rho_hat.ndim == 1:
        rho_hat = rho_hat[:, None]
    T, W = rho_hat.shape
    if alpha_hat.ndim == 2:
        F = alpha_hat.shape[1]
        alpha_hat = np.repeat(alpha_hat[:, :, None], W, axis=2)
    elif alpha_hat.ndim == 3:
        F = alpha_hat.shape[1]
    else:
        raise ValueError("P_AS_hat must be 2D or 3D.")
    if alpha_hat.shape != (T, F, W):
        raise ValueError("P_AS_hat must have shape (T, F) or (T, F, W) compatible with P_E_hat.")
    p_omega = np.array(bc.get("p_omega", np.full(W, 1.0 / W)), dtype=float)
    if p_omega.shape[0] != W:
        raise ValueError("p_omega length must equal number of scenarios.")
    if p_omega.sum() <= 0:
        raise ValueError("p_omega must sum to a positive value.")
    p_omega = p_omega / p_omega.sum()

    t_idx, f_idx, w_idx = range(T), range(F), range(W)

    # FCAS response times tau_f [hours]
    TAU = bc.get(
        "TAU",
        {
            0: 1 / 3600, 1: 1 / 3600, 2: 6 / 3600, 3: 6 / 3600,
            4: 1 / 60,   5: 1 / 60,   6: 1 / 12,   7: 1 / 12,
            8: 1 / 12,   9: 1 / 12
        }
    )
    F_RAISE = set(bc.get("F_RAISE", {0, 2, 4, 6, 8}))
    F_LOWER = set(bc.get("F_LOWER", {1, 3, 5, 7, 9}))

    # [Change 1] Tightened usable SoC bounds from refined safety-margin logic
    E_use_min = E_min + m_E
    E_use_max = E_max - m_E

    # [Change 1] Robust adjusted spot-price coefficient \tilde{rho}_{t,omega}
    rho_tilde = delta_arb * w_rho * (rho_hat - b_rho)

    # =========================================================================
    # Part 2 — Variables
    # =========================================================================
    m = gp.Model("BESS_Robust_Scenario")
    m.setParam("OutputFlag", 1)
    m.setParam("TimeLimit", 300)
    m.setParam("MIPGap", 0.0001)

    # [Change 3] Scenario-indexed primal decision variables
    P_d = m.addVars(T, W, lb=0, ub=P_d_max, name="P_d")
    P_c = m.addVars(T, W, lb=0, ub=P_c_max, name="P_c")
    A   = m.addVars(T, F, W, lb=0, name="A")
    u   = m.addVars(T, W, vtype=GRB.BINARY, name="u")
    E   = m.addVars(T, W, lb=E_use_min, ub=E_use_max, name="E")

    # [Change 3] Added auxiliary and risk variables from refined strategy logic
    G    = m.addVars(T, W, lb=-GRB.INFINITY, name="G")
    z    = m.addVars(T, W, lb=0, name="z")
    s    = m.addVars(T, W, lb=0, name="s")
    Pi   = m.addVars(W, lb=-GRB.INFINITY, name="Pi")
    zeta = m.addVar(lb=-GRB.INFINITY, name="zeta")
    xi   = m.addVars(W, lb=0, name="xi")

    # =========================================================================
    # Part 3 — Constraints
    # =========================================================================

    # C1: Charge/discharge mutual exclusivity
    for t in t_idx:
        for w in w_idx:
            m.addConstr(P_d[t, w] <= P_d_max * u[t, w])
            m.addConstr(P_c[t, w] <= P_c_max * (1 - u[t, w]))

    # C2: Power bounds (enforced via variable lb/ub)

    # C3: Joint energy-FCAS power capacity with safety margin
    for t in t_idx:
        for w in w_idx:
            # [Change 4] Added power-headroom safety margin m_P
            m.addConstr(P_d[t, w] + gp.quicksum(A[t, f, w] for f in F_RAISE) <= P_d_max - m_P)
            m.addConstr(P_c[t, w] + gp.quicksum(A[t, f, w] for f in F_LOWER) <= P_c_max - m_P)

    # C4: FCAS enablement limits
    for t in t_idx:
        for w in w_idx:
            for f in F_RAISE:
                m.addConstr(A[t, f, w] <= UEL[f] - P_d[t, w])
            for f in F_LOWER:
                m.addConstr(A[t, f, w] <= P_c[t, w] - LEL[f])

    # C5: SOC dynamics
    for t in t_idx:
        for w in w_idx:
            # [Change 4] Use carried-in realised SoC E_{k-1} at first interval
            E_prev = E_carry_in if t == 0 else E[t - 1, w]
            fcas_soc = gp.quicksum(A[t, f, w] * TAU[f] / eta_d for f in F_RAISE)
            m.addConstr(E[t, w] == E_prev + (eta_c * P_c[t, w] - P_d[t, w] / eta_d) * dt - fcas_soc)

    # C6: SOC bounds with usable margin (enforced via variable lb/ub)

    # C7: Stricter start-of-day SoC reserve
    if is_first_optimisation_of_day:
        for w in w_idx:
            # [Change 4] Apply stricter first-interval SoC reserve margin m_E0
            m.addConstr(E[0, w] >= E_min + m_E0)
            m.addConstr(E[0, w] <= E_max - m_E0)

    # C8: Net dispatch definition
    for t in t_idx:
        for w in w_idx:
            # [Change 4] Added net dispatch auxiliary variable G
            m.addConstr(G[t, w] == P_d[t, w] - P_c[t, w])

    # C9: Absolute exposure linearisation
    for t in t_idx:
        for w in w_idx:
            # [Change 4] Added absolute exposure proxy z >= |G|
            m.addConstr(z[t, w] >= G[t, w])
            m.addConstr(z[t, w] >= -G[t, w])

    # C10: Dispatch swing linearisation
    for t in t_idx:
        for w in w_idx:
            # [Change 4] Added dispatch swing proxy s
            if t == 0:
                m.addConstr(s[t, w] >= G[t, w])
                m.addConstr(s[t, w] >= -G[t, w])
            else:
                m.addConstr(s[t, w] >= G[t, w] - G[t - 1, w])
                m.addConstr(s[t, w] >= -(G[t, w] - G[t - 1, w]))

    # C11: Scenario profit definition
    for w in w_idx:
        # [Change 4] Added scenario-wise robust profit expression
        Pi_E_rob_w = gp.quicksum((P_d[t, w] - P_c[t, w]) * dt * LF * float(rho_tilde[t, w]) for t in t_idx)
        Pi_A_w = gp.quicksum(A[t, f, w] * float(alpha_hat[t, f, w]) * dt for t in t_idx for f in f_idx)
        C_deg_w = gp.quicksum(c_deg * (P_d[t, w] + P_c[t, w]) * dt for t in t_idx)
        C_rob_w = (
            lambda_exp * gp.quicksum(z[t, w] * dt for t in t_idx)
            + lambda_sw * gp.quicksum(s[t, w] for t in t_idx)
        )
        m.addConstr(Pi[w] == Pi_E_rob_w + Pi_A_w - C_deg_w - C_rob_w)

    # C12: CVaR loss definition and linearisation
    for w in w_idx:
        # [Change 4] Added xi_omega >= L_omega - zeta with L_omega = -Pi_omega
        m.addConstr(xi[w] >= -Pi[w] - zeta)

    # C13: First-interval non-anticipativity
    if W > 1:
        ref_w = 0
        for w in w_idx:
            if w == ref_w:
                continue
            # [Change 4] Enforce identical first-interval action across scenarios
            m.addConstr(P_d[0, w] == P_d[0, ref_w])
            m.addConstr(P_c[0, w] == P_c[0, ref_w])
            m.addConstr(u[0, w] == u[0, ref_w])
            for f in f_idx:
                m.addConstr(A[0, f, w] == A[0, f, ref_w])

    # =========================================================================
    # Part 4 — Objective
    # =========================================================================
    # [Change 5] Expected robust profit minus CVaR downside-risk penalty
    expected_profit = gp.quicksum(p_omega[w] * Pi[w] for w in w_idx)
    cvar_penalty = Gamma * (
        zeta + (1.0 / (1.0 - beta)) * gp.quicksum(p_omega[w] * xi[w] for w in w_idx)
    )
    m.setObjective(expected_profit - cvar_penalty, GRB.MAXIMIZE)

    # =========================================================================
    # Part 5 — Solve
    # =========================================================================
    m.optimize()

    if m.Status not in (GRB.OPTIMAL, GRB.SUBOPTIMAL):
        return {"status": m.Status, "objective": None}

    # =========================================================================
    # Part 6 — Extract Results
    # =========================================================================
    # [Change 6] Extract scenario-indexed solution arrays
    P_d_val = np.array([[P_d[t, w].X for w in w_idx] for t in t_idx])
    P_c_val = np.array([[P_c[t, w].X for w in w_idx] for t in t_idx])
    A_val   = np.array([[[A[t, f, w].X for w in w_idx] for f in f_idx] for t in t_idx])
    E_val   = np.array([[E[t, w].X for w in w_idx] for t in t_idx])
    u_val   = np.array([[u[t, w].X for w in w_idx] for t in t_idx])
    G_val   = np.array([[G[t, w].X for w in w_idx] for t in t_idx])
    z_val   = np.array([[z[t, w].X for w in w_idx] for t in t_idx])
    s_val   = np.array([[s[t, w].X for w in w_idx] for t in t_idx])
    Pi_val  = np.array([Pi[w].X for w in w_idx])
    xi_val  = np.array([xi[w].X for w in w_idx])
    zeta_val = float(zeta.X)

    Pi_E_val = np.array([
        sum((P_d_val[t, w] - P_c_val[t, w]) * dt * LF * rho_tilde[t, w] for t in t_idx)
        for w in w_idx
    ], dtype=float)
    Pi_A_val = np.array([
        sum(A_val[t, f, w] * alpha_hat[t, f, w] * dt for t in t_idx for f in f_idx)
        for w in w_idx
    ], dtype=float)
    C_deg_val = np.array([
        sum(c_deg * (P_d_val[t, w] + P_c_val[t, w]) * dt for t in t_idx)
        for w in w_idx
    ], dtype=float)
    C_rob_val = np.array([
        lambda_exp * sum(z_val[t, w] * dt for t in t_idx) + lambda_sw * sum(s_val[t, w] for t in t_idx)
        for w in w_idx
    ], dtype=float)
    expected_profit_val = float(np.dot(p_omega, Pi_val))
    cvar_penalty_val = float(Gamma * (zeta_val + (1.0 / (1.0 - beta)) * np.dot(p_omega, xi_val)))

    print("=" * 60)
    print(f"  Status     : {m.Status}  |  Obj: ${m.ObjVal:,.2f}")
    print(f"  E[profit]  : ${expected_profit_val:,.2f}  |  CVaR penalty: ${cvar_penalty_val:,.2f}")
    print(f"  Scenario Pi range: [${Pi_val.min():,.2f}, ${Pi_val.max():,.2f}]")
    print(f"  SOC range  : [{E_val.min():.1f}, {E_val.max():.1f}] MWh")
    print("=" * 60)

    return {
        "status":            m.Status,
        "objective":         m.ObjVal,
        "expected_profit":   expected_profit_val,
        "cvar_penalty":      cvar_penalty_val,
        "zeta":              zeta_val,
        "xi":                xi_val,
        "Pi":                Pi_val,
        "Pi_E_rob":          Pi_E_val,
        "Pi_A":              Pi_A_val,
        "C_deg":             C_deg_val,
        "C_rob":             C_rob_val,
        "P_d":               P_d_val,
        "P_c":               P_c_val,
        "A":                 A_val,
        "E":                 E_val,
        "u":                 u_val,
        "G":                 G_val,
        "z":                 z_val,
        "s":                 s_val,
        "p_omega":           p_omega,
        "rho_tilde":         rho_tilde,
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

    date_tag = "202504"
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

    # More profit-seeking tuning: keep the scenario/CVaR structure, but do not
    # disable arbitrage, and soften risk controls so the model can compete with
    # pure arbitrage rather than defaulting to FCAS-heavy defensive behavior.
    b_rho = -1.0
    w_rho = 1.0
    delta_arb = 1
    lambda_exp = 3.0
    lambda_sw = 1.5
    m_E = 0.0
    m_E0 = 1.0
    m_P = 0.0
    Gamma = 0.25
    beta = 0.30
    scenario_spread = 12.0
    p_omega = np.array([0.10, 0.80, 0.10], dtype=float)
    is_first_optimisation_of_day = True
    
    for date in date_list:
        head = 48 * (int(date[6:8]) - 1)
        tail = 48 * int(date[6:8])
        P_E_base = df["RRP"][head:tail].values.astype(float)
        P_E_hat = np.column_stack([
            P_E_base - scenario_spread,
            P_E_base,
            P_E_base + scenario_spread,
        ])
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
        ]][head:tail].values.reshape(-1, 10).astype(float)
        boundary_conditions = {
            "P_E_hat": P_E_hat,
            "P_AS_hat": P_AS_hat,
            "P_d_max": 100.0,
            "P_c_max": 100.0,
            "E_max": 50.0,
            "E_min": 5.0,
            "eta_d": 0.93,
            "eta_c": 0.93,
            "E_0": 25.0,
            "c_deg": 20.0,
            "LF": 0.9762,
            "UEL": np.full(10, 50.0),
            "LEL": np.zeros(10),
            "b_rho": b_rho,
            "w_rho": w_rho,
            "delta_arb": delta_arb,
            "lambda_exp": lambda_exp,
            "lambda_sw": lambda_sw,
            "m_E": m_E,
            "m_E0": m_E0,
            "m_P": m_P,
            "Gamma": Gamma,
            "beta": beta,
            "p_omega": p_omega,
            "is_first_optimisation_of_day": is_first_optimisation_of_day,
            "E_k_minus_1": 25.0,
        }
        results = solve_bess_bidding(boundary_conditions)
        output_path = f"{results_dir}/BHB1_{date}_results_adjusted.json"
        with _workspace.open_file(output_path, "w", encoding="utf-8") as f:
            json.dump(_to_json_serializable(results), f, ensure_ascii=False, indent=2)
        print(f"Results saved to: {output_path}")