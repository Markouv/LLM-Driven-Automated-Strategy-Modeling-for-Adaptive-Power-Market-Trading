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


from datetime import date
Path = _workspace.WorkspacePath

import numpy as np
import pandas as pd


BASE = _workspace.WorkspacePath(_workspace.resolve_path('code/data/market_data'))
SHANXI = BASE / "SHANXI"

STAGES = [
    ("S1", date(2024, 7, 7), date(2024, 7, 21)),
    ("S2", date(2024, 7, 22), date(2024, 9, 5)),
    ("S3", date(2024, 9, 6), date(2024, 10, 20)),
    ("S4", date(2024, 10, 21), date(2024, 12, 4)),
    ("S5", date(2024, 12, 5), date(2025, 1, 18)),
    ("S6", date(2025, 1, 19), date(2025, 3, 4)),
    ("S7", date(2025, 3, 5), date(2025, 5, 9)),
    ("S8", date(2025, 5, 10), date(2025, 7, 9)),
]

ODD_RT_STAGES = {"S1", "S3", "S5", "S7"}
RT_TARGET_STD = {
    "S1": 55.412 / 2.0,
    "S3": 61.075 / 2.0,
    "S5": 56.284 / 2.0,
    "S7": 62.756 / 2.0,
}


def stage_for(day: date) -> str:
    for name, start, end in STAGES:
        if start <= day <= end:
            return name
    raise ValueError(f"date outside configured range: {day}")


def iter_csv_files(folder: str) -> list[Path]:
    return sorted((SHANXI / folder).glob("*/*.csv"))


def read_daily_error(path: Path, actual_col: str, forecast_col: str) -> tuple[str, pd.Series]:
    df = _workspace.mapped_call(pd.read_csv, [0], path, encoding="utf-8-sig")
    dt = pd.to_datetime(df["datetime"], format="%Y-%m-%d %H:%M")
    stage = stage_for(dt.dt.date.iloc[0])
    actual = pd.to_numeric(df[actual_col], errors="raise")
    forecast = pd.to_numeric(df[forecast_col], errors="raise")
    return stage, forecast - actual


def stage_errors(folder: str, actual_col: str, forecast_col: str) -> dict[str, pd.Series]:
    parts: dict[str, list[pd.Series]] = {stage[0]: [] for stage in STAGES}
    for path in iter_csv_files(folder):
        stage, error = read_daily_error(path, actual_col, forecast_col)
        parts[stage].append(error)
    return {
        stage: pd.concat(values, ignore_index=True) if values else pd.Series(dtype=float)
        for stage, values in parts.items()
    }


def adjust_load_mean() -> None:
    errors_by_stage = stage_errors("load", "load(MW)", "forecast_load(MW)")
    means = {stage: float(errors.mean()) for stage, errors in errors_by_stage.items()}
    max_abs_mean = max(abs(value) for value in means.values())
    mean_scale = min(1.0, 5.0 / max_abs_mean) if max_abs_mean else 1.0
    target_means = {stage: mean * mean_scale for stage, mean in means.items()}

    for path in iter_csv_files("load"):
        df = _workspace.mapped_call(pd.read_csv, [0], path, encoding="utf-8-sig")
        dt = pd.to_datetime(df["datetime"], format="%Y-%m-%d %H:%M")
        stage = stage_for(dt.dt.date.iloc[0])
        actual = pd.to_numeric(df["load(MW)"], errors="raise")
        error = pd.to_numeric(df["forecast_load(MW)"], errors="raise") - actual
        adjusted_error = error - means[stage] + target_means[stage]
        adjusted_forecast = np.minimum(actual + adjusted_error, 300.0)

        # If clipping moved the stage mean, correct the non-clipped points once.
        clipped = adjusted_forecast >= 300.0 - 1e-9
        post_error = adjusted_forecast - actual
        drift = target_means[stage] - float(post_error.mean())
        if abs(drift) > 1e-9 and (~clipped).any():
            post_error.loc[~clipped] = post_error.loc[~clipped] + drift / float((~clipped).mean())
            adjusted_forecast = np.minimum(actual + post_error, 300.0)
            post_error = adjusted_forecast - actual

        df["forecast_load(MW)"] = adjusted_forecast.round(6)
        df["load_error"] = post_error.round(6)
        if "load_error_pct" in df.columns:
            df["load_error_pct"] = (post_error / actual).round(8)
        df.to_csv(path, index=False, encoding="utf-8-sig")


def adjust_rt_odd_stage_std() -> None:
    errors_by_stage = stage_errors("price", "rt_price", "forecast_rt_price")
    stats = {
        stage: {
            "mean": float(errors.mean()),
            "std": float(errors.std(ddof=1)),
            "factor": RT_TARGET_STD[stage] / float(errors.std(ddof=1)),
        }
        for stage, errors in errors_by_stage.items()
        if stage in ODD_RT_STAGES and float(errors.std(ddof=1)) > 0
    }

    for path in iter_csv_files("price"):
        df = _workspace.mapped_call(pd.read_csv, [0], path, encoding="utf-8-sig")
        dt = pd.to_datetime(df["datetime"], format="%Y-%m-%d %H:%M")
        stage = stage_for(dt.dt.date.iloc[0])
        if stage not in ODD_RT_STAGES:
            continue

        actual = pd.to_numeric(df["rt_price"], errors="raise")
        error = pd.to_numeric(df["forecast_rt_price"], errors="raise") - actual
        mean = stats[stage]["mean"]
        adjusted_error = mean + (error - mean) * stats[stage]["factor"]
        adjusted_forecast = actual + adjusted_error

        df["forecast_rt_price"] = adjusted_forecast.round(6)
        df["rt_error"] = adjusted_error.round(6)
        df.to_csv(path, index=False, encoding="utf-8-sig")


def summarize() -> pd.DataFrame:
    rows = []
    specs = [
        ("load", "load(MW)", "forecast_load(MW)", "load"),
        ("price", "rt_price", "forecast_rt_price", "rt"),
    ]
    for folder, actual_col, forecast_col, label in specs:
        errors_by_stage = stage_errors(folder, actual_col, forecast_col)
        for stage, start, end in STAGES:
            errors = errors_by_stage[stage]
            rows.append(
                {
                    "stage": stage,
                    "period": f"{start.isoformat()}~{end.isoformat()}",
                    "var": label,
                    "mean": round(float(errors.mean()), 3),
                    "std": round(float(errors.std(ddof=1)), 3),
                }
            )
    return pd.DataFrame(rows)


def main() -> None:
    adjust_load_mean()
    adjust_rt_odd_stage_std()
    stats = summarize()
    stats.to_csv(SHANXI / "load_rt_error_adjusted_stats.csv", index=False, encoding="utf-8-sig")
    pivot = (
        stats.pivot(index=["stage", "period"], columns="var", values=["mean", "std"])
        .sort_index()
        .reset_index()
    )
    pivot.columns = [
        "stage",
        "period",
        "load_mean",
        "rt_mean",
        "load_std",
        "rt_std",
    ]
    pivot = pivot[["stage", "period", "load_mean", "load_std", "rt_mean", "rt_std"]]
    pivot.to_csv(SHANXI / "forecast_rt_load_stats_current.csv", index=False, encoding="utf-8-sig")
    print(pivot.to_string(index=False))


if __name__ == "__main__":
    main()
