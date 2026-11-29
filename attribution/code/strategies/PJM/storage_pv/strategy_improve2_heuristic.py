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
        - alpha      : float, 原始参数保留但 refined logic 下不再直接用于 must-offer
        ---- refined Stage 1 参数 ----
        - pv_bias_DA      : float, 默认0.03
        - pv_margin_DA    : float, 默认0.15
        - alpha_base      : float, 默认1.00
        - alpha_min       : float, 默认0.80
        - kappa_DA_price  : float, 默认0.0
        - c_DA_thru       : float, 默认0.0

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
    alpha       = params_da.get('alpha', 1.0)  # 保留原参数接口兼容性

    # [Change 1] 新增 refined Stage 1 参数，并基于 refined logic 构造保守光伏预测与调整后的 must-offer 系数
    pv_bias_DA     = params_da.get('pv_bias_DA', 0.03)
    pv_margin_DA   = params_da.get('pv_margin_DA', 0.15)
    alpha_base     = params_da.get('alpha_base', 1.00)
    alpha_min      = params_da.get('alpha_min', 0.80)
    kappa_DA_price = params_da.get('kappa_DA_price', 0.0)
    c_DA_thru      = params_da.get('c_DA_thru', 0.0)

    # [Change 1] 保守日前光伏预测系数：clip((f_PV_DA - pv_bias_DA) * (1 - pv_margin_DA), 0, 1)
    f_PV_DA_cons = np.clip((f_PV_DA - pv_bias_DA) * (1.0 - pv_margin_DA), 0.0, 1.0)

    # [Change 1] 保守日前光伏总可用出力
    P_PV_total_DA = f_PV_DA_cons * P_PV_cap

    # [Change 1] 可靠性修正的 must-offer 系数
    alpha_adj = max(alpha_min, 1.0 - pv_margin_DA)
    alpha_adj = min(alpha_adj, alpha_base)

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
        # [Change 1] 使用保守可用光伏与 alpha_adj 替代原始 alpha * 原始预测
        (P_PV_DA[t] + P_PV2B_DA[t] >= alpha_adj * P_PV_total_DA[t]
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
    # [Change 2] 使用 refined Stage 1 deliverability-first 目标函数：
    # max Σ [kappa_DA_price * lambda_DA * P_net_DA
    #        - c_curt * P_curt_DA
    #        - c_DA_thru * (P_dis_DA + P_ch_DA + P_PV2B_DA)] * dt_DA
    obj_DA = gp.quicksum(
        kappa_DA_price * lambda_DA[t] * (P_PV_DA[t] + P_dis_DA[t] - P_ch_DA[t]) * dt_DA
        - c_curt * P_curt_DA[t] * dt_DA
        - c_DA_thru * (P_dis_DA[t] + P_ch_DA[t] + P_PV2B_DA[t]) * dt_DA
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
        # [Change 1] 额外输出 refined Stage 1 中间量，便于追踪
        'f_PV_DA_cons'   : f_PV_DA_cons,
        'alpha_adj'      : alpha_adj,
    }
    return result_da

# ============================================================
# Stage 2: 实时市场调度优化模型（滚动优化）
# ============================================================
def solve_real_time_stage(params_rt, P_net_DA_tilde):
    """
    第二次优化：实时市场调度（运行日开始时按滚动窗口求解）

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
        ---- refined Stage 2 参数 ----
        - kappa_RT_price : float, 默认0.0
        - rho_long       : float, 正偏差惩罚
        - rho_short      : float, 负偏差惩罚，且应大于 rho_long
        - H              : int, 滚动窗口长度，默认4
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
    Tau_full_set = range(T_RT)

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

    # [Change 3][Change 6] 新增 refined Stage 2 参数
    kappa_RT_price = params_rt.get('kappa_RT_price', 0.0)
    rho_long       = params_rt.get('rho_long', 0.0)
    rho_short      = params_rt.get('rho_short', 0.0)
    H              = int(params_rt.get('H', 4))

    if H < 1:
        raise ValueError("H 必须为正整数")
    if rho_short < rho_long:
        raise ValueError("refined logic 要求 rho_short >= rho_long，且通常 rho_short > rho_long")

    P_net_DA_tilde = np.asarray(P_net_DA_tilde)
    assert P_net_DA_tilde.shape[0] == T_DA, \
        f"P_net_DA_tilde 长度应为 {T_DA}, 实际为 {P_net_DA_tilde.shape[0]}"

    # 实时光伏总可用出力（中间变量）
    P_PV_total_RT = f_PV_RT * P_PV_cap

    # [Change 7] 初始化滚动执行态变量：实际SOC、上一时段已执行功率
    soc_actual_prev = SOC_init
    p_dis_actual_prev = 0.0
    p_ch_actual_prev = 0.0

    # [Change 7] 预分配滚动实施结果数组
    P_dis_RT_val   = np.zeros(T_RT)
    P_ch_RT_val    = np.zeros(T_RT)
    SOC_RT_val     = np.zeros(T_RT)
    P_PV_RT_val    = np.zeros(T_RT)
    P_PV2B_RT_val  = np.zeros(T_RT)
    P_curt_RT_val  = np.zeros(T_RT)
    u_RT_val       = np.zeros(T_RT)
    dev_pos_val    = np.zeros(T_RT)
    dev_neg_val    = np.zeros(T_RT)
    P_net_RT_val   = np.zeros(T_RT)
    dP_net_val     = np.zeros(T_RT)
    obj_step_val   = np.zeros(T_RT)

    # ========== 2. 按滚动窗口逐步求解 ==========
    for k in Tau_full_set:
        # [Change 3] 构造滚动窗口 H(k) = {k, ..., min(k+H-1, 47)}
        window_end = min(k + H - 1, T_RT - 1)
        Tau_set = range(k, window_end + 1)

        model = gp.Model(f"Stage2_RealTime_Rolling_k{k}")
        model.setParam('OutputFlag', 1)

        # 决策变量
        P_dis_RT   = model.addVars(Tau_set, lb=0.0, name="P_dis_RT")
        P_ch_RT    = model.addVars(Tau_set, lb=0.0, name="P_ch_RT")
        SOC_RT     = model.addVars(Tau_set, lb=SOC_min, ub=SOC_max, name="SOC_RT")
        P_PV_RT_m  = model.addVars(Tau_set, lb=0.0, name="P_PV_RT")
        P_PV2B_RT  = model.addVars(Tau_set, lb=0.0, name="P_PV2B_RT")
        P_curt_RT  = model.addVars(Tau_set, lb=0.0, name="P_curt_RT")
        u_RT       = model.addVars(Tau_set, vtype=GRB.BINARY, name="u_RT")

        # [Change 4] 新增正/负偏差变量
        dev_pos    = model.addVars(Tau_set, lb=0.0, name="dev_pos")
        dev_neg    = model.addVars(Tau_set, lb=0.0, name="dev_neg")

        # ========== 3. 定义约束 ==========

        # C1-RT. 实时光伏功率平衡
        model.addConstrs(
            (P_PV_RT_m[tau] + P_PV2B_RT[tau] + P_curt_RT[tau] == P_PV_total_RT[tau]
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

        # [Change 5] 第一时段相对于上一已执行功率的爬坡约束
        model.addConstr(P_dis_RT[k] - p_dis_actual_prev <= dP_ramp, name=f"C4_RT_dis_ramp_up_first_{k}")
        model.addConstr(p_dis_actual_prev - P_dis_RT[k] <= dP_ramp, name=f"C4_RT_dis_ramp_down_first_{k}")
        model.addConstr(P_ch_RT[k] - p_ch_actual_prev <= dP_ramp, name=f"C5_RT_ch_ramp_up_first_{k}")
        model.addConstr(p_ch_actual_prev - P_ch_RT[k] <= dP_ramp, name=f"C5_RT_ch_ramp_down_first_{k}")

        # [Change 5] 窗口内部相邻时段爬坡约束
        model.addConstrs(
            (P_dis_RT[tau] - P_dis_RT[tau - 1] <= dP_ramp
             for tau in Tau_set if tau >= k + 1),
            name="C4_RT_dis_ramp_up"
        )
        model.addConstrs(
            (P_dis_RT[tau - 1] - P_dis_RT[tau] <= dP_ramp
             for tau in Tau_set if tau >= k + 1),
            name="C4_RT_dis_ramp_down"
        )
        model.addConstrs(
            (P_ch_RT[tau] - P_ch_RT[tau - 1] <= dP_ramp
             for tau in Tau_set if tau >= k + 1),
            name="C5_RT_ch_ramp_up"
        )
        model.addConstrs(
            (P_ch_RT[tau - 1] - P_ch_RT[tau] <= dP_ramp
             for tau in Tau_set if tau >= k + 1),
            name="C5_RT_ch_ramp_down"
        )

        # C6-RT. 实时SOC动态方程（滚动初值由已实现SOC给定）
        for tau in Tau_set:
            # [Change 7] 每个滚动窗口首时段使用实际SOC作为初值
            soc_prev = soc_actual_prev if tau == k else SOC_RT[tau - 1]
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
            (P_PV_RT_m[tau] + P_dis_RT[tau] - P_ch_RT[tau] <= P_POI_max
             for tau in Tau_set),
            name="C9_RT_POI_export"
        )

        # C10-RT. 实时POI反向取电限制
        model.addConstrs(
            (P_ch_RT[tau] - P_PV_RT_m[tau] - P_dis_RT[tau] <= P_POI_imp_max
             for tau in Tau_set),
            name="C10_RT_POI_import"
        )

        # [Change 4] C11-RT. 偏差分解约束：P_net_RT - P_net_DA_tilde = dev_pos - dev_neg
        model.addConstrs(
            (
                P_PV_RT_m[tau] + P_dis_RT[tau] - P_ch_RT[tau]
                - P_net_DA_tilde[t_of_tau(tau)]
                == dev_pos[tau] - dev_neg[tau]
                for tau in Tau_set
            ),
            name="C11_RT_dev_decomposition"
        )

        # C12-RT. 非负约束（已通过变量lb=0实现）

        # ========== 4. 定义目标函数 ==========
        # [Change 6] 使用 refined Stage 2 rolling deviation-risk-control objective
        obj_RT = gp.quicksum(
            kappa_RT_price * lambda_RT[tau] * (dev_pos[tau] - dev_neg[tau]) * dt_RT
            - rho_long * dev_pos[tau] * dt_RT
            - rho_short * dev_neg[tau] * dt_RT
            - (c_deg / 2.0) * (P_dis_RT[tau] + P_ch_RT[tau] + P_PV2B_RT[tau]) * dt_RT
            - c_curt * P_curt_RT[tau] * dt_RT
            for tau in Tau_set
        )
        model.setObjective(obj_RT, GRB.MAXIMIZE)

        # ========== 5. 求解 ==========
        model.optimize()

        if model.status != GRB.OPTIMAL:
            raise RuntimeError(f"Stage 2 滚动窗口 k={k} 未找到最优解，状态码: {model.status}")

        # [Change 3][Change 7] 仅执行首时段 k 的最优决策
        P_dis_RT_val[k]   = P_dis_RT[k].X
        P_ch_RT_val[k]    = P_ch_RT[k].X
        P_PV_RT_val[k]    = P_PV_RT_m[k].X
        P_PV2B_RT_val[k]  = P_PV2B_RT[k].X
        P_curt_RT_val[k]  = P_curt_RT[k].X
        u_RT_val[k]       = u_RT[k].X
        dev_pos_val[k]    = dev_pos[k].X
        dev_neg_val[k]    = dev_neg[k].X
        SOC_RT_val[k]     = SOC_RT[k].X
        P_net_RT_val[k]   = P_PV_RT_val[k] + P_dis_RT_val[k] - P_ch_RT_val[k]
        dP_net_val[k]     = P_net_RT_val[k] - P_net_DA_tilde[t_of_tau(k)]
        obj_step_val[k]   = model.ObjVal

        # [Change 7] 更新已实现系统状态，用于下一滚动步
        soc_actual_prev = SOC_RT_val[k]
        p_dis_actual_prev = P_dis_RT_val[k]
        p_ch_actual_prev = P_ch_RT_val[k]

    result_rt = {
        'status'      : 'Optimal',
        'obj_value'   : float(np.sum(obj_step_val)),
        'obj_step'    : obj_step_val,
        'P_dis_RT'    : P_dis_RT_val,
        'P_ch_RT'     : P_ch_RT_val,
        'SOC_RT'      : SOC_RT_val,
        'P_PV_RT'     : P_PV_RT_val,
        'P_PV2B_RT'   : P_PV2B_RT_val,
        'P_curt_RT'   : P_curt_RT_val,
        'u_RT'        : u_RT_val,
        'dev_pos'     : dev_pos_val,
        'dev_neg'     : dev_neg_val,
        'P_net_RT'    : P_net_RT_val,
        'dP_net'      : dP_net_val,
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
    print("Stage 2: 实时市场调度优化（滚动窗口求解）")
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

    # ---------- 针对 20250801-20250825 调优后的默认参数 ----------
    KAPPA_DA_PRICE = 0.02
    C_DA_THRU = 1.0
    PV_BIAS_DA = 0.0
    PV_MARGIN_DA = 0.0
    ALPHA_BASE_DA = 1.00
    ALPHA_MIN_DA = 0.75
    KAPPA_RT_PRICE = 0.08
    RHO_LONG_RT = 0.0
    RHO_SHORT_RT = 200.0
    ROLLING_HORIZON_RT = 12

    # ---------- 自定义求解日期范围（含首尾，格式 YYYYMMDD） ----------
    start_date = "20250601"
    end_date = "20251031"
    date_list = [d.strftime("%Y%m%d") for d in pd.date_range(start=start_date, end=end_date, freq="D")]
    print(f"Running {len(date_list)} day(s): {start_date} -> {end_date}")

    for date in date_list:
        month_tag = date[:6]
        results_dir = _workspace.resolve_path(f'code/attribution/results/PJM/storage_pv/legacy_strategies/results_forecast_improve2_heuristic/results_forecast_improve2_heuristic_{month_tag}')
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
            'pv_bias_DA'   : PV_BIAS_DA,
            'pv_margin_DA' : PV_MARGIN_DA,
            'alpha_base'   : ALPHA_BASE_DA,
            'alpha_min'    : ALPHA_MIN_DA,
            'kappa_DA_price': KAPPA_DA_PRICE,
            'c_DA_thru'    : C_DA_THRU,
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
            'c_deg'        : 0.0,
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
            'kappa_RT_price': KAPPA_RT_PRICE,
            'rho_long'     : RHO_LONG_RT,
            'rho_short'    : RHO_SHORT_RT,
            'H'            : ROLLING_HORIZON_RT,
        }

        results = solve_two_stage_optimization(params_da=params_da, params_rt=params_rt)
        output_path = f"{results_dir}/StoragePV_{date}_results.json"
        with _workspace.open_file(output_path, "w", encoding="utf-8") as f:
            json.dump(_to_json_serializable(results), f, ensure_ascii=False, indent=2)
        print(f"Results saved to: {output_path}")
