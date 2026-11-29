"""Audit every selection window, every historical solve and every deployment."""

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
from models import ROOT,PARAMS,write,solve,settle
OUT=(ROOT / _workspace.resolve_path('code/attribution/results/ANEM/shared/australia_rolling_v2'))
GRID=(0.,.25,.5,1.)
def eq(x,y,tol=1e-4):
 e=float(np.max(np.abs(np.asarray(x)-np.asarray(y))));assert e<=tol,e;return e

def verify(asset,r,sc,actual,cash):
 cert=r['solver'];assert cert['backend']=='Gurobi' and cert['status']==2 and cert['gap']<=1.0001e-4
 if asset=='battery':
  D,C,A,E,U=[np.array(r[k]) for k in ['P_d','P_c','A','E','u']];eq(U,np.round(U));ri=[0,2,4,6,8];li=[1,3,5,7,9]
  assert D.min()>=-1e-5 and C.min()>=-1e-5 and A.min()>=-1e-5
  assert (D<=50*U+1e-4).all() and (C<=50*(1-U)+1e-4).all()
  assert (D+A[:,ri].sum(1)<=50+1e-4).all() and (C+A[:,li].sum(1)<=50+1e-4).all()
  assert (A[:,ri]<=50-D[:,None]+1e-4).all() and (A[:,li]<=C[:,None]+1e-4).all()
  tau=np.array([1/3600,1/3600,6/3600,6/3600,1/60,1/60,1/12,1/12,1/12,1/12])
  eq(E,np.r_[25,E[:-1]]+.5*(.93*C-D/.93)-(A[:,ri]*tau[ri]).sum(1)/.93)
  assert E.min()>=5-1e-4 and E.max()<=50+1e-4
  base=.5*np.sum(A*actual[:,1:])-10*np.sum(D+C)
  expected=.5*.9762*np.dot(D-C,sc.mean(0))+base;money=.5*.9762*np.dot(D-C,actual[:,0])+base
  saved_cost_expected=expected;objective_scale=.5*.9762*np.sum(np.abs((D-C)*sc.mean(0)))+.5*np.sum(np.abs(A*actual[:,1:]))+10*np.sum(D+C)
 else:
  money=0.;expected=0.;saved_cost_expected=0.;objective_scale=0.
  for uid,u in r['units'].items():
   p=PARAMS[uid];Q,A,U,V,W=[np.array(u[k]) for k in ['Q_E','Q_AS','u','v','w']];lo,hi=p['Q_E_min'],p['Q_E_max'];ri=[0,2,4,6,8];li=[1,3,5,7,9]
   for value in [Q,A,U,V,W]:eq(value,np.round(value))
   assert (Q>=lo*U-1e-4).all() and (Q<=hi*U+1e-4).all() and A.min()>=-1e-4
   assert (A<=np.array(p['R_f_max'])*U[:,None]+1e-4).all()
   assert (A[:,ri]<=p['R_up']*np.array(p['tau_f'])[ri]+1e-4).all() and (A[:,li]<=p['R_dn']*np.array(p['tau_f'])[li]+1e-4).all()
   assert (Q+A[:,ri].sum(1)<=hi*U+1e-4).all() and (Q-A[:,li].sum(1)>=lo*U-1e-4).all()
   assert (np.diff(Q)<=30*p['R_up']+1e-4).all() and (-np.diff(Q)<=30*p['R_dn']+1e-4).all()
   eq(V-W,U-np.r_[1,U[:-1]]);assert (V+W<=1+1e-4).all()
   for t in range(48):
    assert V[max(0,t-7):t+1].sum()<=U[t]+1e-4
    assert W[max(0,t-15):t+1].sum()<=1-U[t]+1e-4
   eq(u['Q_self'],Q);eq(u['Q_off'],Q);eq(u['Q_load'],np.zeros(48));eq(np.array(u['q_off']).sum(1),Q);eq(np.array(u['q_AS']).sum(1),A)
   assert u['p_off'][0]==-1000*p['LF'];eq(u['p_AS'],np.zeros((10,10)))
   actual_q=np.array(cash['units'][uid]['cleared_Q_E']);actual_a=np.array(cash['units'][uid]['cleared_Q_AS'])
   knots=np.linspace(0,hi,13);cost=.5*((3.5/.9762)*(11.8*knots-.0095*knots**2+1.5e-5*knots**3)+4*knots);startup=298*hi*V.sum()
   energy=.5*.9762*Q*sc.mean(0);fcas=.5*A*actual[:,1:];independent_cost=np.interp(Q,knots,cost).sum()
   expected+=energy.sum()+fcas.sum()-independent_cost-startup
   saved_cost_expected+=energy.sum()+fcas.sum()-u['variable_cost']-u['startup_cost']
   objective_scale+=np.abs(energy).sum()+np.abs(fcas).sum()+independent_cost+startup
   money+=.5*.9762*np.dot(actual_q,actual[:,0])+.5*np.sum(actual_a*actual[:,1:])-np.interp(actual_q,knots,cost).sum()-startup
 # Independently interpolated PWL costs may differ by cents from Gurobi's
 # saved costs. Scale the numerical check by gross cash terms: net profit
 # can be close to zero after cancellation of million-AUD revenues/costs.
 # Separately require saved-cost objective arithmetic and actual cash to
 # agree within 0.001 AUD. This changes no solver result or selection.
 eq(saved_cost_expected,r['objective'],.001)
 return eq(expected,r['objective'],max(.02,1e-7*objective_scale)),eq(money,cash['profit_aud'],.001)

def main():
 global OUT
 import argparse
 parser=argparse.ArgumentParser();parser.add_argument('--through');parser.add_argument('--run-dir',type=Path,default=OUT);args=parser.parse_args();OUT=args.run_dir.resolve()
 if not args.through:assert (OUT/'execution_completion.json').exists()
 count=0;validation_count=0;max_obj=0.;max_cash=0.;replays=[]
 with _workspace.mapped_call(np.load, [0], OUT/'aligned_inputs.npz') as data:
  f=data['forecast_energy'];a=data['actual'];dates=data['dates']
  for asset in ['thermal','battery']:
   for i,date in enumerate(dates):
    if date<'2025-02-01' or (args.through and date>args.through):continue
    dest=OUT/asset/date;sel=json.loads((dest/'selection.json').read_text());start=i-7
    assert sel['history_dates']==list(dates[start:i]) and sel['validation_dates']==list(dates[i-4:i])
    scores=[]
    for strength in GRID:
     vals=[]
     for j in range(i-4,i):
      p=dest/'validation'/dates[j]/('alpha_'+str(strength))
      with _workspace.mapped_call(np.load, [0], p/'inputs.npz') as z:
       eq(z['forecast'],f[j],0);eq(z['history_forecast'],f[start:j],0);eq(z['history_actual'],a[start:j],0);eq(z['actual'],a[j],0);assert np.array_equal(z['history_dates'],dates[start:j]);assert dates[j]<date
       raw=f[j][None]+strength*(a[start:j,:,0]-f[start:j]);eq(z['raw_energy_scenarios'],raw,0);sc=np.clip(raw,-1000,20300);eq(z['energy_scenarios'],sc,0);eq(z['weights'],np.full(len(sc),1/len(sc)),0)
      r=json.loads((p/'result.json').read_text());cash=json.loads((p/'settlement.json').read_text());e,c=verify(asset,r,sc,a[j],cash);max_obj=max(max_obj,e);max_cash=max(max_cash,c);vals.append(cash['profit_aud']);assert (p/'model.lp').exists();validation_count+=1
     expected=sel['candidates'][len(scores)];assert expected['alpha']==strength;eq(expected['profits_aud'],vals,1e-7);eq(expected['sum_profit_aud'],sum(vals),1e-6);scores.append(sum(vals))
    selected=next(alpha for alpha,s in zip(GRID,scores) if s>=max(scores)-.01);assert selected==sel['selected_alpha']
    with _workspace.mapped_call(np.load, [0], dest/'inputs.npz') as z:
     assert float(z['alpha'])==selected;eq(z['forecast_energy'],f[i],0);eq(z['actual'],a[i],0);eq(z['history_forecast'],f[start:i],0);eq(z['history_actual'],a[start:i],0);assert np.array_equal(z['history_dates'],dates[start:i]);eq(z['weights'],np.full(7,1/7),0)
     raw=f[i][None]+selected*(a[start:i,:,0]-f[start:i]);sc=np.clip(raw,-1000,20300);eq(z['raw_energy_scenarios'],raw,0);eq(z['energy_scenarios'],sc,0)
    r=json.loads((dest/'result.json').read_text());cash=json.loads((dest/'settlement.json').read_text());e,c=verify(asset,r,sc,a[i],cash);max_obj=max(max_obj,e);max_cash=max(max_cash,c);assert (dest/'model.lp').exists();count+=1
    done=json.loads((dest/'completed.json').read_text());eq(done['profit_aud'],cash['profit_aud']);assert done['selected_alpha']==selected
    if date in ['2025-02-08','2025-07-15','2026-01-15']:
     new=solve(asset,sc,a[i,:,1:]);new_cash=settle(asset,new,a[i]);err=0.
     if asset=='thermal':
      for uid in PARAMS:
       for k in ['Q_E','Q_AS','u','v','w']:err=max(err,eq(new['units'][uid][k],r['units'][uid][k],.001))
     else:
      for k in ['P_d','P_c','A','E','u']:err=max(err,eq(new[k],r[k],.001))
     replays.append(dict(asset=asset,date=str(date),action_error=err,profit_error_aud=eq(new_cash['profit_aud'],cash['profit_aud'],.001),objective_error_aud=eq(new['objective'],r['objective'],.02)))
    if count%100==0:print('Audited deployments',count,'validation',validation_count,flush=True)
 expected=2*sum(d>='2025-02-01' and (not args.through or d<=args.through) for d in dates)
 assert count==expected and validation_count==16*expected
 result=dict(status='passed',deployment_days=count,validation_solves=validation_count,selection_cases=count,max_objective_reconstruction_error_aud=max_obj,max_independent_cash_error_aud=max_cash,saved_cost_objective_tolerance_aud=.001,independent_objective_tolerance='max(0.02 AUD, 1e-7 times sum of absolute energy/FCAS revenues, variable cost, and startup cost)',cold_replays=replays,history_only_parameter_selection=True,ranking_used_for_selection=False,external_api_calls=0)
 write(OUT/(('partial_audit_'+args.through+'.json') if args.through else 'audit.json'),result);print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
