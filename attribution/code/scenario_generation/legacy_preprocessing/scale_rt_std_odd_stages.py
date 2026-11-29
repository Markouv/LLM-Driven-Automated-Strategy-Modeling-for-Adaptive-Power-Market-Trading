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

TARGET_STAGES = {"S1", "S3", "S5", "S7"}


def stage_for(day: date) -> str:
    for name, start, end in STAGES:
        if start <= day <= end:
            return name
    raise ValueError(f"date outside configured range: {day}")


def iter_price_files() -> list[Path]:
    return sorted((SHANXI / "price").glob("*/*.csv"))


def collect_rt_errors() -> dict[str, pd.Series]:
    parts: dict[str, list[pd.Series]] = {name: [] for name, _, _ in STAGES}
    for path in iter_price_files():
        df = _workspace.mapped_call(pd.read_csv, [0], path, encoding="utf-8-sig")
        dt = pd.to_datetime(df["datetime"], format="%Y-%m-%d %H:%M")
        stage = stage_for(dt.dt.date.iloc[0])
        actual = pd.to_numeric(df["rt_price"], errors="raise")
        forecast = pd.to_numeric(df["forecast_rt_price"], errors="raise")
        parts[stage].append(forecast - actual)
    return {stage: pd.concat(values, ignore_index=True) for stage, values in parts.items()}


def scale_target_stages() -> None:
    errors_by_stage = collect_rt_errors()
    means = {stage: float(errors.mean()) for stage, errors in errors_by_stage.items()}

    for path in iter_price_files():
        df = _workspace.mapped_call(pd.read_csv, [0], path, encoding="utf-8-sig")
        dt = pd.to_datetime(df["datetime"], format="%Y-%m-%d %H:%M")
        stage = stage_for(dt.dt.date.iloc[0])
        if stage not in TARGET_STAGES:
            continue

        actual = pd.to_numeric(df["rt_price"], errors="raise")
        error = pd.to_numeric(df["forecast_rt_price"], errors="raise") - actual
        adjusted_error = means[stage] + (error - means[stage]) * 2.0

        df["forecast_rt_price"] = (actual + adjusted_error).round(6)
        df["rt_error"] = adjusted_error.round(6)
        df.to_csv(path, index=False, encoding="utf-8-sig")


def summarize() -> pd.DataFrame:
    rows = []
    errors_by_stage = collect_rt_errors()
    for stage, start, end in STAGES:
        errors = errors_by_stage[stage]
        rows.append(
            {
                "stage": stage,
                "period": f"{start.isoformat()}~{end.isoformat()}",
                "rt_mean": round(float(errors.mean()), 3),
                "rt_std": round(float(errors.std(ddof=1)), 3),
            }
        )
    return pd.DataFrame(rows)


def main() -> None:
    scale_target_stages()
    stats = summarize()
    stats.to_csv(SHANXI / "forecast_rt_price_stats_current.csv", index=False, encoding="utf-8-sig")
    print(stats.to_string(index=False))


if __name__ == "__main__":
    main()
