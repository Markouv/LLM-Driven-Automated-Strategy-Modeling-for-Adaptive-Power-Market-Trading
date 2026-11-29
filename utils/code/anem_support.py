"""Shared Australian inputs, serialization and storage boundary conditions."""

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
import importlib.util
import json
import numpy as np
import pandas as pd
ROOT = _workspace.WorkspacePath(_workspace.PROJECT_ROOT)
LEGACY = Path(_workspace.CODE_ROOT / 'attribution/code/strategies/ANEM')
PRICE = Path(_workspace.CODE_ROOT / 'data/market_data/ANEM/PRICE')
COLS = ['RRP','RAISE6SECRRP','LOWER6SECRRP','RAISE60SECRRP','LOWER60SECRRP','RAISE5MINRRP','LOWER5MINRRP','RAISEREGRRP','LOWERREGRRP','RAISE1SECRRP','LOWER1SECRRP']
DATES = pd.date_range('2025-01-25','2026-01-31')

def plain(x):
 if isinstance(x,np.ndarray): return x.tolist()
 if isinstance(x,np.generic): return x.item()
 if isinstance(x,dict): return {str(k):plain(v) for k,v in x.items()}
 if isinstance(x,(list,tuple)): return [plain(v) for v in x]
 return x

def write(p,d):
 p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(plain(d),ensure_ascii=False,indent=2))

def module(name,p):
 s=_workspace.mapped_call(importlib.util.spec_from_file_location, [1], name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def bc_battery(energy,as_price):
 return dict(P_E_hat=energy,P_AS_hat=as_price,P_d_max=50.,P_c_max=50.,E_max=50.,E_min=5.,eta_d=.93,eta_c=.93,E_0=25.,c_deg=20.,LF=.9762,lambda_bar=20300.,lambda_under=-1000.,UEL=np.full(10,50.),LEL=np.zeros(10))

def prepare_inputs(out):
 forecasts=[];actuals=[];data_sources=[]
 for month in pd.period_range('2025-01','2026-01',freq='M'):
  tag=str(month).replace('-','');raw=tag=='202501'
  f=PRICE/f'{tag}average_forcast{("" if raw else "_bias_corrected")}.csv';a=PRICE/f'{tag}.csv'
  ff=_workspace.mapped_call(pd.read_csv, [0], f).set_index('INTERVAL_DATETIME');aa=_workspace.mapped_call(pd.read_csv, [0], a).set_index('SETTLEMENTDATE')
  ff.index=pd.to_datetime(ff.index);aa.index=pd.to_datetime(aa.index)
  forecasts.append(ff['RRP']);actuals.append(aa[COLS]);data_sources.append(dict(month=tag,forecast=str(f),actual=str(a),history_type='raw' if raw else 'offline_corrected'))
 f=pd.concat(forecasts);a=pd.concat(actuals)
 times=pd.date_range(DATES[0],DATES[-1]+pd.Timedelta(hours=23,minutes=30),freq='30min')
 assert f.index.is_unique and a.index.is_unique
 fv=f.loc[times].to_numpy().reshape(-1,48);av=a.loc[times].to_numpy().reshape(-1,48,11)
 assert np.isfinite(fv).all() and np.isfinite(av).all()
 _workspace.mapped_call(np.savez_compressed, [0], out/'aligned_inputs.npz',forecast_energy=fv,actual=av,dates=DATES.strftime('%Y-%m-%d').to_numpy(dtype='U10'))
 write(out/'input_sources.json',data_sources)
 original=module('bw_original_params',LEGACY/'BW/strategy_optimal.py')
 params=original.load_bayswater_unit_params(str((ROOT / _workspace.resolve_path('code/data/market_data/ANEM/NEM Registration and Exemption List_new.xlsx'))),q_min_ratio=170/685,lf=.9762,c_fuel=3.5,e_heat=8.81,c_voc=4.,e_heat_a=11.8,e_heat_b=-.0095,e_heat_c=1.5e-5,r_f_max=np.array([13,13,100,100,200,200,34,34,2,2]),q_en_max_scale=1.,q_en_min_ratio=170/685,tau_f=np.array([.1,.1,1,1,5,5,5,5,1/60,1/60]),c_hot=298.,c_warm=379.,c_cold=549.,mut=8,mdt=16)
 write(out/'thermal_unit_params.json',params)
 write(out/'data_check.json',dict(status='passed',days=372,scored_days=365,values_finite=True,aligned_by_timestamp=True,jan_missing_0101_outside_history=True,external_api_calls=0))
