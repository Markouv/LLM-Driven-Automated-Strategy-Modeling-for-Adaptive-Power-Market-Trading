"""Six-day proposal generator design + eight-day gate, preserving the original window-prefix calibration.

Authoring is external to this program: an external API supplies one explicit
policy per case. No model API and no automatic candidate catalogue is used.
The old seven-day experiment is never modified or used to select new policies.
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
from datetime import datetime
from functools import lru_cache
from itertools import combinations
from math import factorial
Path = _workspace.WorkspacePath
import shutil
import time
from zoneinfo import ZoneInfo
import numpy as np
import pandas as pd

from scenarios import DEFAULT_RUN
from audit_full_policy_replay import read_json, write_json, require, close, settlement_components
from run_gurobi_policy_replay import load_policy, execute
from full_replay_support import safe_ratio
from economic_revision import monetary_attribution, COSTS
from without_attribution_revision import general_forecast_feedback
from trading import parameters, settle

HERE = Path(__file__).resolve().parent
OUT = DEFAULT_RUN/'agent_fourteen_day_v1'
import os as _run_environment
if _run_environment.environ.get('APEN_EXPERIMENT_OUTPUT'):
    OUT = Path(_run_environment.environ['APEN_EXPERIMENT_OUTPUT']).resolve()
OLD = DEFAULT_RUN/'agent_full_period_v4'
BRANCHES = ('without_attribution', 'with_attribution')
FIXED_CODE = 'from full_replay_support import fixed\n\ndef solve_strategy(params):\n    return fixed(params)\n'
START_INDEX = 14
WEEKS = 51


def folder(branch, sid, week):
    return OUT/branch/f'{sid:03d}'/f'week_{week:02d}'


def indices(week):
    require(1 <= week <= WEEKS, 'Week must be 1..51')
    start = START_INDEX+7*(week-1)
    return start, min(start+7, 368)


@lru_cache(None)
def data(sid):
    with _workspace.mapped_call(np.load, [0], DEFAULT_RUN/'truth.npz', allow_pickle=False) as z:
        actual, dates = z['actual'], z['dates'].astype(str)
    with _workspace.mapped_call(np.load, [0], DEFAULT_RUN/f'scenarios/formal/formal_{sid:03d}.npz', allow_pickle=False) as z:
        forecast = z['forecast']
    require(forecast.shape == actual.shape == (368,24,3), 'Full unchanged data coverage')
    return forecast, actual, dates


@lru_cache(None)
def baseline(sid):
    return _workspace.mapped_call(pd.read_csv, [0], DEFAULT_RUN/f'results/formal/baselines_{sid:03d}.csv').set_index(['method','date'])


def initialize():
    OUT.mkdir(parents=True, exist_ok=True)
    protocol = dict(schema='fourteen_day_agent_v1', scenario_count=50, total_backtest_days=14,
        proposal_history_days=6, validation_history_days=8, calibration_days=7,
        diagnostic_calibration_days=list(range(6)), validation_calibration_days=list(range(6,14)),
        update_every_days=7, candidates_per_update=1, scored_days=354, scored_weeks=51,
        scored_dates=['2024-07-21','2025-07-09'], final_week_days=4, start_index=14,
        initial_policy='original fixed strategy for every case; fourteen-day fixed-policy warmup',
        source_scenarios='unchanged 50 formal trajectories and existing truth.npz',
        acceptance='eight-day gain versus fixed >0.01 CNY and at least six days >= fixed minus 0.01 CNY',
        acceptance_total_gain_threshold_cny=.01,
        acceptance_daily_noninferiority_tolerance_cny=.01, acceptance_noninferior_days=6,
        gate_fraction_note='Same 75% noninferiority fraction, six of eight; cumulative 0.01 CNY is numerical tolerance, not mean threshold.',
        fallback='original fixed strategy, not prior adaptive policy',
        permissions='Both branches may revise calibration, joint internal outcomes/weights, internal modeling and two bid prices within unchanged external bounds.',
        without_information='six design days of forecast/actual errors, own realized profit and cost terms, own policy/proposal state known by the design cutoff',
        with_extra_information='same six days fixed-reference monetary attribution and as-of-cutoff-policy counterfactual diagnostics',
        calibration_boundary='Diagnostic and validation replay use only earlier days inside the current fourteen-day window (0..5 and 6..13); deployment uses preceding seven settled days.',
        author_calibration_access='The six-day design packet includes the entire eligible diagnostic prefix; validation/future arrays are forbidden.',
        author_context='Fresh branch-week context; fifty contemporaneous cases per context; inherits accepted strategy and proposal from week w-2, fixed in weeks 1 and 2.',
        inheritance_lag_weeks=2,
        overlap_boundary='Adjacent eight-day gates overlap one day; never expose week w-1 proposal, acceptance bit or deployed strategy to week w author.',
        budget_interpretation='One submitted proposal; no equality claim about hidden reasoning tokens.',
        proposal_barrier='All 100 branch/scenario proposals fixed before any validation/deployment in each week',
        policy_generation='External API; one explicit policy per case; no fixed candidate menu',
        technical_repairs_only=True, profit_based_reproposal=False,
        baseline_source='Read-only archived fixed and seven-day rolling stochastic Gurobi results, independently re-settled/audited; missing warmup fixed days computed separately.',
        fixed_attribution_backend='Unchanged analytical enumeration of the fixed-price reference; independent Shapley arithmetic.',
        old_reference=str(OLD), historical_comparison='Old seven-day results restricted to identical dates; descriptive, not a controlled window-only causal effect.',
        historical_comparison_confounders=['different warmup and inherited adaptive state','as-of-cutoff two-week strategy inheritance','different proposal generator authoring paths and contexts','window-prefix calibration histories increase together with the window','longer gate duration'],
        settlement='Negative unchanged five-component original settlement, excluding constant retail revenue',
        optimizer='Gurobi for trading, gate and as-of-policy diagnostics; enumeration only a post-solve reference', external_api_calls_scope='controller operations; proposal generation is recorded per case',external_api_calls=0,
        earlier_results_preserved=True, outcome_direction_prespecified=False)
    if (OUT/'protocol.json').exists():
        require(read_json(OUT/'protocol.json') == protocol, 'Existing protocol differs')
    else: write_json(OUT/'protocol.json',protocol)
    initial=OUT/'initial_strategy.py'
    if initial.exists(): require(initial.read_text()==FIXED_CODE, 'Initial strategy differs')
    else: initial.write_text(FIXED_CODE)
    snapshot=OUT/'source_snapshot'; snapshot.mkdir(exist_ok=True)
    for name in ('run_fourteen_day_policy_experiment.py','record_fourteen_day_proposals.py',
                 'full_replay_support.py','gurobi_policy_replay_support.py','policy_replay_support.py',
                 'run_gurobi_policy_replay.py','trading.py','economic_revision.py','without_attribution_revision.py','scenarios.py'):
        target=snapshot/name
        if not target.exists():_workspace.mapped_call(shutil.copy2, [0, 1], HERE/name,target)


def warmup_one(sid):
    dest=OUT/'warmup_fixed'/f'{sid:03d}'
    if (dest/'completed.json').exists():return sid
    dest.mkdir(parents=True,exist_ok=True)
    f,a,dates=data(sid);solver=load_policy(OUT/'initial_strategy.py')
    rows=[];decisions=[];comparisons=[];error=0.
    for day in range(14):
        date=str(dates[day]);result,ref,cmp=execute(solver,parameters(f[day]),dest,'warmup',date)
        actual=settle(result,a[day]);cmp['profit_difference_cny']=actual['profit']-settle(ref,a[day])['profit']
        values=settlement_components(result['Q_bid'],result['Q_bid_segment'],result['P_bid'],a[day])
        for key,value in values.items():error=max(error,close(actual[key],value,'Independent warmup '+key))
        if day>=7:close(actual['profit'],baseline(sid).loc[('fixed',date),'profit'],'Archived fixed warmup')
        rows.append(dict(scenario_id=sid,method='fixed',date=date,**actual))
        decisions.append(dict(date=date,**{k:result[k] for k in ('Q_bid','Q_bid_segment','P_bid')}));comparisons.append(cmp)
    pd.DataFrame(rows).to_csv(dest/'daily.csv',index=False)
    pd.DataFrame(comparisons).to_csv(dest/'solver_comparison.csv',index=False)
    write_json(dest/'decisions.json',decisions)
    _workspace.mapped_call(np.savez_compressed, [0], dest/'inputs.npz',forecast=f[:14],actual=a[:14],dates=dates[:14])
    write_json(dest/'completed.json',dict(scenario_id=sid,days=14,deployment_days=14,solver='Gurobi',executed_solver='Gurobi',external_api_calls=0,independent_settlement_max_error_cny=error))
    return sid


def warmup(workers=4):
    with ProcessPoolExecutor(max_workers=workers) as pool:list(pool.map(warmup_one,range(1,51)))


@lru_cache(None)
def warmup_feedback(sid):
    return _workspace.mapped_call(pd.read_csv, [0], OUT/'warmup_fixed'/f'{sid:03d}'/'daily.csv').set_index('date')


def fixed_profit(sid,date):
    if date<'2024-07-21':return float(warmup_feedback(sid).loc[date,'profit'])
    return float(baseline(sid).loc[('fixed',date),'profit'])


def current_diagnostic(solver, forecast, actual, dates, window_start, dest):
    records=dest/'diagnostic_solver_records';records.mkdir(exist_ok=True)
    comparison=[];rows=[]
    for day in range(window_start,window_start+6):
        date=str(dates[day]);values={};decisions={}
        for mask in range(8):
            current=forecast[day].copy()
            for j in range(3):
                if mask & (1<<j):current[:,j]=actual[day,:,j]
            p=parameters(current,forecast[window_start:day],actual[window_start:day],upper=1.2*forecast[day,:,0])
            result,ref,cmp=execute(solver,p,records,f'mask_{mask}',date)
            values[mask]=settle(result,actual[day])['profit'];decisions[mask]=result
            cmp['profit_difference_cny']=values[mask]-settle(ref,actual[day])['profit'];comparison.append(cmp)
        phi=np.zeros(3)
        for j in range(3):
            others=[k for k in range(3) if k!=j]
            for size in range(3):
                for subset in combinations(others,size):
                    mask=sum(1<<k for k in subset);weight=factorial(size)*factorial(2-size)/6
                    phi[j]+=weight*(values[mask|(1<<j)]-values[mask])
        close(phi.sum(),values[7]-values[0],'Current diagnostic additivity')
        r=decisions[0];q,price=r['Q_bid'],r['P_bid'];cleared=((price>=actual[day,:,1,None])*q[:,None]/2).sum(1)
        rows.append(dict(date=date,contributions_cny=phi,all_inputs_corrected_minus_factual_cny=values[7]-values[0],
            calibration_days=day-window_start,calibration_start=str(dates[window_start]) if day>window_start else None,
            calibration_end=str(dates[day-1]) if day>window_start else None,
            current_policy_reference='Input counterfactual under policy known by design cutoff, calibrated only with preceding days inside this window; not actual historical regret or an attainable optimum.',
            factual_replay_profit_cny=values[0],coalition_profits_cny={str(k):v for k,v in values.items()},
            total_quantity_to_actual_load=float(q.sum()/actual[day,:,0].sum()),
            deficit_hours=int((q<.30*actual[day,:,0]-1e-6).sum()),excess_hours=int((q>1.08*actual[day,:,0]+1e-6).sum()),
            positive_curve_hours=int((cleared>.55*actual[day,:,0]+1e-6).sum()),
            price_below_cap_hours=int((price<2000-1e-6).any(1).sum())))
    pd.DataFrame(comparison).to_csv(records/'solver_comparison.csv',index=False)
    return dict(contributions_cny=np.array([r['contributions_cny'] for r in rows]).sum(0),daily=rows)


def prepare_one(task):
    branch,week,sid=task;dest=folder(branch,sid,week)
    if (dest/'authoring_ready.json').exists():return sid
    dest.mkdir(parents=True,exist_ok=True)
    f,a,dates=data(sid);start,end=indices(week);window_start=start-14;design_end=start-8
    prior_week=max(0,week-2)
    if prior_week==0:
        previous_source=prior_proposal=FIXED_CODE
        history=warmup_feedback(sid);accepted=False;prior_information_end=None
    else:
        previous=folder(branch,sid,prior_week)
        require((previous/'completed.json').exists(),'As-of-cutoff actual deployment required')
        previous_source=(previous/'accepted_strategy.py').read_text()
        prior_proposal=(previous/'proposal.py').read_text()
        history=_workspace.mapped_call(pd.read_csv, [0], previous/'realized_daily.csv').set_index('date')
        accepted=read_json(previous/'completed.json')['accepted']
        prior_information_end=str(dates[indices(prior_week)[0]-1])
        require(prior_information_end<str(dates[window_start]),'Inherited policy must be known before design starts')
    (dest/'previous_strategy.py').write_text(previous_source)
    (dest/'previous_proposal.py').write_text(prior_proposal)
    hf,ha,hd=f[window_start:design_end],a[window_start:design_end],dates[window_start:design_end]
    errors=ha-hf;ratio=safe_ratio(ha[:,:,0],hf[:,:,0]);ordinary=general_forecast_feedback(hf,ha,hd)
    ordinary.update(actual_minus_forecast_daily_means=errors.mean(1),load_ratio_daily_means=ratio.mean(1),
        load_ratio_std=float(ratio.std(ddof=1)),zero_load_forecast_observations=int((hf[:,:,0]<=1e-9).sum()),
        residual_6hour_block_means=errors.reshape(6,4,6,3).mean((0,2)))
    feedback=[dict(date=str(date),**{key:float(history.loc[str(date),key]) for key in ('profit',*COSTS)}) for date in hd]
    packet=dict(scenario_id=sid,week=week,branch=branch,proposal_information_end=str(hd[-1]),
        proposal_history_days=6,ordinary_forecast_feedback=ordinary,realized_trading_feedback=feedback,
        previous_strategy='previous_strategy.py',previous_proposal='previous_proposal.py',previous_accepted=accepted,
        prior_state_week=prior_week,prior_state_information_end=prior_information_end,proposal_budget=1,external_api_calls=0)
    _workspace.mapped_call(np.savez_compressed, [0], dest/'proposal_inputs.npz',forecast=hf,actual=ha,dates=hd)
    if branch=='with_attribution':
        report=monetary_attribution(hf,ha,hd)
        report['current_policy_diagnostics']=current_diagnostic(load_policy(dest/'previous_strategy.py'),f,a,dates,window_start,dest)
        write_json(dest/'attribution_report.json',report)
        packet['additional_attribution_report']='attribution_report.json'
    write_json(dest/'agent_input.json',packet)
    write_json(dest/'authoring_ready.json',dict(ready=True,scenario_id=sid,branch=branch,week=week,
        information_end=str(hd[-1]),allowed_input_days=6,created_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat()))
    return sid


def prepare(week,workers=4):
    with ProcessPoolExecutor(max_workers=workers) as pool:
        list(pool.map(prepare_one,[(b,week,s) for b in BRANCHES for s in range(1,51)]))


def evaluate_one(task):
    branch,week,sid=task;dest=folder(branch,sid,week)
    if (dest/'completed.json').exists():return sid
    f,a,dates=data(sid);start,end=indices(week)
    candidate=load_policy(dest/'proposal.py');validation=[];comparisons=[];independent_error=0.
    for day in range(start-8,start):
        date=str(dates[day]);p=parameters(f[day],f[start-14:day],a[start-14:day])
        result,ref,cmp=execute(candidate,p,dest,'validation',date)
        actual=settle(result,a[day]);cmp['profit_difference_cny']=actual['profit']-settle(ref,a[day])['profit']
        values=settlement_components(result['Q_bid'],result['Q_bid_segment'],result['P_bid'],a[day])
        for key,value in values.items():independent_error=max(independent_error,close(actual[key],value,'Independent validation '+key))
        fixed=fixed_profit(sid,date)
        validation.append(dict(date=date,history_start=str(dates[start-14]),history_end=str(dates[day-1]),history_days=day-(start-14),
            candidate_profit=actual['profit'],fixed_profit=fixed,gain_vs_fixed=actual['profit']-fixed))
        comparisons.append(cmp)
    gains=np.array([r['gain_vs_fixed'] for r in validation]);passed=bool(gains.sum()>.01 and (gains>=-.01).sum()>=6)
    gate=dict(passed=passed,cumulative_gain_vs_fixed_cny=float(gains.sum()),noninferior_days=int((gains>=-.01).sum()),
        validation_days=8,calibration_days=list(range(6,14)),deployment_calibration_days=7,information_end=str(dates[start-1]),proposal_end=str(dates[start-9]),
        candidate_count=1,daily=validation,threshold_total_gain_cny=.01,threshold_daily_loss_cny=.01,threshold_noninferior_days=6)
    write_json(dest/'economic_acceptance.json',gate);pd.DataFrame(validation).to_csv(dest/'validation_daily.csv',index=False)
    (dest/'accepted_strategy.py').write_text((dest/'proposal.py').read_text() if passed else FIXED_CODE)
    solver=load_policy(dest/'accepted_strategy.py');rows=[];decisions=[]
    for day in range(start,end):
        date=str(dates[day]);p=parameters(f[day],f[day-7:day],a[day-7:day])
        result,ref,cmp=execute(solver,p,dest,'deployment',date);actual=settle(result,a[day])
        cmp['profit_difference_cny']=actual['profit']-settle(ref,a[day])['profit'];comparisons.append(cmp)
        values=settlement_components(result['Q_bid'],result['Q_bid_segment'],result['P_bid'],a[day])
        for key,value in values.items():independent_error=max(independent_error,close(actual[key],value,'Independent deployment '+key))
        rows.append(dict(scenario_id=sid,method=branch,week=week,date=date,history_start=str(dates[day-7]),history_end=str(dates[day-1]),history_days=7,**actual))
        decisions.append(dict(date=date,**{k:result[k] for k in ('Q_bid','Q_bid_segment','P_bid')}))
    pd.DataFrame(rows).to_csv(dest/'realized_daily.csv',index=False)
    pd.DataFrame(comparisons).to_csv(dest/'solver_comparison.csv',index=False)
    write_json(dest/'decisions.json',decisions)
    _workspace.mapped_call(np.savez_compressed, [0], dest/'historical_validation_inputs.npz',forecast=f[start-14:start],actual=a[start-14:start],dates=dates[start-14:start])
    write_json(dest/'completed.json',dict(scenario_id=sid,branch=branch,week=week,accepted=passed,candidate_count=1,
        deployment_days=end-start,executed_solver='Gurobi',external_api_calls=0,
        calibration_days=7,proposal_history_days=6,validation_history_days=8,
        diagnostic_calibration_days=list(range(6)),validation_calibration_days=list(range(6,14)),
        independent_settlement_max_error_cny=independent_error))
    return sid


def count(branch,week,name):
    return sum((folder(branch,s,week)/name).exists() for s in range(1,51))


def state(week,phase):
    write_json(OUT/'controller_state.json',dict(week=week,phase=phase,updated_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat()))
    print(f'week={week} phase={phase}',flush=True)


def evaluate(week,workers=4):
    require(all(count(b,week,'proposal.py')==count(b,week,'agent_decision.json')==50 for b in BRANCHES),'All 100 proposals must precede evaluation')
    with ProcessPoolExecutor(max_workers=workers) as pool:
        list(pool.map(evaluate_one,[(b,week,s) for b in BRANCHES for s in range(1,51)]))


def main():
    p=argparse.ArgumentParser();p.add_argument('action',choices=['init','warmup','prepare','evaluate','continue'])
    p.add_argument('--week',type=int,default=1);p.add_argument('--workers',type=int,default=4)
    args=p.parse_args();initialize()
    if args.action=='init':return
    warmup(args.workers)
    if args.action=='warmup':return
    if args.action=='prepare':prepare(args.week,args.workers);state(args.week,'ready_for_authors');return
    if args.action=='evaluate':evaluate(args.week,args.workers);state(args.week,'completed');return
    for week in range(args.week,WEEKS+1):
        if all(count(b,week,'completed.json')==50 for b in BRANCHES):continue
        try:
            state(week,'preparing');prepare(week,args.workers);state(week,'ready_for_authors')
            while not all(count(b,week,'proposal.py')==count(b,week,'agent_decision.json')==50 for b in BRANCHES):time.sleep(3)
            state(week,'evaluating');evaluate(week,args.workers);state(week,'completed')
        except Exception as exc:
            write_json(OUT/'controller_failure.json',dict(week=week,type=type(exc).__name__,message=str(exc)))
            state(week,'technical_failure');raise
    state(WEEKS,'all_completed')


if __name__=='__main__':main()
