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
    """

    # =========================================================================
    # 第一部分：数据预处理
    # =========================================================================

    # 集合定义
    T = 24
    S = 5
    M = params['M']
    T_set = range(T)
    S_set = range(S)
    M_set = range(M)

    # 调频时段到现货时段的映射
    T_s = {
        0: list(range(0, 6)),
        1: list(range(6, 12)),
        2: list(range(12, 16)),
        3: list(range(16, 21)),
        4: list(range(21, 24)),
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
    delta_t = 1.0

    # 爬坡量 (MW/h)
    RU = rho_up * P_rated * 60
    RD = rho_dn * P_rated * 60

    # 固定成本参数
    C_SU = params['C_SU']
    C_NL = params['C_NL']
    MC = np.asarray(params["MC"], dtype=float)
    P_base = params["P_base"]

    if len(MC) != M:
        raise ValueError("MC 的长度必须等于 M。")

    c_E_max = params.get("c_E_max", 1500.0)

    # 市场预测参数
    pi_DA_raw = np.asarray(params['pi_DA'], dtype=float)
    pi_RT_raw = np.asarray(params['pi_RT'], dtype=float)
    p_RT_hat_raw = np.asarray(params['p_RT_hat'], dtype=float)
    f_FR = params['f_FR']
    D_R = params['D_R']
    K_s_param = params['K_s']

    # [改动1] 新增偏差修正、安全边际、再调度惩罚、平滑惩罚、极小正数参数
    b_DA = float(params.get("b_DA", 0.0))
    b_RT = float(params.get("b_RT", 0.0))
    b_p = float(params.get("b_p", 0.0))
    q_DA = float(params.get("q_DA", 0.0))
    kappa_DA = float(params.get("kappa_DA", 0.0))
    r_flex_down = float(params.get("r_flex_down", 0.0))
    eta_RD = float(params.get("eta_RD", 0.0))
    lambda_redis = float(params.get("lambda_redis", 0.0))
    delta_c_min = float(params.get("delta_c_min", 0.0))
    lambda_smooth = float(params.get("lambda_smooth", 0.0))
    epsilon_p = float(params.get("epsilon_p", 1e-6))
    MC_redis = float(params.get("MC_redis", float(np.mean(MC)) if len(MC) > 0 else 0.0))

    if epsilon_p <= 0:
        raise ValueError("epsilon_p 必须为正。")

    # [改动2] 构造校正后价格/出力与鲁棒日前价格
    pi_DA_adj = pi_DA_raw - b_DA - q_DA
    pi_RT_adj = pi_RT_raw - b_RT
    p_RT_hat_adj = np.maximum(p_RT_hat_raw - b_p, 0.0)  # 仅作为输出参考，不进入硬约束
    pi_DA_robust = pi_DA_adj - kappa_DA

    # 运行参数申报参数
    P_min_s = np.asarray(params.get("P_min_s", [0.30 * P_rated] * S), dtype=float)
    P_max_s = np.asarray(params.get("P_max_s", [P_rated] * S), dtype=float)

    if len(P_min_s) != S or len(P_max_s) != S:
        raise ValueError("P_min_s 和 P_max_s 的长度必须等于 5。")
    if np.any(P_min_s < 0) or np.any(P_max_s <= P_min_s):
        raise ValueError("P_min_s 必须非负，且 P_max_s 必须大于 P_min_s。")

    # [改动3] 计划层有效最小出力
    P_min_plan_s = P_min_s + r_flex_down
    if np.any(P_min_plan_s > P_max_s):
        raise ValueError("存在时段 P_min_s + r_flex_down > P_max_s，计划层下界不可行。")

    P_min_s = P_min_s.tolist()
    P_max_s = P_max_s.tolist()
    P_min_plan_s = P_min_plan_s.tolist()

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

    # [改动1] 调频补偿PWL折点参数
    Q_up_breakpoints = params.get("Q_up_breakpoints", None)
    Q_dn_breakpoints = params.get("Q_dn_breakpoints", None)
    if Q_up_breakpoints is None:
        default_bp = [0.0, 0.5 * P_rated * delta_t, 1.0 * P_rated * delta_t]
        Q_up_breakpoints = [default_bp[:] for _ in T_set]
    if Q_dn_breakpoints is None:
        default_bp = [0.0, 0.5 * P_rated * delta_t, 1.0 * P_rated * delta_t]
        Q_dn_breakpoints = [default_bp[:] for _ in T_set]

    if len(Q_up_breakpoints) != T or len(Q_dn_breakpoints) != T:
        raise ValueError("Q_up_breakpoints 和 Q_dn_breakpoints 的长度必须等于 24。")

    Q_up_breakpoints = [list(map(float, bp)) for bp in Q_up_breakpoints]
    Q_dn_breakpoints = [list(map(float, bp)) for bp in Q_dn_breakpoints]

    L_up = len(Q_up_breakpoints[0]) - 1
    L_dn = len(Q_dn_breakpoints[0]) - 1
    if L_up < 1 or L_dn < 1:
        raise ValueError("PWL折点至少需要包含两个点。")
    for t in T_set:
        if len(Q_up_breakpoints[t]) != L_up + 1:
            raise ValueError("所有时段的 Q_up_breakpoints 折点数必须一致。")
        if len(Q_dn_breakpoints[t]) != L_dn + 1:
            raise ValueError("所有时段的 Q_dn_breakpoints 折点数必须一致。")
        if abs(Q_up_breakpoints[t][0]) > 1e-9 or abs(Q_dn_breakpoints[t][0]) > 1e-9:
            raise ValueError("PWL折点首点必须为0。")
        if any(Q_up_breakpoints[t][i] >= Q_up_breakpoints[t][i + 1] for i in range(L_up)):
            raise ValueError("Q_up_breakpoints 必须严格递增。")
        if any(Q_dn_breakpoints[t][i] >= Q_dn_breakpoints[t][i + 1] for i in range(L_dn)):
            raise ValueError("Q_dn_breakpoints 必须严格递增。")

    # 初始状态
    u0 = params.get('u0', 1)
    T_on_init = params.get('T_on_init', UT)

    # 求解参数
    epsilon = params.get('epsilon', 0.01)
    MIPGap = params.get('MIPGap', 0.01)
    TimeLimit = params.get('TimeLimit', 3600)

    # [改动3] 安全下降爬坡
    RD_safe = max(RD - eta_RD, 0.0)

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
    u = model.addVars(T, vtype=GRB.BINARY, name="u")
    v = model.addVars(T, vtype=GRB.BINARY, name="v")
    w = model.addVars(T, vtype=GRB.BINARY, name="w")

    # --- 报价决策变量 ---
    c_E = model.addVars(M, lb=0.0, ub=c_E_max, vtype=GRB.CONTINUOUS, name="c_E")

    # [改动4] 新增报价曲线增量与平滑变量
    d = model.addVars(max(M - 1, 0), lb=0.0, vtype=GRB.CONTINUOUS, name="d")
    h = model.addVars(max(M - 2, 0), lb=0.0, vtype=GRB.CONTINUOUS, name="h")

    # --- 调频决策变量 ---
    x = model.addVars(S, vtype=GRB.BINARY, name="x")
    r_up = model.addVars(S, lb=0.0, vtype=GRB.CONTINUOUS, name="r_up")
    r_dn = model.addVars(S, lb=0.0, vtype=GRB.CONTINUOUS, name="r_dn")

    # --- 中间变量：出清逻辑 ---
    z = model.addVars(T, M, vtype=GRB.BINARY, name="z")
    delta = model.addVars(T, M, vtype=GRB.BINARY, name="delta")

    # --- 中间变量：各段中标出力 ---
    p_seg = model.addVars(T, M, lb=0.0, vtype=GRB.CONTINUOUS, name="p_seg")

    # --- 中间变量：总出力 ---
    p = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="p")

    # [改动6][改动7] 实时出力与再调度变量
    p_rt = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="p_rt")
    dp_up = model.addVars(T, lb=0.0, ub=RU, vtype=GRB.CONTINUOUS, name="dp_up")
    dp_dn = model.addVars(T, lb=0.0, ub=RD, vtype=GRB.CONTINUOUS, name="dp_dn")

    # --- 调频量价补偿辅助变量 ---
    Q_over = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="Q_over")
    Q_under = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="Q_under")

    # [改动9] 平均报价与补偿价差近似变量
    c_avg = model.addVars(T, lb=0.0, ub=c_E_max, vtype=GRB.CONTINUOUS, name="c_avg")
    psi_up = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="psi_up")
    psi_dn = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="psi_dn")

    # [改动9] PWL凸组合变量
    alpha_up = model.addVars(T, L_up + 1, lb=0.0, vtype=GRB.CONTINUOUS, name="alpha_up")
    alpha_dn = model.addVars(T, L_dn + 1, lb=0.0, vtype=GRB.CONTINUOUS, name="alpha_dn")

    # 补偿收益辅助变量
    R_comp_up = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="R_comp_up")
    R_comp_dn = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="R_comp_dn")

    # [改动9] 平均报价双线性辅助
    avg_price_num = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="avg_price_num")
    phi_avg = model.addVars(T, M, lb=0.0, ub=c_E_max * R_range, vtype=GRB.CONTINUOUS, name="phi_avg")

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
        # [改动3] 日前计划下界改为 P_min_plan_s
        model.addConstr(p[t] >= P_min_plan_s[s] * u[t], name=f"C6_p_lb_{t}")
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
        # [改动3] 下降坡改为 RD_safe
        model.addConstr(
            p_prev - p[t] <= RD_safe * u[t] + P_min_s[s] * w[t],
            name=f"C10_ramp_down_{t}"
        )

    # ----- 2.5 报价曲线约束 -----
    for m in range(M - 1):
        # [改动4] 相邻报价段最小价差
        model.addConstr(c_E[m + 1] - c_E[m] >= delta_c_min, name=f"C11_min_gap_{m}")
        model.addConstr(d[m] == c_E[m + 1] - c_E[m], name=f"C11_d_def_{m}")

    for m in range(M - 2):
        # [改动4] 报价曲线平滑绝对值上界
        model.addConstr(h[m] >= d[m + 1] - d[m], name=f"C11_h_pos_{m}")
        model.addConstr(h[m] >= -(d[m + 1] - d[m]), name=f"C11_h_neg_{m}")

    # ----- 2.6 出清逻辑约束 -----
    for t in T_set:
        for m in M_set:
            # [改动5] 使用鲁棒日前价格 pi_DA_robust
            model.addConstr(
                pi_DA_robust[t] - c_E[m] <= BigM * z[t, m],
                name=f"C13a_clear_{t}_{m}"
            )
            model.addConstr(
                pi_DA_robust[t] - c_E[m] >= epsilon - (BigM - epsilon) * (1 - z[t, m]),
                name=f"C13b_clear_{t}_{m}"
            )

    # ----- 2.8 边际段判定 -----
    for t in T_set:
        for m in M_set:
            model.addConstr(delta[t, m] <= 1 - z[t, m], name=f"C14a_marginal_{t}_{m}")
        model.addConstr(
            gp.quicksum(delta[t, m] for m in M_set) <= 1,
            name=f"C14b_marginal_unique_{t}"
        )

    # ----- 2.9 各段中标出力与顺序约束 -----
    for t in T_set:
        for m in M_set:
            model.addConstr(p_seg[t, m] >= W_seg[m] * (z[t, m] + u[t] - 1), name=f"C15_p_lb_{t}_{m}")
            model.addConstr(p_seg[t, m] <= W_seg[m] * (z[t, m] + delta[t, m]), name=f"C15_p_ub_clear_{t}_{m}")
            model.addConstr(p_seg[t, m] <= W_seg[m] * u[t], name=f"C15_p_ub_u_{t}_{m}")

    for t in T_set:
        for m in range(M - 1):
            model.addConstr(
                z[t, m + 1] + delta[t, m + 1] <= z[t, m],
                name=f"C16_order_{t}_{m}"
            )

    for t in T_set:
        s = s_of_t[t]
        model.addConstr(
            p[t] == P_min_s[s] * u[t] + gp.quicksum(p_seg[t, m] for m in M_set),
            name=f"C17_total_output_{t}"
        )

    # ----- 2.10 实时出力与再调度约束 -----
    for t in T_set:
        s = s_of_t[t]
        # [改动6][改动7] p_rt = p + dp_up - dp_dn
        model.addConstr(
            p_rt[t] == p[t] + dp_up[t] - dp_dn[t],
            name=f"C17b_p_rt_balance_{t}"
        )
        model.addConstr(
            p_rt[t] >= P_min_s[s] * u[t],
            name=f"C17b_p_rt_lb_{t}"
        )
        model.addConstr(
            p_rt[t] <= P_max_s[s] * u[t],
            name=f"C17b_p_rt_ub_{t}"
        )

    # ----- 2.11 调频市场约束 -----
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
        # [改动8] 下界加入 r_flex_down
        model.addConstr(
            p[t] >= (P_min_s[s] + r_dn[s] + r_flex_down) * u[t],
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

    # ----- 2.12 调频补偿近似约束 -----

    # 2.12.1 超发/欠发定义
    for t in T_set:
        model.addConstr(Q_over[t] >= (p_rt[t] - p[t]) * delta_t, name=f"Q_over_lb_{t}")
        model.addConstr(Q_under[t] >= (p[t] - p_rt[t]) * delta_t, name=f"Q_under_lb_{t}")

    # 2.12.2 平均报价近似
    # avg_price_num_t = sum_m c_m * p_seg_t_m
    for t in T_set:
        for m in M_set:
            model.addQConstr(
                phi_avg[t, m] == c_E[m] * p_seg[t, m],
                name=f"phi_avg_def_{t}_{m}"
            )
        model.addConstr(
            avg_price_num[t] == gp.quicksum(phi_avg[t, m] for m in M_set),
            name=f"avg_price_num_def_{t}"
        )
        # [改动9] c_avg = sum(c_m p_t^m)/(sum p_t^m + epsilon_p)
        model.addQConstr(
            c_avg[t] * (gp.quicksum(p_seg[t, m] for m in M_set) + epsilon_p) == avg_price_num[t],
            name=f"c_avg_def_{t}"
        )

    cap_up_val = 1.2 * P_base
    floor_dn_val = 0.85 * P_base

    # 2.12.3 上下调补偿价差近似（上包络）
    # 先线性化 min(c_avg, cap_up), max(c_avg, floor_dn)
    c_cap_up = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="c_cap_up")
    c_floor_dn = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="c_floor_dn")
    y_up = model.addVars(T, vtype=GRB.BINARY, name="y_up")
    y_dn = model.addVars(T, vtype=GRB.BINARY, name="y_dn")
    model.update()

    for t in T_set:
        model.addConstr(c_cap_up[t] <= c_avg[t], name=f"c_cap_up_a_{t}")
        model.addConstr(c_cap_up[t] <= cap_up_val, name=f"c_cap_up_b_{t}")
        model.addConstr(c_avg[t] - cap_up_val <= BigM * (1 - y_up[t]), name=f"y_up_a_{t}")
        model.addConstr(cap_up_val - c_avg[t] <= BigM * y_up[t], name=f"y_up_b_{t}")
        model.addConstr(c_cap_up[t] >= c_avg[t] - BigM * (1 - y_up[t]), name=f"c_cap_up_c_{t}")
        model.addConstr(c_cap_up[t] >= cap_up_val - BigM * y_up[t], name=f"c_cap_up_d_{t}")

        model.addConstr(c_floor_dn[t] >= c_avg[t], name=f"c_floor_dn_a_{t}")
        model.addConstr(c_floor_dn[t] >= floor_dn_val, name=f"c_floor_dn_b_{t}")
        model.addConstr(c_avg[t] - floor_dn_val <= BigM * (1 - y_dn[t]), name=f"y_dn_a_{t}")
        model.addConstr(floor_dn_val - c_avg[t] <= BigM * y_dn[t], name=f"y_dn_b_{t}")
        model.addConstr(c_floor_dn[t] <= c_avg[t] + BigM * y_dn[t], name=f"c_floor_dn_c_{t}")
        model.addConstr(c_floor_dn[t] <= floor_dn_val + BigM * (1 - y_dn[t]), name=f"c_floor_dn_d_{t}")

        model.addConstr(psi_up[t] >= c_cap_up[t] - pi_RT_adj[t], name=f"psi_up_lb_{t}")
        model.addConstr(psi_dn[t] >= pi_RT_adj[t] - c_floor_dn[t], name=f"psi_dn_lb_{t}")

    # 2.12.4 分段线性补偿函数
    for t in T_set:
        model.addConstr(
            gp.quicksum(alpha_up[t, l] for l in range(L_up + 1)) == 1,
            name=f"alpha_up_sum_{t}"
        )
        model.addConstr(
            Q_over[t] == gp.quicksum(alpha_up[t, l] * Q_up_breakpoints[t][l] for l in range(L_up + 1)),
            name=f"Q_over_pwl_{t}"
        )

        model.addConstr(
            gp.quicksum(alpha_dn[t, l] for l in range(L_dn + 1)) == 1,
            name=f"alpha_dn_sum_{t}"
        )
        model.addConstr(
            Q_under[t] == gp.quicksum(alpha_dn[t, l] * Q_dn_breakpoints[t][l] for l in range(L_dn + 1)),
            name=f"Q_under_pwl_{t}"
        )

        # [改动9] R_comp = sum alpha * (Q_breakpoint * psi)
        model.addQConstr(
            R_comp_up[t] == gp.quicksum(alpha_up[t, l] * Q_up_breakpoints[t][l] for l in range(L_up + 1)) * psi_up[t],
            name=f"R_comp_up_pwl_{t}"
        )
        model.addQConstr(
            R_comp_dn[t] == gp.quicksum(alpha_dn[t, l] * Q_dn_breakpoints[t][l] for l in range(L_dn + 1)) * psi_dn[t],
            name=f"R_comp_dn_pwl_{t}"
        )

    # =========================================================================
    # 第四部分：定义目标函数
    # =========================================================================

    # [改动11] 日前电能量收益使用校正后日前价格
    Pi_DA = gp.quicksum(pi_DA_adj[t] * p[t] * delta_t for t in T_set)

    # [改动11] 实时偏差结算收益使用校正后实时价格
    Pi_RT = gp.quicksum(
        pi_RT_adj[t] * (p_rt[t] - p[t]) * delta_t for t in T_set
    )

    Pi_FR = gp.quicksum(
        x[s] * f_FR[s] * D_R[s] * K_s_param[s] for s in S_set
    )

    Pi_comp = gp.quicksum(R_comp_up[t] + R_comp_dn[t] for t in T_set)

    # [改动11] 发电燃料成本改为：最小出力成本 + 各段成本 + 再调度增量成本
    C_gen = gp.quicksum(
        (
            MC[0] * P_min_s[s_of_t[t]] * u[t]
            + gp.quicksum(MC[m] * p_seg[t, m] for m in M_set)
            + MC_redis * (dp_up[t] + dp_dn[t])
        ) * delta_t
        for t in T_set
    )

    C_start = C_SU * gp.quicksum(v[t] for t in T_set)
    C_NL_total = C_NL * gp.quicksum(u[t] for t in T_set)

    # [改动11] 新增再调度惩罚成本
    C_redis = lambda_redis * gp.quicksum((dp_up[t] + dp_dn[t]) * delta_t for t in T_set)

    # [改动11] 新增报价曲线平滑惩罚
    C_smooth = lambda_smooth * gp.quicksum(h[m] for m in range(max(M - 2, 0)))

    obj = Pi_DA + Pi_RT + Pi_FR + Pi_comp - C_gen - C_start - C_NL_total - C_redis - C_smooth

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
                "爬坡、开停机或新增鲁棒/再调度/PWL约束相互冲突。"
            )
        raise RuntimeError(f"未找到最优解，Gurobi 状态码: {model.status}")

    pi_DA_arr = np.asarray(pi_DA_adj, dtype=float)
    pi_RT_arr = np.asarray(pi_RT_adj, dtype=float)
    p_RT_hat_arr = np.asarray(p_RT_hat_adj, dtype=float)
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
    dp_up_val = np.array([dp_up[t].X for t in T_set])
    dp_dn_val = np.array([dp_dn[t].X for t in T_set])
    c_e_val = np.array([c_E[m].X for m in M_set])
    d_val = np.array([d[m].X for m in range(max(M - 1, 0))]) if M >= 2 else np.array([])
    h_val = np.array([h[m].X for m in range(max(M - 2, 0))]) if M >= 3 else np.array([])
    p_min_s_val = np.array([P_min_s[s] for s in S_set])
    p_min_plan_s_val = np.array([P_min_plan_s[s] for s in S_set])
    p_max_s_val = np.array([P_max_s[s] for s in S_set])
    x_val = np.array([int(round(x[s].X)) for s in S_set])
    r_up_val = np.array([r_up[s].X for s in S_set])
    r_dn_val = np.array([r_dn[s].X for s in S_set])
    p_seg_val = np.array([[p_seg[t, m].X for m in M_set] for t in T_set])
    z_val = np.array([[int(round(z[t, m].X)) for m in M_set] for t in T_set])
    delta_val = np.array([[int(round(delta[t, m].X)) for m in M_set] for t in T_set])
    q_over_val = np.array([Q_over[t].X for t in T_set])
    q_under_val = np.array([Q_under[t].X for t in T_set])
    c_avg_val = np.array([c_avg[t].X for t in T_set])
    psi_up_val = np.array([psi_up[t].X for t in T_set])
    psi_dn_val = np.array([psi_dn[t].X for t in T_set])
    r_comp_up_val = np.array([R_comp_up[t].X for t in T_set])
    r_comp_dn_val = np.array([R_comp_dn[t].X for t in T_set])

    pi_da_hourly = pi_DA_arr * p_val * delta_t
    pi_rt_hourly = pi_RT_arr * (p_rt_val - p_val) * delta_t
    pi_comp_hourly = r_comp_up_val + r_comp_dn_val

    c_gen_hourly = np.array(
        [
            (
                MC[0] * p_min_s_val[s_of_t[t]] * u_val[t]
                + np.sum(MC * p_seg_val[t])
                + MC_redis * (dp_up_val[t] + dp_dn_val[t])
            ) * delta_t
            for t in T_set
        ]
    )

    c_redis_hourly = np.array(
        [lambda_redis * (dp_up_val[t] + dp_dn_val[t]) * delta_t for t in T_set]
    )

    pi_da_total = float(Pi_DA.getValue())
    pi_rt_total = float(Pi_RT.getValue())
    pi_fr_total = float(Pi_FR.getValue())
    pi_comp_total = float(Pi_comp.getValue())
    c_gen_total = float(C_gen.getValue())
    c_start_total = float(C_start.getValue())
    c_nl_total = float(C_NL_total.getValue())
    c_redis_total = float(C_redis.getValue())
    c_smooth_total = float(C_smooth.getValue())
    obj_value = (
        pi_da_total + pi_rt_total + pi_fr_total + pi_comp_total
        - c_gen_total - c_start_total - c_nl_total - c_redis_total - c_smooth_total
    )

    s_labels = ["00-06", "06-12", "12-16", "16-21", "21-24"]
    fm_period_results = []
    for s in S_set:
        fm_period_results.append(
            {
                "s": s,
                "period_label": s_labels[s],
                "P_min": p_min_s_val[s],
                "P_min_plan": p_min_plan_s_val[s],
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
                "dp_up": dp_up_val[t],
                "dp_dn": dp_dn_val[t],
                "pi_DA_adj": pi_DA_arr[t],
                "pi_RT_adj": pi_RT_arr[t],
                "pi_DA_robust": float(pi_DA_robust[t]),
                "p_RT_hat_adj": p_RT_hat_arr[t],
                "Q_over": q_over_val[t],
                "Q_under": q_under_val[t],
                "c_avg": c_avg_val[t],
                "psi_up": psi_up_val[t],
                "psi_dn": psi_dn_val[t],
                "R_comp_up": r_comp_up_val[t],
                "R_comp_dn": r_comp_dn_val[t],
                "Pi_DA": pi_da_hourly[t],
                "Pi_RT": pi_rt_hourly[t],
                "Pi_comp": pi_comp_hourly[t],
                "C_gen": c_gen_hourly[t],
                "C_redis": c_redis_hourly[t],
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
        "dp_up": dp_up_val,
        "dp_dn": dp_dn_val,
        "c_E": c_e_val,
        "d": d_val,
        "h": h_val,
        "W": w_val,
        "R_range": r_range_val,
        "P_min_s": p_min_s_val,
        "P_min_plan_s": p_min_plan_s_val,
        "P_max_s": p_max_s_val,
        "x": x_val,
        "r_up": r_up_val,
        "r_dn": r_dn_val,
        "p_seg": p_seg_val,
        "z": z_val,
        "delta": delta_val,
        "Q_over": q_over_val,
        "Q_under": q_under_val,
        "c_avg": c_avg_val,
        "psi_up": psi_up_val,
        "psi_dn": psi_dn_val,
        "pi_DA_adj": pi_DA_arr,
        "pi_RT_adj": pi_RT_arr,
        "pi_DA_robust": np.asarray(pi_DA_robust, dtype=float),
        "p_RT_hat_adj": p_RT_hat_arr,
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
            "C_redis": c_redis_total,
            "C_smooth": c_smooth_total,
        },
    }
    return results