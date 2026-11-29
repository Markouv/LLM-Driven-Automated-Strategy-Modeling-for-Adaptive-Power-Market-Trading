"""Recompute the three-day experiment's common-bound perfect-information ceiling.

Every scored scenario/day is solved by Gurobi using the actual load and both
actual prices as one certain outcome. The raw forecast determines only the
unchanged common quantity bound. No calibration, proposal author, or API is used.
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


import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import datetime
import json
Path = _workspace.WorkspacePath
import shutil
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd

from scenarios import DEFAULT_RUN
from gurobi_policy_replay_support import expected_two_price
from groundtruth_reference import perfect_information_bid
from summarize_all import check_decisions, independent_profit, mean_interval
from summarize_three_day_experiment import paired_interval
from trading import ORIGINAL, settle

HERE = Path(__file__).resolve().parent
EXPERIMENT = DEFAULT_RUN / 'agent_three_day_v1'
OUTPUT = EXPERIMENT / 'groundtruth_gurobi_v1'
COSTS = ('spread_cost', 'deficit_cost', 'excess_cost', 'dev_neg_cost', 'dev_pos_cost')
METHODS = ('groundtruth', 'with_attribution', 'without_attribution', 'fixed', 'rolling_stochastic')


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False))


def inputs(sid, base):
    with _workspace.mapped_call(np.load, [0], base / 'truth.npz', allow_pickle=False) as z:
        actual, dates = z['actual'][14:], z['dates'][14:]
    with _workspace.mapped_call(np.load, [0], base / f'scenarios/formal/formal_{sid:03d}.npz', allow_pickle=False) as z:
        forecast = z['forecast'][14:]
    assert actual.shape == forecast.shape == (354, 24, 3)
    assert str(dates[0]) == '2024-07-21' and str(dates[-1]) == '2025-07-09'
    return actual, dates, forecast, 1.2 * forecast[:, :, 0]


def solve_scenario(sid, base, output):
    base, output = Path(base), Path(output)
    actual, dates, forecast, upper = inputs(sid, base)
    dest = output / f'{sid:03d}'
    dest.mkdir(exist_ok=True)
    if (dest / 'completed.json').exists():
        with _workspace.mapped_call(np.load, [0], dest / 'inputs.npz', allow_pickle=False) as z:
            for key, value in dict(actual=actual, dates=dates, raw_forecast=forecast, upper=upper).items():
                assert np.array_equal(z[key], value), (sid, key, 'changed input')
        return json.loads((dest / 'completed.json').read_text())
    _workspace.mapped_call(np.savez_compressed, [0], dest / 'inputs.npz', actual=actual, dates=dates, raw_forecast=forecast, upper=upper)
    _, _, _, enumeration = perfect_information_bid(actual, upper)
    quantities, segments, prices, rows = [], [], [], []
    quality = 0.
    hourly_models = 0
    with (dest / 'solver_traces.jsonl').open('w') as traces:
        for day, date in enumerate(dates):
            # With one known LT price, 0/2000 quotes span every feasible
            # clearing pattern (zero, one or two equal-volume segments).
            solved = expected_two_price(actual[day], upper[day], actual[day:day+1],
                                        price_grid=np.array([0., 2000.]))
            settled = settle(solved, actual[day])
            assert abs(settled['profit'] + solved['obj_value']) < 1e-4
            assert abs(settled['profit'] - enumeration[day]) < 1e-4
            for trace in solved['solver_trace']:
                assert trace['status'] == 2
                assert all(p['status'] == 2 for p in trace['objective_passes'])
                quality = max(quality, *(trace[k] for k in ('max_constraint_violation',
                              'max_bound_violation', 'max_integer_violation')))
                hourly_models += 1
            traces.write(json.dumps(dict(date=str(date), traces=solved['solver_trace']),
                                    allow_nan=False) + '\n')
            quantities.append(solved['Q_bid']); segments.append(solved['Q_bid_segment'])
            prices.append(solved['P_bid'])
            rows.append(dict(scenario_id=sid, method='groundtruth', date=str(date),
                             profit=float(settled['profit']),
                             **{k: float(settled[k]) for k in COSTS},
                             objective_cny=float(solved['obj_value']),
                             enumeration_profit=float(enumeration[day])))
    q, seg, price = map(np.asarray, (quantities, segments, prices))
    check_decisions(q, seg, price, forecast)
    frame = pd.DataFrame(rows)
    independent = independent_profit(q, seg, price, actual)
    error = float(np.max(abs(independent - frame.profit.to_numpy())))
    assert error < 1e-4 and hourly_models == 354 * 24
    _workspace.mapped_call(np.savez_compressed, [0], dest / 'decisions.npz', dates=dates, Q_bid=q, Q_bid_segment=seg, P_bid=price)
    frame.to_csv(dest / 'daily.csv', index=False)
    report = dict(scenario_id=sid, status='completed', days=354, daily_gurobi_solves=354,
                  hourly_models=hourly_models, objective_passes=2 * hourly_models,
                  max_solution_violation=quality, independent_settlement_max_error_cny=error,
                  enumeration_max_profit_error_cny=float(abs(frame.profit-frame.enumeration_profit).max()),
                  external_api_calls=0)
    write_json(dest / 'completed.json', report)
    return report


def summarize(base, experiment, output):
    reports = [json.loads((output / f'{sid:03d}/completed.json').read_text()) for sid in range(1, 51)]
    gt = pd.concat([_workspace.mapped_call(pd.read_csv, [0], output / f'{sid:03d}/daily.csv') for sid in range(1, 51)], ignore_index=True)
    assert len(gt) == 17700 and not gt.duplicated(['scenario_id', 'date']).any()
    old = _workspace.mapped_call(pd.read_csv, [0], base / 'groundtruth_reference_daily.csv')
    reference = gt.merge(old[['scenario_id', 'date', 'profit']], on=['scenario_id', 'date'],
                         suffixes=('', '_archived'), validate='one_to_one')
    assert len(reference) == 17700
    archive_error = float(abs(reference.profit-reference.profit_archived).max())
    assert archive_error < 1e-4
    four = _workspace.mapped_call(pd.read_csv, [0], experiment / 'comparison_daily.csv')
    assert len(four) == 70800 and set(four.method) == set(METHODS[1:])
    joined = four.merge(gt[['scenario_id', 'date', 'profit']].rename(columns={'profit': 'groundtruth_profit'}),
                        on=['scenario_id', 'date'], validate='many_to_one')
    assert len(joined) == 70800 and (joined.groundtruth_profit-joined.profit >= -1e-4).all()
    five = pd.concat([four[['scenario_id', 'method', 'date', 'profit', *COSTS]],
                      gt[['scenario_id', 'method', 'date', 'profit', *COSTS]]], ignore_index=True)
    assert (five.groupby(['scenario_id', 'method']).size() == 354).all()
    assert len(five) == 88500 and not five.duplicated(['scenario_id', 'method', 'date']).any()
    totals = five.groupby(['scenario_id', 'method']).profit.sum().unstack().reindex(columns=METHODS)
    assert totals.shape == (50, 5) and np.isfinite(totals.to_numpy()).all()
    common = dict(days=354, start_date='2024-07-21', end_date='2025-07-09', unit='CNY')
    summary = pd.DataFrame([dict(**common, method=m, **mean_interval(totals[m])) for m in METHODS])
    paired = pd.DataFrame([dict(**common, comparison=f'groundtruth_minus_{m}',
                    **paired_interval((totals.groundtruth-totals[m]).to_numpy())) for m in METHODS[1:]])
    saved = _workspace.mapped_call(pd.read_csv, [0], experiment / 'full_period_profit_summary.csv').set_index('method')
    for row in summary.itertuples():
        if row.method != 'groundtruth':
            for key in ('mean_profit', 'ci95_low', 'ci95_high'):
                assert abs(getattr(row, key)-saved.loc[row.method, key]) < 1e-6
    gt.to_csv(output / 'groundtruth_daily.csv', index=False)
    five.to_csv(output / 'five_method_daily.csv', index=False)
    totals.to_csv(output / 'profit_by_scenario.csv')
    summary.to_csv(output / 'five_method_profit_summary.csv', index=False)
    paired.to_csv(output / 'groundtruth_paired_profit_gaps.csv', index=False)
    report = dict(status='completed', completed_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(),
        **common, scenarios=50, daily_gurobi_solves=17700, hourly_models=sum(x['hourly_models'] for x in reports),
        objective_passes=sum(x['objective_passes'] for x in reports),
        max_solution_violation=max(x['max_solution_violation'] for x in reports),
        independent_settlement_max_error_cny=max(x['independent_settlement_max_error_cny'] for x in reports),
        enumeration_max_profit_error_cny=max(x['enumeration_max_profit_error_cny'] for x in reports),
        archived_groundtruth_max_profit_error_cny=archive_error,
        minimum_daily_headroom_over_four_methods_cny=float((joined.groundtruth_profit-joined.profit).min()),
        actual_inputs='Actual load, actual LT price and actual DA price; one certain outcome per day.',
        common_constraints='Raw forecast load times 1.2 quantity upper bound, two equal-volume segments, bid prices in [0,2000].',
        price_representation='Endpoint quotes 0/2000 span all feasible clearing patterns for one known LT price; no economic restriction relative to continuous allowed quotes.',
        interval='Mean cumulative profit, two-sided Student t interval over 50 complete trajectories, df=49.',
        interval_variation='True load/prices are identical across trajectories; oracle variation comes only from their unchanged forecast-dependent quantity bounds.',
        interpretation='Perfect-information ceiling; does not depend on a 3-day or 7-day learning window and is not an implementable forecasting strategy.',
        settlement='Negative unchanged five-component settlement; excludes common fixed retail revenue.',
        earlier_results_modified=False, external_api_calls=0,
        groundtruth_summary=summary.iloc[0].to_dict())
    write_json(output / 'completion.json', report)
    print(json.dumps(report, ensure_ascii=False, indent=2), flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base-run', type=Path, default=DEFAULT_RUN)
    p.add_argument('--experiment', type=Path, default=EXPERIMENT)
    p.add_argument('--output', type=Path, default=OUTPUT)
    p.add_argument('--workers', type=int, default=6)
    p.add_argument('--scenarios', type=int, nargs='+', default=list(range(1, 51)))
    args = p.parse_args()
    assert 1 <= args.workers <= 6 and set(args.scenarios) <= set(range(1, 51))
    assert args.output.resolve() not in {args.base_run.resolve(), args.experiment.resolve()}
    done = json.loads((args.experiment / 'completion.json').read_text())
    assert done['status'] == 'completed' and done['scored_days'] == 354 and done['scenario_count'] == 50
    args.output.mkdir(parents=True, exist_ok=True)
    snapshot = args.output / 'source_snapshot'; snapshot.mkdir(exist_ok=True)
    for name in ('run_three_day_groundtruth.py', 'gurobi_policy_replay_support.py', 'policy_replay_support.py',
                 'groundtruth_reference.py', 'trading.py', 'summarize_all.py', 'summarize_three_day_experiment.py', 'scenarios.py'):
        src, dest = HERE / name, snapshot / name
        if dest.exists():
            assert dest.read_bytes() == src.read_bytes(), f'Changed source: {name}; use a new output directory.'
        else:
            _workspace.mapped_call(shutil.copy2, [0, 1], src, dest)
    if not (snapshot / 'original_settlement.py').exists():
        _workspace.mapped_call(shutil.copy2, [0, 1], ORIGINAL / 'settlement.py', snapshot / 'original_settlement.py')
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        futures = [pool.submit(solve_scenario, sid, args.base_run, args.output) for sid in sorted(set(args.scenarios))]
        for f in as_completed(futures):
            report = f.result()
            print(f"scenario={report['scenario_id']:03d} status=completed days=354", flush=True)
    if all((args.output / f'{sid:03d}/completed.json').exists() for sid in range(1, 51)):
        summarize(args.base_run, args.experiment, args.output)
    else:
        print('Partial scenario execution only; full-period population tables not generated.', flush=True)


if __name__ == '__main__':
    main()
