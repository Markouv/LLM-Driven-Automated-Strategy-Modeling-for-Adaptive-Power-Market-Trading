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
from datetime import datetime
from dataclasses import dataclass, field
from typing import Dict, List, Tuple, Optional, Any
import json
Path = _workspace.WorkspacePath
import sys
from contextlib import redirect_stdout
import argparse
import gurobipy as gp
from gurobipy import GRB

try:
    from attribution.code.llm.uncertainty_analyze.tools import (
        compute_basic_metrics,
        analyze_error_distribution,
        analyze_temporal_patterns,
        analyze_conditional_accuracy,
        assess_usability,
        analyze_cross_correlations,
    )
except ModuleNotFoundError:
    sys.path.append(str(_workspace.CODE_ROOT))
    from attribution.code.llm.uncertainty_analyze.tools import (
        compute_basic_metrics,
        analyze_error_distribution,
        analyze_temporal_patterns,
        analyze_conditional_accuracy,
        assess_usability,
        analyze_cross_correlations,
    )

# ============================================================
# Stage 1: 日前市场投标决策优化模型
# ============================================================
def solve_day_ahead_stage(params_da):
    """
    第一次优化：日前市场投标决策（D-1日11:00前求解）

    Parameters
    ----------
    params_da : dict
        日前阶段输入参数，必须包含以下键：
        ---- 储能系统参数 ----
        - P_dis_max  : float, 储能最大放电功率 [MW]
        - P_ch_max   : float, 储能最大充电功率 [MW]
        - E_max      : float, 储能额定能量容量 [MWh]
        - SOC_min    : float, SOC下限
        - SOC_max    : float, SOC上限
        - SOC_init   : float, 日初SOC初始值
        - eta_ch     : float, 充电效率
        - eta_dis    : float, 放电效率
        ---- 光伏系统参数 ----
        - P_PV_cap   : float, 光伏装机容量 [MW]
        - f_PV_DA    : np.ndarray(24,), 日前光伏出力归一化预测系数
        - c_curt     : float, 弃光惩罚成本 [$/MWh]
        ---- POI参数 ----
        - P_POI_max     : float, POI正向功率上限 [MW]
        - P_POI_imp_max : float, POI反向功率上限 [MW]
        ---- 市场价格参数 ----
        - lambda_DA  : np.ndarray(24,), 日前LMP预测 [$/MWh]
        ---- 时间参数 ----
        - dt_DA      : float, 日前时段长度 [h], 默认1.0
        ---- 风险控制参数 ----
        - alpha      : float, 光伏日前保守投标系数, [0,1]

    Returns
    -------
    result_da : dict
        包含日前优化结果及传递给Stage 2的常数 P_net_DA_tilde
    """

    # ========== 1. 数据预处理 ==========
    T_DA = 24  # 日前时段数
    T_set = range(T_DA)

    # 解析参数
    P_dis_max   = params_da['P_dis_max']
    P_ch_max    = params_da['P_ch_max']
    E_max       = params_da['E_max']
    SOC_min     = params_da['SOC_min']
    SOC_max     = params_da['SOC_max']
    SOC_init    = params_da['SOC_init']
    eta_ch      = params_da['eta_ch']
    eta_dis     = params_da['eta_dis']

    P_PV_cap    = params_da['P_PV_cap']
    f_PV_DA     = np.asarray(params_da['f_PV_DA'])
    c_curt      = params_da['c_curt']

    P_POI_max     = params_da['P_POI_max']
    P_POI_imp_max = params_da['P_POI_imp_max']

    lambda_DA   = np.asarray(params_da['lambda_DA'])
    dt_DA       = params_da.get('dt_DA', 1.0)
    alpha       = params_da['alpha']

    # 日前光伏总可用出力（中间变量）
    P_PV_total_DA = f_PV_DA * P_PV_cap

    # ========== 2. 建立模型与定义变量 ==========
    model = gp.Model("Stage1_DayAhead")
    model.setParam('OutputFlag', 1)

    # 决策变量
    P_dis_DA   = model.addVars(T_set, lb=0.0, name="P_dis_DA")
    P_ch_DA    = model.addVars(T_set, lb=0.0, name="P_ch_DA")
    SOC_DA     = model.addVars(T_set, lb=SOC_min, ub=SOC_max, name="SOC_DA")
    P_PV_DA    = model.addVars(T_set, lb=0.0, name="P_PV_DA")
    P_PV2B_DA  = model.addVars(T_set, lb=0.0, name="P_PV2B_DA")
    P_curt_DA  = model.addVars(T_set, lb=0.0, name="P_curt_DA")
    u_DA       = model.addVars(T_set, vtype=GRB.BINARY, name="u_DA")

    # ========== 3. 定义约束 ==========

    # C1-DA. 日前光伏功率平衡
    model.addConstrs(
        (P_PV_DA[t] + P_PV2B_DA[t] + P_curt_DA[t] == P_PV_total_DA[t]
         for t in T_set),
        name="C1_DA_PV_balance"
    )

    # C2-DA. PJM光伏必报规则
    model.addConstrs(
        (P_PV_DA[t] + P_PV2B_DA[t] >= alpha * P_PV_total_DA[t]
         for t in T_set),
        name="C2_DA_PV_must_offer"
    )

    # C3-DA. 日前放电功率上限
    model.addConstrs(
        (P_dis_DA[t] <= u_DA[t] * P_dis_max for t in T_set),
        name="C3_DA_dis_limit"
    )

    # C4-DA. 日前充电功率上限（含光伏直充）
    model.addConstrs(
        (P_ch_DA[t] + P_PV2B_DA[t] <= (1 - u_DA[t]) * P_ch_max
         for t in T_set),
        name="C4_DA_ch_limit"
    )

    # C5-DA. 日前SOC动态方程（C7-DA：SOC_0 = SOC_init 作为前一时刻值）
    for t in T_set:
        soc_prev = SOC_init if t == 0 else SOC_DA[t - 1]
        model.addConstr(
            SOC_DA[t] == soc_prev
            + (eta_ch * (P_ch_DA[t] + P_PV2B_DA[t])
               - P_dis_DA[t] / eta_dis) * dt_DA / E_max,
            name=f"C5_DA_SOC_dyn_{t}"
        )

    # C6-DA. 日前SOC边界（已通过变量lb/ub实现，此处显式重申）
    # model.addConstrs((SOC_DA[t] >= SOC_min for t in T_set))
    # model.addConstrs((SOC_DA[t] <= SOC_max for t in T_set))

    # C7-DA. 日前SOC初始值（已嵌入C5-DA动态方程）

    # C8-DA. 日前POI正向注入限制
    model.addConstrs(
        (P_PV_DA[t] + P_dis_DA[t] - P_ch_DA[t] <= P_POI_max
         for t in T_set),
        name="C8_DA_POI_export"
    )

    # C9-DA. 日前POI反向取电限制
    model.addConstrs(
        (P_ch_DA[t] - P_PV_DA[t] - P_dis_DA[t] <= P_POI_imp_max
         for t in T_set),
        name="C9_DA_POI_import"
    )

    # C10-DA. 非负约束（已通过变量lb=0实现）

    # ========== 4. 定义目标函数 ==========
    # max Z^DA = Σ [λ_DA·(P_PV_DA + P_dis_DA - P_ch_DA)·Δt_DA - c_curt·P_curt_DA·Δt_DA]
    obj_DA = gp.quicksum(
        lambda_DA[t] * (P_PV_DA[t] + P_dis_DA[t] - P_ch_DA[t]) * dt_DA
        - c_curt * P_curt_DA[t] * dt_DA
        for t in T_set
    )
    model.setObjective(obj_DA, GRB.MAXIMIZE)

    # ========== 5. 求解 ==========
    model.optimize()

    # ========== 6. 结果输出 ==========
    if model.status != GRB.OPTIMAL:
        raise RuntimeError(f"Stage 1 未找到最优解，状态码: {model.status}")

    P_dis_DA_val   = np.array([P_dis_DA[t].X   for t in T_set])
    P_ch_DA_val    = np.array([P_ch_DA[t].X    for t in T_set])
    SOC_DA_val     = np.array([SOC_DA[t].X     for t in T_set])
    P_PV_DA_val    = np.array([P_PV_DA[t].X    for t in T_set])
    P_PV2B_DA_val  = np.array([P_PV2B_DA[t].X  for t in T_set])
    P_curt_DA_val  = np.array([P_curt_DA[t].X  for t in T_set])
    u_DA_val       = np.array([u_DA[t].X       for t in T_set])

    # 传递给Stage 2的核心常数：日前净注入承诺
    P_net_DA_tilde = P_PV_DA_val + P_dis_DA_val - P_ch_DA_val

    result_da = {
        'status'         : 'Optimal',
        'obj_value'      : model.ObjVal,
        'P_dis_DA'       : P_dis_DA_val,
        'P_ch_DA'        : P_ch_DA_val,
        'SOC_DA'         : SOC_DA_val,
        'P_PV_DA'        : P_PV_DA_val,
        'P_PV2B_DA'      : P_PV2B_DA_val,
        'P_curt_DA'      : P_curt_DA_val,
        'u_DA'           : u_DA_val,
        'P_net_DA_tilde' : P_net_DA_tilde,   # ★ 传递给Stage 2
        '_model'         : model,
    }
    return result_da

# ============================================================
# Stage 2: 实时市场调度优化模型（全天一次性求解）
# ============================================================
def solve_real_time_stage(params_rt, P_net_DA_tilde):
    """
    第二次优化：实时市场调度（运行日开始时全天一次性求解）

    Parameters
    ----------
    params_rt : dict
        实时阶段输入参数，必须包含以下键：
        ---- 储能系统参数 ----
        - P_dis_max  : float, 储能最大放电功率 [MW]
        - P_ch_max   : float, 储能最大充电功率 [MW]
        - E_max      : float, 储能额定能量容量 [MWh]
        - SOC_min    : float, SOC下限
        - SOC_max    : float, SOC上限
        - SOC_init   : float, 实时阶段SOC初始值
        - eta_ch     : float, 充电效率
        - eta_dis    : float, 放电效率
        - c_deg      : float, 单位throughput退化成本 [$/MWh]
        - dP_ramp    : float, 储能最大爬坡率（30min内功率变化上限）[MW]
        ---- 光伏系统参数 ----
        - P_PV_cap   : float, 光伏装机容量 [MW]
        - f_PV_RT    : np.ndarray(48,), 实时光伏出力归一化预测系数
        - c_curt     : float, 弃光惩罚成本 [$/MWh]
        ---- POI参数 ----
        - P_POI_max     : float, POI正向功率上限 [MW]
        - P_POI_imp_max : float, POI反向功率上限 [MW]
        ---- 市场价格参数 ----
        - lambda_RT  : np.ndarray(48,), 实时LMP预测 [$/MWh]
        ---- 时间参数 ----
        - dt_RT      : float, 实时时段长度 [h], 默认0.5
    P_net_DA_tilde : np.ndarray(24,)
        来自Stage 1的日前净注入承诺（常数参数）

    Returns
    -------
    result_rt : dict
        包含实时优化结果
    """

    # ========== 1. 数据预处理 ==========
    T_RT = 48        # 实时时段数（30分钟级）
    T_DA = 24        # 日前时段数（用于映射）
    Tau_set = range(T_RT)

    # 实时时段 τ 映射到日前时段 t(τ) = ceil(τ/2)
    # 采用0-based索引：tau=0,1 → t=0; tau=2,3 → t=1; ... tau=46,47 → t=23
    def t_of_tau(tau):
        return tau // 2

    # 解析参数
    P_dis_max   = params_rt['P_dis_max']
    P_ch_max    = params_rt['P_ch_max']
    E_max       = params_rt['E_max']
    SOC_min     = params_rt['SOC_min']
    SOC_max     = params_rt['SOC_max']
    SOC_init    = params_rt['SOC_init']
    eta_ch      = params_rt['eta_ch']
    eta_dis     = params_rt['eta_dis']
    c_deg       = params_rt['c_deg']
    dP_ramp     = params_rt['dP_ramp']

    P_PV_cap    = params_rt['P_PV_cap']
    f_PV_RT     = np.asarray(params_rt['f_PV_RT'])
    c_curt      = params_rt['c_curt']

    P_POI_max     = params_rt['P_POI_max']
    P_POI_imp_max = params_rt['P_POI_imp_max']

    lambda_RT   = np.asarray(params_rt['lambda_RT'])
    dt_RT       = params_rt.get('dt_RT', 0.5)

    P_net_DA_tilde = np.asarray(P_net_DA_tilde)
    assert P_net_DA_tilde.shape[0] == T_DA, \
        f"P_net_DA_tilde 长度应为 {T_DA}, 实际为 {P_net_DA_tilde.shape[0]}"

    # 实时光伏总可用出力（中间变量）
    P_PV_total_RT = f_PV_RT * P_PV_cap

    # ========== 2. 建立模型与定义变量 ==========
    model = gp.Model("Stage2_RealTime")
    model.setParam('OutputFlag', 1)

    # 决策变量
    P_dis_RT   = model.addVars(Tau_set, lb=0.0, name="P_dis_RT")
    P_ch_RT    = model.addVars(Tau_set, lb=0.0, name="P_ch_RT")
    SOC_RT     = model.addVars(Tau_set, lb=SOC_min, ub=SOC_max, name="SOC_RT")
    P_PV_RT    = model.addVars(Tau_set, lb=0.0, name="P_PV_RT")
    P_PV2B_RT  = model.addVars(Tau_set, lb=0.0, name="P_PV2B_RT")
    P_curt_RT  = model.addVars(Tau_set, lb=0.0, name="P_curt_RT")
    u_RT       = model.addVars(Tau_set, vtype=GRB.BINARY, name="u_RT")

    # ========== 3. 定义约束 ==========

    # C1-RT. 实时光伏功率平衡
    model.addConstrs(
        (P_PV_RT[tau] + P_PV2B_RT[tau] + P_curt_RT[tau] == P_PV_total_RT[tau]
         for tau in Tau_set),
        name="C1_RT_PV_balance"
    )

    # C2-RT. 实时放电功率上限
    model.addConstrs(
        (P_dis_RT[tau] <= u_RT[tau] * P_dis_max for tau in Tau_set),
        name="C2_RT_dis_limit"
    )

    # C3-RT. 实时充电功率上限（含光伏直充）
    model.addConstrs(
        (P_ch_RT[tau] + P_PV2B_RT[tau] <= (1 - u_RT[tau]) * P_ch_max
         for tau in Tau_set),
        name="C3_RT_ch_limit"
    )

    # C4-RT. 实时放电功率爬坡约束 |P_dis(τ) - P_dis(τ-1)| ≤ ΔP_ramp
    model.addConstrs(
        (P_dis_RT[tau] - P_dis_RT[tau - 1] <= dP_ramp
         for tau in Tau_set if tau >= 1),
        name="C4_RT_dis_ramp_up"
    )
    model.addConstrs(
        (P_dis_RT[tau - 1] - P_dis_RT[tau] <= dP_ramp
         for tau in Tau_set if tau >= 1),
        name="C4_RT_dis_ramp_down"
    )

    # C5-RT. 实时充电功率爬坡约束 |P_ch(τ) - P_ch(τ-1)| ≤ ΔP_ramp
    model.addConstrs(
        (P_ch_RT[tau] - P_ch_RT[tau - 1] <= dP_ramp
         for tau in Tau_set if tau >= 1),
        name="C5_RT_ch_ramp_up"
    )
    model.addConstrs(
        (P_ch_RT[tau - 1] - P_ch_RT[tau] <= dP_ramp
         for tau in Tau_set if tau >= 1),
        name="C5_RT_ch_ramp_down"
    )

    # C6-RT. 实时SOC动态方程（C8-RT：SOC_0 = SOC_init 作为前一时刻值）
    for tau in Tau_set:
        soc_prev = SOC_init if tau == 0 else SOC_RT[tau - 1]
        model.addConstr(
            SOC_RT[tau] == soc_prev
            + (eta_ch * (P_ch_RT[tau] + P_PV2B_RT[tau])
               - P_dis_RT[tau] / eta_dis) * dt_RT / E_max,
            name=f"C6_RT_SOC_dyn_{tau}"
        )

    # C7-RT. 实时SOC边界（已通过变量lb/ub实现）

    # C8-RT. 实时SOC初始值（已嵌入C6-RT动态方程）

    # C9-RT. 实时POI正向注入限制
    model.addConstrs(
        (P_PV_RT[tau] + P_dis_RT[tau] - P_ch_RT[tau] <= P_POI_max
         for tau in Tau_set),
        name="C9_RT_POI_export"
    )

    # C10-RT. 实时POI反向取电限制
    model.addConstrs(
        (P_ch_RT[tau] - P_PV_RT[tau] - P_dis_RT[tau] <= P_POI_imp_max
         for tau in Tau_set),
        name="C10_RT_POI_import"
    )

    # C11-RT. 非负约束（已通过变量lb=0实现）

    # ========== 4. 定义目标函数 ==========
    # max Z^RT = Σ_τ { λ_RT·[(P_PV_RT + P_dis_RT - P_ch_RT) - P̃_DA(t(τ))]·Δt_RT
    #                 - (c_deg/2)·(P_dis_RT + P_ch_RT + P_PV2B_RT)·Δt_RT
    #                 - c_curt·P_curt_RT·Δt_RT }
    obj_RT = gp.quicksum(
        lambda_RT[tau] * (
            (P_PV_RT[tau] + P_dis_RT[tau] - P_ch_RT[tau])
            - P_net_DA_tilde[t_of_tau(tau)]
        ) * dt_RT
        - (c_deg / 2.0) * (P_dis_RT[tau] + P_ch_RT[tau] + P_PV2B_RT[tau]) * dt_RT
        - c_curt * P_curt_RT[tau] * dt_RT
        for tau in Tau_set
    )
    model.setObjective(obj_RT, GRB.MAXIMIZE)

    # ========== 5. 求解 ==========
    model.optimize()

    # ========== 6. 结果输出 ==========
    if model.status != GRB.OPTIMAL:
        raise RuntimeError(f"Stage 2 未找到最优解，状态码: {model.status}")

    P_dis_RT_val   = np.array([P_dis_RT[tau].X   for tau in Tau_set])
    P_ch_RT_val    = np.array([P_ch_RT[tau].X    for tau in Tau_set])
    SOC_RT_val     = np.array([SOC_RT[tau].X     for tau in Tau_set])
    P_PV_RT_val    = np.array([P_PV_RT[tau].X    for tau in Tau_set])
    P_PV2B_RT_val  = np.array([P_PV2B_RT[tau].X  for tau in Tau_set])
    P_curt_RT_val  = np.array([P_curt_RT[tau].X  for tau in Tau_set])
    u_RT_val       = np.array([u_RT[tau].X       for tau in Tau_set])

    # 实时净注入功率（中间变量）
    P_net_RT_val = P_PV_RT_val + P_dis_RT_val - P_ch_RT_val

    # 实时偏差量（相对日前承诺）
    dP_net_val = np.array([
        P_net_RT_val[tau] - P_net_DA_tilde[t_of_tau(tau)]
        for tau in Tau_set
    ])

    result_rt = {
        'status'      : 'Optimal',
        'obj_value'   : model.ObjVal,
        'P_dis_RT'    : P_dis_RT_val,
        'P_ch_RT'     : P_ch_RT_val,
        'SOC_RT'      : SOC_RT_val,
        'P_PV_RT'     : P_PV_RT_val,
        'P_PV2B_RT'   : P_PV2B_RT_val,
        'P_curt_RT'   : P_curt_RT_val,
        'u_RT'        : u_RT_val,
        'P_net_RT'    : P_net_RT_val,
        'dP_net'      : dP_net_val,
        '_model'      : model,
    }
    return result_rt

# ============================================================
# 主调度函数：顺序求解 Stage 1 → Stage 2
# ============================================================
def solve_two_stage_optimization(params_da, params_rt):
    """
    两阶段优化主调度函数。

    Parameters
    ----------
    params_da : dict
        日前阶段参数（见 solve_day_ahead_stage）
    params_rt : dict
        实时阶段参数（见 solve_real_time_stage）

    Returns
    -------
    summary : dict
        包含两阶段优化结果
    """

    # ---------- Stage 1: 日前优化 ----------
    print("=" * 60)
    print("Stage 1: 日前市场投标决策优化")
    print("=" * 60)
    result_da = solve_day_ahead_stage(params_da)

    # ---------- 传递日前承诺至 Stage 2 ----------
    P_net_DA_tilde = result_da['P_net_DA_tilde']

    # ---------- Stage 2: 实时优化 ----------
    print("=" * 60)
    print("Stage 2: 实时市场调度优化（全天一次性求解）")
    print("=" * 60)
    result_rt = solve_real_time_stage(params_rt, P_net_DA_tilde)

    summary = {
        'result_da': result_da,
        'result_rt': result_rt,
    }

    return summary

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
    forecast_bias_analysis: Dict[str, Any]
    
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
        
        objective_override = None
        if isinstance(model, dict):
            objective_override = model.get("objective")
            model_da = model.get("_model_da")
            model_rt = model.get("_model") or model.get("_model_rt")
            if model_da is not None and model_rt is not None:
                state_da = GurobiStateExtractor.extract_state(model_da, boundary_conditions)
                state_rt = GurobiStateExtractor.extract_state(model_rt, boundary_conditions)
                return GurobiStateExtractor._merge_solve_states(
                    state_da, state_rt, objective_override
                )
            model = model_rt
            if model is None:
                raise ValueError("The result dictionary is missing `_model`, so the Gurobi state cannot be extracted")

        if model.Status != GRB.OPTIMAL:
            raise ValueError(f"The model did not reach an optimal solution. Status code: {model.Status}")
        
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
        
        objective_value = (
            float(objective_override)
            if objective_override is not None
            else float(model.ObjVal)
        )

        return SolveState(
            decision_vars=decision_vars,
            objective_value=objective_value,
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
                f"Fix-and-Solve LP failed. Status code: {lp_model.Status}. "
                f"Possible cause: the MIP optimum becomes infeasible after LP relaxation (numerical precision issue)."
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

    @staticmethod
    def _merge_solve_states(state_da: SolveState,
                            state_rt: SolveState,
                            objective_override: Optional[float] = None) -> SolveState:
        """合并日前与实时两阶段的求解状态，用于两阶段 PJM 归因。"""
        objective_value = (
            float(objective_override)
            if objective_override is not None
            else state_da.objective_value + state_rt.objective_value
        )

        def _merge_dict_of_arrays(left: Dict[str, np.ndarray],
                                  right: Dict[str, np.ndarray]) -> Dict[str, np.ndarray]:
            merged = dict(left)
            merged.update(right)
            return merged

        return SolveState(
            decision_vars=_merge_dict_of_arrays(state_da.decision_vars, state_rt.decision_vars),
            objective_value=objective_value,
            constraint_duals=_merge_dict_of_arrays(state_da.constraint_duals, state_rt.constraint_duals),
            constraint_slacks=_merge_dict_of_arrays(state_da.constraint_slacks, state_rt.constraint_slacks),
            constraint_binding=_merge_dict_of_arrays(state_da.constraint_binding, state_rt.constraint_binding),
            status=state_rt.status,
            boundary_conditions=state_rt.boundary_conditions,
        )


# 第三部分：约束敏感性分析器
        
class ConstraintSensitivityAnalyzer:
    """约束敏感性分析器"""
    
    def __init__(self, tight_threshold: float = 1e-4):
        self.tight_threshold = tight_threshold

    @staticmethod
    def _aligned_arrays(*arrays: np.ndarray) -> List[np.ndarray]:
        """Trim arrays to a shared length so downstream diffs stay well-defined."""
        min_len = min((len(arr) for arr in arrays), default=0)
        return [np.asarray(arr[:min_len]) for arr in arrays]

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

        dual_pred, dual_true = self._aligned_arrays(dual_pred, dual_true)
        if len(dual_pred) == 0:
            return self._empty_sensitivity(constraint_name)
        
        # 对偶变化
        finite_dual_mask = np.isfinite(dual_pred) & np.isfinite(dual_true)
        if np.any(finite_dual_mask):
            dual_change = dual_true[finite_dual_mask] - dual_pred[finite_dual_mask]
            dual_abs_change = np.abs(dual_change)
            dual_max_change = float(np.max(dual_abs_change))
            dual_mean_change = float(np.mean(dual_abs_change))
        else:
            dual_change = np.array([], dtype=float)
            dual_max_change = 0.0
            dual_mean_change = 0.0
        
        # 活跃集分析
        binding_pred = state_pred.constraint_binding.get(constraint_name, np.array([], dtype=bool))
        binding_true = state_true.constraint_binding.get(constraint_name, np.array([], dtype=bool))
        binding_pred, binding_true = self._aligned_arrays(binding_pred, binding_true)
        
        binding_count_pred = np.sum(binding_pred)
        binding_count_true = np.sum(binding_true)
        binding_change = int(binding_count_pred - binding_count_true)
        
        # 找出活跃集变化的时段
        newly_active = np.where(binding_pred & ~binding_true)[0].tolist()
        newly_inactive = np.where(~binding_pred & binding_true)[0].tolist()
        
        # 松弛量变化
        slack_pred = state_pred.constraint_slacks.get(constraint_name, np.array([]))
        slack_true = state_true.constraint_slacks.get(constraint_name, np.array([]))
        slack_pred, slack_true = self._aligned_arrays(slack_pred, slack_true)
        finite_slack_mask = np.isfinite(slack_pred) & np.isfinite(slack_true)
        if np.any(finite_slack_mask):
            slack_change_ratio = (
                (slack_true[finite_slack_mask] - slack_pred[finite_slack_mask]) /
                (np.abs(slack_pred[finite_slack_mask]) + 1e-6)
            )
            slack_abs_change = np.abs(slack_change_ratio)
            slack_max_change_ratio = float(np.max(slack_abs_change))
            slack_mean_change_ratio = float(np.mean(slack_abs_change))
        else:
            slack_change_ratio = np.array([], dtype=float)
            slack_max_change_ratio = 0.0
            slack_mean_change_ratio = 0.0
        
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
        if not np.any(finite_dual_mask):
            dual_note = "Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only"
            diagnosis = f"{diagnosis}; {dual_note}" if diagnosis else dual_note
        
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

        dual_max = float(np.nan_to_num(dual_max, nan=0.0, posinf=1e9, neginf=0.0))
        slack_change = float(np.nan_to_num(slack_change, nan=0.0, posinf=1.0, neginf=0.0))

        # 归一化各指标
        dual_score = min(max(dual_max, 0.0) / 100.0, 1.0) * 0.4
        binding_score = min(abs(binding_change) / 5.0, 1.0) * 0.3
        slack_score = min(max(slack_change, 0.0), 1.0) * 0.3

        return float(min(max(dual_score + binding_score + slack_score, 0.0), 1.0))
    
    def _generate_diagnosis(self,
                           constraint_name: str,
                           score: float,
                           dual_change: float,
                           binding_change: int,
                           newly_active: List[int],
                           newly_inactive: List[int]) -> Tuple[str, str, str]:
        """Generate diagnosis and recommendation text."""
        
        diagnosis_parts = []
        recommendations = []
        
        # 对偶变化诊断
        if dual_change > 50:
            diagnosis_parts.append(
                f"Maximum dual change is {dual_change:.1f}, indicating that forecast error materially changed the marginal value of this constraint"
            )
        
        # 活跃集变化诊断
        if binding_change > 0:
            diagnosis_parts.append(
                f"The forecast scenario is binding for {binding_change} more intervals than the actual scenario"
            )
            if newly_active:
                diagnosis_parts.append(f"Additional binding intervals: {newly_active}")
            recommendations.append("The constraint may be too tight; consider relaxing it moderately")
        elif binding_change < 0:
            diagnosis_parts.append(
                f"The actual scenario is binding for {abs(binding_change)} more intervals than the forecast scenario"
            )
            recommendations.append("Forecast error masked the need for this constraint; consider adding a safety margin")
        
        # 优先级判断
        if score > 0.7:
            priority = 'HIGH'
            recommendations.append("High-priority improvement item")
        elif score > 0.4:
            priority = 'MEDIUM'
        else:
            priority = 'LOW'
        
        diagnosis = '; '.join(diagnosis_parts) if diagnosis_parts else "Low sensitivity"
        recommendation = '; '.join(recommendations) if recommendations else "No recommendation at this stage"
        
        return diagnosis, recommendation, priority
    
    def _empty_sensitivity(self, constraint_name: str) -> ConstraintSensitivity:
        """Return an empty sensitivity result."""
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
            diagnosis="Constraint not found or no data available",
            recommendation="None",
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

    @staticmethod
    def _is_numeric_scalar(x: Any) -> bool:
        return isinstance(x, (int, float, np.integer, np.floating)) and not isinstance(x, bool)

    def _flatten_numeric_leaves(self, obj: Any, prefix: str = "") -> Dict[str, np.ndarray]:
        out: Dict[str, np.ndarray] = {}

        if isinstance(obj, dict):
            for k, v in obj.items():
                next_prefix = f"{prefix}.{k}" if prefix else str(k)
                out.update(self._flatten_numeric_leaves(v, next_prefix))
            return out

        if self._is_numeric_scalar(obj):
            out[prefix] = np.array([float(obj)], dtype=float)
            return out

        if isinstance(obj, (list, tuple, np.ndarray)):
            arr = np.array(obj)
            if arr.dtype != object:
                try:
                    arr = arr.astype(float)
                    out[prefix] = arr.reshape(-1)
                    if arr.ndim == 2 and arr.shape[1] > 1:
                        for col_idx in range(arr.shape[1]):
                            out[f"{prefix}[:,{col_idx}]"] = arr[:, col_idx].reshape(-1)
                    return out
                except Exception:
                    pass

            for i, v in enumerate(obj):
                next_prefix = f"{prefix}[{i}]"
                out.update(self._flatten_numeric_leaves(v, next_prefix))
            return out

        return out

    def _collect_comparable_numeric_series(self,
                                           pred_cond: Dict,
                                           true_cond: Dict) -> Dict[str, Dict[str, np.ndarray]]:
        pred_flat = self._flatten_numeric_leaves(pred_cond)
        true_flat = self._flatten_numeric_leaves(true_cond)

        comparable: Dict[str, Dict[str, np.ndarray]] = {}
        for key in sorted(set(pred_flat.keys()) & set(true_flat.keys())):
            pred_val = np.asarray(pred_flat[key], dtype=float).reshape(-1)
            true_val = np.asarray(true_flat[key], dtype=float).reshape(-1)

            if pred_val.shape != true_val.shape or pred_val.size == 0:
                continue
            if np.allclose(pred_val, true_val, equal_nan=True):
                continue

            finite_mask = np.isfinite(pred_val) & np.isfinite(true_val)
            if not finite_mask.any():
                continue

            comparable[key] = {
                "predicted": pred_val[finite_mask],
                "actual": true_val[finite_mask],
            }

        return comparable

    @staticmethod
    def _infer_feature_role(feature_name: str) -> str:
        if (
            feature_name.startswith("P_E_hat")
            or feature_name.startswith("P_AS_hat")
            or feature_name.startswith("lambda_DA")
            or feature_name.startswith("lambda_RT")
        ):
            return "目标函数系数"
        if feature_name.startswith("f_PV_DA") or feature_name.startswith("f_PV_RT"):
            return "约束阈值基准"
        if "unit_params" in feature_name:
            return "约束阈值基准"
        return "决策参考信号"

    @staticmethod
    def _translate_role(role: str) -> str:
        return {
            "目标函数系数": "objective coefficient",
            "约束阈值基准": "constraint threshold baseline",
            "决策参考信号": "decision reference signal",
        }.get(role, role)

    @staticmethod
    def _translate_grade(grade: str) -> str:
        return {
            "可靠": "RELIABLE",
            "降级": "DEGRADED",
            "不可靠": "UNRELIABLE",
            "失效": "INVALID",
            "未知": "UNKNOWN",
        }.get(grade, grade)

    @classmethod
    def _translate_usability(cls, usability: Dict[str, Any]) -> Dict[str, Any]:
        grade = usability.get("grade", "未知")
        rationale = usability.get("rationale", "")
        action = usability.get("recommended_action", "")
        failed = usability.get("failed_criteria", [])

        replacements = {
            "MAPE和MBE均满足目标函数系数的使用要求": "MAPE and MBE satisfy the requirements for an objective coefficient.",
            "存在轻微系统性偏差，需修正后使用": "There is a mild systematic bias; apply bias correction before use.",
            "MAPE超标，价差计算不可靠": "MAPE exceeds the threshold, so spread estimation is unreliable.",
            "预测完全失效，套利逻辑不可用": "The forecast is invalid and the arbitrage logic cannot be trusted.",
            "预测精度满足约束阈值基准要求": "Forecast accuracy satisfies the requirement for a constraint threshold baseline.",
            "P95误差接近安全边界": "The P95 error is close to the safety boundary.",
            "预测误差可能导致约束被错误触发": "Forecast error may trigger constraints incorrectly.",
            "预测失效，约束阈值无法可靠构建": "The forecast is invalid, so constraint thresholds cannot be built reliably.",
            "R²满足决策参考信号要求": "R² satisfies the requirement for a decision reference signal.",
            "方向预测可靠性不足": "Directional forecast reliability is insufficient.",
            "方向性完全失效，参考意义为零": "Directional signal is invalid and has no practical value.",
            "可直接用于优化模型，无需特殊处理": "Can be used directly in the optimization model without special handling.",
            "对MBE进行偏差修正，引入5%安全裕量": "Apply MBE bias correction and add a 5% safety margin.",
            "仅用于定性方向判断，不可用于精确套利计算": "Use only for directional judgment, not for precise arbitrage calculations.",
            "立即切换至规则驱动策略，删除目标函数套利项": "Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.",
            "可直接用于构建约束条件": "Can be used directly to build constraints.",
            "使用保守约束，增加15%安全裕量": "Use conservative constraints and add a 15% safety margin.",
            "切换至鲁棒约束或区间约束": "Switch to robust or interval-based constraints.",
            "可用于辅助决策判断": "Can be used as an auxiliary decision signal.",
            "结合其他信号综合判断，降低该信号权重": "Combine with other signals and reduce the weight of this signal.",
            "停用该信号，切换至基于规则的决策逻辑": "Disable this signal and switch to a rule-based decision logic.",
        }

        def tr(text: str) -> str:
            out = text
            for zh, en in replacements.items():
                out = out.replace(zh, en)
            out = out.replace("高波动时段MAPE", "High-volatility MAPE")
            out = out.replace("平稳时段", "calm-period")
            out = out.replace("存在系统性偏差", "systematic bias is present")
            return out

        return {
            "grade": cls._translate_grade(grade),
            "grade_identifier": cls._translate_grade(grade),
            "rationale": tr(rationale),
            "failed_criteria": [tr(x) for x in failed],
            "recommended_action": tr(action),
            "model_role": cls._translate_role(usability.get("model_role", "")),
        }

    def _compute_forecast_bias_analysis(self,
                                        pred_cond: Dict,
                                        true_cond: Dict) -> Dict[str, Any]:
        comparable = self._collect_comparable_numeric_series(pred_cond, true_cond)
        return self._compute_forecast_bias_analysis_from_comparable(comparable)

    def _compute_forecast_bias_analysis_from_comparable(self,
                                                        comparable: Dict[str, Dict[str, np.ndarray]]) -> Dict[str, Any]:
        per_feature: Dict[str, Dict[str, Any]] = {}
        cross_feature_inputs: List[Dict[str, Any]] = []

        for feature_name, series in comparable.items():
            pred = np.asarray(series["predicted"], dtype=float).reshape(-1)
            actual = np.asarray(series["actual"], dtype=float).reshape(-1)

            if pred.size < 2:
                continue

            basic = compute_basic_metrics(feature_name, pred.tolist(), actual.tolist())
            distribution = analyze_error_distribution(feature_name, pred.tolist(), actual.tolist())
            temporal = analyze_temporal_patterns(feature_name, pred.tolist(), actual.tolist(), timestamps=None)
            conditional = analyze_conditional_accuracy(feature_name, pred.tolist(), actual.tolist())
            usability_raw = assess_usability(
                feature_name,
                self._infer_feature_role(feature_name),
                basic,
                distribution,
            )
            usability_raw["model_role"] = self._infer_feature_role(feature_name)
            usability = self._translate_usability(usability_raw)

            per_feature[feature_name] = {
                "basic_metrics": basic,
                "error_distribution": distribution,
                "temporal_patterns": temporal,
                "conditional_accuracy": conditional,
                "usability": usability,
            }
            cross_feature_inputs.append({
                "feature_name": feature_name,
                "prediected": pred.tolist(),
                "actual": actual.tolist(),
            })

        cross_feature = {}
        if len(cross_feature_inputs) >= 2:
            try:
                cross_feature = analyze_cross_correlations(cross_feature_inputs)
            except Exception as e:
                cross_feature = {"error": f"cross-correlation analysis failed: {e}"}

        ranked = sorted(
            per_feature.items(),
            key=lambda item: item[1]["basic_metrics"]["RMSE"],
            reverse=True,
        )
        non_normal = [
            name for name, payload in per_feature.items()
            if not payload["error_distribution"]["normality_test"]["is_normal"]
        ]
        heavy_tail = [
            name for name, payload in per_feature.items()
            if payload["error_distribution"]["heavy_tail_detected"]
        ]
        unreliable = [
            name for name, payload in per_feature.items()
            if payload["usability"]["grade"] in ("UNRELIABLE", "INVALID")
        ]

        return {
            "per_feature": per_feature,
            "cross_feature_correlation": cross_feature,
            "summary": {
                "n_features_analyzed": len(per_feature),
                "worst_feature_by_rmse": ranked[0][0] if ranked else None,
                "worst_feature_rmse": ranked[0][1]["basic_metrics"]["RMSE"] if ranked else 0.0,
                "non_normal_features": non_normal,
                "heavy_tail_features": heavy_tail,
                "unreliable_features": unreliable,
            },
        }
    
    def attribute(self,
                  predicted_conditions: Dict,
                  actual_conditions: Dict) -> AttributionResult:
        """
        Run attribution analysis.
        
        Args:
            predicted_conditions: Predicted boundary conditions
            actual_conditions: Actual boundary conditions
        
        Returns:
            AttributionResult: Full attribution analysis result
        """
        
        print("=" * 60)
        print("Starting attribution analysis...")
        print("=" * 60)
        
        # Step 1: solve both scenarios
        print("\n[1/5] Solving predicted and actual scenarios...")
        model_pred = self.solve_function(predicted_conditions)
        model_true = self.solve_function(actual_conditions)
        
        state_pred = self.extractor.extract_state(model_pred, predicted_conditions)
        state_true = self.extractor.extract_state(model_true, actual_conditions)
        
        print(f"  Predicted-scenario objective: {state_pred.objective_value:.2f}")
        print(f"  Actual-scenario objective: {state_true.objective_value:.2f}")
        print(f"  Objective difference: {state_true.objective_value - state_pred.objective_value:.2f}")
        
        # Step 2: compute forecast errors
        print("\n[2/5] Computing forecast errors...")
        forecast_errors = self._compute_forecast_errors(
            predicted_conditions, actual_conditions
        )
        forecast_bias_analysis = self._compute_forecast_bias_analysis(
            predicted_conditions, actual_conditions
        )

        # Step 3: constraint sensitivity analysis
        print("\n[3/5] Analyzing constraint sensitivities...")
        constraint_sensitivities = self._analyze_all_constraints(
            state_pred, state_true
        )

        # Step 4: attribute decision changes
        print("\n[4/5] Attributing decision changes...")
        decision_attribution = self._attribute_decision_changes(
            state_pred, state_true, constraint_sensitivities
        )

        # Step 5: generate improvement suggestions
        print("\n[5/5] Generating improvement suggestions...")
        improvement_suggestions = self._generate_improvements(
            constraint_sensitivities, forecast_errors
        )

        objective_breakdown = self._breakdown_objective(state_pred, state_true)

        summary = self._create_summary(
            state_pred, state_true, constraint_sensitivities, forecast_errors
        )
        
        print("\nAttribution analysis completed.")
        return AttributionResult(
            forecast_errors=forecast_errors,
            forecast_bias_analysis=forecast_bias_analysis,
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
        Compute forecast error statistics.
        
        Args:
            pred_cond: Predicted boundary conditions
            true_cond: Actual boundary conditions
        
        Returns:
            Dict: Forecast error statistics for each variable
        """
        comparable = self._collect_comparable_numeric_series(pred_cond, true_cond)
        errors = self._compute_forecast_errors_from_comparable(comparable)
        if not comparable:
            print("  Warning: no comparable numeric fields were found")
            return errors

        for key, err in errors.items():
            print(
                f"  {key}: MAE={err['mae']:.2f}, "
                f"bias={err['bias']:+.2f}, "
                f"MAPE={err['mape']:.1f}%"
            )

        return errors

    def _compute_forecast_errors_from_comparable(self,
                                                 comparable: Dict[str, Dict[str, np.ndarray]]) -> Dict[str, Dict]:
        errors = {}
        if not comparable:
            return errors

        for key, series in comparable.items():
            pred_val = np.asarray(series["predicted"], dtype=float).reshape(-1)
            true_val = np.asarray(series["actual"], dtype=float).reshape(-1)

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

        return errors
    
    def _analyze_all_constraints(self,
                                 state_pred: SolveState,
                                 state_true: SolveState) -> List[ConstraintSensitivity]:
        """
        Analyze sensitivity for all constraints.
        
        Args:
            state_pred: Solve state under predicted inputs
            state_true: Solve state under actual inputs
        
        Returns:
            List[ConstraintSensitivity]: Constraints sorted by sensitivity score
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
                      f"sensitivity={sensitivity.sensitivity_score:.3f}, "
                      f"priority={sensitivity.priority}, "
                      f"dual_change={sensitivity.dual_max_change:.2f}")
        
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
        Generate strategy-model improvement suggestions based on
        constraint sensitivity and forecast error.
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
                    f"The forecast scenario is additionally binding for {s.binding_change} intervals "
                    f"(intervals {s.newly_active_periods}), indicating that forecast error triggered the constraint too early"
                )
                suggestion['actions'].append({
                    'type': 'relax_constraint',
                    'description': (
                        f"Relax the boundary of {s.constraint_name} moderately "
                        f"to leave buffer against forecast error"
                    ),
                    'direction': 'Relax',
                })
                
            elif s.binding_change < 0:
                # 真实场景比预测场景更多时段紧绷
                # → 预测误差掩盖了约束的必要性
                # → 需要在约束中引入保守裕量
                suggestion['evidence']['active_set'] = (
                    f"The actual scenario is additionally binding for {abs(s.binding_change)} intervals "
                    f"(intervals {s.newly_inactive_periods}), indicating that forecast error hid the need for this constraint"
                )
                suggestion['actions'].append({
                    'type': 'add_safety_margin',
                    'description': (
                        f"Add a safety margin to {s.constraint_name} "
                        f"to prevent forecast error from causing the constraint to be overlooked"
                    ),
                    'direction': 'Tighten',
                })
            
            # ── 证据2：对偶乘子变化 ──────────────────────────────
            if s.dual_max_change > 50:
                suggestion['evidence']['dual_change'] = (
                    f"Maximum dual change is {s.dual_max_change:.1f}, "
                    f"mean dual change is {s.dual_mean_change:.1f}, "
                    f"indicating that forecast error materially changed the marginal value of this constraint"
                )
                suggestion['actions'].append({
                    'type': 'robust_objective',
                    'description': (
                        f"Introduce a robustness penalty related to {s.constraint_name} "
                        f"in the objective to reduce sensitivity to forecast error"
                    ),
                    'direction': 'Objective improvement',
                })
            
            # ── 证据3：结合预测误差方向 ──────────────────────────────
            # 找出与该约束最相关的预测误差来源
            related_error = self._find_related_forecast_error(
                s, forecast_errors
            )
            if related_error:
                error_key, error_info = related_error
                suggestion['evidence']['forecast_error'] = (
                    f"Related forecast error: {error_key}, "
                    f"bias={error_info['bias']:+.2f}, "
                    f"MAE={error_info['mae']:.2f}"
                )
                
                # 根据误差方向细化建议
                if error_info['bias'] > 0:
                    suggestion['actions'].append({
                        'type': 'asymmetric_adjustment',
                        'description': (
                            f"{error_key} is systematically overestimated (bias {error_info['bias']:+.2f}); "
                            f"introduce an asymmetric margin in {s.constraint_name} "
                            f"to leave more buffer for overestimation"
                        ),
                        'direction': 'Asymmetric constraint',
                    })
                elif error_info['bias'] < 0:
                    suggestion['actions'].append({
                        'type': 'asymmetric_adjustment',
                        'description': (
                            f"{error_key} is systematically underestimated (bias {error_info['bias']:+.2f}); "
                            f"introduce an asymmetric margin in {s.constraint_name} "
                            f"to leave more buffer for underestimation"
                        ),
                        'direction': 'Asymmetric constraint',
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
        """Generate the overall diagnosis text."""
        
        parts = []
        
        if abs(obj_diff) < 1e-3:
            parts.append("The strategy model is robust to forecast error, and the objective is almost unaffected")
            return '; '.join(parts)
        
        if high_sensitivity:
            constraint_names = [s.constraint_name for s in high_sensitivity[:3]]
            parts.append(
                f"Highly sensitive constraints: {constraint_names}; "
                f"these constraints materially affect decisions under forecast error"
            )
        
        if forecast_errors:
            max_bias_key = max(
                forecast_errors.items(),
                key=lambda x: abs(x[1]['bias'])
            )
            parts.append(
                f"{max_bias_key[0]} has the largest systematic bias "
                f"({max_bias_key[1]['bias']:+.2f}) and is the main trigger of constraint sensitivity"
            )
        
        return '; '.join(parts) if parts else "Further analysis is required"
    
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
    
    def _print_forecast_analysis_sections(self,
                                          forecast_errors: Dict[str, Dict],
                                          forecast_bias_analysis: Dict[str, Any]) -> None:
        max_feature_reports = 12

        print(f"\n[Forecast Error Statistics]")
        for key, err in forecast_errors.items():
            print(f"  {key}: MAE={err['mae']:.2f}, "
                  f"bias={err['bias']:+.2f}, "
                  f"MAPE={err['mape']:.1f}%")

        bias_summary = forecast_bias_analysis.get("summary", {})
        bias_features = forecast_bias_analysis.get("per_feature", {})
        ranked_features = sorted(
            bias_features.items(),
            key=lambda item: item[1]["basic_metrics"]["RMSE"],
            reverse=True,
        )
        print(f"\n[Forecast-vs-Actual Bias Statistical Analysis]")
        print(f"  Features analyzed: {bias_summary.get('n_features_analyzed', 0)}")
        if bias_summary.get("worst_feature_by_rmse"):
            print(
                f"  Worst feature by RMSE: {bias_summary['worst_feature_by_rmse']} "
                f"(RMSE={bias_summary['worst_feature_rmse']:.2f})"
            )
        if bias_summary.get("non_normal_features"):
            print(f"  Non-normal features: {bias_summary['non_normal_features']}")
        if bias_summary.get("heavy_tail_features"):
            print(f"  Heavy-tail features: {bias_summary['heavy_tail_features']}")
        if bias_summary.get("unreliable_features"):
            print(f"  Unreliable features: {bias_summary['unreliable_features']}")

        shown_features = ranked_features[:max_feature_reports]
        print(
            f"  Showing top {len(shown_features)} of {len(ranked_features)} "
            f"feature bias reports"
        )
        for feature_name, payload in shown_features:
            basic = payload["basic_metrics"]
            dist = payload["error_distribution"]
            temporal = payload["temporal_patterns"]
            conditional = payload["conditional_accuracy"]
            usability = payload["usability"]
            normality = dist["normality_test"]

            print(f"\n  [Feature] {feature_name}")
            print(
                f"    Accuracy: MAE={basic['MAE']:.2f}, RMSE={basic['RMSE']:.2f}, "
                f"MAPE={basic['MAPE']:.2f}%, MBE={basic['MBE']:+.2f}, R2={basic['R2']:.3f}"
            )
            print(
                f"    Distribution: std={dist['error_std']:.2f}, skew={dist['skewness']:+.2f}, "
                f"kurtosis={dist['kurtosis']:+.2f}, "
                f"{normality['test_name']} p={normality['p_value']:.4f}, "
                f"normal={normality['is_normal']}"
            )
            print(
                f"    Quantiles: P5={dist['percentiles']['P5']:.2f}, "
                f"P50={dist['percentiles']['P50']:.2f}, "
                f"P95={dist['percentiles']['P95']:.2f}, "
                f"heavy_tail={dist['heavy_tail_detected']} "
                f"(extreme_ratio={dist['extreme_ratio']:.2f}%)"
            )
            print(
                f"    Temporal: serial_corr={temporal['is_serially_correlated']}, "
                f"trend={temporal['trend']} ({temporal['trend_slope']:+.2f})"
            )
            print(
                f"    Conditional: high_vol_mape={conditional['high_volatility_mape']:.2f}%, "
                f"calm_mape={conditional['calm_mape']:.2f}%, "
                f"direction_acc={conditional['direction_prediction_accuracy']:.2f}%"
            )
            print(
                f"    Usability: {usability['grade_identifier']} | "
                f"{usability['rationale']} | Recommended action: {usability['recommended_action']}"
            )

        cross_feature = forecast_bias_analysis.get("cross_feature_correlation", {})
        compound_pairs = cross_feature.get("compound_risk_feature_pairs", []) if isinstance(cross_feature, dict) else []
        if compound_pairs:
            print(f"\n[Cross-Feature Error Correlation]")
            for pair in compound_pairs[:5]:
                feature_pair = pair.get("特征组合", ["unknown_a", "unknown_b"])
                print(
                    f"  {feature_pair[0]} × {feature_pair[1]}: "
                    f"r={pair['误差相关系数']:+.3f}, "
                    f"joint risk={pair['联合不利情景概率']:.3f}"
                )

    def _print_report_body(self,
                           result: AttributionResult,
                           include_forecast_analysis: bool = True) -> None:
        """Print the detailed report body shared by single and batch reports."""
        max_improvement_suggestions = 150

        s = result.summary
        print(f"\n[Objective Comparison]")
        print(f"  Predicted scenario: {s['objective_pred']:,.2f}")
        print(f"  Actual scenario: {s['objective_true']:,.2f}")
        print(f"  Difference: {s['objective_diff']:+,.2f} ({s['objective_diff_pct']:+.1f}%)")

        if include_forecast_analysis:
            self._print_forecast_analysis_sections(
                result.forecast_errors,
                result.forecast_bias_analysis,
            )

        print(f"\n[Constraint Sensitivity Ranking (Top 5)]")
        for i, sens in enumerate(result.constraint_sensitivities[:5]):
            print(f"\n  [{i+1}] {sens.constraint_name}")
            print(f"      Sensitivity score: {sens.sensitivity_score:.3f} | Priority: {sens.priority}")
            print(f"      Dual change: max={sens.dual_max_change:.2f}, mean={sens.dual_mean_change:.2f}")
            print(f"      Active-set change: {sens.binding_change:+d} intervals")
            if sens.newly_active_periods:
                print(f"      Additional binding intervals in predicted scenario: {sens.newly_active_periods}")
            if sens.newly_inactive_periods:
                print(f"      Additional binding intervals in actual scenario: {sens.newly_inactive_periods}")
            print(f"      Diagnosis: {sens.diagnosis}")

        print(f"\n[Decision Change Attribution]")
        for var_name, attr in result.decision_attribution.items():
            print(f"\n  {var_name}:")
            print(f"    Maximum change: {attr['max_change']:.2f}, "
                  f"mean change: {attr['mean_change']:.2f}")
            print(f"    Dominant constraint: {attr['dominant_constraint']} "
                  f"(contribution {attr['dominant_contribution_ratio']*100:.1f}%)")

        print(f"\n[Improvement Suggestions]")
        priority_icons = {'HIGH': '🔴', 'MEDIUM': '🟡', 'LOW': '🟢'}
        shown_suggestions = result.improvement_suggestions[:max_improvement_suggestions]
        print(
            f"  Showing top {len(shown_suggestions)} of "
            f"{len(result.improvement_suggestions)} suggestions"
        )
        for i, sug in enumerate(shown_suggestions):
            icon = priority_icons.get(sug['priority'], '⚪')
            print(f"\n  {icon} [{sug['priority']}] {sug['constraint']}"
                  f" (sensitivity={sug['sensitivity_score']:.3f})")
            for evidence_key, evidence_val in sug['evidence'].items():
                print(f"    Evidence: {evidence_val}")
            for action in sug['actions']:
                print(f"    -> [{action['direction']}] {action['description']}")

        print(f"\n[Overall Diagnosis]")
        print(f"  {s['overall_diagnosis']}")

    def print_report(self, result: AttributionResult) -> None:
        """Print the attribution analysis report."""
        print("\n" + "=" * 60)
        print("Attribution Analysis Report")
        print("=" * 60)
        self._print_report_body(result)
        print("\n" + "=" * 60)
        
class BatchAttributor:
    """
    Batch attribution analyzer.
    Runs attribution over multiple historical periods and summarizes
    recurring sensitivity patterns.
    """
    
    def __init__(self, solve_function):
        self.attributor = StrategyModelAttributor(solve_function)
        self.last_results_by_period: List[Tuple[str, AttributionResult]] = []
        self.last_batch_bias_summary: Dict[str, Any] = {}
        self.last_batch_pooled_forecast_errors: Dict[str, Dict] = {}
        self.last_batch_pooled_bias_analysis: Dict[str, Any] = {}

    @staticmethod
    def _rank_periods_by_objective_impact(
        results_by_period: List[Tuple[str, AttributionResult]]
    ) -> List[Tuple[str, AttributionResult]]:
        return sorted(
            results_by_period,
            key=lambda item: abs(item[1].summary.get("objective_diff", 0.0)),
            reverse=True,
        )

    def _build_pooled_comparable_series(
        self,
        successful_history: List[Tuple[Dict, Dict]]
    ) -> Dict[str, Dict[str, np.ndarray]]:
        pooled: Dict[str, Dict[str, List[np.ndarray]]] = {}

        for pred, true in successful_history:
            comparable = self.attributor._collect_comparable_numeric_series(pred, true)
            for feature_name, series in comparable.items():
                if feature_name not in pooled:
                    pooled[feature_name] = {"predicted": [], "actual": []}
                pooled[feature_name]["predicted"].append(
                    np.asarray(series["predicted"], dtype=float).reshape(-1)
                )
                pooled[feature_name]["actual"].append(
                    np.asarray(series["actual"], dtype=float).reshape(-1)
                )

        merged: Dict[str, Dict[str, np.ndarray]] = {}
        for feature_name, series in pooled.items():
            if not series["predicted"] or not series["actual"]:
                continue
            merged[feature_name] = {
                "predicted": np.concatenate(series["predicted"]),
                "actual": np.concatenate(series["actual"]),
            }

        return merged
    
    def run_batch(self,
                  history: List[Tuple[Dict, Dict]],
                  period_ids: Optional[List[str]] = None) -> pd.DataFrame:
        """
        Run batch attribution.
        
        Args:
            history: [(predicted_conditions, actual_conditions), ...]
            period_ids: List of period identifiers
        
        Returns:
            pd.DataFrame: Summary results
        """
        if period_ids is None:
            period_ids = [f"period_{i}" for i in range(len(history))]
        
        rows = []
        successful_history = []
        self.last_results_by_period = []
        self.last_batch_bias_summary = {}
        
        for pid, (pred, true) in zip(period_ids, history):
            print(f"\n{'='*40}")
            print(f"Processing period: {pid}")
            
            try:
                comparable = self.attributor._collect_comparable_numeric_series(pred, true)
                if not comparable:
                    raise ValueError("No comparable numeric series found for forecast analysis.")
                successful_history.append((pred, true))
                rows.append({'period': pid, 'status': 'forecast_stats_ready'})
                
            except Exception as e:
                print(f"  Forecast statistical analysis failed for period {pid}: {e}")
                rows.append({'period': pid, 'error': str(e)})
        
        df = pd.DataFrame(rows)

        # NOTE:
        # The batch attribution-analysis path is intentionally disabled here.
        # We keep only forecast-vs-actual statistical analysis for batch mode.
        #
        # all_results = []
        # successful_results_by_period = []
        # ...
        # result = self.attributor.attribute(pred, true)
        # all_results.append(result)
        # successful_results_by_period.append((pid, result))
        # row = {'period': pid}
        # row.update(result.summary)
        # for i, sens in enumerate(result.constraint_sensitivities[:3]):
        #     row[f'top{i+1}_constraint'] = sens.constraint_name
        #     row[f'top{i+1}_sensitivity'] = sens.sensitivity_score
        #     row[f'top{i+1}_binding_change'] = sens.binding_change
        #     row[f'top{i+1}_dual_max_change'] = sens.dual_max_change
        # self.last_results_by_period = successful_results_by_period
        # self.last_batch_bias_summary = self._build_batch_bias_summary(self.last_results_by_period)

        pooled_comparable = self._build_pooled_comparable_series(successful_history)
        self.last_batch_pooled_forecast_errors = (
            self.attributor._compute_forecast_errors_from_comparable(pooled_comparable)
        )
        self.last_batch_pooled_bias_analysis = (
            self.attributor._compute_forecast_bias_analysis_from_comparable(pooled_comparable)
        )

        # NOTE:
        # Batch attribution summary is intentionally disabled.
        # self._print_batch_summary(df, all_results)
        
        return df

    def _build_batch_bias_summary(self,
                                  results_by_period: List[Tuple[str, AttributionResult]]) -> Dict[str, Any]:
        feature_stats: Dict[str, Dict[str, Any]] = {}

        for period_id, result in results_by_period:
            per_feature = result.forecast_bias_analysis.get("per_feature", {})
            for feature_name, payload in per_feature.items():
                if feature_name not in feature_stats:
                    feature_stats[feature_name] = {
                        "periods": [],
                        "mae": [],
                        "rmse": [],
                        "mbe": [],
                        "normal_count": 0,
                        "heavy_tail_count": 0,
                        "grades": [],
                    }

                basic = payload["basic_metrics"]
                dist = payload["error_distribution"]
                usability = payload["usability"]
                stat = feature_stats[feature_name]
                stat["periods"].append(period_id)
                stat["mae"].append(basic["MAE"])
                stat["rmse"].append(basic["RMSE"])
                stat["mbe"].append(basic["MBE"])
                stat["normal_count"] += int(dist["normality_test"]["is_normal"])
                stat["heavy_tail_count"] += int(dist["heavy_tail_detected"])
                stat["grades"].append(usability["grade"])

        summary_rows = []
        for feature_name, stat in feature_stats.items():
            summary_rows.append({
                "feature_name": feature_name,
                "period_count": len(stat["periods"]),
                "avg_mae": float(np.mean(stat["mae"])),
                "avg_rmse": float(np.mean(stat["rmse"])),
                "avg_mbe": float(np.mean(stat["mbe"])),
                "normal_ratio": float(stat["normal_count"] / max(len(stat["periods"]), 1)),
                "heavy_tail_ratio": float(stat["heavy_tail_count"] / max(len(stat["periods"]), 1)),
                "worst_grade": max(
                    stat["grades"],
                    key=lambda x: ["RELIABLE", "DEGRADED", "UNRELIABLE", "INVALID"].index(x)
                ) if stat["grades"] else "UNKNOWN",
            })

        summary_rows.sort(key=lambda row: row["avg_rmse"], reverse=True)
        return {
            "feature_rows": summary_rows,
            "n_periods": len(results_by_period),
        }
    
    def _print_batch_summary(self,
                             df: pd.DataFrame,
                             results: List[AttributionResult]) -> None:
        """Print summary statistics for batch attribution."""
        
        print("\n" + "=" * 60)
        print("Batch Attribution Summary")
        print("=" * 60)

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
        sorted_constraints = sorted(
            constraint_freq.items(),
            key=lambda x: x[1]['count'],
            reverse=True
        )
        print(f"\n[High-Frequency Sensitive Constraints Across Periods] ({len(results)} periods)")
        for name, stats in sorted_constraints[:5]:
            freq_pct = stats['count'] / len(results) * 100
            avg_score = np.mean(stats['avg_score'])
            avg_dual = np.mean(stats['avg_dual_change'])
            print(f"\n  {name}:")
            print(f"    Frequency: {stats['count']}/{len(results)} ({freq_pct:.1f}%)")
            print(f"    Average sensitivity: {avg_score:.3f}")
            print(f"    Average dual change: {avg_dual:.2f}")
            print(f"    Cumulative active-set change: {stats['total_binding_change']} intervals")

        # Objective-difference statistics
        if 'objective_diff' in df.columns:
            print(f"\n[Objective Difference Statistics]")
            print(f"  Mean: {df['objective_diff'].mean():+.2f}")
            print(f"  Standard deviation: {df['objective_diff'].std():.2f}")
            print(f"  Max: {df['objective_diff'].max():+.2f}")
            print(f"  Min: {df['objective_diff'].min():+.2f}")

        if self.last_batch_bias_summary.get("feature_rows"):
            print(f"\n[Batch Forecast Bias Summary]")
            for row in self.last_batch_bias_summary["feature_rows"][:10]:
                print(
                    f"  {row['feature_name']}: avg_MAE={row['avg_mae']:.2f}, "
                    f"avg_RMSE={row['avg_rmse']:.2f}, avg_MBE={row['avg_mbe']:+.2f}, "
                    f"normal_ratio={row['normal_ratio']:.2f}, "
                    f"heavy_tail_ratio={row['heavy_tail_ratio']:.2f}, "
                    f"worst_grade={row['worst_grade']}"
                )

    @staticmethod
    def _print_batch_dataframe_rows(df: pd.DataFrame) -> None:
        """Print every field that would otherwise be written to the batch summary CSV."""
        print(f"\n[Batch Summary Rows]")

        if df.empty:
            print("  No batch summary rows are available.")
            return

        for _, row in df.iterrows():
            period_label = row.get("period", "unknown_period")
            print(f"\n  Period: {period_label}")
            for column, value in row.items():
                if column == "period":
                    continue
                if pd.isna(value):
                    continue
                if isinstance(value, (float, np.floating)):
                    print(f"    {column}: {value:.6g}")
                else:
                    print(f"    {column}: {value}")

    @staticmethod
    def _print_remaining_period_constraint_means(
        results_by_period: List[Tuple[str, AttributionResult]]
    ) -> None:
        max_constraints = 150
        print(f"\n[Top {max_constraints} Constraint Attribution Report Across Remaining Periods]")

        if not results_by_period:
            print("  No remaining periods.")
            return

        aggregated: Dict[str, Dict[str, Any]] = {}

        for period_id, result in results_by_period:
            for sens in result.constraint_sensitivities:
                name = sens.constraint_name
                if name not in aggregated:
                    aggregated[name] = {
                        "periods": [],
                        "objective_diff_abs": [],
                        "sensitivity_scores": [],
                        "dual_max_changes": [],
                        "dual_mean_changes": [],
                        "binding_changes": [],
                        "slack_max_ratios": [],
                        "slack_mean_ratios": [],
                        "priority_counts": {"HIGH": 0, "MEDIUM": 0, "LOW": 0},
                        "diagnosis_counts": {},
                        "recommendation_counts": {},
                    }

                stats = aggregated[name]
                stats["periods"].append(period_id)
                stats["objective_diff_abs"].append(abs(result.summary.get("objective_diff", 0.0)))
                stats["sensitivity_scores"].append(sens.sensitivity_score)
                stats["dual_max_changes"].append(abs(sens.dual_max_change))
                stats["dual_mean_changes"].append(abs(sens.dual_mean_change))
                stats["binding_changes"].append(abs(sens.binding_change))
                stats["slack_max_ratios"].append(abs(sens.slack_max_change_ratio))
                stats["slack_mean_ratios"].append(abs(sens.slack_mean_change_ratio))
                stats["priority_counts"][sens.priority] = stats["priority_counts"].get(sens.priority, 0) + 1
                stats["diagnosis_counts"][sens.diagnosis] = stats["diagnosis_counts"].get(sens.diagnosis, 0) + 1
                stats["recommendation_counts"][sens.recommendation] = stats["recommendation_counts"].get(sens.recommendation, 0) + 1

        if not aggregated:
            print("  No constraint sensitivities are available in the remaining periods.")
            return

        priority_order = {"HIGH": 3, "MEDIUM": 2, "LOW": 1}
        rows = []
        for constraint_name, stats in aggregated.items():
            dominant_priority = max(
                stats["priority_counts"],
                key=lambda item: priority_order.get(item, 0),
            )
            dominant_diagnosis = max(
                stats["diagnosis_counts"].items(),
                key=lambda item: item[1],
            )[0]
            dominant_recommendation = max(
                stats["recommendation_counts"].items(),
                key=lambda item: item[1],
            )[0]
            rows.append({
                "constraint_name": constraint_name,
                "period_count": len(stats["periods"]),
                "avg_objective_impact_abs": float(np.mean(stats["objective_diff_abs"])),
                "avg_sensitivity": float(np.mean(stats["sensitivity_scores"])),
                "max_sensitivity": float(np.max(stats["sensitivity_scores"])),
                "avg_abs_dual_max_change": float(np.mean(stats["dual_max_changes"])),
                "avg_abs_dual_mean_change": float(np.mean(stats["dual_mean_changes"])),
                "avg_abs_binding_change": float(np.mean(stats["binding_changes"])),
                "avg_abs_slack_max_ratio": float(np.mean(stats["slack_max_ratios"])),
                "avg_abs_slack_mean_ratio": float(np.mean(stats["slack_mean_ratios"])),
                "priority_counts": stats["priority_counts"],
                "dominant_priority": dominant_priority,
                "dominant_diagnosis": dominant_diagnosis,
                "dominant_recommendation": dominant_recommendation,
                "sample_periods": stats["periods"][:5],
            })

        rows.sort(
            key=lambda row: (
                row["avg_sensitivity"],
                row["period_count"],
                row["max_sensitivity"],
            ),
            reverse=True,
        )

        shown_rows = rows[:max_constraints]
        print(
            f"  Aggregated from {len(results_by_period)} remaining periods; "
            f"showing top {len(shown_rows)} of {len(rows)} constraints by average sensitivity."
        )

        for idx, row in enumerate(shown_rows, start=1):
            priority_counts = row["priority_counts"]
            print(f"\n  [{idx}] {row['constraint_name']}")
            print(
                f"    Average sensitivity: {row['avg_sensitivity']:.3f} | "
                f"Max sensitivity: {row['max_sensitivity']:.3f} | "
                f"Dominant priority: {row['dominant_priority']}"
            )
            print(
                f"    Covered periods: {row['period_count']} | "
                f"Average |objective_diff|: {row['avg_objective_impact_abs']:,.2f}"
            )
            print(
                f"    Average changes: dual_max={row['avg_abs_dual_max_change']:.3f}, "
                f"dual_mean={row['avg_abs_dual_mean_change']:.3f}, "
                f"binding={row['avg_abs_binding_change']:.3f}, "
                f"slack_max_ratio={row['avg_abs_slack_max_ratio']:.3f}, "
                f"slack_mean_ratio={row['avg_abs_slack_mean_ratio']:.3f}"
            )
            print(
                f"    Priority counts: HIGH={priority_counts.get('HIGH', 0)}, "
                f"MEDIUM={priority_counts.get('MEDIUM', 0)}, "
                f"LOW={priority_counts.get('LOW', 0)}"
            )
            print(f"    Representative diagnosis: {row['dominant_diagnosis']}")
            print(f"    Representative recommendation: {row['dominant_recommendation']}")
            print(f"    Sample periods: {row['sample_periods']}")

    def _print_pooled_forecast_analysis(self) -> None:
        print(f"\n[Pooled Forecast-vs-Actual Statistical Analysis Across All Periods]")

        if not self.last_batch_pooled_bias_analysis:
            print("  No pooled forecast analysis is available.")
            return

        self.attributor._print_forecast_analysis_sections(
            self.last_batch_pooled_forecast_errors,
            self.last_batch_pooled_bias_analysis,
        )

    def print_batch_report(self, df: pd.DataFrame) -> None:
        print("\n" + "=" * 60)
        print("Batch Forecast Statistical Analysis Report")
        print("=" * 60)

        if df.empty or not self.last_batch_pooled_bias_analysis:
            print("No successful forecast statistical analysis results are available.")
            return

        valid_periods = int(df["error"].isna().sum()) if "error" in df.columns else len(df)
        print(f"\n[Included Periods]")
        print(f"  Successful periods used for pooled forecast statistics: {valid_periods}")

        self._print_pooled_forecast_analysis()

        # NOTE:
        # The following batch attribution-analysis sections are intentionally disabled,
        # leaving only forecast statistical analysis in batch mode.
        #
        # print(f"\n[Per-Period Objective Summary] ({len(self.last_results_by_period)} periods)")
        # for period_id, result in self.last_results_by_period:
        #     s = result.summary
        #     print(
        #         f"  {period_id}: objective_diff={s['objective_diff']:+,.2f}, "
        #         f"top_constraint={s['top_sensitive_constraint']}, "
        #         f"worst_forecast={s['worst_forecast_variable']}"
        #     )
        #
        # print(f"\n[Optimization Model Attribution Across Periods]")
        # self._print_batch_summary(df, [r for _, r in self.last_results_by_period])
        # self._print_batch_dataframe_rows(df)
        #
        # ranked_results = self._rank_periods_by_objective_impact(self.last_results_by_period)
        # detailed_results = ranked_results[:6]
        # remaining_results = ranked_results[6:]
        #
        # print(
        #     f"\n[Detailed Attribution Reports for Top {len(detailed_results)} "
        #     f"Objective-Impact Periods]"
        # )
        # for period_id, result in detailed_results:
        #     print("\n" + "-" * 60)
        #     print(
        #         f"Detailed Attribution Report for Period {period_id} "
        #         f"(|objective_diff|={abs(result.summary.get('objective_diff', 0.0)):,.2f})"
        #     )
        #     print("-" * 60)
        #     self.attributor._print_report_body(result, include_forecast_analysis=False)
        #
        # self._print_remaining_period_constraint_means(remaining_results)

        print("\n" + "=" * 60)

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

# ============================================================
# 归因分析：边界条件构建与统一求解入口
# ============================================================

DEFAULT_PJM_UNIT_PARAMS = {
    "P_dis_max": 50.0,
    "P_ch_max": 50.0,
    "E_max": 200.0,
    "SOC_min": 0.00,
    "SOC_max": 1.00,
    "SOC_init": 0.00,
    "eta_ch": float(np.sqrt(0.85)),
    "eta_dis": float(np.sqrt(0.85)),
    "P_PV_cap": 150.0,
    "c_curt": 0.0,
    "P_POI_max": 100.0,
    "P_POI_imp_max": 50.0,
    "dt_DA": 1.0,
    "alpha": 1.00,
    "c_deg": 5.0,
    "dP_ramp": 30.0,
    "dt_RT": 0.5,
}


def _upsample_hourly_to_rt(hourly: np.ndarray) -> np.ndarray:
    """将 24 点小时序列扩展为 48 点 30 分钟序列（每小时重复两次）。"""
    hourly = np.asarray(hourly, dtype=float).reshape(-1)
    if hourly.size != 24:
        raise ValueError(f"Expected 24 hourly values, got {hourly.size}")
    return np.repeat(hourly, 2)


def _boundary_to_stage_params(boundary_conditions: Dict) -> Tuple[Dict, Dict]:
    """将统一边界条件拆分为日前/实时两阶段参数字典。"""
    bc = dict(boundary_conditions)
    unit = {k: bc[k] for k in DEFAULT_PJM_UNIT_PARAMS if k in bc}

    params_da = {
        **unit,
        "lambda_DA": np.asarray(bc["lambda_DA"], dtype=float),
        "f_PV_DA": np.asarray(bc["f_PV_DA"], dtype=float),
    }
    params_rt = {
        **unit,
        "lambda_RT": np.asarray(bc["lambda_RT"], dtype=float),
        "f_PV_RT": np.asarray(bc["f_PV_RT"], dtype=float),
    }
    return params_da, params_rt


def solve_pjm_storage_pv(boundary_conditions: dict) -> dict:
    """
    归因分析用统一求解入口：boundary_conditions -> 两阶段优化 -> 可提取状态的结果字典。

    返回字典包含 `_model_da` / `_model`（两阶段 Gurobi 模型）与合计目标值 `objective`。
    状态提取时会合并日前+实时约束，用于约束敏感度分析。
    """
    params_da, params_rt = _boundary_to_stage_params(boundary_conditions)
    summary = solve_two_stage_optimization(params_da, params_rt)
    result_da = summary["result_da"]
    result_rt = summary["result_rt"]
    total_objective = float(result_da["obj_value"]) + float(result_rt["obj_value"])
    return {
        "status": result_rt["status"],
        "objective": total_objective,
        "obj_da": float(result_da["obj_value"]),
        "obj_rt": float(result_rt["obj_value"]),
        "_model_da": result_da["_model"],
        "_model": result_rt["_model"],
        "result_da": result_da,
        "result_rt": result_rt,
    }


def build_pjm_boundary_conditions(
    date: str,
    data_root: Optional[Path] = None,
    unit_params: Optional[Dict] = None,
) -> Tuple[Dict, Dict]:
    """
    由单日 PJM 数据构建预测/真实边界条件，用于归因对比。

    预测场景：日前/实时电价与光伏采用预测列（实时电价由真实值代替）；
    真实场景：采用实际出清/观测列。
    """
    data_root = data_root or ((Path(__file__).resolve().parents[2] / _workspace.resolve_path('code/data/market_data/PJM')))
    month_tag = date[:6]
    price_dir = data_root / "PRICE" / month_tag
    pv_dir = data_root / "PV" / month_tag

    da_price_path = price_dir / f"{date}_damlbmp_pjm.csv"
    rt_price_path = price_dir / f"{date}_realtime_pjm_30min.csv"
    da_pv_path = pv_dir / f"{date}_da_nasa_power_pv_estimate.csv"
    rt_pv_path = pv_dir / f"{date}_nasa_power_pv_estimate.csv"
    missing = [p for p in (da_price_path, rt_price_path, da_pv_path, rt_pv_path) if not p.is_file()]
    if missing:
        raise FileNotFoundError(f"Missing PJM input file(s) for {date}: {missing}")

    df_da_price = _workspace.mapped_call(pd.read_csv, [0], da_price_path)
    df_rt_price = _workspace.mapped_call(pd.read_csv, [0], rt_price_path)
    df_da_pv = _workspace.mapped_call(pd.read_csv, [0], da_pv_path)
    df_rt_pv = _workspace.mapped_call(pd.read_csv, [0], rt_pv_path)

    lambda_da_forecast = df_da_price["LBMP_forecast ($/MWHr)"].values
    lambda_da_actual = df_da_price["LBMP ($/MWHr)"].values
    lambda_rt_forecast = df_rt_price["LBMP_realtime_forecast ($/MWHr)"].values
    lambda_rt_actual = df_rt_price["LBMP ($/MWHr)"].values

    f_pv_da_forecast = df_da_pv["capacity_factor_ac_forecast"].values
    f_pv_da_actual = df_da_pv["capacity_factor_ac"].values
    f_pv_rt_forecast = df_rt_pv["capacity_factor_ac_realtime_forecast"].values
    f_pv_rt_actual = df_rt_pv["capacity_factor_ac"].values

    unit = dict(DEFAULT_PJM_UNIT_PARAMS)
    if unit_params:
        unit.update(unit_params)

    predicted_conditions = {
        **unit,
        "lambda_DA": lambda_da_forecast,
        "lambda_RT": lambda_rt_forecast,
        "f_PV_DA": f_pv_da_forecast,
        "f_PV_RT": f_pv_rt_forecast,
    }
    actual_conditions = {
        **unit,
        "lambda_DA": lambda_da_actual,
        "lambda_RT": lambda_rt_actual,
        "f_PV_DA": f_pv_da_actual,
        "f_PV_RT": f_pv_rt_actual,
    }
    return predicted_conditions, actual_conditions

# =============================================================================
# Entry point：归因分析
# =============================================================================
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="PJM Storage+PV attribution analysis")
    parser.add_argument("--date", type=str, default="20250601", help="Single date YYYYMMDD")
    parser.add_argument(
        "--batch_dates",
        type=str,
        default="",
        help="Comma-separated dates for batch attribution, e.g. 20250601,20250602",
    )
    parser.add_argument(
        "--timestamp",
        type=str,
        default="",
        help="Optional fixed timestamp tag for output filenames, e.g. 20260526_120000",
    )
    parser.add_argument(
        "--data_root",
        type=str,
        default="",
        help="Optional PJM data root (defaults to <repo>/data/PJM)",
    )
    args = parser.parse_args()

    data_root = Path(args.data_root) if args.data_root else None
    ts = args.timestamp or datetime.now().strftime("%Y%m%d_%H%M%S")
    report_dir = _workspace.WorkspacePath(_workspace.resolve_path('code/attribution/results/PJM/storage_pv/legacy_llm/attribution/Storage+PV'))
    report_dir.mkdir(parents=True, exist_ok=True)

    attributor = StrategyModelAttributor(solve_pjm_storage_pv)
    batch_dates = [d.strip() for d in args.batch_dates.split(",") if d.strip()]

    if batch_dates:
        history = []
        period_ids = []
        for batch_date in batch_dates:
            try:
                pred, true = build_pjm_boundary_conditions(batch_date, data_root=data_root)
                history.append((pred, true))
                period_ids.append(batch_date)
            except FileNotFoundError as exc:
                print(f"Skip {batch_date}: {exc}")

        if not history:
            raise SystemExit("No valid dates found for batch attribution.")

        batch_attributor = BatchAttributor(solve_pjm_storage_pv)
        batch_df = batch_attributor.run_batch(history, period_ids=period_ids)
        report_path = report_dir / f"batch_attribution_report_{ts}.md"
        with _workspace.open_file(report_path, "w", encoding="utf-8") as f:
            with redirect_stdout(f):
                batch_attributor.print_batch_report(batch_df)
        print(f"Batch attribution report saved to: {report_path}")
    else:
        predicted_conditions, actual_conditions = build_pjm_boundary_conditions(
            args.date,
            data_root=data_root,
        )
        result = attributor.attribute(predicted_conditions, actual_conditions)
        report_path = report_dir / f"attribution_report_{ts}.md"
        with _workspace.open_file(report_path, "w", encoding="utf-8") as f:
            with redirect_stdout(f):
                attributor.print_report(result)
        print(f"Single-period attribution report saved to: {report_path}")
