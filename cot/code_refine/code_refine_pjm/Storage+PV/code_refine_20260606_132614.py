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