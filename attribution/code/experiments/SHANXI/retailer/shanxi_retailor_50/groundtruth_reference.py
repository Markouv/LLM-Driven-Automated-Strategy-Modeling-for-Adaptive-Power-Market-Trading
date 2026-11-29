"""Perfect-information references under the recorded experiment's bid bounds.

The original archive fixes both bid prices to 2000. The unrestricted reference
allows the same two equal-volume segments and 0--2000 price range as the adaptive
methods. Each hour is separable: enumerate 0, 1 or 2 cleared segments and all
breakpoints of the resulting convex piecewise-linear settlement cost.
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


import json
Path = _workspace.WorkspacePath

import numpy as np
import pandas as pd

from scenarios import DEFAULT_RUN
from summarize_all import independent_profit, check_decisions, mean_interval
from trading import ORIGINAL, parameters, load_strategy, settle, dispose


def perfect_information_bid(actual, upper):
    load, lt, da = (actual[:, :, i] for i in range(3))
    spread = lt - da
    pos, neg = np.maximum(spread, 0), np.maximum(-spread, 0)
    best_cost = np.full(load.shape, np.inf)
    best_q = np.zeros(load.shape)
    best_cleared_segments = np.zeros(load.shape, dtype=int)
    for cleared_segments in (0, 1, 2):
        fraction = cleared_segments / 2
        feasible = (lt > 0) if cleared_segments == 0 else ((lt <= 2000) if cleared_segments == 2 else ((lt > 0) & (lt <= 2000)))
        candidates = [np.zeros(load.shape), upper, .30 * load, 1.08 * load]
        if fraction:
            candidates += [.20 * load / fraction, .55 * load / fraction]
        for point in candidates:
            q = np.clip(point, 0, upper)
            clear = fraction * q
            cost = spread * clear
            cost += 1.5 * pos * np.maximum(.30 * load - q, 0)
            cost += 1.2 * neg * np.maximum(q - 1.08 * load, 0)
            cost += 1.1 * pos * np.maximum(.20 * load - clear, 0)
            cost += .9 * neg * np.maximum(clear - .55 * load, 0)
            better = feasible & (cost < best_cost)
            best_cost[better] = cost[better]
            best_q[better] = q[better]
            best_cleared_segments[better] = cleared_segments
    assert np.isfinite(best_cost).all()
    segments = np.repeat((best_q / 2)[:, :, None], 2, axis=2)
    prices = np.where(np.arange(2)[None, None, :] < best_cleared_segments[:, :, None], 2000., 0.)
    actual_cleared_segments = (prices >= lt[:, :, None]).sum(axis=2)
    assert np.array_equal(actual_cleared_segments, best_cleared_segments)
    return best_q, segments, prices, -best_cost.sum(axis=1)


def full_gurobi_reference(actual, upper):
    """Cross-check the finite enumeration with the original MILP minus C8."""
    code = (ORIGINAL / 'strategy_optimal.py').read_text()
    # C8 is the original strategy's fixed-price policy, not a common bid bound.
    before, remainder = code.split('    # C8:', 1)
    _, after = remainder.split('    # 价格成交一致性', 1)
    solve = load_strategy(before + '    # 价格成交一致性' + after)
    result = solve(parameters(actual, upper=upper))
    try:
        return settle(result, actual)['profit']
    finally:
        dispose(result)


def main():
    run = DEFAULT_RUN
    saved = _workspace.mapped_call(np.load, [0], run / 'truth.npz')
    actual, dates = saved['actual'], saved['dates']
    rows, daily_rows, archived_rows = [], [], []
    target = run / 'results' / 'groundtruth'
    target.mkdir(parents=True, exist_ok=True)
    archive_input_gap = dict(load=0., spread=0.)
    archive_settlement_gap = 0.
    for day, date in enumerate(dates):
        key = str(date).replace('-', '')
        source = ORIGINAL / f'results_forecast_optimal/results_forecast_optimal_{key[:6]}/Retailor_{key}_results.json'
        record = json.loads(source.read_text())
        archive_input_gap['load'] = max(archive_input_gap['load'], float(np.max(abs(np.asarray(record['Q_above'])/.6-actual[day,:,0]))))
        archive_input_gap['spread'] = max(archive_input_gap['spread'], float(np.max(abs(np.asarray(record['Delta_hat'])-(actual[day,:,1]-actual[day,:,2])))))
        profit = settle(record, actual[day])['profit']
        archive_settlement_gap = max(archive_settlement_gap, abs(profit+record['obj_value']))
        archived_rows.append(dict(date=str(date), profit=profit))
    assert max(archive_input_gap.values()) < 1e-6 and archive_settlement_gap < 1e-4
    check_gaps = []
    minimum_baseline_advantage = np.inf
    minimum_adaptive_advantage = np.inf
    for sid in range(1, 51):
        forecast = _workspace.mapped_call(np.load, [0], run/f'scenarios/formal/formal_{sid:03d}.npz')['forecast']
        upper = 1.2*forecast[:, :, 0]
        q, segments, prices, profit = perfect_information_bid(actual, upper)
        check_decisions(q, segments, prices, forecast)
        independent = independent_profit(q, segments, prices, actual)
        assert np.max(abs(profit-independent)) < 1e-4
        original_q = np.minimum(np.where(actual[:,:,1] > actual[:,:,2], .30*actual[:,:,0], 1.08*actual[:,:,0]), upper)
        capped_profit = independent_profit(original_q, np.repeat((original_q/2)[:,:,None], 2, axis=2), np.full(segments.shape, 2000.), actual)
        assert (profit >= capped_profit-1e-4).all()
        baseline = _workspace.mapped_call(pd.read_csv, [0], run/f'results/formal/baselines_{sid:03d}.csv')
        for method in ('fixed', 'rolling_stochastic'):
            frame = baseline.loc[baseline.method == method].sort_values('date')
            assert frame.date.tolist() == dates[7:].tolist()
            advantage = profit[7:]-frame.profit.to_numpy()
            assert advantage.min() >= -1e-4
            minimum_baseline_advantage = min(minimum_baseline_advantage, float(advantage.min()))
        for method in ('with_attribution', 'without_attribution'):
            for path in sorted((run/f'adaptive/formal/{sid:03d}/{method}').glob('week_*/realized_daily.csv')):
                frame = _workspace.mapped_call(pd.read_csv, [0], path)
                indices = np.searchsorted(dates, frame.date.to_numpy())
                assert np.array_equal(dates[indices], frame.date.to_numpy())
                advantage = profit[indices]-frame.profit.to_numpy()
                assert advantage.min() >= -1e-4, (sid, method, str(path), advantage.min())
                minimum_adaptive_advantage = min(minimum_adaptive_advantage, float(advantage.min()))
        if sid in (1, 15, 30, 50):
            for day in (7, 11, 13, 100, 200, 367):
                exact = full_gurobi_reference(actual[day], upper[day])
                gap = abs(exact-profit[day]); check_gaps.append(gap)
                assert gap < 1e-3, (sid, day, gap)
        rows.append(dict(scenario_id=sid, groundtruth_first_week=float(profit[7:14].sum()),
                         groundtruth_full_period=float(profit[7:].sum()),
                         original_capped_price_first_week=float(capped_profit[7:14].sum()),
                         original_capped_price_full_period=float(capped_profit[7:].sum())))
        daily_rows.extend(dict(scenario_id=sid, date=str(date), profit=float(value)) for date, value in zip(dates[7:], profit[7:]))
        _workspace.mapped_call(np.savez_compressed, [0], target/f'groundtruth_{sid:03d}.npz', Q_bid=q[7:], Q_bid_segment=segments[7:], P_bid=prices[7:], profit=profit[7:])
    totals = pd.DataFrame(rows)
    archived = pd.DataFrame(archived_rows)
    report = dict(definition='Perfect information, actual load/LT/DA prices, two equal-volume segments, prices in [0,2000], each scenario quantity bound 1.2 times its raw forecast load; independent original settlement',
        first_week=mean_interval(totals.groundtruth_first_week), full_period=mean_interval(totals.groundtruth_full_period),
        original_capped_price_same_bounds_first_week=mean_interval(totals.original_capped_price_first_week),
        original_capped_price_same_bounds_full_period=mean_interval(totals.original_capped_price_full_period),
        original_archive_first_week=float(archived.profit.iloc[7:14].sum()), original_archive_full_period=float(archived.profit.iloc[7:].sum()),
        archive_input_max_differences=archive_input_gap, archive_objective_settlement_max_difference=archive_settlement_gap,
        original_milp_without_fixed_price_constraint_checks=len(check_gaps), maximum_enumeration_milp_difference=max(check_gaps),
        minimum_daily_advantage_vs_baselines=minimum_baseline_advantage,
        minimum_daily_advantage_vs_completed_adaptive_results=minimum_adaptive_advantage,
        ci_scope='All scenarios share true prices/load; variation in this oracle comes only from forecast-dependent bid quantity bounds.',
        forecast_or_llm_api_calls=0)
    totals.to_csv(run/'groundtruth_reference_profit_by_scenario.csv', index=False)
    pd.DataFrame(daily_rows).to_csv(run/'groundtruth_reference_daily.csv', index=False)
    archived.to_csv(run/'groundtruth_original_archive_daily.csv', index=False)
    (run/'groundtruth_reference_report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2))
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
