"""Read-only numerical and chronological audit of the full proposal generator replay.

No optimizer is called. Policy arithmetic is replayed with the optimizer entry
points replaced by input recorders, and saved bids are settled independently.
Progress mode reports coverage/checks, never partial profit rankings or CIs.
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
import ast
from collections import Counter
from dataclasses import dataclass
from datetime import datetime
from functools import lru_cache
import json
Path = _workspace.WorkspacePath
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd

from scenarios import DEFAULT_RUN
from summarize_all import check_decisions, independent_profit

OUT = DEFAULT_RUN / 'agent_full_period_v4'
METHODS = ('with_attribution', 'without_attribution', 'fixed', 'rolling_stochastic')
BRANCHES = ('without_attribution', 'with_attribution')
COSTS = ('spread_cost', 'deficit_cost', 'excess_cost', 'dev_neg_cost', 'dev_pos_cost')
SUPPORTS = ('policy_replay_support', 'gurobi_policy_replay_support', 'agent_replay_support', 'gurobi_agent_replay_support', 'full_replay_support')
MONEY_TOL = 1e-4
QUALITY_TOL = 1e-6


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def read_json(path):
    return json.loads(Path(path).read_text())


def write_json(path, value):
    """Only audit/report products use this writer; execution artifacts are read-only."""
    def convert(x):
        if isinstance(x, np.ndarray): return x.tolist()
        if isinstance(x, np.generic): return x.item()
        raise TypeError(type(x).__name__)
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2, default=convert, allow_nan=False))


def close(actual, expected, label, atol=MONEY_TOL, rtol=0.):
    a, b = np.asarray(actual), np.asarray(expected)
    require(a.shape == b.shape, f'{label}: shape {a.shape} != {b.shape}')
    require(np.allclose(a, b, atol=atol, rtol=rtol, equal_nan=True), f'{label}: numeric mismatch')
    return float(np.nanmax(np.abs(a-b))) if a.size else 0.


def same(actual, expected, label):
    require(np.array_equal(actual, expected), f'{label}: values/order differ')


def normalized_source(source):
    """Mirror the documented, technical-only inheritance normalization."""
    for module in SUPPORTS[:-1]:
        source = source.replace(f'from {module} import ', 'from full_replay_support import ')
    if 'safe_ratio' not in source:
        source = 'from full_replay_support import safe_ratio\n' + source
    for expression in ('ha[:,:,0]/np.maximum(hf[:,:,0],1e-9)', 'ha[:,:,0]/hf[:,:,0]'):
        source = source.replace(expression, 'safe_ratio(ha[:,:,0],hf[:,:,0])')
    return source


def safe_ratio(actual, forecast):
    return np.divide(actual, forecast, out=np.ones_like(actual, dtype=float), where=forecast > 1e-9)


def parameter_packet(current, history_forecast, history_actual):
    """The unchanged public parameter interface, without importing Gurobi."""
    return dict(lt_price=current[:, 1].copy(), da_price=current[:, 2].copy(),
        forecast_load=current[:, 0].copy(), num_time_steps=24, num_days=1., num_segments=2,
        bid_quantity_upper_bound=1.2*current[:, 0], bid_price_upper_bound=np.full(24, 2000.),
        bid_price_lower_bound=np.zeros(24), alpha_0=.60,
        history_forecast=history_forecast.copy(), history_actual=history_actual.copy(),
        history_errors=history_forecast-history_actual)


def policy_inputs(params):
    current = np.column_stack([params['forecast_load'], params['lt_price'], params['da_price']])
    return (current, np.asarray(params.get('history_forecast', np.empty((0, 24, 3))), float),
        np.asarray(params.get('history_actual', np.empty((0, 24, 3))), float),
        np.asarray(params['bid_quantity_upper_bound'], float))


@lru_cache(maxsize=12000)
def checked_policy(source):
    """Accept the arithmetic policy interface, excluding file/network/dynamic access.

    Imports are checked then removed before execution. Thus even a fixed fallback
    is captured locally rather than invoking its imported Gurobi implementation.
    This is a scope check for these authored artifacts, not a general sandbox.
    """
    tree = ast.parse(source)
    allowed_helpers = {'inputs', 'expected_cap', 'expected_two_price', 'fixed', 'safe_ratio'}
    forbidden_names = {'open', 'exec', 'eval', 'compile', '__import__', 'globals', 'locals',
        'getattr', 'setattr', 'delattr', 'vars', 'dir', 'input', 'breakpoint'}
    forbidden_attrs = {'load', 'loads', 'loadtxt', 'genfromtxt', 'fromfile', 'fromregex',
        'save', 'savez', 'savez_compressed', 'savetxt', 'tofile', 'dump', 'dumps',
        'ctypes', 'ctypeslib', 'memmap', 'f2py', 'DataSource', 'random'}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            require(all(a.name == 'numpy' and a.asname == 'np' for a in node.names), 'Policy import outside numpy')
        elif isinstance(node, ast.ImportFrom):
            require(node.module in SUPPORTS and node.level == 0 and all(
                a.name in allowed_helpers and a.asname is None for a in node.names), 'Policy helper import outside declared interface')
        elif isinstance(node, ast.Name):
            require(node.id not in forbidden_names and not node.id.startswith('__'), f'Policy dynamic/I/O name: {node.id}')
        elif isinstance(node, ast.Attribute):
            require(not node.attr.startswith('_') and node.attr not in forbidden_attrs,
                f'Policy dynamic/I/O attribute: {node.attr}')
        elif isinstance(node, (ast.Global, ast.Nonlocal, ast.ClassDef, ast.AsyncFunctionDef)):
            raise AssertionError(f'Policy outside arithmetic interface: {type(node).__name__}')
    require(sum(isinstance(n, ast.FunctionDef) and n.name == 'solve_strategy' for n in tree.body) == 1,
        'Policy must define exactly one solve_strategy')
    tree.body = [n for n in tree.body if not isinstance(n, (ast.Import, ast.ImportFrom))]
    # Comments and import normalization cannot count as a newly authored change.
    executable = ast.dump(tree, include_attributes=False)
    return compile(tree, '<audited-policy-arithmetic>', 'exec'), executable


def capture_inputs(source, params):
    compiled, _ = checked_policy(source)
    captures = []
    token = object()
    def record(current, upper, outcomes, weights=None, price_grid=None, capped=False):
        captures.append(dict(current=np.asarray(current).copy(), upper=np.asarray(upper).copy(),
            outcomes=np.asarray(outcomes).copy(), weights=np.array([]) if weights is None else np.asarray(weights).copy(),
            price_grid=np.array([]) if price_grid is None else np.asarray(price_grid).copy(),
            weights_are_default=weights is None, unrestricted_price_grid=price_grid is None, capped=capped))
        return token
    def cap(current, upper, outcomes, weights=None):
        return record(current, upper, outcomes, weights, capped=True)
    def fixed(params):
        current, _, _, upper = policy_inputs(params)
        return cap(current, upper, current[None])
    def numpy_import(name, globals=None, locals=None, fromlist=(), level=0):
        # Some NumPy scalar dispatch paths lazily import NumPy internals using
        # the caller's builtins. Authored __import__ access is rejected above.
        require(level == 0 and (name == 'numpy' or name.startswith('numpy.')), f'Unexpected NumPy internal import: {name}')
        return __import__(name, globals, locals, fromlist, level)
    namespace = dict(np=np, inputs=policy_inputs, expected_cap=cap, expected_two_price=record,
        fixed=fixed, safe_ratio=safe_ratio, __builtins__={
            name: value for name, value in dict(len=len, range=range, int=int, float=float,
                bool=bool, min=min, max=max, abs=abs, sum=sum, enumerate=enumerate,
                zip=zip, list=list, tuple=tuple, dict=dict, sorted=sorted, __import__=numpy_import).items()})
    saved_params = {k: v.copy() if isinstance(v, np.ndarray) else v for k, v in params.items()}
    exec(compiled, namespace)
    result = namespace['solve_strategy'](params)
    require(result is token and len(captures) == 1, 'Policy must return one recorded optimizer call')
    for key in params:
        same(params[key], saved_params[key], f'Unchanged public input {key}')
    return captures[0]


def settlement_terms(q, segments, prices, actual):
    """Independent original-market hourly cost terms before summing."""
    load, lt, da = (actual[..., j] for j in range(3))
    clear = (segments*(prices >= lt[..., None])).sum(axis=-1)
    delta = lt-da
    pos, neg = np.maximum(delta, 0), np.maximum(-delta, 0)
    return np.stack([delta*clear, 1.5*pos*np.maximum(.30*load-q, 0),
        1.2*neg*np.maximum(q-1.08*load, 0), 1.1*pos*np.maximum(.20*load-clear, 0),
        .9*neg*np.maximum(clear-.55*load, 0)], axis=-1)


def settlement_components(q, segments, prices, actual):
    """Independent original-market settlement, including all five cost terms."""
    parts = settlement_terms(q, segments, prices, actual)
    totals = parts.sum(axis=-2)
    result = {key: totals[..., i] for i, key in enumerate(COSTS)}
    result.update(total_settlement=totals.sum(axis=-1), profit=-totals.sum(axis=-1))
    return result


def fixed_reference(forecast, upper=None):
    """Cheap closed finite-hinge check of the three initial fixed-history days."""
    upper = 1.2*forecast[:, 0] if upper is None else np.asarray(upper)
    load = forecast[:, 0]
    knots = np.clip(np.stack([np.zeros(24), upper, .30*load, 1.08*load, .20*load, .55*load]), 0, upper)
    delta = forecast[:, 1]-forecast[:, 2]
    clear = knots*(forecast[:, 1] <= 2000)
    cost = (delta*clear + 1.5*np.maximum(delta, 0)*np.maximum(.30*load-knots, 0)
        + 1.2*np.maximum(-delta, 0)*np.maximum(knots-1.08*load, 0)
        + 1.1*np.maximum(delta, 0)*np.maximum(.20*load-clear, 0)
        + .9*np.maximum(-delta, 0)*np.maximum(clear-.55*load, 0))
    q = knots[cost.argmin(axis=0), np.arange(24)]
    return q, np.repeat((q/2)[:, None], 2, axis=1), np.full((24, 2), 2000.)


def ordinary_feedback(forecast, actual, dates, prefix):
    error = forecast-actual
    scale = np.mean(np.abs(actual), axis=(0, 1))
    stats = {}
    for j, name in enumerate(('load', 'lt_price', 'da_price')):
        col = error[..., j].ravel()
        stats[name] = dict(bias=float(col.mean()), mae=float(abs(col).mean()),
            standard_deviation=float(col.std(ddof=1)), mean_absolute_actual=float(scale[j]),
            normalized_mae=float(abs(col).mean()/max(scale[j], 1e-9)), q05=float(np.quantile(col, .05)),
            median=float(np.median(col)), q95=float(np.quantile(col, .95)), unit='MW' if j == 0 else 'CNY/MWh')
    ratio = actual[..., 0]/np.maximum(forecast[..., 0], 1e-9) if prefix else safe_ratio(actual[..., 0], forecast[..., 0])
    residual = actual-forecast
    result = dict(information_end=str(dates[-1]), historical_days=3, error_sign='forecast minus actual',
        forecast_error_statistics=stats, included_attribution_information=False,
        actual_minus_forecast_daily_means=residual.mean(axis=1).tolist(),
        load_ratio_daily_means=ratio.mean(axis=1).tolist(), load_ratio_std=float(ratio.std(ddof=1)),
        residual_6hour_block_means=residual.reshape(3, 4, 6, 3).mean(axis=(0, 2)).tolist())
    if prefix:
        result.update(load_ratio_mean=float(ratio.mean()), residual_correlation=np.corrcoef(residual.reshape(-1, 3), rowvar=False).tolist())
    else:
        result['zero_load_forecast_observations'] = int((forecast[..., 0] <= 1e-9).sum())
    return result


def compare_tree(actual, expected, label):
    if isinstance(expected, dict):
        require(set(actual) == set(expected), f'{label}: dictionary fields differ')
        for key, value in expected.items(): compare_tree(actual[key], value, f'{label}.{key}')
    elif isinstance(expected, (float, int, list)) and not isinstance(expected, bool):
        close(actual, expected, label, atol=1e-9, rtol=1e-12)
    else:
        require(actual == expected, f'{label}: mismatch')


def audit_attribution_reports(run=OUT, base_run=DEFAULT_RUN, week=4, scenario_ids=(1, 17, 34, 50)):
    """Independently rebuild selected three-day reports, including all coalitions.

    The fixed-model reference is rebuilt from physical quantity hinges. Current
    policy arithmetic is captured with exactly the declared past-only inputs,
    then checked using the exact enumeration reference. No Gurobi execution or
    policy modification occurs, and no scored-week profit enters this function.
    """
    from itertools import combinations
    from math import factorial
    import policy_replay_support as reference

    run, base_run = Path(run), Path(base_run)
    require(4 <= week <= 52, 'Implementation sample must be a new authored week')
    require(len(set(scenario_ids)) == len(scenario_ids) and all(1 <= s <= 50 for s in scenario_ids), 'Attribution sample scenario IDs')
    cases = []; max_error = 0.
    def compare(value, expected, name):
        nonlocal max_error
        max_error = max(max_error, close(value, expected, name))
    with _workspace.mapped_call(np.load, [0], base_run/'truth.npz', allow_pickle=False) as z:
        actual = z['actual'][7*week-7:7*week-4]
        dates = z['dates'][7*week-7:7*week-4].astype(str)
    for sid in scenario_ids:
        dest = run/'with_attribution'/f'{sid:03d}'/f'week_{week:02d}'
        with _workspace.mapped_call(np.load, [0], base_run/f'scenarios/formal/formal_{sid:03d}.npz', allow_pickle=False) as z:
            forecast = z['forecast'][7*week-7:7*week-4]
        with _workspace.mapped_call(np.load, [0], dest/'proposal_inputs.npz', allow_pickle=False) as z:
            for name, value in dict(forecast=forecast, actual=actual, dates=dates).items(): same(z[name], value, f'{sid}: sample design {name}')
        report = read_json(dest/'attribution_report.json')
        require(report['reference_model'] == 'original_fixed_price_original_settlement', f'{sid}: fixed physical reference')
        require(report['historical_days'] == 3 and report['information_end'] == str(dates[-1]), f'{sid}: sample date scope')
        same([r['date'] for r in report['daily']], dates, f'{sid}: sample report date order')
        source = (dest/'previous_strategy.py').read_text()
        previous = run/'with_attribution'/f'{sid:03d}'/f'week_{week-1:02d}'/'accepted_strategy.py'
        require(source == normalized_source(previous.read_text()), f'{sid}: sampled current policy is previous actual deployment')
        fixed_totals = np.zeros((3, 5)); current_totals = np.zeros(3)
        coalition_lookup = {(row['date'], row['corrected_mask']): row['realized_profit_cny'] for row in report['coalitions']}
        require(len(coalition_lookup) == 24, f'{sid}: sampled fixed coalition coverage')
        for day in range(3):
            physical, current_values, current_decisions = {}, {}, {}
            for mask in range(8):
                corrected = forecast[day].copy()
                for variable in range(3):
                    if mask & (1 << variable): corrected[:, variable] = actual[day, :, variable]
                # Correct only named forecast columns. The actual settlement
                # market and the factual forecast's quantity limit stay fixed.
                q, seg, price = fixed_reference(corrected, upper=1.2*forecast[day, :, 0])
                settled = settlement_components(q, seg, price, actual[day])
                physical[mask] = np.array([settled[key] for key in COSTS])
                compare(coalition_lookup[(str(dates[day]), mask)], -physical[mask].sum(), f'{sid}: fixed counterfactual coalition {mask}')
                params = parameter_packet(corrected, forecast[:day], actual[:day])
                params['bid_quantity_upper_bound'] = 1.2*forecast[day, :, 0]
                captured = capture_inputs(source, params)
                same(captured['current'], corrected, f'{sid}: corrected current-policy forecast')
                require((captured['upper'] <= 1.2*forecast[day, :, 0]+1e-10).all(), f'{sid}: same factual counterfactual bound')
                weights = None if captured['weights_are_default'] else captured['weights']
                grid = None if captured['unrestricted_price_grid'] else captured['price_grid']
                args = (captured['current'], captured['upper'], captured['outcomes'], weights)
                result = reference.expected_cap(*args) if captured['capped'] else reference.expected_two_price(*args, price_grid=grid)
                rq, rs, rp = (result[key] for key in ('Q_bid', 'Q_bid_segment', 'P_bid'))
                w = np.ones(len(captured['outcomes'])) if weights is None else np.asarray(weights)
                w = w/w.sum()
                compare(result['obj_value'], w @ settlement_components(rq, rs, rp, captured['outcomes'])['total_settlement'], f'{sid}: same physical objective for current policy')
                current_values[mask] = float(settlement_components(rq, rs, rp, actual[day])['profit'])
                current_decisions[mask] = (rq, rp)
            fixed_phi = np.zeros((3, 5)); current_phi = np.zeros(3)
            for variable in range(3):
                others = [j for j in range(3) if j != variable]
                for size in range(3):
                    for subset in combinations(others, size):
                        mask = sum(1 << j for j in subset)
                        weight = factorial(size)*factorial(2-size)/6
                        fixed_phi[variable] += weight*(physical[mask]-physical[mask | (1 << variable)])
                        current_phi[variable] += weight*(current_values[mask | (1 << variable)]-current_values[mask])
            row = report['daily'][day]
            compare(row['factual_profit_cny'], -physical[0].sum(), f'{sid}: factual fixed reference')
            compare(row['same_price_oracle_profit_cny'], -physical[7].sum(), f'{sid}: all-input correction reference')
            compare(row['decision_regret_cny'], physical[0].sum()-physical[7].sum(), f'{sid}: fixed-reference regret')
            for j, variable in enumerate(('load', 'lt_price', 'da_price')):
                compare(row['monetary_contributions_cny'][variable], fixed_phi[j].sum(), f'{sid}: independent fixed Shapley {variable}')
                for k, cost in enumerate(COSTS):
                    compare(row['contribution_by_cost_cny'][variable][cost], fixed_phi[j, k], f'{sid}: independent component Shapley')
            current = report['current_policy_diagnostics']['daily'][day]
            require(current['date'] == str(dates[day]), f'{sid}: sampled current-policy date')
            compare(current['contributions_cny'], current_phi, f'{sid}: independent current-policy Shapley')
            compare(current['all_inputs_corrected_minus_factual_cny'], current_values[7]-current_values[0], f'{sid}: independent current-policy total effect')
            q, price = current_decisions[0]
            clear = ((price >= actual[day, :, 1, None])*q[:, None]/2).sum(axis=1)
            diagnostics = dict(total_quantity_to_actual_load=float(q.sum()/actual[day, :, 0].sum()),
                deficit_hours=int((q < .30*actual[day, :, 0]-1e-6).sum()),
                excess_hours=int((q > 1.08*actual[day, :, 0]+1e-6).sum()),
                positive_curve_hours=int((clear > .55*actual[day, :, 0]+1e-6).sum()),
                price_below_cap_hours=int((price < 2000-1e-6).any(axis=1).sum()))
            for key, value in diagnostics.items(): compare(current[key], value, f'{sid}: independent current-policy diagnostic {key}')
            fixed_totals += fixed_phi; current_totals += current_phi
        compare([report['monetary_contributions_cny'][key] for key in ('load', 'lt_price', 'da_price')], fixed_totals.sum(axis=1), f'{sid}: independent fixed aggregate')
        compare(report['current_policy_diagnostics']['contributions_cny'], current_totals, f'{sid}: independent current-policy aggregate')
        cases.append(dict(scenario_id=sid, week=week, branch='with_attribution', dates=dates.tolist(),
            fixed_counterfactuals_checked=24, current_policy_counterfactuals_checked=24,
            factual_upper_bound_held_fixed=True, actual_settlement_market_held_fixed=True,
            current_policy_history_days=[0, 1, 2], previous_actual_deployed_source_checked=True))
    return dict(status='passed', audited_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(),
        cases=cases, case_count=len(cases), maximum_numeric_difference_cny=max_error,
        fixed_reference='Independent finite-hinge solution under the original capped-price physical cost, with all eight corrected input masks.',
        current_policy_reference='Captured unchanged previous deployed policy using only earlier proposal-window days; exact enumeration reference checked against the identical physical objective and saved Gurobi-generated report.',
        implementation_checks=['factual bounds retained for corrected load', 'unchanged actual prices/load for all settlements',
            'same five cost terms and price-clearing rule', 'all coalition values and signed Shapley contributions',
            'current-policy diagnostics and actual inherited source'],
        reference_enumeration_calls=len(cases)*24, gurobi_optimizer_calls=0,
        scored_week_data_used=False, future_results_used=False, external_api_calls=0, original_reports_modified=False,
        inference_limit='This checks the selected reports in full, not every report of every week.')


@dataclass
class AuditResult:
    audit: dict
    daily: pd.DataFrame
    solver_comparisons: pd.DataFrame
    decision_index: pd.DataFrame
    weekly_comparison: pd.DataFrame


class ReplayAudit:
    def __init__(self, run=OUT, base_run=DEFAULT_RUN, progress=False, through_week=52):
        self.run, self.base = Path(run), Path(base_run)
        self.progress, self.through_week = progress, through_week
        require(1 <= through_week <= 52, 'through_week must be 1..52')
        require(progress or through_week == 52, 'A final audit requires all 52 weeks')
        self.prefix = self.base/'agent_gurobi_replay_v3'
        self.original = self.base/'agent_reasoned_replay_v2'
        self.counts, self.by_week = Counter(), Counter()
        self.maxima = Counter()
        self.frames, self.comparisons, self.index, self.weekly = [], [], [], []
        self.completions = {(branch, sid, week) for branch in BRANCHES for sid in range(1, 51)
            for week in range(1, through_week+1) if (self.folder(branch, sid, week)/'completed.json').exists()}

    def folder(self, branch, sid, week):
        return self.run/branch/f'{sid:03d}'/f'week_{week:02d}'

    def error(self, key, value):
        self.maxima[key] = max(self.maxima[key], float(value))

    def audit_protocol(self):
        p = read_json(self.run/'protocol.json')
        for key, value in dict(scenario_count=50, window_days=7, scored_weeks=52, scored_days=361,
            proposal_history_days=3, validation_history_days=4, candidates_per_update=1,
            prefix_weeks_reused=3, new_proposals_required=4900, final_week_days=4,
            external_api_calls=0, profit_based_reproposal=False).items():
            require(p.get(key) == value, f'Protocol {key}')
        require(p['scored_dates'] == ['2024-07-14', '2025-07-09'], 'Protocol scoring dates')
        self.protocol = p

    def audit_order(self):
        """Recorded proposal times plus local artifact times, not a blind-test claim."""
        for week in range(1, self.through_week+1):
            original = week <= 3
            dp = 'original_agent_decision.json' if original else 'agent_decision.json'
            ap = 'original_attribution_report.json' if original else 'attribution_report.json'
            source = 'original_proposal.py' if original else 'proposal.py'
            times = {}
            for branch in BRANCHES:
                for sid in range(1, 51):
                    dest = self.folder(branch, sid, week)
                    if not (dest/dp).exists(): continue
                    d = read_json(dest/dp)
                    time = datetime.fromisoformat(d['recorded_at'])
                    require(time.tzinfo is not None, f'{dest}: proposal timestamp needs timezone')
                    require((dest/source).exists(), f'{dest}: decision without proposal')
                    packet_path = dest/('original_agent_input.json' if original else 'agent_input.json')
                    require(_workspace.recorded_mtime(packet_path) <= time.timestamp(), f'{dest}: input packet newer than submission')
                    if branch == 'with_attribution':
                        report_path = dest/ap
                        require(report_path.exists() and _workspace.recorded_mtime(report_path) <= time.timestamp(), f'{dest}: missing/late attribution input')
                    times[(branch, sid)] = max(time.timestamp(), _workspace.recorded_mtime(dest/source))
                    validate_files = list(dest.glob('validation_*_solver_trace.json'))
                    if validate_files:
                        first = min(_workspace.recorded_mtime(p) for p in validate_files)
                        require(times[(branch, sid)] <= first, f'{dest}: proposal recorded after validation')
                        require(_workspace.recorded_mtime(dest/'proposal.py') <= first, f'{dest}: executed proposal changed after validation')
                        self.counts['proposal_before_validation_timestamp_checks'] += 1
            reports = [self.folder('with_attribution', sid, week)/ap for sid in range(1, 51)]
            reports = [p for p in reports if p.exists()]
            if reports and week <= 4:
                require(all(('without_attribution', sid) in times for sid in range(1, 51)), f'Week {week}: attribution before all 50 no-attribution proposals')
                require(max(times[('without_attribution', sid)] for sid in range(1, 51)) <= min(_workspace.recorded_mtime(p) for p in reports),
                    f'Week {week}: no-attribution/attribution timestamp barrier')
                self.counts['weekly_no_attribution_first_barriers'] += 1
            elif reports:
                require('from week5' in self.protocol['proposal_order'] and 'distinct collaborating proposal generators' in self.protocol.get('branch_authors', ''),
                    f'Week {week}: parallel authoring requires documented separate branch authors')
                self.counts['parallel_branch_authoring_weeks'] += 1
            validation = list(self.run.glob(f'*/*/week_{week:02d}/validation_*_solver_trace.json'))
            if validation:
                require(len(times) == 100, f'Week {week}: validation before all 100 proposals')
                require(max(times.values()) <= min(_workspace.recorded_mtime(p) for p in validation), f'Week {week}: 100-proposal validation timestamp barrier')
                self.counts['weekly_all_proposals_before_validation_barriers'] += 1

    def audit_report(self, path, dates):
        report = read_json(path)
        same([r['date'] for r in report['daily']], dates, f'{path}: report days')
        require(report['historical_days'] == 3 and report['information_end'] == str(dates[-1]), f'{path}: report scope')
        rows = report['daily']
        for row in rows:
            close(sum(row['monetary_contributions_cny'].values()), row['decision_regret_cny'], f'{path}: attribution additivity')
            close(row['same_price_oracle_profit_cny']-row['factual_profit_cny'], row['decision_regret_cny'], f'{path}: regret identity')
            for variable in ('load', 'lt_price', 'da_price'):
                close(sum(row['contribution_by_cost_cny'][variable].values()), row['monetary_contributions_cny'][variable], f'{path}: cost decomposition')
        for variable in ('load', 'lt_price', 'da_price'):
            close(sum(r['monetary_contributions_cny'][variable] for r in rows), report['monetary_contributions_cny'][variable], f'{path}: aggregate attribution')
        close(sum(r['decision_regret_cny'] for r in rows), report['total_decision_regret_cny'], f'{path}: aggregate regret')
        require(len(report['coalitions']) == 24, f'{path}: coalition coverage')
        require({(r['date'], r['corrected_mask']) for r in report['coalitions']} == {(str(d), m) for d in dates for m in range(8)}, f'{path}: coalition dates/masks')
        diagnostics = report['current_policy_diagnostics']
        same([r['date'] for r in diagnostics['daily']], dates, f'{path}: current-policy dates')
        for row in diagnostics['daily']:
            close(sum(row['contributions_cny']), row['all_inputs_corrected_minus_factual_cny'], f'{path}: current-policy additivity')
        close(np.array([r['contributions_cny'] for r in diagnostics['daily']]).sum(axis=0), diagnostics['contributions_cny'], f'{path}: current-policy aggregate')
        self.counts['attribution_three_day_scope_checks'] += 1

    def audit_authoring(self, branch, sid, week, forecast, actual, dates):
        dest = self.folder(branch, sid, week)
        prefix = week <= 3
        packet = read_json(dest/('original_agent_input.json' if prefix else 'agent_input.json'))
        decision = read_json(dest/('original_agent_decision.json' if prefix else 'agent_decision.json'))
        packet_keys = {'scenario_id', 'week', 'branch', 'proposal_information_end', 'ordinary_forecast_feedback',
            'realized_trading_feedback', 'previous_strategy', 'proposal_budget', 'external_api_calls'}
        if not prefix: packet_keys |= {'previous_proposal', 'previous_accepted'}
        if branch == 'with_attribution': packet_keys.add('additional_attribution_report')
        require(set(packet) == packet_keys, f'{dest}: unexpected author-input fields')
        start = week*7
        hd, hf, ha = dates[start-7:start-4], forecast[start-7:start-4], actual[start-7:start-4]
        for obj in (packet, decision):
            for key, value in dict(scenario_id=sid, week=week, branch=branch).items():
                require(obj.get(key) == value, f'{dest}: {key}')
        require(packet.get('external_api_calls') == 0, f'{dest}: packet preparation does not call a model')
        require(generation_matches(dest, decision), f'{dest}: inconsistent proposal generation record')
        require(packet['proposal_information_end'] == str(hd[-1]) and packet['proposal_budget'] == 1, f'{dest}: design information/budget')
        require(decision['proposal_count'] == 1 and decision['source'] == 'proposal.py', f'{dest}: one proposal')
        require({p.name for p in dest.glob('proposal*.py')} == {'proposal.py'}, f'{dest}: multiple submitted proposal files')
        for key in ('this_replay_validation_scores_seen_before_submission', 'this_replay_scoring_week_results_seen_before_submission'):
            require(decision.get(key) is False, f'{dest}: author declaration {key}')
        require(decision.get('context_is_blinded') is False, f'{dest}: exploratory context must be disclosed')
        require(bool(decision['evidence_and_modification_summary'].strip()), f'{dest}: missing modification evidence')
        with _workspace.mapped_call(np.load, [0], dest/'proposal_inputs.npz', allow_pickle=False) as z:
            require(set(z.files) == {'forecast', 'actual', 'dates'}, f'{dest}: unexpected proposal inputs')
            for key, value in dict(forecast=hf, actual=ha, dates=hd).items(): same(z[key], value, f'{dest}: design {key}')
        compare_tree(packet['ordinary_forecast_feedback'], ordinary_feedback(hf, ha, hd, prefix), f'{dest}: ordinary feedback')
        feedback = packet['realized_trading_feedback']
        same([r['date'] for r in feedback], hd, f'{dest}: settled-feedback dates')
        if week == 1:
            values = [settlement_components(*fixed_reference(hf[d]), ha[d]) for d in range(3)]
            prior_source = 'from policy_replay_support import fixed\n\ndef solve_strategy(params):\n    return fixed(params)\n'
        elif prefix:
            previous_original = self.original/branch/f'{sid:03d}'/f'week_{week-1:02d}'
            history = _workspace.mapped_call(pd.read_csv, [0], previous_original/'realized_daily.csv').iloc[:3]
            same(history.date.tolist(), hd, f'{dest}: original settled-history dates')
            values = history.to_dict('records')
            prior_source = (previous_original/'accepted_strategy.py').read_text()
        else:
            previous = self.folder(branch, sid, week-1)
            require((previous/'completed.json').exists(), f'{dest}: predecessor incomplete')
            history = _workspace.mapped_call(pd.read_csv, [0], previous/'realized_daily.csv').iloc[:3]
            same(history.date.tolist(), hd, f'{dest}: actual deployed-history dates')
            values = history.to_dict('records')
            prior_source = normalized_source((previous/'accepted_strategy.py').read_text())
            require(packet['previous_accepted'] == read_json(previous/'completed.json')['accepted'], f'{dest}: actual previous acceptance')
            require((dest/'previous_proposal.py').read_text() == normalized_source((previous/'proposal.py').read_text()), f'{dest}: previous proposal provenance')
        for i, row in enumerate(feedback):
            require(set(row) == {'date', 'profit', *COSTS}, f'{dest}: unrecognized trading-feedback field')
            for key in ('profit', *COSTS):
                self.error('settled_feedback_error_cny', close(row[key], values[i][key], f'{dest}: settled feedback {key}'))
        author_previous = dest/('original_previous_strategy.py' if prefix else 'previous_strategy.py')
        require(author_previous.read_text() == prior_source, f'{dest}: author did not inherit actually deployed source')
        if prefix:
            original_source = (dest/'original_proposal.py').read_text()
            require((dest/'proposal.py').read_text() == original_source.replace('from policy_replay_support import ', 'from gurobi_policy_replay_support import '), f'{dest}: prefix backend-only translation')
            deployed_previous = self.prefix/'initial_strategy.py' if week == 1 else self.folder(branch, sid, week-1)/'accepted_strategy.py'
            require((dest/'previous_strategy.py').read_text() == deployed_previous.read_text(), f'{dest}: prefix numerical-replay inheritance')
        else:
            source_kind = decision.get('source_kind', 'previous_strategy.py')
            require(source_kind in ('previous_strategy.py', 'previous_proposal.py'), f'{dest}: author source kind')
            require(checked_policy((dest/'proposal.py').read_text())[1] != checked_policy((dest/source_kind).read_text())[1], f'{dest}: proposal changed no executable arithmetic')
        checked_policy((dest/'proposal.py').read_text())
        attr_path = dest/('original_attribution_report.json' if prefix else 'attribution_report.json')
        if branch == 'with_attribution':
            require(packet.get('additional_attribution_report') == 'attribution_report.json', f'{dest}: attribution input reference')
            self.audit_report(attr_path, hd)
        else:
            require('additional_attribution_report' not in packet and not list(dest.glob('*attribution_report.json')), f'{dest}: attribution present in no-attribution inputs')
        self.counts['design_inputs_exactly_first_three_days'] += 1
        self.counts['authoritative_settled_feedback_checks'] += 1
        self.counts['arithmetic_policy_scope_checks'] += 1
        return decision

    def audit_trace(self, dest, source, stage, day, begin, forecast, actual, dates, cmp):
        date = str(dates[day])
        params = parameter_packet(forecast[day], forecast[begin:day], actual[begin:day])
        captured = capture_inputs(source, params)
        with _workspace.mapped_call(np.load, [0], dest/f'{stage}_{date}_solver_inputs.npz', allow_pickle=False) as z:
            require(set(z.files) == set(captured), f'{dest}: saved solver-input fields')
            for key, value in captured.items(): same(z[key], value, f'{dest}: {stage} {date} reconstructed {key}')
        current, upper, outcomes = (captured[k] for k in ('current', 'upper', 'outcomes'))
        same(current, forecast[day], f'{dest}: unmodified current forecast')
        require(upper.shape == (24,) and np.isfinite(upper).all() and (upper >= 0).all() and (upper <= 1.2*forecast[day, :, 0]+1e-10).all(), f'{dest}: common quantity bounds')
        require(outcomes.ndim == 3 and outcomes.shape[1:] == (24, 3) and len(outcomes) and np.isfinite(outcomes).all(), f'{dest}: internal scenario shape/finite')
        weights = np.ones(len(outcomes))/len(outcomes) if captured['weights_are_default'] else captured['weights'].astype(float)
        require(weights.shape == (len(outcomes),) and np.isfinite(weights).all() and (weights >= 0).all() and weights.sum() > 0, f'{dest}: internal weights')
        weights = weights/weights.sum()
        trace = read_json(dest/f'{stage}_{date}_solver_trace.json')
        require(trace['solver'] == 'Gurobi' and trace['stage'] == stage and trace['date'] == date, f'{dest}: solver identity')
        q, prices = np.asarray(trace['gurobi_Q_bid']), np.asarray(trace['gurobi_P_bid'])
        seg = np.repeat((q/2)[:, None], 2, axis=1)
        check_decisions(q[None], seg[None], prices[None], forecast[day:day+1])
        require((q <= upper+1e-5).all(), f'{dest}: effective internal quantity bounds')
        if captured['capped']: same(prices, np.full((24, 2), 2000.), f'{dest}: fixed cap price')
        elif not captured['unrestricted_price_grid']:
            require(np.isin(prices, captured['price_grid']).all(), f'{dest}: permitted price grid')
        hourly = trace['hourly']
        same([row['hour'] for row in hourly], list(range(24)), f'{dest}: hourly trace coverage')
        reconstructed = -settlement_components(q, seg, prices, outcomes)['profit']
        objective = float(weights @ reconstructed)
        close(objective, trace['gurobi_objective_cny'], f'{dest}: reconstructed optimizer objective')
        hourly_objectives = weights @ settlement_terms(q, seg, prices, outcomes).sum(axis=-1)
        close([row['objective_cny'] for row in hourly], hourly_objectives, f'{dest}: each hourly physical objective')
        close(sum(row['objective_cny'] for row in hourly), objective, f'{dest}: hourly objective total')
        for row in hourly:
            require(row['status'] == 2 and row['status_name'] == 'OPTIMAL', f'{dest}: nonoptimal hourly model')
            require(len(row['objective_passes']) == 2 and all(p['status'] == 2 for p in row['objective_passes']), f'{dest}: nonoptimal primary/tie pass')
            require([p['objectives_completed'] for p in row['objective_passes']] == [1, 2], f'{dest}: primary/tie order')
            quality = [row[k] for k in ('max_constraint_violation', 'max_bound_violation', 'max_integer_violation', 'primary_max_violation')]
            require(np.isfinite(quality).all() and min(quality) >= 0 and max(quality) <= QUALITY_TOL, f'{dest}: invalid Gurobi solution quality')
            self.error('gurobi_solution_violation', max(quality))
            close(row['objective_cny'], row['linear_model_objective_cny'], f'{dest}: physical/linear cost')
            primary, tie = row['objective_passes']
            close(primary['objective_cny'], primary['reconstructed_cost_cny'], f'{dest}: primary reconstruction')
            require(primary['bound_cny'] <= primary['objective_cny']+MONEY_TOL, f'{dest}: primary bound direction')
            close(primary['bound_cny'], primary['objective_cny'], f'{dest}: primary optimal bound')
            close(tie['bound_tie_rank'], tie['objective_tie_rank'], f'{dest}: tie optimal bound', atol=1e-5)
            require(row['objective_cny'] <= primary['reconstructed_cost_cny']+1e-5, f'{dest}: tie degraded physical optimum')
            require(row['internal_scenarios'] == len(outcomes), f'{dest}: internal scenario count')
            h = row['hour']; load = outcomes[:, h, 0]
            knots = np.r_[0., upper[h], .30*load, 1.08*load, .20*load, .55*load]
            if not captured['capped']: knots = np.r_[knots, .40*load, 1.10*load]
            knots = np.clip(knots, 0, upper[h])
            qi = row['selected_quantity_original_index']
            require(0 <= qi < len(knots) and q[h] == knots[qi] and row['quantity_representatives'] == len(np.unique(knots)), f'{dest}: selected quantity coefficient')
            if captured['capped']:
                price_pairs = np.array([[2000., 2000.]])
            else:
                lt = outcomes[:, h, 1]
                grid = np.unique(np.r_[0., 2000., lt[(lt >= 0) & (lt <= 2000)]]) if captured['unrestricted_price_grid'] else np.unique(captured['price_grid'])
                price_pairs = np.array(sorted([(a, b) for i, a in enumerate(grid) for b in grid[i:]], key=lambda x: (-sum(x), -x[1])))
            pi = row['selected_price_pair_index']
            require(row['price_pairs'] == len(price_pairs) and 0 <= pi < len(price_pairs), f'{dest}: selected price-pair index')
            same(prices[h], price_pairs[pi], f'{dest}: selected price coefficients')
        refq, refp = np.asarray(trace['enumeration_Q_bid']), np.asarray(trace['enumeration_P_bid'])
        refs = np.repeat((refq/2)[:, None], 2, axis=1)
        refobj = float(weights @ (-settlement_components(refq, refs, refp, outcomes)['profit']))
        close(refobj, trace['enumeration_objective_cny'], f'{dest}: reference objective reconstruction')
        signed_objective = objective-refobj
        require(abs(signed_objective) < MONEY_TOL, f'{dest}: Gurobi/reference objective difference')
        actual_values = settlement_components(q, seg, prices, actual[day])
        reference_profit = float(settlement_components(refq, refs, refp, actual[day])['profit'])
        signed_profit = float(actual_values['profit'])-reference_profit
        measures = dict(objective_difference_cny=signed_objective,
            max_quantity_difference=float(abs(q-refq).max()), max_price_difference=float(abs(prices-refp).max()),
            changed_quantity_hours=int((abs(q-refq)>1e-6).sum()),
            changed_price_hours=int((abs(prices-refp)>1e-6).any(axis=1).sum()))
        for key, value in measures.items():
            close(trace[key], value, f'{dest}: trace {key}', atol=1e-7)
            close(cmp[key], value, f'{dest}: comparison {key}', atol=1e-7)
        close(cmp['profit_difference_cny'], signed_profit, f'{dest}: signed realized-profit difference')
        require(cmp['solver'] == 'Gurobi', f'{dest}: comparison solver')
        self.error('objective_difference_vs_enumeration_cny', abs(signed_objective))
        self.error('daily_profit_difference_vs_enumeration_cny', abs(signed_profit))
        self.counts['saved_policy_day_solves_checked'] += 1
        self.counts['gurobi_hourly_models_optimal_and_quality_checked'] += 24
        self.counts['gurobi_objective_passes_optimal'] += 48
        self.counts['solver_input_reconstructions_without_optimization'] += 1
        self.counts[f'{stage}_past_only_input_checks'] += 1
        cmp.update(objective_difference_cny=signed_objective, profit_difference_cny=signed_profit,
            gurobi_realized_profit_cny=float(actual_values['profit']), enumeration_realized_profit_cny=reference_profit,
            history_start=str(dates[begin]), history_end=str(dates[day-1]), history_days=day-begin)
        return q, seg, prices, actual_values, objective

    def audit_week(self, branch, sid, week, forecast, actual, dates, fixed):
        dest = self.folder(branch, sid, week)
        start, end = 7*week, min(7*week+7, len(dates))
        if week <= 3:
            old = self.prefix/branch/f'{sid:03d}'/f'week_{week:02d}'
            files = [p for p in old.iterdir() if p.is_file()]
            require({p.name for p in files} == {p.name for p in dest.iterdir() if p.is_file()}, f'{dest}: prefix file inventory changed')
            for path in files:
                require(path.read_bytes() == (dest/path.name).read_bytes(), f'{dest}: archived prefix artifact changed: {path.name}')
            self.counts['unchanged_prefix_artifacts_checked'] += len(files)
        decision = self.audit_authoring(branch, sid, week, forecast, actual, dates)
        complete, gate = read_json(dest/'completed.json'), read_json(dest/'economic_acceptance.json')
        for key, value in dict(scenario_id=sid, branch=branch, week=week, candidate_count=1,
            executed_solver='Gurobi', external_api_calls=0).items(): require(complete.get(key) == value, f'{dest}: completion {key}')
        if week >= 4: require(complete['deployment_days'] == end-start, f'{dest}: deployment-day count')
        with _workspace.mapped_call(np.load, [0], dest/'historical_validation_inputs.npz', allow_pickle=False) as z:
            for key, value in dict(forecast=forecast[start-7:start], actual=actual[start-7:start], dates=dates[start-7:start]).items():
                same(z[key], value, f'{dest}: seven-day validation archive {key}')
        validation = _workspace.mapped_call(pd.read_csv, [0], dest/'validation_daily.csv')
        same(validation.date.tolist(), dates[start-4:start], f'{dest}: four validation days')
        same([r['date'] for r in gate['daily']], dates[start-4:start], f'{dest}: gate validation days')
        same(validation.history_end.tolist(), dates[start-5:start-1], f'{dest}: validation past-only history')
        same(validation.history_days.to_numpy(), [3, 4, 5, 6], f'{dest}: growing validation history')
        gains = validation.candidate_profit.to_numpy()-validation.fixed_profit.to_numpy()
        close(validation.gain_vs_fixed.to_numpy(), gains, f'{dest}: gate gains')
        close(validation.fixed_profit.to_numpy(), [fixed[str(d)] for d in dates[start-4:start]], f'{dest}: original fixed acceptance benchmark')
        for key in ('candidate_profit', 'fixed_profit', 'gain_vs_fixed'):
            close([r[key] for r in gate['daily']], validation[key].to_numpy(), f'{dest}: gate/CSV {key}')
        passed = bool(gains.sum() > .01 and (gains >= -.01).sum() >= 3)
        require(gate['passed'] == complete['accepted'] == passed and gate['candidate_count'] == 1, f'{dest}: acceptance rule')
        close(gate['cumulative_gain_vs_fixed_cny'], gains.sum(), f'{dest}: cumulative acceptance gain')
        require(gate['noninferior_days'] == int((gains >= -.01).sum()), f'{dest}: noninferior-day count')
        require(gate['proposal_end'] == str(dates[start-5]) and gate['information_end'] == str(dates[start-1]), f'{dest}: acceptance cutoff')
        proposed = (dest/'proposal.py').read_text()
        deployed = (dest/'accepted_strategy.py').read_text()
        if passed:
            require(deployed == proposed, f'{dest}: accepted proposal not deployed')
        else:
            reference_fixed = 'def solve_strategy(params):\n    return fixed(params)\n'
            require(checked_policy(deployed)[1] == checked_policy(reference_fixed)[1], f'{dest}: rejection must deploy original fixed policy')
            self.counts['fixed_fallback_updates_checked'] += 1
        daily, bids = _workspace.mapped_call(pd.read_csv, [0], dest/'realized_daily.csv'), read_json(dest/'decisions.json')
        same(daily.date.tolist(), dates[start:end], f'{dest}: deployment dates (last week has four days)')
        same([r['date'] for r in bids], dates[start:end], f'{dest}: decision dates')
        same(daily.history_end.tolist(), dates[start-1:end-1], f'{dest}: deployment previous-day boundary')
        require((daily.scenario_id == sid).all() and (daily.method == branch).all() and (daily.week == week).all(), f'{dest}: daily identifiers')
        comparisons = _workspace.mapped_call(pd.read_csv, [0], dest/'solver_comparison.csv')
        expected_keys = {('validation', str(d)) for d in dates[start-4:start]} | {('deployment', str(d)) for d in dates[start:end]}
        require(len(comparisons) == 4+end-start and set(zip(comparisons.stage, comparisons.date)) == expected_keys, f'{dest}: solver comparison coverage')
        expected_stems = {f'{stage}_{date}' for stage, date in expected_keys}
        require({p.name.removesuffix('_solver_trace.json') for p in dest.glob('*_solver_trace.json')} == expected_stems, f'{dest}: unaccounted saved solve traces')
        require({p.name.removesuffix('_solver_inputs.npz') for p in dest.glob('*_solver_inputs.npz')} == expected_stems, f'{dest}: unaccounted saved solver inputs')
        comparison_rows = []
        for stage, days in [('validation', range(start-4, start)), ('deployment', range(start, end))]:
            for day in days:
                date = str(dates[day]); begin = start-7 if stage == 'validation' else day-7
                cmp = comparisons.loc[(comparisons.stage == stage) & (comparisons.date == date)].iloc[0].to_dict()
                q, segments, prices, values, objective = self.audit_trace(dest, proposed if stage == 'validation' else deployed,
                    stage, day, begin, forecast, actual, dates, cmp)
                if stage == 'validation':
                    close(values['profit'], validation.loc[validation.date == date, 'candidate_profit'].item(), f'{dest}: validation settlement')
                else:
                    item = bids[day-start]
                    for key, value in dict(Q_bid=q, Q_bid_segment=segments, P_bid=prices).items():
                        same(item[key], value, f'{dest}: executed decisions match Gurobi trace')
                    row = daily.iloc[day-start]
                    for key in (*COSTS, 'total_settlement', 'profit'):
                        self.error('independent_settlement_error_cny', close(row[key], values[key], f'{dest}: independent {key}'))
                    close(row.strategy_objective, objective, f'{dest}: recorded strategy objective')
                cmp.update(scenario_id=sid, method=branch, week=week)
                comparison_rows.append(cmp)
        q = np.asarray([r['Q_bid'] for r in bids]); seg = np.asarray([r['Q_bid_segment'] for r in bids]); p = np.asarray([r['P_bid'] for r in bids])
        check_decisions(q, seg, p, forecast[start:end])
        error = close(independent_profit(q, seg, p, actual[start:end]), daily.profit.to_numpy(), f'{dest}: second independent settlement')
        self.error('independent_settlement_error_cny', error)
        require(float(complete['independent_settlement_max_error_cny']) < MONEY_TOL, f'{dest}: recorded independent settlement failure')
        index = dict(scenario_id=sid, branch=branch, week=week, deployment_days=end-start,
            start_date=str(dates[start]), end_date=str(dates[end-1]), accepted=passed,
            fallback_to_original_fixed=not passed, prefix_archive_reused=week <= 3,
            acceptance_changed=bool(gate.get('acceptance_changed', False)), proposal_count=1,
            title=decision['title'], evidence=decision['evidence_and_modification_summary'],
            recorded_at=decision['recorded_at'], proposal_information_end=gate['proposal_end'],
            deployment_information_end=gate['information_end'], validation_gain_cny=float(gains.sum()),
            realized_week_profit_cny=float(daily.profit.sum()), intermediate_folder=str(dest.relative_to(self.run)))
        self.index.append(index); self.frames.append(daily); self.comparisons.extend(comparison_rows)
        self.counts['completed_weekly_updates_checked'] += 1
        self.counts['accepted_updates'] += int(passed)
        self.counts['reused_prefix_updates'] += int(week <= 3)
        self.counts['new_proposals_checked'] += int(week >= 4)
        self.counts['adaptive_deployment_days_checked'] += end-start
        self.by_week[week] += 1
        return index, q, p

    def audit_baselines(self, sid, forecast, actual, dates):
        baseline = _workspace.mapped_call(pd.read_csv, [0], self.base/f'results/formal/baselines_{sid:03d}.csv')
        require(len(baseline) == 722 and not baseline.duplicated(['method', 'date']).any(), f'{sid}: baseline coverage')
        require(set(baseline.method) == set(METHODS[2:]) and (baseline.scenario_id == sid).all(), f'{sid}: baseline identities')
        with _workspace.mapped_call(np.load, [0], self.base/f'results/formal/baseline_bids_{sid:03d}.npz', allow_pickle=False) as z:
            for method in METHODS[2:]:
                frame = baseline[baseline.method == method].sort_values('date')
                same(frame.date.to_numpy(), dates[7:], f'{sid}: baseline full 361-day dates')
                q = z[method]; segments = np.repeat((q/2)[:, :, None], 2, axis=2); prices = np.full(segments.shape, 2000.)
                check_decisions(q, segments, prices, forecast[7:])
                values = settlement_components(q, segments, prices, actual[7:])
                for key, value in values.items():
                    self.error('baseline_independent_settlement_error_cny', close(frame[key].to_numpy(), value, f'{sid}: baseline {method} {key}'))
                self.counts['baseline_deployment_days_checked'] += len(frame)
        scored_baseline = baseline[baseline.date.isin(dates[7:min(7*self.through_week+7, len(dates))])].copy()
        scored_baseline['week'] = scored_baseline.date.map({str(d): i//7 for i, d in enumerate(dates)})
        self.frames.append(scored_baseline)
        fixed = baseline.loc[baseline.method == 'fixed'].set_index('date').profit.to_dict()
        prefix = _workspace.mapped_call(pd.read_csv, [0], self.prefix/'baselines'/f'{sid:03d}'/'daily.csv')
        for r in prefix[prefix.method == 'fixed'].itertuples():
            if r.date in fixed:
                self.error('baseline_prefix_archive_error_cny', close(r.profit, fixed[r.date], f'{sid}: baseline prefix archive'))
            else: fixed[r.date] = float(r.profit)
        traces = read_json(self.prefix/'baselines'/f'{sid:03d}'/'solver_trace.json')
        require(len(traces) == 46 and all(r['status'] == 2 and r['solver'] == 'Gurobi' for r in traces), f'{sid}: saved baseline prefix statuses')
        self.counts['legacy_baseline_day_status_records_checked'] += len(traces)
        self.audit_verified_baseline(sid, forecast, actual, dates, baseline)
        return fixed

    def audit_verified_baseline(self, sid, forecast, actual, dates, baseline):
        """Check the separately rerun baseline evidence without solving again."""
        dest = self.run/'baseline_solver_verification'/f'{sid:03d}'
        if not (dest/'completed.json').exists():
            require(self.progress, f'{sid}: full baseline solver verification incomplete')
            return
        complete = read_json(dest/'completed.json')
        require(complete['status'] == 'passed' and complete['scenario_id'] == sid and complete['solved_days'] == 722,
            f'{sid}: baseline verification completion marker')
        require(complete['external_api_calls'] == 0 and complete['previous_results_modified'] is False, f'{sid}: baseline verification scope')
        with _workspace.mapped_call(np.load, [0], dest/'solver_inputs.npz', allow_pickle=False) as z:
            for key, value in dict(forecast=forecast, actual=actual, dates=dates).items(): same(z[key], value, f'{sid}: baseline verification original {key}')
        daily = _workspace.mapped_call(pd.read_csv, [0], dest/'daily.csv')
        traces = read_json(dest/'solver_trace.json')
        require(len(daily) == len(traces) == 722 and not daily.duplicated(['method', 'date']).any(), f'{sid}: verified baseline coverage')
        lookup = {(r['method'], r['date']): r for r in traces}
        require(len(lookup) == 722, f'{sid}: verified baseline trace uniqueness')
        with _workspace.mapped_call(np.load, [0], dest/'decisions.npz', allow_pickle=False) as z, _workspace.mapped_call(np.load, [0], self.base/f'results/formal/baseline_bids_{sid:03d}.npz', allow_pickle=False) as old_bids:
            for method in METHODS[2:]:
                q, seg, prices = (z[f'{method}_{key}'] for key in ('Q_bid', 'Q_bid_segment', 'P_bid'))
                check_decisions(q, seg, prices, forecast[7:])
                same(prices, np.full((361, 24, 2), 2000.), f'{sid}: verified baseline cap price')
                values = settlement_components(q, seg, prices, actual[7:])
                frame = daily[daily.method == method].sort_values('date')
                archived = baseline[baseline.method == method].sort_values('date')
                same(frame.date.to_numpy(), dates[7:], f'{sid}: verified baseline dates')
                for key, value in values.items():
                    self.error('verified_baseline_independent_settlement_error_cny', close(frame[key].to_numpy(), value, f'{sid}: verified baseline {key}'))
                    self.error('verified_baseline_archive_error_cny', close(frame[key].to_numpy(), archived[key].to_numpy(), f'{sid}: baseline verification versus archive {key}'))
                for i, day in enumerate(range(7, len(dates))):
                    tr = lookup[(method, str(dates[day]))]
                    require(tr['status'] == 2 and tr['status_name'] == 'OPTIMAL' and tr['solver'] == 'Gurobi', f'{sid}: verified baseline status')
                    require(tr['current_forecast_date'] == str(dates[day]), f'{sid}: verified baseline current-day boundary')
                    if method == 'fixed':
                        require(tr['history_days'] == 0 and tr['history_start'] is None and tr['history_end'] is None and tr['internal_scenarios'] == 1, f'{sid}: fixed uses current forecast only')
                        outcomes = forecast[day:day+1]
                    else:
                        require(tr['history_days'] == 7 and tr['history_start'] == str(dates[day-7]) and tr['history_end'] == str(dates[day-1]) and tr['internal_scenarios'] == 7, f'{sid}: rolling prior-seven-day boundary')
                        outcomes = np.maximum(forecast[day][None]-(forecast[day-7:day]-actual[day-7:day]), 0.)
                    quality = [tr[key] for key in ('max_constraint_violation', 'max_bound_violation', 'max_integer_violation')]
                    require(np.isfinite(quality).all() and min(quality) >= 0 and max(quality) <= QUALITY_TOL, f'{sid}: verified baseline Gurobi quality')
                    self.error('verified_baseline_gurobi_solution_violation', max(quality))
                    objective = float(settlement_components(q[i], seg[i], prices[i], outcomes)['total_settlement'].mean())
                    close(tr['objective_cny'], objective, f'{sid}: verified baseline physical objective')
                    close(tr['reconstructed_objective_cny'], objective, f'{sid}: verified baseline saved reconstruction')
                    close(frame.iloc[i].strategy_objective, objective, f'{sid}: verified baseline recorded objective')
                    close(tr['profit_difference_from_archive_cny'], frame.iloc[i].profit-archived.iloc[i].profit, f'{sid}: signed baseline archive profit difference')
                    close(tr['maximum_quantity_difference_from_archive'], abs(q[i]-old_bids[method][i]).max(), f'{sid}: baseline archive quantity difference')
                    self.counts['verified_baseline_day_models_optimal_and_quality_checked'] += 1
        self.counts['verified_baseline_complete_scenarios'] += 1

    def run_audit(self):
        self.audit_protocol()
        with _workspace.mapped_call(np.load, [0], self.base/'truth.npz', allow_pickle=False) as z:
            actual, dates = z['actual'], z['dates'].astype(str)
        require(actual.shape == (368, 24, 3) and np.isfinite(actual).all(), 'Actual array coverage/finite')
        same(dates, pd.date_range('2024-07-07', '2025-07-09').strftime('%Y-%m-%d').to_numpy(), 'Full data calendar')
        if not self.progress:
            require(len(self.completions) == 5200, f'Final report requires 5200 completed updates; found {len(self.completions)}')
            require(all((self.run/'baseline_solver_verification'/f'{sid:03d}'/'completed.json').exists() for sid in range(1, 51)),
                'Final report requires all 50 independent baseline solver verifications')
        report_samples = [read_json(path) for path in sorted(self.run.glob('attribution_implementation_week_*.json'))]
        require(all(row['status'] == 'passed' and row['future_results_used'] is False for row in report_samples), 'Attribution implementation sample failure')
        if not self.progress:
            require(sum(row['case_count'] for row in report_samples) >= 4, 'Final report requires the requested new-week attribution implementation samples')
        self.audit_order()
        for sid in range(1, 51):
            with _workspace.mapped_call(np.load, [0], self.base/f'scenarios/formal/formal_{sid:03d}.npz', allow_pickle=False) as z: forecast = z['forecast']
            require(forecast.shape == actual.shape and np.isfinite(forecast).all() and (forecast >= 0).all(), f'{sid}: complete original forecast array')
            fixed = self.audit_baselines(sid, forecast, actual, dates)
            info = {}
            for branch in BRANCHES:
                weeks = [w for w in range(1, self.through_week+1) if (branch, sid, w) in self.completions]
                require(weeks == list(range(1, len(weeks)+1)), f'{branch}/{sid}: noncontiguous completion chain')
                for week in weeks:
                    info[(branch, week)] = self.audit_week(branch, sid, week, forecast, actual, dates, fixed)
            for week in range(1, self.through_week+1):
                if all((b, week) in info for b in BRANCHES):
                    left, lq, lp = info[('with_attribution', week)]
                    right, rq, rp = info[('without_attribution', week)]
                    self.weekly.append(dict(scenario_id=sid, week=week, days=left['deployment_days'],
                        start_date=left['start_date'], end_date=left['end_date'],
                        information_end=left['deployment_information_end'],
                        with_title=left['title'], without_title=right['title'],
                        with_accepted=left['accepted'], without_accepted=right['accepted'],
                        with_profit=left['realized_week_profit_cny'], without_profit=right['realized_week_profit_cny'],
                        difference_cny=left['realized_week_profit_cny']-right['realized_week_profit_cny'],
                        changed_quantity_hours=int((abs(lq-rq)>1e-6).sum()),
                        changed_price_hours=int((abs(lp-rp)>1e-6).any(axis=2).sum())))
        daily = pd.concat(self.frames, ignore_index=True)
        require(not daily.duplicated(['scenario_id', 'method', 'date']).any(), 'Duplicate daily results')
        full = len(self.completions) == 5200
        if full:
            require(len(daily) == 72200, 'Full four-method daily row count')
            require((daily.groupby(['scenario_id', 'method']).size() == 361).all(), 'Full per-trajectory coverage')
            require(self.counts['new_proposals_checked'] == 4900, 'New proposal total')
            require(self.counts['saved_policy_day_solves_checked'] == 56900, 'Saved validation/deployment solve total')
            require(self.counts['verified_baseline_day_models_optimal_and_quality_checked'] == 36100, 'Full baseline solver trace coverage')
        audit = dict(status='passed', audit_scope='full_period' if full else 'completed_progress_only',
            audited_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(),
            through_week_requested=self.through_week, complete_full_period=full,
            completed_weeks_for_all_100_cases=max([0]+[w for w in range(1, self.through_week+1) if all(self.by_week[k] == 100 for k in range(1, w+1))]),
            completed_updates_by_week={str(w): self.by_week[w] for w in range(1, self.through_week+1)},
            expected_completed_updates=5200, expected_new_proposals=4900, expected_scored_method_days=72200,
            scenario_count=50, scored_dates=['2024-07-14', '2025-07-09'], scored_days=361,
            full_weeks=51, final_week_days=4, counts=dict(self.counts), maximum_errors=dict(self.maxima),
            profit_unit='CNY', display_unit='10,000 CNY', display_divisor=10000,
            executed_adaptive_solver='Gurobi', audit_optimizer_calls=0, external_api_calls=0,
            prefix_provenance='Weeks 1–3 retained byte-for-byte from v3; original author inputs refer to v2 deployed history; v3 numerical replay sources/decisions checked separately.',
            baseline_provenance='Full 361-day fixed/rolling archives remain authoritative for comparison; saved bids are independently settled. Separate identical-model Gurobi verification stores new status/quality evidence without overwriting the archives.',
            baseline_trace_limit='Original full-period archives had no per-solve status/quality traces. A final report additionally requires all 36100 day-model status/quality records from baseline_solver_verification; progress audits may have fewer.',
            timestamp_evidence='Timezone-aware recorded_at and local artifact mtimes; chronological artifact consistency, not independently authenticated author cognition or a blind experiment.',
            no_external_call_evidence='Authored policies statically limited to numpy/arithmetic helpers; imports replaced by capture functions during audit. Metadata declares zero calls; this is not an OS-wide network log.',
            attribution_evidence='All report date scopes, coalition coverage and additivity checked. Selected new-week reports are independently rebuilt under all eight fixed/current-policy counterfactual masks; sample details are attached.',
            attribution_implementation_samples=report_samples,
            information_boundary='Three past design days; four later chronological validation days with 3/4/5/6 preceding observations; deployment uses current forecast and prior seven settled days.',
            branch_order='Weeks 1–4 require all 50 without-attribution proposals before attribution reports; from week 5 separate branch authors may work in parallel. Every week requires all 100 proposals before any validation.',
            fallback='A rejected proposal deploys original fixed source; neither solver references nor future profits select a replacement.',
            partial_profit_tables_published=False, earlier_results_modified=False)
        return AuditResult(audit, daily, pd.DataFrame(self.comparisons), pd.DataFrame(self.index), pd.DataFrame(self.weekly))


def audit(run=OUT, base_run=DEFAULT_RUN, progress=False, through_week=52):
    return ReplayAudit(run, base_run, progress, through_week).run_audit()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', type=Path, default=OUT)
    parser.add_argument('--base-run', type=Path, default=DEFAULT_RUN)
    parser.add_argument('--progress', action='store_true', help='Audit completed prefixes without producing profit summaries')
    parser.add_argument('--through-week', type=int, default=52)
    parser.add_argument('--output', type=Path, help='Audit JSON path; default is audit_progress.json or full_period_audit.json')
    parser.add_argument('--no-write', action='store_true')
    parser.add_argument('--check-attribution-week', type=int, help='Only rebuild selected reports from the three past design days')
    parser.add_argument('--attribution-scenarios', type=int, nargs='+', default=[1, 17, 34, 50])
    args = parser.parse_args()
    if args.check_attribution_week is not None:
        result = audit_attribution_reports(args.run, args.base_run, args.check_attribution_week, args.attribution_scenarios)
        if not args.no_write:
            write_json(args.output or args.run/f'attribution_implementation_week_{args.check_attribution_week:02d}.json', result)
        print(json.dumps(dict(status=result['status'], case_count=result['case_count'],
            week=args.check_attribution_week, maximum_numeric_difference_cny=result['maximum_numeric_difference_cny'],
            gurobi_optimizer_calls=0, profit_output_suppressed=True), ensure_ascii=False, indent=2))
        return
    result = audit(args.run, args.base_run, args.progress, args.through_week)
    if not args.no_write:
        write_json(args.output or args.run/('audit_progress.json' if args.progress else 'full_period_audit.json'), result.audit)
    # Financial values stay out of the progress channel while authors are active.
    print(json.dumps(dict(status=result.audit['status'], complete_full_period=result.audit['complete_full_period'],
        completed_weeks_for_all_100_cases=result.audit['completed_weeks_for_all_100_cases'],
        counts=result.audit['counts'], optimizer_calls=0, profit_output_suppressed=True), ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
