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
        - alpha         : float, 光伏日前保守投标系数, [0,1]
        - b_lambda_DA   : float, 日前价格偏差修正项
        - gamma_ch_DA   : float, 日前充电降额系数, [0,1]
        - rho_risk_DA   : float, 日前承诺缓冲惩罚系数, >=0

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
    # [Change 1] 新增日前风险控制参数：价格偏差修正、充电降额、缓冲惩罚
    b_lambda_DA = params_da.get('b_lambda_DA', 0.0)
    gamma_ch_DA = params_da.get('gamma_ch_DA', 0.0)
    rho_risk_DA = params_da.get('rho_risk_DA', 0.0)

    # 日前光伏总可用出力（中间变量）
    P_PV_total_DA = f_PV_DA * P_PV_cap
    # [Change 1] 按 refined logic 使用偏差修正后的日前价格
    lambda_DA_adj = lambda_DA - b_lambda_DA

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
    # [Change 2] 新增日前金融净注入承诺与保守缓冲变量
    P_commit_DA = model.addVars(T_set, lb=-GRB.INFINITY, name="P_commit_DA")
    r_DA        = model.addVars(T_set, lb=0.0, name="r_DA")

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
        # [Change 3] 依据 refined logic 对日前充电能力施加降额系数 gamma_ch_DA
        (P_ch_DA[t] + P_PV2B_DA[t] <= (1 - u_DA[t]) * (1 - gamma_ch_DA) * P_ch_max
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

    # [Change 4] C10-DA-new. 物理净注入与日前金融承诺之间的保守缓冲联动
    model.addConstrs(
        (P_commit_DA[t] == P_PV_DA[t] + P_dis_DA[t] - P_ch_DA[t] - r_DA[t]
         for t in T_set),
        name="C10_DA_commit_link"
    )

    # C11-DA. 非负约束（已通过变量lb=0实现）
    # [Change 4] C12-DA-new. r_DA 非负约束已通过变量lb=0实现

    # ========== 4. 定义目标函数 ==========
    # [Change 5] 使用 refined logic 的日前目标：
    # max Z^DA = Σ [ (lambda_DA - b_lambda_DA) * P_commit_DA * dt_DA
    #                - c_curt * P_curt_DA * dt_DA
    #                - rho_risk_DA * r_DA * dt_DA ]
    obj_DA = gp.quicksum(
        lambda_DA_adj[t] * P_commit_DA[t] * dt_DA
        - c_curt * P_curt_DA[t] * dt_DA
        - rho_risk_DA * r_DA[t] * dt_DA
        for t in T_set
    )
    model.setObjective(obj_DA, GRB.MAXIMIZE)

    # ========== 5. 求解 ==========
    model.optimize()

    # ========== 6. 结果输出 ==========
    if model.status != GRB.OPTIMAL:
        raise RuntimeError(f"Stage 1 未找到最优解，状态码: {model.status}")

    P_dis_DA_val    = np.array([P_dis_DA[t].X    for t in T_set])
    P_ch_DA_val     = np.array([P_ch_DA[t].X     for t in T_set])
    SOC_DA_val      = np.array([SOC_DA[t].X      for t in T_set])
    P_PV_DA_val     = np.array([P_PV_DA[t].X     for t in T_set])
    P_PV2B_DA_val   = np.array([P_PV2B_DA[t].X   for t in T_set])
    P_curt_DA_val   = np.array([P_curt_DA[t].X   for t in T_set])
    u_DA_val        = np.array([u_DA[t].X        for t in T_set])
    # [Change 6] 输出新增日前承诺和缓冲变量
    P_commit_DA_val = np.array([P_commit_DA[t].X for t in T_set])
    r_DA_val        = np.array([r_DA[t].X        for t in T_set])

    # [Change 6] 传递给Stage 2的核心常数改为日前金融净注入承诺
    P_net_DA_tilde = P_commit_DA_val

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
        'P_commit_DA'    : P_commit_DA_val,
        'r_DA'           : r_DA_val,
        'P_net_DA'       : P_PV_DA_val + P_dis_DA_val - P_ch_DA_val,
        'P_net_DA_tilde' : P_net_DA_tilde,   # ★ 传递给Stage 2
    }
    return result_da

# ============================================================
# Stage 2: 实时市场调度优化模型（滚动时域求解）
# ============================================================
def solve_real_time_stage(params_rt, P_net_DA_tilde):
    """
    第二次优化：实时市场调度（运行日滚动优化求解）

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
        ---- 风险控制参数 ----
        - rho_dev_pos   : float, 正偏差惩罚系数
        - rho_dev_neg   : float, 负偏差惩罚系数
        - rho_swing     : float, 轨迹波动惩罚系数
        - beta_lambda_RT: float, 弱实时价格引导系数, 默认0
        - gamma_dis_RT  : float, 实时放电预留裕度系数, [0,1]
        - gamma_ch_RT   : float, 实时充电预留裕度系数, [0,1]
        - H             : int, 滚动时域长度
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

    lambda_RT   = np.asarray(params_rt['lambda_RT'])
    dt_RT       = params_rt.get('dt_RT', 0.5)
    # [Change 7] 新增实时滚动控制与风险参数
    rho_dev_pos    = params_rt.get('rho_dev_pos', 0.0)
    rho_dev_neg    = params_rt.get('rho_dev_neg', 0.0)
    rho_swing      = params_rt.get('rho_swing', 0.0)
    beta_lambda_RT = params_rt.get('beta_lambda_RT', 0.0)
    gamma_dis_RT   = params_rt.get('gamma_dis_RT', 0.0)
    gamma_ch_RT    = params_rt.get('gamma_ch_RT', 0.0)
    H              = int(params_rt.get('H', T_RT))

    P_net_DA_tilde = np.asarray(P_net_DA_tilde)
    assert P_net_DA_tilde.shape[0] == T_DA, \
        f"P_net_DA_tilde 长度应为 {T_DA}, 实际为 {P_net_DA_tilde.shape[0]}"

    # 实时光伏总可用出力（中间变量）
    P_PV_total_RT = f_PV_RT * P_PV_cap

    # [Change 8] 滚动优化的已实现状态初始化
    realized_SOC_prev = SOC_init
    realized_P_dis_prev = 0.0
    realized_P_ch_prev = 0.0

    # [Change 13] 用于保存每个滚动步实施的一阶段决策
    P_dis_RT_val   = np.zeros(T_RT)
    P_ch_RT_val    = np.zeros(T_RT)
    SOC_RT_val     = np.zeros(T_RT)
    P_PV_RT_val    = np.zeros(T_RT)
    P_PV2B_RT_val  = np.zeros(T_RT)
    P_curt_RT_val  = np.zeros(T_RT)
    u_RT_val       = np.zeros(T_RT)
    s_pos_val      = np.zeros(T_RT)
    s_neg_val      = np.zeros(T_RT)
    w_dis_val      = np.zeros(T_RT)
    w_ch_val       = np.zeros(T_RT)
    obj_value_total = 0.0

    # ========== 2. 滚动求解 ==========
    for k in Tau_all:
        # [Change 8] 构造滚动窗口 H(k)
        tau_end = min(k + H - 1, T_RT - 1)
        Tau_set = range(k, tau_end + 1)

        model = gp.Model(f"Stage2_RealTime_Rolling_{k}")
        model.setParam('OutputFlag', 1)

        # 决策变量
        P_dis_RT   = model.addVars(Tau_set, lb=0.0, name="P_dis_RT")
        P_ch_RT    = model.addVars(Tau_set, lb=0.0, name="P_ch_RT")
        SOC_RT     = model.addVars(Tau_set, lb=SOC_min, ub=SOC_max, name="SOC_RT")
        P_PV_RT_v  = model.addVars(Tau_set, lb=0.0, name="P_PV_RT")
        P_PV2B_RT  = model.addVars(Tau_set, lb=0.0, name="P_PV2B_RT")
        P_curt_RT  = model.addVars(Tau_set, lb=0.0, name="P_curt_RT")
        u_RT       = model.addVars(Tau_set, vtype=GRB.BINARY, name="u_RT")
        # [Change 9] 新增偏差分解与波动线性化变量
        s_pos      = model.addVars(Tau_set, lb=0.0, name="s_pos")
        s_neg      = model.addVars(Tau_set, lb=0.0, name="s_neg")
        w_dis      = model.addVars(Tau_set, lb=0.0, name="w_dis")
        w_ch       = model.addVars(Tau_set, lb=0.0, name="w_ch")

        # ========== 3. 定义约束 ==========

        # C1-RT. 实时光伏功率平衡
        model.addConstrs(
            (P_PV_RT_v[tau] + P_PV2B_RT[tau] + P_curt_RT[tau] == P_PV_total_RT[tau]
             for tau in Tau_set),
            name="C1_RT_PV_balance"
        )

        # C2-RT. 实时放电功率上限
        model.addConstrs(
            # [Change 10] 放电功率上限加入 reserve margin gamma_dis_RT
            (P_dis_RT[tau] <= u_RT[tau] * (1 - gamma_dis_RT) * P_dis_max for tau in Tau_set),
            name="C2_RT_dis_limit"
        )

        # C3-RT. 实时充电功率上限（含光伏直充）
        model.addConstrs(
            # [Change 10] 充电功率上限加入 reserve margin gamma_ch_RT
            (P_ch_RT[tau] + P_PV2B_RT[tau] <= (1 - u_RT[tau]) * (1 - gamma_ch_RT) * P_ch_max
             for tau in Tau_set),
            name="C3_RT_ch_limit"
        )

        # C4-RT. 实时放电功率爬坡约束 |P_dis(τ) - P_dis(τ-1)| ≤ ΔP_ramp
        for tau in Tau_set:
            if tau == k:
                prev_dis = realized_P_dis_prev
            else:
                prev_dis = P_dis_RT[tau - 1]
            model.addConstr(
                P_dis_RT[tau] - prev_dis <= dP_ramp,
                name=f"C4_RT_dis_ramp_up_{tau}"
            )
            model.addConstr(
                prev_dis - P_dis_RT[tau] <= dP_ramp,
                name=f"C4_RT_dis_ramp_down_{tau}"
            )

        # C5-RT. 实时充电功率爬坡约束 |P_ch(τ) - P_ch(τ-1)| ≤ ΔP_ramp
        for tau in Tau_set:
            if tau == k:
                prev_ch = realized_P_ch_prev
            else:
                prev_ch = P_ch_RT[tau - 1]
            model.addConstr(
                P_ch_RT[tau] - prev_ch <= dP_ramp,
                name=f"C5_RT_ch_ramp_up_{tau}"
            )
            model.addConstr(
                prev_ch - P_ch_RT[tau] <= dP_ramp,
                name=f"C5_RT_ch_ramp_down_{tau}"
            )

        # C6-RT. 实时SOC动态方程（滚动初始SOC采用已实现状态）
        for tau in Tau_set:
            soc_prev = realized_SOC_prev if tau == k else SOC_RT[tau - 1]
            model.addConstr(
                SOC_RT[tau] == soc_prev
                + (eta_ch * (P_ch_RT[tau] + P_PV2B_RT[tau])
                   - P_dis_RT[tau] / eta_dis) * dt_RT / E_max,
                name=f"C6_RT_SOC_dyn_{tau}"
            )

        # C7-RT. 实时SOC边界（已通过变量lb/ub实现）
        # C8-RT. 滚动初始值（已嵌入C6-RT动态方程）

        # C9-RT. 实时POI正向注入限制
        model.addConstrs(
            (P_PV_RT_v[tau] + P_dis_RT[tau] - P_ch_RT[tau] <= P_POI_max
             for tau in Tau_set),
            name="C9_RT_POI_export"
        )

        # C10-RT. 实时POI反向取电限制
        model.addConstrs(
            (P_ch_RT[tau] - P_PV_RT_v[tau] - P_dis_RT[tau] <= P_POI_imp_max
             for tau in Tau_set),
            name="C10_RT_POI_import"
        )

        # [Change 11] C11-RT-new. 偏差分解约束
        model.addConstrs(
            (
                (P_PV_RT_v[tau] + P_dis_RT[tau] - P_ch_RT[tau]) - P_net_DA_tilde[t_of_tau(tau)]
                == s_pos[tau] - s_neg[tau]
                for tau in Tau_set
            ),
            name="C11_RT_dev_decomposition"
        )

        # [Change 11] C12-RT-new. 放电波动绝对值线性化
        for tau in Tau_set:
            if tau == k:
                prev_dis = realized_P_dis_prev
            else:
                prev_dis = P_dis_RT[tau - 1]
            model.addConstr(
                w_dis[tau] >= P_dis_RT[tau] - prev_dis,
                name=f"C12_RT_w_dis_pos_{tau}"
            )
            model.addConstr(
                w_dis[tau] >= prev_dis - P_dis_RT[tau],
                name=f"C12_RT_w_dis_neg_{tau}"
            )

        # [Change 11] C13-RT-new. 充电波动绝对值线性化
        for tau in Tau_set:
            if tau == k:
                prev_ch = realized_P_ch_prev
            else:
                prev_ch = P_ch_RT[tau - 1]
            model.addConstr(
                w_ch[tau] >= P_ch_RT[tau] - prev_ch,
                name=f"C13_RT_w_ch_pos_{tau}"
            )
            model.addConstr(
                w_ch[tau] >= prev_ch - P_ch_RT[tau],
                name=f"C13_RT_w_ch_neg_{tau}"
            )

        # C14-RT. 非负约束（已通过变量lb=0实现）
        # C15-RT-new. 新辅助变量非负约束（已通过变量lb=0实现）

        # ========== 4. 定义目标函数 ==========
        # [Change 12] 使用 refined logic 的滚动实时目标函数
        obj_RT = gp.quicksum(
            beta_lambda_RT * lambda_RT[tau] * (s_pos[tau] - s_neg[tau]) * dt_RT
            - rho_dev_pos * s_pos[tau] * dt_RT
            - rho_dev_neg * s_neg[tau] * dt_RT
            - rho_swing * (w_dis[tau] + w_ch[tau])
            - (c_deg / 2.0) * (P_dis_RT[tau] + P_ch_RT[tau] + P_PV2B_RT[tau]) * dt_RT
            - c_curt * P_curt_RT[tau] * dt_RT
            for tau in Tau_set
        )
        model.setObjective(obj_RT, GRB.MAXIMIZE)

        # ========== 5. 求解 ==========
        model.optimize()

        if model.status != GRB.OPTIMAL:
            raise RuntimeError(f"Stage 2 滚动步 {k} 未找到最优解，状态码: {model.status}")

        # [Change 13] 仅实施当前滚动步首时段 k 的决策，并更新已实现状态
        P_dis_RT_val[k]  = P_dis_RT[k].X
        P_ch_RT_val[k]   = P_ch_RT[k].X
        SOC_RT_val[k]    = SOC_RT[k].X
        P_PV_RT_val[k]   = P_PV_RT_v[k].X
        P_PV2B_RT_val[k] = P_PV2B_RT[k].X
        P_curt_RT_val[k] = P_curt_RT[k].X
        u_RT_val[k]      = u_RT[k].X
        s_pos_val[k]     = s_pos[k].X
        s_neg_val[k]     = s_neg[k].X
        w_dis_val[k]     = w_dis[k].X
        w_ch_val[k]      = w_ch[k].X
        obj_value_total += model.ObjVal

        realized_SOC_prev = SOC_RT[k].X
        realized_P_dis_prev = P_dis_RT[k].X
        realized_P_ch_prev = P_ch_RT[k].X

    # 实时净注入功率（中间变量）
    P_net_RT_val = P_PV_RT_val + P_dis_RT_val - P_ch_RT_val

    # 实时偏差量（相对日前承诺）
    dP_net_val = np.array([
        P_net_RT_val[tau] - P_net_DA_tilde[t_of_tau(tau)]
        for tau in Tau_all
    ])

    result_rt = {
        'status'      : 'Optimal',
        'obj_value'   : obj_value_total,
        'P_dis_RT'    : P_dis_RT_val,
        'P_ch_RT'     : P_ch_RT_val,
        'SOC_RT'      : SOC_RT_val,
        'P_PV_RT'     : P_PV_RT_val,
        'P_PV2B_RT'   : P_PV2B_RT_val,
        'P_curt_RT'   : P_curt_RT_val,
        'u_RT'        : u_RT_val,
        's_pos'       : s_pos_val,
        's_neg'       : s_neg_val,
        'w_dis'       : w_dis_val,
        'w_ch'        : w_ch_val,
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
    print("Stage 2: 实时市场调度优化（滚动时域求解）")
    print("=" * 60)
    result_rt = solve_real_time_stage(params_rt, P_net_DA_tilde)

    summary = {
        'result_da': result_da,
        'result_rt': result_rt,
    }

    return summary