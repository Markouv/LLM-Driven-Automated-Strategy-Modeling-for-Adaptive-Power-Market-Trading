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

        ---- 新增稳健参数（refined logic）----
        - lambda_DA_base    : np.ndarray(24,), 日前稳健基准价格 [$/MWh]
        - lambda_DA_sigma   : np.ndarray(24,), 日前价格波动尺度
        - c_arb_DA          : float, 日前电池throughput惩罚系数 [$/MWh]
        - rho_soc           : float, 日前SOC居中惩罚系数
        - SOC_ref           : float, SOC参考目标
        - delta_dis_DA      : float, 日前统一放电安全裕度
        - delta_exp_DA      : float, 日前统一出口安全裕度
        - delta_dis_base    : float, 基础放电降额
        - delta_ch_base     : float, 基础充电降额
        - delta_stress      : float, 每单位价格压力的增量降额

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

    # [Change 1] 解析 refined Stage 1 稳健参数
    lambda_DA_base  = np.asarray(params_da['lambda_DA_base'])
    lambda_DA_sigma = np.asarray(params_da['lambda_DA_sigma'])
    c_arb_DA        = params_da['c_arb_DA']
    rho_soc         = params_da['rho_soc']
    SOC_ref         = params_da['SOC_ref']
    delta_dis_DA    = params_da['delta_dis_DA']
    delta_exp_DA    = params_da['delta_exp_DA']
    delta_dis_base  = params_da['delta_dis_base']
    delta_ch_base   = params_da['delta_ch_base']
    delta_stress    = params_da['delta_stress']

    # 日前光伏总可用出力（中间变量）
    P_PV_total_DA = f_PV_DA * P_PV_cap

    # [Change 1] 构造价格压力分数与时变降额系数
    if lambda_DA_base.shape[0] != T_DA or lambda_DA_sigma.shape[0] != T_DA or lambda_DA.shape[0] != T_DA:
        raise ValueError("lambda_DA, lambda_DA_base, lambda_DA_sigma 长度均应为 24")
    if np.any(lambda_DA_sigma <= 0):
        raise ValueError("lambda_DA_sigma 必须严格大于0，以定义价格压力分数")

    b_lambda = np.maximum(0.0, (lambda_DA - lambda_DA_base) / lambda_DA_sigma)
    delta_dis_t = delta_dis_base + delta_stress * b_lambda
    delta_ch_t = delta_ch_base + delta_stress * b_lambda

    # [Change 1] 对应(DA-5)，确保降额可行：0 <= delta < 1
    if np.any(delta_dis_t < 0) or np.any(delta_dis_t >= 1):
        raise ValueError("存在 delta_dis_t 不满足 0 <= delta_dis_t < 1")
    if np.any(delta_ch_t < 0) or np.any(delta_ch_t >= 1):
        raise ValueError("存在 delta_ch_t 不满足 0 <= delta_ch_t < 1")
    if not (0 <= delta_dis_DA < 1):
        raise ValueError("delta_dis_DA 必须满足 0 <= delta_dis_DA < 1")
    if not (0 <= delta_exp_DA < 1):
        raise ValueError("delta_exp_DA 必须满足 0 <= delta_exp_DA < 1")

    P_dis_eff_DA = P_dis_max * (1 - delta_dis_t)
    P_ch_eff_DA = P_ch_max * (1 - delta_ch_t)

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
    # [Change 2] 新增SOC绝对偏差线性化变量 xi_t^{soc,DA}
    xi_soc_DA  = model.addVars(T_set, lb=0.0, name="xi_soc_DA")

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

    # [Change 3] C3-DA. 日前放电功率上限：加入统一安全裕度与价格压力降额
    model.addConstrs(
        (P_dis_DA[t] <= u_DA[t] * (1 - delta_dis_DA) * P_dis_eff_DA[t] for t in T_set),
        name="C3_DA_dis_limit"
    )

    # [Change 3] C4-DA. 日前充电功率上限（含光伏直充）：加入价格压力降额
    model.addConstrs(
        (P_ch_DA[t] + P_PV2B_DA[t] <= (1 - u_DA[t]) * P_ch_eff_DA[t]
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

    # [Change 4] C12-DA. SOC绝对偏差线性化
    model.addConstrs(
        (xi_soc_DA[t] >= SOC_DA[t] - SOC_ref for t in T_set),
        name="C12_DA_SOC_dev_pos"
    )
    model.addConstrs(
        (xi_soc_DA[t] >= -(SOC_DA[t] - SOC_ref) for t in T_set),
        name="C12_DA_SOC_dev_neg"
    )

    # [Change 3] C8-DA. 日前POI正向注入限制：加入统一出口安全裕度
    model.addConstrs(
        (P_PV_DA[t] + P_dis_DA[t] - P_ch_DA[t] <= (1 - delta_exp_DA) * P_POI_max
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
    # [Change 5] 使用 refined Stage 1 稳健目标：
    # max Σ [lambda_DA_base * P_PV_DA - c_curt * P_curt_DA
    #        - c_arb_DA * (P_ch_DA + P_dis_DA + P_PV2B_DA)
    #        - rho_soc * xi_soc_DA] * dt_DA
    obj_DA = gp.quicksum(
        (
            lambda_DA_base[t] * P_PV_DA[t]
            - c_curt * P_curt_DA[t]
            - c_arb_DA * (P_ch_DA[t] + P_dis_DA[t] + P_PV2B_DA[t])
            - rho_soc * xi_soc_DA[t]
        ) * dt_DA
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
    xi_soc_DA_val  = np.array([xi_soc_DA[t].X  for t in T_set])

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
        'xi_soc_DA'        : xi_soc_DA_val,
        'b_lambda'         : b_lambda,
        'delta_dis_t'      : delta_dis_t,
        'delta_ch_t'       : delta_ch_t,
        'P_dis_eff_DA'     : P_dis_eff_DA,
        'P_ch_eff_DA'      : P_ch_eff_DA,
        'P_net_DA_tilde'   : P_net_DA_tilde,   # ★ 传递给Stage 2
    }
    return result_da

# ============================================================
# Stage 2: 实时市场调度优化模型（滚动时域求解）
# ============================================================
def solve_real_time_stage(params_rt, P_net_DA_tilde):
    """
    第二次优化：实时市场调度（滚动时域逐时段求解）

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

        ---- 新增滚动与稳健参数（refined logic）----
        - H                : int, 滚动优化窗口长度
        - dP_up            : float, 放电上行爬坡限制 [MW]
        - dP_down          : float, 放电下行爬坡限制 [MW]
        - lambda_RT_base   : np.ndarray(48,), 基准实时偏差价格 [$/MWh]
        - gamma_dev        : float, 绝对偏差惩罚系数 [$/MWh]
        - c_ramp           : float, 放电软爬坡松弛惩罚系数 [$/MWh]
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

    lambda_RT   = np.asarray(params_rt['lambda_RT'])
    dt_RT       = params_rt.get('dt_RT', 0.5)

    # [Change 7] 解析 refined Stage 2 参数
    H              = int(params_rt['H'])
    dP_up          = params_rt['dP_up']
    dP_down        = params_rt['dP_down']
    lambda_RT_base = np.asarray(params_rt['lambda_RT_base'])
    gamma_dev      = params_rt['gamma_dev']
    c_ramp         = params_rt['c_ramp']

    P_net_DA_tilde = np.asarray(P_net_DA_tilde)
    assert P_net_DA_tilde.shape[0] == T_DA, \
        f"P_net_DA_tilde 长度应为 {T_DA}, 实际为 {P_net_DA_tilde.shape[0]}"

    if f_PV_RT.shape[0] != T_RT or lambda_RT.shape[0] != T_RT or lambda_RT_base.shape[0] != T_RT:
        raise ValueError("f_PV_RT, lambda_RT, lambda_RT_base 长度均应为 48")
    if H <= 0:
        raise ValueError("H 必须为正整数")

    # 实时光伏总可用出力（中间变量）
    P_PV_total_RT = f_PV_RT * P_PV_cap

    # [Change 10] 滚动执行结果容器
    P_dis_RT_val   = np.zeros(T_RT)
    P_ch_RT_val    = np.zeros(T_RT)
    SOC_RT_val     = np.zeros(T_RT)
    P_PV_RT_val    = np.zeros(T_RT)
    P_PV2B_RT_val  = np.zeros(T_RT)
    P_curt_RT_val  = np.zeros(T_RT)
    u_RT_val       = np.zeros(T_RT)
    P_net_RT_val   = np.zeros(T_RT)
    dP_net_val     = np.zeros(T_RT)
    DeltaP_pos_val = np.zeros(T_RT)
    DeltaP_neg_val = np.zeros(T_RT)
    s_up_val       = np.zeros(T_RT)
    s_down_val     = np.zeros(T_RT)
    obj_value_total = 0.0

    # [Change 10] 真实滚动初始SOC：每个滚动窗口从上一已执行状态开始
    soc_meas = SOC_init
    prev_P_dis_impl = None
    prev_P_ch_impl = None

    # ========== 2~6. 滚动优化并逐步实施 ==========
    # [Change 6] 将原“全天一次性求解”改为“滚动时域求解，仅实施首时段动作”
    for k in Tau_all:
        window_end = min(k + H - 1, T_RT - 1)
        Tau_set = list(range(k, window_end + 1))

        model = gp.Model(f"Stage2_RealTime_Rolling_k{k}")
        model.setParam('OutputFlag', 1)

        # 决策变量
        P_dis_RT   = model.addVars(Tau_set, lb=0.0, name="P_dis_RT")
        P_ch_RT    = model.addVars(Tau_set, lb=0.0, name="P_ch_RT")
        SOC_RT     = model.addVars(Tau_set, lb=SOC_min, ub=SOC_max, name="SOC_RT")
        P_PV_RT_w  = model.addVars(Tau_set, lb=0.0, name="P_PV_RT")
        P_PV2B_RT  = model.addVars(Tau_set, lb=0.0, name="P_PV2B_RT")
        P_curt_RT  = model.addVars(Tau_set, lb=0.0, name="P_curt_RT")
        u_RT       = model.addVars(Tau_set, vtype=GRB.BINARY, name="u_RT")

        # [Change 7] 新增偏差分解与放电软爬坡松弛变量
        DeltaP_pos = model.addVars(Tau_set, lb=0.0, name="DeltaP_pos")
        DeltaP_neg = model.addVars(Tau_set, lb=0.0, name="DeltaP_neg")
        s_up = model.addVars(Tau_set, lb=0.0, name="s_up")
        s_down = model.addVars(Tau_set, lb=0.0, name="s_down")

        # ========== 3. 定义约束 ==========

        # C1-RT. 实时光伏功率平衡
        model.addConstrs(
            (P_PV_RT_w[tau] + P_PV2B_RT[tau] + P_curt_RT[tau] == P_PV_total_RT[tau]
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

        # [Change 8] C4-RT. 方向性软放电爬坡约束
        for tau in Tau_set:
            if tau >= k + 1:
                model.addConstr(
                    P_dis_RT[tau] - P_dis_RT[tau - 1] <= dP_up + s_up[tau],
                    name=f"C4_RT_dis_ramp_up_{tau}"
                )
                model.addConstr(
                    P_dis_RT[tau - 1] - P_dis_RT[tau] <= dP_down + s_down[tau],
                    name=f"C4_RT_dis_ramp_down_{tau}"
                )

        # [Change 8] 对滚动首时段，使用上一已实施值与当前首变量连接
        if prev_P_dis_impl is not None:
            model.addConstr(
                P_dis_RT[k] - prev_P_dis_impl <= dP_up + s_up[k],
                name=f"C4_RT_dis_ramp_up_init_{k}"
            )
            model.addConstr(
                prev_P_dis_impl - P_dis_RT[k] <= dP_down + s_down[k],
                name=f"C4_RT_dis_ramp_down_init_{k}"
            )

        # C5-RT. 实时充电功率爬坡约束 |P_ch(τ) - P_ch(τ-1)| ≤ ΔP_ramp
        for tau in Tau_set:
            if tau >= k + 1:
                model.addConstr(
                    P_ch_RT[tau] - P_ch_RT[tau - 1] <= dP_ramp,
                    name=f"C5_RT_ch_ramp_up_{tau}"
                )
                model.addConstr(
                    P_ch_RT[tau - 1] - P_ch_RT[tau] <= dP_ramp,
                    name=f"C5_RT_ch_ramp_down_{tau}"
                )

        # [Change 8] 对滚动首时段，使用上一已实施充电功率连接
        if prev_P_ch_impl is not None:
            model.addConstr(
                P_ch_RT[k] - prev_P_ch_impl <= dP_ramp,
                name=f"C5_RT_ch_ramp_up_init_{k}"
            )
            model.addConstr(
                prev_P_ch_impl - P_ch_RT[k] <= dP_ramp,
                name=f"C5_RT_ch_ramp_down_init_{k}"
            )

        # C6-RT. 实时SOC动态方程（滚动初值使用 measured SOC）
        for tau in Tau_set:
            soc_prev = soc_meas if tau == k else SOC_RT[tau - 1]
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
            (P_PV_RT_w[tau] + P_dis_RT[tau] - P_ch_RT[tau] <= P_POI_max
             for tau in Tau_set),
            name="C9_RT_POI_export"
        )

        # C10-RT. 实时POI反向取电限制
        model.addConstrs(
            (P_ch_RT[tau] - P_PV_RT_w[tau] - P_dis_RT[tau] <= P_POI_imp_max
             for tau in Tau_set),
            name="C10_RT_POI_import"
        )

        # [Change 7] C13-RT. 偏差分解约束
        model.addConstrs(
            (
                P_PV_RT_w[tau] + P_dis_RT[tau] - P_ch_RT[tau] - P_net_DA_tilde[t_of_tau(tau)]
                == DeltaP_pos[tau] - DeltaP_neg[tau]
                for tau in Tau_set
            ),
            name="C13_RT_deviation_split"
        )

        # ========== 4. 定义目标函数 ==========
        # [Change 9] 使用 refined Stage 2 滚动目标：
        # max Σ [lambda_RT_base*(DeltaP_pos-DeltaP_neg)
        #        - gamma_dev*(DeltaP_pos+DeltaP_neg)
        #        - (c_deg/2)*(P_dis+P_ch+P_PV2B)
        #        - c_curt*P_curt
        #        - c_ramp*(s_up+s_down)] * dt_RT
        obj_RT = gp.quicksum(
            (
                lambda_RT_base[tau] * (DeltaP_pos[tau] - DeltaP_neg[tau])
                - gamma_dev * (DeltaP_pos[tau] + DeltaP_neg[tau])
                - (c_deg / 2.0) * (P_dis_RT[tau] + P_ch_RT[tau] + P_PV2B_RT[tau])
                - c_curt * P_curt_RT[tau]
                - c_ramp * (s_up[tau] + s_down[tau])
            ) * dt_RT
            for tau in Tau_set
        )
        model.setObjective(obj_RT, GRB.MAXIMIZE)

        # ========== 5. 求解 ==========
        model.optimize()

        # ========== 6. 仅实施首时段结果 ==========
        if model.status != GRB.OPTIMAL:
            raise RuntimeError(f"Stage 2 滚动步 k={k} 未找到最优解，状态码: {model.status}")

        # [Change 10] 仅执行首时段 k 的决策
        P_dis_RT_val[k]   = P_dis_RT[k].X
        P_ch_RT_val[k]    = P_ch_RT[k].X
        SOC_RT_val[k]     = SOC_RT[k].X
        P_PV_RT_val[k]    = P_PV_RT_w[k].X
        P_PV2B_RT_val[k]  = P_PV2B_RT[k].X
        P_curt_RT_val[k]  = P_curt_RT[k].X
        u_RT_val[k]       = u_RT[k].X
        DeltaP_pos_val[k] = DeltaP_pos[k].X
        DeltaP_neg_val[k] = DeltaP_neg[k].X
        s_up_val[k]       = s_up[k].X
        s_down_val[k]     = s_down[k].X

        P_net_RT_val[k] = P_PV_RT_val[k] + P_dis_RT_val[k] - P_ch_RT_val[k]
        dP_net_val[k] = P_net_RT_val[k] - P_net_DA_tilde[t_of_tau(k)]

        # 记录每个滚动窗口目标值（注意：这是窗口目标值之和，不是单一全局MILP目标值）
        obj_value_total += model.ObjVal

        # 更新滚动测量状态
        soc_meas = SOC_RT_val[k]
        prev_P_dis_impl = P_dis_RT_val[k]
        prev_P_ch_impl = P_ch_RT_val[k]

    result_rt = {
        'status'        : 'Optimal',
        'obj_value'     : obj_value_total,
        'P_dis_RT'      : P_dis_RT_val,
        'P_ch_RT'       : P_ch_RT_val,
        'SOC_RT'        : SOC_RT_val,
        'P_PV_RT'       : P_PV_RT_val,
        'P_PV2B_RT'     : P_PV2B_RT_val,
        'P_curt_RT'     : P_curt_RT_val,
        'u_RT'          : u_RT_val,
        'P_net_RT'      : P_net_RT_val,
        'dP_net'        : dP_net_val,
        'DeltaP_pos'    : DeltaP_pos_val,
        'DeltaP_neg'    : DeltaP_neg_val,
        's_up'          : s_up_val,
        's_down'        : s_down_val,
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
    # [Change 11] 更新输出文本以匹配 refined rolling-horizon Stage 2
    print("Stage 2: 实时市场调度优化（滚动时域求解）")
    print("=" * 60)
    result_rt = solve_real_time_stage(params_rt, P_net_DA_tilde)

    summary = {
        'result_da': result_da,
        'result_rt': result_rt,
    }

    return summary