#!/usr/bin/env python3
"""
Append synthetic day-ahead forecast columns to PJM price and PV CSV files.

Range: 2025-06-01 through 2025-10-31.

The forecast errors use smooth temporal transition weights:
- price starts slightly inaccurate and transitions into a stronger shift.
- PV also starts slightly inaccurate, peaks in July, then remains moderately
  inaccurate.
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


START_DATE = date(2025, 6, 1)
END_DATE = date(2025, 10, 31)
PRICE_ACTUAL_COLUMN = "LBMP ($/MWHr)"
PRICE_FORECAST_COLUMN = "LBMP_forecast ($/MWHr)"
PV_ACTUAL_COLUMN = "capacity_factor_ac"
PV_FORECAST_COLUMN = "capacity_factor_ac_forecast"

PRICE_BASE_NOISE_STD = 8.5
PRICE_SHIFT_BASE_BIAS = 14.0
PRICE_SHIFT_PEAK_BIAS = 18.0
PRICE_SHIFT_NOISE_STD = 35.5
PRICE_SHIFT_PEAK_NOISE_MULTIPLIER = 3.5
PRICE_SHIFT_SWING_AMPLITUDE = 36.0
PRICE_MIN_SHIFT_WEIGHT = 0.25
PRICE_END_SHIFT_WEIGHT = 0.40

PV_BASE_NOISE_STD = 0.034
PV_SHIFT_DAYLIGHT_BIAS = 0.075
PV_SHIFT_AFTERNOON_BIAS = 0.13
PV_SHIFT_CLOUD_NOISE_STD = 0.135
PV_FORECAST_MAX_CF = 0.88
PV_FORECAST_MAX_UPWARD_ERROR = 0.18
PV_MIN_SHIFT_WEIGHT = 0.25
PV_END_SHIFT_WEIGHT = 0.35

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
    "day_ahead_price": {
        "A": {"bias": -45.0, "vol": 0.55},
        "B": {"bias": 30.0, "vol": 0.78},
        "C": {"bias": -58.0, "vol": 0.92},
        "D": {"bias": 82.0, "vol": 1.18},
        "E": {"bias": -25.0, "vol": 0.75},
        "F": {"bias": 38.0, "vol": 0.62},
    },
    "day_ahead_pv": {
        "A": {"bias": 0.015, "vol": 0.60},
        "B": {"bias": 0.090, "vol": 0.95},
        "C": {"bias": -0.020, "vol": 0.85},
        "D": {"bias": 0.140, "vol": 1.15},
        "E": {"bias": 0.035, "vol": 0.70},
        "F": {"bias": -0.060, "vol": 0.55},
    },
}


def parse_args() -> argparse.Namespace:
    root = _workspace.WorkspacePath(_workspace.resolve_path('code/data/market_data'))
    parser = argparse.ArgumentParser(
        description="Append synthetic day-ahead price and PV forecast columns."
    )
    parser.add_argument("--root", type=Path, default=root)
    parser.add_argument(
        "--kind",
        choices=("price", "pv", "all"),
        default="all",
        help="Forecast type to regenerate.",
    )
    return parser.parse_args()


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


def smooth_window(day: date, start: date, full_start: date, full_end: date, end: date) -> float:
    ordinal = day.toordinal()
    if ordinal < start.toordinal() or ordinal > end.toordinal():
        return 0.0
    if ordinal < full_start.toordinal():
        span = max(full_start.toordinal() - start.toordinal(), 1)
        return smoothstep((ordinal - start.toordinal()) / span)
    if ordinal <= full_end.toordinal():
        return 1.0
    span = max(end.toordinal() - full_end.toordinal(), 1)
    return smoothstep((end.toordinal() - ordinal) / span)


def price_shift_weight(day: date) -> float:
    enter_start = date(2025, 7, 21)
    full_start = date(2025, 8, 21)
    full_end = date(2025, 9, 15)
    end = date(2025, 10, 31)

    if day < enter_start:
        return PRICE_MIN_SHIFT_WEIGHT
    if day < full_start:
        span = max(full_start.toordinal() - enter_start.toordinal(), 1)
        x = (day.toordinal() - enter_start.toordinal()) / span
        return PRICE_MIN_SHIFT_WEIGHT + (1.0 - PRICE_MIN_SHIFT_WEIGHT) * smoothstep(x)
    if day <= full_end:
        return 1.0
    if day <= end:
        span = max(end.toordinal() - full_end.toordinal(), 1)
        x = (day.toordinal() - full_end.toordinal()) / span
        return 1.0 - (1.0 - PRICE_END_SHIFT_WEIGHT) * smoothstep(x)
    return PRICE_END_SHIFT_WEIGHT


def pv_shift_weight(day: date) -> float:
    enter_start = date(2025, 6, 21)
    full_start = date(2025, 7, 1)
    full_end = date(2025, 7, 20)
    end = date(2025, 8, 20)

    if day < enter_start:
        return PV_MIN_SHIFT_WEIGHT
    if day < full_start:
        span = max(full_start.toordinal() - enter_start.toordinal(), 1)
        x = (day.toordinal() - enter_start.toordinal()) / span
        return PV_MIN_SHIFT_WEIGHT + (1.0 - PV_MIN_SHIFT_WEIGHT) * smoothstep(x)
    if day <= full_end:
        return 1.0
    if day <= end:
        span = max(end.toordinal() - full_end.toordinal(), 1)
        x = (day.toordinal() - full_end.toordinal()) / span
        return 1.0 - (1.0 - PV_END_SHIFT_WEIGHT) * smoothstep(x)
    return PV_END_SHIFT_WEIGHT


def deterministic_rng(*parts: object) -> random.Random:
    key = "|".join(str(part) for part in parts)
    digest = hashlib.sha256(key.encode("utf-8")).hexdigest()
    return random.Random(int(digest[:16], 16))


def hour_shape(hour: float, center: float, width: float) -> float:
    return math.exp(-((hour - center) ** 2) / (2.0 * width * width))


def price_forecast(actual: float, timestamp: datetime) -> float:
    rng = deterministic_rng("price", timestamp.isoformat())
    day = timestamp.date()
    hour = timestamp.hour + timestamp.minute / 60.0
    regime = regime_parameters(day, "day_ahead_price")
    base_noise = rng.gauss(0.0, PRICE_BASE_NOISE_STD)
    peak_shape = hour_shape(hour, center=18.5, width=2.0)
    shift_bias = PRICE_SHIFT_BASE_BIAS + PRICE_SHIFT_PEAK_BIAS * peak_shape
    swing = PRICE_SHIFT_SWING_AMPLITUDE * math.sin(2.0 * math.pi * (hour - 11.0) / 24.0)
    heavy_tail = rng.gauss(0.0, PRICE_SHIFT_NOISE_STD) * (
        1.0 + PRICE_SHIFT_PEAK_NOISE_MULTIPLIER * peak_shape
    )
    intraday_error = base_noise + shift_bias + swing + heavy_tail
    error = regime["bias"] + regime["vol"] * intraday_error
    return actual + error


def pv_forecast(actual_cf: float, timestamp: datetime) -> float:
    if actual_cf < 0.005:
        return 0.0

    rng = deterministic_rng("pv", timestamp.isoformat())
    day = timestamp.date()
    hour = timestamp.hour + timestamp.minute / 60.0
    regime = regime_parameters(day, "day_ahead_pv")
    daylight_shape = min(max(actual_cf / 0.8, 0.0), 1.0)
    afternoon_shape = hour_shape(hour, center=14.0, width=1.8)
    base_noise = rng.gauss(0.0, PV_BASE_NOISE_STD) * daylight_shape
    shift_bias = (
        PV_SHIFT_DAYLIGHT_BIAS * daylight_shape
        + PV_SHIFT_AFTERNOON_BIAS * afternoon_shape
    )
    cloud_noise = rng.gauss(0.0, PV_SHIFT_CLOUD_NOISE_STD) * daylight_shape
    error = regime["bias"] * daylight_shape + regime["vol"] * (
        base_noise + shift_bias + cloud_noise
    )
    forecast = actual_cf + error
    upper_bound = min(PV_FORECAST_MAX_CF, actual_cf + PV_FORECAST_MAX_UPWARD_ERROR)
    return min(max(forecast, 0.0), upper_bound)


def parse_price_timestamp(value: str) -> datetime:
    return datetime.strptime(value, "%m/%d/%Y %H:%M")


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
        for path in sorted((root / "PJM" / "PRICE").glob("2025*/*damlbmp*.csv")):
            day = date_from_filename(path)
            if START_DATE <= day <= END_DATE:
                yield "price", path
    if kind_filter in ("pv", "all"):
        for path in sorted((root / "PJM" / "PV").glob("2025*/*_da_*.csv")):
            day = date_from_filename(path)
            if START_DATE <= day <= END_DATE:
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
