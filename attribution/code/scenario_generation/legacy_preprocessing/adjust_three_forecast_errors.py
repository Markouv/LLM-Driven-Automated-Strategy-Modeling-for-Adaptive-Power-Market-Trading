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

ODD_STAGES = {"S1", "S3", "S5", "S7"}
EVEN_STAGES = {"S2", "S4", "S6", "S8"}
LOWER_LOAD = 90.0
UPPER_LOAD = 300.0


def stage_for(day: date) -> str:
    for name, start, end in STAGES:
        if start <= day <= end:
            return name
    raise ValueError(f"date outside configured range: {day}")


def iter_files(folder: str) -> list[Path]:
    return sorted((SHANXI / folder).glob("*/*.csv"))


def load_folder(folder: str) -> pd.DataFrame:
    frames = []
    for path in iter_files(folder):
        df = _workspace.mapped_call(pd.read_csv, [0], path, encoding="utf-8-sig")
        df["_path"] = str(path)
        df["_row"] = range(len(df))
        frames.append(df)
    data = pd.concat(frames, ignore_index=True)
    data["date"] = pd.to_datetime(data["datetime"], format="%Y-%m-%d %H:%M").dt.date
    data["stage"] = data["date"].map(stage_for)
    return data


def write_grouped(data: pd.DataFrame, source_col_order: dict[str, list[str]]) -> None:
    for path, file_df in data.groupby("_path", sort=False):
        out = file_df.sort_values("_row").drop(columns=["_path", "_row", "date", "stage"], errors="ignore")
        cols = source_col_order[path]
        out = out[[col for col in cols if col in out.columns]]
        out.to_csv(path, index=False, encoding="utf-8-sig")


def adjust_changed_da_and_rt() -> None:
    price = load_folder("price")
    col_order = {path: list(_workspace.mapped_call(pd.read_csv, [0], path, encoding="utf-8-sig", nrows=0).columns) for path in map(str, iter_files("price"))}
    price["da_actual"] = pd.to_numeric(price["da_price"], errors="raise")
    price["rt_actual"] = pd.to_numeric(price["rt_price"], errors="raise")
    price["cda_error_current"] = pd.to_numeric(price["changed_forecast_da_price"], errors="raise") - price["da_actual"]
    price["rt_error_current"] = pd.to_numeric(price["forecast_rt_price"], errors="raise") - price["rt_actual"]

    for stage in ODD_STAGES:
        mask = price["stage"] == stage
        err = price.loc[mask, "cda_error_current"]
        old_mean = float(err.mean())
        old_std = float(err.std(ddof=1))
        target_mean = 0.0
        target_std = min(old_std, 5.0)
        if old_std > 0:
            new_err = target_mean + (err - old_mean) * (target_std / old_std)
        else:
            new_err = pd.Series(target_mean, index=err.index)
        price.loc[mask, "changed_forecast_da_price"] = (price.loc[mask, "da_actual"] + new_err).round(6)
        price.loc[mask, "changed_da_error"] = new_err.round(6)

    for stage in ODD_STAGES:
        mask = price["stage"] == stage
        err = price.loc[mask, "rt_error_current"]
        old_mean = float(err.mean())
        new_err = old_mean + (err - old_mean) * 1.5
        price.loc[mask, "forecast_rt_price"] = (price.loc[mask, "rt_actual"] + new_err).round(6)
        price.loc[mask, "rt_error"] = new_err.round(6)

    for stage in EVEN_STAGES:
        mask = price["stage"] == stage
        err = price.loc[mask, "rt_error_current"]
        old_mean = float(err.mean())
        target_mean = max(-1.0, min(1.0, old_mean))
        new_err = err - old_mean + target_mean
        price.loc[mask, "forecast_rt_price"] = (price.loc[mask, "rt_actual"] + new_err).round(6)
        price.loc[mask, "rt_error"] = new_err.round(6)

    drop_cols = ["da_actual", "rt_actual", "cda_error_current", "rt_error_current"]
    price = price.drop(columns=drop_cols)
    write_grouped(price, col_order)


def clipped_load_error(actual: pd.Series, centered_error: pd.Series, target_mean: float, factor: float) -> pd.Series:
    forecast = (actual + target_mean + centered_error * factor).clip(lower=LOWER_LOAD, upper=UPPER_LOAD)
    return forecast - actual


def mean_for_load_factor(actual: pd.Series, centered_error: pd.Series, target_mean: float, factor: float) -> float:
    return float(clipped_load_error(actual, centered_error, target_mean, factor).mean())


def solve_load_offset(actual: pd.Series, centered_error: pd.Series, desired_mean: float, factor: float) -> float:
    low = -500.0
    high = 500.0
    for _ in range(90):
        mid = (low + high) / 2.0
        achieved = mean_for_load_factor(actual, centered_error, mid, factor)
        if achieved < desired_mean:
            low = mid
        else:
            high = mid
    return (low + high) / 2.0


def solve_load_factor(actual: pd.Series, centered_error: pd.Series, desired_mean: float, desired_std: float) -> tuple[float, float]:
    def achieved_std(factor: float) -> tuple[float, float]:
        offset = solve_load_offset(actual, centered_error, desired_mean, factor)
        err = clipped_load_error(actual, centered_error, offset, factor)
        return float(err.std(ddof=1)), offset

    low = 0.0
    high = 2.0
    high_std, _ = achieved_std(high)
    while high_std < desired_std and high < 10000.0:
        high *= 2.0
        high_std, _ = achieved_std(high)

    if high_std < desired_std:
        _, offset = achieved_std(high)
        return high, offset

    for _ in range(80):
        mid = (low + high) / 2.0
        mid_std, _ = achieved_std(mid)
        if mid_std < desired_std:
            low = mid
        else:
            high = mid
    _, offset = achieved_std(high)
    return high, offset


def adjust_load() -> pd.DataFrame:
    load = load_folder("load")
    col_order = {path: list(_workspace.mapped_call(pd.read_csv, [0], path, encoding="utf-8-sig", nrows=0).columns) for path in map(str, iter_files("load"))}
    load["actual"] = pd.to_numeric(load["load(MW)"], errors="raise")
    load["forecast_current"] = pd.to_numeric(load["forecast_load(MW)"], errors="raise")
    load["error_current"] = load["forecast_current"] - load["actual"]

    old_means = load.groupby("stage")["error_current"].mean()
    max_abs_mean = float(old_means.abs().max())
    mean_scale = min(1.0, 5.0 / max_abs_mean) if max_abs_mean else 1.0
    report_rows = []

    for stage, _, _ in STAGES:
        mask = load["stage"] == stage
        actual = load.loc[mask, "actual"]
        error = load.loc[mask, "error_current"]
        old_mean = float(error.mean())
        old_std = float(error.std(ddof=1))
        desired_mean = old_mean * mean_scale
        desired_std = old_std * 2.0
        centered = error - old_mean
        factor, offset = solve_load_factor(actual, centered, desired_mean, desired_std)
        final_error = clipped_load_error(actual, centered, offset, factor)
        forecast = actual + final_error

        load.loc[mask, "forecast_load(MW)"] = forecast.round(6)
        load.loc[mask, "load_error"] = final_error.round(6)
        if "load_error_pct" in load.columns:
            load.loc[mask, "load_error_pct"] = (final_error / actual).round(8)
        report_rows.append(
            {
                "S": stage,
                "old_mu": round(old_mean, 3),
                "old_sd": round(old_std, 3),
                "target_mu": round(desired_mean, 3),
                "target_sd": round(desired_std, 3),
                "factor": round(factor, 6),
                "new_mu": round(float(final_error.mean()), 3),
                "new_sd": round(float(final_error.std(ddof=1)), 3),
            }
        )

    load = load.drop(columns=["actual", "forecast_current", "error_current"])
    write_grouped(load, col_order)
    return pd.DataFrame(report_rows)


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
    adjust_changed_da_and_rt()
    load_report = adjust_load()
    stats = summarize_three()
    bounds = bounds_check()
    load_report.to_csv(SHANXI / "load_mean_std_adjustment_report.csv", index=False, encoding="utf-8-sig")
    stats.to_csv(SHANXI / "current_three_forecast_error_stats.csv", index=False, encoding="utf-8-sig")
    bounds.to_csv(SHANXI / "forecast_load_bounds_check.csv", index=False, encoding="utf-8-sig")
    print(load_report.to_string(index=False))
    print(bounds.to_string(index=False))
    print(stats.to_string(index=False))


if __name__ == "__main__":
    main()
