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
    2. 总申报电量 Q_bid[h]
    3. 总成交电量 Q_LT_clear[h]

    说明：
    - 两个分段的申报电量相等，显式建模为 Q_bid_seg[h, s]。
    - 按改进策略，采用顶价申报且确定成交，因此 Q_LT_clear[h] = Q_bid[h]。
    - main() 仅使用 forecast_price、forecast_da_price、forecast_load 等预测值作为优化输入。
    """
    lt_price = np.asarray(params["lt_price"], dtype=float)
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

    # [改动1] 按改进策略引入新的参数默认值与保守化/软约束参数
    alpha_0 = float(params.get("alpha_0", 0.60))
    theta_minus = float(params.get("theta_minus", 0.34))
    theta_plus = float(params.get("theta_plus", 1.03))
    gamma_minus = float(params.get("gamma_minus", 0.24))
    gamma_plus = float(params.get("gamma_plus", 0.50))
    kappa_1 = float(params.get("kappa_1", 1.50))
    kappa_2 = float(params.get("kappa_2", 1.20))
    kappa_3 = float(params.get("kappa_3", 1.10))
    kappa_4 = float(params.get("kappa_4", 0.90))
    b_Q = float(params.get("b_Q", 8.54))
    m_Q = float(params.get("m_Q", 10.0))
    beta_delta = float(params.get("beta_delta", 2.88))
    lambda_def = float(params.get("lambda_def", 0.0))
    lambda_dev = float(params.get("lambda_dev", 0.0))

    if not (len(lt_price) == len(da_price) == len(load_series) == num_time_steps):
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

    # [改动2] 按改进策略定义保守负荷基准、修正价差及其正负部分
    q_tilde = load_series + b_Q + m_Q
    delta_adj = lt_price - da_price + beta_delta
    delta_adj_plus = np.maximum(delta_adj, 0.0)
    delta_adj_minus = np.maximum(-delta_adj, 0.0)
    q_above = alpha_0 * q_tilde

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
    # [改动3] 按改进策略新增净合约电量与软约束变量，删除二进制成交与分段成交变量
    q_net = model.addVars(time_set, lb=0.0, name="Q_net")

    # 松弛变量用来线性化 max(0, ·) 型考核项。
    q_def = model.addVars(time_set, lb=0.0, name="Q_def")
    q_exc = model.addVars(time_set, lb=0.0, name="Q_exc")
    q_dev_neg = model.addVars(time_set, lb=0.0, name="Q_dev_neg")
    q_dev_pos = model.addVars(time_set, lb=0.0, name="Q_dev_pos")
    u_def = model.addVars(time_set, lb=0.0, name="u_def")
    u_dev_neg = model.addVars(time_set, lb=0.0, name="u_dev_neg")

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

    # [改动4] 按改进策略删除二进制成交逻辑，改为顶价确定成交：Q_LT_clear = Q_bid
    model.addConstrs(
        (q_lt_clear[t] == q_bid_total[t] for t in time_set),
        name="deterministic_clearing_quantity",
    )

    # [改动5] 按改进策略新增净合约电量定义约束：Q_net = Q_above + Q_LT_clear
    model.addConstrs(
        (q_net[t] == q_above[t] + q_lt_clear[t] for t in time_set),
        name="net_contract_quantity",
    )

    # C9-C12: 四类考核松弛变量。
    # [改动6] 按改进策略，所有考核基准由 load_series 改为 q_tilde
    model.addConstrs(
        (q_def[t] >= theta_minus * q_tilde[t] - q_bid_total[t] for t in time_set),
        name="deficit_penalty_trigger",
    )
    model.addConstrs(
        (q_exc[t] >= q_bid_total[t] - theta_plus * q_tilde[t] for t in time_set),
        name="excess_penalty_trigger",
    )
    model.addConstrs(
        (q_dev_neg[t] >= gamma_minus * q_tilde[t] - q_lt_clear[t] for t in time_set),
        name="negative_curve_penalty_trigger",
    )
    model.addConstrs(
        (q_dev_pos[t] >= q_lt_clear[t] - gamma_plus * q_tilde[t] for t in time_set),
        name="positive_curve_penalty_trigger",
    )

    # [改动7] 按改进策略新增保护性软约束
    model.addConstrs(
        (u_def[t] >= theta_minus * q_tilde[t] - q_bid_total[t] for t in time_set),
        name="soft_deficit_protection",
    )
    model.addConstrs(
        (u_dev_neg[t] >= gamma_minus * q_tilde[t] - q_lt_clear[t] for t in time_set),
        name="soft_negative_deviation_protection",
    )

    # [改动8] 按改进策略，目标函数使用修正价差与软约束惩罚项
    spread_cost = gp.quicksum(delta_adj[t] * q_lt_clear[t] for t in time_set)
    deficit_cost = gp.quicksum(kappa_1 * delta_adj_plus[t] * q_def[t] for t in time_set)
    excess_cost = gp.quicksum(kappa_2 * delta_adj_minus[t] * q_exc[t] for t in time_set)
    dev_neg_cost = gp.quicksum(kappa_3 * delta_adj_plus[t] * q_dev_neg[t] for t in time_set)
    dev_pos_cost = gp.quicksum(kappa_4 * delta_adj_minus[t] * q_dev_pos[t] for t in time_set)
    soft_cost = gp.quicksum(lambda_def * u_def[t] + lambda_dev * u_dev_neg[t] for t in time_set)

    model.setObjective(
        num_days * (spread_cost + deficit_cost + excess_cost + dev_neg_cost + dev_pos_cost + soft_cost),
        GRB.MINIMIZE,
    )
    model.optimize()

    if model.status != GRB.OPTIMAL:
        raise RuntimeError(f"未找到最优解，Gurobi 状态码: {model.status}")

    q_bid_segment_val = np.array([[q_bid_seg[t, s].X for s in segment_set] for t in time_set])
    q_bid_val = np.array([q_bid_total[t].X for t in time_set])
    p_bid_val = np.array([[p_bid[t, s].X for s in segment_set] for t in time_set])
    q_lt_clear_val = np.array([q_lt_clear[t].X for t in time_set])
    q_net_val = np.array([q_net[t].X for t in time_set])
    q_def_val = np.array([q_def[t].X for t in time_set])
    q_exc_val = np.array([q_exc[t].X for t in time_set])
    q_dev_neg_val = np.array([q_dev_neg[t].X for t in time_set])
    q_dev_pos_val = np.array([q_dev_pos[t].X for t in time_set])
    u_def_val = np.array([u_def[t].X for t in time_set])
    u_dev_neg_val = np.array([u_dev_neg[t].X for t in time_set])

    spread_cost_val = num_days * delta_adj * q_lt_clear_val
    deficit_cost_val = num_days * kappa_1 * delta_adj_plus * q_def_val
    excess_cost_val = num_days * kappa_2 * delta_adj_minus * q_exc_val
    dev_neg_cost_val = num_days * kappa_3 * delta_adj_plus * q_dev_neg_val
    dev_pos_cost_val = num_days * kappa_4 * delta_adj_minus * q_dev_pos_val
    soft_cost_val = num_days * (lambda_def * u_def_val + lambda_dev * u_dev_neg_val)

    hourly_results = []
    for t in time_set:
        hourly_results.append(
            {
                "h": t,
                "Q_tilde": q_tilde[t],
                "Q_bid": q_bid_val[t],
                "Q_bid_segment": q_bid_segment_val[t],
                "Q_LT_clear": q_lt_clear_val[t],
                "Q_above": q_above[t],
                "Q_net": q_net_val[t],
                "Q_def": q_def_val[t],
                "Q_exc": q_exc_val[t],
                "Q_dev_neg": q_dev_neg_val[t],
                "Q_dev_pos": q_dev_pos_val[t],
                "u_def": u_def_val[t],
                "u_dev_neg": u_dev_neg_val[t],
                "Delta_adj": delta_adj[t],
                "Delta_adj_plus": delta_adj_plus[t],
                "Delta_adj_minus": delta_adj_minus[t],
                "segments": [
                    {
                        "segment_index": s + 1,
                        "bid_quantity": q_bid_segment_val[t, s],
                        "bid_price": p_bid_val[t, s],
                    }
                    for s in segment_set
                ],
            }
        )

    results = {
        "status": "Optimal",
        "obj_value": model.ObjVal,
        "Q_tilde": q_tilde,
        "Q_bid": q_bid_val,
        "Q_bid_segment": q_bid_segment_val,
        "P_bid": p_bid_val,
        "Q_LT_clear": q_lt_clear_val,
        "Q_above": q_above,
        "Q_net": q_net_val,
        "Q_def": q_def_val,
        "Q_exc": q_exc_val,
        "Q_dev_neg": q_dev_neg_val,
        "Q_dev_pos": q_dev_pos_val,
        "u_def": u_def_val,
        "u_dev_neg": u_dev_neg_val,
        "Delta_adj": delta_adj,
        "Delta_adj_plus": delta_adj_plus,
        "Delta_adj_minus": delta_adj_minus,
        "hourly_results": hourly_results,
        "cost_breakdown": {
            "spread_cost": float(spread_cost_val.sum()),
            "deficit_cost": float(deficit_cost_val.sum()),
            "excess_cost": float(excess_cost_val.sum()),
            "dev_neg_cost": float(dev_neg_cost_val.sum()),
            "dev_pos_cost": float(dev_pos_cost_val.sum()),
            "soft_cost": float(soft_cost_val.sum()),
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
        results_dir = current_file.parent / "results_forecast_improve7_heuristic" / f"results_forecast_improve7_heuristic_{month_tag}"
        results_dir.mkdir(parents=True, exist_ok=True)

        if not (price_path.is_file() and load_path.is_file() and lt_path.is_file()):
            print(f"Skip {date}: 输入文件缺失")
            continue

        df_price = _workspace.mapped_call(pd.read_csv, [0], price_path)
        df_load = _workspace.mapped_call(pd.read_csv, [0], load_path)
        df_lt = _workspace.mapped_call(pd.read_csv, [0], lt_path)

        num_time_steps = 24
        forecast_load = df_load["forecast_load(MW)"].to_numpy(dtype=float)

        # 改进策略参数【来源：strategy_refined_20260616_191416.md + settlement 调优】
        # 调优窗口：20250522-20250709，目标 settlement 总成本低于 strategy_optimal
        # 仅使用预测值作为优化输入，不使用真实负荷/价格
        params = {
            "num_time_steps": num_time_steps,
            "num_days": 1,
            "num_segments": 2,
            "lt_price": df_lt["forecast_price"].to_numpy(dtype=float),
            "da_price": df_price["forecast_da_price"].to_numpy(dtype=float),
            "forecast_load": forecast_load,
            "bid_quantity_upper_bound": 10 * forecast_load,
            "bid_price_upper_bound": np.full(num_time_steps, 2000.0),
            "bid_price_lower_bound": np.zeros(num_time_steps),
            "alpha_0": 0.60,
            # 建议[1]：保守负荷基准（调优后 b_Q=4, m_Q=8）
            "b_Q": 8.54,
            "m_Q": 8.0,
            # 建议[2]：价差偏差校正
            "beta_delta": 2.88,
            # 建议[4]：考核阈值（调优后对齐 settlement 并收紧超额触发）
            "theta_minus": 0.28,
            "theta_plus": 0.88,
            "gamma_minus": 0.24,
            "gamma_plus": 0.50,
            # 五类成本罚则系数（结构保持不变）
            "kappa_1": 1.50,
            "kappa_2": 1.20,
            "kappa_3": 1.10,
            "kappa_4": 0.90,
            "lambda_def": 0.0,
            "lambda_dev": 0.0,
        }

        results = solve_strategy(params)
        output_path = results_dir / f"Retailor_{date}_results.json"
        with output_path.open("w", encoding="utf-8") as f:
            json.dump(_to_json_serializable(results), f, ensure_ascii=False, indent=2)

        print(f"{date} 完成，结果已保存到: {output_path}")


if __name__ == "__main__":
    main()