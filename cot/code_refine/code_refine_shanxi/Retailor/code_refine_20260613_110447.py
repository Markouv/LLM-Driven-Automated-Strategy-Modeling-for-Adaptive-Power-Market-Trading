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

    改进说明：
    1. 优化层仅对总申报电量 Q_LT_bid 进行决策，分段仅用于输出映射层
    2. 在“报顶价确保成交”前提下，直接令 Q_LT_clear = Q_LT_bid
    3. 引入日前价格滚动修正、负荷基准滚动修正、价差信号收缩与可选截断
    4. 引入缺额安全带软惩罚和正偏差安全带软惩罚
    """
    lt_price = np.asarray(params["lt_price"], dtype=float)
    da_price = np.asarray(params["da_price"], dtype=float)

    # [改动1] 按改进策略区分实际负荷与原始预测负荷；forecast_load 优先作为 \hat Q，load 作为 Q_actual
    actual_load = np.asarray(params.get("load", params.get("forecast_load")), dtype=float)
    forecast_load = np.asarray(params.get("forecast_load", params.get("load")), dtype=float)

    num_time_steps = int(params.get("num_time_steps", len(actual_load)))
    num_days = float(params.get("num_days", 1.0))
    num_segments = int(params.get("num_segments", 2))

    bid_quantity_upper_bound = np.asarray(
        params.get("bid_quantity_upper_bound", 1.2 * actual_load),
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

    # [改动1] 新增改进策略所需参数：滚动偏差修正、价差收缩/截断、软惩罚安全带
    da_bias = np.asarray(params.get("da_bias", np.zeros(num_time_steps)), dtype=float)
    load_bias = np.asarray(params.get("load_bias", np.zeros(num_time_steps)), dtype=float)
    rho_delta = float(params.get("rho_delta", 1.0))
    delta_cap = params.get("delta_cap", None)
    epsilon_def = float(params.get("epsilon_def", 0.0))
    epsilon_pos = float(params.get("epsilon_pos", 0.0))
    lambda_def = float(params.get("lambda_def", 0.0))
    lambda_pos = float(params.get("lambda_pos", 0.0))

    if not (len(lt_price) == len(da_price) == len(actual_load) == len(forecast_load) == num_time_steps):
        raise ValueError("lt_price、da_price、actual_load、forecast_load 的长度必须一致，且等于 num_time_steps。")
    if len(bid_quantity_upper_bound) != num_time_steps:
        raise ValueError("bid_quantity_upper_bound 的长度必须等于 num_time_steps。")
    if len(bid_price_upper_bound) != num_time_steps:
        raise ValueError("bid_price_upper_bound 的长度必须等于 num_time_steps。")
    if len(bid_price_lower_bound) != num_time_steps:
        raise ValueError("bid_price_lower_bound 的长度必须等于 num_time_steps。")
    if len(da_bias) != num_time_steps:
        raise ValueError("da_bias 的长度必须等于 num_time_steps。")
    if len(load_bias) != num_time_steps:
        raise ValueError("load_bias 的长度必须等于 num_time_steps。")
    if num_segments != 2:
        raise ValueError("当前输出映射层按业务规则只支持两个分段，因此 num_segments 必须为 2。")

    time_set = range(num_time_steps)

    # [改动2] 按改进策略定义中间量：P_DA_adj、Q_base、Delta_raw、Delta_clip、Delta
    p_da_adj = da_price + da_bias
    q_base = forecast_load + load_bias
    delta_raw = lt_price - p_da_adj
    if delta_cap is None:
        delta_clip = delta_raw.copy()
    else:
        delta_clip = np.clip(delta_raw, -float(delta_cap), float(delta_cap))
    delta = rho_delta * delta_clip
    delta_plus = np.maximum(delta, 0.0)
    delta_minus = np.maximum(-delta, 0.0)
    q_above = alpha_0 * actual_load
    theta_minus_eff = theta_minus + epsilon_def
    gamma_plus_eff = gamma_plus - epsilon_pos

    model = gp.Model("shanxi_retail_strategy")
    model.setParam("OutputFlag", 0)

    # [改动3] 优化层仅保留总量变量，分段仅用于输出映射，不再进入优化求解层
    q_bid_total = model.addVars(time_set, lb=0.0, name="Q_LT_bid")
    q_lt_clear = model.addVars(time_set, lb=0.0, name="Q_LT_clear")
    q_net = model.addVars(time_set, name="Q_net")

    # 松弛变量用来线性化 max(0, ·) 型考核项。
    q_def = model.addVars(time_set, lb=0.0, name="Q_def")
    q_exc = model.addVars(time_set, lb=0.0, name="Q_exc")
    q_dev_neg = model.addVars(time_set, lb=0.0, name="Q_dev_low")
    q_dev_pos = model.addVars(time_set, lb=0.0, name="Q_dev_high")
    # [改动4] 新增缺额安全带软惩罚与正偏差安全带软惩罚变量
    q_def_soft = model.addVars(time_set, lb=0.0, name="Q_def_soft")
    q_pos_soft = model.addVars(time_set, lb=0.0, name="Q_pos_soft")

    # [改动4] 申报量边界约束：0 <= Q_LT_bid <= Q_bid_max
    model.addConstrs(
        (q_bid_total[t] <= bid_quantity_upper_bound[t] for t in time_set),
        name="bid_upper_bound",
    )

    # [改动4] 出清逻辑约束：报顶价确保成交，因此 Q_LT_clear = Q_LT_bid
    model.addConstrs(
        (q_lt_clear[t] == q_bid_total[t] for t in time_set),
        name="full_clear_equals_bid",
    )

    # [改动4] 缺额正式考核约束：Q_deficit >= theta^- * Q_base - Q_LT_bid
    model.addConstrs(
        (q_def[t] >= theta_minus * q_base[t] - q_bid_total[t] for t in time_set),
        name="deficit_penalty_trigger",
    )

    # [改动4] 缺额安全带软约束：Q_def_soft >= theta^-_eff * Q_base - Q_LT_bid
    model.addConstrs(
        (q_def_soft[t] >= theta_minus_eff * q_base[t] - q_bid_total[t] for t in time_set),
        name="deficit_soft_trigger",
    )

    # [改动4] 超额正式考核约束：Q_excess >= Q_LT_bid - 1.08 * Q_actual
    model.addConstrs(
        (q_exc[t] >= q_bid_total[t] - theta_plus * actual_load[t] for t in time_set),
        name="excess_penalty_trigger",
    )

    # [改动4] 净合约定义：Q_net = Q_above + Q_LT_clear
    model.addConstrs(
        (q_net[t] == q_above[t] + q_lt_clear[t] for t in time_set),
        name="net_contract_quantity",
    )

    # [改动5] 曲线低偏差正式考核约束：Q_dev_low >= 0.8 * Q_actual - Q_net
    model.addConstrs(
        (q_dev_neg[t] >= 0.8 * actual_load[t] - q_net[t] for t in time_set),
        name="negative_curve_penalty_trigger",
    )

    # [改动5] 曲线高偏差（正偏差）正式考核约束：Q_dev_high >= Q_LT_clear - gamma^+ * Q_base
    model.addConstrs(
        (q_dev_pos[t] >= q_lt_clear[t] - gamma_plus * q_base[t] for t in time_set),
        name="positive_curve_penalty_trigger",
    )

    # [改动5] 正偏差安全带软约束：Q_pos_soft >= Q_LT_clear - gamma^+_eff * Q_base
    model.addConstrs(
        (q_pos_soft[t] >= q_lt_clear[t] - gamma_plus_eff * q_base[t] for t in time_set),
        name="positive_soft_trigger",
    )

    # [改动6] 目标函数基于改进策略的有效价差与软惩罚项
    spread_cost = gp.quicksum(delta[t] * q_lt_clear[t] for t in time_set)
    deficit_cost = gp.quicksum(kappa_1 * delta_plus[t] * q_def[t] for t in time_set)
    excess_cost = gp.quicksum(kappa_2 * delta_minus[t] * q_exc[t] for t in time_set)
    dev_neg_cost = gp.quicksum(kappa_3 * delta_plus[t] * q_dev_neg[t] for t in time_set)
    dev_pos_cost = gp.quicksum(kappa_4 * delta_minus[t] * q_dev_pos[t] for t in time_set)
    def_soft_cost = gp.quicksum(lambda_def * q_def_soft[t] for t in time_set)
    pos_soft_cost = gp.quicksum(lambda_pos * q_pos_soft[t] for t in time_set)

    model.setObjective(
        num_days
        * (
            spread_cost
            + deficit_cost
            + excess_cost
            + dev_neg_cost
            + dev_pos_cost
            + def_soft_cost
            + pos_soft_cost
        ),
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
    q_def_soft_val = np.array([q_def_soft[t].X for t in time_set])
    q_pos_soft_val = np.array([q_pos_soft[t].X for t in time_set])

    # [改动8] 输出映射层：两段电量等分、两段价格均报顶价
    q_bid_segment_val = np.column_stack([0.5 * q_bid_val, 0.5 * q_bid_val])
    p_bid_val = np.column_stack([bid_price_upper_bound, bid_price_upper_bound])
    x_val = np.ones((num_time_steps, num_segments), dtype=int)
    q_clear_segment_val = np.column_stack([0.5 * q_lt_clear_val, 0.5 * q_lt_clear_val])

    spread_cost_val = num_days * delta * q_lt_clear_val
    deficit_cost_val = num_days * kappa_1 * delta_plus * q_def_val
    excess_cost_val = num_days * kappa_2 * delta_minus * q_exc_val
    dev_neg_cost_val = num_days * kappa_3 * delta_plus * q_dev_neg_val
    dev_pos_cost_val = num_days * kappa_4 * delta_minus * q_dev_pos_val
    def_soft_cost_val = num_days * lambda_def * q_def_soft_val
    pos_soft_cost_val = num_days * lambda_pos * q_pos_soft_val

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
                "Q_base": q_base[t],
                "P_DA_adj": p_da_adj[t],
                "Q_def": q_def_val[t],
                "Q_exc": q_exc_val[t],
                "Q_dev_neg": q_dev_neg_val[t],
                "Q_dev_pos": q_dev_pos_val[t],
                "Q_def_soft": q_def_soft_val[t],
                "Q_pos_soft": q_pos_soft_val[t],
                "Delta_raw": delta_raw[t],
                "Delta_clip": delta_clip[t],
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
                    for s in range(num_segments)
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
        "Q_base": q_base,
        "P_DA_adj": p_da_adj,
        "Q_def": q_def_val,
        "Q_exc": q_exc_val,
        "Q_dev_neg": q_dev_neg_val,
        "Q_dev_pos": q_dev_pos_val,
        "Q_def_soft": q_def_soft_val,
        "Q_pos_soft": q_pos_soft_val,
        "Delta_raw": delta_raw,
        "Delta_clip": delta_clip,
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
            "def_soft_cost": float(def_soft_cost_val.sum()),
            "pos_soft_cost": float(pos_soft_cost_val.sum()),
        },
    }
    return results