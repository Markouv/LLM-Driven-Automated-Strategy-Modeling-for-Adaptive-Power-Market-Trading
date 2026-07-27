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
    - 按改进策略，采用单段连续申报、连续成交结构。
    - 顶价申报下，成交电量直接等于申报电量。
    - 四类考核边界基于“校正后负荷基准”与“负荷误差容忍区”。
    - 目标函数统一使用规则锚定价差的非负部分（保守价差）。
    """
    lt_price = np.asarray(params["lt_price"], dtype=float)
    # [改动1] 改进策略要求使用规则锚定的日前参考价格 P^{DA,rule} 替代原 da_price 直接构造目标价差
    da_rule_price = np.asarray(params.get("da_rule_price", params.get("da_price")), dtype=float)
    load_series = np.asarray(
        params.get("forecast_load", params.get("load")),
        dtype=float,
    )
    # [改动1] 实际用电量 Q^{actual} 用于计算 Q^{above}=0.6*Q^{actual}；若未单独提供则回退到 load
    actual_load = np.asarray(
        params.get("actual_load", params.get("load", params.get("forecast_load"))),
        dtype=float,
    )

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
    # [改动2] 按改进策略更新四类边界比例与罚则系数默认值
    theta_minus = float(params.get("theta_minus", 0.33))
    theta_plus = float(params.get("theta_plus", 1.05))
    gamma_minus = float(params.get("gamma_minus", 0.23))
    gamma_plus = float(params.get("gamma_plus", 0.50))
    kappa_1 = float(params.get("kappa_1", 1.60))
    kappa_2 = float(params.get("kappa_2", 1.10))
    kappa_3 = float(params.get("kappa_3", 1.30))
    kappa_4 = float(params.get("kappa_4", 0.85))
    # [改动1] 新增固定负荷校正项与误差容忍区参数
    b_load = float(params.get("b_load", 10.34))
    epsilon_load = float(params.get("epsilon_load", 8.7))

    if not (len(lt_price) == len(da_rule_price) == len(load_series) == len(actual_load) == num_time_steps):
        raise ValueError(
            "lt_price、da_rule_price、load_series、actual_load 的长度必须一致，且等于 num_time_steps。"
        )
    if len(bid_quantity_upper_bound) != num_time_steps:
        raise ValueError("bid_quantity_upper_bound 的长度必须等于 num_time_steps。")
    if len(bid_price_upper_bound) != num_time_steps:
        raise ValueError("bid_price_upper_bound 的长度必须等于 num_time_steps。")
    if len(bid_price_lower_bound) != num_time_steps:
        raise ValueError("bid_price_lower_bound 的长度必须等于 num_time_steps。")

    time_set = range(num_time_steps)
    # [改动1] 按改进策略定义 Q^{above}、校正负荷基准 Q~、规则锚定价差与保守价差
    q_above = alpha_0 * actual_load
    q_tilde = load_series + b_load
    delta_rule = lt_price - da_rule_price
    delta_safe = np.maximum(delta_rule, 0.0)

    model = gp.Model("shanxi_retail_strategy")
    model.setParam("OutputFlag", 0)

    # [改动3] 改进策略删除两段报价与二进制成交结构，改为单一总申报变量
    q_bid_total = model.addVars(time_set, lb=0.0, name="Q_bid")
    # [改动3] 保留单一报价价格变量，并固定为顶价申报
    p_bid = model.addVars(time_set, name="P_bid")
    # [改动3] 连续申报—连续成交：成交电量单独建模但由等式约束与申报量相等
    q_lt_clear = model.addVars(time_set, lb=0.0, name="Q_LT_clear")
    # [改动3] 新增净合约电量变量
    q_net = model.addVars(time_set, lb=0.0, name="Q_net")

    # 松弛变量用来线性化 max(0, ·) 型考核项。
    q_def = model.addVars(time_set, lb=0.0, name="Q_def")
    q_exc = model.addVars(time_set, lb=0.0, name="Q_exc")
    q_dev_neg = model.addVars(time_set, lb=0.0, name="Q_dev_neg")
    q_dev_pos = model.addVars(time_set, lb=0.0, name="Q_dev_pos")

    # C1: 申报电量上界。
    model.addConstrs(
        (q_bid_total[t] <= bid_quantity_upper_bound[t] for t in time_set),
        name="bid_upper_bound",
    )
    # C2: 申报价格上下界。
    model.addConstrs(
        (p_bid[t] >= bid_price_lower_bound[t] for t in time_set),
        name="bid_price_lower_bound",
    )
    model.addConstrs(
        (p_bid[t] <= bid_price_upper_bound[t] for t in time_set),
        name="bid_price_upper_bound",
    )
    # C3: 顶价申报约束。
    model.addConstrs(
        (p_bid[t] == bid_price_upper_bound[t] for t in time_set),
        name="bid_at_price_cap",
    )

    # [改动4] 连续申报—连续成交约束：Q^{LT,clear}_{t}=Q^{bid}_{t}
    model.addConstrs(
        (q_lt_clear[t] == q_bid_total[t] for t in time_set),
        name="continuous_bid_and_clear",
    )
    # [改动4] 净合约电量定义：Q^{net}_{t}=Q^{above}_{t}+Q^{LT,clear}_{t}
    model.addConstrs(
        (q_net[t] == q_above[t] + q_lt_clear[t] for t in time_set),
        name="net_contract_quantity",
    )

    # [改动5] 四类考核松弛变量改为基于校正负荷基准 q_tilde 和容忍区 epsilon_load
    model.addConstrs(
        (q_def[t] >= theta_minus * q_tilde[t] - epsilon_load - q_bid_total[t] for t in time_set),
        name="deficit_penalty_trigger",
    )
    model.addConstrs(
        (q_exc[t] >= q_bid_total[t] - theta_plus * q_tilde[t] - epsilon_load for t in time_set),
        name="excess_penalty_trigger",
    )
    model.addConstrs(
        (q_dev_neg[t] >= gamma_minus * q_tilde[t] - epsilon_load - q_lt_clear[t] for t in time_set),
        name="negative_curve_penalty_trigger",
    )
    model.addConstrs(
        (q_dev_pos[t] >= q_lt_clear[t] - gamma_plus * q_tilde[t] - epsilon_load for t in time_set),
        name="positive_curve_penalty_trigger",
    )

    # [改动6] 目标函数统一使用保守价差 delta_safe，不再区分正负价差方向
    spread_cost = gp.quicksum(delta_safe[t] * q_lt_clear[t] for t in time_set)
    deficit_cost = gp.quicksum(kappa_1 * delta_safe[t] * q_def[t] for t in time_set)
    excess_cost = gp.quicksum(kappa_2 * delta_safe[t] * q_exc[t] for t in time_set)
    dev_neg_cost = gp.quicksum(kappa_3 * delta_safe[t] * q_dev_neg[t] for t in time_set)
    dev_pos_cost = gp.quicksum(kappa_4 * delta_safe[t] * q_dev_pos[t] for t in time_set)

    model.setObjective(
        num_days * (spread_cost + deficit_cost + excess_cost + dev_neg_cost + dev_pos_cost),
        GRB.MINIMIZE,
    )
    model.optimize()

    if model.status != GRB.OPTIMAL:
        raise RuntimeError(f"未找到最优解，Gurobi 状态码: {model.status}")

    q_bid_val = np.array([q_bid_total[t].X for t in time_set])
    p_bid_val = np.array([p_bid[t].X for t in time_set])
    q_lt_clear_val = np.array([q_lt_clear[t].X for t in time_set])
    q_net_val = np.array([q_net[t].X for t in time_set])
    q_def_val = np.array([q_def[t].X for t in time_set])
    q_exc_val = np.array([q_exc[t].X for t in time_set])
    q_dev_neg_val = np.array([q_dev_neg[t].X for t in time_set])
    q_dev_pos_val = np.array([q_dev_pos[t].X for t in time_set])

    # [改动6] 成本分解改为基于 delta_safe
    spread_cost_val = num_days * delta_safe * q_lt_clear_val
    deficit_cost_val = num_days * kappa_1 * delta_safe * q_def_val
    excess_cost_val = num_days * kappa_2 * delta_safe * q_exc_val
    dev_neg_cost_val = num_days * kappa_3 * delta_safe * q_dev_neg_val
    dev_pos_cost_val = num_days * kappa_4 * delta_safe * q_dev_pos_val

    hourly_results = []
    for t in time_set:
        hourly_results.append(
            {
                "h": t,
                "Q_bid": q_bid_val[t],
                "Q_LT_clear": q_lt_clear_val[t],
                "Q_above": q_above[t],
                "Q_net": q_net_val[t],
                "Q_tilde": q_tilde[t],  # [改动7] 新增校正负荷基准输出
                "Q_def": q_def_val[t],
                "Q_exc": q_exc_val[t],
                "Q_dev_neg": q_dev_neg_val[t],
                "Q_dev_pos": q_dev_pos_val[t],
                "P_bid": p_bid_val[t],  # [改动7] 单一报价输出
                "Delta_rule": delta_rule[t],  # [改动7] 新增规则锚定价差输出
                "Delta_safe": delta_safe[t],  # [改动7] 新增保守价差输出
            }
        )

    results = {
        "status": "Optimal",
        "obj_value": model.ObjVal,
        "Q_bid": q_bid_val,
        "P_bid": p_bid_val,
        "Q_LT_clear": q_lt_clear_val,
        "Q_above": q_above,
        "Q_net": q_net_val,
        "Q_tilde": q_tilde,  # [改动7] 新增校正负荷基准输出
        "Q_def": q_def_val,
        "Q_exc": q_exc_val,
        "Q_dev_neg": q_dev_neg_val,
        "Q_dev_pos": q_dev_pos_val,
        "Delta_rule": delta_rule,  # [改动7] 新增规则锚定价差输出
        "Delta_safe": delta_safe,  # [改动7] 新增保守价差输出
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