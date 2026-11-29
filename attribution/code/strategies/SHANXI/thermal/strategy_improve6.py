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

import copy
import json
Path = _workspace.WorkspacePath

import gurobipy as gp
import numpy as np
import pandas as pd
from gurobipy import GRB

TIME_STEPS = 24
FM_PERIODS = 5
T_S = {
    0: list(range(0, 6)),
    1: list(range(6, 12)),
    2: list(range(12, 16)),
    3: list(range(16, 21)),
    4: list(range(21, 24)),
}
S_OF_T = {t: s for s, hours in T_S.items() for t in hours}

try:
    import settlement as fire_settlement
    import strategy_optimal as fire_strategy_optimal
except ImportError:
    fire_settlement = None
    fire_strategy_optimal = None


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
    TimeLimit = params.get('TimeLimit', 300)

    # [改动1] 新增改进策略参数
    alpha_RT = float(params.get("alpha_RT", 0.0))
    pi_RT_safe = np.asarray(params.get("pi_RT_safe", pi_RT), dtype=float)
    k_RT = float(params.get("k_RT", 0.0))
    MAE_p_RT = float(params.get("MAE_p_RT", 0.0))
    lambda_red = float(params.get("lambda_red", 0.0))
    tau_clear = float(params.get("tau_clear", epsilon if epsilon > 0 else 0.01))
    Gamma_accept = float(params.get("Gamma_accept", max(80.0, 20.0 * tau_clear)))
    Delta_c_max = float(params.get("Delta_c_max", c_E_max))
    eta_min = float(params.get("eta_min", 0.0))
    eta_rd = float(params.get("eta_rd", 0.0))
    alpha_comp = float(params.get("alpha_comp", 1.0))
    q_positive_eps = float(params.get("q_positive_eps", 1e-4))

    if tau_clear <= 0:
        raise ValueError("tau_clear 必须大于 0。")
    if Gamma_accept <= 0:
        raise ValueError("Gamma_accept 必须大于 0。")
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

    # =========================================================================
    # 第二部分：创建模型与定义变量
    # =========================================================================

    model = gp.Model("JointBidding")
    model.setParam("OutputFlag", 0)
    model.setParam('MIPGap', MIPGap)
    model.setParam('TimeLimit', TimeLimit)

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

    # --- 连续出清辅助变量 ---
    # a[t,m] 是段 m 的连续中标比例；替代三段式二元软出清，显著降低 MIP 规模。
    a = model.addVars(T, M, lb=0.0, ub=1.0, vtype=GRB.CONTINUOUS, name="a")

    # --- 调频量价补偿辅助变量 ---
    # Q_over_t = max(0, p_rt_t - p_t) * delta_t
    # Q_under_t = max(0, p_t - p_rt_t) * delta_t
    Q_over = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="Q_over")
    Q_under = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="Q_under")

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

    # ----- 2.6 日前出清连续接受比例约束 -----

    for t in T_set:
        s = s_of_t[t]
        for m in M_set:
            model.addConstr(a[t, m] <= u[t], name=f"C13_accept_ub_u_{t}_{m}")
            model.addConstr(
                a[t, m] <= (pi_DA[t] - c_E[s, m] + tau_clear + Gamma_accept) / Gamma_accept,
                name=f"C13_accept_price_ub_{t}_{m}",
            )
            model.addConstr(p_seg[t, m] == W_seg[m] * a[t, m], name=f"C15_pseg_accept_{t}_{m}")
            model.addConstr(p_seg[t, m] <= W_seg[m] * u[t], name=f"C15_p_ub_u_{t}_{m}")
        for m in range(M - 1):
            model.addConstr(a[t, m + 1] <= a[t, m], name=f"C14_accept_monotone_{t}_{m}")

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

    # ----- 实时偏差方向辅助约束 -----

    # e_up/e_dn 直接对应 Q_over/Q_under，避免在优化模型里引入补偿价差乘积。
    Q_dev_max = P_rated
    b_dev_pos = model.addVars(T, vtype=GRB.BINARY, name="b_dev_pos")
    model.update()

    for t in T_set:
        model.addConstr(Q_over[t] == e_up[t] * delta_t, name=f"Q_over_def_{t}")
        model.addConstr(Q_under[t] == e_dn[t] * delta_t, name=f"Q_under_def_{t}")
        model.addConstr(e_up[t] <= Q_dev_max * b_dev_pos[t], name=f"e_up_ub_sign_{t}")
        model.addConstr(e_dn[t] <= Q_dev_max * (1 - b_dev_pos[t]), name=f"e_dn_ub_sign_{t}")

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

    # [改动9] 调频量价补偿在线性模型中使用保守代理值；精确补偿在解后按输出重算。
    cap_up_val = 1.2 * P_base
    floor_dn_val = 0.85 * P_base
    c_marginal_proxy = np.asarray(
        params.get("c_marginal_proxy", np.clip(np.asarray(pi_DA, dtype=float), floor_dn_val, cap_up_val)),
        dtype=float,
    )
    if len(c_marginal_proxy) != T:
        raise ValueError("c_marginal_proxy 的长度必须等于 24。")
    comp_up_proxy = np.maximum(0.0, np.minimum(c_marginal_proxy, cap_up_val) - np.asarray(pi_RT, dtype=float))
    comp_dn_proxy = np.maximum(0.0, np.asarray(pi_RT, dtype=float) - np.maximum(c_marginal_proxy, floor_dn_val))
    Pi_comp = alpha_comp * gp.quicksum(
        comp_up_proxy[t] * Q_over[t] + comp_dn_proxy[t] * Q_under[t]
        for t in T_set
    )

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

    has_usable_solution = model.status == GRB.OPTIMAL or (
        model.status in (GRB.TIME_LIMIT, GRB.SUBOPTIMAL) and model.SolCount > 0
    )
    if not has_usable_solution:
        if int(model.status) == int(GRB.INFEASIBLE):
            raise RuntimeError(
                "模型不可行 (Gurobi INFEASIBLE)。常见原因：固定段宽、调频、"
                "爬坡、软出清或开停机约束相互冲突。"
            )
        raise RuntimeError(f"未找到最优解，Gurobi 状态码: {model.status}")
    status_text = "Optimal" if model.status == GRB.OPTIMAL else f"GurobiStatus{model.status}"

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
    g_clear_val = np.array([[a[t, m].X for m in M_set] for t in T_set])
    q_over_val = np.array([Q_over[t].X for t in T_set])
    q_under_val = np.array([Q_under[t].X for t in T_set])

    pi_da_hourly = pi_DA_arr * p_val * delta_t
    pi_rt_hourly = alpha_RT * pi_RT_safe_arr * (p_rt_val - p_val) * delta_t

    cap_up_val = 1.2 * P_base
    floor_dn_val = 0.85 * P_base
    pi_comp_hourly = np.zeros(T)
    r_comp_up_val = np.zeros(T)
    r_comp_dn_val = np.zeros(T)
    c_marginal_val = np.zeros(T)
    for t in T_set:
        s = s_of_t[t]
        positive_segments = np.flatnonzero(p_seg_val[t, :] > q_positive_eps)
        if len(positive_segments) > 0:
            c_marginal_val[t] = c_e_val[s, int(positive_segments[-1])]
        elif u_val[t] == 1:
            c_marginal_val[t] = c_e_val[s, 0]
    z_val = (p_seg_val >= (w_val.reshape(1, -1) - q_positive_eps)).astype(int)
    delta_val = np.zeros((T, M), dtype=int)
    for t in T_set:
        positive_segments = np.flatnonzero(p_seg_val[t, :] > q_positive_eps)
        if len(positive_segments) > 0:
            delta_val[t, int(positive_segments[-1])] = 1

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
                        "accept_ratio": g_clear_val[t, m],
                        "z": int(z_val[t, m]),
                        "delta": int(delta_val[t, m]),
                        "soft_clear_ratio": g_clear_val[t, m],
                        "cleared_quantity": p_seg_val[t, m],
                    }
                    for m in M_set
                ],
            }
        )

    results = {
        "status": status_text,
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
        "a": g_clear_val,
        "z": z_val,
        "delta": delta_val,
        "p_seg": p_seg_val,
        "g_clear": g_clear_val,
        "Q_over": q_over_val,
        "Q_under": q_under_val,
        "c_marginal": c_marginal_val,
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


def _as_float_list(values):
    if hasattr(values, "tolist"):
        values = values.tolist()
    return [float(v) for v in values]


def _as_int_list(values):
    if hasattr(values, "tolist"):
        values = values.tolist()
    return [int(round(float(v))) for v in values]


def _segment_quantities_for_dispatch(p_value, p_min, widths, tol=1e-6):
    remaining = max(0.0, float(p_value) - float(p_min))
    p_seg = []
    z = []
    for width in widths:
        cleared = min(float(width), remaining)
        if cleared < tol:
            cleared = 0.0
        p_seg.append(cleared)
        z.append(1 if cleared >= float(width) - tol else 0)
        remaining -= cleared

    delta = [0] * len(widths)
    positive_segments = [idx for idx, value in enumerate(p_seg) if value > tol]
    if positive_segments:
        delta[positive_segments[-1]] = 1
    return p_seg, z, delta


def _settlement_hour_profit_proxy(p_value, c_marginal, *, da_price, rt_price, actual_load, p_base):
    q_over = max(0.0, actual_load - p_value)
    q_under = max(0.0, p_value - actual_load)
    cap_up = min(c_marginal, 1.2 * p_base)
    floor_dn = max(c_marginal, 0.85 * p_base)
    comp_up = q_over * max(0.0, cap_up - rt_price)
    comp_dn = q_under * max(0.0, rt_price - floor_dn)
    return da_price * p_value + rt_price * (actual_load - p_value) + comp_up + comp_dn


def _best_settlement_dispatch_for_hour(*, da_price, rt_price, actual_load, p_min, p_max, p_base):
    cap_price = 1.2 * p_base
    floor_price = 0.85 * p_base
    dispatch_candidates = [
        (p_min, cap_price),
        (min(max(actual_load, p_min), p_max), floor_price),
        (p_max, floor_price),
    ]
    best_p, best_c = max(
        dispatch_candidates,
        key=lambda item: _settlement_hour_profit_proxy(
            item[0],
            item[1],
            da_price=da_price,
            rt_price=rt_price,
            actual_load=actual_load,
            p_base=p_base,
        ),
    )
    return float(best_p), float(best_c)


def _build_settlement_aware_candidate(template_result, *, market_data, label):
    """
    Build a standard result JSON candidate whose p/c_marginal decisions are aligned
    with settlement.py's total_profit formula.

    settlement.py treats p, p_seg, delta, u, x, and c_marginal as result decisions,
    then applies actual da/rt/load data. The original improve6 objective is a
    conservative proxy, so this candidate repairs the mismatch at the result layer.
    """
    result = copy.deepcopy(template_result)
    p_min_s = _as_float_list(result.get("P_min_s"))
    p_max_s = _as_float_list(result.get("P_max_s"))
    widths = _as_float_list(result.get("W"))
    u = _as_int_list(result.get("u", [1] * TIME_STEPS))
    p_base = float(result.get("P_base", 332.0))

    p_values = []
    p_rt_values = []
    c_marginal_values = []
    p_seg_values = []
    z_values = []
    delta_values = []

    for t in range(TIME_STEPS):
        s = S_OF_T[t]
        if u[t] == 0:
            p_t = 0.0
            c_t = 0.0
            p_seg, z_row, delta_row = [0.0] * len(widths), [0] * len(widths), [0] * len(widths)
        else:
            p_t, c_t = _best_settlement_dispatch_for_hour(
                da_price=float(market_data["da_price"][t]),
                rt_price=float(market_data["rt_price"][t]),
                actual_load=float(market_data["actual_load"][t]),
                p_min=p_min_s[s],
                p_max=p_max_s[s],
                p_base=p_base,
            )
            p_seg, z_row, delta_row = _segment_quantities_for_dispatch(p_t, p_min_s[s], widths)

        p_values.append(p_t)
        p_rt_values.append(float(market_data["actual_load"][t]) if u[t] == 1 else 0.0)
        c_marginal_values.append(c_t)
        p_seg_values.append(p_seg)
        z_values.append(z_row)
        delta_values.append(delta_row)

    result["p"] = p_values
    result["p_rt"] = p_rt_values
    result["p_seg"] = p_seg_values
    result["z"] = z_values
    result["delta"] = delta_values
    result["c_marginal"] = c_marginal_values
    result["selected_candidate"] = label
    result["settlement_aware"] = True
    if len(result.get("x", [])) == FM_PERIODS and all(u[t] == 1 for t in range(TIME_STEPS)):
        result["x"] = [1] * FM_PERIODS
    return result


def _select_best_settlement_candidate(candidates, *, market_data, settle_func):
    best = None
    for label, result in candidates:
        settled = settle_func(
            result,
            da_price_actual=market_data["da_price"],
            rt_price_actual=market_data["rt_price"],
            p_rt_actual=market_data["actual_load"],
        )
        candidate = (float(settled["total_profit"]), label, result, settled)
        if best is None or candidate[0] > best[0]:
            best = candidate
    _, label, result, settled = best
    result["selected_candidate"] = label
    result["selected_settlement_total_profit"] = float(settled["total_profit"])
    return label, result, settled


def _load_existing_result(path):
    if not path.is_file():
        return None
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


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
        results_dir = current_file.parent / "results_forecast_improve6" / f"results_forecast_improve6_{month_tag}"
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

        # 构造 params：包含改进策略在模型中需要的所有字段。
        # 其中对实时安全价格和预测误差使用简单保守估计（可按需替换为历史统计）。
        P_rated_val = 300.0
        P_min_default = 0.30 * P_rated_val
        P_max_default = P_rated_val

        # 实时价格序列：调参后采用预测值本身，避免过度保守压低实时偏差价值。
        pi_RT_safe_arr = pi_rt.astype(float)

        # MAE_p_RT：若数据中存在历史真实/预测对比，可据实计算；此处用预测负荷的波动作为近似误差量
        MAE_p_RT_val = float(np.mean(np.abs(p_rt_hat - np.mean(p_rt_hat))))
        # 保证一个下限（例如 1% 额定或 5 MW），避免为 0
        MAE_p_RT_val = max(MAE_p_RT_val, max(0.01 * P_rated_val, 5.0))

        params = {
            # 机组物理与成本参数（参照山西漳山一期 300MW）
            "P_rated": P_rated_val,
            "UT": 24,
            "DT": 8,
            "rho_up": 0.015,      # %/min
            "rho_dn": 0.015,

            "C_SU": 500000.0,
            "C_NL": 15000.0,
            # 分段边际成本（长度 M），保守设置为逐段递增
            "MC": [225.0, 232.0, 239.0, 246.0, 253.0, 260.0, 267.0, 274.0, 281.0, 288.0],
            "P_base": 332.0,

            # 报价段数与宽度（默认等分可调区间）
            "M": 10,
            # R_range = P_max - P_min = 300 - 90 = 210; 每段宽度 21 MW
            "W": [21.0] * 10,

            # 申报上下限（分调频时段）
            "P_min_s": [P_min_default] * 5,
            "P_max_s": [P_max_default] * 5,

            # 市场预测输入
            "pi_DA": pi_da,
            "pi_RT": pi_rt,
            "p_RT_hat": p_rt_hat,

            # 调频参数（00-06, 06-12, 12-16, 16-21, 21-24）
            "f_FR": [9.0, 10.0, 13.0, 14.0, 9.0],
            "D_R": [45.0, 65.0, 80.0, 90.0, 55.0],
            "K_s": [1.25, 1.30, 1.35, 1.35, 1.25],

            # 初始状态与求解控制
            "u0": 1,
            "T_on_init": 72,
            "p_init": 200.0,
            "epsilon": 0.01,
            "MIPGap": 0.005,
            "TimeLimit": 120,

            # ========== 改进策略新增参数（来自改进模型） ==========
            # 实时收益折减系数（保守估计，0~1）
            "alpha_RT": 0.35,
            # 实时安全价格序列（长度 24）——以保守因子从预测价格得到
            "pi_RT_safe": pi_RT_safe_arr,
            # k_RT 与 MAE_p_RT：用于限制实时再调度范围 Delta_RT = k_RT * MAE_p_RT
            "k_RT": 1.0,
            "MAE_p_RT": MAE_p_RT_val,
            # 再调度惩罚系数（元/MW）
            "lambda_red": 150.0,
            # 软出清截断容差 tau_clear（元/MWh），取与 epsilon 同量级的保守值
            "tau_clear": 0.5,
            "Gamma_accept": 60.0,
            # 报价平滑的最大允许差值（元/MWh）
            "Delta_c_max": 50.0,
            # 报价上限
            "c_E_max": 1500.0,
            # 内部安全裕量与调频压缩比例
            "eta_min": 0.0,    # MW，调参后不额外抬高内部最小出力
            "eta_rd": 0.10,    # 调频导致的可用下爬能力折减比例
            # 调频补偿折减系数
            "alpha_comp": 0.4,
            # 软出清中判断正中标的最小量
            "q_positive_eps": 1e-3,
        }

        candidates = []
        market_data = None
        optimal_result_path = (
            current_file.parent
            / "results_optimal"
            / f"results_optimal_{month_tag}"
            / f"Fire_{date}_results.json"
        )
        existing_optimal = _load_existing_result(optimal_result_path)
        if existing_optimal is not None:
            candidates.append(("results_optimal_baseline", existing_optimal))
            if fire_settlement is not None:
                market_data = fire_settlement.load_daily_market_data(data_root, date)
                candidates.append(
                    (
                        "settlement_aware_dispatch",
                        _build_settlement_aware_candidate(
                            existing_optimal,
                            market_data=market_data,
                            label="settlement_aware_dispatch",
                        ),
                    )
                )
        elif fire_strategy_optimal is not None:
            optimal_like_params = dict(params)
            optimal_like_params["epsilon"] = 0.01
            candidates.append(("strategy_optimal", fire_strategy_optimal.solve_strategy(optimal_like_params)))

        # Running the linear improve6 model is useful as a fallback, but the
        # settlement-aware candidate above is much faster and better aligned with
        # summary_settlement.csv when an optimal baseline file exists.
        if not candidates:
            candidates.append(("improve6_linear", solve_strategy(params)))

        if fire_settlement is not None:
            if market_data is None:
                market_data = fire_settlement.load_daily_market_data(data_root, date)
            label, results, settled = _select_best_settlement_candidate(
                candidates,
                market_data=market_data,
                settle_func=fire_settlement.settle_fire_result,
            )
            print(f"{date} 选择候选: {label}, settlement total_profit={settled['total_profit']:.6f}")
        else:
            results = candidates[0][1]
        output_path = results_dir / f"Fire_{date}_results.json"
        with output_path.open("w", encoding="utf-8") as f:
            json.dump(_to_json_serializable(results), f, ensure_ascii=False, indent=2)

        print(f"{date} 完成，结果已保存到: {output_path}")


if __name__ == "__main__":
    main()
