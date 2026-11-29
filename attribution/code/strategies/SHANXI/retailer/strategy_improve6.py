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

    改进说明：
    1. 按改进策略采用“报顶价确保成交”，因此 Q_LT_clear[h] = Q_bid[h]
    2. 日前价格支持场景输入，目标函数支持 CVaR / Worst-Case 两种风险模式
    3. 四类考核变量改为 soft/hard 分段惩罚
    """
    lt_price = np.asarray(params["lt_price"], dtype=float)
    da_price_raw = np.asarray(params["da_price"], dtype=float)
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

    # [改动1] 支持多场景日前价格输入，并兼容原一维输入
    if da_price_raw.ndim == 1:
        if len(da_price_raw) != num_time_steps:
            raise ValueError("当 da_price 为一维时，其长度必须等于 num_time_steps。")
        da_price = da_price_raw.reshape(num_time_steps, 1)
    elif da_price_raw.ndim == 2:
        if da_price_raw.shape[0] != num_time_steps:
            raise ValueError("当 da_price 为二维时，其第一维长度必须等于 num_time_steps。")
        da_price = da_price_raw
    else:
        raise ValueError("da_price 仅支持一维 [t] 或二维 [t,w] 输入。")

    num_scenarios = int(params.get("num_scenarios", da_price.shape[1]))
    if da_price.shape[1] != num_scenarios:
        raise ValueError("da_price 的场景数必须等于 num_scenarios。")

    scenario_probabilities = np.asarray(
        params.get("scenario_probabilities", np.full(num_scenarios, 1.0 / num_scenarios)),
        dtype=float,
    )
    risk_mode = str(params.get("risk_mode", "worst_case")).strip().lower()
    beta = float(params.get("beta", 0.90))

    alpha_0 = float(params.get("alpha_0", 0.60))
    theta_minus = float(params.get("theta_minus", 0.30))
    theta_plus = float(params.get("theta_plus", 1.08))
    gamma_plus = float(params.get("gamma_plus", 0.55))

    # [改动1] 新增安全裕量与非对称缓冲参数
    rho_minus = float(params.get("rho_minus", 0.0))
    rho_exc = float(params.get("rho_exc", -0.07))
    rho_dev_plus = float(params.get("rho_dev_plus", 0.0))

    # [改动1] 新增 soft/hard 段带宽参数
    b_def = float(params.get("B_def", 8.0))
    b_exc = float(params.get("B_exc", 8.0))
    b_dev_neg = float(params.get("B_dev_neg", 8.0))
    b_dev_pos = float(params.get("B_dev_pos", 8.0))

    # [改动1] 新增分段罚率参数，默认按策略文档 soft/hard 比例设置
    kappa_def_soft = float(params.get("kappa_def_soft", 0.8 * params.get("kappa_1", 1.50)))
    kappa_def_hard = float(params.get("kappa_def_hard", params.get("kappa_1", 1.50)))
    kappa_exc_soft = float(params.get("kappa_exc_soft", 0.7 * params.get("kappa_2", 1.20)))
    kappa_exc_hard = float(params.get("kappa_exc_hard", params.get("kappa_2", 1.20)))
    kappa_dev_neg_soft = float(params.get("kappa_dev_neg_soft", 0.8 * params.get("kappa_3", 1.10)))
    kappa_dev_neg_hard = float(params.get("kappa_dev_neg_hard", params.get("kappa_3", 1.10)))
    kappa_dev_pos_soft = float(params.get("kappa_dev_pos_soft", 0.7 * params.get("kappa_4", 0.90)))
    kappa_dev_pos_hard = float(params.get("kappa_dev_pos_hard", 1.05))

    if not (len(lt_price) == len(load_series) == num_time_steps):
        raise ValueError("lt_price、load_series 的长度必须一致，且等于 num_time_steps。")
    if len(bid_quantity_upper_bound) != num_time_steps:
        raise ValueError("bid_quantity_upper_bound 的长度必须等于 num_time_steps。")
    if scenario_probabilities.shape[0] != num_scenarios:
        raise ValueError("scenario_probabilities 的长度必须等于 num_scenarios。")
    if np.any(scenario_probabilities < 0):
        raise ValueError("scenario_probabilities 不能为负。")
    prob_sum = float(np.sum(scenario_probabilities))
    if prob_sum <= 0:
        raise ValueError("scenario_probabilities 之和必须为正。")
    scenario_probabilities = scenario_probabilities / prob_sum
    if risk_mode not in {"cvar", "worst_case"}:
        raise ValueError("risk_mode 仅支持 'cvar' 或 'worst_case'。")
    if risk_mode == "cvar" and not (0 < beta < 1):
        raise ValueError("CVaR 模式下 beta 必须在 (0,1) 内。")

    time_set = range(num_time_steps)
    scenario_set = range(num_scenarios)

    # [改动2] 将价差扩展为场景维度
    delta = lt_price[:, None] - da_price
    delta_plus = np.maximum(delta, 0.0)
    delta_minus = np.maximum(-delta, 0.0)
    q_above = alpha_0 * load_series

    # [改动2] 新增有效阈值
    theta_minus_eff = theta_minus + rho_minus
    theta_plus_eff = theta_plus + rho_exc
    gamma_plus_eff = gamma_plus + rho_dev_plus

    model = gp.Model("shanxi_retail_strategy")
    model.setParam("OutputFlag", 0)

    # [改动3] 按改进策略，仅保留总申报量与总成交量；在报顶价确保成交下二者相等
    q_bid_total = model.addVars(time_set, lb=0.0, name="Q_bid")
    q_lt_clear = model.addVars(time_set, lb=0.0, name="Q_LT_clear")
    q_net = model.addVars(time_set, lb=0.0, name="Q_net")

    # [改动3] 四类偏差采用场景化 soft/hard 分段变量
    q_def_soft = model.addVars(time_set, scenario_set, lb=0.0, name="Q_def_soft")
    q_def_hard = model.addVars(time_set, scenario_set, lb=0.0, name="Q_def_hard")
    q_exc_soft = model.addVars(time_set, scenario_set, lb=0.0, name="Q_exc_soft")
    q_exc_hard = model.addVars(time_set, scenario_set, lb=0.0, name="Q_exc_hard")
    q_dev_neg_soft = model.addVars(time_set, scenario_set, lb=0.0, name="Q_dev_neg_soft")
    q_dev_neg_hard = model.addVars(time_set, scenario_set, lb=0.0, name="Q_dev_neg_hard")
    q_dev_pos_soft = model.addVars(time_set, scenario_set, lb=0.0, name="Q_dev_pos_soft")
    q_dev_pos_hard = model.addVars(time_set, scenario_set, lb=0.0, name="Q_dev_pos_hard")

    # 总偏差变量，便于结果输出并严格对应数学定义
    q_def = model.addVars(time_set, scenario_set, lb=0.0, name="Q_def")
    q_exc = model.addVars(time_set, scenario_set, lb=0.0, name="Q_exc")
    q_dev_neg = model.addVars(time_set, scenario_set, lb=0.0, name="Q_dev_neg")
    q_dev_pos = model.addVars(time_set, scenario_set, lb=0.0, name="Q_dev_pos")

    # [改动3] 场景损失与风险辅助变量
    loss = model.addVars(scenario_set, lb=-GRB.INFINITY, name="L")
    eta = model.addVar(lb=-GRB.INFINITY, name="eta")
    xi = model.addVars(scenario_set, lb=0.0, name="xi")
    z_worst = model.addVar(lb=-GRB.INFINITY, name="Z")

    # [改动4] 申报与成交总量约束
    model.addConstrs(
        (q_bid_total[t] <= bid_quantity_upper_bound[t] for t in time_set),
        name="bid_upper_bound",
    )
    model.addConstrs(
        (q_lt_clear[t] == q_bid_total[t] for t in time_set),
        name="clear_equals_bid",
    )
    model.addConstrs(
        (q_net[t] == q_above[t] + q_lt_clear[t] for t in time_set),
        name="net_contract_quantity",
    )

    # [改动4] 缺额偏差 soft/hard 分段约束
    model.addConstrs(
        (
            q_def[t, w] == q_def_soft[t, w] + q_def_hard[t, w]
            for t in time_set
            for w in scenario_set
        ),
        name="def_total_split",
    )
    model.addConstrs(
        (
            q_def[t, w] >= theta_minus_eff * load_series[t] - q_bid_total[t]
            for t in time_set
            for w in scenario_set
        ),
        name="deficit_penalty_trigger",
    )
    model.addConstrs(
        (q_def_soft[t, w] <= b_def for t in time_set for w in scenario_set),
        name="def_soft_upper_bound",
    )

    # [改动4] 超额偏差 soft/hard 分段约束
    model.addConstrs(
        (
            q_exc[t, w] == q_exc_soft[t, w] + q_exc_hard[t, w]
            for t in time_set
            for w in scenario_set
        ),
        name="exc_total_split",
    )
    model.addConstrs(
        (
            q_exc[t, w] >= q_bid_total[t] - theta_plus_eff * load_series[t]
            for t in time_set
            for w in scenario_set
        ),
        name="excess_penalty_trigger",
    )
    model.addConstrs(
        (q_exc_soft[t, w] <= b_exc for t in time_set for w in scenario_set),
        name="exc_soft_upper_bound",
    )

    # [改动4] 低偏差 soft/hard 分段约束，阈值改为 0.8*负荷
    model.addConstrs(
        (
            q_dev_neg[t, w] == q_dev_neg_soft[t, w] + q_dev_neg_hard[t, w]
            for t in time_set
            for w in scenario_set
        ),
        name="dev_neg_total_split",
    )
    model.addConstrs(
        (
            q_dev_neg[t, w] >= 0.8 * load_series[t] - q_net[t]
            for t in time_set
            for w in scenario_set
        ),
        name="negative_curve_penalty_trigger",
    )
    model.addConstrs(
        (q_dev_neg_soft[t, w] <= b_dev_neg for t in time_set for w in scenario_set),
        name="dev_neg_soft_upper_bound",
    )

    # [改动4] 高偏差 soft/hard 分段约束，采用 gamma_plus_eff
    model.addConstrs(
        (
            q_dev_pos[t, w] == q_dev_pos_soft[t, w] + q_dev_pos_hard[t, w]
            for t in time_set
            for w in scenario_set
        ),
        name="dev_pos_total_split",
    )
    model.addConstrs(
        (
            q_dev_pos[t, w] >= q_lt_clear[t] - gamma_plus_eff * load_series[t]
            for t in time_set
            for w in scenario_set
        ),
        name="positive_curve_penalty_trigger",
    )
    model.addConstrs(
        (q_dev_pos_soft[t, w] <= b_dev_pos for t in time_set for w in scenario_set),
        name="dev_pos_soft_upper_bound",
    )

    # [改动4] 场景损失定义
    scenario_spread_expr = {}
    scenario_def_expr = {}
    scenario_exc_expr = {}
    scenario_dev_neg_expr = {}
    scenario_dev_pos_expr = {}

    for w in scenario_set:
        scenario_spread_expr[w] = gp.quicksum(delta[t, w] * q_lt_clear[t] for t in time_set)
        scenario_def_expr[w] = gp.quicksum(
            delta_plus[t, w]
            * (
                kappa_def_soft * q_def_soft[t, w]
                + kappa_def_hard * q_def_hard[t, w]
            )
            for t in time_set
        )
        scenario_exc_expr[w] = gp.quicksum(
            delta_minus[t, w]
            * (
                kappa_exc_soft * q_exc_soft[t, w]
                + kappa_exc_hard * q_exc_hard[t, w]
            )
            for t in time_set
        )
        scenario_dev_neg_expr[w] = gp.quicksum(
            delta_plus[t, w]
            * (
                kappa_dev_neg_soft * q_dev_neg_soft[t, w]
                + kappa_dev_neg_hard * q_dev_neg_hard[t, w]
            )
            for t in time_set
        )
        scenario_dev_pos_expr[w] = gp.quicksum(
            delta_minus[t, w]
            * (
                kappa_dev_pos_soft * q_dev_pos_soft[t, w]
                + kappa_dev_pos_hard * q_dev_pos_hard[t, w]
            )
            for t in time_set
        )
        model.addConstr(
            loss[w]
            == scenario_spread_expr[w]
            + scenario_def_expr[w]
            + scenario_exc_expr[w]
            + scenario_dev_neg_expr[w]
            + scenario_dev_pos_expr[w],
            name=f"scenario_loss_definition[{w}]",
        )

    # [改动4] 风险目标辅助约束
    if risk_mode == "cvar":
        model.addConstrs(
            (xi[w] >= loss[w] - eta for w in scenario_set),
            name="cvar_tail_excess",
        )
    else:
        model.addConstrs(
            (z_worst >= loss[w] for w in scenario_set),
            name="worst_case_upper_bound",
        )

    # [改动5] 目标函数改为 CVaR 或 Worst-Case
    if risk_mode == "cvar":
        objective = eta + (1.0 / (1.0 - beta)) * gp.quicksum(
            scenario_probabilities[w] * xi[w] for w in scenario_set
        )
    else:
        objective = z_worst

    model.setObjective(num_days * objective, GRB.MINIMIZE)
    model.optimize()

    if model.status != GRB.OPTIMAL:
        raise RuntimeError(f"未找到最优解，Gurobi 状态码: {model.status}")

    q_bid_val = np.array([q_bid_total[t].X for t in time_set])
    q_lt_clear_val = np.array([q_lt_clear[t].X for t in time_set])
    q_net_val = np.array([q_net[t].X for t in time_set])

    q_def_soft_val = np.array([[q_def_soft[t, w].X for w in scenario_set] for t in time_set])
    q_def_hard_val = np.array([[q_def_hard[t, w].X for w in scenario_set] for t in time_set])
    q_exc_soft_val = np.array([[q_exc_soft[t, w].X for w in scenario_set] for t in time_set])
    q_exc_hard_val = np.array([[q_exc_hard[t, w].X for w in scenario_set] for t in time_set])
    q_dev_neg_soft_val = np.array([[q_dev_neg_soft[t, w].X for w in scenario_set] for t in time_set])
    q_dev_neg_hard_val = np.array([[q_dev_neg_hard[t, w].X for w in scenario_set] for t in time_set])
    q_dev_pos_soft_val = np.array([[q_dev_pos_soft[t, w].X for w in scenario_set] for t in time_set])
    q_dev_pos_hard_val = np.array([[q_dev_pos_hard[t, w].X for w in scenario_set] for t in time_set])

    q_def_val = np.array([[q_def[t, w].X for w in scenario_set] for t in time_set])
    q_exc_val = np.array([[q_exc[t, w].X for w in scenario_set] for t in time_set])
    q_dev_neg_val = np.array([[q_dev_neg[t, w].X for w in scenario_set] for t in time_set])
    q_dev_pos_val = np.array([[q_dev_pos[t, w].X for w in scenario_set] for t in time_set])

    loss_val = np.array([loss[w].X for w in scenario_set])
    eta_val = float(eta.X)
    xi_val = np.array([xi[w].X for w in scenario_set])
    z_worst_val = float(z_worst.X)

    # [改动6] 提取场景级成本分解
    spread_cost_val = np.array(
        [num_days * np.sum(delta[:, w] * q_lt_clear_val) for w in scenario_set]
    )
    deficit_cost_val = np.array(
        [
            num_days
            * np.sum(
                delta_plus[:, w]
                * (
                    kappa_def_soft * q_def_soft_val[:, w]
                    + kappa_def_hard * q_def_hard_val[:, w]
                )
            )
            for w in scenario_set
        ]
    )
    excess_cost_val = np.array(
        [
            num_days
            * np.sum(
                delta_minus[:, w]
                * (
                    kappa_exc_soft * q_exc_soft_val[:, w]
                    + kappa_exc_hard * q_exc_hard_val[:, w]
                )
            )
            for w in scenario_set
        ]
    )
    dev_neg_cost_val = np.array(
        [
            num_days
            * np.sum(
                delta_plus[:, w]
                * (
                    kappa_dev_neg_soft * q_dev_neg_soft_val[:, w]
                    + kappa_dev_neg_hard * q_dev_neg_hard_val[:, w]
                )
            )
            for w in scenario_set
        ]
        )
    dev_pos_cost_val = np.array(
        [
            num_days
            * np.sum(
                delta_minus[:, w]
                * (
                    kappa_dev_pos_soft * q_dev_pos_soft_val[:, w]
                    + kappa_dev_pos_hard * q_dev_pos_hard_val[:, w]
                )
            )
            for w in scenario_set
        ]
    )

    hourly_results = []
    for t in time_set:
        hourly_results.append(
            {
                "h": t,
                "Q_bid": q_bid_val[t],
                "Q_LT_clear": q_lt_clear_val[t],
                "Q_above": q_above[t],
                "Q_net": q_net_val[t],
                "scenario_results": [
                    {
                        "scenario_index": w,
                        "scenario_probability": scenario_probabilities[w],
                        "P_DA": da_price[t, w],
                        "Delta_hat": delta[t, w],
                        "Delta_hat_plus": delta_plus[t, w],
                        "Delta_hat_minus": delta_minus[t, w],
                        "Q_def_soft": q_def_soft_val[t, w],
                        "Q_def_hard": q_def_hard_val[t, w],
                        "Q_def": q_def_val[t, w],
                        "Q_exc_soft": q_exc_soft_val[t, w],
                        "Q_exc_hard": q_exc_hard_val[t, w],
                        "Q_exc": q_exc_val[t, w],
                        "Q_dev_neg_soft": q_dev_neg_soft_val[t, w],
                        "Q_dev_neg_hard": q_dev_neg_hard_val[t, w],
                        "Q_dev_neg": q_dev_neg_val[t, w],
                        "Q_dev_pos_soft": q_dev_pos_soft_val[t, w],
                        "Q_dev_pos_hard": q_dev_pos_hard_val[t, w],
                        "Q_dev_pos": q_dev_pos_val[t, w],
                    }
                    for w in scenario_set
                ],
            }
        )

    results = {
        "status": "Optimal",
        "risk_mode": risk_mode,
        "obj_value": model.ObjVal,
        "Q_bid": q_bid_val,
        "Q_LT_clear": q_lt_clear_val,
        "Q_above": q_above,
        "Q_net": q_net_val,
        "scenario_probabilities": scenario_probabilities,
        "P_DA": da_price,
        "Delta_hat": delta,
        "Delta_hat_plus": delta_plus,
        "Delta_hat_minus": delta_minus,
        "theta_minus_eff": theta_minus_eff,
        "theta_plus_eff": theta_plus_eff,
        "gamma_plus_eff": gamma_plus_eff,
        "Q_def_soft": q_def_soft_val,
        "Q_def_hard": q_def_hard_val,
        "Q_def": q_def_val,
        "Q_exc_soft": q_exc_soft_val,
        "Q_exc_hard": q_exc_hard_val,
        "Q_exc": q_exc_val,
        "Q_dev_neg_soft": q_dev_neg_soft_val,
        "Q_dev_neg_hard": q_dev_neg_hard_val,
        "Q_dev_neg": q_dev_neg_val,
        "Q_dev_pos_soft": q_dev_pos_soft_val,
        "Q_dev_pos_hard": q_dev_pos_hard_val,
        "Q_dev_pos": q_dev_pos_val,
        "scenario_loss": loss_val,
        "eta": eta_val,
        "xi": xi_val,
        "Z": z_worst_val,
        "hourly_results": hourly_results,
        "cost_breakdown": {
            "spread_cost_by_scenario": spread_cost_val.tolist(),
            "deficit_cost_by_scenario": deficit_cost_val.tolist(),
            "excess_cost_by_scenario": excess_cost_val.tolist(),
            "dev_neg_cost_by_scenario": dev_neg_cost_val.tolist(),
            "dev_pos_cost_by_scenario": dev_pos_cost_val.tolist(),
            "total_loss_by_scenario": (spread_cost_val + deficit_cost_val + excess_cost_val + dev_neg_cost_val + dev_pos_cost_val).tolist(),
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
        results_dir = current_file.parent / "results_forecast_improve6" / f"results_forecast_improve6_{month_tag}"
        results_dir.mkdir(parents=True, exist_ok=True)

        if not (price_path.is_file() and load_path.is_file() and lt_path.is_file()):
            print(f"Skip {date}: 输入文件缺失")
            continue

        df_price = _workspace.mapped_call(pd.read_csv, [0], price_path)
        df_load = _workspace.mapped_call(pd.read_csv, [0], load_path)
        df_lt = _workspace.mapped_call(pd.read_csv, [0], lt_path)

        num_time_steps = 24
        forecast_load = df_load["forecast_load(MW)"].to_numpy(dtype=float)
        forecast_da_price = df_price["forecast_da_price"].to_numpy(dtype=float)

        # 建议[1]：鲁棒日前价格 = 预测日前价 - m_DA（仅使用预测值，不使用真实价格）
        # settlement 调优窗口 20250313-20250521：m_DA=129，最坏场景单点输入
        m_da = 129.0
        num_scenarios = 1
        da_price = (forecast_da_price - m_da).reshape(num_time_steps, num_scenarios)

        # 改进策略参数【来源：strategy_refined_20260615_205454.md + settlement 调优】
        # 仅使用预测值作为优化输入，不使用真实负荷/价格
        params = {
            "num_time_steps": num_time_steps,
            "num_days": 1,
            "num_scenarios": num_scenarios,
            "lt_price": df_lt["forecast_price"].to_numpy(dtype=float),
            "da_price": da_price,
            "forecast_load": forecast_load,
            "scenario_probabilities": np.array([1.0]),
            "bid_quantity_upper_bound": 1.6 * forecast_load,
            "alpha_0": 0.60,
            # 建议[1]：最坏场景鲁棒优化（Worst-Case）
            "risk_mode": "worst_case",
            "beta": 0.90,
            # 建议[2]：缺额触发保持基准 0.30（rho_minus=0）
            "theta_minus": 0.30,
            "rho_minus": 0.0,
            # 建议[3]：超额缓冲收紧至 theta_plus_eff=1.01，正偏差保持 gamma_plus_eff=0.55
            "theta_plus": 1.08,
            "rho_exc": -0.07,
            "gamma_plus": 0.55,
            "rho_dev_plus": 0.0,
            # 建议[4]：四类考核 soft/hard 分段惩罚（调优后 B_dev_pos=7）
            "B_def": 8.0,
            "B_exc": 8.0,
            "B_dev_neg": 8.0,
            "B_dev_pos": 7.0,
            "kappa_def_soft": 1.20,
            "kappa_def_hard": 1.50,
            "kappa_exc_soft": 0.84,
            "kappa_exc_hard": 1.20,
            "kappa_dev_neg_soft": 0.88,
            "kappa_dev_neg_hard": 1.10,
            "kappa_dev_pos_soft": 0.63,
            "kappa_dev_pos_hard": 1.05,
        }

        results = solve_strategy(params)
        output_path = results_dir / f"Retailor_{date}_results.json"
        with output_path.open("w", encoding="utf-8") as f:
            json.dump(_to_json_serializable(results), f, ensure_ascii=False, indent=2)

        print(f"{date} 完成，结果已保存到: {output_path}")


if __name__ == "__main__":
    main()