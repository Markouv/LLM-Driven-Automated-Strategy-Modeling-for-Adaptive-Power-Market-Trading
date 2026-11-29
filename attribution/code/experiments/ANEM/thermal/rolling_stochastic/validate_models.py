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
import numpy as np,contextlib,io
from attribution.code.experiments.ANEM.shared.market_models import ROOT,ARCHIVED_INPUTS,PARAMS,load,thermal,write
OUT=(ROOT / _workspace.resolve_path('code/attribution/results/ANEM/shared/australia_rolling_v2'))
def main():
 global OUT
 import argparse
 parser=argparse.ArgumentParser();parser.add_argument('--run-dir',type=Path,required=True);args=parser.parse_args();OUT=args.run_dir.resolve()
 original=load('au_thermal_full',(ROOT / _workspace.resolve_path('code/attribution/results/ANEM/shared/australia_rolling_v1/source_snapshot/thermal_model.py')));tests=[]
 with _workspace.mapped_call(np.load, [0], OUT/'aligned_inputs.npz') as z:
  for date in ['2025-02-08','2025-07-15','2026-01-15']:
   i=list(z['dates']).index(date)
   for alpha in [0.,1.]:
    sc=np.clip(z['forecast_energy'][i][None]+alpha*(z['actual'][i-7:i,:,0]-z['forecast_energy'][i-7:i]),-1000,20300)
    bc=dict(P_E_hat=sc.mean(0),clearing_price=sc.min(0),P_AS_hat=z['actual'][i,:,1:],unit_params=PARAMS,P_MPC=20300.,P_MFP=-1000.)
    with contextlib.redirect_stdout(io.StringIO()):a=original.solve_joint_bidding_strategy(bc);b=thermal(sc.mean(0),bc['P_AS_hat'])
    tolerance=max(.1,abs(a['objective'])*2e-4);err=abs(a['objective']-b['objective']);assert err<=tolerance,(date,alpha,err,tolerance)
    tests.append(dict(date=date,alpha=alpha,old_objective=a['objective'],compact_objective=b['objective'],difference=err,allowed_original_mip_tolerance=tolerance));print(date,alpha,err,flush=True)
 write(OUT/'model_equivalence.json',dict(status='passed',tests=tests,note='Both original and compact use original relative MIP gap 1e-4. Physical domains and optimum agree within solver bounds; deterministic quotation representative differs.'))
if __name__=='__main__':main()
