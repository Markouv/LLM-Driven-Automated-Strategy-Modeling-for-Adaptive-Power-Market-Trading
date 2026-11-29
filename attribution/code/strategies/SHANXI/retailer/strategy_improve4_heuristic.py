# Locate the repository from this file or the notebook working directory.
import sys as _workspace_sys
from pathlib import Path as _WorkspaceNativePath
_workspace_start = _WorkspaceNativePath(globals().get("__file__", ".")).resolve()
_workspace_candidates = (_workspace_start, *_workspace_start.parents,
                         _WorkspaceNativePath.cwd(), *_WorkspaceNativePath.cwd().parents)
_workspace_code = next(p for base in _workspace_candidates for p in (base, base / "code")
                       if (p / "rule_parsing").is_dir() and (p / "attribution").is_dir()
                       and (p / "utils" / "code" / "workspace_paths.py").is_file())
for _workspace_import_dir in (_workspace_start.parent, _workspace_code):
    if str(_workspace_import_dir) not in _workspace_sys.path:
        _workspace_sys.path.insert(0, str(_workspace_import_dir))
from utils.code import workspace_paths as _workspace

import json
Path = _workspace.WorkspacePath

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
    - 每个分段都有独立成交变量 x[h, s]，因此模型可以表达只出清一段的情况。
    - x[h, s] 由申报价和中长期出清价决定：买方申报价 >= 出清价时该段成交。
    - Q_bid[h] 表示总申报电量，Q_LT_clear[h] 表示总出清电量。
    - main() 仅使用 forecast_price、forecast_da_price、forecast_load 等预测值作为优化输入。
    """
    lt_price_raw = np.asarray(params["lt_price"], dtype=float)
    da_price_raw = np.asarray(params["da_price"], dtype=float)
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
    gamma_minus = float(params.get("gamma_minus", 0.80))  # [改动1] 按改进策略将低偏差触发比例改为 0.80
    gamma_plus = float(params.get("gamma_plus", 1.15))  # [改动1] 按改进策略将高偏差触发比例改为 1.15
    kappa_1 = float(params.get("kappa_1", 1.50))
    kappa_2 = float(params.get("kappa_2", 1.20))
    kappa_3 = float(params.get("kappa_3", 1.10))
    kappa_4 = float(params.get("kappa_4", 0.90))

    # [改动1] 按改进策略新增价格偏差校正参数、负荷安全裕量参数与 CVaR 风险参数
    bias_da = float(params.get("b_DA", 21.98))
    bias_lt = float(params.get("b_LT", -2.80))
    margin_up = float(params.get("m_up", 5.04))
    margin_down = float(params.get("m_down", 2.17))
    cvar_alpha = float(params.get("alpha", 0.95))
    lambda_risk = float(params.get("lambda", 0.0))

    # [改动1] 按改进策略支持场景输入；若未提供，则退化为单场景且概率为 1
    lt_price_scenarios = params.get("lt_price_scenarios")
    da_price_scenarios = params.get("da_price_scenarios")
    scenario_probabilities = params.get("scenario_probabilities")

    if not (len(lt_price_raw) == len(da_price_raw) == len(load_series) == num_time_steps):
        raise ValueError("lt_price、da_price、load_series 的长度必须一致，且等于 num_time_steps。")
    if len(bid_quantity_upper_bound) != num_time_steps:
        raise ValueError("bid_quantity_upper_bound 的长度必须等于 num_time_steps。")
    if len(bid_price_upper_bound) != num_time_steps:
        raise ValueError("bid_price_upper_bound 的长度必须等于 num_time_steps。")
    if len(bid_price_lower_bound) != num_time_steps:
        raise ValueError("bid_price_lower_bound 的长度必须等于 num_time_steps。")
    if num_segments != 2:
        raise ValueError("当前模型按原文只支持两个分段报价，因此 num_segments 必须为 2。")

    # [改动2] 按改进策略增加 CVaR 置信水平合法性校验
    if not (0.0 < cvar_alpha < 1.0):
        raise ValueError("alpha(CVaR 置信水平) 必须满足 0 < alpha < 1。")
    if lambda_risk < 0.0:
        raise ValueError("lambda(CVaR 风险惩罚权重) 必须满足 lambda >= 0。")

    # [改动2] 按改进策略增加场景输入与概率权重校验
    if lt_price_scenarios is None or da_price_scenarios is None:
        lt_price_scenarios_arr = np.asarray([lt_price_raw], dtype=float)
        da_price_scenarios_arr = np.asarray([da_price_raw], dtype=float)
        scenario_probabilities_arr = np.asarray([1.0], dtype=float)
    else:
        lt_price_scenarios_arr = np.asarray(lt_price_scenarios, dtype=float)
        da_price_scenarios_arr = np.asarray(da_price_scenarios, dtype=float)
        if lt_price_scenarios_arr.ndim != 2 or da_price_scenarios_arr.ndim != 2:
            raise ValueError("lt_price_scenarios、da_price_scenarios 必须为二维数组，形状为 [num_scenarios, num_time_steps]。")
        if lt_price_scenarios_arr.shape != da_price_scenarios_arr.shape:
            raise ValueError("lt_price_scenarios 与 da_price_scenarios 的形状必须一致。")
        if lt_price_scenarios_arr.shape[1] != num_time_steps:
            raise ValueError("场景价格数组的第二维必须等于 num_time_steps。")
        if scenario_probabilities is None:
            scenario_probabilities_arr = np.full(lt_price_scenarios_arr.shape[0], 1.0 / lt_price_scenarios_arr.shape[0])
        else:
            scenario_probabilities_arr = np.asarray(scenario_probabilities, dtype=float)
        if len(scenario_probabilities_arr) != lt_price_scenarios_arr.shape[0]:
            raise ValueError("scenario_probabilities 的长度必须等于场景数。")
        if np.any(scenario_probabilities_arr < 0):
            raise ValueError("scenario_probabilities 中的概率必须非负。")
        prob_sum = float(np.sum(scenario_probabilities_arr))
        if prob_sum <= 0:
            raise ValueError("scenario_probabilities 的概率和必须大于 0。")
        scenario_probabilities_arr = scenario_probabilities_arr / prob_sum

    time_set = range(num_time_steps)
    segment_set = range(num_segments)
    scenario_set = range(len(scenario_probabilities_arr))

    # [改动3] 按改进策略进行价格偏差校正，构造基准价差
    da_price = da_price_raw - bias_da
    lt_price = lt_price_raw - bias_lt
    delta = lt_price - da_price
    delta_plus = np.maximum(delta, 0.0)
    delta_minus = np.maximum(-delta, 0.0)

    # [改动3] 按改进策略构造场景价差及其正负部分
    delta_scenarios = lt_price_scenarios_arr - da_price_scenarios_arr
    delta_plus_scenarios = np.maximum(delta_scenarios, 0.0)
    delta_minus_scenarios = np.maximum(-delta_scenarios, 0.0)

    q_above = alpha_0 * load_series
    # [改动3] 按改进策略引入高/低负荷保守边界
    q_high = load_series + margin_up
    q_low = np.maximum(load_series - margin_down, 0.0)

    price_big_m = (
        max(
            float(np.max(np.abs(bid_price_upper_bound))),
            float(np.max(np.abs(bid_price_lower_bound))),
            float(np.max(np.abs(lt_price_raw))),
            float(np.max(np.abs(lt_price_scenarios_arr))),
        )
        * 2.0
        + 1.0
    )
    price_epsilon = 1e-6

    model = gp.Model("shanxi_retail_strategy")
    model.setParam("OutputFlag", 0)

    # Q_bid_seg[h, s] 表示第 s 段申报电量。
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

    # [改动7] 按改进策略新增 CVaR 线性化变量
    eta = model.addVar(lb=-GRB.INFINITY, name="eta")
    xi = model.addVars(scenario_set, lb=0.0, name="xi")

    # [改动4] 按改进策略删除“两段申报电量相等”约束，保留总申报量定义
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
    # [改动5] 按改进策略新增分段价格顺序约束：第 1 段报价不低于第 2 段报价
    model.addConstrs(
        (p_bid[t, 0] >= p_bid[t, 1] for t in time_set),
        name="bid_price_order",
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
    model.addConstrs(
        (
            p_bid[t, s] - lt_price_raw[t] >= -price_big_m * (1 - x[t, s])
            for t in time_set
            for s in segment_set
        ),
        name="price_clearing_if_cleared",
    )
    model.addConstrs(
        (
            p_bid[t, s] - lt_price_raw[t] <= price_big_m * x[t, s] - price_epsilon * (1 - x[t, s])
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

    # [改动6] 按改进策略，考核约束改为基于高/低负荷保守边界，且偏差考核基于 Q_net=Q_above+Q_LT_clear
    model.addConstrs(
        (q_def[t] >= theta_minus * q_high[t] - q_bid_total[t] for t in time_set),
        name="deficit_penalty_trigger",
    )
    model.addConstrs(
        (q_exc[t] >= q_bid_total[t] - theta_plus * q_low[t] for t in time_set),
        name="excess_penalty_trigger",
    )
    model.addConstrs(
        (q_dev_neg[t] >= gamma_minus * q_high[t] - (q_above[t] + q_lt_clear[t]) for t in time_set),
        name="negative_curve_penalty_trigger",
    )
    model.addConstrs(
        (q_dev_pos[t] >= (q_above[t] + q_lt_clear[t]) - gamma_plus * q_low[t] for t in time_set),
        name="positive_curve_penalty_trigger",
    )

    # [改动8] 按改进策略，将目标函数改为“场景期望成本 + CVaR 风险惩罚”
    scenario_cost_exprs = {}
    for w in scenario_set:
        spread_cost_w = gp.quicksum(delta_scenarios[w, t] * q_lt_clear[t] for t in time_set)
        deficit_cost_w = gp.quicksum(kappa_1 * delta_plus_scenarios[w, t] * q_def[t] for t in time_set)
        excess_cost_w = gp.quicksum(kappa_2 * delta_minus_scenarios[w, t] * q_exc[t] for t in time_set)
        dev_neg_cost_w = gp.quicksum(kappa_3 * delta_plus_scenarios[w, t] * q_dev_neg[t] for t in time_set)
        dev_pos_cost_w = gp.quicksum(kappa_4 * delta_minus_scenarios[w, t] * q_dev_pos[t] for t in time_set)
        scenario_cost_exprs[w] = spread_cost_w + deficit_cost_w + excess_cost_w + dev_neg_cost_w + dev_pos_cost_w

    # [改动7] 按改进策略新增 CVaR 线性化约束 xi_w >= Z_w - eta
    model.addConstrs(
        (xi[w] >= scenario_cost_exprs[w] - eta for w in scenario_set),
        name="cvar_excess_loss",
    )

    expected_cost = gp.quicksum(scenario_probabilities_arr[w] * scenario_cost_exprs[w] for w in scenario_set)
    cvar_term = eta + (1.0 / (1.0 - cvar_alpha)) * gp.quicksum(
        scenario_probabilities_arr[w] * xi[w] for w in scenario_set
    )

    model.setObjective(
        num_days * expected_cost + lambda_risk * num_days * cvar_term,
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
    eta_val = float(eta.X)  # [改动9] 输出 CVaR 辅助变量结果
    xi_val = np.array([xi[w].X for w in scenario_set])  # [改动9] 输出各场景超损失变量
    q_net_val = q_above + q_lt_clear_val

    # [改动9] 基准价差仅用于结果展示；优化目标改为场景期望成本
    spread_cost_val = num_days * delta * q_lt_clear_val
    deficit_cost_val = num_days * kappa_1 * delta_plus * q_def_val
    excess_cost_val = num_days * kappa_2 * delta_minus * q_exc_val
    dev_neg_cost_val = num_days * kappa_3 * delta_plus * q_dev_neg_val
    dev_pos_cost_val = num_days * kappa_4 * delta_minus * q_dev_pos_val

    scenario_costs_val = []
    for w in scenario_set:
        scenario_cost_w = num_days * sum(
            delta_scenarios[w, t] * q_lt_clear_val[t]
            + kappa_1 * delta_plus_scenarios[w, t] * q_def_val[t]
            + kappa_2 * delta_minus_scenarios[w, t] * q_exc_val[t]
            + kappa_3 * delta_plus_scenarios[w, t] * q_dev_neg_val[t]
            + kappa_4 * delta_minus_scenarios[w, t] * q_dev_pos_val[t]
            for t in time_set
        )
        scenario_costs_val.append(float(scenario_cost_w))
    expected_cost_val = float(np.dot(scenario_probabilities_arr, scenario_costs_val))
    cvar_value_val = float(
        num_days
        * (
            eta_val
            + (1.0 / (1.0 - cvar_alpha)) * np.dot(scenario_probabilities_arr, xi_val)
        )
    )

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
                "Q_high": q_high[t],  # [改动9] 输出高负荷保守边界
                "Q_low": q_low[t],  # [改动9] 输出低负荷保守边界
                "Q_def": q_def_val[t],
                "Q_exc": q_exc_val[t],
                "Q_dev_neg": q_dev_neg_val[t],
                "Q_dev_pos": q_dev_pos_val[t],
                "Delta_base": delta[t],  # [改动9] 输出偏差校正后的基准价差
                "Delta_base_plus": delta_plus[t],
                "Delta_base_minus": delta_minus[t],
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
        "Q_high": q_high,  # [改动9] 输出高负荷保守边界
        "Q_low": q_low,  # [改动9] 输出低负荷保守边界
        "Q_def": q_def_val,
        "Q_exc": q_exc_val,
        "Q_dev_neg": q_dev_neg_val,
        "Q_dev_pos": q_dev_pos_val,
        "Delta_base": delta,  # [改动9] 输出偏差校正后的基准价差
        "Delta_base_plus": delta_plus,
        "Delta_base_minus": delta_minus,
        "lt_price_corrected": lt_price,  # [改动9] 输出偏差校正后的中长期价格
        "da_price_corrected": da_price,  # [改动9] 输出偏差校正后的日前价格
        "scenario_probabilities": scenario_probabilities_arr,  # [改动9] 输出场景概率
        "delta_scenarios": delta_scenarios,  # [改动9] 输出场景价差
        "eta": eta_val,  # [改动9] 输出 CVaR VaR 辅助变量
        "xi": xi_val,  # [改动9] 输出超损失变量
        "scenario_costs": np.array(scenario_costs_val),
        "expected_cost": expected_cost_val,
        "cvar_value": cvar_value_val,
        "hourly_results": hourly_results,
        "cost_breakdown": {
            "base_spread_cost": float(spread_cost_val.sum()),
            "base_deficit_cost": float(deficit_cost_val.sum()),
            "base_excess_cost": float(excess_cost_val.sum()),
            "base_dev_neg_cost": float(dev_neg_cost_val.sum()),
            "base_dev_pos_cost": float(dev_pos_cost_val.sum()),
            "expected_cost": expected_cost_val,
            "cvar_value": cvar_value_val,
        },
    }
    return results

def _to_json_serializable(obj):
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, (np.floating, np.integer)):
        return obj.item()
    if isinstance(obj, dict):
        return {k: _to_json_serializable(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_to_json_serializable(v) for v in obj]
    return obj


def main():
    current_file = Path(__file__).resolve()
    project_root = _workspace.WorkspacePath(_workspace.PROJECT_ROOT)
    data_root = (project_root / _workspace.resolve_path('code/data/market_data/SHANXI'))

    # 改进策略参数【来源：strategy_refined_20260616_171732.md】
    # 仅使用预测值作为优化输入，不使用真实负荷/价格
    bias_da = 21.98
    bias_lt = -2.80
    # 建议[1]：日前价格历史误差分位数（P5 / 中心 / P95），用于构造场景偏移
    da_error_offsets = np.array([-181.37, 0.0, 251.93])
    num_scenarios = len(da_error_offsets)
    scenario_probabilities = np.full(num_scenarios, 1.0 / num_scenarios)

    start_date = "20240707"
    end_date = "20250709"
    date_list = [d.strftime("%Y%m%d") for d in pd.date_range(start=start_date, end=end_date, freq="D")]
    print(f"Running {len(date_list)} day(s): {start_date} -> {end_date}")

    for date in date_list:
        month_tag = date[:6]
        price_path = data_root / "price" / month_tag / f"{date}.csv"
        load_path = data_root / "load" / month_tag / f"{date}.csv"
        lt_path = data_root / "zhongchangqi" / month_tag / f"{date}.csv"
        results_dir = current_file.parent / "results_forecast_improve4_heuristic" / f"results_forecast_improve4_heuristic_{month_tag}"
        results_dir.mkdir(parents=True, exist_ok=True)

        if not (price_path.is_file() and load_path.is_file() and lt_path.is_file()):
            print(f"Skip {date}: 输入文件缺失")
            continue

        df_price = _workspace.mapped_call(pd.read_csv, [0], price_path)
        df_load = _workspace.mapped_call(pd.read_csv, [0], load_path)
        df_lt = _workspace.mapped_call(pd.read_csv, [0], lt_path)

        num_time_steps = 24
        forecast_load = df_load["forecast_load(MW)"].to_numpy(dtype=float)
        forecast_lt = df_lt["forecast_price"].to_numpy(dtype=float)
        forecast_da = df_price["forecast_da_price"].to_numpy(dtype=float)

        # 建议[2]：偏差校正后的中心价格
        lt_corrected = forecast_lt - bias_lt
        da_corrected = forecast_da - bias_da
        # 建议[1]：中长期价格各场景取校正中心；日前价格围绕校正中心叠加误差场景
        lt_price_scenarios = np.tile(lt_corrected, (num_scenarios, 1))
        da_price_scenarios = np.stack([da_corrected + offset for offset in da_error_offsets])

        params = {
            "num_time_steps": num_time_steps,
            "num_days": 1,
            "num_segments": 2,
            "lt_price": forecast_lt,
            "da_price": forecast_da,
            "forecast_load": forecast_load,
            "lt_price_scenarios": lt_price_scenarios,
            "da_price_scenarios": da_price_scenarios,
            "scenario_probabilities": scenario_probabilities,
            "bid_quantity_upper_bound": 10 * forecast_load,
            "bid_price_upper_bound": np.full(num_time_steps, 2000.0),
            "bid_price_lower_bound": np.zeros(num_time_steps),
            "alpha_0": 0.60,
            # 建议[2]：价格偏差校正
            "b_DA": bias_da,
            "b_LT": bias_lt,
            # 建议[3]：负荷安全裕量
            "m_up": 5.04,
            "m_down": 2.17,
            # 建议[3]：考核阈值（基于 Q_high / Q_low 触发）
            "theta_minus": 0.30,
            "theta_plus": 1.08,
            "gamma_minus": 0.80,
            "gamma_plus": 1.15,
            # 五类成本罚则系数（结构保持不变）
            "kappa_1": 1.50,
            "kappa_2": 1.20,
            "kappa_3": 1.10,
            "kappa_4": 0.90,
            # 建议[1]：CVaR 风险控制
            "alpha": 0.95,
            "lambda": 0.20,
        }

        results = solve_strategy(params)
        output_path = results_dir / f"Retailor_{date}_results.json"
        with output_path.open("w", encoding="utf-8") as f:
            json.dump(_to_json_serializable(results), f, ensure_ascii=False, indent=2)

        print(f"{date} 完成，结果已保存到: {output_path}")


if __name__ == "__main__":
    main()