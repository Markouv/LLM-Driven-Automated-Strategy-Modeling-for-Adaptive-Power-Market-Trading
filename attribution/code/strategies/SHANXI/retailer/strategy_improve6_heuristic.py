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
    - 两个分段的申报电量相等，显式建模为 Q_bid_seg[h, s]。
    - 每个分段都有独立成交变量 x[h, s]，因此模型可以表达只出清一段的情况。
    - x[h, s] 由申报价和中长期出清价决定：买方申报价 >= 出清价时该段成交。
    - Q_bid[h] 表示总申报电量，Q_LT_clear[h] 表示总出清电量。
    - main() 仅使用 forecast_price、forecast_da_price、forecast_load 等预测值作为优化输入。
    """
    # [改动1] 支持中长期价格“原值 + 偏差修正”，与改进策略 1.2.2 对应
    lt_price_raw = np.asarray(params["lt_price"], dtype=float)
    da_price = np.asarray(params["da_price"], dtype=float)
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
    gamma_minus = float(params.get("gamma_minus", 0.20))
    gamma_plus = float(params.get("gamma_plus", 0.55))
    kappa_1 = float(params.get("kappa_1", 1.50))
    kappa_2 = float(params.get("kappa_2", 1.20))
    kappa_3 = float(params.get("kappa_3", 1.10))
    kappa_4 = float(params.get("kappa_4", 0.90))

    # [改动1] 新增改进策略中的价格修正、价差模式、负荷安全裕量、惩罚模式与固定惩罚参数
    beta_lt = float(params.get("beta_lt", 2.11))
    delta_mode = str(params.get("delta_mode", "safe_zero"))
    delta_safe = float(params.get("delta_safe", 0.0))
    da_rule_price = np.asarray(params.get("da_rule_price", da_price), dtype=float)
    da_forecast_price = np.asarray(params.get("da_forecast_price", da_price), dtype=float)

    b_low = float(params.get("b_low", 3.22))
    b_high = float(params.get("b_high", 2.02))

    penalty_mode = str(params.get("penalty_mode", "fixed"))
    lambda_def = float(params.get("lambda_def", 30.0))
    lambda_exc = float(params.get("lambda_exc", 20.0))
    lambda_dev_neg = float(params.get("lambda_dev_neg", 25.0))
    lambda_dev_pos = float(params.get("lambda_dev_pos", 15.0))

    # [改动1] 将价格逻辑中的 epsilon 参数化，对应改进策略 1.2.1 与 2.2
    price_epsilon = float(params.get("epsilon", 1e-6))

    if not (len(lt_price_raw) == len(da_price) == len(load_series) == num_time_steps):
        raise ValueError("lt_price、da_price、load_series 的长度必须一致，且等于 num_time_steps。")
    if len(bid_quantity_upper_bound) != num_time_steps:
        raise ValueError("bid_quantity_upper_bound 的长度必须等于 num_time_steps。")
    if len(bid_price_upper_bound) != num_time_steps:
        raise ValueError("bid_price_upper_bound 的长度必须等于 num_time_steps。")
    if len(bid_price_lower_bound) != num_time_steps:
        raise ValueError("bid_price_lower_bound 的长度必须等于 num_time_steps。")
    if len(da_rule_price) != num_time_steps:
        raise ValueError("da_rule_price 的长度必须等于 num_time_steps。")
    if len(da_forecast_price) != num_time_steps:
        raise ValueError("da_forecast_price 的长度必须等于 num_time_steps。")
    if num_segments != 2:
        raise ValueError("当前模型按原文只支持两个分段报价，因此 num_segments 必须为 2。")
    if delta_mode not in {"safe_zero", "rule_based", "forecast"}:
        raise ValueError("delta_mode 必须为 'safe_zero'、'rule_based' 或 'forecast'。")
    if penalty_mode not in {"fixed", "delta_linked"}:
        raise ValueError("penalty_mode 必须为 'fixed' 或 'delta_linked'。")

    time_set = range(num_time_steps)
    segment_set = range(num_segments)

    # [改动2] 中长期价格修正：P_LT = P_LT_raw + beta_LT
    lt_price = lt_price_raw + beta_lt

    # [改动2] 保守价差模式：safe_zero / rule_based / forecast
    if delta_mode == "safe_zero":
        delta = np.full(num_time_steps, delta_safe, dtype=float)
    elif delta_mode == "rule_based":
        delta = lt_price - da_rule_price
    else:  # forecast
        delta = lt_price - da_forecast_price

    delta_plus = np.maximum(delta, 0.0)
    delta_minus = np.maximum(-delta, 0.0)

    # [改动2] 旬度以上合约电量保持原规则：0.6 * 实际负荷
    q_above = alpha_0 * load_series

    # [改动2] 构造保守负荷基准，用于四类考核阈值
    q_low = np.maximum(load_series - b_low, 0.0)
    q_high = load_series + b_high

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

    # 价格成交一致性：
    # 对零售商买方报价，若成交则 P_bid[t,s] >= P_LT[t] + epsilon；
    # 若不成交则 P_bid[t,s] <= P_LT[t] - epsilon。
    # [改动3] 按改进策略 2.2 将价格逻辑改为基于修正后的中长期价格，并显式使用 epsilon 裕量
    model.addConstrs(
        (
            p_bid[t, s] - lt_price[t] >= price_epsilon - price_big_m * (1 - x[t, s])
            for t in time_set
            for s in segment_set
        ),
        name="price_clearing_if_cleared",
    )
    model.addConstrs(
        (
            p_bid[t, s] - lt_price[t] <= -price_epsilon + price_big_m * x[t, s]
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

    # C9-C12: 四类考核松弛变量。
    # [改动4] 按改进策略 2.3、2.4 使用保守负荷基准 q_low/q_high 替代原 load_series
    model.addConstrs(
        (q_def[t] >= theta_minus * q_low[t] - q_bid_total[t] for t in time_set),
        name="deficit_penalty_trigger",
    )
    model.addConstrs(
        (q_exc[t] >= q_bid_total[t] - theta_plus * q_high[t] for t in time_set),
        name="excess_penalty_trigger",
    )
    model.addConstrs(
        (q_dev_neg[t] >= gamma_minus * q_low[t] - q_lt_clear[t] for t in time_set),
        name="negative_curve_penalty_trigger",
    )
    model.addConstrs(
        (q_dev_pos[t] >= q_lt_clear[t] - gamma_plus * q_high[t] for t in time_set),
        name="positive_curve_penalty_trigger",
    )

    # [改动5] 套利成本仍基于出清电量，但价差改为保守规则化价差 delta
    spread_cost = gp.quicksum(delta[t] * q_lt_clear[t] for t in time_set)

    # [改动5] 支持两种惩罚模式：
    # fixed: 使用固定单价 lambda
    # delta_linked: 保留原有与价差联动的兼容模式
    if penalty_mode == "fixed":
        deficit_cost = gp.quicksum(lambda_def * q_def[t] for t in time_set)
        excess_cost = gp.quicksum(lambda_exc * q_exc[t] for t in time_set)
        dev_neg_cost = gp.quicksum(lambda_dev_neg * q_dev_neg[t] for t in time_set)
        dev_pos_cost = gp.quicksum(lambda_dev_pos * q_dev_pos[t] for t in time_set)
    else:
        deficit_cost = gp.quicksum(kappa_1 * delta_plus[t] * q_def[t] for t in time_set)
        excess_cost = gp.quicksum(kappa_2 * delta_minus[t] * q_exc[t] for t in time_set)
        dev_neg_cost = gp.quicksum(kappa_3 * delta_plus[t] * q_dev_neg[t] for t in time_set)
        dev_pos_cost = gp.quicksum(kappa_4 * delta_minus[t] * q_dev_pos[t] for t in time_set)

    model.setObjective(
        num_days * (spread_cost + deficit_cost + excess_cost + dev_neg_cost + dev_pos_cost),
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

    spread_cost_val = num_days * delta * q_lt_clear_val
    # [改动6] 成本分解根据 penalty_mode 输出对应口径
    if penalty_mode == "fixed":
        deficit_cost_val = num_days * lambda_def * q_def_val
        excess_cost_val = num_days * lambda_exc * q_exc_val
        dev_neg_cost_val = num_days * lambda_dev_neg * q_dev_neg_val
        dev_pos_cost_val = num_days * lambda_dev_pos * q_dev_pos_val
    else:
        deficit_cost_val = num_days * kappa_1 * delta_plus * q_def_val
        excess_cost_val = num_days * kappa_2 * delta_minus * q_exc_val
        dev_neg_cost_val = num_days * kappa_3 * delta_plus * q_dev_neg_val
        dev_pos_cost_val = num_days * kappa_4 * delta_minus * q_dev_pos_val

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
                "Q_low": q_low[t],   # [改动6] 输出保守下侧负荷基准
                "Q_high": q_high[t],  # [改动6] 输出保守上侧负荷基准
                "Q_def": q_def_val[t],
                "Q_exc": q_exc_val[t],
                "Q_dev_neg": q_dev_neg_val[t],
                "Q_dev_pos": q_dev_pos_val[t],
                "P_LT_raw": lt_price_raw[t],  # [改动6] 输出修正前中长期价格
                "P_LT": lt_price[t],  # [改动6] 输出修正后中长期价格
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
        "Q_low": q_low,   # [改动6] 输出保守下侧负荷基准
        "Q_high": q_high,  # [改动6] 输出保守上侧负荷基准
        "Q_def": q_def_val,
        "Q_exc": q_exc_val,
        "Q_dev_neg": q_dev_neg_val,
        "Q_dev_pos": q_dev_pos_val,
        "P_LT_raw": lt_price_raw,  # [改动6] 输出修正前中长期价格
        "P_LT": lt_price,  # [改动6] 输出修正后中长期价格
        "Delta_hat": delta,
        "Delta_hat_plus": delta_plus,
        "Delta_hat_minus": delta_minus,
        "delta_mode": delta_mode,  # [改动6] 输出价差模式
        "penalty_mode": penalty_mode,  # [改动6] 输出惩罚模式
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

    start_date = "20240707"
    end_date = "20250709"
    date_list = [d.strftime("%Y%m%d") for d in pd.date_range(start=start_date, end=end_date, freq="D")]
    print(f"Running {len(date_list)} day(s): {start_date} -> {end_date}")

    for date in date_list:
        month_tag = date[:6]
        price_path = data_root / "price" / month_tag / f"{date}.csv"
        load_path = data_root / "load" / month_tag / f"{date}.csv"
        lt_path = data_root / "zhongchangqi" / month_tag / f"{date}.csv"
        results_dir = current_file.parent / "results_forecast_improve6_heuristic" / f"results_forecast_improve6_heuristic_{month_tag}"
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

        # 改进策略参数【来源：strategy_refined_20260616_174235.md + settlement 调优】
        # 调优窗口：20250313-20250521，目标 settlement 总成本低于调参前 improve6_heuristic
        # 仅使用预测值作为优化输入，不使用真实负荷/价格
        m_da = 110.0
        da_adjusted = forecast_da - m_da

        params = {
            "num_time_steps": num_time_steps,
            "num_days": 1,
            "num_segments": 2,
            "lt_price": forecast_lt,
            "da_price": forecast_da,
            "forecast_load": forecast_load,
            "bid_quantity_upper_bound": 10 * forecast_load,
            "bid_price_upper_bound": np.full(num_time_steps, 2000.0),
            "bid_price_lower_bound": np.zeros(num_time_steps),
            "alpha_0": 0.60,
            # 建议[3]：调优后取消 LT 偏差修正（beta_lt=0）
            "beta_lt": 2.11,
            # 建议[1]：调优后改用 forecast 价差 + 日前向下偏移 m_da
            "delta_mode": "forecast",
            "delta_safe": 0.0,
            "da_rule_price": da_adjusted,
            "da_forecast_price": da_adjusted,
            # 建议[4]：调优后取消负荷裕量缓冲
            "b_low": 0.0,
            "b_high": 0.0,
            # 建议[2]：调优后改回 delta_linked，恢复价差驱动罚则
            "penalty_mode": "delta_linked",
            # 考核阈值（调优后收紧超额触发，对齐 settlement）
            "theta_minus": 0.30,
            "theta_plus": 0.90,
            "gamma_minus": 0.20,
            "gamma_plus": 0.55,
            "kappa_1": 1.50,
            "kappa_2": 1.20,
            "kappa_3": 1.10,
            "kappa_4": 0.90,
        }

        results = solve_strategy(params)
        output_path = results_dir / f"Retailor_{date}_results.json"
        with output_path.open("w", encoding="utf-8") as f:
            json.dump(_to_json_serializable(results), f, ensure_ascii=False, indent=2)

        print(f"{date} 完成，结果已保存到: {output_path}")


if __name__ == "__main__":
    main()