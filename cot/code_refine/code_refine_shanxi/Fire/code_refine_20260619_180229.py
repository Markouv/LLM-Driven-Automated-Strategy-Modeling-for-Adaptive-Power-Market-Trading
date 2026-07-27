import json
from pathlib import Path

import gurobipy as gp
import numpy as np
import pandas as pd
from gurobipy import GRB


def solve_strategy(params):
    """
    非供热燃煤机组参与现货市场+调频市场联合报价报量优化模型

    Parameters
    ----------
    params : dict，包含以下键：

        # 机组物理参数
        P_rated       : float, 额定容量 (MW)
        UT            : int,   最小连续开机时间 (小时), [24, 72]
        DT            : int,   最小连续停机时间 (小时), [6, 24]
        rho_up        : float, 上爬坡速率 (%/min), [0.008, 0.03]
        rho_dn        : float, 下降坡速率 (%/min), [0.008, 0.03]

        # 固定成本参数
        C_SU          : float, 热态启动费用 (元/次)
        C_NL          : float, 空载费用 (元/小时)
        MC            : list[float], 各段边际发电成本 (元/MWh), 长度 M
        P_base        : float, 基准上网电价 (元/MWh)

        # 报价段数与固定段宽
        M             : int,   报价分段数, [3, 10]
        W             : list[float], 各段固定出力区间宽度 (MW)，长度 M，默认等分可调范围

        # 市场预测参数
        pi_DA         : list[float], 日前节点电价预测 (元/MWh), 长度 24
        pi_RT         : list[float], 实时节点电价预测 (元/MWh), 长度 24
        p_RT_hat      : list[float], 预期实时出力 (MW), 长度 24
        f_FR          : list[float], 调频出清价格预测 (元/MW), 长度 5
        D_R           : list[float], 预期调节深度 (MW), 长度 5
        K_s           : list[float], 预期性能折算系数, 长度 5

        # 运行参数申报参数
        P_min_s       : list[float], 五个调频时段申报运行下限 (MW)，默认 30% P_rated
        P_max_s       : list[float], 五个调频时段申报运行上限 (MW)，默认 100% P_rated

        # 初始状态
        u0            : int,   初始开机状态, 默认 1
        T_on_init     : int,   初始已连续开机时段数, 默认 >= UT

        # 求解参数 (可选)
        epsilon       : float, 出清判定容差, 默认 0.01
        MIPGap        : float, MIP gap, 默认 0.01
        TimeLimit     : float, 求解时间限制 (秒), 默认 300

    Returns
    -------
    results : dict
        输入输出风格参考 Retailor 版本：输出为一个结果字典，包含
        status、obj_value、逐时数组、hourly_results、fm_period_results
        以及 revenue_breakdown（含 C_gen 发电燃料成本）。
    """

    # =========================================================================
    # 第一部分：数据预处理
    # =========================================================================

    # 集合定义
    T = 24                          # 现货时段数
    S = 5                           # 调频时段数
    M = params['M']                 # 报价分段数
    T_set = range(T)                # t = 0, 1, ..., 23 (对应时段 1~24)
    S_set = range(S)                # s = 0, 1, ..., 4
    M_set = range(M)                # m = 0, 1, ..., M-1

    # 调频时段到现货时段的映射
    T_s = {
        0: list(range(0, 6)),       # s1: 00-06, t=1~6
        1: list(range(6, 12)),      # s2: 06-12, t=7~12
        2: list(range(12, 16)),     # s3: 12-16, t=13~16
        3: list(range(16, 21)),     # s4: 16-21, t=17~21
        4: list(range(21, 24)),     # s5: 21-24, t=22~24
    }

    # 现货时段到调频时段的反向映射 s(t)
    s_of_t = {}
    for s in S_set:
        for t in T_s[s]:
            s_of_t[t] = s

    # 机组物理参数
    P_rated = params['P_rated']
    UT = params['UT']
    DT = params['DT']
    rho_up = params['rho_up']
    rho_dn = params['rho_dn']
    delta_t = 1.0  # 小时

    # 爬坡量 (MW/h)
    RU = rho_up * P_rated * 60      # %/min * MW * 60min = MW/h
    RD = rho_dn * P_rated * 60

    # 固定成本参数
    C_SU = params['C_SU']
    C_NL = params['C_NL']
    MC = np.asarray(params["MC"], dtype=float)  # 长度 M
    P_base = params["P_base"]

    if len(MC) != M:
        raise ValueError("MC 的长度必须等于 M。")

    c_E_max = params.get("c_E_max", 1500.0)  # 报价上限
    # 市场预测参数
    pi_DA = params['pi_DA']         # 长度 24
    pi_RT = params['pi_RT']         # 长度 24
    p_RT_hat = params['p_RT_hat']   # 长度 24
    f_FR = params['f_FR']           # 长度 5
    D_R = params['D_R']             # 长度 5
    K_s_param = params['K_s']       # 长度 5

    # [改动1] 新增稳健化参数与场景/CVaR参数，依据“1.4.2 稳健化参数、1.4.3 场景与风险参数”
    b_RT = float(params.get("b_RT", 0.0))
    rho_RT = float(params.get("rho_RT", 0.0))
    Delta_DA = float(params.get("Delta_DA", 0.0))
    epsilon_DA = float(params.get("epsilon_DA", params.get("epsilon", 0.01)))
    epsilon_RT = float(params.get("epsilon_RT", 0.0))
    epsilon_num = float(params.get("epsilon_num", params.get("epsilon", 0.01)))
    delta_c_max = float(params.get("delta_c_max", c_E_max))
    delta_delta_c_max = float(params.get("delta_delta_c_max", c_E_max))
    alpha = float(params.get("alpha", 0.95))
    lambda_comp = float(params.get("lambda_comp", 0.0))

    pi_RT_scenarios = np.asarray(params.get("pi_RT_scenarios", [pi_RT]), dtype=float)
    p_RT_scenarios = np.asarray(params.get("p_RT_scenarios", [p_RT_hat]), dtype=float)
    q_omega = np.asarray(params.get("q_omega", [1.0]), dtype=float)

    if pi_RT_scenarios.ndim != 2 or pi_RT_scenarios.shape[1] != T:
        raise ValueError("pi_RT_scenarios 必须为形状 (N_omega, 24) 的二维数组。")
    if p_RT_scenarios.ndim != 2 or p_RT_scenarios.shape[1] != T:
        raise ValueError("p_RT_scenarios 必须为形状 (N_omega, 24) 的二维数组。")
    if pi_RT_scenarios.shape[0] != p_RT_scenarios.shape[0]:
        raise ValueError("pi_RT_scenarios 与 p_RT_scenarios 的场景数必须一致。")
    if len(q_omega) != pi_RT_scenarios.shape[0]:
        raise ValueError("q_omega 的长度必须等于场景数 N_omega。")
    if np.any(q_omega < 0):
        raise ValueError("q_omega 不能为负。")
    if not np.isclose(np.sum(q_omega), 1.0):
        raise ValueError("q_omega 概率之和必须等于 1。")

    N_omega = pi_RT_scenarios.shape[0]
    Omega_set = range(N_omega)

    # [改动1] 构造经 MBE 修正并施加安全裕量后的保守实时价格，依据“1.3 中间变量、3.3 实时偏差结算收益项”
    pi_RT_adj = np.asarray(pi_RT, dtype=float) - b_RT
    pi_RT_rob = np.where(pi_RT_adj >= 0, (1 - rho_RT) * pi_RT_adj, (1 + rho_RT) * pi_RT_adj)

    pi_RT_scen_adj = pi_RT_scenarios - b_RT
    pi_RT_scen_rob = np.where(
        pi_RT_scen_adj >= 0,
        (1 - rho_RT) * pi_RT_scen_adj,
        (1 + rho_RT) * pi_RT_scen_adj,
    )

    # 运行参数申报参数
    P_min_s = np.asarray(params.get("P_min_s", [0.30 * P_rated] * S), dtype=float)
    P_max_s = np.asarray(params.get("P_max_s", [P_rated] * S), dtype=float)

    if len(P_min_s) != S or len(P_max_s) != S:
        raise ValueError("P_min_s 和 P_max_s 的长度必须等于 5。")
    if np.any(P_min_s < 0) or np.any(P_max_s <= P_min_s):
        raise ValueError("P_min_s 必须非负，且 P_max_s 必须大于 P_min_s。")
    P_min_s = P_min_s.tolist()
    P_max_s = P_max_s.tolist()

    range_values = [p_max - p_min for p_min, p_max in zip(P_min_s, P_max_s)]
    if not np.allclose(range_values, range_values[0]):
        raise ValueError("固定报价段宽要求各时段 P_max_s - P_min_s 保持一致。")
    R_range = float(range_values[0])
    W_seg = np.asarray(params.get("W", [R_range / M] * M), dtype=float)
    if len(W_seg) != M:
        raise ValueError("W 的长度必须等于 M。")
    if np.any(W_seg <= 0):
        raise ValueError("W 中各段固定出力区间宽度必须为正。")
    if not np.isclose(float(W_seg.sum()), R_range):
        raise ValueError("W 各段宽度之和必须等于 P_max_s - P_min_s。")
    W_seg = W_seg.tolist()

    # 初始状态
    u0 = params.get('u0', 1)
    T_on_init = params.get('T_on_init', UT)

    # 求解参数
    epsilon = params.get('epsilon', 0.01)
    MIPGap = params.get('MIPGap', 0.01)
    TimeLimit = params.get('TimeLimit', 3600)

    # 大M常数
    BigM = c_E_max + Delta_DA + 100.0

    # =========================================================================
    # 第二部分：创建模型与定义变量
    # =========================================================================

    model = gp.Model("JointBidding")
    model.setParam('MIPGap', MIPGap)
    model.setParam('TimeLimit', TimeLimit)
    model.setParam("OutputFlag", 0)
    # [改动6] 场景化补偿中含 Q×价差双线性项，需开启非凸二次求解
    model.setParam("NonConvex", 2)

    # --- 机组状态变量 ---
    u = model.addVars(T, vtype=GRB.BINARY, name="u")           # u_t
    v = model.addVars(T, vtype=GRB.BINARY, name="v")           # v_t 启动
    w = model.addVars(T, vtype=GRB.BINARY, name="w")           # w_t 停机

    # --- 报价决策变量 ---
    c_E = model.addVars(M, lb=0.0, ub=c_E_max, vtype=GRB.CONTINUOUS, name="c_E")

    # [改动2] 新增报价参数化变量，依据“1.2.2 新增决策变量：报价曲线参数化变量”
    c_base = model.addVar(lb=0.0, ub=c_E_max, vtype=GRB.CONTINUOUS, name="c_base")
    eta = model.addVars(M, lb=0.0, ub=delta_c_max, vtype=GRB.CONTINUOUS, name="eta")
    g = model.addVars(max(M - 2, 0), lb=-delta_delta_c_max, ub=delta_delta_c_max, vtype=GRB.CONTINUOUS, name="g")

    # --- 调频决策变量 ---
    x = model.addVars(S, vtype=GRB.BINARY, name="x")           # x_s
    r_up = model.addVars(S, lb=0.0, vtype=GRB.CONTINUOUS, name="r_up")
    r_dn = model.addVars(S, lb=0.0, vtype=GRB.CONTINUOUS, name="r_dn")

    # --- 中间变量：出清逻辑 ---
    z = model.addVars(T, M, vtype=GRB.BINARY, name="z")        # z_{t,m} 完全中标
    delta = model.addVars(T, M, vtype=GRB.BINARY, name="delta")  # delta_{t,m} 边际段

    # --- 中间变量：各段中标出力 ---
    p_seg = model.addVars(T, M, lb=0.0, vtype=GRB.CONTINUOUS, name="p_seg")

    # --- 中间变量：总出力 ---
    p = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="p")

    # [改动2] 新增场景化补偿与CVaR变量，依据“1.2.3 新增决策变量：场景化补偿变量”
    Q_over = model.addVars(T, N_omega, lb=0.0, vtype=GRB.CONTINUOUS, name="Q_over")
    Q_under = model.addVars(T, N_omega, lb=0.0, vtype=GRB.CONTINUOUS, name="Q_under")
    R_comp_up = model.addVars(T, N_omega, lb=0.0, vtype=GRB.CONTINUOUS, name="R_comp_up")
    R_comp_dn = model.addVars(T, N_omega, lb=0.0, vtype=GRB.CONTINUOUS, name="R_comp_dn")
    R_comp_omega = model.addVars(N_omega, lb=-GRB.INFINITY, vtype=GRB.CONTINUOUS, name="R_comp_omega")
    L_comp_omega = model.addVars(N_omega, lb=-GRB.INFINITY, vtype=GRB.CONTINUOUS, name="L_comp_omega")
    zeta_comp = model.addVar(lb=-GRB.INFINITY, vtype=GRB.CONTINUOUS, name="zeta_comp")
    xi_comp = model.addVars(N_omega, lb=0.0, vtype=GRB.CONTINUOUS, name="xi_comp")

    # 补偿价差辅助变量（按场景）
    comp_up_spread = model.addVars(T, N_omega, lb=0.0, vtype=GRB.CONTINUOUS, name="comp_up_spread")
    comp_dn_spread = model.addVars(T, N_omega, lb=0.0, vtype=GRB.CONTINUOUS, name="comp_dn_spread")

    # 边际段报价辅助变量: c_marginal_t = 边际段的报价近似值
    c_marginal = model.addVars(T, lb=0.0, ub=c_E_max, vtype=GRB.CONTINUOUS, name="c_marginal")

    # min(c_marginal, 1.2*P_base) 辅助变量
    c_cap_up = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="c_cap_up")
    # max(c_marginal, 0.85*P_base) 辅助变量
    c_floor_dn = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="c_floor_dn")

    model.update()

    # =========================================================================
    # 第三部分：定义约束
    # =========================================================================

    # ----- 2.1 机组启停逻辑 -----

    # (C1) 启停关联: v_t - w_t = u_t - u_{t-1}, u_0 = u0
    for t in T_set:
        u_prev = u0 if t == 0 else u[t - 1]
        model.addConstr(v[t] - w[t] == u[t] - u_prev, name=f"C1_startup_shutdown_{t}")

    # (C2) 启停互斥: v_t + w_t <= 1
    for t in T_set:
        model.addConstr(v[t] + w[t] <= 1, name=f"C2_mutex_{t}")

    # ----- 2.2 最小开停机时间 -----

    # (C3) 最小连续开机时间
    for t in T_set:
        end = min(t + UT - 1, T - 1)
        model.addConstr(
            gp.quicksum(u[tau] for tau in range(t, end + 1)) >= UT * v[t],
            name=f"C3_min_up_{t}"
        )

    # (C4) 最小连续停机时间
    for t in T_set:
        end = min(t + DT - 1, T - 1)
        model.addConstr(
            gp.quicksum(1 - u[tau] for tau in range(t, end + 1)) >= DT * w[t],
            name=f"C4_min_down_{t}"
        )

    # (C5) 初始状态约束: 若 T_on_init >= UT, 首时段可自由决策, 无额外约束
    # 若 T_on_init < UT, 前 (UT - T_on_init) 个时段必须在线
    if T_on_init < UT:
        forced_on = UT - T_on_init
        for t in range(min(forced_on, T)):
            model.addConstr(u[t] == 1, name=f"C5_init_forced_on_{t}")

    # ----- 2.3 出力上下限 -----

    # (C6) 出力与开停状态耦合
    for t in T_set:
        s = s_of_t[t]
        model.addConstr(p[t] >= P_min_s[s] * u[t], name=f"C6_p_lb_{t}")
        model.addConstr(p[t] <= P_max_s[s] * u[t], name=f"C6_p_ub_{t}")

    # (C7) 运行下限申报参数: P_min_s = 0.30 * P_rated
    # (C8) 运行上限申报参数: P_max_s = P_rated

    # ----- 2.4 爬坡约束 -----

    # (C9) 上爬坡
    for t in T_set:
        s = s_of_t[t]
        u_prev = u0 if t == 0 else u[t - 1]
        p_prev = params.get('p_init', 0.5 * P_rated) if t == 0 else p[t - 1]
        model.addConstr(
            p[t] - p_prev <= RU * u_prev + P_min_s[s] * v[t],
            name=f"C9_ramp_up_{t}"
        )

    # (C10) 下降坡
    for t in T_set:
        s = s_of_t[t]
        p_prev = params.get('p_init', 0.5 * P_rated) if t == 0 else p[t - 1]
        model.addConstr(
            p_prev - p[t] <= RD * u[t] + P_min_s[s] * w[t],
            name=f"C10_ramp_down_{t}"
        )

    # ----- 2.4 报价曲线参数化约束 -----

    # [改动3] 报价生成式与上下界/平滑约束，依据“2.4 报价曲线参数化约束”
    model.addConstr(c_E[0] == c_base, name="C11_param_base_price")
    model.addConstr(eta[0] == 0.0, name="C11_param_eta0_zero")
    for m in range(1, M):
        model.addConstr(
            c_E[m] == c_base + gp.quicksum(eta[k] for k in range(1, m + 1)),
            name=f"C11_param_price_{m}",
        )
    model.addConstr(c_E[M - 1] <= c_E_max, name="C11_param_cmax")

    for m in range(1, M - 1):
        model.addConstr(
            g[m - 1] == eta[m + 1] - eta[m],
            name=f"C11_param_g_def_{m}",
        )

    # ----- 2.5 固定报量段宽约束 -----

    # (C12) W_m 为固定输入参数，且 sum(W_m)=P_max_s-P_min_s 已在预处理校验。

    # ----- 2.6 日前出清鲁棒安全带约束 -----

    # [改动4] 用日前出清安全带 Delta_DA 与 epsilon_DA 重构完全中标判定，依据“2.6 日前出清鲁棒安全带约束”
    for t in T_set:
        for m in M_set:
            d_da = pi_DA[t] - c_E[m]
            model.addConstr(
                d_da >= Delta_DA + epsilon_DA - (c_E_max + Delta_DA) * (1 - z[t, m]),
                name=f"C13a_clear_robust_{t}_{m}"
            )
            model.addConstr(
                d_da <= Delta_DA + (c_E_max + Delta_DA) * z[t, m],
                name=f"C13b_clear_robust_{t}_{m}"
            )
            model.addConstr(
                d_da <= -Delta_DA - epsilon_DA + (c_E_max + Delta_DA) * z[t, m],
                name=f"C13c_clear_robust_{t}_{m}"
            )

    # (C14) 边际段判定
    for t in T_set:
        for m in M_set:
            model.addConstr(delta[t, m] <= 1 - z[t, m], name=f"C14a_marginal_{t}_{m}")
        model.addConstr(
            gp.quicksum(delta[t, m] for m in M_set) <= 1,
            name=f"C14b_marginal_unique_{t}"
        )

    # (C15) 各段中标出力（W_m 为固定输入参数）
    for t in T_set:
        for m in M_set:
            model.addConstr(p_seg[t, m] >= W_seg[m] * (z[t, m] + u[t] - 1), name=f"C15_p_lb_{t}_{m}")
            model.addConstr(p_seg[t, m] <= W_seg[m] * (z[t, m] + delta[t, m]), name=f"C15_p_ub_clear_{t}_{m}")
            model.addConstr(p_seg[t, m] <= W_seg[m] * u[t], name=f"C15_p_ub_u_{t}_{m}")

    # (C16) 段间顺序中标
    for t in T_set:
        for m in range(M - 1):
            model.addConstr(
                z[t, m + 1] + delta[t, m + 1] <= z[t, m],
                name=f"C16_order_{t}_{m}"
            )

    # (C17) 总出力加总
    for t in T_set:
        s = s_of_t[t]
        model.addConstr(
            p[t] == P_min_s[s] * u[t] + gp.quicksum(p_seg[t, m] for m in M_set),
            name=f"C17_total_output_{t}"
        )

    # ----- 2.9 调频市场约束 -----

    # (C18) 调频预留容量上限
    for s in S_set:
        model.addConstr(
            r_up[s] + r_dn[s] <= (P_max_s[s] - P_min_s[s]) * x[s],
            name=f"C18_fr_cap_{s}"
        )

    # (C19) 调频预留压缩现货出力空间
    for t in T_set:
        s = s_of_t[t]
        model.addConstr(
            p[t] <= (P_max_s[s] - r_up[s]) * u[t],
            name=f"C19a_fr_ub_{t}"
        )
        model.addConstr(
            p[t] >= (P_min_s[s] + r_dn[s]) * u[t],
            name=f"C19b_fr_lb_{t}"
        )

    # (C20) 基本调峰能力保障
    for s in S_set:
        model.addConstr(
            P_max_s[s] - P_min_s[s] - r_up[s] - r_dn[s] >= 0.35 * P_rated * x[s],
            name=f"C20_peak_shaving_{s}"
        )

    # (C21) 调频参与前提——全时段在线
    for s in S_set:
        for t in T_s[s]:
            model.addConstr(x[s] <= u[t], name=f"C21_fr_online_{s}_{t}")

    # ----- 2.8 边际报价近似定义 -----

    # [改动5] 无边际段时采用 c_1^E 的保守近似，依据“2.8 边际报价近似定义”
    # c_marginal_t = sum_m (delta_{t,m} * c_E_m) + c_1^E * (1 - sum_m delta_{t,m})
    # 线性化 delta_{t,m} * c_E_m
    phi_price = model.addVars(T, M, lb=0.0, ub=c_E_max, vtype=GRB.CONTINUOUS, name="phi_price")
    model.update()

    for t in T_set:
        for m in M_set:
            model.addConstr(phi_price[t, m] <= c_E_max * delta[t, m], name=f"phi_price_ub1_{t}_{m}")
            model.addConstr(phi_price[t, m] <= c_E[m], name=f"phi_price_ub2_{t}_{m}")
            model.addConstr(
                phi_price[t, m] >= c_E[m] - c_E_max * (1 - delta[t, m]),
                name=f"phi_price_lb_{t}_{m}",
            )

    for t in T_set:
        model.addConstr(
            c_marginal[t] == gp.quicksum(phi_price[t, m] for m in M_set) + c_E[0] * (1 - gp.quicksum(delta[t, m] for m in M_set)),
            name=f"c_marginal_def_{t}",
        )

    # c_cap_up_t = min(c_marginal_t, 1.2 * P_base)
    cap_up_val = 1.2 * P_base
    for t in T_set:
        model.addConstr(c_cap_up[t] <= c_marginal[t], name=f"c_cap_up_a_{t}")
        model.addConstr(c_cap_up[t] <= cap_up_val, name=f"c_cap_up_b_{t}")
        # 需要辅助二元变量确保取到正确的 min
        # 引入 y_up_t: 1 if c_marginal <= 1.2*P_base, 0 otherwise
    y_up = model.addVars(T, vtype=GRB.BINARY, name="y_up")
    model.update()
    for t in T_set:
        model.addConstr(
            c_marginal[t] - cap_up_val <= BigM * (1 - y_up[t]),
            name=f"y_up_a_{t}"
        )
        model.addConstr(
            cap_up_val - c_marginal[t] <= BigM * y_up[t],
            name=f"y_up_b_{t}"
        )
        model.addConstr(
            c_cap_up[t] >= c_marginal[t] - BigM * (1 - y_up[t]),
            name=f"c_cap_up_c_{t}"
        )
        model.addConstr(
            c_cap_up[t] >= cap_up_val - BigM * y_up[t],
            name=f"c_cap_up_d_{t}"
        )

    # c_floor_dn_t = max(c_marginal_t, 0.85 * P_base)
    floor_dn_val = 0.85 * P_base
    y_dn = model.addVars(T, vtype=GRB.BINARY, name="y_dn")
    model.update()
    for t in T_set:
        model.addConstr(c_floor_dn[t] >= c_marginal[t], name=f"c_floor_dn_a_{t}")
        model.addConstr(c_floor_dn[t] >= floor_dn_val, name=f"c_floor_dn_b_{t}")
        model.addConstr(
            c_marginal[t] - floor_dn_val <= BigM * (1 - y_dn[t]),
            name=f"y_dn_a_{t}"
        )
        model.addConstr(
            floor_dn_val - c_marginal[t] <= BigM * y_dn[t],
            name=f"y_dn_b_{t}"
        )
        model.addConstr(
            c_floor_dn[t] <= c_marginal[t] + BigM * y_dn[t],
            name=f"c_floor_dn_c_{t}"
        )
        model.addConstr(
            c_floor_dn[t] <= floor_dn_val + BigM * (1 - y_dn[t]),
            name=f"c_floor_dn_d_{t}"
        )

    # ----- 2.10 场景化偏差电量约束 -----

    # [改动6] 删除原单场景 p_rt/Q_over/Q_under 逻辑，改为场景化偏差电量建模，依据“2.10 场景化偏差电量约束”
    Q_dev_max = P_rated * delta_t
    b_dev_pos = model.addVars(T, N_omega, vtype=GRB.BINARY, name="b_dev_pos")
    model.update()

    for t in T_set:
        for omega in Omega_set:
            net_dev = (float(p_RT_scenarios[omega, t]) - p[t]) * delta_t
            model.addConstr(Q_over[t, omega] >= net_dev, name=f"Q_over_lb_{t}_{omega}")
            model.addConstr(Q_under[t, omega] >= -net_dev, name=f"Q_under_lb_{t}_{omega}")
            # 若保留原逻辑互斥方向
            model.addConstr(net_dev <= Q_dev_max * b_dev_pos[t, omega], name=f"b_dev_pos_a_{t}_{omega}")
            model.addConstr(net_dev >= -Q_dev_max * (1 - b_dev_pos[t, omega]), name=f"b_dev_pos_b_{t}_{omega}")
            model.addConstr(Q_over[t, omega] <= Q_dev_max * b_dev_pos[t, omega], name=f"Q_over_ub_sign_{t}_{omega}")
            model.addConstr(Q_under[t, omega] <= Q_dev_max * (1 - b_dev_pos[t, omega]), name=f"Q_under_ub_sign_{t}_{omega}")

    # ----- 2.11 场景化补偿收益定义约束 -----

    # [改动6] 场景化补偿价差构造：引入保守实时价格场景与 epsilon_RT，依据“1.3 中间变量、2.11 场景化补偿收益定义约束”
    spread_big_m = max(BigM, float(np.max(pi_RT_scen_rob) - np.min(pi_RT_scen_rob) + cap_up_val + abs(epsilon_RT)))
    w_comp_up = model.addVars(T, N_omega, vtype=GRB.BINARY, name="w_comp_up")
    w_comp_dn = model.addVars(T, N_omega, vtype=GRB.BINARY, name="w_comp_dn")
    model.update()

    for t in T_set:
        for omega in Omega_set:
            up_margin = c_cap_up[t] - float(pi_RT_scen_rob[omega, t]) - epsilon_RT
            dn_margin = float(pi_RT_scen_rob[omega, t]) - c_floor_dn[t] - epsilon_RT

            model.addConstr(comp_up_spread[t, omega] >= up_margin, name=f"comp_up_spread_lb_{t}_{omega}")
            model.addConstr(
                comp_up_spread[t, omega] <= up_margin + spread_big_m * (1 - w_comp_up[t, omega]),
                name=f"comp_up_spread_ub_{t}_{omega}",
            )
            model.addConstr(comp_up_spread[t, omega] <= spread_big_m * w_comp_up[t, omega], name=f"comp_up_spread_zero_{t}_{omega}")
            model.addConstr(up_margin <= spread_big_m * w_comp_up[t, omega], name=f"w_comp_up_link_{t}_{omega}")
            model.addConstr(comp_up_spread[t, omega] <= cap_up_val, name=f"comp_up_spread_cap_{t}_{omega}")

            model.addConstr(comp_dn_spread[t, omega] >= dn_margin, name=f"comp_dn_spread_lb_{t}_{omega}")
            model.addConstr(
                comp_dn_spread[t, omega] <= dn_margin + spread_big_m * (1 - w_comp_dn[t, omega]),
                name=f"comp_dn_spread_ub_{t}_{omega}",
            )
            model.addConstr(comp_dn_spread[t, omega] <= spread_big_m * w_comp_dn[t, omega], name=f"comp_dn_spread_zero_{t}_{omega}")
            model.addConstr(dn_margin <= spread_big_m * w_comp_dn[t, omega], name=f"w_comp_dn_link_{t}_{omega}")
            model.addConstr(comp_dn_spread[t, omega] <= spread_big_m, name=f"comp_dn_spread_cap_{t}_{omega}")

            model.addQConstr(
                R_comp_up[t, omega] == Q_over[t, omega] * comp_up_spread[t, omega],
                name=f"R_comp_up_exact_{t}_{omega}",
            )
            model.addQConstr(
                R_comp_dn[t, omega] == Q_under[t, omega] * comp_dn_spread[t, omega],
                name=f"R_comp_dn_exact_{t}_{omega}",
            )

    # ----- 2.12 场景总补偿收益与风险约束 -----

    # [改动6] 新增场景总补偿收益、损失与CVaR约束，依据“2.12 场景总补偿收益与风险约束”
    for omega in Omega_set:
        model.addConstr(
            R_comp_omega[omega] == gp.quicksum(R_comp_up[t, omega] + R_comp_dn[t, omega] for t in T_set),
            name=f"R_comp_omega_def_{omega}",
        )
        model.addConstr(
            L_comp_omega[omega] == -R_comp_omega[omega],
            name=f"L_comp_omega_def_{omega}",
        )
        model.addConstr(
            xi_comp[omega] >= L_comp_omega[omega] - zeta_comp,
            name=f"xi_comp_lb_{omega}",
        )

    # =========================================================================
    # 第四部分：定义目标函数
    # =========================================================================

    # 3.1 日前电能量收益
    Pi_DA = gp.quicksum(pi_DA[t] * p[t] * delta_t for t in T_set)

    # [改动7] 3.2 实时偏差结算：改为基于保守实时价格与预测实时出力，依据“3.3 实时偏差结算收益项”
    Pi_RT = gp.quicksum(
        float(pi_RT_rob[t]) * (float(p_RT_hat[t]) - p[t]) * delta_t for t in T_set
    )

    # 3.4 调频里程收益
    Pi_FR = gp.quicksum(
        x[s] * f_FR[s] * D_R[s] * K_s_param[s] for s in S_set
    )

    # [改动7] 3.5 场景化鲁棒补偿收益项：期望补偿收益 - CVaR 风险惩罚，依据“3.5 场景化鲁棒补偿收益项”
    Pi_comp = gp.quicksum(float(q_omega[omega]) * R_comp_omega[omega] for omega in Omega_set) - lambda_comp * (
        zeta_comp + (1.0 / max(1e-9, 1 - alpha)) * gp.quicksum(float(q_omega[omega]) * xi_comp[omega] for omega in Omega_set)
    )

    # [改动7] 3.6 发电燃料成本：按最小技术出力 + 各分段日前中标出力计算，依据“3.6 发电燃料成本项”
    C_gen = gp.quicksum(
        (
            MC[0] * P_min_s[s_of_t[t]] * u[t]
            + gp.quicksum(MC[m] * p_seg[t, m] for m in M_set)
        )
        * delta_t
        for t in T_set
    )

    # 3.7 启动费用
    C_start = C_SU * gp.quicksum(v[t] for t in T_set)

    # 3.8 空载费用
    C_NL_total = C_NL * gp.quicksum(u[t] for t in T_set)

    # 总目标
    obj = Pi_DA + Pi_RT + Pi_FR + Pi_comp - C_gen - C_start - C_NL_total

    model.setObjective(obj, GRB.MAXIMIZE)

    # =========================================================================
    # 第五部分：求解
    # =========================================================================

    model.optimize()

    # =========================================================================
    # 第六部分：结果输出
    # =========================================================================

    if model.status != GRB.OPTIMAL:
        if int(model.status) == int(GRB.INFEASIBLE):
            raise RuntimeError(
                "模型不可行 (Gurobi INFEASIBLE)。常见原因：固定段宽、调频、"
                "爬坡、开停机、稳健出清或场景补偿约束相互冲突。"
            )
        raise RuntimeError(f"未找到最优解，Gurobi 状态码: {model.status}")

    pi_DA_arr = np.asarray(pi_DA, dtype=float)
    pi_RT_arr = np.asarray(pi_RT, dtype=float)
    pi_RT_rob_arr = np.asarray(pi_RT_rob, dtype=float)
    p_RT_hat_arr = np.asarray(p_RT_hat, dtype=float)
    f_FR_arr = np.asarray(f_FR, dtype=float)
    d_r_arr = np.asarray(D_R, dtype=float)
    k_s_arr = np.asarray(K_s_param, dtype=float)
    w_val = np.array([W_seg[m] for m in M_set])
    r_range_val = float(R_range)
    p_seg_lb = np.cumsum(np.concatenate(([0.0], w_val[:-1])))
    p_seg_ub = np.cumsum(w_val)

    u_val = np.array([int(round(u[t].X)) for t in T_set])
    v_val = np.array([int(round(v[t].X)) for t in T_set])
    w_onoff_val = np.array([int(round(w[t].X)) for t in T_set])
    p_val = np.array([p[t].X for t in T_set])
    c_e_val = np.array([c_E[m].X for m in M_set])
    c_base_val = float(c_base.X)
    eta_val = np.array([eta[m].X for m in M_set])
    g_val = np.array([g[m].X for m in range(max(M - 2, 0))]) if M >= 3 else np.array([])
    p_min_s_val = np.array([P_min_s[s] for s in S_set])
    p_max_s_val = np.array([P_max_s[s] for s in S_set])
    x_val = np.array([int(round(x[s].X)) for s in S_set])
    r_up_val = np.array([r_up[s].X for s in S_set])
    r_dn_val = np.array([r_dn[s].X for s in S_set])
    p_seg_val = np.array([[p_seg[t, m].X for m in M_set] for t in T_set])
    z_val = np.array([[int(round(z[t, m].X)) for m in M_set] for t in T_set])
    delta_val = np.array([[int(round(delta[t, m].X)) for m in M_set] for t in T_set])
    c_marginal_val = np.array([c_marginal[t].X for t in T_set])

    q_over_val = np.array([[Q_over[t, omega].X for omega in Omega_set] for t in T_set])
    q_under_val = np.array([[Q_under[t, omega].X for omega in Omega_set] for t in T_set])
    r_comp_up_val = np.array([[R_comp_up[t, omega].X for omega in Omega_set] for t in T_set])
    r_comp_dn_val = np.array([[R_comp_dn[t, omega].X for omega in Omega_set] for t in T_set])
    r_comp_omega_val = np.array([R_comp_omega[omega].X for omega in Omega_set])
    l_comp_omega_val = np.array([L_comp_omega[omega].X for omega in Omega_set])
    xi_comp_val = np.array([xi_comp[omega].X for omega in Omega_set])
    zeta_comp_val = float(zeta_comp.X)

    pi_da_hourly = pi_DA_arr * p_val * delta_t
    pi_rt_hourly = pi_RT_rob_arr * (p_RT_hat_arr - p_val) * delta_t

    # [改动8] 补偿收益改为场景期望逐时统计
    pi_comp_hourly = np.zeros(T)
    for t in T_set:
        pi_comp_hourly[t] = float(
            np.sum(q_omega * (r_comp_up_val[t, :] + r_comp_dn_val[t, :]))
        )

    c_gen_hourly = np.array(
        [
            (
                MC[0] * p_min_s_val[s_of_t[t]] * u_val[t]
                + np.sum(np.asarray(MC, dtype=float) * p_seg_val[t, :])
            )
            * delta_t
            for t in T_set
        ]
    )

    pi_da_total = float(Pi_DA.getValue())
    pi_rt_total = float(Pi_RT.getValue())
    pi_fr_total = float(Pi_FR.getValue())
    pi_comp_total = float(Pi_comp.getValue())
    c_gen_total = float(C_gen.getValue())
    c_start_total = float(C_start.getValue())
    c_nl_total = float(C_NL_total.getValue())
    obj_value = (
        pi_da_total + pi_rt_total + pi_fr_total + pi_comp_total
        - c_gen_total - c_start_total - c_nl_total
    )

    s_labels = ["00-06", "06-12", "12-16", "16-21", "21-24"]
    fm_period_results = []
    for s in S_set:
        fm_period_results.append(
            {
                "s": s,
                "period_label": s_labels[s],
                "P_min": p_min_s_val[s],
                "P_max": p_max_s_val[s],
                "x": x_val[s],
                "r_up": r_up_val[s],
                "r_dn": r_dn_val[s],
                "f_FR": f_FR_arr[s],
                "D_R": d_r_arr[s],
                "K_s": k_s_arr[s],
                "Pi_FR": float(x_val[s] * f_FR_arr[s] * d_r_arr[s] * k_s_arr[s]),
            }
        )

    hourly_results = []
    for t in T_set:
        hourly_results.append(
            {
                "h": t,
                "u": u_val[t],
                "v": v_val[t],
                "w": w_onoff_val[t],
                "p": p_val[t],
                "c_marginal": c_marginal_val[t],
                "pi_DA": pi_DA_arr[t],
                "pi_RT": pi_RT_arr[t],
                "pi_RT_rob": pi_RT_rob_arr[t],
                "p_RT_hat": p_RT_hat_arr[t],
                "Q_over_expected": float(np.sum(q_omega * q_over_val[t, :])),
                "Q_under_expected": float(np.sum(q_omega * q_under_val[t, :])),
                "R_comp_up_expected": float(np.sum(q_omega * r_comp_up_val[t, :])),
                "R_comp_dn_expected": float(np.sum(q_omega * r_comp_dn_val[t, :])),
                "Pi_DA": pi_da_hourly[t],
                "Pi_RT": pi_rt_hourly[t],
                "Pi_comp": pi_comp_hourly[t],
                "C_gen": c_gen_hourly[t],
                "fm_period": s_of_t[t],
                "segments": [
                    {
                        "segment_index": m + 1,
                        "bid_quantity": w_val[m],
                        "segment_lb": float(p_seg_lb[m]),
                        "segment_ub": float(p_seg_ub[m]),
                        "bid_price": c_e_val[m],
                        "cleared_quantity": p_seg_val[t, m],
                        "is_fully_cleared": z_val[t, m],
                        "is_marginal": delta_val[t, m],
                    }
                    for m in M_set
                ],
            }
        )

    scenario_results = []
    for omega in Omega_set:
        scenario_results.append(
            {
                "omega": omega,
                "q_omega": float(q_omega[omega]),
                "R_comp": float(r_comp_omega_val[omega]),
                "L_comp": float(l_comp_omega_val[omega]),
                "xi_comp": float(xi_comp_val[omega]),
                "pi_RT_scenario": pi_RT_scenarios[omega, :].tolist(),
                "pi_RT_rob_scenario": pi_RT_scen_rob[omega, :].tolist(),
                "p_RT_scenario": p_RT_scenarios[omega, :].tolist(),
            }
        )

    results = {
        "status": "Optimal",
        "obj_value": obj_value,
        "model_obj_value": float(model.ObjVal),
        "u": u_val,
        "v": v_val,
        "w": w_onoff_val,
        "p": p_val,
        "c_E": c_e_val,
        "c_base": c_base_val,
        "eta": eta_val,
        "g": g_val,
        "c_marginal": c_marginal_val,
        "W": w_val,
        "R_range": r_range_val,
        "P_min_s": p_min_s_val,
        "P_max_s": p_max_s_val,
        "x": x_val,
        "r_up": r_up_val,
        "r_dn": r_dn_val,
        "p_seg": p_seg_val,
        "z": z_val,
        "delta": delta_val,
        "pi_DA": pi_DA_arr,
        "pi_RT": pi_RT_arr,
        "pi_RT_rob": pi_RT_rob_arr,
        "p_RT_hat": p_RT_hat_arr,
        "hourly_results": hourly_results,
        "fm_period_results": fm_period_results,
        "scenario_results": scenario_results,
        "revenue_breakdown": {
            "Pi_DA": pi_da_total,
            "Pi_RT": pi_rt_total,
            "Pi_FR": pi_fr_total,
            "Pi_comp": pi_comp_total,
            "C_gen": c_gen_total,
            "C_start": c_start_total,
            "C_NL_total": c_nl_total,
            "zeta_comp": zeta_comp_val,
        },
    }
    return results