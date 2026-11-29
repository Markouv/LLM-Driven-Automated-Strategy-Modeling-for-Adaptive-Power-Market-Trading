"""Reproducible mixed forecast-error trajectories for the Shanxi retailer study.

Scenario labels and latent parameters are diagnostic outputs, never strategy inputs.
The reference distribution is synthetic and conditional on the archived LT lineage.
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
from functools import lru_cache
import json
Path = _workspace.WorkspacePath

import numpy as np
import pandas as pd
from scipy.signal import lfilter

ROOT = _workspace.WorkspacePath(_workspace.PROJECT_ROOT)
DEFAULT_RUN = (ROOT / _workspace.resolve_path('code/attribution/results/SHANXI/retailer/baseline_and_reference'))
VARIABLES = ('Q', 'LT', 'DA')
CONFIG = dict(seed=20261121, start='2024-07-07', end='2025-07-09', scenarios=50,
              stages=8, min_stage_days=20, max_stage_days=65, ramp_days=[3,10],
              jitter=[.8,1.2], pulses=2, pulse_days=[1,3], pulse_gap_days=7,
              bias_pulse_multiplier=2, sd_pulse_multiplier=2,
              innovation_df=5, ar_rho=.05, noise_burnin=1000,
              forecast_floor=[0.,0.,0.], historical_window_days=7,
              adaptive_update_days=7, update_trigger='fixed_weekly',
              internal_stochastic_scenarios='all 7 preceding daily joint additive residual blocks, equally weighted',
              confidence_level=.95, confidence_method='Student t interval for mean cumulative profit across independent full trajectories',
              profit_definition='negative original total_settlement; incremental trading profit, excludes fixed retail sales revenue',
              calibration='original synthetic forecasts, not real forecast-error observations')
EVENTS = [
    ('E1',(0,),True,False,False), ('E2',(1,),True,False,False),
    ('E3',(2,),False,True,False), ('E4',(0,),False,True,True),
    ('E5',(1,),False,True,True), ('E6',(0,2),True,True,False),
    ('E7',(0,1,2),True,True,True),
]

def load_truth():
    rows=[]
    data_root=(ROOT / _workspace.resolve_path('code/data/market_data/SHANXI'))
    for day in pd.date_range(CONFIG['start'],CONFIG['end'],freq='D'):
        key=day.strftime('%Y%m%d')
        q=_workspace.mapped_call(pd.read_csv, [0], data_root/f'load/{key[:6]}/{key}.csv')
        lt=_workspace.mapped_call(pd.read_csv, [0], data_root/f'zhongchangqi/{key[:6]}/{key}.csv')
        da=_workspace.mapped_call(pd.read_csv, [0], data_root/f'price/{key[:6]}/{key}.csv')
        assert len(q)==len(lt)==len(da)==24, key
        # Every file's observation ordering must match before positional alignment.
        times=[pd.to_datetime(frame['datetime']).tolist() for frame in (q,lt,da)]
        assert times[0]==times[1]==times[2], key
        assert times[0]==pd.date_range(day,periods=24,freq='h').tolist(), key
        vals=np.column_stack([q['load(MW)'],lt['price'],da['da_price']])
        assert np.isfinite(vals).all() and (vals[:,0]>0).all(), key
        rows.append(vals)
    return np.stack(rows), pd.date_range(CONFIG['start'],CONFIG['end'],freq='D')

@lru_cache(None)
def count_durations(n,total):
    if n==0:return int(total==0)
    if total<n*CONFIG['min_stage_days'] or total>n*CONFIG['max_stage_days']:return 0
    return sum(count_durations(n-1,total-v) for v in range(CONFIG['min_stage_days'],CONFIG['max_stage_days']+1))

def draw_durations(rng,total):
    durations=[]
    for n in range(CONFIG['stages'],0,-1):
        values=np.arange(CONFIG['min_stage_days'],CONFIG['max_stage_days']+1)
        counts=np.array([count_durations(n-1,total-int(v)) for v in values],dtype=float)
        v=int(rng.choice(values,p=counts/counts.sum()))
        durations.append(v);total-=v
    assert total==0
    return durations

def generate_one(truth,reference,namespace,scenario_id):
    ns={'dev':100,'formal':200}[namespace]
    streams=[np.random.default_rng(np.random.SeedSequence([CONFIG['seed'],ns,scenario_id,k])) for k in range(4)]
    calendar_rng,param_rng,noise_rng,pulse_rng=streams
    anchors=np.array([[[a[k] for k in ('light','medium','heavy')] for a in reference['anchors'] if a['variable']==j] for j in VARIABLES])
    total_days=len(truth);T=total_days*24
    durations=draw_durations(calendar_rng,total_days)
    bounds=np.cumsum([0]+durations)
    event_order=calendar_rng.permutation(7)
    mu=np.zeros((T,3));sd=np.zeros_like(mu);stage_id=np.zeros(T,dtype=np.int16)
    mu_state=np.zeros(3,dtype=int);sd_state=np.ones(3,dtype=int)
    current_mu=np.zeros(3);current_sd=anchors[:,1,1].copy()
    event_log=[];ramps=[0]*8
    for k in range(8):
        start,end=int(bounds[k])*24,int(bounds[k+1])*24
        old_mu=current_mu.copy();old_sd=current_sd.copy()
        ramp=0
        if k:
            eid,variables,change_mu,change_sd,gradual=EVENTS[int(event_order[k-1])]
            if gradual:ramp=int(calendar_rng.integers(3,11))
            ramps[k]=ramp
            for j in variables:
                if change_mu:
                    states=[a for a in range(-3,4) if a!=mu_state[j]]
                    state=int(param_rng.choice(states));mu_state[j]=state
                    current_mu[j]=0. if state==0 else np.sign(state)*anchors[j,0,abs(state)-1]*param_rng.uniform(.8,1.2)
                if change_sd:
                    state=int(param_rng.choice([a for a in range(3) if a!=sd_state[j]]));sd_state[j]=state
                    current_sd[j]=anchors[j,1,state]*param_rng.uniform(.8,1.2)
            event_log.append(dict(event=eid,start_day=int(bounds[k]),stage=k+1,variables=[VARIABLES[j] for j in variables],
                                  change_bias=change_mu,change_sd=change_sd,ramp_days=ramp,
                                  old_mu=old_mu.tolist(),new_mu=current_mu.tolist(),old_sd=old_sd.tolist(),new_sd=current_sd.tolist()))
        w=np.ones(end-start) if not ramp else np.clip(np.arange(end-start)/(24*ramp-1),0,1)
        mu[start:end]=old_mu[None,:]*(1-w[:,None])+current_mu[None,:]*w[:,None]
        sd[start:end]=np.exp(np.log(old_sd)[None,:]*(1-w[:,None])+np.log(current_sd)[None,:]*w[:,None])
        stage_id[start:end]=k+1
    pulses=[]
    for kind in ('bias','volatility'):
        length=int(pulse_rng.integers(1,4));variable=int(pulse_rng.integers(0,3))
        eligible=[]
        for k in range(8):
            if pulses and pulses[0]['stage']==k+1:continue
            lo=int(bounds[k])+ramps[k]+7;hi=int(bounds[k+1])-7-length
            eligible.extend((k,d) for d in range(lo,hi+1))
        assert eligible,'No eligible pulse placement'
        k,day=eligible[int(pulse_rng.integers(len(eligible)))];a,b=day*24,(day+length)*24
        if kind=='bias':
            magnitude=float(pulse_rng.choice([-1,1]))*2*anchors[variable,0,1]
            mu[a:b,variable]+=magnitude
        else:
            magnitude=2.;sd[a:b,variable]*=magnitude
        pulses.append(dict(kind=kind,stage=k+1,start_day=day,duration_days=length,variable=VARIABLES[variable],magnitude=magnitude))
    R=np.asarray(reference['correlation']);nu=CONFIG['innovation_df'];rho=CONFIG['ar_rho'];burn=CONFIG['noise_burnin']
    innovation=noise_rng.normal(size=(T+burn,3))@np.linalg.cholesky(R).T
    innovation*=np.sqrt((nu-2)/noise_rng.chisquare(nu,size=T+burn))[:,None]
    noise=lfilter([np.sqrt(1-rho*rho)],[1,-rho],innovation,axis=0)[burn:]
    error_raw=mu+sd*noise
    actual=truth.reshape(T,3)
    forecast_raw=actual+error_raw
    forecast_raw[:,0]=actual[:,0]*(1+error_raw[:,0])
    forecast=np.maximum(forecast_raw,np.array(CONFIG['forecast_floor']))
    clip=forecast_raw<0
    error_post=forecast-actual;error_post[:,0]/=actual[:,0]
    diagnostics=[]
    for j,var in enumerate(VARIABLES):
        diagnostics.append(dict(scenario_id=scenario_id,namespace=namespace,variable=var,
            error_unit='relative_fraction' if j==0 else 'CNY/MWh',
            mean_raw=float(error_raw[:,j].mean()),mean_post=float(error_post[:,j].mean()),
            sd_raw=float(error_raw[:,j].std(ddof=1)),sd_post=float(error_post[:,j].std(ddof=1)),
            clip_count=int(clip[:,j].sum()),clip_fraction=float(clip[:,j].mean()),
            forecast_min=float(forecast[:,j].min()),forecast_max=float(forecast[:,j].max())))
    assert np.isfinite(forecast).all() and (sd>0).all()
    metadata=dict(namespace=namespace,scenario_id=scenario_id,durations=durations,events=event_log,pulses=pulses,
                  error_positive='forecast minus actual',generation='offline controlled forecast perturbation')
    arrays=dict(forecast=forecast.reshape(total_days,24,3),mu=mu.reshape(total_days,24,3),
                sigma=sd.reshape(total_days,24,3),error_raw=error_raw.reshape(total_days,24,3),
                clipped=clip.reshape(total_days,24,3),stage_id=stage_id.reshape(total_days,24))
    return arrays,metadata,diagnostics

def generate(run,reference_path,namespace,count):
    run=Path(run);run.mkdir(parents=True,exist_ok=True)
    reference=json.loads(Path(reference_path).read_text())
    truth,dates=load_truth()
    _workspace.mapped_call(np.savez_compressed, [0], run/'truth.npz',actual=truth,dates=np.array(dates.strftime('%Y-%m-%d'),dtype='U10'))
    (run/'reference.json').write_text(json.dumps(reference,ensure_ascii=False,indent=2))
    (run/'config.json').write_text(json.dumps(CONFIG,ensure_ascii=False,indent=2))
    folder=run/'scenarios'/namespace;folder.mkdir(parents=True,exist_ok=True)
    diagnostics=[]
    for sid in range(1,count+1):
        arrays,meta,diag=generate_one(truth,reference,namespace,sid)
        _workspace.mapped_call(np.savez_compressed, [0], folder/f'{namespace}_{sid:03d}.npz',**arrays)
        (folder/f'{namespace}_{sid:03d}.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2))
        diagnostics.extend(diag)
    frame=pd.DataFrame(diagnostics);frame.to_csv(run/f'{namespace}_scenario_diagnostics.csv',index=False)
    print(json.dumps(dict(namespace=namespace,count=count,days=len(dates),hours_per_trajectory=int(truth.shape[0]*24),
                         maximum_clip_fraction=frame.groupby('variable')['clip_fraction'].max().to_dict()),ensure_ascii=False),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--run',type=Path,default=DEFAULT_RUN)
    p.add_argument('--reference',type=Path,required=True);p.add_argument('--namespace',choices=['dev','formal'],required=True)
    p.add_argument('--count',type=int,required=True);a=p.parse_args();generate(a.run,a.reference,a.namespace,a.count)
