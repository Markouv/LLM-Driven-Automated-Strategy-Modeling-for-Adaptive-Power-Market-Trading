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