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
        - b_PV_DA    : float, DA光伏预测偏差修正, 默认0.06
        - b_lambda_DA: float, DA价格预测偏差修正, 默认95.29
        - rho_dis    : float, DA放电软惩罚系数 [$/MWh]
        - rho_ch     : float, DA充电软惩罚系数 [$/MWh]
        - m_PV       : float 或 np.ndarray(24,), DA光伏预测系数不确定性边际
        - P_commit_rob : float 或 np.ndarray(24,), DA鲁棒承诺上限 [MW]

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

    # [Change 1] 新增日前阶段输入修正与鲁棒参数
    b_PV_DA       = params_da.get('b_PV_DA', 0.06)
    b_lambda_DA   = params_da.get('b_lambda_DA', 95.29)
    rho_dis       = params_da['rho_dis']
    rho_ch        = params_da['rho_ch']
    m_PV_raw      = params_da['m_PV']
    P_commit_rob_raw = params_da['P_commit_rob']

    m_PV = np.asarray(m_PV_raw) if np.ndim(m_PV_raw) > 0 else np.full(T_DA, float(m_PV_raw))
    P_commit_rob = np.asarray(P_commit_rob_raw) if np.ndim(P_commit_rob_raw) > 0 else np.full(T_DA, float(P_commit_rob_raw))

    assert f_PV_DA.shape[0] == T_DA, f"f_PV_DA 长度应为 {T_DA}, 实际为 {f_PV_DA.shape[0]}"
    assert lambda_DA.shape[0] == T_DA, f"lambda_DA 长度应为 {T_DA}, 实际为 {lambda_DA.shape[0]}"
    assert m_PV.shape[0] == T_DA, f"m_PV 长度应为 {T_DA}, 实际为 {m_PV.shape[0]}"
    assert P_commit_rob.shape[0] == T_DA, f"P_commit_rob 长度应为 {T_DA}, 实际为 {P_commit_rob.shape[0]}"

    # [Change 1] 确定性输入预处理：日前光伏/价格预测偏差修正与保守下界构造
    f_PV_DA_adj = np.maximum(0.0, f_PV_DA - b_PV_DA)
    lambda_DA_adj = lambda_DA - b_lambda_DA
    f_PV_low_DA = np.maximum(0.0, f_PV_DA_adj - m_PV)

    # [Change 1] 日前光伏总可用出力（偏差修正后）与保守下界功率
    P_PV_total_DA = f_PV_DA_adj * P_PV_cap
    P_PV_floor_DA = f_PV_low_DA * P_PV_cap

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
    # [Change 3] 使用偏差修正后的日前光伏总可用出力
    model.addConstrs(
        (P_PV_DA[t] + P_PV2B_DA[t] + P_curt_DA[t] == P_PV_total_DA[t]
         for t in T_set),
        name="C1_DA_PV_balance"
    )

    # C2-DA. PJM光伏必报规则
    # [Change 3] 使用保守光伏下界功率构造鲁棒must-offer约束
    model.addConstrs(
        (P_PV_DA[t] + P_PV2B_DA[t] >= alpha * P_PV_floor_DA[t]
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

    # [Change 4] C10-DA-new. 日前鲁棒承诺上限
    model.addConstrs(
        (P_PV_DA[t] + P_dis_DA[t] - P_ch_DA[t] <= P_commit_rob[t]
         for t in T_set),
        name="C10_DA_commit_robust_cap"
    )

    # C11-DA. 非负约束（已通过变量lb=0实现）

    # ========== 4. 定义目标函数 ==========
    # [Change 5] 将日前目标改为鲁棒承诺构造：惩罚弃光与不必要储能充放电，不再使用DA价格套利目标
    # max Z^DA_ref = Σ [ -c_curt·P_curt_DA·Δt_DA - rho_dis·P_dis_DA·Δt_DA - rho_ch·P_ch_DA·Δt_DA ]
    obj_DA = gp.quicksum(
        - c_curt * P_curt_DA[t] * dt_DA
        - rho_dis * P_dis_DA[t] * dt_DA
        - rho_ch * P_ch_DA[t] * dt_DA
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
        'status'            : 'Optimal',
        'obj_value'         : model.ObjVal,
        'P_dis_DA'          : P_dis_DA_val,
        'P_ch_DA'           : P_ch_DA_val,
        'SOC_DA'            : SOC_DA_val,
        'P_PV_DA'           : P_PV_DA_val,
        'P_PV2B_DA'         : P_PV2B_DA_val,
        'P_curt_DA'         : P_curt_DA_val,
        'u_DA'              : u_DA_val,
        'P_net_DA'          : P_net_DA_tilde,   # [Change 6] 显式输出日前净注入
        'P_net_DA_tilde'    : P_net_DA_tilde,   # ★ 传递给Stage 2
        'f_PV_DA_adj'       : f_PV_DA_adj,      # [Change 6] 预处理结果输出，便于追踪
        'lambda_DA_adj'     : lambda_DA_adj,    # [Change 6] 当前不进入目标，但保留修正层输出
        'f_PV_low_DA'       : f_PV_low_DA,      # [Change 6] 保守下界系数
        'P_PV_total_DA_adj' : P_PV_total_DA,    # [Change 6] 修正后的PV可用功率
        'P_PV_floor_DA'     : P_PV_floor_DA,    # [Change 6] 保守PV下界功率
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
        ---- 偏差惩罚参数 ----
        - b_lambda_RT: float, RT价格预测偏差修正, 默认38.21
        - pi_pos     : float, 正偏差惩罚系数 [$/MWh]
        - pi_neg     : float, 负偏差惩罚系数 [$/MWh], 且应满足 pi_neg > pi_pos >= 0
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

    # [Change 7] 新增实时阶段价格修正与非对称偏差惩罚参数
    b_lambda_RT = params_rt.get('b_lambda_RT', 38.21)
    pi_pos      = params_rt['pi_pos']
    pi_neg      = params_rt['pi_neg']

    P_net_DA_tilde = np.asarray(P_net_DA_tilde)
    assert P_net_DA_tilde.shape[0] == T_DA, \
        f"P_net_DA_tilde 长度应为 {T_DA}, 实际为 {P_net_DA_tilde.shape[0]}"
    assert f_PV_RT.shape[0] == T_RT, \
        f"f_PV_RT 长度应为 {T_RT}, 实际为 {f_PV_RT.shape[0]}"
    assert lambda_RT.shape[0] == T_RT, \
        f"lambda_RT 长度应为 {T_RT}, 实际为 {lambda_RT.shape[0]}"
    if not (pi_neg > pi_pos >= 0):
        raise ValueError("必须满足 pi_neg > pi_pos >= 0")

    # [Change 7] 实时价格偏差修正（当前不进入目标，但保留修正层）
    lambda_RT_adj = lambda_RT - b_lambda_RT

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
    d_pos      = model.addVars(Tau_set, lb=0.0, name="d_pos")  # [Change 8] 正偏差变量 d^+
    d_neg      = model.addVars(Tau_set, lb=0.0, name="d_neg")  # [Change 8] 负偏差变量 d^-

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

    # [Change 8] C11-RT-new. 偏差分解约束：ΔP_net = d_pos - d_neg
    model.addConstrs(
        (
            P_PV_RT[tau] + P_dis_RT[tau] - P_ch_RT[tau] - P_net_DA_tilde[t_of_tau(tau)]
            == d_pos[tau] - d_neg[tau]
            for tau in Tau_set
        ),
        name="C11_RT_deviation_decomposition"
    )

    # C12-RT. 非负约束（已通过变量lb=0实现）
    # C13-RT. 偏差变量非负约束（已通过变量lb=0实现）

    # ========== 4. 定义目标函数 ==========
    # [Change 9] 实时目标改为非对称偏差控制，不再使用RT价格套利项
    # max Z^RT_ref = Σ_τ [ -pi_pos·d_pos·Δt_RT - pi_neg·d_neg·Δt_RT
    #                     - (c_deg/2)·(P_dis_RT + P_ch_RT + P_PV2B_RT)·Δt_RT
    #                     - c_curt·P_curt_RT·Δt_RT ]
    obj_RT = gp.quicksum(
        - pi_pos * d_pos[tau] * dt_RT
        - pi_neg * d_neg[tau] * dt_RT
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
    d_pos_val      = np.array([d_pos[tau].X      for tau in Tau_set])  # [Change 10]
    d_neg_val      = np.array([d_neg[tau].X      for tau in Tau_set])  # [Change 10]

    # 实时净注入功率（中间变量）
    P_net_RT_val = P_PV_RT_val + P_dis_RT_val - P_ch_RT_val

    # 实时偏差量（相对日前承诺）
    dP_net_val = np.array([
        P_net_RT_val[tau] - P_net_DA_tilde[t_of_tau(tau)]
        for tau in Tau_set
    ])

    result_rt = {
        'status'        : 'Optimal',
        'obj_value'     : model.ObjVal,
        'P_dis_RT'      : P_dis_RT_val,
        'P_ch_RT'       : P_ch_RT_val,
        'SOC_RT'        : SOC_RT_val,
        'P_PV_RT'       : P_PV_RT_val,
        'P_PV2B_RT'     : P_PV2B_RT_val,
        'P_curt_RT'     : P_curt_RT_val,
        'u_RT'          : u_RT_val,
        'd_pos'         : d_pos_val,       # [Change 10] 正偏差输出
        'd_neg'         : d_neg_val,       # [Change 10] 负偏差输出
        'P_net_RT'      : P_net_RT_val,
        'dP_net'        : dP_net_val,
        'lambda_RT_adj' : lambda_RT_adj,   # [Change 10] 保留RT价格修正层输出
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
    price_dir = _workspace.resolve_path('code/data/market_data/PJM/PRICE')
    pv_dir = _workspace.resolve_path('code/data/market_data/PJM/PV')

    # ---------- 针对 20250826-20250920 调优后的默认风险控制参数 ----------
    # DA: 放宽PV偏差修正与安全边际，并允许电池提供更充分的鲁棒承诺支撑。
    B_PV_DA = 0.00
    B_LAMBDA_DA = 40.0
    RHO_DIS_DA = 0.0
    RHO_CH_DA = 3.0
    M_PV_DA = 0.00
    COMMIT_BESS_SUPPORT_FRAC = 1.0
    # RT: 进一步降低正偏差惩罚与退化成本，保留较强的负偏差抑制。
    B_LAMBDA_RT = 20.0
    PI_POS_RT = 0.0
    PI_NEG_RT = 80.0
    C_DEG_RT = 0.0

    # ---------- 自定义求解日期范围（含首尾，格式 YYYYMMDD） ----------
    start_date = "20250601"
    end_date = "20251031"
    date_list = [d.strftime("%Y%m%d") for d in pd.date_range(start=start_date, end=end_date, freq="D")]
    print(f"Running {len(date_list)} day(s): {start_date} -> {end_date}")

    for date in date_list:
        month_tag = date[:6]
        results_dir = _workspace.resolve_path(f'code/attribution/results/PJM/storage_pv/legacy_strategies/results_forecast_improve3_heuristic/results_forecast_improve3_heuristic_{month_tag}')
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

        f_pv_da_adj = np.maximum(0.0, PV_DA - B_PV_DA)
        f_pv_low_da = np.maximum(0.0, f_pv_da_adj - M_PV_DA)
        p_pv_floor_da = f_pv_low_da * PV_CAPACITY_MW
        # 允许电池更充分地参与鲁棒承诺上限，以提升高价日的可报价空间。
        p_commit_rob = np.minimum(
            POI_EXPORT_LIMIT_MW,
            p_pv_floor_da + COMMIT_BESS_SUPPORT_FRAC * BESS_POWER_MW,
        )

        # ---------- 外部输入：日前阶段参数 ----------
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
            'b_PV_DA'      : B_PV_DA,
            'b_lambda_DA'  : B_LAMBDA_DA,
            'rho_dis'      : RHO_DIS_DA,
            'rho_ch'       : RHO_CH_DA,
            'm_PV'         : M_PV_DA,
            'P_commit_rob' : p_commit_rob,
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
            'c_deg'        : C_DEG_RT,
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
            'b_lambda_RT'  : B_LAMBDA_RT,
            'pi_pos'       : PI_POS_RT,
            'pi_neg'       : PI_NEG_RT,
        }

        results = solve_two_stage_optimization(params_da=params_da, params_rt=params_rt)
        output_path = f"{results_dir}/StoragePV_{date}_results.json"
        with _workspace.open_file(output_path, "w", encoding="utf-8") as f:
            json.dump(_to_json_serializable(results), f, ensure_ascii=False, indent=2)
        print(f"Results saved to: {output_path}")