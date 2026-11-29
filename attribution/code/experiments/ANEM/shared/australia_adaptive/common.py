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
import sys,json,importlib.util,contextlib,io
import numpy as np
ROOT=_workspace.WorkspacePath(_workspace.PROJECT_ROOT)
OUT=(ROOT / _workspace.resolve_path('code/attribution/results/ANEM/shared/australia_adaptive_v1'))
import os as _run_environment
if _run_environment.environ.get('APEN_EXPERIMENT_OUTPUT'):
    OUT = Path(_run_environment.environ['APEN_EXPERIMENT_OUTPUT']).resolve()
BASE=(ROOT / _workspace.resolve_path('code/attribution/results/ANEM/shared/australia_rolling_v2'))
BRANCHES=('without_attribution','with_attribution')
ASSETS=('thermal','battery')
BLOCKS=('00-06','06-12','12-18','18-24')
COLS=['RRP','RAISE6SECRRP','LOWER6SECRRP','RAISE60SECRRP','LOWER60SECRRP','RAISE5MINRRP','LOWER5MINRRP','RAISEREGRRP','LOWERREGRRP','RAISE1SECRRP','LOWER1SECRRP']
def load(name,path):
    spec=_workspace.mapped_call(importlib.util.spec_from_file_location, [1], name,path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
V2=load('au_v2_immutable',(ROOT / _workspace.resolve_path('code/attribution/code/experiments/ANEM/shared/market_models.py')))
THERMAL=load('au_adaptive_thermal',Path(__file__).parent/'thermal_model.py')
BATT=load('au_adaptive_batt',Path(__file__).parent/'battery_model.py')
plain=V2.plain;write=V2.write
def read(path):return json.loads(Path(path).read_text())
def folder(asset,branch,week):return OUT/asset/branch/f'week_{week:02d}'
def data():
    with _workspace.mapped_call(np.load, [0], OUT/'aligned_inputs.npz') as z:return z['forecast_energy'],z['actual'],z['dates']
def bounds(week):
    start=14+7*(week-1);return start,min(start+7,379)
def validate(d):
    sc=np.asarray(d['scenarios'],float);w=np.asarray(d.get('weights',np.full(len(sc),1/len(sc))),float)
    assert sc.ndim==2 and sc.shape[1]==48 and 1<=len(sc)<=7 and np.isfinite(sc).all()
    assert w.shape==(len(sc),) and np.isfinite(w).all() and w.min()>=0 and abs(w.sum()-1)<1e-10
    options=d.get('options',{});assert not set(options)-{'risk_weight','tail_mass','startup_premium','throughput_premium'}
    assert 0<=options.get('risk_weight',0)<=2 and .1<=options.get('tail_mass',.25)<=.5
    assert 0<=options.get('startup_premium',0)<=1 and 0<=options.get('throughput_premium',0)<=100
    return dict(scenarios=np.clip(sc,-1000,20300),weights=w,options=options)
def policy(path):return load('saved_policy',path).build_distribution
def solve(asset,d,fcas,path=None):
    d=validate(d);sc=d['scenarios'];w=d['weights'];o=d['options']
    # Exact baseline adapter: no reconstruction or extra optimization differences.
    if not any(o.get(k,0) for k in ('risk_weight','startup_premium','throughput_premium')):
        x=sc if np.array_equal(w,np.full(len(sc),1/len(sc))) else (w@sc)[None]
        r=V2.solve(asset,x,fcas,path);r['planning_penalty_aud']=0.;return r
    mean=w@sc
    if asset=='thermal':return THERMAL.thermal(mean,fcas,path,sc,w,o)
    bc=V2.BASE.bc_battery(mean,fcas);bc.update(scenarios=sc,weights=w,options=o)
    if path:bc['model_path']=str(path)
    with contextlib.redirect_stdout(io.StringIO()):return BATT.solve_bess_bidding(bc)
def settle(asset,r,a):return V2.settle(asset,r,a)
def components(asset,cash):
    c=cash['components']
    if asset=='thermal':return dict(energy=c['spot_revenue_actual'],fcas=c['fcas_revenue_actual'],operating_cost=-c['variable_cost_pwl'],startup_cost=-c['startup_cost'],profit=cash['profit_aud'])
    return dict(energy=c['energy_revenue_aud'],fcas=c['fcas_revenue_aud'],operating_cost=-c['degradation_cost_aud'],startup_cost=0.,profit=cash['profit_aud'])
BASE_CODE='''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    return dict(scenarios=baseline_scenarios.copy(), weights=np.full(len(baseline_scenarios),1/len(baseline_scenarios)), options={})
'''
