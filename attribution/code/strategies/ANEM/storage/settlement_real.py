"""
基于 AEMO Dispatch 实绩（TOTALCLEARED，MW）与 TRADING PRICE（NSW1 RRP）
按 5 分钟间隔对齐，计算每日能量买卖收益并汇总为月度 summary。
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


import csv
Path = _workspace.WorkspacePath

import pandas as pd

# Dispatch / PRICK 文件为 5 分钟粒度（DISPATCH 维度 5）
DELTA_HOURS = 5.0 / 60.0

dispatch_dir = _workspace.resolve_path('code/data/market_data/ANEM/DISPATCHLOAD')
price_dir = _workspace.resolve_path('code/data/market_data/ANEM/PRICE')

date_list = [
    "202502",
    "202503",
    "202504",
    "202505",
    "202506",
    "202507",
    "202508",
    "202509",
    "202510",
    "202511",
    "202512",
    "202601",
]


def read_dispatch_aemo(csv_path: str | Path) -> pd.DataFrame:
    """读取 DISPATCH LOAD 风格 CSV：第一行 I,... 后为列名（从 SETTLEMENTDATE 起）。"""
    path = Path(csv_path)
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        raw_header = next(csv.reader(f))
    try:
        i0 = raw_header.index("SETTLEMENTDATE")
    except ValueError as exc:
        raise ValueError(f"{path} 首行不包含 SETTLEMENTDATE 列元数据") from exc

    name_list = [c.strip() if isinstance(c, str) else str(c) for c in raw_header[i0:]]
    ncols = len(name_list)

    body = _workspace.mapped_call(pd.read_csv, [0], 
        path,
        skiprows=1,
        header=None,
        encoding="utf-8-sig",
        low_memory=False,
    )

    usable = body.iloc[:, i0 : i0 + ncols].copy()
    if usable.shape[1] < len(name_list):
        name_list = name_list[: usable.shape[1]]
    usable.columns = name_list
    return usable


def read_trading_price_nsw(csv_path: str | Path) -> pd.DataFrame:
    """PUBLIC_ARCHIVE TRADINGPRICE：pandas header=1 对应 I,... 字段行。"""
    df = _workspace.mapped_call(pd.read_csv, [0], csv_path, header=1, encoding="utf-8-sig", low_memory=False)
    df = df[df["REGIONID"].astype(str).str.strip() == "NSW1"].copy()
    df["SETTLEMENTDATE"] = pd.to_datetime(df["SETTLEMENTDATE"], errors="coerce")
    df["RRP"] = pd.to_numeric(df["RRP"], errors="coerce")
    return df[["SETTLEMENTDATE", "RRP"]].dropna(subset=["SETTLEMENTDATE", "RRP"])


def daily_realised_energy_revenue(
    df_dispatch: pd.DataFrame,
    df_price_nsw: pd.DataFrame,
) -> pd.DataFrame:
    """
    每个 5min：能量 MWh = TOTALCLEARED(MW) * DELTA_HOURS；
    该时点收益 = MWh * RRP(NSW1)。按日历日汇总求和。
    """
    dispatch = df_dispatch.copy()
    dispatch["SETTLEMENTDATE"] = pd.to_datetime(
        dispatch["SETTLEMENTDATE"], errors="coerce"
    )
    dispatch["TOTALCLEARED"] = pd.to_numeric(
        dispatch["TOTALCLEARED"], errors="coerce"
    ).fillna(0.0)

    merged = dispatch.merge(
        df_price_nsw,
        on="SETTLEMENTDATE",
        how="left",
        suffixes=("", "_p"),
    )
    n_miss = merged["RRP"].isna().sum()
    if n_miss:
        raise ValueError(f"dispatch 与 NSW1 TRADING PRICE 对齐失败：{n_miss} 行无电价")

    merged["energy_mwh"] = merged["TOTALCLEARED"] * DELTA_HOURS
    merged["interval_spot_$"] = merged["energy_mwh"] * merged["RRP"]
    merged["data"] = merged["SETTLEMENTDATE"].dt.strftime("%Y%m%d")

    out = (
        merged.groupby("data", sort=True, as_index=False)["interval_spot_$"]
        .sum()
        .rename(columns={"interval_spot_$": "price_taker_spot_revenue"})
    )
    return out


def run_month(dispatch_path: Path, price_path: Path, output_path: Path) -> pd.DataFrame:
    df_dispatch = read_dispatch_aemo(dispatch_path)
    df_price = read_trading_price_nsw(price_path)
    summary = daily_realised_energy_revenue(df_dispatch, df_price)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    summary.to_csv(output_path, index=False, encoding="utf-8-sig")
    return summary


if __name__ == "__main__":
    for date in date_list:
        dispatch_path = Path(dispatch_dir) / f"BHB1_{date}.csv"
        price_path = Path(price_dir) / f"PUBLIC_ARCHIVE#TRADINGPRICE#FILE01#{date}010000.CSV"
        output_path = Path(
            _workspace.resolve_path(f'code/attribution/results/ANEM/storage/legacy_strategies/results_real/results_real_{date}/summary_adjusted.csv')
        )

        summary = run_month(dispatch_path, price_path, output_path)
        print(f"[{date}] days={len(summary)} -> {output_path}")
