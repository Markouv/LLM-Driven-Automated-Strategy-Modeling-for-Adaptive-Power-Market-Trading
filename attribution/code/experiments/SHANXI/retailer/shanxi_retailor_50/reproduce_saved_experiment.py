"""Reproduce frozen-policy transactions and statistics in a NEW directory.

No proposal authoring, external model API, resume markers, or old profits are
used to select decisions. Sample mode reruns both branches' four-day gates and
their complete deployment weeks, plus the unchanged fixed/rolling baselines.
All modes also independently settle every saved decision and rebuild all CIs.
Full mode additionally reruns all 5,200 gates/deployments; it is intentionally
explicit because it is much slower. Existing experiment directories are inputs.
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
from contextlib import redirect_stdout
from datetime import datetime
import importlib.metadata
import io
Path = _workspace.WorkspacePath
import shutil
import sys
import time
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd

from scenarios import DEFAULT_RUN
from audit_full_policy_replay import (
    OUT, BRANCHES, METHODS, COSTS, MONEY_TOL, require, same, close,
    read_json, write_json, settlement_components, checked_policy,
)
from summarize_all import check_decisions, mean_interval
from summarize_full_policy_replay import statistical_tables

HERE = Path(__file__).resolve().parent
DEFAULT_CASES = ((1, 1), (50, 3), (17, 4), (1, 9), (1, 10), (36, 14),
                 (26, 15), (26, 16), (17, 33), (2, 46), (50, 52))
SAMPLE_REASONS = (
    'first-week warmup validation', 'reused third-week policies',
    'first new continuation week', 'without-attribution fixed fallback',
    'with-attribution fixed fallback', 'previous numerical-focus repair',
    'zero current load forecast', 'zero historical load forecast',
    'later-period zero historical forecast', 'previous interrupted solve',
    'final four-day partial week',
)


def environment_record():
    return dict(python=sys.version.split()[0], python_executable=sys.executable,
        **{name: importlib.metadata.version(name) for name in ('numpy', 'pandas', 'scipy', 'gurobipy')})


def compare_tables(actual, expected, keys, label):
    a, b = actual.set_index(keys).sort_index(), expected.set_index(keys).sort_index()
    require(a.index.is_unique and b.index.is_unique, f'{label}: duplicate keys')
    require(a.index.equals(b.index), f'{label}: row coverage differs')
    require(set(a.columns) == set(b.columns), f'{label}: columns differ')
    errors = {}
    for column in a.columns:
        if pd.api.types.is_numeric_dtype(a[column]) and not pd.api.types.is_bool_dtype(a[column]):
            errors[column] = close(a[column].to_numpy(), b[column].to_numpy(), f'{label}: {column}')
        else:
            same(a[column].to_numpy(), b[column].to_numpy(), f'{label}: {column}')
    return errors


def preflight(source, base, output):
    """Report required local dependencies, without inspecting credentials."""
    from trading import ORIGINAL
    for path in (base/'truth.npz', source/'protocol.json'):
        require(path.is_file(), f'Missing required input: {path}')
    versions = environment_record()
    recorded = read_json(source/'environment_versions.json')
    expected = {k: recorded[k] for k in ('python', 'numpy', 'pandas', 'scipy')}
    expected['gurobipy'] = '.'.join(map(str, recorded['gurobi']))
    matches = {key: versions[key] == value for key, value in expected.items()}
    snapshot_checks = []
    for path in sorted((source/'source_snapshot').iterdir()):
        if path.suffix not in ('.py', '.mjs'):
            continue
        live = ORIGINAL/path.name.removeprefix('original_') if path.name.startswith('original_') else HERE/path.name
        if not live.is_file():
            continue  # Archived submission scripts are not replay runtime dependencies.
        preserved = _workspace.original_source_path(live)
        same_bytes = preserved.read_bytes() == path.read_bytes()
        require(same_bytes, f'Preserved source differs from the experiment snapshot: {preserved}')
        snapshot_checks.append(dict(file=path.name, same_bytes=True,
                                    comparison_source=str(preserved), active_source=str(live)))
    # Store only the code actually used by this replay, not author-script copies.
    snap = output/'source_snapshot'; snap.mkdir()
    for name in ('reproduce_saved_experiment.py', 'scenarios.py', 'trading.py',
                 'run_gurobi_policy_replay.py', 'run_policy_replay.py',
                 'gurobi_policy_replay_support.py', 'policy_replay_support.py',
                 'full_replay_support.py', 'verify_full_baselines.py',
                 'audit_full_policy_replay.py', 'summarize_full_policy_replay.py',
                 'summarize_all.py', 'economic_revision.py', 'without_attribution_revision.py'):
        _workspace.mapped_call(shutil.copy2, [0, 1], HERE/name, snap/name)
    for name in ('strategy_old.py', 'settlement.py'):
        _workspace.mapped_call(shutil.copy2, [0, 1], ORIGINAL/name, snap/('original_'+name))
    result = dict(status='passed', environment=versions, recorded_versions=expected,
        version_matches=matches, all_recorded_versions_match=all(matches.values()),
        snapshot_comparisons=snapshot_checks, external_api_calls=0)
    write_json(output/'preflight.json', result)
    return result


def settle_all_saved_decisions(source, base, output):
    """Rebuild every profit from saved bids and actual market data, not CSV profit."""
    with _workspace.mapped_call(np.load, [0], base/'truth.npz', allow_pickle=False) as z:
        actual, dates = z['actual'], z['dates'].astype(str)
    require(actual.shape == (368, 24, 3), 'Expected 368 days including warmup')
    same(dates, pd.date_range('2024-07-07', '2025-07-09').strftime('%Y-%m-%d'), 'Actual calendar')
    frames = []; maximum = 0.; policies = 0
    for sid in range(1, 51):
        with _workspace.mapped_call(np.load, [0], base/f'scenarios/formal/formal_{sid:03d}.npz', allow_pickle=False) as z:
            forecast = z['forecast']
        require(forecast.shape == actual.shape, 'Forecast coverage')
        for method in METHODS:
            if method in BRANCHES:
                decisions, old_frames = [], []
                for week in range(1, 53):
                    folder = source/method/f'{sid:03d}'/f'week_{week:02d}'
                    checked_policy((folder/'proposal.py').read_text())
                    checked_policy((folder/'accepted_strategy.py').read_text()); policies += 1
                    decisions.extend(read_json(folder/'decisions.json'))
                    old_frames.append(_workspace.mapped_call(pd.read_csv, [0], folder/'realized_daily.csv'))
                same([d['date'] for d in decisions], dates[7:], 'Adaptive decision dates')
                q, seg, p = (np.asarray([d[key] for d in decisions]) for key in ('Q_bid', 'Q_bid_segment', 'P_bid'))
                archived = pd.concat(old_frames).sort_values('date')
            else:
                with _workspace.mapped_call(np.load, [0], base/f'results/formal/baseline_bids_{sid:03d}.npz', allow_pickle=False) as z:
                    q = z[method]
                seg = np.repeat(q[:, :, None]/2, 2, axis=2); p = np.full(seg.shape, 2000.)
                archive = _workspace.mapped_call(pd.read_csv, [0], base/f'results/formal/baselines_{sid:03d}.csv')
                archived = archive[archive.method == method].sort_values('date')
            same(archived.date.to_numpy(), dates[7:], 'Archived result dates')
            check_decisions(q, seg, p, forecast[7:])
            values = settlement_components(q, seg, p, actual[7:])
            for key, value in values.items():
                maximum = max(maximum, close(value, archived[key].to_numpy(), f'{sid}/{method}: {key}'))
            frames.append(pd.DataFrame(dict(scenario_id=sid, method=method, date=dates[7:],
                week=np.arange(361)//7+1, **values)))
    daily = pd.concat(frames, ignore_index=True)
    require(len(daily) == 72200 and not daily.duplicated(['scenario_id', 'method', 'date']).any(), 'All method days')
    daily.to_csv(output/'resettled_daily.csv', index=False)
    summary, pairs, scenes, pair_scenes = statistical_tables(daily)
    definitions = (
        ('four_method_profit_summary.csv', summary, ['scope', 'method']),
        ('paired_profit_comparisons.csv', pairs, ['scope', 'comparison']),
        ('four_method_profit_by_scenario.csv', scenes, ['scope', 'scenario_id']),
        ('paired_profit_by_scenario.csv', pair_scenes, ['scope', 'scenario_id', 'left', 'right']),
    )
    table_errors = {}
    for name, frame, keys in definitions:
        table_errors[name] = compare_tables(frame, _workspace.mapped_call(pd.read_csv, [0], source/name), keys, name)
        frame.to_csv(output/name, index=False)
    full = scenes[scenes.scope == 'full_period'].set_index('scenario_id')
    full.to_csv(output/'full_period_profit_by_scenario.csv')
    # Independently recompute the primary paired interval using the earlier
    # implementation. This detects accidentally using separate-method CIs.
    independent = mean_interval((full.with_attribution-full.without_attribution).to_numpy())
    primary = pairs[(pairs.scope == 'full_period') & pairs.primary].iloc[0]
    for key, value in independent.items(): close(primary[key], value, f'Independent paired CI {key}')
    result = dict(status='passed', source='Saved bids plus actual prices/load; archived profit is comparison only',
        method_days_resettled=len(daily), complete_trajectories=200, proposal_sources_checked=policies,
        max_daily_settlement_difference_cny=maximum, statistics_differences=table_errors,
        method_summary_rows=len(summary), paired_summary_rows=len(pairs), gurobi_solves=0,
        external_api_calls=0, full_period_summary=summary[summary.scope == 'full_period'].to_dict('records'),
        full_period_paired_comparisons=pairs[pairs.scope == 'full_period'].to_dict('records'))
    write_json(output/'statistics_reproduction.json', result)
    return result


def compare_optimizer_inputs(fresh, archived):
    with _workspace.mapped_call(np.load, [0], fresh, allow_pickle=False) as a, _workspace.mapped_call(np.load, [0], archived, allow_pickle=False) as b:
        require(set(a.files) == set(b.files), 'Optimizer input field coverage')
        for key in a.files:
            same(a[key], b[key], f'Frozen policy reconstructed optimizer input {key}')


def replay_case(task):
    source, base, output, sid, week = task
    source, base, output = Path(source), Path(base), Path(output)
    import gurobipy as gp
    import gurobi_policy_replay_support as gurobi
    from run_gurobi_policy_replay import load_policy, execute
    from trading import load_strategy, parameters, validate_decision, settle, dispose
    from verify_full_baselines import solve_sample_average_with_trace, check_rolling_expression_copy, model_trace
    started = time.perf_counter()
    with redirect_stdout(io.StringIO()): gp.setParam('OutputFlag', 0)
    check_rolling_expression_copy()
    with _workspace.mapped_call(np.load, [0], base/'truth.npz', allow_pickle=False) as z:
        actual, dates = z['actual'], z['dates'].astype(str)
    with _workspace.mapped_call(np.load, [0], base/f'scenarios/formal/formal_{sid:03d}.npz', allow_pickle=False) as z:
        forecast = z['forecast']
    start, end = 7*week, min(7*week+7, len(dates))
    validation_days = list(range(start-4, start))
    deployment_days = list(range(start, end))
    dest = output/'replays'/f'{sid:03d}'/f'week_{week:02d}'
    dest.mkdir(parents=True, exist_ok=False)
    _workspace.mapped_call(np.savez_compressed, [0], dest/'market_inputs.npz', forecast=forecast[start-7:end],
        actual=actual[start-7:end], dates=dates[start-7:end])
    original = load_strategy(source/'source_snapshot/original_strategy_old.py', f'reproduce_fixed_{sid}_{week}')
    baseline_archive = _workspace.mapped_call(pd.read_csv, [0], base/f'results/formal/baselines_{sid:03d}.csv').set_index(['method', 'date'])
    with _workspace.mapped_call(np.load, [0], base/f'results/formal/baseline_bids_{sid:03d}.npz', allow_pickle=False) as z:
        archived_bids = {m: z[m] for m in METHODS[2:]}
    fixed_profits = {}; baseline_rows = []; baseline_traces = []; baseline_bids = []
    comparisons = []; gates = []; adaptive_rows = []
    for day in validation_days+deployment_days:
        params = parameters(forecast[day]); date = str(dates[day])
        for method in (('fixed',) if day < start else METHODS[2:]):
            outcomes = forecast[day:day+1] if method == 'fixed' else np.maximum(
                forecast[day][None]-(forecast[day-7:day]-actual[day-7:day]), 0.)
            result = original(params) if method == 'fixed' else solve_sample_average_with_trace(params, outcomes)
            try:
                validate_decision(result, params); trace = model_trace(result.get('_model'))
                values = settle(result, actual[day]); q, seg, price = (result[k] for k in ('Q_bid', 'Q_bid_segment', 'P_bid'))
                independent = settlement_components(q, seg, price, actual[day])
                for key in independent: close(values[key], independent[key], f'Baseline independent {key}')
                physical = float(settlement_components(q, seg, price, outcomes)['total_settlement'].mean())
                close(trace['objective_cny'], physical, 'Baseline physical objective')
                diff = qdiff = None
                if day >= 7:
                    old = baseline_archive.loc[(method, date)]
                    for key in independent: close(values[key], old[key], f'Baseline archive {key}')
                    diff = float(values['profit']-old.profit)
                    qdiff = close(q, archived_bids[method][day-7], 'Baseline archived quantity', atol=1e-6)
                if method == 'fixed': fixed_profits[day] = values['profit']
                baseline_rows.append(dict(scenario_id=sid, week=week, method=method, date=date,
                    stage='validation_reference' if day < start else 'deployment', **values))
                baseline_bids.append(dict(method=method, date=date, Q_bid=q, Q_bid_segment=seg, P_bid=price))
                baseline_traces.append(dict(method=method, date=date, profit_difference_cny=diff,
                    max_quantity_difference=qdiff, history_days=0 if method == 'fixed' else 7, **trace))
            finally: dispose(result)
    pd.DataFrame(baseline_rows).to_csv(dest/'baseline_daily.csv', index=False)
    write_json(dest/'baseline_decisions.json', baseline_bids)
    write_json(dest/'baseline_solver_trace.json', baseline_traces)
    for branch in BRANCHES:
        old_dir = source/branch/f'{sid:03d}'/f'week_{week:02d}'
        branch_dir = dest/branch; branch_dir.mkdir()
        _workspace.mapped_call(shutil.copy2, [0, 1], old_dir/'proposal.py', branch_dir/'proposal.py')
        candidate = load_policy(branch_dir/'proposal.py')
        old_validation = _workspace.mapped_call(pd.read_csv, [0], old_dir/'validation_daily.csv').set_index('date')
        old_deployment = _workspace.mapped_call(pd.read_csv, [0], old_dir/'realized_daily.csv').set_index('date')
        old_decisions = {r['date']: r for r in read_json(old_dir/'decisions.json')}
        validation = []; decisions = []; realized = []

        def solve_and_compare(solver, day, stage):
            date = str(dates[day]); hist_start = start-7 if stage == 'validation' else day-7
            params = parameters(forecast[day], forecast[hist_start:day], actual[hist_start:day])
            result, enum, comparison = execute(solver, params, branch_dir, stage, date)
            values = settle(result, actual[day]); independent = settlement_components(
                result['Q_bid'], result['Q_bid_segment'], result['P_bid'], actual[day])
            for key in independent: close(values[key], independent[key], 'Adaptive independent '+key)
            stem = f'{stage}_{date}'
            compare_optimizer_inputs(branch_dir/f'{stem}_solver_inputs.npz', old_dir/f'{stem}_solver_inputs.npz')
            saved_trace = read_json(old_dir/f'{stem}_solver_trace.json')
            old_profit = old_validation.loc[date, 'candidate_profit'] if stage == 'validation' else old_deployment.loc[date, 'profit']
            close(values['profit'], old_profit, 'Fresh adaptive profit versus original')
            close(result['obj_value'], saved_trace['gurobi_objective_cny'], 'Fresh adaptive objective versus original')
            qdiff = close(result['Q_bid'], saved_trace['gurobi_Q_bid'], 'Fresh adaptive Q', atol=1e-6)
            pdiff = close(result['P_bid'], saved_trace['gurobi_P_bid'], 'Fresh adaptive prices', atol=1e-6)
            if stage == 'deployment':
                for key in ('Q_bid', 'Q_bid_segment', 'P_bid'):
                    close(result[key], old_decisions[date][key], 'Archived decision '+key, atol=1e-6)
                for key in independent: close(values[key], old_deployment.loc[date, key], 'Archived cost '+key)
            comparison.update(scenario_id=sid, week=week, method=branch,
                profit_difference_cny=values['profit']-settle(enum, actual[day])['profit'],
                archived_profit_difference_cny=float(values['profit']-old_profit),
                archived_objective_difference_cny=float(result['obj_value']-saved_trace['gurobi_objective_cny']),
                archived_max_quantity_difference=qdiff, archived_max_price_difference=pdiff,
                hourly_models=len(result['solver_trace']), optimizer_inputs_equal=True)
            comparisons.append(comparison)
            return result, values

        for day in validation_days:
            result, values = solve_and_compare(candidate, day, 'validation')
            close(fixed_profits[day], old_validation.loc[str(dates[day]), 'fixed_profit'], 'Fresh fixed validation reference')
            validation.append(dict(date=str(dates[day]), history_days=day-(start-7),
                candidate_profit=values['profit'], fixed_profit=fixed_profits[day], gain_vs_fixed=values['profit']-fixed_profits[day]))
        gains = np.array([r['gain_vs_fixed'] for r in validation])
        passed = bool(gains.sum() > .01 and (gains >= -.01).sum() >= 3)
        old_gate = read_json(old_dir/'economic_acceptance.json')
        require(passed == old_gate['passed'], 'Fresh historical acceptance changed')
        close(gains.sum(), old_gate['cumulative_gain_vs_fixed_cny'], 'Fresh gate total')
        gate = dict(scenario_id=sid, week=week, branch=branch, passed=passed,
            archived_passed=old_gate['passed'], acceptance_changed=False,
            cumulative_gain_vs_fixed_cny=float(gains.sum()), noninferior_days=int((gains >= -.01).sum()))
        gates.append(gate); write_json(branch_dir/'economic_acceptance.json', gate)
        pd.DataFrame(validation).to_csv(branch_dir/'validation_daily.csv', index=False)
        # Decide again from the fresh gate. Do not merely load the old deployed code.
        accepted_source = (branch_dir/'proposal.py').read_text() if passed else (
            'from gurobi_policy_replay_support import fixed\n\ndef solve_strategy(params):\n    return fixed(params)\n')
        (branch_dir/'accepted_strategy.py').write_text(accepted_source)
        solver = candidate if passed else gurobi.fixed
        for day in deployment_days:
            result, values = solve_and_compare(solver, day, 'deployment')
            row = dict(scenario_id=sid, method=branch, week=week, date=str(dates[day]), **values)
            realized.append(row); adaptive_rows.append(row)
            decisions.append(dict(date=str(dates[day]), **{k: result[k] for k in ('Q_bid', 'Q_bid_segment', 'P_bid')}))
        pd.DataFrame(realized).to_csv(branch_dir/'realized_daily.csv', index=False)
        write_json(branch_dir/'decisions.json', decisions)
    pd.DataFrame(comparisons).to_csv(dest/'adaptive_comparisons.csv', index=False)
    scored = pd.concat([pd.DataFrame(adaptive_rows), pd.DataFrame(baseline_rows).query("stage == 'deployment'")], ignore_index=True)
    scored.to_csv(dest/'four_method_daily.csv', index=False)
    info = dict(status='passed', scenario_id=sid, week=week, accepted=sum(g['passed'] for g in gates),
        fixed_fallbacks=sum(not g['passed'] for g in gates), acceptance_changes=0,
        adaptive_daily_solves=len(comparisons), adaptive_hourly_models=24*len(comparisons),
        adaptive_objective_passes=48*len(comparisons), baseline_daily_solves=len(baseline_traces),
        scored_method_days=len(scored), all_optimizer_inputs_equal=True,
        max_adaptive_profit_difference_cny=max(abs(c['archived_profit_difference_cny']) for c in comparisons),
        max_adaptive_objective_difference_cny=max(abs(c['archived_objective_difference_cny']) for c in comparisons),
        max_quantity_difference=max(c['archived_max_quantity_difference'] for c in comparisons),
        max_price_difference=max(c['archived_max_price_difference'] for c in comparisons),
        max_baseline_profit_difference_cny=max(abs(t['profit_difference_cny'] or 0.) for t in baseline_traces),
        external_api_calls=0, seconds=round(time.perf_counter()-started, 3))
    write_json(dest/'completed.json', info)
    return info


def parse_case(value):
    try:
        sid, week = map(int, value.split(':'))
        if 1 <= sid <= 50 and 1 <= week <= 52: return sid, week
    except ValueError:
        pass
    raise argparse.ArgumentTypeError('Use SCENARIO:WEEK, with scenario 1..50 and week 1..52')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-run', type=Path, default=OUT)
    parser.add_argument('--base-run', type=Path, default=DEFAULT_RUN)
    parser.add_argument('--output', type=Path, required=True, help='A NEW directory outside the original experiment')
    parser.add_argument('--mode', choices=('statistics', 'sample', 'full'), default='sample')
    parser.add_argument('--case', type=parse_case, action='append', help='Repeatable SCENARIO:WEEK; sample mode only')
    parser.add_argument('--workers', type=int, default=4)
    args = parser.parse_args()
    source, base, output = (p.expanduser().resolve() for p in (args.source_run, args.base_run, args.output))
    require(not output.is_relative_to(source) and not output.is_relative_to(base),
        'Output must be outside all original experiment results')
    require(not output.exists(), 'Use a new output directory; this runner never skips completed solves')
    require(args.workers >= 1, 'workers must be positive')
    require(not args.case or args.mode == 'sample', '--case is only available in sample mode')
    cases = ([(s, w) for s in range(1, 51) for w in range(1, 53)] if args.mode == 'full' else
             list(args.case or DEFAULT_CASES) if args.mode == 'sample' else [])
    require(len(cases) == len(set(cases)), 'Duplicate scenario-week samples')
    output.mkdir(parents=True)
    write_json(output/'protocol.json', dict(mode=args.mode, source_run=str(source), base_run=str(base),
        scope='Frozen existing forecast scenarios and submitted policies; no new authoring',
        cases=[dict(scenario_id=s, week=w) for s, w in cases], default_case_reasons=list(SAMPLE_REASONS),
        sample_selection='Coverage of time boundaries, fallback, zero forecasts and prior technical incidents; not profit-ranked',
        historical_window_days=7, proposal_design_days=3, validation_days=4, external_api_calls=0,
        date=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat()))
    try:
        preflight(source, base, output)
        stats = settle_all_saved_decisions(source, base, output)
        print(f'Resettled {stats["method_days_resettled"]} saved method-days; all summary tables agree.', flush=True)
        results = []
        if cases:
            with ProcessPoolExecutor(max_workers=args.workers) as pool:
                jobs = [pool.submit(replay_case, (str(source), str(base), str(output), sid, week)) for sid, week in cases]
                for job in as_completed(jobs):
                    row = job.result(); results.append(row)
                    print(f'Resolved case {len(results)}/{len(cases)}: scene {row["scenario_id"]:03d}, week {row["week"]:02d}', flush=True)
            pd.DataFrame(results).sort_values(['scenario_id', 'week']).to_csv(output/'replay_case_summary.csv', index=False)
        if args.mode == 'full':
            fresh = pd.concat([_workspace.mapped_call(pd.read_csv, [0], output/'replays'/f'{s:03d}'/f'week_{w:02d}'/'four_method_daily.csv') for s, w in cases], ignore_index=True)
            summary, pairs, scenes, paired = statistical_tables(fresh)
            for name, table, keys in (
                ('four_method_profit_summary.csv', summary, ['scope', 'method']),
                ('paired_profit_comparisons.csv', pairs, ['scope', 'comparison']),
                ('four_method_profit_by_scenario.csv', scenes, ['scope', 'scenario_id']),
                ('paired_profit_by_scenario.csv', paired, ['scope', 'scenario_id', 'left', 'right']),
            ):
                compare_tables(table, _workspace.mapped_call(pd.read_csv, [0], source/name), keys, 'Fresh Gurobi '+name)
                table.to_csv(output/('fresh_gurobi_'+name), index=False)
        completion = dict(status='passed', mode=args.mode, full_saved_decision_resettlement=True,
            full_fresh_optimization=args.mode == 'full', scenario_week_pairs_resolved=len(results),
            branch_updates_resolved=2*len(results), acceptance_changes=sum(r['acceptance_changes'] for r in results),
            adaptive_daily_solves=sum(r['adaptive_daily_solves'] for r in results),
            baseline_daily_solves=sum(r['baseline_daily_solves'] for r in results),
            external_api_calls=0, original_result_files_written=0,
            limitation='Fresh optimization covers the selected sample unless mode is full; statistics always cover all 50 trajectories and 361 days.')
        write_json(output/'completion.json', completion)
        print(completion, flush=True)
    except Exception as exc:
        write_json(output/'failure.json', dict(type=type(exc).__name__, message=str(exc)))
        raise


if __name__ == '__main__':
    main()
