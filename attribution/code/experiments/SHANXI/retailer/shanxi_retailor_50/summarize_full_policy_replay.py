"""Audit all 52 completed weeks, then summarize all 361 scored days.

Every interval uses 50 paired, complete forecast trajectories conditional on the
same actual market history. No incomplete-period report or favorable subset is
published. All stored monetary numbers are CNY; workbook display divides by 1e4.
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

from audit_full_policy_replay import OUT, METHODS, BRANCHES, COSTS, audit, require, write_json
from scenarios import DEFAULT_RUN

PAIRS = (('with_attribution', 'without_attribution'), ('with_attribution', 'fixed'),
    ('with_attribution', 'rolling_stochastic'), ('without_attribution', 'fixed'),
    ('without_attribution', 'rolling_stochastic'), ('rolling_stochastic', 'fixed'))
SCENARIOS = list(range(1, 51))
TIE_TOL_CNY = .01
LIMITATIONS = [
    'Exploratory continuation on previously inspected scenarios and prior proposal generator context; not an independent blind verification.',
    'Intervals describe synthetic forecast-trajectory variation conditional on one shared actual market history, the scenario generator and the authoring protocol; not future-market prediction intervals.',
    'The primary attribution increment is the paired with_attribution minus without_attribution contrast. Gaps against fixed/rolling also include shared bidding-price and modeling changes.',
    'One submitted proposal per branch/scenario/week does not equalize hidden reasoning tokens or wall-clock work.',
    'Weekly/monthly intervals and all six pairwise contrasts are pointwise descriptive intervals, without familywise multiplicity adjustment.',
    'Weeks 1–3 reuse archived Gurobi replay decisions; weeks 4–52 are newly authored. From week 5 branch-isolated authors work in parallel before a common validation barrier.',
    'A historical acceptance gate does not guarantee future improvement; all accepted and fixed-fallback weeks remain in the full-period analysis.',
    'Current-policy counterfactuals use only preceding days within the three-day design packet (0/1/2 calibration days), not the original seven-day deployed history. Input replacement retains that replay calibration; these are sensitivity diagnostics, not actual deployed-history regret or an attainable optimum. Negative contributions alone do not establish overcorrection.',
    'From week 10, two with-attribution authors handle disjoint scenario sets while the without-attribution author continues all 50. Each case still has one author and one submitted proposal; author-context differences are not separately randomized.',
    'Original baseline archives did not retain full-period status/quality traces. Separate identical-model Gurobi verification now provides them while preserving the archived results used for comparison.',
]


def interval(values):
    values = np.asarray(values, dtype=float)
    require(values.shape == (50,) and np.isfinite(values).all(), 'An interval requires all 50 complete trajectories')
    mean = float(values.mean()); sd = float(values.std(ddof=1)); se = sd/np.sqrt(50)
    half = float(t.ppf(.975, 49)*se)
    return dict(n=50, mean_profit=mean, ci95_low=mean-half, ci95_high=mean+half,
        sample_sd=sd, standard_error=se, median=float(np.median(values)),
        q25=float(np.quantile(values, .25)), q75=float(np.quantile(values, .75)))


def scopes(daily):
    dates = sorted(daily.date.unique())
    require(dates == pd.date_range('2024-07-14', '2025-07-09').strftime('%Y-%m-%d').tolist(), 'Final scored calendar')
    yield 'full_period', 'full_period', dates
    for week in range(1, 53):
        ds = dates[(week-1)*7:min(week*7, len(dates))]
        require(len(ds) == (4 if week == 52 else 7), 'Weekly calendar including last four days')
        yield f'week_{week}', 'week', ds
    for month in sorted({day[:7] for day in dates}):
        yield f'month_{month}', 'month', [day for day in dates if day.startswith(month)]


def statistical_tables(daily):
    summaries, pairs, per_scene, pair_per_scene = [], [], [], []
    for scope, scope_type, dates in scopes(daily):
        part = daily[daily.date.isin(dates)]
        counts = part.groupby(['scenario_id', 'method']).size()
        require(len(counts) == 200 and (counts == len(dates)).all(), f'{scope}: all days and methods required')
        totals = part.groupby(['scenario_id', 'method']).profit.sum().unstack().reindex(index=SCENARIOS, columns=METHODS)
        require(totals.shape == (50, 4) and np.isfinite(totals.to_numpy()).all(), f'{scope}: complete cumulative-profit matrix')
        common = dict(scope=scope, scope_type=scope_type, days=len(dates), start_date=dates[0], end_date=dates[-1], unit='CNY')
        per_scene.extend(dict(**common, scenario_id=int(sid), **row.to_dict()) for sid, row in totals.iterrows())
        for method in METHODS:
            summaries.append(dict(**common, method=method, **interval(totals[method])))
        for left, right in PAIRS:
            values = (totals[left]-totals[right]).to_numpy()
            stats = interval(values)
            se, mean = stats['standard_error'], stats['mean_profit']
            p = float(2*t.sf(abs(mean/se), 49)) if se else (1. if abs(mean) < 1e-12 else 0.)
            pairs.append(dict(**common, comparison=f'{left}_minus_{right}', left=left, right=right,
                primary=(left, right) == PAIRS[0] and scope == 'full_period',
                **stats, mean_difference_cny=mean, paired_two_sided_p_value=p,
                wins=int((values > TIE_TOL_CNY).sum()), losses=int((values < -TIE_TOL_CNY).sum()),
                ties=int((abs(values) <= TIE_TOL_CNY).sum()), tie_tolerance_cny=TIE_TOL_CNY))
            pair_per_scene.extend(dict(**common, scenario_id=sid, left=left, right=right,
                difference_cny=float(value)) for sid, value in zip(SCENARIOS, values))
    return pd.DataFrame(summaries), pd.DataFrame(pairs), pd.DataFrame(per_scene), pd.DataFrame(pair_per_scene)


def solver_tables(comparisons):
    """Keep signs: Gurobi minus post-solve enumeration, never absolute profit gaps."""
    require(len(comparisons) == 56900, 'All 56,900 validation/deployment daily solves required')
    require((comparisons.stage == 'validation').sum() == 20800, 'Four validation solves per update')
    require((comparisons.stage == 'deployment').sum() == 36100, 'All adaptive deployment solves')
    rows = []
    for (sid, method, stage), part in comparisons.groupby(['scenario_id', 'method', 'stage']):
        rows.append(dict(scenario_id=int(sid), method=method, stage=stage, daily_solves=len(part),
            gurobi_profit_cny=float(part.gurobi_realized_profit_cny.sum()),
            enumeration_profit_cny=float(part.enumeration_realized_profit_cny.sum()),
            signed_profit_difference_cny=float(part.profit_difference_cny.sum()),
            signed_objective_difference_cny=float(part.objective_difference_cny.sum()),
            minimum_daily_profit_difference_cny=float(part.profit_difference_cny.min()),
            maximum_daily_profit_difference_cny=float(part.profit_difference_cny.max()),
            maximum_absolute_daily_profit_difference_cny=float(part.profit_difference_cny.abs().max()),
            maximum_absolute_objective_difference_cny=float(part.objective_difference_cny.abs().max()),
            changed_quantity_hours=int(part.changed_quantity_hours.sum()),
            changed_price_hours=int(part.changed_price_hours.sum()),
            max_quantity_difference=float(part.max_quantity_difference.max()),
            max_price_difference=float(part.max_price_difference.max())))
    by_scene = pd.DataFrame(rows)
    deployment = by_scene[by_scene.stage == 'deployment']
    summary = []
    for method in BRANCHES:
        part = deployment[deployment.method == method].sort_values('scenario_id')
        require(part.scenario_id.tolist() == SCENARIOS and (part.daily_solves == 361).all(), f'{method}: signed solver trajectory coverage')
        summary.append(dict(method=method, stage='deployment', sign='Gurobi minus enumeration reference',
            **interval(part.signed_profit_difference_cny),
            minimum_trajectory_difference_cny=float(part.signed_profit_difference_cny.min()),
            maximum_trajectory_difference_cny=float(part.signed_profit_difference_cny.max()),
            maximum_absolute_objective_difference_cny=float(part.maximum_absolute_objective_difference_cny.max()),
            changed_quantity_hours=int(part.changed_quantity_hours.sum()), changed_price_hours=int(part.changed_price_hours.sum())))
    return by_scene, pd.DataFrame(summary)


def records(frame):
    # Round-trip through pandas JSON changes optional CSV NaN fields to null.
    return json.loads(frame.to_json(orient='records', double_precision=15))


def cost_tables(daily):
    """Post-study accounting differences, never author inputs or causal claims."""
    sums = daily.groupby(['scenario_id', 'method'])[[*COSTS, 'profit']].sum()
    require(len(sums) == 200, 'Complete cost-ledger trajectories')
    require((sums[list(COSTS)].sum(axis=1)+sums.profit).abs().max() < 1e-4,
        'Five signed cost components reconcile with profit')
    methods, decomposition = [], []
    for method in METHODS:
        for component in COSTS:
            values = sums.xs(method, level='method').reindex(SCENARIOS)[component]
            stats = interval(values.to_numpy())
            stats['mean_cost_cny'] = stats.pop('mean_profit')
            methods.append(dict(method=method, component=component, unit='CNY', **stats))
    left = sums.xs('with_attribution', level='method').reindex(SCENARIOS)
    right = sums.xs('without_attribution', level='method').reindex(SCENARIOS)
    contributions = right[list(COSTS)]-left[list(COSTS)]
    require((contributions.sum(axis=1)-(left.profit-right.profit)).abs().max() < 1e-4,
        'Primary profit contrast reconciles with cost reductions')
    for component in COSTS:
        stats = interval(contributions[component].to_numpy())
        stats['mean_profit_contribution_cny'] = stats.pop('mean_profit')
        decomposition.append(dict(component=component, unit='CNY',
            definition='without-attribution cost minus with-attribution cost',
            interpretation='Accounting component of the paired profit difference; not a causal attribution report', **stats))
    return pd.DataFrame(methods), pd.DataFrame(decomposition)


def summarize(run=OUT, base_run=DEFAULT_RUN):
    run = Path(run)
    # This full, fresh read-only audit is mandatory. No progress-audit cache can
    # authorize a final result or hide later source/artifact changes.
    checked = audit(run, base_run, progress=False)
    require(checked.audit['complete_full_period'], 'All 52 weeks must be complete')
    daily = checked.daily.sort_values(['scenario_id', 'method', 'date']).reset_index(drop=True)
    require(len(daily) == 72200 and len(checked.decision_index) == 5200, 'Required final result dimensions')
    summary, pairs, scenes, pair_scenes = statistical_tables(daily)
    solver_scene, solver_summary = solver_tables(checked.solver_comparisons)
    method_costs, cost_decomposition = cost_tables(daily)
    full_summary = summary[summary.scope == 'full_period']
    full_pairs = pairs[pairs.scope == 'full_period']
    full_scenes = scenes[scenes.scope == 'full_period']
    primary = records(full_pairs[full_pairs.primary])[0]
    expected = {'full_period': 1, 'week': 52, 'month': 13}
    for scope_type, count in expected.items():
        require(len(summary[summary.scope_type == scope_type]) == 4*count, f'{scope_type}: method summary coverage')
        require(len(pairs[pairs.scope_type == scope_type]) == 6*count, f'{scope_type}: all six comparisons')
    tables = {
        'comparison_daily.csv': daily,
        'agent_decision_index.csv': checked.decision_index.sort_values(['week', 'branch', 'scenario_id']),
        'four_method_profit_summary.csv': summary,
        'paired_profit_comparisons.csv': pairs,
        'four_method_profit_by_scenario.csv': scenes,
        'paired_profit_by_scenario.csv': pair_scenes,
        'full_period_profit_by_scenario.csv': full_scenes,
        'weekly_profit_summary.csv': summary[summary.scope_type == 'week'],
        'weekly_paired_profit_comparisons.csv': pairs[pairs.scope_type == 'week'],
        'monthly_profit_summary.csv': summary[summary.scope_type == 'month'],
        'monthly_paired_profit_comparisons.csv': pairs[pairs.scope_type == 'month'],
        'weekly_comparison.csv': checked.weekly_comparison.sort_values(['week', 'scenario_id']),
        'solver_comparison_daily.csv': checked.solver_comparisons.sort_values(['scenario_id', 'method', 'week', 'stage', 'date']),
        'solver_comparison_by_scenario.csv': solver_scene,
        'signed_solver_difference_summary.csv': solver_summary,
        'full_period_cost_components.csv': method_costs,
        'primary_profit_cost_decomposition.csv': cost_decomposition,
    }
    for name, frame in tables.items(): frame.to_csv(run/name, index=False)
    payload = dict(schema='full_agent_replay_summary_v1', title='Shanxi retailer: full-period proposal generator continuation',
        scored_dates=['2024-07-14', '2025-07-09'], scored_days=361, scenario_count=50,
        weeks=52, full_weeks=51, final_week_days=4, unit='CNY', display_unit='万元', display_divisor=10000,
        profit_definition='Negative original settlement cost, including five unchanged cost components; excludes fixed retail-sales revenue.',
        confidence_interval=dict(confidence_level=.95, method='Two-sided Student t interval for the mean of 50 complete trajectory totals',
            degrees_of_freedom=49, t_critical=float(t.ppf(.975, 49)), sampling_unit='complete synthetic forecast trajectory',
            conditional_on='same actual market history, scenario generator, and exploratory authoring protocol',
            paired_differences='subtract methods within scenario before estimating mean, SD and interval',
            monthly_weekly='50 within-scope trajectory totals; no independence assumption across days or overlapping scopes'),
        primary_comparison=primary, summary=records(summary), paired_comparisons=records(pairs),
        scenarios=records(scenes), weekly_comparison=records(checked.weekly_comparison),
        full_period_summary=records(full_summary), full_period_paired_comparisons=records(full_pairs),
        full_period_scenarios=records(full_scenes), weekly_summary=records(summary[summary.scope_type == 'week']),
        weekly_paired_comparisons=records(pairs[pairs.scope_type == 'week']),
        monthly_summary=records(summary[summary.scope_type == 'month']),
        monthly_paired_comparisons=records(pairs[pairs.scope_type == 'month']),
        solver_difference_summary=records(solver_summary),
        cost_components=records(method_costs), primary_cost_decomposition=records(cost_decomposition),
        solver_comparison_by_scenario=records(solver_scene),
        signed_solver_difference_definition='Gurobi executed/reference profit minus the post-solve enumeration reference evaluated on identical actual prices/load; reference never selects execution.',
        audit=checked.audit, limitations=LIMITATIONS,
        artifacts={name: dict(path=name, rows=len(frame)) for name, frame in tables.items()},
        accepted_updates=int(checked.decision_index.accepted.sum()),
        fixed_fallback_updates=int(checked.decision_index.fallback_to_original_fixed.sum()),
        incomplete_or_selected_trajectories=0, result_selection='All 50 scenarios, all 361 days, both branches, accepted and fallback weeks included.')
    write_json(run/'full_period_audit.json', checked.audit)
    write_json(run/'solver_equivalence_audit.json', checked.audit)
    write_json(run/'result_payload.json', payload)
    write_json(run/'workbook_payload.json', payload)
    snapshot = run/'source_snapshot'; snapshot.mkdir(exist_ok=True)
    for name in ('audit_full_policy_replay.py', 'summarize_full_policy_replay.py'):
        _workspace.mapped_call(shutil.copy2, [0, 1], Path(__file__).with_name(name), snapshot/name)
    write_json(run/'completion.json', dict(status='completed', completed_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(),
        scenario_count=50, scored_days=361, weeks=52, scored_dates=payload['scored_dates'],
        completed_updates=5200, reused_updates=300, newly_authored_updates=4900,
        comparison_daily_rows=72200, external_api_calls=0, earlier_results_preserved=True,
        audit='full_period_audit.json', payload='workbook_payload.json'))
    return payload


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', type=Path, default=OUT)
    parser.add_argument('--base-run', type=Path, default=DEFAULT_RUN)
    args = parser.parse_args()
    payload = summarize(args.run, args.base_run)
    print(json.dumps(dict(status='completed', scored_days=361, scenario_count=50,
        profits=payload['full_period_summary'], primary=payload['primary_comparison'],
        fixed_fallback_updates=payload['fixed_fallback_updates'], output=str(args.run)), ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
