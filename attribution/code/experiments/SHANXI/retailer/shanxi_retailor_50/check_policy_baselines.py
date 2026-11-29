"""Recompute unchanged baseline models and check the saved perfect-information bound."""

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
import numpy as np
import pandas as pd
from run_policy_replay import OUT,BRANCHES,data,folder,jwrite
from policy_replay_support import fixed,expected_cap
from scenarios import DEFAULT_RUN
from trading import parameters,settle,validate_decision


def main():
    rows=[];errors=[];min_oracle_gap=np.inf;paired=[]
    oracle=_workspace.mapped_call(pd.read_csv, [0], DEFAULT_RUN/'groundtruth_reference_daily.csv')
    for sid in range(1,51):
        f,a,dates=data(sid);old=_workspace.mapped_call(pd.read_csv, [0], DEFAULT_RUN/f'results/formal/baselines_{sid:03d}.csv')
        for d in range(7,28):
            p=parameters(f[d],f[d-7:d],a[d-7:d]);outcomes=np.maximum(f[d][None]+a[d-7:d]-f[d-7:d],0)
            for name,result in [('fixed',fixed(p)),('rolling_stochastic',expected_cap(f[d],p['bid_quantity_upper_bound'],outcomes))]:
                validate_decision(result,p);value=settle(result,a[d])['profit']
                reference=old.loc[(old.date==str(dates[d]))&(old.method==name),'profit'].item()
                errors.append(abs(value-reference));assert errors[-1]<1e-4
                rows.append(dict(scenario_id=sid,date=str(dates[d]),method=name,profit=value))
        totals={}
        for branch in BRANCHES:
            frame=pd.concat([_workspace.mapped_call(pd.read_csv, [0], folder(branch,sid,w)/'realized_daily.csv') for w in (1,2,3)])
            truth=oracle[oracle.scenario_id==sid].set_index('date').profit
            for _,r in frame.iterrows():min_oracle_gap=min(min_oracle_gap,truth[r.date]-r.profit)
            totals[branch]=float(frame.profit.sum())
        paired.append(dict(scenario_id=sid,difference=totals['with_attribution']-totals['without_attribution']))
    assert min_oracle_gap>=-1e-4
    pd.DataFrame(rows).to_csv(OUT/'baseline_recomputed_daily.csv',index=False)
    rep=dict(status='passed',baseline_day_models_recomputed=len(rows),maximum_difference_to_original_archive_cny=max(errors),
        all_adaptive_daily_profits_below_common_constraint_groundtruth=True,minimum_groundtruth_gap_cny=min_oracle_gap,
        attribution_losing_scenarios=[r for r in paired if r['difference']<-.01],external_api_calls=0)
    jwrite(OUT/'baseline_and_oracle_checks.json',rep);print(json.dumps(rep,indent=2))


if __name__=='__main__':main()
