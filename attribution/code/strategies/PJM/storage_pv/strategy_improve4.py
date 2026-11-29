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
import gurobipy as gp
from gurobipy import GRB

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

        ---- [Change 1] 新增稳健化参数 ----
        - c_DA_commit    : float, DA commitment-risk penalty coefficient
        - c_DA_PV_slack  : float, penalty coefficient for DA firm-PV slack
        - w_lambda_DA    : float, DA price shrinkage factor
        - m_ch_DA        : float or np.ndarray(24,), DA charging safety margin
        - R_DA_min       : float or np.ndarray(24,), minimum DA deliverability reserve
        可选：
        - lambda_bias_DA : float, 默认75.07
        - f_bias_PV_DA   : float, 默认0.05
        - m_PV_low       : float, 默认0.05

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

    # [Change 1] 解析DA稳健化/偏差修正参数
    c_DA_commit   = params_da['c_DA_commit']
    c_DA_PV_slack = params_da['c_DA_PV_slack']
    w_lambda_DA   = params_da['w_lambda_DA']
    lambda_bias_DA = params_da.get('lambda_bias_DA', 75.07)
    f_bias_PV_DA   = params_da.get('f_bias_PV_DA', 0.05)
    m_PV_low       = params_da.get('m_PV_low', 0.05)

    m_ch_DA_raw  = params_da['m_ch_DA']
    R_DA_min_raw = params_da['R_DA_min']

    m_ch_DA = np.full(T_DA, float(m_ch_DA_raw)) if np.isscalar(m_ch_DA_raw) else np.asarray(m_ch_DA_raw, dtype=float)
    R_DA_min = np.full(T_DA, float(R_DA_min_raw)) if np.isscalar(R_DA_min_raw) else np.asarray(R_DA_min_raw, dtype=float)

    assert f_PV_DA.shape[0] == T_DA, f"f_PV_DA 长度应为 {T_DA}, 实际为 {f_PV_DA.shape[0]}"
    assert lambda_DA.shape[0] == T_DA, f"lambda_DA 长度应为 {T_DA}, 实际为 {lambda_DA.shape[0]}"
    assert m_ch_DA.shape[0] == T_DA, f"m_ch_DA 长度应为 {T_DA}, 实际为 {m_ch_DA.shape[0]}"
    assert R_DA_min.shape[0] == T_DA, f"R_DA_min 长度应为 {T_DA}, 实际为 {R_DA_min.shape[0]}"

    # [Change 1] DA预测修正与稳健下包络
    lambda_DA_corr = lambda_DA - lambda_bias_DA
    lambda_DA_eff = w_lambda_DA * lambda_DA_corr
    f_PV_DA_corr = np.maximum(0.0, f_PV_DA - f_bias_PV_DA)
    f_PV_DA_rob = np.maximum(0.0, f_PV_DA_corr - m_PV_low)

    # [Change 1] 使用修正后的光伏可用出力与firm基线
    P_PV_total_DA = f_PV_DA_corr * P_PV_cap
    P_PV_firm_DA = f_PV_DA_rob * P_PV_cap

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

    # [Change 2] 新增DA稳健变量：保留备用、风险代理、PV slack
    R_DA       = model.addVars(T_set, lb=0.0, name="R_DA")
    Q_risk_DA  = model.addVars(T_set, lb=0.0, name="Q_risk_DA")
    S_PV_DA    = model.addVars(T_set, lb=0.0, name="S_PV_DA")

    # ========== 3. 定义约束 ==========

    # C1-DA. 日前光伏功率平衡
    model.addConstrs(
        (P_PV_DA[t] + P_PV2B_DA[t] + P_curt_DA[t] == P_PV_total_DA[t]
         for t in T_set),
        name="C1_DA_PV_balance"
    )

    # [Change 3] C2-DA. 基于robust firm PV基线的must-offer约束，允许slack并处罚
    model.addConstrs(
        (P_PV_DA[t] + P_PV2B_DA[t] + S_PV_DA[t] >= alpha * P_PV_firm_DA[t]
         for t in T_set),
        name="C2_DA_PV_must_offer_robust"
    )

    # [Change 3] C3-DA. Reserve-aware discharge power limit
    model.addConstrs(
        (P_dis_DA[t] + R_DA[t] <= u_DA[t] * P_dis_max for t in T_set),
        name="C3_DA_dis_limit_reserve"
    )

    # [Change 3] C4-DA. Charging power limit with safety margin
    model.addConstrs(
        (P_ch_DA[t] + P_PV2B_DA[t] <= (1 - u_DA[t]) * max(0.0, P_ch_max - m_ch_DA[t])
         for t in T_set),
        name="C4_DA_ch_limit_margin"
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

    # [Change 3] C8-DA. Reserve-aware POI正向注入限制
    model.addConstrs(
        (P_PV_DA[t] + P_dis_DA[t] - P_ch_DA[t] + R_DA[t] <= P_POI_max
         for t in T_set),
        name="C8_DA_POI_export_reserve"
    )

    # C9-DA. 日前POI反向取电限制
    model.addConstrs(
        (P_ch_DA[t] - P_PV_DA[t] - P_dis_DA[t] <= P_POI_imp_max
         for t in T_set),
        name="C9_DA_POI_import"
    )

    # [Change 3] C10-DA. Minimum deliverability reserve
    model.addConstrs(
        (R_DA[t] >= R_DA_min[t] for t in T_set),
        name="C10_DA_min_reserve"
    )

    # [Change 3] C11/C12-DA. Commitment-risk proxy linearization:
    # Q_risk_DA[t] >= P_net_DA[t] - P_PV_firm_DA[t]
    model.addConstrs(
        (Q_risk_DA[t] >= P_PV_DA[t] + P_dis_DA[t] - P_ch_DA[t] - P_PV_firm_DA[t]
         for t in T_set),
        name="C11_DA_commit_risk_proxy"
    )

    # C13-DA. 非负约束（已通过变量lb=0实现）

    # ========== 4. 定义目标函数 ==========
    # [Change 4] 稳健日前目标函数：
    # max Σ [λ_DA_eff·P_net_DA·Δt - c_curt·P_curt·Δt
    #        - c_DA_commit·Q_risk·Δt - c_DA_PV_slack·S_PV·Δt]
    obj_DA = gp.quicksum(
        lambda_DA_eff[t] * (P_PV_DA[t] + P_dis_DA[t] - P_ch_DA[t]) * dt_DA
        - c_curt * P_curt_DA[t] * dt_DA
        - c_DA_commit * Q_risk_DA[t] * dt_DA
        - c_DA_PV_slack * S_PV_DA[t] * dt_DA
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

    # [Change 2] 提取新增DA变量结果
    R_DA_val       = np.array([R_DA[t].X      for t in T_set])
    Q_risk_DA_val  = np.array([Q_risk_DA[t].X for t in T_set])
    S_PV_DA_val    = np.array([S_PV_DA[t].X   for t in T_set])

    # 传递给Stage 2的核心常数：日前净注入承诺
    P_net_DA_tilde = P_PV_DA_val + P_dis_DA_val - P_ch_DA_val

    result_da = {
        'status'           : 'Optimal',
        'obj_value'        : model.ObjVal,
        'P_dis_DA'         : P_dis_DA_val,
        'P_ch_DA'          : P_ch_DA_val,
        'SOC_DA'           : SOC_DA_val,
        'P_PV_DA'          : P_PV_DA_val,
        'P_PV2B_DA'        : P_PV2B_DA_val,
        'P_curt_DA'        : P_curt_DA_val,
        'u_DA'             : u_DA_val,
        # [Change 2] 新增输出
        'R_DA'             : R_DA_val,
        'Q_risk_DA'        : Q_risk_DA_val,
        'S_PV_DA'          : S_PV_DA_val,
        # [Change 1] 输出修正后的输入/中间量，便于追踪
        'lambda_DA_corr'   : lambda_DA_corr,
        'lambda_DA_eff'    : lambda_DA_eff,
        'f_PV_DA_corr'     : f_PV_DA_corr,
        'f_PV_DA_rob'      : f_PV_DA_rob,
        'P_PV_total_DA'    : P_PV_total_DA,
        'P_PV_firm_DA'     : P_PV_firm_DA,
        'P_net_DA_tilde'   : P_net_DA_tilde,   # ★ 传递给Stage 2
    }
    return result_da

# ============================================================
# Stage 2: 实时市场调度优化模型（滚动优化）
# ============================================================
def solve_real_time_stage(params_rt, P_net_DA_tilde):
    """
    第二次优化：实时市场调度（滚动时域求解）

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

        ---- [Change 5] 新增RT稳健/滚动参数 ----
        - c_dev_pos    : float, RT penalty coefficient for positive deviation
        - c_dev_neg    : float, RT penalty coefficient for negative deviation
        - w_lambda_RT  : float, RT price shrinkage factor
        可选：
        - lambda_bias_RT : float, 默认21.16
        - f_bias_PV_RT   : float, 默认0.01
        - H              : int, 滚动时域长度，默认4

    P_net_DA_tilde : np.ndarray(24,)
        来自Stage 1的日前净注入承诺（常数参数）

    Returns
    -------
    result_rt : dict
        包含实时滚动优化结果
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

    # [Change 5] 解析RT稳健/滚动参数
    c_dev_pos     = params_rt['c_dev_pos']
    c_dev_neg     = params_rt['c_dev_neg']
    w_lambda_RT   = params_rt['w_lambda_RT']
    lambda_bias_RT = params_rt.get('lambda_bias_RT', 21.16)
    f_bias_PV_RT   = params_rt.get('f_bias_PV_RT', 0.01)
    H              = int(params_rt.get('H', 4))

    P_net_DA_tilde = np.asarray(P_net_DA_tilde)
    assert P_net_DA_tilde.shape[0] == T_DA, \
        f"P_net_DA_tilde 长度应为 {T_DA}, 实际为 {P_net_DA_tilde.shape[0]}"
    assert f_PV_RT.shape[0] == T_RT, f"f_PV_RT 长度应为 {T_RT}, 实际为 {f_PV_RT.shape[0]}"
    assert lambda_RT.shape[0] == T_RT, f"lambda_RT 长度应为 {T_RT}, 实际为 {lambda_RT.shape[0]}"
    assert 1 <= H <= T_RT, f"H 应在 1 到 {T_RT} 之间，实际为 {H}"

    # [Change 5] RT预测修正与价格收缩
    lambda_RT_corr = lambda_RT - lambda_bias_RT
    lambda_RT_eff = w_lambda_RT * lambda_RT_corr
    f_PV_RT_corr = np.maximum(0.0, f_PV_RT - f_bias_PV_RT)

    # [Change 5] 实时光伏总可用出力（修正后）
    P_PV_total_RT = f_PV_RT_corr * P_PV_cap

    # ========== 2. 滚动优化结果容器 ==========
    # [Change 7] 改为48步滚动实现，只执行每次滚动窗口的首时段决策
    P_dis_RT_val   = np.zeros(T_RT)
    P_ch_RT_val    = np.zeros(T_RT)
    SOC_RT_val     = np.zeros(T_RT)
    P_PV_RT_val    = np.zeros(T_RT)
    P_PV2B_RT_val  = np.zeros(T_RT)
    P_curt_RT_val  = np.zeros(T_RT)
    u_RT_val       = np.zeros(T_RT)
    dP_pos_val     = np.zeros(T_RT)   # [Change 6]
    dP_neg_val     = np.zeros(T_RT)   # [Change 6]
    P_net_RT_val   = np.zeros(T_RT)
    dP_net_val     = np.zeros(T_RT)
    window_obj_val = np.zeros(T_RT)

    current_soc = SOC_init
    prev_dis = None
    prev_ch = None

    # ========== 3. 滚动求解 ==========
    for k in Tau_set:
        H_end = min(k + H, T_RT)
        H_list = list(range(k, H_end))
        local_idx = range(len(H_list))

        model = gp.Model(f"Stage2_RealTime_Rolling_k{k}")
        model.setParam('OutputFlag', 1)

        # 决策变量
        P_dis_RT   = model.addVars(local_idx, lb=0.0, name="P_dis_RT")
        P_ch_RT    = model.addVars(local_idx, lb=0.0, name="P_ch_RT")
        SOC_RT     = model.addVars(local_idx, lb=SOC_min, ub=SOC_max, name="SOC_RT")
        P_PV_RT    = model.addVars(local_idx, lb=0.0, name="P_PV_RT")
        P_PV2B_RT  = model.addVars(local_idx, lb=0.0, name="P_PV2B_RT")
        P_curt_RT  = model.addVars(local_idx, lb=0.0, name="P_curt_RT")
        u_RT       = model.addVars(local_idx, vtype=GRB.BINARY, name="u_RT")

        # [Change 6] 新增偏差分解变量
        dP_pos     = model.addVars(local_idx, lb=0.0, name="dP_pos")
        dP_neg     = model.addVars(local_idx, lb=0.0, name="dP_neg")

        # ---------- 约束 ----------

        # C1-RT. 实时光伏功率平衡（修正后可用光伏）
        model.addConstrs(
            (P_PV_RT[i] + P_PV2B_RT[i] + P_curt_RT[i] == P_PV_total_RT[H_list[i]]
             for i in local_idx),
            name="C1_RT_PV_balance"
        )

        # C2-RT. 实时放电功率上限
        model.addConstrs(
            (P_dis_RT[i] <= u_RT[i] * P_dis_max for i in local_idx),
            name="C2_RT_dis_limit"
        )

        # C3-RT. 实时充电功率上限（含光伏直充）
        model.addConstrs(
            (P_ch_RT[i] + P_PV2B_RT[i] <= (1 - u_RT[i]) * P_ch_max
             for i in local_idx),
            name="C3_RT_ch_limit"
        )

        # C4-RT. 实时放电功率爬坡约束 |P_dis(τ) - P_dis(τ-1)| ≤ ΔP_ramp
        # [Change 7] 滚动窗口首时段与上一已执行时段衔接
        if prev_dis is not None:
            model.addConstr(P_dis_RT[0] - prev_dis <= dP_ramp, name="C4_RT_dis_ramp_up_init")
            model.addConstr(prev_dis - P_dis_RT[0] <= dP_ramp, name="C4_RT_dis_ramp_down_init")
        model.addConstrs(
            (P_dis_RT[i] - P_dis_RT[i - 1] <= dP_ramp
             for i in local_idx if i >= 1),
            name="C4_RT_dis_ramp_up"
        )
        model.addConstrs(
            (P_dis_RT[i - 1] - P_dis_RT[i] <= dP_ramp
             for i in local_idx if i >= 1),
            name="C4_RT_dis_ramp_down"
        )

        # C5-RT. 实时充电功率爬坡约束 |P_ch(τ) - P_ch(τ-1)| ≤ ΔP_ramp
        # [Change 7] 滚动窗口首时段与上一已执行时段衔接
        if prev_ch is not None:
            model.addConstr(P_ch_RT[0] - prev_ch <= dP_ramp, name="C5_RT_ch_ramp_up_init")
            model.addConstr(prev_ch - P_ch_RT[0] <= dP_ramp, name="C5_RT_ch_ramp_down_init")
        model.addConstrs(
            (P_ch_RT[i] - P_ch_RT[i - 1] <= dP_ramp
             for i in local_idx if i >= 1),
            name="C5_RT_ch_ramp_up"
        )
        model.addConstrs(
            (P_ch_RT[i - 1] - P_ch_RT[i] <= dP_ramp
             for i in local_idx if i >= 1),
            name="C5_RT_ch_ramp_down"
        )

        # C6-RT. 实时SOC动态方程（滚动窗口初值为current_soc）
        for i in local_idx:
            soc_prev = current_soc if i == 0 else SOC_RT[i - 1]
            model.addConstr(
                SOC_RT[i] == soc_prev
                + (eta_ch * (P_ch_RT[i] + P_PV2B_RT[i])
                   - P_dis_RT[i] / eta_dis) * dt_RT / E_max,
                name=f"C6_RT_SOC_dyn_{i}"
            )

        # C7-RT. 实时SOC边界（已通过变量lb/ub实现）

        # C8-RT. 滚动窗口初始SOC（已嵌入C6-RT动态方程）

        # C9-RT. 实时POI正向注入限制
        model.addConstrs(
            (P_PV_RT[i] + P_dis_RT[i] - P_ch_RT[i] <= P_POI_max
             for i in local_idx),
            name="C9_RT_POI_export"
        )

        # C10-RT. 实时POI反向取电限制
        model.addConstrs(
            (P_ch_RT[i] - P_PV_RT[i] - P_dis_RT[i] <= P_POI_imp_max
             for i in local_idx),
            name="C10_RT_POI_import"
        )

        # [Change 8] C12-RT. 偏差分解等式
        model.addConstrs(
            (
                (P_PV_RT[i] + P_dis_RT[i] - P_ch_RT[i]) - P_net_DA_tilde[t_of_tau(H_list[i])]
                == dP_pos[i] - dP_neg[i]
                for i in local_idx
            ),
            name="C12_RT_dev_decomp"
        )

        # C13-RT. 偏差非负性（已通过变量lb=0实现）
        # C14-RT. 非负约束和二进制约束（已通过变量定义实现）

        # ---------- 目标函数 ----------
        # [Change 8] 偏差风险控制滚动目标：
        # max Σ [ λ_RT_eff·(dP_pos-dP_neg)·Δt
        #         - c_dev_pos·dP_pos·Δt - c_dev_neg·dP_neg·Δt
        #         - (c_deg/2)·(P_dis+P_ch+P_PV2B)·Δt
        #         - c_curt·P_curt·Δt ]
        obj_RT = gp.quicksum(
            lambda_RT_eff[H_list[i]] * (dP_pos[i] - dP_neg[i]) * dt_RT
            - c_dev_pos * dP_pos[i] * dt_RT
            - c_dev_neg * dP_neg[i] * dt_RT
            - (c_deg / 2.0) * (P_dis_RT[i] + P_ch_RT[i] + P_PV2B_RT[i]) * dt_RT
            - c_curt * P_curt_RT[i] * dt_RT
            for i in local_idx
        )
        model.setObjective(obj_RT, GRB.MAXIMIZE)

        # ---------- 求解 ----------
        model.optimize()

        if model.status != GRB.OPTIMAL:
            raise RuntimeError(f"Stage 2 在滚动步 k={k} 未找到最优解，状态码: {model.status}")

        # [Change 7] 只实施首时段决策
        P_dis_RT_val[k]  = P_dis_RT[0].X
        P_ch_RT_val[k]   = P_ch_RT[0].X
        SOC_RT_val[k]    = SOC_RT[0].X
        P_PV_RT_val[k]   = P_PV_RT[0].X
        P_PV2B_RT_val[k] = P_PV2B_RT[0].X
        P_curt_RT_val[k] = P_curt_RT[0].X
        u_RT_val[k]      = u_RT[0].X
        dP_pos_val[k]    = dP_pos[0].X
        dP_neg_val[k]    = dP_neg[0].X
        window_obj_val[k] = model.ObjVal

        # [Change 9] 计算实施首时段的净注入与偏差
        P_net_RT_val[k] = P_PV_RT_val[k] + P_dis_RT_val[k] - P_ch_RT_val[k]
        dP_net_val[k] = P_net_RT_val[k] - P_net_DA_tilde[t_of_tau(k)]

        # 更新滚动状态
        current_soc = SOC_RT_val[k]
        prev_dis = P_dis_RT_val[k]
        prev_ch = P_ch_RT_val[k]

    result_rt = {
        'status'         : 'Optimal',
        'obj_value'      : float(np.sum(window_obj_val)),
        'window_obj_value': window_obj_val,
        'P_dis_RT'       : P_dis_RT_val,
        'P_ch_RT'        : P_ch_RT_val,
        'SOC_RT'         : SOC_RT_val,
        'P_PV_RT'        : P_PV_RT_val,
        'P_PV2B_RT'      : P_PV2B_RT_val,
        'P_curt_RT'      : P_curt_RT_val,
        'u_RT'           : u_RT_val,
        # [Change 9] 新增偏差分解输出
        'dP_pos'         : dP_pos_val,
        'dP_neg'         : dP_neg_val,
        'P_net_RT'       : P_net_RT_val,
        'dP_net'         : dP_net_val,
        # [Change 5] 输出修正后的输入/中间量
        'lambda_RT_corr' : lambda_RT_corr,
        'lambda_RT_eff'  : lambda_RT_eff,
        'f_PV_RT_corr'   : f_PV_RT_corr,
        'P_PV_total_RT'  : P_PV_total_RT,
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
    print("Stage 2: 实时市场调度优化（滚动时域求解）")
    print("=" * 60)
    result_rt = solve_real_time_stage(params_rt, P_net_DA_tilde)

    summary = {
        'result_da': result_da,
        'result_rt': result_rt,
    }

    return summary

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


def _summarize_daily_market_regime(P_DA, P_RT, PV_DA, lambda_bias_DA):
    """用日前/实时价格形态与PV强度，粗略识别当天更适合稳健还是激进调度。"""
    P_DA = np.asarray(P_DA, dtype=float)
    P_RT = np.asarray(P_RT, dtype=float)
    PV_DA = np.asarray(PV_DA, dtype=float)

    lambda_DA_corr = P_DA - float(lambda_bias_DA)
    lambda_RT_corr = P_RT - 0.5 * float(lambda_bias_DA)

    top_pv_hours = min(6, PV_DA.shape[0])
    pv_top_mean = float(np.mean(np.sort(PV_DA)[-top_pv_hours:])) if top_pv_hours > 0 else 0.0

    return {
        'da_spread_q80_q20': float(np.quantile(lambda_DA_corr, 0.80) - np.quantile(lambda_DA_corr, 0.20)),
        'rt_spread_q85_q15': float(np.quantile(lambda_RT_corr, 0.85) - np.quantile(lambda_RT_corr, 0.15)),
        'negative_da_ratio': float(np.mean(lambda_DA_corr < 0.0)),
        'da_peak': float(np.max(lambda_DA_corr)),
        'pv_top_mean': pv_top_mean,
    }


def _select_hybrid_daily_profile(P_DA, P_RT, PV_DA, robust_profile, aggressive_profile, hybrid_rule):
    """
    在 robust / aggressive 两套参数之间做日级切换。
    aggressive 模式仅在“价差足够大 + 充电机会充足 + PV可兑现性尚可”的日子启用。
    """
    features = _summarize_daily_market_regime(
        P_DA=P_DA,
        P_RT=P_RT,
        PV_DA=PV_DA,
        lambda_bias_DA=robust_profile['lambda_bias_DA'],
    )

    signals = {
        'da_spread': features['da_spread_q80_q20'] >= hybrid_rule['da_spread_threshold'],
        'rt_spread': features['rt_spread_q85_q15'] >= hybrid_rule['rt_spread_threshold'],
        'negative_da_ratio': features['negative_da_ratio'] >= hybrid_rule['negative_da_ratio_threshold'],
        'da_peak': features['da_peak'] >= hybrid_rule['da_peak_threshold'],
        'pv_top_mean': features['pv_top_mean'] >= hybrid_rule['pv_top_mean_threshold'],
    }
    signal_count = sum(int(v) for v in signals.values())
    use_aggressive = signal_count >= hybrid_rule['min_signal_count']

    selected = dict(aggressive_profile if use_aggressive else robust_profile)
    meta = {
        'mode': 'aggressive' if use_aggressive else 'robust',
        'signal_count': signal_count,
        'signals': signals,
        'features': features,
    }
    return selected, meta


def _select_three_regime_daily_profile(
    P_DA,
    P_RT,
    PV_DA,
    robust_profile,
    aggressive_profile,
    defensive_profile,
    hybrid_rule,
    defensive_rule,
):
    """
    三档日级切换：
    1) aggressive: 高机会日，放松部分稳健项以争取更多收益；
    2) defensive: 低峰值/低波动日，进一步收紧 RT 响应，尽量降低坏日损失；
    3) robust: 默认模式。
    """
    aggressive_selected, aggressive_meta = _select_hybrid_daily_profile(
        P_DA=P_DA,
        P_RT=P_RT,
        PV_DA=PV_DA,
        robust_profile=robust_profile,
        aggressive_profile=aggressive_profile,
        hybrid_rule=hybrid_rule,
    )
    features = aggressive_meta['features']
    use_defensive = (
        aggressive_meta['mode'] == 'robust'
        and aggressive_meta['signal_count'] <= defensive_rule['low_signal_max']
        and features['da_peak'] <= defensive_rule['da_peak_max']
        and features['rt_spread_q85_q15'] <= defensive_rule['rt_spread_max']
    )
    if use_defensive:
        meta = dict(aggressive_meta)
        meta['mode'] = 'defensive'
        meta['defensive_rule_triggered'] = True
        return dict(defensive_profile), meta

    aggressive_meta = dict(aggressive_meta)
    aggressive_meta['defensive_rule_triggered'] = False
    return aggressive_selected, aggressive_meta


# =============================================================================
# Entry point
# =============================================================================
if __name__ == "__main__":
    import json
    import os
    Path = _workspace.WorkspacePath

    # ---------- PJM适用的示例物理参数 ----------
    # 这些数值来自公开资料，而不是随意设定：
    # 1) PJM/FERC组合资源示例：150 MW solar + 50 MW / 200 MWh 4-hour battery，
    #    MFO=150 MW，CIR=100 MW（用于此处POI正向注入约束）。
    #    Source: PJM ELCC/Combination Resource filing, ER23-1067-000, 2023-02-08.
    # 2) NREL ATB 2024：utility-scale PV-plus-battery采用4-hour LIB，
    #    grid-charging round-trip efficiency=85%。
    #    代码使用单一充/放电效率，因此采用对称拆分 sqrt(0.85)。
    # 3) PJM Markets Gateway User Guide：默认energy ramp rate为1.0 MW/min。
    #    实时模型步长为30 min，因此 dP_ramp = 30 MW/interval。
    BESS_POWER_MW = 50.0
    BESS_ENERGY_MWH = 200.0
    PV_CAPACITY_MW = 150.0
    POI_EXPORT_LIMIT_MW = 100.0
    POI_IMPORT_LIMIT_MW = 50.0
    BESS_ONE_WAY_EFFICIENCY = float(np.sqrt(0.85))
    RT_RAMP_LIMIT_MW_PER_INTERVAL = 30.0
    # ---------- 经 20250921-20251010 验证的 robust 默认参数 ----------
    # Stage 1：提高 DA 价格利用、适度恢复 firm-PV 下包络，并把高风险小时识别提前到更宽的时段。
    LAMBDA_BIAS_DA = 75.07
    F_BIAS_PV_DA = 0.05
    W_LAMBDA_DA = 0.20
    C_DA_COMMIT = 0.0
    C_DA_PV_SLACK = 100.0
    M_PV_LOW = 0.02
    M_CH_BASE_DA = 5.0
    M_CH_PEAK_DA = 5.0
    R_BASE_DA = 0.5
    R_PEAK_DA = 0.0
    HIGH_RISK_Q_DA = 0.60
    # Stage 2：继续提高 RT 价格利用权重、进一步减轻短缺偏差惩罚，并延长滚动窗口。
    LAMBDA_BIAS_RT = 21.16
    F_BIAS_PV_RT = 0.01
    W_LAMBDA_RT = 0.20
    C_DEV_POS = 0.0
    C_DEV_NEG = 10.0
    ROLLING_HORIZON_RT = 12

    # ---------- hybrid: 在 robust / aggressive / defensive 三档配置间按天切换 ----------
    HYBRID_ENABLE = True
    AGGR_W_LAMBDA_DA = 0.20
    AGGR_C_DA_COMMIT = 0.0
    AGGR_C_DA_PV_SLACK = 25.0
    AGGR_M_PV_LOW = 0.02
    AGGR_M_CH_BASE_DA = 2.5
    AGGR_M_CH_PEAK_DA = 5.0
    AGGR_R_BASE_DA = 0.0
    AGGR_R_PEAK_DA = 0.0
    AGGR_HIGH_RISK_Q_DA = 0.60
    AGGR_W_LAMBDA_RT = 0.15
    AGGR_C_DEV_POS = 0.0
    AGGR_C_DEV_NEG = 5.0
    AGGR_ROLLING_HORIZON_RT = 12

    DEF_W_LAMBDA_DA = 0.15
    DEF_C_DA_COMMIT = 0.0
    DEF_C_DA_PV_SLACK = 100.0
    DEF_M_PV_LOW = 0.04
    DEF_M_CH_BASE_DA = 5.0
    DEF_M_CH_PEAK_DA = 5.0
    DEF_R_BASE_DA = 0.5
    DEF_R_PEAK_DA = 0.0
    DEF_HIGH_RISK_Q_DA = 0.50
    DEF_W_LAMBDA_RT = 0.15
    DEF_C_DEV_POS = 0.0
    DEF_C_DEV_NEG = 10.0
    DEF_ROLLING_HORIZON_RT = 12

    HYBRID_DA_SPREAD_THRESHOLD = 90.0
    HYBRID_RT_SPREAD_THRESHOLD = 120.0
    HYBRID_NEGATIVE_DA_RATIO_THRESHOLD = 0.30
    HYBRID_DA_PEAK_THRESHOLD = 65.0
    HYBRID_PV_TOP_MEAN_THRESHOLD = 0.25
    HYBRID_MIN_SIGNAL_COUNT = 4

    DEFENSIVE_LOW_SIGNAL_MAX = 2
    DEFENSIVE_DA_PEAK_MAX = 20.0
    DEFENSIVE_RT_SPREAD_MAX = 80.0

    robust_profile = {
        'lambda_bias_DA': LAMBDA_BIAS_DA,
        'f_bias_PV_DA': F_BIAS_PV_DA,
        'w_lambda_DA': W_LAMBDA_DA,
        'c_DA_commit': C_DA_COMMIT,
        'c_DA_PV_slack': C_DA_PV_SLACK,
        'm_PV_low': M_PV_LOW,
        'm_ch_base_DA': M_CH_BASE_DA,
        'm_ch_peak_DA': M_CH_PEAK_DA,
        'r_base_DA': R_BASE_DA,
        'r_peak_DA': R_PEAK_DA,
        'high_risk_q_DA': HIGH_RISK_Q_DA,
        'lambda_bias_RT': LAMBDA_BIAS_RT,
        'f_bias_PV_RT': F_BIAS_PV_RT,
        'w_lambda_RT': W_LAMBDA_RT,
        'c_dev_pos': C_DEV_POS,
        'c_dev_neg': C_DEV_NEG,
        'rolling_horizon_RT': ROLLING_HORIZON_RT,
    }
    aggressive_profile = {
        'lambda_bias_DA': LAMBDA_BIAS_DA,
        'f_bias_PV_DA': F_BIAS_PV_DA,
        'w_lambda_DA': AGGR_W_LAMBDA_DA,
        'c_DA_commit': AGGR_C_DA_COMMIT,
        'c_DA_PV_slack': AGGR_C_DA_PV_SLACK,
        'm_PV_low': AGGR_M_PV_LOW,
        'm_ch_base_DA': AGGR_M_CH_BASE_DA,
        'm_ch_peak_DA': AGGR_M_CH_PEAK_DA,
        'r_base_DA': AGGR_R_BASE_DA,
        'r_peak_DA': AGGR_R_PEAK_DA,
        'high_risk_q_DA': AGGR_HIGH_RISK_Q_DA,
        'lambda_bias_RT': LAMBDA_BIAS_RT,
        'f_bias_PV_RT': F_BIAS_PV_RT,
        'w_lambda_RT': AGGR_W_LAMBDA_RT,
        'c_dev_pos': AGGR_C_DEV_POS,
        'c_dev_neg': AGGR_C_DEV_NEG,
        'rolling_horizon_RT': AGGR_ROLLING_HORIZON_RT,
    }
    defensive_profile = {
        'lambda_bias_DA': LAMBDA_BIAS_DA,
        'f_bias_PV_DA': F_BIAS_PV_DA,
        'w_lambda_DA': DEF_W_LAMBDA_DA,
        'c_DA_commit': DEF_C_DA_COMMIT,
        'c_DA_PV_slack': DEF_C_DA_PV_SLACK,
        'm_PV_low': DEF_M_PV_LOW,
        'm_ch_base_DA': DEF_M_CH_BASE_DA,
        'm_ch_peak_DA': DEF_M_CH_PEAK_DA,
        'r_base_DA': DEF_R_BASE_DA,
        'r_peak_DA': DEF_R_PEAK_DA,
        'high_risk_q_DA': DEF_HIGH_RISK_Q_DA,
        'lambda_bias_RT': LAMBDA_BIAS_RT,
        'f_bias_PV_RT': F_BIAS_PV_RT,
        'w_lambda_RT': DEF_W_LAMBDA_RT,
        'c_dev_pos': DEF_C_DEV_POS,
        'c_dev_neg': DEF_C_DEV_NEG,
        'rolling_horizon_RT': DEF_ROLLING_HORIZON_RT,
    }
    hybrid_rule = {
        'da_spread_threshold': HYBRID_DA_SPREAD_THRESHOLD,
        'rt_spread_threshold': HYBRID_RT_SPREAD_THRESHOLD,
        'negative_da_ratio_threshold': HYBRID_NEGATIVE_DA_RATIO_THRESHOLD,
        'da_peak_threshold': HYBRID_DA_PEAK_THRESHOLD,
        'pv_top_mean_threshold': HYBRID_PV_TOP_MEAN_THRESHOLD,
        'min_signal_count': HYBRID_MIN_SIGNAL_COUNT,
    }
    defensive_rule = {
        'low_signal_max': DEFENSIVE_LOW_SIGNAL_MAX,
        'da_peak_max': DEFENSIVE_DA_PEAK_MAX,
        'rt_spread_max': DEFENSIVE_RT_SPREAD_MAX,
    }
    price_dir = _workspace.resolve_path('code/data/market_data/PJM/PRICE')
    pv_dir = _workspace.resolve_path('code/data/market_data/PJM/PV')

    # ---------- 自定义求解日期范围（含首尾，格式 YYYYMMDD） ----------
    start_date = "20250601"
    end_date = "20251031"
    date_list = [d.strftime("%Y%m%d") for d in pd.date_range(start=start_date, end=end_date, freq="D")]
    print(f"Running {len(date_list)} day(s): {start_date} -> {end_date}")

    for date in date_list:
        month_tag = date[:6]
        results_dir = _workspace.resolve_path(f'code/attribution/results/PJM/storage_pv/legacy_strategies/results_forecast_improve4/results_forecast_improve4_{month_tag}')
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
        P_DA = df_da_price["LBMP_forecast ($/MWHr)"].values
        P_RT = df_rt_price["LBMP_realtime_forecast ($/MWHr)"].values
        PV_DA = df_da_pv["capacity_factor_ac_forecast"].values
        PV_RT = df_rt_pv["capacity_factor_ac_realtime_forecast"].values

        daily_profile = dict(robust_profile)
        hybrid_meta = {'mode': 'robust', 'signal_count': 0, 'signals': {}, 'features': {}}
        if HYBRID_ENABLE:
            daily_profile, hybrid_meta = _select_three_regime_daily_profile(
                P_DA=P_DA,
                P_RT=P_RT,
                PV_DA=PV_DA,
                robust_profile=robust_profile,
                aggressive_profile=aggressive_profile,
                defensive_profile=defensive_profile,
                hybrid_rule=hybrid_rule,
                defensive_rule=defensive_rule,
            )
        print(f"{date}: hybrid_mode={hybrid_meta['mode']}, signals={hybrid_meta['signal_count']}")

        # ---------- 外部输入：日前阶段参数 ----------
        # R2/R3 要求在高价/高风险小时增加DA安全裕度；hybrid 模式下阈值与裕度也可按天切换。
        lambda_DA_corr = P_DA - daily_profile['lambda_bias_DA']
        high_risk_mask = lambda_DA_corr >= np.quantile(lambda_DA_corr, daily_profile['high_risk_q_DA'])
        m_ch_DA = np.full(24, daily_profile['m_ch_base_DA'])
        m_ch_DA[high_risk_mask] += daily_profile['m_ch_peak_DA']
        R_DA_min = np.full(24, daily_profile['r_base_DA'])
        R_DA_min[high_risk_mask] += daily_profile['r_peak_DA']
        params_da = {
            # 储能
            'P_dis_max'    : BESS_POWER_MW,
            'P_ch_max'     : BESS_POWER_MW,
            'E_max'        : BESS_ENERGY_MWH,
            # E_max按可用能量容量解释，SOC边界采用可用SOC的0-100%。
            'SOC_min'      : 0.00,
            'SOC_max'      : 1.00,
            'SOC_init'     : 0.00,
            'eta_ch'       : BESS_ONE_WAY_EFFICIENCY,
            'eta_dis'      : BESS_ONE_WAY_EFFICIENCY,
            # 光伏
            'P_PV_cap'     : PV_CAPACITY_MW,
            'f_PV_DA'      : PV_DA,
            # 弃光惩罚不是物理参数；无PPA/REC机会成本输入时不附加人为惩罚。
            'c_curt'       : 0.0,
            # POI
            'P_POI_max'     : POI_EXPORT_LIMIT_MW,
            'P_POI_imp_max' : POI_IMPORT_LIMIT_MW,
            # 价格
            'lambda_DA'    : P_DA,
            # 时间 / 风险
            'dt_DA'        : 1.0,
            # PJM Manual 11要求间歇性资源Economic Maximum MW不低于小时预测值。
            'alpha'        : 1.00,
            'c_DA_commit'   : daily_profile['c_DA_commit'],
            'c_DA_PV_slack' : daily_profile['c_DA_PV_slack'],
            'w_lambda_DA'   : daily_profile['w_lambda_DA'],
            'm_ch_DA'       : m_ch_DA,
            'R_DA_min'      : R_DA_min,
            'lambda_bias_DA': daily_profile['lambda_bias_DA'],
            'f_bias_PV_DA'  : daily_profile['f_bias_PV_DA'],
            'm_PV_low'      : daily_profile['m_PV_low'],
        }

        # ---------- 外部输入：实时阶段参数 ----------
        params_rt = {
            # 储能（与日前一致）
            'P_dis_max'    : BESS_POWER_MW,
            'P_ch_max'     : BESS_POWER_MW,
            'E_max'        : BESS_ENERGY_MWH,
            'SOC_min'      : 0.00,
            'SOC_max'      : 1.00,
            'SOC_init'     : 0.00,
            'eta_ch'       : BESS_ONE_WAY_EFFICIENCY,
            'eta_dis'      : BESS_ONE_WAY_EFFICIENCY,
            # NREL ATB把电池退化/增容放入固定O&M，VOM为0；此模型未建固定O&M。
            'c_deg'        : 5.0,
            'dP_ramp'      : RT_RAMP_LIMIT_MW_PER_INTERVAL,
            # 光伏
            'P_PV_cap'     : PV_CAPACITY_MW,
            'f_PV_RT'      : PV_RT,
            'c_curt'       : 0.0,
            # POI
            'P_POI_max'     : POI_EXPORT_LIMIT_MW,
            'P_POI_imp_max' : POI_IMPORT_LIMIT_MW,
            # 价格
            'lambda_RT'    : P_RT,
            # 时间
            'dt_RT'        : 0.5,
            'c_dev_pos'     : daily_profile['c_dev_pos'],
            'c_dev_neg'     : daily_profile['c_dev_neg'],
            'w_lambda_RT'   : daily_profile['w_lambda_RT'],
            'lambda_bias_RT': daily_profile['lambda_bias_RT'],
            'f_bias_PV_RT'  : daily_profile['f_bias_PV_RT'],
            'H'             : daily_profile['rolling_horizon_RT'],
        }

        results = solve_two_stage_optimization(params_da=params_da, params_rt=params_rt)
        results['hybrid_meta'] = hybrid_meta
        output_path = f"{results_dir}/StoragePV_{date}_results.json"
        with _workspace.open_file(output_path, "w", encoding="utf-8") as f:
            json.dump(_to_json_serializable(results), f, ensure_ascii=False, indent=2)
        print(f"Results saved to: {output_path}")