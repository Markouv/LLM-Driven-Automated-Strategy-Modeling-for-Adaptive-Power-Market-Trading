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

    改进后模型说明：
    1. 删除原两段报价、二进制成交变量与大 M 成交结构
    2. 在“报顶价保成交”假设下，直接令 Q_LT_clear[h] = Q_bid[h]
    3. 使用负荷偏差校正基准 Q_tilde[h] = max(load[h] - b_Q, 0)
    4. 引入四类软约束松弛变量 u_def/u_exc/u_neg/u_pos
    5. 在目标函数中加入软约束鲁棒惩罚成本
    """
    lt_price = np.asarray(params["lt_price"], dtype=float)
    da_price = np.asarray(params["da_price"], dtype=float)
    load_series = np.asarray(
        params.get("forecast_load", params.get("load")),
        dtype=float,
    )
    # [改动1] 按改进策略新增实际负荷输入；若未单独提供，则回退到 load/forecast_load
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

    alpha_0 = float(params.get("alpha_0", 0.60))
    # [改动1] 按改进策略将缺额触发系数更新为 theta_minus_new=0.28
    theta_minus = float(params.get("theta_minus", 0.28))
    theta_plus = float(params.get("theta_plus", 1.08))
    # [改动1] 按改进策略将负曲线偏差触发系数默认更新为 gamma_minus=0.8
    gamma_minus = float(params.get("gamma_minus", 0.80))
    gamma_plus = float(params.get("gamma_plus", 0.55))
    # [改动1] 新增正曲线偏差非对称安全裕量 m_plus
    m_plus = float(params.get("m_plus", 0.0))
    # [改动1] 新增负荷偏差校正量 b_Q
    b_q = float(params.get("b_q", 0.0))
    kappa_1 = float(params.get("kappa_1", 1.50))
    kappa_2 = float(params.get("kappa_2", 1.20))
    kappa_3 = float(params.get("kappa_3", 1.10))
    kappa_4 = float(params.get("kappa_4", 0.90))
    # [改动1] 新增四类软约束惩罚系数 rho_def/rho_exc/rho_neg/rho_pos
    rho_def = float(params.get("rho_def", 0.0))
    rho_exc = float(params.get("rho_exc", 0.0))
    rho_neg = float(params.get("rho_neg", 0.0))
    rho_pos = float(params.get("rho_pos", 0.0))

    if not (len(lt_price) == len(da_price) == len(load_series) == len(actual_load) == num_time_steps):
        raise ValueError("lt_price、da_price、load_series、actual_load 的长度必须一致，且等于 num_time_steps。")
    if len(bid_quantity_upper_bound) != num_time_steps:
        raise ValueError("bid_quantity_upper_bound 的长度必须等于 num_time_steps。")

    time_set = range(num_time_steps)
    delta = lt_price - da_price
    delta_plus = np.maximum(delta, 0.0)
    delta_minus = np.maximum(-delta, 0.0)
    # [改动2] 按改进策略，旬度以上合约电量基于实际用电量构造：Q_above=0.6*Q_actual
    q_above = alpha_0 * actual_load
    # [改动2] 按改进策略，负荷基准改为偏差校正后的 Q_tilde=max(load-b_Q,0)
    q_tilde = np.maximum(load_series - b_q, 0.0)
    # [改动2] 按改进策略定义 gamma_plus_eff = gamma_plus - m_plus
    gamma_plus_eff = gamma_plus - m_plus

    model = gp.Model("shanxi_retail_strategy")
    model.setParam("OutputFlag", 0)

    # [改动4] 改进策略删除原分段报价与成交二进制结构，仅保留总申报量与总成交量
    q_bid_total = model.addVars(time_set, lb=0.0, name="Q_bid")
    q_lt_clear = model.addVars(time_set, lb=0.0, name="Q_LT_clear")
    # [改动4] 新增净合约电量变量 Q_net
    q_net = model.addVars(time_set, lb=0.0, name="Q_net")

    # 松弛变量用来线性化 max(0, ·) 型考核项。
    q_def = model.addVars(time_set, lb=0.0, name="Q_def")
    q_exc = model.addVars(time_set, lb=0.0, name="Q_exc")
    q_dev_neg = model.addVars(time_set, lb=0.0, name="Q_dev_neg")
    q_dev_pos = model.addVars(time_set, lb=0.0, name="Q_dev_pos")

    # [改动4] 按改进策略新增四类软约束松弛变量
    u_def = model.addVars(time_set, lb=0.0, name="u_def")
    u_exc = model.addVars(time_set, lb=0.0, name="u_exc")
    u_neg = model.addVars(time_set, lb=0.0, name="u_neg")
    u_pos = model.addVars(time_set, lb=0.0, name="u_pos")

    # [改动5] 申报量上下界
    model.addConstrs(
        (q_bid_total[t] <= bid_quantity_upper_bound[t] for t in time_set),
        name="bid_upper_bound",
    )

    # [改动5] 按改进策略施加申报-成交联动约束：Q_LT_clear = Q_bid
    model.addConstrs(
        (q_lt_clear[t] == q_bid_total[t] for t in time_set),
        name="clear_equals_bid",
    )

    # [改动5] 按改进策略新增净合约电量定义：Q_net = Q_above + Q_LT_clear
    model.addConstrs(
        (q_net[t] == q_above[t] + q_lt_clear[t] for t in time_set),
        name="net_contract_quantity",
    )

    # [改动5] 按改进策略，将四类考核约束改为基于 Q_tilde 的软约束形式
    model.addConstrs(
        (q_def[t] >= theta_minus * q_tilde[t] - q_bid_total[t] - u_def[t] for t in time_set),
        name="deficit_penalty_trigger",
    )
    model.addConstrs(
        (q_exc[t] >= q_bid_total[t] - theta_plus * q_tilde[t] - u_exc[t] for t in time_set),
        name="excess_penalty_trigger",
    )
    model.addConstrs(
        (q_dev_neg[t] >= gamma_minus * q_tilde[t] - q_lt_clear[t] - u_neg[t] for t in time_set),
        name="negative_curve_penalty_trigger",
    )
    model.addConstrs(
        (q_dev_pos[t] >= q_lt_clear[t] - gamma_plus_eff * q_tilde[t] - u_pos[t] for t in time_set),
        name="positive_curve_penalty_trigger",
    )

    spread_cost = gp.quicksum(delta[t] * q_lt_clear[t] for t in time_set)
    deficit_cost = gp.quicksum(kappa_1 * delta_plus[t] * q_def[t] for t in time_set)
    excess_cost = gp.quicksum(kappa_2 * delta_minus[t] * q_exc[t] for t in time_set)
    dev_neg_cost = gp.quicksum(kappa_3 * delta_plus[t] * q_dev_neg[t] for t in time_set)
    dev_pos_cost = gp.quicksum(kappa_4 * delta_minus[t] * q_dev_pos[t] for t in time_set)
    # [改动6] 按改进策略新增鲁棒性惩罚成本
    robust_cost = gp.quicksum(
        rho_def * u_def[t] + rho_exc * u_exc[t] + rho_neg * u_neg[t] + rho_pos * u_pos[t]
        for t in time_set
    )

    model.setObjective(
        num_days * (spread_cost + deficit_cost + excess_cost + dev_neg_cost + dev_pos_cost + robust_cost),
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
    # [改动7] 新增四类软约束松弛变量结果提取
    u_def_val = np.array([u_def[t].X for t in time_set])
    u_exc_val = np.array([u_exc[t].X for t in time_set])
    u_neg_val = np.array([u_neg[t].X for t in time_set])
    u_pos_val = np.array([u_pos[t].X for t in time_set])

    spread_cost_val = num_days * delta * q_lt_clear_val
    deficit_cost_val = num_days * kappa_1 * delta_plus * q_def_val
    excess_cost_val = num_days * kappa_2 * delta_minus * q_exc_val
    dev_neg_cost_val = num_days * kappa_3 * delta_plus * q_dev_neg_val
    dev_pos_cost_val = num_days * kappa_4 * delta_minus * q_dev_pos_val
    robust_cost_val = num_days * (
        rho_def * u_def_val + rho_exc * u_exc_val + rho_neg * u_neg_val + rho_pos * u_pos_val
    )

    hourly_results = []
    for t in time_set:
        hourly_results.append(
            {
                "h": t,
                "Q_bid": q_bid_val[t],
                "Q_LT_clear": q_lt_clear_val[t],
                "Q_above": q_above[t],
                "Q_tilde": q_tilde[t],
                "Q_net": q_net_val[t],
                "Q_def": q_def_val[t],
                "Q_exc": q_exc_val[t],
                "Q_dev_neg": q_dev_neg_val[t],
                "Q_dev_pos": q_dev_pos_val[t],
                "u_def": u_def_val[t],
                "u_exc": u_exc_val[t],
                "u_neg": u_neg_val[t],
                "u_pos": u_pos_val[t],
                "Delta_hat": delta[t],
                "Delta_hat_plus": delta_plus[t],
                "Delta_hat_minus": delta_minus[t],
            }
        )

    results = {
        "status": "Optimal",
        "obj_value": model.ObjVal,
        "Q_bid": q_bid_val,
        "Q_LT_clear": q_lt_clear_val,
        "Q_above": q_above,
        "Q_tilde": q_tilde,
        "Q_net": q_net_val,
        "Q_def": q_def_val,
        "Q_exc": q_exc_val,
        "Q_dev_neg": q_dev_neg_val,
        "Q_dev_pos": q_dev_pos_val,
        "u_def": u_def_val,
        "u_exc": u_exc_val,
        "u_neg": u_neg_val,
        "u_pos": u_pos_val,
        "Delta_hat": delta,
        "Delta_hat_plus": delta_plus,
        "Delta_hat_minus": delta_minus,
        "gamma_plus_eff": gamma_plus_eff,
        "hourly_results": hourly_results,
        "cost_breakdown": {
            "spread_cost": float(spread_cost_val.sum()),
            "deficit_cost": float(deficit_cost_val.sum()),
            "excess_cost": float(excess_cost_val.sum()),
            "dev_neg_cost": float(dev_neg_cost_val.sum()),
            "dev_pos_cost": float(dev_pos_cost_val.sum()),
            "robust_cost": float(robust_cost_val.sum()),
        },
    }
    return results