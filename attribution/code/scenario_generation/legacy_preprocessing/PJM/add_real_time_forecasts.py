#!/usr/bin/env python3
"""
Append synthetic real-time forecast columns to PJM real-time price and PV CSV files.

The generated real-time forecast errors are intentionally milder than the
day-ahead forecast errors in add_day_ahead_forecasts.py.
"""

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
import hashlib
import math
import random
import re
from datetime import date, datetime
Path = _workspace.WorkspacePath


PRICE_ACTUAL_COLUMN = "LBMP ($/MWHr)"
PRICE_FORECAST_COLUMN = "LBMP_realtime_forecast ($/MWHr)"
PV_ACTUAL_COLUMN = "capacity_factor_ac"
PV_FORECAST_COLUMN = "capacity_factor_ac_realtime_forecast"

PRICE_NOISE_STD = 17.0
PRICE_PEAK_NOISE_STD = 27.0
PRICE_SMOOTH_BIAS_AMPLITUDE = 5.5
PRICE_FORECAST_MIN = -1000.0
PRICE_FORECAST_MAX = 2000.0

PV_NOISE_STD = 0.018
PV_CLOUD_NOISE_STD = 0.038
PV_DAYLIGHT_BIAS_AMPLITUDE = 0.012
PV_FORECAST_MAX_CF = 0.88
PV_FORECAST_MAX_UPWARD_ERROR = 0.045
PV_FORECAST_MAX_DOWNWARD_ERROR = 0.060

REGIME_WINDOWS = [
    ("A", date(2025, 6, 1), date(2025, 6, 20)),
    ("A_B", date(2025, 6, 21), date(2025, 6, 24)),
    ("B", date(2025, 6, 25), date(2025, 7, 15)),
    ("B_C", date(2025, 7, 16), date(2025, 7, 19)),
    ("C", date(2025, 7, 20), date(2025, 8, 10)),
    ("C_D", date(2025, 8, 11), date(2025, 8, 15)),
    ("D", date(2025, 8, 16), date(2025, 9, 15)),
    ("D_E", date(2025, 9, 16), date(2025, 9, 19)),
    ("E", date(2025, 9, 20), date(2025, 10, 10)),
    ("E_F", date(2025, 10, 11), date(2025, 10, 15)),
    ("F", date(2025, 10, 16), date(2025, 10, 31)),
]

REGIME_PARAMETERS = {
    "real_time_price": {
        "A": {"bias": -20.0, "vol": 0.72},
        "B": {"bias": 12.0, "vol": 0.90},
        "C": {"bias": -26.0, "vol": 0.82},
        "D": {"bias": 36.0, "vol": 0.98},
        "E": {"bias": -14.0, "vol": 0.78},
        "F": {"bias": 14.0, "vol": 0.68},
    },
    "real_time_pv": {
        "A": {"bias": 0.004, "vol": 0.75},
        "B": {"bias": 0.026, "vol": 0.95},
        "C": {"bias": -0.006, "vol": 0.85},
        "D": {"bias": 0.042, "vol": 1.05},
        "E": {"bias": 0.012, "vol": 0.82},
        "F": {"bias": -0.020, "vol": 0.70},
    },
}


def parse_args() -> argparse.Namespace:
    root = _workspace.WorkspacePath(_workspace.resolve_path('code/data/market_data'))
    parser = argparse.ArgumentParser(
        description="Append synthetic real-time price and PV forecast columns."
    )
    parser.add_argument("--root", type=Path, default=root)
    parser.add_argument(
        "--kind",
        choices=("price", "pv", "all"),
        default="all",
        help="Forecast type to regenerate.",
    )
    return parser.parse_args()


def deterministic_rng(*parts: object) -> random.Random:
    key = "|".join(str(part) for part in parts)
    digest = hashlib.sha256(key.encode("utf-8")).hexdigest()
    return random.Random(int(digest[:16], 16))


def smoothstep(x: float) -> float:
    x = min(max(x, 0.0), 1.0)
    return x * x * (3.0 - 2.0 * x)


def regime_label(day: date) -> str:
    for label, start, end in REGIME_WINDOWS:
        if start <= day <= end:
            return label
    if day < REGIME_WINDOWS[0][1]:
        return "A"
    return "F"


def interpolate_parameters(left: dict[str, float], right: dict[str, float], x: float) -> dict[str, float]:
    weight = smoothstep(x)
    return {
        key: left[key] + (right[key] - left[key]) * weight
        for key in left
    }


def regime_parameters(day: date, series: str) -> dict[str, float]:
    label = regime_label(day)
    parameters = REGIME_PARAMETERS[series]
    if "_" not in label:
        return parameters[label]

    left_label, right_label = label.split("_")
    start = end = day
    for window_label, window_start, window_end in REGIME_WINDOWS:
        if window_label == label:
            start, end = window_start, window_end
            break
    span = max(end.toordinal() - start.toordinal(), 1)
    x = (day.toordinal() - start.toordinal()) / span
    return interpolate_parameters(parameters[left_label], parameters[right_label], x)


def hour_shape(hour: float, center: float, width: float) -> float:
    return math.exp(-((hour - center) ** 2) / (2.0 * width * width))


def price_forecast(actual: float, timestamp: datetime) -> float:
    rng = deterministic_rng("real-time-price", timestamp.isoformat())
    day = timestamp.date()
    hour = timestamp.hour + timestamp.minute / 60.0
    regime = regime_parameters(day, "real_time_price")
    evening_shape = hour_shape(hour, center=18.0, width=2.6)
    morning_shape = hour_shape(hour, center=8.0, width=2.2)
    smooth_bias = PRICE_SMOOTH_BIAS_AMPLITUDE * math.sin(
        2.0 * math.pi * (hour - 7.0) / 24.0
    )
    noise_std = PRICE_NOISE_STD + PRICE_PEAK_NOISE_STD * max(evening_shape, morning_shape)
    intraday_error = 0.35 * smooth_bias + rng.gauss(0.0, noise_std)
    error = regime["bias"] + regime["vol"] * intraday_error
    forecast = actual + error
    return min(max(forecast, PRICE_FORECAST_MIN), PRICE_FORECAST_MAX)


def pv_forecast(actual_cf: float, timestamp: datetime) -> float:
    if actual_cf < 0.005:
        return 0.0

    rng = deterministic_rng("real-time-pv", timestamp.isoformat())
    day = timestamp.date()
    hour = timestamp.hour + timestamp.minute / 60.0
    regime = regime_parameters(day, "real_time_pv")
    daylight_shape = min(max(actual_cf / 0.8, 0.0), 1.0)
    midday_shape = hour_shape(hour, center=13.0, width=2.4)
    smooth_bias = PV_DAYLIGHT_BIAS_AMPLITUDE * daylight_shape * math.sin(
        2.0 * math.pi * (hour - 9.0) / 24.0
    )
    noise = rng.gauss(0.0, PV_NOISE_STD) * daylight_shape
    cloud_noise = rng.gauss(0.0, PV_CLOUD_NOISE_STD) * daylight_shape * midday_shape
    intraday_error = smooth_bias + noise + cloud_noise
    error = regime["bias"] * daylight_shape + regime["vol"] * intraday_error
    lower_bound = max(0.0, actual_cf - PV_FORECAST_MAX_DOWNWARD_ERROR)
    upper_bound = min(PV_FORECAST_MAX_CF, actual_cf + PV_FORECAST_MAX_UPWARD_ERROR)
    return min(max(actual_cf + error, lower_bound), upper_bound)


def parse_price_timestamp(value: str) -> datetime:
    for fmt in ("%m/%d/%Y %H:%M:%S", "%m/%d/%Y %H:%M"):
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            continue
    raise ValueError(f"Unsupported price timestamp: {value}")


def parse_pv_timestamp(value: str) -> datetime:
    value = value.removesuffix("Z")
    return datetime.fromisoformat(value).replace(tzinfo=None)


def date_from_filename(path: Path) -> date:
    match = re.match(r"(\d{8})", path.name)
    if not match:
        raise ValueError(f"Cannot parse date from filename: {path}")
    return datetime.strptime(match.group(1), "%Y%m%d").date()


def append_or_replace_column(
    path: Path,
    target_column: str,
    forecast_column: str,
    timestamp_parser,
    forecast_fn,
) -> None:
    with path.open(newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames is None:
            raise ValueError(f"Missing CSV header: {path}")
        if target_column not in reader.fieldnames:
            raise ValueError(f"Missing column {target_column!r}: {path}")
        rows = list(reader)
        fieldnames = [field for field in reader.fieldnames if field != forecast_column]
        fieldnames.append(forecast_column)

    for row in rows:
        timestamp_key = "Time Stamp" if "Time Stamp" in row else "datetime_utc"
        actual = float(row[target_column])
        timestamp = timestamp_parser(row[timestamp_key])
        row[forecast_column] = f"{forecast_fn(actual, timestamp):.6f}"

    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def iter_target_files(root: Path, kind_filter: str = "all"):
    if kind_filter in ("price", "all"):
        for path in sorted((root / "PJM" / "PRICE").glob("2025*/*realtime*.csv")):
            date_from_filename(path)
            yield "price", path
    if kind_filter in ("pv", "all"):
        for path in sorted((root / "PJM" / "PV").glob("2025*/*.csv")):
            if "_da_" in path.name:
                continue
            date_from_filename(path)
            yield "pv", path


def main() -> int:
    args = parse_args()
    counts = {"price": 0, "pv": 0}
    for kind, path in iter_target_files(args.root, kind_filter=args.kind):
        if kind == "price":
            append_or_replace_column(
                path,
                PRICE_ACTUAL_COLUMN,
                PRICE_FORECAST_COLUMN,
                parse_price_timestamp,
                price_forecast,
            )
        else:
            append_or_replace_column(
                path,
                PV_ACTUAL_COLUMN,
                PV_FORECAST_COLUMN,
                parse_pv_timestamp,
                pv_forecast,
            )
        counts[kind] += 1
        print(f"ok {kind} {path}")
    print(f"price_files={counts['price']} pv_files={counts['pv']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
