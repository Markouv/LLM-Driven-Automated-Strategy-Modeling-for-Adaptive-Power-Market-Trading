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

    # [改动1] 新增鲁棒与风险调整参数，来源：改进策略 1.4.5 / 3.1
    g_DA = float(params.get("g_DA", 0.0))
    b_RT = float(params.get("b_RT", 0.0))
    eta_RT = float(params.get("eta_RT", 0.0))
    gamma_RT = float(params.get("gamma_RT", 0.0))
    alpha_RD = float(params.get("alpha_RD", 0.0))
    beta_DA = float(params.get("beta_DA", 1.0))
    beta_RT = float(params.get("beta_RT", 1.0))
    beta_comp = float(params.get("beta_comp", 1.0))
    lambda_p = float(params.get("lambda_p", 0.0))
    delta_markup_max = float(params.get("delta_markup_max", c_E_max))
    delta_step_max = float(params.get("delta_step_max", c_E_max))
    M_clear = float(params.get("M_clear", c_E_max + 100.0))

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
    BigM = c_E_max + 100.0

    # [改动2] 新增保守价格口径与有效下坡能力，来源：改进策略 1.3 / 2.4 / 3.3 / 3.5
    pi_DA_tilde = np.asarray(pi_DA, dtype=float) - g_DA
    pi_RT_tilde = np.asarray(pi_RT, dtype=float) - b_RT
    pi_RT_sell = (1.0 - eta_RT) * pi_RT_tilde
    pi_RT_buy = (1.0 + eta_RT) * pi_RT_tilde
    RD_eff = (1.0 - alpha_RD) * RD
    e_up_max = gamma_RT * P_rated
    e_dn_max = gamma_RT * P_rated

    # =========================================================================
    # 第二部分：创建模型与定义变量
    # =========================================================================

    model = gp.Model("JointBidding")
    model.setParam('MIPGap', MIPGap)
    model.setParam('TimeLimit', TimeLimit)
    model.setParam("OutputFlag", 0)
    # Pi_comp 含 Q×价差双线性项，需开启非凸二次求解
    model.setParam("NonConvex", 2)

    # --- 机组状态变量 ---
    u = model.addVars(T, vtype=GRB.BINARY, name="u")           # u_t
    v = model.addVars(T, vtype=GRB.BINARY, name="v")           # v_t 启动
    w = model.addVars(T, vtype=GRB.BINARY, name="w")           # w_t 停机

    # --- 报价决策变量 ---
    c_E = model.addVars(M, lb=0.0, ub=c_E_max, vtype=GRB.CONTINUOUS, name="c_E")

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

    # --- 实时实际上网出力 ---
    p_rt = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="p_rt")
    # [改动3] 新增实时上/下偏差变量，删除原 p_rt_inc 逻辑，来源：改进策略 1.2.2 / 2.7
    e_up = model.addVars(T, lb=0.0, ub=e_up_max, vtype=GRB.CONTINUOUS, name="e_up")
    e_dn = model.addVars(T, lb=0.0, ub=e_dn_max, vtype=GRB.CONTINUOUS, name="e_dn")

    # --- 调频量价补偿辅助变量 ---
    # Q_over_t = max(0, p_rt_t - p_t) * delta_t
    # Q_under_t = max(0, p_t - p_rt_t) * delta_t
    Q_over = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="Q_over")
    Q_under = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="Q_under")

    # [改动3] 新增出力平滑辅助变量，来源：改进策略 1.2.2 / 2.9
    d_p = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="d_p")

    # 补偿价差辅助变量
    # comp_up_spread_t = [min(c_{m*(t)}, 1.2*P_base) - pi_RT_buy_t]^+
    # comp_dn_spread_t = [pi_RT_sell_t - max(c_{m*(t)}, 0.85*P_base)]^+
    comp_up_spread = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="comp_up_spread")
    comp_dn_spread = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="comp_dn_spread")

    # 边际段报价辅助变量: c_marginal_t = 边际段的报价
    c_marginal = model.addVars(T, lb=0.0, ub=c_E_max, vtype=GRB.CONTINUOUS, name="c_marginal")

    # min(c_marginal, 1.2*P_base) 辅助变量
    c_cap_up = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="c_cap_up")
    # max(c_marginal, 0.85*P_base) 辅助变量
    c_floor_dn = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="c_floor_dn")

    # 补偿收益辅助变量
    R_comp_up = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="R_comp_up")
    R_comp_dn = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="R_comp_dn")

    # [改动11] 新增实时变动成本增量变量，按 p_rt 计成本，来源：改进策略 3.6
    p_rt_inc = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="p_rt_inc")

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

    # (C10*) 下降坡
    for t in T_set:
        s = s_of_t[t]
        p_prev = params.get('p_init', 0.5 * P_rated) if t == 0 else p[t - 1]
        # [改动4] 使用有效下降爬坡能力 RD_eff，来源：改进策略 (C10*)
        model.addConstr(
            p_prev - p[t] <= RD_eff * u[t] + P_min_s[s] * w[t],
            name=f"C10_ramp_down_{t}"
        )

    # ----- 2.5 报价曲线约束 -----

    # (C11a) 价格单调递增
    for m in range(M - 1):
        model.addConstr(c_E[m] <= c_E[m + 1], name=f"C11_monotone_{m}")

    # [改动5] 新增加价幅度约束，来源：改进策略 (C11b)
    for m in M_set:
        model.addConstr(c_E[m] >= MC[m], name=f"C11b_markup_lb_{m}")
        model.addConstr(c_E[m] <= MC[m] + delta_markup_max, name=f"C11b_markup_ub_{m}")

    # [改动5] 新增相邻报价段最大价差约束，来源：改进策略 (C11c)
    for m in range(M - 1):
        model.addConstr(c_E[m + 1] - c_E[m] >= 0.0, name=f"C11c_step_lb_{m}")
        model.addConstr(c_E[m + 1] - c_E[m] <= delta_step_max, name=f"C11c_step_ub_{m}")

    # (C12) W_m 为固定输入参数，且 sum(W_m)=P_max_s-P_min_s 已在预处理校验。

    # ----- 2.6 出清逻辑约束 -----

    # (C13*) 完全中标判定: z_{t,m} = 1 iff c_m^E < pi_DA_tilde_t
    for t in T_set:
        for m in M_set:
            # [改动6] 使用保守日前价格 pi_DA_tilde 与 M_clear，来源：改进策略 (C13*)
            model.addConstr(
                pi_DA_tilde[t] - c_E[m] <= M_clear * z[t, m],
                name=f"C13a_clear_{t}_{m}"
            )
            model.addConstr(
                pi_DA_tilde[t] - c_E[m] >= epsilon - (M_clear - epsilon) * (1 - z[t, m]),
                name=f"C13b_clear_{t}_{m}"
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

    # ----- 2.6b 实时实际上网出力 -----
    # [改动7] 按 p_rt = p + e_up - e_dn 建模实时再调度，来源：改进策略 2.7
    mc_inc = float(np.mean(MC[1:])) if M > 1 else float(MC[0])
    for t in T_set:
        s = s_of_t[t]
        p_max_t = P_max_s[s]
        p_min_t = P_min_s[s]

        model.addConstr(
            p_rt[t] == p[t] + e_up[t] - e_dn[t],
            name=f"C17b_rt_balance_{t}",
        )
        model.addConstr(
            p_rt[t] >= p_min_t * u[t],
            name=f"C17b_p_rt_lb_{t}",
        )
        model.addConstr(
            p_rt[t] <= p_max_t * u[t],
            name=f"C17b_p_rt_ub_{t}",
        )

        # 实时变动成本增量：在线时相对最小技术出力之上的增量
        model.addConstr(
            p_rt_inc[t] >= p_rt[t] - p_min_t * u[t],
            name=f"C17b_p_rt_inc_lb_{t}",
        )
        model.addConstr(
            p_rt_inc[t] <= p_rt[t] - p_min_t * u[t] + p_max_t * (1 - u[t]),
            name=f"C17b_p_rt_inc_ub1_{t}",
        )
        model.addConstr(
            p_rt_inc[t] <= R_range * u[t],
            name=f"C17b_p_rt_inc_ub2_{t}",
        )

    # ----- 2.7 调频市场约束 -----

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

    # ----- 调频量价补偿辅助约束 -----

    # 策略 2.7：Q_over = max(0, p_rt - p)*Δt, Q_under = max(0, p - p_rt)*Δt
    Q_dev_max = P_rated * delta_t
    b_dev_pos = model.addVars(T, vtype=GRB.BINARY, name="b_dev_pos")
    model.update()

    for t in T_set:
        net_dev = (p_rt[t] - p[t]) * delta_t
        model.addConstr(
            Q_over[t] - Q_under[t] == net_dev,
            name=f"Q_dev_balance_{t}",
        )
        model.addConstr(Q_over[t] >= net_dev, name=f"Q_over_lb_{t}")
        model.addConstr(Q_under[t] >= -net_dev, name=f"Q_under_lb_{t}")
        # b_dev_pos=1 表示 net_dev>=0，此时 Q_under=0、Q_over=net_dev；反之 Q_over=0
        model.addConstr(net_dev <= Q_dev_max * b_dev_pos[t], name=f"b_dev_pos_a_{t}")
        model.addConstr(net_dev >= -Q_dev_max * (1 - b_dev_pos[t]), name=f"b_dev_pos_b_{t}")
        model.addConstr(Q_over[t] <= Q_dev_max * b_dev_pos[t], name=f"Q_over_ub_sign_{t}")
        model.addConstr(Q_under[t] <= Q_dev_max * (1 - b_dev_pos[t]), name=f"Q_under_ub_sign_{t}")

    # 边际段报价: c_marginal_t = sum_m (delta_{t,m} * c_E_m)
    # 需要线性化 delta_{t,m} * c_E_m (二元 × 连续)
    # 引入辅助变量 phi_price_{t,m} = delta_{t,m} * c_E_m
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
            c_marginal[t] == gp.quicksum(phi_price[t, m] for m in M_set),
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

    # [改动8] 补偿价差改用保守实时买卖价格，来源：改进策略 3.5
    spread_big_m = max(BigM, float(np.max(pi_RT_buy) - np.min(pi_RT_sell) + cap_up_val))
    w_comp_up = model.addVars(T, vtype=GRB.BINARY, name="w_comp_up")
    w_comp_dn = model.addVars(T, vtype=GRB.BINARY, name="w_comp_dn")
    model.update()

    for t in T_set:
        up_margin = c_cap_up[t] - pi_RT_buy[t]
        dn_margin = pi_RT_sell[t] - c_floor_dn[t]

        model.addConstr(comp_up_spread[t] >= up_margin, name=f"comp_up_spread_lb_{t}")
        model.addConstr(
            comp_up_spread[t] <= up_margin + spread_big_m * (1 - w_comp_up[t]),
            name=f"comp_up_spread_ub_{t}",
        )
        model.addConstr(comp_up_spread[t] <= spread_big_m * w_comp_up[t], name=f"comp_up_spread_zero_{t}")
        model.addConstr(up_margin <= spread_big_m * w_comp_up[t], name=f"w_comp_up_link_{t}")
        model.addConstr(comp_up_spread[t] <= cap_up_val, name=f"comp_up_spread_cap_{t}")

        model.addConstr(comp_dn_spread[t] >= dn_margin, name=f"comp_dn_spread_lb_{t}")
        model.addConstr(
            comp_dn_spread[t] <= dn_margin + spread_big_m * (1 - w_comp_dn[t]),
            name=f"comp_dn_spread_ub_{t}",
        )
        model.addConstr(comp_dn_spread[t] <= spread_big_m * w_comp_dn[t], name=f"comp_dn_spread_zero_{t}")
        model.addConstr(dn_margin <= spread_big_m * w_comp_dn[t], name=f"w_comp_dn_link_{t}")
        model.addConstr(comp_dn_spread[t] <= spread_big_m, name=f"comp_dn_spread_cap_{t}")

    # R_comp = Q * spread，与策略 3.5 精确口径一致
    for t in T_set:
        model.addQConstr(
            R_comp_up[t] == Q_over[t] * comp_up_spread[t],
            name=f"R_comp_up_exact_{t}",
        )
        model.addQConstr(
            R_comp_dn[t] == Q_under[t] * comp_dn_spread[t],
            name=f"R_comp_dn_exact_{t}",
        )

    # ----- 2.9 出力平滑辅助约束 -----
    # [改动9] 新增出力平滑绝对值线性化约束，来源：改进策略 2.9
    model.addConstr(d_p[0] == 0.0, name="C23_dp_init")
    for t in range(1, T):
        model.addConstr(d_p[t] >= p[t] - p[t - 1], name=f"C23_dp_pos_{t}")
        model.addConstr(d_p[t] >= p[t - 1] - p[t], name=f"C23_dp_neg_{t}")

    # =========================================================================
    # 第四部分：定义目标函数
    # =========================================================================

    # 3.2 日前电能量收益
    Pi_DA = gp.quicksum(pi_DA[t] * p[t] * delta_t for t in T_set)

    # [改动10] 实时偏差结算采用保守卖/买价格口径，来源：改进策略 3.3
    Pi_RT = gp.quicksum(
        pi_RT_sell[t] * Q_over[t] - pi_RT_buy[t] * Q_under[t]
        for t in T_set
    )

    # 3.4 调频里程收益
    Pi_FR = gp.quicksum(
        x[s] * f_FR[s] * D_R[s] * K_s_param[s] for s in S_set
    )

    # 3.5 调频量价补偿
    Pi_comp = gp.quicksum(R_comp_up[t] + R_comp_dn[t] for t in T_set)

    # [改动11] 发电燃料成本：按实际上网出力 p_rt 计
    C_gen = gp.quicksum(
        (
            MC[0] * P_min_s[s_of_t[t]] * u[t]
            + mc_inc * p_rt_inc[t]
        )
        * delta_t
        for t in T_set
    )

    # 3.7 启动费用
    C_start = C_SU * gp.quicksum(v[t] for t in T_set)

    # 3.8 空载费用
    C_NL_total = C_NL * gp.quicksum(u[t] for t in T_set)

    # [改动10] 新增出力平滑惩罚项，来源：改进策略 3.1 / 3.9
    C_smooth = lambda_p * gp.quicksum(d_p[t] for t in range(1, T))

    # [改动10] 风险调整后的总目标，来源：改进策略 3.1
    obj = (
        beta_DA * Pi_DA
        + beta_RT * Pi_RT
        + Pi_FR
        + beta_comp * Pi_comp
        - C_gen
        - C_start
        - C_NL_total
        - C_smooth
    )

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
                "爬坡或开停机约束相互冲突。"
            )
        raise RuntimeError(f"未找到最优解，Gurobi 状态码: {model.status}")

    pi_DA_arr = np.asarray(pi_DA, dtype=float)
    pi_RT_arr = np.asarray(pi_RT, dtype=float)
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
    p_rt_val = np.array([p_rt[t].X for t in T_set])
    e_up_val = np.array([e_up[t].X for t in T_set])
    e_dn_val = np.array([e_dn[t].X for t in T_set])
    d_p_val = np.array([d_p[t].X for t in T_set])
    p_rt_inc_val = np.array([p_rt_inc[t].X for t in T_set])
    c_e_val = np.array([c_E[m].X for m in M_set])
    mc_inc_val = float(np.mean(MC[1:])) if M > 1 else float(MC[0])
    p_min_s_val = np.array([P_min_s[s] for s in S_set])
    p_max_s_val = np.array([P_max_s[s] for s in S_set])
    x_val = np.array([int(round(x[s].X)) for s in S_set])
    r_up_val = np.array([r_up[s].X for s in S_set])
    r_dn_val = np.array([r_dn[s].X for s in S_set])
    p_seg_val = np.array([[p_seg[t, m].X for m in M_set] for t in T_set])
    z_val = np.array([[int(round(z[t, m].X)) for m in M_set] for t in T_set])
    delta_val = np.array([[int(round(delta[t, m].X)) for m in M_set] for t in T_set])
    q_over_val = np.array([Q_over[t].X for t in T_set])
    q_under_val = np.array([Q_under[t].X for t in T_set])

    pi_da_hourly = pi_DA_arr * p_val * delta_t
    # [改动12] 实时收益按保守卖/买价拆分
    pi_rt_hourly = pi_RT_sell * q_over_val - pi_RT_buy * q_under_val

    cap_up_val = 1.2 * P_base
    floor_dn_val = 0.85 * P_base
    pi_comp_hourly = np.zeros(T)
    for t in T_set:
        cm = float(np.dot(delta_val[t], c_e_val))
        cap_up = min(cm, cap_up_val)
        floor_dn = max(cm, floor_dn_val)
        comp_up_spread = max(0.0, cap_up - pi_RT_buy[t])
        comp_dn_spread = max(0.0, pi_RT_sell[t] - floor_dn)
        pi_comp_hourly[t] = (
            q_over_val[t] * comp_up_spread + q_under_val[t] * comp_dn_spread
        )
    r_comp_up_val = np.array([
        q_over_val[t] * max(0.0, min(float(np.dot(delta_val[t], c_e_val)), cap_up_val) - pi_RT_buy[t])
        for t in T_set
    ])
    r_comp_dn_val = np.array([
        q_under_val[t] * max(0.0, pi_RT_sell[t] - max(float(np.dot(delta_val[t], c_e_val)), floor_dn_val))
        for t in T_set
    ])

    c_gen_hourly = np.array(
        [
            (
                MC[0] * p_min_s_val[s_of_t[t]] * u_val[t]
                + mc_inc_val * p_rt_inc_val[t]
            )
            * delta_t
            for t in T_set
        ]
    )

    pi_da_total = float(Pi_DA.getValue())
    pi_rt_total = float(Pi_RT.getValue())
    pi_fr_total = float(Pi_FR.getValue())
    pi_comp_total = float(np.sum(pi_comp_hourly))
    c_gen_total = float(C_gen.getValue())
    c_start_total = float(C_start.getValue())
    c_nl_total = float(C_NL_total.getValue())
    c_smooth_total = float(C_smooth.getValue())
    obj_value = (
        beta_DA * pi_da_total + beta_RT * pi_rt_total + pi_fr_total + beta_comp * pi_comp_total
        - c_gen_total - c_start_total - c_nl_total - c_smooth_total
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
                "p_rt": p_rt_val[t],
                "e_up": e_up_val[t],        # [改动12] 新增实时上偏差输出
                "e_dn": e_dn_val[t],        # [改动12] 新增实时下偏差输出
                "d_p": d_p_val[t],          # [改动12] 新增出力平滑辅助变量输出
                "pi_DA": pi_DA_arr[t],
                "pi_DA_tilde": pi_DA_tilde[t],
                "pi_RT": pi_RT_arr[t],
                "pi_RT_tilde": pi_RT_tilde[t],
                "pi_RT_sell": pi_RT_sell[t],
                "pi_RT_buy": pi_RT_buy[t],
                "p_RT_hat": p_RT_hat_arr[t],
                "Q_over": q_over_val[t],
                "Q_under": q_under_val[t],
                "R_comp_up": r_comp_up_val[t],
                "R_comp_dn": r_comp_dn_val[t],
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

    results = {
        "status": "Optimal",
        "obj_value": obj_value,
        "model_obj_value": float(model.ObjVal),
        "u": u_val,
        "v": v_val,
        "w": w_onoff_val,
        "p": p_val,
        "p_rt": p_rt_val,
        "e_up": e_up_val,                  # [改动12] 新增输出
        "e_dn": e_dn_val,                  # [改动12] 新增输出
        "d_p": d_p_val,                    # [改动12] 新增输出
        "c_E": c_e_val,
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
        "pi_DA_tilde": pi_DA_tilde,        # [改动12] 新增输出
        "pi_RT": pi_RT_arr,
        "pi_RT_tilde": pi_RT_tilde,        # [改动12] 新增输出
        "pi_RT_sell": pi_RT_sell,          # [改动12] 新增输出
        "pi_RT_buy": pi_RT_buy,            # [改动12] 新增输出
        "p_RT_hat": p_RT_hat_arr,
        "hourly_results": hourly_results,
        "fm_period_results": fm_period_results,
        "revenue_breakdown": {
            "Pi_DA": pi_da_total,
            "Pi_RT": pi_rt_total,
            "Pi_FR": pi_fr_total,
            "Pi_comp": pi_comp_total,
            "beta_DA_Pi_DA": beta_DA * pi_da_total,        # [改动12] 新增风险调整后分项
            "beta_RT_Pi_RT": beta_RT * pi_rt_total,        # [改动12]
            "beta_comp_Pi_comp": beta_comp * pi_comp_total,  # [改动12]
            "C_gen": c_gen_total,
            "C_start": c_start_total,
            "C_NL_total": c_nl_total,
            "C_smooth": c_smooth_total,                    # [改动12] 新增平滑惩罚
        },
    }
    return results