"""Read-only diagnosis of saved Australian battery plans: no solver or API calls."""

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

ROOT=_workspace.WorkspacePath(_workspace.PROJECT_ROOT)
EXP=(ROOT / _workspace.resolve_path('code/attribution/results/ANEM/shared/australia_adaptive_v1'))
FIX=(ROOT / _workspace.resolve_path('code/attribution/results/ANEM/shared/australia_fixed_v1'))
OUT=(ROOT / _workspace.resolve_path('code/attribution/results/ANEM/storage/analysis/australia_battery_diagnosis_v1'))
BRANCHES=['without_attribution','with_attribution']

def read(p):return json.loads(p.read_text())
def write(name,value):
    (OUT/name).write_text(json.dumps(value,ensure_ascii=False,indent=2))

def tail_mean(loss,w,mass):
    rem=mass;val=0.
    for i in np.argsort(loss)[::-1]:
        take=min(rem,w[i]);val+=take*loss[i];rem-=take
        if rem<=1e-12:break
    return val/mass

def score_saved_plan(r,prices,fcas,d):
    net=np.array(r['P_d'])-r['P_c'];volume=np.array(r['P_d'])+r['P_c']
    expected=.5*.9762*np.dot(net,prices)+.5*np.sum(np.array(r['A'])*fcas)-10*volume.sum()
    sc=np.array(d['scenarios']);w=np.array(d['weights']);o=d['options'];mean=w@sc
    risk=o.get('risk_weight',0)*tail_mean(.5*.9762*((mean-sc)*net).sum(1),w,o.get('tail_mass',.25))
    extra=o.get('throughput_premium',0)*.5*volume.sum()
    return float(expected),float(risk),float(extra)

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    data=_workspace.mapped_call(pd.read_csv, [0], FIX/'comparison_daily.csv');data=data[data.asset=='battery'].copy()
    data['week']=(pd.to_datetime(data.date)-pd.Timestamp('2025-02-01')).dt.days//7+1
    fixed_by_date=data.set_index('date').fixed_profit_aud
    pd.DataFrame([dict(method=m,days=len(data),profit_aud=float(data[m].sum()))
                  for m in ['fixed_profit_aud','rolling_v2_profit_aud',*BRANCHES]]).to_csv(OUT/'annual_profits.csv',index=False)
    weekly=[];annual=[];states=[];acceptance=[]
    for branch in BRANCHES:
        comparator='fixed_profit_aud' if branch=='without_attribution' else 'rolling_v2_profit_aud'
        accepted={}
        for week in range(1,54):
            gate=read(EXP/'battery'/branch/f'week_{week:02d}'/'economic_acceptance.json')
            accepted[week]=gate['accepted'];g=data[data.week==week]
            weekly.append(dict(branch=branch,week=week,accepted=gate['accepted'],days=len(g),
                               validation_gain=gate['total_gain_aud'],validation_noninferior_days=gate['noninferior_days'],
                               vs_fixed=float((g[branch]-g.fixed_profit_aud).sum()),
                               vs_rolling=float((g[branch]-g.rolling_v2_profit_aud).sum())))
            if week==19:
                for row in gate['daily']:
                    fixed_profit=float(fixed_by_date.loc[row['date']])
                    acceptance.append(dict(branch=branch,**row,fixed_profit_aud=fixed_profit,
                                           gain_vs_fixed_aud=row['candidate_profit_aud']-fixed_profit))
        delta=data[branch]-data[comparator]
        annual.append(dict(branch=branch,comparator=comparator,total_difference=float(delta.sum()),
                           week_19_difference=float(delta[data.week==19].sum()),
                           other_weeks_difference=float(delta[data.week!=19].sum()),
                           june_11_12_difference=float(delta[data.date.isin(['2025-06-11','2025-06-12'])].sum())))
        for state in [False,True]:
            g=data[data.week.map(accepted)==state]
            states.append(dict(branch=branch,accepted=state,days=len(g),
                               vs_fixed=float((g[branch]-g.fixed_profit_aud).sum()),
                               vs_rolling=float((g[branch]-g.rolling_v2_profit_aud).sum())))
    pd.DataFrame(weekly).to_csv(OUT/'weekly_decomposition.csv',index=False)
    pd.DataFrame(annual).to_csv(OUT/'annual_decomposition.csv',index=False)
    pd.DataFrame(states).to_csv(OUT/'acceptance_state_decomposition.csv',index=False)
    pd.DataFrame(acceptance).to_csv(OUT/'week_19_validation.csv',index=False)
    daily=[];periods=[];rank=[];regimes=[]
    for date in pd.date_range('2025-06-03','2025-06-13').strftime('%Y-%m-%d'):
        stage='validation' if date<='2025-06-06' else 'deployment'
        p=EXP/'battery/with_attribution/week_19'/stage/date
        with _workspace.mapped_call(np.load, [0], p/'inputs.npz') as z:
            f=z['forecast'];actual=z['actual'];hf=z['history_forecasts'];ha=z['history_actuals'][:,:,0]
        regimes.append(dict(date=date,stage=stage,raw_forecast_max=float(f.max()),actual_max=float(actual[:,0].max()),
                            actual_above_1000=int((actual[:,0]>1000).sum()),forecast_above_1000=int((f>1000).sum())))
        if date not in ['2025-06-11','2025-06-12']:continue
        base=EXP/'baseline/battery'/date;base_result=read(base/'result.json');base_cash=read(base/'settlement.json')
        base_d=read(base/'distribution.json');original_prices=np.array(base_d['weights'])@np.array(base_d['scenarios'])
        assert read(base/'selection.json')['selected_alpha']==0
        fixed_cash=read(FIX/'battery'/date/'settlement.json')
        assert abs(base_cash['profit_aud']-fixed_cash['profit_aud'])<1e-8
        methods={'fixed':FIX/'battery'/date,'rolling':base,
                 **{b:EXP/'battery'/b/'week_19/deployment'/date for b in BRANCHES}}
        for method,p in methods.items():
            r=read(p/'result.json');d=read(p/'distribution.json');cash=read(p/'settlement.json');c=cash['components'];bc=base_cash['components']
            center=np.array(d['weights'])@np.array(d['scenarios']);net=np.array(r['P_d'])-r['P_c']
            daily.append(dict(date=date,method=method,profit=cash['profit_aud'],
                              energy=c['energy_revenue_aud'],fcas=c['fcas_revenue_aud'],cost=c['degradation_cost_aud'],
                              energy_difference=c['energy_revenue_aud']-bc['energy_revenue_aud'],
                              fcas_difference=c['fcas_revenue_aud']-bc['fcas_revenue_aud'],
                              cost_saving=bc['degradation_cost_aud']-c['degradation_cost_aud'],
                              profit_difference=cash['profit_aud']-base_cash['profit_aud'],
                              planning_penalty=r.get('planning_penalty_aud',0),effective_peak=float(center.max())))
            for t in range(48):
                periods.append(dict(date=date,method=method,period_zero_based=t,
                                    forecast=f[t],actual=actual[t,0],historical_q95=np.quantile(ha[:,t],.95),effective=center[t],
                                    discharge_mw=r['P_d'][t],charge_mw=r['P_c'][t],
                                    soc_before_mwh=25 if t==0 else r['E'][t-1],soc_after_mwh=r['E'][t],
                                    energy_cash=.5*.9762*net[t]*actual[t,0],fcas_cash=.5*np.dot(r['A'][t],actual[t,1:])))
            if method not in BRANCHES:continue
            raw_base=score_saved_plan(base_result,original_prices,actual[:,1:],d)[0]
            raw_own=score_saved_plan(r,original_prices,actual[:,1:],d)[0]
            current_base=score_saved_plan(base_result,center,actual[:,1:],d)
            current_own=score_saved_plan(r,center,actual[:,1:],d)
            assert abs(sum(current_own[1:])-r['planning_penalty_aud'])<1e-6
            rank.append(dict(date=date,branch=method,raw_preference_baseline_minus_adaptive=raw_base-raw_own,
                             calibrated_preference_adaptive_minus_baseline_no_risk=current_own[0]-current_base[0],
                             risk_penalty=current_own[1],extra_cycle_penalty=current_own[2],
                             penalty_difference_adaptive_minus_baseline=sum(current_own[1:])-sum(current_base[1:]),
                             calibrated_preference_with_risk=current_own[0]-sum(current_own[1:])-current_base[0]+sum(current_base[1:])))
    pd.DataFrame(daily).to_csv(OUT/'critical_day_cash.csv',index=False)
    pd.DataFrame(periods).to_csv(OUT/'critical_half_hour_trades.csv',index=False)
    pd.DataFrame(rank).to_csv(OUT/'saved_plan_objective_comparison.csv',index=False)
    pd.DataFrame(regimes).to_csv(OUT/'validation_deployment_price_regimes.csv',index=False)
    attribution=read(EXP/'battery/with_attribution/week_19/attribution_report.json')
    write('week_19_attribution_summary.json',dict(information_end=attribution['information_end'],contributions=attribution['contributions']))
    write('analysis_scope.json',dict(solver_calls=0,external_api_calls=0,strategies_changed=0,
        inputs='Existing completed experiment records only.',
        calculations='Cash/date/week sums and arithmetic valuation of existing saved plans. No new dispatch, candidate, scenario or counterfactual solve.',
        interpretation='Saved-plan preference reversal is descriptive evidence, not a reoptimized ablation of individual policy components.'))
    print(pd.DataFrame(annual).to_string(index=False))
    print('Saved read-only analysis:',OUT)

if __name__=='__main__':main()
