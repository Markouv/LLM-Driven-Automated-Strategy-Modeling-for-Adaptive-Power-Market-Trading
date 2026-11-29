"""Audit frozen inputs, then summarize the Gurobi replay and paired differences."""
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

from datetime import datetime
import json
Path = _workspace.WorkspacePath
import shutil
from zoneinfo import ZoneInfo
import numpy as np
import pandas as pd
from scipy.stats import t
from run_gurobi_policy_replay import OUT, OLD, BRANCHES, HERE, folder, data, translate, jwrite
from scenarios import DEFAULT_RUN
from trading import parameters
from summarize_all import independent_profit

METHODS = ('with_attribution', 'without_attribution', 'fixed', 'rolling_stochastic')
PAIRS = (('with_attribution', 'without_attribution'), ('with_attribution', 'fixed'),
    ('with_attribution', 'rolling_stochastic'), ('without_attribution', 'fixed'),
    ('without_attribution', 'rolling_stochastic'), ('rolling_stochastic', 'fixed'))


def stats(values):
    x = np.asarray(values, float); assert len(x) == 50 and np.isfinite(x).all()
    mean = float(x.mean()); se = float(x.std(ddof=1)/np.sqrt(50)); half = float(t.ppf(.975, 49)*se)
    return dict(n=50, mean_profit=mean, ci95_low=mean-half, ci95_high=mean+half,
        sample_sd=float(x.std(ddof=1)), standard_error=se,
        paired_two_sided_p_value=float(2*t.sf(abs(mean/se), 49)) if se else (1. if abs(mean) < 1e-9 else 0.))


def verify_internal_inputs(source, params, saved):
    """Recreate internal scenarios from the original source without optimizing."""
    ns = {}; exec(source, ns); capture = []
    def record(current, upper, outcomes, weights=None, price_grid=None):
        capture.append((current, upper, outcomes, weights, price_grid)); return None
    ns['expected_two_price'] = record; ns['expected_cap'] = record
    ns['solve_strategy'](params)
    assert len(capture) == 1
    current, upper, x, weights, grid = capture[0]
    with _workspace.mapped_call(np.load, [0], saved) as z:
        assert np.array_equal(z['current'], current)
        assert np.array_equal(z['upper'], upper)
        assert np.array_equal(z['outcomes'], x)
        assert bool(z['weights_are_default']) == (weights is None)
        assert bool(z['unrestricted_price_grid']) == (grid is None)
        if weights is not None: assert np.array_equal(z['weights'], weights)
        if grid is not None: assert np.array_equal(z['price_grid'], grid)


def main():
    assert len(list(OUT.glob('*/*/week_*/completed.json'))) == 300
    frames = []; comparisons = []; index = []; weekly = []; day_models = 0
    hourly_models = 0; input_checks = 0; gate_changes = 0; settlement_error = 0.; minimum_oracle_gap = np.inf
    baseline_model_count = 0; baseline_archive_error = 0.; policy_source_count = 0; max_solver_violation = 0.
    oracle = _workspace.mapped_call(pd.read_csv, [0], DEFAULT_RUN/'groundtruth_reference_daily.csv')
    old_totals = _workspace.mapped_call(pd.read_csv, [0], OLD/'four_method_profit_by_scenario.csv').query("scope == 'three_weeks'").set_index('scenario_id')
    for sid in range(1, 51):
        f, a, dates = data(sid); scenario_decisions = {}; info = {}
        baseline = _workspace.mapped_call(pd.read_csv, [0], OUT/'baselines'/f'{sid:03d}'/'daily.csv')
        bt = json.loads((OUT/'baselines'/f'{sid:03d}'/'solver_trace.json').read_text())
        assert all(x['status'] == 2 for x in bt)
        baseline_model_count += len(bt)
        baseline_archive_error = max(baseline_archive_error, max(abs(x.get('profit_difference_from_archive_cny', 0)) for x in bt))
        scored = baseline[baseline.date.between('2024-07-14', '2024-08-03')].copy(); assert len(scored) == 42
        frames.append(scored)
        for branch in BRANCHES:
            for week in (1, 2, 3):
                dest = folder(branch, sid, week); previous = OLD/branch/f'{sid:03d}'/f'week_{week:02d}'
                original_source = (previous/'proposal.py').read_text()
                assert (dest/'proposal.py').read_text() == translate(original_source); policy_source_count += 1
                g = json.loads((dest/'economic_acceptance.json').read_text())
                gain = np.array([r['gain_vs_fixed'] for r in g['daily']])
                assert g['passed'] == bool(gain.sum() > .01 and (gain >= -.01).sum() >= 3)
                assert g['candidate_count'] == 1
                gate_changes += int(g['acceptance_changed'])
                if not g['passed']: raise AssertionError('Audit needs to inspect changed fallback path before summarizing')
                daily = _workspace.mapped_call(pd.read_csv, [0], dest/'realized_daily.csv'); assert len(daily) == 7
                decisions = json.loads((dest/'decisions.json').read_text()); assert len(decisions) == 7
                traces = _workspace.mapped_call(pd.read_csv, [0], dest/'solver_comparison.csv'); assert len(traces) == 11
                traces['scenario_id'] = sid; traces['method'] = branch; traces['week'] = week
                comparisons.append(traces)
                start = 7*week
                for stage, days in [('validation', range(start-4, start)), ('deployment', range(start, start+7))]:
                    for d in days:
                        date = str(dates[d]); begin = start-7 if stage == 'validation' else d-7
                        params = parameters(f[d], f[begin:d], a[begin:d])
                        verify_internal_inputs(original_source, params, dest/f'{stage}_{date}_solver_inputs.npz')
                        input_checks += 1
                        tr = json.loads((dest/f'{stage}_{date}_solver_trace.json').read_text())
                        assert len(tr['hourly']) == 24
                        assert all(x['status'] == 2 and len(x['objective_passes']) == 2 for x in tr['hourly'])
                        violation = max(max(x[k] for k in ('max_constraint_violation', 'max_bound_violation', 'max_integer_violation', 'primary_max_violation')) for x in tr['hourly'])
                        assert violation <= 1e-6
                        max_solver_violation = max(max_solver_violation, violation)
                        hourly_models += 24; day_models += 1
                        assert abs(tr['objective_difference_cny']) < 1e-4
                q = np.asarray([x['Q_bid'] for x in decisions]); seg = np.asarray([x['Q_bid_segment'] for x in decisions]); price = np.asarray([x['P_bid'] for x in decisions])
                independent = independent_profit(q, seg, price, a[start:start+7])
                err = float(abs(independent-daily.profit.to_numpy()).max()); settlement_error = max(settlement_error, err); assert err < 1e-4
                gt = oracle[oracle.scenario_id == sid].set_index('date').profit
                minimum_oracle_gap = min(minimum_oracle_gap, min(gt[r.date]-r.profit for r in daily.itertuples()))
                decision = json.loads((dest/'original_agent_decision.json').read_text())
                row = dict(scenario_id=sid, branch=branch, week=week, title=decision['title'],
                    accepted=g['passed'], acceptance_changed=g['acceptance_changed'],
                    validation_gain_cny=float(gain.sum()), realized_week_profit_cny=float(daily.profit.sum()),
                    proposal_information_end=g['proposal_end'], deployment_information_end=g['information_end'],
                    evidence=decision['evidence_and_modification_summary'], intermediate_folder=str(dest.relative_to(OUT)))
                index.append(row); info[(branch, week)] = row
                frames.append(daily); scenario_decisions[(branch, week)] = (q, price)
        for week in (1, 2, 3):
            left, right = info[('with_attribution', week)], info[('without_attribution', week)]
            lq, lp = scenario_decisions[('with_attribution', week)]; rq, rp = scenario_decisions[('without_attribution', week)]
            weekly.append(dict(scenario_id=sid, week=week, information_end=left['deployment_information_end'],
                with_title=left['title'], without_title=right['title'], with_accepted=left['accepted'], without_accepted=right['accepted'],
                with_profit=left['realized_week_profit_cny'], without_profit=right['realized_week_profit_cny'],
                changed_quantity_hours=int((abs(lq-rq) > 1e-6).sum()), changed_price_hours=int((abs(lp-rp) > 1e-6).any(axis=2).sum())))
    daily = pd.concat(frames, ignore_index=True); assert len(daily) == 4200
    assert not daily.duplicated(['scenario_id', 'method', 'date']).any()
    comp = pd.concat(comparisons, ignore_index=True); assert len(comp) == 3300
    dates = sorted(daily.date.unique()); assert len(dates) == 21
    scenarios = []; summary = []; pairs = []; solver_by_scenario = []
    for scope, ds in [('three_weeks', dates)] + [(f'week_{w+1}', dates[w*7:(w+1)*7]) for w in range(3)]:
        part = daily[daily.date.isin(ds)]
        assert (part.groupby(['scenario_id', 'method']).size() == len(ds)).all()
        totals = part.groupby(['scenario_id', 'method']).profit.sum().unstack().reindex(columns=METHODS)
        assert totals.shape == (50, 4) and totals.notna().all().all()
        scenarios.extend(dict(scope=scope, scenario_id=int(sid), **r.to_dict()) for sid, r in totals.iterrows())
        for method in METHODS:
            v = stats(totals[method]); v.pop('paired_two_sided_p_value')
            summary.append(dict(scope=scope, method=method, days=len(ds), **v))
        for left, right in PAIRS:
            x = (totals[left]-totals[right]).to_numpy()
            pairs.append(dict(scope=scope, left=left, right=right, **stats(x), wins=int((x > .01).sum()), losses=int((x < -.01).sum()), ties=int((abs(x) <= .01).sum())))
        if scope == 'three_weeks':
            for sid in range(1, 51):
                for method in BRANCHES:
                    part = comp[(comp.scenario_id == sid) & (comp.method == method)]
                    solver_by_scenario.append(dict(scenario_id=sid, method=method,
                        gurobi_profit=float(totals.loc[sid, method]), enumeration_profit=float(old_totals.loc[sid, method]),
                        profit_difference_cny=float(totals.loc[sid, method]-old_totals.loc[sid, method]),
                        max_objective_difference_cny=float(part.objective_difference_cny.abs().max()),
                        max_quantity_difference=float(part.max_quantity_difference.max()),
                        max_price_difference=float(part.max_price_difference.max()),
                        acceptance_changes=sum(r['acceptance_changed'] for r in index if r['scenario_id'] == sid and r['branch'] == method)))
    primary = next(x.copy() for x in pairs if x['scope'] == 'three_weeks' and x['right'] == 'without_attribution')
    no_mean = next(x['mean_profit'] for x in summary if x['scope'] == 'three_weeks' and x['method'] == 'without_attribution')
    primary['relative_mean_gain_percent'] = primary['mean_profit']/no_mean*100
    assert minimum_oracle_gap >= -1e-4
    audit = dict(status='passed', solver='Gurobi', gurobi_version='12.0.1',
        frozen_policy_sources_checked=policy_source_count, internal_scenario_inputs_identical=input_checks,
        adaptive_day_optimizations=day_models, adaptive_hour_models_optimal=hourly_models,
        baseline_day_models_optimal=baseline_model_count, economic_acceptance_checks=len(index),
        changed_acceptance_decisions=gate_changes, accepted_updates=sum(r['accepted'] for r in index),
        maximum_objective_difference_vs_enumeration_cny=float(comp.objective_difference_cny.abs().max()),
        maximum_quantity_difference_vs_enumeration=float(comp.max_quantity_difference.max()),
        maximum_price_difference_vs_enumeration=float(comp.max_price_difference.max()),
        changed_quantity_hours_vs_enumeration=int(comp.changed_quantity_hours.sum()),
        changed_price_hours_vs_enumeration=int(comp.changed_price_hours.sum()),
        maximum_daily_profit_difference_vs_enumeration_cny=float(comp.profit_difference_cny.abs().max()),
        maximum_daily_profit_difference_vs_archive_cny=float(comp.archived_profit_difference_cny.abs().max()),
        maximum_independent_settlement_error_cny=settlement_error,
        maximum_gurobi_solution_violation=max_solver_violation,
        maximum_baseline_profit_difference_vs_archive_cny=baseline_archive_error,
        minimum_daily_groundtruth_headroom_cny=minimum_oracle_gap,
        previous_results_written=False, external_api_calls=0)
    payload = dict(summary=summary, paired_comparisons=pairs, primary_comparison=primary,
        scenarios=scenarios, weekly_comparison=weekly, solver_comparison=solver_by_scenario,
        audit=audit, t_critical_95_df49=float(t.ppf(.975, 49)),
        confidence_interval_unit='50 complete trajectories, conditional on same actual market history',
        limitations=['Numerical-backend replay of frozen policies; no new independent test set',
            'Same prior proposal generator context; not a blinded attribution experiment',
            'Baseline gaps include shared bidding-model improvements; attribution increment is the adaptive paired contrast'])
    daily.to_csv(OUT/'comparison_daily.csv', index=False)
    comp.to_csv(OUT/'solver_comparison_daily.csv', index=False)
    pd.DataFrame(index).to_csv(OUT/'agent_decision_index.csv', index=False)
    pd.DataFrame(summary).to_csv(OUT/'four_method_profit_summary.csv', index=False)
    pd.DataFrame(pairs).to_csv(OUT/'paired_profit_comparisons.csv', index=False)
    pd.DataFrame(scenarios).to_csv(OUT/'four_method_profit_by_scenario.csv', index=False)
    pd.DataFrame(solver_by_scenario).to_csv(OUT/'solver_comparison_by_scenario.csv', index=False)
    jwrite(OUT/'solver_equivalence_audit.json', audit)
    jwrite(OUT/'result_payload.json', payload); jwrite(OUT/'workbook_payload.json', payload)
    jwrite(OUT/'weekly_comparison.json', weekly)
    _workspace.mapped_call(shutil.copy2, [0, 1], Path(__file__), OUT/'source_snapshot'/Path(__file__).name)
    jwrite(OUT/'completion.json', dict(status='completed', completed_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(),
        scenario_count=50, weeks=3, old_results_preserved=True, external_api_calls=0, audit='solver_equivalence_audit.json'))
    print(json.dumps(dict(audit=audit, profits=[r for r in summary if r['scope'] == 'three_weeks'], primary=primary), ensure_ascii=False, indent=2))


if __name__ == '__main__': main()
