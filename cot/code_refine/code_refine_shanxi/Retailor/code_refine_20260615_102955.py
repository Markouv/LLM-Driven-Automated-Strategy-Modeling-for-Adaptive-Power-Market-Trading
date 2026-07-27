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

    当前版本按改进后的策略逻辑实现：
    1. 优化层只决定每时段总申报电量 Q_bid[h]
    2. 执行层采用顶价报价，因此成交量直接等于申报量 Q_LT_clear[h] = Q_bid[h]
    3. 引入日前价格误差情景，对情景总成本做期望成本最小化
    4. 引入 CVaR 风险惩罚项
    5. 引入围绕安全中枢申报比例的稳定性惩罚项
    """
    lt_price = np.asarray(params["lt_price"], dtype=float)
    da_price = np.asarray(params["da_price"], dtype=float)
    load_series = np.asarray(
        params.get("forecast_load", params.get("load")),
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
    theta_minus = float(params.get("theta_minus", 0.30))
    theta_plus = float(params.get("theta_plus", 1.08))
    gamma_plus = float(params.get("gamma_plus", 0.55))
    kappa_1 = float(params.get("kappa_1", 1.50))
    kappa_2 = float(params.get("kappa_2", 1.20))
    kappa_3 = float(params.get("kappa_3", 1.10))
    kappa_4 = float(params.get("kappa_4", 0.90))

    # [改动1] 新增安全裕量、CVaR 与稳定性惩罚参数，来源：改进策略“1.4 已知参数”“3.1 完整目标函数”
    epsilon_def_minus = float(params.get("epsilon_def_minus", 0.0))
    epsilon_exc_plus = float(params.get("epsilon_exc_plus", 0.0))
    epsilon_dev_plus = float(params.get("epsilon_dev_plus", 0.0))
    risk_lambda = float(params.get("lambda", 0.0))
    cvar_alpha = float(params.get("alpha", 0.95))
    lambda_q = float(params.get("lambda_q", 0.0))
    rho_bar = float(params.get("rho_bar", 0.50))

    # [改动1] 新增日前价格误差情景与情景概率，来源：改进策略“1.2 优化变量”“1.4 已知参数”
    da_price_error_scenarios = np.asarray(
        params.get("da_price_error_scenarios", np.zeros((1, num_time_steps))),
        dtype=float,
    )
    scenario_probabilities = np.asarray(
        params.get("scenario_probabilities", np.array([1.0])),
        dtype=float,
    )

    if not (len(lt_price) == len(da_price) == len(load_series) == num_time_steps):
        raise ValueError("lt_price、da_price、load_series 的长度必须一致，且等于 num_time_steps。")
    if len(bid_quantity_upper_bound) != num_time_steps:
        raise ValueError("bid_quantity_upper_bound 的长度必须等于 num_time_steps。")
    if len(bid_price_upper_bound) != num_time_steps:
        raise ValueError("bid_price_upper_bound 的长度必须等于 num_time_steps。")
    if len(bid_price_lower_bound) != num_time_steps:
        raise ValueError("bid_price_lower_bound 的长度必须等于 num_time_steps。")

    # [改动1] 情景输入校验，来源：改进策略“2.11 情景概率约束”
    if da_price_error_scenarios.ndim == 1:
        da_price_error_scenarios = da_price_error_scenarios.reshape(1, -1)
    if da_price_error_scenarios.shape[1] != num_time_steps:
        raise ValueError("da_price_error_scenarios 的列数必须等于 num_time_steps。")
    num_scenarios = da_price_error_scenarios.shape[0]
    if len(scenario_probabilities) != num_scenarios:
        raise ValueError("scenario_probabilities 的长度必须等于情景数。")
    if np.any(scenario_probabilities < 0):
        raise ValueError("scenario_probabilities 必须非负。")
    if not np.isclose(float(np.sum(scenario_probabilities)), 1.0):
        raise ValueError("scenario_probabilities 之和必须为 1。")
    if not (0.0 < cvar_alpha < 1.0):
        raise ValueError("alpha 必须在 (0, 1) 区间内。")

    time_set = range(num_time_steps)
    scenario_set = range(num_scenarios)
    q_above = alpha_0 * load_series

    # [改动2] 将单情景价格扩展为多情景价格与价差，来源：改进策略“1.3 中间变量”
    da_price_scenario = da_price.reshape(1, -1) + da_price_error_scenarios
    delta_scenario = lt_price.reshape(1, -1) - da_price_scenario
    delta_plus_scenario = np.maximum(delta_scenario, 0.0)
    delta_minus_scenario = np.maximum(-delta_scenario, 0.0)

    # [改动2] 定义加入安全裕量后的有效阈值，来源：改进策略“1.3 中间变量”
    theta_minus_eff = theta_minus - epsilon_def_minus
    theta_plus_eff = theta_plus - epsilon_exc_plus
    gamma_plus_eff = gamma_plus - epsilon_dev_plus

    model = gp.Model("shanxi_retail_strategy")
    model.setParam("OutputFlag", 0)

    # [改动3] 取消分段申报结构，改为单总量申报，来源：改进策略“2.1 申报总量约束”
    q_bid_total = model.addVars(time_set, lb=0.0, name="Q_bid")
    # [改动3] 顶价申报且确保成交，因此成交量直接等于申报量，来源：改进策略“2.2 成交量与申报量一致约束”
    q_lt_clear = model.addVars(time_set, lb=0.0, name="Q_LT_clear")
    # [改动4] 新增净合约电量变量，来源：改进策略“1.2 优化变量”“2.5 净合约电量定义约束”
    q_net = model.addVars(time_set, name="Q_net")

    # 松弛变量用来线性化 max(0, ·) 型考核项。
    q_def = model.addVars(time_set, lb=0.0, name="Q_def")
    q_exc = model.addVars(time_set, lb=0.0, name="Q_exc")
    q_dev_neg = model.addVars(time_set, lb=0.0, name="Q_dev_neg")
    q_dev_pos = model.addVars(time_set, lb=0.0, name="Q_dev_pos")

    # [改动4] 新增稳定性惩罚线性化辅助变量，来源：改进策略“2.8 稳定性惩罚线性化约束”
    u_pos = model.addVars(time_set, lb=0.0, name="u_pos")
    u_neg = model.addVars(time_set, lb=0.0, name="u_neg")

    # [改动4] 新增情景成本与 CVaR 变量，来源：改进策略“1.2 优化变量”“2.9-2.10”
    z_scenario = model.addVars(scenario_set, name="Z")
    eta = model.addVar(lb=-GRB.INFINITY, name="eta")
    xi = model.addVars(scenario_set, lb=0.0, name="xi")

    # [改动5] 申报总量上界约束，来源：改进策略“2.1 申报总量约束”
    model.addConstrs(
        (q_bid_total[t] <= bid_quantity_upper_bound[t] for t in time_set),
        name="bid_upper_bound",
    )

    # [改动5] 顶价执行层映射：报价固定为上限价；优化层不再优化报价，来源：改进策略“执行层映射规则”
    # 使用常量矩阵在结果中返回，不再作为优化变量建模。

    # [改动5] 成交量与申报量一致，来源：改进策略“2.2 成交量与申报量一致约束”
    model.addConstrs(
        (q_lt_clear[t] == q_bid_total[t] for t in time_set),
        name="clear_equals_bid",
    )

    # [改动5] 缺额/超额考核改为使用安全裕量后的有效阈值，来源：改进策略“2.3”“2.4”
    model.addConstrs(
        (q_def[t] >= theta_minus_eff * load_series[t] - q_bid_total[t] for t in time_set),
        name="deficit_penalty_trigger",
    )
    model.addConstrs(
        (q_exc[t] >= q_bid_total[t] - theta_plus_eff * load_series[t] for t in time_set),
        name="excess_penalty_trigger",
    )

    # [改动5] 新增净合约电量定义，来源：改进策略“2.5 净合约电量定义约束”
    model.addConstrs(
        (q_net[t] == q_above[t] + q_lt_clear[t] for t in time_set),
        name="net_contract_quantity",
    )

    # [改动5] 低偏差基于净合约电量 0.8*负荷阈值，来源：改进策略“2.6 低偏差电量约束”
    model.addConstrs(
        (q_dev_neg[t] >= 0.8 * load_series[t] - q_net[t] for t in time_set),
        name="negative_deviation_penalty_trigger",
    )

    # [改动5] 正偏差阈值改为 gamma_plus_eff，来源：改进策略“2.7 正偏差电量约束”
    model.addConstrs(
        (q_dev_pos[t] >= q_lt_clear[t] - gamma_plus_eff * load_series[t] for t in time_set),
        name="positive_deviation_penalty_trigger",
    )

    # [改动5] 新增稳定性惩罚线性化约束，来源：改进策略“2.8 稳定性惩罚线性化约束”
    model.addConstrs(
        (
            q_bid_total[t] - rho_bar * load_series[t] == u_pos[t] - u_neg[t]
            for t in time_set
        ),
        name="stability_abs_linearization",
    )

    # [改动5] 新增情景总成本定义约束，来源：改进策略“2.9 情景总成本定义约束”
    model.addConstrs(
        (
            z_scenario[w]
            == gp.quicksum(
                delta_scenario[w, t] * q_lt_clear[t]
                + kappa_1 * delta_plus_scenario[w, t] * q_def[t]
                + kappa_2 * delta_minus_scenario[w, t] * q_exc[t]
                + kappa_3 * delta_plus_scenario[w, t] * q_dev_neg[t]
                + kappa_4 * delta_minus_scenario[w, t] * q_dev_pos[t]
                for t in time_set
            )
            for w in scenario_set
        ),
        name="scenario_total_cost",
    )

    # [改动5] 新增 CVaR 线性化约束，来源：改进策略“2.10 CVaR 风险线性化约束”
    model.addConstrs(
        (xi[w] >= z_scenario[w] - eta for w in scenario_set),
        name="cvar_excess_loss",
    )

    # [改动6] 目标函数改为：期望成本 + CVaR 风险惩罚 + 稳定性惩罚，来源：改进策略“3.1 完整目标函数”
    expected_cost = gp.quicksum(
        scenario_probabilities[w] * z_scenario[w] for w in scenario_set
    )
    cvar_cost = eta + (1.0 / (1.0 - cvar_alpha)) * gp.quicksum(
        scenario_probabilities[w] * xi[w] for w in scenario_set
    )
    stability_cost = gp.quicksum(u_pos[t] + u_neg[t] for t in time_set)

    model.setObjective(
        num_days * (expected_cost + risk_lambda * cvar_cost + lambda_q * stability_cost),
        GRB.MINIMIZE,
    )
    model.optimize()

    if model.status != GRB.OPTIMAL:
        raise RuntimeError(f"未找到最优解，Gurobi 状态码: {model.status}")

    q_bid_val = np.array([q_bid_total[t].X for t in time_set])
    q_lt_clear_val = np.array([q_lt_clear[t].X for t in time_set])
    q_net_val = np.array([q_net[t].X for t in time_set])
    q_def_val = np.array([q_def[t].X for t in time_set])
    q_exc_val = np.array([q_exc[t].X for t in time_set])
    q_dev_neg_val = np.array([q_dev_neg[t].X for t in time_set])
    q_dev_pos_val = np.array([q_dev_pos[t].X for t in time_set])
    u_pos_val = np.array([u_pos[t].X for t in time_set])
    u_neg_val = np.array([u_neg[t].X for t in time_set])
    z_scenario_val = np.array([z_scenario[w].X for w in scenario_set])
    xi_val = np.array([xi[w].X for w in scenario_set])
    eta_val = eta.X

    # [改动7] 执行层报价按顶价映射返回，来源：改进策略“执行层映射规则”
    p_bid_val = bid_price_upper_bound.copy()

    expected_cost_val = num_days * float(np.dot(scenario_probabilities, z_scenario_val))
    cvar_value_val = float(
        eta_val + (1.0 / (1.0 - cvar_alpha)) * np.dot(scenario_probabilities, xi_val)
    )
    cvar_penalty_val = num_days * risk_lambda * cvar_value_val
    stability_raw_val = float(np.sum(u_pos_val + u_neg_val))
    stability_penalty_val = num_days * lambda_q * stability_raw_val

    # [改动7] 保留逐小时成本拆解，使用情景概率加权后的期望单小时成本
    delta_expected = np.dot(scenario_probabilities, delta_scenario)
    delta_plus_expected = np.dot(scenario_probabilities, delta_plus_scenario)
    delta_minus_expected = np.dot(scenario_probabilities, delta_minus_scenario)

    spread_cost_val = num_days * delta_expected * q_lt_clear_val
    deficit_cost_val = num_days * kappa_1 * delta_plus_expected * q_def_val
    excess_cost_val = num_days * kappa_2 * delta_minus_expected * q_exc_val
    dev_neg_cost_val = num_days * kappa_3 * delta_plus_expected * q_dev_neg_val
    dev_pos_cost_val = num_days * kappa_4 * delta_minus_expected * q_dev_pos_val

    hourly_results = []
    for t in time_set:
        hourly_results.append(
            {
                "h": t,
                "Q_bid": q_bid_val[t],
                "Q_LT_clear": q_lt_clear_val[t],
                "Q_above": q_above[t],
                "Q_net": q_net_val[t],
                "Q_def": q_def_val[t],
                "Q_exc": q_exc_val[t],
                "Q_dev_neg": q_dev_neg_val[t],
                "Q_dev_pos": q_dev_pos_val[t],
                "u_pos": u_pos_val[t],
                "u_neg": u_neg_val[t],
                "P_bid": p_bid_val[t],
                "Delta_hat_expected": delta_expected[t],
                "Delta_hat_plus_expected": delta_plus_expected[t],
                "Delta_hat_minus_expected": delta_minus_expected[t],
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
        "Q_def": q_def_val,
        "Q_exc": q_exc_val,
        "Q_dev_neg": q_dev_neg_val,
        "Q_dev_pos": q_dev_pos_val,
        "u_pos": u_pos_val,
        "u_neg": u_neg_val,
        "eta": eta_val,
        "xi": xi_val,
        "Z_scenario": z_scenario_val,
        "scenario_probabilities": scenario_probabilities,
        "da_price_scenario": da_price_scenario,
        "Delta_hat_scenario": delta_scenario,
        "Delta_hat_plus_scenario": delta_plus_scenario,
        "Delta_hat_minus_scenario": delta_minus_scenario,
        "Delta_hat_expected": delta_expected,
        "Delta_hat_plus_expected": delta_plus_expected,
        "Delta_hat_minus_expected": delta_minus_expected,
        "hourly_results": hourly_results,
        "cost_breakdown": {
            "expected_spread_cost": float(spread_cost_val.sum()),
            "expected_deficit_cost": float(deficit_cost_val.sum()),
            "expected_excess_cost": float(excess_cost_val.sum()),
            "expected_dev_neg_cost": float(dev_neg_cost_val.sum()),
            "expected_dev_pos_cost": float(dev_pos_cost_val.sum()),
            "expected_total_cost": expected_cost_val,
            "cvar_value": float(cvar_value_val),
            "cvar_penalty": float(cvar_penalty_val),
            "stability_raw": stability_raw_val,
            "stability_penalty": float(stability_penalty_val),
        },
    }
    return results