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
    3. 出清电量 Q_LT_clear[h] 与申报电量 Q_bid[h] 的关系

    说明：
    - 两个分段的申报电量相等，显式建模为 Q_bid_seg[h, s]。
    - 根据改进策略，采用“报顶价确保成交”的简化机制，因此不再显式建模分段成交二进制变量。
    - Q_bid[h] 表示总申报电量，Q_LT_clear[h] 表示总出清电量，且二者相等。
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

    alpha_0 = float(params.get("alpha_0", 0.60))
    theta_minus = float(params.get("theta_minus", 0.30))
    theta_plus = float(params.get("theta_plus", 1.08))
    gamma_minus = float(params.get("gamma_minus", 0.80))  # [改动2] 按改进策略将曲线低偏差阈值默认值改为 0.8
    gamma_plus = float(params.get("gamma_plus", 1.15))  # [改动2] 按改进策略将曲线高偏差阈值默认值改为 1.15
    kappa_1 = float(params.get("kappa_1", 1.50))
    kappa_2 = float(params.get("kappa_2", 1.20))
    kappa_3 = float(params.get("kappa_3", 1.10))
    kappa_4 = float(params.get("kappa_4", 0.90))

    # [改动1] 按改进策略新增输入修正与鲁棒参数
    b_q = float(params.get("b_q", 0.0))
    epsilon_q = float(params.get("epsilon_q", 0.0))
    b_da = float(params.get("b_da", 0.0))
    b_lt = float(params.get("b_lt", 0.0))
    rho_delta = float(params.get("rho_delta", 1.0))
    lambda_u = float(params.get("lambda_u", 0.0))
    u_upper_bound = np.asarray(
        params.get("u_upper_bound", np.zeros(num_time_steps)),
        dtype=float,
    )
    gamma_budget = float(params.get("Gamma", params.get("gamma_budget", 0.0)))

    if not (len(lt_price) == len(da_price) == len(load_series) == num_time_steps):
        raise ValueError("lt_price、da_price、load_series 的长度必须一致，且等于 num_time_steps。")
    if len(bid_quantity_upper_bound) != num_time_steps:
        raise ValueError("bid_quantity_upper_bound 的长度必须等于 num_time_steps。")
    if len(bid_price_upper_bound) != num_time_steps:
        raise ValueError("bid_price_upper_bound 的长度必须等于 num_time_steps。")
    if len(bid_price_lower_bound) != num_time_steps:
        raise ValueError("bid_price_lower_bound 的长度必须等于 num_time_steps。")
    if len(u_upper_bound) != num_time_steps:
        raise ValueError("u_upper_bound 的长度必须等于 num_time_steps。")  # [改动1] 鲁棒保护上界长度校验
    if num_segments != 2:
        raise ValueError("当前模型按原文只支持两个分段报价，因此 num_segments 必须为 2。")

    time_set = range(num_time_steps)
    segment_set = range(num_segments)

    # [改动1] 按改进策略对负荷与价格输入做偏差校正
    load_tilde = np.maximum(epsilon_q, load_series - b_q)
    da_price_tilde = da_price + b_da
    lt_price_tilde = lt_price - b_lt
    delta = lt_price_tilde - da_price_tilde
    delta_plus = np.maximum(delta, 0.0)
    delta_minus = np.maximum(-delta, 0.0)
    q_above = alpha_0 * load_tilde  # [改动5] Q_above 基于修正后负荷定义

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
    # [改动4] 按改进策略新增鲁棒保护变量 u
    u = model.addVars(time_set, lb=0.0, name="u")
    # [改动5] 按改进策略新增净合约电量变量 Q_net
    q_net = model.addVars(time_set, lb=0.0, name="Q_net")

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
    # C5: 根据改进策略，报价固定取顶价。
    model.addConstrs(
        (p_bid[t, s] == bid_price_upper_bound[t] for t in time_set for s in segment_set),
        name="bid_at_price_cap",
    )

    # [改动3] 按改进策略删除价格成交一致性与分段出清量大M线性化，改为总成交电量直接等于总申报电量
    # C6: 成交电量等于申报电量。
    model.addConstrs(
        (q_lt_clear[t] == q_bid_total[t] for t in time_set),
        name="clear_equal_bid",
    )

    # [改动5] C7: 单时段鲁棒保护量上下界
    model.addConstrs(
        (u[t] <= u_upper_bound[t] for t in time_set),
        name="u_upper_bound",
    )
    # [改动5] C8: 总误差预算约束
    model.addConstr(
        gp.quicksum(u[t] for t in time_set) <= gamma_budget,
        name="robust_budget",
    )
    # [改动5] C10: 净合约电量定义
    model.addConstrs(
        (q_net[t] == q_above[t] + q_lt_clear[t] for t in time_set),
        name="net_contract_quantity",
    )

    # [改动6] C11-C14: 四类考核松弛变量改为基于修正后负荷与鲁棒保护量的鲁棒形式
    model.addConstrs(
        (q_def[t] >= theta_minus * (load_tilde[t] - u[t]) - q_bid_total[t] for t in time_set),
        name="deficit_penalty_trigger",
    )
    model.addConstrs(
        (q_exc[t] >= q_bid_total[t] - theta_plus * (load_tilde[t] + u[t]) for t in time_set),
        name="excess_penalty_trigger",
    )
    model.addConstrs(
        (q_dev_neg[t] >= gamma_minus * (load_tilde[t] - u[t]) - q_net[t] for t in time_set),
        name="negative_curve_penalty_trigger",
    )
    model.addConstrs(
        (q_dev_pos[t] >= q_net[t] - gamma_plus * (load_tilde[t] + u[t]) for t in time_set),
        name="positive_curve_penalty_trigger",
    )

    # [改动7] 改进后的目标函数：使用修正后价差、rho_delta 折减和鲁棒预算成本
    spread_cost = gp.quicksum(delta[t] * q_lt_clear[t] for t in time_set)
    deficit_cost = gp.quicksum(rho_delta * kappa_1 * delta_plus[t] * q_def[t] for t in time_set)
    excess_cost = gp.quicksum(rho_delta * kappa_2 * delta_minus[t] * q_exc[t] for t in time_set)
    dev_neg_cost = gp.quicksum(rho_delta * kappa_3 * delta_plus[t] * q_dev_neg[t] for t in time_set)
    dev_pos_cost = gp.quicksum(rho_delta * kappa_4 * delta_minus[t] * q_dev_pos[t] for t in time_set)
    robust_cost = gp.quicksum(lambda_u * u[t] for t in time_set)

    model.setObjective(
        num_days * (spread_cost + deficit_cost + excess_cost + dev_neg_cost + dev_pos_cost + robust_cost),
        GRB.MINIMIZE,
    )
    model.optimize()

    if model.status != GRB.OPTIMAL:
        raise RuntimeError(f"未找到最优解，Gurobi 状态码: {model.status}")

    q_bid_segment_val = np.array([[q_bid_seg[t, s].X for s in segment_set] for t in time_set])
    q_bid_val = np.array([q_bid_total[t].X for t in time_set])
    p_bid_val = np.array([[p_bid[t, s].X for s in segment_set] for t in time_set])
    q_lt_clear_val = np.array([q_lt_clear[t].X for t in time_set])
    u_val = np.array([u[t].X for t in time_set])  # [改动8] 输出鲁棒保护变量
    q_def_val = np.array([q_def[t].X for t in time_set])
    q_exc_val = np.array([q_exc[t].X for t in time_set])
    q_dev_neg_val = np.array([q_dev_neg[t].X for t in time_set])
    q_dev_pos_val = np.array([q_dev_pos[t].X for t in time_set])
    q_net_val = np.array([q_net[t].X for t in time_set])  # [改动8] 使用模型变量 Q_net 的求解值

    spread_cost_val = num_days * delta * q_lt_clear_val
    deficit_cost_val = num_days * rho_delta * kappa_1 * delta_plus * q_def_val
    excess_cost_val = num_days * rho_delta * kappa_2 * delta_minus * q_exc_val
    dev_neg_cost_val = num_days * rho_delta * kappa_3 * delta_plus * q_dev_neg_val
    dev_pos_cost_val = num_days * rho_delta * kappa_4 * delta_minus * q_dev_pos_val
    robust_cost_val = num_days * lambda_u * u_val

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
                "u": u_val[t],  # [改动9] 新增鲁棒保护量输出
                "Q_def": q_def_val[t],
                "Q_exc": q_exc_val[t],
                "Q_dev_neg": q_dev_neg_val[t],
                "Q_dev_pos": q_dev_pos_val[t],
                "load_tilde": load_tilde[t],  # [改动9] 输出修正后负荷
                "lt_price_tilde": lt_price_tilde[t],  # [改动9] 输出修正后中长期价格
                "da_price_tilde": da_price_tilde[t],  # [改动9] 输出修正后日前价格
                "Delta_hat": delta[t],
                "Delta_hat_plus": delta_plus[t],
                "Delta_hat_minus": delta_minus[t],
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
        "Q_bid": q_bid_val,
        "Q_bid_segment": q_bid_segment_val,
        "P_bid": p_bid_val,
        "Q_LT_clear": q_lt_clear_val,
        "u": u_val,  # [改动8] 新增鲁棒保护变量结果
        "Q_above": q_above,
        "Q_net": q_net_val,
        "Q_def": q_def_val,
        "Q_exc": q_exc_val,
        "Q_dev_neg": q_dev_neg_val,
        "Q_dev_pos": q_dev_pos_val,
        "load_tilde": load_tilde,  # [改动8] 新增修正后输入量输出
        "lt_price_tilde": lt_price_tilde,
        "da_price_tilde": da_price_tilde,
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
            "robust_cost": float(robust_cost_val.sum()),  # [改动8] 新增鲁棒成本拆分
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

    # 改进策略参数【来源：strategy_refined_20260616_173025.md】
    # 仅使用预测值作为优化输入，不使用真实负荷/价格
    num_time_steps = 24
    u_bar = 2.54
    gamma_budget = 0.3 * num_time_steps * u_bar

    start_date = "20240707"
    end_date = "20250709"
    date_list = [d.strftime("%Y%m%d") for d in pd.date_range(start=start_date, end=end_date, freq="D")]
    print(f"Running {len(date_list)} day(s): {start_date} -> {end_date}")

    for date in date_list:
        month_tag = date[:6]
        price_path = data_root / "price" / month_tag / f"{date}.csv"
        load_path = data_root / "load" / month_tag / f"{date}.csv"
        lt_path = data_root / "zhongchangqi" / month_tag / f"{date}.csv"
        results_dir = current_file.parent / "results_forecast_improve5_heuristic" / f"results_forecast_improve5_heuristic_{month_tag}"
        results_dir.mkdir(parents=True, exist_ok=True)

        if not (price_path.is_file() and load_path.is_file() and lt_path.is_file()):
            print(f"Skip {date}: 输入文件缺失")
            continue

        df_price = _workspace.mapped_call(pd.read_csv, [0], price_path)
        df_load = _workspace.mapped_call(pd.read_csv, [0], load_path)
        df_lt = _workspace.mapped_call(pd.read_csv, [0], lt_path)

        forecast_load = df_load["forecast_load(MW)"].to_numpy(dtype=float)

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
            # 建议[1]：负荷偏差校正 Q_tilde = max(epsilon_Q, Q_hat - b_Q)
            "b_q": 10.04,
            "epsilon_q": 1.0,
            # 建议[2]：价格偏差校正与价差罚则折减
            "b_da": 4.19,
            "b_lt": 2.37,
            "rho_delta": 0.90,
            # 建议[3]：鲁棒误差预算
            "u_upper_bound": np.full(num_time_steps, u_bar),
            "Gamma": gamma_budget,
            "lambda_u": 2.0,
            # 规则阈值与罚则系数（保持不变）
            "theta_minus": 0.30,
            "theta_plus": 1.08,
            "gamma_minus": 0.80,
            "gamma_plus": 1.15,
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