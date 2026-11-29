"""Run independent trajectory branches concurrently without duplicating 100 solvers.

LLM calls run in threads. Every Gurobi/attribution operation runs in a bounded
process pool, retaining process isolation for Gurobi environments and reports.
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
from concurrent.futures import ThreadPoolExecutor,ProcessPoolExecutor,as_completed
from functools import lru_cache
import json
Path = _workspace.WorkspacePath
import threading
import time

import numpy as np
import pandas as pd
import adaptive
from scenarios import DEFAULT_RUN
from trading import ORIGINAL,load_strategy,parameters,validate_decision,settle,dispose

class RequestGate:
    """Increase network concurrency after successful requests; honor rate limits."""
    def __init__(self,maximum):
        self.maximum=maximum;self.limit=min(16,maximum);self.active=0;self.successes=0
        self.next_ramp=0.;self.condition=threading.Condition();self.quota_exhausted=False
    def __enter__(self):
        with self.condition:
            self.condition.wait_for(lambda:self.quota_exhausted or self.active<self.limit)
            if self.quota_exhausted:
                raise adaptive.LLMQuotaError('LLM quota exhausted (HTTP 402); no further network requests submitted')
            self.active+=1
    def __exit__(self,kind,error,traceback):
        with self.condition:
            self.active-=1
            if error is not None and getattr(error,'status_code',None)==402:
                self.quota_exhausted=True
                print(json.dumps(dict(event='api_quota_exhausted',status=402)),flush=True)
            elif error is not None and getattr(error,'status_code',None)==429:
                self.limit=max(1,self.limit//2);self.successes=0;self.next_ramp=time.monotonic()+180
                print(json.dumps(dict(event='api_rate_limit',concurrent_requests=self.limit)),flush=True)
            elif error is None:
                self.successes+=1
                if self.successes>=12 and self.limit<self.maximum and time.monotonic()>=self.next_ramp:
                    self.limit=min(self.maximum,self.limit*2);self.successes=0
                    print(json.dumps(dict(event='api_concurrency_increased',concurrent_requests=self.limit)),flush=True)
            self.condition.notify_all()

@lru_cache(maxsize=1)
def truth(run):
    a=_workspace.mapped_call(np.load, [0], Path(run)/'truth.npz')
    return a['actual'],a['dates']

@lru_cache(maxsize=6)
def prediction(run,namespace,sid):
    return _workspace.mapped_call(np.load, [0], Path(run)/f'scenarios/{namespace}/{namespace}_{sid:03d}.npz')['forecast']

def make_feedback(run,namespace,sid,branch,start,code):
    actual,dates=truth(run);forecast=prediction(run,namespace,sid)
    folder=Path(run)/'adaptive'/namespace/f'{sid:03d}'/branch/f'week_{start:03d}'
    report=adaptive.feedback(forecast,actual,dates,start,load_strategy(code),folder,branch=='with_attribution')
    (folder/'feedback.txt').write_text(report)
    return report

def execute_week(run,namespace,sid,branch,start,new_code,previous_code,accepted):
    actual,dates=truth(run);forecast=prediction(run,namespace,sid)
    folder=Path(run)/'adaptive'/namespace/f'{sid:03d}'/branch/f'week_{start:03d}'
    csv=folder/'realized_daily.csv'
    if csv.exists():
        rows=_workspace.mapped_call(pd.read_csv, [0], csv);return dict(days=len(rows),fallbacks=int(rows.daily_fallback.sum()),cached=True)
    solver=load_strategy(new_code);previous_solver=load_strategy(previous_code)
    rows=[];bids=[]
    for day in range(start,min(start+7,len(actual))):
        p=parameters(forecast[day],forecast[day-7:day],actual[day-7:day])
        result=None;fallback=False;error=''
        try:
            result=solver(p);validate_decision(result,p)
        except Exception as exc:
            if result is not None:dispose(result)
            fallback=True;error=f'{type(exc).__name__}: {exc}'
            result=previous_solver(p);validate_decision(result,p)
        try:
            rows.append(dict(scenario_id=sid,date=str(dates[day]),method=branch,update_start=str(dates[start]),
                information_end=str(dates[start-1]),new_code_accepted=accepted,daily_fallback=fallback,
                fallback_reason=error,**settle(result,actual[day])))
            bids.append(dict(date=str(dates[day]),Q_bid=adaptive.jsonable(result['Q_bid']),
                Q_bid_segment=adaptive.jsonable(result['Q_bid_segment']),P_bid=adaptive.jsonable(result['P_bid'])))
        finally:dispose(result)
    pd.DataFrame(rows).to_csv(csv,index=False)
    (folder/'decisions.json').write_text(json.dumps(bids,ensure_ascii=False))
    return dict(days=len(rows),fallbacks=sum(x['daily_fallback'] for x in rows),cached=False)

def run_branch(run,namespace,sid,branch,pool,max_weeks=0):
    completed_file=Path(run)/'results'/namespace/f'{branch}_{sid:03d}.csv'
    if completed_file.exists():
        rows=_workspace.mapped_call(pd.read_csv, [0], completed_file)
        assert len(rows)==361 and rows.date.nunique()==361
        return dict(scene=sid,branch=branch,status='completed_cached',days=len(rows))
    actual,dates=truth(run);forecast=prediction(run,namespace,sid)
    folder=Path(run)/'adaptive'/namespace/f'{sid:03d}'/branch
    code=(ORIGINAL/'strategy_old.py').read_text()
    model=((adaptive.COT / _workspace.resolve_path('code/data/rules/SHANXI/rule_shanxi/Retailor/strategy_optimal.txt'))).read_text()
    def validate(code,params):return pool.submit(adaptive.validate_candidate,code,params).result()
    completed=[]
    for start in range(7,len(actual),7):
        if max_weeks and start//7>max_weeks:
            return dict(scene=sid,branch=branch,status='development_segment_completed',weeks=max_weeks)
        week=folder/f'week_{start:03d}';week.mkdir(parents=True,exist_ok=True)
        report_path=week/'feedback.txt'
        report=report_path.read_text() if report_path.exists() else pool.submit(make_feedback,run,namespace,sid,branch,start,code).result()
        p=parameters(forecast[start-1],forecast[start-7:start],actual[start-7:start])
        new_code,new_model,status=adaptive.improve(report,model,code,week,branch,p,validator=validate)
        result=pool.submit(execute_week,run,namespace,sid,branch,start,new_code,code,status['accepted_new_code']).result()
        completed.append(week/'realized_daily.csv');code=new_code;model=new_model
        print(json.dumps(dict(event='weekly_update_completed',namespace=namespace,scene=sid,branch=branch,
            start_day=start,new_code_accepted=status['accepted_new_code'],**result)),flush=True)
    rows=pd.concat([_workspace.mapped_call(pd.read_csv, [0], p) for p in completed],ignore_index=True)
    assert len(rows)==361 and rows.date.nunique()==361
    target=Path(run)/'results'/namespace;target.mkdir(parents=True,exist_ok=True)
    rows.to_csv(target/f'{branch}_{sid:03d}.csv',index=False)
    return dict(scene=sid,branch=branch,status='completed',weeks=len(completed),days=len(rows))

def main():
    p=argparse.ArgumentParser();p.add_argument('--run',type=Path,default=DEFAULT_RUN)
    p.add_argument('--namespace',choices=['dev','formal'],required=True);p.add_argument('--count',type=int,default=50)
    p.add_argument('--llm-workers',type=int,default=100);p.add_argument('--solver-workers',type=int,default=4)
    p.add_argument('--max-weeks',type=int,default=0);a=p.parse_args()
    if a.namespace=='formal' and a.max_weeks:p.error('A formal run must include all weeks')
    tasks=[(s,b) for s in range(1,a.count+1) for b in ('with_attribution','without_attribution')]
    adaptive.REQUEST_GATE=RequestGate(a.llm_workers)
    errors=[]
    with ProcessPoolExecutor(max_workers=a.solver_workers) as pool,ThreadPoolExecutor(max_workers=a.llm_workers) as network:
        futures={network.submit(run_branch,str(a.run),a.namespace,s,b,pool,a.max_weeks):(s,b) for s,b in tasks}
        for future in as_completed(futures):
            s,b=futures[future]
            try:print(json.dumps(future.result(),ensure_ascii=False),flush=True)
            except Exception as exc:
                error=dict(scene=s,branch=b,status='failed',error=f'{type(exc).__name__}: {exc}')
                errors.append(error);print(json.dumps(error,ensure_ascii=False),flush=True)
                (Path(a.run)/f'{a.namespace}_adaptive_failures.json').write_text(json.dumps(errors,ensure_ascii=False,indent=2))
    if errors:raise SystemExit(f'{len(errors)} branches failed; completed stages are available for resuming.')

if __name__=='__main__':main()
