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
import math
import re
from datetime import datetime
Path = _workspace.WorkspacePath


DT = 0.5
INTERVALS_PER_DAY = 48
DEFAULT_LF = 0.9762
DEFAULT_C_DEG = 20.0
DEFAULT_E0 = 25.0
DEFAULT_EMIN = 5.0
DEFAULT_EMAX = 50.0
DEFAULT_ETA_D = 0.93
DEFAULT_ETA_C = 0.93
FCAS_PRICE_COLS = [
    "RAISE6SECRRP",
    "LOWER6SECRRP",
    "RAISE60SECRRP",
    "LOWER60SECRRP",
    "RAISE5MINRRP",
    "LOWER5MINRRP",
    "RAISEREGRRP",
    "LOWERREGRRP",
    "RAISE1SECRRP",
    "LOWER1SECRRP",
]
F_RAISE = [0, 2, 4, 6, 8]
TAU = {
    0: 1 / 3600,
    1: 1 / 3600,
    2: 6 / 3600,
    3: 6 / 3600,
    4: 1 / 60,
    5: 1 / 60,
    6: 1 / 12,
    7: 1 / 12,
    8: 1 / 12,
    9: 1 / 12,
}
DATE_PATTERN = re.compile(r"(20\d{6})")


def _load_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def parse_settlement_datetime(value: str) -> datetime:
    try:
        return datetime.fromisoformat(value)
    except ValueError:
        pass
    for fmt in ("%Y/%m/%d %H:%M", "%Y/%m/%d %H:%M:%S", "%Y-%m-%d %H:%M:%S"):
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            continue
    raise ValueError(f"无法解析 SETTLEMENTDATE: {value}")


def load_price_rows(price_csv: Path) -> list[dict[str, float]]:
    with price_csv.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames or []
        required_cols = ["SETTLEMENTDATE", "RRP", *FCAS_PRICE_COLS]
        missing = [col for col in required_cols if col not in fieldnames]
        if missing:
            raise ValueError(f"{price_csv} 缺少价格列: {missing}")

        rows: list[dict[str, float]] = []
        for row in reader:
            parsed = {
                "SETTLEMENTDATE": row["SETTLEMENTDATE"],
                "DATE_KEY": parse_settlement_datetime(row["SETTLEMENTDATE"]).strftime("%Y%m%d"),
                "RRP": float(row["RRP"]),
            }
            for col in FCAS_PRICE_COLS:
                parsed[col] = float(row[col])
            rows.append(parsed)
    return rows


def get_day_prices(price_rows: list[dict[str, float]], date_key: str) -> list[dict[str, float]]:
    day_rows = [row for row in price_rows if row["DATE_KEY"] == date_key]
    if len(day_rows) != INTERVALS_PER_DAY:
        raise ValueError(f"{date_key} 的价格行数不是 {INTERVALS_PER_DAY}，而是 {len(day_rows)}")
    return day_rows


def discover_result_files(results_path: Path) -> list[Path]:
    if results_path.is_file():
        return [results_path]
    if not results_path.exists():
        raise FileNotFoundError(results_path)
    return sorted(results_path.glob("*_adjusted.json"))


def extract_date_from_filename(path: Path) -> str:
    match = DATE_PATTERN.search(path.stem)
    if not match:
        raise ValueError(f"无法从文件名提取日期: {path.name}")
    return match.group(1)


def _to_1d_float(values: list, name: str, expected_len: int) -> list[float]:
    arr = [float(v) for v in values]
    if len(arr) != expected_len:
        raise ValueError(f"{name} 长度不是 {expected_len}，而是 {len(arr)}")
    return arr


def _to_2d_float(values: list, name: str, expected_rows: int, expected_cols: int) -> list[list[float]]:
    rows = []
    for row in values:
        row_f = [float(v) for v in row]
        if len(row_f) != expected_cols:
            raise ValueError(f"{name} 列数不是 {expected_cols}")
        rows.append(row_f)
    if len(rows) != expected_rows:
        raise ValueError(f"{name} 行数不是 {expected_rows}，而是 {len(rows)}")
    return rows


def _get_representative_scenario_idx(results: dict, scenario_count: int) -> int:
    p_omega = results.get("p_omega")
    if isinstance(p_omega, list) and len(p_omega) == scenario_count:
        probs = [float(v) for v in p_omega]
        return max(range(scenario_count), key=lambda i: probs[i])
    return scenario_count // 2


def _to_1d_float_maybe_scenario(
    values: list,
    name: str,
    expected_len: int,
    scenario_idx: int | None = None,
) -> list[float]:
    if len(values) != expected_len:
        raise ValueError(f"{name} 长度不是 {expected_len}，而是 {len(values)}")
    if not values:
        return []

    first = values[0]
    if isinstance(first, list):
        scenario_count = len(first)
        if scenario_count == 0:
            raise ValueError(f"{name} 二维数组列数不能为 0")
        rows = _to_2d_float(values, name, expected_len, scenario_count)
        idx = scenario_idx if scenario_idx is not None else scenario_count // 2
        if idx < 0 or idx >= scenario_count:
            raise ValueError(f"{name} 场景索引越界: {idx}")
        return [row[idx] for row in rows]

    return _to_1d_float(values, name, expected_len)


def _to_2d_float_maybe_scenario(
    values: list,
    name: str,
    expected_rows: int,
    expected_cols: int,
    scenario_idx: int | None = None,
) -> list[list[float]]:
    if len(values) != expected_rows:
        raise ValueError(f"{name} 行数不是 {expected_rows}，而是 {len(values)}")
    if not values:
        return []

    first_row = values[0]
    if not isinstance(first_row, list):
        raise ValueError(f"{name} 必须是二维或三维列表")
    if not first_row:
        raise ValueError(f"{name} 第一行为空")

    first_cell = first_row[0]
    if isinstance(first_cell, list):
        scenario_count = len(first_cell)
        idx = scenario_idx if scenario_idx is not None else scenario_count // 2
        if idx < 0 or idx >= scenario_count:
            raise ValueError(f"{name} 场景索引越界: {idx}")
        rows = []
        for row in values:
            if len(row) != expected_cols:
                raise ValueError(f"{name} 列数不是 {expected_cols}")
            row_selected = []
            for cell in row:
                if not isinstance(cell, list) or len(cell) != scenario_count:
                    raise ValueError(f"{name} 场景列长度不一致")
                row_selected.append(float(cell[idx]))
            rows.append(row_selected)
        return rows

    return _to_2d_float(values, name, expected_rows, expected_cols)


def _to_soc_trajectory(values: list, name: str, expected_len: int, scenario_idx: int | None = None) -> list[float]:
    """兼容一维 SOC 轨迹和按场景展开的二维 SOC 轨迹。"""
    if len(values) != expected_len:
        raise ValueError(f"{name} 长度不是 {expected_len}，而是 {len(values)}")
    if not values:
        return []

    first = values[0]
    if isinstance(first, list):
        scenario_count = len(first)
        if scenario_count == 0:
            raise ValueError(f"{name} 二维数组列数不能为 0")
        rows = _to_2d_float(values, name, expected_len, scenario_count)
        idx = scenario_idx if scenario_idx is not None else scenario_count // 2
        return [row[idx] for row in rows]

    return _to_1d_float(values, name, expected_len)


def settle_bess_result_file(result_path: Path, price_rows: list[dict[str, float]]) -> dict:
    """使用真实价格对单日竞价结果做独立结算。

    退化成本使用 JSON 中的 ``c_deg``（若无则 ``DEFAULT_C_DEG``），对应 ex-post 口径；
    与优化模型里可能使用的 ``kappa * c_deg``（有效退化系数）可以不同，这是刻意的，
    便于在统一基准下比较各策略的真实收益。
    """
    results = _load_json(result_path)
    date_key = extract_date_from_filename(result_path)
    day_prices = get_day_prices(price_rows, date_key)

    scenario_idx = None
    p_d_raw = results["P_d"]
    if p_d_raw and isinstance(p_d_raw[0], list):
        scenario_idx = _get_representative_scenario_idx(results, len(p_d_raw[0]))

    p_d = _to_1d_float_maybe_scenario(p_d_raw, "P_d", INTERVALS_PER_DAY, scenario_idx)
    p_c = _to_1d_float_maybe_scenario(results["P_c"], "P_c", INTERVALS_PER_DAY, scenario_idx)
    e = _to_soc_trajectory(results["E"], "E", INTERVALS_PER_DAY, scenario_idx)
    a = _to_2d_float_maybe_scenario(results["A"], "A", INTERVALS_PER_DAY, len(FCAS_PRICE_COLS), scenario_idx)
    if "u" in results:
        u = _to_1d_float_maybe_scenario(results["u"], "u", INTERVALS_PER_DAY, scenario_idx)
    else:
        # Newer battery strategy outputs may replace binary mode `u` with the
        # smoother net-power representation `P`. Reconstruct a mode proxy only
        # for diagnostics/statistics; settlement itself depends on P_d/P_c/A.
        p_net_raw = results.get("P")
        p_net = _to_1d_float(p_net_raw, "P", INTERVALS_PER_DAY) if p_net_raw is not None else [p_d[t] - p_c[t] for t in range(INTERVALS_PER_DAY)]
        u = []
        for t in range(INTERVALS_PER_DAY):
            if p_d[t] > 1e-9:
                u.append(1.0)
            elif p_c[t] > 1e-9:
                u.append(0.0)
            elif p_net[t] > 1e-9:
                u.append(1.0)
            else:
                u.append(0.0)

    lf = float(results.get("LF", DEFAULT_LF))
    c_deg = float(results.get("c_deg", DEFAULT_C_DEG))
    e0 = float(results.get("E_0", DEFAULT_E0))
    e_min = float(results.get("E_min", DEFAULT_EMIN))
    e_max = float(results.get("E_max", DEFAULT_EMAX))
    eta_d = float(results.get("eta_d", DEFAULT_ETA_D))
    eta_c = float(results.get("eta_c", DEFAULT_ETA_C))

    spot_revenue_actual = 0.0
    fcas_revenue_actual = 0.0
    degradation_cost = 0.0

    soc_residuals: list[float] = []
    soc_lb_violation = 0.0
    soc_ub_violation = 0.0

    for t, price_row in enumerate(day_prices):
        spot_revenue_actual += (p_d[t] - p_c[t]) * DT * lf * float(price_row["RRP"])
        fcas_revenue_actual += DT * sum(a[t][f] * float(price_row[col]) for f, col in enumerate(FCAS_PRICE_COLS))
        degradation_cost += c_deg * (p_d[t] + p_c[t]) * DT

        e_prev = e0 if t == 0 else e[t - 1]
        fcas_soc = sum(a[t][f] * TAU[f] / eta_d for f in F_RAISE)
        e_expected = e_prev + (eta_c * p_c[t] - p_d[t] / eta_d) * DT - fcas_soc
        soc_residuals.append(e[t] - e_expected)
        soc_lb_violation = max(soc_lb_violation, max(0.0, e_min - e[t]))
        soc_ub_violation = max(soc_ub_violation, max(0.0, e[t] - e_max))

    settled_objective = spot_revenue_actual + fcas_revenue_actual - degradation_cost
    original_objective = float(results.get("objective", 0.0))

    return {
        "date": date_key,
        "result_file": str(result_path),
        "original_objective": original_objective,
        "price_taker_spot_revenue": spot_revenue_actual,
        "price_taker_fcas_revenue": fcas_revenue_actual,
        "price_taker_degradation_cost": degradation_cost,
        "price_taker_objective": settled_objective,
        "delta_vs_objective": settled_objective - original_objective,
        "max_soc_balance_residual": max(abs(x) for x in soc_residuals) if soc_residuals else 0.0,
        "max_soc_lb_violation": soc_lb_violation,
        "max_soc_ub_violation": soc_ub_violation,
        "total_discharge_mwh": sum(p_d) * DT,
        "total_charge_mwh": sum(p_c) * DT,
        "avg_mode": sum(u) / len(u),
    }


def build_summary_rows(rows: list[dict]) -> list[dict]:
    summary = []
    for row in rows:
        summary.append(
            {
                "date": row["date"],
                "original_objective": row["original_objective"],
                "price_taker_spot_revenue": row["price_taker_spot_revenue"],
                "price_taker_fcas_revenue": row["price_taker_fcas_revenue"],
                "price_taker_degradation_cost": row["price_taker_degradation_cost"],
                "price_taker_objective": row["price_taker_objective"],
                "delta_vs_objective": row["delta_vs_objective"],
                "max_soc_balance_residual": row["max_soc_balance_residual"],
                "max_soc_lb_violation": row["max_soc_lb_violation"],
                "max_soc_ub_violation": row["max_soc_ub_violation"],
            }
        )
    return sorted(summary, key=lambda x: x["date"])


def write_summary_csv(summary_rows: list[dict], output_csv: Path) -> None:
    output_csv.parent.mkdir(parents=True, exist_ok=True)
    with output_csv.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(summary_rows[0].keys()))
        writer.writeheader()
        writer.writerows(summary_rows)


def print_summary_table(summary_rows: list[dict]) -> None:
    cols = [
        "date",
        "original_objective",
        "price_taker_objective",
        "delta_vs_objective",
        "max_soc_balance_residual",
    ]
    header = " ".join(f"{col:>28}" for col in cols)
    print(header)
    for row in summary_rows:
        print(
            " ".join(
                [
                    f"{row['date']:>28}",
                    f"{row['original_objective']:>28,.6f}",
                    f"{row['price_taker_objective']:>28,.6f}",
                    f"{row['delta_vs_objective']:>28,.12f}",
                    f"{row['max_soc_balance_residual']:>28,.12f}",
                ]
            )
        )


def main() -> None:
    date_tag = "202601"
    results_dir = Path(
        # f"code/attribution/results/ANEM/storage/legacy_strategies/results_price_taker_bids/results_price_taker_bids_{date_tag}"
        # f"code/attribution/results/ANEM/storage/legacy_strategies/results_forcast_improve3/results_forcast_bias_corrected_improve3_{date_tag}"
        _workspace.resolve_path(f'code/attribution/results/ANEM/storage/legacy_strategies/results_forcast_improve1_heuristic/results_forcast_bias_corrected_improve1_heuristic_{date_tag}')
        # f"code/attribution/results/ANEM/storage/legacy_strategies/results_forcast/results_forcast_bias_corrected_{date_tag}"
    )
    parser = argparse.ArgumentParser(description="按真实价格对电池决策结果做独立结算。")
    parser.add_argument(
        "--price-csv",
        type=Path,
        default=Path(_workspace.resolve_path(f'code/data/market_data/ANEM/PRICE/{date_tag}.csv')),
        help="包含真实价格的 CSV 文件。",
    )
    parser.add_argument(
        "--results",
        type=Path,
        default=results_dir,
        help="单个结果 JSON 文件或结果目录。",
    )
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=results_dir / "summary_adjusted.csv",
        help="可选：将逐日结算汇总写入 CSV。",
    )
    args = parser.parse_args()

    price_rows = load_price_rows(args.price_csv)
    result_files = discover_result_files(args.results)
    if not result_files:
        raise FileNotFoundError(f"{args.results} 下没有找到 JSON 结果文件")

    rows = [settle_bess_result_file(path, price_rows) for path in result_files]
    summary = build_summary_rows(rows)
    print_summary_table(summary)

    max_delta = max(abs(row["delta_vs_objective"]) for row in summary)
    max_soc_residual = max(abs(row["max_soc_balance_residual"]) for row in summary)
    max_soc_lb = max(abs(row["max_soc_lb_violation"]) for row in summary)
    max_soc_ub = max(abs(row["max_soc_ub_violation"]) for row in summary)
    print("\n=== 汇总检查 ===")
    print(f"天数: {len(summary)}")
    print(f"|price_taker - original objective| 最大值: {max_delta:,.12f}")
    print(f"SOC 平衡残差最大值: {max_soc_residual:,.12f}")
    print(f"SOC 下界违约最大值: {max_soc_lb:,.12f}")
    print(f"SOC 上界违约最大值: {max_soc_ub:,.12f}")

    if args.output_csv is not None:
        write_summary_csv(summary, args.output_csv)
        print(f"\n已写出汇总: {args.output_csv}")


if __name__ == "__main__":
    main()
