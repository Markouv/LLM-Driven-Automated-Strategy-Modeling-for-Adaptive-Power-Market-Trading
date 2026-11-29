from __future__ import annotations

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


import argparse
import csv
import json
import re
Path = _workspace.WorkspacePath
from typing import Any


TIME_STEPS = 24
DATE_PATTERN = re.compile(r"(20\d{6})")


def _load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def _to_1d_float(values: Any, name: str, expected_len: int) -> list[float]:
    if values is None:
        raise ValueError(f"{name} 缺失")
    arr = [float(v) for v in values]
    if len(arr) != expected_len:
        raise ValueError(f"{name} 长度不是 {expected_len}，而是 {len(arr)}")
    return arr


def _to_2d_float(values: Any, name: str, expected_rows: int) -> list[list[float]] | None:
    """读取分段模型输出的二维数组；一维数组或缺失时返回 None。"""
    if values is None:
        return None
    if hasattr(values, "ndim") and getattr(values, "ndim", None) == 2:
        values = values.tolist()
    if len(values) == 0:
        return None
    first_row = values[0]
    if not isinstance(first_row, (list, tuple)):
        return None
    arr = [[float(v) for v in row] for row in values]
    if len(arr) != expected_rows:
        raise ValueError(f"{name} 行数不是 {expected_rows}，而是 {len(arr)}")
    if not arr or any(len(row) != len(arr[0]) for row in arr):
        raise ValueError(f"{name} 不是规则二维数组")
    return arr


def _to_2d_int(values: Any, name: str, expected_rows: int) -> list[list[int]] | None:
    """读取分段成交变量 x；旧结果没有该字段或为一维时返回 None。"""
    if values is None:
        return None
    if len(values) == 0:
        return None
    first_row = values[0]
    if not isinstance(first_row, (list, tuple)) and not hasattr(first_row, "__len__"):
        return None
    arr = [[int(round(float(v))) for v in row] for row in values]
    if len(arr) != expected_rows:
        raise ValueError(f"{name} 行数不是 {expected_rows}，而是 {len(arr)}")
    if any(len(row) != len(arr[0]) for row in arr):
        raise ValueError(f"{name} 不是规则二维数组")
    return arr


def _validate_segment_totals(
    total: list[float],
    segments: list[list[float]] | None,
    *,
    name: str,
    tolerance: float = 1e-6,
) -> None:
    if segments is None:
        return
    for t, row in enumerate(segments):
        delta = sum(row) - total[t]
        if abs(delta) > tolerance:
            raise ValueError(f"{name} 第 {t} 时段分段合计与总量不一致，差值 {delta}")


def _recalculate_clearing_with_real_price(
    *,
    q_clear_from_result: list[float],
    q_bid_segment: list[list[float]] | None,
    p_bid: list[list[float]] | None,
    lt_price: list[float],
) -> tuple[list[float], list[list[float]] | None, list[list[int]] | None, bool]:
    """
    用真实中长期出清价重算分段成交结果。

    对零售商买方报价，申报价大于等于真实出清价时该段成交：
    P_bid[t, s] >= P_LT_real[t] -> Q_clear_real[t, s] = Q_bid_segment[t, s]
    否则该段不成交。

    旧结果如果没有分段申报量或报价价格，则退回到结果文件中的 Q_LT_clear。
    """
    if q_bid_segment is None or p_bid is None:
        return q_clear_from_result, None, None, False
    if len(q_bid_segment) != len(p_bid):
        raise ValueError("Q_bid_segment 与 P_bid 行数不一致")
    if any(len(q_bid_segment[t]) != len(p_bid[t]) for t in range(len(q_bid_segment))):
        raise ValueError("Q_bid_segment 与 P_bid 分段数不一致")

    actual_clear_segment: list[list[float]] = []
    actual_x_segment: list[list[int]] = []
    actual_q_clear: list[float] = []

    for t, (bid_qty_row, bid_price_row) in enumerate(zip(q_bid_segment, p_bid)):
        x_row = [1 if bid_price >= lt_price[t] else 0 for bid_price in bid_price_row]
        clear_row = [bid_qty * x_val for bid_qty, x_val in zip(bid_qty_row, x_row)]
        actual_x_segment.append(x_row)
        actual_clear_segment.append(clear_row)
        actual_q_clear.append(sum(clear_row))

    return actual_q_clear, actual_clear_segment, actual_x_segment, True


def _recalculate_clearing_single_segment(
    *,
    q_bid: list[float],
    p_bid: list[float],
    lt_price: list[float],
) -> tuple[list[float], bool]:
    """
    用真实中长期出清价重算单段申报成交结果。

    对零售商买方报价，申报价大于等于真实出清价时成交：
    P_bid[t] >= P_LT_real[t] -> Q_clear_real[t] = Q_bid[t]
    否则不成交。
    """
    actual_q_clear = [
        q_bid[t] if p_bid[t] >= lt_price[t] else 0.0
        for t in range(len(q_bid))
    ]
    return actual_q_clear, True


def extract_date_from_filename(path: Path) -> str:
    match = DATE_PATTERN.search(path.stem)
    if not match:
        raise ValueError(f"无法从文件名提取日期: {path.name}")
    return match.group(1)


def discover_result_files(results_path: Path) -> list[Path]:
    if results_path.is_file():
        return [results_path]
    if not results_path.exists():
        raise FileNotFoundError(results_path)
    return sorted(results_path.glob("**/Retailor_*_results.json"))


def load_daily_market_data(
    data_root: Path,
    date_key: str,
    expected_len: int = TIME_STEPS,
) -> dict[str, list[float]]:
    month_tag = date_key[:6]
    price_csv = data_root / "price" / month_tag / f"{date_key}.csv"
    load_csv = data_root / "load" / month_tag / f"{date_key}.csv"
    lt_csv = data_root / "zhongchangqi" / month_tag / f"{date_key}.csv"

    for path in (price_csv, load_csv, lt_csv):
        if not path.is_file():
            raise FileNotFoundError(path)

    with price_csv.open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
        da_price = [float(row["da_price"]) for row in rows]

    with load_csv.open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
        actual_load = [float(row["load(MW)"]) for row in rows]

    with lt_csv.open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
        lt_price = [float(row["price"]) for row in rows]

    for name, series in {
        "da_price": da_price,
        "actual_load": actual_load,
        "lt_price": lt_price,
    }.items():
        if len(series) != expected_len:
            raise ValueError(f"{date_key} 的 {name} 长度不是 {expected_len}，而是 {len(series)}")

    return {
        "da_price": da_price,
        "actual_load": actual_load,
        "lt_price": lt_price,
    }


def settle_retailor_result(
    result_data: dict[str, Any],
    *,
    lt_price: list[float],
    da_price_actual: list[float],
    load_actual: list[float],
    num_days: float = 1.0,
    theta_minus: float = 0.30,
    theta_plus: float = 1.08,
    gamma_minus: float = 0.20,
    gamma_plus: float = 0.55,
    kappa_1: float = 1.50,
    kappa_2: float = 1.20,
    kappa_3: float = 1.10,
    kappa_4: float = 0.90,
) -> dict[str, float]:
    """
    用真实中长期电价、日前电价和负荷，对单日零售商中长期申报结果做结算。

    结算口径参考 `gap_calculate.py` 的“用真实值重算目标函数”方式，
    但具体系数与阈值采用当前 `strategy_optimal.py` 的模型定义。
    出清量在结算时用真实中长期出清价和申报价格逐段重新判断，不直接采用
    优化结果中的 x 或 Q_LT_clear；这样可以支持优化阶段使用预测价格的场景。
    """
    # 新版策略输出中 Q_bid 是总申报量，Q_bid_segment 是两段申报量；
    # 单段策略（strategy_improve1）仅输出一维 P_bid，不含 Q_bid_segment。
    # 结算按总申报量和“真实价格重算后的总出清量”计算。
    q_bid = _to_1d_float(result_data.get("Q_bid"), "Q_bid", TIME_STEPS)
    q_clear_from_result = _to_1d_float(result_data.get("Q_LT_clear"), "Q_LT_clear", TIME_STEPS)
    q_bid_segment = _to_2d_float(result_data.get("Q_bid_segment"), "Q_bid_segment", TIME_STEPS)
    p_bid_segment = _to_2d_float(result_data.get("P_bid"), "P_bid", TIME_STEPS)
    _validate_segment_totals(q_bid, q_bid_segment, name="Q_bid_segment")

    if not (len(lt_price) == len(da_price_actual) == len(load_actual) == TIME_STEPS):
        raise ValueError("lt_price、da_price_actual、load_actual 长度都必须为 24")

    q_clear_segment: list[list[float]] | None = None
    x_segment: list[list[int]] | None = None
    if q_bid_segment is not None and p_bid_segment is not None:
        q_clear, q_clear_segment, x_segment, clearing_recalculated = _recalculate_clearing_with_real_price(
            q_clear_from_result=q_clear_from_result,
            q_bid_segment=q_bid_segment,
            p_bid=p_bid_segment,
            lt_price=lt_price,
        )
    elif result_data.get("P_bid") is not None and p_bid_segment is None:
        p_bid = _to_1d_float(result_data.get("P_bid"), "P_bid", TIME_STEPS)
        q_clear, clearing_recalculated = _recalculate_clearing_single_segment(
            q_bid=q_bid,
            p_bid=p_bid,
            lt_price=lt_price,
        )
    else:
        q_clear = q_clear_from_result
        clearing_recalculated = False

    spread_cost = 0.0
    deficit_cost = 0.0
    excess_cost = 0.0
    dev_neg_cost = 0.0
    dev_pos_cost = 0.0

    for t in range(TIME_STEPS):
        delta = lt_price[t] - da_price_actual[t]
        delta_plus = max(delta, 0.0)
        delta_minus = max(-delta, 0.0)

        q_def = max(0.0, theta_minus * load_actual[t] - q_bid[t])
        q_exc = max(0.0, q_bid[t] - theta_plus * load_actual[t])
        q_dev_neg = max(0.0, gamma_minus * load_actual[t] - q_clear[t])
        q_dev_pos = max(0.0, q_clear[t] - gamma_plus * load_actual[t])

        spread_cost += num_days * delta * q_clear[t]
        deficit_cost += num_days * kappa_1 * delta_plus * q_def
        excess_cost += num_days * kappa_2 * delta_minus * q_exc
        dev_neg_cost += num_days * kappa_3 * delta_plus * q_dev_neg
        dev_pos_cost += num_days * kappa_4 * delta_minus * q_dev_pos

    partial_clear_hours = 0
    cleared_segments = 0
    if x_segment is not None:
        segment_counts = [sum(row) for row in x_segment]
        partial_clear_hours = sum(1 for count in segment_counts if count == 1)
        cleared_segments = sum(segment_counts)

    total_settlement = (
        spread_cost
        + deficit_cost
        + excess_cost
        + dev_neg_cost
        + dev_pos_cost
    )
    strategy_objective = float(result_data.get("obj_value", 0.0))

    return {
        "spread_cost": spread_cost,
        "deficit_cost": deficit_cost,
        "excess_cost": excess_cost,
        "dev_neg_cost": dev_neg_cost,
        "dev_pos_cost": dev_pos_cost,
        "total_settlement": total_settlement,
        "strategy_objective": strategy_objective,
        "delta_vs_strategy_objective": total_settlement - strategy_objective,
        "clearing_recalculated": clearing_recalculated,
        "partial_clear_hours": partial_clear_hours,
        "cleared_segments": cleared_segments,
    }


def settle_retailor_result_file(
    result_path: Path,
    *,
    data_root: Path,
    num_days: float = 1.0,
    theta_minus: float = 0.30,
    theta_plus: float = 1.08,
    gamma_minus: float = 0.20,
    gamma_plus: float = 0.55,
    kappa_1: float = 1.50,
    kappa_2: float = 1.20,
    kappa_3: float = 1.10,
    kappa_4: float = 0.90,
) -> dict[str, Any]:
    result_data = _load_json(result_path)
    date_key = extract_date_from_filename(result_path)
    market_data = load_daily_market_data(data_root, date_key)
    settled = settle_retailor_result(
        result_data,
        lt_price=market_data["lt_price"],
        da_price_actual=market_data["da_price"],
        load_actual=market_data["actual_load"],
        num_days=num_days,
        theta_minus=theta_minus,
        theta_plus=theta_plus,
        gamma_minus=gamma_minus,
        gamma_plus=gamma_plus,
        kappa_1=kappa_1,
        kappa_2=kappa_2,
        kappa_3=kappa_3,
        kappa_4=kappa_4,
    )
    return {
        "date": date_key,
        **settled,
    }


def build_summary_rows(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(rows, key=lambda row: row["date"])


def print_summary_table(rows: list[dict[str, Any]]) -> None:
    cols = [
        "date",
        "strategy_objective",
        "total_settlement",
        "delta_vs_strategy_objective",
    ]
    print(" ".join(f"{col:>28}" for col in cols))
    for row in rows:
        print(
            " ".join(
                [
                    f"{row['date']:>28}",
                    f"{row['strategy_objective']:>28,.6f}",
                    f"{row['total_settlement']:>28,.6f}",
                    f"{row['delta_vs_strategy_objective']:>28,.12f}",
                ]
            )
        )


def write_summary_csv(rows: list[dict[str, Any]], output_csv: Path) -> None:
    output_csv.parent.mkdir(parents=True, exist_ok=True)
    with output_csv.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    current_file = Path(__file__).resolve()
    project_root = _workspace.WorkspacePath(_workspace.PROJECT_ROOT)
    month_list = ["202407", "202408", "202409", "202410", "202411", "202412", "202501", "202502", "202503", "202504", "202505", "202506", "202507"]

    for month_tag in month_list:
        results_dir = current_file.parent / "results_forecast_improve6_heuristic" / f"results_forecast_improve6_heuristic_{month_tag}"
        parser = argparse.ArgumentParser(description="按真实山西数据对 Retailor 结果做独立结算。")
        parser.add_argument(
            "--results",
            type=Path,
            default=results_dir,
            help="单个结果 JSON 文件或结果目录。",
        )
        parser.add_argument(
            "--data-root",
            type=Path,
            default=(project_root / _workspace.resolve_path('code/data/market_data/SHANXI')),
            help="山西数据根目录。",
        )
        parser.add_argument("--num-days", type=float, default=1.0, help="结算对应天数倍数。")
        parser.add_argument("--theta-minus", type=float, default=0.30, help="缺额触发线。")
        parser.add_argument("--theta-plus", type=float, default=1.08, help="超额触发线。")
        parser.add_argument("--gamma-minus", type=float, default=0.20, help="曲线负偏差触发线。")
        parser.add_argument("--gamma-plus", type=float, default=0.55, help="曲线正偏差触发线。")
        parser.add_argument("--kappa-1", type=float, default=1.50, help="缺额回收倍数。")
        parser.add_argument("--kappa-2", type=float, default=1.20, help="超额回收倍数。")
        parser.add_argument("--kappa-3", type=float, default=1.10, help="曲线负偏差回收倍数。")
        parser.add_argument("--kappa-4", type=float, default=0.90, help="曲线正偏差回收倍数。")
        parser.add_argument(
            "--output-csv",
            type=Path,
            default=results_dir / "summary_adjusted.csv",
            help="可选：写出结算汇总 CSV。",
        )
        args = parser.parse_args()

        rows = []
        for result_file in discover_result_files(args.results):
            rows.append(
                settle_retailor_result_file(
                    result_path=result_file,
                    data_root=args.data_root,
                    num_days=args.num_days,
                    theta_minus=args.theta_minus,
                    theta_plus=args.theta_plus,
                    gamma_minus=args.gamma_minus,
                    gamma_plus=args.gamma_plus,
                    kappa_1=args.kappa_1,
                    kappa_2=args.kappa_2,
                    kappa_3=args.kappa_3,
                    kappa_4=args.kappa_4,
                )
            )

        if not rows:
            raise FileNotFoundError(f"{args.results} 下没有找到 Retailor_*_results.json")

        print(f"\n{'=' * 60}")
        print(f"Month: {month_tag}")
        print(f"{'=' * 60}")
        summary_rows = build_summary_rows(rows)
        print_summary_table(summary_rows)
        max_delta = max(abs(row["delta_vs_strategy_objective"]) for row in summary_rows)
        print(f"\n|settlement - strategy objective| 最大值: {max_delta:,.12f}")

        if args.output_csv is not None:
            write_summary_csv(summary_rows, args.output_csv)
            print(f"已写出汇总: {args.output_csv}")


if __name__ == "__main__":
    main()
