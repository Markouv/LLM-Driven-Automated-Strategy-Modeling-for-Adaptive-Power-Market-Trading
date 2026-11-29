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
import json
import re
Path = _workspace.WorkspacePath
from typing import Any


DA_INTERVALS = 24
RT_INTERVALS = 48
PRICE_COLUMN = "LBMP ($/MWHr)"
DATE_PATTERN = re.compile(r"(20\d{6})")


def _load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def _to_1d_float(values: Any, name: str, expected_len: int) -> list[float]:
    if values is None:
        raise ValueError(f"{name} 缺失")
    arr = [float(v) for v in values]
    if len(arr) != expected_len:
        raise ValueError(f"{name} 长度不是 {expected_len}，而是 {len(arr)}")
    return arr


def _get(mapping: dict[str, Any], key: str) -> Any:
    if key not in mapping:
        raise ValueError(f"缺少字段: {key}")
    return mapping[key]


def _t_of_tau(tau: int) -> int:
    return tau // 2


def load_lbmp_prices(price_csv: Path, expected_len: int) -> list[float]:
    """读取 PJM LBMP 价格序列。"""
    with price_csv.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames or []
        if PRICE_COLUMN not in fieldnames:
            raise ValueError(f"{price_csv} 缺少价格列: {PRICE_COLUMN}")
        prices = [float(row[PRICE_COLUMN]) for row in reader]
    if len(prices) != expected_len:
        raise ValueError(f"{price_csv} 价格行数不是 {expected_len}，而是 {len(prices)}")
    return prices


def extract_date_from_filename(path: Path) -> str:
    match = DATE_PATTERN.search(path.stem)
    if not match:
        raise ValueError(f"无法从文件名提取日期: {path.name}")
    return match.group(1)


def discover_result_files(results_path: Path) -> list[Path]:
    if results_path.is_file():
        return [results_path]
    if not results_path.exists():
        raise FileNotFoundError(results_path)
    return sorted(results_path.glob("StoragePV_*_results.json"))


def settle_storage_pv_summary(
    summary: dict[str, Any],
    *,
    params_da: dict[str, Any],
    params_rt: dict[str, Any],
    lambda_da_actual: list[float] | None = None,
    lambda_rt_actual: list[float] | None = None,
) -> dict[str, float]:
    """对 strategy_optimal.py 的内存输出做 PJM 日前+实时结算。

    日前按日前净注入承诺结算；实时按实时净注入相对日前承诺的偏差结算。
    当 actual 价格等于优化输入价格时，结算结果应等于 Stage 1 与 Stage 2
    目标函数之和。
    """
    result_da = _get(summary, "result_da")
    result_rt = _get(summary, "result_rt")

    dt_da = float(params_da.get("dt_DA", 1.0))
    dt_rt = float(params_rt.get("dt_RT", 0.5))
    c_curt_da = float(params_da["c_curt"])
    c_curt_rt = float(params_rt["c_curt"])
    c_deg = float(params_rt["c_deg"])

    lambda_da = _to_1d_float(
        lambda_da_actual if lambda_da_actual is not None else params_da["lambda_DA"],
        "lambda_DA",
        len(_get(result_da, "P_net_DA_tilde")),
    )
    lambda_rt = _to_1d_float(
        lambda_rt_actual if lambda_rt_actual is not None else params_rt["lambda_RT"],
        "lambda_RT",
        len(_get(result_rt, "dP_net")),
    )

    p_net_da = _to_1d_float(_get(result_da, "P_net_DA_tilde"), "P_net_DA_tilde", len(lambda_da))
    p_curt_da = _to_1d_float(_get(result_da, "P_curt_DA"), "P_curt_DA", len(lambda_da))

    p_dis_rt = _to_1d_float(_get(result_rt, "P_dis_RT"), "P_dis_RT", len(lambda_rt))
    p_ch_rt = _to_1d_float(_get(result_rt, "P_ch_RT"), "P_ch_RT", len(lambda_rt))
    p_pv2b_rt = _to_1d_float(_get(result_rt, "P_PV2B_RT"), "P_PV2B_RT", len(lambda_rt))
    p_curt_rt = _to_1d_float(_get(result_rt, "P_curt_RT"), "P_curt_RT", len(lambda_rt))
    d_p_net = _to_1d_float(_get(result_rt, "dP_net"), "dP_net", len(lambda_rt))

    da_energy_settlement = sum(lambda_da[t] * p_net_da[t] * dt_da for t in range(len(lambda_da)))
    da_curtailment_cost = sum(c_curt_da * p_curt_da[t] * dt_da for t in range(len(lambda_da)))
    rt_deviation_settlement = sum(lambda_rt[tau] * d_p_net[tau] * dt_rt for tau in range(len(lambda_rt)))
    rt_degradation_cost = sum(
        (c_deg / 2.0) * (p_dis_rt[tau] + p_ch_rt[tau] + p_pv2b_rt[tau]) * dt_rt
        for tau in range(len(lambda_rt))
    )
    rt_curtailment_cost = sum(c_curt_rt * p_curt_rt[tau] * dt_rt for tau in range(len(lambda_rt)))

    total = (
        da_energy_settlement
        + rt_deviation_settlement
        - da_curtailment_cost
        - rt_degradation_cost
        - rt_curtailment_cost
    )
    strategy_objective = float(result_da.get("obj_value", 0.0)) + float(result_rt.get("obj_value", 0.0))

    return {
        "day_ahead_energy_settlement": da_energy_settlement,
        "real_time_deviation_settlement": rt_deviation_settlement,
        "day_ahead_curtailment_cost": da_curtailment_cost,
        "real_time_degradation_cost": rt_degradation_cost,
        "real_time_curtailment_cost": rt_curtailment_cost,
        "total_settlement": total,
        "strategy_objective": strategy_objective,
        "delta_vs_strategy_objective": total - strategy_objective,
    }


def settle_storage_pv_result_file(
    result_path: Path,
    *,
    da_price_csv: Path,
    rt_price_csv: Path,
    c_curt_da: float = 0.0,
    c_curt_rt: float = 0.0,
    c_deg: float = 5.0,
    dt_da: float = 1.0,
    dt_rt: float = 0.5,
) -> dict[str, Any]:
    """使用真实 PJM 价格 CSV 对单日 Storage+PV 结果 JSON 结算。"""
    summary = _load_json(result_path)
    lambda_da = load_lbmp_prices(da_price_csv, DA_INTERVALS)
    lambda_rt = load_lbmp_prices(rt_price_csv, RT_INTERVALS)
    settled = settle_storage_pv_summary(
        summary,
        params_da={"lambda_DA": lambda_da, "dt_DA": dt_da, "c_curt": c_curt_da},
        params_rt={"lambda_RT": lambda_rt, "dt_RT": dt_rt, "c_deg": c_deg, "c_curt": c_curt_rt},
        lambda_da_actual=lambda_da,
        lambda_rt_actual=lambda_rt,
    )
    return {
        "date": extract_date_from_filename(result_path),
        # "result_file": str(result_path),
        **settled,
    }


def build_summary_rows(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(rows, key=lambda row: row["date"])


def print_summary_table(rows: list[dict[str, Any]]) -> None:
    cols = [
        "date",
        "strategy_objective",
        "total_settlement",
        "delta_vs_strategy_objective",
    ]
    print(" ".join(f"{col:>28}" for col in cols))
    for row in rows:
        print(
            " ".join(
                [
                    f"{row['date']:>28}",
                    f"{row['strategy_objective']:>28,.6f}",
                    f"{row['total_settlement']:>28,.6f}",
                    f"{row['delta_vs_strategy_objective']:>28,.12f}",
                ]
            )
        )


def write_summary_csv(rows: list[dict[str, Any]], output_csv: Path) -> None:
    output_csv.parent.mkdir(parents=True, exist_ok=True)
    with output_csv.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    date_list = ["202506", "202507", "202508", "202509", "202510"]
    for date_tag in date_list:
        # results_dir = f"code/attribution/results/PJM/storage_pv/legacy_strategies/results_joint_optimal/results_joint_optimal_{date_tag}"
        # results_dir = f"code/attribution/results/PJM/storage_pv/legacy_strategies/results_forecast/results_forecast_{date_tag}"
        results_dir = _workspace.resolve_path(f'code/attribution/results/PJM/storage_pv/legacy_strategies/results_forecast_improve1_heuristic/results_forecast_improve1_heuristic_{date_tag}')
        parser = argparse.ArgumentParser(description="按真实 PJM DA/RT LBMP 对 Storage+PV 结果做独立结算。")
        parser.add_argument("--results", type=Path, help="单个结果 JSON 文件或结果目录。",
                            default=Path(results_dir))
        parser.add_argument(
            "--price-dir",
            type=Path,
            default=Path(_workspace.resolve_path('code/data/market_data/PJM/PRICE')),
            help="PJM 价格根目录，内部按 YYYYMM 分月存放。",
        )
        parser.add_argument("--c-curt-da", type=float, default=0.0, help="日前弃光成本 [$/MWh]。")
        parser.add_argument("--c-curt-rt", type=float, default=0.0, help="实时弃光成本 [$/MWh]。")
        parser.add_argument("--c-deg", type=float, default=5.0, help="实时储能 throughput 退化成本 [$/MWh]。")
        parser.add_argument("--output-csv", type=Path, default=Path(f"{results_dir}/summary_adjusted.csv"), help="可选：写出结算汇总 CSV。")
        args = parser.parse_args()

        rows = []
        for result_file in discover_result_files(args.results):
            date_key = extract_date_from_filename(result_file)
            month_tag = date_key[:6]
            da_price_csv = args.price_dir / month_tag / f"{date_key}_damlbmp_pjm.csv"
            rt_price_csv = args.price_dir / month_tag / f"{date_key}_realtime_pjm_30min.csv"
            rows.append(
                settle_storage_pv_result_file(
                    result_path=result_file,
                    da_price_csv=da_price_csv,
                    rt_price_csv=rt_price_csv,
                    c_curt_da=args.c_curt_da,
                    c_curt_rt=args.c_curt_rt,
                    c_deg=args.c_deg,
                )
            )

        if not rows:
            raise FileNotFoundError(f"{args.results} 下没有找到 StoragePV_*_results.json")

        summary_rows = build_summary_rows(rows)
        print_summary_table(summary_rows)
        max_delta = max(abs(row["delta_vs_strategy_objective"]) for row in summary_rows)
        print(f"\n|settlement - strategy objective| 最大值: {max_delta:,.12f}")

        if args.output_csv is not None:
            write_summary_csv(summary_rows, args.output_csv)
            print(f"已写出汇总: {args.output_csv}")


if __name__ == "__main__":
    main()
