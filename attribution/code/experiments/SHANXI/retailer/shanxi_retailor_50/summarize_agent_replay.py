"""Paired scenario-level results for the completed manually authored replay."""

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

import json
Path = _workspace.WorkspacePath
import shutil
import numpy as np
import pandas as pd
from scipy.stats import t
from run_agent_replay import OUT,HERE,BRANCHES,folder,jwrite
from scenarios import DEFAULT_RUN

METHODS=('with_attribution','without_attribution','fixed','rolling_stochastic')
PAIRS=(('with_attribution','without_attribution'),('with_attribution','fixed'),('with_attribution','rolling_stochastic'),('without_attribution','fixed'),('without_attribution','rolling_stochastic'))


def stats(v):
    v=np.asarray(v,float);assert len(v)==50 and np.isfinite(v).all()
    mean=float(v.mean());se=float(v.std(ddof=1)/np.sqrt(50));half=float(t.ppf(.975,49)*se)
    return dict(n=50,mean_profit=mean,ci95_low=mean-half,ci95_high=mean+half,sample_sd=float(v.std(ddof=1)),standard_error=se,
        paired_two_sided_p_value=float(2*t.sf(abs(mean/se),49)) if se else (1. if abs(mean)<1e-9 else 0.))


def main():
    assert len(list(OUT.glob('*/*/week_*/completed.json')))==300
    frames=[];trace=[];decisions={}
    for sid in range(1,51):
        for branch in BRANCHES:
            for week in (1,2,3):
                dest=folder(branch,sid,week);df=_workspace.mapped_call(pd.read_csv, [0], dest/'realized_daily.csv');assert len(df)==7
                frames.append(df)
                a=json.loads((dest/'agent_decision.json').read_text());g=json.loads((dest/'economic_acceptance.json').read_text())
                trace.append(dict(scenario_id=sid,branch=branch,week=week,proposal_information_end=g['proposal_end'],
                    deployment_information_end=g['information_end'],title=a['title'],evidence=a['evidence_and_modification_summary'],
                    accepted=g['passed'],proposal_count=1,validation_gain_vs_fixed_cny=g['cumulative_gain_vs_fixed_cny'],
                    noninferior_validation_days=g['noninferior_days'],realized_week_profit_cny=float(df.profit.sum()),
                    intermediate_folder=str(dest.relative_to(OUT))))
                decisions[(sid,branch,week)]=json.loads((dest/'decisions.json').read_text())
        baseline=_workspace.mapped_call(pd.read_csv, [0], DEFAULT_RUN/f'results/formal/baselines_{sid:03d}.csv')
        baseline=baseline[baseline.date.between('2024-07-14','2024-08-03')].copy()
        assert len(baseline)==42 and set(baseline.method)=={'fixed','rolling_stochastic'}
        baseline['scenario_id']=sid;frames.append(baseline)
    daily=pd.concat(frames,ignore_index=True);assert len(daily)==4200
    assert not daily.duplicated(['scenario_id','method','date']).any()
    dates=sorted(daily.date.unique());assert len(dates)==21
    daily.to_csv(OUT/'comparison_daily.csv',index=False)
    pd.DataFrame(trace).to_csv(OUT/'agent_decision_index.csv',index=False)
    summary=[];paired=[];scenario_rows=[];primary=None
    for scope,ds in [('three_weeks',dates)]+[(f'week_{i+1}',dates[i*7:(i+1)*7]) for i in range(3)]:
        part=daily[daily.date.isin(ds)]
        assert (part.groupby(['scenario_id','method']).size()==len(ds)).all()
        wide=part.groupby(['scenario_id','method']).profit.sum().unstack().reindex(columns=METHODS)
        assert wide.shape==(50,4) and not wide.isna().any().any()
        scenario_rows.extend(dict(scope=scope,scenario_id=int(sid),**r.to_dict()) for sid,r in wide.iterrows())
        for method in METHODS:
            st=stats(wide[method]);st.pop('paired_two_sided_p_value')
            summary.append(dict(scope=scope,method=method,days=len(ds),**st))
        for left,right in PAIRS:
            delta=(wide[left]-wide[right]).to_numpy();st=stats(delta)
            row=dict(scope=scope,left=left,right=right,**st,wins=int((delta>.01).sum()),losses=int((delta<-.01).sum()),ties=int((abs(delta)<=.01).sum()))
            paired.append(row)
            if scope=='three_weeks' and right=='without_attribution':
                primary=row.copy();rng=np.random.default_rng(20261122)
                bootstrap=delta[rng.integers(0,50,(20000,50))].mean(axis=1)
                primary.update(bootstrap_95_low=float(np.quantile(bootstrap,.025)),bootstrap_95_high=float(np.quantile(bootstrap,.975)),bootstrap_replicates=20000,bootstrap_seed=20261122,
                    relative_mean_gain_percent=float(delta.mean()/wide[right].mean()*100))
    weekly=[]
    for sid in range(1,51):
        for week in (1,2,3):
            aa=[r for r in trace if r['scenario_id']==sid and r['week']==week]
            by={r['branch']:r for r in aa};a,b=(decisions[(sid,m,week)] for m in METHODS[:2])
            qdiff=abs(np.array([r['Q_bid'] for r in a])-np.array([r['Q_bid'] for r in b]))>1e-6
            pdiff=abs(np.array([r['P_bid'] for r in a])-np.array([r['P_bid'] for r in b]))>1e-6
            weekly.append(dict(scenario_id=sid,week=week,information_end=by['with_attribution']['deployment_information_end'],
                with_title=by['with_attribution']['title'],without_title=by['without_attribution']['title'],
                with_accepted=by['with_attribution']['accepted'],without_accepted=by['without_attribution']['accepted'],
                with_profit=by['with_attribution']['realized_week_profit_cny'],without_profit=by['without_attribution']['realized_week_profit_cny'],
                changed_quantity_hours=int(qdiff.sum()),changed_price_hours=int(pdiff.any(axis=2).sum()),
                changed_decision_days=int((qdiff.any(axis=1)|pdiff.any(axis=(1,2))).sum())))
    fairness=dict(weekly_pairs=150,total_authored_proposals=300,candidates_each_update=1,
        with_accepted_updates=sum(r['accepted'] for r in trace if r['branch']=='with_attribution'),
        without_accepted_updates=sum(r['accepted'] for r in trace if r['branch']=='without_attribution'),
        changed_quantity_hours=sum(r['changed_quantity_hours'] for r in weekly),
        changed_price_hours=sum(r['changed_price_hours'] for r in weekly),
        changed_decision_days=sum(r['changed_decision_days'] for r in weekly),external_api_calls=0)
    # Secondary p values are reported with Holm correction; requested CIs stay
    # ordinary 95% intervals. The primary attribution comparison was specified.
    secondary=[r for r in paired if r['scope']=='three_weeks' and r['right']!='without_attribution']
    order=sorted(range(4),key=lambda i:secondary[i]['paired_two_sided_p_value']);prev=0.
    for rank,i in enumerate(order):
        prev=max(prev,min(1.,(4-rank)*secondary[i]['paired_two_sided_p_value']));secondary[i]['holm_adjusted_p_value']=prev
    payload=dict(summary=summary,paired_comparisons=paired,primary_comparison=primary,scenarios=scenario_rows,
        weekly_comparison=weekly,fairness=fairness,t_critical_95_df49=float(t.ppf(.975,49)),
        confidence_interval_unit='50 complete synthetic forecast trajectories, paired across methods, conditional on same actual market history',
        profit_definition='negative original settlement cost, excludes constant retail revenue',
        limitations=['Same active Agent and previously inspected scenarios; exploratory, not blinded confirmatory experiment',
            'Equal one-proposal budget, not equal hidden tokens or reasoning seconds',
            'Attribution current-policy counterfactual uses only short proposal prefix, not exact attribution of deployed trade profit',
            'Shared numerical optimizer is reused; proposal calibration, uncertainty and price structure were manually edited per scene-week without automatic catalogue selection'])
    jwrite(OUT/'result_payload.json',payload);jwrite(OUT/'workbook_payload.json',payload)
    pd.DataFrame(summary).to_csv(OUT/'four_method_profit_summary.csv',index=False)
    pd.DataFrame(paired).to_csv(OUT/'paired_profit_comparisons.csv',index=False)
    pd.DataFrame(scenario_rows).to_csv(OUT/'four_method_profit_by_scenario.csv',index=False)
    jwrite(OUT/'weekly_comparison.json',weekly)
    for name in ('agent_replay_support.py','run_agent_replay.py','record_agent_proposals.py','check_agent_replay.py','summarize_agent_replay.py','audit_agent_replay.py'):
        if (HERE/name).exists():_workspace.mapped_call(shutil.copy2, [0, 1], HERE/name,OUT/'source_snapshot'/name)
    for path in HERE.glob('agent_authored_*.py'):_workspace.mapped_call(shutil.copy2, [0, 1], path,OUT/'source_snapshot'/path.name)
    print(json.dumps(dict(profit_summary=[r for r in summary if r['scope']=='three_weeks'],
        paired=[r for r in paired if r['scope']=='three_weeks'],primary=primary,fairness=fairness),ensure_ascii=False,indent=2))


if __name__=='__main__':main()
