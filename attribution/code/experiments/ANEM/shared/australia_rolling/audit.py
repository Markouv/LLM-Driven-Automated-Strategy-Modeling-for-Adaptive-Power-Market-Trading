"""Read-only model/data/settlement audit with six saved-input Gurobi replays."""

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

import contextlib,io,json
Path = _workspace.WorkspacePath
import numpy as np
from run import OUT,LEGACY,module,write,bc_battery

def check(a,b,tol=1e-4):
 err=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
 assert err<=tol,err
 return err

def main():
 global OUT
 import argparse
 parser=argparse.ArgumentParser();parser.add_argument('--run-dir',type=Path,default=OUT);args=parser.parse_args();OUT=args.run_dir.resolve()
 counts={};maxobj=0.;maxcash=0.;replays=[];actual_ramp_max=0.
 params=json.loads((OUT/'thermal_unit_params.json').read_text())
 with _workspace.mapped_call(np.load, [0], OUT/'aligned_inputs.npz') as data:
  for asset in ['thermal','battery']:
   n=0
   for i,date in enumerate(data['dates']):
    if date<'2025-02-01':continue
    d=OUT/asset/date;r=json.loads((d/'result.json').read_text());c=json.loads((d/'settlement.json').read_text());done=json.loads((d/'completed.json').read_text())
    with _workspace.mapped_call(np.load, [0], d/'inputs.npz') as z:
     for key,val in [('forecast_energy',data['forecast_energy'][i]),('actual',data['actual'][i]),('history_forecast',data['forecast_energy'][i-7:i]),('history_actual',data['actual'][i-7:i])]:check(z[key],val,0)
     assert np.array_equal(z['history_dates'],data['dates'][i-7:i])
     expected=z['forecast_energy'][None]+z['history_actual'][:,:,0]-z['history_forecast'];check(expected,z['energy_scenarios'],0);check(z['weights'],np.full(7,1/7),0)
     scenarios=z['energy_scenarios'].copy();target=z['actual'].copy()
    assert r['solver']['status']==2 and r['solver']['gap']<=1.0001e-4
    if asset=='battery':
     pd,pc,A,E,u=[np.array(r[k]) for k in ['P_d','P_c','A','E','u']]
     assert (pd>=-1e-5).all() and (pc>=-1e-5).all() and (A>=-1e-5).all()
     assert (pd<=50*u+1e-4).all() and (pc<=50*(1-u)+1e-4).all()
     raise_i=[0,2,4,6,8];lower_i=[1,3,5,7,9]
     assert (pd+A[:,raise_i].sum(1)<=50+1e-4).all() and (pc+A[:,lower_i].sum(1)<=50+1e-4).all()
     assert (A[:,raise_i]<=50-pd[:,None]+1e-4).all() and (A[:,lower_i]<=pc[:,None]+1e-4).all()
     tau=np.array([1/3600,1/3600,6/3600,6/3600,1/60,1/60,1/12,1/12,1/12,1/12])
     check(E,np.r_[25,E[:-1]]+.5*(.93*pc-pd/.93)-(A[:,raise_i]*tau[raise_i]).sum(1)/.93)
     assert E.min()>=5-1e-4 and E.max()<=50+1e-4
     cash=.5*.9762*np.dot(pd-pc,target[:,0])+.5*np.sum(A*target[:,1:])-10*np.sum(pd+pc)
     maxcash=max(maxcash,check(cash,c['price_taker_objective']))
     exp=np.mean([.5*.9762*np.dot(pd-pc,s)+.5*np.sum(A*target[:,1:])-10*np.sum(pd+pc) for s in scenarios])
    else:
     cash=0.;var=0.;startup=0.;energy=np.zeros(48);fcas=np.zeros((48,10))
     for uid,saved in r['units'].items():
      p=params[uid];qe,qs,ql,qo,A,u,v,w=[np.array(saved[k]) for k in ['Q_E','Q_self','Q_load','Q_off','Q_AS','u','v','w']]
      check(qe,ql+qo);check(qo,qs);check(u,np.round(u));check(v,np.round(v));check(w,np.round(w))
      qmin=p['Q_E_min'];qmax=p['Q_E_max']
      assert (qe>=qmin*u-1e-4).all() and (qe<=qmax*u+1e-4).all()
      assert (qs>=qmin*u-1e-4).all() and (qs<=qmax*u+1e-4).all() and (ql<=qmax-qs+1e-4).all()
      assert (np.diff(qe)<=p['R_up']*30+1e-4).all() and (-np.diff(qe)<=p['R_dn']*30+1e-4).all()
      check(v-w,u-np.r_[1,u[:-1]]);assert (v+w<=1+1e-4).all()
      for t in range(48):
       assert v[max(0,t-7):t+1].sum()<=u[t]+1e-4
       assert w[max(0,t-15):t+1].sum()<=1-u[t]+1e-4
      assert (A>=-1e-5).all() and (A<=np.array(p['R_f_max'])[None]*u[:,None]+1e-4).all()
      ri=[0,2,4,6,8];li=[1,3,5,7,9]
      assert (A[:,ri]<=p['R_up']*np.array(p['tau_f'])[ri]+1e-4).all()
      assert (A[:,li]<=p['R_dn']*np.array(p['tau_f'])[li]+1e-4).all()
      assert (qe+A[:,ri].sum(1)<=qmax*u+1e-4).all() and (qe-A[:,li].sum(1)>=qmin*u-1e-4).all()
      knots=np.linspace(0,qmax,13);cost=.5*((3.5/.9762)*(11.8*knots-.0095*knots**2+1.5e-5*knots**3)+4*knots)
      var+=np.interp(qe,knots,cost).sum();startup+=298*qmax*v.sum();energy+=qe;fcas+=A
      actual_q=np.array(c['units'][uid]['cleared_Q_E']);actual_A=np.array(c['units'][uid]['cleared_Q_AS'])
      cash+=.5*.9762*np.dot(actual_q,target[:,0])+.5*np.sum(actual_A*target[:,1:])-np.interp(actual_q,knots,cost).sum()-298*qmax*v.sum()
      actual_ramp_max=max(actual_ramp_max,float(max(0,np.diff(actual_q).max()-p['R_up']*30,(-np.diff(actual_q)).max()-p['R_dn']*30)))
     exp=.5*.9762*np.dot(energy,scenarios.mean(0))+.5*np.sum(fcas*target[:,1:])-var-startup
     maxcash=max(maxcash,check(cash,c['profit_price_taker_pwl'],.02))
    maxobj=max(maxobj,check(exp,r['objective'],.02));assert (d/'model.lp').exists();n+=1
    if date in ['2025-02-08','2025-07-15','2026-01-15']:
     if asset=='thermal':
      code=module('replay_thermal',Path(__file__).parent/'thermal_model.py');bc=dict(P_E_hat=scenarios.mean(0),clearing_price=scenarios.min(0),P_AS_hat=target[:,1:],unit_params=params,P_MPC=20300.,P_MFP=-1000.)
      with contextlib.redirect_stdout(io.StringIO()):new=code.solve_joint_bidding_strategy(bc)
      err=max(check(new[k],r[k],.001) for k in ['Q_E','Q_AS','u','v','w'])
     else:
      code=module('replay_battery',Path(__file__).parent/'battery_model.py')
      with contextlib.redirect_stdout(io.StringIO()):new=code.solve_bess_bidding(bc_battery(scenarios.mean(0),target[:,1:]))
      err=max(check(new[k],r[k],.001) for k in ['P_d','P_c','A','E','u'])
     objerr=check(new['objective'],r['objective'],.02);replays.append(dict(asset=asset,date=date,max_action_error=err,objective_error=objerr))
   counts[asset]=n
 assert counts=={'thermal':365,'battery':365}
 report=dict(status='passed',days_checked=counts,max_objective_error_aud=maxobj,max_independent_cash_error_aud=maxcash,cold_replays=replays,thermal_realized_reclearing_max_ramp_violation_mw=actual_ramp_max,actual_settlement='Original price-taker independent re-clearing, no new real-time dispatch optimizer',external_api_calls=0,new_external_trajectories=0)
 write(OUT/'audit.json',report);print(json.dumps(report,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
