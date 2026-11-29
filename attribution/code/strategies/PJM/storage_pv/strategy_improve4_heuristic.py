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
        - lambda_DA  : np.ndarray(24,), 日前LMP预测 [$/MWh]（仅保留用于事后分析，不参与优化）
        ---- 时间参数 ----
        - dt_DA      : float, 日前时段长度 [h], 默认1.0
        ---- 风险控制参数 ----
        - w_del        : float, 可交付日前净注入奖励系数
        - m_PV         : float, 光伏鲁棒安全裕度
        - alpha_0      : float, 基础must-offer系数
        - delta_PV     : float, 光伏预测偏差修正系数
        - alpha_floor  : float, 有效must-offer系数下限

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

    lambda_DA   = np.asarray(params_da.get('lambda_DA', np.zeros(T_DA)))  # 保留但不参与优化
    dt_DA       = params_da.get('dt_DA', 1.0)

    # [Change 3] 按 refined strategy 新增日前阶段参数
    w_del       = params_da['w_del']
    m_PV        = params_da['m_PV']
    alpha_0     = params_da['alpha_0']
    delta_PV    = params_da['delta_PV']
    alpha_floor = params_da['alpha_floor']

    # 日前光伏总可用出力（中间变量）
    P_PV_total_DA = f_PV_DA * P_PV_cap

    # [Change 3] 构造鲁棒光伏可用系数、鲁棒可用出力与有效must-offer系数
    f_PV_rob_DA = np.maximum(0.0, f_PV_DA - m_PV)
    P_PV_rob_DA = f_PV_rob_DA * P_PV_cap
    alpha_eff = max(alpha_floor, alpha_0 * (1.0 - delta_PV))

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

    # [Change 1] C1-DA 改为 refined strategy 的“原始光伏上界”不等式
    model.addConstrs(
        (P_PV_DA[t] + P_PV2B_DA[t] + P_curt_DA[t] <= P_PV_total_DA[t]
         for t in T_set),
        name="C1_DA_PV_raw_upper"
    )

    # [Change 1] 新增 robust PV deliverability upper bound
    model.addConstrs(
        (P_PV_DA[t] + P_PV2B_DA[t] <= P_PV_rob_DA[t]
         for t in T_set),
        name="C2_DA_PV_robust_upper"
    )

    # [Change 1] must-offer 约束改为作用于 robust PV baseline，且使用 bias-corrected alpha_eff
    model.addConstrs(
        (P_PV_DA[t] + P_PV2B_DA[t] >= alpha_eff * P_PV_rob_DA[t]
         for t in T_set),
        name="C3_DA_PV_must_offer_robust"
    )

    # C4-DA. 日前放电功率上限
    model.addConstrs(
        (P_dis_DA[t] <= u_DA[t] * P_dis_max for t in T_set),
        name="C4_DA_dis_limit"
    )

    # C5-DA. 日前充电功率上限（含光伏直充）
    model.addConstrs(
        (P_ch_DA[t] + P_PV2B_DA[t] <= (1 - u_DA[t]) * P_ch_max
         for t in T_set),
        name="C5_DA_ch_limit"
    )

    # C6-DA. 日前SOC动态方程（C8-DA：SOC_0 = SOC_init 作为前一时刻值）
    for t in T_set:
        soc_prev = SOC_init if t == 0 else SOC_DA[t - 1]
        model.addConstr(
            SOC_DA[t] == soc_prev
            + (eta_ch * (P_ch_DA[t] + P_PV2B_DA[t])
               - P_dis_DA[t] / eta_dis) * dt_DA / E_max,
            name=f"C6_DA_SOC_dyn_{t}"
        )

    # C7-DA. 日前SOC边界（已通过变量lb/ub实现，此处显式重申）
    # model.addConstrs((SOC_DA[t] >= SOC_min for t in T_set))
    # model.addConstrs((SOC_DA[t] <= SOC_max for t in T_set))

    # C8-DA. 日前SOC初始值（已嵌入C6-DA动态方程）

    # C9-DA. 日前POI正向注入限制
    model.addConstrs(
        (P_PV_DA[t] + P_dis_DA[t] - P_ch_DA[t] <= P_POI_max
         for t in T_set),
        name="C9_DA_POI_export"
    )

    # C10-DA. 日前POI反向取电限制
    model.addConstrs(
        (P_ch_DA[t] - P_PV_DA[t] - P_dis_DA[t] <= P_POI_imp_max
         for t in T_set),
        name="C10_DA_POI_import"
    )

    # C11-DA. 非负约束（已通过变量lb=0实现）

    # ========== 4. 定义目标函数 ==========
    # [Change 2] Stage 1 目标函数由价格套利改为 deliverability reward - curtailment penalty
    # max Z^DA_ref = Σ [w_del·(P_PV_DA + P_dis_DA - P_ch_DA)·Δt_DA - c_curt·P_curt_DA·Δt_DA]
    obj_DA = gp.quicksum(
        w_del * (P_PV_DA[t] + P_dis_DA[t] - P_ch_DA[t]) * dt_DA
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
        # [Change 3] 输出新增中间量，便于追踪 refined strategy 逻辑
        'f_PV_rob_DA'    : f_PV_rob_DA,
        'P_PV_rob_DA'    : P_PV_rob_DA,
        'alpha_eff'      : alpha_eff,
        'lambda_DA'      : lambda_DA,        # 保留用于事后分析
    }
    return result_da

# ============================================================
# Stage 2: 实时市场调度优化模型（滚动时域求解）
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
        - lambda_RT  : np.ndarray(48,), 实时LMP预测 [$/MWh]（仅保留用于事后分析，不参与优化）
        ---- 时间参数 ----
        - dt_RT      : float, 实时时段长度 [h], 默认0.5
        - H          : int, 滚动时域长度
        ---- 偏差成本参数 ----
        - c_pos      : float, 正偏差惩罚系数 c^+
        - c_neg      : float, 负偏差惩罚系数 c^-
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
    Tau_all = range(T_RT)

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

    lambda_RT   = np.asarray(params_rt.get('lambda_RT', np.zeros(T_RT)))  # 保留但不参与优化
    dt_RT       = params_rt.get('dt_RT', 0.5)

    # [Change 4] 新增滚动时域长度 H
    H           = int(params_rt['H'])

    # [Change 6] 新增偏差惩罚参数 c^+, c^-
    c_pos       = params_rt['c_pos']
    c_neg       = params_rt['c_neg']

    P_net_DA_tilde = np.asarray(P_net_DA_tilde)
    assert P_net_DA_tilde.shape[0] == T_DA, \
        f"P_net_DA_tilde 长度应为 {T_DA}, 实际为 {P_net_DA_tilde.shape[0]}"

    # 实时光伏总可用出力（中间变量）
    P_PV_total_RT = f_PV_RT * P_PV_cap

    # ========== 2. 结果容器初始化 ==========
    # [Change 7] 采用滚动优化，逐步记录每个已执行时段的一步实施结果
    P_dis_RT_val   = np.zeros(T_RT)
    P_ch_RT_val    = np.zeros(T_RT)
    SOC_RT_val     = np.zeros(T_RT)
    P_PV_RT_val    = np.zeros(T_RT)
    P_PV2B_RT_val  = np.zeros(T_RT)
    P_curt_RT_val  = np.zeros(T_RT)
    u_RT_val       = np.zeros(T_RT)
    P_net_RT_val   = np.zeros(T_RT)
    dev_pos_val    = np.zeros(T_RT)
    dev_neg_val    = np.zeros(T_RT)
    dP_net_val     = np.zeros(T_RT)
    obj_step_val   = np.zeros(T_RT)

    # [Change 7] 用 observed SOC 逐时链接滚动求解；k=0 时使用 SOC_init
    soc_obs_prev = SOC_init

    # [Change 7] 记录上一已执行时段的功率，用于当前滚动问题首时段爬坡约束
    prev_P_dis_exec = None
    prev_P_ch_exec = None

    # ========== 3. 滚动时域求解 ==========
    # [Change 4] 对每个实时决策时刻 k 构造 H(k) 并只执行首时段决策
    for k in Tau_all:
        horizon_end = min(k + H, T_RT)
        Horizon = list(range(k, horizon_end))

        model = gp.Model(f"Stage2_RealTime_Rolling_k{k}")
        model.setParam('OutputFlag', 1)

        # 决策变量（仅定义在当前滚动时域内）
        P_dis_RT   = model.addVars(Horizon, lb=0.0, name="P_dis_RT")
        P_ch_RT    = model.addVars(Horizon, lb=0.0, name="P_ch_RT")
        SOC_RT     = model.addVars(Horizon, lb=SOC_min, ub=SOC_max, name="SOC_RT")
        P_PV_RT    = model.addVars(Horizon, lb=0.0, name="P_PV_RT")
        P_PV2B_RT  = model.addVars(Horizon, lb=0.0, name="P_PV2B_RT")
        P_curt_RT  = model.addVars(Horizon, lb=0.0, name="P_curt_RT")
        u_RT       = model.addVars(Horizon, vtype=GRB.BINARY, name="u_RT")
        # [Change 5] 新增偏差正负部分变量
        dev_pos    = model.addVars(Horizon, lb=0.0, name="dev_pos")
        dev_neg    = model.addVars(Horizon, lb=0.0, name="dev_neg")

        # ========== 4. 定义约束 ==========

        # C1-RT. 实时光伏功率平衡
        model.addConstrs(
            (P_PV_RT[tau] + P_PV2B_RT[tau] + P_curt_RT[tau] == P_PV_total_RT[tau]
             for tau in Horizon),
            name="C1_RT_PV_balance"
        )

        # C2-RT. 实时放电功率上限
        model.addConstrs(
            (P_dis_RT[tau] <= u_RT[tau] * P_dis_max for tau in Horizon),
            name="C2_RT_dis_limit"
        )

        # C3-RT. 实时充电功率上限（含光伏直充）
        model.addConstrs(
            (P_ch_RT[tau] + P_PV2B_RT[tau] <= (1 - u_RT[tau]) * P_ch_max
             for tau in Horizon),
            name="C3_RT_ch_limit"
        )

        # C4-RT. 实时放电功率爬坡约束 |P_dis(τ) - P_dis(τ-1)| ≤ ΔP_ramp
        for tau in Horizon:
            if tau == k:
                # [Change 7] 首时段与上一已执行时段进行滚动链接
                if prev_P_dis_exec is not None:
                    model.addConstr(
                        P_dis_RT[tau] - prev_P_dis_exec <= dP_ramp,
                        name=f"C4_RT_dis_ramp_up_init_{tau}"
                    )
                    model.addConstr(
                        prev_P_dis_exec - P_dis_RT[tau] <= dP_ramp,
                        name=f"C4_RT_dis_ramp_down_init_{tau}"
                    )
            else:
                model.addConstr(
                    P_dis_RT[tau] - P_dis_RT[tau - 1] <= dP_ramp,
                    name=f"C4_RT_dis_ramp_up_{tau}"
                )
                model.addConstr(
                    P_dis_RT[tau - 1] - P_dis_RT[tau] <= dP_ramp,
                    name=f"C4_RT_dis_ramp_down_{tau}"
                )

        # C5-RT. 实时充电功率爬坡约束 |P_ch(τ) - P_ch(τ-1)| ≤ ΔP_ramp
        for tau in Horizon:
            if tau == k:
                # [Change 7] 首时段与上一已执行时段进行滚动链接
                if prev_P_ch_exec is not None:
                    model.addConstr(
                        P_ch_RT[tau] - prev_P_ch_exec <= dP_ramp,
                        name=f"C5_RT_ch_ramp_up_init_{tau}"
                    )
                    model.addConstr(
                        prev_P_ch_exec - P_ch_RT[tau] <= dP_ramp,
                        name=f"C5_RT_ch_ramp_down_init_{tau}"
                    )
            else:
                model.addConstr(
                    P_ch_RT[tau] - P_ch_RT[tau - 1] <= dP_ramp,
                    name=f"C5_RT_ch_ramp_up_{tau}"
                )
                model.addConstr(
                    P_ch_RT[tau - 1] - P_ch_RT[tau] <= dP_ramp,
                    name=f"C5_RT_ch_ramp_down_{tau}"
                )

        # C6-RT / C8-RT. 实时SOC动态方程与滚动初值链接
        for tau in Horizon:
            # [Change 7] k 时刻起点采用观测SOC（k=0时即SOC_init）
            soc_prev = soc_obs_prev if tau == k else SOC_RT[tau - 1]
            model.addConstr(
                SOC_RT[tau] == soc_prev
                + (eta_ch * (P_ch_RT[tau] + P_PV2B_RT[tau])
                   - P_dis_RT[tau] / eta_dis) * dt_RT / E_max,
                name=f"C6_RT_SOC_dyn_{tau}"
            )

        # C7-RT. 实时SOC边界（已通过变量lb/ub实现）

        # C9-RT. 实时POI正向注入限制
        model.addConstrs(
            (P_PV_RT[tau] + P_dis_RT[tau] - P_ch_RT[tau] <= P_POI_max
             for tau in Horizon),
            name="C9_RT_POI_export"
        )

        # C10-RT. 实时POI反向取电限制
        model.addConstrs(
            (P_ch_RT[tau] - P_PV_RT[tau] - P_dis_RT[tau] <= P_POI_imp_max
             for tau in Horizon),
            name="C10_RT_POI_import"
        )

        # [Change 5] C12-RT. 偏差分解：
        # P_net_RT - P_net_DA_tilde = dev_pos - dev_neg
        model.addConstrs(
            (
                (P_PV_RT[tau] + P_dis_RT[tau] - P_ch_RT[tau]) - P_net_DA_tilde[t_of_tau(tau)]
                == dev_pos[tau] - dev_neg[tau]
                for tau in Horizon
            ),
            name="C12_RT_dev_decomp"
        )

        # C13-RT. 偏差非负约束已通过 lb=0 实现
        # C14-RT. 功率非负约束已通过 lb=0 实现

        # ========== 5. 定义目标函数 ==========
        # [Change 6] Stage 2 目标函数改为：
        # max Σ [ -c_neg*dev_neg - c_pos*dev_pos
        #         - (c_deg/2)*(P_dis + P_ch + P_PV2B)
        #         - c_curt*P_curt ] * dt_RT
        obj_RT = gp.quicksum(
            - c_neg * dev_neg[tau] * dt_RT
            - c_pos * dev_pos[tau] * dt_RT
            - (c_deg / 2.0) * (P_dis_RT[tau] + P_ch_RT[tau] + P_PV2B_RT[tau]) * dt_RT
            - c_curt * P_curt_RT[tau] * dt_RT
            for tau in Horizon
        )
        model.setObjective(obj_RT, GRB.MAXIMIZE)

        # ========== 6. 求解 ==========
        model.optimize()

        if model.status != GRB.OPTIMAL:
            raise RuntimeError(f"Stage 2 在滚动时刻 k={k} 未找到最优解，状态码: {model.status}")

        # ========== 7. 只提取并执行首时段决策 ==========
        tau_exec = k
        P_dis_exec   = P_dis_RT[tau_exec].X
        P_ch_exec    = P_ch_RT[tau_exec].X
        SOC_exec     = SOC_RT[tau_exec].X
        P_PV_exec    = P_PV_RT[tau_exec].X
        P_PV2B_exec  = P_PV2B_RT[tau_exec].X
        P_curt_exec  = P_curt_RT[tau_exec].X
        u_exec       = u_RT[tau_exec].X
        dev_pos_exec = dev_pos[tau_exec].X
        dev_neg_exec = dev_neg[tau_exec].X

        P_net_exec = P_PV_exec + P_dis_exec - P_ch_exec
        dP_exec = P_net_exec - P_net_DA_tilde[t_of_tau(tau_exec)]

        # 保存执行结果
        P_dis_RT_val[tau_exec]   = P_dis_exec
        P_ch_RT_val[tau_exec]    = P_ch_exec
        SOC_RT_val[tau_exec]     = SOC_exec
        P_PV_RT_val[tau_exec]    = P_PV_exec
        P_PV2B_RT_val[tau_exec]  = P_PV2B_exec
        P_curt_RT_val[tau_exec]  = P_curt_exec
        u_RT_val[tau_exec]       = u_exec
        P_net_RT_val[tau_exec]   = P_net_exec
        dev_pos_val[tau_exec]    = dev_pos_exec
        dev_neg_val[tau_exec]    = dev_neg_exec
        dP_net_val[tau_exec]     = dP_exec

        # [Change 7] 记录执行时段对应的一步目标值
        obj_step_val[tau_exec] = (
            - c_neg * dev_neg_exec * dt_RT
            - c_pos * dev_pos_exec * dt_RT
            - (c_deg / 2.0) * (P_dis_exec + P_ch_exec + P_PV2B_exec) * dt_RT
            - c_curt * P_curt_exec * dt_RT
        )

        # [Change 7] 更新下一滚动时刻所需的 observed SOC 与上一步功率
        soc_obs_prev = SOC_exec
        prev_P_dis_exec = P_dis_exec
        prev_P_ch_exec = P_ch_exec

    result_rt = {
        'status'      : 'Optimal',
        'obj_value'   : obj_step_val.sum(),
        'obj_step'    : obj_step_val,
        'P_dis_RT'    : P_dis_RT_val,
        'P_ch_RT'     : P_ch_RT_val,
        'SOC_RT'      : SOC_RT_val,
        'P_PV_RT'     : P_PV_RT_val,
        'P_PV2B_RT'   : P_PV2B_RT_val,
        'P_curt_RT'   : P_curt_RT_val,
        'u_RT'        : u_RT_val,
        'P_net_RT'    : P_net_RT_val,
        'dP_net'      : dP_net_val,
        # [Change 5] 输出偏差正负分量
        'dev_pos'     : dev_pos_val,
        'dev_neg'     : dev_neg_val,
        'lambda_RT'   : lambda_RT,   # 保留用于事后分析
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
    # [Change 8] 保持主流程接口不变，但 Stage 2 内部已改为 rolling horizon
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
    RT_RAMP_LIMIT_MW_PER_INTERVAL = 20.0
    price_dir = _workspace.resolve_path('code/data/market_data/PJM/PRICE')
    pv_dir = _workspace.resolve_path('code/data/market_data/PJM/PV')

    # ---------- 针对 20250921-20251020 调优后的默认风险控制参数 ----------
    # DA: 明显放松鲁棒PV边际与 must-offer 偏差修正，提升高价值日的可交付承诺。
    W_DEL_DA = 0.25
    M_PV_DA = 0.00
    ALPHA_0_DA = 0.90
    DELTA_PV_DA = 0.05
    ALPHA_FLOOR_DA = 0.75
    # RT: 拉长滚动窗口、降低退化成本并减轻偏差惩罚，保留偏向负偏差的风险控制。
    H_RT = 10
    C_POS_RT = 2.5
    C_NEG_RT = 20.0
    C_DEG_RT = 0.0

    # ---------- 自定义求解日期范围（含首尾，格式 YYYYMMDD） ----------
    start_date = "20250601"
    end_date = "20251031"
    date_list = [d.strftime("%Y%m%d") for d in pd.date_range(start=start_date, end=end_date, freq="D")]
    print(f"Running {len(date_list)} day(s): {start_date} -> {end_date}")

    for date in date_list:
        month_tag = date[:6]
        results_dir = _workspace.resolve_path(f'code/attribution/results/PJM/storage_pv/legacy_strategies/results_forecast_improve4_heuristic/results_forecast_improve4_heuristic_{month_tag}')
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
            'w_del'        : W_DEL_DA,
            'm_PV'         : M_PV_DA,
            'alpha_0'      : ALPHA_0_DA,
            'delta_PV'     : DELTA_PV_DA,
            'alpha_floor'  : ALPHA_FLOOR_DA,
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
            'H'            : H_RT,
            'c_pos'        : C_POS_RT,
            'c_neg'        : C_NEG_RT,
        }

        results = solve_two_stage_optimization(params_da=params_da, params_rt=params_rt)
        output_path = f"{results_dir}/StoragePV_{date}_results.json"
        with _workspace.open_file(output_path, "w", encoding="utf-8") as f:
            json.dump(_to_json_serializable(results), f, ensure_ascii=False, indent=2)
        print(f"Results saved to: {output_path}")
