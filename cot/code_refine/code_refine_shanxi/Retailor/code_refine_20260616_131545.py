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

    raw_lt_price = np.asarray(params["lt_price"], dtype=float)
    raw_da_price = np.asarray(params["da_price"], dtype=float)
    raw_load_series = np.asarray(
        params.get("forecast_load", params.get("load")),
        dtype=float,
    )

    num_time_steps = int(params.get("num_time_steps", len(raw_load_series)))
    num_days = float(params.get("num_days", 1.0))
    num_segments = int(params.get("num_segments", 2))

    bid_quantity_upper_bound = np.asarray(
        params.get("bid_quantity_upper_bound", 1.2 * raw_load_series),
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
    theta_minus = float(params.get("theta_minus", 0.33))
    theta_plus = float(params.get("theta_plus", 1.06))
    gamma_minus = float(params.get("gamma_minus", 0.25))
    gamma_plus = float(params.get("gamma_plus", 0.52))
    kappa_1 = float(params.get("kappa_1", 1.50))
    kappa_2 = float(params.get("kappa_2", 1.20))
    kappa_3 = float(params.get("kappa_3", 1.10))
    kappa_4 = float(params.get("kappa_4", 0.90))

    # [改动1] 新增偏差校正参数与鲁棒区间参数，来源于“2.1 输入校正与鲁棒区间构造”
    b_q = float(params.get("b_q", 10.34))
    b_da = float(params.get("b_da", 1.55))
    b_lt = float(params.get("b_lt", -1.18))
    e_q_p5 = float(params.get("e_q_p5", -48.26))
    e_q_p95 = float(params.get("e_q_p95", 18.72))
    rho_q = float(params.get("rho_q", 0.8))
    e_da_p5 = float(params.get("e_da_p5", -14.55))
    e_da_p95 = float(params.get("e_da_p95", 29.89))
    price_epsilon = float(params.get("price_epsilon", 1e-6))

    if not (len(raw_lt_price) == len(raw_da_price) == len(raw_load_series) == num_time_steps):
        raise ValueError("lt_price、da_price、load_series 的长度必须一致，且等于 num_time_steps。")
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

    # [改动1] 对输入进行偏差校正：P_LT = hat_P_LT + b_LT，P_DA = hat_P_DA + b_DA，Q_fc = max(0, hat_Q + b_Q)
    lt_price = raw_lt_price + b_lt
    da_price = raw_da_price + b_da
    load_series = np.maximum(0.0, raw_load_series + b_q)

    # [改动1] 构造负荷鲁棒上下界 Q^L、Q^U
    q_load_lower = np.maximum(0.0, load_series + rho_q * e_q_p5)
    q_load_upper = np.maximum(0.0, load_series + rho_q * e_q_p95)

    # [改动1] 构造日前价格鲁棒上下界 P^{DA,L}、P^{DA,U}
    da_price_lower = da_price + e_da_p5
    da_price_upper = da_price + e_da_p95

    # [改动6] 使用鲁棒价差定义目标函数系数：Δspread、Δ+、Δ-
    delta = lt_price - da_price_upper
    delta_plus = np.maximum(delta, 0.0)
    delta_minus = np.maximum(da_price_lower - lt_price, 0.0)

    # [改动5] Q_above 按校正后负荷 Q_fc 的固定比例计算
    q_above = alpha_0 * load_series

    price_big_m = (
        max(
            float(np.max(np.abs(bid_price_upper_bound))),
            float(np.max(np.abs(bid_price_lower_bound))),
            float(np.max(np.abs(lt_price))),
        )
        * 2.0
        + 1.0
    )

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

    # [改动3] 删除“报顶价固定”约束，改为按改进策略中的成交/未成交报价条件建模：
    # x[t,s]=1 -> P_bid[t,s] >= P_LT[t] + ε
    # x[t,s]=0 -> P_bid[t,s] <= P_LT[t] - ε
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

    # [改动4] 四类考核松弛变量改为基于鲁棒负荷上下界 Q^U/Q^L，而不是单一负荷预测值
    model.addConstrs(
        (q_def[t] >= theta_minus * q_load_upper[t] - q_bid_total[t] for t in time_set),
        name="deficit_penalty_trigger",
    )
    model.addConstrs(
        (q_exc[t] >= q_bid_total[t] - theta_plus * q_load_lower[t] for t in time_set),
        name="excess_penalty_trigger",
    )
    model.addConstrs(
        (q_dev_neg[t] >= gamma_minus * q_load_upper[t] - q_lt_clear[t] for t in time_set),
        name="negative_curve_penalty_trigger",
    )
    model.addConstrs(
        (q_dev_pos[t] >= q_lt_clear[t] - gamma_plus * q_load_lower[t] for t in time_set),
        name="positive_curve_penalty_trigger",
    )

    # [改动6] 原目标函数中的价差项改为鲁棒价差：
    # spread 用 P_LT - P_DA,U
    # 缺额/低偏差用 Δ+ = max(0, P_LT - P_DA,U)
    # 超额/高偏差用 Δ- = max(0, P_DA,L - P_LT)
    spread_cost = gp.quicksum(delta[t] * q_lt_clear[t] for t in time_set)
    deficit_cost = gp.quicksum(kappa_1 * delta_plus[t] * q_def[t] for t in time_set)
    excess_cost = gp.quicksum(kappa_2 * delta_minus[t] * q_exc[t] for t in time_set)
    dev_neg_cost = gp.quicksum(kappa_3 * delta_plus[t] * q_dev_neg[t] for t in time_set)
    dev_pos_cost = gp.quicksum(kappa_4 * delta_minus[t] * q_dev_pos[t] for t in time_set)

    # [改动6] 按改进策略的综合目标函数直接最小化五类成本之和，不再额外乘 num_days
    model.setObjective(
        spread_cost + deficit_cost + excess_cost + dev_neg_cost + dev_pos_cost,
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
    q_net_val = q_above + q_lt_clear_val

    # [改动6] 结果拆解同步改为鲁棒价差口径
    spread_cost_val = delta * q_lt_clear_val
    deficit_cost_val = kappa_1 * delta_plus * q_def_val
    excess_cost_val = kappa_2 * delta_minus * q_exc_val
    dev_neg_cost_val = kappa_3 * delta_plus * q_dev_neg_val
    dev_pos_cost_val = kappa_4 * delta_minus * q_dev_pos_val

    hourly_results = []
    for t in time_set:
        hourly_results.append(
            {
                "h": t,
                "Q_bid": q_bid_val[t],
                "Q_bid_segment": q_bid_segment_val[t],
                "Q_LT_clear": q_lt_clear_val[t],
                "x": x_val[t],
                "Q_fc": load_series[t],  # [改动1] 校正后负荷
                "Q_L": q_load_lower[t],  # [改动1] 负荷鲁棒下界
                "Q_U": q_load_upper[t],  # [改动1] 负荷鲁棒上界
                "Q_above": q_above[t],
                "Q_net": q_net_val[t],
                "Q_def": q_def_val[t],
                "Q_exc": q_exc_val[t],
                "Q_dev_neg": q_dev_neg_val[t],
                "Q_dev_pos": q_dev_pos_val[t],
                "P_LT": lt_price[t],  # [改动1] 校正后中长期价格
                "P_DA": da_price[t],  # [改动1] 校正后日前价格
                "P_DA_L": da_price_lower[t],  # [改动1] 日前价格鲁棒下界
                "P_DA_U": da_price_upper[t],  # [改动1] 日前价格鲁棒上界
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
        "Q_fc": load_series,  # [改动1] 输出校正后负荷
        "Q_L": q_load_lower,  # [改动1] 输出负荷鲁棒下界
        "Q_U": q_load_upper,  # [改动1] 输出负荷鲁棒上界
        "P_LT": lt_price,  # [改动1] 输出校正后中长期价格
        "P_DA": da_price,  # [改动1] 输出校正后日前价格
        "P_DA_L": da_price_lower,  # [改动1] 输出日前价格鲁棒下界
        "P_DA_U": da_price_upper,  # [改动1] 输出日前价格鲁棒上界
        "Q_above": q_above,
        "Q_net": q_net_val,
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