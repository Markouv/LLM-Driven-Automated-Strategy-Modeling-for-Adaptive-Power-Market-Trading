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
    2. 总申报电量 Q_bid[h]
    3. 总成交电量 Q_LT_clear[h]

    说明：
    - 两个分段的申报电量相等，显式建模为 Q_bid_seg[h, s]。
    - 根据改进策略，“报顶价确保成交”，因此总成交电量直接等于总申报电量。
    - 用户已确认可直接使用真实值代替预测值，因此 main() 中直接读取真实数据。
    """
    lt_price = np.asarray(params["lt_price"], dtype=float)
    da_price = np.asarray(params["da_price"], dtype=float)
    load_series = np.asarray(
        params.get("forecast_load", params.get("load")),
        dtype=float,
    )
    # [改动1] 改进策略区分预测负荷与实际负荷：缺额/参考申报使用预测负荷，超额/净合约/偏差使用实际负荷
    actual_load = np.asarray(
        params.get("actual_load", params.get("load", params.get("forecast_load"))),
        dtype=float,
    )

    num_time_steps = int(params.get("num_time_steps", len(load_series)))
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

    # [改动1] 新增改进策略参数
    b_q = float(params.get("b_Q", 10.34))
    m_q = float(params.get("m_Q", 5.2))
    theta_bid_minus_prime = float(params.get("theta_bid_minus_prime", 0.28))
    gamma_plus_prime = float(params.get("gamma_plus_prime", 0.58))
    eta_plus = float(params.get("eta_plus", 0.03))
    lambda_stab = float(params.get("lambda_stab", 8.0))
    theta_bid_plus = float(params.get("theta_bid_plus", theta_plus))

    if not (len(lt_price) == len(da_price) == len(load_series) == len(actual_load) == num_time_steps):
        raise ValueError("lt_price、da_price、load_series、actual_load 的长度必须一致，且等于 num_time_steps。")
    if len(bid_quantity_upper_bound) != num_time_steps:
        raise ValueError("bid_quantity_upper_bound 的长度必须等于 num_time_steps。")
    if len(bid_price_upper_bound) != num_time_steps:
        raise ValueError("bid_price_upper_bound 的长度必须等于 num_time_steps。")
    if len(bid_price_lower_bound) != num_time_steps:
        raise ValueError("bid_price_lower_bound 的长度必须等于 num_time_steps。")
    if num_segments != 2:
        raise ValueError("当前模型按原文只支持两个分段报价，因此 num_segments 必须为 2。")

    time_set = range(num_time_steps)
    segment_set = range(num_segments)
    delta = lt_price - da_price
    delta_plus = np.maximum(delta, 0.0)
    delta_minus = np.maximum(-delta, 0.0)
    q_above = alpha_0 * actual_load

    # [改动2] 新增改进策略中的校正负荷与参考申报中间量
    q_def_base = load_series + b_q + m_q
    q_pos_base = load_series + b_q
    q_ref_base = load_series + b_q + m_q
    q_ref = np.where(
        delta > 0.0,
        theta_bid_minus_prime * q_ref_base,
        np.minimum(theta_bid_plus, gamma_plus_prime) * q_ref_base,
    )

    model = gp.Model("shanxi_retail_strategy")
    model.setParam("OutputFlag", 0)

    # Q_bid_seg[h, s] 表示第 s 段申报电量；两段电量通过等式约束保持相等。
    q_bid_seg = model.addVars(time_set, segment_set, lb=0.0, name="Q_bid_seg")
    # Q_bid[h] 表示该小时总申报电量，用于缺额/超额考核。
    q_bid_total = model.addVars(time_set, lb=0.0, name="Q_bid")
    # 每个时段保留两个报价价格变量，用于体现完整分段报价结构。
    p_bid = model.addVars(time_set, segment_set, name="P_bid")
    # 总出清电量与总申报电量分离建模，便于严格对应原始数学模型。
    q_lt_clear = model.addVars(time_set, lb=0.0, name="Q_LT_clear")

    # 松弛变量用来线性化 max(0, ·) 型考核项。
    q_def = model.addVars(time_set, lb=0.0, name="Q_def")
    q_exc = model.addVars(time_set, lb=0.0, name="Q_exc")
    q_dev_neg = model.addVars(time_set, lb=0.0, name="Q_dev_neg")
    q_dev_pos = model.addVars(time_set, lb=0.0, name="Q_dev_pos")

    # [改动3] 新增参考申报稳定化偏离变量 u^+、u^-
    u_pos = model.addVars(time_set, lb=0.0, name="u_pos")
    u_neg = model.addVars(time_set, lb=0.0, name="u_neg")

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

    # [改动4] 根据改进策略 2.2.1：在“报顶价确保成交”下，总成交量直接等于总申报量
    model.addConstrs(
        (q_lt_clear[t] == q_bid_total[t] for t in time_set),
        name="total_clear_equals_total_bid",
    )

    # C9-C12: 四类考核松弛变量。
    # [改动4] 缺额边界改为 theta_bid_minus_prime * (forecast_load + b_Q + m_Q)
    model.addConstrs(
        (q_def[t] >= theta_bid_minus_prime * q_def_base[t] - q_bid_total[t] for t in time_set),
        name="deficit_penalty_trigger",
    )
    # [改动4] 超额边界改为 1.08 * actual_load
    model.addConstrs(
        (q_exc[t] >= q_bid_total[t] - theta_plus * actual_load[t] for t in time_set),
        name="excess_penalty_trigger",
    )
    # [改动4] 低偏差约束改为 Q_dev_low >= 0.8*actual - Q_net，其中 Q_net=0.6*actual + Q_LT_clear
    model.addConstrs(
        (q_dev_neg[t] >= (0.8 - alpha_0) * actual_load[t] - q_lt_clear[t] for t in time_set),
        name="negative_curve_penalty_trigger",
    )
    # [改动4] 高偏差约束改为 Q_dev_high >= Q_LT_clear - (gamma_plus_prime + eta_plus) * (forecast_load + b_Q)
    model.addConstrs(
        (q_dev_pos[t] >= q_lt_clear[t] - (gamma_plus_prime + eta_plus) * q_pos_base[t] for t in time_set),
        name="positive_curve_penalty_trigger",
    )

    # [改动4] 新增参考申报稳定化偏离分解约束：Q_bid - Q_ref = u_pos - u_neg
    model.addConstrs(
        (q_bid_total[t] - q_ref[t] == u_pos[t] - u_neg[t] for t in time_set),
        name="reference_bid_deviation_balance",
    )

    # 原模型中套利成本和曲线偏差考核都基于“出清电量”而不是申报电量。
    spread_cost = gp.quicksum(delta[t] * q_lt_clear[t] for t in time_set)
    deficit_cost = gp.quicksum(kappa_1 * delta_plus[t] * q_def[t] for t in time_set)
    excess_cost = gp.quicksum(kappa_2 * delta_minus[t] * q_exc[t] for t in time_set)
    dev_neg_cost = gp.quicksum(kappa_3 * delta_plus[t] * q_dev_neg[t] for t in time_set)
    dev_pos_cost = gp.quicksum(kappa_4 * delta_minus[t] * q_dev_pos[t] for t in time_set)
    # [改动5] 新增稳定化惩罚项
    stab_cost = gp.quicksum(lambda_stab * (u_pos[t] + u_neg[t]) for t in time_set)

    model.setObjective(
        num_days * (spread_cost + deficit_cost + excess_cost + dev_neg_cost + dev_pos_cost + stab_cost),
        GRB.MINIMIZE,
    )
    model.optimize()

    if model.status != GRB.OPTIMAL:
        raise RuntimeError(f"未找到最优解，Gurobi 状态码: {model.status}")

    q_bid_segment_val = np.array([[q_bid_seg[t, s].X for s in segment_set] for t in time_set])
    q_bid_val = np.array([q_bid_total[t].X for t in time_set])
    p_bid_val = np.array([[p_bid[t, s].X for s in segment_set] for t in time_set])
    q_lt_clear_val = np.array([q_lt_clear[t].X for t in time_set])
    q_def_val = np.array([q_def[t].X for t in time_set])
    q_exc_val = np.array([q_exc[t].X for t in time_set])
    q_dev_neg_val = np.array([q_dev_neg[t].X for t in time_set])
    q_dev_pos_val = np.array([q_dev_pos[t].X for t in time_set])
    # [改动6] 新增稳定化偏离变量结果提取
    u_pos_val = np.array([u_pos[t].X for t in time_set])
    u_neg_val = np.array([u_neg[t].X for t in time_set])
    q_net_val = q_above + q_lt_clear_val

    spread_cost_val = num_days * delta * q_lt_clear_val
    deficit_cost_val = num_days * kappa_1 * delta_plus * q_def_val
    excess_cost_val = num_days * kappa_2 * delta_minus * q_exc_val
    dev_neg_cost_val = num_days * kappa_3 * delta_plus * q_dev_neg_val
    dev_pos_cost_val = num_days * kappa_4 * delta_minus * q_dev_pos_val
    stab_cost_val = num_days * lambda_stab * (u_pos_val + u_neg_val)

    hourly_results = []
    for t in time_set:
        hourly_results.append(
            {
                "h": t,
                "Q_bid": q_bid_val[t],
                "Q_bid_segment": q_bid_segment_val[t],
                "Q_LT_clear": q_lt_clear_val[t],
                "Q_above": q_above[t],
                "Q_net": q_net_val[t],
                "Q_def": q_def_val[t],
                "Q_exc": q_exc_val[t],
                "Q_dev_neg": q_dev_neg_val[t],
                "Q_dev_pos": q_dev_pos_val[t],
                # [改动7] 新增参考申报与稳定化输出
                "Q_def_base": q_def_base[t],
                "Q_pos_base": q_pos_base[t],
                "Q_ref": q_ref[t],
                "u_pos": u_pos_val[t],
                "u_neg": u_neg_val[t],
                "Delta_hat": delta[t],
                "Delta_hat_plus": delta_plus[t],
                "Delta_hat_minus": delta_minus[t],
                "segments": [
                    {
                        "segment_index": s + 1,
                        "bid_quantity": q_bid_segment_val[t, s],
                        "cleared_quantity": q_bid_segment_val[t, s],  # [改动7] 报顶价确保成交，分段成交量等于分段申报量
                        "bid_price": p_bid_val[t, s],
                        "is_cleared": 1,  # [改动7] 报顶价确保成交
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
        # [改动6] 删除原二进制成交变量 x 与分段出清变量 Q_clear_segment，按新逻辑直接返回全成交结果
        "x": np.ones((num_time_steps, num_segments), dtype=int),
        "Q_clear_segment": q_bid_segment_val.copy(),
        "Q_LT_clear": q_lt_clear_val,
        "Q_above": q_above,
        "Q_net": q_net_val,
        "Q_def": q_def_val,
        "Q_exc": q_exc_val,
        "Q_dev_neg": q_dev_neg_val,
        "Q_dev_pos": q_dev_pos_val,
        # [改动6] 新增改进策略相关输出
        "Q_def_base": q_def_base,
        "Q_pos_base": q_pos_base,
        "Q_ref": q_ref,
        "u_pos": u_pos_val,
        "u_neg": u_neg_val,
        "actual_load": actual_load,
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
            "stab_cost": float(stab_cost_val.sum()),
        },
    }
    return results