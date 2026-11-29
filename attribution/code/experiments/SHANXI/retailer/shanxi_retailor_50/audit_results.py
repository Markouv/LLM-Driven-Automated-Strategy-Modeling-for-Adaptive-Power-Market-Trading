"""Independent vectorized audit of all saved bids and original settlements."""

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
import numpy as np
import pandas as pd
from scipy.stats import t
from scenarios import DEFAULT_RUN

run=DEFAULT_RUN
archive=_workspace.mapped_call(np.load, [0], run/'truth.npz');actual=archive['actual'][7:];dates=archive['dates'][7:]
load,lt,da=actual[:,:,0],actual[:,:,1],actual[:,:,2]
delta=lt-da;positive=np.maximum(delta,0);negative=np.maximum(-delta,0)
maximum_error=0.;row_count=0
paths=sorted((run/'results/formal').glob('baselines_*.csv'));assert len(paths)==50
for sid,path in enumerate(paths,1):
    assert path.name==f'baselines_{sid:03d}.csv'
    frame=_workspace.mapped_call(pd.read_csv, [0], path)
    bids=_workspace.mapped_call(np.load, [0], run/f'results/formal/baseline_bids_{sid:03d}.npz')
    forecast=_workspace.mapped_call(np.load, [0], run/f'scenarios/formal/formal_{sid:03d}.npz')['forecast'][7:]
    assert len(frame)==722 and set(frame.method)=={'fixed','rolling_stochastic'}
    for method in ('fixed','rolling_stochastic'):
        daily=frame.loc[frame.method==method].sort_values('date')
        assert daily.date.tolist()==dates.tolist()
        q=bids[method];assert q.shape==(361,24)
        assert np.isfinite(q).all() and (q>=-1e-5).all() and (q<=1.2*forecast[:,:,0]+1e-5).all()
        clear=q*(lt<=2000)
        cost=delta*clear+1.5*positive*np.maximum(.30*load-q,0)+1.2*negative*np.maximum(q-1.08*load,0)
        cost+=1.1*positive*np.maximum(.20*load-clear,0)+.9*negative*np.maximum(clear-.55*load,0)
        error=float(np.max(abs(-cost.sum(axis=1)-daily.profit.to_numpy())))
        maximum_error=max(error,maximum_error);assert error<1e-4
        row_count+=len(daily)
totals=_workspace.mapped_call(pd.read_csv, [0], run/'formal_baseline_profit_by_scenario.csv').set_index('scenario_id')
diff=totals['rolling_stochastic']-totals['fixed'];n=len(diff)
radius=t.ppf(.975,n-1)*diff.std(ddof=1)/np.sqrt(n)
summary=dict(complete_scenarios=50,score_start=str(dates[0]),score_end=str(dates[-1]),scored_days=361,
    audited_method_days=row_count,maximum_settlement_difference_CNY=maximum_error,
    paired_stochastic_minus_fixed=dict(mean=float(diff.mean()),ci95_low=float(diff.mean()-radius),ci95_high=float(diff.mean()+radius),
        positive_scenarios=int((diff>0).sum()),n=n),
    adaptive_status={method:dict(completed_trajectories=len(list((run/'results/formal').glob(f'{method}_*.csv'))),
        expected_trajectories=50) for method in ('with_attribution','without_attribution')},
    initial_attribution_reports=len(list((run/'adaptive/formal').glob('*/with_attribution/week_007/attribution_report.txt'))),
    initial_nonattribution_feedback=len(list((run/'adaptive/formal').glob('*/without_attribution/week_007/historical_feedback.json'))),
    interval_scope='Conditional on this fixed historical path and the synthetic scenario generator; not market-wide future-profit uncertainty')
assert summary['initial_attribution_reports']==summary['initial_nonattribution_feedback']==50
(run/'result_audit.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
print(json.dumps(summary,ensure_ascii=False,indent=2))
