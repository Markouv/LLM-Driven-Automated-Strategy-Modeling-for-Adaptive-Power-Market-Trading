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

RETAILOR_TARGETS = {
    "load": {
        "S1": {"mean": 0.337, "std": 1.115},
        "S2": {"mean": -11.495, "std": 21.129},
        "S3": {"mean": 0.928, "std": 1.632},
        "S4": {"mean": -19.642, "std": 30.985},
        "S5": {"mean": 1.578, "std": 2.062},
        "S6": {"mean": 9.992, "std": 1.497},
        "S7": {"mean": -0.805, "std": 1.332},
        "S8": {"mean": -9.438, "std": 24.900},
    },
    "da_price": {
        "S1": {"mean": 6.285, "std": 120.236},
        "S2": {"mean": -2.67, "std": 5.456},
        "S3": {"mean": -42.916, "std": 139.833},
        "S4": {"mean": 2.312, "std": 7.105},
        "S5": {"mean": 27.103, "std": 119.533},
        "S6": {"mean": -4.408, "std": 3.586},
        "S7": {"mean": 7.131, "std": 248.72},
        "S8": {"mean": 3.428, "std": 3.953},
    },
}


def stage_for(day: date) -> str:
    for name, start, end in STAGES:
        if start <= day <= end:
            return name
    raise ValueError(f"date outside stage range: {day}")


def iter_csv_files(folder: str) -> list[Path]:
    return sorted((SHANXI / folder).glob("*/*.csv"))


def parse_datetime(df: pd.DataFrame) -> pd.Series:
    return pd.to_datetime(df["datetime"], format="%Y-%m-%d %H:%M")


def stage_errors(folder: str, actual_col: str, forecast_col: str) -> dict[str, pd.Series]:
    parts: dict[str, list[pd.Series]] = {stage[0]: [] for stage in STAGES}
    for path in iter_csv_files(folder):
        df = _workspace.mapped_call(pd.read_csv, [0], path, encoding="utf-8-sig")
        dt = parse_datetime(df)
        stage = stage_for(dt.dt.date.iloc[0])
        actual = pd.to_numeric(df[actual_col], errors="raise")
        forecast = pd.to_numeric(df[forecast_col], errors="raise")
        parts[stage].append(forecast - actual)
    return {
        stage: pd.concat(values, ignore_index=True) if values else pd.Series(dtype=float)
        for stage, values in parts.items()
    }


def adjust_stage_errors(
    folder: str,
    actual_col: str,
    forecast_col: str,
    target_col: str,
    error_col: str,
    target_name: str,
) -> pd.DataFrame:
    errors_by_stage = stage_errors(folder, actual_col, forecast_col)
    stats = {
        stage: {
            "mean": float(errors.mean()),
            "std": float(errors.std(ddof=1)),
        }
        for stage, errors in errors_by_stage.items()
    }

    result_rows = []
    for path in iter_csv_files(folder):
        df = _workspace.mapped_call(pd.read_csv, [0], path, encoding="utf-8-sig")
        dt = parse_datetime(df)
        stage = stage_for(dt.dt.date.iloc[0])
        actual = pd.to_numeric(df[actual_col], errors="raise")
        forecast = pd.to_numeric(df[forecast_col], errors="raise")
        current_error = forecast - actual

        target = RETAILOR_TARGETS[target_name][stage]
        current = stats[stage]
        if current["std"] > 0:
            factor = target["std"] / current["std"]
            adjusted_error = target["mean"] + (current_error - current["mean"]) * factor
        else:
            adjusted_error = current_error - current["mean"] + target["mean"]

        adjusted_forecast = np.maximum(actual + adjusted_error, 0)
        df[target_col] = adjusted_forecast.round(6)
        df[error_col] = (adjusted_forecast - actual).round(6)

        if target_name == "load" and "load_error_pct" in df.columns:
            df[f"{target_name}_error_pct"] = ((adjusted_forecast - actual) / actual).round(8)

        df.to_csv(path, index=False, encoding="utf-8-sig")

        result_rows.append(
            {
                "stage": stage,
                "path": str(path.relative_to(SHANXI)),
                "target_col": target_col,
                "mean_error": float((adjusted_forecast - actual).mean()),
                "std_error": float((adjusted_forecast - actual).std(ddof=1)),
            }
        )

    return pd.DataFrame(result_rows)


def main() -> None:
    load_stats = adjust_stage_errors(
        folder="load",
        actual_col="load(MW)",
        forecast_col="forecast_load(MW)",
        target_col="retailor_forecast_load(MW)",
        error_col="retailor_load_error",
        target_name="load",
    )
    rt_stats = adjust_stage_errors(
        folder="price",
        actual_col="da_price",
        forecast_col="forecast_da_price",
        target_col="retailor_forecast_da_price",
        error_col="retailor_da_error",
        target_name="da_price",
    )

    summary = pd.concat([load_stats, rt_stats], ignore_index=True)
    summary.to_csv(SHANXI / "retailor_forecast_error_stats.csv", index=False, encoding="utf-8-sig")
    print("Wrote retailor forecast columns to load and price files.")
    print(f"retailor forecast entries: {len(summary)}")


if __name__ == "__main__":
    main()
