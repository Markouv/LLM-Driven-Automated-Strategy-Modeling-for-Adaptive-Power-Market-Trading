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

import json
Path = _workspace.WorkspacePath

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

        # 改进策略参数 (strategy_refined_20260620_224207)
        Gamma_t       : list[float], 实时出力预测带宽 Γ_t (MW), 长度 24, 默认 124
        Delta_DA      : float, 日前出清灰区带宽 Δ^DA (元/MWh), 默认 43
        lambda_gray   : float, 灰区惩罚系数 λ^gray, 默认 2000
        Delta_RT      : float, 实时价格保守折减 Δ^RT (元/MWh), 默认 26
        alpha_comp    : float, 补偿收益折扣 α^comp, 默认 0.4
        beta_dn       : float, 下坡安全裕量 β^dn, 默认 0.90
        Delta_c_max   : float, 相邻段最大价差 Δc^max (元/MWh), 默认 80
        kappa_anchor  : float, 报价锚点上移 κ^anchor (元/MWh), 默认 30
        Delta_anchor  : float, 报价锚点偏移带宽 Δ^anchor (元/MWh), 默认 150
        alpha_RT      : float, 结算口径实时偏差权重, 默认 1.0
        gamma_DA      : float, 日前价格安全裕量, 默认 0.15
        beta_DA       : float, 日前价格偏差修正, 默认 1.0
        use_strict_rt_hat : bool, 在线时段强制 p_rt=p_RT_hat, 默认 True
        use_anchor    : bool, 是否启用报价锚点约束, 默认 False
        use_optimal_core : bool, 是否采用 optimal 结算口径（p_rt=p_RT_hat、Pi_RT/C_gen/Q 对齐）, 默认 True
        use_gray_zone : bool, 是否启用灰区出清（False 时与 optimal 硬判定一致）, 默认 False
        use_tilde_clearing : bool, optimal_core 下 C13 是否用 pi_DA_tilde 判定（借鉴 improve2）, 默认 False
        pi_bias_DA    : float, optimal_core 硬判定出清价 = pi_DA + pi_bias_DA（借鉴 improve1）, 默认 0
        epsilon_clear : float, 日前出清判定容差（借鉴 improve1）, 默认等于 epsilon
        gamma_RT_comp : float, 补偿价差保守带 ±gamma（借鉴 improve1 gamma_RT）, 默认 0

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

    # [改动1] 新增改进模型参数读取与校验
    Gamma_t = np.asarray(params.get("Gamma_t", [124.0] * T), dtype=float)
    if len(Gamma_t) != T or np.any(Gamma_t < 0):
        raise ValueError("Gamma_t 的长度必须等于 24，且各元素非负。")
    Delta_DA = float(params.get("Delta_DA", 43.0))
    lambda_gray = float(params.get("lambda_gray", 2000.0))
    Delta_RT = float(params.get("Delta_RT", 26.0))
    alpha_comp = float(params.get("alpha_comp", 0.4))
    beta_dn = float(params.get("beta_dn", 0.90))
    Delta_c_max = float(params.get("Delta_c_max", 80.0))
    kappa_anchor = float(params.get("kappa_anchor", 30.0))
    Delta_anchor = float(params.get("Delta_anchor", 150.0))
    alpha_RT = float(params.get("alpha_RT", 1.0))
    gamma_DA = float(params.get("gamma_DA", 0.15))
    beta_DA = float(params.get("beta_DA", 1.0))
    use_strict_rt_hat = bool(params.get("use_strict_rt_hat", True))
    use_anchor = bool(params.get("use_anchor", False))
    use_optimal_core = bool(params.get("use_optimal_core", True))
    use_gray_zone = bool(params.get("use_gray_zone", False))
    use_tilde_clearing = bool(params.get("use_tilde_clearing", False))
    pi_bias_DA = float(params.get("pi_bias_DA", 0.0))
    epsilon_clear = float(params.get("epsilon_clear", epsilon))
    gamma_RT_comp = float(params.get("gamma_RT_comp", 0.0))
    if use_optimal_core:
        use_strict_rt_hat = True
    if pi_bias_DA < 0 or epsilon_clear <= 0 or gamma_RT_comp < 0:
        raise ValueError("pi_bias_DA、gamma_RT_comp 必须非负，且 epsilon_clear 必须大于 0。")
    if Delta_DA < 0 or lambda_gray < 0 or Delta_RT < 0 or Delta_c_max < 0 or Delta_anchor < 0:
        raise ValueError("Delta_DA、lambda_gray、Delta_RT、Delta_c_max、Delta_anchor 必须非负。")
    if not (0.0 <= alpha_comp <= 1.0):
        raise ValueError("alpha_comp 必须位于 [0, 1]。")
    if not (0.0 < beta_dn <= 1.0):
        raise ValueError("beta_dn 必须位于 (0, 1]。")
    if not (0.0 <= alpha_RT <= 1.0):
        raise ValueError("alpha_RT 必须位于 [0, 1]。")
    if not (0.0 <= gamma_DA <= 1.0):
        raise ValueError("gamma_DA 必须位于 [0, 1]。")

    pi_DA_tilde = np.asarray([(x + beta_DA) * (1.0 - gamma_DA) for x in pi_DA], dtype=float)
    pi_DA_clear = pi_DA_tilde if use_tilde_clearing else np.asarray(pi_DA, dtype=float) + pi_bias_DA
    pi_RT_comp_up = np.asarray(pi_RT, dtype=float) + gamma_RT_comp
    pi_RT_comp_dn = np.asarray(pi_RT, dtype=float) - gamma_RT_comp
    mc_inc = float(np.mean(MC[1:])) if len(MC) > 1 else float(MC[0])

    # 大M常数
    BigM = c_E_max + 100.0

    # =========================================================================
    # 第二部分：创建模型与定义变量
    # =========================================================================

    model = gp.Model("JointBidding")
    model.setParam('MIPGap', MIPGap)
    model.setParam('TimeLimit', TimeLimit)
    model.setParam("OutputFlag", 0)
    if use_optimal_core:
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
    eta = model.addVars(T, M, lb=0.0, ub=1.0, vtype=GRB.CONTINUOUS, name="eta")  # [改动2] 灰区松弛变量

    # --- 中间变量：各段中标出力 ---
    p_seg = model.addVars(T, M, lb=0.0, vtype=GRB.CONTINUOUS, name="p_seg")

    # --- 中间变量：总出力 ---
    p = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="p")

    # --- 实时实际上网出力与再调度变量 ---
    p_rt = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="p_rt")
    p_rt_inc = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="p_rt_inc")
    dp_up = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="dp_up")   # [改动2] 实时上调量
    dp_dn = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="dp_dn")   # [改动2] 实时下调量

    # --- 调频量价补偿辅助变量 ---
    Q_over = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="Q_over")
    Q_under = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="Q_under")

    # 补偿价差辅助变量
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
        ramp_dn = RD if use_optimal_core else beta_dn * RD
        model.addConstr(
            p_prev - p[t] <= ramp_dn * u[t] + P_min_s[s] * w[t],
            name=f"C10_ramp_down_{t}"
        )

    # ----- 2.5 报价曲线约束 -----

    # (C11) 价格单调递增
    for m in range(M - 1):
        model.addConstr(c_E[m] <= c_E[m + 1], name=f"C11_monotone_{m}")

    # (C12) W_m 为固定输入参数，且 sum(W_m)=P_max_s-P_min_s 已在预处理校验。

    # 相邻报价段最大价差（optimal_core 下也可启用，借鉴 improve1 delta_smooth / improve3 Delta_c_max）
    if Delta_c_max < c_E_max:
        for m in range(M - 1):
            model.addConstr(c_E[m + 1] - c_E[m] <= Delta_c_max, name=f"C12_gap_max_{m}")

    # [改动4] 可选报价锚点约束
    if use_anchor:
        for m in M_set:
            model.addConstr(
                c_E[m] >= MC[m] + kappa_anchor - Delta_anchor,
                name=f"C12_anchor_lb_{m}"
            )
            model.addConstr(
                c_E[m] <= MC[m] + kappa_anchor + Delta_anchor,
                name=f"C12_anchor_ub_{m}"
            )

    # ----- 2.6 出清逻辑约束 -----
    if use_optimal_core and not use_gray_zone:
        # 硬判定出清：默认 pi_DA，可选 pi_DA_tilde / pi_DA+bias（借鉴 improve1/2）
        for t in T_set:
            for m in M_set:
                model.addConstr(
                    pi_DA_clear[t] - c_E[m] <= BigM * z[t, m],
                    name=f"C13a_clear_{t}_{m}",
                )
                model.addConstr(
                    pi_DA_clear[t] - c_E[m] >= epsilon_clear - (BigM - epsilon_clear) * (1 - z[t, m]),
                    name=f"C13b_clear_{t}_{m}",
                )
    else:
        clear_price = pi_DA_clear if use_optimal_core else pi_DA_tilde
        # [改动5] 灰区出清判定
        for t in T_set:
            for m in M_set:
                model.addConstr(
                    clear_price[t] - c_E[m] + Delta_DA <= BigM * z[t, m] + BigM * eta[t, m],
                    name=f"C13a_clear_gray_{t}_{m}",
                )
                model.addConstr(
                    clear_price[t] - c_E[m] - Delta_DA >= epsilon_clear + (epsilon_clear - BigM) * (1 - z[t, m]) - BigM * eta[t, m],
                    name=f"C13b_clear_gray_{t}_{m}",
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
    for t in T_set:
        s = s_of_t[t]
        p_max_t = P_max_s[s]
        p_min_t = P_min_s[s]
        if not use_optimal_core:
            model.addConstr(
                p_rt[t] == p[t] + dp_up[t] - dp_dn[t],
                name=f"C17b_p_rt_balance_{t}",
            )
        model.addConstr(p_rt[t] <= p_max_t * u[t], name=f"C17b_p_rt_ub_u_{t}")
        if use_strict_rt_hat or use_optimal_core:
            model.addConstr(
                p_rt[t] >= p_RT_hat[t] - p_max_t * (1 - u[t]),
                name=f"C17b_p_rt_eq_hat_lb_{t}",
            )
            model.addConstr(
                p_rt[t] <= p_RT_hat[t] + p_max_t * (1 - u[t]),
                name=f"C17b_p_rt_eq_hat_ub_{t}",
            )
        elif not use_optimal_core:
            model.addConstr(
                p_rt[t] >= p_RT_hat[t] - Gamma_t[t] - p_max_t * (1 - u[t]),
                name=f"C17b_p_rt_robust_lb_{t}",
            )
            model.addConstr(
                p_rt[t] <= p_RT_hat[t] + Gamma_t[t] + p_max_t * (1 - u[t]),
                name=f"C17b_p_rt_robust_ub_{t}",
            )
        model.addConstr(
            p_rt_inc[t] <= p_rt[t] - p_min_t * u[t] + p_max_t * (1 - u[t]),
            name=f"C17b_p_rt_inc_ub1_{t}",
        )
        model.addConstr(
            p_rt_inc[t] >= p_rt[t] - p_min_t * u[t],
            name=f"C17b_p_rt_inc_lb_{t}",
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
    if use_optimal_core:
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
            model.addConstr(net_dev <= Q_dev_max * b_dev_pos[t], name=f"b_dev_pos_a_{t}")
            model.addConstr(net_dev >= -Q_dev_max * (1 - b_dev_pos[t]), name=f"b_dev_pos_b_{t}")
            model.addConstr(Q_over[t] <= Q_dev_max * b_dev_pos[t], name=f"Q_over_ub_sign_{t}")
            model.addConstr(
                Q_under[t] <= Q_dev_max * (1 - b_dev_pos[t]),
                name=f"Q_under_ub_sign_{t}",
            )
        q_over_ub = np.full(T, Q_dev_max, dtype=float)
        q_under_ub = np.full(T, Q_dev_max, dtype=float)
    else:
        # [改动7] 偏差电量由上/下调量定义
        q_over_ub = np.asarray(
            [max(p_RT_hat[t] + Gamma_t[t] - P_min_s[s_of_t[t]], 0.0) for t in T_set],
            dtype=float,
        )
        q_under_ub = np.asarray(
            [max(P_max_s[s_of_t[t]] - (p_RT_hat[t] - Gamma_t[t]), 0.0) for t in T_set],
            dtype=float,
        )
        Q_dev_max = float(max(np.max(q_over_ub), np.max(q_under_ub), P_rated, 1.0))
        b_dev_pos = model.addVars(T, vtype=GRB.BINARY, name="b_dev_pos")
        model.update()

        for t in T_set:
            s = s_of_t[t]
            p_max_t = P_max_s[s]
            model.addConstr(Q_over[t] == dp_up[t] * delta_t, name=f"Q_over_def_{t}")
            model.addConstr(Q_under[t] == dp_dn[t] * delta_t, name=f"Q_under_def_{t}")
            model.addConstr(dp_up[t] <= p_max_t * u[t], name=f"dp_up_ub_u_{t}")
            model.addConstr(dp_dn[t] <= p_max_t * u[t], name=f"dp_dn_ub_u_{t}")
            model.addConstr(
                dp_up[t] <= q_over_ub[t] * u[t] + p_max_t * (1 - u[t]),
                name=f"dp_up_ub_band_{t}",
            )
            model.addConstr(
                dp_dn[t] <= q_under_ub[t] * u[t] + p_max_t * (1 - u[t]),
                name=f"dp_dn_ub_band_{t}",
            )
            model.addConstr(
                dp_up[t] <= p_RT_hat[t] + Gamma_t[t] - p[t] + p_max_t * (1 - u[t]),
                name=f"dp_up_ub_vs_p_{t}",
            )
            model.addConstr(
                dp_dn[t] <= p[t] - p_RT_hat[t] + Gamma_t[t] + p_max_t * (1 - u[t]),
                name=f"dp_dn_ub_vs_p_{t}",
            )
            model.addConstr(dp_up[t] <= Q_dev_max * b_dev_pos[t], name=f"dp_up_ub_sign_{t}")
            model.addConstr(
                dp_dn[t] <= Q_dev_max * (1 - b_dev_pos[t]),
                name=f"dp_dn_ub_sign_{t}",
            )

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

    # comp_up_spread = [c_cap_up - pi_RT]^+, comp_dn_spread = [pi_RT - c_floor_dn]^+
    spread_big_m = max(BigM, float(np.max(pi_RT) - np.min(pi_RT) + cap_up_val))
    w_comp_up = model.addVars(T, vtype=GRB.BINARY, name="w_comp_up")
    w_comp_dn = model.addVars(T, vtype=GRB.BINARY, name="w_comp_dn")
    model.update()

    for t in T_set:
        up_margin = c_cap_up[t] - pi_RT_comp_up[t]
        dn_margin = pi_RT_comp_dn[t] - c_floor_dn[t]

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

    # R_comp = Q * spread：optimal 基线用精确二次约束，improve3 再调度模式用 McCormick
    if use_optimal_core:
        for t in T_set:
            model.addQConstr(
                R_comp_up[t] == Q_over[t] * comp_up_spread[t],
                name=f"R_comp_up_exact_{t}",
            )
            model.addQConstr(
                R_comp_dn[t] == Q_under[t] * comp_dn_spread[t],
                name=f"R_comp_dn_exact_{t}",
            )
    else:
        spread_max_up = cap_up_val
        spread_max_dn = max(
            float(np.max(pi_RT) - np.min(pi_RT) + floor_dn_val),
            cap_up_val,
        )
        for t in T_set:
            q_over_t = float(q_over_ub[t])
            q_under_t = float(q_under_ub[t])

            model.addConstr(
                R_comp_up[t] <= q_over_t * comp_up_spread[t],
                name=f"R_comp_up_mc1_{t}",
            )
            model.addConstr(
                R_comp_up[t] <= spread_max_up * Q_over[t],
                name=f"R_comp_up_mc2_{t}",
            )
            model.addConstr(
                R_comp_up[t] >= Q_over[t] + comp_up_spread[t] - q_over_t,
                name=f"R_comp_up_mc3_{t}",
            )
            model.addConstr(
                R_comp_up[t] <= q_over_t * spread_max_up * w_comp_up[t],
                name=f"R_comp_up_zero_{t}",
            )

            model.addConstr(
                R_comp_dn[t] <= q_under_t * comp_dn_spread[t],
                name=f"R_comp_dn_mc1_{t}",
            )
            model.addConstr(
                R_comp_dn[t] <= spread_max_dn * Q_under[t],
                name=f"R_comp_dn_mc2_{t}",
            )
            model.addConstr(
                R_comp_dn[t] >= Q_under[t] + comp_dn_spread[t] - q_under_t,
                name=f"R_comp_dn_mc3_{t}",
            )
            model.addConstr(
                R_comp_dn[t] <= q_under_t * spread_max_dn * w_comp_dn[t],
                name=f"R_comp_dn_zero_{t}",
            )

    # =========================================================================
    # 第四部分：定义目标函数
    # =========================================================================

    # 3.1 日前电能量收益
    if use_optimal_core:
        Pi_DA = gp.quicksum(pi_DA[t] * p[t] * delta_t for t in T_set)
    else:
        Pi_DA = gp.quicksum(pi_DA_tilde[t] * p[t] * delta_t for t in T_set)

    # 3.2 实时偏差
    if use_optimal_core:
        Pi_RT = gp.quicksum(
            pi_RT[t] * (p_rt[t] - p[t]) * delta_t for t in T_set
        )
    else:
        Pi_RT_settle = gp.quicksum(
            alpha_RT * pi_RT[t] * (p_RT_hat[t] * u[t] - p[t]) * delta_t for t in T_set
        )
        Pi_RT_cons = gp.quicksum(
            (pi_RT[t] - Delta_RT) * Q_over[t] - (pi_RT[t] + Delta_RT) * Q_under[t]
            for t in T_set
        )
        Pi_RT = Pi_RT_settle + (1.0 - alpha_RT) * Pi_RT_cons

    # 3.3 调频里程收益
    Pi_FR = gp.quicksum(
        x[s] * f_FR[s] * D_R[s] * K_s_param[s] for s in S_set
    )

    # 3.4 调频量价补偿
    if use_optimal_core:
        Pi_comp = gp.quicksum(R_comp_up[t] + R_comp_dn[t] for t in T_set)
    else:
        Pi_comp = alpha_comp * gp.quicksum(R_comp_up[t] + R_comp_dn[t] for t in T_set)

    # 3.5 发电燃料成本：按再调度后 p_rt 计，兼顾 settlement 与再调度带宽
    C_gen = gp.quicksum(
        (
            MC[0] * P_min_s[s_of_t[t]] * u[t]
            + mc_inc * p_rt_inc[t]
        )
        * delta_t
        for t in T_set
    )

    # 3.6 启动费用
    C_start = C_SU * gp.quicksum(v[t] for t in T_set)

    # 3.7 空载费用
    C_NL_total = C_NL * gp.quicksum(u[t] for t in T_set)

    # 3.8 灰区惩罚成本（optimal 硬判定模式下为 0）
    if use_optimal_core and not use_gray_zone:
        C_gray = 0.0
    else:
        C_gray = lambda_gray * gp.quicksum(eta[t, m] for t in T_set for m in M_set)

    # 总目标
    obj = Pi_DA + Pi_RT + Pi_FR + Pi_comp - C_gen - C_start - C_NL_total - C_gray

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
        if int(model.status) == int(GRB.UNBOUNDED):
            raise RuntimeError(
                "模型无界 (Gurobi UNBOUNDED)。常见原因：实时上/下调量缺少互斥或"
                "物理上界，导致补偿项 Q×spread 可被无限放大。"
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
    p_rt_inc_val = np.array([p_rt_inc[t].X for t in T_set])
    dp_up_val = np.array([dp_up[t].X for t in T_set])      # [改动9]
    dp_dn_val = np.array([dp_dn[t].X for t in T_set])      # [改动9]
    c_e_val = np.array([c_E[m].X for m in M_set])
    p_min_s_val = np.array([P_min_s[s] for s in S_set])
    p_max_s_val = np.array([P_max_s[s] for s in S_set])
    x_val = np.array([int(round(x[s].X)) for s in S_set])
    r_up_val = np.array([r_up[s].X for s in S_set])
    r_dn_val = np.array([r_dn[s].X for s in S_set])
    p_seg_val = np.array([[p_seg[t, m].X for m in M_set] for t in T_set])
    z_val = np.array([[int(round(z[t, m].X)) for m in M_set] for t in T_set])
    delta_val = np.array([[int(round(delta[t, m].X)) for m in M_set] for t in T_set])
    eta_val = np.array([[eta[t, m].X for m in M_set] for t in T_set])      # [改动9]
    q_over_val = np.array([Q_over[t].X for t in T_set])
    q_under_val = np.array([Q_under[t].X for t in T_set])

    if use_optimal_core:
        pi_da_hourly = pi_DA_arr * p_val * delta_t
        pi_rt_hourly = pi_RT_arr * (p_rt_val - p_val) * delta_t
    else:
        pi_DA_tilde_arr = np.asarray(pi_DA_tilde, dtype=float)
        pi_da_hourly = pi_DA_tilde_arr * p_val * delta_t
        pi_rt_settle_hourly = alpha_RT * pi_RT_arr * (p_RT_hat_arr * u_val - p_val) * delta_t
        pi_rt_cons_hourly = (pi_RT_arr - Delta_RT) * q_over_val - (pi_RT_arr + Delta_RT) * q_under_val
        pi_rt_hourly = pi_rt_settle_hourly + (1.0 - alpha_RT) * pi_rt_cons_hourly

    cap_up_val = 1.2 * P_base
    floor_dn_val = 0.85 * P_base
    pi_comp_hourly_raw = np.zeros(T)
    for t in T_set:
        cm = float(np.dot(delta_val[t], c_e_val))
        cap_up = min(cm, cap_up_val)
        floor_dn = max(cm, floor_dn_val)
        comp_up_spread = max(0.0, cap_up - pi_RT_arr[t])
        comp_dn_spread = max(0.0, pi_RT_arr[t] - floor_dn)
        pi_comp_hourly_raw[t] = (
            q_over_val[t] * comp_up_spread + q_under_val[t] * comp_dn_spread
        )
    pi_comp_hourly = pi_comp_hourly_raw if use_optimal_core else alpha_comp * pi_comp_hourly_raw
    r_comp_up_val = np.array([
        q_over_val[t] * max(0.0, min(float(np.dot(delta_val[t], c_e_val)), cap_up_val) - pi_RT_arr[t])
        for t in T_set
    ])
    r_comp_dn_val = np.array([
        q_under_val[t] * max(0.0, pi_RT_arr[t] - max(float(np.dot(delta_val[t], c_e_val)), floor_dn_val))
        for t in T_set
    ])

    c_gen_hourly = np.array(
        [
            (
                MC[0] * p_min_s_val[s_of_t[t]] * u_val[t]
                + mc_inc * p_rt_inc_val[t]
            )
            * delta_t
            for t in T_set
        ]
    )
    if use_optimal_core and not use_gray_zone:
        c_gray_hourly = np.zeros(T, dtype=float)
    else:
        c_gray_hourly = lambda_gray * np.sum(eta_val, axis=1)

    pi_da_total = float(Pi_DA.getValue())
    pi_rt_total = float(Pi_RT.getValue())
    pi_fr_total = float(Pi_FR.getValue())
    pi_comp_total = float(np.sum(pi_comp_hourly))
    c_gen_total = float(C_gen.getValue())
    c_start_total = float(C_start.getValue())
    c_nl_total = float(C_NL_total.getValue())
    c_gray_total = 0.0 if isinstance(C_gray, (int, float)) else float(C_gray.getValue())
    obj_value = (
        pi_da_total + pi_rt_total + pi_fr_total + pi_comp_total
        - c_gen_total - c_start_total - c_nl_total - c_gray_total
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
                "dp_up": dp_up_val[t],      # [改动9]
                "dp_dn": dp_dn_val[t],      # [改动9]
                "pi_DA": pi_DA_arr[t],
                "pi_RT": pi_RT_arr[t],
                "p_RT_hat": p_RT_hat_arr[t],
                "Gamma_t": Gamma_t[t],      # [改动9]
                "Q_over": q_over_val[t],
                "Q_under": q_under_val[t],
                "R_comp_up": r_comp_up_val[t],
                "R_comp_dn": r_comp_dn_val[t],
                "Pi_DA": pi_da_hourly[t],
                "Pi_RT": pi_rt_hourly[t],
                "Pi_comp": pi_comp_hourly[t],
                "C_gen": c_gen_hourly[t],
                "C_gray": c_gray_hourly[t],  # [改动9]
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
                        "eta_gray": eta_val[t, m],  # [改动9]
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
        "dp_up": dp_up_val,          # [改动9]
        "dp_dn": dp_dn_val,          # [改动9]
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
        "eta": eta_val,              # [改动9]
        "pi_DA": pi_DA_arr,
        "pi_RT": pi_RT_arr,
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
            "C_gray": c_gray_total,  # [改动9]
        },
    }
    return results

def _to_json_serializable(obj):
    if isinstance(obj, gp.Model):
        return None
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, (np.floating, np.integer)):
        return obj.item()
    if isinstance(obj, dict):
        return {
            k: _to_json_serializable(v)
            for k, v in obj.items()
            if not isinstance(v, gp.Model)
        }
    if isinstance(obj, (list, tuple)):
        return [_to_json_serializable(v) for v in obj]
    return obj


def main():
    current_file = Path(__file__).resolve()
    project_root = _workspace.WorkspacePath(_workspace.PROJECT_ROOT)
    data_root = (project_root / _workspace.resolve_path('code/data/market_data/SHANXI'))

    start_date = "20240707"
    end_date = "20250709"
    date_list = [d.strftime("%Y%m%d") for d in pd.date_range(start=start_date, end=end_date, freq="D")]
    print(f"Running {len(date_list)} day(s): {start_date} -> {end_date}")

    for date in date_list:
        month_tag = date[:6]
        price_path = data_root / "price" / month_tag / f"{date}.csv"
        load_path = data_root / "load" / month_tag / f"{date}.csv"
        results_dir = current_file.parent / "results_forecast_improve3_heuristic" / f"results_forecast_improve3_heuristic_{month_tag}"
        results_dir.mkdir(parents=True, exist_ok=True)

        if not (price_path.is_file() and load_path.is_file()):
            print(f"Skip {date}: 输入文件缺失")
            continue

        df_price = _workspace.mapped_call(pd.read_csv, [0], price_path)
        df_load = _workspace.mapped_call(pd.read_csv, [0], load_path)
        pi_da = df_price["changed_forecast_da_price"].to_numpy(dtype=float) # 真实值：da_price 预测值： changed_forecast_da_price
        pi_rt = df_price["forecast_rt_price"].to_numpy(dtype=float) # 真实值：rt_price 预测值： forecast_rt_price
        # 策略中的预期实时出力暂无专用数据，用负荷预测曲线代替
        p_rt_hat = df_load["forecast_load(MW)"].to_numpy(dtype=float) # 真实值：load(MW) 预测值： forecast_load(MW)

        # 改进策略参数（optimal_core + improve1/2 微调，20241021–20241204 标定）
        Gamma_RT = 40.0
        Delta_DA = 0.0
        lambda_gray = 0.0
        Delta_RT = 70.0
        alpha_comp = 0.0
        beta_dn = 1.0
        Delta_c_max = 80.0        # improve1 delta_smooth 量级，限制段间价差
        kappa_anchor = 25.0
        Delta_anchor = 180.0
        alpha_RT = 1.0
        gamma_DA = 0.0
        beta_DA = 1.0
        use_optimal_core = True
        use_gray_zone = False
        use_tilde_clearing = False
        pi_bias_DA = 1.0          # improve1 pi_bias_DA：抬高出清判定价，优化 p/补偿结构
        epsilon_clear = 0.01     # improve1 epsilon_clear：略放宽边际出清
        gamma_RT_comp = 0.01
        use_strict_rt_hat = True
        use_anchor = False

        params = {
            # 参照山西漳山一期 300MW 纯凝/非供热煤机建模
            "P_rated": 300.0,
            "UT": 24,
            "DT": 8,
            "rho_up": 0.015,      # 1.5%/min => 270 MW/h
            "rho_dn": 0.015,
            
            "C_SU": 500000.0,     # 元/次，热态启动
            "C_NL": 15000.0,      # 元/h，按满负荷燃料成本约5%估计
            "MC": [225.0, 232.0, 239.0, 246.0, 253.0, 260.0, 267.0, 274.0, 281.0, 288.0],
            "P_base": 332.0,
            "P_min_s": [0.30 * 300.0] * 5,
            "P_max_s": [300.0] * 5,
            
            "M": 10,
            "W": [21.0] * 10,

            "pi_DA": pi_da,
            "pi_RT": pi_rt,
            "p_RT_hat": p_rt_hat,
            
            # 二次调频：00-06, 06-12, 12-16, 16-21, 21-24
            "f_FR": [9.0, 10.0, 13.0, 14.0, 9.0],       # 元/MW
            "D_R":  [45.0, 65.0, 80.0, 90.0, 55.0],     # 单台预期调频里程/深度折算MW
            "K_s":  [1.25, 1.30, 1.35, 1.35, 1.25],
            
            "u0": 1,
            "T_on_init": 72,
            "p_init": 200.0,

            # 改进策略参数（对应 solve_strategy [改动1]）
            "Gamma_t": [Gamma_RT] * 24,
            "Delta_DA": Delta_DA,
            "lambda_gray": lambda_gray,
            "Delta_RT": Delta_RT,
            "alpha_comp": alpha_comp,
            "beta_dn": beta_dn,
            "Delta_c_max": Delta_c_max,
            "kappa_anchor": kappa_anchor,
            "Delta_anchor": Delta_anchor,
            "alpha_RT": alpha_RT,
            "gamma_DA": gamma_DA,
            "beta_DA": beta_DA,
            "use_strict_rt_hat": use_strict_rt_hat,
            "use_anchor": use_anchor,
            "use_optimal_core": use_optimal_core,
            "use_gray_zone": use_gray_zone,
            "use_tilde_clearing": use_tilde_clearing,
            "pi_bias_DA": pi_bias_DA,
            "epsilon_clear": epsilon_clear,
            "gamma_RT_comp": gamma_RT_comp,

            "epsilon": 0.01,
            "MIPGap": 0.005,
            "TimeLimit": 3600,
        }

        results = solve_strategy(params)
        output_path = results_dir / f"Fire_{date}_results.json"
        with output_path.open("w", encoding="utf-8") as f:
            json.dump(_to_json_serializable(results), f, ensure_ascii=False, indent=2)

        print(f"{date} 完成，结果已保存到: {output_path}")


if __name__ == "__main__":
    main()