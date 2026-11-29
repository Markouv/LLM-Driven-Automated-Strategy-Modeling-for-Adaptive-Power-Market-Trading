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

TIME_STEPS = 24
FM_PERIODS = 5
DATE_PATTERN = re.compile(r"(20\d{6})")

T_s = {
    0: list(range(0, 6)),
    1: list(range(6, 12)),
    2: list(range(12, 16)),
    3: list(range(16, 21)),
    4: list(range(21, 24)),
}
S_OF_T = {t: s for s in range(FM_PERIODS) for t in T_s[s]}

# 日前出清价差在 epsilon 边界处常出现 0.01 -> 0.009999... 的浮点误差
CLEARING_FP_TOLERANCE = 1e-9


def _is_segment_fully_cleared(spread: float, epsilon: float) -> bool:
    """判定段 m 是否完全中标 (C13)，对 epsilon 边界做浮点容差。"""
    return spread + CLEARING_FP_TOLERANCE >= epsilon


def _load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def _as_sequence(values: Any) -> Any:
    if hasattr(values, "tolist"):
        return values.tolist()
    return values


def _to_1d_float(values: Any, name: str, expected_len: int) -> list[float]:
    if values is None:
        raise ValueError(f"{name} 缺失")
    arr = [float(v) for v in _as_sequence(values)]
    if len(arr) != expected_len:
        raise ValueError(f"{name} 长度不是 {expected_len}，而是 {len(arr)}")
    return arr


def _to_1d_int(values: Any, name: str, expected_len: int) -> list[int]:
    if values is None:
        raise ValueError(f"{name} 缺失")
    arr = [int(round(float(v))) for v in _as_sequence(values)]
    if len(arr) != expected_len:
        raise ValueError(f"{name} 长度不是 {expected_len}，而是 {len(arr)}")
    return arr


def _to_2d_float(values: Any, name: str, expected_rows: int) -> list[list[float]] | None:
    if values is None:
        return None
    values = _as_sequence(values)
    if len(values) == 0:
        return None
    if not isinstance(values[0], (list, tuple)):
        return None
    arr = [[float(v) for v in row] for row in values]
    if len(arr) != expected_rows:
        raise ValueError(f"{name} 行数不是 {expected_rows}，而是 {len(arr)}")
    return arr


def _to_2d_int(values: Any, name: str, expected_rows: int) -> list[list[int]] | None:
    if values is None:
        return None
    values = _as_sequence(values)
    if len(values) == 0:
        return None
    if not isinstance(values[0], (list, tuple)):
        return None
    arr = [[int(round(float(v))) for v in row] for row in values]
    if len(arr) != expected_rows:
        raise ValueError(f"{name} 行数不是 {expected_rows}，而是 {len(arr)}")
    return arr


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
    return sorted(results_path.glob("**/Fire_*_results.json"))


def load_daily_market_data(
    data_root: Path,
    date_key: str,
    expected_len: int = TIME_STEPS,
) -> dict[str, list[float]]:
    month_tag = date_key[:6]
    price_path = data_root / "price" / month_tag / f"{date_key}.csv"
    load_path = data_root / "load" / month_tag / f"{date_key}.csv"

    for path in (price_path, load_path):
        if not path.is_file():
            raise FileNotFoundError(path)

    with price_path.open("r", encoding="utf-8-sig", newline="") as f:
        price_rows = list(csv.DictReader(f))
        da_price = [float(row["da_price"]) for row in price_rows]
        rt_price = [float(row["rt_price"]) for row in price_rows]

    with load_path.open("r", encoding="utf-8-sig", newline="") as f:
        load_rows = list(csv.DictReader(f))
        actual_load = [float(row["load(MW)"]) for row in load_rows]

    for name, series in {
        "da_price": da_price,
        "rt_price": rt_price,
        "actual_load": actual_load,
    }.items():
        if len(series) != expected_len:
            raise ValueError(f"{date_key} 的 {name} 长度不是 {expected_len}，而是 {len(series)}")

    return {
        "da_price": da_price,
        "rt_price": rt_price,
        "actual_load": actual_load,
    }


def _resolve_c_e_by_period(result_data: dict[str, Any]) -> tuple[list[list[float]], int]:
    """
    解析 c_E：
    - strategy_improve2 等改进策略输出 shape=(S, M) 的分时段报价；
    - strategy_optimal 等旧策略输出 shape=(M,) 的全日共享报价。
    """
    raw = result_data.get("c_E")
    if raw is None:
        raise ValueError("c_E 缺失")
    raw = _as_sequence(raw)
    if len(raw) == 0:
        raise ValueError("c_E 为空")

    if isinstance(raw[0], (list, tuple)):
        c_e_by_period = _to_2d_float(raw, "c_E", FM_PERIODS)
        if c_e_by_period is None:
            raise ValueError("c_E 格式无效")
        num_segments = len(c_e_by_period[0])
        for s in range(FM_PERIODS):
            if len(c_e_by_period[s]) != num_segments:
                raise ValueError(f"c_E 第 {s} 行长度不是 {num_segments}")
        return c_e_by_period, num_segments

    c_e_shared = _to_1d_float(raw, "c_E", len(raw))
    return [list(c_e_shared) for _ in range(FM_PERIODS)], len(c_e_shared)


def recalculate_da_clearing(
    *,
    da_price: list[float],
    c_e_by_period: list[list[float]],
    w_seg: list[float],
    u: list[int],
    p_min_s: list[float],
    epsilon: float = 0.01,
) -> tuple[list[float], list[list[float]], list[list[int]], list[list[int]], bool]:
    """
    用真实日前电价与分段报价重算日前出清结果。

    出清规则对应策略 C13–C16：
    - 卖方报价 c_m^E 低于日前电价时该段完全中标 (z=1)
    - 段间顺序中标：低报价段先出清
    - 至多一个边际段 delta=1（首个未完全中标段），其出清量仅由优化/运行约束
      决定，不能仅凭日前电价唯一确定，因此此处 p_seg 在边际段为 0
    """
    num_segments = len(c_e_by_period[0])
    if len(w_seg) != num_segments:
        raise ValueError("c_E 与 W 长度不一致")

    p_clear: list[float] = []
    p_seg_clear: list[list[float]] = []
    z_clear: list[list[int]] = []
    delta_clear: list[list[int]] = []

    for t in range(TIME_STEPS):
        s = S_OF_T[t]
        p_min = p_min_s[s]
        c_e = c_e_by_period[s]

        if u[t] == 0:
            z_row = [0] * num_segments
            delta_row = [0] * num_segments
            seg_row = [0.0] * num_segments
            p_clear.append(0.0)
            z_clear.append(z_row)
            delta_clear.append(delta_row)
            p_seg_clear.append(seg_row)
            continue

        z_row = [0] * num_segments
        for m in range(num_segments):
            spread = da_price[t] - c_e[m]
            z_row[m] = 1 if _is_segment_fully_cleared(spread, epsilon) else 0

        for m in range(num_segments - 1):
            if z_row[m] == 0:
                z_row[m + 1] = 0

        delta_row = [0] * num_segments
        prefix = 0
        while prefix < num_segments and z_row[prefix] == 1:
            prefix += 1
        if prefix < num_segments:
            delta_row[prefix] = 1

        seg_row = [w_seg[m] * z_row[m] for m in range(num_segments)]

        p_clear.append(p_min + sum(seg_row))
        z_clear.append(z_row)
        delta_clear.append(delta_row)
        p_seg_clear.append(seg_row)

    return p_clear, p_seg_clear, z_clear, delta_clear, True


def _marginal_bid_price(delta_row: list[int], c_e: list[float]) -> float:
    for m, is_marginal in enumerate(delta_row):
        if is_marginal == 1:
            return c_e[m]
    return 0.0


def _resolve_settlement_quantities(
    result_data: dict[str, Any],
    *,
    p_clear: list[float],
    p_seg_clear: list[list[float]],
    delta_clear: list[list[int]],
) -> tuple[list[float], list[list[float]], list[list[int]], bool]:
    """
    结算电量选取规则（统一口径）：
    - 优先采用优化结果 JSON 中的 p / p_seg / delta
    - 边际段出清量受爬坡、调频等约束影响，不能仅凭真实日前电价重算，
      因此不再因 z 与重算结果不一致而切换为 p_clear
    - 仅当 JSON 缺少 p / p_seg / delta 时，退化为按真实电价重算的 p_clear
    """
    if result_data.get("q") is not None:
        p_settle = _to_1d_float(result_data.get("p"), "p", TIME_STEPS)
        p_seg_settle = _to_2d_float(result_data.get("p_seg"), "p_seg", TIME_STEPS)
        if p_settle is not None and p_seg_settle is not None:
            delta_settle = _to_2d_int(result_data.get("delta"), "delta", TIME_STEPS)
            if delta_settle is None:
                num_segments = len(p_seg_settle[0])
                delta_settle = [[0] * num_segments for _ in range(TIME_STEPS)]
            return p_settle, p_seg_settle, delta_settle, True

    p_settle = _to_1d_float(result_data.get("p"), "p", TIME_STEPS)
    p_seg_settle = _to_2d_float(result_data.get("p_seg"), "p_seg", TIME_STEPS)
    delta_settle = _to_2d_int(result_data.get("delta"), "delta", TIME_STEPS)
    if p_settle is not None and p_seg_settle is not None and delta_settle is not None:
        return p_settle, p_seg_settle, delta_settle, True

    return p_clear, p_seg_clear, delta_clear, False


def _cap_up_price(c_marginal: float, cap_up_val: float) -> float:
    return min(c_marginal, cap_up_val)


def _floor_dn_price(c_marginal: float, floor_dn_val: float) -> float:
    return max(c_marginal, floor_dn_val)


def _resolve_p_rt(
    *,
    u: list[int],
    p_rt_actual: list[float],
) -> list[float]:
    """实际上网出力：停机时为 0；在线时始终使用 CSV 真实负荷。"""
    return [p_rt_actual[t] if u[t] == 1 else 0.0 for t in range(TIME_STEPS)]


def _compute_c_gen_rt(
    *,
    u: list[int],
    p_rt: list[float],
    p_min_s: list[float],
    mc: list[float],
    delta_t: float,
) -> float:
    """按实际上网出力 p_rt 计燃料成本，与 strategy_optimal.py 口径一致。"""
    mc_inc = sum(mc[1:]) / len(mc[1:]) if len(mc) > 1 else float(mc[0])
    total = 0.0
    for t in range(TIME_STEPS):
        s = S_OF_T[t]
        p_min = p_min_s[s]
        p_rt_inc = max(0.0, p_rt[t] - p_min * u[t])
        total += (mc[0] * p_min * u[t] + mc_inc * p_rt_inc) * delta_t
    return total


def _compute_pi_comp_exact(
    *,
    p: list[float],
    p_rt: list[float],
    u: list[int],
    rt_price_actual: list[float],
    delta: list[list[int]],
    c_e_by_period: list[list[float]],
    p_base: float,
    delta_t: float,
    c_marginal: list[float] | None = None,
) -> float:
    """策略文档 3.4 节：基于实际上网 p_rt 与日前 p 的偏差。"""
    cap_up_val = 1.2 * p_base
    floor_dn_val = 0.85 * p_base
    pi_comp = 0.0

    for t in range(TIME_STEPS):
        if u[t] == 0:
            continue
        q_over = max(0.0, p_rt[t] - p[t]) * delta_t
        q_under = max(0.0, p[t] - p_rt[t]) * delta_t
        if c_marginal is not None:
            c_marg = float(c_marginal[t])
        else:
            c_marg = _marginal_bid_price(delta[t], c_e_by_period[S_OF_T[t]])
        cap_up = _cap_up_price(c_marg, cap_up_val)
        floor_dn = _floor_dn_price(c_marg, floor_dn_val)
        comp_up_spread = max(0.0, cap_up - rt_price_actual[t])
        comp_dn_spread = max(0.0, rt_price_actual[t] - floor_dn)
        pi_comp += q_over * comp_up_spread + q_under * comp_dn_spread

    return pi_comp


def settle_fire_result(
    result_data: dict[str, Any],
    *,
    da_price_actual: list[float],
    rt_price_actual: list[float],
    p_rt_actual: list[float],
    delta_t: float = 1.0,
    epsilon: float = 0.01,
    c_su: float = 500_000.0,
    c_nl: float = 15_000.0,
    mc: list[float] | None = None,
    p_base: float = 332.0,
    f_fr: list[float] | None = None,
    d_r: list[float] | None = None,
    k_s: list[float] | None = None,
) -> dict[str, float]:
    '\n    用 CSV 真实电价/负荷对单日 Fire 优化结果做独立结算。\n\n    - 日前/实时电价取自 code/data/market_data/SHANXI 真实值\n    - 实际上网 p_rt 在线时段始终使用 CSV 真实负荷\n    - 日前出清量 p / p_seg / delta 优先取自 JSON 优化解\n    - 开停机 u、调频 x 等其余决策量取自优化结果 JSON\n    '
    c_e_by_period, num_segments = _resolve_c_e_by_period(result_data)
    w_seg = _to_1d_float(result_data.get("W"), "W", num_segments)
    u = _to_1d_int(result_data.get("u"), "u", TIME_STEPS)
    v = _to_1d_int(result_data.get("v"), "v", TIME_STEPS)
    p_min_s = _to_1d_float(result_data.get("P_min_s"), "P_min_s", FM_PERIODS)
    x = _to_1d_int(result_data.get("x"), "x", FM_PERIODS)

    if mc is None:
        mc = [225.0, 232.0, 239.0, 246.0, 253.0, 260.0, 267.0, 274.0, 281.0, 288.0]
    if len(mc) != num_segments:
        raise ValueError("MC 长度必须等于分段数 M。")

    fm_period_results = result_data.get("fm_period_results") or []
    if f_fr is None:
        f_fr = _to_1d_float([row.get("f_FR") for row in fm_period_results], "f_FR", FM_PERIODS)
    if d_r is None:
        d_r = _to_1d_float([row.get("D_R") for row in fm_period_results], "D_R", FM_PERIODS)
    if k_s is None:
        k_s = _to_1d_float([row.get("K_s") for row in fm_period_results], "K_s", FM_PERIODS)

    if not (len(da_price_actual) == len(rt_price_actual) == len(p_rt_actual) == TIME_STEPS):
        raise ValueError("da_price_actual、rt_price_actual、p_rt_actual 长度都必须为 24")

    p_clear, p_seg_clear, z_clear, delta_clear, clearing_recalculated = recalculate_da_clearing(
        da_price=da_price_actual,
        c_e_by_period=c_e_by_period,
        w_seg=w_seg,
        u=u,
        p_min_s=p_min_s,
        epsilon=epsilon,
    )

    p_settle, p_seg_settle, delta_settle, quantities_from_result = _resolve_settlement_quantities(
        result_data,
        p_clear=p_clear,
        p_seg_clear=p_seg_clear,
        delta_clear=delta_clear,
    )

    p_rt_settle = _resolve_p_rt(u=u, p_rt_actual=p_rt_actual)

    pi_da = 0.0
    pi_rt = 0.0

    for t in range(TIME_STEPS):
        p_t = p_settle[t]
        pi_da += da_price_actual[t] * p_t * delta_t
        if u[t] == 1:
            pi_rt += rt_price_actual[t] * (p_rt_settle[t] - p_t) * delta_t

    c_gen = _compute_c_gen_rt(
        u=u,
        p_rt=p_rt_settle,
        p_min_s=p_min_s,
        mc=mc,
        delta_t=delta_t,
    )

    pi_fr = sum(x[s] * f_fr[s] * d_r[s] * k_s[s] for s in range(FM_PERIODS))
    c_start = c_su * sum(v)
    c_nl_total = c_nl * sum(u)

    c_marginal_result = (
        _to_1d_float(result_data.get("c_marginal"), "c_marginal", TIME_STEPS)
        if result_data.get("c_marginal") is not None
        else None
    )

    pi_comp = _compute_pi_comp_exact(
        p=p_settle,
        p_rt=p_rt_settle,
        u=u,
        rt_price_actual=rt_price_actual,
        delta=delta_settle,
        c_e_by_period=c_e_by_period,
        p_base=p_base,
        delta_t=delta_t,
        c_marginal=c_marginal_result,
    )

    total_profit = pi_da + pi_rt + pi_fr + pi_comp - c_gen - c_start - c_nl_total
    strategy_objective = float(result_data.get("obj_value", 0.0))
    revenue_breakdown = result_data.get("revenue_breakdown") or {}

    z_result = _to_2d_int(result_data.get("z"), "z", TIME_STEPS) or []
    online_hours = sum(u)
    z_match_hours = sum(
        1
        for t in range(TIME_STEPS)
        if u[t] == 1 and t < len(z_result) and list(z_clear[t]) == list(z_result[t])
    )

    return {
        "Pi_DA": pi_da,
        "Pi_RT": pi_rt,
        "Pi_FR": pi_fr,
        "Pi_comp": pi_comp,
        "Pi_comp_exact": pi_comp,
        "C_gen": c_gen,
        "C_start": c_start,
        "C_NL_total": c_nl_total,
        "total_profit": total_profit,
        "strategy_objective": strategy_objective,
        "delta_vs_strategy_objective": total_profit - strategy_objective,
        "clearing_recalculated": clearing_recalculated,
        "quantities_from_result": quantities_from_result,
        "z_match_hours": float(z_match_hours),
        "online_hours": float(online_hours),
        "strategy_Pi_DA": float(revenue_breakdown.get("Pi_DA", 0.0)),
        "strategy_Pi_RT": float(revenue_breakdown.get("Pi_RT", 0.0)),
        "strategy_Pi_FR": float(revenue_breakdown.get("Pi_FR", 0.0)),
        "strategy_Pi_comp": float(revenue_breakdown.get("Pi_comp", 0.0)),
        "strategy_C_gen": float(revenue_breakdown.get("C_gen", 0.0)),
        "strategy_C_start": float(revenue_breakdown.get("C_start", 0.0)),
        "strategy_C_NL_total": float(revenue_breakdown.get("C_NL_total", 0.0)),
    }


def settle_fire_result_file(
    result_path: Path,
    *,
    data_root: Path,
    delta_t: float = 1.0,
    epsilon: float = 0.01,
    c_su: float = 500_000.0,
    c_nl: float = 15_000.0,
    mc: list[float] | None = None,
    p_base: float = 332.0,
) -> dict[str, Any]:
    result_data = _load_json(result_path)
    date_key = extract_date_from_filename(result_path)
    market_data = load_daily_market_data(data_root, date_key)
    settled = settle_fire_result(
        result_data,
        da_price_actual=market_data["da_price"],
        rt_price_actual=market_data["rt_price"],
        p_rt_actual=market_data["actual_load"],
        delta_t=delta_t,
        epsilon=epsilon,
        c_su=c_su,
        c_nl=c_nl,
        mc=mc,
        p_base=p_base,
    )
    return {
        "date": date_key,
        **settled,
    }


def build_summary_rows(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(rows, key=lambda row: row["date"])


def print_summary_table(rows: list[dict[str, Any]]) -> None:
    cols = [
        "date",
        "strategy_objective",
        "total_profit",
        "delta_vs_strategy_objective",
        "z_match_hours",
    ]
    print(" ".join(f"{col:>28}" for col in cols))
    for row in rows:
        print(
            " ".join(
                [
                    f"{row['date']:>28}",
                    f"{row['strategy_objective']:>28,.6f}",
                    f"{row['total_profit']:>28,.6f}",
                    f"{row['delta_vs_strategy_objective']:>28,.12f}",
                    f"{row['z_match_hours']:>28.0f}",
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
    current_file = Path(__file__).resolve()
    project_root = _workspace.WorkspacePath(_workspace.PROJECT_ROOT)
    month_list = [
        "202407", "202408", "202409", "202410", "202411", "202412",
        "202501", "202502", "202503", "202504", "202505", "202506", "202507",
    ]

    parser = argparse.ArgumentParser(description="按真实山西数据对 Fire 结果做独立结算。")
    parser.add_argument(
        "--results",
        type=Path,
        default=None,
        help="单个结果 JSON 文件或结果目录；默认按月份目录批量结算。",
    )
    parser.add_argument(
        "--data-root",
        type=Path,
        default=(project_root / _workspace.resolve_path('code/data/market_data/SHANXI')),
        help="山西数据根目录。",
    )
    parser.add_argument("--delta-t", type=float, default=1.0, help="时段时长 (h)。")
    parser.add_argument("--epsilon", type=float, default=0.01, help="日前出清判定容差。")
    parser.add_argument("--c-su", type=float, default=500_000.0, help="热态启动费用 (元/次)。")
    parser.add_argument("--c-nl", type=float, default=15_000.0, help="空载费用 (元/h)。")
    parser.add_argument("--p-base", type=float, default=332.0, help="燃煤基准上网电价 (元/MWh)。")
    parser.add_argument(
        "--month",
        type=str,
        default=None,
        help="仅结算指定月份 (YYYYMM)；默认遍历全部月份。",
    )
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=None,
        help="可选：写出结算汇总 CSV（单月模式默认写到对应结果目录）。",
    )
    args = parser.parse_args()

    months = [args.month] if args.month else month_list

    for month_tag in months:
        results_dir = current_file.parent / "results_forecast_improve2_heuristic" / f"results_forecast_improve2_heuristic_{month_tag}"
        results_path = args.results or results_dir
        output_csv = args.output_csv or (results_dir / "summary_settlement.csv")

        rows = []
        for result_file in discover_result_files(results_path):
            rows.append(
                settle_fire_result_file(
                    result_path=result_file,
                    data_root=args.data_root,
                    delta_t=args.delta_t,
                    epsilon=args.epsilon,
                    c_su=args.c_su,
                    c_nl=args.c_nl,
                    p_base=args.p_base,
                )
            )

        if not rows:
            print(f"Skip {month_tag}: {results_path} 下没有找到 Fire_*_results.json")
            continue

        print(f"\n{'=' * 60}")
        print(f"Month: {month_tag}")
        print(f"{'=' * 60}")
        summary_rows = build_summary_rows(rows)
        print_summary_table(summary_rows)
        max_delta = max(abs(row["delta_vs_strategy_objective"]) for row in summary_rows)
        print(f"\n|settlement profit - strategy objective| 最大值: {max_delta:,.12f}")

        if output_csv is not None:
            write_summary_csv(summary_rows, output_csv)
            print(f"已写出汇总: {output_csv}")


if __name__ == "__main__":
    main()
