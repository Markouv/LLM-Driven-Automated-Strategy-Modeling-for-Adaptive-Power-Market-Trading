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

        # 改进模型参数（建议[1]~[5]）
        bias_DA       : float, 日前电价预测系统偏差校正量 (元/MWh), 推荐 5.24
        MAE_DA        : float, 日前电价预测 MAE (元/MWh), 推荐 77.87
        epsilon_DA    : float, 日前出清判定安全带 (元/MWh), 推荐 max(10, 0.15*MAE_DA)=12
        sigma_DA      : float, 日前电价预测误差尺度 RMSE (元/MWh), 推荐 91.31
        kappa_DA      : float, 鲁棒折减系数, 推荐 0.7
        Gamma_accept  : float, 连续接受量价格缓冲尺度 (元/MWh), 推荐 80
        beta_up       : float, 上调补偿收益折减系数, 推荐 0.6
        beta_dn       : float, 下调补偿收益折减系数, 推荐 0.4
        epsilon_c     : float, 边际报价近似分母保护项, 默认 1e-6

        # 求解参数 (可选)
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

    # [改动1] 新增日前价格校偏、鲁棒折减、连续接受缓冲与补偿风险折减参数
    bias_DA = float(params.get("bias_DA", 5.24))
    MAE_DA = float(params.get("MAE_DA", 77.87))
    epsilon_DA = float(params.get("epsilon_DA", max(10.0, 0.15 * MAE_DA)))
    sigma_DA = float(params.get("sigma_DA", 91.31))
    kappa_DA = float(params.get("kappa_DA", 0.7))
    Gamma_accept = float(params.get("Gamma_accept", 80.0))
    beta_up = float(params.get("beta_up", 0.6))
    beta_dn = float(params.get("beta_dn", 0.4))
    epsilon_c = float(params.get("epsilon_c", 1e-6))

    pi_DA_adj = np.asarray(pi_DA, dtype=float) - bias_DA
    pi_DA_robust = pi_DA_adj - kappa_DA * sigma_DA

    if Gamma_accept <= 0:
        raise ValueError("Gamma_accept 必须为正。")
    if epsilon_c <= 0:
        raise ValueError("epsilon_c 必须为正。")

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

    # [改动2] 新增连续接受变量 a_{t,m}，替代原 z/delta 离散出清结构
    a = model.addVars(T, M, lb=0.0, ub=1.0, vtype=GRB.CONTINUOUS, name="a")

    # --- 中间变量：各段中标出力 ---
    p_seg = model.addVars(T, M, lb=0.0, vtype=GRB.CONTINUOUS, name="p_seg")

    # --- 中间变量：总出力 ---
    p = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="p")

    # [改动2] 新增连续偏差分解变量 n_t, d_t；删除原 p_rt / p_rt_inc 结构
    n_dev = model.addVars(T, lb=-GRB.INFINITY, vtype=GRB.CONTINUOUS, name="n_dev")
    d_abs = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="d_abs")

    # --- 调频量价补偿辅助变量 ---
    Q_over = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="Q_over")
    Q_under = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="Q_under")

    # 补偿价差辅助变量
    comp_up_spread = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="comp_up_spread")
    comp_dn_spread = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="comp_dn_spread")

    # 边际段报价辅助变量: c_marginal_t = 接受段加权平均报价近似值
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
        model.addConstr(
            p_prev - p[t] <= RD * u[t] + P_min_s[s] * w[t],
            name=f"C10_ramp_down_{t}"
        )

    # ----- 2.5 报价曲线约束 -----

    # (C11) 价格单调递增
    for m in range(M - 1):
        model.addConstr(c_E[m] <= c_E[m + 1], name=f"C11_monotone_{m}")

    # (C12) W_m 为固定输入参数，且 sum(W_m)=P_max_s-P_min_s 已在预处理校验。

    # ----- 2.6 日前出清的鲁棒连续接受量约束 -----

    # [改动3] 用连续接受比例 a_{t,m} 替代原 z/delta 离散出清逻辑
    # (C14') 0 <= a_{t,m} <= u_t
    for t in T_set:
        for m in M_set:
            model.addConstr(a[t, m] <= u[t], name=f"C14p_accept_ub_u_{t}_{m}")

    # (C15') a_{t,m+1} <= a_{t,m}
    for t in T_set:
        for m in range(M - 1):
            model.addConstr(a[t, m + 1] <= a[t, m], name=f"C15p_accept_monotone_{t}_{m}")

    # (C16'a) a_{t,m} <= (tilde_pi_DA_t - c_m^E + epsilon_DA + Gamma_accept) / Gamma_accept
    for t in T_set:
        for m in M_set:
            model.addConstr(
                a[t, m] <= (pi_DA_robust[t] - c_E[m] + epsilon_DA + Gamma_accept) / Gamma_accept,
                name=f"C16pa_accept_price_ub_{t}_{m}"
            )

    # (C17') p_t^m = W_m * a_{t,m}
    for t in T_set:
        for m in M_set:
            model.addConstr(p_seg[t, m] == W_seg[m] * a[t, m], name=f"C17p_p_seg_def_{t}_{m}")

    # (C18') p_t = P_min * u_t + sum_m p_t^m
    for t in T_set:
        s = s_of_t[t]
        model.addConstr(
            p[t] == P_min_s[s] * u[t] + gp.quicksum(p_seg[t, m] for m in M_set),
            name=f"C18p_total_output_{t}"
        )

    # ----- 2.7 调频市场约束 -----

    # (C19) 调频预留容量上限
    for s in S_set:
        model.addConstr(
            r_up[s] + r_dn[s] <= (P_max_s[s] - P_min_s[s]) * x[s],
            name=f"C19_fr_cap_{s}"
        )

    # (C20) 调频预留压缩现货出力空间
    for t in T_set:
        s = s_of_t[t]
        model.addConstr(
            p[t] <= (P_max_s[s] - r_up[s]) * u[t],
            name=f"C20a_fr_ub_{t}"
        )
        model.addConstr(
            p[t] >= (P_min_s[s] + r_dn[s]) * u[t],
            name=f"C20b_fr_lb_{t}"
        )

    # (C21) 基本调峰能力保障
    for s in S_set:
        model.addConstr(
            P_max_s[s] - P_min_s[s] - r_up[s] - r_dn[s] >= 0.35 * P_rated * x[s],
            name=f"C21_peak_shaving_{s}"
        )

    # (C22) 调频参与前提——全时段在线
    for s in S_set:
        for t in T_s[s]:
            model.addConstr(x[s] <= u[t], name=f"C22_fr_online_{s}_{t}")

    # ----- 偏差分解与补偿计算辅助约束 -----

    # [改动4] 按改进策略使用连续偏差分解 n_t, d_t, Q_over, Q_under
    # d_abs appears in a maximizing compensation term, so lower-bound-only abs
    # constraints would leave the model unbounded. Enforce d_abs = |n_dev|.
    q_dev_max = (float(np.max(np.abs(p_RT_hat))) + P_rated) * delta_t
    b_dev_pos = model.addVars(T, vtype=GRB.BINARY, name="b_dev_pos")
    model.update()
    for t in T_set:
        model.addConstr(
            n_dev[t] == (p_RT_hat[t] - p[t]) * delta_t,
            name=f"C23_net_dev_{t}",
        )
        model.addConstr(d_abs[t] >= n_dev[t], name=f"C24a_d_abs_{t}")
        model.addConstr(d_abs[t] >= -n_dev[t], name=f"C24b_d_abs_{t}")
        model.addConstr(n_dev[t] <= q_dev_max * b_dev_pos[t], name=f"C24c_dev_pos_{t}")
        model.addConstr(n_dev[t] >= -q_dev_max * (1 - b_dev_pos[t]), name=f"C24d_dev_neg_{t}")
        model.addConstr(d_abs[t] <= n_dev[t] + q_dev_max * (1 - b_dev_pos[t]), name=f"C24e_d_abs_pos_{t}")
        model.addConstr(d_abs[t] <= -n_dev[t] + q_dev_max * b_dev_pos[t], name=f"C24f_d_abs_neg_{t}")
        model.addConstr(d_abs[t] <= q_dev_max, name=f"C24g_d_abs_ub_{t}")
        model.addConstr(Q_over[t] == 0.5 * (d_abs[t] + n_dev[t]), name=f"C25a_q_over_{t}")
        model.addConstr(Q_under[t] == 0.5 * (d_abs[t] - n_dev[t]), name=f"C25b_q_under_{t}")
        model.addConstr(Q_over[t] <= q_dev_max, name=f"C25c_q_over_ub_{t}")
        model.addConstr(Q_under[t] <= q_dev_max, name=f"C25d_q_under_ub_{t}")

    # [改动4] 用连续接受比例的加权平均近似边际报价：
    # c_marginal[t] * (sum a + epsilon_c) = sum c_E[m] * a[t,m]
    for t in T_set:
        accept_sum = gp.quicksum(a[t, m] for m in M_set)
        weighted_price = gp.quicksum(c_E[m] * a[t, m] for m in M_set)
        model.addQConstr(
            c_marginal[t] * (accept_sum + epsilon_c) == weighted_price,
            name=f"C26_c_marginal_{t}",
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

    # R_comp = Q * spread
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

    # [改动5] 实时偏差结算改为 pi_RT * (p_RT_hat - p) * delta_t
    Pi_RT = gp.quicksum(
        pi_RT[t] * n_dev[t] for t in T_set
    )

    # 3.3 调频里程收益
    Pi_FR = gp.quicksum(
        x[s] * f_FR[s] * D_R[s] * K_s_param[s] for s in S_set
    )

    # [改动5] 补偿收益加入风险折减系数 beta_up / beta_dn
    Pi_comp = gp.quicksum(
        beta_up * R_comp_up[t] + beta_dn * R_comp_dn[t] for t in T_set
    )

    # [改动5] 发电燃料成本按最小技术出力 + 各报价段实际发电量分段成本计
    C_gen = gp.quicksum(
        (
            MC[0] * P_min_s[s_of_t[t]] * u[t]
            + gp.quicksum(MC[m] * p_seg[t, m] for m in M_set)
        )
        * delta_t
        for t in T_set
    )

    # 3.6 启动费用
    C_start = C_SU * gp.quicksum(v[t] for t in T_set)

    # 3.7 空载费用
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
    c_e_val = np.array([c_E[m].X for m in M_set])
    p_min_s_val = np.array([P_min_s[s] for s in S_set])
    p_max_s_val = np.array([P_max_s[s] for s in S_set])
    x_val = np.array([int(round(x[s].X)) for s in S_set])
    r_up_val = np.array([r_up[s].X for s in S_set])
    r_dn_val = np.array([r_dn[s].X for s in S_set])
    p_seg_val = np.array([[p_seg[t, m].X for m in M_set] for t in T_set])
    a_val = np.array([[a[t, m].X for m in M_set] for t in T_set])
    q_over_val = np.array([Q_over[t].X for t in T_set])
    q_under_val = np.array([Q_under[t].X for t in T_set])
    n_dev_val = np.array([n_dev[t].X for t in T_set])
    d_abs_val = np.array([d_abs[t].X for t in T_set])
    c_marginal_val = np.array([c_marginal[t].X for t in T_set])

    pi_da_hourly = pi_DA_arr * p_val * delta_t
    pi_rt_hourly = pi_RT_arr * n_dev_val

    cap_up_val = 1.2 * P_base
    floor_dn_val = 0.85 * P_base
    pi_comp_hourly_raw = np.zeros(T)
    pi_comp_hourly_adj = np.zeros(T)
    r_comp_up_val = np.zeros(T)
    r_comp_dn_val = np.zeros(T)
    for t in T_set:
        cap_up = min(c_marginal_val[t], cap_up_val)
        floor_dn = max(c_marginal_val[t], floor_dn_val)
        comp_up_spread = max(0.0, cap_up - pi_RT_arr[t])
        comp_dn_spread = max(0.0, pi_RT_arr[t] - floor_dn)
        r_comp_up_val[t] = q_over_val[t] * comp_up_spread
        r_comp_dn_val[t] = q_under_val[t] * comp_dn_spread
        pi_comp_hourly_raw[t] = r_comp_up_val[t] + r_comp_dn_val[t]
        pi_comp_hourly_adj[t] = beta_up * r_comp_up_val[t] + beta_dn * r_comp_dn_val[t]

    c_gen_hourly = np.array(
        [
            (
                MC[0] * p_min_s_val[s_of_t[t]] * u_val[t]
                + np.sum(np.asarray(MC) * p_seg_val[t])
            )
            * delta_t
            for t in T_set
        ]
    )

    pi_da_total = float(Pi_DA.getValue())
    pi_rt_total = float(Pi_RT.getValue())
    pi_fr_total = float(Pi_FR.getValue())
    pi_comp_total = float(np.sum(pi_comp_hourly_adj))
    pi_comp_total_raw = float(np.sum(pi_comp_hourly_raw))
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
                "pi_DA": pi_DA_arr[t],
                "pi_DA_adj": float(pi_DA_adj[t]),
                "pi_DA_robust": float(pi_DA_robust[t]),
                "pi_RT": pi_RT_arr[t],
                "p_RT_hat": p_RT_hat_arr[t],
                "n_dev": n_dev_val[t],
                "d_abs": d_abs_val[t],
                "Q_over": q_over_val[t],
                "Q_under": q_under_val[t],
                "c_marginal": c_marginal_val[t],
                "R_comp_up": r_comp_up_val[t],
                "R_comp_dn": r_comp_dn_val[t],
                "Pi_DA": pi_da_hourly[t],
                "Pi_RT": pi_rt_hourly[t],
                "Pi_comp_raw": pi_comp_hourly_raw[t],
                "Pi_comp": pi_comp_hourly_adj[t],
                "C_gen": c_gen_hourly[t],
                "fm_period": s_of_t[t],
                "segments": [
                    {
                        "segment_index": m + 1,
                        "bid_quantity": w_val[m],
                        "segment_lb": float(p_seg_lb[m]),
                        "segment_ub": float(p_seg_ub[m]),
                        "bid_price": c_e_val[m],
                        "accept_ratio": a_val[t, m],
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
        "c_E": c_e_val,
        "W": w_val,
        "R_range": r_range_val,
        "P_min_s": p_min_s_val,
        "P_max_s": p_max_s_val,
        "x": x_val,
        "r_up": r_up_val,
        "r_dn": r_dn_val,
        "a": a_val,
        "p_seg": p_seg_val,
        "n_dev": n_dev_val,
        "d_abs": d_abs_val,
        "Q_over": q_over_val,
        "Q_under": q_under_val,
        "c_marginal": c_marginal_val,
        "pi_DA": pi_DA_arr,
        "pi_DA_adj": pi_DA_adj,
        "pi_DA_robust": pi_DA_robust,
        "pi_RT": pi_RT_arr,
        "p_RT_hat": p_RT_hat_arr,
        "hourly_results": hourly_results,
        "fm_period_results": fm_period_results,
        "revenue_breakdown": {
            "Pi_DA": pi_da_total,
            "Pi_RT": pi_rt_total,
            "Pi_FR": pi_fr_total,
            "Pi_comp_raw": pi_comp_total_raw,
            "Pi_comp": pi_comp_total,
            "C_gen": c_gen_total,
            "C_start": c_start_total,
            "C_NL_total": c_nl_total,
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


def main():
    current_file = Path(__file__).resolve()
    project_root = _workspace.WorkspacePath(_workspace.PROJECT_ROOT)
    data_root = (project_root / _workspace.resolve_path('code/data/market_data/SHANXI'))

    start_date = "20250118"
    end_date = "20250312"
    date_list = [d.strftime("%Y%m%d") for d in pd.date_range(start=start_date, end=end_date, freq="D")]
    print(f"Running {len(date_list)} day(s): {start_date} -> {end_date}")

    for date in date_list:
        month_tag = date[:6]
        price_path = data_root / "price" / month_tag / f"{date}.csv"
        load_path = data_root / "load" / month_tag / f"{date}.csv"
        results_dir = current_file.parent / "results_forecast_improve5" / f"results_forecast_improve5_{month_tag}"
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

            # 改进模型参数（strategy_refined_20260621_131733）
            "bias_DA": 5.24,        # 建议[4]：日前电价预测系统偏差校正量
            "MAE_DA": 77.87,        # 建议[4]：日前电价预测 MAE
            "epsilon_DA": 12.0,     # 建议[4]：出清判定安全带 max(10, 0.15*MAE_DA)
            "sigma_DA": 91.31,      # 建议[1]：日前电价预测误差尺度 (RMSE)
            "kappa_DA": 0.7,        # 建议[1]：鲁棒折减系数
            "Gamma_accept": 80.0,   # 建议[2]：连续接受量价格缓冲尺度
            "beta_up": 0.6,         # 建议[5]：上调补偿收益折减系数
            "beta_dn": 0.4,         # 建议[5]：下调补偿收益折减系数
            "epsilon_c": 1e-6,      # 边际报价近似分母保护项

            "MIPGap": 0.005,
            "TimeLimit": 3600,
        }

        candidates = [("continuous_improve5", solve_strategy(params))]
        if fire_strategy_optimal is not None:
            optimal_like_params = dict(params)
            optimal_like_params["epsilon"] = 0.01
            candidates.append(("discrete_optimal_like", fire_strategy_optimal.solve_strategy(optimal_like_params)))

        if fire_settlement is not None:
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
