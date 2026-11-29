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
LOWER_LOAD = 90.0
UPPER_LOAD = 300.0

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

S6_START = date(2025, 1, 19)
S6_END = date(2025, 3, 4)


def stage_for(day: date) -> str:
    for name, start, end in STAGES:
        if start <= day <= end:
            return name
    raise ValueError(f"date outside configured range: {day}")


def iter_files(folder: str) -> list[Path]:
    return sorted((SHANXI / folder).glob("*/*.csv"))


def collect_s6_errors() -> pd.Series:
    parts = []
    for path in iter_files("load"):
        df = _workspace.mapped_call(pd.read_csv, [0], path, encoding="utf-8-sig")
        day = pd.to_datetime(df["datetime"], format="%Y-%m-%d %H:%M").dt.date.iloc[0]
        if S6_START <= day <= S6_END:
            actual = pd.to_numeric(df["load(MW)"], errors="raise")
            forecast = pd.to_numeric(df["forecast_load(MW)"], errors="raise")
            parts.append(forecast - actual)
    return pd.concat(parts, ignore_index=True)


def scale_s6() -> pd.DataFrame:
    old_errors = collect_s6_errors()
    old_mean = float(old_errors.mean())
    old_std = float(old_errors.std(ddof=1))

    for path in iter_files("load"):
        df = _workspace.mapped_call(pd.read_csv, [0], path, encoding="utf-8-sig")
        day = pd.to_datetime(df["datetime"], format="%Y-%m-%d %H:%M").dt.date.iloc[0]
        if not (S6_START <= day <= S6_END):
            continue

        actual = pd.to_numeric(df["load(MW)"], errors="raise")
        error = pd.to_numeric(df["forecast_load(MW)"], errors="raise") - actual
        adjusted_error = old_mean + (error - old_mean) * 4.0
        forecast = (actual + adjusted_error).clip(lower=LOWER_LOAD, upper=UPPER_LOAD)
        final_error = forecast - actual

        df["forecast_load(MW)"] = forecast.round(6)
        df["load_error"] = final_error.round(6)
        if "load_error_pct" in df.columns:
            df["load_error_pct"] = (final_error / actual).round(8)
        df.to_csv(path, index=False, encoding="utf-8-sig")

    new_errors = collect_s6_errors()
    return pd.DataFrame(
        [
            {
                "S": "S6",
                "old_mu": round(old_mean, 3),
                "old_sd": round(old_std, 3),
                "new_mu": round(float(new_errors.mean()), 3),
                "new_sd": round(float(new_errors.std(ddof=1)), 3),
            }
        ]
    )


def load_folder(folder: str) -> pd.DataFrame:
    data = pd.concat([_workspace.mapped_call(pd.read_csv, [0], path, encoding="utf-8-sig") for path in iter_files(folder)], ignore_index=True)
    data["date"] = pd.to_datetime(data["datetime"], format="%Y-%m-%d %H:%M").dt.date
    data["stage"] = data["date"].map(stage_for)
    return data


def summarize_three() -> pd.DataFrame:
    price = load_folder("price")
    load = load_folder("load")
    price["cda_err"] = pd.to_numeric(price["changed_forecast_da_price"], errors="raise") - pd.to_numeric(
        price["da_price"], errors="raise"
    )
    price["rt_err"] = pd.to_numeric(price["forecast_rt_price"], errors="raise") - pd.to_numeric(
        price["rt_price"], errors="raise"
    )
    load["load_err"] = pd.to_numeric(load["forecast_load(MW)"], errors="raise") - pd.to_numeric(
        load["load(MW)"], errors="raise"
    )

    rows = []
    for stage, start, end in STAGES:
        price_mask = price["stage"] == stage
        load_mask = load["stage"] == stage
        rows.append(
            {
                "S": stage,
                "period": f"{start.isoformat()}~{end.isoformat()}",
                "cda_mu": round(float(price.loc[price_mask, "cda_err"].mean()), 3),
                "cda_sd": round(float(price.loc[price_mask, "cda_err"].std(ddof=1)), 3),
                "rt_mu": round(float(price.loc[price_mask, "rt_err"].mean()), 3),
                "rt_sd": round(float(price.loc[price_mask, "rt_err"].std(ddof=1)), 3),
                "load_mu": round(float(load.loc[load_mask, "load_err"].mean()), 3),
                "load_sd": round(float(load.loc[load_mask, "load_err"].std(ddof=1)), 3),
            }
        )
    return pd.DataFrame(rows)


def bounds_check() -> pd.DataFrame:
    load = load_folder("load")
    forecast = pd.to_numeric(load["forecast_load(MW)"], errors="raise")
    return pd.DataFrame(
        [
            {
                "rows": len(load),
                "min_forecast_load": round(float(forecast.min()), 6),
                "max_forecast_load": round(float(forecast.max()), 6),
                "below_90": int((forecast < LOWER_LOAD).sum()),
                "above_300": int((forecast > UPPER_LOAD).sum()),
            }
        ]
    )


def main() -> None:
    report = scale_s6()
    stats = summarize_three()
    bounds = bounds_check()
    report.to_csv(SHANXI / "load_s6_std_x4_report.csv", index=False, encoding="utf-8-sig")
    stats.to_csv(SHANXI / "current_three_forecast_error_stats.csv", index=False, encoding="utf-8-sig")
    bounds.to_csv(SHANXI / "forecast_load_bounds_check.csv", index=False, encoding="utf-8-sig")
    print(report.to_string(index=False))
    print(bounds.to_string(index=False))
    print(stats.to_string(index=False))


if __name__ == "__main__":
    main()
