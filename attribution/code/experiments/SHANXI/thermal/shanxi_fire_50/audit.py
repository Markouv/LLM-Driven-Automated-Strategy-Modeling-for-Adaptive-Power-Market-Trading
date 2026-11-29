"""Read-only replay audit for the saved Shanxi fire experiment.

This module never imports the trading model or Gurobi and never optimizes a
decision.  Clearing, physical checks, and all seven settlement terms below are
an independent implementation of fire_common_daily_v1.  Saved numerical policy
functions are evaluated only against their prescribed historical inputs to
verify distribution provenance; no proposals are generated or selected.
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
from utils.code.proposal_metadata import generation_matches


import argparse
from collections import Counter
from dataclasses import dataclass, field
from datetime import datetime
from itertools import combinations
from math import factorial
Path = _workspace.WorkspacePath
from typing import Any

import numpy as np
import pandas as pd

from io_utils import DATA, OUT, BRANCHES, COMPONENTS, read_json, write_json
from policy_support import FIXED_SOURCE, checked_policy, evaluate_source


METHODS = ('with_attribution', 'without_attribution', 'fixed', 'rolling_stochastic')
VARIABLES = ('Q', 'DA', 'RT')
FIELDS = ('profit', *COMPONENTS)
DATES = np.arange(np.datetime64('2024-07-07'), np.datetime64('2025-07-10')).astype(str)
SCORE_DATES = DATES[7:]
SCENARIOS = tuple(range(1, 51))
WEEKS = tuple(range(1, 53))
MONEY_TOL = 1e-3
OBJECTIVE_TOL = .100001
MODEL_VERSION = 'fire_common_daily_v1'


def independent_settlement(decision: dict, actual: np.ndarray) -> dict:
    """Reclear the frozen first stage using actual DA, without saved dispatch.

    The initial state is on for 72 hours at 200 MW.  A new shutdown must have
    its complete eight-hour down obligation inside this independent day.
    A restart would require 24 new online hours and is therefore infeasible.
    """
    actual = np.asarray(actual, dtype=float)
    if actual.shape != (24, 3) or not np.isfinite(actual).all():
        raise ValueError('Actual values must be finite 24 x 3 Q/DA/RT')
    if np.any(actual[:, 0] < 90. - 1e-8) or np.any(actual[:, 0] > 300. + 1e-8):
        raise ValueError('Actual Q outside the common 90..300 MW envelope')
    if decision.get('model_version') != MODEL_VERSION:
        raise ValueError('Unsupported common model version')

    def array(name, size):
        value = np.asarray(decision[name], dtype=float)
        if value.shape != (size,) or not np.isfinite(value).all():
            raise ValueError(f'Invalid {name} shape or nonfinite values')
        return value

    bids = array('c_E', 10)
    if np.any(bids < -1e-6) or np.any(bids > 1500. + 1e-6) or np.any(np.diff(bids) < -1e-7):
        raise ValueError('Bid bounds/order are not shared 0..1500 monotone bids')
    if np.max(np.abs(100. * bids - np.round(100. * bids))) > 1e-5:
        raise ValueError('Bids do not use the 0.01 CNY grid')
    online = array('u', 24)
    length = int(round(float(online.sum())))
    if length not in (*range(1, 17), 24):
        raise ValueError('Invalid online prefix/minimum down time/terminal state')
    if not np.array_equal(online, np.r_[np.ones(length), np.zeros(24 - length)]):
        raise ValueError('The on/off schedule is not an initially online binary prefix')
    if decision.get('online_hours') != length:
        raise ValueError('online_hours does not equal commitment')
    startup = array('v', 24)
    shutdown = array('w', 24)
    expected_stop = np.zeros(24)
    if length < 24:
        expected_stop[length] = 1.
    if not np.allclose(startup, 0., atol=1e-8, rtol=0.) or not np.allclose(shutdown, expected_stop, atol=1e-8, rtol=0.):
        raise ValueError('Invalid startup/shutdown relative to common initial state')
    for name in ('r_up', 'r_dn'):
        if np.max(np.abs(array(name, 5))) > 1e-8:
            raise ValueError('Reserve quantities differ from common zero convention')
    periods = ((0, 6), (6, 12), (12, 16), (16, 21), (21, 24))
    participation = array('x', 5)
    eligible = np.array([float(length >= end) for begin, end in periods])
    if (np.max(np.abs(participation - np.round(participation))) > 1e-7
            or np.any(participation < 0.) or np.any(participation > eligible)):
        raise ValueError('Frequency participation not binary/fully online')
    for name, expected in (('W', [21.] * 10), ('P_min_s', [90.] * 5), ('P_max_s', [300.] * 5)):
        if name in decision and not np.allclose(decision[name], expected, atol=1e-8, rtol=0.):
            raise ValueError(f'Common physical parameter differs: {name}')

    # The price tie uses only DA and a cent bid.  RT never selects clearing.
    price_acceptance = actual[:, 1, None] - bids[None, :] + 1e-9 >= .01
    accepted_steps = price_acceptance.sum(axis=1)
    dispatch = (90. + 21. * accepted_steps) * online
    marginal = bids[np.minimum(accepted_steps, 9)] * online
    forced = np.zeros(24, dtype=bool)
    segment_dispatch = 21. * price_acceptance * online[:, None]
    if length < 24:
        forced[length - 1] = True
        dispatch[length - 1] = 90.
        marginal[length - 1] = bids[0]
        segment_dispatch[length - 1] = 0.
    previous_p = np.r_[200., dispatch[:-1]]
    previous_u = np.r_[1., online[:-1]]
    violations = dict(
        lower=float(np.maximum(90. * online - dispatch, 0.).max()),
        upper=float(np.maximum(dispatch - 300. * online, 0.).max()),
        up_ramp=float(np.maximum(dispatch - previous_p - 270. * previous_u, 0.).max()),
        down_ramp=float(np.maximum(previous_p - dispatch - 270. * online - 90. * shutdown, 0.).max()))
    if max(violations.values()) > 1e-6:
        raise ValueError(f'Clearing violates independent physical check: {violations}')

    delivered = actual[:, 0] * online
    hourly_participation = np.concatenate([np.repeat(participation[s], end - begin) for s, (begin, end) in enumerate(periods)])
    rt = actual[:, 2]
    upward = np.maximum(delivered - dispatch, 0.) * np.maximum(np.minimum(marginal, 398.4) - rt, 0.)
    downward = np.maximum(dispatch - delivered, 0.) * np.maximum(rt - np.maximum(marginal, 282.2), 0.)
    hourly = dict(Pi_DA=actual[:, 1] * dispatch,
                  Pi_RT=rt * (delivered - dispatch),
                  Pi_comp=(upward + downward) * hourly_participation,
                  C_gen=(225. * 90. + 260. * (actual[:, 0] - 90.)) * online,
                  C_NL_total=15000. * online)
    values = {key: float(value.sum()) for key, value in hourly.items()}
    # Fixed payments are 9*45*1.25, 10*65*1.30, etc., with no reserve factor.
    values['Pi_FR'] = float(np.array([506.25, 845., 1404., 1701., 618.75]) @ participation)
    values['C_start'] = 500000. * float(startup.sum())
    values['profit'] = sum(values[k] for k in COMPONENTS[:4]) - sum(values[k] for k in COMPONENTS[4:])
    return dict(**values, p=dispatch, p_rt=delivered, c_marginal=marginal,
                hourly_components=hourly, online_hours=length,
                clearing=dict(p=dispatch, p_seg=segment_dispatch,
                              price_accepted=price_acceptance.astype(int), c_marginal=marginal,
                              forced_shutdown_precursor=forced, constraint_violations=violations))


def normalized(outcomes: np.ndarray) -> dict:
    """Independent common projection for point and rolling baseline inputs."""
    arr = np.asarray(outcomes, dtype=float).copy()
    before = arr.copy()
    arr[:, :, 0] = np.clip(arr[:, :, 0], 90., 300.)
    arr[:, :, 1:] = np.maximum(arr[:, :, 1:], 0.)
    return dict(outcomes=arr, weights=np.full(len(arr), 1. / len(arr)),
                projection_counts=(arr != before).sum((0, 1)).tolist())


def shapley(values: dict) -> np.ndarray:
    answer = np.zeros(3)
    values = {int(k): float(v) for k, v in values.items()}
    if set(values) != set(range(8)):
        raise ValueError('Attribution needs all eight coalitions')
    for j in range(3):
        others = [k for k in range(3) if k != j]
        for size in range(3):
            for subset in combinations(others, size):
                mask = sum(1 << k for k in subset)
                answer[j] += factorial(size) * factorial(2 - size) / 6. * (values[mask | (1 << j)] - values[mask])
    return answer


@dataclass
class AuditResult:
    run_dir: Path
    data_dir: Path
    full: bool
    issues: list[dict] = field(default_factory=list)
    coverage: list[dict] = field(default_factory=list)
    daily: list[dict] = field(default_factory=list)
    groundtruth: list[dict] = field(default_factory=list)
    updates: list[dict] = field(default_factory=list)
    counts: Counter = field(default_factory=Counter)
    report: dict = field(default_factory=dict)

    def check(self, condition, code, context, detail, severity='error'):
        self.counts['checks'] += 1
        if not bool(condition):
            self.issues.append(dict(severity=severity, code=code, context=str(context), detail=str(detail)))
        return bool(condition)

    def close(self, actual, expected, code, context, tolerance=MONEY_TOL):
        try:
            x, y = np.asarray(actual, dtype=float), np.asarray(expected, dtype=float)
            ok = x.shape == y.shape and np.isfinite(x).all() and np.isfinite(y).all() and np.allclose(x, y, atol=tolerance, rtol=1e-11)
            maximum = float(np.max(np.abs(x - y))) if x.shape == y.shape and x.size else None
        except (TypeError, ValueError):
            ok, maximum = False, None
        return self.check(ok, code, context, f'Expected numerical equality; maximum absolute difference={maximum}')

    def json(self, path):
        try:
            return read_json(path)
        except (OSError, ValueError, TypeError) as exc:
            self.check(False, 'unreadable_json', path, str(exc))
            return None

    def source(self, path):
        try:
            return Path(path).read_text()
        except OSError as exc:
            self.check(False, 'missing_source', path, str(exc))
            return None


def check_saved_record(result: AuditResult, path: Path, actual: np.ndarray,
                       expected_spec: dict | None = None, groundtruth=False) -> dict | None:
    """Check one existing saved solve, without solving or changing its files."""
    row = result.json(path)
    if row is None:
        return None
    try:
        realized, decision = row['realized'], row['decision']
        result.check(row.get('executed_solver') == 'Gurobi', 'solver_name', path, 'The saved solve must use Gurobi')
        if not result.check(all(k in realized and np.isfinite(realized[k]) for k in FIELDS), 'finite_settlement', path, 'Seven finite components and profit required'):
            return None
        if not result.full:
            return row
        try:
            started = datetime.fromisoformat(row['started_at'])
            completed = datetime.fromisoformat(row['completed_at'])
            result.check(started <= completed, 'solve_timestamp_order', path, 'Solve start must precede completion')
            if path.parent.name == 'solver_records':
                case_dir = path.parent.parent
                week = int(case_dir.name.split('_')[-1])
                barrier_path = result.run_dir / 'proposal_barriers' / f'week_{week:02d}.json'
                barrier = result.json(barrier_path) or {}
                boundary = datetime.fromisoformat(barrier['recorded_at'])
                result.check(boundary <= started, 'solve_follows_proposal_barrier', path,
                             'Every validation/deployment solve must start after all 100 proposals were frozen')
        except (KeyError, TypeError, ValueError) as exc:
            result.check(False, 'solve_timestamp_unreadable', path, str(exc))
        recomputed = independent_settlement(decision, actual)
        for key in FIELDS:
            result.close(realized.get(key), recomputed[key], 'independent_settlement', f'{path}:{key}')
        for key, expected in (('total_profit', recomputed['profit']), ('total_settlement', -recomputed['profit']),
                              ('online_hours', recomputed['online_hours'])):
            if key in realized:
                result.close(realized[key], expected, 'settlement_alias', f'{path}:{key}')
        for key in ('p', 'p_rt', 'c_marginal'):
            result.close(realized.get(key), recomputed[key], 'actual_clearing', f'{path}:{key}', 1e-7)
        for key, expected in recomputed['hourly_components'].items():
            result.close(realized.get('hourly_components', {}).get(key), expected, 'hourly_accounting', f'{path}:{key}')
        for key, expected in recomputed['clearing'].items():
            saved = realized.get('clearing', {}).get(key)
            if isinstance(expected, dict):
                for name, value in expected.items():
                    result.close((saved or {}).get(name), value, 'physical_violation_record', f'{path}:{name}', 1e-7)
            else:
                result.close(saved, expected, 'clearing_record', f'{path}:{key}', 1e-7)

        input_path = path.with_name(path.stem + '_inputs.npz')
        with _workspace.mapped_call(np.load, [0], input_path, allow_pickle=False) as saved:
            outcomes, weights, stored_actual = saved['outcomes'], saved['weights'], saved['actual']
        result.close(stored_actual, actual, 'saved_actual_equals_truth', input_path, 1e-9)
        valid = (outcomes.ndim == 3 and outcomes.shape[1:] == (24, 3) and len(outcomes) > 0
                 and np.isfinite(outcomes).all() and weights.shape == (len(outcomes),)
                 and np.isfinite(weights).all() and np.all(weights >= 0.) and abs(weights.sum() - 1.) < 1e-9)
        if not result.check(valid, 'internal_distribution', input_path, 'Finite K x 24 x 3 and normalized nonnegative weights required'):
            return row
        result.check(np.all(outcomes[:, :, 0] >= 90. - 1e-8) and np.all(outcomes[:, :, 0] <= 300. + 1e-8)
                     and np.all(outcomes[:, :, 1:] >= 0.), 'internal_projection', input_path, 'Common Q and nonnegative price projection')
        result.check(row.get('internal_count') == len(outcomes), 'internal_count', path, 'Saved internal count must match input array')
        if expected_spec is not None:
            result.close(outcomes, expected_spec['outcomes'], 'history_only_distribution', input_path, 1e-8)
            result.close(weights, expected_spec['weights'], 'distribution_weights', input_path, 1e-10)
            result.close(row.get('projection_counts'), expected_spec.get('projection_counts', [0, 0, 0]), 'projection_counts', path, 0.)
            expected_risk = {k: expected_spec[k] for k in ('risk_aversion', 'risk_alpha') if k in expected_spec}
            result.check(row.get('risk_options', {}) == expected_risk, 'risk_options', path, 'Objective options must come from the frozen policy')

        cert = decision.get('certificate', {})
        result.check(cert.get('solver') == 'Gurobi' and cert.get('solution_count', 0) >= 1, 'solver_certificate', path, 'Gurobi feasible solution certificate required')
        for field_name in ('constraint_violation', 'bound_violation', 'integer_violation'):
            result.check(0. <= float(cert.get(field_name, np.inf)) <= 1e-6, 'solver_feasibility', f'{path}:{field_name}', 'Certificate violation must be <= 1e-6')
        result.check(cert.get('threads') == 1 and cert.get('seed') == 0, 'solver_reproducibility', path, 'Common one-thread, seed-zero settings')
        result.check(cert.get('internal_scenarios') == len(outcomes), 'certificate_internal_count', path, 'Certificate/internal input dimensions must agree')
        profits = np.array([independent_settlement(decision, outcome)['profit'] for outcome in outcomes])
        mean = float(weights @ profits)
        risk = float(row.get('risk_options', {}).get('risk_aversion', 0.))
        alpha = float(row.get('risk_options', {}).get('risk_alpha', .9))
        result.check(0. <= risk <= 1. and 0. < alpha < 1., 'risk_parameter_domain', path, 'Common mean/lower-tail profit objective')
        remaining, tail_sum = 1. - alpha, 0.
        for index in np.argsort(profits, kind='stable'):
            mass = min(remaining, float(weights[index]))
            tail_sum += mass * profits[index]
            remaining -= mass
            if remaining <= 1e-14:
                break
        tail = tail_sum / (1. - alpha) if risk > 0. else mean
        objective = (1. - risk) * mean + risk * tail
        result.close(cert.get('risk_aversion'), risk, 'certificate_risk', path, 1e-12)
        result.close(cert.get('risk_alpha'), alpha, 'certificate_risk', path, 1e-12)
        result.close(cert.get('expected_profit_cny'), mean, 'internal_expected_profit', path)
        result.close(cert.get('lower_tail_profit_cny'), tail, 'lower_tail_objective', path)
        # The exact expected-profit formulation records its primary objective
        # separately after a second, internal-only deterministic tie solve.
        primary_objective = float(cert.get('primary_objective_cny', cert['objective_cny']))
        difference = objective - primary_objective
        result.close(cert.get('objective_reconstruction_difference_cny'), difference, 'objective_reconstruction_record', path)
        result.check(abs(difference) <= OBJECTIVE_TOL, 'independent_objective', path, f'Reconstructed-minus-Gurobi={difference} CNY')
        result.close(decision.get('internal_objective'), cert['objective_cny'], 'objective_alias', path)
        result.close(decision.get('internal_expected_profit'), mean, 'objective_alias', path)
        result.close(cert['objective_cny'], objective, 'executed_objective', path, OBJECTIVE_TOL)
        bound = float(cert['objective_bound_cny'])
        result.check(np.isfinite(bound) and bound >= float(cert['objective_cny']) - OBJECTIVE_TOL,
                     'maximization_bound', path, 'A maximization upper bound may not be below its objective beyond numerical tolerance')
        optimal = cert.get('status') == 2 and cert.get('optimal') is True
        result.check(optimal, 'not_proven_optimal', path, 'Feasible saved profit is not a proven numerical optimum', severity='warning')
        if groundtruth:
            exact_inputs = outcomes.shape == (1, 24, 3) and np.array_equal(outcomes[0], actual) and np.array_equal(weights, np.ones(1))
            result.check(exact_inputs and risk == 0., 'groundtruth_single_true_input', path, 'One true-input outcome without an altered risk objective')
            cert_ok = (optimal and exact_inputs and risk == 0. and abs(difference) <= OBJECTIVE_TOL
                       and all(0. <= float(cert.get(k, np.inf)) <= 1e-6 for k in ('constraint_violation', 'bound_violation', 'integer_violation'))
                       and bound - float(cert['objective_cny']) <= max(.011, float(cert.get('requested_absolute_gap_cny', 0.)) + .001))
            row['_audit_gt_certified'] = bool(cert_ok)
            # Numerical settlement reconstruction can differ from the MILP by
            # <=0.1 CNY.  Explicitly retain that allowance in the bound check.
            row['_audit_gt_settlement_upper_bound_cny'] = bound + abs(difference) + MONEY_TOL if cert_ok else None
        result.counts['solver_records_independently_checked'] += 1
    except (KeyError, TypeError, ValueError, OSError, IndexError, FloatingPointError, ZeroDivisionError) as exc:
        result.check(False, 'record_audit_exception', path, f'{type(exc).__name__}: {exc}')
        return None
    return row


def _policy_spec(result, source, current, hf, ha, context):
    try:
        return evaluate_source(source, current, hf, ha)
    except Exception as exc:
        result.check(False, 'policy_replay_exception', context, f'{type(exc).__name__}: {exc}')
        return None


def _row_values(record):
    return {key: float(record['realized'][key]) for key in FIELDS}


def _week_bounds(week):
    return 7 * week, min(7 * week + 7, 368)


def _audit_attribution(result, dest, sid, week, forecast, actual, previous, lookup, gt_lookup):
    path = dest / 'attribution_report.json'
    report = result.json(path)
    if report is None:
        return
    start, _ = _week_bounds(week)
    window = start - 7
    result.check(report.get('historical_days') == 3 and report.get('information_end') == DATES[start - 5], 'attribution_history', path, 'Attribution may use only the same first three design days')
    result.check(report.get('metric_version') == 'actual_settlement_monetary_counterfactual_v1', 'attribution_metric', path, 'Monetary actual-settlement counterfactual required')
    rows = report.get('daily', [])
    diagnostics = report.get('current_policy_diagnostics', {}).get('daily', [])
    result.check([r.get('date') for r in rows] == DATES[window:window + 3].tolist(), 'attribution_dates', path, 'Three ordered design dates required')
    result.check([r.get('date') for r in diagnostics] == DATES[window:window + 3].tolist(), 'diagnostic_dates', path, 'Three ordered diagnostic dates required')
    all_phi, current_phi = [], []
    for offset, day in enumerate(range(window, window + 3)):
        if offset >= len(rows) or offset >= len(diagnostics):
            continue
        values, by_component, current_values = {}, {}, {}
        for mask in range(8):
            current = forecast[day].copy()
            for j in range(3):
                if mask & (1 << j):
                    current[:, j] = actual[day, :, j]
            if mask == 0:
                values_row = lookup.get(('fixed', sid, str(DATES[day])))
            elif mask == 7:
                values_row = gt_lookup.get(str(DATES[day]))
            else:
                target = result.run_dir / 'reference_counterfactuals' / f'{sid:03d}' / f'{DATES[day]}_mask{mask}.json'
                record = check_saved_record(result, target, actual[day], normalized(current[None]))
                values_row = _row_values(record) if record is not None else None
            if values_row is None:
                result.check(False, 'missing_counterfactual', path, f'Missing date={DATES[day]}, mask={mask}')
                continue
            values[mask] = values_row['profit']
            by_component[mask] = values_row
            if previous == FIXED_SOURCE:
                current_values[mask] = values[mask]
            else:
                spec = _policy_spec(result, previous, current, forecast[window:day], actual[window:day], path)
                target = dest / 'current_policy_diagnostics' / f'{DATES[day]}_mask{mask}.json'
                record = check_saved_record(result, target, actual[day], spec)
                if record is not None:
                    current_values[mask] = record['realized']['profit']
        if len(values) == 8:
            phi = shapley(values)
            all_phi.append(phi)
            saved = rows[offset]
            result.close([saved.get('monetary_contributions_cny', {}).get(k) for k in VARIABLES], phi, 'monetary_attribution', path)
            result.close([saved.get('coalition_profits_cny', {}).get(str(m)) for m in range(8)], [values[m] for m in range(8)], 'coalition_profits', path)
            for key, expected in (('factual_profit_cny', values[0]), ('groundtruth_profit_cny', values[7]), ('regret_cny', values[7] - values[0])):
                result.close(saved.get(key), expected, 'attribution_reference', f'{path}:{key}')
            for component in COMPONENTS:
                sign = 1. if component in COMPONENTS[:4] else -1.
                component_phi = shapley({m: sign * by_component[m][component] for m in range(8)})
                result.close([saved.get('contribution_by_component_cny', {}).get(component, {}).get(k) for k in VARIABLES], component_phi, 'attribution_component', f'{path}:{component}')
        if len(current_values) == 8:
            phi = shapley(current_values)
            current_phi.append(phi)
            saved = diagnostics[offset]
            result.check(saved.get('calibration_days') == offset, 'diagnostic_calibration_history', path, 'Diagnostic days use preceding 0, 1, 2 design days')
            result.close(saved.get('contributions_cny'), phi, 'current_policy_attribution', path)
            result.close([saved.get('coalition_profits_cny', {}).get(str(m)) for m in range(8)], [current_values[m] for m in range(8)], 'current_policy_coalitions', path)
    if len(all_phi) == 3:
        result.close([report.get('monetary_contributions_cny', {}).get(k) for k in VARIABLES], np.sum(all_phi, axis=0), 'attribution_total', path)
    if len(current_phi) == 3:
        result.close(report.get('current_policy_diagnostics', {}).get('contributions_cny'), np.sum(current_phi, axis=0), 'diagnostic_total', path)


def _audit_case(result, branch, sid, week, forecast, actual, lookup, gt_lookup):
    dest = result.run_dir / branch / f'{sid:03d}' / f'week_{week:02d}'
    start, end = _week_bounds(week)
    window = start - 7
    prepared = (dest / 'authoring_ready.json').exists()
    proposed = (dest / 'proposal.py').exists() and (dest / 'agent_decision.json').exists()
    completed = (dest / 'completed.json').exists()
    result.counts['prepared_updates'] += int(prepared)
    result.counts['proposed_updates'] += int(proposed)
    result.counts['completed_updates'] += int(completed)
    if not completed:
        return
    completion = result.json(dest / 'completed.json')
    gate = result.json(dest / 'economic_acceptance.json')
    author = result.json(dest / 'agent_decision.json')
    result.check(prepared and proposed, 'completion_requires_proposal', dest, 'A completed update must contain its preparation and frozen proposal')
    if completion is None or gate is None or author is None:
        return
    for field_name, expected in (('branch', branch), ('scenario_id', sid), ('week', week), ('candidate_count', 1),
                                  ('deployment_days', end - start), ('executed_solver', 'Gurobi'), ('external_api_calls', 0)):
        result.check(completion.get(field_name) == expected, 'completion_metadata', f'{dest}:{field_name}', f'Expected {expected}')
    result.updates.append(dict(branch=branch, scenario_id=sid, week=week,
                               start_date=str(DATES[start]), end_date=str(DATES[end - 1]),
                               accepted=bool(gate.get('passed')), candidate_count=gate.get('candidate_count'),
                               validation_gain_cny=gate.get('cumulative_gain_vs_fixed_cny'),
                               noninferior_days=gate.get('noninferior_days'),
                               information_end=author.get('information_end'), recorded_at=author.get('recorded_at')))
    if result.full:
        packet = result.json(dest / 'agent_input.json')
        ready = result.json(dest / 'authoring_ready.json')
        for document, path in ((packet, dest / 'agent_input.json'), (author, dest / 'agent_decision.json'), (ready, dest / 'authoring_ready.json')):
            if document is None:
                continue
            for name, expected in (('branch', branch), ('scenario_id', sid), ('week', week)):
                result.check(document.get(name) == expected, 'proposal_identity', f'{path}:{name}', f'Expected {expected}')
        if packet is not None:
            result.check(packet.get('history_days') == 3 and packet.get('proposal_information_end') == DATES[start - 5], 'author_history_boundary', dest, 'Author sees design days only')
            result.check(packet.get('proposal_budget') == 1 and packet.get('external_api_calls') == 0, 'author_budget', dest, 'One proposal and zero external calls')
            report_present = 'additional_attribution_report' in packet
            result.check(report_present == (branch == 'with_attribution'), 'branch_information_ablation', dest, 'Only with-attribution receives the additional report')
            if branch == 'without_attribution':
                result.check(not (dest / 'attribution_report.json').exists(), 'without_attribution_packet', dest, 'No attribution report in the without-attribution case')
            for name in ('previous_strategy', 'previous_proposal'):
                result.check(packet.get(name) == name + '.py', 'inheritance_pointer', dest, 'Previous source must come from the same branch')
            ordinary = packet.get('ordinary_forecast_feedback', {})
            result.check(ordinary.get('dates') == DATES[window:window + 3].tolist()
                         and ordinary.get('error_sign') == 'actual minus forecast', 'ordinary_feedback_dates', dest, 'Three first design days, actual-minus-forecast error')
            residual = actual[window:window + 3] - forecast[window:window + 3]
            for j, variable in enumerate(VARIABLES):
                err = residual[:, :, j]
                stats = ordinary.get('forecast_error_statistics', {}).get(variable, {})
                for name, expected in (('actual_minus_forecast_mean', err.mean()), ('mae', np.abs(err).mean()),
                                      ('rmse', np.sqrt((err ** 2).mean())), ('standard_deviation', err.std(ddof=1))):
                    result.close(stats.get(name), expected, 'ordinary_feedback_statistics', f'{dest}:{variable}:{name}', 1e-8)
            result.close(ordinary.get('actual_minus_forecast_daily_means'), residual.mean(axis=1), 'ordinary_daily_errors', dest, 1e-8)
            result.close(ordinary.get('residual_6hour_block_means'), residual.reshape(3, 4, 6, 3).mean((0, 2)), 'ordinary_block_errors', dest, 1e-8)
            raw_f = forecast[window:window + 3, :, 0]
            ratio = np.divide(actual[window:window + 3, :, 0], raw_f, out=np.ones_like(raw_f), where=raw_f > 1e-9)
            result.close(ordinary.get('load_ratio_daily_means'), ratio.mean(axis=1), 'ordinary_load_ratios', dest, 1e-8)
            result.close(ordinary.get('load_ratio_std'), ratio.std(ddof=1), 'ordinary_load_ratios', dest, 1e-8)
            result.close(ordinary.get('mean_actual'), actual[window:window + 3].mean((0, 1)), 'ordinary_actual_mean', dest, 1e-8)
            result.close(ordinary.get('mean_forecast'), forecast[window:window + 3].mean((0, 1)), 'ordinary_forecast_mean', dest, 1e-8)
            feedback = packet.get('realized_trading_feedback', [])
            result.check([r.get('date') for r in feedback] == DATES[window:window + 3].tolist(), 'trading_feedback_dates', dest, 'Feedback dates must be the first three design days')
            for item in feedback:
                expected = lookup.get(('fixed' if week == 1 else branch, sid, item.get('date')))
                result.check(expected is not None, 'trading_feedback_reference', dest, 'Previous own executed results must exist')
                if expected:
                    result.close([item.get(k) for k in FIELDS], [expected[k] for k in FIELDS], 'trading_feedback_amounts', dest)
        try:
            with _workspace.mapped_call(np.load, [0], dest / 'proposal_inputs.npz', allow_pickle=False) as z:
                result.close(z['forecast'], forecast[window:window + 3], 'author_forecast_packet', dest, 1e-9)
                result.close(z['actual'], actual[window:window + 3], 'author_actual_packet', dest, 1e-9)
                result.check(z['dates'].astype(str).tolist() == DATES[window:window + 3].tolist(), 'author_input_dates', dest, 'Exact three design dates')
        except (OSError, KeyError, ValueError) as exc:
            result.check(False, 'author_inputs_unreadable', dest, str(exc))
        for name, expected in (('proposal_count', 1), ('information_end', str(DATES[start - 5])),
                                ('validation_seen_before_submission', False), ('deployment_seen_before_submission', False)):
            result.check(author.get(name) == expected, 'author_submission', f'{dest}:{name}', f'Expected {expected}')
        result.check(generation_matches(dest, author), 'proposal_generation', dest, 'Completion metadata matches the submitted source')
        result.check(bool(author.get('evidence_and_modification_summary', '').strip()) and bool(author.get('recorded_at')), 'author_reasoning_record', dest, 'Individual reasoning text and submission time required')
        result.check((dest / 'strategy_modification.txt').exists(), 'strategy_text_preserved', dest, 'Individual strategy text must be saved')

    source = result.source(dest / 'proposal.py')
    accepted = result.source(dest / 'accepted_strategy.py')
    previous = result.source(dest / 'previous_strategy.py')
    previous_proposal = result.source(dest / 'previous_proposal.py')
    if any(value is None for value in (source, accepted, previous, previous_proposal)):
        return
    if result.full:
        previous_dir = result.run_dir / branch / f'{sid:03d}' / f'week_{week - 1:02d}'
        expected_previous = FIXED_SOURCE if week == 1 else result.source(previous_dir / 'accepted_strategy.py')
        expected_proposal = FIXED_SOURCE if week == 1 else result.source(previous_dir / 'proposal.py')
        result.check(previous == expected_previous and previous_proposal == expected_proposal, 'own_branch_inheritance', dest, 'Inherit the previous actually deployed policy and own frozen proposal')
        previous_completion = {} if week == 1 else result.json(previous_dir / 'completed.json') or {}
        if packet is not None:
            result.check(packet.get('previous_accepted') is (False if week == 1 else previous_completion.get('accepted')),
                         'previous_acceptance_feedback', dest, 'The inherited acceptance flag must describe the prior own update')
        source_kind = author.get('source_kind')
        result.check(source_kind in ('previous_strategy.py', 'previous_proposal.py'), 'proposal_source_kind', dest, 'Eligible inherited source required')
        try:
            _, tree = checked_policy(source)
            _, old_tree = checked_policy(previous if source_kind == 'previous_strategy.py' else previous_proposal)
            result.check(tree != old_tree, 'executable_strategy_change', dest, 'The proposal must change executable arithmetic')
        except Exception as exc:
            result.check(False, 'proposal_syntax', dest, f'{type(exc).__name__}: {exc}')
        if branch == 'with_attribution':
            _audit_attribution(result, dest, sid, week, forecast, actual, previous, lookup, gt_lookup)

    validation = gate.get('daily', [])
    try:
        validation_csv = _workspace.mapped_call(pd.read_csv, [0], dest / 'validation_daily.csv')
        result.check(validation_csv['date'].astype(str).tolist() == DATES[start - 4:start].tolist(),
                     'validation_csv_dates', dest, 'CSV covers exactly the four validation dates')
        result.close(validation_csv[['candidate_profit', 'fixed_profit', 'gain_vs_fixed']].to_numpy(),
                     [[r.get(k) for k in ('candidate_profit', 'fixed_profit', 'gain_vs_fixed')] for r in validation],
                     'validation_csv_matches_gate', dest)
    except (OSError, KeyError, ValueError) as exc:
        result.check(False, 'validation_csv_unreadable', dest, str(exc))
    result.check([row.get('date') for row in validation] == DATES[start - 4:start].tolist(), 'validation_dates', dest, 'Exactly the last four history dates')
    result.check(gate.get('candidate_count') == 1 and gate.get('validation_days') == 4
                 and gate.get('proposal_end') == DATES[start - 5] and gate.get('information_end') == DATES[start - 1], 'validation_metadata', dest, 'One frozen proposal, 3+4 chronological split')
    gains = []
    for offset, day in enumerate(range(start - 4, start)):
        if offset >= len(validation):
            continue
        item = validation[offset]
        result.check(item.get('history_start') == DATES[window] and item.get('history_end') == DATES[day - 1]
                     and item.get('history_days') == day - window, 'validation_calibration_boundary', dest, 'Validation calibration has preceding 3, 4, 5, 6 days, excluding evaluated day')
        spec = _policy_spec(result, source, forecast[day], forecast[window:day], actual[window:day], dest) if result.full else None
        record = check_saved_record(result, dest / 'solver_records' / f'validation_{DATES[day]}.json', actual[day], spec)
        fixed = lookup.get(('fixed', sid, str(DATES[day])))
        if record is not None and fixed is not None:
            value = float(record['realized']['profit'])
            gain = value - fixed['profit']
            gains.append(gain)
            result.close([item.get('candidate_profit'), item.get('fixed_profit'), item.get('gain_vs_fixed')], [value, fixed['profit'], gain], 'validation_accounting', dest)
        else:
            result.check(False, 'validation_reference_missing', dest, f'Validation/fixed data missing for {DATES[day]}')
    if len(gains) == 4:
        gains = np.asarray(gains)
        passed = bool(gains.sum() > .01 and np.sum(gains >= -.01) >= 3)
        result.check(gate.get('passed') is passed and completion.get('accepted') is passed, 'economic_acceptance_rule', dest, 'Gain > 0.01 CNY and at least three noninferior validation days')
        result.close(gate.get('cumulative_gain_vs_fixed_cny'), gains.sum(), 'acceptance_gain_sum', dest)
        result.check(gate.get('noninferior_days') == int(np.sum(gains >= -.01)), 'acceptance_noninferior_days', dest, 'Count uses >= -0.01 CNY')
        result.check(accepted == (source if passed else FIXED_SOURCE), 'fixed_fallback', dest, 'Accept proposal or fall back to the original fixed policy')

    calibration = result.json(dest / 'calibration.json') or []
    decisions = result.json(dest / 'decisions.json') or []
    result.check([r.get('date') for r in calibration] == DATES[start:end].tolist(), 'deployment_calibration_dates', dest, 'Ordered deployment dates required')
    result.check([r.get('date') for r in decisions] == DATES[start:end].tolist(), 'deployment_decision_dates', dest, 'Ordered frozen decisions required')
    try:
        csv_rows = _workspace.mapped_call(pd.read_csv, [0], dest / 'realized_daily.csv')
        result.check(csv_rows['date'].astype(str).tolist() == DATES[start:end].tolist(), 'deployment_csv_dates', dest, 'CSV must cover each deployment day exactly once')
    except (OSError, ValueError, KeyError) as exc:
        result.check(False, 'deployment_csv_unreadable', dest, str(exc))
        csv_rows = pd.DataFrame()
    for offset, day in enumerate(range(start, end)):
        context = dest / 'solver_records' / f'deployment_{DATES[day]}.json'
        spec = _policy_spec(result, accepted, forecast[day], forecast[day - 7:day], actual[day - 7:day], dest) if result.full else None
        record = check_saved_record(result, context, actual[day], spec)
        if record is None:
            continue
        values = _row_values(record)
        result.daily.append(dict(method=branch, scenario_id=sid, week=week, date=str(DATES[day]), **values))
        lookup[(branch, sid, str(DATES[day]))] = values
        if offset < len(calibration):
            item = calibration[offset]
            result.check(item.get('history_start') == DATES[day - 7] and item.get('history_end') == DATES[day - 1]
                         and item.get('history_days') == 7, 'deployment_calibration_boundary', context, 'Deployment calibration uses only the seven preceding days')
            result.check(item.get('internal_count') == record.get('internal_count'), 'calibration_internal_count', context, 'Counts agree with the executed solve')
            result.close(item.get('projection_counts'), record.get('projection_counts'), 'calibration_projection', context, 0.)
        if offset < len(decisions):
            result.check(decisions[offset].get('decision') == record['decision'] and decisions[offset].get('realized') == record['realized'], 'decision_archive_matches_solve', context, 'The archived decision/settlement must be the executed solve')
        if offset < len(csv_rows):
            item = csv_rows.iloc[offset]
            result.check(item.get('scenario_id') == sid and item.get('method') == branch and item.get('week') == week, 'daily_csv_identity', context, 'Correct scenario, branch and week')
            result.close([item.get(k) for k in FIELDS], [values[k] for k in FIELDS], 'daily_csv_profit', context)


def run_audit(run_dir=OUT, data_dir=DATA, full=True) -> AuditResult:
    """Read all saved records.  Completeness is checked before any final CI."""
    result = AuditResult(Path(run_dir), Path(data_dir), bool(full))
    try:
        with _workspace.mapped_call(np.load, [0], result.data_dir / 'truth.npz', allow_pickle=False) as z:
            actual, dates = z['actual'], z['dates'].astype(str)
        valid_truth = actual.shape == (368, 24, 3) and np.isfinite(actual).all() and np.array_equal(dates, DATES)
        result.check(valid_truth, 'truth_coverage', result.data_dir, 'Expected common 368 x 24 x 3 truth on 2024-07-07..2025-07-09')
        if not valid_truth:
            return finish_audit(result)
    except (OSError, ValueError, KeyError) as exc:
        result.check(False, 'truth_unreadable', result.data_dir, str(exc))
        return finish_audit(result)
    protocol_path = result.run_dir / 'protocol.json'
    if protocol_path.exists():
        protocol = result.json(protocol_path) or {}
        for field_name, expected in (('schema', 'shanxi_fire_seven_day_v1'), ('scenario_count', 50), ('window_days', 7),
                                    ('proposal_history_days', 3), ('validation_history_days', 4), ('deployment_calibration_days', 7),
                                    ('scored_dates', [str(SCORE_DATES[0]), str(SCORE_DATES[-1])]), ('scored_days', 361),
                                    ('scored_weeks', 52), ('final_week_days', 4), ('candidates_per_update', 1),
                                    ('update_every_days', 7), ('external_api_calls', 0), ('profit_based_reproposal', False)):
            result.check(protocol.get(field_name) == expected, 'frozen_protocol', protocol_path, f'{field_name} must equal {expected}')
    else:
        result.check(False, 'protocol_missing', protocol_path, 'The frozen experiment protocol is required')

    lookup, gt_lookup = {}, {}
    gt_found = 0
    for day, date in enumerate(DATES):
        path = result.run_dir / 'baselines' / 'groundtruth' / f'{date}.json'
        if not path.exists():
            continue
        record = check_saved_record(result, path, actual[day], normalized(actual[day][None]), groundtruth=True)
        if record is None:
            continue
        values = _row_values(record)
        gt_lookup[str(date)] = values
        if day >= 7:
            cert = record['decision'].get('certificate', {})
            gt_found += 1
            result.groundtruth.append(dict(date=str(date), week=(day - 7) // 7 + 1, **values,
                                           optimality_certified=bool(record.get('_audit_gt_certified', False)),
                                           solver_status=cert.get('status'), objective_cny=cert.get('objective_cny'),
                                           solver_bound_cny=cert.get('objective_bound_cny'),
                                           settlement_upper_bound_cny=record.get('_audit_gt_settlement_upper_bound_cny')))
    result.coverage.append(dict(kind='groundtruth', method='groundtruth', scenario_id='', expected=361, observed=gt_found))
    forecasts = {}
    for sid in SCENARIOS:
        try:
            with _workspace.mapped_call(np.load, [0], result.data_dir / 'formal' / f'formal_{sid:03d}.npz', allow_pickle=False) as z:
                forecast = z['forecast']
                result.check(np.array_equal(z['dates'].astype(str), DATES), 'scenario_dates', sid, 'Same 368-day dates')
                result.close(z['actual'], actual, 'scenario_common_truth', sid, 0.)
            valid = forecast.shape == (368, 24, 3) and np.isfinite(forecast).all()
            result.check(valid, 'scenario_forecast_coverage', sid, 'Finite 368 x 24 x 3 forecast')
            if not valid:
                continue
            forecasts[sid] = forecast
        except (OSError, ValueError, KeyError) as exc:
            result.check(False, 'scenario_unreadable', sid, str(exc))
            continue
        for method in ('fixed', 'rolling_stochastic'):
            found = 0
            for day in range(0 if method == 'fixed' else 7, 368):
                path = result.run_dir / 'baselines' / method / f'{sid:03d}' / f'{DATES[day]}.json'
                if not path.exists():
                    continue
                source_outcomes = forecast[day][None] if method == 'fixed' else forecast[day][None] + actual[day - 7:day] - forecast[day - 7:day]
                spec = normalized(source_outcomes) if full else None
                record = check_saved_record(result, path, actual[day], spec)
                if record is None:
                    continue
                values = _row_values(record)
                lookup[(method, sid, str(DATES[day]))] = values
                if day >= 7:
                    found += 1
                    result.daily.append(dict(method=method, scenario_id=sid, week=(day - 7) // 7 + 1, date=str(DATES[day]), **values))
            result.coverage.append(dict(kind='daily', method=method, scenario_id=sid, expected=361, observed=found))
    for branch in BRANCHES:
        for sid in SCENARIOS:
            if sid not in forecasts:
                continue
            before = len(result.daily)
            for week in WEEKS:
                try:
                    _audit_case(result, branch, sid, week, forecasts[sid], actual, lookup, gt_lookup)
                except (KeyError, TypeError, ValueError, OSError, IndexError) as exc:
                    result.check(False, 'case_audit_exception', f'{branch}/{sid:03d}/week_{week:02d}', f'{type(exc).__name__}: {exc}')
            result.coverage.append(dict(kind='daily', method=branch, scenario_id=sid, expected=361, observed=len(result.daily) - before))

    for week in WEEKS:
        path = result.run_dir / 'proposal_barriers' / f'week_{week:02d}.json'
        observed = sum((result.run_dir / branch / f'{sid:03d}' / f'week_{week:02d}' / 'proposal.py').exists()
                       and (result.run_dir / branch / f'{sid:03d}' / f'week_{week:02d}' / 'agent_decision.json').exists()
                       for branch in BRANCHES for sid in SCENARIOS)
        result.coverage.append(dict(kind='proposal_barrier', method='both_adaptive', scenario_id=f'week_{week:02d}', expected=100, observed=observed if path.exists() else 0))
        if path.exists():
            barrier = result.json(path) or {}
            result.counts['proposal_barriers'] += 1
            result.check(barrier.get('week') == week and barrier.get('proposals') == 100
                         and barrier.get('all_frozen_before_validation') is True and observed == 100,
                         'all_proposals_barrier', path, 'All 100 proposals must be frozen before any validation in the week')
            if full:
                timestamp = barrier.get('recorded_at')
                if timestamp:
                    try:
                        boundary = datetime.fromisoformat(timestamp)
                        frozen = barrier.get('proposal_records', [])
                        result.check(len(frozen) == 100 and {(r.get('branch'), r.get('scenario_id')) for r in frozen}
                                     == {(branch, sid) for branch in BRANCHES for sid in SCENARIOS},
                                     'barrier_manifest_coverage', path, 'All 100 branch/scenario identities must be frozen exactly once')
                        frozen_lookup = {(r.get('branch'), r.get('scenario_id')): r for r in frozen}
                        for branch in BRANCHES:
                            for sid in SCENARIOS:
                                author = result.json(result.run_dir / branch / f'{sid:03d}' / f'week_{week:02d}' / 'agent_decision.json') or {}
                                result.check(datetime.fromisoformat(author['recorded_at']) <= boundary, 'proposal_precedes_barrier', path, f'{branch}/{sid:03d} must be submitted before validation barrier')
                                result.check(frozen_lookup.get((branch, sid), {}).get('recorded_at') == author['recorded_at'],
                                             'barrier_submission_manifest', path, f'{branch}/{sid:03d} frozen submission time must match')
                    except (KeyError, TypeError, ValueError) as exc:
                        result.check(False, 'barrier_time_unreadable', path, str(exc))
                else:
                    result.check(False, 'barrier_time_not_recorded', path, 'The count/barrier statement is present, but chronology cannot be independently timestamp-checked', severity='warning')
    result.coverage.append(dict(kind='completed_updates', method='both_adaptive', scenario_id='', expected=5200, observed=result.counts['completed_updates']))
    result.coverage.append(dict(kind='proposed_updates', method='both_adaptive', scenario_id='', expected=5200, observed=result.counts['proposed_updates']))
    result.coverage.append(dict(kind='barrier_count', method='both_adaptive', scenario_id='', expected=52, observed=result.counts['proposal_barriers']))
    return finish_audit(result)


def finish_audit(result: AuditResult) -> AuditResult:
    daily = pd.DataFrame(result.daily)
    gt = pd.DataFrame(result.groundtruth)
    coverage_complete = bool(result.coverage) and all(r['observed'] == r['expected'] for r in result.coverage)
    exact_grid = len(daily) == 50 * 361 * 4
    if len(daily):
        result.check(not daily.duplicated(['method', 'scenario_id', 'date']).any(), 'unique_daily_rows', result.run_dir, 'No duplicate scenario/method/date observations')
        for method in METHODS:
            subset = daily[daily['method'] == method]
            exact_grid = exact_grid and len(subset) == 50 * 361 and set(subset['scenario_id']) == set(SCENARIOS)
            if len(subset):
                for sid, frame in subset.groupby('scenario_id'):
                    exact_grid = exact_grid and sorted(frame['date']) == SCORE_DATES.tolist()
    else:
        exact_grid = False
    exact_gt = len(gt) == 361 and (gt.empty is False) and sorted(gt['date']) == SCORE_DATES.tolist()
    if len(gt):
        result.check(not gt['date'].duplicated().any(), 'groundtruth_not_replicated', result.run_dir, 'One shared Groundtruth record per day, no 50-sample duplication')
    gt_certified = exact_gt and bool(gt['optimality_certified'].all())
    if result.full and gt_certified and len(daily):
        bounds = gt[['date', 'settlement_upper_bound_cny']]
        checked = daily.merge(bounds, on='date', validate='many_to_one')
        violations = checked[checked['profit'] > checked['settlement_upper_bound_cny'] + MONEY_TOL]
        result.check(violations.empty, 'groundtruth_certified_upper_bound', result.run_dir,
                     f'{len(violations)} method-days exceed the independently checked numerical Groundtruth bound')
    complete = bool(coverage_complete and exact_grid and exact_gt and result.counts['completed_updates'] == 5200 and result.counts['proposal_barriers'] == 52)
    errors = sum(issue['severity'] == 'error' for issue in result.issues)
    warnings = sum(issue['severity'] == 'warning' for issue in result.issues)
    result.report = dict(schema='shanxi_fire_saved_record_audit_v1',
                         run_dir=str(result.run_dir.resolve()), data_dir=str(result.data_dir.resolve()),
                         audit_scope='full_independent_reconstruction' if result.full else 'progress_only',
                         external_api_calls=0, optimizer_calls=0, new_proposals=0,
                         coverage_complete=complete, final_statistics_allowed=bool(complete and result.full and errors == 0),
                         expected_scored_records=72200, observed_scored_records=len(daily),
                         expected_groundtruth_days=361, observed_groundtruth_days=len(gt),
                         completed_updates=result.counts['completed_updates'], expected_updates=5200,
                         proposed_updates=result.counts['proposed_updates'], proposal_barriers=result.counts['proposal_barriers'],
                         groundtruth_single_path=True, groundtruth_optimality_certified=bool(gt_certified),
                         groundtruth_certified_days=int(gt['optimality_certified'].sum()) if len(gt) else 0,
                         error_count=errors, warning_count=warnings, checks=result.counts['checks'],
                         independently_checked_solver_records=result.counts['solver_records_independently_checked'],
                         statistical_unit='One whole-period cumulative result per forecast trajectory; 50 paired trajectories, not hourly/daily independent observations',
                         limitations=['Audit verifies saved inputs, computations and declared author packets; it cannot reconstruct unsaved proposal generator context.',
                                      'Groundtruth is optimal only within the stated common independent-day, cent-grid, zero-reserve model; solver numerical tolerances remain explicit.'])
    return result


def write_audit(result: AuditResult, output_dir: Path):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(result.coverage, columns=['kind', 'method', 'scenario_id', 'expected', 'observed']).to_csv(output_dir / 'coverage.csv', index=False)
    pd.DataFrame(result.issues, columns=['severity', 'code', 'context', 'detail']).to_csv(output_dir / 'issues.csv', index=False)
    write_json(output_dir / 'audit_status.json', result.report)
    report = result.report
    lines = [
        '山西火电 7 天窗口实验记录审计',
        f"审计目录：{report['run_dir']}",
        f"审计范围：{'独立重算出清、七项结算、历史输入及验收' if result.full else '进度核对；尚未完成独立结算审计'}",
        f"四方法日记录：{report['observed_scored_records']}/72200；共享 Groundtruth：{report['observed_groundtruth_days']}/361 日。",
        f"完整更新：{report['completed_updates']}/5200；已提交提案：{report['proposed_updates']}/5200；全提案屏障：{report['proposal_barriers']}/52 周。",
        f"错误：{report['error_count']}；提示：{report['warning_count']}；独立复核求解记录：{report['independently_checked_solver_records']}。",
        f"Groundtruth 数值最优证书满足：{report['groundtruth_certified_days']}/361 日。",
        'Groundtruth 只是一条共享真实输入路径，不将其复制为 50 个独立样本。',
        '共同模型：独立日内，日初开机 72 小时/200 MW；合法停机前缀；10 段单调分币报价 0—1500；预留量共同为 0。',
        '报价/启停/调频先冻结；独立使用真实 DA 出清，再用真实 Q、RT 重算七项收入成本；不读取策略保存的出清量来替代真实出清。',
        '归因及推理前 3 天；验证后 4 天的校准分别使用此前 3/4/5/6 天；部署每日只使用此前 7 天。',
        '均值置信区间的样本单位是完整预测轨迹的累计利润；每日、每小时和周次不是独立重复样本。',
        '记录审计能够验证保存的信息边界与数值计算，不能证明未保存的 proposal generator 上下文；屏障缺少时间记录时单独提示。',
        '数值最优证书仅适用于本次统一交易模型及其数值容差，不代表真实电力系统全部规则下的最优。',
        '',
        '允许发布完整结果及置信区间。' if report['final_statistics_allowed'] else '当前仅为进度/完整性审计，禁止据此发布最终利润置信区间。',
    ]
    if result.issues:
        lines += ['', '前 20 项审计问题（完整列表见 issues.csv）：']
        lines += [f"{r['severity']} | {r['code']} | {r['context']} | {r['detail']}" for r in result.issues[:20]]
    (output_dir / '审计报告.txt').write_text('\n'.join(lines) + '\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run-dir', type=Path, default=OUT)
    parser.add_argument('--data-dir', type=Path, default=DATA)
    parser.add_argument('--output-dir', type=Path)
    parser.add_argument('--progress-only', action='store_true', help='Coverage only; cannot authorize final confidence intervals')
    args = parser.parse_args()
    result = run_audit(args.run_dir, args.data_dir, full=not args.progress_only)
    destination = args.output_dir or args.run_dir / 'audit'
    write_audit(result, destination)
    print(f"审计记录已保存：{destination.resolve()}；完整={result.report['coverage_complete']}；允许最终统计={result.report['final_statistics_allowed']}")
    return 0 if result.report['final_statistics_allowed'] or args.progress_only else 2


if __name__ == '__main__':
    raise SystemExit(main())
