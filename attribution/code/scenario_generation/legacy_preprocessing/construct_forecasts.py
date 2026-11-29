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


from dataclasses import dataclass
from datetime import date
Path = _workspace.WorkspacePath
from typing import Callable

import numpy as np
import pandas as pd


BASE = _workspace.WorkspacePath(_workspace.resolve_path('code/data/market_data'))
SHANXI = BASE / "SHANXI"
RNG = np.random.default_rng(20260611)


@dataclass(frozen=True)
class Stage:
    name: str
    start: date
    end: date
    load_level: str
    mid_level: str
    da_level: str


STAGES = [
    Stage("S1", date(2024, 7, 7), date(2024, 7, 21), "very_good", "very_good", "very_good"),
    Stage("S2", date(2024, 7, 22), date(2024, 9, 5), "degrading", "good", "good"),
    Stage("S3", date(2024, 9, 6), date(2024, 10, 20), "bad", "fair", "good"),
    Stage("S4", date(2024, 10, 21), date(2024, 12, 4), "very_bad", "bad", "fair"),
    Stage("S5", date(2024, 12, 5), date(2025, 1, 18), "recovering", "very_bad", "good"),
    Stage("S6", date(2025, 1, 19), date(2025, 3, 4), "good", "bad", "bad"),
    Stage("S7", date(2025, 3, 5), date(2025, 5, 9), "very_good", "fair", "very_bad"),
    Stage("S8", date(2025, 5, 10), date(2025, 7, 9), "recover_to_good", "recover_to_good", "recover_to_good"),
]


STAGE_ERROR_PARAMS = {
    "load": {
        "S1": {"bias": 0.003, "sigma": 0.006},
        "S2": {"bias": -0.045, "sigma": 0.11333333333333333},
        "S3": {"bias": 0.006, "sigma": 0.008666666666666666},
        "S4": {"bias": -0.085, "sigma": 0.140},
        "S5": {"bias": 0.010, "sigma": 0.011666666666666667},
        "S6": {"bias": 0.055, "sigma": 0.007333333333333333},
        "S7": {"bias": -0.004, "sigma": 0.007333333333333333},
        "S8": {"bias": -0.035, "sigma": 0.135},
    },
    "mid_price": {
        "S1": {"bias": -0.8, "sigma": 0.30},
        "S2": {"bias": 1.5, "sigma": 0.55},
        "S3": {"bias": -1.2, "sigma": 0.80},
        "S4": {"bias": 2.2, "sigma": 1.30},
        "S5": {"bias": -2.3, "sigma": 2.80},
        "S6": {"bias": 2.6, "sigma": 1.50},
        "S7": {"bias": -2.0, "sigma": 0.70},
        "S8": {"bias": 1.0, "sigma": 1.20},
    },
    "da": {
        "S1": {"bias": 18.0, "sigma": 120.0},
        "S2": {"bias": -2.0, "sigma": 5.5},
        "S3": {"bias": -24.0, "sigma": 150.0},
        "S4": {"bias": 3.0, "sigma": 7.0},
        "S5": {"bias": 30.0, "sigma": 135.0},
        "S6": {"bias": -5.0, "sigma": 3.5},
        "S7": {"bias": -38.0, "sigma": 230.0},
        "S8": {"bias": 4.0, "sigma": 4.0},
    },
}


def stage_for(day: date) -> Stage:
    for stage in STAGES:
        if stage.start <= day <= stage.end:
            return stage
    raise ValueError(f"Date outside stage range: {day}")


def recovery_factor(day: date, stage: Stage) -> float:
    span = (stage.end - stage.start).days
    if span <= 0:
        return 0.0
    return (day - stage.start).days / span


def parse_datetime(df: pd.DataFrame) -> pd.Series:
    return pd.to_datetime(df["datetime"], format="%Y-%m-%d %H:%M")


def hour_effect(hours: pd.Series) -> np.ndarray:
    h = hours.to_numpy()
    effect = np.zeros(len(h), dtype=float)
    effect += np.where((h >= 18) & (h <= 21), 1.0, 0.0)
    effect += np.where((h >= 7) & (h <= 10), 0.45, 0.0)
    effect += np.where((h >= 11) & (h <= 15), 0.25, 0.0)
    effect += np.where((h >= 0) & (h <= 6), -0.25, 0.0)
    return effect


def centered_level(values: pd.Series) -> np.ndarray:
    arr = values.to_numpy(dtype=float)
    spread = np.nanpercentile(arr, 90) - np.nanpercentile(arr, 10)
    if spread == 0:
        return np.zeros_like(arr)
    return np.clip((arr - np.nanmedian(arr)) / spread, -1.5, 1.5)


def generate_error(
    actual: pd.Series,
    datetimes: pd.Series,
    stage: Stage,
    level: str,
    variable: str,
) -> np.ndarray:
    hours = datetimes.dt.hour
    params = STAGE_ERROR_PARAMS[variable][stage.name]
    sigma = params["sigma"]
    bias = params["bias"]
    h_effect = hour_effect(hours)
    level_effect = centered_level(actual)
    noise = RNG.normal(0, sigma, len(actual))

    if variable == "load":
        err = bias + noise
        err += np.where(h_effect > 0, -0.20 * sigma * h_effect, 0.05 * sigma * h_effect)
        err += -0.18 * sigma * np.maximum(level_effect, 0)
        if level == "very_bad":
            err += RNG.standard_t(df=3, size=len(actual)) * sigma * 0.45
        return err

    err = bias + noise
    err += np.where(h_effect > 0, -0.35 * sigma * h_effect, 0.08 * sigma * h_effect)
    err += -0.25 * sigma * np.maximum(level_effect, 0)
    if level == "very_bad":
        err += RNG.standard_t(df=3, size=len(actual)) * sigma * 0.65
    return err


def iter_csv_files(folder: str) -> list[Path]:
    return sorted((SHANXI / folder).glob("*/*.csv"))


def process_folder(
    folder: str,
    value_col: str,
    forecast_col: str,
    error_col: str,
    stage_level: Callable[[Stage], str],
    variable: str,
    multiplicative: bool,
) -> pd.DataFrame:
    stats_rows = []
    for path in iter_csv_files(folder):
        df = _workspace.mapped_call(pd.read_csv, [0], path, encoding="utf-8-sig")
        dt = parse_datetime(df)
        day = dt.dt.date.iloc[0]
        stage = stage_for(day)
        level = stage_level(stage)
        actual = pd.to_numeric(df[value_col], errors="raise")
        error = generate_error(actual, dt, stage, level, variable)

        if multiplicative:
            forecast = actual * (1 + error)
            abs_error = forecast - actual
            df[forecast_col] = forecast.round(6)
            df[error_col] = abs_error.round(6)
            df[f"{error_col}_pct"] = error.round(8)
            stat_error = abs_error
        else:
            forecast = np.maximum(actual + error, 0)
            abs_error = forecast - actual
            df[forecast_col] = forecast.round(6)
            df[error_col] = abs_error.round(6)
            stat_error = abs_error

        df.to_csv(path, index=False, encoding="utf-8-sig")
        stats_rows.append(
            {
                "stage": stage.name,
                "stage_start": stage.start.isoformat(),
                "stage_end": stage.end.isoformat(),
                "variable": variable,
                "level": level,
                "date": day.isoformat(),
                "mean_error": float(pd.Series(stat_error).mean()),
                "std_error": float(pd.Series(stat_error).std(ddof=1)),
                "mean_actual": float(actual.mean()),
                "mean_forecast": float(pd.Series(forecast).mean()),
            }
        )
    return pd.DataFrame(stats_rows)


def process_price_folder() -> pd.DataFrame:
    stats_rows = []
    for path in iter_csv_files("price"):
        df = _workspace.mapped_call(pd.read_csv, [0], path, encoding="utf-8-sig")
        dt = parse_datetime(df)
        day = dt.dt.date.iloc[0]
        stage = stage_for(day)
        level = stage.da_level
        price_specs = [
            ("da_price", "forecast_da_price", "da_error", "da_price"),
            ("rt_price", "forecast_rt_price", "rt_error", "rt_price"),
        ]
        file_stats = []
        for value_col, forecast_col, error_col, variable_name in price_specs:
            actual = pd.to_numeric(df[value_col], errors="raise")
            error = generate_error(actual, dt, stage, level, "da")
            forecast = np.maximum(actual + error, 0)
            abs_error = forecast - actual

            df[forecast_col] = forecast.round(6)
            df[error_col] = abs_error.round(6)
            file_stats.append(
                {
                    "stage": stage.name,
                    "stage_start": stage.start.isoformat(),
                    "stage_end": stage.end.isoformat(),
                    "variable": variable_name,
                    "level": level,
                    "date": day.isoformat(),
                    "mean_error": float(pd.Series(abs_error).mean()),
                    "std_error": float(pd.Series(abs_error).std(ddof=1)),
                    "mean_actual": float(actual.mean()),
                    "mean_forecast": float(pd.Series(forecast).mean()),
                }
            )
        df.to_csv(path, index=False, encoding="utf-8-sig")
        stats_rows.extend(file_stats)
    return pd.DataFrame(stats_rows)


def summarize(day_stats: pd.DataFrame) -> pd.DataFrame:
    grouped = (
        day_stats.groupby(["stage", "stage_start", "stage_end", "variable", "level"], as_index=False)
        .agg(
            days=("date", "nunique"),
            mean_error=("mean_error", "mean"),
            std_error=("std_error", "mean"),
            mean_actual=("mean_actual", "mean"),
            mean_forecast=("mean_forecast", "mean"),
        )
        .sort_values(["variable", "stage"])
    )
    return grouped


def main() -> None:
    load_stats = process_folder(
        folder="load",
        value_col="load(MW)",
        forecast_col="forecast_load(MW)",
        error_col="load_error",
        stage_level=lambda s: s.load_level,
        variable="load",
        multiplicative=True,
    )
    mid_stats = process_folder(
        folder="zhongchangqi",
        value_col="price",
        forecast_col="forecast_price",
        error_col="error",
        stage_level=lambda s: s.mid_level,
        variable="mid_price",
        multiplicative=False,
    )
    da_stats = process_price_folder()

    day_stats = pd.concat([load_stats, mid_stats, da_stats], ignore_index=True)
    summary = summarize(day_stats)
    day_stats.to_csv(SHANXI / "forecast_error_stats_by_day.csv", index=False, encoding="utf-8-sig")
    summary.to_csv(SHANXI / "forecast_error_stats.csv", index=False, encoding="utf-8-sig")
    print(f"updated load files: {len(iter_csv_files('load'))}")
    print(f"updated zhongchangqi files: {len(iter_csv_files('zhongchangqi'))}")
    print(f"updated price files: {len(iter_csv_files('price'))}")
    print(f"summary rows: {len(summary)}")
    print(SHANXI / "forecast_error_stats.csv")


if __name__ == "__main__":
    main()
