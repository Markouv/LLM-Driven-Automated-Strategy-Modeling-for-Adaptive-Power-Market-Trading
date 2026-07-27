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
        - P_dis_max    : float, 储能最大放电功率 [MW]
        - P_ch_max     : float, 储能最大充电功率 [MW]
        - E_max        : float, 储能额定能量容量 [MWh]
        - SOC_min      : float, SOC下限
        - SOC_max      : float, SOC上限
        - SOC_init     : float, 日初SOC初始值
        - eta_ch       : float, 充电效率
        - eta_dis      : float, 放电效率
        - c_deg_DA     : float, 日前阶段单位throughput退化成本 [$/MWh]
        ---- 光伏系统参数 ----
        - P_PV_cap     : float, 光伏装机容量 [MW]
        - f_PV_DA      : np.ndarray(24,), 日前光伏出力归一化预测系数
        - m_PV         : np.ndarray(24,) 或 float, 日前光伏鲁棒裕度
        - c_curt       : float, 弃光惩罚成本 [$/MWh]
        ---- POI参数 ----
        - P_POI_max     : float, POI正向功率上限 [MW]
        - P_POI_imp_max : float, POI反向功率上限 [MW]
        ---- 市场价格参数（保留但不用于 refined objective）----
        - lambda_DA    : np.ndarray(24,), 日前LMP预测 [$/MWh]
        ---- 时间参数 ----
        - dt_DA        : float, 日前时段长度 [h], 默认1.0
        ---- 风险控制参数 ----
        - rho_risk_DA  : float, 日前承诺风险惩罚系数
        - gamma_cover  : float, 电池可用于覆盖PV承诺的放电容量比例, [0,1]
        - alpha        : float, 保留旧参数，不用于 refined constraint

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
    c_deg_DA    = params_da['c_deg_DA']                     # [Change 1] refined Stage 1 degradation parameter

    P_PV_cap    = params_da['P_PV_cap']
    f_PV_DA     = np.asarray(params_da['f_PV_DA'])
    m_PV_raw    = params_da['m_PV']                         # [Change 1] robust PV margin input
    c_curt      = params_da['c_curt']

    P_POI_max     = params_da['P_POI_max']
    P_POI_imp_max = params_da['P_POI_imp_max']

    lambda_DA   = np.asarray(params_da['lambda_DA'])        # 保留输入但 refined objective 不使用
    dt_DA       = params_da.get('dt_DA', 1.0)
    alpha       = params_da.get('alpha', None)              # [Change 1] 保留旧参数但不使用
    rho_risk_DA = params_da['rho_risk_DA']                  # [Change 1] commitment risk penalty
    gamma_cover = params_da['gamma_cover']                  # [Change 1] battery coverage cap ratio

    # [Change 1] 鲁棒光伏可用出力构造
    if np.isscalar(m_PV_raw):
        m_PV = np.full(T_DA, float(m_PV_raw))
    else:
        m_PV = np.asarray(m_PV_raw)
    assert f_PV_DA.shape[0] == T_DA, f"f_PV_DA 长度应为 {T_DA}, 实际为 {f_PV_DA.shape[0]}"
    assert m_PV.shape[0] == T_DA, f"m_PV 长度应为 {T_DA}, 实际为 {m_PV.shape[0]}"

    # 日前光伏总可用出力（中间变量）
    P_PV_total_DA = f_PV_DA * P_PV_cap

    # [Change 1] refined Stage 1 robust PV availability
    f_PV_rob = np.maximum(0.0, f_PV_DA - m_PV)
    P_PV_rob = f_PV_rob * P_PV_cap

    # ========== 2. 建立模型与定义变量 ==========
    model = gp.Model("Stage1_DayAhead")
    model.setParam('OutputFlag', 1)

    # 决策变量
    P_dis_DA        = model.addVars(T_set, lb=0.0, name="P_dis_DA")
    P_ch_DA         = model.addVars(T_set, lb=0.0, name="P_ch_DA")
    SOC_DA          = model.addVars(T_set, lb=SOC_min, ub=SOC_max, name="SOC_DA")
    P_PV_DA         = model.addVars(T_set, lb=0.0, name="P_PV_DA")
    P_PV2B_DA       = model.addVars(T_set, lb=0.0, name="P_PV2B_DA")
    P_curt_DA       = model.addVars(T_set, lb=0.0, name="P_curt_DA")
    u_DA            = model.addVars(T_set, vtype=GRB.BINARY, name="u_DA")
    P_commit_DA     = model.addVars(T_set, lb=0.0, name="P_commit_DA")          # [Change 2] C10-DA commitment proxy
    P_cover_ESS_DA  = model.addVars(T_set, lb=0.0, name="P_cover_ESS_DA")       # [Change 2] C2a-DA battery coverage

    # ========== 3. 定义约束 ==========

    # C1-DA. 日前光伏功率平衡
    model.addConstrs(
        (P_PV_DA[t] + P_PV2B_DA[t] + P_curt_DA[t] == P_PV_rob[t]
         for t in T_set),
        name="C1_DA_PV_balance"
    )  # [Change 3] use robust PV available power instead of point forecast PV total

    # C2-DA. Robust PV commitment upper bound
    model.addConstrs(
        (P_PV_DA[t] + P_PV2B_DA[t] <= P_PV_rob[t] + P_cover_ESS_DA[t]
         for t in T_set),
        name="C2_DA_PV_commit_upper"
    )  # [Change 3] replaced legacy must-offer rule

    # C2a-DA. Battery coverage cap
    model.addConstrs(
        (P_cover_ESS_DA[t] <= gamma_cover * P_dis_max
         for t in T_set),
        name="C2a_DA_cover_cap"
    )  # [Change 3] explicit cap on ESS support for PV commitment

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

    # C10-DA. Commitment-risk proxy lower bound
    model.addConstrs(
        (P_commit_DA[t] >= P_PV_DA[t] + P_dis_DA[t] - P_ch_DA[t]
         for t in T_set),
        name="C10_DA_commit_proxy"
    )  # [Change 4] commitment proxy covers day-ahead net injection

    # C11-DA. Commitment-risk proxy nonnegativity（已通过变量lb=0实现）

    # C12-DA. 非负约束（已通过变量lb=0实现）

    # ========== 4. 定义目标函数 ==========
    # [Change 5] refined Stage 1 objective:
    # max Z^DA_ref = Σ [ -c_curt*P_curt_DA*dt
    #                    -(c_deg_DA/2)*(P_dis_DA + P_ch_DA + P_PV2B_DA)*dt
    #                    -rho_risk_DA*P_commit_DA*dt ]
    obj_DA = gp.quicksum(
        - c_curt * P_curt_DA[t] * dt_DA
        - (c_deg_DA / 2.0) * (P_dis_DA[t] + P_ch_DA[t] + P_PV2B_DA[t]) * dt_DA
        - rho_risk_DA * P_commit_DA[t] * dt_DA
        for t in T_set
    )
    model.setObjective(obj_DA, GRB.MAXIMIZE)

    # ========== 5. 求解 ==========
    model.optimize()

    # ========== 6. 结果输出 ==========
    if model.status != GRB.OPTIMAL:
        raise RuntimeError(f"Stage 1 未找到最优解，状态码: {model.status}")

    P_dis_DA_val       = np.array([P_dis_DA[t].X       for t in T_set])
    P_ch_DA_val        = np.array([P_ch_DA[t].X        for t in T_set])
    SOC_DA_val         = np.array([SOC_DA[t].X         for t in T_set])
    P_PV_DA_val        = np.array([P_PV_DA[t].X        for t in T_set])
    P_PV2B_DA_val      = np.array([P_PV2B_DA[t].X      for t in T_set])
    P_curt_DA_val      = np.array([P_curt_DA[t].X      for t in T_set])
    u_DA_val           = np.array([u_DA[t].X           for t in T_set])
    P_commit_DA_val    = np.array([P_commit_DA[t].X    for t in T_set])          # [Change 6]
    P_cover_ESS_DA_val = np.array([P_cover_ESS_DA[t].X for t in T_set])          # [Change 6]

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
        'P_commit_DA'       : P_commit_DA_val,             # [Change 6]
        'P_cover_ESS_DA'    : P_cover_ESS_DA_val,          # [Change 6]
        'P_PV_total_DA'     : P_PV_total_DA,               # [Change 6] retain point forecast PV total for traceability
        'f_PV_rob'          : f_PV_rob,                    # [Change 6]
        'P_PV_rob'          : P_PV_rob,                    # [Change 6]
        'P_net_DA_tilde'    : P_net_DA_tilde,              # ★ 传递给Stage 2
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
        ---- 市场价格参数（保留但不用于 refined objective）----
        - lambda_RT  : np.ndarray(48,), 实时LMP预测 [$/MWh]
        ---- 偏差惩罚参数 ----
        - pi_short   : float, 短偏差惩罚系数
        - pi_long    : float, 长偏差惩罚系数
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
    f_PV_RT_arr = np.asarray(params_rt['f_PV_RT'])
    c_curt      = params_rt['c_curt']

    P_POI_max     = params_rt['P_POI_max']
    P_POI_imp_max = params_rt['P_POI_imp_max']

    lambda_RT   = np.asarray(params_rt['lambda_RT'])        # 保留输入但 refined objective 不使用
    pi_short    = params_rt['pi_short']                     # [Change 10] short deviation penalty
    pi_long     = params_rt['pi_long']                      # [Change 10] long deviation penalty
    dt_RT       = params_rt.get('dt_RT', 0.5)

    P_net_DA_tilde = np.asarray(P_net_DA_tilde)
    assert P_net_DA_tilde.shape[0] == T_DA, \
        f"P_net_DA_tilde 长度应为 {T_DA}, 实际为 {P_net_DA_tilde.shape[0]}"
    assert f_PV_RT_arr.shape[0] == T_RT, \
        f"f_PV_RT 长度应为 {T_RT}, 实际为 {f_PV_RT_arr.shape[0]}"
    if pi_short <= pi_long:
        raise ValueError("refined strategy requires pi_short > pi_long")

    # 实时光伏总可用出力（中间变量）
    P_PV_total_RT = f_PV_RT_arr * P_PV_cap

    # ========== 2. 建立模型与定义变量 ==========
    model = gp.Model("Stage2_RealTime")
    model.setParam('OutputFlag', 1)

    # 决策变量
    P_dis_RT      = model.addVars(Tau_set, lb=0.0, name="P_dis_RT")
    P_ch_RT       = model.addVars(Tau_set, lb=0.0, name="P_ch_RT")
    SOC_RT        = model.addVars(Tau_set, lb=SOC_min, ub=SOC_max, name="SOC_RT")
    P_PV_RT       = model.addVars(Tau_set, lb=0.0, name="P_PV_RT")
    P_PV2B_RT     = model.addVars(Tau_set, lb=0.0, name="P_PV2B_RT")
    P_curt_RT     = model.addVars(Tau_set, lb=0.0, name="P_curt_RT")
    u_RT          = model.addVars(Tau_set, vtype=GRB.BINARY, name="u_RT")
    delta_short   = model.addVars(Tau_set, lb=0.0, name="delta_short")           # [Change 7]
    delta_long    = model.addVars(Tau_set, lb=0.0, name="delta_long")            # [Change 7]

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

    # C11-RT. Deviation decomposition
    model.addConstrs(
        (
            P_PV_RT[tau] + P_dis_RT[tau] - P_ch_RT[tau] - P_net_DA_tilde[t_of_tau(tau)]
            == delta_long[tau] - delta_short[tau]
            for tau in Tau_set
        ),
        name="C11_RT_deviation_decomposition"
    )  # [Change 8]

    # C12-RT. Deviation nonnegativity（已通过变量lb=0实现）
    # C13-RT. Nonnegativity and binary constraints（已通过变量lb=0与vtype实现）

    # ========== 4. 定义目标函数 ==========
    # [Change 9] refined Stage 2 objective:
    # max Z^RT_ref = Σ [ -pi_short*delta_short*dt
    #                    -pi_long*delta_long*dt
    #                    -(c_deg/2)*(P_dis_RT + P_ch_RT + P_PV2B_RT)*dt
    #                    -c_curt*P_curt_RT*dt ]
    obj_RT = gp.quicksum(
        - pi_short * delta_short[tau] * dt_RT
        - pi_long * delta_long[tau] * dt_RT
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

    P_dis_RT_val    = np.array([P_dis_RT[tau].X    for tau in Tau_set])
    P_ch_RT_val     = np.array([P_ch_RT[tau].X     for tau in Tau_set])
    SOC_RT_val      = np.array([SOC_RT[tau].X      for tau in Tau_set])
    P_PV_RT_val     = np.array([P_PV_RT[tau].X     for tau in Tau_set])
    P_PV2B_RT_val   = np.array([P_PV2B_RT[tau].X   for tau in Tau_set])
    P_curt_RT_val   = np.array([P_curt_RT[tau].X   for tau in Tau_set])
    u_RT_val        = np.array([u_RT[tau].X        for tau in Tau_set])
    delta_short_val = np.array([delta_short[tau].X for tau in Tau_set])          # [Change 11]
    delta_long_val  = np.array([delta_long[tau].X  for tau in Tau_set])          # [Change 11]

    # 实时净注入功率（中间变量）
    P_net_RT_val = P_PV_RT_val + P_dis_RT_val - P_ch_RT_val

    # 实时偏差量（相对日前承诺）
    dP_net_val = np.array([
        P_net_RT_val[tau] - P_net_DA_tilde[t_of_tau(tau)]
        for tau in Tau_set
    ])

    result_rt = {
        'status'       : 'Optimal',
        'obj_value'    : model.ObjVal,
        'P_dis_RT'     : P_dis_RT_val,
        'P_ch_RT'      : P_ch_RT_val,
        'SOC_RT'       : SOC_RT_val,
        'P_PV_RT'      : P_PV_RT_val,
        'P_PV2B_RT'    : P_PV2B_RT_val,
        'P_curt_RT'    : P_curt_RT_val,
        'u_RT'         : u_RT_val,
        'delta_short'  : delta_short_val,                    # [Change 11]
        'delta_long'   : delta_long_val,                     # [Change 11]
        'P_net_RT'     : P_net_RT_val,
        'dP_net'       : dP_net_val,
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