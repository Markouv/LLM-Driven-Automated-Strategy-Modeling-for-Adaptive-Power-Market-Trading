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
    山西零售商中长期申报策略优化模型。

    输入输出风格参考 PJM 版本：输入为一个参数字典，输出为一个结果字典。
    与上一版不同，这里保留原模型中的完整关键结构：
    1. 两段报价价格 P_bid[h, s]
    2. 二进制成交变量 x[h]
    3. 出清电量 Q_LT_clear[h] 与申报电量 Q_bid[h] 的分离

    说明：
    - 两个分段的申报电量相等，显式建模为 Q_bid_seg[h, s]。
    - 每个分段都有独立成交变量 x[h, s]，因此模型可以表达只出清一段的情况。
    - x[h, s] 由申报价和中长期出清价决定：买方申报价 >= 出清价时该段成交。
    - Q_bid[h] 表示总申报电量，Q_LT_clear[h] 表示总出清电量。
    - 优化输入应使用预测值（forecast_load / forecast_price / forecast_da_price），不使用真实值。
    """
    lt_price = np.asarray(params["lt_price"], dtype=float)
    da_price = np.asarray(params["da_price"], dtype=float)
    load_series = np.asarray(
        params.get("forecast_load", params.get("load")),
        dtype=float,
    )

    num_time_steps = int(params.get("num_time_steps", len(load_series)))
    num_days = float(params.get("num_days", 1.0))
    num_segments = int(params.get("num_segments", 2))

    # [改动1] 新增滚动优化、负荷校正、鲁棒区间及分层惩罚参数
    tau = int(params.get("tau", 0))
    b = float(params.get("b", 20.0))
    e_lower = float(params.get("e_lower", params.get("e_L", -8.0)))
    e_upper = float(params.get("e_upper", params.get("e_U", 5.0)))
    beta = float(params.get("beta", 10.0))

    bid_price_upper_bound = np.asarray(
        params.get("bid_price_upper_bound", np.full(num_time_steps, 2000.0)),
        dtype=float,
    )
    bid_price_lower_bound = np.asarray(
        params.get("bid_price_lower_bound", np.zeros(num_time_steps)),
        dtype=float,
    )

    alpha_0 = float(params.get("alpha_0", 0.60))
    theta_minus = float(params.get("theta_minus", 0.30))
    theta_plus = float(params.get("theta_plus", 0.87))
    gamma_minus = float(params.get("gamma_minus", 0.20))
    gamma_plus = float(params.get("gamma_plus", 0.70))

    rho_def = float(params.get("rho_def", 0.01))
    rho_exc = float(params.get("rho_exc", 0.01))
    rho_dev_neg = float(params.get("rho_dev_neg", 0.0))
    rho_dev_pos = float(params.get("rho_dev_pos", 0.01))

    kappa_def_soft = float(params.get("kappa_def_soft", 0.75))
    kappa_def_hard = float(params.get("kappa_def_hard", 1.50))
    kappa_exc_soft = float(params.get("kappa_exc_soft", 0.60))
    kappa_exc_hard = float(params.get("kappa_exc_hard", 1.20))
    kappa_dev_neg_soft = float(params.get("kappa_dev_neg_soft", 0.55))
    kappa_dev_neg_hard = float(params.get("kappa_dev_neg_hard", 1.10))
    kappa_dev_pos_soft = float(params.get("kappa_dev_pos_soft", 0.45))
    kappa_dev_pos_hard = float(params.get("kappa_dev_pos_hard", 0.75))

    # [改动1] 新增滚动优化历史固定值输入
    q_bid_hist = params.get("historical_q_bid_seg")
    p_bid_hist = params.get("historical_p_bid")
    x_hist = params.get("historical_x")
    q_clear_hist = params.get("historical_q_clear_seg")

    if not (len(lt_price) == len(da_price) == len(load_series) == num_time_steps):
        raise ValueError("lt_price、da_price、load_series 的长度必须一致，且等于 num_time_steps。")
    if len(bid_price_upper_bound) != num_time_steps:
        raise ValueError("bid_price_upper_bound 的长度必须等于 num_time_steps。")
    if len(bid_price_lower_bound) != num_time_steps:
        raise ValueError("bid_price_lower_bound 的长度必须等于 num_time_steps。")
    if num_segments != 2:
        raise ValueError("当前模型按原文只支持两个分段报价，因此 num_segments 必须为 2。")
    if not (0 <= tau <= num_time_steps):
        raise ValueError("tau 必须满足 0 <= tau <= num_time_steps。")

    # [改动2] 申报上界改为基于校正负荷基准的 beta * Q_tilde
    q_tilde = load_series + b
    q_lower = load_series + e_lower
    q_upper = load_series + e_upper
    bid_quantity_upper_bound = beta * q_tilde

    # [改动2] 新增外生 Q_above 输入，默认保持与原代码一致
    q_above = np.asarray(
        params.get("q_above", alpha_0 * load_series),
        dtype=float,
    )
    if len(q_above) != num_time_steps:
        raise ValueError("q_above 的长度必须等于 num_time_steps。")

    # [改动1] 历史固定值维度校验
    if tau > 0:
        if q_bid_hist is None or p_bid_hist is None or x_hist is None or q_clear_hist is None:
            raise ValueError("当 tau > 0 时，必须提供 historical_q_bid_seg、historical_p_bid、historical_x、historical_q_clear_seg。")
        q_bid_hist = np.asarray(q_bid_hist, dtype=float)
        p_bid_hist = np.asarray(p_bid_hist, dtype=float)
        x_hist = np.asarray(x_hist, dtype=float)
        q_clear_hist = np.asarray(q_clear_hist, dtype=float)
        expected_shape = (num_time_steps, num_segments)
        if q_bid_hist.shape != expected_shape:
            raise ValueError("historical_q_bid_seg 的形状必须为 (num_time_steps, num_segments)。")
        if p_bid_hist.shape != expected_shape:
            raise ValueError("historical_p_bid 的形状必须为 (num_time_steps, num_segments)。")
        if x_hist.shape != expected_shape:
            raise ValueError("historical_x 的形状必须为 (num_time_steps, num_segments)。")
        if q_clear_hist.shape != expected_shape:
            raise ValueError("historical_q_clear_seg 的形状必须为 (num_time_steps, num_segments)。")

    time_set = range(num_time_steps)
    segment_set = range(num_segments)
    delta = lt_price - da_price
    delta_plus = np.maximum(delta, 0.0)
    delta_minus = np.maximum(-delta, 0.0)
    price_big_m = (
        max(
            float(np.max(np.abs(bid_price_upper_bound))),
            float(np.max(np.abs(bid_price_lower_bound))),
            float(np.max(np.abs(lt_price))),
        )
        * 2.0
        + 1.0
    )
    price_epsilon = float(params.get("epsilon", 1e-6))  # [改动4] 成交判定使用显式 epsilon

    model = gp.Model("shanxi_retail_strategy")
    model.setParam("OutputFlag", 0)

    # Q_bid_seg[h, s] 表示第 s 段申报电量；两段电量通过等式约束保持相等。
    q_bid_seg = model.addVars(time_set, segment_set, lb=0.0, name="Q_bid_seg")
    # Q_bid[h] 表示该小时总申报电量，用于缺额/超额考核。
    q_bid_total = model.addVars(time_set, lb=0.0, name="Q_bid")
    # 每个时段保留两个报价价格变量，用于体现完整分段报价结构。
    p_bid = model.addVars(time_set, segment_set, name="P_bid")
    # 每个分段有独立成交变量，因此可以出现“一段成交、一段不成交”。
    x = model.addVars(time_set, segment_set, vtype=GRB.BINARY, name="x")
    # 每段出清电量用于线性化 x[h, s] * Q_bid_seg[h, s]。
    q_clear_seg = model.addVars(time_set, segment_set, lb=0.0, name="Q_clear_seg")
    # 总出清电量与总申报电量分离建模，便于严格对应原始数学模型。
    q_lt_clear = model.addVars(time_set, lb=0.0, name="Q_LT_clear")

    # [改动3] 新增净合约电量变量
    q_net = model.addVars(time_set, lb=-GRB.INFINITY, name="Q_net")

    # [改动3] 将四类考核松弛变量改为 soft/hard 分层变量
    q_def_soft = model.addVars(time_set, lb=0.0, name="Q_def_soft")
    q_def_hard = model.addVars(time_set, lb=0.0, name="Q_def_hard")
    q_exc_soft = model.addVars(time_set, lb=0.0, name="Q_exc_soft")
    q_exc_hard = model.addVars(time_set, lb=0.0, name="Q_exc_hard")
    q_dev_neg_soft = model.addVars(time_set, lb=0.0, name="Q_dev_neg_soft")
    q_dev_neg_hard = model.addVars(time_set, lb=0.0, name="Q_dev_neg_hard")
    q_dev_pos_soft = model.addVars(time_set, lb=0.0, name="Q_dev_pos_soft")
    q_dev_pos_hard = model.addVars(time_set, lb=0.0, name="Q_dev_pos_hard")

    # [改动3] 保留四类总偏差变量，用于结果汇总及约束表达
    q_def = model.addVars(time_set, lb=0.0, name="Q_def")
    q_exc = model.addVars(time_set, lb=0.0, name="Q_exc")
    q_dev_neg = model.addVars(time_set, lb=0.0, name="Q_dev_neg")
    q_dev_pos = model.addVars(time_set, lb=0.0, name="Q_dev_pos")

    # C1: 两段申报电量相等。
    model.addConstrs(
        (q_bid_seg[t, 0] == q_bid_seg[t, 1] for t in time_set),
        name="equal_bid_quantity_segments",
    )
    # C2: 总申报电量定义与上界。
    model.addConstrs(
        (q_bid_total[t] == gp.quicksum(q_bid_seg[t, s] for s in segment_set) for t in time_set),
        name="total_bid_quantity",
    )
    model.addConstrs(
        # [改动2] 申报电量上界改为 beta * Q_tilde
        (q_bid_total[t] <= bid_quantity_upper_bound[t] for t in time_set),
        name="bid_upper_bound",
    )
    # C3: 两段报价价格上下界。
    model.addConstrs(
        (
            p_bid[t, s] >= bid_price_lower_bound[t]
            for t in time_set
            for s in segment_set
        ),
        name="bid_price_lower_bound",
    )
    model.addConstrs(
        (
            p_bid[t, s] <= bid_price_upper_bound[t]
            for t in time_set
            for s in segment_set
        ),
        name="bid_price_upper_bound",
    )
    # C8: 原策略中采用报顶价的支配策略，因此这里显式固定为上限价。
    model.addConstrs(
        (p_bid[t, s] == bid_price_upper_bound[t] for t in time_set for s in segment_set),
        name="bid_at_price_cap",
    )

    # 价格成交一致性：
    # 对零售商买方报价，x=1 -> P_bid >= P_LT + epsilon；x=0 -> P_bid <= P_LT - epsilon。
    model.addConstrs(
        (
            p_bid[t, s] - (lt_price[t] + price_epsilon) >= -price_big_m * (1 - x[t, s])
            for t in time_set
            for s in segment_set
        ),
        name="price_clearing_if_cleared",
    )
    model.addConstrs(
        (
            p_bid[t, s] - (lt_price[t] - price_epsilon) <= price_big_m * x[t, s]
            for t in time_set
            for s in segment_set
        ),
        name="price_clearing_if_not_cleared",
    )

    # C4-C7: 分段出清量的大 M 线性化。
    # 对每个分段单独表达：
    # x[h,s]=1 -> Q_clear_seg[h,s] = Q_bid_seg[h,s]
    # x[h,s]=0 -> Q_clear_seg[h,s] = 0
    model.addConstrs(
        (q_clear_seg[t, s] <= q_bid_seg[t, s] for t in time_set for s in segment_set),
        name="segment_clear_le_bid",
    )
    model.addConstrs(
        (
            q_clear_seg[t, s] <= x[t, s] * bid_quantity_upper_bound[t]
            for t in time_set
            for s in segment_set
        ),
        name="segment_clear_le_binary_bound",
    )
    model.addConstrs(
        (
            q_clear_seg[t, s] >= q_bid_seg[t, s] - (1 - x[t, s]) * bid_quantity_upper_bound[t]
            for t in time_set
            for s in segment_set
        ),
        name="segment_clear_ge_bid_minus_big_m",
    )
    model.addConstrs(
        (q_lt_clear[t] == gp.quicksum(q_clear_seg[t, s] for s in segment_set) for t in time_set),
        name="total_clear_quantity",
    )

    # [改动3] 净合约电量定义约束：Q_net = Q_above + Q_LT_clear
    model.addConstrs(
        (q_net[t] == q_above[t] + q_lt_clear[t] for t in time_set),
        name="net_contract_quantity",
    )

    # [改动5] 四类考核改为基于鲁棒区间的 soft/hard 分层约束
    model.addConstrs(
        (q_def[t] == q_def_soft[t] + q_def_hard[t] for t in time_set),
        name="def_total_split",
    )
    model.addConstrs(
        (q_exc[t] == q_exc_soft[t] + q_exc_hard[t] for t in time_set),
        name="exc_total_split",
    )
    model.addConstrs(
        (q_dev_neg[t] == q_dev_neg_soft[t] + q_dev_neg_hard[t] for t in time_set),
        name="dev_neg_total_split",
    )
    model.addConstrs(
        (q_dev_pos[t] == q_dev_pos_soft[t] + q_dev_pos_hard[t] for t in time_set),
        name="dev_pos_total_split",
    )

    model.addConstrs(
        (q_def[t] >= theta_minus * q_upper[t] - q_bid_total[t] for t in time_set),
        name="deficit_penalty_trigger",
    )
    model.addConstrs(
        (q_exc[t] >= q_bid_total[t] - theta_plus * q_lower[t] for t in time_set),
        name="excess_penalty_trigger",
    )
    model.addConstrs(
        (q_dev_neg[t] >= gamma_minus * q_upper[t] - q_lt_clear[t] for t in time_set),
        name="negative_curve_penalty_trigger",
    )
    model.addConstrs(
        (q_dev_pos[t] >= q_lt_clear[t] - gamma_plus * q_lower[t] for t in time_set),
        name="positive_curve_penalty_trigger",
    )

    model.addConstrs(
        (q_def_soft[t] <= rho_def * q_tilde[t] for t in time_set),
        name="def_soft_upper_bound",
    )
    model.addConstrs(
        (q_exc_soft[t] <= rho_exc * q_tilde[t] for t in time_set),
        name="exc_soft_upper_bound",
    )
    model.addConstrs(
        (q_dev_neg_soft[t] <= rho_dev_neg * q_tilde[t] for t in time_set),
        name="dev_neg_soft_upper_bound",
    )
    model.addConstrs(
        (q_dev_pos_soft[t] <= rho_dev_pos * q_tilde[t] for t in time_set),
        name="dev_pos_soft_upper_bound",
    )

    # [改动6] 滚动优化固定约束：已执行时段 t < tau 固定为历史值
    if tau > 0:
        model.addConstrs(
            (q_bid_seg[t, s] == float(q_bid_hist[t, s]) for t in range(tau) for s in segment_set),
            name="fix_hist_q_bid_seg",
        )
        model.addConstrs(
            (p_bid[t, s] == float(p_bid_hist[t, s]) for t in range(tau) for s in segment_set),
            name="fix_hist_p_bid",
        )
        model.addConstrs(
            (x[t, s] == int(round(x_hist[t, s])) for t in range(tau) for s in segment_set),
            name="fix_hist_x",
        )
        model.addConstrs(
            (q_clear_seg[t, s] == float(q_clear_hist[t, s]) for t in range(tau) for s in segment_set),
            name="fix_hist_q_clear_seg",
        )

    # [改动7] 原目标函数改为基于 soft/hard 分层变量的惩罚成本
    spread_cost = gp.quicksum(delta[t] * q_lt_clear[t] for t in time_set)
    deficit_cost = gp.quicksum(
        delta_plus[t] * (kappa_def_soft * q_def_soft[t] + kappa_def_hard * q_def_hard[t])
        for t in time_set
    )
    excess_cost = gp.quicksum(
        delta_minus[t] * (kappa_exc_soft * q_exc_soft[t] + kappa_exc_hard * q_exc_hard[t])
        for t in time_set
    )
    dev_neg_cost = gp.quicksum(
        delta_plus[t] * (kappa_dev_neg_soft * q_dev_neg_soft[t] + kappa_dev_neg_hard * q_dev_neg_hard[t])
        for t in time_set
    )
    dev_pos_cost = gp.quicksum(
        delta_minus[t] * (kappa_dev_pos_soft * q_dev_pos_soft[t] + kappa_dev_pos_hard * q_dev_pos_hard[t])
        for t in time_set
    )

    model.setObjective(
        num_days * (spread_cost + deficit_cost + excess_cost + dev_neg_cost + dev_pos_cost),
        GRB.MINIMIZE,
    )
    model.optimize()

    if model.status != GRB.OPTIMAL:
        raise RuntimeError(f"未找到最优解，Gurobi 状态码: {model.status}")

    q_bid_segment_val = np.array([[q_bid_seg[t, s].X for s in segment_set] for t in time_set])
    q_bid_val = np.array([q_bid_total[t].X for t in time_set])
    p_bid_val = np.array([[p_bid[t, s].X for s in segment_set] for t in time_set])
    x_val = np.array([[int(round(x[t, s].X)) for s in segment_set] for t in time_set])
    q_clear_segment_val = np.array([[q_clear_seg[t, s].X for s in segment_set] for t in time_set])
    q_lt_clear_val = np.array([q_lt_clear[t].X for t in time_set])

    # [改动8] 提取 soft/hard 分层结果及汇总结果
    q_net_val = np.array([q_net[t].X for t in time_set])
    q_def_soft_val = np.array([q_def_soft[t].X for t in time_set])
    q_def_hard_val = np.array([q_def_hard[t].X for t in time_set])
    q_exc_soft_val = np.array([q_exc_soft[t].X for t in time_set])
    q_exc_hard_val = np.array([q_exc_hard[t].X for t in time_set])
    q_dev_neg_soft_val = np.array([q_dev_neg_soft[t].X for t in time_set])
    q_dev_neg_hard_val = np.array([q_dev_neg_hard[t].X for t in time_set])
    q_dev_pos_soft_val = np.array([q_dev_pos_soft[t].X for t in time_set])
    q_dev_pos_hard_val = np.array([q_dev_pos_hard[t].X for t in time_set])

    q_def_val = np.array([q_def[t].X for t in time_set])
    q_exc_val = np.array([q_exc[t].X for t in time_set])
    q_dev_neg_val = np.array([q_dev_neg[t].X for t in time_set])
    q_dev_pos_val = np.array([q_dev_pos[t].X for t in time_set])

    spread_cost_val = num_days * delta * q_lt_clear_val
    deficit_cost_val = num_days * delta_plus * (
        kappa_def_soft * q_def_soft_val + kappa_def_hard * q_def_hard_val
    )
    excess_cost_val = num_days * delta_minus * (
        kappa_exc_soft * q_exc_soft_val + kappa_exc_hard * q_exc_hard_val
    )
    dev_neg_cost_val = num_days * delta_plus * (
        kappa_dev_neg_soft * q_dev_neg_soft_val + kappa_dev_neg_hard * q_dev_neg_hard_val
    )
    dev_pos_cost_val = num_days * delta_minus * (
        kappa_dev_pos_soft * q_dev_pos_soft_val + kappa_dev_pos_hard * q_dev_pos_hard_val
    )

    hourly_results = []
    for t in time_set:
        hourly_results.append(
            {
                "h": t,
                "Q_bid": q_bid_val[t],
                "Q_bid_segment": q_bid_segment_val[t],
                "Q_LT_clear": q_lt_clear_val[t],
                "x": x_val[t],
                "Q_above": q_above[t],
                "Q_net": q_net_val[t],
                "Q_tilde": q_tilde[t],  # [改动8] 新增校正负荷基准输出
                "Q_lower": q_lower[t],  # [改动8] 新增鲁棒区间下界输出
                "Q_upper": q_upper[t],  # [改动8] 新增鲁棒区间上界输出
                "Q_def_soft": q_def_soft_val[t],
                "Q_def_hard": q_def_hard_val[t],
                "Q_exc_soft": q_exc_soft_val[t],
                "Q_exc_hard": q_exc_hard_val[t],
                "Q_dev_neg_soft": q_dev_neg_soft_val[t],
                "Q_dev_neg_hard": q_dev_neg_hard_val[t],
                "Q_dev_pos_soft": q_dev_pos_soft_val[t],
                "Q_dev_pos_hard": q_dev_pos_hard_val[t],
                "Q_def": q_def_val[t],
                "Q_exc": q_exc_val[t],
                "Q_dev_neg": q_dev_neg_val[t],
                "Q_dev_pos": q_dev_pos_val[t],
                "Delta_hat": delta[t],
                "Delta_hat_plus": delta_plus[t],
                "Delta_hat_minus": delta_minus[t],
                "segments": [
                    {
                        "segment_index": s + 1,
                        "bid_quantity": q_bid_segment_val[t, s],
                        "cleared_quantity": q_clear_segment_val[t, s],
                        "bid_price": p_bid_val[t, s],
                        "is_cleared": x_val[t, s],
                    }
                    for s in segment_set
                ],
            }
        )

    results = {
        "status": "Optimal",
        "obj_value": model.ObjVal,
        "Q_bid": q_bid_val,
        "Q_bid_segment": q_bid_segment_val,
        "P_bid": p_bid_val,
        "x": x_val,
        "Q_clear_segment": q_clear_segment_val,
        "Q_LT_clear": q_lt_clear_val,
        "Q_above": q_above,
        "Q_net": q_net_val,
        "Q_tilde": q_tilde,  # [改动9] 返回校正负荷基准
        "Q_lower": q_lower,  # [改动9] 返回鲁棒区间下界
        "Q_upper": q_upper,  # [改动9] 返回鲁棒区间上界
        "Q_def_soft": q_def_soft_val,
        "Q_def_hard": q_def_hard_val,
        "Q_exc_soft": q_exc_soft_val,
        "Q_exc_hard": q_exc_hard_val,
        "Q_dev_neg_soft": q_dev_neg_soft_val,
        "Q_dev_neg_hard": q_dev_neg_hard_val,
        "Q_dev_pos_soft": q_dev_pos_soft_val,
        "Q_dev_pos_hard": q_dev_pos_hard_val,
        "Q_def": q_def_val,
        "Q_exc": q_exc_val,
        "Q_dev_neg": q_dev_neg_val,
        "Q_dev_pos": q_dev_pos_val,
        "Delta_hat": delta,
        "Delta_hat_plus": delta_plus,
        "Delta_hat_minus": delta_minus,
        "hourly_results": hourly_results,
        "cost_breakdown": {
            "spread_cost": float(spread_cost_val.sum()),
            "deficit_cost": float(deficit_cost_val.sum()),
            "excess_cost": float(excess_cost_val.sum()),
            "dev_neg_cost": float(dev_neg_cost_val.sum()),
            "dev_pos_cost": float(dev_pos_cost_val.sum()),
        },
    }
    return results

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
        lt_path = data_root / "zhongchangqi" / month_tag / f"{date}.csv"
        results_dir = current_file.parent / "results_forecast_improve3_heuristic" / f"results_forecast_improve3_heuristic_{month_tag}"
        results_dir.mkdir(parents=True, exist_ok=True)

        if not (price_path.is_file() and load_path.is_file() and lt_path.is_file()):
            print(f"Skip {date}: 输入文件缺失")
            continue

        df_price = _workspace.mapped_call(pd.read_csv, [0], price_path)
        df_load = _workspace.mapped_call(pd.read_csv, [0], load_path)
        df_lt = _workspace.mapped_call(pd.read_csv, [0], lt_path)

        num_time_steps = 24
        forecast_load = df_load["forecast_load(MW)"].to_numpy(dtype=float)

        # 改进策略参数【来源：strategy_refined_20260616_163544.md + settlement 调优】
        # 调优窗口：20241024-20251225，目标 settlement 总成本显著低于 strategy_optimal
        # 仅使用预测值作为优化输入，不使用真实负荷/价格
        params = {
            "num_time_steps": num_time_steps,
            "num_days": 1,
            "num_segments": 2,
            "lt_price": df_lt["forecast_price"].to_numpy(dtype=float),
            "da_price": df_price["forecast_da_price"].to_numpy(dtype=float),
            "forecast_load": forecast_load,
            "bid_price_upper_bound": np.full(num_time_steps, 2000.0),
            "bid_price_lower_bound": np.zeros(num_time_steps),
            "alpha_0": 0.60,
            "tau": 0,
            # 建议[1]：负荷偏差校正（调优后 b=20）
            "b": 20.0,
            # 建议[4]：负荷不确定区间（调优后收窄）
            "e_lower": -8.0,
            "e_upper": 5.0,
            # 建议[2]：申报上界放大系数 beta=10
            "beta": 10.0,
            # 建议[2]：考核阈值（调优后进一步收紧超额、放宽正偏差）
            "theta_minus": 0.30,
            "theta_plus": 0.87,
            "gamma_minus": 0.20,
            "gamma_plus": 0.70,
            # 建议[3]：软带比例（调优后降低/取消部分软带）
            "rho_def": 0.01,
            "rho_exc": 0.01,
            "rho_dev_neg": 0.0,
            "rho_dev_pos": 0.01,
            # 建议[3]：软硬分层罚则系数
            "kappa_def_soft": 0.75,
            "kappa_def_hard": 1.50,
            "kappa_exc_soft": 0.60,
            "kappa_exc_hard": 1.20,
            "kappa_dev_neg_soft": 0.55,
            "kappa_dev_neg_hard": 1.10,
            "kappa_dev_pos_soft": 0.45,
            "kappa_dev_pos_hard": 0.75,
        }

        results = solve_strategy(params)
        output_path = results_dir / f"Retailor_{date}_results.json"
        with output_path.open("w", encoding="utf-8") as f:
            json.dump(_to_json_serializable(results), f, ensure_ascii=False, indent=2)

        print(f"{date} 完成，结果已保存到: {output_path}")


if __name__ == "__main__":
    main()