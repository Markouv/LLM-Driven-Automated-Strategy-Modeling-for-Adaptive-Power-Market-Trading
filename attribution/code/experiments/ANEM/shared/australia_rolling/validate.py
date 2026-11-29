"""Check exact band reduction against the unreduced legacy Gurobi formulation."""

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

import contextlib,json
Path = _workspace.WorkspacePath
import numpy as np
from run import OUT,module,write,DATES

def main():
 global OUT
 import argparse
 parser=argparse.ArgumentParser();parser.add_argument('--run-dir',type=Path,default=OUT);args=parser.parse_args();OUT=args.run_dir.resolve()
 code=module('validate_thermal',Path(__file__).parent/'thermal_model.py')
 unit=json.loads((OUT/'thermal_unit_params.json').read_text())
 tests=[]
 with _workspace.mapped_call(np.load, [0], OUT/'aligned_inputs.npz') as z:
  for date in ['2025-02-08','2025-07-15','2026-01-15']:
   i=list(z['dates']).index(date);fore=z['forecast_energy'][i];a=z['actual'][i]
   for mode in ['point','seven']:
    hist=np.arange(i-7,i);sc=fore[None] if mode=='point' else fore[None]+z['actual'][hist,:,0]-z['forecast_energy'][hist]
    bc=dict(P_E_hat=sc.mean(0),clearing_price=sc.min(0),P_AS_hat=a[:,1:],unit_params={'BW01':unit['BW01']},P_MPC=20300.,P_MFP=-1000.)
    outputs=[]
    for reduced in [False,True]:
     bc['reduce_bands']=reduced
     with (OUT/f'validation_{date}_{mode}_{reduced}.txt').open('w') as f,contextlib.redirect_stdout(f):r=code.solve_joint_bidding_strategy(bc)
     outputs.append(r['objective'])
    error=abs(outputs[0]-outputs[1]);tol=max(.1,abs(outputs[0])*2e-4)
    assert error<=tol,(date,mode,outputs)
    tests.append(dict(date=date,mode=mode,unreduced_objective=outputs[0],reduced_objective=outputs[1],difference=error,allowed_mip_tolerance=tol))
    write(OUT/'model_validation.json',dict(status='in_progress',tests=tests));print(date,mode,outputs,flush=True)
 write(OUT/'model_validation.json',dict(status='passed',tests=tests,scope='one unit, three prespecified dates, single- and seven-scenario models; original MIP relative gap 1e-4'))
if __name__=='__main__':main()
