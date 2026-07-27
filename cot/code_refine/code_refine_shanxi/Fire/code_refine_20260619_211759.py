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

    # [改动1] 新增改进策略中的修正与鲁棒参数
    MBE_pRT = float(params.get("MBE_pRT", 0.0))
    alpha_pRT = float(params.get("alpha_pRT", 0.0))
    MBE_piRT = float(params.get("MBE_piRT", 0.0))
    alpha_piRT = float(params.get("alpha_piRT", 0.0))
    Delta_DA = float(params.get("Delta_DA", params.get("epsilon", 0.01)))
    mu_bar = float(params.get("mu_bar", c_E_max))
    Delta_c_max = float(params.get("Delta_c_max", c_E_max))
    epsilon_comp = float(params.get("epsilon_comp", 1e-6))

    # 市场预测参数
    pi_DA = params['pi_DA']         # 长度 24
    pi_RT = params['pi_RT']         # 长度 24
    p_RT_hat = params['p_RT_hat']   # 长度 24
    f_FR = params['f_FR']           # 长度 5
    D_R = params['D_R']             # 长度 5
    K_s_param = params['K_s']       # 长度 5

    # [改动1] 构造修正后的实时出力与保守实时价格
    p_RT_tilde = np.asarray(p_RT_hat, dtype=float) - MBE_pRT
    p_RT_use = (1.0 - alpha_pRT) * p_RT_tilde
    p_RT_use = np.maximum(p_RT_use, 0.0)

    pi_RT_tilde = np.asarray(pi_RT, dtype=float) - MBE_piRT
    pi_RT_up_safe = (1.0 + alpha_piRT) * pi_RT_tilde
    pi_RT_dn_safe = (1.0 - alpha_piRT) * pi_RT_tilde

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

    # =========================================================================
    # 第二部分：创建模型与定义变量
    # =========================================================================

    model = gp.Model("JointBidding")
    model.setParam('MIPGap', MIPGap)
    model.setParam('TimeLimit', TimeLimit)
    model.setParam("OutputFlag", 0)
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
    # [改动2] 将原 delta 边际段逻辑替换为 z_full / z_rej 三态软化出清
    z_full = model.addVars(T, M, vtype=GRB.BINARY, name="z_full")
    z_rej = model.addVars(T, M, vtype=GRB.BINARY, name="z_rej")

    # --- 中间变量：各段中标出力 ---
    p_seg = model.addVars(T, M, lb=0.0, vtype=GRB.CONTINUOUS, name="p_seg")

    # --- 中间变量：总出力 ---
    p = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="p")

    # --- 实时实际上网出力 ---
    p_rt = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="p_rt")

    # --- 调频量价补偿辅助变量 ---
    Q_over = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="Q_over")
    Q_under = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="Q_under")

    # [改动2] 补偿参考价由中标出力加权报价定义
    c_bar = model.addVars(T, lb=0.0, ub=c_E_max, vtype=GRB.CONTINUOUS, name="c_bar")
    weighted_bid_value = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="weighted_bid_value")

    comp_up_spread = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="comp_up_spread")
    comp_dn_spread = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="comp_dn_spread")

    c_cap_up = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="c_cap_up")
    c_floor_dn = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="c_floor_dn")

    R_comp_up = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="R_comp_up")
    R_comp_dn = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="R_comp_dn")

    model.update()

    # =========================================================================
    # 第三部分：定义约束
    # =========================================================================

    # ----- 2.1 机组启停逻辑 -----

    for t in T_set:
        u_prev = u0 if t == 0 else u[t - 1]
        model.addConstr(v[t] - w[t] == u[t] - u_prev, name=f"C1_startup_shutdown_{t}")

    for t in T_set:
        model.addConstr(v[t] + w[t] <= 1, name=f"C2_mutex_{t}")

    # ----- 2.2 最小开停机时间 -----

    for t in T_set:
        end = min(t + UT - 1, T - 1)
        model.addConstr(
            gp.quicksum(u[tau] for tau in range(t, end + 1)) >= UT * v[t],
            name=f"C3_min_up_{t}"
        )

    for t in T_set:
        end = min(t + DT - 1, T - 1)
        model.addConstr(
            gp.quicksum(1 - u[tau] for tau in range(t, end + 1)) >= DT * w[t],
            name=f"C4_min_down_{t}"
        )

    if T_on_init < UT:
        forced_on = UT - T_on_init
        for t in range(min(forced_on, T)):
            model.addConstr(u[t] == 1, name=f"C5_init_forced_on_{t}")

    # ----- 2.3 出力上下限 -----

    for t in T_set:
        s = s_of_t[t]
        model.addConstr(p[t] >= P_min_s[s] * u[t], name=f"C6_p_lb_{t}")
        model.addConstr(p[t] <= P_max_s[s] * u[t], name=f"C6_p_ub_{t}")

    # ----- 2.4 爬坡约束 -----

    for t in T_set:
        s = s_of_t[t]
        u_prev = u0 if t == 0 else u[t - 1]
        p_prev = params.get('p_init', 0.5 * P_rated) if t == 0 else p[t - 1]
        model.addConstr(
            p[t] - p_prev <= RU * u_prev + P_min_s[s] * v[t],
            name=f"C9_ramp_up_{t}"
        )

    for t in T_set:
        s = s_of_t[t]
        p_prev = params.get('p_init', 0.5 * P_rated) if t == 0 else p[t - 1]
        model.addConstr(
            p_prev - p[t] <= RD * u[t] + P_min_s[s] * w[t],
            name=f"C10_ramp_down_{t}"
        )

    # ----- 2.5 报价曲线约束 -----

    for m in range(M - 1):
        model.addConstr(c_E[m] <= c_E[m + 1], name=f"C11_monotone_{m}")

    # [改动3] 新增成本锚定约束 MC_m <= c_m^E <= MC_m + mu_bar
    for m in M_set:
        model.addConstr(c_E[m] >= MC[m], name=f"C11b_cost_anchor_lb_{m}")
        model.addConstr(c_E[m] <= min(c_E_max, MC[m] + mu_bar), name=f"C11c_cost_anchor_ub_{m}")

    # [改动3] 新增相邻段最大价差约束
    for m in range(M - 1):
        model.addConstr(c_E[m + 1] - c_E[m] >= 0, name=f"C11d_adj_diff_lb_{m}")
        model.addConstr(c_E[m + 1] - c_E[m] <= Delta_c_max, name=f"C11e_adj_diff_ub_{m}")

    # ----- 2.6 日前软化出清逻辑 -----

    # [改动4] 三态状态互斥
    for t in T_set:
        for m in M_set:
            model.addConstr(z_full[t, m] + z_rej[t, m] <= 1, name=f"C13_state_mutex_{t}_{m}")

    # [改动4] 全中标触发 / 不中标触发
    for t in T_set:
        for m in M_set:
            model.addConstr(
                pi_DA[t] - c_E[m] >= Delta_DA - c_E_max * (1 - z_full[t, m]),
                name=f"C13_full_trigger_{t}_{m}"
            )
            model.addConstr(
                c_E[m] - pi_DA[t] >= Delta_DA - c_E_max * (1 - z_rej[t, m]),
                name=f"C13_rej_trigger_{t}_{m}"
            )

    # [改动4] 分段中标量范围 / 全中标 / 不中标
    for t in T_set:
        for m in M_set:
            model.addConstr(p_seg[t, m] <= W_seg[m] * u[t], name=f"C15_p_ub_u_{t}_{m}")
            model.addConstr(p_seg[t, m] >= W_seg[m] * (z_full[t, m] + u[t] - 1), name=f"C15_p_lb_{t}_{m}")
            model.addConstr(p_seg[t, m] <= W_seg[m] * (1 - z_rej[t, m]) * u[t], name=f"C15_p_ub_rej_{t}_{m}")

    # [改动4] 分段顺序一致性 p_{m+1}/W_{m+1} <= p_m/W_m
    for t in T_set:
        for m in range(M - 1):
            model.addConstr(
                W_seg[m] * p_seg[t, m + 1] <= W_seg[m + 1] * p_seg[t, m],
                name=f"C16_order_soft_{t}_{m}"
            )

    for t in T_set:
        s = s_of_t[t]
        model.addConstr(
            p[t] == P_min_s[s] * u[t] + gp.quicksum(p_seg[t, m] for m in M_set),
            name=f"C17_total_output_{t}"
        )

    # ----- 2.6b 实时实际上网出力 -----
    # [改动5] p_rt[t] = p_RT_use[t] * u[t]
    for t in T_set:
        model.addConstr(p_rt[t] == float(p_RT_use[t]) * u[t], name=f"C17b_p_rt_bind_{t}")

    # ----- 2.7 调频市场约束 -----

    for s in S_set:
        model.addConstr(
            r_up[s] + r_dn[s] <= (P_max_s[s] - P_min_s[s]) * x[s],
            name=f"C18_fr_cap_{s}"
        )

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

    for s in S_set:
        model.addConstr(
            P_max_s[s] - P_min_s[s] - r_up[s] - r_dn[s] >= 0.35 * P_rated * x[s],
            name=f"C20_peak_shaving_{s}"
        )

    for s in S_set:
        for t in T_s[s]:
            model.addConstr(x[s] <= u[t], name=f"C21_fr_online_{s}_{t}")

    # ----- 实时偏差电量定义 -----
    # [改动5] 按改进策略仅保留 max 正部定义，不再使用符号二元变量强制互斥
    for t in T_set:
        model.addConstr(Q_over[t] >= (p_rt[t] - p[t]) * delta_t, name=f"Q_over_lb_{t}")
        model.addConstr(Q_under[t] >= (p[t] - p_rt[t]) * delta_t, name=f"Q_under_lb_{t}")

    # ----- 补偿参考价定义 -----
    # [改动6] c_bar * (sum p_seg + epsilon_comp) = sum(c_E * p_seg)
    phi_weighted = model.addVars(T, M, lb=0.0, ub=c_E_max * max(W_seg), vtype=GRB.CONTINUOUS, name="phi_weighted")
    model.update()

    for t in T_set:
        for m in M_set:
            # McCormick 线性化 phi_weighted = c_E[m] * p_seg[t,m], 其中 0<=c_E<=c_E_max, 0<=p_seg<=W_seg[m]
            model.addConstr(phi_weighted[t, m] >= 0.0, name=f"phi_weighted_lb0_{t}_{m}")
            model.addConstr(phi_weighted[t, m] >= c_E_max * p_seg[t, m] + W_seg[m] * c_E[m] - c_E_max * W_seg[m],
                            name=f"phi_weighted_lb1_{t}_{m}")
            model.addConstr(phi_weighted[t, m] <= c_E_max * p_seg[t, m], name=f"phi_weighted_ub1_{t}_{m}")
            model.addConstr(phi_weighted[t, m] <= W_seg[m] * c_E[m], name=f"phi_weighted_ub2_{t}_{m}")

    for t in T_set:
        model.addConstr(
            weighted_bid_value[t] == gp.quicksum(phi_weighted[t, m] for m in M_set),
            name=f"weighted_bid_value_def_{t}"
        )
        model.addQConstr(
            c_bar[t] * (gp.quicksum(p_seg[t, m] for m in M_set) + epsilon_comp) == weighted_bid_value[t],
            name=f"c_bar_def_{t}"
        )

    # ----- min / max 参考价辅助 -----
    cap_up_val = 1.2 * P_base
    floor_dn_val = 0.85 * P_base

    y_up = model.addVars(T, vtype=GRB.BINARY, name="y_up")
    y_dn = model.addVars(T, vtype=GRB.BINARY, name="y_dn")
    model.update()

    for t in T_set:
        # [改动7] min(c_bar, 1.2*P_base)
        model.addConstr(c_cap_up[t] <= c_bar[t], name=f"c_cap_up_a_{t}")
        model.addConstr(c_cap_up[t] <= cap_up_val, name=f"c_cap_up_b_{t}")
        model.addConstr(c_bar[t] - cap_up_val <= BigM * (1 - y_up[t]), name=f"y_up_a_{t}")
        model.addConstr(cap_up_val - c_bar[t] <= BigM * y_up[t], name=f"y_up_b_{t}")
        model.addConstr(c_cap_up[t] >= c_bar[t] - BigM * (1 - y_up[t]), name=f"c_cap_up_c_{t}")
        model.addConstr(c_cap_up[t] >= cap_up_val - BigM * y_up[t], name=f"c_cap_up_d_{t}")

        # [改动7] max(c_bar, 0.85*P_base)
        model.addConstr(c_floor_dn[t] >= c_bar[t], name=f"c_floor_dn_a_{t}")
        model.addConstr(c_floor_dn[t] >= floor_dn_val, name=f"c_floor_dn_b_{t}")
        model.addConstr(c_bar[t] - floor_dn_val <= BigM * (1 - y_dn[t]), name=f"y_dn_a_{t}")
        model.addConstr(floor_dn_val - c_bar[t] <= BigM * y_dn[t], name=f"y_dn_b_{t}")
        model.addConstr(c_floor_dn[t] <= c_bar[t] + BigM * y_dn[t], name=f"c_floor_dn_c_{t}")
        model.addConstr(c_floor_dn[t] <= floor_dn_val + BigM * (1 - y_dn[t]), name=f"c_floor_dn_d_{t}")

    spread_big_m = max(BigM, float(np.max(pi_RT_up_safe) - np.min(pi_RT_dn_safe) + cap_up_val))
    w_comp_up = model.addVars(T, vtype=GRB.BINARY, name="w_comp_up")
    w_comp_dn = model.addVars(T, vtype=GRB.BINARY, name="w_comp_dn")
    model.update()

    for t in T_set:
        # [改动7] 上下调补偿价差使用保守实时价格
        up_margin = c_cap_up[t] - float(pi_RT_up_safe[t])
        dn_margin = float(pi_RT_dn_safe[t]) - c_floor_dn[t]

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

    Pi_DA = gp.quicksum(pi_DA[t] * p[t] * delta_t for t in T_set)

    # [改动8] 实时偏差结算收益使用修正后的实时价格
    Pi_RT = gp.quicksum(
        float(pi_RT_tilde[t]) * (p_rt[t] - p[t]) * delta_t for t in T_set
    )

    Pi_FR = gp.quicksum(
        x[s] * f_FR[s] * D_R[s] * K_s_param[s] for s in S_set
    )

    Pi_comp = gp.quicksum(R_comp_up[t] + R_comp_dn[t] for t in T_set)

    # [改动8] 发电燃料成本按 MC1*P_min*u + Σ MC_m*p_seg 计
    C_gen = gp.quicksum(
        (
            MC[0] * P_min_s[s_of_t[t]] * u[t]
            + gp.quicksum(MC[m] * p_seg[t, m] for m in M_set)
        ) * delta_t
        for t in T_set
    )

    C_start = C_SU * gp.quicksum(v[t] for t in T_set)

    C_NL_total = C_NL * gp.quicksum(u[t] for t in T_set)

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
                "爬坡或开停机约束相互冲突。"
            )
        raise RuntimeError(f"未找到最优解，Gurobi 状态码: {model.status}")

    pi_DA_arr = np.asarray(pi_DA, dtype=float)
    pi_RT_arr = np.asarray(pi_RT, dtype=float)
    pi_RT_tilde_arr = np.asarray(pi_RT_tilde, dtype=float)
    pi_RT_up_safe_arr = np.asarray(pi_RT_up_safe, dtype=float)
    pi_RT_dn_safe_arr = np.asarray(pi_RT_dn_safe, dtype=float)
    p_RT_hat_arr = np.asarray(p_RT_hat, dtype=float)
    p_RT_use_arr = np.asarray(p_RT_use, dtype=float)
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
    c_e_val = np.array([c_E[m].X for m in M_set])
    p_min_s_val = np.array([P_min_s[s] for s in S_set])
    p_max_s_val = np.array([P_max_s[s] for s in S_set])
    x_val = np.array([int(round(x[s].X)) for s in S_set])
    r_up_val = np.array([r_up[s].X for s in S_set])
    r_dn_val = np.array([r_dn[s].X for s in S_set])
    p_seg_val = np.array([[p_seg[t, m].X for m in M_set] for t in T_set])
    z_full_val = np.array([[int(round(z_full[t, m].X)) for m in M_set] for t in T_set])
    z_rej_val = np.array([[int(round(z_rej[t, m].X)) for m in M_set] for t in T_set])
    q_over_val = np.array([Q_over[t].X for t in T_set])
    q_under_val = np.array([Q_under[t].X for t in T_set])
    c_bar_val = np.array([c_bar[t].X for t in T_set])

    pi_da_hourly = pi_DA_arr * p_val * delta_t
    pi_rt_hourly = pi_RT_tilde_arr * (p_rt_val - p_val) * delta_t

    cap_up_val = 1.2 * P_base
    floor_dn_val = 0.85 * P_base
    pi_comp_hourly = np.zeros(T)
    r_comp_up_val = np.zeros(T)
    r_comp_dn_val = np.zeros(T)
    for t in T_set:
        cap_up = min(c_bar_val[t], cap_up_val)
        floor_dn = max(c_bar_val[t], floor_dn_val)
        comp_up_spread_val = max(0.0, cap_up - pi_RT_up_safe_arr[t])
        comp_dn_spread_val = max(0.0, pi_RT_dn_safe_arr[t] - floor_dn)
        r_comp_up_val[t] = q_over_val[t] * comp_up_spread_val
        r_comp_dn_val[t] = q_under_val[t] * comp_dn_spread_val
        pi_comp_hourly[t] = r_comp_up_val[t] + r_comp_dn_val[t]

    c_gen_hourly = np.array(
        [
            (
                MC[0] * p_min_s_val[s_of_t[t]] * u_val[t]
                + np.sum(MC * p_seg_val[t])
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
                "p_rt": p_rt_val[t],
                "p_RT_use": p_RT_use_arr[t],  # [改动9] 输出修正后的实时出力使用值
                "pi_DA": pi_DA_arr[t],
                "pi_RT": pi_RT_arr[t],
                "pi_RT_tilde": pi_RT_tilde_arr[t],  # [改动9]
                "pi_RT_up_safe": pi_RT_up_safe_arr[t],  # [改动9]
                "pi_RT_dn_safe": pi_RT_dn_safe_arr[t],  # [改动9]
                "p_RT_hat": p_RT_hat_arr[t],
                "Q_over": q_over_val[t],
                "Q_under": q_under_val[t],
                "c_bar": c_bar_val[t],  # [改动9]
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
                        "is_full": z_full_val[t, m],   # [改动9]
                        "is_rejected": z_rej_val[t, m],  # [改动9]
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
        "p_RT_use": p_RT_use_arr,  # [改动9]
        "c_E": c_e_val,
        "W": w_val,
        "R_range": r_range_val,
        "P_min_s": p_min_s_val,
        "P_max_s": p_max_s_val,
        "x": x_val,
        "r_up": r_up_val,
        "r_dn": r_dn_val,
        "p_seg": p_seg_val,
        "z_full": z_full_val,  # [改动9]
        "z_rej": z_rej_val,    # [改动9]
        "c_bar": c_bar_val,    # [改动9]
        "pi_DA": pi_DA_arr,
        "pi_RT": pi_RT_arr,
        "pi_RT_tilde": pi_RT_tilde_arr,      # [改动9]
        "pi_RT_up_safe": pi_RT_up_safe_arr,  # [改动9]
        "pi_RT_dn_safe": pi_RT_dn_safe_arr,  # [改动9]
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
        },
    }
    return results