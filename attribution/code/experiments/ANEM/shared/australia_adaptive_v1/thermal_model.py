"""Canonical lowest-price representation of the unchanged daily physical model."""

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
import json, importlib.util, contextlib, io
import numpy as np
import gurobipy as gp
from gurobipy import GRB
ROOT=_workspace.WorkspacePath(_workspace.PROJECT_ROOT)
V1=(ROOT / _workspace.resolve_path('code/attribution/results/ANEM/shared/australia_rolling_v1'))
LEGACY=(ROOT / _workspace.resolve_path('code/attribution/code/strategies/ANEM'))
COLS=['RRP','RAISE6SECRRP','LOWER6SECRRP','RAISE60SECRRP','LOWER60SECRRP','RAISE5MINRRP','LOWER5MINRRP','RAISEREGRRP','LOWERREGRRP','RAISE1SECRRP','LOWER1SECRRP']
def load(name,path):
 s=_workspace.mapped_call(importlib.util.spec_from_file_location, [1], name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
BASE=load('au_v1_run',(ROOT / _workspace.resolve_path('code/attribution/code/experiments/ANEM/shared/australia_rolling/run.py')))
BATT=load('au_batt_model',(ROOT / _workspace.resolve_path('code/attribution/code/experiments/ANEM/shared/australia_rolling/battery_model.py')))
FSET=load('au_fire_settle',LEGACY/'BW/settlement.py')
BSET=load('au_batt_settle',LEGACY/'Battery/settlement.py')
PARAMS=json.loads((V1/'thermal_unit_params.json').read_text())
plain=BASE.plain
write=BASE.write

def thermal(mean,as_price,path=None,scenarios=None,weights=None,options=None):
 # Since all generated prices lie in [-1000,20300], every common feasible
 # integer quantity has an all-off-band representation at the price floor.
 # This does not use actual energy prices to choose a dispatch or quotation.
 m=gp.Model('AU_thermal_common_plan_canonical');m.Params.OutputFlag=0;m.Params.Threads=1;m.Params.MIPGap=1e-4;m.Params.TimeLimit=300
 ids=list(PARAMS);T=range(48);F=range(10);ri=[0,2,4,6,8];li=[1,3,5,7,9]
 q=m.addVars(ids,T,lb=0,vtype=GRB.INTEGER,name='Q_E');a=m.addVars(ids,T,F,lb=0,vtype=GRB.INTEGER,name='Q_AS')
 u=m.addVars(ids,T,vtype=GRB.BINARY,name='u');v=m.addVars(ids,T,vtype=GRB.BINARY,name='v');w=m.addVars(ids,T,vtype=GRB.BINARY,name='w');cost=m.addVars(ids,T,lb=0,name='cost')
 terms=[]
 for uid,p in PARAMS.items():
  lo,hi=p['Q_E_min'],p['Q_E_max'];x=np.linspace(0,hi,13);y=.5*((p['c_fuel']/p['LF'])*(p['e_heat_a']*x+p['e_heat_b']*x*x+p['e_heat_c']*x*x*x)+p['c_VOC']*x)
  for t in T:
   m.addConstr(q[uid,t]>=lo*u[uid,t]);m.addConstr(q[uid,t]<=hi*u[uid,t]);m.addGenConstrPWL(q[uid,t],cost[uid,t],x.tolist(),y.tolist())
   for f in F:
    cap=min(p['R_f_max'][f],(p['R_up'] if f in ri else p['R_dn'])*p['tau_f'][f])
    m.addConstr(a[uid,t,f]<=cap*u[uid,t])
    if as_price[t,f]<0:m.addConstr(a[uid,t,f]==0)
   m.addConstr(q[uid,t]+gp.quicksum(a[uid,t,f] for f in ri)<=hi*u[uid,t])
   m.addConstr(q[uid,t]-gp.quicksum(a[uid,t,f] for f in li)>=lo*u[uid,t])
   m.addConstr(v[uid,t]-w[uid,t]==u[uid,t]-(u[uid,t-1] if t else 1));m.addConstr(v[uid,t]+w[uid,t]<=1)
   m.addConstr(gp.quicksum(v[uid,s] for s in range(max(0,t-7),t+1))<=u[uid,t])
   m.addConstr(gp.quicksum(w[uid,s] for s in range(max(0,t-15),t+1))<=1-u[uid,t])
   if t:
    m.addConstr(q[uid,t]-q[uid,t-1]<=30*p['R_up']);m.addConstr(q[uid,t-1]-q[uid,t]<=30*p['R_dn'])
   terms.append(.5*float(mean[t])*p['LF']*q[uid,t]+.5*gp.quicksum(float(as_price[t,f])*a[uid,t,f] for f in F)-cost[uid,t]-p['C_hot']*hi*v[uid,t])
 from planning import objective
 exposure=[gp.quicksum(q[uid,t] for uid in ids) for t in T]
 expected=gp.quicksum(terms)
 risk=objective(m,expected,exposure,scenarios,weights,options,starts=gp.quicksum(PARAMS[uid]['C_hot']*PARAMS[uid]['Q_E_max']*v[uid,t] for uid in ids for t in T))
 def strengthen_active_costs():
  # Every supporting line is below ALL knots of the unchanged PWL curve on
  # [Q_min,Q_max], hence below every intervening segment.  With u=0,q=0,
  # the right hand side is zero. These are redundant for integer feasible
  # plans, but strengthen the relaxation when the PWL/SOS2 model is relaxed.
  certificates=[]
  for uid,p in PARAMS.items():
   lo,hi=p['Q_E_min'],p['Q_E_max'];xx=np.linspace(0,hi,13)
   yy=.5*((p['c_fuel']/p['LF'])*(p['e_heat_a']*xx+p['e_heat_b']*xx*xx+p['e_heat_c']*xx*xx*xx)+p['c_VOC']*xx)
   knots=np.r_[lo,xx[xx>lo]];values=np.interp(knots,xx,yy);h=[]
   for xk,yk in zip(knots,values):
    while len(h)>=2 and (h[-1][1]-h[-2][1])/(h[-1][0]-h[-2][0]) >= (yk-h[-1][1])/(xk-h[-1][0]):h.pop()
    h.append((xk,yk))
   for k,(left,right) in enumerate(zip(h,h[1:])):
    slope=(right[1]-left[1])/(right[0]-left[0]);intercept=left[1]-slope*left[0]
    slack=float(np.min(values-slope*knots-intercept));assert slack>=-1e-8
    for t in T:m.addConstr(cost[uid,t]>=slope*q[uid,t]+intercept*u[uid,t],name=f'active_cost_bound_{uid}_{k}_{t}')
    certificates.append(dict(unit=uid,slope=float(slope),intercept=float(intercept),minimum_knot_slack=slack))
  if path:write(Path(path).with_name('redundant_cost_bound_certificate.json'),certificates)
  return certificates
 prior_attempts=[]
 retry=bool(path and Path(path).with_name('time_limit_incumbent.sol').exists() and Path(path).with_name('solver_attempts.json').exists())
 if retry:
  prior_attempts=json.loads(Path(path).with_name('solver_attempts.json').read_text())
  strengthen_active_costs();m.update();m.read(str(Path(path).with_name('time_limit_incumbent.sol')))
  m.Params.TimeLimit=1800;m.Params.MIPFocus=2
 if path:
  m.write(str(path))
  m.Params.LogToConsole=0;m.Params.OutputFlag=1;m.Params.LogFile=str(Path(path).with_name('solver.log'))
 m.optimize()
 attempts=prior_attempts+[dict(status=m.Status,runtime=m.Runtime,solutions=m.SolCount,gap=m.MIPGap if m.SolCount else None,time_limit=1800 if retry else 300,redundant_cost_bounds=retry)]
 if m.Status==GRB.TIME_LIMIT and not retry:
  # Continue the same mathematical problem, without changing a frozen policy,
  # feasibility constraints, cash model, or the original MIPGap tolerance.
  if path:
   write(Path(path).with_name('solver_attempts.json'),attempts)
   if m.SolCount:m.write(str(Path(path).with_name('time_limit_incumbent.sol')))
  strengthen_active_costs()
  if path:m.write(str(path))
  m.Params.TimeLimit=1800;m.Params.MIPFocus=2
  m.optimize()
  attempts.append(dict(status=m.Status,runtime=m.Runtime,solutions=m.SolCount,gap=m.MIPGap if m.SolCount else None,time_limit=1800,mip_focus=2,redundant_cost_bounds=True))
  if path:write(Path(path).with_name('solver_attempts.json'),attempts)
 if retry and path:write(Path(path).with_name('solver_attempts.json'),attempts)
 if m.Status!=GRB.OPTIMAL:raise RuntimeError(('thermal',m.Status,m.SolCount))
 units={}
 for uid,p in PARAMS.items():
  Q=np.array([q[uid,t].X for t in T]);A=np.array([[a[uid,t,f].X for f in F] for t in T]);U=np.array([u[uid,t].X for t in T]);V=np.array([v[uid,t].X for t in T]);W=np.array([w[uid,t].X for t in T])
  qo=np.zeros((48,10));qo[:,0]=Q;qa=np.zeros((48,10,10));qa[:,0,:]=A
  po=[-1000*p['LF']]+[float('nan')]*9
  units[uid]=dict(metadata=p['metadata'],Q_E=Q,Q_self=Q,Q_load=np.zeros(48),Q_off=Q,Q_AS=A,u=U,v=V,w=W,q_load=np.zeros((48,10)),q_off=qo,q_AS=qa,p_load=[float('nan')]*10,p_off=po,p_AS=np.zeros((10,10)),delta_load=np.zeros(10),delta_off=np.r_[1,np.zeros(9)],startup_cost=p['C_hot']*p['Q_E_max']*float(V.sum()),variable_cost=sum(cost[uid,t].X for t in T))
 result=dict(planning_penalty_aud=float(risk.getValue()),status=m.Status,objective=m.ObjVal,units=units,unit_ids=ids,solver=dict(backend='Gurobi',status=m.Status,objective=m.ObjVal,bound=m.ObjBound,gap=m.MIPGap,runtime=sum(x['runtime'] for x in attempts),attempts=attempts))
 m.dispose();return result

def settle(asset,result,actual):
 if asset=='thermal':
  rows=[dict(zip(COLS,x)) for x in actual];units={uid:FSET.settle_unit_price_taker(plain(u),rows) for uid,u in result['units'].items()}
  total={k:sum(x[k] for x in units.values()) for k in ['spot_revenue_actual','fcas_revenue_actual','variable_cost_pwl','variable_cost_exact','startup_cost','profit_price_taker_pwl','profit_price_taker_exact']}
  return dict(profit_aud=total['profit_price_taker_pwl'],components=total,units=units)
 pd,pc,A=[np.array(result[k]) for k in ['P_d','P_c','A']]
 energy=.5*.9762*np.dot(pd-pc,actual[:,0]);fc=.5*np.sum(A*actual[:,1:]);deg=10*np.sum(pd+pc)
 return dict(profit_aud=energy+fc-deg,components=dict(energy_revenue_aud=energy,fcas_revenue_aud=fc,degradation_cost_aud=deg))
