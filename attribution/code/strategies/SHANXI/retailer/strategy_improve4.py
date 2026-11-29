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

    改进后逻辑：
    1. 采用“报顶价即成交”的退化出清机制：Q_LT_clear[t] = Q_bid[t]
    2. 引入鲁棒日前价格保护带 m_DA，并基于鲁棒价差进行优化
    3. 引入缺额缓冲、正偏差缓冲两个软约束
    4. 引入相对基准出清量的绝对偏差鲁棒惩罚项
    """
    lt_price = np.asarray(params["lt_price"], dtype=float)
    da_price = np.asarray(params["da_price"], dtype=float)
    load_series = np.asarray(
        params.get("forecast_load", params.get("load")),
        dtype=float,
    )

    num_time_steps = int(params.get("num_time_steps", len(load_series)))
    num_days = float(params.get("num_days", 1.0))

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

    # [改动1] 按改进策略新增鲁棒与软约束参数，并使用调整后默认阈值
    theta_minus = float(params.get("theta_minus", 0.30))
    theta_plus = float(params.get("theta_plus", 1.08))
    gamma_plus = float(params.get("gamma_plus", 0.55))
    eta_def = float(params.get("eta_def", 0.03))
    eta_exc = float(params.get("eta_exc", 0.04))
    eta_dev_plus = float(params.get("eta_dev_plus", 0.05))
    theta_minus_adj = float(params.get("theta_minus_adj", theta_minus + eta_def))
    theta_plus_adj = float(params.get("theta_plus_adj", theta_plus + eta_exc))
    gamma_plus_adj = float(params.get("gamma_plus_adj", gamma_plus + eta_dev_plus))

    rho_def = float(params.get("rho_def", 0.0))
    rho_dev_plus = float(params.get("rho_dev_plus", 0.0))
    c_buf_def = float(params.get("c_buf_def", 0.0))
    c_buf_dev_plus = float(params.get("c_buf_dev_plus", 0.0))

    m_da = float(params.get("m_DA", 0.0))
    lambda_robust = float(params.get("lambda_robust", 0.0))
    q_base = np.asarray(
        params.get("q_base", np.zeros(num_time_steps)),
        dtype=float,
    )

    kappa_1 = float(params.get("kappa_1", 1.50))
    kappa_2 = float(params.get("kappa_2", 1.20))
    kappa_3 = float(params.get("kappa_3", 1.10))
    kappa_4 = float(params.get("kappa_4", 0.90))

    if not (len(lt_price) == len(da_price) == len(load_series) == num_time_steps):
        raise ValueError("lt_price、da_price、load_series 的长度必须一致，且等于 num_time_steps。")
    if len(bid_quantity_upper_bound) != num_time_steps:
        raise ValueError("bid_quantity_upper_bound 的长度必须等于 num_time_steps。")
    if len(bid_price_upper_bound) != num_time_steps:
        raise ValueError("bid_price_upper_bound 的长度必须等于 num_time_steps。")
    if len(bid_price_lower_bound) != num_time_steps:
        raise ValueError("bid_price_lower_bound 的长度必须等于 num_time_steps。")
    if len(q_base) != num_time_steps:
        raise ValueError("q_base 的长度必须等于 num_time_steps。")

    time_set = range(num_time_steps)
    # [改动2] 按改进策略使用鲁棒日前价格与鲁棒价差
    da_price_rob = da_price - m_da
    delta_rob = lt_price - da_price_rob
    delta_rob_plus = np.maximum(delta_rob, 0.0)
    delta_rob_minus = np.maximum(-delta_rob, 0.0)
    q_above = alpha_0 * load_series
    b_def_max = rho_def * load_series
    b_dev_plus_max = rho_dev_plus * load_series

    model = gp.Model("shanxi_retail_strategy")
    model.setParam("OutputFlag", 0)

    # [改动3] 改进策略取消分段报价与二进制成交，保留总申报电量和总成交电量
    q_bid_total = model.addVars(time_set, lb=0.0, name="Q_bid")
    q_lt_clear = model.addVars(time_set, lb=0.0, name="Q_LT_clear")
    # [改动3] 报价固定为顶价，不再作为有效优化决策，仅保留结果输出结构
    p_bid = model.addVars(time_set, lb=-GRB.INFINITY, name="P_bid")

    # 松弛变量用来线性化 max(0, ·) 型考核项。
    q_def = model.addVars(time_set, lb=0.0, name="Q_def")
    q_exc = model.addVars(time_set, lb=0.0, name="Q_exc")
    q_dev_neg = model.addVars(time_set, lb=0.0, name="Q_dev_neg")
    q_dev_pos = model.addVars(time_set, lb=0.0, name="Q_dev_pos")

    # [改动3] 新增软约束缓冲变量与鲁棒绝对偏差辅助变量
    b_def = model.addVars(time_set, lb=0.0, name="b_def")
    b_dev_plus = model.addVars(time_set, lb=0.0, name="b_dev_plus")
    u_rob = model.addVars(time_set, lb=0.0, name="u_rob")

    # [改动4] 总申报电量边界约束
    model.addConstrs(
        (q_bid_total[t] <= bid_quantity_upper_bound[t] for t in time_set),
        name="bid_upper_bound",
    )
    # [改动4] 申报即成交
    model.addConstrs(
        (q_lt_clear[t] == q_bid_total[t] for t in time_set),
        name="clear_equals_bid",
    )
    # [改动4] 固定执行顶价报价
    model.addConstrs(
        (p_bid[t] == bid_price_upper_bound[t] for t in time_set),
        name="bid_at_price_cap",
    )
    # [改动4] 保留报价下上界一致性
    model.addConstrs(
        (p_bid[t] >= bid_price_lower_bound[t] for t in time_set),
        name="bid_price_lower_bound",
    )
    model.addConstrs(
        (p_bid[t] <= bid_price_upper_bound[t] for t in time_set),
        name="bid_price_upper_bound",
    )

    # [改动5] 缺额软约束：Q_def >= theta^-_adj * load - Q_bid - b_def
    model.addConstrs(
        (q_def[t] >= theta_minus_adj * load_series[t] - q_bid_total[t] - b_def[t] for t in time_set),
        name="deficit_penalty_trigger",
    )
    # [改动5] 超额约束：Q_exc >= Q_bid - theta^+_adj * load
    model.addConstrs(
        (q_exc[t] >= q_bid_total[t] - theta_plus_adj * load_series[t] for t in time_set),
        name="excess_penalty_trigger",
    )
    # [改动5] 低偏差约束：Q_dev_low >= 0.8*load - Q_net
    model.addConstrs(
        (q_dev_neg[t] >= 0.8 * load_series[t] - (q_above[t] + q_lt_clear[t]) for t in time_set),
        name="negative_curve_penalty_trigger",
    )
    # [改动5] 高偏差软约束：Q_dev_high >= Q_LT_clear - gamma^+_adj*load - b_dev+
    model.addConstrs(
        (q_dev_pos[t] >= q_lt_clear[t] - gamma_plus_adj * load_series[t] - b_dev_plus[t] for t in time_set),
        name="positive_curve_penalty_trigger",
    )

    # [改动4] 缺额缓冲与正偏差缓冲上界
    model.addConstrs(
        (b_def[t] <= b_def_max[t] for t in time_set),
        name="deficit_buffer_upper_bound",
    )
    model.addConstrs(
        (b_dev_plus[t] <= b_dev_plus_max[t] for t in time_set),
        name="positive_deviation_buffer_upper_bound",
    )

    # [改动4] 鲁棒绝对偏差线性化：u_rob >= |Q_LT_clear - Q_base|
    model.addConstrs(
        (u_rob[t] >= q_lt_clear[t] - q_base[t] for t in time_set),
        name="robust_abs_dev_pos",
    )
    model.addConstrs(
        (u_rob[t] >= -(q_lt_clear[t] - q_base[t]) for t in time_set),
        name="robust_abs_dev_neg",
    )

    # [改动6] 按改进策略，所有成本基于鲁棒价差并加入鲁棒惩罚与缓冲成本
    spread_cost = gp.quicksum(delta_rob[t] * q_lt_clear[t] for t in time_set)
    deficit_cost = gp.quicksum(kappa_1 * delta_rob_plus[t] * q_def[t] for t in time_set)
    excess_cost = gp.quicksum(kappa_2 * delta_rob_minus[t] * q_exc[t] for t in time_set)
    dev_neg_cost = gp.quicksum(kappa_3 * delta_rob_plus[t] * q_dev_neg[t] for t in time_set)
    dev_pos_cost = gp.quicksum(kappa_4 * delta_rob_minus[t] * q_dev_pos[t] for t in time_set)
    robust_cost = gp.quicksum(lambda_robust * u_rob[t] for t in time_set)
    buffer_def_cost = gp.quicksum(c_buf_def * b_def[t] for t in time_set)
    buffer_dev_plus_cost = gp.quicksum(c_buf_dev_plus * b_dev_plus[t] for t in time_set)

    model.setObjective(
        num_days
        * (
            spread_cost
            + deficit_cost
            + excess_cost
            + dev_neg_cost
            + dev_pos_cost
            + robust_cost
            + buffer_def_cost
            + buffer_dev_plus_cost
        ),
        GRB.MINIMIZE,
    )
    model.optimize()

    if model.status != GRB.OPTIMAL:
        raise RuntimeError(f"未找到最优解，Gurobi 状态码: {model.status}")

    # [改动7] 提取改进后单段固定顶价模型结果
    q_bid_val = np.array([q_bid_total[t].X for t in time_set])
    p_bid_val = np.array([p_bid[t].X for t in time_set])
    q_lt_clear_val = np.array([q_lt_clear[t].X for t in time_set])
    q_def_val = np.array([q_def[t].X for t in time_set])
    q_exc_val = np.array([q_exc[t].X for t in time_set])
    q_dev_neg_val = np.array([q_dev_neg[t].X for t in time_set])
    q_dev_pos_val = np.array([q_dev_pos[t].X for t in time_set])
    b_def_val = np.array([b_def[t].X for t in time_set])
    b_dev_plus_val = np.array([b_dev_plus[t].X for t in time_set])
    u_rob_val = np.array([u_rob[t].X for t in time_set])
    q_net_val = q_above + q_lt_clear_val

    spread_cost_val = num_days * delta_rob * q_lt_clear_val
    deficit_cost_val = num_days * kappa_1 * delta_rob_plus * q_def_val
    excess_cost_val = num_days * kappa_2 * delta_rob_minus * q_exc_val
    dev_neg_cost_val = num_days * kappa_3 * delta_rob_plus * q_dev_neg_val
    dev_pos_cost_val = num_days * kappa_4 * delta_rob_minus * q_dev_pos_val
    robust_cost_val = num_days * lambda_robust * u_rob_val
    buffer_def_cost_val = num_days * c_buf_def * b_def_val
    buffer_dev_plus_cost_val = num_days * c_buf_dev_plus * b_dev_plus_val

    hourly_results = []
    for t in time_set:
        hourly_results.append(
            {
                "h": t,
                "Q_bid": q_bid_val[t],
                "Q_LT_clear": q_lt_clear_val[t],
                "P_bid": p_bid_val[t],
                "Q_above": q_above[t],
                "Q_net": q_net_val[t],
                "Q_def": q_def_val[t],
                "Q_exc": q_exc_val[t],
                "Q_dev_neg": q_dev_neg_val[t],
                "Q_dev_pos": q_dev_pos_val[t],
                "b_def": b_def_val[t],
                "b_dev_plus": b_dev_plus_val[t],
                "u_rob": u_rob_val[t],
                "Q_base": q_base[t],
                "P_DA_rob": da_price_rob[t],
                "Delta_hat": delta_rob[t],  # [改动8] 保持原输出字段名，但语义改为鲁棒价差
                "Delta_hat_plus": delta_rob_plus[t],
                "Delta_hat_minus": delta_rob_minus[t],
            }
        )

    results = {
        "status": "Optimal",
        "obj_value": model.ObjVal,
        "Q_bid": q_bid_val,
        "P_bid": p_bid_val,
        "Q_LT_clear": q_lt_clear_val,
        "Q_above": q_above,
        "Q_net": q_net_val,
        "Q_def": q_def_val,
        "Q_exc": q_exc_val,
        "Q_dev_neg": q_dev_neg_val,
        "Q_dev_pos": q_dev_pos_val,
        "b_def": b_def_val,
        "b_dev_plus": b_dev_plus_val,
        "u_rob": u_rob_val,
        "Q_base": q_base,
        "P_DA_rob": da_price_rob,
        "Delta_hat": delta_rob,  # [改动8] 保持原输出字段名，但语义改为鲁棒价差
        "Delta_hat_plus": delta_rob_plus,
        "Delta_hat_minus": delta_rob_minus,
        "hourly_results": hourly_results,
        "cost_breakdown": {
            "spread_cost": float(spread_cost_val.sum()),
            "deficit_cost": float(deficit_cost_val.sum()),
            "excess_cost": float(excess_cost_val.sum()),
            "dev_neg_cost": float(dev_neg_cost_val.sum()),
            "dev_pos_cost": float(dev_pos_cost_val.sum()),
            "robust_cost": float(robust_cost_val.sum()),
            "buffer_def_cost": float(buffer_def_cost_val.sum()),
            "buffer_dev_plus_cost": float(buffer_dev_plus_cost_val.sum()),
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
        results_dir = current_file.parent / "results_forecast_improve4" / f"results_forecast_improve4_{month_tag}"
        results_dir.mkdir(parents=True, exist_ok=True)

        if not (price_path.is_file() and load_path.is_file() and lt_path.is_file()):
            print(f"Skip {date}: 输入文件缺失")
            continue

        df_price = _workspace.mapped_call(pd.read_csv, [0], price_path)
        df_load = _workspace.mapped_call(pd.read_csv, [0], load_path)
        df_lt = _workspace.mapped_call(pd.read_csv, [0], lt_path)

        num_time_steps = 24
        forecast_load = df_load["forecast_load(MW)"].to_numpy(dtype=float)

        # 改进策略参数【20241226-20250118 settlement 调优，仅使用预测负荷】
        params = {
            "num_time_steps": num_time_steps,
            "num_days": 1,
            "lt_price": df_lt["forecast_price"].to_numpy(dtype=float),
            "da_price": df_price["forecast_da_price"].to_numpy(dtype=float),
            "forecast_load": forecast_load,
            "bid_quantity_upper_bound": 10 * forecast_load,
            "bid_price_upper_bound": np.full(num_time_steps, 2000.0),
            "bid_price_lower_bound": np.zeros(num_time_steps),
            "alpha_0": 0.60,
            # 缺额阈值：0.30 + 0.03 = 0.33
            "theta_minus": 0.30,
            "eta_def": 0.03,
            # 超额/正偏差阈值向 settlement 口径（1.08/0.55）收紧，补偿预测负荷偏低
            "theta_plus": 1.08,
            "eta_exc": -0.02,
            "gamma_plus": 0.55,
            "eta_dev_plus": 0.00,
            "kappa_1": 1.50,
            "kappa_2": 1.20,
            "kappa_3": 1.10,
            "kappa_4": 0.90,
            "m_DA": 51.36,
            "lambda_robust": 30.0,
            "q_base": 0.30 * forecast_load,
            "rho_def": 0.03,
            "rho_dev_plus": 0.00,
            "c_buf_def": 20.0,
            "c_buf_dev_plus": 0.0,
        }

        results = solve_strategy(params)
        output_path = results_dir / f"Retailor_{date}_results.json"
        with output_path.open("w", encoding="utf-8") as f:
            json.dump(_to_json_serializable(results), f, ensure_ascii=False, indent=2)

        print(f"{date} 完成，结果已保存到: {output_path}")


if __name__ == "__main__":
    main()