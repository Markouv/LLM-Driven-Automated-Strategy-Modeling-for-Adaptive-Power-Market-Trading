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
    - 在“报顶价保成交”假设下，Q_LT_clear[h] = Q_bid[h]。
    - 负荷输入先做偏差校正 Q_adj，再构造鲁棒基准 Q_tilde 用于三类考核触发。
    - 优化输入应使用预测值（forecast_load / forecast_price），不使用真实值。
    """
    lt_price = np.asarray(params["lt_price"], dtype=float)
    da_price = np.asarray(params["da_price"], dtype=float)
    load_series = np.asarray(
        params.get("forecast_load", params.get("load")),
        dtype=float,
    )
    # [改动1] 新增原始预测负荷、系统性偏差校正量、误差预算与软约束配置参数
    forecast_load = np.asarray(
        params.get("forecast_load", params.get("load")),
        dtype=float,
    )
    bias_correction = np.asarray(
        params.get("bias_correction", 10.04),
        dtype=float,
    )
    error_budget = np.asarray(
        params.get("error_budget", 0.0),
        dtype=float,
    )
    use_soft_constraints = bool(params.get("use_soft_constraints", False))
    lambda_def = float(params.get("lambda_def", 0.0))
    lambda_dev = float(params.get("lambda_dev", 0.0))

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
    # [改动1] 新增改进模型中的高偏差阈值与高偏差罚款权重参数
    gamma_plus_new = float(params.get("gamma_plus_new", 0.72))
    kappa_4_new = float(params.get("kappa_4_new", 0.95))

    if not (len(lt_price) == len(da_price) == len(load_series) == num_time_steps):
        raise ValueError("lt_price、da_price、load_series 的长度必须一致，且等于 num_time_steps。")
    if len(forecast_load) != num_time_steps:
        raise ValueError("forecast_load 的长度必须等于 num_time_steps。")
    if bias_correction.size == 1:
        bias_correction = np.full(num_time_steps, float(bias_correction.ravel()[0]))
    if error_budget.size == 1:
        error_budget = np.full(num_time_steps, float(error_budget.ravel()[0]))
    if len(bias_correction) != num_time_steps:
        raise ValueError("bias_correction 的长度必须等于 num_time_steps。")
    if len(error_budget) != num_time_steps:
        raise ValueError("error_budget 的长度必须等于 num_time_steps。")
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
    q_above = alpha_0 * load_series
    # [改动2] 按改进策略将负荷修正中间变量作为参数预处理：Q_adj=max(Q_hat-b,0), Q_tilde=max(Q_adj-e,0)
    q_adj = np.maximum(forecast_load - bias_correction, 0.0)
    q_tilde = np.maximum(q_adj - error_budget, 0.0)

    model = gp.Model("shanxi_retail_strategy")
    model.setParam("OutputFlag", 0)

    # Q_bid_seg[h, s] 表示第 s 段申报电量；两段电量通过等式约束保持相等。
    q_bid_seg = model.addVars(time_set, segment_set, lb=0.0, name="Q_bid_seg")
    # Q_bid[h] 表示该小时总申报电量，用于缺额/超额考核。
    q_bid_total = model.addVars(time_set, lb=0.0, name="Q_bid")
    # 每个时段保留两个报价价格变量，用于体现完整分段报价结构。
    p_bid = model.addVars(time_set, segment_set, name="P_bid")
    # [改动3] 删除原二进制成交变量 x 与分段出清量 q_clear_seg，改为确定成交结构
    # 总出清电量与总申报电量分离建模，便于严格对应改进后的数学模型。
    q_lt_clear = model.addVars(time_set, lb=0.0, name="Q_LT_clear")

    # 松弛变量用来线性化 max(0, ·) 型考核项。
    q_def = model.addVars(time_set, lb=0.0, name="Q_def")
    q_exc = model.addVars(time_set, lb=0.0, name="Q_exc")
    q_dev_neg = model.addVars(time_set, lb=0.0, name="Q_dev_neg")
    q_dev_pos = model.addVars(time_set, lb=0.0, name="Q_dev_pos")
    # [改动6] 新增软约束版本松弛变量，仅在 use_soft_constraints=True 时参与约束和目标
    s_def = model.addVars(time_set, lb=0.0, name="s_def")
    s_dev_neg = model.addVars(time_set, lb=0.0, name="s_dev_neg")
    s_dev_pos = model.addVars(time_set, lb=0.0, name="s_dev_pos")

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

    # [改动4] 删除原价格成交一致性与大 M 分段出清约束，按改进策略采用“报顶价确保成交”
    # Q^{LT,clear}_{d,t} = Q^{LT,bid}_{d,t}
    model.addConstrs(
        (q_lt_clear[t] == q_bid_total[t] for t in time_set),
        name="deterministic_clearing",
    )

    # C9-C12: 四类考核松弛变量。
    # [改动5][改动6] 缺额、低偏差、高偏差约束改为基于鲁棒基准 q_tilde；
    # 超额约束保持基于实际负荷 load_series；可选软约束版本增加松弛变量。
    if use_soft_constraints:
        model.addConstrs(
            (q_def[t] + s_def[t] >= theta_minus * q_tilde[t] - q_bid_total[t] for t in time_set),
            name="deficit_penalty_trigger_soft",
        )
        model.addConstrs(
            (q_exc[t] >= q_bid_total[t] - theta_plus * load_series[t] for t in time_set),
            name="excess_penalty_trigger",
        )
        model.addConstrs(
            (q_dev_neg[t] + s_dev_neg[t] >= gamma_minus * q_tilde[t] - q_lt_clear[t] for t in time_set),
            name="negative_curve_penalty_trigger_soft",
        )
        model.addConstrs(
            (q_dev_pos[t] + s_dev_pos[t] >= q_lt_clear[t] - gamma_plus_new * q_tilde[t] for t in time_set),
            name="positive_curve_penalty_trigger_soft",
        )
    else:
        model.addConstrs(
            (q_def[t] >= theta_minus * q_tilde[t] - q_bid_total[t] for t in time_set),
            name="deficit_penalty_trigger",
        )
        model.addConstrs(
            (q_exc[t] >= q_bid_total[t] - theta_plus * load_series[t] for t in time_set),
            name="excess_penalty_trigger",
        )
        model.addConstrs(
            (q_dev_neg[t] >= gamma_minus * q_tilde[t] - q_lt_clear[t] for t in time_set),
            name="negative_curve_penalty_trigger",
        )
        model.addConstrs(
            (q_dev_pos[t] >= q_lt_clear[t] - gamma_plus_new * q_tilde[t] for t in time_set),
            name="positive_curve_penalty_trigger",
        )

    # 原模型中套利成本和曲线偏差考核都基于“出清电量”而不是申报电量。
    spread_cost = gp.quicksum(delta[t] * q_lt_clear[t] for t in time_set)
    deficit_cost = gp.quicksum(kappa_1 * delta_plus[t] * q_def[t] for t in time_set)
    excess_cost = gp.quicksum(kappa_2 * delta_minus[t] * q_exc[t] for t in time_set)
    dev_neg_cost = gp.quicksum(kappa_3 * delta_plus[t] * q_dev_neg[t] for t in time_set)
    # [改动7] 高偏差成本权重改为 kappa_4_new，对应改进策略中的 κ_{4,new}
    dev_pos_cost = gp.quicksum(kappa_4_new * delta_minus[t] * q_dev_pos[t] for t in time_set)
    # [改动6] 软约束版本新增惩罚项 C_soft
    soft_cost = gp.quicksum(
        lambda_def * s_def[t] + lambda_dev * (s_dev_neg[t] + s_dev_pos[t])
        for t in time_set
    )

    model.setObjective(
        num_days * (spread_cost + deficit_cost + excess_cost + dev_neg_cost + dev_pos_cost + (soft_cost if use_soft_constraints else 0)),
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
    s_def_val = np.array([s_def[t].X for t in time_set])
    s_dev_neg_val = np.array([s_dev_neg[t].X for t in time_set])
    s_dev_pos_val = np.array([s_dev_pos[t].X for t in time_set])
    q_net_val = q_above + q_lt_clear_val

    spread_cost_val = num_days * delta * q_lt_clear_val
    deficit_cost_val = num_days * kappa_1 * delta_plus * q_def_val
    excess_cost_val = num_days * kappa_2 * delta_minus * q_exc_val
    dev_neg_cost_val = num_days * kappa_3 * delta_plus * q_dev_neg_val
    dev_pos_cost_val = num_days * kappa_4_new * delta_minus * q_dev_pos_val
    soft_cost_val = num_days * (
        lambda_def * s_def_val + lambda_dev * (s_dev_neg_val + s_dev_pos_val)
    )

    hourly_results = []
    for t in time_set:
        hourly_results.append(
            {
                "h": t,
                "Q_bid": q_bid_val[t],
                "Q_bid_segment": q_bid_segment_val[t],
                "Q_LT_clear": q_lt_clear_val[t],
                "Q_above": q_above[t],
                "Q_adj": q_adj[t],  # [改动8] 新增输出偏差校正后的负荷预测
                "Q_tilde": q_tilde[t],  # [改动8] 新增输出鲁棒负荷基准
                "Q_net": q_net_val[t],
                "Q_def": q_def_val[t],
                "Q_exc": q_exc_val[t],
                "Q_dev_neg": q_dev_neg_val[t],
                "Q_dev_pos": q_dev_pos_val[t],
                "s_def": s_def_val[t],  # [改动8] 新增软约束松弛量输出
                "s_dev_neg": s_dev_neg_val[t],
                "s_dev_pos": s_dev_pos_val[t],
                "Delta_hat": delta[t],
                "Delta_hat_plus": delta_plus[t],
                "Delta_hat_minus": delta_minus[t],
                "segments": [
                    {
                        "segment_index": s + 1,
                        "bid_quantity": q_bid_segment_val[t, s],
                        "cleared_quantity": q_bid_segment_val[t, s],  # [改动8] 确定成交下每段成交量直接等于申报量
                        "bid_price": p_bid_val[t, s],
                        "is_cleared": 1 if q_bid_segment_val[t, s] > 1e-9 else 0,  # [改动8] 用确定成交逻辑替代原 x 输出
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
        "Q_LT_clear": q_lt_clear_val,
        "Q_above": q_above,
        "Q_adj": q_adj,  # [改动8] 新增结果输出
        "Q_tilde": q_tilde,  # [改动8] 新增结果输出
        "Q_net": q_net_val,
        "Q_def": q_def_val,
        "Q_exc": q_exc_val,
        "Q_dev_neg": q_dev_neg_val,
        "Q_dev_pos": q_dev_pos_val,
        "s_def": s_def_val if use_soft_constraints else np.zeros(num_time_steps),  # [改动8]
        "s_dev_neg": s_dev_neg_val if use_soft_constraints else np.zeros(num_time_steps),
        "s_dev_pos": s_dev_pos_val if use_soft_constraints else np.zeros(num_time_steps),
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
            "soft_cost": float(soft_cost_val.sum()) if use_soft_constraints else 0.0,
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
        results_dir = current_file.parent / "results_forecast_improve5" / f"results_forecast_improve5_{month_tag}"
        results_dir.mkdir(parents=True, exist_ok=True)

        if not (price_path.is_file() and load_path.is_file() and lt_path.is_file()):
            print(f"Skip {date}: 输入文件缺失")
            continue

        df_price = _workspace.mapped_call(pd.read_csv, [0], price_path)
        df_load = _workspace.mapped_call(pd.read_csv, [0], load_path)
        df_lt = _workspace.mapped_call(pd.read_csv, [0], lt_path)

        num_time_steps = 24
        forecast_load = df_load["forecast_load(MW)"].to_numpy(dtype=float)

        # 改进策略参数【来源：strategy_refined_20260615_202427.md + settlement 调优】
        # 调优窗口：20250130-20250304，目标 settlement 总成本低于 improve4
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
            # 建议[2]：负荷系统性偏差校正 b=10.04，Q_adj=max(Q_hat-b,0)
            "bias_correction": 10.04,
            # 建议[1]：误差预算 e=0（调优后取消额外缓冲，避免过度压低申报量）
            "error_budget": 0.0,
            # 缺额/超额触发：theta_minus 保持 0.30；theta_plus 收紧至 1.02 抑制超购
            "theta_minus": 0.30,
            "theta_plus": 1.02,
            # gamma_minus 与 settlement 口径对齐（0.20）
            "gamma_minus": 0.20,
            # 建议[3]：正曲线偏差放宽至 0.72，罚款权重 kappa_4_new=0.95
            "gamma_plus_new": 0.72,
            "kappa_4_new": 0.95,
            "kappa_1": 1.50,
            "kappa_2": 1.20,
            "kappa_3": 1.10,
            "kappa_4": 0.90,
            # 默认采用鲁棒硬约束版本（不启用软约束）
            "use_soft_constraints": False,
        }

        results = solve_strategy(params)
        output_path = results_dir / f"Retailor_{date}_results.json"
        with output_path.open("w", encoding="utf-8") as f:
            json.dump(_to_json_serializable(results), f, ensure_ascii=False, indent=2)

        print(f"{date} 完成，结果已保存到: {output_path}")


if __name__ == "__main__":
    main()