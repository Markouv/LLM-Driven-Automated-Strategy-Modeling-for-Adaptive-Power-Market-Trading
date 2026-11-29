"""Summarize the complete fourteen-day experiment after a fresh read-only audit.

The sampling unit is one complete external forecast trajectory, not a day or a
weekly update. The archived seven-day result is only a same-date historical
reference; it is not a randomized or otherwise isolated window-size contrast.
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
import json
Path = _workspace.WorkspacePath
import shutil
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd
from scipy.stats import t

from audit_fourteen_day_experiment import (
    OUT, LEGACY, METHODS, BRANCHES, COSTS, SCENARIOS, SCORED_DATES,
    audit, close, require, write_json,
)
from scenarios import DEFAULT_RUN

PAIRS = (
    ('with_attribution', 'without_attribution'),
    ('with_attribution', 'fixed'),
    ('with_attribution', 'rolling_stochastic'),
    ('without_attribution', 'fixed'),
    ('without_attribution', 'rolling_stochastic'),
    ('rolling_stochastic', 'fixed'),
)
TIE_TOL_CNY = .01
LIMITATIONS = [
    'Exploratory follow-up on previously inspected synthetic scenarios; not an independent blind verification.',
    'Intervals describe variation across 50 synthetic forecast trajectories conditional on the same actual market history, scenario generator, and authoring protocol; they are not future-market prediction intervals.',
    'The trajectory-level t intervals are descriptive and do not include uncertainty from regenerating proposal generator proposals. Each branch-week author context covers 50 cases, so possible cross-scenario dependence introduced by shared authoring is not separately estimated or corrected.',
    'The primary contrast is with_attribution minus without_attribution within the new fourteen-day experiment. Comparisons against fixed or rolling also include changes to bidding and modeling.',
    'The old seven-day run is sliced to the identical 2024-07-21 through 2025-07-09 dates. Pairing scenario IDs removes neither calibration nor initial-state confounding: both runs use the same within-window expanding calibration rule (new diagnostic 0..5 and validation 6..13 days; old diagnostic 0..2 and validation 3..6), with seven-day deployment calibration. The new run starts both branches from fixed and inherits only state known by the design cutoff (w-2), whereas the old run had accumulated adaptive state before the common start.',
    'The historical fourteen-day-minus-seven-day contrasts also include different authoring context, proposal paths, and acceptance rules. They cannot establish a pure causal effect of changing the backtest window.',
    'One proposal per branch/scenario/update does not equalize hidden reasoning effort or wall-clock work.',
    'All six pairwise intervals, weekly/monthly intervals, and historical-reference intervals are pointwise descriptive intervals without multiplicity adjustment.',
    'The historical acceptance gate does not guarantee future improvement. Every scenario and every accepted or fixed-fallback deployment remains in the analysis.',
    'Attribution input replacements preserve the factual quantity bounds, settlement market, and the earlier within-window calibration history. They are retrospective sensitivity diagnostics, not evidence that corrected forecasts were available in deployment.',
]


def interval(values):
    values = np.asarray(values, dtype=float)
    require(values.shape == (50,) and np.isfinite(values).all(),
            'An interval requires all 50 complete trajectory totals')
    mean = float(values.mean())
    sd = float(values.std(ddof=1))
    se = sd/np.sqrt(50)
    half = float(t.ppf(.975, 49)*se)
    return dict(n=50, degrees_of_freedom=49, mean_profit=mean,
                ci95_low=mean-half, ci95_high=mean+half,
                sample_sd=sd, standard_error=se, median=float(np.median(values)),
                q25=float(np.quantile(values, .25)), q75=float(np.quantile(values, .75)))


def paired_interval(values):
    values = np.asarray(values, dtype=float)
    stats = interval(values)
    se, mean = stats['standard_error'], stats['mean_profit']
    p = float(2*t.sf(abs(mean/se), 49)) if se else (1. if abs(mean) < 1e-12 else 0.)
    return dict(**stats, mean_difference_cny=mean, paired_two_sided_p_value=p,
                wins=int((values > TIE_TOL_CNY).sum()),
                losses=int((values < -TIE_TOL_CNY).sum()),
                ties=int((abs(values) <= TIE_TOL_CNY).sum()),
                tie_tolerance_cny=TIE_TOL_CNY)


def records(frame):
    return json.loads(frame.to_json(orient='records', double_precision=15))


def scopes(daily):
    dates = sorted(daily.date.unique())
    require(dates == SCORED_DATES, 'Complete 354-day scored calendar required')
    yield 'full_period', 'full_period', dates
    for week in range(1, 52):
        ds = dates[(week-1)*7:min(week*7, len(dates))]
        require(len(ds) == (4 if week == 51 else 7), 'Weekly calendar including final four days')
        yield f'week_{week}', 'week', ds
    for month in sorted({day[:7] for day in dates}):
        yield f'month_{month}', 'month', [day for day in dates if day.startswith(month)]


def trajectory_totals(daily, dates, methods=METHODS):
    part = daily[daily.date.isin(dates)]
    require(not part.duplicated(['scenario_id', 'method', 'date']).any(), 'Unique paired daily records')
    require(np.isfinite(part.profit.to_numpy(dtype=float)).all(), 'Every daily profit must be finite before aggregation')
    counts = part.groupby(['scenario_id', 'method']).size()
    require(len(counts) == 50*len(methods) and (counts == len(dates)).all(),
            'Every scenario/method must contain every date in the requested scope')
    totals = part.groupby(['scenario_id', 'method']).profit.sum().unstack()
    totals = totals.reindex(index=SCENARIOS, columns=methods)
    require(totals.shape == (50, len(methods)) and np.isfinite(totals.to_numpy()).all(),
            'Complete finite paired cumulative-profit matrix')
    return totals


def statistical_tables(daily):
    summaries, pairs, per_scene, pair_per_scene = [], [], [], []
    for scope, scope_type, dates in scopes(daily):
        totals = trajectory_totals(daily, dates)
        common = dict(scope=scope, scope_type=scope_type, days=len(dates),
                      start_date=dates[0], end_date=dates[-1], unit='CNY')
        per_scene.extend(dict(**common, scenario_id=int(sid), **row.to_dict())
                         for sid, row in totals.iterrows())
        for method in METHODS:
            summaries.append(dict(**common, method=method, **interval(totals[method])))
        for left, right in PAIRS:
            values = (totals[left]-totals[right]).to_numpy()
            pairs.append(dict(**common, comparison=f'{left}_minus_{right}', left=left, right=right,
                              primary=(left, right) == PAIRS[0] and scope == 'full_period',
                              **paired_interval(values)))
            pair_per_scene.extend(dict(**common, scenario_id=sid, left=left, right=right,
                                       difference_cny=float(value))
                                  for sid, value in zip(SCENARIOS, values))
    return (pd.DataFrame(summaries), pd.DataFrame(pairs),
            pd.DataFrame(per_scene), pd.DataFrame(pair_per_scene))


def historical_reference_tables(daily, legacy_run=LEGACY):
    """Read the old result only after the new complete-run audit has passed."""
    legacy_run = Path(legacy_run)
    old = _workspace.mapped_call(pd.read_csv, [0], legacy_run/'comparison_daily.csv')
    require(set(old.method) == set(METHODS), 'Historical reference four-method coverage')
    require(sorted(old.scenario_id.unique().tolist()) == SCENARIOS, 'Historical scenario IDs')
    common_old = old[old.date.isin(SCORED_DATES)].copy()
    require(len(common_old) == 70800, 'Historical reference requires all 354 common days')
    new_totals = trajectory_totals(daily, SCORED_DATES)
    old_totals = trajectory_totals(common_old, SCORED_DATES)
    # Baselines are immutable original forecasts/decisions; a mismatch means
    # the archived reference is not the advertised matched experiment.
    for method in METHODS[2:]:
        left = daily[daily.method == method].sort_values(['scenario_id', 'date'])
        right = common_old[common_old.method == method].sort_values(['scenario_id', 'date'])
        require(left[['scenario_id', 'date']].reset_index(drop=True).equals(
            right[['scenario_id', 'date']].reset_index(drop=True)), 'Matched baseline identities')
        close(left.profit.to_numpy(), right.profit.to_numpy(), f'Historical baseline {method}')
    common = dict(scope='same_dates_historical_reference', scope_type='historical_reference',
                  days=354, start_date=SCORED_DATES[0], end_date=SCORED_DATES[-1], unit='CNY',
                  inference='Descriptive historical comparison; not a pure window causal effect')
    old_summaries = [dict(**common, method=method, **interval(old_totals[method])) for method in METHODS]
    reference_pairs, reference_scenes = [], []
    for method in BRANCHES:
        values = (new_totals[method]-old_totals[method]).to_numpy()
        reference_pairs.append(dict(**common, method=method,
                                    comparison=f'{method}_fourteen_day_minus_archived_seven_day',
                                    left='new_fourteen_day', right='archived_seven_day',
                                    calibration_confounded=True, initial_state_confounded=True,
                                    authoring_path_confounded=True, **paired_interval(values)))
        reference_scenes.extend(dict(**common, scenario_id=sid, method=method,
                                     fourteen_day_profit_cny=float(new_totals.loc[sid, method]),
                                     archived_seven_day_profit_cny=float(old_totals.loc[sid, method]),
                                     difference_cny=float(value))
                                for sid, value in zip(SCENARIOS, values))
    return (pd.DataFrame(old_summaries), pd.DataFrame(reference_pairs),
            pd.DataFrame(reference_scenes), common_old)


def cost_tables(daily):
    sums = daily.groupby(['scenario_id', 'method'])[[*COSTS, 'profit']].sum()
    require(len(sums) == 200, 'Complete cost-ledger trajectories')
    close(sums[list(COSTS)].sum(axis=1).to_numpy(), -sums.profit.to_numpy(),
          'Five signed components reconcile with profit')
    methods, decomposition = [], []
    for method in METHODS:
        for component in COSTS:
            stats = interval(sums.xs(method, level='method').reindex(SCENARIOS)[component].to_numpy())
            stats['mean_cost_cny'] = stats.pop('mean_profit')
            methods.append(dict(method=method, component=component, unit='CNY', **stats))
    left = sums.xs('with_attribution', level='method').reindex(SCENARIOS)
    right = sums.xs('without_attribution', level='method').reindex(SCENARIOS)
    contribution = right[list(COSTS)]-left[list(COSTS)]
    close(contribution.sum(axis=1).to_numpy(), (left.profit-right.profit).to_numpy(),
          'Paired profit difference reconciles with cost differences')
    for component in COSTS:
        stats = interval(contribution[component].to_numpy())
        stats['mean_profit_contribution_cny'] = stats.pop('mean_profit')
        decomposition.append(dict(component=component, unit='CNY',
                                  definition='without-attribution cost minus with-attribution cost',
                                  interpretation='Accounting decomposition, not causal attribution', **stats))
    return pd.DataFrame(methods), pd.DataFrame(decomposition)


def solver_tables(comparisons):
    require(len(comparisons) == 76200, 'All 76,200 validation/deployment daily solves required')
    require((comparisons.stage == 'validation').sum() == 40800, 'Eight validation solves per update')
    require((comparisons.stage == 'deployment').sum() == 35400, 'Every adaptive deployment solve')
    rows = []
    for (sid, method, stage), part in comparisons.groupby(['scenario_id', 'method', 'stage']):
        rows.append(dict(scenario_id=int(sid), method=method, stage=stage, daily_solves=len(part),
                         gurobi_profit_cny=float(part.gurobi_realized_profit_cny.sum()),
                         enumeration_profit_cny=float(part.enumeration_realized_profit_cny.sum()),
                         signed_profit_difference_cny=float(part.profit_difference_cny.sum()),
                         signed_objective_difference_cny=float(part.objective_difference_cny.sum()),
                         maximum_absolute_daily_profit_difference_cny=float(part.profit_difference_cny.abs().max()),
                         maximum_absolute_objective_difference_cny=float(part.objective_difference_cny.abs().max()),
                         changed_quantity_hours=int(part.changed_quantity_hours.sum()),
                         changed_price_hours=int(part.changed_price_hours.sum())))
    by_scene = pd.DataFrame(rows)
    summary = []
    for method in BRANCHES:
        part = by_scene[(by_scene.method == method) & (by_scene.stage == 'deployment')].sort_values('scenario_id')
        require(part.scenario_id.tolist() == SCENARIOS and (part.daily_solves == 354).all(),
                'Complete signed solver differences')
        summary.append(dict(method=method, stage='deployment', sign='Gurobi minus enumeration reference',
                            **interval(part.signed_profit_difference_cny.to_numpy())))
    return by_scene, pd.DataFrame(summary)


def summarize(run=OUT, base_run=DEFAULT_RUN, legacy_run=LEGACY):
    run, legacy_run = Path(run), Path(legacy_run)
    require(run.resolve() not in {Path(base_run).resolve(), legacy_run.resolve()},
            'Summary products must be written to the new experiment directory')
    checked = audit(run, base_run, legacy_run=legacy_run, progress=False)
    require(checked.audit['complete_full_period'], 'All 51 updates and 354 scored days must be complete')
    daily = checked.daily.sort_values(['scenario_id', 'method', 'date']).reset_index(drop=True)
    require(len(daily) == 70800 and len(checked.decision_index) == 5100, 'Required final result dimensions')
    summary, pairs, scenes, pair_scenes = statistical_tables(daily)
    old_summary, old_pairs, old_scenes, old_daily = historical_reference_tables(daily, legacy_run)
    method_costs, decomposition = cost_tables(daily)
    solver_scenes, solver_summary = solver_tables(checked.solver_comparisons)
    for kind, count in {'full_period': 1, 'week': 51, 'month': 13}.items():
        require((summary.scope_type == kind).sum() == 4*count, f'{kind}: four-method summary coverage')
        require((pairs.scope_type == kind).sum() == 6*count, f'{kind}: all six paired contrasts')
    full_summary = summary[summary.scope_type == 'full_period']
    full_pairs = pairs[pairs.scope_type == 'full_period']
    full_scenes = scenes[scenes.scope_type == 'full_period']
    tables = {
        'comparison_daily.csv': daily,
        'agent_decision_index.csv': checked.decision_index.sort_values(['week', 'branch', 'scenario_id']),
        'four_method_profit_summary.csv': summary,
        'paired_profit_comparisons.csv': pairs,
        'full_period_profit_summary.csv': full_summary,
        'full_period_paired_profit_comparisons.csv': full_pairs,
        'four_method_profit_by_scenario.csv': scenes,
        'paired_profit_by_scenario.csv': pair_scenes,
        'full_period_profit_by_scenario.csv': full_scenes,
        'weekly_profit_summary.csv': summary[summary.scope_type == 'week'],
        'weekly_paired_profit_comparisons.csv': pairs[pairs.scope_type == 'week'],
        'monthly_profit_summary.csv': summary[summary.scope_type == 'month'],
        'monthly_paired_profit_comparisons.csv': pairs[pairs.scope_type == 'month'],
        'weekly_comparison.csv': checked.weekly_comparison.sort_values(['week', 'scenario_id']),
        'solver_comparison_daily.csv': checked.solver_comparisons.sort_values(['scenario_id', 'method', 'week', 'stage', 'date']),
        'solver_comparison_by_scenario.csv': solver_scenes,
        'signed_solver_difference_summary.csv': solver_summary,
        'full_period_cost_components.csv': method_costs,
        'primary_profit_cost_decomposition.csv': decomposition,
        'historical_seven_day_same_dates_summary.csv': old_summary,
        'historical_fourteen_day_minus_seven_day.csv': old_pairs,
        'historical_fourteen_day_minus_seven_day_by_scenario.csv': old_scenes,
        'historical_seven_day_same_dates_daily.csv': old_daily,
    }
    for name, frame in tables.items():
        frame.to_csv(run/name, index=False)
    payload = dict(
        schema='fourteen_day_agent_experiment_summary_v1', title='Shanxi retailer: fourteen-day proposal generator experiment',
        scored_dates=[SCORED_DATES[0], SCORED_DATES[-1]], scored_days=354, scenario_count=50,
        weeks=51, full_weeks=50, final_week_days=4, unit='CNY', display_unit='万元', display_divisor=10000,
        backtest_window_days=14, proposal_history_days=6, validation_history_days=8,
        deployment_calibration_days=7, diagnostic_calibration_days=list(range(6)), validation_calibration_days=list(range(6,14)),
        initial_strategy='original_fixed', warmup_feedback='original_fixed',
        acceptance='Eight-day cumulative gain > 0.01 CNY and at least six days gain >= -0.01 CNY; otherwise original fixed.',
        profit_definition='Negative original settlement cost, including five unchanged components; excludes fixed retail-sales revenue.',
        confidence_interval=dict(confidence_level=.95,
            method='Two-sided Student t interval for the mean of 50 complete trajectory totals',
            degrees_of_freedom=49, t_critical=float(t.ppf(.975, 49)),
            sampling_unit='complete synthetic forecast trajectory',
            conditional_on='same actual market history, scenario generator, and exploratory authoring protocol',
            paired_differences='subtract within scenario before estimating mean, sample SD and interval',
            monthly_weekly='50 within-scope trajectory totals; no independent-day assumption'),
        primary_comparison=records(full_pairs[full_pairs.primary])[0],
        summary=records(summary), paired_comparisons=records(pairs), scenarios=records(scenes),
        full_period_summary=records(full_summary), full_period_paired_comparisons=records(full_pairs),
        full_period_scenarios=records(full_scenes), weekly_comparison=records(checked.weekly_comparison),
        weekly_summary=records(summary[summary.scope_type == 'week']),
        weekly_paired_comparisons=records(pairs[pairs.scope_type == 'week']),
        monthly_summary=records(summary[summary.scope_type == 'month']),
        monthly_paired_comparisons=records(pairs[pairs.scope_type == 'month']),
        solver_difference_summary=records(solver_summary),
        cost_components=records(method_costs), primary_cost_decomposition=records(decomposition),
        historical_reference=dict(source=str(legacy_run), source_window_days=7,
            common_dates=[SCORED_DATES[0], SCORED_DATES[-1]], days=354, strict_window_causal_comparison=False,
            calibration_confounded=True, initial_state_confounded=True, authoring_path_confounded=True,
            summary=records(old_summary), paired_differences=records(old_pairs), scenario_differences=records(old_scenes)),
        expectation_and_selection=json.loads((run/'hypothesis_and_interpretation.json').read_text()),
        audit=checked.audit, limitations=LIMITATIONS,
        artifacts={name: dict(path=name, rows=len(frame)) for name, frame in tables.items()},
        accepted_updates=int(checked.decision_index.accepted.sum()),
        fixed_fallback_updates=int(checked.decision_index.fallback_to_original_fixed.sum()),
        incomplete_or_selected_trajectories=0,
        result_selection='All 50 scenarios, all 354 days, both adaptive branches, and all accepted/fallback updates included.')
    write_json(run/'full_period_audit.json', checked.audit)
    write_json(run/'result_payload.json', payload)
    write_json(run/'workbook_payload.json', payload)
    snapshot = run/'source_snapshot'
    snapshot.mkdir(exist_ok=True)
    for name in ('audit_fourteen_day_experiment.py', 'summarize_fourteen_day_experiment.py'):
        _workspace.mapped_call(shutil.copy2, [0, 1], Path(__file__).with_name(name), snapshot/name)
    write_json(run/'completion.json', dict(status='completed',
        completed_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(),
        scenario_count=50, scored_days=354, weeks=51, scored_dates=payload['scored_dates'],
        completed_updates=5100, newly_authored_updates=5100, reused_updates=0,
        comparison_daily_rows=70800, external_api_calls=0, earlier_results_preserved=True,
        audit='full_period_audit.json', payload='workbook_payload.json'))
    return payload


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', type=Path, default=OUT)
    parser.add_argument('--base-run', type=Path, default=DEFAULT_RUN)
    parser.add_argument('--legacy-run', type=Path, default=LEGACY)
    args = parser.parse_args()
    payload = summarize(args.run, args.base_run, args.legacy_run)
    print(json.dumps(dict(status='completed', scored_days=354, scenario_count=50,
        profits=payload['full_period_summary'], primary=payload['primary_comparison'],
        historical_reference=payload['historical_reference']['paired_differences'],
        fixed_fallback_updates=payload['fixed_fallback_updates'], output=str(args.run)),
        ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
