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

# [Change 1] Added helper for robust price preprocessing required by refined strategy logic.
def _clip_by_quantile(values, q_clip):
    values = np.asarray(values, dtype=float)
    lower = np.quantile(values, q_clip)
    upper = np.quantile(values, 1.0 - q_clip)
    return np.clip(values, lower, upper)

# [Change 1] Added deterministic price preprocessing:
# raw adjusted price = a * raw forecast + b, then quantile clipping.
def preprocess_reference_prices(raw_prices, a, b, q_clip):
    raw_prices = np.asarray(raw_prices, dtype=float)
    raw_adj = a * raw_prices + b
    adj = _clip_by_quantile(raw_adj, q_clip)
    ref = adj.copy()
    return raw_adj, adj, ref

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
        - a_DA       : float, 日前价格收缩系数
        - b_DA       : float, 日前价格偏差修正截距
        - q_clip     : float, 价格裁剪分位数
        - gamma_DA   : float, 日前鲁棒性惩罚系数
        - rho_safe   : float, 安全承诺比例
        - m_POI_DA   : float, 日前POI正向裕度比例
        - m_dis_DA   : float, 日前放电降额比例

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

    # [Change 2] Added Stage 1 robust-price and robustness parameters per refined strategy logic.
    a_DA        = params_da.get('a_DA', 0.6)
    b_DA        = params_da.get('b_DA', 48.40)
    q_clip      = params_da.get('q_clip', 0.05)
    gamma_DA    = params_da['gamma_DA']
    rho_safe    = params_da['rho_safe']
    m_POI_DA    = params_da['m_POI_DA']
    m_dis_DA    = params_da['m_dis_DA']

    # 日前光伏总可用出力（中间变量）
    P_PV_total_DA = f_PV_DA * P_PV_cap

    # [Change 2] Deterministic robust price preprocessing for day-ahead prices.
    lambda_DA_rawadj, lambda_DA_adj, lambda_DA_ref = preprocess_reference_prices(
        lambda_DA, a_DA, b_DA, q_clip
    )

    # [Change 4] Effective derated limits and safe baseline from refined strategy logic.
    P_POI_DA_eff = (1.0 - m_POI_DA) * P_POI_max
    P_dis_DA_eff = (1.0 - m_dis_DA) * P_dis_max
    P_safe_DA = rho_safe * f_PV_DA * P_PV_cap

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
    # [Change 3] Added explicit day-ahead commitment and absolute-risk auxiliary variables.
    P_com_DA   = model.addVars(T_set, lb=-GRB.INFINITY, name="P_com_DA")
    phi_risk   = model.addVars(T_set, lb=0.0, name="phi_risk")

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
        # [Change 4] Replaced physical limit with derated DA discharge limit.
        (P_dis_DA[t] <= u_DA[t] * P_dis_DA_eff for t in T_set),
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
        # [Change 4] Replaced physical export limit with derated effective POI export limit.
        (P_PV_DA[t] + P_dis_DA[t] - P_ch_DA[t] <= P_POI_DA_eff
         for t in T_set),
        name="C8_DA_POI_export"
    )

    # C9-DA. 日前POI反向取电限制
    model.addConstrs(
        (P_ch_DA[t] - P_PV_DA[t] - P_dis_DA[t] <= P_POI_imp_max
         for t in T_set),
        name="C9_DA_POI_import"
    )

    # [Change 4] Added explicit commitment definition constraint.
    model.addConstrs(
        (P_com_DA[t] == P_PV_DA[t] + P_dis_DA[t] - P_ch_DA[t]
         for t in T_set),
        name="C10_DA_commitment_def"
    )

    # [Change 4] Added upper-side safe-commitment deviation linearization.
    model.addConstrs(
        (phi_risk[t] >= P_com_DA[t] - P_safe_DA[t]
         for t in T_set),
        name="C11_DA_risk_upper"
    )

    # [Change 4] Added lower-side safe-commitment deviation linearization.
    model.addConstrs(
        (phi_risk[t] >= P_safe_DA[t] - P_com_DA[t]
         for t in T_set),
        name="C12_DA_risk_lower"
    )

    # C10-DA. 非负约束（已通过变量lb=0实现）

    # ========== 4. 定义目标函数 ==========
    # [Change 5] Replaced original DA objective with robust commitment objective:
    # max Σ [λ_DA_ref·P_com_DA·Δt - c_curt·P_curt_DA·Δt - gamma_DA·phi_risk·Δt]
    obj_DA = gp.quicksum(
        lambda_DA_ref[t] * P_com_DA[t] * dt_DA
        - c_curt * P_curt_DA[t] * dt_DA
        - gamma_DA * phi_risk[t] * dt_DA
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
    # [Change 6] Capture explicit commitment and risk variable values.
    P_com_DA_val   = np.array([P_com_DA[t].X   for t in T_set])
    phi_risk_val   = np.array([phi_risk[t].X   for t in T_set])

    # 传递给Stage 2的核心常数：日前净注入承诺
    # [Change 6] Stage-linking output must be the optimal explicit day-ahead commitment.
    P_net_DA_tilde = P_com_DA_val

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
        'P_com_DA'          : P_com_DA_val,
        'phi_risk'          : phi_risk_val,
        'P_safe_DA'         : P_safe_DA,
        'lambda_DA_rawadj'  : lambda_DA_rawadj,
        'lambda_DA_adj'     : lambda_DA_adj,
        'lambda_DA_ref'     : lambda_DA_ref,
        'P_net_DA_tilde'    : P_net_DA_tilde,   # ★ 传递给Stage 2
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
        ---- 鲁棒与偏差管理参数 ----
        - a_RT       : float, 实时价格收缩系数
        - b_RT       : float, 实时价格偏差修正截距
        - q_clip     : float, 价格裁剪分位数
        - pi_minus   : float, 实时短缺惩罚系数
        - pi_plus    : float, 实时超发惩罚系数
        - m_dis_RT   : float, 实时放电降额比例
        - kappa_ru   : float, 充电上爬坡松弛惩罚系数
        - kappa_rd   : float, 充电下爬坡松弛惩罚系数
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

    # [Change 7] Added Stage 2 robust-price, asymmetric deviation penalty, and soft-ramp parameters.
    a_RT        = params_rt.get('a_RT', 0.65)
    b_RT        = params_rt.get('b_RT', 25.57)
    q_clip      = params_rt.get('q_clip', 0.05)
    pi_minus    = params_rt['pi_minus']
    pi_plus     = params_rt['pi_plus']
    m_dis_RT    = params_rt['m_dis_RT']
    kappa_ru    = params_rt['kappa_ru']
    kappa_rd    = params_rt['kappa_rd']

    if not (pi_minus > pi_plus >= 0):
        raise ValueError("必须满足 pi_minus > pi_plus >= 0")

    P_net_DA_tilde = np.asarray(P_net_DA_tilde)
    assert P_net_DA_tilde.shape[0] == T_DA, \
        f"P_net_DA_tilde 长度应为 {T_DA}, 实际为 {P_net_DA_tilde.shape[0]}"

    # 实时光伏总可用出力（中间变量）
    P_PV_total_RT = f_PV_RT * P_PV_cap

    # [Change 7] Deterministic robust price preprocessing for real-time prices.
    lambda_RT_rawadj, lambda_RT_adj, lambda_RT_ref = preprocess_reference_prices(
        lambda_RT, a_RT, b_RT, q_clip
    )

    # [Change 9] Effective derated real-time discharge limit.
    P_dis_RT_eff = (1.0 - m_dis_RT) * P_dis_max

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
    # [Change 8] Added deviation split and soft charging-ramp slack variables.
    d_plus     = model.addVars(Tau_set, lb=0.0, name="d_plus")
    d_minus    = model.addVars(Tau_set, lb=0.0, name="d_minus")
    s_ru       = model.addVars(Tau_set, lb=0.0, name="s_ru")
    s_rd       = model.addVars(Tau_set, lb=0.0, name="s_rd")

    # ========== 3. 定义约束 ==========

    # C1-RT. 实时光伏功率平衡
    model.addConstrs(
        (P_PV_RT[tau] + P_PV2B_RT[tau] + P_curt_RT[tau] == P_PV_total_RT[tau]
         for tau in Tau_set),
        name="C1_RT_PV_balance"
    )

    # C2-RT. 实时放电功率上限
    model.addConstrs(
        # [Change 9] Replaced physical RT discharge limit with derated limit.
        (P_dis_RT[tau] <= u_RT[tau] * P_dis_RT_eff for tau in Tau_set),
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
        # [Change 9] Changed charging ramp-up to soft constraint with slack s_ru.
        (P_ch_RT[tau] - P_ch_RT[tau - 1] <= dP_ramp + s_ru[tau]
         for tau in Tau_set if tau >= 1),
        name="C5_RT_ch_ramp_up"
    )
    model.addConstrs(
        # [Change 9] Changed charging ramp-down to soft constraint with slack s_rd.
        (P_ch_RT[tau - 1] - P_ch_RT[tau] <= dP_ramp + s_rd[tau]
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

    # [Change 9] Added deviation splitting equality:
    # P_net_RT - P_DA_tilde = d_plus - d_minus
    model.addConstrs(
        (
            P_PV_RT[tau] + P_dis_RT[tau] - P_ch_RT[tau] - P_net_DA_tilde[t_of_tau(tau)]
            == d_plus[tau] - d_minus[tau]
            for tau in Tau_set
        ),
        name="C12_RT_deviation_split"
    )

    # C11-RT. 非负约束（已通过变量lb=0实现）

    # ========== 4. 定义目标函数 ==========
    # [Change 10] Replaced RT objective with robust deviation-management objective.
    obj_RT = gp.quicksum(
        lambda_RT_ref[tau] * (d_plus[tau] - d_minus[tau]) * dt_RT
        - pi_minus * d_minus[tau] * dt_RT
        - pi_plus * d_plus[tau] * dt_RT
        - (c_deg / 2.0) * (P_dis_RT[tau] + P_ch_RT[tau] + P_PV2B_RT[tau]) * dt_RT
        - c_curt * P_curt_RT[tau] * dt_RT
        - kappa_ru * s_ru[tau]
        - kappa_rd * s_rd[tau]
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
    # [Change 11] Capture deviation split and soft-ramp slack values.
    d_plus_val     = np.array([d_plus[tau].X     for tau in Tau_set])
    d_minus_val    = np.array([d_minus[tau].X    for tau in Tau_set])
    s_ru_val       = np.array([s_ru[tau].X       for tau in Tau_set])
    s_rd_val       = np.array([s_rd[tau].X       for tau in Tau_set])

    # 实时净注入功率（中间变量）
    P_net_RT_val = P_PV_RT_val + P_dis_RT_val - P_ch_RT_val

    # 实时偏差量（相对日前承诺）
    dP_net_val = np.array([
        P_net_RT_val[tau] - P_net_DA_tilde[t_of_tau(tau)]
        for tau in Tau_set
    ])

    result_rt = {
        'status'            : 'Optimal',
        'obj_value'         : model.ObjVal,
        'P_dis_RT'          : P_dis_RT_val,
        'P_ch_RT'           : P_ch_RT_val,
        'SOC_RT'            : SOC_RT_val,
        'P_PV_RT'           : P_PV_RT_val,
        'P_PV2B_RT'         : P_PV2B_RT_val,
        'P_curt_RT'         : P_curt_RT_val,
        'u_RT'              : u_RT_val,
        'd_plus'            : d_plus_val,
        'd_minus'           : d_minus_val,
        's_ru'              : s_ru_val,
        's_rd'              : s_rd_val,
        'lambda_RT_rawadj'  : lambda_RT_rawadj,
        'lambda_RT_adj'     : lambda_RT_adj,
        'lambda_RT_ref'     : lambda_RT_ref,
        'P_net_RT'          : P_net_RT_val,
        'dP_net'            : dP_net_val,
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
    # ---------- 按 strategy_refined_20260603_190942 设置并针对 20250801-20250812 调优的默认参数 ----------
    # 价格预处理：保留分位裁剪不变，提高线性校正的截距/斜率以更积极响应 8 月上旬的价格形态。
    A_DA = 0.60
    B_DA = 65.00
    A_RT = 0.80
    B_RT = 40.00
    Q_CLIP = 0.05
    # Stage 1 稳健日前承诺参数。
    GAMMA_DA = 20.0
    RHO_SAFE = 0.90
    # 若保持 alpha=1 的 must-offer 约束不变，正向 POI 裕度过大时会把部分日期推成不可行；
    # 这里将默认值降为 0.0，优先保证全年样本可解。
    M_POI_DA = 0.0
    M_DIS_DA = 0.15
    # Stage 2 偏差风险与软爬坡参数。
    PI_MINUS = 20.0
    PI_PLUS = 10.0
    M_DIS_RT = 0.0
    KAPPA_RU = 30.0
    KAPPA_RD = 30.0
    price_dir = _workspace.resolve_path('code/data/market_data/PJM/PRICE')
    pv_dir = _workspace.resolve_path('code/data/market_data/PJM/PV')

    # ---------- 自定义求解日期范围（含首尾，格式 YYYYMMDD） ----------
    start_date = "20250601"
    end_date = "20251031"
    date_list = [d.strftime("%Y%m%d") for d in pd.date_range(start=start_date, end=end_date, freq="D")]
    print(f"Running {len(date_list)} day(s): {start_date} -> {end_date}")

    for date in date_list:
        month_tag = date[:6]
        results_dir = _workspace.resolve_path(f'code/attribution/results/PJM/storage_pv/legacy_strategies/results_forecast_improve2/results_forecast_improve2_{month_tag}')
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
            'a_DA'         : A_DA,
            'b_DA'         : B_DA,
            'q_clip'       : Q_CLIP,
            'gamma_DA'     : GAMMA_DA,
            'rho_safe'     : RHO_SAFE,
            'm_POI_DA'     : M_POI_DA,
            'm_dis_DA'     : M_DIS_DA,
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
            'c_deg'        : 5.0,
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
            'a_RT'         : A_RT,
            'b_RT'         : B_RT,
            'q_clip'       : Q_CLIP,
            'pi_minus'     : PI_MINUS,
            'pi_plus'      : PI_PLUS,
            'm_dis_RT'     : M_DIS_RT,
            'kappa_ru'     : KAPPA_RU,
            'kappa_rd'     : KAPPA_RD,
        }

        results = solve_two_stage_optimization(params_da=params_da, params_rt=params_rt)
        output_path = f"{results_dir}/StoragePV_{date}_results.json"
        with _workspace.open_file(output_path, "w", encoding="utf-8") as f:
            json.dump(_to_json_serializable(results), f, ensure_ascii=False, indent=2)
        print(f"Results saved to: {output_path}")