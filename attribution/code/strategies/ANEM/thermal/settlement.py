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
Q_MIN_RATIO = 170.0 / 685.0
E_HEAT_A = 11.8
E_HEAT_B = -0.0095
E_HEAT_C = 1.5e-5
C_FUEL = 3.5
C_VOC = 4.0
COST_PWL_SEGMENTS = 12
R_F_MAX = [13.0, 13.0, 100.0, 100.0, 200.0, 200.0, 34.0, 34.0, 2.0, 2.0]
F_RAISE = [0, 2, 4, 6, 8]
F_LOWER = [1, 3, 5, 7, 9]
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
DATE_PATTERN = re.compile(r"(20\d{6})")


def _load_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def parse_settlement_datetime(value: str) -> datetime:
    try:
        return datetime.fromisoformat(value)
    except ValueError:
        pass
    for fmt in ("%Y/%m/%d %H:%M", "%Y/%m/%d %H:%M:%S", "%Y/%-m/%-d %H:%M", "%Y/%-m/%-d %H:%M:%S"):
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
            parsed_row = {
                "SETTLEMENTDATE": row["SETTLEMENTDATE"],
                "DATE_KEY": parse_settlement_datetime(row["SETTLEMENTDATE"]).strftime("%Y%m%d"),
                "RRP": float(row["RRP"]),
            }
            for col in FCAS_PRICE_COLS:
                parsed_row[col] = float(row[col])
            rows.append(parsed_row)
    return rows


def get_day_prices(price_rows: list[dict[str, float]], date_key: str) -> list[dict[str, float]]:
    day_rows = [row for row in price_rows if row["DATE_KEY"] == date_key]
    if len(day_rows) != INTERVALS_PER_DAY:
        raise ValueError(
            f"{date_key} 的价格行数不是 {INTERVALS_PER_DAY}，而是 {len(day_rows)}"
        )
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


def _is_nan(value: object) -> bool:
    return isinstance(value, float) and math.isnan(value)


def _active_price(price: object) -> bool:
    return price is not None and not _is_nan(price)


def _unit_qmax(unit: dict) -> float:
    metadata = unit.get("metadata", {})
    qmax = metadata.get("max_cap_generation_mw")
    if qmax is None:
        raise ValueError("结果 JSON 缺少 metadata.max_cap_generation_mw，无法做独立出清")
    return float(qmax)


def _unit_qmin(unit: dict) -> float:
    return Q_MIN_RATIO * _unit_qmax(unit)


def infer_lf(unit: dict) -> float:
    metadata = unit.get("metadata", {})
    lf = metadata.get("lf")
    if lf is not None:
        return float(lf)
    return DEFAULT_LF


def exact_interval_variable_cost(q: float, lf: float) -> float:
    return DT * (
        (C_FUEL / lf) * (
            E_HEAT_A * q +
            E_HEAT_B * q * q +
            E_HEAT_C * q * q * q
        ) +
        C_VOC * q
    )


def pwl_interval_variable_cost(q: float, qmax: float, lf: float, segments: int = COST_PWL_SEGMENTS) -> float:
    if q <= 0.0:
        return 0.0
    if q >= qmax:
        return exact_interval_variable_cost(qmax, lf)

    x_points = [qmax * i / segments for i in range(segments + 1)]
    y_points = [exact_interval_variable_cost(x, lf) for x in x_points]

    for idx in range(segments):
        x0 = x_points[idx]
        x1 = x_points[idx + 1]
        if x0 <= q <= x1:
            y0 = y_points[idx]
            y1 = y_points[idx + 1]
            if abs(x1 - x0) < 1e-12:
                return y0
            alpha = (q - x0) / (x1 - x0)
            return y0 + alpha * (y1 - y0)
    return y_points[-1]


def clear_energy_bands(
    quantities: list[float],
    prices: list[object],
    clearing_price: float,
) -> float:
    cleared = 0.0
    for quantity, bid_price in zip(quantities, prices):
        if _active_price(bid_price) and float(bid_price) <= clearing_price:
            cleared += float(quantity)
    return cleared


def scale_group_to_cap(values: list[float], indices: list[int], cap: float) -> list[float]:
    scaled = list(values)
    cap = max(0.0, cap)
    group_total = sum(scaled[idx] for idx in indices)
    if group_total <= cap + 1e-9:
        return scaled
    if group_total <= 1e-12:
        for idx in indices:
            scaled[idx] = 0.0
        return scaled
    ratio = cap / group_total
    for idx in indices:
        scaled[idx] *= ratio
    return scaled


def clear_fcas_bands(
    q_as_t: list[list[float]],
    p_as: list[list[object]],
    actual_price_row: dict[str, float],
    actual_qe: float,
    unit_online: bool,
    qmin: float,
    qmax: float,
) -> list[float]:
    if not unit_online or actual_qe < qmin - 1e-9 or actual_qe > qmax + 1e-9:
        return [0.0] * len(FCAS_PRICE_COLS)

    raw = [0.0] * len(FCAS_PRICE_COLS)
    for q_band_idx, q_band in enumerate(q_as_t):
        for f_idx, quantity in enumerate(q_band):
            bid_price = p_as[q_band_idx][f_idx]
            if _active_price(bid_price) and float(bid_price) <= float(actual_price_row[FCAS_PRICE_COLS[f_idx]]):
                raw[f_idx] += float(quantity)

    capped = [min(raw[f_idx], R_F_MAX[f_idx]) for f_idx in range(len(FCAS_PRICE_COLS))]
    capped = scale_group_to_cap(capped, F_RAISE, qmax - actual_qe)
    capped = scale_group_to_cap(capped, F_LOWER, actual_qe - qmin)
    return capped


def settle_unit_price_taker(unit: dict, actual_prices: list[dict[str, float]]) -> dict:
    def _to_2d_float(rows: list, name: str) -> list[list[float]]:
        out = []
        for row in rows:
            if row and isinstance(row[0], list):
                raise ValueError(f"{name} 不是二维数组，当前更像是场景展开后的结果；请改用提交报价量字段。")
            out.append([float(v) for v in row])
        return out

    def _to_3d_float(rows: list, name: str) -> list[list[list[float]]]:
        out = []
        for row in rows:
            q_rows = []
            for service_row in row:
                if service_row and isinstance(service_row[0], list):
                    raise ValueError(f"{name} 不是三维数组，当前更像是场景展开后的结果；请改用提交报价量字段。")
                q_rows.append([float(v) for v in service_row])
            out.append(q_rows)
        return out

    def _to_time_price_matrix(prices: list, name: str, time_steps: int, band_count: int) -> list[list[object]]:
        if len(prices) == 0:
            return [[None] * band_count for _ in range(time_steps)]

        if isinstance(prices[0], list):
            out = []
            for row in prices:
                if row and isinstance(row[0], list):
                    raise ValueError(f"{name} 不是二维价格数组。")
                if len(row) != band_count:
                    raise ValueError(f"{name} 的 band 维度不是 {band_count}。")
                out.append([None if _is_nan(v) else float(v) for v in row])
            if len(out) != time_steps:
                raise ValueError(f"{name} 的时间维度不是 {time_steps}。")
            return out

        one_row = [None if _is_nan(v) else float(v) for v in prices]
        if len(one_row) != band_count:
            raise ValueError(f"{name} 的 band 维度不是 {band_count}。")
        return [list(one_row) for _ in range(time_steps)]

    if "q_load_bid" in unit and "p_load" in unit:
        q_load = _to_2d_float(unit["q_load_bid"], "q_load_bid")
        time_steps = len(q_load)
        band_count = len(q_load[0]) if q_load else 10
        p_load = _to_time_price_matrix(unit["p_load"], "p_load", time_steps, band_count)
        q_off = _to_2d_float(unit.get("q_off_bid", [[0.0] * band_count for _ in range(time_steps)]), "q_off_bid")
        p_off = _to_time_price_matrix(unit.get("p_off", [math.nan] * band_count), "p_off", time_steps, band_count)
        q_as = _to_3d_float(unit.get("q_AS_bid", [[[0.0] * len(FCAS_PRICE_COLS) for _ in range(10)] for _ in range(time_steps)]), "q_AS_bid")
    elif "q_load" in unit and "p_load" in unit:
        q_load = _to_2d_float(unit["q_load"], "q_load")
        time_steps = len(q_load)
        band_count = len(q_load[0]) if q_load else 10
        p_load = _to_time_price_matrix(unit["p_load"], "p_load", time_steps, band_count)
        q_off = _to_2d_float(
            unit.get("q_off", [[0.0] * band_count for _ in range(time_steps)]),
            "q_off",
        )
        p_off = _to_time_price_matrix(unit.get("p_off", [math.nan] * band_count), "p_off", time_steps, band_count)
        q_as = _to_3d_float(unit["q_AS"], "q_AS")
    elif "q_bid" in unit and "p_bid" in unit:
        # Newer strategy outputs reconstruct executable energy bids directly as q_bid / p_bid.
        q_load = _to_2d_float(unit["q_bid"], "q_bid")
        time_steps = len(q_load)
        band_count = len(q_load[0]) if q_load else 10
        p_load = _to_time_price_matrix(unit["p_bid"], "p_bid", time_steps, band_count)
        q_off = [[0.0] * band_count for _ in range(time_steps)]
        p_off = [[None] * band_count for _ in range(time_steps)]
        if "q_AS_bid" not in unit:
            raise ValueError("结果 JSON 缺少 q_AS_bid，无法对 FCAS 提交报价做独立出清。")
        q_as = _to_3d_float(unit["q_AS_bid"], "q_AS_bid")
    else:
        raise ValueError(
            "结果 JSON 缺少能量报价字段。需要 q_load_bid/p_load、q_load/p_load 或 q_bid/p_bid 之一。"
        )
    p_as = [
        [None if _is_nan(v) else float(v) for v in row]
        for row in unit["p_AS"]
    ]
    u = [float(x) for x in unit["u"]]

    if len(q_load) != INTERVALS_PER_DAY or len(q_off) != INTERVALS_PER_DAY or len(q_as) != INTERVALS_PER_DAY:
        raise ValueError(
            f"能量/FCAS 时间维度不是 {INTERVALS_PER_DAY}: "
            f"len(q_load)={len(q_load)}, len(q_off)={len(q_off)}, len(q_as)={len(q_as)}"
        )
    if len(u) != INTERVALS_PER_DAY:
        raise ValueError(f"u 的时间维度不是 {INTERVALS_PER_DAY}，而是 {len(u)}")
    if len(actual_prices) != INTERVALS_PER_DAY:
        raise ValueError(
            f"实际价格时间维度不是 {INTERVALS_PER_DAY}，而是 {len(actual_prices)}"
        )

    lf = infer_lf(unit)
    qmax = _unit_qmax(unit)
    qmin = _unit_qmin(unit)

    cleared_q_load = []
    cleared_q_off = []
    cleared_q_e = []
    cleared_q_as = []

    spot_revenue_actual = 0.0
    fcas_revenue_actual = 0.0
    variable_cost_pwl = 0.0
    variable_cost_exact = 0.0

    for t, price_row in enumerate(actual_prices):
        local_energy_price = float(price_row["RRP"]) * lf
        unit_online = u[t] > 0.5

        load_cleared = clear_energy_bands(q_load[t], p_load[t], local_energy_price) if unit_online else 0.0
        off_cleared = clear_energy_bands(q_off[t], p_off[t], local_energy_price) if unit_online else 0.0
        actual_qe = load_cleared + off_cleared
        actual_qas = clear_fcas_bands(q_as[t], p_as, price_row, actual_qe, unit_online, qmin, qmax)

        cleared_q_load.append(load_cleared)
        cleared_q_off.append(off_cleared)
        cleared_q_e.append(actual_qe)
        cleared_q_as.append(actual_qas)

        spot_revenue_actual += DT * float(price_row["RRP"]) * lf * actual_qe
        fcas_revenue_actual += DT * sum(float(price_row[col]) * actual_qas[f] for f, col in enumerate(FCAS_PRICE_COLS))
        variable_cost_pwl += pwl_interval_variable_cost(actual_qe, qmax, lf)
        variable_cost_exact += exact_interval_variable_cost(actual_qe, lf)

    startup_cost = float(unit.get("startup_cost", 0.0))

    return {
        "lf_used": lf,
        "cleared_Q_load": cleared_q_load,
        "cleared_Q_off": cleared_q_off,
        "cleared_Q_E": cleared_q_e,
        "cleared_Q_AS": cleared_q_as,
        "spot_revenue_actual": spot_revenue_actual,
        "fcas_revenue_actual": fcas_revenue_actual,
        "variable_cost_pwl": variable_cost_pwl,
        "variable_cost_exact": variable_cost_exact,
        "startup_cost": startup_cost,
        "profit_price_taker_pwl": spot_revenue_actual + fcas_revenue_actual - variable_cost_pwl - startup_cost,
        "profit_price_taker_exact": spot_revenue_actual + fcas_revenue_actual - variable_cost_exact - startup_cost,
    }


def settle_result_file(result_path: Path, price_rows: list[dict[str, float]]) -> dict:
    results = _load_json(result_path)
    units = results.get("units")
    if not units:
        raise ValueError(f"{result_path.name} 不包含 units 字段，无法结算")

    date_key = extract_date_from_filename(result_path)
    day_prices = get_day_prices(price_rows, date_key)

    unit_rows = {}
    total_spot = 0.0
    total_fcas = 0.0
    total_var_pwl = 0.0
    total_var_exact = 0.0
    total_startup = 0.0

    for uid, unit in units.items():
        settled = settle_unit_price_taker(unit, day_prices)
        unit_rows[uid] = settled
        total_spot += settled["spot_revenue_actual"]
        total_fcas += settled["fcas_revenue_actual"]
        total_var_pwl += settled["variable_cost_pwl"]
        total_var_exact += settled["variable_cost_exact"]
        total_startup += settled["startup_cost"]

    original_portfolio = results.get("portfolio", results)
    original_objective = float(original_portfolio.get("objective", results.get("objective", 0.0)))
    original_profit_components = float(
        original_portfolio.get("profit_from_components", results.get("profit_from_components", 0.0))
    )

    settled_objective_pwl = total_spot + total_fcas - total_var_pwl - total_startup
    settled_objective_exact = total_spot + total_fcas - total_var_exact - total_startup

    return {
        "date": date_key,
        "result_file": str(result_path),
        "original_objective": original_objective,
        "original_profit_from_components": original_profit_components,
        "price_taker_spot_revenue": total_spot,
        "price_taker_fcas_revenue": total_fcas,
        "price_taker_variable_cost_pwl": total_var_pwl,
        "price_taker_variable_cost_exact": total_var_exact,
        "price_taker_startup_cost": total_startup,
        "price_taker_objective_pwl": settled_objective_pwl,
        "price_taker_objective_exact": settled_objective_exact,
        "delta_vs_objective_pwl": settled_objective_pwl - original_objective,
        "delta_vs_profit_components_pwl": settled_objective_pwl - original_profit_components,
        "delta_vs_objective_exact": settled_objective_exact - original_objective,
        "units": unit_rows,
    }


def build_summary_rows(rows: list[dict]) -> list[dict]:
    summary = []
    for row in rows:
        summary.append(
            {
                "date": row["date"],
                "original_objective": row["original_objective"],
                "original_profit_from_components": row["original_profit_from_components"],
                "price_taker_spot_revenue": row["price_taker_spot_revenue"],
                "price_taker_fcas_revenue": row["price_taker_fcas_revenue"],
                "price_taker_variable_cost_pwl": row["price_taker_variable_cost_pwl"],
                "price_taker_variable_cost_exact": row["price_taker_variable_cost_exact"],
                "price_taker_startup_cost": row["price_taker_startup_cost"],
                "price_taker_objective_pwl": row["price_taker_objective_pwl"],
                "price_taker_objective_exact": row["price_taker_objective_exact"],
                "delta_vs_objective_pwl": row["delta_vs_objective_pwl"],
                "delta_vs_profit_components_pwl": row["delta_vs_profit_components_pwl"],
                "delta_vs_objective_exact": row["delta_vs_objective_exact"],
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
        "price_taker_objective_pwl",
        "delta_vs_objective_pwl",
        "delta_vs_profit_components_pwl",
    ]
    header = " ".join(f"{col:>28}" for col in cols)
    print(header)
    for row in summary_rows:
        print(
            " ".join(
                [
                    f"{row['date']:>28}",
                    f"{row['original_objective']:>28,.6f}",
                    f"{row['price_taker_objective_pwl']:>28,.6f}",
                    f"{row['delta_vs_objective_pwl']:>28,.12f}",
                    f"{row['delta_vs_profit_components_pwl']:>28,.12f}",
                ]
            )
        )


def main() -> None:
    date_tag = "202507"
    # results_dir = f"code/attribution/results/ANEM/thermal/legacy_strategies/results_forcast/results_forcast_bias_corrected_{date_tag}"
    results_dir = _workspace.resolve_path(f'code/attribution/results/ANEM/thermal/legacy_strategies/results_forcast_improve2_heuristic/results_forcast_improve2_heuristic_bias_corrected_{date_tag}')
    parser = argparse.ArgumentParser(
        description="按实际价格对 Bayswater 组合报价做独立的 price-taker 出清。"
    )
    parser.add_argument(
        "--price-csv",
        type=Path,
        default=Path(_workspace.resolve_path(f'code/data/market_data/ANEM/PRICE/{date_tag}.csv')),
        help="包含实际价格的 CSV 文件，RRP 列作为实际现货电价，FCAS 列作为实际辅助服务价格。",
    )
    parser.add_argument(
        "--results",
        type=Path,
        default=Path(results_dir),
        help="单个结果 JSON 文件或结果目录。",
    )
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"{results_dir}/summary_adjusted.csv"),
        help="可选：将逐日结算汇总写入 CSV。",
    )
    args = parser.parse_args()

    price_rows = load_price_rows(args.price_csv)
    result_files = discover_result_files(args.results)
    if not result_files:
        raise FileNotFoundError(f"{args.results} 下没有找到 JSON 结果文件")

    rows = [settle_result_file(path, price_rows) for path in result_files]
    summary = build_summary_rows(rows)
    print_summary_table(summary)

    print("\n=== 汇总检查 ===")
    max_delta_obj_pwl = max(abs(row["delta_vs_objective_pwl"]) for row in summary)
    max_delta_profit_pwl = max(abs(row["delta_vs_profit_components_pwl"]) for row in summary)
    max_delta_obj_exact = max(abs(row["delta_vs_objective_exact"]) for row in summary)
    print(f"天数: {len(summary)}")
    print(f"PWL 口径下 |price_taker - original objective| 最大值: {max_delta_obj_pwl:,.12f}")
    print(
        f"PWL 口径下 |price_taker - profit_from_components| 最大值: {max_delta_profit_pwl:,.12f}"
    )
    print(f"Exact 口径下 |price_taker - original objective| 最大值: {max_delta_obj_exact:,.12f}")

    if args.output_csv is not None:
        write_summary_csv(summary, args.output_csv)
        print(f"\n已写出汇总: {args.output_csv}")


if __name__ == "__main__":
    main()
