"""Past-only weekly PJM experiment controller. Strategy proposals are authored by proposal generators.

No candidate generator, external API client, or profit-dependent proposal search.
Every daily distribution is constructed from exactly seven completed days. A week
is evaluated only after all 100 separately authored proposals have been frozen.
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
import json
import os
Path = _workspace.WorkspacePath
import shutil
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd

from policy_support import (KEYS, construct, load_policy, fixed_distribution,
                            rolling_distribution, calibration_summary)

HERE = Path(__file__).resolve().parent
ROOT = _workspace.WorkspacePath(_workspace.PROJECT_ROOT)
DATA = (ROOT / _workspace.resolve_path('code/data/scenarios/PJM/storage_pv/scenario_review_v1'))
OUT = (ROOT / _workspace.resolve_path('code/attribution/results/PJM/storage_pv/lookback_7d/agent_seven_day_v1'))
import os as _run_environment
if _run_environment.environ.get('APEN_EXPERIMENT_OUTPUT'):
    OUT = Path(_run_environment.environ['APEN_EXPERIMENT_OUTPUT']).resolve()
BRANCHES = ('with_attribution', 'without_attribution')
CASH_KEYS = ('da_revenue', 'rt_deviation_revenue', 'degradation_cost', 'curtailment_cost', 'net_profit')
FIXED_CODE = ('from policy_support import fixed_distribution\n\n'
              'def build_distribution(forecast, history_forecasts, history_actuals):\n'
              '    return fixed_distribution(forecast, history_forecasts, history_actuals)\n')


def plain(value):
    if isinstance(value, np.ndarray): return value.tolist()
    if isinstance(value, np.generic): return value.item()
    if isinstance(value, Path): return str(value)
    if isinstance(value, dict): return {str(k):plain(v) for k,v in value.items()}
    if isinstance(value, (list, tuple)): return [plain(v) for v in value]
    return value


def jwrite(path, value):
    path=Path(path); path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_name(path.name+f'.{os.getpid()}.tmp')
    tmp.write_text(json.dumps(plain(value),ensure_ascii=False,indent=2,allow_nan=False)+'\n')
    tmp.replace(path)


def read(path): return json.loads(Path(path).read_text())
def now(): return datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat()
def folder(branch,sid,week): return OUT/branch/f'{sid:03d}'/f'week_{week:02d}'


@lru_cache(maxsize=50)
def data(sid):
    with _workspace.mapped_call(np.load, [0], DATA/'truth.npz') as z:
        a={k:z[k].copy() for k in KEYS}; dates=z['dates'].copy()
    with _workspace.mapped_call(np.load, [0], DATA/f'scenarios/formal/formal_{sid:03d}.npz') as z:
        f={k:z[k].copy() for k in KEYS}
        assert np.array_equal(z['dates'],dates)
    assert len(dates)==153 and dates[0]=='2025-06-01' and dates[-1]=='2025-10-31'
    return f,a,dates


def day_values(values,d): return {k:values[k][d].copy() for k in KEYS}
def history_values(values,d): return {k:values[k][d-7:d].copy() for k in KEYS}


def week_bounds(week):
    if not 1 <= week <= 20: raise ValueError('Week must be 1..20')
    start=14+7*(week-1)
    return start,min(start+7,153)


def initialize():
    if read(DATA/'user_review_decision.json')['status']!='approved_by_user':
        raise RuntimeError('Reviewed scenarios must be approved before execution')
    OUT.mkdir(parents=True,exist_ok=True)
    protocol=dict(created_at=now(),status='in_progress',scenario_count=50,
        scenario_directory=str(DATA),scored_dates=['2025-06-15','2025-10-31'],
        scored_days=139,scored_weeks=20,final_week_days=6,
        branches=list(BRANCHES),proposal_budget_per_scene_week_branch=1,
        total_proposals=2000,reasoning_days=3,validation_days=4,
        calibration_days=7,calibration_rule='Previous seven complete days for every day, excluding current truth',
        proposal_order='All 100 proposals frozen before any validation or deployment of that week',
        economic_acceptance=dict(cumulative_gain_strictly_above_usd=.01,
            minimum_noninferior_days=3,daily_noninferiority_tolerance_usd=.01,
            benchmark='fixed',failure='fixed strategy for entire deployment week'),
        author='Session proposal generators; same author configuration and permissions; submission budget matched',
        author_information='Three reasoning days ordinary errors/cash feedback and own policy memory; only with_attribution gets two-layer monetary diagnostics',
        full_internal_history_exposed_to_author=False,max_internal_scenarios=7,
        daily_initial_soc=0.,daily_terminal_soc=0.,initial_charge_discharge_mw=[0.,0.],
        terminal_power='No additional last-interval zero-power constraint',
        da_commitment_bounds_mw=[-50.,100.],alpha_must_run=False,
        current_rt_pv='Observed interval-average availability; same for every method',
        current_rt_price='Not observed by action optimizer; actual price used only after action for settlement',
        rt_horizon='Remaining half-hours to independent day end',
        optimizer='Gurobi',external_api_calls_scope='controller operations; proposal generation is recorded per case',external_api_calls=0,
        uncertainty='50 synthetic forecast trajectories on one fixed truth history; paired scenario cumulative profits',
        initial_code='initial_strategy.py',baseline_methods=['fixed','rolling'],
        specification_file='共同模型与流程变更.txt')
    if not (OUT/'protocol.json').exists(): jwrite(OUT/'protocol.json',protocol)
    if not (OUT/'initial_strategy.py').exists(): (OUT/'initial_strategy.py').write_text(FIXED_CODE)
    snapshot=OUT/'source_snapshot';snapshot.mkdir(exist_ok=True)
    # Copy only unseen code here; refreshes after execution need explicit version records.
    for p in HERE.glob('*.py'):
        dest=snapshot/p.name
        if not dest.exists(): _workspace.mapped_call(shutil.copy2, [0, 1], p,dest)
    jwrite(OUT/'progress.json',progress())
    return dict(initialized=True,output=str(OUT),strategy_runs_started=False)


def progress():
    completed=list(OUT.glob('*/*/week_*/completed.json'))
    last=0
    for w in range(1,21):
        if all((folder(b,s,w)/'completed.json').exists() for b in BRANCHES for s in range(1,51)): last=w
        else: break
    return dict(updated_at=now(),last_completed_week=last,completed_updates=len(completed),
        submitted_proposals=len(list(OUT.glob('*/*/week_*/proposal.py'))),
        total_updates=2000,status='completed' if last==20 else 'in_progress',external_api_calls=0)


def baseline_dir(method,sid,date): return OUT/'baselines'/method/f'{sid:03d}'/date


def execute_day(sid,d,policy,dest,*,source_path=None):
    """Persist exact runtime inputs, distribution, calibration and settled execution."""
    dest=Path(dest)
    if (dest/'completed.json').exists():
        if source_path is not None and (dest/'strategy.py').read_text()!=Path(source_path).read_text():
            raise RuntimeError(f'Saved execution strategy changed: {dest}')
        return read(dest/'result.json')
    from model import run_day
    f,a,dates=data(sid)
    if d<7: raise ValueError('Seven completed calibration days required')
    forecast,actual=day_values(f,d),day_values(a,d)
    hf,ha=history_values(f,d),history_values(a,d)
    distribution=construct(policy,forecast,hf,ha)
    dest.mkdir(parents=True,exist_ok=True)
    if source_path is not None: _workspace.mapped_call(shutil.copy2, [0, 1], source_path,dest/'strategy.py')
    _workspace.mapped_call(np.savez_compressed, [0], dest/'inputs.npz',date=dates[d],history_dates=dates[d-7:d],
        **{f'forecast_{k}':v for k,v in forecast.items()},
        **{f'actual_{k}':v for k,v in actual.items()},
        **{f'history_forecast_{k}':v for k,v in hf.items()},
        **{f'history_actual_{k}':v for k,v in ha.items()})
    jwrite(dest/'distribution.json',distribution)
    jwrite(dest/'calibration.json',dict(date=str(dates[d]),history_dates=dates[d-7:d],
        history_end=str(dates[d-1]),history_days=7,
        summary=calibration_summary(forecast,distribution,hf,ha)))
    result=run_day(forecast,actual,distribution)
    c=result['cash_components']
    independent=float(c['da_revenue']+c['rt_deviation_revenue']-c['degradation_cost']-c['curtailment_cost'])
    if abs(independent-result['profit'])>1e-5: raise AssertionError('Cash ledger sum mismatch')
    if not np.isfinite(result['profit']): raise AssertionError('Nonfinite profit')
    jwrite(dest/'result.json',result)
    jwrite(dest/'completed.json',dict(scenario_id=sid,date=str(dates[d]),
        calibration_days=7,history_end=str(dates[d-1]),optimizer='Gurobi',
        external_api_calls=0,completed_at=now()))
    return result


def baseline_day(method,sid,d):
    _,_,dates=data(sid)
    policy={'fixed':fixed_distribution,'rolling':rolling_distribution}[method]
    return execute_day(sid,d,policy,baseline_dir(method,sid,str(dates[d])))


def baseline_one(task):
    sid,methods,start,end=task
    for d in range(start,end):
        for method in methods: baseline_day(method,sid,d)
    return sid


def groundtruth_one(d):
    from model import run_groundtruth
    _,a,dates=data(1);dest=OUT/'groundtruth'/str(dates[d])
    if (dest/'completed.json').exists(): return str(dates[d])
    result=run_groundtruth(day_values(a,d))
    jwrite(dest/'result.json',result)
    _workspace.mapped_call(np.savez_compressed, [0], dest/'inputs.npz',date=dates[d],**day_values(a,d))
    jwrite(dest/'completed.json',dict(date=str(dates[d]),optimizer='Gurobi',
        independent_path_count=1,source='Common actual series; no repeated forecast scenarios',completed_at=now()))
    return str(dates[d])


def pooled(function,tasks,workers):
    if workers==1: return [function(t) for t in tasks]
    with ProcessPoolExecutor(max_workers=workers) as pool: return list(pool.map(function,tasks))


def ordinary_feedback(f,a,days):
    feedback={}
    for k in KEYS:
        error=f[k][days]-a[k][days]
        feedback[k]=dict(error_definition='forecast minus actual',
            bias=float(error.mean()),mae=float(np.abs(error).mean()),
            standard_deviation=float(error.std(ddof=1)),
            daily_bias=error.mean(axis=1),daily_mae=np.abs(error).mean(axis=1),
            within_day_bias=error.mean(axis=0))
    predicted_spread=f['da_price'][days]-f['rt_price'][days].reshape(3,24,2).mean(2)
    actual_spread=a['da_price'][days]-a['rt_price'][days].reshape(3,24,2).mean(2)
    feedback['da_minus_rt_spread']=dict(predicted_daily_mean=predicted_spread.mean(1),
        actual_daily_mean=actual_spread.mean(1),
        sign_disagreement_rate=float(np.mean(np.sign(predicted_spread)!=np.sign(actual_spread))))
    return feedback


def prepare_one(task):
    branch,sid,week=task; dest=folder(branch,sid,week)
    if (dest/'agent_input.json').exists(): return sid
    start,_=week_bounds(week);f,a,dates=data(sid);days=list(range(start-7,start-4))
    dest.mkdir(parents=True,exist_ok=True)
    if week==1:
        source=OUT/'initial_strategy.py'; previous_proposal=source; accepted=None
    else:
        prev=folder(branch,sid,week-1)
        assert (prev/'completed.json').exists(),f'Previous deployment absent: {prev}'
        source=prev/'accepted_strategy.py';previous_proposal=prev/'proposal.py'
        accepted=read(prev/'completed.json')['accepted']
    _workspace.mapped_call(shutil.copy2, [0, 1], source,dest/'previous_strategy.py')
    _workspace.mapped_call(shutil.copy2, [0, 1], previous_proposal,dest/'previous_proposal.py')
    records=[];calibration=[];attribution_days=[]
    for d in days:
        date=str(dates[d]);fixed=baseline_day('fixed',sid,d)
        if week==1: historical_dir=baseline_dir('fixed',sid,date)
        else: historical_dir=folder(branch,sid,week-1)/'deployment'/date
        if not (historical_dir/'completed.json').exists(): raise RuntimeError('Historical execution missing')
        result=read(historical_dir/'result.json');dist=read(historical_dir/'distribution.json')
        records.append(dict(date=date,profit=result['profit'],**result['cash_components']))
        calibration.append(read(historical_dir/'calibration.json'))
        attribution_days.append(dict(date=date,forecast=day_values(f,d),actual=day_values(a,d),
            deployed_distribution=dist,deployed_result=result,fixed_result=fixed))
    _workspace.mapped_call(np.savez_compressed, [0], dest/'proposal_inputs.npz',dates=dates[days],
        **{f'forecast_{k}':f[k][days] for k in KEYS},
        **{f'actual_{k}':a[k][days] for k in KEYS})
    jwrite(dest/'historical_calibration_state.json',calibration)
    packet=dict(scenario_id=sid,week=week,branch=branch,
        reasoning_dates=dates[days],proposal_information_end=str(dates[days[-1]]),
        ordinary_forecast_feedback=ordinary_feedback(f,a,days),
        realized_trading_feedback=records,previous_strategy='previous_strategy.py',
        previous_proposal='previous_proposal.py',previous_accepted=accepted,
        historical_calibration_state='historical_calibration_state.json',
        proposal_inputs='proposal_inputs.npz',proposal_budget=1,external_api_calls=0,
        no_validation_or_scoring_results_in_packet=True)
    if branch=='with_attribution':
        from attribution.code.experiments.PJM.storage_pv.pjm_storage_pv_50.attribution import build_report
        report=build_report(attribution_days,cache_dir=dest/'attribution_cache')
        jwrite(dest/'attribution_report.json',report)
        packet['additional_attribution_report']='attribution_report.json'
    elif (dest/'attribution_report.json').exists():
        raise RuntimeError('Attribution report unexpectedly present in no-attribution author directory')
    jwrite(dest/'agent_input.json',packet)
    return sid


def freeze(week):
    manifest=OUT/'frozen_weeks'/f'week_{week:02d}.json'
    entries=[]
    for b in BRANCHES:
        for s in range(1,51):
            dest=folder(b,s,week)
            if not all((dest/name).exists() for name in ('proposal.py','agent_decision.json','agent_input.json')):
                raise RuntimeError(f'Incomplete proposal before global freeze: {b}/{s:03d}/{week}')
            decision=read(dest/'agent_decision.json')
            assert decision['proposal_count']==1
            entries.append(dict(branch=b,scenario_id=s,source=(dest/'proposal.py').read_text()))
    if manifest.exists():
        assert read(manifest)['proposals']==entries,'Frozen proposal source changed'
    else: jwrite(manifest,dict(week=week,frozen_at=now(),proposals=entries,count=100))
    return manifest


def verify_frozen(week):
    manifest=OUT/'frozen_weeks'/f'week_{week:02d}.json'
    if not manifest.exists(): raise RuntimeError('Freeze all 100 proposals before evaluating')
    entries=read(manifest)['proposals'];assert len(entries)==100
    for row in entries:
        assert (folder(row['branch'],row['scenario_id'],week)/'proposal.py').read_text()==row['source']


def evaluate_one(task):
    sid,week=task;f,a,dates=data(sid);start,end=week_bounds(week)
    # Each worker owns both branches of one scenario to avoid baseline write races.
    for d in range(start-4,end): baseline_day('fixed',sid,d)
    for branch in BRANCHES:
        dest=folder(branch,sid,week)
        if (dest/'completed.json').exists(): continue
        candidate=load_policy(dest/'proposal.py');validation=[]
        for d in range(start-4,start):
            date=str(dates[d]);r=execute_day(sid,d,candidate,dest/'validation'/date,source_path=dest/'proposal.py')
            fixed=baseline_day('fixed',sid,d)
            validation.append(dict(date=date,history_days=7,history_end=str(dates[d-1]),
                candidate_profit=r['profit'],fixed_profit=fixed['profit'],gain_vs_fixed=r['profit']-fixed['profit']))
        gains=np.array([v['gain_vs_fixed'] for v in validation])
        passed=bool(gains.sum()>.01 and (gains>=-.01).sum()>=3)
        gate=dict(passed=passed,cumulative_gain_vs_fixed_usd=float(gains.sum()),
            noninferior_days=int((gains>=-.01).sum()),candidate_count=1,
            information_end=str(dates[start-1]),proposal_end=str(dates[start-5]),daily=validation)
        jwrite(dest/'economic_acceptance.json',gate)
        pd.DataFrame(validation).to_csv(dest/'validation_daily.csv',index=False)
        deployed_source=(dest/'proposal.py').read_text() if passed else FIXED_CODE
        accepted_path=dest/'accepted_strategy.py'
        if accepted_path.exists(): assert accepted_path.read_text()==deployed_source
        else: accepted_path.write_text(deployed_source)
        policy=load_policy(accepted_path);rows=[]
        for d in range(start,end):
            date=str(dates[d]);day_dest=dest/'deployment'/date
            if passed:
                r=execute_day(sid,d,policy,day_dest,source_path=accepted_path)
            else:
                base=baseline_dir('fixed',sid,date)
                if not day_dest.exists(): _workspace.mapped_call(shutil.copytree, [0, 1], base,day_dest)
                _workspace.mapped_call(shutil.copy2, [0, 1], accepted_path,day_dest/'strategy.py')
                r=read(day_dest/'result.json')
                jwrite(day_dest/'baseline_reuse.json',dict(reason='Economic rejection: deploy common fixed strategy',source=str(base)))
            rows.append(dict(scenario_id=sid,method=branch,week=week,date=date,
                history_end=str(dates[d-1]),accepted=passed,profit=r['profit'],**r['cash_components']))
        pd.DataFrame(rows).to_csv(dest/'realized_daily.csv',index=False)
        jwrite(dest/'completed.json',dict(scenario_id=sid,branch=branch,week=week,
            accepted=passed,candidate_count=1,deployment_days=end-start,
            executed_solver='Gurobi',external_api_calls=0,completed_at=now()))
    return sid


def show(branch,week):
    """Print allowed reasoning data only; never validation/deployment or opposite branch."""
    for sid in range(1,51):
        dest=folder(branch,sid,week);p=read(dest/'agent_input.json')
        row=dict(id=sid,week=week,reasoning_dates=p['reasoning_dates'],
            previous_accepted=p['previous_accepted'],feedback=p['ordinary_forecast_feedback'],
            realized_cash=p['realized_trading_feedback'],
            calibration=read(dest/'historical_calibration_state.json'))
        if branch=='with_attribution': row['attribution']=read(dest/'attribution_report.json')
        print(json.dumps(plain(row),ensure_ascii=False,separators=(',',':')))


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('action',choices=['init','baseline','groundtruth','prepare','freeze','evaluate','show','progress'])
    parser.add_argument('--week',type=int);parser.add_argument('--branch',choices=BRANCHES)
    parser.add_argument('--workers',type=int,default=1)
    parser.add_argument('--methods',default='fixed')
    parser.add_argument('--day-start',type=int,default=7);parser.add_argument('--day-end',type=int,default=153)
    parser.add_argument('--scenario-start',type=int,default=1);parser.add_argument('--scenario-end',type=int,default=50)
    args=parser.parse_args();sids=range(args.scenario_start,args.scenario_end+1)
    if args.action=='init': print(json.dumps(initialize(),ensure_ascii=False))
    elif args.action=='baseline':
        methods=args.methods.split(',');assert set(methods)<= {'fixed','rolling'}
        assert 7<=args.day_start<args.day_end<=153
        pooled(baseline_one,[(s,methods,args.day_start,args.day_end) for s in sids],args.workers)
        print(json.dumps(dict(baselines_complete=True,scenarios=len(sids),days=args.day_end-args.day_start,methods=methods)))
    elif args.action=='prepare':
        assert args.branch and args.week
        pooled(prepare_one,[(args.branch,s,args.week) for s in sids],args.workers)
        print(json.dumps(dict(prepared=len(sids),branch=args.branch,week=args.week)))
    elif args.action=='groundtruth':
        result=pooled(groundtruth_one,list(range(max(14,args.day_start),args.day_end)),args.workers)
        print(json.dumps(dict(groundtruth_days=len(result),path_count=1)))
    elif args.action=='freeze': print(json.dumps(dict(frozen_week=args.week,path=str(freeze(args.week)))))
    elif args.action=='evaluate':
        verify_frozen(args.week)
        pooled(evaluate_one,[(s,args.week) for s in sids],args.workers)
        jwrite(OUT/'progress.json',progress())
        print(json.dumps(dict(evaluated_week=args.week,scenarios=len(sids),profit_output_suppressed=True)))
    elif args.action=='show': show(args.branch,args.week)
    else: print(json.dumps(progress()))


if __name__=='__main__': main()
