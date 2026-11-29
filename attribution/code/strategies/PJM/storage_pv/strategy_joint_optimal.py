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

import json
import os
Path = _workspace.WorkspacePath

import gurobipy as gp
import numpy as np
import pandas as pd
from gurobipy import GRB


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


def solve_joint_optimization(params_da, params_rt):
    """
    单模型联合优化 PJM 日前承诺与实时执行。

    目标函数直接最大化 PJM 双结算利润：
        DA LMP * 日前净注入承诺
      + RT LMP * (实时净注入 - 对应日前净注入承诺)
      - 日前弃光成本 - 实时退化成本 - 实时弃光成本

    输入参数沿用 strategy_optimal.py:
    - params_da: 日前储能、光伏、POI、价格和 alpha 参数
    - params_rt: 实时储能、光伏、POI、价格和爬坡参数
    """
    T_DA = 24
    T_RT = 48
    T_set = range(T_DA)
    Tau_set = range(T_RT)

    def t_of_tau(tau):
        return tau // 2

    P_dis_max = params_da["P_dis_max"]
    P_ch_max = params_da["P_ch_max"]
    E_max = params_da["E_max"]
    SOC_min = params_da["SOC_min"]
    SOC_max = params_da["SOC_max"]
    SOC_init_da = params_da["SOC_init"]
    eta_ch = params_da["eta_ch"]
    eta_dis = params_da["eta_dis"]

    P_PV_cap = params_da["P_PV_cap"]
    f_PV_DA = np.asarray(params_da["f_PV_DA"], dtype=float)
    c_curt_da = params_da["c_curt"]
    P_POI_max = params_da["P_POI_max"]
    P_POI_imp_max = params_da["P_POI_imp_max"]
    lambda_DA = np.asarray(params_da["lambda_DA"], dtype=float)
    dt_DA = params_da.get("dt_DA", 1.0)
    alpha = params_da["alpha"]

    SOC_init_rt = params_rt["SOC_init"]
    c_deg = params_rt["c_deg"]
    dP_ramp = params_rt["dP_ramp"]
    f_PV_RT = np.asarray(params_rt["f_PV_RT"], dtype=float)
    c_curt_rt = params_rt["c_curt"]
    lambda_RT = np.asarray(params_rt["lambda_RT"], dtype=float)
    dt_RT = params_rt.get("dt_RT", 0.5)

    if len(f_PV_DA) != T_DA:
        raise ValueError(f"f_PV_DA 长度应为 {T_DA}，实际为 {len(f_PV_DA)}")
    if len(lambda_DA) != T_DA:
        raise ValueError(f"lambda_DA 长度应为 {T_DA}，实际为 {len(lambda_DA)}")
    if len(f_PV_RT) != T_RT:
        raise ValueError(f"f_PV_RT 长度应为 {T_RT}，实际为 {len(f_PV_RT)}")
    if len(lambda_RT) != T_RT:
        raise ValueError(f"lambda_RT 长度应为 {T_RT}，实际为 {len(lambda_RT)}")

    P_PV_total_DA = f_PV_DA * P_PV_cap
    P_PV_total_RT = f_PV_RT * P_PV_cap

    model = gp.Model("Joint_DayAhead_RealTime")
    model.setParam("OutputFlag", 1)

    # ---------- 日前承诺变量 ----------
    P_dis_DA = model.addVars(T_set, lb=0.0, name="P_dis_DA")
    P_ch_DA = model.addVars(T_set, lb=0.0, name="P_ch_DA")
    SOC_DA = model.addVars(T_set, lb=SOC_min, ub=SOC_max, name="SOC_DA")
    P_PV_DA = model.addVars(T_set, lb=0.0, name="P_PV_DA")
    P_PV2B_DA = model.addVars(T_set, lb=0.0, name="P_PV2B_DA")
    P_curt_DA = model.addVars(T_set, lb=0.0, name="P_curt_DA")
    u_DA = model.addVars(T_set, vtype=GRB.BINARY, name="u_DA")

    # ---------- 实时执行变量 ----------
    P_dis_RT = model.addVars(Tau_set, lb=0.0, name="P_dis_RT")
    P_ch_RT = model.addVars(Tau_set, lb=0.0, name="P_ch_RT")
    SOC_RT = model.addVars(Tau_set, lb=SOC_min, ub=SOC_max, name="SOC_RT")
    P_PV_RT = model.addVars(Tau_set, lb=0.0, name="P_PV_RT")
    P_PV2B_RT = model.addVars(Tau_set, lb=0.0, name="P_PV2B_RT")
    P_curt_RT = model.addVars(Tau_set, lb=0.0, name="P_curt_RT")
    u_RT = model.addVars(Tau_set, vtype=GRB.BINARY, name="u_RT")

    # ---------- 日前约束 ----------
    model.addConstrs(
        (P_PV_DA[t] + P_PV2B_DA[t] + P_curt_DA[t] == P_PV_total_DA[t] for t in T_set),
        name="C_DA_PV_balance",
    )
    model.addConstrs(
        (P_PV_DA[t] + P_PV2B_DA[t] >= alpha * P_PV_total_DA[t] for t in T_set),
        name="C_DA_PV_must_offer",
    )
    model.addConstrs((P_dis_DA[t] <= u_DA[t] * P_dis_max for t in T_set), name="C_DA_dis_limit")
    model.addConstrs(
        (P_ch_DA[t] + P_PV2B_DA[t] <= (1 - u_DA[t]) * P_ch_max for t in T_set),
        name="C_DA_ch_limit",
    )
    for t in T_set:
        soc_prev = SOC_init_da if t == 0 else SOC_DA[t - 1]
        model.addConstr(
            SOC_DA[t] == soc_prev
            + (eta_ch * (P_ch_DA[t] + P_PV2B_DA[t]) - P_dis_DA[t] / eta_dis) * dt_DA / E_max,
            name=f"C_DA_SOC_dyn_{t}",
        )
    model.addConstrs(
        (P_PV_DA[t] + P_dis_DA[t] - P_ch_DA[t] <= P_POI_max for t in T_set),
        name="C_DA_POI_export",
    )
    model.addConstrs(
        (P_ch_DA[t] - P_PV_DA[t] - P_dis_DA[t] <= P_POI_imp_max for t in T_set),
        name="C_DA_POI_import",
    )

    # ---------- 实时约束 ----------
    model.addConstrs(
        (P_PV_RT[tau] + P_PV2B_RT[tau] + P_curt_RT[tau] == P_PV_total_RT[tau] for tau in Tau_set),
        name="C_RT_PV_balance",
    )
    model.addConstrs((P_dis_RT[tau] <= u_RT[tau] * P_dis_max for tau in Tau_set), name="C_RT_dis_limit")
    model.addConstrs(
        (P_ch_RT[tau] + P_PV2B_RT[tau] <= (1 - u_RT[tau]) * P_ch_max for tau in Tau_set),
        name="C_RT_ch_limit",
    )
    model.addConstrs(
        (P_dis_RT[tau] - P_dis_RT[tau - 1] <= dP_ramp for tau in Tau_set if tau >= 1),
        name="C_RT_dis_ramp_up",
    )
    model.addConstrs(
        (P_dis_RT[tau - 1] - P_dis_RT[tau] <= dP_ramp for tau in Tau_set if tau >= 1),
        name="C_RT_dis_ramp_down",
    )
    model.addConstrs(
        (P_ch_RT[tau] - P_ch_RT[tau - 1] <= dP_ramp for tau in Tau_set if tau >= 1),
        name="C_RT_ch_ramp_up",
    )
    model.addConstrs(
        (P_ch_RT[tau - 1] - P_ch_RT[tau] <= dP_ramp for tau in Tau_set if tau >= 1),
        name="C_RT_ch_ramp_down",
    )
    for tau in Tau_set:
        soc_prev = SOC_init_rt if tau == 0 else SOC_RT[tau - 1]
        model.addConstr(
            SOC_RT[tau] == soc_prev
            + (eta_ch * (P_ch_RT[tau] + P_PV2B_RT[tau]) - P_dis_RT[tau] / eta_dis) * dt_RT / E_max,
            name=f"C_RT_SOC_dyn_{tau}",
        )
    model.addConstrs(
        (P_PV_RT[tau] + P_dis_RT[tau] - P_ch_RT[tau] <= P_POI_max for tau in Tau_set),
        name="C_RT_POI_export",
    )
    model.addConstrs(
        (P_ch_RT[tau] - P_PV_RT[tau] - P_dis_RT[tau] <= P_POI_imp_max for tau in Tau_set),
        name="C_RT_POI_import",
    )

    P_net_DA = {t: P_PV_DA[t] + P_dis_DA[t] - P_ch_DA[t] for t in T_set}
    P_net_RT = {tau: P_PV_RT[tau] + P_dis_RT[tau] - P_ch_RT[tau] for tau in Tau_set}

    obj_DA_settlement = gp.quicksum(
        lambda_DA[t] * P_net_DA[t] * dt_DA - c_curt_da * P_curt_DA[t] * dt_DA
        for t in T_set
    )
    obj_RT_settlement = gp.quicksum(
        lambda_RT[tau] * (P_net_RT[tau] - P_net_DA[t_of_tau(tau)]) * dt_RT
        - (c_deg / 2.0) * (P_dis_RT[tau] + P_ch_RT[tau] + P_PV2B_RT[tau]) * dt_RT
        - c_curt_rt * P_curt_RT[tau] * dt_RT
        for tau in Tau_set
    )
    model.setObjective(obj_DA_settlement + obj_RT_settlement, GRB.MAXIMIZE)

    model.optimize()
    if model.status != GRB.OPTIMAL:
        raise RuntimeError(f"联合优化未找到最优解，状态码: {model.status}")

    P_dis_DA_val = np.array([P_dis_DA[t].X for t in T_set])
    P_ch_DA_val = np.array([P_ch_DA[t].X for t in T_set])
    SOC_DA_val = np.array([SOC_DA[t].X for t in T_set])
    P_PV_DA_val = np.array([P_PV_DA[t].X for t in T_set])
    P_PV2B_DA_val = np.array([P_PV2B_DA[t].X for t in T_set])
    P_curt_DA_val = np.array([P_curt_DA[t].X for t in T_set])
    u_DA_val = np.array([u_DA[t].X for t in T_set])
    P_net_DA_val = P_PV_DA_val + P_dis_DA_val - P_ch_DA_val

    P_dis_RT_val = np.array([P_dis_RT[tau].X for tau in Tau_set])
    P_ch_RT_val = np.array([P_ch_RT[tau].X for tau in Tau_set])
    SOC_RT_val = np.array([SOC_RT[tau].X for tau in Tau_set])
    P_PV_RT_val = np.array([P_PV_RT[tau].X for tau in Tau_set])
    P_PV2B_RT_val = np.array([P_PV2B_RT[tau].X for tau in Tau_set])
    P_curt_RT_val = np.array([P_curt_RT[tau].X for tau in Tau_set])
    u_RT_val = np.array([u_RT[tau].X for tau in Tau_set])
    P_net_RT_val = P_PV_RT_val + P_dis_RT_val - P_ch_RT_val
    dP_net_val = np.array([P_net_RT_val[tau] - P_net_DA_val[t_of_tau(tau)] for tau in Tau_set])

    da_obj_value = sum(
        lambda_DA[t] * P_net_DA_val[t] * dt_DA - c_curt_da * P_curt_DA_val[t] * dt_DA
        for t in T_set
    )
    rt_obj_value = sum(
        lambda_RT[tau] * dP_net_val[tau] * dt_RT
        - (c_deg / 2.0) * (P_dis_RT_val[tau] + P_ch_RT_val[tau] + P_PV2B_RT_val[tau]) * dt_RT
        - c_curt_rt * P_curt_RT_val[tau] * dt_RT
        for tau in Tau_set
    )

    return {
        "result_da": {
            "status": "Optimal",
            "obj_value": da_obj_value,
            "P_dis_DA": P_dis_DA_val,
            "P_ch_DA": P_ch_DA_val,
            "SOC_DA": SOC_DA_val,
            "P_PV_DA": P_PV_DA_val,
            "P_PV2B_DA": P_PV2B_DA_val,
            "P_curt_DA": P_curt_DA_val,
            "u_DA": u_DA_val,
            "P_net_DA_tilde": P_net_DA_val,
        },
        "result_rt": {
            "status": "Optimal",
            "obj_value": rt_obj_value,
            "P_dis_RT": P_dis_RT_val,
            "P_ch_RT": P_ch_RT_val,
            "SOC_RT": SOC_RT_val,
            "P_PV_RT": P_PV_RT_val,
            "P_PV2B_RT": P_PV2B_RT_val,
            "P_curt_RT": P_curt_RT_val,
            "u_RT": u_RT_val,
            "P_net_RT": P_net_RT_val,
            "dP_net": dP_net_val,
        },
        "obj_value": model.ObjVal,
    }


if __name__ == "__main__":
    BESS_POWER_MW = 50.0
    BESS_ENERGY_MWH = 200.0
    PV_CAPACITY_MW = 150.0
    POI_EXPORT_LIMIT_MW = 100.0
    POI_IMPORT_LIMIT_MW = BESS_POWER_MW
    BESS_ONE_WAY_EFFICIENCY = float(np.sqrt(0.85))
    RT_RAMP_LIMIT_MW_PER_INTERVAL = 30.0

    price_dir = _workspace.resolve_path('code/data/market_data/PJM/PRICE')
    pv_dir = _workspace.resolve_path('code/data/market_data/PJM/PV')
    start_date = "20250601"
    end_date = "20251031"
    date_list = [d.strftime("%Y%m%d") for d in pd.date_range(start=start_date, end=end_date, freq="D")]
    print(f"Running {len(date_list)} day(s): {start_date} -> {end_date}")

    for date in date_list:
        month_tag = date[:6]
        results_dir = (
            _workspace.resolve_path(f'code/attribution/results/PJM/storage_pv/legacy_strategies/results_joint_optimal/results_joint_optimal_{month_tag}')
        )
        Path(results_dir).mkdir(parents=True, exist_ok=True)

        da_price_path = _workspace.join(price_dir, f"{month_tag}/{date}_damlbmp_pjm.csv")
        rt_price_path = _workspace.join(price_dir, f"{month_tag}/{date}_realtime_pjm_30min.csv")
        da_pv_path = _workspace.join(pv_dir, f"{month_tag}/{date}_da_nasa_power_pv_estimate.csv")
        rt_pv_path = _workspace.join(pv_dir, f"{month_tag}/{date}_nasa_power_pv_estimate.csv")
        if not all(_workspace.mapped_call(os.path.isfile, [0], p) for p in (da_price_path, rt_price_path, da_pv_path, rt_pv_path)):
            print(f"Skip {date}: missing input file(s)")
            continue

        df_da_price = _workspace.mapped_call(pd.read_csv, [0], da_price_path)
        df_rt_price = _workspace.mapped_call(pd.read_csv, [0], rt_price_path)
        df_da_pv = _workspace.mapped_call(pd.read_csv, [0], da_pv_path)
        df_rt_pv = _workspace.mapped_call(pd.read_csv, [0], rt_pv_path)

        params_da = {
            "P_dis_max": BESS_POWER_MW,
            "P_ch_max": BESS_POWER_MW,
            "E_max": BESS_ENERGY_MWH,
            "SOC_min": 0.00,
            "SOC_max": 1.00,
            "SOC_init": 0.00,
            "eta_ch": BESS_ONE_WAY_EFFICIENCY,
            "eta_dis": BESS_ONE_WAY_EFFICIENCY,
            "P_PV_cap": PV_CAPACITY_MW,
            "f_PV_DA": df_da_pv["capacity_factor_ac"].values,
            "c_curt": 0.0,
            "P_POI_max": POI_EXPORT_LIMIT_MW,
            "P_POI_imp_max": POI_IMPORT_LIMIT_MW,
            "lambda_DA": df_da_price["LBMP ($/MWHr)"].values,
            "dt_DA": 1.0,
            "alpha": 1.00,
        }
        params_rt = {
            "P_dis_max": BESS_POWER_MW,
            "P_ch_max": BESS_POWER_MW,
            "E_max": BESS_ENERGY_MWH,
            "SOC_min": 0.00,
            "SOC_max": 1.00,
            "SOC_init": 0.00,
            "eta_ch": BESS_ONE_WAY_EFFICIENCY,
            "eta_dis": BESS_ONE_WAY_EFFICIENCY,
            "c_deg": 5.0,
            "dP_ramp": RT_RAMP_LIMIT_MW_PER_INTERVAL,
            "P_PV_cap": PV_CAPACITY_MW,
            "f_PV_RT": df_rt_pv["capacity_factor_ac"].values,
            "c_curt": 0.0,
            "P_POI_max": POI_EXPORT_LIMIT_MW,
            "P_POI_imp_max": POI_IMPORT_LIMIT_MW,
            "lambda_RT": df_rt_price["LBMP ($/MWHr)"].values,
            "dt_RT": 0.5,
        }

        results = solve_joint_optimization(params_da=params_da, params_rt=params_rt)
        output_path = f"{results_dir}/StoragePV_{date}_results.json"
        with _workspace.open_file(output_path, "w", encoding="utf-8") as f:
            json.dump(_to_json_serializable(results), f, ensure_ascii=False, indent=2)
        print(f"Results saved to: {output_path}")
