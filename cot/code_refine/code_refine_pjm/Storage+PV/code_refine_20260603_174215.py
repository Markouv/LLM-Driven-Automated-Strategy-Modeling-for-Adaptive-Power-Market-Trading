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

        ---- refined策略新增参数（可选，缺省时采用稳健默认值）----
        - lambda_DA_bar : np.ndarray(24,), 日前稳健价格系数；若不给定则由da_mode决定
        - rho_net       : float, 日前净注入绝对规模惩罚系数
        - rho_swing     : float, 日前净注入波动惩罚系数
        - da_mode       : str, 'normal' or 'fallback'
        - delta_dis_DA  : float, 日前放电降额比例
        - delta_ch_DA   : float, 日前充电降额比例
        - m_POI         : np.ndarray(24,) or float, 日前POI商业软上限缓冲
        - pi_POI        : float, 日前POI软上限超限罚金
        - b_PV_DA       : float, 日前光伏偏差修正参数
        - m_PV_DA       : float, 日前光伏安全裕度参数
        - P_net_DA_0    : float, 日前净注入初始基线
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

    # [Change 1] refined DA风险控制参数与保守修正参数
    da_mode       = params_da.get('da_mode', 'normal')
    rho_net       = params_da.get('rho_net', 0.0)
    rho_swing     = params_da.get('rho_swing', 0.0)
    delta_dis_DA  = params_da.get('delta_dis_DA', 0.0)
    delta_ch_DA   = params_da.get('delta_ch_DA', 0.0)
    pi_POI        = params_da.get('pi_POI', 0.0)
    b_PV_DA       = params_da.get('b_PV_DA', 0.0)
    m_PV_DA       = params_da.get('m_PV_DA', 0.0)
    P_net_DA_0    = params_da.get('P_net_DA_0', 0.0)

    m_POI_input = params_da.get('m_POI', 0.0)
    if np.isscalar(m_POI_input):
        m_POI = np.full(T_DA, float(m_POI_input))
    else:
        m_POI = np.asarray(m_POI_input, dtype=float)
        assert m_POI.shape[0] == T_DA, \
            f"m_POI 长度应为 {T_DA}, 实际为 {m_POI.shape[0]}"

    lambda_DA_bar_input = params_da.get('lambda_DA_bar', None)
    if da_mode == 'fallback':
        lambda_DA_bar = np.zeros(T_DA)
    elif lambda_DA_bar_input is None:
        lambda_DA_bar = lambda_DA.copy()
    else:
        lambda_DA_bar = np.asarray(lambda_DA_bar_input, dtype=float)
        assert lambda_DA_bar.shape[0] == T_DA, \
            f"lambda_DA_bar 长度应为 {T_DA}, 实际为 {lambda_DA_bar.shape[0]}"

    # [Change 1] 日前光伏保守修正后的总可用出力
    f_PV_DA_adj = np.maximum(0.0, f_PV_DA - b_PV_DA) * (1.0 - m_PV_DA)
    P_PV_total_DA = f_PV_DA_adj * P_PV_cap

    # [Change 1] 日前有效充放电上限（降额后）
    P_dis_eff_DA = (1.0 - delta_dis_DA) * P_dis_max
    P_ch_eff_DA = (1.0 - delta_ch_DA) * P_ch_max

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

    # [Change 2] 新增日前净注入、绝对值线性化与POI软上限slack变量
    P_net_DA_var = model.addVars(T_set, lb=-GRB.INFINITY, name="P_net_DA")
    z_net_DA     = model.addVars(T_set, lb=0.0, name="z_net_DA")
    z_swing_DA   = model.addVars(T_set, lb=0.0, name="z_swing_DA")
    s_POI_DA     = model.addVars(T_set, lb=0.0, name="s_POI_DA")

    # ========== 3. 定义约束 ==========

    # C1-DA. 日前光伏功率平衡
    model.addConstrs(
        (P_PV_DA[t] + P_PV2B_DA[t] + P_curt_DA[t] == P_PV_total_DA[t]
         for t in T_set),
        name="C1_DA_PV_balance"
    )

    # C2-DA. PJM光伏必报规则
    model.addConstrs(
        (P_PV_DA[t] + P_PV2B_DA[t] >= alpha * f_PV_DA[t] * P_PV_cap
         for t in T_set),
        name="C2_DA_PV_must_offer"
    )

    # C3-DA. 日前放电功率上限（降额后）
    model.addConstrs(
        (P_dis_DA[t] <= u_DA[t] * P_dis_eff_DA for t in T_set),
        name="C3_DA_dis_limit"
    )

    # C4-DA. 日前充电功率上限（含光伏直充，降额后）
    model.addConstrs(
        (P_ch_DA[t] + P_PV2B_DA[t] <= (1 - u_DA[t]) * P_ch_eff_DA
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

    # [Change 3] C8-DA. 日前POI正向注入软商业上限
    model.addConstrs(
        (P_PV_DA[t] + P_dis_DA[t] - P_ch_DA[t] <= P_POI_max - m_POI[t] + s_POI_DA[t]
         for t in T_set),
        name="C8_DA_POI_export_soft"
    )

    # C9-DA. 日前POI反向取电限制
    model.addConstrs(
        (P_ch_DA[t] - P_PV_DA[t] - P_dis_DA[t] <= P_POI_imp_max
         for t in T_set),
        name="C9_DA_POI_import"
    )

    # [Change 3] C10-DA. 日前净注入定义
    model.addConstrs(
        (P_net_DA_var[t] == P_PV_DA[t] + P_dis_DA[t] - P_ch_DA[t]
         for t in T_set),
        name="C10_DA_net_def"
    )

    # [Change 3] C11-DA. 日前净注入绝对值线性化
    model.addConstrs(
        (z_net_DA[t] >= P_net_DA_var[t] for t in T_set),
        name="C11_DA_abs_net_pos"
    )
    model.addConstrs(
        (z_net_DA[t] >= -P_net_DA_var[t] for t in T_set),
        name="C11_DA_abs_net_neg"
    )

    # [Change 3] C12-DA. 日前净注入波动绝对值线性化
    for t in T_set:
        prev_net = P_net_DA_0 if t == 0 else P_net_DA_var[t - 1]
        model.addConstr(
            z_swing_DA[t] >= P_net_DA_var[t] - prev_net,
            name=f"C12_DA_swing_pos_{t}"
        )
        model.addConstr(
            z_swing_DA[t] >= -(P_net_DA_var[t] - prev_net),
            name=f"C12_DA_swing_neg_{t}"
        )

    # C13-DA. 非负约束（已通过变量lb=0实现）

    # ========== 4. 定义目标函数 ==========
    # [Change 4] refined DA目标：稳健化净注入价值 - 弃光成本 - 净头寸惩罚 - 波动惩罚 - POI软上限罚金
    obj_DA = gp.quicksum(
        lambda_DA_bar[t] * P_net_DA_var[t] * dt_DA
        - c_curt * P_curt_DA[t] * dt_DA
        - rho_net * z_net_DA[t] * dt_DA
        - rho_swing * z_swing_DA[t] * dt_DA
        - pi_POI * s_POI_DA[t] * dt_DA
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

    # [Change 5] 新增日前辅助变量结果输出
    P_net_DA_val   = np.array([P_net_DA_var[t].X for t in T_set])
    z_net_DA_val   = np.array([z_net_DA[t].X for t in T_set])
    z_swing_DA_val = np.array([z_swing_DA[t].X for t in T_set])
    s_POI_DA_val   = np.array([s_POI_DA[t].X for t in T_set])

    # 传递给Stage 2的核心常数：日前净注入承诺
    P_net_DA_tilde = P_net_DA_val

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
        'P_net_DA'       : P_net_DA_val,
        'z_net_DA'       : z_net_DA_val,
        'z_swing_DA'     : z_swing_DA_val,
        's_POI_DA'       : s_POI_DA_val,
        'f_PV_DA_adj'    : f_PV_DA_adj,
        'P_net_DA_tilde' : P_net_DA_tilde,   # ★ 传递给Stage 2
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

        ---- refined策略新增参数（可选，缺省时采用稳健默认值）----
        - gamma_dis_ramp : float, 放电爬坡放大系数
        - gamma_ch_ramp  : float, 充电爬坡放大系数
        - pi_minus       : float, 负偏差罚金
        - pi_plus        : float, 正偏差罚金
        - kappa          : float, 上行备用裕度价值
        - b_PV_RT        : float, 实时光伏偏差修正参数
        - m_PV_RT        : float, 实时光伏安全裕度参数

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

    # [Change 6] refined RT风险参数与保守修正参数
    gamma_dis_ramp = params_rt.get('gamma_dis_ramp', 1.0)
    gamma_ch_ramp  = params_rt.get('gamma_ch_ramp', 1.0)
    pi_minus       = params_rt.get('pi_minus', 0.0)
    pi_plus        = params_rt.get('pi_plus', 0.0)
    kappa          = params_rt.get('kappa', 0.0)
    b_PV_RT        = params_rt.get('b_PV_RT', 0.0)
    m_PV_RT        = params_rt.get('m_PV_RT', 0.0)

    P_net_DA_tilde = np.asarray(P_net_DA_tilde)
    assert P_net_DA_tilde.shape[0] == T_DA, \
        f"P_net_DA_tilde 长度应为 {T_DA}, 实际为 {P_net_DA_tilde.shape[0]}"

    # [Change 6] 实时光伏保守修正后的总可用出力
    f_PV_RT_adj = np.maximum(0.0, f_PV_RT - b_PV_RT) * (1.0 - m_PV_RT)
    P_PV_total_RT = f_PV_RT_adj * P_PV_cap

    # [Change 6] 实时有效充放电爬坡上限
    dP_dis_ramp_eff = gamma_dis_ramp * dP_ramp
    dP_ch_ramp_eff = gamma_ch_ramp * dP_ramp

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

    # [Change 7] 新增实时净注入、偏差分解与上行备用变量
    P_net_RT_var = model.addVars(Tau_set, lb=-GRB.INFINITY, name="P_net_RT")
    d_pos        = model.addVars(Tau_set, lb=0.0, name="d_pos")
    d_neg        = model.addVars(Tau_set, lb=0.0, name="d_neg")
    r_up         = model.addVars(Tau_set, lb=0.0, name="r_up")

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

    # [Change 8] C4-RT. 实时放电功率爬坡约束 |P_dis(τ) - P_dis(τ-1)| ≤ γ_dis^ramp * ΔP_ramp
    model.addConstrs(
        (P_dis_RT[tau] - P_dis_RT[tau - 1] <= dP_dis_ramp_eff
         for tau in Tau_set if tau >= 1),
        name="C4_RT_dis_ramp_up"
    )
    model.addConstrs(
        (P_dis_RT[tau - 1] - P_dis_RT[tau] <= dP_dis_ramp_eff
         for tau in Tau_set if tau >= 1),
        name="C4_RT_dis_ramp_down"
    )

    # [Change 8] C5-RT. 实时充电功率爬坡约束 |P_ch(τ) - P_ch(τ-1)| ≤ γ_ch^ramp * ΔP_ramp
    model.addConstrs(
        (P_ch_RT[tau] - P_ch_RT[tau - 1] <= dP_ch_ramp_eff
         for tau in Tau_set if tau >= 1),
        name="C5_RT_ch_ramp_up"
    )
    model.addConstrs(
        (P_ch_RT[tau - 1] - P_ch_RT[tau] <= dP_ch_ramp_eff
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

    # [Change 8] C11-RT. 实时净注入定义
    model.addConstrs(
        (P_net_RT_var[tau] == P_PV_RT[tau] + P_dis_RT[tau] - P_ch_RT[tau]
         for tau in Tau_set),
        name="C11_RT_net_def"
    )

    # [Change 8] C12-RT. 正偏差分解约束
    model.addConstrs(
        (d_pos[tau] >= P_net_RT_var[tau] - P_net_DA_tilde[t_of_tau(tau)]
         for tau in Tau_set),
        name="C12_RT_dpos"
    )

    # [Change 8] C13-RT. 负偏差分解约束
    model.addConstrs(
        (d_neg[tau] >= P_net_DA_tilde[t_of_tau(tau)] - P_net_RT_var[tau]
         for tau in Tau_set),
        name="C13_RT_dneg"
    )

    # [Change 8] C14-RT. 上行备用裕度约束
    model.addConstrs(
        (r_up[tau] <= P_dis_max - P_dis_RT[tau]
         for tau in Tau_set),
        name="C14_RT_reserve_up"
    )

    # C15-RT. 非负约束（已通过变量lb=0实现）

    # ========== 4. 定义目标函数 ==========
    # [Change 9] refined RT目标：偏差收益 - 退化成本 - 弃光成本 - 正负偏差罚金 + 上行备用价值
    obj_RT = gp.quicksum(
        lambda_RT[tau] * (
            P_net_RT_var[tau] - P_net_DA_tilde[t_of_tau(tau)]
        ) * dt_RT
        - (c_deg / 2.0) * (P_dis_RT[tau] + P_ch_RT[tau] + P_PV2B_RT[tau]) * dt_RT
        - c_curt * P_curt_RT[tau] * dt_RT
        - pi_minus * d_neg[tau] * dt_RT
        - pi_plus * d_pos[tau] * dt_RT
        + kappa * r_up[tau] * dt_RT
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

    # [Change 10] 新增实时辅助变量结果输出
    P_net_RT_model_val = np.array([P_net_RT_var[tau].X for tau in Tau_set])
    d_pos_val          = np.array([d_pos[tau].X for tau in Tau_set])
    d_neg_val          = np.array([d_neg[tau].X for tau in Tau_set])
    r_up_val           = np.array([r_up[tau].X for tau in Tau_set])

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
        'P_net_RT'      : P_net_RT_val,
        'P_net_RT_var'  : P_net_RT_model_val,
        'dP_net'        : dP_net_val,
        'd_pos'         : d_pos_val,
        'd_neg'         : d_neg_val,
        'r_up'          : r_up_val,
        'f_PV_RT_adj'   : f_PV_RT_adj,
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