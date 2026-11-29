"""Exact four-factor cash attribution on frozen historical execution states.

This module never authors a strategy. Counterfactuals replace distribution centers
after calibration; residuals, weights, options and actual settlement remain fixed.
Positive monetary contribution means that correcting the factor increased profit.
Costs have a negative sign in the profit decomposition. All 16 coalitions remain
in each layer, including negative effects and all-corrected non-oracle results.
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


import copy
import gzip
import json
import math
Path = _workspace.WorkspacePath
from typing import Callable

import numpy as np

from policy_support import KEYS, fixed_distribution, validate_distribution

VERSION = 'pjm_effective_center_cash_shapley_v1'
CASH_SIGNS = {'da_revenue': 1., 'rt_deviation_revenue': 1.,
              'degradation_cost': -1., 'curtailment_cost': -1.}
CASH_FIELDS = (*CASH_SIGNS, 'net_profit')
MONEY_TOL = 1e-5
ACTION_TOL = 1e-5


def plain(value):
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, dict):
        return {str(k): plain(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [plain(x) for x in value]
    return value


def save_gzip(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(path, 'wt', encoding='utf-8') as handle:
        json.dump(plain(value), handle, ensure_ascii=False, allow_nan=False)


def read_gzip(path):
    with gzip.open(path, 'rt', encoding='utf-8') as handle:
        return json.load(handle)


def exact_shapley(values):
    """Four factors, binary coalition-mask ordering, exact factorial weights."""
    values = np.asarray(values, dtype=float)
    if values.shape[0] != 16 or not np.isfinite(values).all():
        raise ValueError('All 16 finite coalition values are required')
    result = np.zeros((4,) + values.shape[1:])
    for factor in range(4):
        bit = 1 << factor
        for mask in range(16):
            if mask & bit:
                continue
            size = mask.bit_count()
            weight = math.factorial(size) * math.factorial(3-size) / 24.
            result[factor] += weight * (values[mask | bit] - values[mask])
    if not np.allclose(result.sum(axis=0), values[15]-values[0], rtol=1e-11, atol=MONEY_TOL):
        raise AssertionError('Shapley efficiency identity failed')
    return result


def cash_values(result):
    cash = result['cash_components']
    values = np.asarray([cash[k] for k in CASH_FIELDS], dtype=float)
    if not np.isfinite(values).all():
        raise ValueError('Nonfinite cash ledger')
    ledger_profit = sum(CASH_SIGNS[k] * cash[k] for k in CASH_SIGNS)
    if abs(ledger_profit-cash['net_profit']) > MONEY_TOL:
        raise AssertionError('Cash ledger does not close')
    if 'profit' in result and abs(result['profit']-cash['net_profit']) > MONEY_TOL:
        raise AssertionError('Top-level and ledger profit disagree')
    return values


def compare_null_replay(replay, saved):
    """Verify cash AND the executed state path, rather than profit alone."""
    if saved is None:
        return {'status': 'no_saved_reference'}
    cash_error = float(np.max(np.abs(cash_values(replay)-cash_values(saved))))
    expected_keys = ('da_commitment', 'net_injection', 'charge', 'discharge',
                     'pv_used', 'curtailment', 'energy', 'soc')
    action_errors = {}
    for key in expected_keys:
        a = np.asarray(replay['actions'][key], dtype=float)
        b = np.asarray(saved['actions'][key], dtype=float)
        if a.shape != b.shape:
            raise AssertionError(f'Null replay shape mismatch: {key}')
        action_errors[key] = float(np.max(np.abs(a-b)))
    action_error = max(action_errors.values())
    if cash_error > MONEY_TOL or action_error > ACTION_TOL:
        raise AssertionError(f'Null replay disagrees with historical execution: cash={cash_error}, actions={action_errors}')
    return {'status': 'passed', 'max_cash_difference_usd': cash_error,
            'max_action_difference_native_units': action_error,
            'action_differences': action_errors}


def execution_diagnostics(forecast, actual, result, distribution):
    """Descriptive historical constraints; no claim of global MILP dual effects."""
    actions = {k: np.asarray(v, dtype=float) for k, v in result['actions'].items()}
    energy, charge, discharge = actions['energy'], actions['charge'], actions['discharge']
    net, curtailment = actions['net_injection'], actions['curtailment']
    tol = 1e-4
    count_near = lambda array, target: int(np.count_nonzero(np.abs(array-target) <= tol))
    errors = {}
    for key in KEYS:
        truth = np.asarray(actual[key], dtype=float)
        raw = np.asarray(forecast[key], dtype=float)-truth
        effective = np.asarray(distribution['center'][key], dtype=float)-truth
        use = truth > 0 if key.endswith('_pv') else np.ones_like(truth, dtype=bool)
        errors[key] = {
            'error_direction': 'forecast_minus_actual',
            'raw_mean_error': float(raw.mean()), 'raw_mae': float(np.abs(raw).mean()),
            'effective_center_mean_error': float(effective.mean()),
            'effective_center_mae': float(np.abs(effective).mean()),
            'effective_center_active_mae': float(np.abs(effective[use]).mean()) if use.any() else None,
            'unit': 'capacity_factor' if key.endswith('_pv') else 'USD/MWh'}
    true_spread = np.asarray(actual['da_price'])-np.asarray(actual['rt_price']).reshape(24, 2).mean(1)
    center = distribution['center']
    predicted_spread = np.asarray(center['da_price'])-np.asarray(center['rt_price']).reshape(24, 2).mean(1)
    nonzero = (np.abs(true_spread) > 1e-9) & (np.abs(predicted_spread) > 1e-9)
    return {'interpretation': 'Ex-post descriptive binding counts; not global causal MILP duals.',
            'forecast_errors': errors,
            'soc_zero_boundaries': count_near(energy, 0.),
            'soc_full_boundaries': count_near(energy, 200.),
            'charge_power_limit_intervals': count_near(charge, 50.),
            'discharge_power_limit_intervals': count_near(discharge, 50.),
            'export_limit_intervals': count_near(net, 100.),
            'import_limit_intervals': count_near(net, -50.),
            'charge_ramp_binding_intervals': count_near(np.abs(np.diff(np.r_[0., charge])), 30.),
            'discharge_ramp_binding_intervals': count_near(np.abs(np.diff(np.r_[0., discharge])), 30.),
            'curtailment_mwh': float(.5*curtailment.sum()),
            'throughput_mwh': float(.5*(charge+discharge).sum()),
            'negative_actual_da_price_hours': int((np.asarray(actual['da_price']) < 0).sum()),
            'negative_actual_rt_price_intervals': int((np.asarray(actual['rt_price']) < 0).sum()),
            'da_rt_spread_wrong_sign_hours': int((np.sign(true_spread[nonzero]) != np.sign(predicted_spread[nonzero])).sum()),
            'spread_nonzero_comparable_hours': int(nonzero.sum())}


def attribute_day(forecast, actual, distribution, expected_result=None,
                  cache_dir=None, runner: Callable | None = None):
    if runner is None:
        from model import run_day
        runner = run_day
    distribution = validate_distribution(distribution)
    cache = Path(cache_dir) if cache_dir is not None else None
    record = plain({'version': VERSION, 'forecast': forecast, 'actual': actual,
                    'distribution': distribution})
    if cache is not None:
        cache.mkdir(parents=True, exist_ok=True)
        input_path = cache/'inputs.json.gz'
        if input_path.exists():
            if read_gzip(input_path) != record:
                raise ValueError('Attribution inputs changed: preserve old cache and use a new directory')
        else:
            save_gzip(input_path, record)
    values, coalition_rows = [], []
    null = None
    for mask in range(16):
        factors = [k for j, k in enumerate(KEYS) if mask & (1 << j)]
        result_path = cache/f'coalition_{mask:02d}.json.gz' if cache is not None else None
        if result_path is not None and result_path.exists():
            result = read_gzip(result_path)
            provenance = 'cached_identical_inputs'
        else:
            overrides = {k: np.asarray(actual[k], dtype=float) for k in factors}
            result = runner(forecast, actual, distribution, overrides=overrides)
            provenance = 'replayed'
            if result_path is not None:
                save_gzip(result_path, result)
        value = cash_values(result)
        values.append(value)
        if mask == 0:
            null = result
            null_check = compare_null_replay(result, expected_result)
        coalition_rows.append({'mask': mask, 'corrected_factors': factors,
                               'cash_components': plain(result['cash_components']),
                               'result_record': str(result_path.resolve()) if result_path else None,
                               'provenance': provenance})
    contributions = exact_shapley(np.asarray(values))
    raw_components = {key: {field: float(contributions[i, j]) for j, field in enumerate(CASH_FIELDS)}
                      for i, key in enumerate(KEYS)}
    signed_components = {key: {field: CASH_SIGNS[field]*raw_components[key][field] for field in CASH_SIGNS}
                         for key in KEYS}
    for key in KEYS:
        if abs(sum(signed_components[key].values())-raw_components[key]['net_profit']) > MONEY_TOL:
            raise AssertionError('Signed profit component decomposition does not close')
    return {'factor_order': list(KEYS), 'coalition_count': 16,
            'monetary_contributions_usd': {k: raw_components[k]['net_profit'] for k in KEYS},
            'raw_cash_field_contributions_usd': raw_components,
            'signed_profit_component_contributions_usd': signed_components,
            'null_profit_usd': float(values[0][-1]),
            'all_corrected_profit_usd': float(values[-1][-1]),
            'all_corrected_minus_null_usd': float(values[-1][-1]-values[0][-1]),
            'null_replay_check': null_check,
            'null_cash_components': plain(null['cash_components']),
            'execution_diagnostics': execution_diagnostics(forecast, actual, null, distribution),
            'coalitions': coalition_rows,
            'semantics': 'Correcting effective centers with frozen residuals/weights/options; all-corrected is not Groundtruth.'}


def _same_solver_distribution(first, second):
    fields = ('center', 'residuals', 'weights', 'options')
    return plain({k: first.get(k, {}) for k in fields}) == plain({k: second.get(k, {}) for k in fields})


def _aggregate(layer_days):
    out = {'day_count': len(layer_days), 'days': layer_days,
           'monetary_contributions_usd': {},
           'signed_profit_component_contributions_usd': {},
           'raw_cash_field_contributions_usd': {}}
    for key in KEYS:
        out['monetary_contributions_usd'][key] = sum(d['monetary_contributions_usd'][key] for d in layer_days)
        out['signed_profit_component_contributions_usd'][key] = {
            field: sum(d['signed_profit_component_contributions_usd'][key][field] for d in layer_days)
            for field in CASH_SIGNS}
        out['raw_cash_field_contributions_usd'][key] = {
            field: sum(d['raw_cash_field_contributions_usd'][key][field] for d in layer_days)
            for field in CASH_FIELDS}
    for key in ('null_profit_usd', 'all_corrected_profit_usd', 'all_corrected_minus_null_usd'):
        out[key] = sum(d[key] for d in layer_days)
    out['shapley_closure_error_usd'] = abs(sum(out['monetary_contributions_usd'].values())-out['all_corrected_minus_null_usd'])
    if out['shapley_closure_error_usd'] > MONEY_TOL:
        raise AssertionError('Three-day Shapley sum does not close')
    return out


def build_report(days, cache_dir=None, runner: Callable | None = None):
    """Consume only the three settled inference dates supplied by the controller.

    Each day contains date, forecast, actual, deployed_distribution,
    deployed_result and fixed_result. No historical policy is reconstructed from
    shortened calibration history here: the saved deployed distribution is used.
    """
    if len(days) != 3:
        raise ValueError('The confirmed inference window contains exactly three days')
    dates = [str(day['date']) for day in days]
    if dates != sorted(set(dates)):
        raise ValueError('Inference dates must be ordered and distinct')
    fixed_days, deployed_days = [], []
    cache = Path(cache_dir) if cache_dir is not None else None
    for day in days:
        forecast, actual = day['forecast'], day['actual']
        fixed = day.get('fixed_distribution')
        if fixed is None:
            fixed = fixed_distribution(forecast)
        fixed = validate_distribution(fixed)
        deployed = validate_distribution(day['deployed_distribution'])
        base_cache = cache/day['date'] if cache is not None else None
        first = attribute_day(forecast, actual, fixed, day['fixed_result'],
                              base_cache/'fixed_reference' if base_cache else None, runner)
        first['date'] = day['date']
        if _same_solver_distribution(fixed, deployed):
            second = copy.deepcopy(first)
            second['reused_exactly_identical_reference_distribution'] = True
            # Both saved executions must match, even if only one replay is needed.
            cross_check = compare_null_replay(day['fixed_result'], day['deployed_result'])
            second['identical_layer_saved_execution_check'] = cross_check
        else:
            second = attribute_day(forecast, actual, deployed, day['deployed_result'],
                                   base_cache/'current_policy' if base_cache else None, runner)
            second['date'] = day['date']
            second['reused_exactly_identical_reference_distribution'] = False
        fixed_days.append(first)
        deployed_days.append(second)
    return {'version': VERSION, 'information_dates': dates,
            'information_end': dates[-1], 'recipient_branch': 'with_attribution',
            'cash_unit': 'USD', 'factor_order': list(KEYS),
            'positive_meaning': 'Replacing this effective forecast factor with historical truth increased settled cash profit.',
            'cost_sign': 'Signed profit components negate positive cost increases; raw cost field contributions are also preserved.',
            'counterfactual_state': 'Every run starts from the same independent-day initial state and evolves its own SOC/actions.',
            'fixed_reference': _aggregate(fixed_days),
            'current_policy': _aggregate(deployed_days),
            'limitations': ['All-corrected is the same policy with corrected effective input centers, not the jointly optimal Groundtruth.',
                           'Signed effects may be negative; no positive-profit clipping or coalition deletion is applied.',
                           'Binding counts describe constraints along realized paths, not global MILP causal dual values.']}
