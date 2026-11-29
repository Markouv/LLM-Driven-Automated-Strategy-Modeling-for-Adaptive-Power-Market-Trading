"""
电力市场策略模型归因分析器
基于对偶分析的预测误差敏感性诊断
"""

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
import pandas as pd
import argparse
import io
from datetime import datetime
from dataclasses import dataclass, field
from typing import Dict, List, Tuple, Optional, Any
from contextlib import redirect_stdout
import json
import re
import zipfile
import xml.etree.ElementTree as ET
Path = _workspace.WorkspacePath
import gurobipy as gp
from gurobipy import GRB

def solve_joint_bidding_strategy(
    boundary_conditions: dict,
) -> dict:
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
    M_big = 1e6
    time_limit = 300.0
    mip_gap = 1e-4
    cost_pwl_segments = 12
    T = 288
    P = 10
    Q_bands = 10
    F = 10
    dt = 1.0 / 12.0
    F_raise = [0, 2, 4, 6, 8]
    F_lower = [1, 3, 5, 7, 9]

    if cost_pwl_segments < 1:
        raise ValueError("cost_pwl_segments must be at least 1")
    if P_E_hat.shape != (T,):
        raise ValueError("P_E_hat must be shape (288,)")
    if P_AS_hat.shape != (T, F):
        raise ValueError("P_AS_hat must be shape (288, 10)")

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

    ramp_up_5min = {uid: R_up[uid] * 5.0 for uid in unit_ids}
    ramp_dn_5min = {uid: R_dn[uid] * 5.0 for uid in unit_ids}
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

    max_q_e = max(Q_E_max.values())
    max_r_f = max(float(np.max(R_f_max[uid])) for uid in unit_ids)
    max_lf = max(LF.values())

    p_load = model.addVars(unit_ids, P_idx, lb=0.0, ub=P_MPC * max_lf, vtype=GRB.CONTINUOUS, name="p_load")
    p_off = model.addVars(unit_ids, P_idx, lb=P_MFP * max_lf, ub=-1e-6, vtype=GRB.CONTINUOUS, name="p_off")
    p_AS = model.addVars(unit_ids, Q_idx, F_idx, lb=0.0, ub=P_MPC, vtype=GRB.CONTINUOUS, name="p_AS")
    delta_load = model.addVars(unit_ids, P_idx, vtype=GRB.BINARY, name="delta_load")
    delta_off = model.addVars(unit_ids, P_idx, vtype=GRB.BINARY, name="delta_off")
    accept_load = model.addVars(unit_ids, T_idx, P_idx, vtype=GRB.BINARY, name="accept_load")
    accept_off = model.addVars(unit_ids, T_idx, P_idx, vtype=GRB.BINARY, name="accept_off")
    accept_as = model.addVars(unit_ids, T_idx, Q_idx, F_idx, vtype=GRB.BINARY, name="accept_as")

    Q_self = model.addVars(unit_ids, T_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_self")
    q_load = model.addVars(unit_ids, T_idx, P_idx, lb=0.0, ub=max_q_e, vtype=GRB.INTEGER, name="q_load")
    q_off = model.addVars(unit_ids, T_idx, P_idx, lb=0.0, ub=max_q_e, vtype=GRB.INTEGER, name="q_off")
    q_AS = model.addVars(unit_ids, T_idx, Q_idx, F_idx, lb=0.0, ub=max_q_e, vtype=GRB.INTEGER, name="q_AS")
    u = model.addVars(unit_ids, T_idx, vtype=GRB.BINARY, name="u")
    v = model.addVars(unit_ids, T_idx, vtype=GRB.BINARY, name="v")
    w = model.addVars(unit_ids, T_idx, vtype=GRB.BINARY, name="w")

    Q_load_t = model.addVars(unit_ids, T_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_load_t")
    Q_off_t = model.addVars(unit_ids, T_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_off_t")
    Q_E_t = model.addVars(unit_ids, T_idx, lb=0.0, ub=max_q_e, vtype=GRB.CONTINUOUS, name="Q_E_t")
    var_cost_t = model.addVars(unit_ids, T_idx, lb=0.0, vtype=GRB.CONTINUOUS, name="var_cost_t")
    Q_AS_tf = model.addVars(unit_ids, T_idx, F_idx, lb=0.0, ub=max_r_f, vtype=GRB.CONTINUOUS, name="Q_AS_tf")
    z_tf = model.addVars(unit_ids, T_idx, F_idx, vtype=GRB.BINARY, name="z_tf")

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

        for t in T_idx:
            model.addConstr(Q_self[uid, t] >= Q_E_min[uid] * u[uid, t], name=f"C4a_self_lb_{uid}_t{t}")
            model.addConstr(Q_self[uid, t] <= Q_E_max[uid] * u[uid, t], name=f"C4b_self_ub_{uid}_t{t}")
            model.addConstr(
                Q_load_t[uid, t] == gp.quicksum(q_load[uid, t, p] for p in P_idx),
                name=f"C5a_Qload_{uid}_t{t}",
            )
            model.addConstr(
                Q_off_t[uid, t] == gp.quicksum(q_off[uid, t, p] for p in P_idx),
                name=f"C5b_Qoff_{uid}_t{t}",
            )
            model.addConstr(
                Q_E_t[uid, t] == Q_load_t[uid, t] + Q_off_t[uid, t],
                name=f"C5c_QE_{uid}_t{t}",
            )
            model.addConstr(Q_E_t[uid, t] >= Q_E_min[uid] * u[uid, t], name=f"C6a_QE_lb_{uid}_t{t}")
            model.addConstr(Q_E_t[uid, t] <= Q_E_max[uid] * u[uid, t], name=f"C6b_QE_ub_{uid}_t{t}")
            model.addGenConstrPWL(
                Q_E_t[uid, t],
                var_cost_t[uid, t],
                cost_breakpoints_x[uid],
                cost_breakpoints_y[uid],
                name=f"C6c_var_cost_pwl_{uid}_t{t}",
            )
            model.addConstr(Q_load_t[uid, t] <= Q_E_max[uid] - Q_self[uid, t], name=f"C7_load_ub_{uid}_t{t}")
            model.addConstr(Q_off_t[uid, t] == Q_self[uid, t], name=f"C8_offload_eq_self_{uid}_t{t}")

            for p in P_idx:
                model.addConstr(
                    q_load[uid, t, p] <= Q_E_max[uid] * delta_load[uid, p],
                    name=f"C3a_load_assign_{uid}_t{t}_p{p}",
                )
                model.addConstr(
                    q_load[uid, t, p] <= Q_E_max[uid] * accept_load[uid, t, p],
                    name=f"C3a_load_accept_{uid}_t{t}_p{p}",
                )
                model.addConstr(
                    q_off[uid, t, p] <= Q_E_max[uid] * delta_off[uid, p],
                    name=f"C3b_off_assign_{uid}_t{t}_p{p}",
                )
                model.addConstr(
                    q_off[uid, t, p] <= Q_E_max[uid] * accept_off[uid, t, p],
                    name=f"C3b_off_accept_{uid}_t{t}_p{p}",
                )
                model.addConstr(
                    p_load[uid, p] <= P_E_hat[t] * LF[uid] + M_big * (1 - accept_load[uid, t, p]),
                    name=f"C3c_load_price_clear_{uid}_t{t}_p{p}",
                )
                model.addConstr(
                    p_off[uid, p] <= P_E_hat[t] * LF[uid] + M_big * (1 - accept_off[uid, t, p]),
                    name=f"C3d_off_price_clear_{uid}_t{t}_p{p}",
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
                    Q_E_t[uid, t] >= Q_en_min[uid][f] - M_big * (1 - z_tf[uid, t, f]),
                    name=f"C22a_en_lb_{uid}_t{t}_f{f}",
                )
                model.addConstr(
                    Q_E_t[uid, t] <= Q_en_max[uid][f] + M_big * (1 - z_tf[uid, t, f]),
                    name=f"C22b_en_ub_{uid}_t{t}_f{f}",
                )
                model.addConstr(
                    Q_AS_tf[uid, t, f] <= M_big * z_tf[uid, t, f],
                    name=f"C22c_AS_z_{uid}_t{t}_f{f}",
                )
                for q in Q_idx:
                    model.addConstr(
                        q_AS[uid, t, q, f] <= Q_E_max[uid] * accept_as[uid, t, q, f],
                        name=f"C5e_AS_accept_{uid}_t{t}_q{q}_f{f}",
                    )
                    model.addConstr(
                        p_AS[uid, q, f] <= P_AS_hat[t, f] + M_big * (1 - accept_as[uid, t, q, f]),
                        name=f"C5f_AS_price_clear_{uid}_t{t}_q{q}_f{f}",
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
                <= Q_E_max[uid] * u[uid, t],
                name=f"C24_raise_coopt_{uid}_t{t}",
            )
            model.addConstr(
                Q_E_t[uid, t] - gp.quicksum(Q_AS_tf[uid, t, f] for f in F_lower)
                >= Q_E_min[uid] * u[uid, t],
                name=f"C25_lower_coopt_{uid}_t{t}",
            )

        for p in range(P - 1):
            model.addConstr(p_load[uid, p + 1] >= p_load[uid, p], name=f"C11_load_mono_{uid}_p{p}")
            model.addConstr(p_off[uid, p + 1] >= p_off[uid, p], name=f"C12_off_mono_{uid}_p{p}")
        for p in P_idx:
            model.addConstr(
                p_load[uid, p] <= P_MPC * LF[uid] * delta_load[uid, p],
                name=f"C11b_load_zero_{uid}_p{p}",
            )
            model.addConstr(
                p_load[uid, p] >= c_mc_min * LF[uid] * delta_load[uid, p],
                name=f"C13_load_floor_{uid}_p{p}",
            )
        for q in range(Q_bands - 1):
            for f in F_idx:
                model.addConstr(
                    p_AS[uid, q + 1, f] >= p_AS[uid, q, f],
                    name=f"C19_AS_mono_{uid}_q{q}_f{f}",
                )

        for t in range(1, T):
            model.addConstr(
                Q_E_t[uid, t] - Q_E_t[uid, t - 1] <= ramp_up_5min[uid],
                name=f"C15_ramp_up_{uid}_t{t}",
            )
            model.addConstr(
                Q_E_t[uid, t - 1] - Q_E_t[uid, t] <= ramp_dn_5min[uid],
                name=f"C16_ramp_dn_{uid}_t{t}",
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

    spot_rev = gp.quicksum(
        dt * P_E_hat[t] * LF[uid] * Q_E_t[uid, t]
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
    p_load_out = {}
    p_off_out = {}
    p_as_out = {}
    q_load_out = {}
    q_off_out = {}
    q_as_out = {}

    total_spot = 0.0
    total_offload = 0.0
    total_fcas = 0.0
    total_var = 0.0
    total_var_exact = 0.0
    total_startup = 0.0

    for uid in unit_ids:
        unit = {}
        unit["metadata"] = unit_params[uid].get("metadata", {})
        unit["Q_E"] = np.array([Q_E_t[uid, t].X for t in T_idx])
        unit["Q_self"] = np.array([Q_self[uid, t].X for t in T_idx])
        unit["Q_load"] = np.array([Q_load_t[uid, t].X for t in T_idx])
        unit["Q_off"] = np.array([Q_off_t[uid, t].X for t in T_idx])
        unit["u"] = np.array([u[uid, t].X for t in T_idx])
        unit["v"] = np.array([v[uid, t].X for t in T_idx])
        unit["w"] = np.array([w[uid, t].X for t in T_idx])
        unit["Q_AS"] = np.array([[Q_AS_tf[uid, t, f].X for f in F_idx] for t in T_idx])
        unit["q_load"] = np.array([[q_load[uid, t, p].X for p in P_idx] for t in T_idx])
        unit["q_off"] = np.array([[q_off[uid, t, p].X for p in P_idx] for t in T_idx])
        unit["q_AS"] = np.array([[[q_AS[uid, t, q, f].X for f in F_idx] for q in Q_idx] for t in T_idx])

        p_load_vals = np.array([p_load[uid, p].X for p in P_idx])
        p_off_vals = np.array([p_off[uid, p].X for p in P_idx])
        delta_load_vals = np.array([delta_load[uid, p].X for p in P_idx])
        delta_off_vals = np.array([delta_off[uid, p].X for p in P_idx])
        p_as_vals = np.array([[p_AS[uid, q, f].X for f in F_idx] for q in Q_idx])

        unit["p_load"] = np.where(delta_load_vals > 0.5, p_load_vals, np.nan)
        unit["p_off"] = np.where(delta_off_vals > 0.5, p_off_vals, np.nan)
        unit["delta_load"] = delta_load_vals
        unit["delta_off"] = delta_off_vals
        unit["p_AS"] = p_as_vals

        unit["spot_revenue"] = dt * float(sum(P_E_hat[t] * LF[uid] * unit["Q_E"][t] for t in T_idx))
        unit["offload_cost"] = dt * float(
            sum(
                p_off_vals[p] * unit["Q_off"][t]
                for t in T_idx for p in P_idx
                if delta_off_vals[p] > 0.5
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
        p_load_out[uid] = unit["p_load"]
        p_off_out[uid] = unit["p_off"]
        p_as_out[uid] = unit["p_AS"]
        q_load_out[uid] = unit["q_load"]
        q_off_out[uid] = unit["q_off"]
        q_as_out[uid] = unit["q_AS"]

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
    }

    results.update(portfolio)
    results["portfolio"] = portfolio
    results["units"] = units_out
    results["p_load"] = p_load_out
    results["p_off"] = p_off_out
    results["p_AS"] = p_as_out
    results["q_load"] = q_load_out
    results["q_off"] = q_off_out
    results["q_AS"] = q_as_out
    results["_model"] = model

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


# 第一部分：数据结构定义

@dataclass
class SolveState:
    """优化求解状态（提取Gurobi模型的关键信息）"""
    
    # 决策变量值
    decision_vars: Dict[str, np.ndarray]
    # 目标函数值
    objective_value: float
    
    # 约束对偶乘子（影子价格）
    constraint_duals: Dict[str, np.ndarray]
    
    # 约束松弛量
    constraint_slacks: Dict[str, np.ndarray]
    
    # 约束紧绷状态（布尔数组）
    constraint_binding: Dict[str, np.ndarray]
    
    # 求解状态
    status: str
    
    # 输入数据（用于追溯）
    boundary_conditions: Dict

@dataclass
class ConstraintSensitivity:
    """单个约束的敏感性分析结果"""
    
    constraint_name: str
    
    # 对偶乘子变化
    dual_max_change: float
    dual_mean_change: float
    dual_change_series: np.ndarray
    
    # 活跃集变化
    binding_change: int  # 紧绷时段数变化
    newly_active_periods: List[int]  # 预测场景额外紧绷的时段
    newly_inactive_periods: List[int]  # 真实场景才紧绷的时段
    
    # 松弛量变化
    slack_max_change_ratio: float
    slack_mean_change_ratio: float
    
    # 敏感性评分（0-1，越大越敏感）
    sensitivity_score: float
    
    # 诊断和建议
    diagnosis: str
    recommendation: str
    priority: str  # 'HIGH', 'MEDIUM', 'LOW'

@dataclass
class AttributionResult:
    """完整的归因分析结果"""
    
    # 输入误差
    forecast_errors: Dict[str, Dict]
    
    # 求解状态对比
    state_predicted: SolveState
    state_actual: SolveState
    
    # 约束敏感性排名
    constraint_sensitivities: List[ConstraintSensitivity]
    
    # 决策变化归因
    decision_attribution: Dict
    
    # 目标函数分解
    objective_breakdown: Dict
    
    # 改进建议
    improvement_suggestions: List[Dict]
    
    # 汇总指标
    summary: Dict
  
  
# 第二部分：状态提取器
  
class GurobiStateExtractor:
    """从Gurobi模型中提取求解状态（支持MIP）"""
    
    @staticmethod
    def extract_state(model: Any,
                      boundary_conditions: Dict) -> SolveState:
        """
        提取求解状态
        对MIP模型自动执行Fix-and-Solve获取对偶乘子
        """
        
        if isinstance(model, dict):
            model = model.get("_model")
            if model is None:
                raise ValueError("结果字典中缺少 `_model`，无法提取Gurobi状态")

        if model.Status != GRB.OPTIMAL:
            raise ValueError(f"模型未达到最优解，状态码: {model.Status}")
        
        # 判断是否为MIP
        is_mip = model.IsMIP
        
        if is_mip:
            # MIP模型：固定整数变量后重新求解LP获取对偶乘子
            lp_model = GurobiStateExtractor._build_fixed_lp(model)
        else:
            lp_model = model
        
        # 提取决策变量
        decision_vars = GurobiStateExtractor._extract_decision_vars(model)
        
        # 从LP中提取对偶信息
        constraint_duals, constraint_slacks, constraint_binding = \
            GurobiStateExtractor._extract_dual_info(lp_model)
        
        # 清理临时LP模型
        if is_mip:
            lp_model.dispose()
        
        return SolveState(
            decision_vars=decision_vars,
            objective_value=model.ObjVal,
            constraint_duals=constraint_duals,
            constraint_slacks=constraint_slacks,
            constraint_binding=constraint_binding,
            status='optimal',
            boundary_conditions=boundary_conditions
        )
    
    @staticmethod
    def _build_fixed_lp(mip_model: gp.Model) -> gp.Model:
        """
        构建固定整数变量后的LP模型
        
        Step 1: 复制MIP模型
        Step 2: 将所有整数/二进制变量固定为MIP最优值
        Step 3: 将变量类型改为连续型
        Step 4: 求解LP
        """
        
        # 复制模型（不影响原始MIP模型）
        lp_model = mip_model.copy()
        lp_model.setParam('OutputFlag', 0)  # 静默求解
        
        # 遍历所有变量
        for var in lp_model.getVars():
            original_var = mip_model.getVarByName(var.VarName)
            
            if var.VType in (GRB.BINARY, GRB.INTEGER):
                # 获取MIP最优值
                mip_value = original_var.X
                
                # 固定变量：将上下界都设为MIP最优值
                var.LB = mip_value
                var.UB = mip_value
                
                # 将变量类型改为连续型（使LP可以提取对偶）
                var.VType = GRB.CONTINUOUS
        
        # 更新模型
        lp_model.update()
        
        # 求解固定后的LP
        lp_model.optimize()
        
        if lp_model.Status != GRB.OPTIMAL:
            raise ValueError(
                f"Fix-and-Solve LP求解失败，状态码: {lp_model.Status}。"
                f"可能原因：MIP最优解在LP松弛下不可行（数值精度问题）"
            )
        
        return lp_model
    
    @staticmethod
    def _extract_decision_vars(model: gp.Model) -> Dict[str, np.ndarray]:
        """从MIP模型中提取决策变量值"""
        
        decision_vars = {}
        
        for var in model.getVars():
            var_name = var.VarName
            # 解析变量名：dispatch[0] → base_name='dispatch', index=0
            if '[' in var_name:
                base_name = var_name.split('[')[0]
            else:
                base_name = var_name
            
            if base_name not in decision_vars:
                decision_vars[base_name] = []
            decision_vars[base_name].append(var.X)
        
        # 转为numpy数组
        for key in decision_vars:
            decision_vars[key] = np.array(decision_vars[key])
        
        return decision_vars
    
    @staticmethod
    def _extract_dual_info(lp_model: gp.Model) -> Tuple[Dict, Dict, Dict]:
        """从LP模型中提取对偶乘子、松弛量、紧绷状态"""
        
        constraint_duals = {}
        constraint_slacks = {}
        constraint_binding = {}
        
        for constr in lp_model.getConstrs():
            constr_name = constr.ConstrName
            
            # 解析约束名：energy_balance[0] → base_name='energy_balance'
            if '[' in constr_name:
                base_name = constr_name.split('[')[0]
            else:
                base_name = constr_name
            
            if base_name not in constraint_duals:
                constraint_duals[base_name] = []
                constraint_slacks[base_name] = []
                constraint_binding[base_name] = []
            
            # 对偶乘子：带有PWL/SOS等结构时，部分约束可能无法提供Pi
            try:
                dual_value = constr.Pi
            except AttributeError:
                dual_value = np.nan
            constraint_duals[base_name].append(dual_value)
            
            # 松弛量
            try:
                slack_value = constr.Slack
            except AttributeError:
                slack_value = np.nan
            constraint_slacks[base_name].append(slack_value)
            
            # 是否紧绷
            constraint_binding[base_name].append(
                (not np.isnan(slack_value)) and abs(slack_value) < 1e-4
            )
        
        # 转为numpy数组
        for key in constraint_duals:
            constraint_duals[key] = np.array(constraint_duals[key])
            constraint_slacks[key] = np.array(constraint_slacks[key])
            constraint_binding[key] = np.array(constraint_binding[key])
        
        return constraint_duals, constraint_slacks, constraint_binding
        
        
# 第三部分：约束敏感性分析器
        
class ConstraintSensitivityAnalyzer:
    """约束敏感性分析器"""
    
    def __init__(self, tight_threshold: float = 1e-4):
        self.tight_threshold = tight_threshold
    def analyze_constraint(self,
                          constraint_name: str,
                          state_pred: SolveState,
                          state_true: SolveState) -> ConstraintSensitivity:
        """
        分析单个约束的敏感性
        
        Args:
            constraint_name: 约束名称
            state_pred: 预测值输入的求解状态
            state_true: 真实值输入的求解状态
        
        Returns:
            ConstraintSensitivity: 该约束的敏感性分析结果
        """
        
        # 提取对偶乘子
        dual_pred = state_pred.constraint_duals.get(constraint_name, np.array([]))
        dual_true = state_true.constraint_duals.get(constraint_name, np.array([]))
        
        if len(dual_pred) == 0 or len(dual_true) == 0:
            return self._empty_sensitivity(constraint_name)
        
        # 对偶变化
        dual_change = dual_true - dual_pred
        dual_max_change = np.max(np.abs(dual_change))
        dual_mean_change = np.mean(np.abs(dual_change))
        
        # 活跃集分析
        binding_pred = state_pred.constraint_binding[constraint_name]
        binding_true = state_true.constraint_binding[constraint_name]
        
        binding_count_pred = np.sum(binding_pred)
        binding_count_true = np.sum(binding_true)
        binding_change = int(binding_count_pred - binding_count_true)
        
        # 找出活跃集变化的时段
        newly_active = np.where(binding_pred & ~binding_true)[0].tolist()
        newly_inactive = np.where(~binding_pred & binding_true)[0].tolist()
        
        # 松弛量变化
        slack_pred = state_pred.constraint_slacks[constraint_name]
        slack_true = state_true.constraint_slacks[constraint_name]
        slack_change_ratio = (slack_true - slack_pred) / (np.abs(slack_pred) + 1e-6)
        
        slack_max_change_ratio = np.max(np.abs(slack_change_ratio))
        slack_mean_change_ratio = np.mean(np.abs(slack_change_ratio))
        
        # 计算敏感性评分（综合指标）
        sensitivity_score = self._compute_sensitivity_score(
            dual_max_change, dual_mean_change,
            binding_change, slack_max_change_ratio
        )
        
        # 生成诊断和建议
        diagnosis, recommendation, priority = self._generate_diagnosis(
            constraint_name, sensitivity_score, dual_max_change,
            binding_change, newly_active, newly_inactive
        )
        
        return ConstraintSensitivity(
            constraint_name=constraint_name,
            dual_max_change=dual_max_change,
            dual_mean_change=dual_mean_change,
            dual_change_series=dual_change,
            binding_change=binding_change,
            newly_active_periods=newly_active,
            newly_inactive_periods=newly_inactive,
            slack_max_change_ratio=slack_max_change_ratio,
            slack_mean_change_ratio=slack_mean_change_ratio,
            sensitivity_score=sensitivity_score,
            diagnosis=diagnosis,
            recommendation=recommendation,
            priority=priority
        )
    
    def _compute_sensitivity_score(self,dual_max: float,
                                   dual_mean: float,
                                   binding_change: int,
                                   slack_change: float) -> float:
        """计算综合敏感性评分（0-1）"""
        
        # 归一化各指标
        dual_score = min(dual_max / 100.0, 1.0) * 0.4
        binding_score = min(abs(binding_change) / 5.0, 1.0) * 0.3
        slack_score = min(slack_change, 1.0) * 0.3
        
        return dual_score + binding_score + slack_score
    
    def _generate_diagnosis(self,
                           constraint_name: str,
                           score: float,
                           dual_change: float,
                           binding_change: int,
                           newly_active: List[int],
                           newly_inactive: List[int]) -> Tuple[str, str, str]:
        """生成诊断和建议"""
        
        diagnosis_parts = []
        recommendations = []
        
        # 对偶变化诊断
        if dual_change > 50:
            diagnosis_parts.append(
                f"对偶乘子最大变化{dual_change:.1f}，说明预测误差显著改变了该约束的边际价值"
            )
        
        # 活跃集变化诊断
        if binding_change > 0:
            diagnosis_parts.append(
                f"预测场景比真实场景多{binding_change}个时段紧绷"
            )
            if newly_active:
                diagnosis_parts.append(f"额外紧绷时段: {newly_active}")
            recommendations.append("约束设置可能过紧，建议适当放松")
        elif binding_change < 0:
            diagnosis_parts.append(
                f"真实场景比预测场景多{abs(binding_change)}个时段紧绷"
            )
            recommendations.append("预测误差掩盖了约束的必要性，建议增加安全裕量")
        
        # 优先级判断
        if score > 0.7:
            priority = 'HIGH'
            recommendations.append("高优先级改进项")
        elif score > 0.4:
            priority = 'MEDIUM'
        else:
            priority = 'LOW'
        
        diagnosis = '; '.join(diagnosis_parts) if diagnosis_parts else "敏感性较低"
        recommendation = '; '.join(recommendations) if recommendations else "暂无改进建议"
        
        return diagnosis, recommendation, priority
    
    def _empty_sensitivity(self, constraint_name: str) -> ConstraintSensitivity:
        """返回空的敏感性结果"""
        return ConstraintSensitivity(
            constraint_name=constraint_name,
            dual_max_change=0.0,
            dual_mean_change=0.0,
            dual_change_series=np.array([]),
            binding_change=0,
            newly_active_periods=[],
            newly_inactive_periods=[],
            slack_max_change_ratio=0.0,
            slack_mean_change_ratio=0.0,
            sensitivity_score=0.0,
            diagnosis="约束不存在或无数据",
            recommendation="无",
            priority='LOW'
        )
       
       
# 第四部分：策略模型归因分析器

class StrategyModelAttributor:
    """策略模型归因分析器（主类）"""
    
    def __init__(self, solve_function):
        """
        Args:
            solve_function: 策略求解函数，签名为 solve_generator_bidding_strategy(boundary_conditions)
                返回已求解的Gurobi模型
        """
        self.solve_function = solve_function
        self.extractor = GurobiStateExtractor()
        self.sensitivity_analyzer = ConstraintSensitivityAnalyzer()
    
    def attribute(self,
                  predicted_conditions: Dict,
                  actual_conditions: Dict) -> AttributionResult:
        """
        执行归因分析
        
        Args:
            predicted_conditions: 预测值边界条件
            actual_conditions: 真实值边界条件
        
        Returns:
            AttributionResult: 完整的归因分析结果
        """
        
        print("=" * 60)
        print("开始归因分析...")
        print("=" * 60)
        
        # 步骤1：双路求解
        print("\n[1/5] 双路求解中...")
        model_pred = self.solve_function(predicted_conditions)
        model_true = self.solve_function(actual_conditions)
        
        state_pred = self.extractor.extract_state(model_pred, predicted_conditions)
        state_true = self.extractor.extract_state(model_true, actual_conditions)
        
        print(f"  预测场景目标值: {state_pred.objective_value:.2f}")
        print(f"  真实场景目标值: {state_true.objective_value:.2f}")
        print(f"  目标值差异: {state_true.objective_value - state_pred.objective_value:.2f}")
        
        # 步骤2：计算预测误差
        print("\n[2/5] 计算预测误差...")
        forecast_errors = self._compute_forecast_errors(
            predicted_conditions, actual_conditions
        )
        
        # 步骤3：约束敏感性分析
        print("\n[3/5] 约束敏感性分析...")
        constraint_sensitivities = self._analyze_all_constraints(
            state_pred, state_true
        )
        
        # 步骤4：决策变化归因
        print("\n[4/5] 决策变化归因...")
        decision_attribution = self._attribute_decision_changes(
            state_pred, state_true, constraint_sensitivities
        )
        
        # 步骤5：生成改进建议
        print("\n[5/5] 生成改进建议...")
        improvement_suggestions = self._generate_improvements(
            constraint_sensitivities, forecast_errors
        )
        
        # 目标函数分解
        objective_breakdown = self._breakdown_objective(state_pred, state_true)
        
        # 汇总
        summary = self._create_summary(
            state_pred, state_true, constraint_sensitivities, forecast_errors
        )
        
        print("\n归因分析完成！")
        return AttributionResult(
            forecast_errors=forecast_errors,
            state_predicted=state_pred,
            state_actual=state_true,
            constraint_sensitivities=constraint_sensitivities,
            decision_attribution=decision_attribution,
            objective_breakdown=objective_breakdown,
            improvement_suggestions=improvement_suggestions,
            summary=summary
        )
        
    def _compute_forecast_errors(self,
                                 pred_cond: Dict,
                                 true_cond: Dict) -> Dict[str, Dict]:
        """
        计算预测误差统计
        
        Args:
            pred_cond: 预测值边界条件
            true_cond: 真实值边界条件
        
        Returns:
            Dict: 各变量的预测误差统计
        """
        
        errors = {}

        def _is_numeric_scalar(x: Any) -> bool:
            return isinstance(x, (int, float, np.integer, np.floating)) and not isinstance(x, bool)

        def _flatten_numeric_leaves(obj: Any, prefix: str = "") -> Dict[str, np.ndarray]:
            """
            递归展开嵌套结构，仅保留“可转为数值数组/标量”的叶子节点。
            返回: 路径 -> numpy数组
            """
            out: Dict[str, np.ndarray] = {}

            if isinstance(obj, dict):
                for k, v in obj.items():
                    next_prefix = f"{prefix}.{k}" if prefix else str(k)
                    out.update(_flatten_numeric_leaves(v, next_prefix))
                return out

            if _is_numeric_scalar(obj):
                out[prefix] = np.array([float(obj)], dtype=float)
                return out

            if isinstance(obj, (list, tuple, np.ndarray)):
                arr = np.array(obj)
                # 纯数值数组可直接作为叶子
                if arr.dtype != object:
                    try:
                        out[prefix] = arr.astype(float)
                        return out
                    except Exception:
                        pass
                # 否则继续递归（如 list[dict]）
                for i, v in enumerate(obj):
                    next_prefix = f"{prefix}[{i}]"
                    out.update(_flatten_numeric_leaves(v, next_prefix))
                return out

            # 非数值类型（字符串、None等）忽略
            return out

        pred_flat = _flatten_numeric_leaves(pred_cond)
        true_flat = _flatten_numeric_leaves(true_cond)

        common_keys = sorted(set(pred_flat.keys()) & set(true_flat.keys()))
        if not common_keys:
            print("  警告: 未找到可比较的数值字段")
            return errors

        for key in common_keys:
            pred_val = np.array(pred_flat[key], dtype=float)
            true_val = np.array(true_flat[key], dtype=float)

            # 确保维度一致
            if pred_val.shape != true_val.shape:
                print(f"  警告: {key} 的预测值和真实值维度不一致，跳过")
                continue

            # 计算误差
            error = pred_val - true_val
            abs_error = np.abs(error)
            rel_error = error / (np.abs(true_val) + 1e-6)

            errors[key] = {
                'mae': float(np.mean(abs_error)),
                'rmse': float(np.sqrt(np.mean(error ** 2))),
                'mape': float(np.mean(np.abs(rel_error)) * 100),
                'bias': float(np.mean(error)),
                'max_error': float(np.max(abs_error)),
                'std': float(np.std(error)),
                'error_series': np.atleast_1d(error).tolist(),
            }
            print(
                f"  {key}: MAE={errors[key]['mae']:.2f}, "
                f"偏差={errors[key]['bias']:+.2f}, "
                f"MAPE={errors[key]['mape']:.1f}%"
            )

        return errors
    
    def _analyze_all_constraints(self,
                                 state_pred: SolveState,
                                 state_true: SolveState) -> List[ConstraintSensitivity]:
        """
        分析所有约束的敏感性
        
        Args:
            state_pred: 预测值输入的求解状态
            state_true: 真实值输入的求解状态
        
        Returns:
            List[ConstraintSensitivity]: 按敏感性评分排序的约束列表
        """
        
        # 获取所有约束名称（两个状态的并集）
        all_constraints = set(state_pred.constraint_duals.keys()) | \
                         set(state_true.constraint_duals.keys())
        
        sensitivities = []
        
        for constraint_name in sorted(all_constraints):
            # 调用约束敏感性分析器
            sensitivity = self.sensitivity_analyzer.analyze_constraint(
                constraint_name, state_pred, state_true
            )
            sensitivities.append(sensitivity)
            
            # 打印高敏感性约束
            if sensitivity.sensitivity_score > 0.3:
                print(f"  {constraint_name}: "
                      f"敏感性={sensitivity.sensitivity_score:.3f}, "
                      f"优先级={sensitivity.priority}, "
                      f"对偶变化={sensitivity.dual_max_change:.2f}")
        
        # 按敏感性评分降序排序
        sensitivities.sort(key=lambda x: x.sensitivity_score, reverse=True)
        
        return sensitivities
        
    def _attribute_decision_changes(self,
                                    state_pred: SolveState,
                                    state_true: SolveState,
                                    sensitivities: List[ConstraintSensitivity]) -> Dict:
        """
        决策变化归因
        
        核心思路：
          决策变量的变化 = Σ 各约束对偶乘子变化 × 约束对决策的影响系数
          通过对比预测/真实场景的对偶乘子，找出主导决策变化的约束
        """
        attribution = {}
        
        for var_name, val_pred in state_pred.decision_vars.items():
            if var_name not in state_true.decision_vars:
                continue
            
            val_true = state_true.decision_vars[var_name]
            decision_change = val_true - val_pred
            
            # 计算每个约束对该决策变化的解释程度
            # 方法：对偶乘子变化越大，对决策变化的解释力越强
            constraint_contributions = {}
            total_dual_change = 0.0
            
            for s in sensitivities:
                if len(s.dual_change_series) == 0:
                    continue
                
                # 对偶变化与决策变化的内积（方向一致性）
                if len(s.dual_change_series) == len(decision_change):
                    contribution = float(np.dot(
                        np.abs(s.dual_change_series),
                        np.abs(decision_change)
                    ))
                else:
                    # 时序长度不匹配时（如爬坡约束比容量约束少一个时段）
                    # 取较短的长度做对齐
                    min_len = min(len(s.dual_change_series), len(decision_change))
                    contribution = float(np.dot(
                        np.abs(s.dual_change_series[:min_len]),
                        np.abs(decision_change[:min_len])
                    ))
                
                constraint_contributions[s.constraint_name] = contribution
                total_dual_change += contribution
            
            # 归一化为贡献占比
            if total_dual_change > 1e-6:
                contribution_ratios = {
                    k: v / total_dual_change
                    for k, v in constraint_contributions.items()
                }
            else:
                contribution_ratios = {
                    k: 0.0 for k in constraint_contributions
                }
            
            # 找出主导约束
            dominant_constraint = max(
                contribution_ratios.items(),
                key=lambda x: x[1]
            ) if contribution_ratios else ('unknown', 0.0)
            
            attribution[var_name] = {
                # 决策变化的基本统计
                'max_change': float(np.max(np.abs(decision_change))),
                'mean_change': float(np.mean(np.abs(decision_change))),
                'change_series': decision_change.tolist(),
                
                # 约束贡献分解
                'constraint_contributions': contribution_ratios,
                
                # 主导约束
                'dominant_constraint': dominant_constraint[0],
                'dominant_contribution_ratio': dominant_constraint[1],
            }
        
        return attribution
    
    def _generate_improvements(self,
                               sensitivities: List[ConstraintSensitivity],
                               forecast_errors: Dict) -> List[Dict]:
        """
        基于约束敏感性和预测误差，生成策略模型改进建议
        
        核心逻辑：
          1. 找出高敏感性约束
          2. 结合预测误差的方向和大小
          3. 判断约束是过紧还是过松
          4. 给出具体的改进方向
        """
        suggestions = []
        
        for s in sensitivities:
            
            if s.sensitivity_score < 0.3:
                # 敏感性低，跳过
                continue
            
            suggestion = {
                'constraint': s.constraint_name,
                'priority': s.priority,
                'sensitivity_score': round(s.sensitivity_score, 3),
                'evidence': {},
                'actions': [],
            }
            
            # ── 证据1：约束活跃集变化 ──────────────────────────────
            if s.binding_change > 0:
                # 预测场景比真实场景更多时段紧绷
                # → 预测误差使约束"误触发"
                # → 约束可能过紧，或需要引入预测误差裕量
                suggestion['evidence']['active_set'] = (
                    f"预测场景额外紧绷{s.binding_change}个时段"
                    f"（时段{s.newly_active_periods}），"
                    f"说明预测误差导致约束过早触发"
                )
                suggestion['actions'].append({
                    'type': 'relax_constraint',
                    'description': (
                        f"适当放松{s.constraint_name}的约束边界，"
                        f"为预测误差留出裕量"
                    ),
                    'direction': '放松',
                })
                
            elif s.binding_change < 0:
                # 真实场景比预测场景更多时段紧绷
                # → 预测误差掩盖了约束的必要性
                # → 需要在约束中引入保守裕量
                suggestion['evidence']['active_set'] = (
                    f"真实场景额外紧绷{abs(s.binding_change)}个时段"
                    f"（时段{s.newly_inactive_periods}），"
                    f"说明预测误差掩盖了约束的必要性"
                )
                suggestion['actions'].append({
                    'type': 'add_safety_margin',
                    'description': (
                        f"在{s.constraint_name}中增加安全裕量，"
                        f"防止预测误差导致约束被忽视"
                    ),
                    'direction': '收紧',
                })
            
            # ── 证据2：对偶乘子变化 ──────────────────────────────
            if s.dual_max_change > 50:
                suggestion['evidence']['dual_change'] = (
                    f"对偶乘子最大变化{s.dual_max_change:.1f}，"
                    f"均值变化{s.dual_mean_change:.1f}，"
                    f"说明预测误差显著改变了该约束的边际价值"
                )
                suggestion['actions'].append({
                    'type': 'robust_objective',
                    'description': (
                        f"在目标函数中引入与{s.constraint_name}相关的"
                        f"鲁棒性惩罚项，降低对预测误差的敏感性"
                    ),
                    'direction': '目标函数改进',
                })
            
            # ── 证据3：结合预测误差方向 ──────────────────────────────
            # 找出与该约束最相关的预测误差来源
            related_error = self._find_related_forecast_error(
                s, forecast_errors
            )
            if related_error:
                error_key, error_info = related_error
                suggestion['evidence']['forecast_error'] = (
                    f"相关预测误差：{error_key}，"
                    f"偏差={error_info['bias']:+.2f}，"
                    f"MAE={error_info['mae']:.2f}"
                )
                
                # 根据误差方向细化建议
                if error_info['bias'] > 0:
                    suggestion['actions'].append({
                        'type': 'asymmetric_adjustment',
                        'description': (
                            f"{error_key}存在系统性高估（偏差{error_info['bias']:+.2f}），"
                            f"建议在{s.constraint_name}中引入非对称裕量，"
                            f"对高估方向留出更多缓冲"
                        ),
                        'direction': '非对称约束',
                    })
                elif error_info['bias'] < 0:
                    suggestion['actions'].append({
                        'type': 'asymmetric_adjustment',
                        'description': (
                            f"{error_key}存在系统性低估（偏差{error_info['bias']:+.2f}），"
                            f"建议在{s.constraint_name}中引入非对称裕量，"
                            f"对低估方向留出更多缓冲"
                        ),
                        'direction': '非对称约束',
                    })
            
            suggestions.append(suggestion)
        
        # 按优先级排序
        priority_order = {'HIGH': 0, 'MEDIUM': 1, 'LOW': 2}
        suggestions.sort(key=lambda x: priority_order.get(x['priority'], 3))
        
        return suggestions
    
    def _find_related_forecast_error(self,
                                     sensitivity: ConstraintSensitivity,
                                     forecast_errors: Dict) -> Optional[Tuple]:
        """
        找出与某个约束最相关的预测误差来源
        
        思路：
          对偶乘子变化序列与预测误差序列做相关性分析
          相关性最高的预测变量就是该约束的主要误差来源
        """
        if len(sensitivity.dual_change_series) == 0:
            return None
        
        best_corr = 0.0
        best_error = None
        
        for error_key, error_info in forecast_errors.items():
            error_series = np.array(error_info['error_series'])
            dual_change = sensitivity.dual_change_series
            
            # 对齐长度
            min_len = min(len(error_series), len(dual_change))
            if min_len < 3:
                continue
            
            # 计算相关系数
            corr = np.corrcoef(
                error_series[:min_len],
                dual_change[:min_len]
            )[0, 1]
            
            if np.isnan(corr):
                continue
            
            if abs(corr) > abs(best_corr):
                best_corr = corr
                best_error = (error_key, error_info)
        
        # 相关性阈值：>0.4才认为有关联
        if abs(best_corr) > 0.4 and best_error is not None:
            return best_error
        
        return None
    
    def _create_summary(self,
                        state_pred: SolveState,
                        state_true: SolveState,
                        sensitivities: List[ConstraintSensitivity],
                        forecast_errors: Dict) -> Dict:
        """生成归因汇总"""
        
        # 目标值差异
        obj_diff = state_true.objective_value - state_pred.objective_value
        
        # 高敏感性约束
        high_sensitivity = [
            s for s in sensitivities if s.priority == 'HIGH'
        ]
        medium_sensitivity = [
            s for s in sensitivities if s.priority == 'MEDIUM'
        ]
        
        # 最敏感的约束
        top_constraint = sensitivities[0] if sensitivities else None
        
        # 预测误差最大的变量
        worst_forecast = max(
            forecast_errors.items(),
            key=lambda x: x[1]['mae']
        ) if forecast_errors else None
        
        # 约束活跃集总体变化
        total_binding_change = sum(
            abs(s.binding_change) for s in sensitivities
        )
        
        return {
            # 目标值对比
            'objective_pred': round(state_pred.objective_value, 2),
            'objective_true': round(state_true.objective_value, 2),
            'objective_diff': round(obj_diff, 2),
            'objective_diff_pct': round(obj_diff / (abs(state_pred.objective_value) + 1e-6) * 100, 2),
            
            # 约束敏感性汇总
            'n_high_sensitivity_constraints': len(high_sensitivity),
            'n_medium_sensitivity_constraints': len(medium_sensitivity),
            'top_sensitive_constraint': top_constraint.constraint_name if top_constraint else None,
            'top_sensitivity_score': round(top_constraint.sensitivity_score, 3) if top_constraint else 0,
            'total_binding_change': total_binding_change,
            
            # 预测误差汇总
            'worst_forecast_variable': worst_forecast[0] if worst_forecast else None,
            'worst_forecast_mae': round(worst_forecast[1]['mae'], 2) if worst_forecast else 0,
            
            # 总体诊断
            'overall_diagnosis': self._overall_diagnosis(
                high_sensitivity, obj_diff, forecast_errors
            ),
        }
    
    def _overall_diagnosis(self,
                           high_sensitivity: List[ConstraintSensitivity],
                           obj_diff: float,
                           forecast_errors: Dict) -> str:
        """生成总体诊断结论"""
        
        parts = []
        
        if abs(obj_diff) < 1e-3:
            parts.append("策略模型对预测误差鲁棒性良好，目标值几乎不受影响")
            return '；'.join(parts)
        
        if high_sensitivity:
            constraint_names = [s.constraint_name for s in high_sensitivity[:3]]
            parts.append(
                f"高敏感性约束：{constraint_names}，"
                f"这些约束在预测误差下显著影响了决策"
            )
        
        if forecast_errors:
            max_bias_key = max(
                forecast_errors.items(),
                key=lambda x: abs(x[1]['bias'])
            )
            parts.append(
                f"{max_bias_key[0]}存在最大系统性偏差"
                f"（{max_bias_key[1]['bias']:+.2f}），"
                f"是约束敏感性的主要触发来源"
            )
        
        return '；'.join(parts) if parts else "需要进一步分析"
    
    def _breakdown_objective(self,
                             state_pred: SolveState,
                             state_true: SolveState) -> Dict:
        """
        目标函数分解对比
        
        注意：具体分解项依赖于策略模型的目标函数结构
        这里通过决策变量的变化来间接推断各项贡献
        """
        breakdown = {}
        
        for var_name in state_pred.decision_vars:
            if var_name not in state_true.decision_vars:
                continue
            
            val_pred = state_pred.decision_vars[var_name]
            val_true = state_true.decision_vars[var_name]
            
            breakdown[var_name] = {
                'mean_pred': float(np.mean(val_pred)),
                'mean_true': float(np.mean(val_true)),
                'total_pred': float(np.sum(val_pred)),
                'total_true': float(np.sum(val_true)),
                'total_change': float(np.sum(val_true) - np.sum(val_pred)),
                'change_pct': float(
                    (np.sum(val_true) - np.sum(val_pred)) /
                    (abs(np.sum(val_pred)) + 1e-6) * 100
                ),
            }
        
        return breakdown
    
    def print_report(self, result: AttributionResult) -> None:
        """打印归因分析报告"""
        
        print("\n" + "=" * 60)
        print("归因分析报告")
        print("=" * 60)
        
        # 汇总
        s = result.summary
        print(f"\n【目标值对比】")
        print(f"  预测场景: {s['objective_pred']:,.2f}")
        print(f"  真实场景: {s['objective_true']:,.2f}")
        print(f"  差异: {s['objective_diff']:+,.2f} ({s['objective_diff_pct']:+.1f}%)")
        
        # 预测误差
        print(f"\n【预测误差统计】")
        for key, err in result.forecast_errors.items():
            print(f"  {key}: MAE={err['mae']:.2f}, "
                  f"偏差={err['bias']:+.2f}, "
                  f"MAPE={err['mape']:.1f}%")
        
        # 约束敏感性
        print(f"\n【约束敏感性排名（Top 5）】")
        for i, sens in enumerate(result.constraint_sensitivities[:5]):
            print(f"\n  [{i+1}] {sens.constraint_name}")
            print(f"      敏感性评分: {sens.sensitivity_score:.3f} | 优先级: {sens.priority}")
            print(f"      对偶变化: 最大={sens.dual_max_change:.2f}, 均值={sens.dual_mean_change:.2f}")
            print(f"      活跃集变化: {sens.binding_change:+d} 个时段")
            if sens.newly_active_periods:
                print(f"      预测场景额外紧绷时段: {sens.newly_active_periods}")
            if sens.newly_inactive_periods:
                print(f"      真实场景额外紧绷时段: {sens.newly_inactive_periods}")
            print(f"      诊断: {sens.diagnosis}")
        
        # 决策变化归因
        print(f"\n【决策变化归因】")
        for var_name, attr in result.decision_attribution.items():
            print(f"\n  {var_name}:")
            print(f"    最大变化: {attr['max_change']:.2f}, "
                  f"均值变化: {attr['mean_change']:.2f}")
            print(f"    主导约束: {attr['dominant_constraint']} "
                  f"（贡献{attr['dominant_contribution_ratio']*100:.1f}%）")
        
        # 改进建议
        print(f"\n【改进建议】")
        priority_icons = {'HIGH': '🔴', 'MEDIUM': '🟡', 'LOW': '🟢'}
        for i, sug in enumerate(result.improvement_suggestions):
            icon = priority_icons.get(sug['priority'], '⚪')
            print(f"\n  {icon} [{sug['priority']}] {sug['constraint']}"
                  f"（敏感性={sug['sensitivity_score']:.3f}）")
            
            for evidence_key, evidence_val in sug['evidence'].items():
                print(f"    证据: {evidence_val}")
            
            for action in sug['actions']:
                print(f"    → [{action['direction']}] {action['description']}")
        
        # 总体诊断
        print(f"\n【总体诊断】")
        print(f"  {s['overall_diagnosis']}")
        print("\n" + "=" * 60)
        
class BatchAttributor:
    """
    批量归因分析器
    对多个历史时段做归因，统计约束敏感性的规律
    """
    
    def __init__(self, solve_function):
        self.attributor = StrategyModelAttributor(solve_function)
    
    def run_batch(self,
                  history: List[Tuple[Dict, Dict]],
                  period_ids: Optional[List[str]] = None) -> pd.DataFrame:
        """
        批量归因
        
        Args:
            history: [(predicted_conditions, actual_conditions), ...]
            period_ids: 时段标识列表
        
        Returns:
            pd.DataFrame: 汇总结果
        """
        if period_ids is None:
            period_ids = [f"period_{i}" for i in range(len(history))]
        
        rows = []
        all_results = []
        
        for pid, (pred, true) in zip(period_ids, history):
            print(f"\n{'='*40}")
            print(f"处理时段: {pid}")
            
            try:
                result = self.attributor.attribute(pred, true)
                all_results.append(result)
                
                # 构造汇总行
                row = {'period': pid}
                row.update(result.summary)
                
                # 展开Top3约束的敏感性
                for i, sens in enumerate(result.constraint_sensitivities[:3]):
                    row[f'top{i+1}_constraint'] = sens.constraint_name
                    row[f'top{i+1}_sensitivity'] = sens.sensitivity_score
                    row[f'top{i+1}_binding_change'] = sens.binding_change
                    row[f'top{i+1}_dual_max_change'] = sens.dual_max_change
                
                rows.append(row)
                
            except Exception as e:
                print(f"  时段 {pid} 归因失败: {e}")
                rows.append({'period': pid, 'error': str(e)})
        
        df = pd.DataFrame(rows)
        
        # 打印批量统计
        self._print_batch_summary(df, all_results)
        
        return df
    
    def _print_batch_summary(self,
                             df: pd.DataFrame,
                             results: List[AttributionResult]) -> None:
        """打印批量归因的统计规律"""
        
        print("\n" + "=" * 60)
        print("批量归因统计汇总")
        print("=" * 60)
        
        # 统计各约束的高频敏感性
        constraint_freq = {}
        for result in results:
            for sens in result.constraint_sensitivities:
                if sens.priority in ('HIGH', 'MEDIUM'):
                    name = sens.constraint_name
                    if name not in constraint_freq:
                        constraint_freq[name] = {
                            'count': 0,
                            'avg_score': [],
                            'avg_dual_change': [],
                            'total_binding_change': 0,
                        }
                    constraint_freq[name]['count'] += 1
                    constraint_freq[name]['avg_score'].append(sens.sensitivity_score)
                    constraint_freq[name]['avg_dual_change'].append(sens.dual_max_change)
                    constraint_freq[name]['total_binding_change'] += abs(sens.binding_change)
        
        # 按出现频率排序
        sorted_constraints = sorted(
            constraint_freq.items(),
            key=lambda x: x[1]['count'],
            reverse=True
        )
        
        print(f"\n【跨时段高频敏感约束】（共{len(results)}个时段）")
        for name, stats in sorted_constraints[:5]:
            freq_pct = stats['count'] / len(results) * 100
            avg_score = np.mean(stats['avg_score'])
            avg_dual = np.mean(stats['avg_dual_change'])
            print(f"\n  {name}:")
            print(f"    出现频率: {stats['count']}/{len(results)} ({freq_pct:.1f}%)")
            print(f"    平均敏感性: {avg_score:.3f}")
            print(f"    平均对偶变化: {avg_dual:.2f}")
            print(f"    累计活跃集变化: {stats['total_binding_change']} 时段")
        
        # 目标值差异统计
        if 'objective_diff' in df.columns:
            print(f"\n【目标值差异统计】")
            print(f"  均值: {df['objective_diff'].mean():+.2f}")
            print(f"  标准差: {df['objective_diff'].std():.2f}")
            print(f"  最大: {df['objective_diff'].max():+.2f}")
            print(f"  最小: {df['objective_diff'].min():+.2f}")

# ============================================================
# 使用示例
# ============================================================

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
    mdt: int,):
    rows = _xlsx_sheet_rows(xlsx_path, "PU and Scheduled Loads")
    selected = {}
    for row in rows:
        duid = row.get("DUID")
        if row.get("Participant") != "AGL Macquarie Pty Limited" or duid not in duids:
            continue

        q_max = float(row["Max Cap generation (MW)"])
        reg_cap = float(row["Reg Cap generation (MW)"])
        roc_per_30min = float(row["Max ROC/Min generation"])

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
                "max_roc_per_30min_mw": roc_per_30min,
            },
            "Q_E_max": q_max,
            "Q_E_min": q_min_ratio * q_max,
            "R_up": roc_per_30min / 5.0,
            "R_dn": roc_per_30min / 5.0,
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
        return {
            k: _to_json_serializable(v)
            for k, v in obj.items()
            if not k.startswith("_")
        }
    if isinstance(obj, (list, tuple)):
        return [_to_json_serializable(v) for v in obj]
    return obj

if __name__ == "__main__":

    
    # 单次归因
    attributor = StrategyModelAttributor(solve_joint_bidding_strategy)
    
    parser = argparse.ArgumentParser()
    parser.add_argument("--data_tag", type=str, default="20260102")
    args = parser.parse_args()
    data_tag = args.data_tag
    
    price_path = _workspace.resolve_path('code/data/market_data/ANEM/PRICE/202601forcast.csv')
    registration_path = _workspace.resolve_path('code/data/market_data/ANEM/NEM Registration and Exemption List_new.xlsx')
    results_dir = _workspace.resolve_path('code/attribution/results/ANEM/thermal/legacy_strategies/results_forcast')
    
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
        "mut": 48,
        "mdt": 96,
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

    head = 288 * (int(data_tag[6:8]) - 1)
    tail = 288 * int(data_tag[6:8])
    predicted_conditions = {
        "P_E_hat": df["RRP_forcast"][head:tail].values,
        "P_AS_hat": df[[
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
        ]][head:tail].values,
        "unit_params": unit_params,
        "P_MPC": 16600.0,
        "P_MFP": -1000.0,
    }
    
    actual_conditions ={
        "P_E_hat": df["RRP"][head:tail].values,
        "P_AS_hat": df[[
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
        ]][head:tail].values,
        "unit_params": unit_params,
        "P_MPC": 16600.0,
        "P_MFP": -1000.0,
    }
    
    result = attributor.attribute(predicted_conditions, actual_conditions)
    ts   = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = Path(__file__).resolve().parent / "attribution_ner" / f"attribution_report_{ts}.md"
    report_path.parent.mkdir(parents=True, exist_ok=True)
    with _workspace.open_file(report_path, "w", encoding="utf-8") as f:
        with redirect_stdout(f):
            attributor.print_report(result)
    
    # 批量归因
    # batch_attributor = BatchAttributor(solve_generator_bidding_strategy)
    
    # history = [
    #     (predicted_conditions_day1, actual_conditions_day1),
    #     (predicted_conditions_day2, actual_conditions_day2),
    #     # ...
    # ]
    
    # df = batch_attributor.run_batch(history, period_ids=['Day1', 'Day2', ...])
    # df.to_csv('attribution_results.csv', index=False)