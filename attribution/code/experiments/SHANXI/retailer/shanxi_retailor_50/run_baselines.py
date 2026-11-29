"""Run paired fixed/stochastic baselines with the original settlement function."""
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
from concurrent.futures import ProcessPoolExecutor,as_completed
import json
Path = _workspace.WorkspacePath
import numpy as np
import pandas as pd
from scipy.stats import t
from scenarios import DEFAULT_RUN
from trading import ORIGINAL,load_strategy,parameters,validate_decision,settle,rolling_stochastic,dispose

def one_scene(task):
    run,namespace,sid=task;run=Path(run)
    truth_data=_workspace.mapped_call(np.load, [0], run/'truth.npz');actual=truth_data['actual'];dates=truth_data['dates']
    forecast=_workspace.mapped_call(np.load, [0], run/f'scenarios/{namespace}/{namespace}_{sid:03d}.npz')['forecast']
    target=run/'results'/namespace;target.mkdir(parents=True,exist_ok=True)
    filename=target/f'baselines_{sid:03d}.csv'
    if filename.exists():return dict(scenario=sid,status='already_completed')
    fixed=load_strategy(ORIGINAL/'strategy_old.py',f'fixed_{sid}')
    rows=[];bids={method:[] for method in ('fixed','rolling_stochastic')}
    for day in range(7,len(actual)):
        params=parameters(forecast[day])
        for method in ('fixed','rolling_stochastic'):
            result=fixed(params) if method=='fixed' else rolling_stochastic(params,forecast[day-7:day],actual[day-7:day])
            validate_decision(result,params)
            row=dict(scenario_id=sid,date=str(dates[day]),method=method,**settle(result,actual[day]))
            rows.append(row);bids[method].append(np.asarray(result['Q_bid']).copy());dispose(result)
    frame=pd.DataFrame(rows);frame.to_csv(filename,index=False)
    _workspace.mapped_call(np.savez_compressed, [0], target/f'baseline_bids_{sid:03d}.npz',**{k:np.stack(v) for k,v in bids.items()})
    return dict(scenario=sid,status='completed',profits=frame.groupby('method')['profit'].sum().to_dict())

def summarize(run,namespace):
    paths=sorted((Path(run)/'results'/namespace).glob('baselines_*.csv'))
    if not paths:return
    data=pd.concat([_workspace.mapped_call(pd.read_csv, [0], p) for p in paths],ignore_index=True)
    totals=data.groupby(['scenario_id','method'])['profit'].sum().unstack()
    totals.to_csv(Path(run)/f'{namespace}_baseline_profit_by_scenario.csv')
    stats=[]
    for method in totals.columns:
        a=totals[method].to_numpy();n=len(a);mean=float(a.mean());se=float(a.std(ddof=1)/np.sqrt(n)) if n>1 else np.nan
        width=float(t.ppf(.975,n-1)*se) if n>1 else np.nan
        stats.append(dict(method=method,n=n,mean_profit=mean,ci95_low=mean-width,ci95_high=mean+width,
                          sample_sd=float(a.std(ddof=1)) if n>1 else np.nan,
                          median=float(np.median(a)),q25=float(np.quantile(a,.25)),q75=float(np.quantile(a,.75))))
    pd.DataFrame(stats).to_csv(Path(run)/f'{namespace}_baseline_profit_summary.csv',index=False)
    print(json.dumps(dict(summary=stats),ensure_ascii=False),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--run',type=Path,default=DEFAULT_RUN)
    p.add_argument('--namespace',choices=['dev','formal'],required=True);p.add_argument('--count',type=int,required=True)
    p.add_argument('--workers',type=int,default=4);a=p.parse_args()
    with ProcessPoolExecutor(max_workers=a.workers) as pool:
        futures=[pool.submit(one_scene,(str(a.run),a.namespace,s)) for s in range(1,a.count+1)]
        for f in as_completed(futures):print(json.dumps(f.result(),ensure_ascii=False),flush=True)
    summarize(a.run,a.namespace)
