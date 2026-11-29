"""Deterministic, pre-specified reoptimization of saved fire experiment cases.

The sample is frozen before reading any original profit.  Rebuilds use original
data and the saved proposal/accepted source, not saved optimizer inputs.  Only
after complete coverage is established is Gurobi imported and called.  This is
a sample replay, not a new strategy search or a replacement for the full audit.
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
from functools import lru_cache
Path = _workspace.WorkspacePath
import shutil
import time
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd

from audit import DATES, FIELDS, independent_settlement
from io_utils import BRANCHES, DATA, OUT, read_json, write_json
from policy_support import evaluate_source, normalize


HERE = Path(__file__).resolve().parent
SAMPLE_SCENARIOS = (1, 25, 50)
SAMPLE_WEEKS = (1, 26, 52)
INPUT_ATOL = 1e-9
MONEY_ATOL = 1e-3
DECISION_ATOL = 1e-8
RECONSTRUCTION_ATOL = .100001
TIME_LIMITS = (120, 600, 1800)
DECISION_FIELDS = ('c_E', 'u', 'v', 'w', 'x', 'r_up', 'r_dn', 'online_hours', 'W', 'P_min_s', 'P_max_s')
EXECUTION_SOURCES = ('model.py', 'policy_support.py', 'risk_bounds.py')
SOURCE_FILES = (*EXECUTION_SOURCES, 'audit.py', 'io_utils.py', 'replay.py')


def sample_plan() -> dict:
    """Construct the entire sample using only fixed IDs and calendar indices."""
    samples, excluded = [], []
    baseline_days, groundtruth_days = set(), set()
    for sid in SAMPLE_SCENARIOS:
        for week in SAMPLE_WEEKS:
            start = 7 * week
            for branch in BRANCHES:
                case = Path(branch) / f'{sid:03d}' / f'week_{week:02d}'
                for phase, day in (('validation', start - 4), ('deployment', start)):
                    date = str(DATES[day])
                    source = 'proposal.py' if phase == 'validation' else 'accepted_strategy.py'
                    samples.append(dict(sample_id=f'{branch}_{sid:03d}_w{week:02d}_{phase}_{date}',
                                        method=branch, scenario_id=sid, week=week, phase=phase, day_index=day, date=date,
                                        record=str(case / 'solver_records' / f'{phase}_{date}.json'),
                                        policy_source=str(case / source), completed_marker=str(case / 'completed.json'),
                                        history_begin=start - 7 if phase == 'validation' else day - 7,
                                        history_end_exclusive=day))
                    baseline_days.add((sid, day))
                    groundtruth_days.add(day)
    for sid, day in sorted(baseline_days):
        date = str(DATES[day])
        for method in ('fixed', 'rolling_stochastic'):
            if method == 'rolling_stochastic' and day < 7:
                excluded.append(dict(method=method, scenario_id=sid, day_index=day, date=date,
                                     reason='Not defined in the original protocol: fewer than seven preceding history days. Not a missing result.'))
                continue
            samples.append(dict(sample_id=f'{method}_{sid:03d}_{date}', method=method,
                                scenario_id=sid, week=(day + 4) // 7, phase='baseline', day_index=day, date=date,
                                record=str(Path('baselines') / method / f'{sid:03d}' / f'{date}.json'),
                                policy_source=None, completed_marker=str(Path('baselines') / f'scenario_{sid:03d}_completed.json'),
                                history_begin=day - 7 if method == 'rolling_stochastic' else day,
                                history_end_exclusive=day))
    for day in sorted(groundtruth_days):
        date = str(DATES[day])
        samples.append(dict(sample_id=f'groundtruth_{date}', method='groundtruth', scenario_id=None,
                            week=(day + 4) // 7, phase='baseline', day_index=day, date=date,
                            record=str(Path('baselines') / 'groundtruth' / f'{date}.json'),
                            policy_source=None, completed_marker=None, history_begin=day, history_end_exclusive=day))
    return dict(schema='shanxi_fire_prespecified_replay_v1', scenarios=list(SAMPLE_SCENARIOS), weeks=list(SAMPLE_WEEKS),
                sample_selection='Fixed before reading profits; both branches, validation first day and deployment first day, plus same-day baselines deduplicated.',
                sample_count=len(samples), adaptive_count=36, fixed_count=18, rolling_count=15, groundtruth_count=6,
                groundtruth_independent_paths=1, samples=samples, not_applicable=excluded,
                historical_boundaries='Validation first day: preceding three design days. Deployment first day: preceding seven days. No evaluated-day truth enters predictive distributions.',
                optimization_time_limits_seconds=list(TIME_LIMITS), external_api_calls=0, new_proposals=0,
                tolerances=dict(input_absolute=INPUT_ATOL, financial_absolute_cny=MONEY_ATOL,
                                decision_absolute=DECISION_ATOL, maximum_objective_reconstruction_cny=RECONSTRUCTION_ATOL),
                tie_interpretation=[
                    'Exact inputs, weights, risk options and source are required. An internal objective tie alone never establishes reproduction of realized profit.',
                    'The expected-profit reduction has an explicit minimum-bid/longest-online secondary solve, so a different first stage fails deterministic replay even if profits coincide.',
                    'A full-CVaR alternative optimum is separately labeled only if both optimality certificates pass, internal objectives agree within certified numerical tolerance, and actual profit agrees within 0.001 CNY.',
                    'Alternative-optimum agreement is weaker than identical-decision reproduction. Actual profit disagreement is a failure even when internal objectives tie.',
                    'This fixed 75-record sample does not prove every record in the full experiment was reoptimized.'])


def coverage(run_dir: Path, data_dir: Path, plan: dict) -> tuple[pd.DataFrame, dict]:
    """Only inspect paths; never open a result or read a profit."""
    rows = []
    shared = [data_dir / 'truth.npz', run_dir / 'protocol.json']
    shared += [data_dir / 'formal' / f'formal_{sid:03d}.npz' for sid in SAMPLE_SCENARIOS]
    shared += [run_dir / 'source_snapshot' / name for name in EXECUTION_SOURCES]
    for path in shared:
        rows.append(dict(sample_id='shared', role='data_or_protocol', path=str(path), present=path.is_file()))
    for sample in plan['samples']:
        record = run_dir / sample['record']
        required = [('original_record', record), ('original_inputs', record.with_name(record.stem + '_inputs.npz'))]
        if sample['policy_source']:
            required.append(('frozen_policy', run_dir / sample['policy_source']))
        if sample['completed_marker']:
            required.append(('completion', run_dir / sample['completed_marker']))
        for role, path in required:
            rows.append(dict(sample_id=sample['sample_id'], role=role, path=str(path), present=path.is_file()))
    updates = sum((run_dir / branch / f'{sid:03d}' / f'week_{week:02d}' / 'completed.json').is_file()
                  for branch in BRANCHES for sid in range(1, 51) for week in range(1, 53))
    baselines = sum((run_dir / 'baselines' / f'scenario_{sid:03d}_completed.json').is_file() for sid in range(1, 51))
    gt_days = sum((run_dir / 'baselines' / 'groundtruth' / f'{date}.json').is_file() for date in DATES)
    present = all(row['present'] for row in rows)
    status = dict(sample_count=plan['sample_count'], sample_files_complete=bool(present),
                  missing_sample_files=sum(not row['present'] for row in rows),
                  completed_updates=updates, expected_updates=5200,
                  completed_baseline_scenarios=baselines, expected_baseline_scenarios=50,
                  saved_groundtruth_days_including_warmup=gt_days, expected_groundtruth_days_including_warmup=368,
                  full_run_markers_complete=updates == 5200 and baselines == 50 and gt_days == 368,
                  not_applicable_rolling_warmup_records=len(plan['not_applicable']))
    return pd.DataFrame(rows), status


def freeze_sources(output_dir: Path, run_dir: Path) -> list[dict]:
    rows = []
    dest = output_dir / 'source_snapshot'
    dest.mkdir(parents=True, exist_ok=True)
    for name in SOURCE_FILES:
        current = HERE / name
        frozen = dest / name
        if frozen.exists() and frozen.read_bytes() != current.read_bytes():
            raise ValueError(f'Replay source changed since this output directory was created; choose a new --output-dir: {name}')
        if not frozen.exists():
            _workspace.mapped_call(shutil.copy2, [0, 1], current, frozen)
        original = run_dir / 'source_snapshot' / name
        rows.append(dict(source=name, current_path=str(current), original_snapshot_present=original.is_file(),
                         current_matches_experiment_snapshot=(original.read_bytes() == current.read_bytes()) if original.is_file() else None,
                         execution_source_required=name in EXECUTION_SOURCES))
    return rows


def _same(x, y, atol=INPUT_ATOL):
    try:
        first, second = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
        return first.shape == second.shape and np.isfinite(first).all() and np.isfinite(second).all() and np.allclose(first, second, atol=atol, rtol=0.)
    except (TypeError, ValueError):
        return False


@lru_cache(maxsize=4)
def load_data(data_directory: str, sid: int | None):
    data_dir = Path(data_directory)
    with _workspace.mapped_call(np.load, [0], data_dir / 'truth.npz', allow_pickle=False) as z:
        actual, dates = z['actual'], z['dates'].astype(str)
    if actual.shape != (368, 24, 3) or not np.isfinite(actual).all() or not np.array_equal(dates, DATES):
        raise ValueError('Common truth/date coverage differs from the fixed replay protocol')
    if sid is None:
        return None, actual, dates
    with _workspace.mapped_call(np.load, [0], data_dir / 'formal' / f'formal_{sid:03d}.npz', allow_pickle=False) as z:
        forecast = z['forecast']
        if not np.array_equal(z['dates'].astype(str), dates) or not np.array_equal(z['actual'], actual):
            raise ValueError('Scenario does not share the same truth and dates')
    if forecast.shape != actual.shape or not np.isfinite(forecast).all():
        raise ValueError('Scenario forecast coverage differs')
    return forecast, actual, dates


def rebuild(sample: dict, run_dir: Path, data_dir: Path) -> tuple[dict, dict, str | None]:
    forecast, actual, dates = load_data(str(data_dir.resolve()), sample['scenario_id'])
    day, begin = sample['day_index'], sample['history_begin']
    method = sample['method']
    if sample['date'] != dates[day] or sample['history_end_exclusive'] != day:
        raise ValueError('Sample date/history boundary differs from the frozen plan')
    source = None
    if method in BRANCHES:
        source = (run_dir / sample['policy_source']).read_text()
        spec = evaluate_source(source, forecast[day], forecast[begin:day], actual[begin:day])
    elif method == 'fixed':
        spec = normalize(forecast[day][None])
    elif method == 'rolling_stochastic':
        if day - begin != 7:
            raise ValueError('Rolling baseline requires exactly seven preceding days')
        spec = normalize(forecast[day][None] + actual[begin:day] - forecast[begin:day])
    elif method == 'groundtruth':
        spec = normalize(actual[day][None])
    else:
        raise ValueError(f'Unknown method {method}')
    provenance = dict(actual=actual[day], current=(actual[day] if forecast is None else forecast[day]),
                      history_actual=actual[begin:day], history_dates=dates[begin:day],
                      history_forecast=(np.empty((0, 24, 3)) if forecast is None else forecast[begin:day]))
    return spec, provenance, source


def compare_inputs(spec, provenance, original, input_path):
    with _workspace.mapped_call(np.load, [0], input_path, allow_pickle=False) as z:
        checks = dict(outcomes_match=_same(spec['outcomes'], z['outcomes']),
                      weights_match=_same(spec['weights'], z['weights'], 1e-12),
                      actual_match=_same(provenance['actual'], z['actual']))
    risk = {k: spec[k] for k in ('risk_aversion', 'risk_alpha') if k in spec}
    checks['risk_options_match'] = risk == original.get('risk_options', {})
    checks['original_executed_solver_is_gurobi'] = original.get('executed_solver') == 'Gurobi'
    checks['projection_counts_match'] = spec['projection_counts'] == original.get('projection_counts')
    checks['internal_count_match'] = len(spec['outcomes']) == original.get('internal_count')
    return checks


def internal_objective(decision, spec):
    profits = np.array([independent_settlement(decision, outcome)['profit'] for outcome in spec['outcomes']])
    weights = np.asarray(spec['weights'], dtype=float)
    mean = float(weights @ profits)
    risk, alpha = float(spec.get('risk_aversion', 0.)), float(spec.get('risk_alpha', .9))
    remaining, tail = 1. - alpha, 0.
    for index in np.argsort(profits, kind='stable'):
        mass = min(remaining, float(weights[index]))
        tail += mass * profits[index]
        remaining -= mass
        if remaining <= 1e-14:
            break
    lower = tail / (1. - alpha) if risk > 0. else mean
    return dict(expected_profit_cny=mean, lower_tail_profit_cny=lower,
                objective_cny=(1. - risk) * mean + risk * lower)


def certificate_checks(decision, spec, reconstructed):
    cert = decision.get('certificate', {})
    primary = float(cert.get('primary_objective_cny', cert.get('objective_cny', np.nan)))
    difference = reconstructed['objective_cny'] - primary
    checks = dict(solver_is_gurobi=cert.get('solver') == 'Gurobi',
                  proven_numerically_optimal=cert.get('optimal') is True and cert.get('status') == 2,
                  feasible_solution=cert.get('solution_count', 0) >= 1,
                  internal_count=cert.get('internal_scenarios') == len(spec['outcomes']),
                  threads_and_seed=cert.get('threads') == 1 and cert.get('seed') == 0,
                  risk_aversion=_same(cert.get('risk_aversion'), spec.get('risk_aversion', 0.), 1e-12),
                  risk_alpha=_same(cert.get('risk_alpha'), spec.get('risk_alpha', .9), 1e-12),
                  reconstruction_within_model_tolerance=abs(difference) <= RECONSTRUCTION_ATOL,
                  reconstruction_record=_same(cert.get('objective_reconstruction_difference_cny'), difference, MONEY_ATOL))
    for name in ('constraint_violation', 'bound_violation', 'integer_violation'):
        checks[name] = 0. <= float(cert.get(name, np.inf)) <= 1e-6
    for name, value in reconstructed.items():
        checks[name] = _same(cert.get(name), value, RECONSTRUCTION_ATOL if name == 'objective_cny' else MONEY_ATOL)
    bound = float(cert.get('objective_bound_cny', np.nan))
    expected_gap = float(cert.get('requested_absolute_gap_cny', .01)) + abs(difference) + MONEY_ATOL
    checks['finite_numerically_closed_bound'] = bool(np.isfinite(bound)
        and -RECONSTRUCTION_ATOL <= bound - reconstructed['objective_cny'] <= max(.011, expected_gap))
    return checks


def classify(input_checks: dict, original: dict, replay: dict, spec: dict, actual: np.ndarray) -> dict:
    old_decision, new_decision = original['decision'], replay['decision']
    old_actual = independent_settlement(old_decision, actual)
    new_actual = independent_settlement(new_decision, actual)
    old_objective, new_objective = internal_objective(old_decision, spec), internal_objective(new_decision, spec)
    old_checks = certificate_checks(old_decision, spec, old_objective)
    new_checks = certificate_checks(new_decision, spec, new_objective)
    actual_original_checks = {key: _same(original['realized'].get(key), old_actual[key], MONEY_ATOL) for key in FIELDS}
    actual_replay_checks = {key: _same(replay['realized'].get(key), new_actual[key], MONEY_ATOL) for key in FIELDS}
    component_checks = {key: _same(new_actual[key], old_actual[key], MONEY_ATOL) for key in FIELDS}
    decision_checks = {key: _same(old_decision.get(key), new_decision.get(key), DECISION_ATOL) for key in DECISION_FIELDS}
    decision_checks['model_version'] = old_decision.get('model_version') == new_decision.get('model_version')
    old_cert, new_cert = old_decision['certificate'], new_decision['certificate']
    tolerance = max(.01, float(old_cert.get('requested_absolute_gap_cny', .01)), float(new_cert.get('requested_absolute_gap_cny', .01)))
    tolerance += abs(float(old_cert.get('objective_reconstruction_difference_cny', 0.)))
    tolerance += abs(float(new_cert.get('objective_reconstruction_difference_cny', 0.))) + MONEY_ATOL
    objective_delta = new_objective['objective_cny'] - old_objective['objective_cny']
    equivalent_objective = abs(objective_delta) <= tolerance
    deterministic_secondary = 'Exact flat-curve dominance reduction' in old_cert.get('formulation', '')
    all_prerequisites = all(input_checks.values()) and all(old_checks.values()) and all(new_checks.values())
    all_prerequisites = all_prerequisites and all(actual_original_checks.values()) and all(actual_replay_checks.values())
    decisions_equal = all(decision_checks.values())
    profit_equal = component_checks['profit']
    if not all_prerequisites:
        status = 'input_or_certificate_or_settlement_failure'
    elif not equivalent_objective:
        status = 'internal_objective_changed'
    elif not profit_equal:
        status = 'realized_profit_changed_even_if_internal_optimum_ties'
    elif decisions_equal:
        status = 'identical_decision_and_profit'
    elif deterministic_secondary:
        status = 'deterministic_secondary_tie_rule_not_reproduced'
    else:
        status = 'alternative_optimal_decision_same_realized_profit'
    equivalent_result = status in ('identical_decision_and_profit', 'alternative_optimal_decision_same_realized_profit')
    return dict(status=status, input_checks=input_checks, original_certificate_checks=old_checks,
                replay_certificate_checks=new_checks, original_settlement_checks=actual_original_checks,
                replay_settlement_checks=actual_replay_checks, component_match=component_checks,
                decision_match=decision_checks, original_internal_objective=old_objective, replay_internal_objective=new_objective,
                internal_objective_difference_cny=objective_delta, objective_equivalence_tolerance_cny=tolerance,
                original_actual_profit_cny=old_actual['profit'], replay_actual_profit_cny=new_actual['profit'],
                actual_profit_difference_cny=new_actual['profit'] - old_actual['profit'],
                strict_deterministic_reproduction=status == 'identical_decision_and_profit',
                inputs_optimality_and_realized_profit_reproduced=equivalent_result,
                original_solver_version=old_cert.get('version'), replay_solver_version=new_cert.get('version'),
                solver_version_equal=old_cert.get('version') == new_cert.get('version'),
                secondary_tie_rule_is_explicit=deterministic_secondary,
                all_seven_components_match=all(component_checks.values()))


def solve_current(spec: dict, optimize, settle):
    """Use the same technical timeout ladder; never revise the input policy."""
    attempts = []
    start = time.monotonic()
    started_at = datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat()
    risk = {key: spec[key] for key in ('risk_aversion', 'risk_alpha') if key in spec}
    for attempt, limit in enumerate(TIME_LIMITS, 1):
        attempt_start = time.monotonic()
        try:
            decision = optimize(spec['outcomes'], spec['weights'], options={**risk, 'time_limit': limit})
            realized = settle(decision, spec['_actual'])
            attempts.append(dict(attempt=attempt, time_limit_seconds=limit, completed=True, elapsed_seconds=time.monotonic() - attempt_start))
            return dict(decision=decision, realized=realized, executed_solver='Gurobi', internal_count=len(spec['outcomes']),
                        risk_options=risk, projection_counts=spec['projection_counts'], started_at=started_at,
                        completed_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(),
                        elapsed_seconds=time.monotonic() - start, solver_attempts=attempts)
        except Exception as exc:
            attempts.append(dict(attempt=attempt, time_limit_seconds=limit, completed=False,
                                 error_type=type(exc).__name__, error=str(exc), elapsed_seconds=time.monotonic() - attempt_start))
            if attempt == len(TIME_LIMITS) or not isinstance(exc, RuntimeError) or 'status=9' not in str(exc):
                return dict(error_type=type(exc).__name__, error=str(exc), solver_attempts=attempts,
                            started_at=started_at, completed_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(),
                            elapsed_seconds=time.monotonic() - start)


def _status_report(output_dir, status, comparisons=()):
    write_json(output_dir / 'replay_status.json', status)
    lines = ['Kov 山西火电固定抽样 Gurobi 复算',
             '抽样在读取利润前固定：场景 1/25/50，第 1/26/52 周，两分支各取验证首日和部署首日。',
             '36 条自适应 + 18 条固定 + 15 条滚动随机优化 + 6 条共享 Groundtruth = 75 条记录。',
             '第 1 周验证首日只有此前 3 天历史，原协议不定义滚动基线，对应 3 条记为不适用；Groundtruth 按日期去重。',
             f"状态：{status['status']}；本次调用优化器：{status.get('optimizer_calls', 0)} 次。",
             '真实输入和原始预测重新读取，原 proposal.py/accepted_strategy.py 按相应历史范围重建内部情景；不以原保存内部数组代替重建。',
             '比较内部情景、权重、风险设置、可执行决策、七项真实结算、实际利润和数值最优证书。',
             '相同内部最优值不能证明相同实际利润。若未来真实利润不同，即使内部最优值相同，也判利润复算失败。',
             '均值优化已有最低报价、最长开机的明确第二目标：决策不同不能以同值解理由放行。',
             '多情景 CVaR 可能存在多个最优决策；仅当两端最优证书、内部目标和实际利润均一致时，单列“其他最优决策、利润相同”，不称为决策完全复现。',
             '本抽样不替代全期记录审计，也不表示全部 72,200 条交易都重新优化过。']
    if comparisons:
        frame = pd.DataFrame(comparisons)
        lines += ['', f"已比较 {len(frame)}/75；严格决策与利润一致 {int(frame['strict_deterministic_reproduction'].sum())}；含允许的其他最优解且利润一致 {int(frame['inputs_optimality_and_realized_profit_reproduced'].sum())}。"]
    if status['status'] in ('coverage_only', 'planned_only'):
        lines += ['', '当前只保存预先固定的抽样清单和覆盖检查，没有执行复算，不能宣称复现成功。']
    (output_dir / '复算报告.txt').write_text('\n'.join(lines) + '\n')


def run(run_dir=OUT, data_dir=DATA, output_dir=None, plan_only=False):
    run_dir, data_dir = Path(run_dir).resolve(), Path(data_dir).resolve()
    if output_dir is None:
        stamp = datetime.now(ZoneInfo('Asia/Hong_Kong')).strftime('%Y%m%dT%H%M%S%f')
        output_dir = run_dir / 'replay_samples' / stamp
    output_dir = Path(output_dir).resolve()
    if output_dir == run_dir or output_dir == data_dir:
        raise ValueError('Replay outputs must use a separate child/new directory')
    output_dir.mkdir(parents=True, exist_ok=True)
    if (output_dir / 'records').exists() and any((output_dir / 'records').iterdir()):
        raise ValueError('Existing replay records are preserved. Choose a fresh --output-dir for another run.')
    plan = sample_plan()
    # This frozen write must happen before any original result JSON is opened.
    write_json(output_dir / 'sample_manifest.json', {**plan, 'run_dir': str(run_dir), 'data_dir': str(data_dir)}, frozen=True)
    frame, coverage_status = coverage(run_dir, data_dir, plan)
    frame.to_csv(output_dir / 'coverage.csv', index=False)
    pd.DataFrame(plan['not_applicable']).to_csv(output_dir / 'not_applicable.csv', index=False)
    write_json(output_dir / 'coverage_status.json', coverage_status)
    ready = coverage_status['sample_files_complete'] and coverage_status['full_run_markers_complete']
    if not ready or plan_only:
        status = dict(status='planned_only' if ready else 'coverage_only', output_dir=str(output_dir), sample_count=75, optimizer_calls=0,
                      replay_success=False, strict_deterministic_replay_passed=False,
                      external_api_calls=0, new_proposals=0, coverage=coverage_status)
        _status_report(output_dir, status)
        return status

    source_rows = freeze_sources(output_dir, run_dir)
    pd.DataFrame(source_rows).to_csv(output_dir / 'source_comparison.csv', index=False)
    execution_sources_match = all(row['current_matches_experiment_snapshot'] is True
                                  for row in source_rows if row['execution_source_required'])
    # Importing Gurobi is deliberately delayed until all sample/run files exist.
    from model import optimize, settle
    comparisons, optimizer_calls = [], 0
    for sample in plan['samples']:
        dest = output_dir / 'records' / sample['sample_id']
        dest.mkdir(parents=True, exist_ok=True)
        original_path = run_dir / sample['record']
        original_inputs = original_path.with_name(original_path.stem + '_inputs.npz')
        base = {key: sample[key] for key in ('sample_id', 'method', 'scenario_id', 'week', 'phase', 'date')}
        try:
            spec, provenance, source = rebuild(sample, run_dir, data_dir)
            _workspace.mapped_call(np.savez_compressed, [0], dest / 'rebuilt_inputs.npz', outcomes=spec['outcomes'], weights=spec['weights'], **provenance)
            write_json(dest / 'rebuilt_options.json', {key: spec[key] for key in ('risk_aversion', 'risk_alpha', 'projection_counts') if key in spec}, frozen=True)
            if source is not None:
                (dest / 'frozen_policy.py').write_text(source)
            _workspace.mapped_call(shutil.copy2, [0, 1], original_path, dest / 'original_record.json')
            _workspace.mapped_call(shutil.copy2, [0, 1], original_inputs, dest / 'original_inputs.npz')
            original = read_json(original_path)
            input_checks = compare_inputs(spec, provenance, original, original_inputs)
            write_json(dest / 'input_comparison.json', input_checks, frozen=True)
            if not all(input_checks.values()):
                comparison = dict(**base, status='input_reconstruction_failed', input_checks=input_checks,
                                  strict_deterministic_reproduction=False, inputs_optimality_and_realized_profit_reproduced=False,
                                  actual_profit_difference_cny=None, internal_objective_difference_cny=None)
            else:
                replay = solve_current({**spec, '_actual': provenance['actual']}, optimize, settle)
                optimizer_calls += len(replay['solver_attempts'])
                write_json(dest / 'replayed_record.json', replay, frozen=True)
                if 'error' in replay:
                    comparison = dict(**base, status='reoptimization_failed', error=replay['error'],
                                      strict_deterministic_reproduction=False, inputs_optimality_and_realized_profit_reproduced=False,
                                      actual_profit_difference_cny=None, internal_objective_difference_cny=None)
                else:
                    comparison = dict(**base, **classify(input_checks, original, replay, spec, provenance['actual']))
            write_json(dest / 'comparison.json', comparison, frozen=True)
        except Exception as exc:
            comparison = dict(**base, status='replay_exception', error_type=type(exc).__name__, error=str(exc),
                              strict_deterministic_reproduction=False, inputs_optimality_and_realized_profit_reproduced=False,
                              actual_profit_difference_cny=None, internal_objective_difference_cny=None)
            write_json(dest / 'comparison_failure.json', comparison, frozen=True)
        comparisons.append(comparison)
        write_json(output_dir / 'progress.json', dict(compared_records=len(comparisons), expected_records=75,
                                                     optimizer_calls=optimizer_calls, last_sample=sample['sample_id']))
        print(f"Kov，复算 {len(comparisons)}/75：{sample['sample_id']}；{comparison['status']}", flush=True)

    table = pd.DataFrame([{key: value for key, value in row.items() if not isinstance(value, (dict, list))} for row in comparisons])
    table.to_csv(output_dir / 'comparisons.csv', index=False)
    strict = len(comparisons) == 75 and all(row['strict_deterministic_reproduction'] for row in comparisons)
    profit = len(comparisons) == 75 and all(row['inputs_optimality_and_realized_profit_reproduced'] for row in comparisons)
    status = dict(status='strict_replay_passed' if strict and execution_sources_match else
                  'profit_reproduced_with_alternative_optima' if profit and execution_sources_match else 'replay_requires_review',
                  output_dir=str(output_dir), sample_count=75, compared_records=len(comparisons), optimizer_calls=optimizer_calls,
                  replay_success=bool(profit and execution_sources_match), strict_deterministic_replay_passed=bool(strict and execution_sources_match),
                  all_inputs_optimality_and_profits_reproduced=bool(profit), all_decisions_reproduced=bool(strict),
                  current_model_and_policy_support_match_original_snapshot=bool(execution_sources_match),
                  alternative_optimal_decisions=sum(row['status'] == 'alternative_optimal_decision_same_realized_profit' for row in comparisons),
                  failed_comparisons=sum(not row['inputs_optimality_and_realized_profit_reproduced'] for row in comparisons),
                  groundtruth_shared_single_path=True, external_api_calls=0, new_proposals=0,
                  scope='Prespecified 75-record sample only; not every full-period solve', coverage=coverage_status)
    _status_report(output_dir, status, comparisons)
    return status


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run-dir', type=Path, default=OUT)
    parser.add_argument('--data-dir', type=Path, default=DATA)
    parser.add_argument('--output-dir', type=Path)
    parser.add_argument('--plan-only', action='store_true', help='Freeze sample and report coverage only; never import/call Gurobi')
    args = parser.parse_args()
    status = run(args.run_dir, args.data_dir, args.output_dir, args.plan_only)
    print(f"Kov，固定抽样复算状态：{status['status']}；记录目录：{status['output_dir']}。")
    return 0 if status['replay_success'] or args.plan_only else 2


if __name__ == '__main__':
    raise SystemExit(main())
