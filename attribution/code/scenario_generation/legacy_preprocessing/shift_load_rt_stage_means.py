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

LOAD_MEAN_SHIFT = {
    "S1": 6.0,
    "S2": -7.0,
    "S3": 8.0,
    "S4": -9.0,
    "S5": 5.0,
    "S6": -6.0,
    "S7": 10.0,
    "S8": -8.0,
}

RT_MEAN_SHIFT = {
    "S1": 6.0,
    "S2": -16.0,
    "S3": 8.0,
    "S4": -18.0,
    "S5": 10.0,
    "S6": -15.0,
    "S7": 7.0,
    "S8": -20.0,
}


def stage_for(day: date) -> str:
    for name, start, end in STAGES:
        if start <= day <= end:
            return name
    raise ValueError(f"date outside configured range: {day}")


def iter_files(folder: str) -> list[Path]:
    return sorted((SHANXI / folder).glob("*/*.csv"))


def shift_load() -> None:
    for path in iter_files("load"):
        df = _workspace.mapped_call(pd.read_csv, [0], path, encoding="utf-8-sig")
        dt = pd.to_datetime(df["datetime"], format="%Y-%m-%d %H:%M")
        stage = stage_for(dt.dt.date.iloc[0])
        shift = LOAD_MEAN_SHIFT[stage]

        actual = pd.to_numeric(df["load(MW)"], errors="raise")
        forecast = pd.to_numeric(df["forecast_load(MW)"], errors="raise") + shift
        forecast = forecast.clip(upper=300.0)
        error = forecast - actual

        df["forecast_load(MW)"] = forecast.round(6)
        df["load_error"] = error.round(6)
        if "load_error_pct" in df.columns:
            df["load_error_pct"] = (error / actual).round(8)
        df.to_csv(path, index=False, encoding="utf-8-sig")


def shift_rt() -> None:
    for path in iter_files("price"):
        df = _workspace.mapped_call(pd.read_csv, [0], path, encoding="utf-8-sig")
        dt = pd.to_datetime(df["datetime"], format="%Y-%m-%d %H:%M")
        stage = stage_for(dt.dt.date.iloc[0])
        shift = RT_MEAN_SHIFT[stage]

        actual = pd.to_numeric(df["rt_price"], errors="raise")
        forecast = pd.to_numeric(df["forecast_rt_price"], errors="raise") + shift
        error = forecast - actual

        df["forecast_rt_price"] = forecast.round(6)
        df["rt_error"] = error.round(6)
        df.to_csv(path, index=False, encoding="utf-8-sig")


def summarize_three() -> pd.DataFrame:
    price = pd.concat([_workspace.mapped_call(pd.read_csv, [0], path, encoding="utf-8-sig") for path in iter_files("price")], ignore_index=True)
    load = pd.concat([_workspace.mapped_call(pd.read_csv, [0], path, encoding="utf-8-sig") for path in iter_files("load")], ignore_index=True)

    price["date"] = pd.to_datetime(price["datetime"], format="%Y-%m-%d %H:%M").dt.date
    load["date"] = pd.to_datetime(load["datetime"], format="%Y-%m-%d %H:%M").dt.date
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
        price_mask = (price["date"] >= start) & (price["date"] <= end)
        load_mask = (load["date"] >= start) & (load["date"] <= end)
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


def main() -> None:
    shift_load()
    shift_rt()
    stats = summarize_three()
    stats.to_csv(SHANXI / "current_three_forecast_error_stats.csv", index=False, encoding="utf-8-sig")
    print(stats.to_string(index=False))


if __name__ == "__main__":
    main()
