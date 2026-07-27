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
    # [改动1] 按改进策略区分负荷预测值与实际用电量：
    # \hat Q 用于鲁棒参考基准构造，Q_actual 用于 Q_above=0.6*Q_actual
    forecast_load = np.asarray(
        params.get("forecast_load", params.get("load")),
        dtype=float,
    )
    actual_load = np.asarray(
        params.get("actual_load", params.get("load", params.get("forecast_load"))),
        dtype=float,
    )

    num_time_steps = int(params.get("num_time_steps", len(forecast_load)))
    num_days = float(params.get("num_days", 1.0))
    num_segments = int(params.get("num_segments", 2))

    bid_quantity_upper_bound = np.asarray(
        params.get("bid_quantity_upper_bound", 1.2 * forecast_load),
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
    # [改动1] 按改进策略更新考核阈值默认值
    theta_minus = float(params.get("theta_minus", 0.34))
    theta_plus = float(params.get("theta_plus", 1.10))
    gamma_minus = float(params.get("gamma_minus", 0.20))
    gamma_plus = float(params.get("gamma_plus", 0.58))
    kappa_1 = float(params.get("kappa_1", 1.50))
    kappa_2 = float(params.get("kappa_2", 1.20))
    kappa_3 = float(params.get("kappa_3", 1.10))
    kappa_4 = float(params.get("kappa_4", 0.90))
    # [改动1] 按改进策略新增负荷偏差修正与鲁棒保护参数
    b_load = float(params.get("b_load", 8.54))
    sigma_load = float(params.get("sigma_load", 27.27))
    rho_up = float(params.get("rho_up", 0.5))
    rho_down = float(params.get("rho_down", 0.2))

    if not (len(lt_price) == len(da_price) == len(forecast_load) == len(actual_load) == num_time_steps):
        raise ValueError(
            "lt_price、da_price、forecast_load、actual_load 的长度必须一致，且等于 num_time_steps。"
        )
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

    # [改动2] 按改进策略预先计算鲁棒参考基准：
    # \tilde Q = \hat Q + b_load
    # Q_ref_up = \tilde Q + rho_up * sigma_load
    # Q_ref_down = max(0, \tilde Q - rho_down * sigma_load)
    load_tilde = forecast_load + b_load
    q_ref_up = load_tilde + rho_up * sigma_load
    q_ref_down = np.maximum(0.0, load_tilde - rho_down * sigma_load)

    # [改动2] 按改进策略，Q_above 基于实际用电量而非预测值
    q_above = alpha_0 * actual_load

    # [改动2] 执行报价规则不进入优化，直接按顶价输出
    p_bid_exec = np.repeat(bid_price_upper_bound.reshape(-1, 1), num_segments, axis=1)

    # [改动2] 按改进策略预先计算目标函数中的非负线性成本系数
    c_def = np.maximum(0.0, kappa_1 * delta)
    c_exc = np.maximum(0.0, kappa_2 * (-delta))
    c_dev_low = np.maximum(0.0, kappa_3 * delta)
    c_dev_high = np.maximum(0.0, kappa_4 * (-delta))

    model = gp.Model("shanxi_retail_strategy")
    model.setParam("OutputFlag", 0)

    # Q_bid_seg[h, s] 表示第 s 段申报电量；两段电量通过等式约束保持相等。
    q_bid_seg = model.addVars(time_set, segment_set, lb=0.0, name="Q_bid_seg")
    # Q_bid[h] 表示该小时总申报电量，用于缺额/超额考核。
    q_bid_total = model.addVars(time_set, lb=0.0, name="Q_bid")
    # [改动3] 按改进策略，报顶价确保成交，因此不再优化报价价格和二进制成交变量；
    # 仅保留总出清电量变量，并通过等式约束令其等于总申报电量。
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

    # [改动3] 按改进策略约束 7：在“报顶价确保成交”的规则下，成交量等于申报量
    model.addConstrs(
        (q_lt_clear[t] == q_bid_total[t] for t in time_set),
        name="total_clear_equals_total_bid",
    )

    # [改动4] 按改进策略约束 10-17，考核基准改为鲁棒参考基准 Q_ref_up / Q_ref_down
    model.addConstrs(
        (q_def[t] >= theta_minus * q_ref_up[t] - q_bid_total[t] for t in time_set),
        name="deficit_penalty_trigger",
    )
    model.addConstrs(
        (q_exc[t] >= q_bid_total[t] - theta_plus * q_ref_down[t] for t in time_set),
        name="excess_penalty_trigger",
    )
    model.addConstrs(
        (q_dev_neg[t] >= gamma_minus * q_ref_up[t] - q_lt_clear[t] for t in time_set),
        name="negative_curve_penalty_trigger",
    )
    model.addConstrs(
        (q_dev_pos[t] >= q_lt_clear[t] - gamma_plus * q_ref_down[t] for t in time_set),
        name="positive_curve_penalty_trigger",
    )

    # [改动5] 按改进策略目标函数标准形式，使用预计算非负线性成本系数
    spread_cost = gp.quicksum(delta[t] * q_lt_clear[t] for t in time_set)
    deficit_cost = gp.quicksum(c_def[t] * q_def[t] for t in time_set)
    excess_cost = gp.quicksum(c_exc[t] * q_exc[t] for t in time_set)
    dev_neg_cost = gp.quicksum(c_dev_low[t] * q_dev_neg[t] for t in time_set)
    dev_pos_cost = gp.quicksum(c_dev_high[t] * q_dev_pos[t] for t in time_set)

    model.setObjective(
        num_days * (spread_cost + deficit_cost + excess_cost + dev_neg_cost + dev_pos_cost),
        GRB.MINIMIZE,
    )
    model.optimize()

    if model.status != GRB.OPTIMAL:
        raise RuntimeError(f"未找到最优解，Gurobi 状态码: {model.status}")

    q_bid_segment_val = np.array([[q_bid_seg[t, s].X for s in segment_set] for t in time_set])
    q_bid_val = np.array([q_bid_total[t].X for t in time_set])

    # [改动6] 按改进策略，报价不参与优化，执行时固定为顶价；所有申报均成交
    p_bid_val = p_bid_exec.copy()
    x_val = np.ones((num_time_steps, num_segments), dtype=int)
    q_clear_segment_val = q_bid_segment_val.copy()

    q_lt_clear_val = np.array([q_lt_clear[t].X for t in time_set])
    q_def_val = np.array([q_def[t].X for t in time_set])
    q_exc_val = np.array([q_exc[t].X for t in time_set])
    q_dev_neg_val = np.array([q_dev_neg[t].X for t in time_set])
    q_dev_pos_val = np.array([q_dev_pos[t].X for t in time_set])
    q_net_val = q_above + q_lt_clear_val

    spread_cost_val = num_days * delta * q_lt_clear_val
    deficit_cost_val = num_days * c_def * q_def_val
    excess_cost_val = num_days * c_exc * q_exc_val
    dev_neg_cost_val = num_days * c_dev_low * q_dev_neg_val
    dev_pos_cost_val = num_days * c_dev_high * q_dev_pos_val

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
                # [改动6] 输出新增鲁棒参考基准，便于追踪新策略逻辑
                "Q_forecast": forecast_load[t],
                "Q_actual": actual_load[t],
                "Q_tilde": load_tilde[t],
                "Q_ref_up": q_ref_up[t],
                "Q_ref_down": q_ref_down[t],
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
        # [改动6] 返回新增中间量与输入口径，匹配改进策略
        "forecast_load": forecast_load,
        "actual_load": actual_load,
        "Q_tilde": load_tilde,
        "Q_ref_up": q_ref_up,
        "Q_ref_down": q_ref_down,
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