"""Inspect frozen internal outcomes, without executing policies or optimizers."""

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
from diagnose_fourteen_vs_seven_records import BASE, OUT, GROUPS, BRANCHES

def main():
    rows=[]
    with _workspace.mapped_call(np.load, [0], BASE/'truth.npz') as z:actual=z['actual'];dates=z['dates'].astype(str)
    for group,root in GROUPS.items():
        for branch in BRANCHES:
            for sid in range(1,51):
                with _workspace.mapped_call(np.load, [0], BASE/f'scenarios/formal/formal_{sid:03d}.npz') as z:forecast=z['forecast']
                for aw in range(1,52):
                    w=aw+(group=='seven');idx=14+(aw-1)*7;date=dates[idx]
                    path=root/branch/f'{sid:03d}'/f'week_{w:02d}'
                    with _workspace.mapped_call(np.load, [0], path/f'deployment_{date}_solver_inputs.npz') as z:
                        current=z['current'];x=z['outcomes'];weights=z['weights'];cap=bool(z['capped'])
                        weights=np.ones(len(x))/len(x) if len(weights)==0 else weights/weights.sum()
                        same=np.all(np.isclose(x,current[None],rtol=0,atol=1e-9),axis=(1,2))
                        mean=np.average(x,axis=0,weights=weights)
                        var=np.average((x-mean)**2,axis=0,weights=weights)
                        errors=actual[idx-7:idx]-forecast[idx-7:idx]
                        # Compare internal within-hour dispersion to the same seven historical residual days.
                        ratio=np.divide(actual[idx-7:idx,:,0],forecast[idx-7:idx,:,0],out=np.ones((7,24)),where=forecast[idx-7:idx,:,0]>1e-9)
                        hist_load_sd=np.std(ratio,axis=0)*current[:,0]
                        hist_da_sd=np.std(errors[:,:,2],axis=0)
                        completed=json.loads((path/'completed.json').read_text())
                        rows.append(dict(group=group,branch=branch,scenario_id=sid,aligned_week=aw,date=date,
                            accepted=completed['accepted'],internal_count=len(x),effective_weight_count=1/np.sum(weights**2),
                            capped=cap,raw_forecast_mass=float(weights[same].sum()),
                            internal_load_sd_mean=float(np.sqrt(var[:,0]).mean()),internal_da_sd_mean=float(np.sqrt(var[:,2]).mean()),
                            history_load_sd_mean=float(hist_load_sd.mean()),history_da_sd_mean=float(hist_da_sd.mean()),
                            da_sd_ratio=float(np.sqrt(var[:,2]).mean()/hist_da_sd.mean()) if hist_da_sd.mean()>1e-9 else None,
                            load_sd_ratio=float(np.sqrt(var[:,0]).mean()/hist_load_sd.mean()) if hist_load_sd.mean()>1e-9 else None,
                            load_calibration_mean=float((mean[:,0]-current[:,0]).mean()),
                            lt_calibration_mean=float((mean[:,1]-current[:,1]).mean()),da_calibration_mean=float((mean[:,2]-current[:,2]).mean()),
                            negative_price_outcome_hours=int((x[:,:,1:]<0).any(axis=2).sum()),total_outcome_hours=len(x)*24,
                            current_matches_frozen_forecast=bool(np.array_equal(current,forecast[idx])),
                            upper_matches_frozen_forecast=bool(np.array_equal(z['upper'],1.2*forecast[idx,:,0]))))
            print('read inputs',group,branch,flush=True)
    df=pd.DataFrame(rows);df.to_csv(OUT/'weekly_first_deployment_internal_outcomes.csv',index=False)
    accepted=df[df.accepted]
    summary=accepted.groupby(['group','branch']).agg(count=('accepted','size'),internal_count_median=('internal_count','median'),
        internal_count_min=('internal_count','min'),internal_count_max=('internal_count','max'),raw_forecast_mass_median=('raw_forecast_mass','median'),
        effective_weight_count_median=('effective_weight_count','median'),da_sd_ratio_median=('da_sd_ratio','median'),load_sd_ratio_median=('load_sd_ratio','median'),
        raw_mass_positive=('raw_forecast_mass',lambda x:int((x>1e-9).sum())),negative_price_outcome_hours=('negative_price_outcome_hours','sum'),
        total_outcome_hours=('total_outcome_hours','sum'))
    summary.to_csv(OUT/'internal_outcome_summary_accepted.csv')
    (OUT/'input_identity_check.json').write_text(json.dumps(dict(sample='first deployment date of each of 51 updates, all 50 cases, both branches, both groups',
        n=len(df),all_current_equal=bool(df.current_matches_frozen_forecast.all()),all_upper_equal=bool(df.upper_matches_frozen_forecast.all()),
        no_policy_execution=True,no_optimizer_calls=True),indent=2))
    print(summary.to_string())

if __name__=='__main__':main()
