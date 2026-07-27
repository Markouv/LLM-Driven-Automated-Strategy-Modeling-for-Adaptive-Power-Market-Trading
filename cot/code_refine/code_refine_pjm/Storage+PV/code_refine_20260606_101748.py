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
        - c_deg_DA   : float, 日前单位throughput退化成本 [$/MWh]
        ---- 光伏系统参数 ----
        - P_PV_cap   : float, 光伏装机容量 [MW]
        - f_PV_DA    : np.ndarray(24,), 日前光伏出力归一化预测系数
        - c_curt     : float, 弃光惩罚成本 [$/MWh]
        ---- POI参数 ----
        - P_POI_max     : float, POI正向功率上限 [MW]
        - P_POI_imp_max : float, POI反向功率上限 [MW]
        ---- 时间参数 ----
        - dt_DA      : float, 日前时段长度 [h], 默认1.0
        ---- 风险控制参数 ----
        - alpha      : float, 光伏日前保守投标系数, [0,1]
        - m_PV_DA    : float, 日前光伏鲁棒裕度, >=0
        - c_sm_DA    : float, 日前净注入平滑惩罚系数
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
    c_deg_DA    = params_da['c_deg_DA']          # [Change 4] refined Stage 1 objective includes day-ahead degradation cost

    P_PV_cap    = params_da['P_PV_cap']
    f_PV_DA     = np.asarray(params_da['f_PV_DA'])
    c_curt      = params_da['c_curt']

    P_POI_max     = params_da['P_POI_max']
    P_POI_imp_max = params_da['P_POI_imp_max']

    dt_DA       = params_da.get('dt_DA', 1.0)
    alpha       = params_da['alpha']
    m_PV_DA     = params_da['m_PV_DA']           # [Change 1] refined logic defines robust day-ahead PV forecast margin
    c_sm_DA     = params_da['c_sm_DA']           # [Change 2] refined logic adds smoothness penalty

    # [Change 1] Robust day-ahead PV coefficient and available PV power per refined logic (DA-2)~(DA-3)
    f_PV_DA_rob = np.maximum(0.0, f_PV_DA - m_PV_DA)
    P_PV_avail_DA = f_PV_DA_rob * P_PV_cap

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
    s_DA       = model.addVars(range(1, T_DA), lb=0.0, name="s_DA")  # [Change 2] smoothness auxiliary variables for t=2,...,24 in 1-based indexing

    # [Change 2] Net injection linear expressions for smoothness constraints and Stage 1 commitment output
    P_net_DA_expr = {
        t: P_PV_DA[t] + P_dis_DA[t] - P_ch_DA[t]
        for t in T_set
    }

    # ========== 3. 定义约束 ==========

    # [Change 3] C1-DA. 鲁棒日前光伏可用出力约束：由等式改为不超过保守可用功率的约束（DA-4）
    model.addConstrs(
        (P_PV_DA[t] + P_PV2B_DA[t] + P_curt_DA[t] <= P_PV_avail_DA[t]
         for t in T_set),
        name="C1_DA_PV_availability"
    )

    # [Change 3] C2-DA. PJM光伏必报规则基于鲁棒光伏可用出力（DA-5）
    model.addConstrs(
        (P_PV_DA[t] + P_PV2B_DA[t] >= alpha * P_PV_avail_DA[t]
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

    # [Change 2] C15-DA/C16-DA. 日前净注入平滑绝对值线性化约束
    model.addConstrs(
        (s_DA[t] >= P_net_DA_expr[t] - P_net_DA_expr[t - 1]
         for t in range(1, T_DA)),
        name="C15_DA_smooth_upper"
    )
    model.addConstrs(
        (s_DA[t] >= -(P_net_DA_expr[t] - P_net_DA_expr[t - 1])
         for t in range(1, T_DA)),
        name="C16_DA_smooth_lower"
    )

    # ========== 4. 定义目标函数 ==========
    # [Change 4] Stage 1 refined objective:
    # min Z^DA_ref = Σ [c_curt·P_curt_DA·Δt_DA + (c_deg_DA/2)·(P_dis_DA+P_ch_DA+P_PV2B_DA)·Δt_DA] + Σ c_sm_DA·s_DA
    obj_DA = gp.quicksum(
        c_curt * P_curt_DA[t] * dt_DA
        + (c_deg_DA / 2.0) * (P_dis_DA[t] + P_ch_DA[t] + P_PV2B_DA[t]) * dt_DA
        for t in T_set
    ) + gp.quicksum(
        c_sm_DA * s_DA[t]
        for t in range(1, T_DA)
    )
    model.setObjective(obj_DA, GRB.MINIMIZE)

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
    s_DA_val       = np.array([s_DA[t].X for t in range(1, T_DA)])  # [Change 2]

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
        's_DA'           : s_DA_val,            # [Change 2] smoothness auxiliary variable values
        'f_PV_DA_rob'    : f_PV_DA_rob,         # [Change 1] robust PV coefficient record
        'P_PV_avail_DA'  : P_PV_avail_DA,       # [Change 1] robust available PV record
        'P_net_DA_tilde' : P_net_DA_tilde,      # ★ 传递给Stage 2
    }
    return result_da

# ============================================================
# Stage 2: 实时市场调度优化模型（滚动优化）
# ============================================================
def solve_real_time_stage(params_rt, P_net_DA_tilde):
    """
    第二次优化：实时市场调度（运行日滚动优化）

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
        ---- 时间参数 ----
        - dt_RT      : float, 实时时段长度 [h], 默认0.5
        - H          : int, 滚动优化时域长度
        ---- 偏差惩罚参数 ----
        - pi_short   : float, 实时短缺偏差惩罚 [$/MWh]
        - pi_long    : float, 实时超发偏差惩罚 [$/MWh]
        ---- 风险控制参数 ----
        - m_PV_RT    : float, 实时光伏安全裕度, 默认0.15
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

    dt_RT       = params_rt.get('dt_RT', 0.5)
    H           = params_rt['H']                           # [Change 5] rolling horizon length
    pi_short    = params_rt['pi_short']                   # [Change 8] shortfall penalty
    pi_long     = params_rt['pi_long']                    # [Change 8] over-delivery penalty
    m_PV_RT     = params_rt.get('m_PV_RT', 0.15)          # [Change 6] safe PV margin, default 0.15

    P_net_DA_tilde = np.asarray(P_net_DA_tilde)
    assert P_net_DA_tilde.shape[0] == T_DA, \
        f"P_net_DA_tilde 长度应为 {T_DA}, 实际为 {P_net_DA_tilde.shape[0]}"
    assert f_PV_RT.shape[0] == T_RT, \
        f"f_PV_RT 长度应为 {T_RT}, 实际为 {f_PV_RT.shape[0]}"
    assert H >= 1, "H 必须为正整数"

    # [Change 9] 初始化滚动执行结果数组
    P_dis_RT_val   = np.zeros(T_RT)
    P_ch_RT_val    = np.zeros(T_RT)
    SOC_RT_val     = np.zeros(T_RT)
    P_PV_RT_val    = np.zeros(T_RT)
    P_PV2B_RT_val  = np.zeros(T_RT)
    P_curt_RT_val  = np.zeros(T_RT)
    u_RT_val       = np.zeros(T_RT)
    P_net_RT_val   = np.zeros(T_RT)
    dP_net_val     = np.zeros(T_RT)
    delta_short_val = np.zeros(T_RT)
    delta_long_val  = np.zeros(T_RT)
    obj_step_val    = np.zeros(T_RT)
    f_PV_RT_safe_val = np.zeros(T_RT)
    P_PV_avail_RT_val = np.zeros(T_RT)

    # [Change 7] 滚动优化外部状态：上一时段实际执行SOC和功率
    soc_prev_actual = SOC_init
    prev_dis_actual = 0.0
    prev_ch_actual  = 0.0

    total_obj_value = 0.0

    # ========== 2. 滚动求解 ==========
    for k in Tau_all:
        horizon_end = min(k + H, T_RT)
        Horizon = list(range(k, horizon_end))

        # [Change 6] Safe real-time PV forecast and available PV for current rolling horizon
        f_PV_RT_safe_h = (1.0 - m_PV_RT) * f_PV_RT[Horizon]
        P_PV_avail_RT_h = f_PV_RT_safe_h * P_PV_cap

        model = gp.Model(f"Stage2_RealTime_Rolling_k{k}")
        model.setParam('OutputFlag', 1)

        # 决策变量
        P_dis_RT   = model.addVars(Horizon, lb=0.0, name="P_dis_RT")
        P_ch_RT    = model.addVars(Horizon, lb=0.0, name="P_ch_RT")
        SOC_RT     = model.addVars(Horizon, lb=SOC_min, ub=SOC_max, name="SOC_RT")
        P_PV_RT    = model.addVars(Horizon, lb=0.0, name="P_PV_RT")
        P_PV2B_RT  = model.addVars(Horizon, lb=0.0, name="P_PV2B_RT")
        P_curt_RT  = model.addVars(Horizon, lb=0.0, name="P_curt_RT")
        u_RT       = model.addVars(Horizon, vtype=GRB.BINARY, name="u_RT")
        delta_short = model.addVars(Horizon, lb=0.0, name="delta_short")  # [Change 6] shortfall deviation variable
        delta_long  = model.addVars(Horizon, lb=0.0, name="delta_long")   # [Change 6] over-delivery deviation variable

        # [Change 6] Net injection expressions within rolling horizon
        P_net_RT_expr = {
            tau: P_PV_RT[tau] + P_dis_RT[tau] - P_ch_RT[tau]
            for tau in Horizon
        }

        # ========== 3. 定义约束 ==========

        # [Change 6] C1-RT. Safe PV availability constraint (RT-4)
        model.addConstrs(
            (P_PV_RT[tau] + P_PV2B_RT[tau] + P_curt_RT[tau] <= P_PV_avail_RT_h[idx]
             for idx, tau in enumerate(Horizon)),
            name="C1_RT_PV_availability"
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

        # [Change 7] C4-RT/C5-RT. 实时爬坡约束：首时段相对上一已执行功率，其余时段为滚动时域内部相邻时段
        first_tau = Horizon[0]
        model.addConstr(
            P_dis_RT[first_tau] - prev_dis_actual <= dP_ramp,
            name=f"C4_RT_dis_ramp_up_init_{k}"
        )
        model.addConstr(
            prev_dis_actual - P_dis_RT[first_tau] <= dP_ramp,
            name=f"C4_RT_dis_ramp_down_init_{k}"
        )
        model.addConstr(
            P_ch_RT[first_tau] - prev_ch_actual <= dP_ramp,
            name=f"C5_RT_ch_ramp_up_init_{k}"
        )
        model.addConstr(
            prev_ch_actual - P_ch_RT[first_tau] <= dP_ramp,
            name=f"C5_RT_ch_ramp_down_init_{k}"
        )

        model.addConstrs(
            (P_dis_RT[tau] - P_dis_RT[tau - 1] <= dP_ramp
             for tau in Horizon if tau >= k + 1),
            name="C4_RT_dis_ramp_up"
        )
        model.addConstrs(
            (P_dis_RT[tau - 1] - P_dis_RT[tau] <= dP_ramp
             for tau in Horizon if tau >= k + 1),
            name="C4_RT_dis_ramp_down"
        )

        model.addConstrs(
            (P_ch_RT[tau] - P_ch_RT[tau - 1] <= dP_ramp
             for tau in Horizon if tau >= k + 1),
            name="C5_RT_ch_ramp_up"
        )
        model.addConstrs(
            (P_ch_RT[tau - 1] - P_ch_RT[tau] <= dP_ramp
             for tau in Horizon if tau >= k + 1),
            name="C5_RT_ch_ramp_down"
        )

        # [Change 5] C6-RT. 滚动SOC动态方程，首时段以上一已知实际SOC为初值（RT-10~RT-12）
        for tau in Horizon:
            soc_prev = soc_prev_actual if tau == first_tau else SOC_RT[tau - 1]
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
             for tau in Horizon),
            name="C9_RT_POI_export"
        )

        # C10-RT. 实时POI反向取电限制
        model.addConstrs(
            (P_ch_RT[tau] - P_PV_RT[tau] - P_dis_RT[tau] <= P_POI_imp_max
             for tau in Horizon),
            name="C10_RT_POI_import"
        )

        # [Change 6] C15-RT. 偏差分解约束（RT-15）
        model.addConstrs(
            (P_net_RT_expr[tau] - P_net_DA_tilde[t_of_tau(tau)] == delta_long[tau] - delta_short[tau]
             for tau in Horizon),
            name="C15_RT_deviation_decomp"
        )

        # C11-RT. 非负约束（已通过变量lb=0实现）

        # ========== 4. 定义目标函数 ==========
        # [Change 8] Stage 2 refined rolling objective:
        # min Σ [pi_short*delta_short + pi_long*delta_long + (c_deg/2)*(P_dis+P_ch+P_PV2B) + c_curt*P_curt] * dt_RT
        obj_RT = gp.quicksum(
            pi_short * delta_short[tau] * dt_RT
            + pi_long * delta_long[tau] * dt_RT
            + (c_deg / 2.0) * (P_dis_RT[tau] + P_ch_RT[tau] + P_PV2B_RT[tau]) * dt_RT
            + c_curt * P_curt_RT[tau] * dt_RT
            for tau in Horizon
        )
        model.setObjective(obj_RT, GRB.MINIMIZE)

        # ========== 5. 求解 ==========
        model.optimize()

        if model.status != GRB.OPTIMAL:
            raise RuntimeError(f"Stage 2 滚动步 k={k} 未找到最优解，状态码: {model.status}")

        # [Change 9] 仅执行滚动优化首时段决策
        tau_exec = first_tau
        P_dis_exec = P_dis_RT[tau_exec].X
        P_ch_exec = P_ch_RT[tau_exec].X
        SOC_exec = SOC_RT[tau_exec].X
        P_PV_exec = P_PV_RT[tau_exec].X
        P_PV2B_exec = P_PV2B_RT[tau_exec].X
        P_curt_exec = P_curt_RT[tau_exec].X
        u_exec = u_RT[tau_exec].X
        delta_short_exec = delta_short[tau_exec].X
        delta_long_exec = delta_long[tau_exec].X
        P_net_exec = P_PV_exec + P_dis_exec - P_ch_exec
        dP_net_exec = P_net_exec - P_net_DA_tilde[t_of_tau(tau_exec)]

        P_dis_RT_val[tau_exec] = P_dis_exec
        P_ch_RT_val[tau_exec] = P_ch_exec
        SOC_RT_val[tau_exec] = SOC_exec
        P_PV_RT_val[tau_exec] = P_PV_exec
        P_PV2B_RT_val[tau_exec] = P_PV2B_exec
        P_curt_RT_val[tau_exec] = P_curt_exec
        u_RT_val[tau_exec] = u_exec
        P_net_RT_val[tau_exec] = P_net_exec
        dP_net_val[tau_exec] = dP_net_exec
        delta_short_val[tau_exec] = delta_short_exec
        delta_long_val[tau_exec] = delta_long_exec
        obj_step_val[tau_exec] = model.ObjVal
        f_PV_RT_safe_val[tau_exec] = (1.0 - m_PV_RT) * f_PV_RT[tau_exec]
        P_PV_avail_RT_val[tau_exec] = f_PV_RT_safe_val[tau_exec] * P_PV_cap

        total_obj_value += model.ObjVal

        # [Change 7] 更新滚动外部状态供下一次优化使用
        soc_prev_actual = SOC_exec
        prev_dis_actual = P_dis_exec
        prev_ch_actual = P_ch_exec

    result_rt = {
        'status'          : 'Optimal',
        'obj_value'       : total_obj_value,      # [Change 9] aggregate rolling objective values
        'obj_step'        : obj_step_val,
        'P_dis_RT'        : P_dis_RT_val,
        'P_ch_RT'         : P_ch_RT_val,
        'SOC_RT'          : SOC_RT_val,
        'P_PV_RT'         : P_PV_RT_val,
        'P_PV2B_RT'       : P_PV2B_RT_val,
        'P_curt_RT'       : P_curt_RT_val,
        'u_RT'            : u_RT_val,
        'P_net_RT'        : P_net_RT_val,
        'dP_net'          : dP_net_val,
        'delta_short'     : delta_short_val,      # [Change 6]
        'delta_long'      : delta_long_val,       # [Change 6]
        'f_PV_RT_safe'    : f_PV_RT_safe_val,     # [Change 6]
        'P_PV_avail_RT'   : P_PV_avail_RT_val,    # [Change 6]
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
    print("Stage 2: 实时市场滚动调度优化")
    print("=" * 60)
    result_rt = solve_real_time_stage(params_rt, P_net_DA_tilde)

    summary = {
        'result_da': result_da,
        'result_rt': result_rt,
    }

    return summary