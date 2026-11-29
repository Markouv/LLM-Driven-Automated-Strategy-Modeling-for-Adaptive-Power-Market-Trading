"""Chronological fire experiment; strategies are submitted by conversation Agents.

No external API client, automatic strategy catalogue or economic re-proposals.
The common model is the sole owner of physical feasibility and actual settlement.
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
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from itertools import combinations
from math import factorial
Path = _workspace.WorkspacePath
from datetime import datetime
from zoneinfo import ZoneInfo
import shutil
import time
import traceback
import numpy as np
import pandas as pd

from io_utils import ROOT,BASE,DATA,OUT,BRANCHES,COMPONENTS,require,read_json,write_json,folder,indices
from policy_support import FIXED_SOURCE,evaluate_source,normalize,safe_ratio

HERE=Path(__file__).resolve().parent

@lru_cache(maxsize=51)
def data(sid):
    with _workspace.mapped_call(np.load, [0], DATA/'truth.npz',allow_pickle=False) as z:actual=z['actual'];dates=z['dates'].astype(str)
    with _workspace.mapped_call(np.load, [0], DATA/'formal'/f'formal_{sid:03d}.npz',allow_pickle=False) as z:forecast=z['forecast']
    require(forecast.shape==actual.shape==(368,24,3),'Full unchanged forecast/truth coverage')
    return forecast,actual,dates

def initial_protocol():
    return dict(schema='shanxi_fire_seven_day_v1',scenario_count=50,window_days=7,proposal_history_days=3,
        validation_history_days=4,deployment_calibration_days=7,diagnostic_calibration_days=[0,1,2],
        validation_calibration_days=[3,4,5,6],scored_dates=['2024-07-14','2025-07-09'],scored_days=361,
        scored_weeks=52,final_week_days=4,candidates_per_update=1,update_every_days=7,
        acceptance='four-day gain versus fixed >0.01 CNY and at least three daily gains >=-0.01 CNY',
        fallback='original common-model point-forecast fixed policy',inheritance='previous actually deployed own policy',
        author_information='first three design days; own previous source/proposal and acceptance flag known before design starts',
        with_extra_information='same-date fixed-reference monetary counterfactual attribution and prior-policy input sensitivities',
        without_information='forecast errors, realized profit, seven revenue/cost terms; no counterfactual or sensitivity report',
        author_permissions='arbitrary case-specific numerical calibration, joint outcome construction and weights, supported objective risk; identical common decision/clearing constraints',
        author_configuration='fresh isolated context for each branch-week; inherited parent model/reasoning defaults without override; 50 separately reasoned proposals per author',
        first_stage='shared submitted offer curve, commitment and frequency participation across internal outcomes',
        physical_convention='independent 24h days; initial online72h and200MW; complete within-day obligations; no cross-day state',
        real_time_delivery_convention='original exogenous Q times commitment proxy; DA schedule alone is tested against the original start/stop ramp constraints, not a full physical RT dispatch simulation',
        user_confirmed_reserve_convention='up/down reserve fixed0 for all five methods; fixed frequency participation income proxy',
        external_api_calls=0,profit_based_reproposal=False,technical_repairs_only=True,
        solver_retry=dict(time_limits_seconds=[120,600,1800],retry_only='Gurobi TIME_LIMIT status9',
            unchanged='policy, internal outcomes, weights, risk objective, constraints, seed and one solver thread',
            relative_gap=0,absolute_gap_cny=.01,after_final_failure='stop and retain technical failure; no economic rejection or new proposal'),
        outcome_direction='attribution benefit is a hypothesis; no rank-based adjustment',
        groundtruth='one shared true-input path; common feasible physical model and actual clearing/settlement',
        source_scenarios=str(DATA),source_legacy=str((ROOT / _workspace.resolve_path('code/attribution/code/strategies/SHANXI/thermal'))),
        old_results_preserved=True)

def initialize():
    from model import protocol
    OUT.mkdir(parents=True,exist_ok=True)
    write_json(OUT/'protocol.json',initial_protocol(),frozen=True)
    write_json(OUT/'common_model_protocol.json',protocol(),frozen=True)
    target=OUT/'initial_strategy.py'
    if target.exists():require(target.read_text()==FIXED_SOURCE,'Initial strategy differs')
    else:target.write_text(FIXED_SOURCE)
    snapshot=OUT/'source_snapshot';snapshot.mkdir(exist_ok=True)
    for name in ('model.py','runner.py','policy_support.py','record_proposals.py','io_utils.py','scenarios.py',
                 'controller.py','progress.py','AUTHOR_PROTOCOL.txt','audit.py','summarize.py',
                 'audit_environment_independent.py','audit_flat_dominance.py','audit_clearing_boundary.py',
                 'audit_risk_bounds_independent.py','validate_model_reduction.py','author_view.py',
                 'risk_bounds.py','replay.py','manage_authors.py','prepare_branch.py'):
        path=HERE/name
        if path.exists() and not (snapshot/name).exists():_workspace.mapped_call(shutil.copy2, [0, 1], path,snapshot/name)

def model_optimize(spec,time_limit=120):
    from model import optimize
    options={k:spec[k] for k in ('risk_aversion','risk_alpha') if k in spec}
    options['time_limit']=time_limit
    return optimize(spec['outcomes'],spec['weights'],options=options)

def model_settle(decision,actual):
    from model import settle
    result=settle(decision,actual)
    require(all(k in result for k in COMPONENTS),'Seven actual revenue/cost fields required')
    if 'profit' not in result:result['profit']=result['total_profit']
    value=sum(result[k] for k in COMPONENTS[:4])-sum(result[k] for k in COMPONENTS[4:])
    require(abs(value-result['profit'])<1e-4,'Actual settlement accounting mismatch')
    return result

def solve_saved(spec,actual,dest,stem):
    dest=Path(dest);dest.mkdir(parents=True,exist_ok=True)
    completed=dest/(stem+'.json')
    if completed.exists():return read_json(completed)
    started_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat()
    start=time.monotonic()
    _workspace.mapped_call(np.savez_compressed, [0], dest/(stem+'_inputs.npz'),outcomes=spec['outcomes'],weights=spec['weights'],actual=actual)
    attempts=[]
    for attempt,limit in enumerate((120,600,1800),start=1):
        attempt_start=time.monotonic()
        try:
            decision=model_optimize(spec,time_limit=limit);realized=model_settle(decision,actual)
            attempts.append(dict(attempt=attempt,time_limit_seconds=limit,completed=True,
                elapsed_seconds=time.monotonic()-attempt_start))
            break
        except Exception as exc:
            failures=dest/'technical_failures';failures.mkdir(exist_ok=True)
            stamp=datetime.now(ZoneInfo('Asia/Hong_Kong')).strftime('%Y%m%dT%H%M%S%f')
            details=dict(started_at=started_at,attempt=attempt,time_limit_seconds=limit,
                error_type=type(exc).__name__,error=str(exc),traceback=traceback.format_exc(),
                elapsed_seconds=time.monotonic()-attempt_start,proposal_unchanged=True)
            write_json(failures/(stem+'_'+stamp+'.json'),details,frozen=True)
            attempts.append({k:v for k,v in details.items() if k!='traceback'})
            if attempt==3 or not isinstance(exc,RuntimeError) or 'status=9' not in str(exc):raise
    row=dict(decision=decision,realized=realized,elapsed_seconds=time.monotonic()-start,
        started_at=started_at,
        solver_attempts=attempts,
        completed_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(),
        internal_count=len(spec['outcomes']),projection_counts=spec.get('projection_counts',[0,0,0]),
        risk_options={k:spec[k] for k in ('risk_aversion','risk_alpha') if k in spec},executed_solver='Gurobi')
    write_json(completed,row,frozen=True)
    return row

def point_record(sid,day):
    f,a,dates=data(sid)
    return solve_saved(normalize(f[day][None]),a[day],OUT/'baselines'/'fixed'/f'{sid:03d}',str(dates[day]))

def groundtruth_record(day):
    _,a,dates=data(1)
    return solve_saved(normalize(a[day][None]),a[day],OUT/'baselines'/'groundtruth',str(dates[day]))

def baseline_one(sid):
    f,a,dates=data(sid)
    for day in range(368):
        point_record(sid,day)
        if day>=7:
            x=f[day][None]+a[day-7:day]-f[day-7:day]
            solve_saved(normalize(x),a[day],OUT/'baselines'/'rolling_stochastic'/f'{sid:03d}',str(dates[day]))
    write_json(OUT/'baselines'/f'scenario_{sid:03d}_completed.json',dict(scenario_id=sid,fixed_days=368,rolling_days=361),frozen=True)
    return sid

def ordinary_feedback(hf,ha,dates):
    error=ha-hf;ratio=safe_ratio(ha[:,:,0],hf[:,:,0]);names=('Q','DA','RT')
    fields={name:dict(actual_minus_forecast_mean=float(error[:,:,j].mean()),mae=float(np.abs(error[:,:,j]).mean()),
        rmse=float(np.sqrt((error[:,:,j]**2).mean())),standard_deviation=float(error[:,:,j].std(ddof=1))) for j,name in enumerate(names)}
    return dict(dates=dates,forecast_error_statistics=fields,error_sign='actual minus forecast',
        actual_minus_forecast_daily_means=error.mean(1),load_ratio_daily_means=ratio.mean(1),
        load_ratio_std=float(ratio.std(ddof=1)),residual_6hour_block_means=error.reshape(3,4,6,3).mean((0,2)),
        mean_actual=ha.mean((0,1)),mean_forecast=hf.mean((0,1)))

def shapley(values):
    answer=np.zeros(3)
    for j in range(3):
        others=[k for k in range(3) if k!=j]
        for n in range(3):
            for subset in combinations(others,n):
                mask=sum(1<<k for k in subset)
                answer[j]+=factorial(n)*factorial(2-n)/6*(values[mask|(1<<j)]-values[mask])
    require(abs(answer.sum()-(values[7]-values[0]))<1e-3,'Counterfactual decomposition identity')
    return answer

def attribution(sid,week,previous_source,dest):
    f,a,dates=data(sid);start,_=indices(week);window=start-7
    rows=[];current_rows=[]
    for day in range(window,window+3):
        values={};components={};current_values={}
        for mask in range(8):
            current=f[day].copy()
            for j in range(3):
                if mask&(1<<j):current[:,j]=a[day,:,j]
            if mask==0:record=point_record(sid,day)
            elif mask==7:record=groundtruth_record(day)
            else:record=solve_saved(normalize(current[None]),a[day],OUT/'reference_counterfactuals'/f'{sid:03d}',f'{dates[day]}_mask{mask}')
            values[mask]=record['realized']['profit'];components[mask]=record['realized']
            if previous_source==FIXED_SOURCE:current_values[mask]=values[mask]
            else:
                spec=evaluate_source(previous_source,current,f[window:day],a[window:day])
                c=solve_saved(spec,a[day],dest/'current_policy_diagnostics',f'{dates[day]}_mask{mask}')
                current_values[mask]=c['realized']['profit']
        phi=shapley(values);by_component={k:shapley({m:components[m][k]*(1 if k in COMPONENTS[:4] else -1) for m in range(8)}) for k in COMPONENTS}
        rows.append(dict(date=str(dates[day]),monetary_contributions_cny=dict(zip(('Q','DA','RT'),phi)),
            contribution_by_component_cny={k:dict(zip(('Q','DA','RT'),v)) for k,v in by_component.items()},
            factual_profit_cny=values[0],groundtruth_profit_cny=values[7],regret_cny=values[7]-values[0],coalition_profits_cny=values))
        current_rows.append(dict(date=str(dates[day]),calibration_days=day-window,contributions_cny=shapley(current_values),
            coalition_profits_cny=current_values,interpretation='Input sensitivity holding prior historical calibration fixed; not attainable oracle gain'))
    return dict(metric_version='actual_settlement_monetary_counterfactual_v1',historical_days=3,information_end=str(dates[start-5]),
        daily=rows,monetary_contributions_cny={k:sum(r['monetary_contributions_cny'][k] for r in rows) for k in ('Q','DA','RT')},
        current_policy_diagnostics=dict(daily=current_rows,contributions_cny=np.array([r['contributions_cny'] for r in current_rows]).sum(0)))

def prepare_one(task):
    branch,week,sid=task;dest=folder(branch,sid,week)
    if (dest/'authoring_ready.json').exists():return sid
    dest.mkdir(parents=True,exist_ok=True);f,a,dates=data(sid);start,_=indices(week);window=start-7
    if week==1:
        previous=proposal=FIXED_SOURCE;accepted=False
        feedback=[dict(date=str(dates[d]),**{k:point_record(sid,d)['realized'][k] for k in ('profit',*COMPONENTS)}) for d in range(window,window+3)]
    else:
        p=folder(branch,sid,week-1);require((p/'completed.json').exists(),'Previous deployment required')
        previous=(p/'accepted_strategy.py').read_text();proposal=(p/'proposal.py').read_text();accepted=read_json(p/'completed.json')['accepted']
        frame=_workspace.mapped_call(pd.read_csv, [0], p/'realized_daily.csv').set_index('date')
        feedback=[dict(date=str(dates[d]),**{k:float(frame.loc[str(dates[d]),k]) for k in ('profit',*COMPONENTS)}) for d in range(window,window+3)]
    (dest/'previous_strategy.py').write_text(previous);(dest/'previous_proposal.py').write_text(proposal)
    hf,ha,hd=f[window:window+3],a[window:window+3],dates[window:window+3]
    _workspace.mapped_call(np.savez_compressed, [0], dest/'proposal_inputs.npz',forecast=hf,actual=ha,dates=hd)
    packet=dict(scenario_id=sid,week=week,branch=branch,proposal_information_end=str(hd[-1]),history_days=3,
        ordinary_forecast_feedback=ordinary_feedback(hf,ha,hd),realized_trading_feedback=feedback,
        previous_strategy='previous_strategy.py',previous_proposal='previous_proposal.py',previous_accepted=accepted,
        proposal_budget=1,external_api_calls=0)
    if branch=='with_attribution':
        write_json(dest/'attribution_report.json',attribution(sid,week,previous,dest),frozen=True)
        packet['additional_attribution_report']='attribution_report.json'
    write_json(dest/'agent_input.json',packet,frozen=True)
    write_json(dest/'authoring_ready.json',dict(ready=True,branch=branch,scenario_id=sid,week=week,information_end=str(hd[-1])),frozen=True)
    return sid

def evaluate_one(task):
    branch,week,sid=task;dest=folder(branch,sid,week)
    if (dest/'completed.json').exists():return sid
    f,a,dates=data(sid);start,end=indices(week);source=(dest/'proposal.py').read_text();validation=[]
    for day in range(start-4,start):
        spec=evaluate_source(source,f[day],f[start-7:day],a[start-7:day])
        row=solve_saved(spec,a[day],dest/'solver_records',f'validation_{dates[day]}')
        fixed=point_record(sid,day)['realized']['profit'];profit=row['realized']['profit']
        validation.append(dict(date=str(dates[day]),history_start=str(dates[start-7]),history_end=str(dates[day-1]),
            history_days=day-(start-7),candidate_profit=profit,fixed_profit=fixed,gain_vs_fixed=profit-fixed))
    gains=np.array([r['gain_vs_fixed'] for r in validation]);passed=bool(gains.sum()>.01 and (gains>=-.01).sum()>=3)
    write_json(dest/'economic_acceptance.json',dict(passed=passed,cumulative_gain_vs_fixed_cny=float(gains.sum()),noninferior_days=int((gains>=-.01).sum()),
        validation_days=4,information_end=str(dates[start-1]),proposal_end=str(dates[start-5]),candidate_count=1,daily=validation),frozen=True)
    pd.DataFrame(validation).to_csv(dest/'validation_daily.csv',index=False)
    accepted=source if passed else FIXED_SOURCE;(dest/'accepted_strategy.py').write_text(accepted)
    rows=[];decisions=[];calibration=[]
    for day in range(start,end):
        spec=evaluate_source(accepted,f[day],f[day-7:day],a[day-7:day])
        row=solve_saved(spec,a[day],dest/'solver_records',f'deployment_{dates[day]}')
        realized=row['realized']
        rows.append(dict(scenario_id=sid,method=branch,week=week,date=str(dates[day]),**{k:realized[k] for k in ('profit',*COMPONENTS)}))
        decisions.append(dict(date=str(dates[day]),decision=row['decision'],realized=realized))
        calibration.append(dict(date=str(dates[day]),history_start=str(dates[day-7]),history_end=str(dates[day-1]),history_days=7,
            internal_count=len(spec['outcomes']),projection_counts=spec['projection_counts']))
    pd.DataFrame(rows).to_csv(dest/'realized_daily.csv',index=False)
    write_json(dest/'decisions.json',decisions,frozen=True);write_json(dest/'calibration.json',calibration,frozen=True)
    write_json(dest/'completed.json',dict(branch=branch,scenario_id=sid,week=week,accepted=passed,candidate_count=1,
        deployment_days=end-start,executed_solver='Gurobi',external_api_calls=0),frozen=True)
    return sid

def pool_run(function,tasks,workers):
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for result in pool.map(function,tasks):pass

def prepare(week,workers):
    pool_run(prepare_one,[(b,week,s) for b in BRANCHES for s in range(1,51)],workers)

def evaluate(week,workers):
    proposals=[]
    for branch in BRANCHES:
        for sid in range(1,51):
            p=folder(branch,sid,week);require((p/'proposal.py').exists() and (p/'agent_decision.json').exists(),'All100 proposals frozen before validation')
            proposals.append(dict(branch=branch,scenario_id=sid,recorded_at=read_json(p/'agent_decision.json')['recorded_at']))
    barrier=OUT/'proposal_barriers'/f'week_{week:02d}.json'
    if not barrier.exists():write_json(barrier,dict(week=week,proposals=100,all_frozen_before_validation=True,
        recorded_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(),proposal_records=proposals),frozen=True)
    else:require(read_json(barrier)['proposal_records']==proposals,'Frozen proposal barrier differs')
    pool_run(evaluate_one,[(b,week,s) for b in BRANCHES for s in range(1,51)],workers)
    write_json(OUT/'progress.json',dict(last_completed_week=week,completed_updates=week*100,external_api_calls=0))

def main():
    p=argparse.ArgumentParser();p.add_argument('action',choices=['init','baselines','groundtruth','prepare','evaluate']);p.add_argument('--week',type=int);p.add_argument('--workers',type=int,default=4);args=p.parse_args()
    if args.action=='init':initialize()
    elif args.action=='baselines':pool_run(baseline_one,range(1,51),args.workers)
    elif args.action=='groundtruth':pool_run(groundtruth_record,range(368),args.workers)
    elif args.action=='prepare':prepare(args.week,args.workers)
    elif args.action=='evaluate':evaluate(args.week,args.workers)

if __name__=='__main__':main()
