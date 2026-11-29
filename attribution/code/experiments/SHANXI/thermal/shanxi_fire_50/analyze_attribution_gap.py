"""Offline diagnosis of saved results: no optimization or policy execution.

All output is derived from frozen records. No new strategies, economic gates,
counterfactual transactions or forecast paths are evaluated.
"""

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

Path = _workspace.WorkspacePath
import json
import numpy as np
import pandas as pd
from scipy.stats import t

from io_utils import OUT, DATA, COMPONENTS

DEST = OUT / 'diagnostics' / 'attribution_gap_v1'
BRANCHES = ('with_attribution', 'without_attribution')
FIELDS = ('profit', *COMPONENTS)
SIGNS = dict(zip(COMPONENTS, [1, 1, 1, 1, -1, -1, -1]))


def read(path):
    return json.loads(path.read_text())


def ci(x):
    x = np.asarray(x, float)
    assert x.shape == (50,)
    mu = float(x.mean())
    half = float(t.ppf(.975, 49) * x.std(ddof=1) / np.sqrt(50))
    return dict(mean_wan=mu/1e4, ci95_low_wan=(mu-half)/1e4, ci95_high_wan=(mu+half)/1e4)


def grouped_gap(frame, groups):
    rows = []
    for key, sub in frame.groupby(groups):
        vals = sub.groupby('scenario_id')['gap'].sum().reindex(range(1, 51), fill_value=0)
        rows.append(dict(group=key, scenario_weeks=len(sub), **ci(vals),
                         with_gain_wan=sub['with_gain'].sum()/50/1e4,
                         without_gain_wan=sub['without_gain'].sum()/50/1e4))
    return pd.DataFrame(rows)


def run():
    DEST.mkdir(parents=True, exist_ok=True)
    daily = _workspace.mapped_call(pd.read_csv, [0], OUT/'summary/daily_profit_and_components.csv')
    updates = _workspace.mapped_call(pd.read_csv, [0], OUT/'summary/acceptance_updates.csv')
    weekly = daily.groupby(['scenario_id', 'week', 'method'])['profit'].sum().unstack('method')
    a = updates.pivot(index=['scenario_id', 'week'], columns='branch', values='accepted')
    v = updates.pivot(index=['scenario_id', 'week'], columns='branch', values='validation_gain_cny')
    weekly['with_pass'], weekly['without_pass'] = a[BRANCHES[0]], a[BRANCHES[1]]
    weekly['with_validation'], weekly['without_validation'] = v[BRANCHES[0]], v[BRANCHES[1]]
    weekly['gap'] = weekly[BRANCHES[0]]-weekly[BRANCHES[1]]
    weekly['with_gain'] = weekly[BRANCHES[0]]-weekly['fixed']
    weekly['without_gain'] = weekly[BRANCHES[1]]-weekly['fixed']
    weekly['state'] = np.select([weekly.with_pass & weekly.without_pass,
                                weekly.with_pass & ~weekly.without_pass,
                                ~weekly.with_pass & weekly.without_pass],
                               ['both', 'with_only', 'without_only'], default='neither')
    weekly = weekly.reset_index()
    weekly['phase'] = np.where(weekly.week <= 10, 'w01_10', 'w11_52')
    weekly.to_csv(DEST/'scenario_week_decomposition.csv', index=False)
    grouped_gap(weekly, 'state').to_csv(DEST/'acceptance_state_decomposition.csv', index=False)
    grouped_gap(weekly, 'phase').to_csv(DEST/'author_phase_decomposition.csv', index=False)
    grouped_gap(weekly, 'week').sort_values('mean_wan').to_csv(DEST/'weeks_ranked.csv', index=False)
    weekly.groupby('scenario_id')[['gap', 'with_gain', 'without_gain']].sum().sort_values('gap').to_csv(DEST/'scenarios_ranked.csv')
    weekly.sort_values('gap').to_csv(DEST/'cases_ranked.csv', index=False)
    totals = daily.groupby(['scenario_id', 'method'])[list(COMPONENTS)].sum()
    component_rows = []
    for k in COMPONENTS:
        delta = (totals.xs(BRANCHES[0], level='method')[k]-totals.xs(BRANCHES[1], level='method')[k])*SIGNS[k]
        component_rows.append(dict(component=k, signed_as_profit=True, **ci(delta)))
    pd.DataFrame(component_rows).to_csv(DEST/'signed_component_gaps.csv', index=False)

    # Inspect actual saved deployment decisions and hourly ledger terms.
    diagnostic_rows, proposal_rows, decisions, gate_rows = [], [], [], []
    with _workspace.mapped_call(np.load, [0], DATA/'truth.npz', allow_pickle=False) as z:
        actual, dates = z['actual'], z['dates'].astype(str)
    for sid in range(1, 51):
        with _workspace.mapped_call(np.load, [0], DATA/'formal'/f'formal_{sid:03d}.npz', allow_pickle=False) as z:
            forecast = z['forecast']
        for week in range(1, 53):
            saved = {}
            for branch in BRANCHES:
                p = OUT/branch/f'{sid:03d}'/f'week_{week:02d}'
                packet = read(p/'agent_input.json')
                gate = read(p/'economic_acceptance.json')
                gains = np.array([r['gain_vs_fixed'] for r in gate['daily']])
                gate_rows.append(dict(scenario_id=sid, week=week, branch=branch,
                    accepted=gate['passed'], previous_accepted=packet['previous_accepted'],
                    sum_gain_cny=gains.sum(), positive_days=int((gains>.01).sum()),
                    negative_days=int((gains<-.01).sum()), ties=int((abs(gains)<=.01).sum()),
                    fails_sum=bool(gains.sum()<=.01), fails_day_count=bool((gains>=-.01).sum()<3),
                    positive_total_rejected=bool(gains.sum()>.01 and not gate['passed']),
                    largest_positive_share=float(gains.max()/np.maximum(gains,0).sum()) if (gains>0).any() else 0.))
                if branch == BRANCHES[0]:
                    attr = read(p/'attribution_report.json')
                    phis = np.array([[r['monetary_contributions_cny'][k] for k in ('Q','DA','RT')] for r in attr['daily']])
                    cur = attr['current_policy_diagnostics']
                    real = np.array([r['profit'] for r in packet['realized_trading_feedback']])
                    diag0 = np.array([r['coalition_profits_cny']['0'] for r in cur['daily']])
                    fixed0 = np.array([r['factual_profit_cny'] for r in attr['daily']])
                    sensitivity = np.asarray(cur['contributions_cny'])
                    diagnostic_rows.append(dict(scenario_id=sid, week=week, previous_accepted=packet['previous_accepted'],
                        diagnostic_factual_minus_actual_cny=float((diag0-real).sum()),
                        diagnostic_absolute_daily_gap_cny=float(abs(diag0-real).sum()),
                        diagnostic_differs_days=int((abs(diag0-real)>.01).sum()),
                        fixed_factual_minus_actual_cny=float((fixed0-real).sum()),
                        total_regret_cny=float(sum(r['regret_cny'] for r in attr['daily'])),
                        dominant_variable=('Q','DA','RT')[int(np.argmax(np.abs(phis.sum(0))))],
                        **{f'{k}_phi':float(phis[:,j].sum()) for j,k in enumerate(('Q','DA','RT'))},
                        **{f'{k}_sensitivity':float(sensitivity[j]) for j,k in enumerate(('Q','DA','RT'))},
                        **{f'{k}_sign_flips':bool((phis[:,j]>.01).any() and (phis[:,j]<-.01).any()) for j,k in enumerate(('Q','DA','RT'))}))
                # First validation day: same three-day history for every proposal.
                day = week*7-4
                with _workspace.mapped_call(np.load, [0], p/'solver_records'/f'validation_{dates[day]}_inputs.npz', allow_pickle=False) as z:
                    x, weights = z['outcomes'], z['weights']
                mean = np.einsum('k,ktj->tj', weights, x)
                sd = np.sqrt(np.einsum('k,ktj->tj', weights, (x-mean)**2))
                record = read(p/'solver_records'/f'validation_{dates[day]}.json')
                row = dict(scenario_id=sid, week=week, branch=branch, accepted=gate['passed'],
                           internal_count=len(x), risk_aversion=record['risk_options'].get('risk_aversion',0.))
                for j, name in enumerate(('Q','DA','RT')):
                    row[f'{name}_absolute_mean_shift'] = float(abs(mean[:,j]-forecast[day,:,j]).mean())
                    row[f'{name}_mean_internal_sd'] = float(sd[:,j].mean())
                    row[f'{name}_mean_forecast_mae_change'] = float((abs(mean[:,j]-actual[day,:,j])-abs(forecast[day,:,j]-actual[day,:,j])).mean())
                proposal_rows.append(row)
                saved[branch] = read(p/'decisions.json')
            for dw, dn in zip(saved[BRANCHES[0]], saved[BRANCHES[1]]):
                assert dw['date'] == dn['date']
                uw, un = np.asarray(dw['decision']['u'], bool), np.asarray(dn['decision']['u'], bool)
                hw, hn = dw['realized']['hourly_components'], dn['realized']['hourly_components']
                pw = sum(np.asarray(hw[k])*SIGNS[k] for k in hw)
                pn = sum(np.asarray(hn[k])*SIGNS[k] for k in hn)
                fr = dw['realized']['Pi_FR']-dn['realized']['Pi_FR']
                start = dw['realized']['C_start']-dn['realized']['C_start']
                delta = dw['realized']['profit']-dn['realized']['profit']
                shared = float((pw-pn)[uw & un].sum())
                onlyw = float(pw[uw & ~un].sum())
                onlyn = float(-pn[un & ~uw].sum())
                assert abs(shared+onlyw+onlyn+fr-start-delta) < 1e-5
                decisions.append(dict(scenario_id=sid, week=week, date=dw['date'],
                    with_hours=int(uw.sum()), without_hours=int(un.sum()),
                    with_only_hours=int((uw & ~un).sum()), without_only_hours=int((un & ~uw).sum()),
                    with_bid_min=min(dw['decision']['c_E']), without_bid_min=min(dn['decision']['c_E']),
                    same_commitment=bool(np.array_equal(uw,un)),
                    same_bids=bool(np.allclose(dw['decision']['c_E'],dn['decision']['c_E'],atol=1e-6,rtol=0)),
                    gap=delta, common_online_hour_gap=shared,
                    with_only_online_hour_profit=onlyw, minus_without_only_online_hour_profit=onlyn,
                    fr_gap=fr, minus_startup_gap=-start))
        if sid%10==0:
            print(f'Offline saved-record analysis: {sid}/50 scenarios',flush=True)
    for name, rows in [('diagnostic_calibration_mismatch',diagnostic_rows), ('proposal_distribution_features',proposal_rows),
                       ('daily_decision_decomposition',decisions), ('validation_gate_details',gate_rows)]:
        pd.DataFrame(rows).to_csv(DEST/f'{name}.csv', index=False)

    dec = pd.DataFrame(decisions)
    hour_rows = []
    for key in ['common_online_hour_gap','with_only_online_hour_profit','minus_without_only_online_hour_profit','fr_gap','minus_startup_gap']:
        hour_rows.append(dict(component=key, **ci(dec.groupby('scenario_id')[key].sum().reindex(range(1,51)))))
    pd.DataFrame(hour_rows).to_csv(DEST/'hourly_ledger_decomposition.csv',index=False)
    gate = pd.DataFrame(gate_rows)
    acc_rows = []
    for prefix, branch in [('with',BRANCHES[0]),('without',BRANCHES[1])]:
        sub=weekly[weekly[prefix+'_pass']]
        g=gate[gate.branch==branch]
        acc_rows.append(dict(branch=branch, accepted=len(sub), acceptance_rate=len(sub)/2600,
            deploy_positive_weeks=int((sub[prefix+'_gain']>.01).sum()),
            deploy_negative_weeks=int((sub[prefix+'_gain']<-.01).sum()),
            deploy_equal_weeks=int((abs(sub[prefix+'_gain'])<=.01).sum()),
            validation_to_deploy_correlation=float(sub[prefix+'_gain'].corr(sub[prefix+'_validation'])),
            rejected_with_positive_validation_total=int(g.positive_total_rejected.sum()),
            validation_negative_count_failure=int(g.fails_day_count.sum()),
            validation_total_failure=int(g.fails_sum.sum())))
    pd.DataFrame(acc_rows).to_csv(DEST/'acceptance_generalization.csv',index=False)
    features = pd.DataFrame(proposal_rows)
    features.groupby('branch').mean(numeric_only=True).to_csv(DEST/'proposal_distribution_features_summary.csv')
    diag = pd.DataFrame(diagnostic_rows)
    prev = diag[diag.previous_accepted]
    diag_summary = dict(previous_adaptive_cases=len(prev),
        cases_with_factual_mismatch=int((prev.diagnostic_differs_days>0).sum()),
        mismatched_daily_bases=int(prev.diagnostic_differs_days.sum()),
        mean_three_day_absolute_mismatch_cny=float(prev.diagnostic_absolute_daily_gap_cny.mean()),
        median_three_day_absolute_mismatch_cny=float(prev.diagnostic_absolute_daily_gap_cny.median()),
        explanation='Reported current-policy diagnostics rebuild history with 0/1/2 days; actual previous deployment used a rolling 7-day calibration. This is an intentional historical protocol choice but does not diagnose the same operating state.',
        limitation='This discrepancy is established from saved records; its causal profit effect is not established by this offline analysis.')
    (DEST/'diagnostic_mismatch_summary.json').write_text(json.dumps(diag_summary,ensure_ascii=False,indent=2)+'\n')
    gate_summary = []
    for branch, subset in gate[gate.accepted].groupby('branch'):
        gate_summary.append(dict(branch=branch, accepted=len(subset),
            only_one_strictly_profitable_day=int((subset.positive_days==1).sum()),
            two_or_more_tied_days=int((subset.ties>=2).sum()),
            over_90_percent_positive_gain_from_one_day=int((subset.largest_positive_share>.9).sum())))
    pd.DataFrame(gate_summary).to_csv(DEST/'accepted_gate_concentration.csv',index=False)
    case_dest=DEST/'case_evidence';case_dest.mkdir(exist_ok=True)
    for sid, week in [(35,43),(50,50),(42,36),(17,51),(5,14)]:
        case = weekly[(weekly.scenario_id==sid)&(weekly.week==week)].iloc[0]
        lines = [f'Scenario {sid:03d}, week {week:02d}',
                 f"Individual scenario-week profit gap (with minus without), CNY: {case['gap']:.6f}",
                 'This individual case is not a 50-trajectory mean. Selected after observing the results for diagnosis only.']
        for branch in BRANCHES:
            p=OUT/branch/f'{sid:03d}'/f'week_{week:02d}'
            lines += ['',branch, str(p), '\nAUTHOR REASONING',read(p/'agent_decision.json')['evidence_and_modification_summary'],
                      '\nPROPOSED SOURCE', (p/'proposal.py').read_text(),
                      '\nECONOMIC GATE',json.dumps(read(p/'economic_acceptance.json'),ensure_ascii=False,indent=2),
                      '\nACTUAL DEPLOYMENT']
            for row in read(p/'decisions.json'):
                lines.append(json.dumps(dict(date=row['date'],online_hours=row['decision']['online_hours'],
                    bids=row['decision']['c_E'],**{k:row['realized'][k] for k in FIELDS}),ensure_ascii=False))
            if branch==BRANCHES[0]:
                report=read(p/'attribution_report.json')
                lines += ['\nATTRIBUTION TOTALS', json.dumps(dict(fixed_reference=report['monetary_contributions_cny'],
                    current_policy_sensitivity=report['current_policy_diagnostics']['contributions_cny']),ensure_ascii=False)]
        (case_dest/f'scenario_{sid:03d}_week_{week:02d}.txt').write_text('\n'.join(lines)+'\n')
    metadata=dict(scope='Read-only offline numerical and code/record analysis',optimizer_calls=0,external_api_calls=0,
        policy_execution_calls=0,new_proposals=0,changed_existing_experiment_results=False,
        denominator='Every displayed whole-period mean contribution divides all 50 scenario totals by 50, including zeros outside the selected group.',
        caveats=['Ex post grouping and largest-loss case selection are descriptive, not new randomized causal tests.',
                 'Unexecuted rejected proposals have no future deployment results; missed gains cannot be inferred for them.',
                 'Author reasoning changed before week11; phase comparisons also change dates and inherited policy states.',
                 'Additional attribution information changes subsequent strategies and feedback. Same per-update proposal count does not imply same code complexity or identical trajectories.'])
    (DEST/'analysis_metadata.json').write_text(json.dumps(metadata,ensure_ascii=False,indent=2)+'\n')
    print(DEST, flush=True)


if __name__=='__main__':
    run()
