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

    说明：
    - 根据改进后的策略逻辑，执行口径为“报顶价保成交”，因此不再优化分段报价与成交二进制逻辑。
    - Q_bid[h] 表示总申报电量，Q_LT_clear[h] 在保成交口径下直接等于 Q_bid[h]。
    - 考核基准由校正负荷 Q_adj[h] 给出，净合约电量 Q_net[h] = Q_above[h] + Q_LT_clear[h]。
    - 价差信号不再直接使用日前价格点预测，而由规则带方向信号和鲁棒区间共同构造 Delta*。
    """
    lt_price = np.asarray(params["lt_price"], dtype=float)
    # [改动1] 改为读取真实负荷/预测负荷/规则参考价/日前价预测及误差分位等新策略所需输入
    da_price_hat = np.asarray(params.get("da_price_hat", params.get("da_price")), dtype=float)
    load_series = np.asarray(
        params.get("forecast_load", params.get("load")),
        dtype=float,
    )
    actual_load = np.asarray(params.get("load", params.get("actual_load", load_series)), dtype=float)
    rule_price = np.asarray(params["rule_price"], dtype=float)

    num_time_steps = int(params.get("num_time_steps", len(load_series)))
    num_days = float(params.get("num_days", 1.0))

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
    # [改动4] 曲线偏差阈值按改进策略调整为 0.8 和 1.15
    gamma_minus = float(params.get("gamma_minus", 0.80))
    gamma_plus = float(params.get("gamma_plus", 1.15))
    kappa_1 = float(params.get("kappa_1", 1.50))
    kappa_2 = float(params.get("kappa_2", 1.20))
    kappa_3 = float(params.get("kappa_3", 1.10))
    kappa_4 = float(params.get("kappa_4", 0.90))

    # [改动1] 新增规则带与鲁棒区间参数
    tau_buy = float(params.get("tau_buy", 0.0))
    tau_sell = float(params.get("tau_sell", 0.0))
    delta_bar = float(params.get("delta_bar", 1.0))
    e_da_p5 = np.asarray(params.get("e_da_p5", np.zeros(num_time_steps)), dtype=float)
    e_da_p95 = np.asarray(params.get("e_da_p95", np.zeros(num_time_steps)), dtype=float)
    b_q = float(params.get("b_q", 0.0))
    eta_q = float(params.get("eta_q", 0.0))

    if not (len(lt_price) == len(da_price_hat) == len(load_series) == len(actual_load) == len(rule_price) == num_time_steps):
        raise ValueError("lt_price、da_price_hat、load_series、actual_load、rule_price 的长度必须一致，且等于 num_time_steps。")
    if len(bid_quantity_upper_bound) != num_time_steps:
        raise ValueError("bid_quantity_upper_bound 的长度必须等于 num_time_steps。")
    if len(bid_price_upper_bound) != num_time_steps:
        raise ValueError("bid_price_upper_bound 的长度必须等于 num_time_steps。")
    if len(bid_price_lower_bound) != num_time_steps:
        raise ValueError("bid_price_lower_bound 的长度必须等于 num_time_steps。")
    if len(e_da_p5) != num_time_steps:
        raise ValueError("e_da_p5 的长度必须等于 num_time_steps。")
    if len(e_da_p95) != num_time_steps:
        raise ValueError("e_da_p95 的长度必须等于 num_time_steps。")

    time_set = range(num_time_steps)

    # [改动2] 按改进策略构造 Q_above、Q_adj、规则带方向信号与稳健价差系数
    q_above = alpha_0 * actual_load
    q_adj = np.maximum(load_series - b_q - eta_q, 0.0)

    delta_rule_raw = lt_price - rule_price
    delta_tilde = np.where(
        delta_rule_raw >= tau_buy,
        delta_bar,
        np.where(delta_rule_raw <= -tau_sell, -delta_bar, 0.0),
    )
    delta_lower = lt_price - (da_price_hat + e_da_p95)
    delta_upper = lt_price - (da_price_hat + e_da_p5)
    delta_star = np.where(
        delta_tilde > 0,
        delta_upper,
        np.where(delta_tilde < 0, -np.maximum(-delta_lower, 0.0), 0.0),
    )
    delta_star_plus = np.maximum(delta_star, 0.0)
    delta_star_minus = np.maximum(-delta_star, 0.0)

    model = gp.Model("shanxi_retail_strategy")
    model.setParam("OutputFlag", 0)

    # [改动3] 删除原分段报价结构，改为单一总申报电量变量
    q_bid_total = model.addVars(time_set, lb=0.0, name="Q_bid")
    # [改动4] 在“报顶价保成交”口径下，中长期成交电量等于申报电量
    q_lt_clear = model.addVars(time_set, lb=0.0, name="Q_LT_clear")

    # 松弛变量用来线性化 max(0, ·) 型考核项。
    q_def = model.addVars(time_set, lb=0.0, name="Q_def")
    q_exc = model.addVars(time_set, lb=0.0, name="Q_exc")
    q_dev_neg = model.addVars(time_set, lb=0.0, name="Q_dev_neg")
    q_dev_pos = model.addVars(time_set, lb=0.0, name="Q_dev_pos")

    # [改动4] C1: 总申报电量上界。
    model.addConstrs(
        (q_bid_total[t] <= bid_quantity_upper_bound[t] for t in time_set),
        name="bid_upper_bound",
    )

    # [改动4] C2: 保成交口径下，中长期成交电量直接等于申报电量。
    model.addConstrs(
        (q_lt_clear[t] == q_bid_total[t] for t in time_set),
        name="clear_equals_bid",
    )

    # [改动4] C3-C6: 四类考核松弛变量改为基于 Q_adj 和 Q_net。
    model.addConstrs(
        (q_def[t] >= theta_minus * q_adj[t] - q_bid_total[t] for t in time_set),
        name="deficit_penalty_trigger",
    )
    model.addConstrs(
        (q_exc[t] >= q_bid_total[t] - theta_plus * q_adj[t] for t in time_set),
        name="excess_penalty_trigger",
    )
    model.addConstrs(
        (q_dev_neg[t] >= gamma_minus * q_adj[t] - (q_above[t] + q_lt_clear[t]) for t in time_set),
        name="negative_curve_penalty_trigger",
    )
    model.addConstrs(
        (q_dev_pos[t] >= (q_above[t] + q_lt_clear[t]) - gamma_plus * q_adj[t] for t in time_set),
        name="positive_curve_penalty_trigger",
    )

    # [改动6] 成本项改为基于 Delta*、Delta*+、Delta*- 的稳健目标函数
    spread_cost = gp.quicksum(delta_star[t] * q_lt_clear[t] for t in time_set)
    deficit_cost = gp.quicksum(kappa_1 * delta_star_plus[t] * q_def[t] for t in time_set)
    excess_cost = gp.quicksum(kappa_2 * delta_star_minus[t] * q_exc[t] for t in time_set)
    dev_neg_cost = gp.quicksum(kappa_3 * delta_star_plus[t] * q_dev_neg[t] for t in time_set)
    dev_pos_cost = gp.quicksum(kappa_4 * delta_star_minus[t] * q_dev_pos[t] for t in time_set)

    model.setObjective(
        num_days * (spread_cost + deficit_cost + excess_cost + dev_neg_cost + dev_pos_cost),
        GRB.MINIMIZE,
    )
    model.optimize()

    if model.status != GRB.OPTIMAL:
        raise RuntimeError(f"未找到最优解，Gurobi 状态码: {model.status}")

    q_bid_val = np.array([q_bid_total[t].X for t in time_set])
    # [改动7] 报价不再作为优化变量，按执行口径直接输出顶价
    p_bid_val = np.array([bid_price_upper_bound[t] for t in time_set])
    q_lt_clear_val = np.array([q_lt_clear[t].X for t in time_set])
    q_def_val = np.array([q_def[t].X for t in time_set])
    q_exc_val = np.array([q_exc[t].X for t in time_set])
    q_dev_neg_val = np.array([q_dev_neg[t].X for t in time_set])
    q_dev_pos_val = np.array([q_dev_pos[t].X for t in time_set])
    q_net_val = q_above + q_lt_clear_val

    spread_cost_val = num_days * delta_star * q_lt_clear_val
    deficit_cost_val = num_days * kappa_1 * delta_star_plus * q_def_val
    excess_cost_val = num_days * kappa_2 * delta_star_minus * q_exc_val
    dev_neg_cost_val = num_days * kappa_3 * delta_star_plus * q_dev_neg_val
    dev_pos_cost_val = num_days * kappa_4 * delta_star_minus * q_dev_pos_val

    hourly_results = []
    for t in time_set:
        hourly_results.append(
            {
                "h": t,
                "Q_bid": q_bid_val[t],
                "Q_LT_clear": q_lt_clear_val[t],
                "P_bid": p_bid_val[t],
                "Q_above": q_above[t],
                "Q_adj": q_adj[t],
                "Q_net": q_net_val[t],
                "Q_def": q_def_val[t],
                "Q_exc": q_exc_val[t],
                "Q_dev_neg": q_dev_neg_val[t],
                "Q_dev_pos": q_dev_pos_val[t],
                "rule_price": rule_price[t],
                "Delta_tilde": delta_tilde[t],
                "Delta_lower": delta_lower[t],
                "Delta_upper": delta_upper[t],
                "Delta_star": delta_star[t],
                "Delta_star_plus": delta_star_plus[t],
                "Delta_star_minus": delta_star_minus[t],
            }
        )

    results = {
        "status": "Optimal",
        "obj_value": model.ObjVal,
        "Q_bid": q_bid_val,
        "P_bid": p_bid_val,
        "Q_LT_clear": q_lt_clear_val,
        "Q_above": q_above,
        "Q_adj": q_adj,
        "Q_net": q_net_val,
        "Q_def": q_def_val,
        "Q_exc": q_exc_val,
        "Q_dev_neg": q_dev_neg_val,
        "Q_dev_pos": q_dev_pos_val,
        "Delta_tilde": delta_tilde,
        "Delta_lower": delta_lower,
        "Delta_upper": delta_upper,
        "Delta_star": delta_star,
        "Delta_star_plus": delta_star_plus,
        "Delta_star_minus": delta_star_minus,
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