"""
电力市场策略模型归因分析器
基于对偶分析的预测误差敏感性诊断
"""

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
import argparse
import io
from datetime import datetime
from dataclasses import dataclass, field
from typing import Dict, List, Tuple, Optional, Any
from contextlib import redirect_stdout
import json
import re
import zipfile
import xml.etree.ElementTree as ET
Path = _workspace.WorkspacePath
import sys
import gurobipy as gp
import numpy as np
from gurobipy import GRB

try:
    from attribution.code.llm.uncertainty_analyze.tools import (
        compute_basic_metrics,
        analyze_error_distribution,
        analyze_temporal_patterns,
        analyze_conditional_accuracy,
        assess_usability,
        analyze_cross_correlations,
    )
except ModuleNotFoundError:
    sys.path.append(str(_workspace.CODE_ROOT))
    from attribution.code.llm.uncertainty_analyze.tools import (
        compute_basic_metrics,
        analyze_error_distribution,
        analyze_temporal_patterns,
        analyze_conditional_accuracy,
        assess_usability,
        analyze_cross_correlations,
    )
    
_FIRE_CODE_DIR = (
    _workspace.WorkspacePath(_workspace.resolve_path('code/attribution/code/strategies/SHANXI/thermal'))
)
if str(_FIRE_CODE_DIR) not in sys.path:
    sys.path.insert(0, str(_FIRE_CODE_DIR))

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

    # --- 中间变量：出清逻辑 ---
    z = model.addVars(T, M, vtype=GRB.BINARY, name="z")        # z_{t,m} 完全中标
    delta = model.addVars(T, M, vtype=GRB.BINARY, name="delta")  # delta_{t,m} 边际段

    # --- 中间变量：各段中标出力 ---
    p_seg = model.addVars(T, M, lb=0.0, vtype=GRB.CONTINUOUS, name="p_seg")

    # --- 中间变量：总出力 ---
    p = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="p")

    # --- 实时实际上网出力：仅在线时段交付 p_RT_hat，停机时为 0 ---
    p_rt = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="p_rt")
    p_rt_inc = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="p_rt_inc")

    # --- 调频量价补偿辅助变量 ---
    # Q_over_t = max(0, p_rt_t - p_t) * delta_t
    # Q_under_t = max(0, p_t - p_rt_t) * delta_t
    Q_over = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="Q_over")
    Q_under = model.addVars(T, lb=0.0, vtype=GRB.CONTINUOUS, name="Q_under")

    # 补偿价差辅助变量
    # comp_up_spread_t = [min(c_{m*(t)}, 1.2*P_base) - pi_RT_t]^+
    # comp_dn_spread_t = [pi_RT_t - max(c_{m*(t)}, 0.85*P_base)]^+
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
        model.addConstr(
            p_prev - p[t] <= RD * u[t] + P_min_s[s] * w[t],
            name=f"C10_ramp_down_{t}"
        )

    # ----- 2.5 报价曲线约束 -----

    # (C11) 价格单调递增
    for m in range(M - 1):
        model.addConstr(c_E[m] <= c_E[m + 1], name=f"C11_monotone_{m}")

    # (C12) W_m 为固定输入参数，且 sum(W_m)=P_max_s-P_min_s 已在预处理校验。

    # ----- 2.6 出清逻辑约束 -----

    # (C13) 完全中标判定: z_{t,m} = 1 iff c_m^E < pi_DA_t
    for t in T_set:
        for m in M_set:
            # pi_DA_t - c_m >= epsilon => z = 1
            # pi_DA_t - c_m <= BigM * z
            model.addConstr(
                pi_DA[t] - c_E[m] <= BigM * z[t, m],
                name=f"C13a_clear_{t}_{m}"
            )
            # pi_DA_t - c_m >= epsilon + (epsilon - BigM) * (1 - z)
            # => pi_DA_t - c_m >= epsilon - (BigM - epsilon) * (1 - z)
            model.addConstr(
                pi_DA[t] - c_E[m] >= epsilon - (BigM - epsilon) * (1 - z[t, m]),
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
    # u=0 时 p_rt=0；u=1 时 p_rt=p_RT_hat（预期实时交付，需付对应燃料成本）
    mc_inc = float(np.mean(MC[1:])) if M > 1 else float(MC[0])
    for t in T_set:
        s = s_of_t[t]
        p_max_t = P_max_s[s]
        p_min_t = P_min_s[s]
        model.addConstr(p_rt[t] <= p_max_t * u[t], name=f"C17b_p_rt_ub_u_{t}")
        model.addConstr(
            p_rt[t] <= p_RT_hat[t] + p_max_t * (1 - u[t]),
            name=f"C17b_p_rt_eq_hat_ub_{t}",
        )
        model.addConstr(
            p_rt[t] >= p_RT_hat[t] - p_max_t * (1 - u[t]),
            name=f"C17b_p_rt_eq_hat_lb_{t}",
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

    # 策略 3.4：Q_over = max(0, p_rt - p)*Δt, Q_under = max(0, p - p_rt)*Δt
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

    # R_comp = Q * spread，与策略 3.4 精确口径一致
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

    # 3.2 实时偏差结算：仅在线时段有实际上网 p_rt，停机时 p_rt=0
    Pi_RT = gp.quicksum(
        pi_RT[t] * (p_rt[t] - p[t]) * delta_t for t in T_set
    )

    # 3.3 调频里程收益
    Pi_FR = gp.quicksum(
        x[s] * f_FR[s] * D_R[s] * K_s_param[s] for s in S_set
    )

    # 3.4 调频量价补偿
    Pi_comp = gp.quicksum(R_comp_up[t] + R_comp_dn[t] for t in T_set)

    # 3.5 发电燃料成本：按实际上网出力 p_rt 计（在线交付 p_RT_hat 对应燃料）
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
    p_rt_val = np.array([p_rt[t].X for t in T_set])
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
    pi_rt_hourly = pi_RT_arr * (p_rt_val - p_val) * delta_t

    cap_up_val = 1.2 * P_base
    floor_dn_val = 0.85 * P_base
    pi_comp_hourly = np.zeros(T)
    for t in T_set:
        cm = float(np.dot(delta_val[t], c_e_val))
        cap_up = min(cm, cap_up_val)
        floor_dn = max(cm, floor_dn_val)
        comp_up_spread = max(0.0, cap_up - pi_RT_arr[t])
        comp_dn_spread = max(0.0, pi_RT_arr[t] - floor_dn)
        pi_comp_hourly[t] = (
            q_over_val[t] * comp_up_spread + q_under_val[t] * comp_dn_spread
        )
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
                "pi_DA": pi_DA_arr[t],
                "pi_RT": pi_RT_arr[t],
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
        "_model": model,
        "u": u_val,
        "v": v_val,
        "w": w_onoff_val,
        "p": p_val,
        "p_rt": p_rt_val,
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
        },
    }
    return results

FIRE_MARKET_FORECAST_KEYS = frozenset({
    "pi_DA",
    "pi_RT",
    "p_RT_hat",
    "f_FR",
    "D_R",
    "K_s",
})


# 第一部分：数据结构定义

@dataclass
class SolveState:
    """优化求解状态（提取Gurobi模型的关键信息）"""
    
    # 决策变量值
    decision_vars: Dict[str, np.ndarray]
    # 目标函数值
    objective_value: float
    
    # 约束对偶乘子（影子价格）
    constraint_duals: Dict[str, np.ndarray]
    
    # 约束松弛量
    constraint_slacks: Dict[str, np.ndarray]
    
    # 约束紧绷状态（布尔数组）
    constraint_binding: Dict[str, np.ndarray]
    
    # 求解状态
    status: str
    
    # 输入数据（用于追溯）
    boundary_conditions: Dict

@dataclass
class ConstraintSensitivity:
    """单个约束的敏感性分析结果"""
    
    constraint_name: str
    
    # 对偶乘子变化
    dual_max_change: float
    dual_mean_change: float
    dual_change_series: np.ndarray
    
    # 活跃集变化
    binding_change: int  # 紧绷时段数变化
    newly_active_periods: List[int]  # 预测场景额外紧绷的时段
    newly_inactive_periods: List[int]  # 真实场景才紧绷的时段
    
    # 松弛量变化
    slack_max_change_ratio: float
    slack_mean_change_ratio: float
    
    # 敏感性评分（0-1，越大越敏感）
    sensitivity_score: float
    
    # 诊断和建议
    diagnosis: str
    recommendation: str
    priority: str  # 'HIGH', 'MEDIUM', 'LOW'

@dataclass
class AttributionResult:
    """完整的归因分析结果"""
    
    # 输入误差
    forecast_errors: Dict[str, Dict]
    forecast_bias_analysis: Dict[str, Any]
    
    # 求解状态对比
    state_predicted: SolveState
    state_actual: SolveState
    
    # 约束敏感性排名
    constraint_sensitivities: List[ConstraintSensitivity]
    
    # 决策变化归因
    decision_attribution: Dict
    
    # 目标函数分解
    objective_breakdown: Dict
    
    # 改进建议
    improvement_suggestions: List[Dict]
    
    # 汇总指标
    summary: Dict
  
  
# 第二部分：状态提取器
  
class GurobiStateExtractor:
    """从Gurobi模型中提取求解状态（支持MIP）"""
    
    @staticmethod
    def extract_state(model: Any,
                      boundary_conditions: Dict) -> SolveState:
        """
        提取求解状态
        对MIP模型自动执行Fix-and-Solve获取对偶乘子
        """
        
        if isinstance(model, dict):
            model = model.get("_model")
            if model is None:
                raise ValueError("结果字典缺少 `_model` 字段，无法提取 Gurobi 求解状态")

        if model.Status != GRB.OPTIMAL:
            raise ValueError(f"模型未求得最优解，状态码: {model.Status}")
        
        # 判断是否为MIP
        is_mip = model.IsMIP
        
        if is_mip:
            # MIP模型：固定整数变量后重新求解LP获取对偶乘子
            lp_model = GurobiStateExtractor._build_fixed_lp(model)
        else:
            lp_model = model
        
        # 提取决策变量
        decision_vars = GurobiStateExtractor._extract_decision_vars(model)
        
        # 从LP中提取对偶信息
        constraint_duals, constraint_slacks, constraint_binding = \
            GurobiStateExtractor._extract_dual_info(lp_model)
        
        # 清理临时LP模型
        if is_mip:
            lp_model.dispose()
        
        return SolveState(
            decision_vars=decision_vars,
            objective_value=model.ObjVal,
            constraint_duals=constraint_duals,
            constraint_slacks=constraint_slacks,
            constraint_binding=constraint_binding,
            status='optimal',
            boundary_conditions=boundary_conditions
        )
    
    @staticmethod
    def _build_fixed_lp(mip_model: gp.Model) -> gp.Model:
        """
        构建固定整数变量后的LP模型
        
        Step 1: 复制MIP模型
        Step 2: 将所有整数/二进制变量固定为MIP最优值
        Step 3: 将变量类型改为连续型
        Step 4: 求解LP
        """
        
        # 复制模型（不影响原始MIP模型）
        lp_model = mip_model.copy()
        lp_model.setParam('OutputFlag', 0)  # 静默求解
        
        # 遍历所有变量
        for var in lp_model.getVars():
            original_var = mip_model.getVarByName(var.VarName)
            
            if var.VType in (GRB.BINARY, GRB.INTEGER):
                # 获取MIP最优值
                mip_value = original_var.X
                
                # 固定变量：将上下界都设为MIP最优值
                var.LB = mip_value
                var.UB = mip_value
                
                # 将变量类型改为连续型（使LP可以提取对偶）
                var.VType = GRB.CONTINUOUS
        
        # 更新模型
        lp_model.update()
        
        # 求解固定后的LP
        lp_model.optimize()
        
        if lp_model.Status != GRB.OPTIMAL:
            raise ValueError(
                f"Fix-and-Solve LP 求解失败，状态码: {lp_model.Status}。"
                f"可能原因：MIP 最优解在 LP 固定后变为不可行（数值精度问题）。"
            )
        
        return lp_model
    
    @staticmethod
    def _extract_decision_vars(model: gp.Model) -> Dict[str, np.ndarray]:
        """从MIP模型中提取决策变量值"""
        
        decision_vars = {}
        
        for var in model.getVars():
            var_name = var.VarName
            # 解析变量名：dispatch[0] → base_name='dispatch', index=0
            if '[' in var_name:
                base_name = var_name.split('[')[0]
            else:
                base_name = var_name
            
            if base_name not in decision_vars:
                decision_vars[base_name] = []
            decision_vars[base_name].append(var.X)
        
        # 转为numpy数组
        for key in decision_vars:
            decision_vars[key] = np.array(decision_vars[key])
        
        return decision_vars
    
    @staticmethod
    def _extract_dual_info(lp_model: gp.Model) -> Tuple[Dict, Dict, Dict]:
        """从LP模型中提取对偶乘子、松弛量、紧绷状态"""
        
        constraint_duals = {}
        constraint_slacks = {}
        constraint_binding = {}
        
        for constr in lp_model.getConstrs():
            constr_name = constr.ConstrName
            
            # 解析约束名：energy_balance[0] → base_name='energy_balance'
            if '[' in constr_name:
                base_name = constr_name.split('[')[0]
            else:
                base_name = constr_name
            
            if base_name not in constraint_duals:
                constraint_duals[base_name] = []
                constraint_slacks[base_name] = []
                constraint_binding[base_name] = []
            
            # 对偶乘子：带有PWL/SOS等结构时，部分约束可能无法提供Pi
            try:
                dual_value = constr.Pi
            except AttributeError:
                dual_value = np.nan
            constraint_duals[base_name].append(dual_value)
            
            # 松弛量
            try:
                slack_value = constr.Slack
            except AttributeError:
                slack_value = np.nan
            constraint_slacks[base_name].append(slack_value)
            
            # 是否紧绷
            constraint_binding[base_name].append(
                (not np.isnan(slack_value)) and abs(slack_value) < 1e-4
            )
        
        # 转为numpy数组
        for key in constraint_duals:
            constraint_duals[key] = np.array(constraint_duals[key])
            constraint_slacks[key] = np.array(constraint_slacks[key])
            constraint_binding[key] = np.array(constraint_binding[key])
        
        return constraint_duals, constraint_slacks, constraint_binding
        
        
# 第三部分：约束敏感性分析器
        
class ConstraintSensitivityAnalyzer:
    """约束敏感性分析器"""
    
    def __init__(self, tight_threshold: float = 1e-4):
        self.tight_threshold = tight_threshold

    @staticmethod
    def _aligned_arrays(*arrays: np.ndarray) -> List[np.ndarray]:
        """Trim arrays to a shared length so downstream diffs stay well-defined."""
        min_len = min((len(arr) for arr in arrays), default=0)
        return [np.asarray(arr[:min_len]) for arr in arrays]

    def analyze_constraint(self,
                          constraint_name: str,
                          state_pred: SolveState,
                          state_true: SolveState) -> ConstraintSensitivity:
        """
        分析单个约束的敏感性
        
        Args:
            constraint_name: 约束名称
            state_pred: 预测值输入的求解状态
            state_true: 真实值输入的求解状态
        
        Returns:
            ConstraintSensitivity: 该约束的敏感性分析结果
        """
        
        # 提取对偶乘子
        dual_pred = state_pred.constraint_duals.get(constraint_name, np.array([]))
        dual_true = state_true.constraint_duals.get(constraint_name, np.array([]))
        
        if len(dual_pred) == 0 or len(dual_true) == 0:
            return self._empty_sensitivity(constraint_name)

        dual_pred, dual_true = self._aligned_arrays(dual_pred, dual_true)
        if len(dual_pred) == 0:
            return self._empty_sensitivity(constraint_name)
        
        # 对偶变化
        finite_dual_mask = np.isfinite(dual_pred) & np.isfinite(dual_true)
        if np.any(finite_dual_mask):
            dual_change = dual_true[finite_dual_mask] - dual_pred[finite_dual_mask]
            dual_abs_change = np.abs(dual_change)
            dual_max_change = float(np.max(dual_abs_change))
            dual_mean_change = float(np.mean(dual_abs_change))
        else:
            dual_change = np.array([], dtype=float)
            dual_max_change = 0.0
            dual_mean_change = 0.0
        
        # 活跃集分析
        binding_pred = state_pred.constraint_binding.get(constraint_name, np.array([], dtype=bool))
        binding_true = state_true.constraint_binding.get(constraint_name, np.array([], dtype=bool))
        binding_pred, binding_true = self._aligned_arrays(binding_pred, binding_true)
        
        binding_count_pred = np.sum(binding_pred)
        binding_count_true = np.sum(binding_true)
        binding_change = int(binding_count_pred - binding_count_true)
        
        # 找出活跃集变化的时段
        newly_active = np.where(binding_pred & ~binding_true)[0].tolist()
        newly_inactive = np.where(~binding_pred & binding_true)[0].tolist()
        
        # 松弛量变化
        slack_pred = state_pred.constraint_slacks.get(constraint_name, np.array([]))
        slack_true = state_true.constraint_slacks.get(constraint_name, np.array([]))
        slack_pred, slack_true = self._aligned_arrays(slack_pred, slack_true)
        finite_slack_mask = np.isfinite(slack_pred) & np.isfinite(slack_true)
        if np.any(finite_slack_mask):
            slack_change_ratio = (
                (slack_true[finite_slack_mask] - slack_pred[finite_slack_mask]) /
                (np.abs(slack_pred[finite_slack_mask]) + 1e-6)
            )
            slack_abs_change = np.abs(slack_change_ratio)
            slack_max_change_ratio = float(np.max(slack_abs_change))
            slack_mean_change_ratio = float(np.mean(slack_abs_change))
        else:
            slack_change_ratio = np.array([], dtype=float)
            slack_max_change_ratio = 0.0
            slack_mean_change_ratio = 0.0
        
        # 计算敏感性评分（综合指标）
        sensitivity_score = self._compute_sensitivity_score(
            dual_max_change, dual_mean_change,
            binding_change, slack_max_change_ratio
        )
        
        # 生成诊断和建议
        diagnosis, recommendation, priority = self._generate_diagnosis(
            constraint_name, sensitivity_score, dual_max_change,
            binding_change, newly_active, newly_inactive
        )
        if not np.any(finite_dual_mask):
            dual_note = "LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算"
            diagnosis = f"{diagnosis}；{dual_note}" if diagnosis else dual_note
        
        return ConstraintSensitivity(
            constraint_name=constraint_name,
            dual_max_change=dual_max_change,
            dual_mean_change=dual_mean_change,
            dual_change_series=dual_change,
            binding_change=binding_change,
            newly_active_periods=newly_active,
            newly_inactive_periods=newly_inactive,
            slack_max_change_ratio=slack_max_change_ratio,
            slack_mean_change_ratio=slack_mean_change_ratio,
            sensitivity_score=sensitivity_score,
            diagnosis=diagnosis,
            recommendation=recommendation,
            priority=priority
        )
    
    def _compute_sensitivity_score(self,dual_max: float,
                                   dual_mean: float,
                                   binding_change: int,
                                   slack_change: float) -> float:
        """计算综合敏感性评分（0-1）"""

        dual_max = float(np.nan_to_num(dual_max, nan=0.0, posinf=1e9, neginf=0.0))
        slack_change = float(np.nan_to_num(slack_change, nan=0.0, posinf=1.0, neginf=0.0))

        # 归一化各指标
        dual_score = min(max(dual_max, 0.0) / 100.0, 1.0) * 0.4
        binding_score = min(abs(binding_change) / 5.0, 1.0) * 0.3
        slack_score = min(max(slack_change, 0.0), 1.0) * 0.3

        return float(min(max(dual_score + binding_score + slack_score, 0.0), 1.0))
    
    def _generate_diagnosis(self,
                           constraint_name: str,
                           score: float,
                           dual_change: float,
                           binding_change: int,
                           newly_active: List[int],
                           newly_inactive: List[int]) -> Tuple[str, str, str]:
        """生成诊断与建议文本。"""
        
        diagnosis_parts = []
        recommendations = []
        
        # 对偶变化诊断
        if dual_change > 50:
            diagnosis_parts.append(
                f"对偶乘子最大变化为 {dual_change:.1f}，预测误差显著改变了该约束的边际价值"
            )
        
        # 活跃集变化诊断
        if binding_change > 0:
            diagnosis_parts.append(
                f"预测场景比真实场景多 {binding_change} 个时段处于紧约束状态"
            )
            if newly_active:
                diagnosis_parts.append(f"新增紧约束时段: {newly_active}")
            recommendations.append("约束可能过紧，建议适度放宽")
        elif binding_change < 0:
            diagnosis_parts.append(
                f"真实场景比预测场景多 {abs(binding_change)} 个时段处于紧约束状态"
            )
            recommendations.append("预测误差掩盖了该约束的必要性，建议增加安全裕量")
        
        # 优先级判断
        if score > 0.7:
            priority = 'HIGH'
            recommendations.append("高优先级改进项")
        elif score > 0.4:
            priority = 'MEDIUM'
        else:
            priority = 'LOW'
        
        diagnosis = '；'.join(diagnosis_parts) if diagnosis_parts else "敏感性较低"
        recommendation = '；'.join(recommendations) if recommendations else "当前阶段暂无建议"
        
        return diagnosis, recommendation, priority
    
    def _empty_sensitivity(self, constraint_name: str) -> ConstraintSensitivity:
        """Return an empty sensitivity result."""
        return ConstraintSensitivity(
            constraint_name=constraint_name,
            dual_max_change=0.0,
            dual_mean_change=0.0,
            dual_change_series=np.array([]),
            binding_change=0,
            newly_active_periods=[],
            newly_inactive_periods=[],
            slack_max_change_ratio=0.0,
            slack_mean_change_ratio=0.0,
            sensitivity_score=0.0,
            diagnosis="未找到该约束或无可用数据",
            recommendation="无",
            priority='LOW'
        )
       
       
# 第四部分：策略模型归因分析器

class StrategyModelAttributor:
    """策略模型归因分析器（主类）"""
    
    def __init__(self, solve_function):
        """
        Args:
            solve_function: 策略求解函数，签名为 solve_generator_bidding_strategy(boundary_conditions)
                返回已求解的Gurobi模型
        """
        self.solve_function = solve_function
        self.extractor = GurobiStateExtractor()
        self.sensitivity_analyzer = ConstraintSensitivityAnalyzer()

    @staticmethod
    def _is_numeric_scalar(x: Any) -> bool:
        return isinstance(x, (int, float, np.integer, np.floating)) and not isinstance(x, bool)

    def _flatten_numeric_leaves(self, obj: Any, prefix: str = "") -> Dict[str, np.ndarray]:
        out: Dict[str, np.ndarray] = {}

        if isinstance(obj, dict):
            for k, v in obj.items():
                next_prefix = f"{prefix}.{k}" if prefix else str(k)
                out.update(self._flatten_numeric_leaves(v, next_prefix))
            return out

        if self._is_numeric_scalar(obj):
            out[prefix] = np.array([float(obj)], dtype=float)
            return out

        if isinstance(obj, (list, tuple, np.ndarray)):
            arr = np.array(obj)
            if arr.dtype != object:
                try:
                    arr = arr.astype(float)
                    out[prefix] = arr.reshape(-1)
                    if arr.ndim == 2 and arr.shape[1] > 1:
                        for col_idx in range(arr.shape[1]):
                            out[f"{prefix}[:,{col_idx}]"] = arr[:, col_idx].reshape(-1)
                    return out
                except Exception:
                    pass

            for i, v in enumerate(obj):
                next_prefix = f"{prefix}[{i}]"
                out.update(self._flatten_numeric_leaves(v, next_prefix))
            return out

        return out

    @staticmethod
    def _market_forecast_key(feature_name: str) -> str:
        return feature_name.split("[", 1)[0].split(".", 1)[0]

    def _collect_comparable_numeric_series(self,
                                           pred_cond: Dict,
                                           true_cond: Dict) -> Dict[str, Dict[str, np.ndarray]]:
        pred_flat = self._flatten_numeric_leaves(pred_cond)
        true_flat = self._flatten_numeric_leaves(true_cond)

        comparable: Dict[str, Dict[str, np.ndarray]] = {}
        for key in sorted(set(pred_flat.keys()) & set(true_flat.keys())):
            if self._market_forecast_key(key) not in FIRE_MARKET_FORECAST_KEYS:
                continue

            pred_val = np.asarray(pred_flat[key], dtype=float).reshape(-1)
            true_val = np.asarray(true_flat[key], dtype=float).reshape(-1)

            if pred_val.shape != true_val.shape or pred_val.size == 0:
                continue
            if np.allclose(pred_val, true_val, equal_nan=True):
                continue

            finite_mask = np.isfinite(pred_val) & np.isfinite(true_val)
            if not finite_mask.any():
                continue

            comparable[key] = {
                "predicted": pred_val[finite_mask],
                "actual": true_val[finite_mask],
            }

        return comparable

    @staticmethod
    def _infer_feature_role(feature_name: str) -> str:
        base = feature_name.split("[", 1)[0].split(".", 1)[0]
        if base in ("pi_DA", "pi_RT", "f_FR"):
            return "目标函数系数"
        if base == "p_RT_hat":
            return "约束阈值基准"
        if base in ("D_R", "K_s"):
            return "决策参考信号"
        if base.startswith("P_E_hat") or base.startswith("P_AS_hat"):
            return "目标函数系数"
        if "unit_params" in feature_name:
            return "约束阈值基准"
        return "决策参考信号"

    @staticmethod
    def _priority_label(priority: str) -> str:
        return {"HIGH": "高", "MEDIUM": "中", "LOW": "低"}.get(priority, priority)

    @classmethod
    def _translate_usability(cls, usability: Dict[str, Any]) -> Dict[str, Any]:
        grade = usability.get("grade", "未知")
        return {
            "grade": grade,
            "grade_identifier": grade,
            "rationale": usability.get("rationale", ""),
            "failed_criteria": usability.get("failed_criteria", []),
            "recommended_action": usability.get("recommended_action", ""),
            "model_role": usability.get("model_role", ""),
        }

    def _compute_forecast_bias_analysis(self,
                                        pred_cond: Dict,
                                        true_cond: Dict) -> Dict[str, Any]:
        comparable = self._collect_comparable_numeric_series(pred_cond, true_cond)
        return self._compute_forecast_bias_analysis_from_comparable(comparable)

    def _compute_forecast_bias_analysis_from_comparable(self,
                                                        comparable: Dict[str, Dict[str, np.ndarray]]) -> Dict[str, Any]:
        per_feature: Dict[str, Dict[str, Any]] = {}
        cross_feature_inputs: List[Dict[str, Any]] = []

        for feature_name, series in comparable.items():
            pred = np.asarray(series["predicted"], dtype=float).reshape(-1)
            actual = np.asarray(series["actual"], dtype=float).reshape(-1)

            if pred.size < 2:
                continue

            basic = compute_basic_metrics(feature_name, pred.tolist(), actual.tolist())
            distribution = analyze_error_distribution(feature_name, pred.tolist(), actual.tolist())
            temporal = analyze_temporal_patterns(feature_name, pred.tolist(), actual.tolist(), timestamps=None)
            conditional = analyze_conditional_accuracy(feature_name, pred.tolist(), actual.tolist())
            usability_raw = assess_usability(
                feature_name,
                self._infer_feature_role(feature_name),
                basic,
                distribution,
            )
            usability_raw["model_role"] = self._infer_feature_role(feature_name)
            usability = self._translate_usability(usability_raw)

            per_feature[feature_name] = {
                "basic_metrics": basic,
                "error_distribution": distribution,
                "temporal_patterns": temporal,
                "conditional_accuracy": conditional,
                "usability": usability,
            }
            cross_feature_inputs.append({
                "feature_name": feature_name,
                "prediected": pred.tolist(),
                "actual": actual.tolist(),
            })

        cross_feature = {}
        if len(cross_feature_inputs) >= 2:
            try:
                cross_feature = analyze_cross_correlations(cross_feature_inputs)
            except Exception as e:
                cross_feature = {"error": f"跨特征相关性分析失败: {e}"}

        ranked = sorted(
            per_feature.items(),
            key=lambda item: item[1]["basic_metrics"]["RMSE"],
            reverse=True,
        )
        non_normal = [
            name for name, payload in per_feature.items()
            if not payload["error_distribution"]["normality_test"]["is_normal"]
        ]
        heavy_tail = [
            name for name, payload in per_feature.items()
            if payload["error_distribution"]["heavy_tail_detected"]
        ]
        unreliable = [
            name for name, payload in per_feature.items()
            if payload["usability"]["grade"] in ("不可靠", "失效")
        ]

        return {
            "per_feature": per_feature,
            "cross_feature_correlation": cross_feature,
            "summary": {
                "n_features_analyzed": len(per_feature),
                "worst_feature_by_rmse": ranked[0][0] if ranked else None,
                "worst_feature_rmse": ranked[0][1]["basic_metrics"]["RMSE"] if ranked else 0.0,
                "non_normal_features": non_normal,
                "heavy_tail_features": heavy_tail,
                "unreliable_features": unreliable,
            },
        }
    
    def attribute(self,
                  predicted_conditions: Dict,
                  actual_conditions: Dict) -> AttributionResult:
        """
        Run attribution analysis.
        
        Args:
            predicted_conditions: Predicted boundary conditions
            actual_conditions: Actual boundary conditions
        
        Returns:
            AttributionResult: Full attribution analysis result
        """
        
        print("=" * 60)
        print("开始归因分析...")
        print("=" * 60)
        
        # Step 1: solve both scenarios
        print("\n[1/5] 求解预测场景与真实场景...")
        model_pred = self.solve_function(predicted_conditions)
        model_true = self.solve_function(actual_conditions)
        
        state_pred = self.extractor.extract_state(model_pred, predicted_conditions)
        state_true = self.extractor.extract_state(model_true, actual_conditions)
        
        print(f"  预测场景目标值: {state_pred.objective_value:.2f}")
        print(f"  真实场景目标值: {state_true.objective_value:.2f}")
        print(f"  目标值差异: {state_true.objective_value - state_pred.objective_value:.2f}")
        
        # Step 2: compute forecast errors
        print("\n[2/5] 计算预测误差...")
        forecast_errors = self._compute_forecast_errors(
            predicted_conditions, actual_conditions
        )
        forecast_bias_analysis = self._compute_forecast_bias_analysis(
            predicted_conditions, actual_conditions
        )

        # Step 3: constraint sensitivity analysis
        print("\n[3/5] 分析约束敏感性...")
        constraint_sensitivities = self._analyze_all_constraints(
            state_pred, state_true
        )

        # Step 4: attribute decision changes
        print("\n[4/5] 归因决策变化...")
        decision_attribution = self._attribute_decision_changes(
            state_pred, state_true, constraint_sensitivities
        )

        # Step 5: generate improvement suggestions
        print("\n[5/5] 生成改进建议...")
        improvement_suggestions = self._generate_improvements(
            constraint_sensitivities, forecast_errors
        )

        objective_breakdown = self._breakdown_objective(state_pred, state_true)

        summary = self._create_summary(
            state_pred, state_true, constraint_sensitivities, forecast_errors
        )
        
        print("\n归因分析完成。")
        return AttributionResult(
            forecast_errors=forecast_errors,
            forecast_bias_analysis=forecast_bias_analysis,
            state_predicted=state_pred,
            state_actual=state_true,
            constraint_sensitivities=constraint_sensitivities,
            decision_attribution=decision_attribution,
            objective_breakdown=objective_breakdown,
            improvement_suggestions=improvement_suggestions,
            summary=summary
        )
        
    def _compute_forecast_errors(self,
                                 pred_cond: Dict,
                                 true_cond: Dict) -> Dict[str, Dict]:
        """
        Compute forecast error statistics.
        
        Args:
            pred_cond: Predicted boundary conditions
            true_cond: Actual boundary conditions
        
        Returns:
            Dict: Forecast error statistics for each variable
        """
        comparable = self._collect_comparable_numeric_series(pred_cond, true_cond)
        errors = self._compute_forecast_errors_from_comparable(comparable)
        if not comparable:
            print("  警告：未找到可比较的数值字段")
            return errors

        for key, err in errors.items():
            print(
                f"  {key}: MAE={err['mae']:.2f}, "
                f"bias={err['bias']:+.2f}, "
                f"MAPE={err['mape']:.1f}%"
            )

        return errors

    def _compute_forecast_errors_from_comparable(self,
                                                 comparable: Dict[str, Dict[str, np.ndarray]]) -> Dict[str, Dict]:
        errors = {}
        if not comparable:
            return errors

        for key, series in comparable.items():
            pred_val = np.asarray(series["predicted"], dtype=float).reshape(-1)
            true_val = np.asarray(series["actual"], dtype=float).reshape(-1)

            # 计算误差
            error = pred_val - true_val
            abs_error = np.abs(error)
            rel_error = error / (np.abs(true_val) + 1e-6)

            errors[key] = {
                'mae': float(np.mean(abs_error)),
                'rmse': float(np.sqrt(np.mean(error ** 2))),
                'mape': float(np.mean(np.abs(rel_error)) * 100),
                'bias': float(np.mean(error)),
                'max_error': float(np.max(abs_error)),
                'std': float(np.std(error)),
                'error_series': np.atleast_1d(error).tolist(),
            }

        return errors
    
    def _analyze_all_constraints(self,
                                 state_pred: SolveState,
                                 state_true: SolveState) -> List[ConstraintSensitivity]:
        """
        Analyze sensitivity for all constraints.
        
        Args:
            state_pred: Solve state under predicted inputs
            state_true: Solve state under actual inputs
        
        Returns:
            List[ConstraintSensitivity]: Constraints sorted by sensitivity score
        """
        
        # 获取所有约束名称（两个状态的并集）
        all_constraints = set(state_pred.constraint_duals.keys()) | \
                         set(state_true.constraint_duals.keys())
        
        sensitivities = []
        
        for constraint_name in sorted(all_constraints):
            # 调用约束敏感性分析器
            sensitivity = self.sensitivity_analyzer.analyze_constraint(
                constraint_name, state_pred, state_true
            )
            sensitivities.append(sensitivity)
            
            # 打印高敏感性约束
            if sensitivity.sensitivity_score > 0.3:
                print(f"  {constraint_name}: "
                      f"敏感性={sensitivity.sensitivity_score:.3f}, "
                      f"优先级={self._priority_label(sensitivity.priority)}, "
                      f"对偶变化={sensitivity.dual_max_change:.2f}")
        
        # 按敏感性评分降序排序
        sensitivities.sort(key=lambda x: x.sensitivity_score, reverse=True)
        
        return sensitivities
        
    def _attribute_decision_changes(self,
                                    state_pred: SolveState,
                                    state_true: SolveState,
                                    sensitivities: List[ConstraintSensitivity]) -> Dict:
        """
        决策变化归因
        
        核心思路：
          决策变量的变化 = Σ 各约束对偶乘子变化 × 约束对决策的影响系数
          通过对比预测/真实场景的对偶乘子，找出主导决策变化的约束
        """
        attribution = {}
        
        for var_name, val_pred in state_pred.decision_vars.items():
            if var_name not in state_true.decision_vars:
                continue
            
            val_true = state_true.decision_vars[var_name]
            decision_change = val_true - val_pred
            
            # 计算每个约束对该决策变化的解释程度
            # 方法：对偶乘子变化越大，对决策变化的解释力越强
            constraint_contributions = {}
            total_dual_change = 0.0
            
            for s in sensitivities:
                if len(s.dual_change_series) == 0:
                    continue
                
                # 对偶变化与决策变化的内积（方向一致性）
                if len(s.dual_change_series) == len(decision_change):
                    contribution = float(np.dot(
                        np.abs(s.dual_change_series),
                        np.abs(decision_change)
                    ))
                else:
                    # 时序长度不匹配时（如爬坡约束比容量约束少一个时段）
                    # 取较短的长度做对齐
                    min_len = min(len(s.dual_change_series), len(decision_change))
                    contribution = float(np.dot(
                        np.abs(s.dual_change_series[:min_len]),
                        np.abs(decision_change[:min_len])
                    ))
                
                constraint_contributions[s.constraint_name] = contribution
                total_dual_change += contribution
            
            # 归一化为贡献占比
            if total_dual_change > 1e-6:
                contribution_ratios = {
                    k: v / total_dual_change
                    for k, v in constraint_contributions.items()
                }
            else:
                contribution_ratios = {
                    k: 0.0 for k in constraint_contributions
                }
            
            # 找出主导约束
            dominant_constraint = max(
                contribution_ratios.items(),
                key=lambda x: x[1]
            ) if contribution_ratios else ('未知', 0.0)
            
            attribution[var_name] = {
                # 决策变化的基本统计
                'max_change': float(np.max(np.abs(decision_change))),
                'mean_change': float(np.mean(np.abs(decision_change))),
                'change_series': decision_change.tolist(),
                
                # 约束贡献分解
                'constraint_contributions': contribution_ratios,
                
                # 主导约束
                'dominant_constraint': dominant_constraint[0],
                'dominant_contribution_ratio': dominant_constraint[1],
            }
        
        return attribution
    
    def _generate_improvements(self,
                               sensitivities: List[ConstraintSensitivity],
                               forecast_errors: Dict) -> List[Dict]:
        """
        Generate strategy-model improvement suggestions based on
        constraint sensitivity and forecast error.
        """
        suggestions = []
        
        for s in sensitivities:
            
            if s.sensitivity_score < 0.3:
                # 敏感性低，跳过
                continue
            
            suggestion = {
                'constraint': s.constraint_name,
                'priority': s.priority,
                'sensitivity_score': round(s.sensitivity_score, 3),
                'evidence': {},
                'actions': [],
            }
            
            # ── 证据1：约束活跃集变化 ──────────────────────────────
            if s.binding_change > 0:
                # 预测场景比真实场景更多时段紧绷
                # → 预测误差使约束"误触发"
                # → 约束可能过紧，或需要引入预测误差裕量
                suggestion['evidence']['active_set'] = (
                    f"预测场景额外紧约束 {s.binding_change} 个时段"
                    f"（时段 {s.newly_active_periods}），预测误差导致约束被过早触发"
                )
                suggestion['actions'].append({
                    'type': 'relax_constraint',
                    'description': (
                        f"适度放宽 {s.constraint_name} 的边界，"
                        f"为预测误差留出缓冲空间"
                    ),
                    'direction': '放宽约束',
                })
                
            elif s.binding_change < 0:
                # 真实场景比预测场景更多时段紧绷
                # → 预测误差掩盖了约束的必要性
                # → 需要在约束中引入保守裕量
                suggestion['evidence']['active_set'] = (
                    f"真实场景额外紧约束 {abs(s.binding_change)} 个时段"
                    f"（时段 {s.newly_inactive_periods}），预测误差掩盖了该约束的必要性"
                )
                suggestion['actions'].append({
                    'type': 'add_safety_margin',
                    'description': (
                        f"在 {s.constraint_name} 中增加安全裕量，"
                        f"防止预测误差导致约束被忽视"
                    ),
                    'direction': '收紧约束',
                })
            
            # ── 证据2：对偶乘子变化 ──────────────────────────────
            if s.dual_max_change > 50:
                suggestion['evidence']['dual_change'] = (
                    f"对偶乘子最大变化 {s.dual_max_change:.1f}，"
                    f"平均变化 {s.dual_mean_change:.1f}，"
                    f"预测误差显著改变了该约束的边际价值"
                )
                suggestion['actions'].append({
                    'type': 'robust_objective',
                    'description': (
                        f"在目标函数中引入与 {s.constraint_name} 相关的鲁棒性惩罚项，"
                        f"降低对预测误差的敏感性"
                    ),
                    'direction': '目标函数改进',
                })
            
            # ── 证据3：结合预测误差方向 ──────────────────────────────
            # 找出与该约束最相关的预测误差来源
            related_error = self._find_related_forecast_error(
                s, forecast_errors
            )
            if related_error:
                error_key, error_info = related_error
                suggestion['evidence']['forecast_error'] = (
                    f"相关预测误差: {error_key}，"
                    f"偏差={error_info['bias']:+.2f}，"
                    f"MAE={error_info['mae']:.2f}"
                )
                
                # 根据误差方向细化建议
                if error_info['bias'] > 0:
                    suggestion['actions'].append({
                        'type': 'asymmetric_adjustment',
                        'description': (
                            f"{error_key} 存在系统性高估（偏差 {error_info['bias']:+.2f}）；"
                            f"在 {s.constraint_name} 中引入非对称裕量，"
                            f"为高估留出更多缓冲"
                        ),
                        'direction': '非对称约束',
                    })
                elif error_info['bias'] < 0:
                    suggestion['actions'].append({
                        'type': 'asymmetric_adjustment',
                        'description': (
                            f"{error_key} 存在系统性低估（偏差 {error_info['bias']:+.2f}）；"
                            f"在 {s.constraint_name} 中引入非对称裕量，"
                            f"为低估留出更多缓冲"
                        ),
                        'direction': '非对称约束',
                    })
            
            suggestions.append(suggestion)
        
        # 按优先级排序
        priority_order = {'HIGH': 0, 'MEDIUM': 1, 'LOW': 2}
        suggestions.sort(key=lambda x: priority_order.get(x['priority'], 3))
        
        return suggestions
    
    def _find_related_forecast_error(self,
                                     sensitivity: ConstraintSensitivity,
                                     forecast_errors: Dict) -> Optional[Tuple]:
        """
        找出与某个约束最相关的预测误差来源
        
        思路：
          对偶乘子变化序列与预测误差序列做相关性分析
          相关性最高的预测变量就是该约束的主要误差来源
        """
        if len(sensitivity.dual_change_series) == 0:
            return None
        
        best_corr = 0.0
        best_error = None
        
        for error_key, error_info in forecast_errors.items():
            error_series = np.array(error_info['error_series'])
            dual_change = sensitivity.dual_change_series
            
            # 对齐长度
            min_len = min(len(error_series), len(dual_change))
            if min_len < 3:
                continue
            
            # 计算相关系数
            corr = np.corrcoef(
                error_series[:min_len],
                dual_change[:min_len]
            )[0, 1]
            
            if np.isnan(corr):
                continue
            
            if abs(corr) > abs(best_corr):
                best_corr = corr
                best_error = (error_key, error_info)
        
        # 相关性阈值：>0.4才认为有关联
        if abs(best_corr) > 0.4 and best_error is not None:
            return best_error
        
        return None
    
    def _create_summary(self,
                        state_pred: SolveState,
                        state_true: SolveState,
                        sensitivities: List[ConstraintSensitivity],
                        forecast_errors: Dict) -> Dict:
        """生成归因汇总"""
        
        # 目标值差异
        obj_diff = state_true.objective_value - state_pred.objective_value
        
        # 高敏感性约束
        high_sensitivity = [
            s for s in sensitivities if s.priority == 'HIGH'
        ]
        medium_sensitivity = [
            s for s in sensitivities if s.priority == 'MEDIUM'
        ]
        
        # 最敏感的约束
        top_constraint = sensitivities[0] if sensitivities else None
        
        # 预测误差最大的变量
        worst_forecast = max(
            forecast_errors.items(),
            key=lambda x: x[1]['mae']
        ) if forecast_errors else None
        
        # 约束活跃集总体变化
        total_binding_change = sum(
            abs(s.binding_change) for s in sensitivities
        )
        
        return {
            # 目标值对比
            'objective_pred': round(state_pred.objective_value, 2),
            'objective_true': round(state_true.objective_value, 2),
            'objective_diff': round(obj_diff, 2),
            'objective_diff_pct': round(obj_diff / (abs(state_pred.objective_value) + 1e-6) * 100, 2),
            
            # 约束敏感性汇总
            'n_high_sensitivity_constraints': len(high_sensitivity),
            'n_medium_sensitivity_constraints': len(medium_sensitivity),
            'top_sensitive_constraint': top_constraint.constraint_name if top_constraint else None,
            'top_sensitivity_score': round(top_constraint.sensitivity_score, 3) if top_constraint else 0,
            'total_binding_change': total_binding_change,
            
            # 预测误差汇总
            'worst_forecast_variable': worst_forecast[0] if worst_forecast else None,
            'worst_forecast_mae': round(worst_forecast[1]['mae'], 2) if worst_forecast else 0,
            
            # 总体诊断
            'overall_diagnosis': self._overall_diagnosis(
                high_sensitivity, obj_diff, forecast_errors
            ),
        }
    
    def _overall_diagnosis(self,
                           high_sensitivity: List[ConstraintSensitivity],
                           obj_diff: float,
                           forecast_errors: Dict) -> str:
        """Generate the overall diagnosis text."""
        
        parts = []
        
        if abs(obj_diff) < 1e-3:
            parts.append("策略模型对预测误差具有鲁棒性，目标值几乎不受影响")
            return '；'.join(parts)
        
        if high_sensitivity:
            constraint_names = [s.constraint_name for s in high_sensitivity[:3]]
            parts.append(
                f"高敏感约束: {constraint_names}；"
                f"这些约束在预测误差下会显著影响决策"
            )
        
        if forecast_errors:
            max_bias_key = max(
                forecast_errors.items(),
                key=lambda x: abs(x[1]['bias'])
            )
            parts.append(
                f"{max_bias_key[0]} 系统性偏差最大"
                f"（{max_bias_key[1]['bias']:+.2f}），是约束敏感性的主要触发因素"
            )
        
        return '；'.join(parts) if parts else "需要进一步分析"
    
    def _breakdown_objective(self,
                             state_pred: SolveState,
                             state_true: SolveState) -> Dict:
        """
        目标函数分解对比
        
        注意：具体分解项依赖于策略模型的目标函数结构
        这里通过决策变量的变化来间接推断各项贡献
        """
        breakdown = {}
        
        for var_name in state_pred.decision_vars:
            if var_name not in state_true.decision_vars:
                continue
            
            val_pred = state_pred.decision_vars[var_name]
            val_true = state_true.decision_vars[var_name]
            
            breakdown[var_name] = {
                'mean_pred': float(np.mean(val_pred)),
                'mean_true': float(np.mean(val_true)),
                'total_pred': float(np.sum(val_pred)),
                'total_true': float(np.sum(val_true)),
                'total_change': float(np.sum(val_true) - np.sum(val_pred)),
                'change_pct': float(
                    (np.sum(val_true) - np.sum(val_pred)) /
                    (abs(np.sum(val_pred)) + 1e-6) * 100
                ),
            }
        
        return breakdown
    
    def _print_forecast_analysis_sections(self,
                                          forecast_errors: Dict[str, Dict],
                                          forecast_bias_analysis: Dict[str, Any]) -> None:
        max_feature_reports = 12

        print(f"\n[预测误差统计]")
        for key, err in forecast_errors.items():
            print(f"  {key}: MAE={err['mae']:.2f}, "
                  f"偏差={err['bias']:+.2f}, "
                  f"MAPE={err['mape']:.1f}%")

        bias_summary = forecast_bias_analysis.get("summary", {})
        bias_features = forecast_bias_analysis.get("per_feature", {})
        ranked_features = sorted(
            bias_features.items(),
            key=lambda item: item[1]["basic_metrics"]["RMSE"],
            reverse=True,
        )
        print(f"\n[预测-真实偏差统计分析]")
        print(f"  分析特征数: {bias_summary.get('n_features_analyzed', 0)}")
        if bias_summary.get("worst_feature_by_rmse"):
            print(
                f"  RMSE 最差特征: {bias_summary['worst_feature_by_rmse']} "
                f"(RMSE={bias_summary['worst_feature_rmse']:.2f})"
            )
        if bias_summary.get("non_normal_features"):
            print(f"  非正态特征: {bias_summary['non_normal_features']}")
        if bias_summary.get("heavy_tail_features"):
            print(f"  厚尾特征: {bias_summary['heavy_tail_features']}")
        if bias_summary.get("unreliable_features"):
            print(f"  不可靠特征: {bias_summary['unreliable_features']}")

        shown_features = ranked_features[:max_feature_reports]
        print(
            f"  展示前 {len(shown_features)} / {len(ranked_features)} 个特征偏差报告"
        )
        for feature_name, payload in shown_features:
            basic = payload["basic_metrics"]
            dist = payload["error_distribution"]
            temporal = payload["temporal_patterns"]
            conditional = payload["conditional_accuracy"]
            usability = payload["usability"]
            normality = dist["normality_test"]

            print(f"\n  [特征] {feature_name}")
            print(
                f"    精度: MAE={basic['MAE']:.2f}, RMSE={basic['RMSE']:.2f}, "
                f"MAPE={basic['MAPE']:.2f}%, MBE={basic['MBE']:+.2f}, R2={basic['R2']:.3f}"
            )
            print(
                f"    分布: 标准差={dist['error_std']:.2f}, 偏度={dist['skewness']:+.2f}, "
                f"峰度={dist['kurtosis']:+.2f}, "
                f"{normality['test_name']} p={normality['p_value']:.4f}, "
                f"正态={normality['is_normal']}"
            )
            print(
                f"    分位数: P5={dist['percentiles']['P5']:.2f}, "
                f"P50={dist['percentiles']['P50']:.2f}, "
                f"P95={dist['percentiles']['P95']:.2f}, "
                f"厚尾={dist['heavy_tail_detected']} "
                f"(极端比例={dist['extreme_ratio']:.2f}%)"
            )
            print(
                f"    时序: 序列相关={temporal['is_serially_correlated']}, "
                f"趋势={temporal['trend']} ({temporal['trend_slope']:+.2f})"
            )
            print(
                f"    条件精度: 高波动MAPE={conditional['high_volatility_mape']:.2f}%, "
                f"平稳MAPE={conditional['calm_mape']:.2f}%, "
                f"方向准确率={conditional['direction_prediction_accuracy']:.2f}%"
            )
            print(
                f"    可用性: {usability['grade_identifier']} | "
                f"{usability['rationale']} | 建议: {usability['recommended_action']}"
            )

        cross_feature = forecast_bias_analysis.get("cross_feature_correlation", {})
        compound_pairs = cross_feature.get("compound_risk_feature_pairs", []) if isinstance(cross_feature, dict) else []
        if compound_pairs:
            print(f"\n[跨特征误差相关性]")
            for pair in compound_pairs[:5]:
                feature_pair = pair.get("特征组合", ["unknown_a", "unknown_b"])
                print(
                    f"  {feature_pair[0]} × {feature_pair[1]}: "
                    f"r={pair['误差相关系数']:+.3f}, "
                    f"联合风险={pair['联合不利情景概率']:.3f}"
                )

    def _print_report_body(self,
                           result: AttributionResult,
                           include_forecast_analysis: bool = True) -> None:
        """Print the detailed report body shared by single and batch reports."""
        max_improvement_suggestions = 150

        s = result.summary
        print(f"\n[目标值对比]")
        print(f"  预测场景: {s['objective_pred']:,.2f}")
        print(f"  真实场景: {s['objective_true']:,.2f}")
        print(f"  差异: {s['objective_diff']:+,.2f} ({s['objective_diff_pct']:+.1f}%)")

        if include_forecast_analysis:
            self._print_forecast_analysis_sections(
                result.forecast_errors,
                result.forecast_bias_analysis,
            )

        print(f"\n[约束敏感性排名 (Top 5)]")
        for i, sens in enumerate(result.constraint_sensitivities[:5]):
            print(f"\n  [{i+1}] {sens.constraint_name}")
            print(f"      敏感性评分: {sens.sensitivity_score:.3f} | 优先级: {self._priority_label(sens.priority)}")
            print(f"      对偶变化: 最大={sens.dual_max_change:.2f}, 平均={sens.dual_mean_change:.2f}")
            print(f"      活跃集变化: {sens.binding_change:+d} 个时段")
            if sens.newly_active_periods:
                print(f"      预测场景新增紧约束时段: {sens.newly_active_periods}")
            if sens.newly_inactive_periods:
                print(f"      真实场景新增紧约束时段: {sens.newly_inactive_periods}")
            print(f"      诊断: {sens.diagnosis}")

        print(f"\n[决策变化归因]")
        for var_name, attr in result.decision_attribution.items():
            print(f"\n  {var_name}:")
            print(f"    最大变化: {attr['max_change']:.2f}, "
                  f"平均变化: {attr['mean_change']:.2f}")
            print(f"    主导约束: {attr['dominant_constraint']} "
                  f"(贡献占比 {attr['dominant_contribution_ratio']*100:.1f}%)")

        print(f"\n[改进建议]")
        priority_icons = {'HIGH': '🔴', 'MEDIUM': '🟡', 'LOW': '🟢'}
        shown_suggestions = result.improvement_suggestions[:max_improvement_suggestions]
        print(
            f"  展示前 {len(shown_suggestions)} / "
            f"{len(result.improvement_suggestions)} 条建议"
        )
        for i, sug in enumerate(shown_suggestions):
            icon = priority_icons.get(sug['priority'], '⚪')
            print(f"\n  {icon} [{self._priority_label(sug['priority'])}] {sug['constraint']}"
                  f" (敏感性={sug['sensitivity_score']:.3f})")
            for evidence_key, evidence_val in sug['evidence'].items():
                print(f"    依据: {evidence_val}")
            for action in sug['actions']:
                print(f"    -> [{action['direction']}] {action['description']}")

        print(f"\n[总体诊断]")
        print(f"  {s['overall_diagnosis']}")

    def print_report(self, result: AttributionResult) -> None:
        """打印归因分析报告。"""
        print("\n" + "=" * 60)
        print("归因分析报告")
        print("=" * 60)
        self._print_report_body(result)
        print("\n" + "=" * 60)
        
class BatchAttributor:
    """
    批量归因分析器。
    对多个历史时段运行归因分析，并汇总重复出现的敏感性模式。
    """
    
    def __init__(self, solve_function):
        self.attributor = StrategyModelAttributor(solve_function)
        self.last_results_by_period: List[Tuple[str, AttributionResult]] = []
        self.last_batch_bias_summary: Dict[str, Any] = {}
        self.last_batch_pooled_forecast_errors: Dict[str, Dict] = {}
        self.last_batch_pooled_bias_analysis: Dict[str, Any] = {}

    @staticmethod
    def _rank_periods_by_objective_impact(
        results_by_period: List[Tuple[str, AttributionResult]]
    ) -> List[Tuple[str, AttributionResult]]:
        return sorted(
            results_by_period,
            key=lambda item: abs(item[1].summary.get("objective_diff", 0.0)),
            reverse=True,
        )

    def _build_pooled_comparable_series(
        self,
        successful_history: List[Tuple[Dict, Dict]]
    ) -> Dict[str, Dict[str, np.ndarray]]:
        pooled: Dict[str, Dict[str, List[np.ndarray]]] = {}

        for pred, true in successful_history:
            comparable = self.attributor._collect_comparable_numeric_series(pred, true)
            for feature_name, series in comparable.items():
                if feature_name not in pooled:
                    pooled[feature_name] = {"predicted": [], "actual": []}
                pooled[feature_name]["predicted"].append(
                    np.asarray(series["predicted"], dtype=float).reshape(-1)
                )
                pooled[feature_name]["actual"].append(
                    np.asarray(series["actual"], dtype=float).reshape(-1)
                )

        merged: Dict[str, Dict[str, np.ndarray]] = {}
        for feature_name, series in pooled.items():
            if not series["predicted"] or not series["actual"]:
                continue
            merged[feature_name] = {
                "predicted": np.concatenate(series["predicted"]),
                "actual": np.concatenate(series["actual"]),
            }

        return merged
    
    def run_batch(self,
                  history: List[Tuple[Dict, Dict]],
                  period_ids: Optional[List[str]] = None) -> pd.DataFrame:
        """
        Run batch attribution.
        
        Args:
            history: [(predicted_conditions, actual_conditions), ...]
            period_ids: List of period identifiers
        
        Returns:
            pd.DataFrame: Summary results
        """
        if period_ids is None:
            period_ids = [f"时段_{i}" for i in range(len(history))]
        
        rows = []
        all_results = []
        successful_results_by_period = []
        successful_history = []
        
        for pid, (pred, true) in zip(period_ids, history):
            print(f"\n{'='*40}")
            print(f"处理时段: {pid}")
            
            try:
                result = self.attributor.attribute(pred, true)
                all_results.append(result)
                successful_results_by_period.append((pid, result))
                successful_history.append((pred, true))
                
                # Build one summary row
                row = {'period': pid}
                row.update(result.summary)

                for i, sens in enumerate(result.constraint_sensitivities[:3]):
                    row[f'top{i+1}_constraint'] = sens.constraint_name
                    row[f'top{i+1}_sensitivity'] = sens.sensitivity_score
                    row[f'top{i+1}_binding_change'] = sens.binding_change
                    row[f'top{i+1}_dual_max_change'] = sens.dual_max_change

                rows.append(row)
                
            except Exception as e:
                print(f"  时段 {pid} 归因失败: {e}")
                rows.append({'period': pid, 'error': str(e)})
        
        df = pd.DataFrame(rows)
        self.last_results_by_period = successful_results_by_period
        self.last_batch_bias_summary = self._build_batch_bias_summary(self.last_results_by_period)
        pooled_comparable = self._build_pooled_comparable_series(successful_history)
        self.last_batch_pooled_forecast_errors = (
            self.attributor._compute_forecast_errors_from_comparable(pooled_comparable)
        )
        self.last_batch_pooled_bias_analysis = (
            self.attributor._compute_forecast_bias_analysis_from_comparable(pooled_comparable)
        )
        
        # Print batch summary
        self._print_batch_summary(df, all_results)
        
        return df

    def _build_batch_bias_summary(self,
                                  results_by_period: List[Tuple[str, AttributionResult]]) -> Dict[str, Any]:
        feature_stats: Dict[str, Dict[str, Any]] = {}

        for period_id, result in results_by_period:
            per_feature = result.forecast_bias_analysis.get("per_feature", {})
            for feature_name, payload in per_feature.items():
                if feature_name not in feature_stats:
                    feature_stats[feature_name] = {
                        "periods": [],
                        "mae": [],
                        "rmse": [],
                        "mbe": [],
                        "normal_count": 0,
                        "heavy_tail_count": 0,
                        "grades": [],
                    }

                basic = payload["basic_metrics"]
                dist = payload["error_distribution"]
                usability = payload["usability"]
                stat = feature_stats[feature_name]
                stat["periods"].append(period_id)
                stat["mae"].append(basic["MAE"])
                stat["rmse"].append(basic["RMSE"])
                stat["mbe"].append(basic["MBE"])
                stat["normal_count"] += int(dist["normality_test"]["is_normal"])
                stat["heavy_tail_count"] += int(dist["heavy_tail_detected"])
                stat["grades"].append(usability["grade"])

        summary_rows = []
        for feature_name, stat in feature_stats.items():
            summary_rows.append({
                "feature_name": feature_name,
                "period_count": len(stat["periods"]),
                "avg_mae": float(np.mean(stat["mae"])),
                "avg_rmse": float(np.mean(stat["rmse"])),
                "avg_mbe": float(np.mean(stat["mbe"])),
                "normal_ratio": float(stat["normal_count"] / max(len(stat["periods"]), 1)),
                "heavy_tail_ratio": float(stat["heavy_tail_count"] / max(len(stat["periods"]), 1)),
                "worst_grade": max(
                    stat["grades"],
                    key=lambda x: ["可靠", "降级", "不可靠", "失效"].index(
                        x if x in ("可靠", "降级", "不可靠", "失效") else "未知"
                    ),
                ) if stat["grades"] else "未知",
            })

        summary_rows.sort(key=lambda row: row["avg_rmse"], reverse=True)
        return {
            "feature_rows": summary_rows,
            "n_periods": len(results_by_period),
        }
    
    def _print_batch_summary(self,
                             df: pd.DataFrame,
                             results: List[AttributionResult]) -> None:
        """Print summary statistics for batch attribution."""
        
        print("\n" + "=" * 60)
        print("批量归因汇总")
        print("=" * 60)

        constraint_freq = {}
        for result in results:
            for sens in result.constraint_sensitivities:
                if sens.priority in ('HIGH', 'MEDIUM'):
                    name = sens.constraint_name
                    if name not in constraint_freq:
                        constraint_freq[name] = {
                            'count': 0,
                            'avg_score': [],
                            'avg_dual_change': [],
                            'total_binding_change': 0,
                        }
                    constraint_freq[name]['count'] += 1
                    constraint_freq[name]['avg_score'].append(sens.sensitivity_score)
                    constraint_freq[name]['avg_dual_change'].append(sens.dual_max_change)
                    constraint_freq[name]['total_binding_change'] += abs(sens.binding_change)
        sorted_constraints = sorted(
            constraint_freq.items(),
            key=lambda x: x[1]['count'],
            reverse=True
        )
        print(f"\n[跨时段高频敏感约束] ({len(results)} 个时段)")
        for name, stats in sorted_constraints[:5]:
            freq_pct = stats['count'] / len(results) * 100
            avg_score = np.mean(stats['avg_score'])
            avg_dual = np.mean(stats['avg_dual_change'])
            print(f"\n  {name}:")
            print(f"    出现频率: {stats['count']}/{len(results)} ({freq_pct:.1f}%)")
            print(f"    平均敏感性: {avg_score:.3f}")
            print(f"    平均对偶变化: {avg_dual:.2f}")
            print(f"    累计活跃集变化: {stats['total_binding_change']} 个时段")

        # Objective-difference statistics
        if 'objective_diff' in df.columns:
            print(f"\n[目标值差异统计]")
            print(f"  均值: {df['objective_diff'].mean():+.2f}")
            print(f"  标准差: {df['objective_diff'].std():.2f}")
            print(f"  最大值: {df['objective_diff'].max():+.2f}")
            print(f"  最小值: {df['objective_diff'].min():+.2f}")

        if self.last_batch_bias_summary.get("feature_rows"):
            print(f"\n[批量预测偏差汇总]")
            for row in self.last_batch_bias_summary["feature_rows"][:10]:
                print(
                    f"  {row['feature_name']}: 平均MAE={row['avg_mae']:.2f}, "
                    f"平均RMSE={row['avg_rmse']:.2f}, 平均MBE={row['avg_mbe']:+.2f}, "
                    f"正态比例={row['normal_ratio']:.2f}, "
                    f"厚尾比例={row['heavy_tail_ratio']:.2f}, "
                    f"最差等级={row['worst_grade']}"
                )

    @staticmethod
    def _print_batch_dataframe_rows(df: pd.DataFrame) -> None:
        """Print every field that would otherwise be written to the batch summary CSV."""
        print(f"\n[批量汇总明细行]")

        if df.empty:
            print("  暂无批量汇总数据。")
            return

        for _, row in df.iterrows():
            period_label = row.get("period", "未知时段")
            print(f"\n  时段: {period_label}")
            for column, value in row.items():
                if column == "period":
                    continue
                if pd.isna(value):
                    continue
                if isinstance(value, (float, np.floating)):
                    print(f"    {column}: {value:.6g}")
                else:
                    print(f"    {column}: {value}")

    @staticmethod
    def _print_remaining_period_constraint_means(
        results_by_period: List[Tuple[str, AttributionResult]]
    ) -> None:
        max_constraints = 150
        print(f"\n[其余时段 Top {max_constraints} 约束归因汇总]")

        if not results_by_period:
            print("  无其余时段。")
            return

        aggregated: Dict[str, Dict[str, Any]] = {}

        for period_id, result in results_by_period:
            for sens in result.constraint_sensitivities:
                name = sens.constraint_name
                if name not in aggregated:
                    aggregated[name] = {
                        "periods": [],
                        "objective_diff_abs": [],
                        "sensitivity_scores": [],
                        "dual_max_changes": [],
                        "dual_mean_changes": [],
                        "binding_changes": [],
                        "slack_max_ratios": [],
                        "slack_mean_ratios": [],
                        "priority_counts": {"HIGH": 0, "MEDIUM": 0, "LOW": 0},
                        "diagnosis_counts": {},
                        "recommendation_counts": {},
                    }

                stats = aggregated[name]
                stats["periods"].append(period_id)
                stats["objective_diff_abs"].append(abs(result.summary.get("objective_diff", 0.0)))
                stats["sensitivity_scores"].append(sens.sensitivity_score)
                stats["dual_max_changes"].append(abs(sens.dual_max_change))
                stats["dual_mean_changes"].append(abs(sens.dual_mean_change))
                stats["binding_changes"].append(abs(sens.binding_change))
                stats["slack_max_ratios"].append(abs(sens.slack_max_change_ratio))
                stats["slack_mean_ratios"].append(abs(sens.slack_mean_change_ratio))
                stats["priority_counts"][sens.priority] = stats["priority_counts"].get(sens.priority, 0) + 1
                stats["diagnosis_counts"][sens.diagnosis] = stats["diagnosis_counts"].get(sens.diagnosis, 0) + 1
                stats["recommendation_counts"][sens.recommendation] = stats["recommendation_counts"].get(sens.recommendation, 0) + 1

        if not aggregated:
            print("  其余时段无可用约束敏感性数据。")
            return

        priority_order = {"HIGH": 3, "MEDIUM": 2, "LOW": 1}
        rows = []
        for constraint_name, stats in aggregated.items():
            dominant_priority = max(
                stats["priority_counts"],
                key=lambda item: priority_order.get(item, 0),
            )
            dominant_diagnosis = max(
                stats["diagnosis_counts"].items(),
                key=lambda item: item[1],
            )[0]
            dominant_recommendation = max(
                stats["recommendation_counts"].items(),
                key=lambda item: item[1],
            )[0]
            rows.append({
                "constraint_name": constraint_name,
                "period_count": len(stats["periods"]),
                "avg_objective_impact_abs": float(np.mean(stats["objective_diff_abs"])),
                "avg_sensitivity": float(np.mean(stats["sensitivity_scores"])),
                "max_sensitivity": float(np.max(stats["sensitivity_scores"])),
                "avg_abs_dual_max_change": float(np.mean(stats["dual_max_changes"])),
                "avg_abs_dual_mean_change": float(np.mean(stats["dual_mean_changes"])),
                "avg_abs_binding_change": float(np.mean(stats["binding_changes"])),
                "avg_abs_slack_max_ratio": float(np.mean(stats["slack_max_ratios"])),
                "avg_abs_slack_mean_ratio": float(np.mean(stats["slack_mean_ratios"])),
                "priority_counts": stats["priority_counts"],
                "dominant_priority": dominant_priority,
                "dominant_diagnosis": dominant_diagnosis,
                "dominant_recommendation": dominant_recommendation,
                "sample_periods": stats["periods"][:5],
            })

        rows.sort(
            key=lambda row: (
                row["avg_sensitivity"],
                row["period_count"],
                row["max_sensitivity"],
            ),
            reverse=True,
        )

        shown_rows = rows[:max_constraints]
        print(
            f"  汇总自 {len(results_by_period)} 个其余时段；"
            f"按平均敏感性展示前 {len(shown_rows)} / {len(rows)} 个约束。"
        )

        for idx, row in enumerate(shown_rows, start=1):
            priority_counts = row["priority_counts"]
            print(f"\n  [{idx}] {row['constraint_name']}")
            print(
                f"    平均敏感性: {row['avg_sensitivity']:.3f} | "
                f"最大敏感性: {row['max_sensitivity']:.3f} | "
                f"主导优先级: {StrategyModelAttributor._priority_label(row['dominant_priority'])}"
            )
            print(
                f"    覆盖时段数: {row['period_count']} | "
                f"平均 |目标值差异|: {row['avg_objective_impact_abs']:,.2f}"
            )
            print(
                f"    平均变化: 对偶最大={row['avg_abs_dual_max_change']:.3f}, "
                f"对偶平均={row['avg_abs_dual_mean_change']:.3f}, "
                f"活跃集={row['avg_abs_binding_change']:.3f}, "
                f"松弛最大比={row['avg_abs_slack_max_ratio']:.3f}, "
                f"松弛平均比={row['avg_abs_slack_mean_ratio']:.3f}"
            )
            print(
                f"    优先级计数: 高={priority_counts.get('HIGH', 0)}, "
                f"中={priority_counts.get('MEDIUM', 0)}, "
                f"低={priority_counts.get('LOW', 0)}"
            )
            print(f"    代表性诊断: {row['dominant_diagnosis']}")
            print(f"    代表性建议: {row['dominant_recommendation']}")
            print(f"    示例时段: {row['sample_periods']}")

    def _print_pooled_forecast_analysis(self) -> None:
        print(f"\n[全时段汇总预测-真实统计分析]")

        if not self.last_batch_pooled_bias_analysis:
            print("  暂无汇总预测分析数据。")
            return

        self.attributor._print_forecast_analysis_sections(
            self.last_batch_pooled_forecast_errors,
            self.last_batch_pooled_bias_analysis,
        )

    def print_batch_report(self, df: pd.DataFrame) -> None:
        print("\n" + "=" * 60)
        print("批量归因分析报告")
        print("=" * 60)

        if not self.last_results_by_period:
            print("无成功的归因结果。")
            return

        print(f"\n[各时段目标值汇总] ({len(self.last_results_by_period)} 个时段)")
        for period_id, result in self.last_results_by_period:
            s = result.summary
            print(
                f"  {period_id}: 目标值差异={s['objective_diff']:+,.2f}, "
                f"最敏感约束={s['top_sensitive_constraint']}, "
                f"最差预测={s['worst_forecast_variable']}"
            )

        print(f"\n[跨时段优化模型归因]")
        self._print_batch_summary(df, [r for _, r in self.last_results_by_period])
        self._print_pooled_forecast_analysis()
        self._print_batch_dataframe_rows(df)

        ranked_results = self._rank_periods_by_objective_impact(self.last_results_by_period)
        detailed_results = ranked_results[:6]
        remaining_results = ranked_results[6:]

        print(
            f"\n[目标影响 Top {len(detailed_results)} 时段详细归因报告]"
        )
        for period_id, result in detailed_results:
            print("\n" + "-" * 60)
            print(
                f"时段 {period_id} 详细归因报告 "
                f"(|目标值差异|={abs(result.summary.get('objective_diff', 0.0)):,.2f})"
            )
            print("-" * 60)
            self.attributor._print_report_body(result, include_forecast_analysis=False)

        self._print_remaining_period_constraint_means(remaining_results)

        print("\n" + "=" * 60)

# ============================================================
# 使用示例
# ============================================================

def _to_json_serializable(obj):
    if isinstance(obj, np.ndarray):   return obj.tolist()
    if isinstance(obj, (np.floating, np.integer)): return obj.item()
    if isinstance(obj, dict):         return {k: _to_json_serializable(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):return [_to_json_serializable(v) for v in obj]
    return obj

def _fire_static_params() -> Dict[str, Any]:
    """与 Fire/strategy_optimal.py main() 中机组与求解参数保持一致。"""
    return {
        "P_rated": 300.0,
        "UT": 24,
        "DT": 8,
        "rho_up": 0.015,
        "rho_dn": 0.015,
        "C_SU": 500000.0,
        "C_NL": 15000.0,
        "MC": [225.0, 232.0, 239.0, 246.0, 253.0, 260.0, 267.0, 274.0, 281.0, 288.0],
        "P_base": 332.0,
        "P_min_s": [0.30 * 300.0] * 5,
        "P_max_s": [300.0] * 5,
        "M": 10,
        "W": [21.0] * 10,
        "f_FR": [9.0, 10.0, 13.0, 14.0, 9.0],
        "D_R": [45.0, 65.0, 80.0, 90.0, 55.0],
        "K_s": [1.25, 1.30, 1.35, 1.35, 1.25],
        "u0": 1,
        "T_on_init": 72,
        "p_init": 200.0,
        "epsilon": 0.01,
        "MIPGap": 0.005,
        "TimeLimit": 600,
    }


def _clip_p_rt_hat(values: Any, p_min: float, p_rated: float) -> np.ndarray:
    """裁剪预期实时出力，避免低于 P_min 或高于 P_rated 导致模型不可行。"""
    arr = np.asarray(values, dtype=float)
    clipped = np.clip(arr, p_min, p_rated)
    if not np.allclose(arr, clipped, equal_nan=True):
        n_clip = int(np.sum((arr < p_min) | (arr > p_rated)))
        print(
            f"  警告: p_RT_hat 有 {n_clip} 个点超出 [{p_min}, {p_rated}]，"
            "已裁剪后再送入优化模型。"
        )
    return clipped


def build_boundary_conditions(data_root: Path, data_tag: str) -> Tuple[Dict, Dict]:
    """构造与 rule_shanxi/Fire/strategy_optimal.py 配套的归因输入。

    predicted_conditions（预测场景，对齐 strategy_optimal.main()）:
    - pi_DA  <- price.changed_da_price
    - pi_RT  <- price.forecast_rt_price
    - p_RT_hat <- load.forecast_load(MW)，裁剪至 [P_min, P_rated]

    actual_conditions（真实场景，对齐 settlement.py 市场输入）:
    - pi_DA  <- price.changed_da_price
    - pi_RT  <- price.changed_rt_price
    - p_RT_hat <- load.load(MW)

    说明：当前 forecast 优化主程序对 pi_DA 也使用 changed_da_price，
    因此两场景下 pi_DA 通常相同，预测误差分析主要覆盖 pi_RT 与 p_RT_hat。
    """
    month_tag = data_tag[:6]
    price_path = data_root / "price" / month_tag / f"{data_tag}.csv"
    load_path = data_root / "load" / month_tag / f"{data_tag}.csv"

    for path in (price_path, load_path):
        if not path.is_file():
            raise FileNotFoundError(path)

    price_df = _workspace.mapped_call(pd.read_csv, [0], price_path)
    load_df = _workspace.mapped_call(pd.read_csv, [0], load_path)

    static = _fire_static_params()
    p_min = float(static["P_min_s"][0])
    p_rated = float(static["P_rated"])

    predicted_conditions = {
        **static,
        "pi_DA": price_df["changed_forecast_da_price"].to_numpy(dtype=float),
        "pi_RT": price_df["forecast_rt_price"].to_numpy(dtype=float),
        "p_RT_hat": _clip_p_rt_hat(
            load_df["forecast_load(MW)"].to_numpy(dtype=float),
            p_min,
            p_rated,
        ),
    }
    actual_conditions = {
        **static,
        "pi_DA": price_df["da_price"].to_numpy(dtype=float),
        "pi_RT": price_df["rt_price"].to_numpy(dtype=float),
        "p_RT_hat": load_df["load(MW)"].to_numpy(dtype=float),
    }
    return predicted_conditions, actual_conditions

if __name__ == "__main__":

    
    # 单次归因
    attributor = StrategyModelAttributor(solve_strategy)
    
    parser = argparse.ArgumentParser(description="山西火电机组策略归因分析")
    parser.add_argument("--date_tag", type=str, default="20241201", help="单日分析日期，如 20241201")
    parser.add_argument(
        "--batch_dates",
        type=str,
        default="",
        help="批量分析日期，逗号分隔，如 20241201,20241202,20241203",
    )
    parser.add_argument(
        "--timestamp",
        type=str,
        default="",
        help="输出文件名时间戳标签，如 20260513_103000",
    )
    args = parser.parse_args()
    data_tag = args.date_tag
    data_root = _workspace.WorkspacePath(_workspace.resolve_path('code/data/market_data/SHANXI'))
    ts   = args.timestamp or datetime.now().strftime("%Y%m%d_%H%M%S")
    report_dir = _workspace.WorkspacePath(_workspace.resolve_path('code/attribution/results/SHANXI/thermal/legacy_llm/attribution/Fire'))
    report_dir.mkdir(parents=True, exist_ok=True)

    batch_dates = [d.strip() for d in args.batch_dates.split(",") if d.strip()]
    if batch_dates:
        history = []
        for batch_date in batch_dates:
            predicted_conditions, actual_conditions = build_boundary_conditions(data_root, batch_date)
            history.append((predicted_conditions, actual_conditions))

        batch_attributor = BatchAttributor(solve_strategy)
        batch_df = batch_attributor.run_batch(history, period_ids=batch_dates)
        report_path = report_dir / f"batch_attribution_report_{ts}.md"
        with _workspace.open_file(report_path, "w", encoding="utf-8") as f:
            with redirect_stdout(f):
                batch_attributor.print_batch_report(batch_df)
        print(f"批量归因报告已保存至: {report_path}")
    else:
        predicted_conditions, actual_conditions = build_boundary_conditions(data_root, data_tag)
        result = attributor.attribute(predicted_conditions, actual_conditions)
        report_path = report_dir / f"attribution_report_{ts}.md"
        with _workspace.open_file(report_path, "w", encoding="utf-8") as f:
            with redirect_stdout(f):
                attributor.print_report(result)
        print(f"单时段归因报告已保存至: {report_path}")