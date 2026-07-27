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

    # [改动1] 新增改进策略参数
    alpha_RT = float(params.get("alpha_RT", 0.0))
    pi_RT_safe = np.asarray(params.get("pi_RT_safe", pi_RT), dtype=float)
    k_RT = float(params.get("k_RT", 0.0))
    MAE_p_RT = float(params.get("MAE_p_RT", 0.0))
    lambda_red = float(params.get("lambda_red", 0.0))
    tau_clear = float(params.get("tau_clear", epsilon if epsilon > 0 else 0.01))
    Delta_c_max = float(params.get("Delta_c_max", c_E_max))
    eta_min = float(params.get("eta_min", 0.0))
    eta_rd = float(params.get("eta_rd", 0.0))
    alpha_comp = float(params.get("alpha_comp", 1.0))

    if tau_clear <= 0:
        raise ValueError("tau_clear 必须大于 0。")
    if len(pi_RT_safe) != T:
        raise ValueError("pi_RT_safe 的长度必须等于 24。")
    if not (0.0 <= eta_rd < 1.0):
        raise ValueError("eta_rd 必须满足 0 <= eta_rd < 1。")
    if np.any(np.asarray(P_min_s) + eta_min >= np.asarray(P_max_s)):
        raise ValueError("eta_min 过大，导致 P_min_opt_s >= P_max_s。")

    # [改动1] 内部安全裕量参数
    P_min_opt_s = (np.asarray(P_min_s, dtype=float) + eta_min).tolist()
    RD_opt = RD * (1.0 - eta_rd)
    Delta_RT = np.asarray([k_RT * MAE_p_RT] * T, dtype=float)

    # 大M常数
    BigM = c_E_max + 100.0

    # =========================================================================
    # 第二部分：创建模型与定义变量
    # =========================================================================

    model = gp.Model("JointBidding")
    model.setParam('MIPGap', MIPGap)
    model.setParam('TimeLimit', TimeLimit)
    model.setParam("OutputFlag", 0)
    # [改动2] 保留非凸能力，补偿项仍含二次项
    model.setParam("NonConvex", 2)

    # --- 机组状态变量 ---
    u = model.addVars(T, vtype=GRB.BINARY, name="u")           # u_t
    v = model.addVars(T, vtype=GRB.BINARY, name="v")           # v_t 启动
    w = model.addVars(T, vtype=GRB.BINARY, name="w")           # w_t 停机

    # --- 报价决策变量 ---
    # [改动2] 报价变量改为分调频时段、分段报价 c_{s,m}^E
    c_E = model.addVars(S, M, lb=0.0, ub=c_E_max, vtype=GRB.CONTINUOUS, name="c_E")

    # --- 调频决策变量 ---
    x = model.addVars(S, vtype=GRB.BINARY, name="x")           # x_s
    r_up = model.addVars(S, lb=0.0, vtype=GRB.CONTINUOUS, name="r_up")
    r_dn = model.addVars(S, lb=0.0, vtype=GRB.CONTINUOUS, name="r_dn")

    # --- 中间变量：各段中标出力 ---
    # [改动2] p_seg 直接表示软出清中标量 q_{t,m}
    p_seg = model.addVars(T, M, lb=0.0, vtype=GRB.CONTINUOUS, name="p_seg")

    # --- 中间变量：总出力 ---
    p = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="p")

    # --- 实时实际上网出力 ---
    p_rt = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="p_rt")
    # [改动2] 新增实时再调度上/下调量
    e_up = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="e_up")
    e_dn = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="e_dn")

    # --- 软出清辅助变量 ---
    # [改动2] g_clear 为软出清比例，y_low/y_mid/y_high 用于三段式选择
    g_clear = model.addVars(T, M, lb=0.0, ub=1.0, vtype=GRB.CONTINUOUS, name="g_clear")
    y_low = model.addVars(T, M, vtype=GRB.BINARY, name="y_low")
    y_mid = model.addVars(T, M, vtype=GRB.BINARY, name="y_mid")
    y_high = model.addVars(T, M, vtype=GRB.BINARY, name="y_high")
    # [改动2] phi_g = u * g_clear，用于线性化 q = W * u * g
    phi_g = model.addVars(T, M, lb=0.0, ub=1.0, vtype=GRB.CONTINUOUS, name="phi_g")

    # --- 调频量价补偿辅助变量 ---
    # Q_over_t = max(0, p_rt_t - p_t) * delta_t
    # Q_under_t = max(0, p_t - p_rt_t) * delta_t
    Q_over = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="Q_over")
    Q_under = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="Q_under")

    # 补偿价差辅助变量
    comp_up_spread = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="comp_up_spread")
    comp_dn_spread = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="comp_dn_spread")

    # [改动8] 边际段报价辅助变量仍保留，但由软出清结果近似识别
    c_marginal = model.addVars(T, lb=0.0, ub=c_E_max, vtype=GRB.CONTINUOUS, name="c_marginal")
    c_cap_up = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="c_cap_up")
    c_floor_dn = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="c_floor_dn")

    # 补偿收益辅助变量
    R_comp_up = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="R_comp_up")
    R_comp_dn = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="R_comp_dn")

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

    # [改动4] 出力下限改为内部安全裕量后的 P_min_opt_s
    for t in T_set:
        s = s_of_t[t]
        model.addConstr(p[t] >= P_min_opt_s[s] * u[t], name=f"C6_p_lb_{t}")
        model.addConstr(p[t] <= P_max_s[s] * u[t], name=f"C6_p_ub_{t}")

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

    # [改动4] 下爬坡能力改为 RD_opt，停机缓冲项改为 P_min_opt_s
    for t in T_set:
        s = s_of_t[t]
        p_prev = params.get('p_init', 0.5 * P_rated) if t == 0 else p[t - 1]
        model.addConstr(
            p_prev - p[t] <= RD_opt * u[t] + P_min_opt_s[s] * w[t],
            name=f"C10_ramp_down_{t}"
        )

    # ----- 2.5 报价曲线约束 -----

    # [改动3] 每个调频时段内价格单调递增
    for s in S_set:
        for m in range(M - 1):
            model.addConstr(c_E[s, m] <= c_E[s, m + 1], name=f"C11_monotone_{s}_{m}")

    # [改动3] 相邻调频时段同段报价平滑约束
    for s in range(1, S):
        for m in M_set:
            model.addConstr(
                c_E[s, m] - c_E[s - 1, m] <= Delta_c_max,
                name=f"C11_smooth_up_{s}_{m}"
            )
            model.addConstr(
                c_E[s - 1, m] - c_E[s, m] <= Delta_c_max,
                name=f"C11_smooth_dn_{s}_{m}"
            )

    # (C12) W_m 为固定输入参数，且 sum(W_m)=P_max_s-P_min_s 已在预处理校验。

    # ----- 2.6 软出清逻辑约束 -----

    # [改动5] 用三段式软出清函数 g(d) 代替原硬出清 z/delta
    soft_big_m = max(BigM, float(np.max(pi_DA) + c_E_max + tau_clear + 100.0))
    for t in T_set:
        s = s_of_t[t]
        for m in M_set:
            d_tm = pi_DA[t] - c_E[s, m]

            model.addConstr(y_low[t, m] + y_mid[t, m] + y_high[t, m] == 1, name=f"C13_region_sum_{t}_{m}")

            # low 区域: d <= -tau_clear
            model.addConstr(d_tm <= -tau_clear + soft_big_m * (1 - y_low[t, m]), name=f"C13_low_ub_{t}_{m}")

            # mid 区域: -tau_clear <= d <= tau_clear
            model.addConstr(d_tm >= -tau_clear - soft_big_m * (1 - y_mid[t, m]), name=f"C13_mid_lb_{t}_{m}")
            model.addConstr(d_tm <= tau_clear + soft_big_m * (1 - y_mid[t, m]), name=f"C13_mid_ub_{t}_{m}")

            # high 区域: d >= tau_clear
            model.addConstr(d_tm >= tau_clear - soft_big_m * (1 - y_high[t, m]), name=f"C13_high_lb_{t}_{m}")

            # g_clear 分段定义
            model.addConstr(g_clear[t, m] <= y_mid[t, m] + y_high[t, m], name=f"C13_g_zero_low_{t}_{m}")
            model.addConstr(g_clear[t, m] >= y_high[t, m], name=f"C13_g_one_high_lb_{t}_{m}")
            model.addConstr(g_clear[t, m] <= 1.0, name=f"C13_g_one_high_ub_{t}_{m}")

            mid_expr = (d_tm + tau_clear) / (2.0 * tau_clear)
            model.addConstr(
                g_clear[t, m] >= mid_expr - soft_big_m * (1 - y_mid[t, m]),
                name=f"C13_g_mid_lb_{t}_{m}"
            )
            model.addConstr(
                g_clear[t, m] <= mid_expr + soft_big_m * (1 - y_mid[t, m]),
                name=f"C13_g_mid_ub_{t}_{m}"
            )

            # high 区域固定为 1
            model.addConstr(g_clear[t, m] >= 1.0 - soft_big_m * (1 - y_high[t, m]), name=f"C13_g_high_lb_{t}_{m}")
            model.addConstr(g_clear[t, m] <= 1.0 + soft_big_m * (1 - y_high[t, m]), name=f"C13_g_high_ub_{t}_{m}")

            # [改动5] 线性化 phi_g = u * g_clear
            model.addConstr(phi_g[t, m] <= u[t], name=f"C15_phi_ub1_{t}_{m}")
            model.addConstr(phi_g[t, m] <= g_clear[t, m], name=f"C15_phi_ub2_{t}_{m}")
            model.addConstr(phi_g[t, m] >= g_clear[t, m] - (1 - u[t]), name=f"C15_phi_lb_{t}_{m}")

            # q_{t,m} = W_m * u_t * g(d)
            model.addConstr(p_seg[t, m] == W_seg[m] * phi_g[t, m], name=f"C15_pseg_soft_{t}_{m}")
            model.addConstr(p_seg[t, m] <= W_seg[m] * u[t], name=f"C15_p_ub_u_{t}_{m}")

    # [改动5] 总出力 = 保守最小出力 + 各段软出清中标量
    for t in T_set:
        s = s_of_t[t]
        model.addConstr(
            p[t] == P_min_opt_s[s] * u[t] + gp.quicksum(p_seg[t, m] for m in M_set),
            name=f"C17_total_output_{t}"
        )

    # ----- 2.6b 实时实际上网出力 -----
    # [改动6] 实时出力改为围绕日前计划的再调度，并限制在预测容差带与物理边界内
    for t in T_set:
        s = s_of_t[t]
        p_max_t = P_max_s[s]
        p_min_opt_t = P_min_opt_s[s]

        model.addConstr(
            p_rt[t] == p[t] + e_up[t] - e_dn[t],
            name=f"C17b_p_rt_balance_{t}",
        )
        model.addConstr(p_rt[t] >= p_min_opt_t * u[t], name=f"C17b_p_rt_lb_u_{t}")
        model.addConstr(p_rt[t] <= p_max_t * u[t], name=f"C17b_p_rt_ub_u_{t}")
        model.addConstr(
            p_rt[t] <= p_RT_hat[t] + Delta_RT[t] + p_max_t * (1 - u[t]),
            name=f"C17b_p_rt_band_ub_{t}",
        )
        model.addConstr(
            p_rt[t] >= p_RT_hat[t] - Delta_RT[t] - p_max_t * (1 - u[t]),
            name=f"C17b_p_rt_band_lb_{t}",
        )

    # ----- 2.7 调频市场约束 -----

    # (C18) 调频预留容量上限
    for s in S_set:
        model.addConstr(
            r_up[s] + r_dn[s] <= (P_max_s[s] - P_min_s[s]) * x[s],
            name=f"C18_fr_cap_{s}"
        )

    # [改动7] 调频预留压缩现货出力空间，下限改为 P_min_opt_s
    for t in T_set:
        s = s_of_t[t]
        model.addConstr(
            p[t] <= (P_max_s[s] - r_up[s]) * u[t],
            name=f"C19a_fr_ub_{t}"
        )
        model.addConstr(
            p[t] >= (P_min_opt_s[s] + r_dn[s]) * u[t],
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

    # 策略 3.5：Q_over = max(0, p_rt - p)*Δt, Q_under = max(0, p - p_rt)*Δt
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

    # [改动8] 软出清下的边际段近似：
    # 选取“最后一段有正中标量的段”作为边际段，借助二元 b_marginal 表示
    b_marginal = model.addVars(T, M, vtype=GRB.BINARY, name="b_marginal")
    phi_price = model.addVars(T, M, lb=0.0, ub=c_E_max, vtype=GRB.CONTINUOUS, name="phi_price")
    q_positive_eps = float(params.get("q_positive_eps", 1e-4))
    model.update()

    for t in T_set:
        s = s_of_t[t]
        model.addConstr(gp.quicksum(b_marginal[t, m] for m in M_set) <= 1, name=f"b_marginal_unique_{t}")
        for m in M_set:
            # 若 b_marginal=1，则该段中标量为正
            model.addConstr(
                p_seg[t, m] >= q_positive_eps * b_marginal[t, m],
                name=f"b_marginal_pos_lb_{t}_{m}"
            )
            model.addConstr(
                p_seg[t, m] <= W_seg[m] * b_marginal[t, m] + W_seg[m] * gp.quicksum(b_marginal[t, k] for k in range(m + 1, M)),
                name=f"b_marginal_order_proxy_{t}_{m}"
            )
            if m < M - 1:
                model.addConstr(
                    b_marginal[t, m] <= 1 - gp.quicksum(b_marginal[t, k] for k in range(m + 1, M)),
                    name=f"b_marginal_last_{t}_{m}"
                )

            model.addConstr(phi_price[t, m] <= c_E_max * b_marginal[t, m], name=f"phi_price_ub1_{t}_{m}")
            model.addConstr(phi_price[t, m] <= c_E[s, m], name=f"phi_price_ub2_{t}_{m}")
            model.addConstr(
                phi_price[t, m] >= c_E[s, m] - c_E_max * (1 - b_marginal[t, m]),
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

    # comp_up_spread = [c_cap_up - pi_RT]^+, comp_dn_spread = [pi_RT - c_floor_dn]^+
    spread_big_m = max(BigM, float(np.max(pi_RT) - np.min(pi_RT) + cap_up_val))
    w_comp_up = model.addVars(T, vtype=GRB.BINARY, name="w_comp_up")
    w_comp_dn = model.addVars(T, vtype=GRB.BINARY, name="w_comp_dn")
    model.update()

    for t in T_set:
        up_margin = c_cap_up[t] - pi_RT[t]
        dn_margin = pi_RT[t] - c_floor_dn[t]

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

    # R_comp = Q * spread，与改进策略一致
    for t in T_set:
        model.addQConstr(
            R_comp_up[t] == Q_over[t] * comp_up_spread[t],
            name=f"R_comp_up_exact_{t}",
        )
        model.addQConstr(
            R_comp_dn[t] == Q_under[t] * comp_dn_spread[t],
            name=f"R_comp_dn_exact_{t}",
        )

    # =========================================================================
    # 第四部分：定义目标函数
    # =========================================================================

    # 3.1 日前电能量收益
    Pi_DA = gp.quicksum(pi_DA[t] * p[t] * delta_t for t in T_set)

    # [改动9] 保守实时收益：仅对相对日前计划的偏差量，按安全实时价格并乘折减系数
    Pi_RT = gp.quicksum(
        alpha_RT * pi_RT_safe[t] * (p_rt[t] - p[t]) * delta_t for t in T_set
    )

    # 3.4 调频里程收益
    Pi_FR = gp.quicksum(
        x[s] * f_FR[s] * D_R[s] * K_s_param[s] for s in S_set
    )

    # [改动9] 调频量价补偿乘折减系数 alpha_comp
    Pi_comp = alpha_comp * gp.quicksum(R_comp_up[t] + R_comp_dn[t] for t in T_set)

    # [改动9] 发电燃料成本：按日前保守最小出力 + 各段中标电量分段边际成本
    C_gen = gp.quicksum(
        (
            MC[0] * P_min_opt_s[s_of_t[t]] * u[t]
            + gp.quicksum(MC[m] * p_seg[t, m] for m in M_set)
        )
        * delta_t
        for t in T_set
    )

    # 3.6 启动费用
    C_start = C_SU * gp.quicksum(v[t] for t in T_set)

    # 3.7 空载费用
    C_NL_total = C_NL * gp.quicksum(u[t] for t in T_set)

    # [改动9] 再调度惩罚
    C_red = lambda_red * gp.quicksum(e_up[t] + e_dn[t] for t in T_set)

    # 总目标
    obj = Pi_DA + Pi_RT + Pi_FR + Pi_comp - C_gen - C_start - C_NL_total - C_red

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
                "爬坡、软出清或开停机约束相互冲突。"
            )
        raise RuntimeError(f"未找到最优解，Gurobi 状态码: {model.status}")

    pi_DA_arr = np.asarray(pi_DA, dtype=float)
    pi_RT_arr = np.asarray(pi_RT, dtype=float)
    pi_RT_safe_arr = np.asarray(pi_RT_safe, dtype=float)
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
    c_e_val = np.array([[c_E[s, m].X for m in M_set] for s in S_set])
    p_min_s_val = np.array([P_min_s[s] for s in S_set])
    p_min_opt_s_val = np.array([P_min_opt_s[s] for s in S_set])
    p_max_s_val = np.array([P_max_s[s] for s in S_set])
    x_val = np.array([int(round(x[s].X)) for s in S_set])
    r_up_val = np.array([r_up[s].X for s in S_set])
    r_dn_val = np.array([r_dn[s].X for s in S_set])
    p_seg_val = np.array([[p_seg[t, m].X for m in M_set] for t in T_set])
    g_clear_val = np.array([[g_clear[t, m].X for m in M_set] for t in T_set])
    q_over_val = np.array([Q_over[t].X for t in T_set])
    q_under_val = np.array([Q_under[t].X for t in T_set])

    pi_da_hourly = pi_DA_arr * p_val * delta_t
    pi_rt_hourly = alpha_RT * pi_RT_safe_arr * (p_rt_val - p_val) * delta_t

    cap_up_val = 1.2 * P_base
    floor_dn_val = 0.85 * P_base
    pi_comp_hourly = np.zeros(T)
    r_comp_up_val = np.zeros(T)
    r_comp_dn_val = np.zeros(T)
    c_marginal_val = np.array([c_marginal[t].X for t in T_set])

    for t in T_set:
        cm = float(c_marginal_val[t])
        cap_up = min(cm, cap_up_val)
        floor_dn = max(cm, floor_dn_val)
        comp_up_spread = max(0.0, cap_up - pi_RT_arr[t])
        comp_dn_spread = max(0.0, pi_RT_arr[t] - floor_dn)
        r_comp_up_val[t] = q_over_val[t] * comp_up_spread
        r_comp_dn_val[t] = q_under_val[t] * comp_dn_spread
        pi_comp_hourly[t] = alpha_comp * (r_comp_up_val[t] + r_comp_dn_val[t])

    c_gen_hourly = np.array(
        [
            (
                MC[0] * p_min_opt_s_val[s_of_t[t]] * u_val[t]
                + sum(MC[m] * p_seg_val[t, m] for m in M_set)
            )
            * delta_t
            for t in T_set
        ]
    )
    c_red_hourly = lambda_red * (e_up_val + e_dn_val)

    pi_da_total = float(Pi_DA.getValue())
    pi_rt_total = float(Pi_RT.getValue())
    pi_fr_total = float(Pi_FR.getValue())
    pi_comp_total = float(np.sum(pi_comp_hourly))
    c_gen_total = float(C_gen.getValue())
    c_start_total = float(C_start.getValue())
    c_nl_total = float(C_NL_total.getValue())
    c_red_total = float(C_red.getValue())
    obj_value = (
        pi_da_total + pi_rt_total + pi_fr_total + pi_comp_total
        - c_gen_total - c_start_total - c_nl_total - c_red_total
    )

    s_labels = ["00-06", "06-12", "12-16", "16-21", "21-24"]
    fm_period_results = []
    for s in S_set:
        fm_period_results.append(
            {
                "s": s,
                "period_label": s_labels[s],
                "P_min": p_min_s_val[s],
                "P_min_opt": p_min_opt_s_val[s],
                "P_max": p_max_s_val[s],
                "x": x_val[s],
                "r_up": r_up_val[s],
                "r_dn": r_dn_val[s],
                "f_FR": f_FR_arr[s],
                "D_R": d_r_arr[s],
                "K_s": k_s_arr[s],
                "c_E": c_e_val[s].tolist(),
                "Pi_FR": float(x_val[s] * f_FR_arr[s] * d_r_arr[s] * k_s_arr[s]),
            }
        )

    hourly_results = []
    for t in T_set:
        s = s_of_t[t]
        hourly_results.append(
            {
                "h": t,
                "u": u_val[t],
                "v": v_val[t],
                "w": w_onoff_val[t],
                "p": p_val[t],
                "p_rt": p_rt_val[t],
                "e_up": e_up_val[t],
                "e_dn": e_dn_val[t],
                "pi_DA": pi_DA_arr[t],
                "pi_RT": pi_RT_arr[t],
                "pi_RT_safe": pi_RT_safe_arr[t],
                "p_RT_hat": p_RT_hat_arr[t],
                "Delta_RT": float(Delta_RT[t]),
                "Q_over": q_over_val[t],
                "Q_under": q_under_val[t],
                "R_comp_up": alpha_comp * r_comp_up_val[t],
                "R_comp_dn": alpha_comp * r_comp_dn_val[t],
                "Pi_DA": pi_da_hourly[t],
                "Pi_RT": pi_rt_hourly[t],
                "Pi_comp": pi_comp_hourly[t],
                "C_gen": c_gen_hourly[t],
                "C_red": c_red_hourly[t],
                "fm_period": s,
                "c_marginal": c_marginal_val[t],
                "segments": [
                    {
                        "segment_index": m + 1,
                        "bid_quantity": w_val[m],
                        "segment_lb": float(p_seg_lb[m]),
                        "segment_ub": float(p_seg_ub[m]),
                        "bid_price": c_e_val[s, m],
                        "soft_clear_ratio": g_clear_val[t, m],
                        "cleared_quantity": p_seg_val[t, m],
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
        "e_up": e_up_val,
        "e_dn": e_dn_val,
        "c_E": c_e_val,
        "W": w_val,
        "R_range": r_range_val,
        "P_min_s": p_min_s_val,
        "P_min_opt_s": p_min_opt_s_val,
        "P_max_s": p_max_s_val,
        "x": x_val,
        "r_up": r_up_val,
        "r_dn": r_dn_val,
        "p_seg": p_seg_val,
        "g_clear": g_clear_val,
        "pi_DA": pi_DA_arr,
        "pi_RT": pi_RT_arr,
        "pi_RT_safe": pi_RT_safe_arr,
        "p_RT_hat": p_RT_hat_arr,
        "hourly_results": hourly_results,
        "fm_period_results": fm_period_results,
        "revenue_breakdown": {
            "Pi_DA": pi_da_total,
            "Pi_RT": pi_rt_total,
            "Pi_FR": pi_fr_total,
            "Pi_comp": pi_comp_total,
            "C_gen": c_gen_total,
            "C_start": c_start_total,
            "C_NL_total": c_nl_total,
            "C_red": c_red_total,
        },
    }
    return results