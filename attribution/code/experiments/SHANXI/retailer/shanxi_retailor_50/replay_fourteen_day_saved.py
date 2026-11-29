"""Inspect or independently replay saved fourteen-day strategies from any cwd.

Inspection is the default and never imports Gurobi or writes files. Explicit
--execute replays frozen proposals in a new output directory with the original
local Gurobi backend, within-window expanding calibration and six-day/eight-day chronology.
No author is invoked and no original execution artifact is modified. Standard
output contains coverage and numerical differences only, never profit rankings.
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
from datetime import datetime
from importlib.metadata import version
Path = _workspace.WorkspacePath
import json
import platform
import shutil
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd

from audit_fourteen_day_experiment import OUT, BRANCHES, SCENARIOS, FIXED_SOURCE, bounds, passes_gate
from audit_full_policy_replay import require, read_json, write_json, close, same, checked_policy, settlement_components
from scenarios import DEFAULT_RUN, ROOT

HERE = Path(__file__).resolve().parent
RUNTIME_SOURCES = (
    'run_gurobi_policy_replay.py', 'run_policy_replay.py', 'trading.py', 'scenarios.py',
    'gurobi_policy_replay_support.py', 'policy_replay_support.py', 'full_replay_support.py',
    'economic_revision.py', 'without_attribution_revision.py', 'summarize_all.py',
)
CASE_FILES = (
    'completed.json', 'agent_input.json', 'agent_decision.json', 'proposal.py', 'accepted_strategy.py',
    'previous_strategy.py', 'previous_proposal.py', 'proposal_inputs.npz',
    'historical_validation_inputs.npz', 'economic_acceptance.json', 'validation_daily.csv',
    'realized_daily.csv', 'decisions.json', 'solver_comparison.csv',
)


def selected_cases(branches, scenarios, weeks):
    require(branches and len(set(branches)) == len(branches) and set(branches) <= set(BRANCHES), 'Unique valid branches')
    require(scenarios and len(set(scenarios)) == len(scenarios) and set(scenarios) <= set(SCENARIOS), 'Unique valid scenario IDs')
    require(weeks and len(set(weeks)) == len(weeks) and set(weeks) <= set(range(1, 52)), 'Unique valid weeks')
    return [(branch, sid, week) for week in sorted(weeks) for branch in branches for sid in sorted(scenarios)]


def case_path(root, branch, sid, week):
    return root/branch/f'{sid:03d}'/f'week_{week:02d}'


def inspect(run, base_run, cases):
    """Only structure, code provenance, and completion metadata are inspected."""
    protocol = read_json(run/'protocol.json')
    require(protocol['scored_days'] == 354 and protocol['scored_weeks'] == 51
            and protocol['proposal_history_days'] == 6 and protocol['validation_history_days'] == 8
            and protocol['calibration_days'] == 7, 'Saved fourteen-day protocol')
    missing_sources, changed_sources = [], []
    for name in RUNTIME_SOURCES:
        snapshot = run/'source_snapshot'/_workspace.archived_source_name(name)
        if not snapshot.exists():
            missing_sources.append(name)
        elif snapshot.read_bytes() != _workspace.original_source_path(HERE/name).read_bytes():
            changed_sources.append(name)
    original = (ROOT / _workspace.resolve_path('code/attribution/code/strategies/SHANXI/retailer'))
    for name in ('strategy_old.py', 'settlement.py'):
        snapshot = run/'source_snapshot'/f'original_{name}'
        if not snapshot.exists():
            missing_sources.append(f'original_{name}')
        elif snapshot.read_bytes() != _workspace.original_source_path(original/name).read_bytes():
            changed_sources.append(f'original_{name}')
    with _workspace.mapped_call(np.load, [0], base_run/'truth.npz', allow_pickle=False) as z:
        require(z['actual'].shape == (368, 24, 3), 'Original actual array shape')
        same(z['dates'].astype(str), pd.date_range('2024-07-07', '2025-07-09').strftime('%Y-%m-%d').to_numpy(),
             'Original data calendar')
    pending, ready = [], []
    for branch, sid, week in cases:
        dest = case_path(run, branch, sid, week)
        missing = [name for name in CASE_FILES if not (dest/name).exists()]
        if branch == 'with_attribution':
            missing += [name for name in ('attribution_report.json', 'diagnostic_solver_records/solver_comparison.csv')
                        if not (dest/name).exists()]
        if missing:
            pending.append(dict(branch=branch, scenario_id=sid, week=week, missing=missing))
            continue
        complete = read_json(dest/'completed.json')
        require(complete['scenario_id'] == sid and complete['branch'] == branch and complete['week'] == week,
                f'{dest}: completion identity')
        start, end = bounds(week)
        require(complete['deployment_days'] == end-start and complete['calibration_days'] == 7
                and complete['proposal_history_days'] == 6 and complete['validation_history_days'] == 8,
                f'{dest}: completed chronology')
        for name in ('proposal.py', 'accepted_strategy.py', 'previous_strategy.py'):
            checked_policy((dest/name).read_text())
        require((base_run/f'scenarios/formal/formal_{sid:03d}.npz').exists(), 'External forecast trajectory exists')
        require((base_run/f'results/formal/baselines_{sid:03d}.csv').exists(), 'Original fixed benchmark exists')
        ready.append(dict(branch=branch, scenario_id=sid, week=week, deployment_days=end-start))
    recorded_versions = read_json(run/'environment_versions.json')
    current_versions = dict(python=platform.python_version(), **{
        name: version(name) for name in ('numpy', 'pandas', 'scipy', 'gurobipy')})
    version_differences = {key: dict(recorded=recorded_versions[key], current=value)
                          for key, value in current_versions.items() if recorded_versions[key] != value}
    return dict(status='inspected', ready_for_execution=not (pending or missing_sources or changed_sources or version_differences),
        selected_cases=len(cases), ready_cases=ready, pending_cases=pending,
        missing_snapshot_sources=missing_sources, changed_runtime_sources=changed_sources,
        version_differences=version_differences, execution_environment=current_versions,
        source_run=str(run), base_run=str(base_run), inspect_optimizer_calls=0,
        external_api_calls=0, original_artifacts_modified=False, profit_output_suppressed=True)


def replay_one(source_run, base_run, output, case):
    # These imports occur only after the caller explicitly requests execution.
    from run_gurobi_policy_replay import execute, load_policy
    from trading import parameters, settle

    branch, sid, week = case
    source, target = case_path(source_run, *case), case_path(output, *case)
    target.mkdir(parents=True, exist_ok=False)
    for name in ('proposal.py', 'accepted_strategy.py', 'previous_strategy.py'):
        _workspace.mapped_call(shutil.copy2, [0, 1], source/name, target/name)
    with _workspace.mapped_call(np.load, [0], base_run/'truth.npz', allow_pickle=False) as z:
        actual, dates = z['actual'], z['dates'].astype(str)
    with _workspace.mapped_call(np.load, [0], base_run/f'scenarios/formal/formal_{sid:03d}.npz', allow_pickle=False) as z:
        forecast = z['forecast']
    reference_run = Path(read_json(source_run/'protocol.json')['old_reference'])
    with _workspace.mapped_call(np.load, [0], reference_run/'baseline_solver_verification'/f'{sid:03d}'/'solver_inputs.npz', allow_pickle=False) as z:
        for key, value in dict(actual=actual, dates=dates, forecast=forecast).items():
            same(z[key], value, f'{source}: unchanged original {key}')
    baseline = _workspace.mapped_call(pd.read_csv, [0], base_run/f'results/formal/baselines_{sid:03d}.csv')
    fixed = baseline[baseline.method == 'fixed'].set_index('date').profit
    warmup = _workspace.mapped_call(pd.read_csv, [0], source_run/'warmup_fixed'/f'{sid:03d}'/'daily.csv').set_index('date').profit
    fixed = pd.concat([warmup.loc[warmup.index < '2024-07-14'],fixed])
    start, end = bounds(week)
    archived_daily = _workspace.mapped_call(pd.read_csv, [0], source/'realized_daily.csv').set_index('date')
    archived_validation = _workspace.mapped_call(pd.read_csv, [0], source/'validation_daily.csv').set_index('date')
    archived_decisions = {row['date']: row for row in read_json(source/'decisions.json')}
    comparisons, validation_rows, deployed_rows, decisions = [], [], [], []
    diagnostic_comparisons = []
    maxima = dict(objective_error_cny=0., settled_profit_error_cny=0., quantity_error=0., price_error=0.)

    def solve_and_compare(strategy_name, stage, day, mask=None):
        current = forecast[day].copy()
        if mask is not None:
            for j in range(3):
                if mask & (1 << j):
                    current[:, j] = actual[day, :, j]
        calibration_start = day-7 if stage == 'deployment' else start-14
        params = parameters(current, forecast[calibration_start:day], actual[calibration_start:day], upper=1.2*forecast[day, :, 0])
        old_folder = source if mask is None else source/'diagnostic_solver_records'
        new_folder = target if mask is None else target/'diagnostic_solver_records'
        new_folder.mkdir(exist_ok=True)
        date = str(dates[day])
        result, reference, comparison = execute(load_policy(target/strategy_name), params, new_folder, stage, date)
        physical = settlement_components(result['Q_bid'], result['Q_bid_segment'], result['P_bid'], actual[day])
        settled = settle(result, actual[day])
        for key, value in physical.items():
            close(settled[key], value, f'{source}: independent replay settlement {key}')
        comparison['profit_difference_cny'] = settled['profit']-settle(reference, actual[day])['profit']
        old_trace = read_json(old_folder/f'{stage}_{date}_solver_trace.json')
        with _workspace.mapped_call(np.load, [0], old_folder/f'{stage}_{date}_solver_inputs.npz', allow_pickle=False) as old, _workspace.mapped_call(np.load, [0], 
                new_folder/f'{stage}_{date}_solver_inputs.npz', allow_pickle=False) as new:
            require(set(old.files) == set(new.files), 'Replayed optimizer-input fields')
            for key in old.files:
                same(new[key], old[key], f'{source}: exactly reproduced optimizer input {key}')
        maxima['objective_error_cny'] = max(maxima['objective_error_cny'], close(
            result['obj_value'], old_trace['gurobi_objective_cny'], f'{source}: replayed objective'))
        for key, old_key, metric in [('Q_bid', 'gurobi_Q_bid', 'quantity_error'),
                                     ('P_bid', 'gurobi_P_bid', 'price_error')]:
            maxima[metric] = max(maxima[metric], close(result[key], old_trace[old_key], f'{source}: replayed {key}', atol=1e-6))
        old_q, old_p = np.asarray(old_trace['gurobi_Q_bid']), np.asarray(old_trace['gurobi_P_bid'])
        old_seg = np.repeat((old_q/2)[:, None], 2, axis=1)
        original_profit = settlement_components(old_q, old_seg, old_p, actual[day])['profit']
        maxima['settled_profit_error_cny'] = max(maxima['settled_profit_error_cny'], close(
            settled['profit'], original_profit, f'{source}: replayed settled profit'))
        return result, settled, comparison

    if branch == 'with_attribution':
        for day in range(start-14,start-8):
            for mask in range(8):
                _, _, comparison = solve_and_compare('previous_strategy.py', f'mask_{mask}', day, mask)
                diagnostic_comparisons.append(comparison)
        pd.DataFrame(diagnostic_comparisons).to_csv(target/'diagnostic_solver_records/solver_comparison.csv', index=False)
    for day in range(start-8, start):
        result, settled, comparison = solve_and_compare('proposal.py', 'validation', day)
        date = str(dates[day])
        close(settled['profit'], archived_validation.loc[date, 'candidate_profit'], f'{source}: archived validation profit')
        validation_rows.append(dict(date=date, history_start=str(dates[start-14]), history_end=str(dates[day-1]),
            history_days=day-(start-14), candidate_profit=settled['profit'], fixed_profit=float(fixed.loc[date]),
            gain_vs_fixed=float(settled['profit']-fixed.loc[date])))
        comparisons.append(comparison)
    gains = np.asarray([row['gain_vs_fixed'] for row in validation_rows])
    accepted = passes_gate(gains)
    require(accepted == read_json(source/'economic_acceptance.json')['passed'], f'{source}: replay gate decision changed')
    require((target/'accepted_strategy.py').read_text() == ((target/'proposal.py').read_text() if accepted else FIXED_SOURCE),
            f'{source}: saved deployment must equal accepted proposal or original fixed fallback')
    for day in range(start, end):
        result, settled, comparison = solve_and_compare('accepted_strategy.py', 'deployment', day)
        date = str(dates[day])
        for key, value in settlement_components(result['Q_bid'], result['Q_bid_segment'], result['P_bid'], actual[day]).items():
            close(value, archived_daily.loc[date, key], f'{source}: original deployment {key}')
        for key in ('Q_bid', 'Q_bid_segment', 'P_bid'):
            close(result[key], archived_decisions[date][key], f'{source}: original archived decision {key}', atol=1e-6)
        deployed_rows.append(dict(scenario_id=sid, method=branch, week=week, date=date,
            history_start=str(dates[day-7]), history_end=str(dates[day-1]), history_days=7, **settled))
        decisions.append(dict(date=date, **{key: result[key] for key in ('Q_bid', 'Q_bid_segment', 'P_bid')}))
        comparisons.append(comparison)
    pd.DataFrame(validation_rows).to_csv(target/'validation_daily.csv', index=False)
    pd.DataFrame(deployed_rows).to_csv(target/'realized_daily.csv', index=False)
    pd.DataFrame(comparisons).to_csv(target/'solver_comparison.csv', index=False)
    write_json(target/'decisions.json', decisions)
    write_json(target/'economic_acceptance.json', dict(passed=accepted, cumulative_gain_vs_fixed_cny=float(gains.sum()),
        noninferior_days=int((gains >= -.01).sum()), daily=validation_rows, candidate_count=1,
        threshold_total_gain_cny=.01, threshold_noninferior_days=6, threshold_daily_loss_cny=.01))
    result = dict(status='passed', branch=branch, scenario_id=sid, week=week, design_days=6,
        validation_days=8, deployment_days=end-start, deployment_calibration_days=7,
        diagnostic_calibration_days=list(range(6)), validation_calibration_days=list(range(6,14)),
        replayed_day_solves=len(comparisons)+len(diagnostic_comparisons), maximum_differences=maxima,
        source=str(source), output=str(target), new_proposals=0, external_api_calls=0,
        original_artifacts_modified=False, profit_output_suppressed=True)
    write_json(target/'replay_complete.json', result)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument('--inspect', action='store_true', help='Default: inspect only; no files or optimizer calls')
    actions.add_argument('--execute', action='store_true', help='Explicitly replay stored strategies with Gurobi in a new directory')
    parser.add_argument('--run', type=Path, default=OUT)
    parser.add_argument('--base-run', type=Path, default=DEFAULT_RUN)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--weeks', nargs='+', type=int, default=list(range(1, 52)))
    parser.add_argument('--scenarios', nargs='+', type=int, default=SCENARIOS)
    parser.add_argument('--branches', nargs='+', choices=BRANCHES, default=list(BRANCHES))
    args = parser.parse_args()
    run, base = args.run.resolve(), args.base_run.resolve()
    cases = selected_cases(args.branches, args.scenarios, args.weeks)
    inspection = inspect(run, base, cases)
    if not args.execute:
        compact = {key: value for key, value in inspection.items() if key not in ('ready_cases', 'pending_cases')}
        compact.update(ready_case_count=len(inspection['ready_cases']),
            pending_case_count=len(inspection['pending_cases']),
            pending_case_examples=inspection['pending_cases'][:10])
        print(json.dumps(compact, ensure_ascii=False, indent=2))
        return
    require(inspection['ready_for_execution'], 'Replay inspection must pass for every selected case and dependency')
    require(args.output is not None, '--execute requires a new --output directory')
    output = args.output.resolve()
    require(not output.exists() and output not in {run, base}, 'Replay output must be a new independent directory')
    output.mkdir(parents=True)
    snapshot = output/'source_snapshot'
    snapshot.mkdir()
    for name in (*RUNTIME_SOURCES, 'audit_full_policy_replay.py', 'audit_fourteen_day_experiment.py', 'replay_fourteen_day_saved.py'):
        _workspace.mapped_call(shutil.copy2, [0, 1], HERE/name, snapshot/name)
    write_json(output/'replay_protocol.json', dict(**inspection,
        started_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(),
        mode='Frozen saved-policy replay; no re-authoring or outcome-based policy replacement'))
    completed = []
    for case in cases:
        result = replay_one(run, base, output, case)
        completed.append(result)
        print(json.dumps({key: result[key] for key in ('status', 'branch', 'scenario_id', 'week',
            'replayed_day_solves', 'maximum_differences', 'profit_output_suppressed')}, ensure_ascii=False), flush=True)
    report = dict(status='passed', completed_cases=len(completed),
        replayed_day_solves=sum(row['replayed_day_solves'] for row in completed), cases=completed,
        completed_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(),
        new_proposals=0, external_api_calls=0, original_artifacts_modified=False,
        profit_output_suppressed=True, output=str(output))
    write_json(output/'replay_completion.json', report)
    print(json.dumps({key: report[key] for key in ('status', 'completed_cases', 'replayed_day_solves',
        'new_proposals', 'original_artifacts_modified', 'profit_output_suppressed', 'output')}, ensure_ascii=False))


if __name__ == '__main__':
    main()
