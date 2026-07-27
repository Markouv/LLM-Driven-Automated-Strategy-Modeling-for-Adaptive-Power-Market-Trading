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

    当前版本依据改进后的策略逻辑：
    1. 使用单段申报电量 Q_bid[t]
    2. 在“报顶价确保成交”前提下，成交电量 Q_LT_clear[t] = Q_bid[t]
    3. 使用负荷偏差校正、安全带与保守价差
    4. 对缺额与高偏差考核引入软松弛变量及惩罚项
    """
    lt_price = np.asarray(params["lt_price"], dtype=float)
    da_price = np.asarray(params["da_price"], dtype=float)
    load_series = np.asarray(
        params.get("forecast_load", params.get("load")),
        dtype=float,
    )
    actual_load = np.asarray(params.get("actual_load", params.get("load")), dtype=float)

    num_time_steps = int(params.get("num_time_steps", len(load_series)))
    num_days = float(params.get("num_days", 1.0))

    bid_quantity_upper_bound = np.asarray(
        params.get("bid_quantity_upper_bound", 1.2 * actual_load),
        dtype=float,
    )
    bid_price_upper_bound = np.asarray(
        params.get("bid_price_upper_bound", np.full(num_time_steps, 2000.0)),
        dtype=float,
    )

    alpha_0 = float(params.get("alpha_0", 0.60))
    # [改动2] 按改进策略更新阈值参数默认值
    theta_minus = float(params.get("theta_minus", 0.32))
    theta_plus = float(params.get("theta_plus", 1.08))
    gamma_minus = float(params.get("gamma_minus", 0.80))
    gamma_plus = float(params.get("gamma_plus", 0.58))
    # [改动2] 按改进策略更新罚款权重参数默认值
    kappa_1 = float(params.get("kappa_1", 1.35))
    kappa_2 = float(params.get("kappa_2", 1.10))
    kappa_3 = float(params.get("kappa_3", 1.00))
    kappa_4 = float(params.get("kappa_4", 1.05))

    # [改动1] 按改进策略新增负荷校正、安全带、保守价差参数
    beta_q = float(params.get("beta_q", 0.03))
    mu_q = float(params.get("mu_q", 5.0))
    r_guard = float(params.get("r_guard", 0.05))
    f_guard = float(params.get("f_guard", 5.19))
    lambda_da = float(params.get("lambda_da", 18.0))

    if not (len(lt_price) == len(da_price) == len(load_series) == len(actual_load) == num_time_steps):
        raise ValueError("lt_price、da_price、load_series、actual_load 的长度必须一致，且等于 num_time_steps。")
    if len(bid_quantity_upper_bound) != num_time_steps:
        raise ValueError("bid_quantity_upper_bound 的长度必须等于 num_time_steps。")
    if len(bid_price_upper_bound) != num_time_steps:
        raise ValueError("bid_price_upper_bound 的长度必须等于 num_time_steps。")

    time_set = range(num_time_steps)

    # [改动3] 按改进策略采用实际负荷定义 Q_above，并构造负荷校正、安全带与保守价差
    q_above = alpha_0 * actual_load
    q_corr = load_series * (1.0 + beta_q) + mu_q
    eta_guard = np.maximum(r_guard * q_corr, f_guard)
    q_tilde = q_corr + eta_guard

    bar_delta_plus = np.maximum(lt_price - (da_price + lambda_da), 0.0)
    bar_delta_minus = np.maximum((da_price - lambda_da) - lt_price, 0.0)
    bar_delta = bar_delta_plus - bar_delta_minus

    # [改动6] 按改进策略定义软约束惩罚系数
    median_abs_bar_delta = float(np.median(np.abs(bar_delta)))
    rho_def = float(params.get("rho_def", 0.3 * kappa_1 * median_abs_bar_delta))
    rho_pos = float(params.get("rho_pos", 0.3 * kappa_4 * median_abs_bar_delta))

    model = gp.Model("shanxi_retail_strategy")
    model.setParam("OutputFlag", 0)

    # [改动4] 改为单段申报量与成交量建模
    q_bid = model.addVars(time_set, lb=0.0, name="Q_bid")
    q_lt_clear = model.addVars(time_set, lb=0.0, name="Q_LT_clear")
    q_net = model.addVars(time_set, lb=0.0, name="Q_net")

    # [改动4] 各类考核松弛变量
    q_def = model.addVars(time_set, lb=0.0, name="Q_def")
    q_exc = model.addVars(time_set, lb=0.0, name="Q_exc")
    q_dev_neg = model.addVars(time_set, lb=0.0, name="Q_dev_low")
    q_dev_pos = model.addVars(time_set, lb=0.0, name="Q_dev_high")

    # [改动4] 新增软松弛变量
    b_def = model.addVars(time_set, lb=0.0, name="b_def")
    b_pos = model.addVars(time_set, lb=0.0, name="b_pos")

    # [改动5] 申报电量边界
    model.addConstrs(
        (q_bid[t] <= bid_quantity_upper_bound[t] for t in time_set),
        name="bid_upper_bound",
    )

    # [改动5] 在报顶价确保成交前提下，成交等于申报
    model.addConstrs(
        (q_lt_clear[t] == q_bid[t] for t in time_set),
        name="clear_equals_bid",
    )

    # [改动5] 净合约电量定义
    model.addConstrs(
        (q_net[t] == q_above[t] + q_lt_clear[t] for t in time_set),
        name="net_contract_quantity",
    )

    # [改动5] 缺额考核约束：Q_def >= theta^- * Q_tilde - Q_bid - b_def
    model.addConstrs(
        (q_def[t] >= theta_minus * q_tilde[t] - q_bid[t] - b_def[t] for t in time_set),
        name="deficit_penalty_trigger",
    )

    # [改动5] 超额考核约束：Q_excess >= Q_bid - 1.08 * Q_actual
    model.addConstrs(
        (q_exc[t] >= q_bid[t] - theta_plus * actual_load[t] for t in time_set),
        name="excess_penalty_trigger",
    )

    # [改动5] 低偏差考核约束：Q_dev_low >= 0.8 * Q_actual - Q_net
    model.addConstrs(
        (q_dev_neg[t] >= gamma_minus * actual_load[t] - q_net[t] for t in time_set),
        name="negative_curve_penalty_trigger",
    )

    # [改动5] 高偏差/正偏差考核约束：Q_dev_high >= Q_LT_clear - gamma^+ * Q_tilde - b_pos
    model.addConstrs(
        (q_dev_pos[t] >= q_lt_clear[t] - gamma_plus * q_tilde[t] - b_pos[t] for t in time_set),
        name="positive_curve_penalty_trigger",
    )

    # [改动6] 按改进策略使用保守价差构造目标函数
    spread_cost = gp.quicksum(bar_delta[t] * q_lt_clear[t] for t in time_set)
    deficit_cost = gp.quicksum(kappa_1 * bar_delta_plus[t] * q_def[t] for t in time_set)
    excess_cost = gp.quicksum(kappa_2 * bar_delta_minus[t] * q_exc[t] for t in time_set)
    dev_neg_cost = gp.quicksum(kappa_3 * bar_delta_plus[t] * q_dev_neg[t] for t in time_set)
    dev_pos_cost = gp.quicksum(kappa_4 * bar_delta_minus[t] * q_dev_pos[t] for t in time_set)
    soft_cost = gp.quicksum(rho_def * b_def[t] + rho_pos * b_pos[t] for t in time_set)

    model.setObjective(
        num_days * (spread_cost + deficit_cost + excess_cost + dev_neg_cost + dev_pos_cost + soft_cost),
        GRB.MINIMIZE,
    )
    model.optimize()

    if model.status != GRB.OPTIMAL:
        raise RuntimeError(f"未找到最优解，Gurobi 状态码: {model.status}")

    # [改动7] 提取单段模型结果
    q_bid_val = np.array([q_bid[t].X for t in time_set])
    q_lt_clear_val = np.array([q_lt_clear[t].X for t in time_set])
    q_net_val = np.array([q_net[t].X for t in time_set])
    q_def_val = np.array([q_def[t].X for t in time_set])
    q_exc_val = np.array([q_exc[t].X for t in time_set])
    q_dev_neg_val = np.array([q_dev_neg[t].X for t in time_set])
    q_dev_pos_val = np.array([q_dev_pos[t].X for t in time_set])
    b_def_val = np.array([b_def[t].X for t in time_set])
    b_pos_val = np.array([b_pos[t].X for t in time_set])

    spread_cost_val = num_days * bar_delta * q_lt_clear_val
    deficit_cost_val = num_days * kappa_1 * bar_delta_plus * q_def_val
    excess_cost_val = num_days * kappa_2 * bar_delta_minus * q_exc_val
    dev_neg_cost_val = num_days * kappa_3 * bar_delta_plus * q_dev_neg_val
    dev_pos_cost_val = num_days * kappa_4 * bar_delta_minus * q_dev_pos_val
    soft_def_cost_val = num_days * rho_def * b_def_val
    soft_pos_cost_val = num_days * rho_pos * b_pos_val

    hourly_results = []
    for t in time_set:
        hourly_results.append(
            {
                "h": t,
                "Q_bid": q_bid_val[t],
                "Q_LT_clear": q_lt_clear_val[t],
                "Q_above": q_above[t],
                "Q_net": q_net_val[t],
                "Q_corr": q_corr[t],
                "eta_guard": eta_guard[t],
                "Q_tilde": q_tilde[t],
                "Q_def": q_def_val[t],
                "Q_exc": q_exc_val[t],
                "Q_dev_neg": q_dev_neg_val[t],
                "Q_dev_pos": q_dev_pos_val[t],
                "b_def": b_def_val[t],
                "b_pos": b_pos_val[t],
                "P_bid": bid_price_upper_bound[t],  # [改动5] 执行规则：报顶价
                "Bar_Delta": bar_delta[t],
                "Bar_Delta_plus": bar_delta_plus[t],
                "Bar_Delta_minus": bar_delta_minus[t],
            }
        )

    results = {
        "status": "Optimal",
        "obj_value": model.ObjVal,
        "Q_bid": q_bid_val,
        "Q_LT_clear": q_lt_clear_val,
        "Q_above": q_above,
        "Q_net": q_net_val,
        "Q_corr": q_corr,
        "eta_guard": eta_guard,
        "Q_tilde": q_tilde,
        "Q_def": q_def_val,
        "Q_exc": q_exc_val,
        "Q_dev_neg": q_dev_neg_val,
        "Q_dev_pos": q_dev_pos_val,
        "b_def": b_def_val,
        "b_pos": b_pos_val,
        "P_bid": bid_price_upper_bound,  # [改动5] 执行规则：报顶价
        "Bar_Delta": bar_delta,
        "Bar_Delta_plus": bar_delta_plus,
        "Bar_Delta_minus": bar_delta_minus,
        "rho_def": rho_def,
        "rho_pos": rho_pos,
        "hourly_results": hourly_results,
        "cost_breakdown": {
            "spread_cost": float(spread_cost_val.sum()),
            "deficit_cost": float(deficit_cost_val.sum()),
            "excess_cost": float(excess_cost_val.sum()),
            "dev_neg_cost": float(dev_neg_cost_val.sum()),
            "dev_pos_cost": float(dev_pos_cost_val.sum()),
            "soft_def_cost": float(soft_def_cost_val.sum()),
            "soft_pos_cost": float(soft_pos_cost_val.sum()),
        },
    }
    return results