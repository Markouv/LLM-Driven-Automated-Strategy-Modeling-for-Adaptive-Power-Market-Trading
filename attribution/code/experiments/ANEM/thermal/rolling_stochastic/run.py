"""Historical-only selection of a preregistered residual calibration strength."""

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
import argparse,json,shutil,platform,importlib.metadata
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import pandas as pd
from attribution.code.experiments.ANEM.shared.market_models import ROOT,ARCHIVED_INPUTS,PARAMS,write,plain,solve,settle
OUT=Path(_workspace.CODE_ROOT / 'outputs/ANEM/thermal/rolling_stochastic')
GRID=(0.,.25,.5,1.)
PRICE_BOUNDS=(-1000.,20300.)

def prepare(out):
 out.mkdir(parents=True,exist_ok=True)
 protocol=dict(status='prepared',asset='thermal',paper_archive='australia_rolling_v2',design_revision_after_v1_inspection=True,period=['2025-02-01','2026-01-31'],days=365,history_days=7,validation_days=4,validation_training_days=[3,4,5,6],calibration_strength_grid=GRID,selection='highest total realized profit over four historical days; within 0.01 AUD choose smaller strength',candidate_prices='clip(current forecast + strength*(historical actual - historical forecast), -1000,20300)',price_bounds_source='original P_MFP and P_MPC constants',fcas='original assumption: actual FCAS known',current_energy_price_used_for_selection=False,ranking_used_for_selection=False,shared_plan=True,terminal_and_initial_states='unchanged',thermal_bid_tie_rule='all-offload band at minimum allowed price; all FCAS quotes zero; independent of current actual energy prices',new_external_api_calls=0,comparison_only_after_completion=True)
 write(out/'protocol.json',protocol)
 for n in ['aligned_inputs.npz','thermal_unit_params.json','environment_versions.json','input_sources.json']:_workspace.mapped_call(shutil.copy2, [0, 1], ARCHIVED_INPUTS/n,out/n)
 snap=out/'source_snapshot';snap.mkdir(exist_ok=True)
 for p in Path(__file__).parent.glob('*.py'):_workspace.mapped_call(shutil.copy2, [0, 1], p,snap/p.name)
 dependencies = snap/'dependencies'; dependencies.mkdir(exist_ok=True)
 for relative in ('utils/code/anem_support.py', 'attribution/code/experiments/ANEM/shared/market_models.py', 'attribution/code/experiments/ANEM/shared/market_audit.py', 'attribution/code/experiments/ANEM/storage/rolling_stochastic/battery_model.py'):
  source = _workspace.CODE_ROOT/relative
  shutil.copy2(source, dependencies/source.name)
 write(out/'selection_freeze.json',dict(grid=GRID,validation_days=4,no_full_period_rank_constraint=True,prior_results_unmodified=True))

def run_case(args):
 asset,i,output=args;out=Path(output)
 if asset != 'thermal': raise ValueError('This entry runs the paper thermal method only.')
 with _workspace.mapped_call(np.load, [0], out/'aligned_inputs.npz') as z:f=z['forecast_energy'];a=z['actual'];dates=z['dates']
 dest=out/asset/str(dates[i]);dest.mkdir(parents=True,exist_ok=True)
 if (dest/'completed.json').exists():return json.loads((dest/'completed.json').read_text())
 start=i-7;assert start>=0
 daily=[]
 for strength in GRID:
  vals=[]
  for j in range(i-4,i):
   assert start<j<i
   vd=dest/'validation'/str(dates[j])/('alpha_'+str(strength));vd.mkdir(parents=True,exist_ok=True)
   if (vd/'completed.json').exists():d=json.loads((vd/'completed.json').read_text())
   else:
    raw=f[j][None]+strength*(a[start:j,:,0]-f[start:j]);sc=np.clip(raw,*PRICE_BOUNDS)
    _workspace.mapped_call(np.savez_compressed, [0], vd/'inputs.npz',forecast=f[j],history_forecast=f[start:j],history_actual=a[start:j],history_dates=dates[start:j],energy_scenarios=sc,raw_energy_scenarios=raw,actual=a[j],weights=np.full(len(sc),1/len(sc)))
    r=solve(asset,sc,a[j,:,1:],vd/'model.lp');cash=settle(asset,r,a[j]);write(vd/'result.json',r);write(vd/'settlement.json',cash)
    d=dict(date=str(dates[j]),alpha=strength,profit_aud=cash['profit_aud'],history_days=j-start,solver=r['solver']);write(vd/'completed.json',d)
   vals.append(d['profit_aud'])
  daily.append(dict(alpha=strength,profits_aud=vals,sum_profit_aud=sum(vals)))
 best=max(x['sum_profit_aud'] for x in daily);selected=next(x for x in daily if x['sum_profit_aud']>=best-.01);strength=selected['alpha']
 selection=dict(date=str(dates[i]),history_dates=dates[start:i],validation_dates=dates[i-4:i],candidates=daily,selected_alpha=strength,selected_before_current_energy_settlement=True,training_window_starts=str(dates[start]))
 write(dest/'selection.json',selection)
 raw=f[i][None]+strength*(a[start:i,:,0]-f[start:i]);sc=np.clip(raw,*PRICE_BOUNDS)
 _workspace.mapped_call(np.savez_compressed, [0], dest/'inputs.npz',forecast_energy=f[i],history_forecast=f[start:i],history_actual=a[start:i],history_dates=dates[start:i],energy_scenarios=sc,raw_energy_scenarios=raw,weights=np.full(7,1/7),actual=a[i],alpha=strength)
 r=solve(asset,sc,a[i,:,1:],dest/'model.lp');cash=settle(asset,r,a[i]);write(dest/'result.json',r);write(dest/'settlement.json',cash)
 write(dest/'history.json',dict(dates=dates[start:i],raw_january_days=int(sum(d<'2025-02-01' for d in dates[start:i])),known_fcas=True))
 d=dict(asset=asset,date=str(dates[i]),profit_aud=cash['profit_aud'],selected_alpha=strength,expected_profit_aud=r['objective'],solver=r['solver'],price_projection_count=int((raw!=sc).sum()),validation_solves=16)
 write(dest/'completed.json',d);return d

def summarize(out):
 rows=[json.loads(p.read_text()) for asset in ['thermal'] for p in sorted((out/asset).glob('*/completed.json'))]
 if not rows:return
 f=pd.DataFrame([{k:v for k,v in d.items() if k!='solver'} for d in rows]);f.to_csv(out/'daily_profit.csv',index=False)
 summary=f.groupby('asset').agg(days=('date','count'),profit_aud=('profit_aud','sum')).reset_index();summary.to_csv(out/'profit_summary.csv',index=False)
 write(out/'progress.json',dict(completed=len(rows),expected=365))
 if len(rows)==365:write(out/'execution_completion.json',dict(status='complete_pending_audit',deployment_days=365,validation_solves=5840,external_api_calls=0))
 print(summary.to_string(index=False),flush=True)

def main():
 p=argparse.ArgumentParser();p.add_argument('action',choices=['prepare','run','summarize']);p.add_argument('--output',type=Path,required=True);p.add_argument('--start',default='2025-02-01');p.add_argument('--end',default='2026-01-31');p.add_argument('--workers',type=int,default=4);args=p.parse_args();out=args.output.resolve()
 if args.action=='prepare':prepare(out);return
 if args.action=='summarize':summarize(out);return
 with _workspace.mapped_call(np.load, [0], out/'aligned_inputs.npz') as z:dates=z['dates'].copy()
 cases=[(asset,i,str(out)) for i,d in enumerate(dates) if args.start<=d<=args.end for asset in ['thermal']]
 with ProcessPoolExecutor(max_workers=args.workers) as pool:
  for n,row in enumerate(pool.map(run_case,cases),1):
   if n%20==0 or n==len(cases):print(json.dumps(dict(done=n,total=len(cases),last_date=row['date'])),flush=True)
 summarize(out)
if __name__=='__main__':main()
