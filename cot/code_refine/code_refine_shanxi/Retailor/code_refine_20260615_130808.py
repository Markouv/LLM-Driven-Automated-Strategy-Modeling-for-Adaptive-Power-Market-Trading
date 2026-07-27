import json
from pathlib import Path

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
    - 用户已确认可直接使用真实值代替预测值，因此 main() 中直接读取真实数据。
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

    bid_quantity_upper_bound = np.asarray(
        params.get("bid_quantity_upper_bound", 1.2 * load_series),
        dtype=float,
    )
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
    theta_plus = float(params.get("theta_plus", 1.08))
    gamma_minus = float(params.get("gamma_minus", 0.20))
    gamma_plus = float(params.get("gamma_plus", 0.55))
    kappa_1 = float(params.get("kappa_1", 1.50))
    kappa_2 = float(params.get("kappa_2", 1.20))
    kappa_3 = float(params.get("kappa_3", 1.10))
    kappa_4 = float(params.get("kappa_4", 0.90))

    # [改动1] 根据改进策略新增鲁棒场景参数、日前价格偏差校正参数、预警参数
    b_da = float(params.get("b_da", 52.22))
    scenario_errors = np.asarray(params.get("scenario_errors", [-30.0, 0.0, 30.0]), dtype=float)
    scenario_probabilities = np.asarray(
        params.get("scenario_probabilities", [1.0 / len(scenario_errors)] * len(scenario_errors)),
        dtype=float,
    )
    lambda_risk = float(params.get("lambda_risk", 0.0))
    rho_warn_def = float(params.get("rho_warn_def", 0.0))
    rho_warn_pos = float(params.get("rho_warn_pos", 0.0))
    theta_warn = float(params.get("theta_warn", theta_minus))
    gamma_warn = float(params.get("gamma_warn", 0.52))
    m_theta = float(params.get("m_theta", 0.03))
    m_gamma = float(params.get("m_gamma", 0.03))
    # [改动1] 根据改进策略收紧上侧正式考核阈值：1.08-0.03=1.05，0.55-0.03=0.52
    theta_plus_new = float(params.get("theta_plus_new", 1.08 - m_theta))
    gamma_plus_new = float(params.get("gamma_plus_new", 0.55 - m_gamma))

    if not (len(lt_price) == len(da_price) == len(load_series) == num_time_steps):
        raise ValueError("lt_price、da_price、load_series 的长度必须一致，且等于 num_time_steps。")
    if len(bid_quantity_upper_bound) != num_time_steps:
        raise ValueError("bid_quantity_upper_bound 的长度必须等于 num_time_steps。")
    if len(bid_price_upper_bound) != num_time_steps:
        raise ValueError("bid_price_upper_bound 的长度必须等于 num_time_steps。")
    if len(bid_price_lower_bound) != num_time_steps:
        raise ValueError("bid_price_lower_bound 的长度必须等于 num_time_steps。")
    if num_segments != 2:
        raise ValueError("当前模型按原文只支持两个分段报价，因此 num_segments 必须为 2。")
    # [改动1] 校验鲁棒场景参数
    if scenario_errors.ndim != 1 or scenario_probabilities.ndim != 1:
        raise ValueError("scenario_errors、scenario_probabilities 必须为一维数组。")
    if len(scenario_errors) == 0:
        raise ValueError("scenario_errors 不能为空。")
    if len(scenario_probabilities) != len(scenario_errors):
        raise ValueError("scenario_probabilities 的长度必须与 scenario_errors 一致。")
    if np.any(scenario_probabilities < 0):
        raise ValueError("scenario_probabilities 不能包含负数。")
    prob_sum = float(np.sum(scenario_probabilities))
    if prob_sum <= 0:
        raise ValueError("scenario_probabilities 的和必须为正。")
    scenario_probabilities = scenario_probabilities / prob_sum

    time_set = range(num_time_steps)
    segment_set = range(num_segments)
    q_above = alpha_0 * load_series

    # [改动2] 根据改进策略，用“偏差校正 + 场景化 + 风险加权”替换原单一价差 delta
    p_da_adj = da_price + b_da
    da_price_scenarios = p_da_adj[:, None] + scenario_errors[None, :]
    delta_scenarios = lt_price[:, None] - da_price_scenarios
    delta_plus_scenarios = np.maximum(delta_scenarios, 0.0)
    delta_minus_scenarios = np.maximum(-delta_scenarios, 0.0)

    delta_bar = np.sum(delta_scenarios * scenario_probabilities[None, :], axis=1)
    delta_plus_bar = np.sum(delta_plus_scenarios * scenario_probabilities[None, :], axis=1)
    delta_minus_bar = np.sum(delta_minus_scenarios * scenario_probabilities[None, :], axis=1)
    delta_plus_wc = np.max(delta_plus_scenarios, axis=1)
    delta_minus_wc = np.max(delta_minus_scenarios, axis=1)

    delta_tilde = (1.0 - lambda_risk) * delta_bar + lambda_risk * np.sum(
        delta_scenarios * scenario_probabilities[None, :], axis=1
    )
    delta_plus_tilde = (1.0 - lambda_risk) * delta_plus_bar + lambda_risk * delta_plus_wc
    delta_minus_tilde = (1.0 - lambda_risk) * delta_minus_bar + lambda_risk * delta_minus_wc

    price_big_m = (
        max(
            float(np.max(np.abs(bid_price_upper_bound))),
            float(np.max(np.abs(bid_price_lower_bound))),
            float(np.max(np.abs(lt_price))),
        )
        * 2.0
        + 1.0
    )
    price_epsilon = 1e-6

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

    # 松弛变量用来线性化 max(0, ·) 型考核项。
    q_def = model.addVars(time_set, lb=0.0, name="Q_def")
    q_exc = model.addVars(time_set, lb=0.0, name="Q_exc")
    q_dev_neg = model.addVars(time_set, lb=0.0, name="Q_dev_neg")
    q_dev_pos = model.addVars(time_set, lb=0.0, name="Q_dev_pos")
    # [改动3] 根据改进策略新增两类贴边预警变量
    q_warn_def = model.addVars(time_set, lb=0.0, name="Q_warn_def")
    q_warn_pos = model.addVars(time_set, lb=0.0, name="Q_warn_pos")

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
    # 对零售商买方报价，P_bid[t,s] >= P_LT[t] 时该段成交。
    # 这里用大 M 将价格比较和二进制变量 x[t,s] 绑定，使优化阶段的出清逻辑
    # 与 settlement.py 中用真实价格重算出清的逻辑保持一致。
    # [改动4] 根据改进策略，成交态要求 P_bid >= P_LT + epsilon，未成交态要求 P_bid <= P_LT - epsilon
    model.addConstrs(
        (
            p_bid[t, s] - lt_price[t] >= price_epsilon - price_big_m * (1 - x[t, s])
            for t in time_set
            for s in segment_set
        ),
        name="price_clearing_if_cleared",
    )
    model.addConstrs(
        (
            p_bid[t, s] - lt_price[t] <= -price_epsilon + price_big_m * x[t, s]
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

    # C9-C12: 四类考核松弛变量。
    model.addConstrs(
        (q_def[t] >= theta_minus * load_series[t] - q_bid_total[t] for t in time_set),
        name="deficit_penalty_trigger",
    )
    model.addConstrs(
        # [改动4] 根据改进策略，超额正式考核上边界由 1.08 收紧为 1.05
        (q_exc[t] >= q_bid_total[t] - theta_plus_new * load_series[t] for t in time_set),
        name="excess_penalty_trigger",
    )
    model.addConstrs(
        # [改动4] 根据改进策略，低偏差电量定义为 max(0, 0.8Q_actual - Q_net)，其中 Q_net=0.6Q_actual+Q_LT_clear
        (q_dev_neg[t] >= 0.8 * load_series[t] - (q_above[t] + q_lt_clear[t]) for t in time_set),
        name="negative_curve_penalty_trigger",
    )
    model.addConstrs(
        # [改动4] 根据改进策略，高偏差正式考核上边界由 0.55 收紧为 0.52
        (q_dev_pos[t] >= q_lt_clear[t] - gamma_plus_new * load_series[t] for t in time_set),
        name="positive_curve_penalty_trigger",
    )

    # [改动5] 根据改进策略新增贴边运行预警约束
    model.addConstrs(
        (q_warn_def[t] >= theta_warn * load_series[t] - q_bid_total[t] for t in time_set),
        name="deficit_warning_trigger",
    )
    model.addConstrs(
        (q_warn_pos[t] >= q_lt_clear[t] - gamma_warn * load_series[t] for t in time_set),
        name="positive_warning_trigger",
    )

    # 原模型中套利成本和曲线偏差考核都基于“出清电量”而不是申报电量。
    # [改动6] 根据改进策略，目标函数使用鲁棒价差系数，并新增贴边预警成本项
    spread_cost = gp.quicksum(delta_tilde[t] * q_lt_clear[t] for t in time_set)
    deficit_cost = gp.quicksum(kappa_1 * delta_plus_tilde[t] * q_def[t] for t in time_set)
    excess_cost = gp.quicksum(kappa_2 * delta_minus_tilde[t] * q_exc[t] for t in time_set)
    dev_neg_cost = gp.quicksum(kappa_3 * delta_plus_tilde[t] * q_dev_neg[t] for t in time_set)
    dev_pos_cost = gp.quicksum(kappa_4 * delta_minus_tilde[t] * q_dev_pos[t] for t in time_set)
    warn_def_cost = gp.quicksum(rho_warn_def * q_warn_def[t] for t in time_set)
    warn_pos_cost = gp.quicksum(rho_warn_pos * q_warn_pos[t] for t in time_set)

    model.setObjective(
        num_days
        * (
            spread_cost
            + deficit_cost
            + excess_cost
            + dev_neg_cost
            + dev_pos_cost
            + warn_def_cost
            + warn_pos_cost
        ),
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
    q_def_val = np.array([q_def[t].X for t in time_set])
    q_exc_val = np.array([q_exc[t].X for t in time_set])
    q_dev_neg_val = np.array([q_dev_neg[t].X for t in time_set])
    q_dev_pos_val = np.array([q_dev_pos[t].X for t in time_set])
    # [改动7] 根据改进策略输出预警变量结果
    q_warn_def_val = np.array([q_warn_def[t].X for t in time_set])
    q_warn_pos_val = np.array([q_warn_pos[t].X for t in time_set])
    q_net_val = q_above + q_lt_clear_val

    # [改动7] 根据改进策略输出基于鲁棒价差系数的新成本分解
    spread_cost_val = num_days * delta_tilde * q_lt_clear_val
    deficit_cost_val = num_days * kappa_1 * delta_plus_tilde * q_def_val
    excess_cost_val = num_days * kappa_2 * delta_minus_tilde * q_exc_val
    dev_neg_cost_val = num_days * kappa_3 * delta_plus_tilde * q_dev_neg_val
    dev_pos_cost_val = num_days * kappa_4 * delta_minus_tilde * q_dev_pos_val
    warn_def_cost_val = num_days * rho_warn_def * q_warn_def_val
    warn_pos_cost_val = num_days * rho_warn_pos * q_warn_pos_val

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
                "Q_def": q_def_val[t],
                "Q_exc": q_exc_val[t],
                "Q_dev_neg": q_dev_neg_val[t],
                "Q_dev_pos": q_dev_pos_val[t],
                # [改动7] 根据改进策略输出贴边预警量
                "Q_warn_def": q_warn_def_val[t],
                "Q_warn_pos": q_warn_pos_val[t],
                # [改动7] 根据改进策略输出鲁棒价差系数
                "P_DA_adj": p_da_adj[t],
                "Delta_tilde": delta_tilde[t],
                "Delta_tilde_plus": delta_plus_tilde[t],
                "Delta_tilde_minus": delta_minus_tilde[t],
                "Delta_bar": delta_bar[t],
                "Delta_bar_plus": delta_plus_bar[t],
                "Delta_bar_minus": delta_minus_bar[t],
                "Delta_wc_plus": delta_plus_wc[t],
                "Delta_wc_minus": delta_minus_wc[t],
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
        "Q_def": q_def_val,
        "Q_exc": q_exc_val,
        "Q_dev_neg": q_dev_neg_val,
        "Q_dev_pos": q_dev_pos_val,
        # [改动7] 根据改进策略新增输出字段
        "Q_warn_def": q_warn_def_val,
        "Q_warn_pos": q_warn_pos_val,
        "P_DA_adj": p_da_adj,
        "DA_price_scenarios": da_price_scenarios,
        "Delta_scenarios": delta_scenarios,
        "Delta_plus_scenarios": delta_plus_scenarios,
        "Delta_minus_scenarios": delta_minus_scenarios,
        "Delta_bar": delta_bar,
        "Delta_bar_plus": delta_plus_bar,
        "Delta_bar_minus": delta_minus_bar,
        "Delta_wc_plus": delta_plus_wc,
        "Delta_wc_minus": delta_minus_wc,
        "Delta_tilde": delta_tilde,
        "Delta_tilde_plus": delta_plus_tilde,
        "Delta_tilde_minus": delta_minus_tilde,
        "hourly_results": hourly_results,
        "cost_breakdown": {
            "spread_cost": float(spread_cost_val.sum()),
            "deficit_cost": float(deficit_cost_val.sum()),
            "excess_cost": float(excess_cost_val.sum()),
            "dev_neg_cost": float(dev_neg_cost_val.sum()),
            "dev_pos_cost": float(dev_pos_cost_val.sum()),
            "warn_def_cost": float(warn_def_cost_val.sum()),
            "warn_pos_cost": float(warn_pos_cost_val.sum()),
        },
    }
    return results