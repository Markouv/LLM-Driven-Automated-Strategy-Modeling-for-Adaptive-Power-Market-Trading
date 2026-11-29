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
import math
import re
from datetime import datetime
Path = _workspace.WorkspacePath


DT = 1.0 / 12.0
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
FCAS_BIDTYPES = [
    "RAISE6SEC",
    "LOWER6SEC",
    "RAISE60SEC",
    "LOWER60SEC",
    "RAISE5MIN",
    "LOWER5MIN",
    "RAISEREG",
    "LOWERREG",
    "RAISE1SEC",
    "LOWER1SEC",
]
DATE_PATTERN = re.compile(r"(20\d{6})")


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
    day_idx = int(date_key[6:8]) - 1
    head = 288 * day_idx
    tail = 288 * (day_idx + 1)
    day_rows = price_rows[head:tail]
    if len(day_rows) != 288:
        raise ValueError(f"{date_key} 按顺序切片后价格行数不是 288，而是 {len(day_rows)}")
    return day_rows


def discover_result_files(results_path: Path) -> list[Path]:
    if results_path.is_file():
        return [results_path]
    if not results_path.exists():
        raise FileNotFoundError(results_path)
    return sorted(path for path in results_path.glob("*.csv") if path.name != "summary.csv")


def extract_date_from_filename(path: Path) -> str:
    match = DATE_PATTERN.search(path.stem)
    if not match:
        raise ValueError(f"无法从文件名提取日期: {path.name}")
    return match.group(1)


def _as_float(value: object, default: float = 0.0) -> float:
    if value in (None, ""):
        return default
    try:
        result = float(value)
    except (TypeError, ValueError):
        return default
    if math.isnan(result):
        return default
    return result


def _active_price(price: object) -> bool:
    return price not in (None, "") and not (isinstance(price, float) and math.isnan(price))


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


def parse_real_bid_file(result_path: Path) -> dict[str, dict[int, dict[str, dict[str, object]]]]:
    units: dict[str, dict[int, dict[str, dict[str, object]]]] = {}
    with result_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            uid = row["DUID"]
            period_id = int(row["PERIODID"])
            bidtype = row["BIDTYPE"]
            units.setdefault(uid, {}).setdefault(period_id, {})[bidtype] = row
    return units


def _band_prices(row: dict[str, object]) -> list[object]:
    return [None if row.get(f"price_priceband{i}", "") == "" else _as_float(row.get(f"price_priceband{i}")) for i in range(1, 11)]


def _band_quantities(row: dict[str, object]) -> list[float]:
    return [_as_float(row.get(f"bandavail{i}")) for i in range(1, 11)]


def settle_unit_real(
    unit_period_rows: dict[int, dict[str, dict[str, object]]],
    actual_prices: list[dict[str, float]],
) -> dict[str, object]:
    energy_maxavail = [
        _as_float(unit_period_rows.get(period_id, {}).get("ENERGY", {}).get("maxavail"))
        for period_id in range(1, 289)
    ]
    qmax = max(energy_maxavail) if energy_maxavail else 0.0
    qmin = Q_MIN_RATIO * qmax
    lf = DEFAULT_LF

    cleared_q_load = []
    cleared_q_off = []
    cleared_q_e = []
    cleared_q_as = []

    spot_revenue_actual = 0.0
    fcas_revenue_actual = 0.0
    variable_cost_pwl = 0.0
    variable_cost_exact = 0.0

    for t, price_row in enumerate(actual_prices, start=1):
        period_rows = unit_period_rows.get(t, {})
        energy_row = period_rows.get("ENERGY", {})
        unit_online = _as_float(energy_row.get("maxavail")) > 0.0
        local_energy_price = float(price_row["RRP"]) * lf

        energy_quantities = _band_quantities(energy_row)
        energy_prices = _band_prices(energy_row)
        load_cleared = clear_energy_bands(energy_quantities, energy_prices, local_energy_price) if unit_online else 0.0
        load_cleared = min(load_cleared, _as_float(energy_row.get("maxavail"), qmax))

        raw_fcas = [0.0] * len(FCAS_PRICE_COLS)
        if unit_online and qmin - 1e-9 <= load_cleared <= qmax + 1e-9:
            for f_idx, bidtype in enumerate(FCAS_BIDTYPES):
                service_row = period_rows.get(bidtype)
                if not service_row:
                    continue
                cleared = clear_energy_bands(
                    _band_quantities(service_row),
                    _band_prices(service_row),
                    float(price_row[FCAS_PRICE_COLS[f_idx]]),
                )
                maxavail = _as_float(service_row.get("maxavail"), R_F_MAX[f_idx])
                raw_fcas[f_idx] = min(cleared, maxavail, R_F_MAX[f_idx])

        actual_qas = scale_group_to_cap(raw_fcas, F_RAISE, qmax - load_cleared)
        actual_qas = scale_group_to_cap(actual_qas, F_LOWER, load_cleared - qmin)

        cleared_q_load.append(load_cleared)
        cleared_q_off.append(0.0)
        cleared_q_e.append(load_cleared)
        cleared_q_as.append(actual_qas)

        spot_revenue_actual += DT * float(price_row["RRP"]) * lf * load_cleared
        fcas_revenue_actual += DT * sum(float(price_row[col]) * actual_qas[f] for f, col in enumerate(FCAS_PRICE_COLS))
        variable_cost_pwl += pwl_interval_variable_cost(load_cleared, qmax, lf)
        variable_cost_exact += exact_interval_variable_cost(load_cleared, lf)

    startup_cost = 0.0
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


def settle_result_file(result_path: Path, price_rows: list[dict[str, float]]) -> dict[str, object]:
    units = parse_real_bid_file(result_path)
    if not units:
        raise ValueError(f"{result_path.name} 不包含有效的机组投标行，无法结算")

    date_key = extract_date_from_filename(result_path)
    day_prices = get_day_prices(price_rows, date_key)

    unit_rows = {}
    total_spot = 0.0
    total_fcas = 0.0
    total_var_pwl = 0.0
    total_var_exact = 0.0
    total_startup = 0.0

    for uid, unit_period_rows in units.items():
        settled = settle_unit_real(unit_period_rows, day_prices)
        unit_rows[uid] = settled
        total_spot += settled["spot_revenue_actual"]
        total_fcas += settled["fcas_revenue_actual"]
        total_var_pwl += settled["variable_cost_pwl"]
        total_var_exact += settled["variable_cost_exact"]
        total_startup += settled["startup_cost"]

    settled_objective_pwl = total_spot + total_fcas - total_var_pwl - total_startup
    settled_objective_exact = total_spot + total_fcas - total_var_exact - total_startup

    return {
        "date": date_key,
        "result_file": str(result_path),
        "original_objective": settled_objective_pwl,
        "original_profit_from_components": settled_objective_pwl,
        "price_taker_spot_revenue": total_spot,
        "price_taker_fcas_revenue": total_fcas,
        "price_taker_variable_cost_pwl": total_var_pwl,
        "price_taker_variable_cost_exact": total_var_exact,
        "price_taker_startup_cost": total_startup,
        "price_taker_objective_pwl": settled_objective_pwl,
        "price_taker_objective_exact": settled_objective_exact,
        "delta_vs_objective_pwl": 0.0,
        "delta_vs_profit_components_pwl": 0.0,
        "delta_vs_objective_exact": settled_objective_exact - settled_objective_pwl,
        "units": unit_rows,
    }


def build_summary_rows(rows: list[dict[str, object]]) -> list[dict[str, object]]:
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


def write_summary_csv(summary_rows: list[dict[str, object]], output_csv: Path) -> None:
    output_csv.parent.mkdir(parents=True, exist_ok=True)
    with output_csv.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(summary_rows[0].keys()))
        writer.writeheader()
        writer.writerows(summary_rows)


def print_summary_table(summary_rows: list[dict[str, object]]) -> None:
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
                    f"{float(row['original_objective']):>28,.6f}",
                    f"{float(row['price_taker_objective_pwl']):>28,.6f}",
                    f"{float(row['delta_vs_objective_pwl']):>28,.12f}",
                    f"{float(row['delta_vs_profit_components_pwl']):>28,.12f}",
                ]
            )
        )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="按实际价格对真实投标数据做独立的 price-taker 出清。"
    )
    parser.add_argument(
        "--price-csv",
        type=Path,
        default=Path(_workspace.resolve_path('code/data/market_data/ANEM/PRICE/202601forcast.csv')),
        help="包含实际价格的 CSV 文件，RRP 列作为实际现货电价，FCAS 列作为实际辅助服务价格。",
    )
    parser.add_argument(
        "--results",
        type=Path,
        default=Path(_workspace.resolve_path('code/attribution/results/ANEM/thermal/legacy_strategies/results_forcast_real')),
        help="单个真实投标 CSV 文件或结果目录。",
    )
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(_workspace.resolve_path('code/attribution/results/ANEM/thermal/legacy_strategies/results_forcast_real/summary.csv')),
        help="将逐日结算汇总写入 CSV。",
    )
    args = parser.parse_args()

    price_rows = load_price_rows(args.price_csv)
    result_files = discover_result_files(args.results)
    if not result_files:
        raise FileNotFoundError(f"{args.results} 下没有找到真实投标 CSV 结果文件")

    rows = [settle_result_file(path, price_rows) for path in result_files]
    summary = build_summary_rows(rows)
    print_summary_table(summary)

    print("\n=== 汇总检查 ===")
    max_delta_obj_exact = max(abs(float(row["delta_vs_objective_exact"])) for row in summary)
    print(f"天数: {len(summary)}")
    print(f"Exact 口径下 |objective_exact - objective_pwl| 最大值: {max_delta_obj_exact:,.12f}")

    if args.output_csv is not None:
        write_summary_csv(summary, args.output_csv)
        print(f"\n已写出汇总: {args.output_csv}")


if __name__ == "__main__":
    main()
