"""Read-only numerical and chronological audit of the fourteen-day experiment.

This module never calls Gurobi or an external service and never changes execution
artifacts. It reconstructs policy inputs, physical settlement, every saved solve,
the six-day design packet, and the separate eight-day acceptance gate. Progress
mode emits coverage only; complete profit summaries belong to the final report.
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
from dataclasses import dataclass
from datetime import datetime
from itertools import combinations
from math import factorial
Path = _workspace.WorkspacePath
from zoneinfo import ZoneInfo
import json

import numpy as np
import pandas as pd

from scenarios import DEFAULT_RUN
from summarize_all import check_decisions, independent_profit
from audit_full_policy_replay import (
    COSTS, MONEY_TOL, QUALITY_TOL, require, close, same, read_json, write_json,
    checked_policy, capture_inputs, parameter_packet, safe_ratio, compare_tree,
    settlement_components, settlement_terms, fixed_reference,
)

OUT = DEFAULT_RUN/'agent_fourteen_day_v1'
LEGACY = DEFAULT_RUN/'agent_full_period_v4'
METHODS = ('with_attribution', 'without_attribution', 'fixed', 'rolling_stochastic')
BRANCHES = ('without_attribution', 'with_attribution')
SCENARIOS = list(range(1, 51))
VARIABLES = ('load', 'lt_price', 'da_price')
SCORED_DATES = pd.date_range('2024-07-21', '2025-07-09').strftime('%Y-%m-%d').tolist()
FIXED_SOURCE = 'from full_replay_support import fixed\n\ndef solve_strategy(params):\n    return fixed(params)\n'


def bounds(week):
    require(1 <= week <= 51, 'Week must be 1..51')
    start = 14+7*(week-1)
    return start, min(start+7, 368)


def passes_gate(gains):
    gains = np.asarray(gains, dtype=float)
    require(gains.shape == (8,) and np.isfinite(gains).all(), 'Gate requires eight finite daily gains')
    return bool(gains.sum() > .01 and (gains >= -.01).sum() >= 6)


def ordinary_feedback(forecast, actual, dates):
    """Independently calculate feedback from exactly six design days."""
    require(forecast.shape == actual.shape == (6, 24, 3) and len(dates) == 6,
            'Six-day feedback shape')
    errors = forecast-actual
    scale = np.mean(np.abs(actual), axis=(0, 1))
    stats = {}
    for j, name in enumerate(VARIABLES):
        col = errors[..., j].ravel()
        stats[name] = dict(bias=float(col.mean()), mae=float(abs(col).mean()),
            standard_deviation=float(col.std(ddof=1)), mean_absolute_actual=float(scale[j]),
            normalized_mae=float(abs(col).mean()/max(scale[j], 1e-9)),
            q05=float(np.quantile(col, .05)), median=float(np.median(col)),
            q95=float(np.quantile(col, .95)), unit='MW' if j == 0 else 'CNY/MWh')
    residual = actual-forecast
    ratio = safe_ratio(actual[..., 0], forecast[..., 0])
    return dict(information_end=str(dates[-1]), historical_days=6,
        error_sign='forecast minus actual', forecast_error_statistics=stats,
        included_attribution_information=False,
        actual_minus_forecast_daily_means=residual.mean(axis=1).tolist(),
        load_ratio_daily_means=ratio.mean(axis=1).tolist(),
        load_ratio_std=float(ratio.std(ddof=1)),
        zero_load_forecast_observations=int((forecast[..., 0] <= 1e-9).sum()),
        residual_6hour_block_means=residual.reshape(6, 4, 6, 3).mean(axis=(0, 2)).tolist())


def shapley(coalition_values):
    values = np.asarray(coalition_values, dtype=float)
    require(values.shape[0] == 8, 'Eight complete input coalitions')
    result = np.zeros((3, *values.shape[1:]))
    for variable in range(3):
        others = [j for j in range(3) if j != variable]
        for size in range(3):
            for subset in combinations(others, size):
                mask = sum(1 << j for j in subset)
                result[variable] += factorial(size)*factorial(2-size)/6*(
                    values[mask | (1 << variable)]-values[mask])
    return result


@dataclass
class AuditResult:
    audit: dict
    daily: pd.DataFrame
    solver_comparisons: pd.DataFrame
    decision_index: pd.DataFrame
    weekly_comparison: pd.DataFrame


class FourteenDayAudit:
    def __init__(self, run=OUT, base_run=DEFAULT_RUN, legacy_run=LEGACY,
                 progress=False, through_week=51):
        self.run, self.base, self.legacy = Path(run), Path(base_run), Path(legacy_run)
        self.progress, self.through_week = progress, through_week
        require(1 <= through_week <= 51, 'through_week must be 1..51')
        require(progress or through_week == 51, 'Final audit requires every update')
        require(self.run.resolve() not in {self.base.resolve(), self.legacy.resolve()},
                'New experiment directory must differ from original archives')
        self.counts, self.by_week, self.maxima = Counter(), Counter(), Counter()
        self.frames, self.comparisons, self.index, self.weekly = [], [], [], []
        self.completions = {(branch, sid, week) for branch in BRANCHES for sid in SCENARIOS
            for week in range(1, through_week+1) if (self.folder(branch, sid, week)/'completed.json').exists()}

    def folder(self, branch, sid, week):
        return self.run/branch/f'{sid:03d}'/f'week_{week:02d}'

    def error(self, key, value):
        self.maxima[key] = max(self.maxima[key], float(value))

    def verify_saved_solve(self, dest, source, stage, date, params, factual_forecast,
                           actual, comparison):
        """Capture arithmetic without optimizing and check the complete trace."""
        captured = capture_inputs(source, params)
        with _workspace.mapped_call(np.load, [0], dest/f'{stage}_{date}_solver_inputs.npz', allow_pickle=False) as z:
            require(set(z.files) == set(captured), f'{dest}: saved optimizer-input fields')
            for key, value in captured.items():
                same(z[key], value, f'{dest}: {stage} {date} reconstructed {key}')
        current, upper, outcomes = (captured[k] for k in ('current', 'upper', 'outcomes'))
        expected_current = np.column_stack([params['forecast_load'], params['lt_price'], params['da_price']])
        same(current, expected_current, f'{dest}: declared current input')
        require(upper.shape == (24,) and np.isfinite(upper).all() and (upper >= 0).all()
                and (upper <= 1.2*factual_forecast[:, 0]+1e-10).all(), f'{dest}: factual quantity bounds')
        require(outcomes.ndim == 3 and outcomes.shape[1:] == (24, 3) and len(outcomes)
                and np.isfinite(outcomes).all(), f'{dest}: internal scenario shape/finite')
        weights = np.ones(len(outcomes))/len(outcomes) if captured['weights_are_default'] else captured['weights'].astype(float)
        require(weights.shape == (len(outcomes),) and np.isfinite(weights).all()
                and (weights >= 0).all() and weights.sum() > 0, f'{dest}: internal weights')
        weights /= weights.sum()
        trace = read_json(dest/f'{stage}_{date}_solver_trace.json')
        require(trace['solver'] == 'Gurobi' and trace['stage'] == stage and trace['date'] == date,
                f'{dest}: solver identity')
        q, prices = np.asarray(trace['gurobi_Q_bid']), np.asarray(trace['gurobi_P_bid'])
        segments = np.repeat((q/2)[:, None], 2, axis=1)
        check_decisions(q[None], segments[None], prices[None], factual_forecast[None])
        require((q <= upper+1e-5).all(), f'{dest}: policy quantity bounds')
        if captured['capped']:
            same(prices, np.full((24, 2), 2000.), f'{dest}: capped-price decision')
        elif not captured['unrestricted_price_grid']:
            require(np.isin(prices, captured['price_grid']).all(), f'{dest}: permitted price grid')
        hourly = trace['hourly']
        same([row['hour'] for row in hourly], list(range(24)), f'{dest}: hourly trace coverage')
        objective = float(weights @ settlement_components(q, segments, prices, outcomes)['total_settlement'])
        close(objective, trace['gurobi_objective_cny'], f'{dest}: physical optimizer objective')
        hourly_objectives = weights @ settlement_terms(q, segments, prices, outcomes).sum(axis=-1)
        close([row['objective_cny'] for row in hourly], hourly_objectives, f'{dest}: hourly physical objectives')
        close(sum(row['objective_cny'] for row in hourly), objective, f'{dest}: objective total')
        for row in hourly:
            require(row['status'] == 2 and row['status_name'] == 'OPTIMAL', f'{dest}: nonoptimal hourly solve')
            passes = row['objective_passes']
            require(len(passes) == 2 and all(p['status'] == 2 for p in passes), f'{dest}: objective pass statuses')
            same([p['objectives_completed'] for p in passes], [1, 2], f'{dest}: objective pass order')
            quality = [row[key] for key in ('max_constraint_violation', 'max_bound_violation',
                                           'max_integer_violation', 'primary_max_violation')]
            require(np.isfinite(quality).all() and min(quality) >= 0 and max(quality) <= QUALITY_TOL,
                    f'{dest}: invalid solution quality')
            self.error('gurobi_solution_violation', max(quality))
            close(row['objective_cny'], row['linear_model_objective_cny'], f'{dest}: linear/physical objective')
            primary, tie = passes
            close(primary['objective_cny'], primary['reconstructed_cost_cny'], f'{dest}: primary reconstruction')
            require(primary['bound_cny'] <= primary['objective_cny']+MONEY_TOL, f'{dest}: primary bound direction')
            close(primary['bound_cny'], primary['objective_cny'], f'{dest}: primary optimal bound')
            close(tie['bound_tie_rank'], tie['objective_tie_rank'], f'{dest}: tie optimal bound', atol=1e-5)
            require(row['objective_cny'] <= primary['reconstructed_cost_cny']+1e-5,
                    f'{dest}: tie pass degraded physical optimum')
            require(row['internal_scenarios'] == len(outcomes), f'{dest}: internal scenario count')
            h = row['hour']
            load = outcomes[:, h, 0]
            knots = np.r_[0., upper[h], .30*load, 1.08*load, .20*load, .55*load]
            if not captured['capped']:
                knots = np.r_[knots, .40*load, 1.10*load]
            knots = np.clip(knots, 0, upper[h])
            qi = row['selected_quantity_original_index']
            require(0 <= qi < len(knots) and q[h] == knots[qi]
                    and row['quantity_representatives'] == len(np.unique(knots)),
                    f'{dest}: selected quantity coefficient')
            if captured['capped']:
                price_pairs = np.array([[2000., 2000.]])
            else:
                lt = outcomes[:, h, 1]
                grid = (np.unique(np.r_[0., 2000., lt[(lt >= 0) & (lt <= 2000)]])
                        if captured['unrestricted_price_grid'] else np.unique(captured['price_grid']))
                price_pairs = np.array(sorted([(a, b) for i, a in enumerate(grid) for b in grid[i:]],
                                              key=lambda pair: (-sum(pair), -pair[1])))
            pi = row['selected_price_pair_index']
            require(row['price_pairs'] == len(price_pairs) and 0 <= pi < len(price_pairs),
                    f'{dest}: selected price-pair index')
            same(prices[h], price_pairs[pi], f'{dest}: selected price coefficients')
        refq, refp = np.asarray(trace['enumeration_Q_bid']), np.asarray(trace['enumeration_P_bid'])
        refs = np.repeat((refq/2)[:, None], 2, axis=1)
        check_decisions(refq[None], refs[None], refp[None], factual_forecast[None])
        refobj = float(weights @ settlement_components(refq, refs, refp, outcomes)['total_settlement'])
        close(refobj, trace['enumeration_objective_cny'], f'{dest}: reference physical objective')
        signed_objective = objective-refobj
        require(abs(signed_objective) < MONEY_TOL, f'{dest}: Gurobi/reference objective difference')
        values = settlement_components(q, segments, prices, actual)
        reference_profit = float(settlement_components(refq, refs, refp, actual)['profit'])
        signed_profit = float(values['profit'])-reference_profit
        measures = dict(objective_difference_cny=signed_objective,
            max_quantity_difference=float(abs(q-refq).max()),
            max_price_difference=float(abs(prices-refp).max()),
            changed_quantity_hours=int((abs(q-refq) > 1e-6).sum()),
            changed_price_hours=int((abs(prices-refp) > 1e-6).any(axis=1).sum()))
        for key, value in measures.items():
            close(trace[key], value, f'{dest}: trace {key}', atol=1e-7)
            close(comparison[key], value, f'{dest}: comparison {key}', atol=1e-7)
        close(comparison['profit_difference_cny'], signed_profit, f'{dest}: signed realized-profit difference')
        require(comparison['solver'] == 'Gurobi', f'{dest}: comparison solver')
        self.error('objective_difference_vs_enumeration_cny', abs(signed_objective))
        self.error('daily_profit_difference_vs_enumeration_cny', abs(signed_profit))
        self.counts['saved_policy_day_solves_checked'] += 1
        self.counts['gurobi_hourly_models_optimal_and_quality_checked'] += 24
        self.counts['gurobi_objective_passes_optimal'] += 48
        self.counts['solver_input_reconstructions_without_optimization'] += 1
        comparison.update(objective_difference_cny=signed_objective, profit_difference_cny=signed_profit,
            gurobi_realized_profit_cny=float(values['profit']), enumeration_realized_profit_cny=reference_profit)
        return q, segments, prices, values, objective

    def audit_protocol(self):
        protocol = read_json(self.run/'protocol.json')
        expected = dict(schema='fourteen_day_agent_v1', scenario_count=50, total_backtest_days=14,
            proposal_history_days=6, validation_history_days=8, calibration_days=7,
            diagnostic_calibration_days=list(range(6)), validation_calibration_days=list(range(6,14)),
            inheritance_lag_weeks=2,
            update_every_days=7, candidates_per_update=1, scored_days=354, scored_weeks=51,
            scored_dates=[SCORED_DATES[0], SCORED_DATES[-1]], final_week_days=4, start_index=14,
            acceptance_total_gain_threshold_cny=.01,
            acceptance_daily_noninferiority_tolerance_cny=.01, acceptance_noninferior_days=6,
            profit_based_reproposal=False, external_api_calls=0, earlier_results_preserved=True)
        for key, value in expected.items():
            require(protocol.get(key) == value, f'Protocol {key}')
        require(protocol['initial_policy'] == 'original fixed strategy for every case; fourteen-day fixed-policy warmup',
                'Both adaptive branches must start from original fixed')
        require(protocol['fallback'] == 'original fixed strategy, not prior adaptive policy', 'Fixed fallback rule')
        require(protocol['old_reference'] == str(self.legacy), 'Historical reference path')
        require('not a controlled window-only causal effect' in protocol['historical_comparison'],
                'Historical comparison cannot claim a pure window effect')
        require((self.run/'initial_strategy.py').read_text() == FIXED_SOURCE, 'Original fixed initial source')
        versions = read_json(self.run/'environment_versions.json')
        require(all(isinstance(versions.get(key), str) and versions[key]
                    for key in ('python', 'numpy', 'pandas', 'scipy', 'gurobipy')),
                'Recorded execution environment versions')
        require(versions['project_external_model_calls'] == 0, 'Recorded external model calls')
        self.versions = versions
        preflight = read_json(self.run/'window_boundary_preflight.json')
        require(preflight['status'] == 'passed' and preflight['external_api_calls'] == 0,
                'Calendar preflight passed')
        calendar = pd.date_range('2024-07-07', '2025-07-09').strftime('%Y-%m-%d').tolist()
        expected_weeks = []
        for week in range(1, 52):
            start, end = bounds(week)
            prior_week = max(0, week-2)
            expected_weeks.append(dict(week=week, design_dates=calendar[start-14:start-8],
                diagnostic_calibration_days=list(range(6)), validation_dates=calendar[start-8:start],
                validation_calibration_days=list(range(6,14)), prior_state_week=prior_week,
                prior_state_information_end=calendar[bounds(prior_week)[0]-1] if prior_week else None,
                deployment_start=calendar[start], deployment_end=calendar[end-1]))
        require(preflight['weeks'] == expected_weeks, 'Independent full calendar preflight reconstruction')
        self.protocol = protocol

    def audit_order(self):
        """Artifact chronology, without claiming independently authenticated cognition."""
        for week in range(1, self.through_week+1):
            submissions = {}
            for branch in BRANCHES:
                for sid in SCENARIOS:
                    dest = self.folder(branch, sid, week)
                    if not (dest/'agent_decision.json').exists():
                        continue
                    decision = read_json(dest/'agent_decision.json')
                    submitted = datetime.fromisoformat(decision['recorded_at'])
                    require(submitted.tzinfo is not None, f'{dest}: submission timestamp timezone')
                    require((dest/'proposal.py').exists(), f'{dest}: decision without proposal')
                    submitted_at = max(submitted.timestamp(), _workspace.recorded_mtime(dest/'proposal.py'))
                    for name in ('agent_input.json', 'proposal_inputs.npz', 'previous_strategy.py',
                                 'previous_proposal.py', 'authoring_ready.json'):
                        require(_workspace.recorded_mtime(dest/name) <= submitted_at, f'{dest}: input newer than proposal: {name}')
                    if branch == 'with_attribution':
                        require(_workspace.recorded_mtime(dest/'attribution_report.json') <= submitted_at,
                                f'{dest}: attribution report newer than proposal')
                        diagnostic_times = [_workspace.recorded_mtime(p) for p in
                            (dest/'diagnostic_solver_records').glob('*_solver_trace.json')]
                        require(len(diagnostic_times) == 48 and max(diagnostic_times) <= submitted_at,
                                f'{dest}: all diagnostics must precede proposal')
                    own_validation = list(dest.glob('validation_*_solver_trace.json'))
                    if own_validation:
                        require(submitted_at <= min(_workspace.recorded_mtime(p) for p in own_validation),
                                f'{dest}: proposal changed after validation')
                        self.counts['proposal_before_validation_timestamp_checks'] += 1
                    submissions[(branch, sid)] = submitted_at
            validation = list(self.run.glob(f'*/*/week_{week:02d}/validation_*_solver_trace.json'))
            if validation:
                require(len(submissions) == 100, f'Week {week}: all 100 proposals required before validation')
                require(max(submissions.values()) <= min(_workspace.recorded_mtime(p) for p in validation),
                        f'Week {week}: 100-proposal validation barrier')
                self.counts['weekly_all_proposals_before_validation_barriers'] += 1

    def audit_report(self, dest, source, first_day, forecast, actual, dates):
        """Independent physical-reference Shapley and saved Gurobi sensitivity."""
        report = read_json(dest/'attribution_report.json')
        ds = [str(x) for x in dates[first_day:first_day+6]]
        require(report['reference_model'] == 'original_fixed_price_original_settlement',
                f'{dest}: fixed physical reference')
        require(report['historical_days'] == 6 and report['information_end'] == ds[-1],
                f'{dest}: six-day attribution scope')
        same([r['date'] for r in report['daily']], ds, f'{dest}: attribution dates')
        coalition = {(r['date'],r['corrected_mask']):r for r in report['coalitions']}
        keys = {(d,m) for d in ds for m in range(8)}
        require(len(report['coalitions']) == len(coalition) == 48 and set(coalition) == keys,
                f'{dest}: fixed coalition coverage')
        diagnostic = report['current_policy_diagnostics']
        same([r['date'] for r in diagnostic['daily']], ds, f'{dest}: current-policy dates')
        records = dest/'diagnostic_solver_records'
        comparisons = _workspace.mapped_call(pd.read_csv, [0], records/'solver_comparison.csv')
        require(len(comparisons) == 48 and set(zip(comparisons.date, comparisons.stage)) ==
                {(d,f'mask_{m}') for d,m in keys}, f'{dest}: diagnostic comparison coverage')
        stems = {f'mask_{m}_{d}' for d,m in keys}
        for suffix in ('_solver_trace.json','_solver_inputs.npz'):
            same(sorted(p.name.removesuffix(suffix) for p in records.glob('*'+suffix)),
                 sorted(stems), f'{dest}: complete diagnostic inventory {suffix}')
        fixed_total = np.zeros((3,5)); current_total = np.zeros(3); gain_total = 0.
        for offset,day in enumerate(range(first_day,first_day+6)):
            date = str(dates[day]); fixed_costs=[]; current_values=[]; current_decisions=[]
            for mask in range(8):
                corrected = forecast[day].copy()
                for j in range(3):
                    if mask & (1<<j): corrected[:,j] = actual[day,:,j]
                q,seg,price = fixed_reference(corrected, upper=1.2*forecast[day,:,0])
                physical = settlement_components(q,seg,price,actual[day])
                fixed_costs.append([physical[k] for k in COSTS])
                close(coalition[(date,mask)]['realized_profit_cny'], physical['profit'],
                      f'{dest}: fixed coalition {date}/{mask}')
                same(coalition[(date,mask)]['corrected_variables'],
                     [VARIABLES[j] for j in range(3) if mask & (1<<j)], f'{dest}: variable mask')
                params = parameter_packet(corrected, forecast[first_day:day], actual[first_day:day])
                params['bid_quantity_upper_bound'] = 1.2*forecast[day,:,0]
                cmp = comparisons.loc[(comparisons.date == date) & (comparisons.stage == f'mask_{mask}')].iloc[0].to_dict()
                rq,rs,rp,values,_ = self.verify_saved_solve(records,source,f'mask_{mask}',date,
                    params,forecast[day],actual[day],cmp)
                current_values.append(float(values['profit'])); current_decisions.append((rq,rs,rp))
                self.counts['diagnostic_within_window_calibration_checks'] += 1
            costs = np.asarray(fixed_costs); fixed_phi = shapley(-costs); current_phi = shapley(current_values)
            row = report['daily'][offset]; fixed_gain = costs[0].sum()-costs[7].sum()
            close(row['factual_profit_cny'], -costs[0].sum(), f'{dest}: fixed factual profit')
            close(row['same_price_oracle_profit_cny'], -costs[7].sum(), f'{dest}: fixed corrected profit')
            close(row['decision_regret_cny'],fixed_gain,f'{dest}: fixed reference gain')
            close(fixed_phi.sum(),fixed_gain,f'{dest}: fixed Shapley efficiency')
            for j,variable in enumerate(VARIABLES):
                close(row['monetary_contributions_cny'][variable],fixed_phi[j].sum(),f'{dest}: fixed Shapley')
                for k,cost in enumerate(COSTS):
                    close(row['contribution_by_cost_cny'][variable][cost],fixed_phi[j,k],f'{dest}: cost Shapley')
            nmae = abs(forecast[day]-actual[day]).mean(0)/np.maximum(abs(actual[day]).mean(0),1e-9)
            for j,variable in enumerate(VARIABLES):
                close(row['normalized_mae'][variable],nmae[j],f'{dest}: normalized error')
            equal = np.sign(forecast[day,:,1]-forecast[day,:,2]) == np.sign(actual[day,:,1]-actual[day,:,2])
            close(row['spread_direction_accuracy'],equal.mean(),f'{dest}: spread direction accuracy')
            require(row['spread_direction_error_hours'] == int((~equal).sum()),f'{dest}: spread direction errors')
            current = diagnostic['daily'][offset]
            require(current['calibration_days'] == offset and
                    current['calibration_start'] == (str(dates[first_day]) if offset else None) and
                    current['calibration_end'] == (str(dates[day-1]) if offset else None),
                    f'{dest}: current-policy within-window calibration')
            require('not actual historical regret' in current['current_policy_reference'],f'{dest}: diagnostic interpretation')
            close(current['contributions_cny'],current_phi,f'{dest}: current Shapley')
            close(current['all_inputs_corrected_minus_factual_cny'],current_values[7]-current_values[0],f'{dest}: total sensitivity')
            close(current_phi.sum(),current_values[7]-current_values[0],f'{dest}: current Shapley efficiency')
            close(current['factual_replay_profit_cny'],current_values[0],f'{dest}: factual replay')
            require(set(current['coalition_profits_cny']) == {str(m) for m in range(8)}, f'{dest}: current coalition keys')
            close([current['coalition_profits_cny'][str(m)] for m in range(8)],current_values,f'{dest}: current coalitions')
            q,seg,price = current_decisions[0]; cleared=((price>=actual[day,:,1,None])*seg).sum(1)
            metrics=dict(total_quantity_to_actual_load=float(q.sum()/actual[day,:,0].sum()),
                deficit_hours=int((q<.30*actual[day,:,0]-1e-6).sum()),excess_hours=int((q>1.08*actual[day,:,0]+1e-6).sum()),
                positive_curve_hours=int((cleared>.55*actual[day,:,0]+1e-6).sum()),
                price_below_cap_hours=int((price<2000-1e-6).any(1).sum()))
            for key,value in metrics.items(): close(current[key],value,f'{dest}: physical diagnostic {key}')
            fixed_total+=fixed_phi; current_total+=current_phi; gain_total+=fixed_gain
        close(report['total_decision_regret_cny'],gain_total,f'{dest}: total fixed reference gain')
        for j,variable in enumerate(VARIABLES):
            close(report['monetary_contributions_cny'][variable],fixed_total[j].sum(),f'{dest}: aggregate fixed Shapley')
        close(diagnostic['contributions_cny'],current_total,f'{dest}: six-day sum of current Shapley')
        self.counts['six_day_attribution_reports_checked'] += 1
        self.counts['fixed_counterfactuals_independently_rebuilt'] += 48

    def audit_authoring(self, branch, sid, week, forecast, actual, dates, fixed_frame):
        dest = self.folder(branch, sid, week)
        packet, decision = read_json(dest/'agent_input.json'), read_json(dest/'agent_decision.json')
        start, _ = bounds(week)
        day = start-14
        hf, ha, hd = forecast[day:day+6], actual[day:day+6], dates[day:day+6]
        expected_keys = {'scenario_id', 'week', 'branch', 'proposal_information_end', 'proposal_history_days',
            'ordinary_forecast_feedback', 'realized_trading_feedback', 'previous_strategy', 'previous_proposal',
            'previous_accepted', 'prior_state_week', 'prior_state_information_end', 'proposal_budget', 'external_api_calls'}
        if branch == 'with_attribution':
            expected_keys.add('additional_attribution_report')
        require(set(packet) == expected_keys, f'{dest}: unexpected author input fields')
        for obj in (packet, decision):
            for key, value in dict(scenario_id=sid, week=week, branch=branch).items():
                require(obj.get(key) == value, f'{dest}: {key}')
        require(packet.get('external_api_calls') == 0, f'{dest}: packet preparation does not call a model')
        require(generation_matches(dest, decision), f'{dest}: inconsistent proposal generation record')
        require(packet['proposal_information_end'] == str(hd[-1]) and packet['proposal_history_days'] == 6
                and packet['proposal_budget'] == 1, f'{dest}: six-day author budget and scope')
        require(decision['source'] == 'proposal.py' and decision['proposal_count'] == 1
                and decision['explicit_design_history_days'] == 6, f'{dest}: one explicit six-day proposal')
        require(decision['author_context_reset_each_week'] is True, f'{dest}: declared fresh author context')
        require({p.name for p in dest.glob('proposal*.py')} == {'proposal.py'}, f'{dest}: multiple proposal files')
        for key in ('this_replay_validation_scores_seen_before_submission',
                    'this_replay_scoring_week_results_seen_before_submission', 'context_is_blinded'):
            require(decision.get(key) is False, f'{dest}: author declaration {key}')
        require(bool(decision['evidence_and_modification_summary'].strip()), f'{dest}: proposal evidence missing')
        ready = read_json(dest/'authoring_ready.json')
        require(ready['ready'] is True and ready['information_end'] == str(hd[-1])
                and ready['allowed_input_days'] == 6, f'{dest}: six-day author readiness')
        for filename, slc in [('proposal_inputs.npz', slice(day, day+6))]:
            with _workspace.mapped_call(np.load, [0], dest/filename, allow_pickle=False) as z:
                require(set(z.files) == {'forecast', 'actual', 'dates'}, f'{dest}: {filename} fields')
                for key, value in dict(forecast=forecast[slc], actual=actual[slc], dates=dates[slc]).items():
                    same(z[key], value, f'{dest}: exact {filename} {key}')
        compare_tree(packet['ordinary_forecast_feedback'], ordinary_feedback(hf, ha, hd),
                     f'{dest}: six-day ordinary feedback')
        prior_week = max(0, week-2)
        require(packet['prior_state_week'] == prior_week, f'{dest}: as-of-cutoff predecessor week')
        expected_prior_end = str(dates[bounds(prior_week)[0]-1]) if prior_week else None
        require(packet['prior_state_information_end'] == expected_prior_end, f'{dest}: predecessor information cutoff')
        if prior_week == 0:
            previous_source = previous_proposal = FIXED_SOURCE
            expected_feedback = fixed_frame.loc[hd]
            expected_accepted = False
            self.counts['original_fixed_initializations_checked'] += 1
        else:
            previous = self.folder(branch, sid, prior_week)
            require((previous/'completed.json').exists(), f'{dest}: predecessor incomplete')
            previous_source = (previous/'accepted_strategy.py').read_text()
            previous_proposal = (previous/'proposal.py').read_text()
            previous_daily = _workspace.mapped_call(pd.read_csv, [0], previous/'realized_daily.csv').set_index('date')
            expected_feedback = previous_daily.loc[hd]
            expected_accepted = read_json(previous/'completed.json')['accepted']
        require((dest/'previous_strategy.py').read_text() == previous_source, f'{dest}: actual deployed source inheritance')
        require((dest/'previous_proposal.py').read_text() == previous_proposal, f'{dest}: previous proposal provenance')
        require(packet['previous_accepted'] == expected_accepted, f'{dest}: previous actual acceptance')
        require(packet['previous_strategy'] == 'previous_strategy.py'
                and packet['previous_proposal'] == 'previous_proposal.py', f'{dest}: source references')
        feedback = packet['realized_trading_feedback']
        same([r['date'] for r in feedback],hd,f'{dest}: six-day realized feedback')
        for record,date in zip(feedback,hd):
            require(set(record) == {'date','profit',*COSTS},f'{dest}: feedback fields')
            for key in ('profit',*COSTS):
                self.error('settled_feedback_error_cny',close(record[key],expected_feedback.loc[date,key],
                    f'{dest}: actual six-day settled feedback {key}'))
        source_kind = decision['source_kind']
        require(source_kind in ('previous_strategy.py', 'previous_proposal.py'), f'{dest}: proposal source kind')
        proposal = (dest/'proposal.py').read_text()
        require(checked_policy(proposal)[1] != checked_policy((dest/source_kind).read_text())[1],
                f'{dest}: proposal changed no executable arithmetic')
        if branch == 'with_attribution':
            require(packet['additional_attribution_report'] == 'attribution_report.json', f'{dest}: attribution reference')
            self.audit_report(dest, previous_source, day, forecast, actual, dates)
        else:
            require(not (dest/'attribution_report.json').exists() and not (dest/'diagnostic_solver_records').exists(),
                    f'{dest}: attribution artifact in no-attribution branch')
        self.counts['six_day_author_packets_checked'] += 1
        self.counts['authoritative_settled_feedback_checks'] += 1
        self.counts['new_proposals_checked'] += 1
        return decision

    def audit_week(self, branch, sid, week, forecast, actual, dates, fixed_frame):
        dest = self.folder(branch, sid, week)
        start, end = bounds(week)
        decision = self.audit_authoring(branch, sid, week, forecast, actual, dates, fixed_frame)
        complete = read_json(dest/'completed.json')
        gate = read_json(dest/'economic_acceptance.json')
        expected = dict(scenario_id=sid, branch=branch, week=week, candidate_count=1,
            deployment_days=end-start, executed_solver='Gurobi', external_api_calls=0,
            calibration_days=7, proposal_history_days=6, validation_history_days=8,
            diagnostic_calibration_days=list(range(6)), validation_calibration_days=list(range(6,14)))
        for key, value in expected.items():
            require(complete.get(key) == value, f'{dest}: completion {key}')
        with _workspace.mapped_call(np.load, [0], dest/'historical_validation_inputs.npz', allow_pickle=False) as z:
            require(set(z.files) == {'forecast', 'actual', 'dates'}, f'{dest}: validation archive fields')
            for key, value in dict(forecast=forecast[start-14:start], actual=actual[start-14:start],
                                   dates=dates[start-14:start]).items():
                same(z[key], value, f'{dest}: exact fourteen-day historical archive {key}')
        validation = _workspace.mapped_call(pd.read_csv, [0], dest/'validation_daily.csv')
        same(validation.date.to_numpy(), dates[start-8:start], f'{dest}: exactly eight validation dates')
        same([r['date'] for r in gate['daily']], dates[start-8:start], f'{dest}: acceptance dates')
        same(validation.history_start.to_numpy(), [str(dates[start-14])]*8, f'{dest}: validation history starts')
        same(validation.history_end.to_numpy(), dates[start-9:start-1], f'{dest}: validation history ends')
        same(validation.history_days.to_numpy(), list(range(6,14)), f'{dest}: within-window validation calibration')
        gains = validation.candidate_profit.to_numpy()-validation.fixed_profit.to_numpy()
        close(validation.gain_vs_fixed.to_numpy(), gains, f'{dest}: acceptance gains')
        close(validation.fixed_profit.to_numpy(), fixed_frame.loc[dates[start-8:start], 'profit'].to_numpy(),
              f'{dest}: original fixed acceptance benchmark')
        for key in ('candidate_profit', 'fixed_profit', 'gain_vs_fixed'):
            close([r[key] for r in gate['daily']], validation[key].to_numpy(), f'{dest}: gate/CSV {key}')
        for row, expected_row in zip(gate['daily'], validation.to_dict('records')):
            compare_tree(row, expected_row, f'{dest}: complete validation row')
        passed = passes_gate(gains)
        require(gate['passed'] == complete['accepted'] == passed, f'{dest}: independent acceptance rule')
        require(gate['candidate_count'] == 1 and gate['validation_days'] == 8
                and gate['calibration_days'] == list(range(6,14)) and gate['deployment_calibration_days'] == 7
                and gate['threshold_noninferior_days'] == 6, f'{dest}: gate protocol')
        close(gate['threshold_total_gain_cny'], .01, f'{dest}: strict cumulative gain threshold', atol=0)
        close(gate['threshold_daily_loss_cny'], .01, f'{dest}: daily noninferiority tolerance', atol=0)
        close(gate['cumulative_gain_vs_fixed_cny'], gains.sum(), f'{dest}: cumulative gain')
        require(gate['noninferior_days'] == int((gains >= -.01).sum()), f'{dest}: noninferior-day count')
        require(gate['proposal_end'] == str(dates[start-9])
                and gate['information_end'] == str(dates[start-1]), f'{dest}: design/acceptance cutoff')
        proposed, deployed = (dest/'proposal.py').read_text(), (dest/'accepted_strategy.py').read_text()
        require(deployed == (proposed if passed else FIXED_SOURCE), f'{dest}: accepted proposal or original fixed fallback')
        self.counts['fixed_fallback_updates_checked'] += int(not passed)
        daily, bids = _workspace.mapped_call(pd.read_csv, [0], dest/'realized_daily.csv'), read_json(dest/'decisions.json')
        same(daily.date.to_numpy(), dates[start:end], f'{dest}: deployment dates including final four days')
        same([r['date'] for r in bids], dates[start:end], f'{dest}: decision dates')
        same(daily.history_start.to_numpy(), dates[start-7:end-7], f'{dest}: deployment history starts')
        same(daily.history_end.to_numpy(), dates[start-1:end-1], f'{dest}: deployment history ends')
        require((daily.history_days == 7).all(), f'{dest}: seven-day deployment calibration')
        require((daily.scenario_id == sid).all() and (daily.method == branch).all()
                and (daily.week == week).all(), f'{dest}: daily identities')
        comparisons = _workspace.mapped_call(pd.read_csv, [0], dest/'solver_comparison.csv')
        expected_keys = {('validation', str(d)) for d in dates[start-8:start]} | {
            ('deployment', str(d)) for d in dates[start:end]}
        require(len(comparisons) == 8+end-start and set(zip(comparisons.stage, comparisons.date)) == expected_keys,
                f'{dest}: complete validation/deployment comparison coverage')
        stems = {f'{stage}_{date}' for stage, date in expected_keys}
        same(sorted(p.name.removesuffix('_solver_trace.json') for p in dest.glob('*_solver_trace.json')),
             sorted(stems), f'{dest}: no extra or missing solve traces')
        same(sorted(p.name.removesuffix('_solver_inputs.npz') for p in dest.glob('*_solver_inputs.npz')),
             sorted(stems), f'{dest}: no extra or missing optimizer inputs')
        independent_gains = []
        for stage, days in [('validation', range(start-8, start)), ('deployment', range(start, end))]:
            for day in days:
                date = str(dates[day])
                cmp = comparisons.loc[(comparisons.stage == stage) & (comparisons.date == date)].iloc[0].to_dict()
                calibration_start = start-14 if stage == 'validation' else day-7
                params = parameter_packet(forecast[day], forecast[calibration_start:day], actual[calibration_start:day])
                q, seg, prices, values, objective = self.verify_saved_solve(
                    dest, proposed if stage == 'validation' else deployed, stage, date,
                    params, forecast[day], actual[day], cmp)
                if stage == 'validation':
                    close(values['profit'], validation.loc[validation.date == date, 'candidate_profit'].item(),
                          f'{dest}: independent validation settlement')
                    independent_gains.append(float(values['profit']-fixed_frame.loc[date, 'profit']))
                else:
                    item = bids[day-start]
                    require(set(item) == {'date', 'Q_bid', 'Q_bid_segment', 'P_bid'}, f'{dest}: decision fields')
                    for key, value in dict(Q_bid=q, Q_bid_segment=seg, P_bid=prices).items():
                        same(item[key], value, f'{dest}: executed decisions match trace')
                    row = daily.iloc[day-start]
                    for key, value in values.items():
                        self.error('independent_settlement_error_cny', close(row[key], value, f'{dest}: independent {key}'))
                    close(row.strategy_objective, objective, f'{dest}: saved strategy objective')
                cmp.update(scenario_id=sid, method=branch, week=week, history_start=str(dates[calibration_start]),
                           history_end=str(dates[day-1]), history_days=day-calibration_start)
                self.comparisons.append(cmp)
                self.counts['validation_within_window_calibration_checks' if stage == 'validation'
                            else 'deployment_seven_day_calibration_checks'] += 1
        independent_gains = np.asarray(independent_gains)
        require(passed == passes_gate(independent_gains),
                f'{dest}: gate must also pass/fail under independently reconstructed physical settlement')
        q = np.asarray([r['Q_bid'] for r in bids])
        segments = np.asarray([r['Q_bid_segment'] for r in bids])
        prices = np.asarray([r['P_bid'] for r in bids])
        check_decisions(q, segments, prices, forecast[start:end])
        self.error('independent_settlement_error_cny', close(
            independent_profit(q, segments, prices, actual[start:end]), daily.profit.to_numpy(),
            f'{dest}: second independent settlement implementation'))
        require(0 <= float(complete['independent_settlement_max_error_cny']) < MONEY_TOL,
                f'{dest}: recorded settlement verification')
        index = dict(scenario_id=sid, branch=branch, week=week, deployment_days=end-start,
            start_date=str(dates[start]), end_date=str(dates[end-1]), accepted=passed,
            fallback_to_original_fixed=not passed, proposal_count=1, title=decision['title'],
            evidence=decision['evidence_and_modification_summary'], recorded_at=decision['recorded_at'],
            proposal_information_end=gate['proposal_end'], deployment_information_end=gate['information_end'],
            validation_gain_cny=float(gains.sum()), realized_week_profit_cny=float(daily.profit.sum()),
            calibration_days=7, proposal_history_days=6, validation_history_days=8,
            intermediate_folder=str(dest.relative_to(self.run)))
        self.frames.append(daily)
        self.index.append(index)
        self.counts['completed_weekly_updates_checked'] += 1
        self.counts['accepted_updates'] += int(passed)
        self.counts['adaptive_deployment_days_checked'] += end-start
        self.by_week[week] += 1
        return index, q, prices

    def audit_warmup(self, sid, forecast, actual, dates, archived_fixed):
        dest = self.run/'warmup_fixed'/f'{sid:03d}'
        complete=read_json(dest/'completed.json')
        require(complete['scenario_id']==sid and complete['deployment_days']==14 and
                complete['executed_solver']=='Gurobi' and complete['external_api_calls']==0,
                f'{dest}: fixed warmup completion')
        daily=_workspace.mapped_call(pd.read_csv, [0], dest/'daily.csv'); bids=read_json(dest/'decisions.json')
        comparisons=_workspace.mapped_call(pd.read_csv, [0], dest/'solver_comparison.csv')
        same(daily.date.to_numpy(),dates[:14],f'{dest}: warmup calendar')
        same([r['date'] for r in bids],dates[:14],f'{dest}: warmup decision calendar')
        require(len(comparisons)==14 and set(zip(comparisons.stage,comparisons.date))==
                {('warmup',str(d)) for d in dates[:14]},f'{dest}: warmup solves')
        for suffix in ('_solver_trace.json','_solver_inputs.npz'):
            same(sorted(p.name.removesuffix(suffix) for p in dest.glob('*'+suffix)),
                [f'warmup_{d}' for d in dates[:14]],f'{dest}: warmup solve inventory')
        for day in range(14):
            date=str(dates[day]); cmp=comparisons.loc[comparisons.date==date].iloc[0].to_dict()
            params=parameter_packet(forecast[day],forecast[:0],actual[:0])
            q,seg,prices,values,objective=self.verify_saved_solve(dest,FIXED_SOURCE,'warmup',date,
                params,forecast[day],actual[day],cmp)
            for key,value in dict(Q_bid=q,Q_bid_segment=seg,P_bid=prices).items():
                same(bids[day][key],value,f'{dest}: warmup archived decisions')
            for key,value in values.items():
                close(daily.iloc[day][key],value,f'{dest}: warmup independent {key}')
            close(daily.iloc[day].strategy_objective,objective,f'{dest}: warmup objective')
        frame=daily.set_index('date')
        for key in ('profit',*COSTS):
            close(frame.loc[dates[7:14],key],archived_fixed.loc[dates[7:14],key],f'{dest}: archived fixed {key}')
        self.counts['fixed_warmup_day_solves_checked']+=14
        return pd.concat([frame.loc[dates[:7]],archived_fixed])

    def audit_baselines(self, sid, forecast, actual, dates):
        """Re-settle the immutable archive and check its saved quality evidence."""
        baseline = _workspace.mapped_call(pd.read_csv, [0], self.base/f'results/formal/baselines_{sid:03d}.csv')
        stop = bounds(self.through_week)[1] if self.progress else len(dates)
        require(len(baseline) == 2*(len(dates)-7)
                and not baseline.duplicated(['method', 'date']).any(), f'{sid}: original baseline coverage')
        require(set(baseline.method) == set(METHODS[2:]) and (baseline.scenario_id == sid).all(),
                f'{sid}: baseline identities')
        with _workspace.mapped_call(np.load, [0], self.base/f'results/formal/baseline_bids_{sid:03d}.npz', allow_pickle=False) as z:
            for method in METHODS[2:]:
                complete_frame = baseline[baseline.method == method].sort_values('date')
                same(complete_frame.date.to_numpy(), dates[7:], f'{sid}: original baseline calendar')
                frame = complete_frame[complete_frame.date.isin(dates[7:stop])]
                q = z[method][:stop-7]
                segments = np.repeat((q/2)[:, :, None], 2, axis=2)
                prices = np.full(segments.shape, 2000.)
                check_decisions(q, segments, prices, forecast[7:stop])
                values = settlement_components(q, segments, prices, actual[7:stop])
                for key, value in values.items():
                    self.error('baseline_independent_settlement_error_cny',
                               close(frame[key].to_numpy(), value, f'{sid}: original {method} {key}'))
                self.counts['archived_baseline_days_independently_settled'] += len(frame)
        self.audit_baseline_verification(sid, forecast, actual, dates, baseline)
        _, end = bounds(self.through_week)
        selected = baseline[baseline.date.isin(dates[14:end])].copy()
        selected['week'] = selected.date.map({str(dates[d]): 1+(d-14)//7 for d in range(14, end)})
        self.frames.append(selected)
        self.counts['baseline_scored_days_included'] += len(selected)
        return self.audit_warmup(sid,forecast,actual,dates,baseline[baseline.method == 'fixed'].set_index('date'))

    def audit_baseline_verification(self, sid, forecast, actual, dates, baseline):
        dest = self.legacy/'baseline_solver_verification'/f'{sid:03d}'
        complete = read_json(dest/'completed.json')
        original_days = len(dates)-7
        stop = bounds(self.through_week)[1] if self.progress else len(dates)
        checked_days = stop-7
        require(complete['status'] == 'passed' and complete['scenario_id'] == sid
                and complete['solved_days'] == 2*original_days, f'{sid}: archived baseline verification complete')
        require(complete['external_api_calls'] == 0 and complete['previous_results_modified'] is False,
                f'{sid}: original baseline verification scope')
        with _workspace.mapped_call(np.load, [0], dest/'solver_inputs.npz', allow_pickle=False) as z:
            for key, value in dict(forecast=forecast, actual=actual, dates=dates).items():
                same(z[key], value, f'{sid}: unchanged original {key} arrays')
        daily, traces = _workspace.mapped_call(pd.read_csv, [0], dest/'daily.csv'), read_json(dest/'solver_trace.json')
        require(len(daily) == len(traces) == 2*original_days
                and not daily.duplicated(['method', 'date']).any(), f'{sid}: baseline quality-record coverage')
        lookup = {(row['method'], row['date']): row for row in traces}
        require(len(lookup) == 2*original_days, f'{sid}: unique baseline quality records')
        with _workspace.mapped_call(np.load, [0], dest/'decisions.npz', allow_pickle=False) as z, _workspace.mapped_call(np.load, [0], 
            self.base/f'results/formal/baseline_bids_{sid:03d}.npz', allow_pickle=False) as original_bids:
            for method in METHODS[2:]:
                q, seg, prices = (z[f'{method}_{key}'][:checked_days] for key in ('Q_bid', 'Q_bid_segment', 'P_bid'))
                check_decisions(q, seg, prices, forecast[7:stop])
                same(prices, np.full((checked_days, 24, 2), 2000.), f'{sid}: verified original baseline cap price')
                values = settlement_components(q, seg, prices, actual[7:stop])
                complete_frame = daily[daily.method == method].sort_values('date')
                same(complete_frame.date.to_numpy(), dates[7:], f'{sid}: verified original baseline calendar')
                frame = complete_frame[complete_frame.date.isin(dates[7:stop])]
                archived = baseline[(baseline.method == method) & baseline.date.isin(dates[7:stop])].sort_values('date')
                for key, value in values.items():
                    self.error('verified_baseline_independent_settlement_error_cny',
                               close(frame[key].to_numpy(), value, f'{sid}: verified baseline {key}'))
                    self.error('verified_baseline_archive_error_cny',
                               close(frame[key].to_numpy(), archived[key].to_numpy(), f'{sid}: baseline/archive {key}'))
                for i, day in enumerate(range(7, stop)):
                    trace = lookup[(method, str(dates[day]))]
                    require(trace['status'] == 2 and trace['status_name'] == 'OPTIMAL'
                            and trace['solver'] == 'Gurobi', f'{sid}: baseline solver status')
                    require(trace['current_forecast_date'] == str(dates[day]), f'{sid}: baseline current-day input')
                    if method == 'fixed':
                        require(trace['history_days'] == 0 and trace['history_start'] is None
                                and trace['history_end'] is None and trace['internal_scenarios'] == 1,
                                f'{sid}: original fixed has no calibration dependence')
                        outcomes = forecast[day:day+1]
                    else:
                        require(trace['history_days'] == 7 and trace['history_start'] == str(dates[day-7])
                                and trace['history_end'] == str(dates[day-1]) and trace['internal_scenarios'] == 7,
                                f'{sid}: rolling baseline seven preceding settled days')
                        outcomes = np.maximum(forecast[day][None]-(forecast[day-7:day]-actual[day-7:day]), 0.)
                    quality = [trace[key] for key in ('max_constraint_violation', 'max_bound_violation',
                                                       'max_integer_violation')]
                    require(np.isfinite(quality).all() and min(quality) >= 0 and max(quality) <= QUALITY_TOL,
                            f'{sid}: baseline solver quality')
                    self.error('verified_baseline_gurobi_solution_violation', max(quality))
                    objective = float(settlement_components(q[i], seg[i], prices[i], outcomes)['total_settlement'].mean())
                    close(trace['objective_cny'], objective, f'{sid}: baseline physical objective')
                    close(trace['reconstructed_objective_cny'], objective, f'{sid}: baseline saved objective reconstruction')
                    close(frame.iloc[i].strategy_objective, objective, f'{sid}: baseline recorded objective')
                    close(trace['profit_difference_from_archive_cny'], frame.iloc[i].profit-archived.iloc[i].profit,
                          f'{sid}: baseline signed archive difference')
                    close(trace['maximum_quantity_difference_from_archive'], abs(q[i]-original_bids[method][i]).max(),
                          f'{sid}: baseline recorded quantity difference')
                    self.counts['archived_baseline_status_and_quality_checks'] += 1
        self.counts['unchanged_complete_forecast_trajectories_checked'] += 1

    def run_audit(self):
        self.audit_protocol()
        with _workspace.mapped_call(np.load, [0], self.base/'truth.npz', allow_pickle=False) as z:
            actual, dates = z['actual'], z['dates'].astype(str)
        require(actual.shape == (368, 24, 3) and np.isfinite(actual).all(), 'Complete finite actual observations')
        same(dates, pd.date_range('2024-07-07', '2025-07-09').strftime('%Y-%m-%d').to_numpy(),
             'Full original data calendar')
        same(dates[14:], SCORED_DATES, 'Exact common 354-day scored calendar')
        require((actual[:, :, 0] > 0).all(), 'Positive observed load')
        if not self.progress:
            require(len(self.completions) == 5100,
                    f'Final report requires 5100 completed updates; found {len(self.completions)}')
            for branch in BRANCHES:
                for sid in SCENARIOS:
                    same(sorted(p.name for p in (self.run/branch/f'{sid:03d}').glob('week_*') if p.is_dir()),
                         [f'week_{week:02d}' for week in range(1, 52)], 'Exactly 51 weekly case directories')
        self.audit_order()
        for sid in SCENARIOS:
            with _workspace.mapped_call(np.load, [0], self.base/f'scenarios/formal/formal_{sid:03d}.npz', allow_pickle=False) as z:
                forecast = z['forecast']
            require(forecast.shape == actual.shape and np.isfinite(forecast).all() and (forecast >= 0).all(),
                    f'{sid}: complete finite original external forecasts')
            fixed_frame = self.audit_baselines(sid, forecast, actual, dates)
            info = {}
            for branch in BRANCHES:
                weeks = [week for week in range(1, self.through_week+1)
                         if (branch, sid, week) in self.completions]
                require(weeks == list(range(1, len(weeks)+1)), f'{branch}/{sid}: contiguous actual deployment chain')
                for week in weeks:
                    info[(branch, week)] = self.audit_week(branch, sid, week, forecast, actual, dates, fixed_frame)
            for week in range(1, self.through_week+1):
                if all((branch, week) in info for branch in BRANCHES):
                    left, lq, lp = info[('with_attribution', week)]
                    right, rq, rp = info[('without_attribution', week)]
                    self.weekly.append(dict(scenario_id=sid, week=week, days=left['deployment_days'],
                        start_date=left['start_date'], end_date=left['end_date'],
                        information_end=left['deployment_information_end'],
                        with_title=left['title'], without_title=right['title'],
                        with_accepted=left['accepted'], without_accepted=right['accepted'],
                        with_profit=left['realized_week_profit_cny'], without_profit=right['realized_week_profit_cny'],
                        difference_cny=left['realized_week_profit_cny']-right['realized_week_profit_cny'],
                        changed_quantity_hours=int((abs(lq-rq) > 1e-6).sum()),
                        changed_price_hours=int((abs(lp-rp) > 1e-6).any(axis=2).sum())))
        daily = pd.concat(self.frames, ignore_index=True)
        require(not daily.duplicated(['scenario_id', 'method', 'date']).any(), 'Unique daily result identities')
        full = len(self.completions) == 5100
        if full:
            require(len(daily) == 70800, 'Full four-method daily coverage')
            require((daily.groupby(['scenario_id', 'method']).size() == 354).all(), '354 days for every method/trajectory')
            same(sorted(daily.date.unique()), SCORED_DATES, 'Complete scored dates')
            expected = dict(completed_weekly_updates_checked=5100, new_proposals_checked=5100,
                original_fixed_initializations_checked=200, six_day_author_packets_checked=5100,
                six_day_attribution_reports_checked=2550, fixed_counterfactuals_independently_rebuilt=122400,
                diagnostic_within_window_calibration_checks=122400, validation_within_window_calibration_checks=40800,
                deployment_seven_day_calibration_checks=35400, saved_policy_day_solves_checked=199300, fixed_warmup_day_solves_checked=700,
                adaptive_deployment_days_checked=35400, baseline_scored_days_included=35400,
                unchanged_complete_forecast_trajectories_checked=50,
                weekly_all_proposals_before_validation_barriers=51)
            for key, value in expected.items():
                require(self.counts[key] == value, f'Complete-run count {key}')
        report = dict(status='passed', audit_scope='full_period' if full else 'completed_progress_only',
            audited_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(),
            complete_full_period=full, through_week_requested=self.through_week,
            completed_weeks_for_all_100_cases=max([0]+[week for week in range(1, self.through_week+1)
                if all(self.by_week[k] == 100 for k in range(1, week+1))]),
            completed_updates_by_week={str(week): self.by_week[week] for week in range(1, self.through_week+1)},
            expected_completed_updates=5100, expected_new_proposals=5100, expected_scored_method_days=70800,
            scenario_count=50, scored_dates=[SCORED_DATES[0], SCORED_DATES[-1]], scored_days=354,
            scored_weeks=51, full_weeks=50, final_week_days=4,
            total_backtest_days=14, proposal_history_days=6, validation_history_days=8, calibration_days=7,
            execution_environment=self.versions,
            counts=dict(self.counts), maximum_errors=dict(self.maxima), profit_unit='CNY',
            display_unit='10,000 CNY', display_divisor=10000,
            initial_policy='Original fixed strategy for both adaptive branches; first two updates receive six actual fixed-warmup design days.',
            inherited_policy='Update w inherits its own w-2 actually accepted policy and corresponding proposal, both known at the design cutoff; w1/w2 use fixed.',
            information_boundary='Six design days are exposed. Diagnostic replay uses the current window earlier 0..5 settled days, validation uses earlier 6..13, and deployment uses earlier seven; counterfactuals change only current inputs. No w-1 gate information is exposed.',
            attribution_evidence='All 2550 six-day reports: 48 fixed physical-reference coalitions independently rebuilt without Gurobi, 48 current-policy saved Gurobi traces checked, signed Shapley sums and physical diagnostics reconstructed.',
            acceptance='Eight-day cumulative candidate-minus-fixed profit > 0.01 CNY and at least six days >= -0.01 CNY.',
            fallback='Any rejected proposal deploys the original fixed source; no profit-based resubmission.',
            author_context='Recorded fresh branch-week author contexts; 50 contemporaneous cases per context. Metadata and file chronology do not prove hidden reasoning equivalence or blindness.',
            timestamp_evidence='Timezone-aware submission times and local artifact mtimes establish artifact ordering, including all 100 proposals before first validation; they are not independently authenticated cognition logs.',
            executed_adaptive_solver='Gurobi', audit_gurobi_calls=0, audit_optimizer_calls=0, external_api_calls=0,
            no_external_call_evidence='Local audit arithmetic only; saved proposal interface and metadata checked. This is not an OS-wide network log.',
            baseline_provenance='Original fixed and seven-day rolling archives are read-only and independently settled. Their existing separate full-history Gurobi status/quality evidence is read from the old run; the new comparison includes only the 354 common scored dates.',
            fixed_calibration_note='Original fixed policy has no historical calibration dependence. Fixed fallback ignores any supplied calibration history by definition.',
            historical_reference='Old seven-day results may be sliced to these dates only as a descriptive reference. Within-window calibration spans, initial adaptive state, as-of-cutoff inheritance, authoring context/path, and acceptance gate differ; no pure window-size causal inference.',
            partial_profit_tables_published=False, execution_artifacts_modified=False, earlier_results_modified=False)
        return AuditResult(report, daily, pd.DataFrame(self.comparisons), pd.DataFrame(self.index), pd.DataFrame(self.weekly))


def audit(run=OUT, base_run=DEFAULT_RUN, legacy_run=LEGACY, progress=False, through_week=51):
    return FourteenDayAudit(run, base_run, legacy_run, progress, through_week).run_audit()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', type=Path, default=OUT)
    parser.add_argument('--base-run', type=Path, default=DEFAULT_RUN)
    parser.add_argument('--legacy-run', type=Path, default=LEGACY)
    parser.add_argument('--progress', action='store_true', help='Coverage-only audit of completed update prefixes')
    parser.add_argument('--through-week', type=int, default=51)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--no-write', action='store_true')
    args = parser.parse_args()
    result = audit(args.run, args.base_run, args.legacy_run, args.progress, args.through_week)
    if not args.no_write:
        write_json(args.output or args.run/('audit_progress.json' if args.progress else 'full_period_audit.json'), result.audit)
    print(json.dumps(dict(status=result.audit['status'], complete_full_period=result.audit['complete_full_period'],
        completed_weeks_for_all_100_cases=result.audit['completed_weeks_for_all_100_cases'],
        counts=result.audit['counts'], audit_optimizer_calls=0, profit_output_suppressed=True),
        ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()

