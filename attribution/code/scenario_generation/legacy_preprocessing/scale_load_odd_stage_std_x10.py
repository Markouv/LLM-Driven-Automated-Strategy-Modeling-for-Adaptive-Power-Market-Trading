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
LOWER_BOUND = 90.0
UPPER_BOUND = 300.0


def stage_for(day: date) -> str:
    for name, start, end in STAGES:
        if start <= day <= end:
            return name
    raise ValueError(f"date outside configured range: {day}")


def iter_files(folder: str) -> list[Path]:
    return sorted((SHANXI / folder).glob("*/*.csv"))


def load_all() -> pd.DataFrame:
    frames = []
    for path in iter_files("load"):
        df = _workspace.mapped_call(pd.read_csv, [0], path, encoding="utf-8-sig")
        df["_path"] = str(path)
        df["_row"] = range(len(df))
        frames.append(df)
    data = pd.concat(frames, ignore_index=True)
    data["date"] = pd.to_datetime(data["datetime"], format="%Y-%m-%d %H:%M").dt.date
    data["stage"] = data["date"].map(stage_for)
    data["actual"] = pd.to_numeric(data["load(MW)"], errors="raise")
    data["forecast"] = pd.to_numeric(data["forecast_load(MW)"], errors="raise")
    data["error"] = data["forecast"] - data["actual"]
    return data


def clipped_error(actual: pd.Series, error: pd.Series, mean: float, factor: float) -> pd.Series:
    adjusted_error = mean + (error - mean) * factor
    forecast = (actual + adjusted_error).clip(lower=LOWER_BOUND, upper=UPPER_BOUND)
    return forecast - actual


def choose_factor(actual: pd.Series, error: pd.Series, target_std: float) -> float:
    mean = float(error.mean())

    def achieved_std(factor: float) -> float:
        return float(clipped_error(actual, error, mean, factor).std(ddof=1))

    low = 0.0
    high = 10.0
    while achieved_std(high) < target_std and high < 10000.0:
        high *= 2.0

    if achieved_std(high) < target_std:
        return high

    for _ in range(80):
        mid = (low + high) / 2.0
        if achieved_std(mid) < target_std:
            low = mid
        else:
            high = mid
    return high


def scale_targets() -> pd.DataFrame:
    data = load_all()
    factor_rows = []
    updated = data.copy()

    for stage in TARGET_STAGES:
        mask = updated["stage"] == stage
        actual = updated.loc[mask, "actual"]
        error = updated.loc[mask, "error"]
        old_mean = float(error.mean())
        old_std = float(error.std(ddof=1))
        target_std = old_std * 10.0
        factor = choose_factor(actual, error, target_std)
        final_error = clipped_error(actual, error, old_mean, factor)
        updated.loc[mask, "forecast"] = (actual + final_error).round(6)
        updated.loc[mask, "error"] = final_error.round(6)
        factor_rows.append(
            {
                "S": stage,
                "old_mu": round(old_mean, 3),
                "old_sd": round(old_std, 3),
                "target_sd": round(target_std, 3),
                "factor": round(factor, 6),
                "new_mu": round(float(final_error.mean()), 3),
                "new_sd": round(float(final_error.std(ddof=1)), 3),
            }
        )

    for path, file_df in updated.groupby("_path", sort=False):
        out = _workspace.mapped_call(pd.read_csv, [0], path, encoding="utf-8-sig")
        file_df = file_df.sort_values("_row")
        forecast = file_df["forecast"].reset_index(drop=True)
        actual = pd.to_numeric(out["load(MW)"], errors="raise")
        error = forecast - actual
        out["forecast_load(MW)"] = forecast.round(6)
        out["load_error"] = error.round(6)
        if "load_error_pct" in out.columns:
            out["load_error_pct"] = (error / actual).round(8)
        out.to_csv(path, index=False, encoding="utf-8-sig")

    return pd.DataFrame(factor_rows).sort_values("S")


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


def bounds_check() -> pd.DataFrame:
    load = pd.concat([_workspace.mapped_call(pd.read_csv, [0], path, encoding="utf-8-sig") for path in iter_files("load")], ignore_index=True)
    forecast = pd.to_numeric(load["forecast_load(MW)"], errors="raise")
    return pd.DataFrame(
        [
            {
                "rows": len(load),
                "min_forecast_load": round(float(forecast.min()), 6),
                "max_forecast_load": round(float(forecast.max()), 6),
                "below_90": int((forecast < LOWER_BOUND).sum()),
                "above_300": int((forecast > UPPER_BOUND).sum()),
            }
        ]
    )


def main() -> None:
    scale_report = scale_targets()
    stats = summarize_three()
    bounds = bounds_check()
    scale_report.to_csv(SHANXI / "load_odd_stage_std_x10_report.csv", index=False, encoding="utf-8-sig")
    stats.to_csv(SHANXI / "current_three_forecast_error_stats.csv", index=False, encoding="utf-8-sig")
    bounds.to_csv(SHANXI / "forecast_load_bounds_check.csv", index=False, encoding="utf-8-sig")
    print(scale_report.to_string(index=False))
    print(bounds.to_string(index=False))
    print(stats.to_string(index=False))


if __name__ == "__main__":
    main()
