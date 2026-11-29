"""Kov: reproducible rolling daily common-plan stochastic benchmark; no API."""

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
import argparse, importlib.util, json, shutil, sys, time, contextlib
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import pandas as pd
ROOT=_workspace.WorkspacePath(_workspace.PROJECT_ROOT)
OUT=(ROOT / _workspace.resolve_path('code/attribution/results/ANEM/shared/australia_rolling_v1'))
LEGACY=(ROOT / _workspace.resolve_path('code/attribution/code/strategies/ANEM'))
PRICE=(ROOT / _workspace.resolve_path('code/data/market_data/ANEM/PRICE'))
COLS=['RRP','RAISE6SECRRP','LOWER6SECRRP','RAISE60SECRRP','LOWER60SECRRP','RAISE5MINRRP','LOWER5MINRRP','RAISEREGRRP','LOWERREGRRP','RAISE1SECRRP','LOWER1SECRRP']
DATES=pd.date_range('2025-01-25','2026-01-31')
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

def source_files():
 snap=OUT/'source_snapshot';snap.mkdir(exist_ok=True)
 for asset in ['BW','Battery']:
  for name in ['strategy_old.py','strategy_optimal.py','settlement.py']:
   target=snap/f'{asset}_{name}'
   if not target.exists(): _workspace.mapped_call(shutil.copy2, [0, 1], LEGACY/asset/name,target)
 code=(LEGACY/'BW/strategy_old.py').read_text()
 code=code.replace('time_limit = 300.0','time_limit = float(boundary_conditions.get("time_limit", 300.0))')
 code=code.replace('model.setParam("OutputFlag", 1)','model.setParam("OutputFlag", 0)\n    model.setParam("Threads", 1)')
 code=code.replace('p_load[uid, p] <= P_E_hat[t] * LF[uid]', 'p_load[uid, p] <= boundary_conditions["clearing_price"][t] * LF[uid]')
 code=code.replace('p_off[uid, p] <= P_E_hat[t] * LF[uid]', 'p_off[uid, p] <= boundary_conditions["clearing_price"][t] * LF[uid]')
 # Quotations have no objective cost. Moving them to their allowed minima and
 # merging like bands preserves every feasible common quantity plan/objective.
 reduction='''    if boundary_conditions.get("reduce_bands", True):
        for uid in unit_ids:
            floor=((c_fuel[uid]/LF[uid])*(e_heat_a[uid]+2*e_heat_b[uid]*Q_E_min[uid]+3*e_heat_c[uid]*Q_E_min[uid]**2)+c_VOC[uid])*LF[uid]
            for p in P_idx:
                delta_load[uid,p].LB=delta_load[uid,p].UB=int(p==9)
                delta_off[uid,p].LB=delta_off[uid,p].UB=int(p==0)
                p_load[uid,p].LB=p_load[uid,p].UB=(floor if p==9 else 0.)
                p_off[uid,p].LB=p_off[uid,p].UB=P_MFP*max_lf
                for t in T_idx:
                    if p!=9:q_load[uid,t,p].UB=0.
                    if p!=0:q_off[uid,t,p].UB=0.
            for q in Q_idx:
                for f in F_idx:
                    p_AS[uid,q,f].LB=p_AS[uid,q,f].UB=0.
                    if q!=0:
                        for t in T_idx:q_AS[uid,t,q,f].UB=0.
    if boundary_conditions.get("model_path"):model.write(boundary_conditions["model_path"])
    model.optimize()
    if model.Status != GRB.OPTIMAL:raise RuntimeError(f"Thermal solve status {model.Status}, solutions {model.SolCount}")
'''
 code=code.replace('    model.optimize()\n',reduction)
 code=code.replace('results = {"status": model.Status, "unit_ids": unit_ids}', 'results = {"status": model.Status, "unit_ids": unit_ids, "solver": {"backend":"Gurobi", "status":model.Status,"objective":model.ObjVal,"bound":model.ObjBound,"gap":model.MIPGap,"runtime":model.Runtime}}')
 (Path(__file__).parent/'thermal_model.py').write_text(code)
 code=(LEGACY/'Battery/strategy_old.py').read_text()
 code=code.replace('m.setParam("OutputFlag", 1)','m.setParam("OutputFlag", 0)\n    m.setParam("Threads", 1)')
 code=code.replace('    m.optimize()', '    if bc.get("model_path"):m.write(bc["model_path"])\n    m.optimize()\n    if m.Status != GRB.OPTIMAL:raise RuntimeError(f"Battery solve status {m.Status}")')
 code=code.replace('"status":    m.Status,','"status":    m.Status,\n        "solver": {"backend":"Gurobi","status":m.Status,"objective":m.ObjVal,"bound":m.ObjBound,"gap":m.MIPGap,"runtime":m.Runtime},')
 (Path(__file__).parent/'battery_model.py').write_text(code)
 for p in [Path(__file__),Path(__file__).parent/'thermal_model.py',Path(__file__).parent/'battery_model.py']:_workspace.mapped_call(shutil.copy2, [0, 1], p,snap/p.name)

def prepare():
 source_files();forecasts=[];actuals=[];data_sources=[]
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
 _workspace.mapped_call(np.savez_compressed, [0], OUT/'aligned_inputs.npz',forecast_energy=fv,actual=av,dates=DATES.strftime('%Y-%m-%d').to_numpy(dtype='U10'))
 write(OUT/'input_sources.json',data_sources)
 original=module('bw_original_params',LEGACY/'BW/strategy_optimal.py')
 params=original.load_bayswater_unit_params(str((ROOT / _workspace.resolve_path('code/data/market_data/ANEM/NEM Registration and Exemption List_new.xlsx'))),q_min_ratio=170/685,lf=.9762,c_fuel=3.5,e_heat=8.81,c_voc=4.,e_heat_a=11.8,e_heat_b=-.0095,e_heat_c=1.5e-5,r_f_max=np.array([13,13,100,100,200,200,34,34,2,2]),q_en_max_scale=1.,q_en_min_ratio=170/685,tau_f=np.array([.1,.1,1,1,5,5,5,5,1/60,1/60]),c_hot=298.,c_warm=379.,c_cold=549.,mut=8,mdt=16)
 write(OUT/'thermal_unit_params.json',params)
 write(OUT/'data_check.json',dict(status='passed',days=372,scored_days=365,values_finite=True,aligned_by_timestamp=True,jan_missing_0101_outside_history=True,external_api_calls=0))

def bc_battery(energy,as_price):
 return dict(P_E_hat=energy,P_AS_hat=as_price,P_d_max=50.,P_c_max=50.,E_max=50.,E_min=5.,eta_d=.93,eta_c=.93,E_0=25.,c_deg=20.,LF=.9762,lambda_bar=20300.,lambda_under=-1000.,UEL=np.full(10,50.),LEL=np.zeros(10))

def solve(case):
 global OUT
 asset,index,output=case;OUT=Path(output);date=DATES[index].strftime('%Y-%m-%d');dest=OUT/asset/date
 if (dest/'completed.json').exists():return dict(asset=asset,date=date,reused=True)
 dest.mkdir(parents=True,exist_ok=True)
 with _workspace.mapped_call(np.load, [0], OUT/'aligned_inputs.npz') as z:
  f=z['forecast_energy'];actual=z['actual'];dates=z['dates']
  history=np.arange(index-7,index);scenarios=f[index][None]+actual[history,:,0]-f[history]
  target=actual[index];base_forecast=f[index]
 assert len(history)==7 and dates[history[-1]]<date
 _workspace.mapped_call(np.savez_compressed, [0], dest/'inputs.npz',forecast_energy=base_forecast,actual=target,history_forecast=f[history],history_actual=actual[history],energy_scenarios=scenarios,weights=np.full(7,1/7),history_dates=dates[history])
 write(dest/'history.json',dict(dates=dates[history],raw_january_days=int(sum(d<'2025-02-01' for d in dates[history])),fcas_known_actual=True))
 mean=scenarios.mean(0)
 if asset=='thermal':
  code=module('thermal_daily',Path(__file__).parent/'thermal_model.py');settle=module('thermal_settle',LEGACY/'BW/settlement.py')
  bc=dict(P_E_hat=mean,clearing_price=scenarios.min(0),P_AS_hat=target[:,1:],unit_params=json.loads((OUT/'thermal_unit_params.json').read_text()),P_MPC=20300.,P_MFP=-1000.,model_path=str(dest/'model.lp'))
  with (dest/'solver_stdout.txt').open('w') as log,contextlib.redirect_stdout(log):result=code.solve_joint_bidding_strategy(bc)
  row_prices=[dict(zip(COLS,row)) for row in target]
  unit_cash={uid:settle.settle_unit_price_taker(plain(u),row_prices) for uid,u in result['units'].items()}
  fields=['spot_revenue_actual','fcas_revenue_actual','variable_cost_pwl','variable_cost_exact','startup_cost','profit_price_taker_pwl','profit_price_taker_exact']
  cash={k:sum(v[k] for v in unit_cash.values()) for k in fields};cash['units']=unit_cash
  profit=cash['profit_price_taker_pwl']
  # Equal-weight scenario objective independently from the saved common plan.
  exp=sum(.5*float((scenarios[s]*.9762*result['Q_E']).sum())+result['fcas_revenue']-result['variable_cost']-result['startup_cost'] for s in range(7))/7
  for uid,u in result['units'].items():
   for price in scenarios:
    sc_prices=target.copy();sc_prices[:,0]=price
    c=settle.settle_unit_price_taker(plain(u),[dict(zip(COLS,row)) for row in sc_prices])
    assert np.max(np.abs(np.array(c['cleared_Q_E'])-u['Q_E']))<1e-4
    assert np.max(np.abs(np.array(c['cleared_Q_AS'])-u['Q_AS']))<1e-4
 else:
  code=module('battery_daily',Path(__file__).parent/'battery_model.py');settle=module('battery_settle',LEGACY/'Battery/settlement.py')
  bc=bc_battery(mean,target[:,1:]);bc['model_path']=str(dest/'model.lp')
  with (dest/'solver_stdout.txt').open('w') as log,contextlib.redirect_stdout(log):result=code.solve_bess_bidding(bc)
  rp=dest/f'BHB1_{date.replace("-","")}_results_adjusted.json';write(rp,result)
  rows=[dict(zip(COLS,row),DATE_KEY=date.replace('-','')) for row in target]
  cash=settle.settle_bess_result_file(rp,rows);profit=cash['price_taker_objective']
  exp=np.mean([.5*.9762*np.dot(result['P_d']-result['P_c'],x)+.5*np.sum(result['A']*target[:,1:])-20*.5*np.sum(result['P_d']+result['P_c']) for x in scenarios])
  assert cash['max_soc_balance_residual']<1e-4 and cash['max_soc_lb_violation']<1e-4 and cash['max_soc_ub_violation']<1e-4
 error=abs(exp-result['objective']);assert error<.02,(date,error)
 write(dest/'result.json',result);write(dest/'settlement.json',cash)
 done=dict(asset=asset,date=date,profit_aud=profit,expected_profit_aud=result['objective'],objective_reconstruction_error_aud=error,solver=result['solver'],history_days=7,external_api_calls=0)
 write(dest/'completed.json',done);return done

def summarize():
 rows=[]
 for asset in ['thermal','battery']:
  for p in sorted((OUT/asset).glob('*/completed.json')):rows.append(json.loads(p.read_text()))
 frame=pd.DataFrame([{k:v for k,v in r.items() if k!='solver'} for r in rows]);frame.to_csv(OUT/'daily_profit.csv',index=False)
 summary=frame.groupby('asset').agg(days=('date','count'),profit_aud=('profit_aud','sum'),max_objective_error_aud=('objective_reconstruction_error_aud','max')).reset_index()
 summary.to_csv(OUT/'profit_summary.csv',index=False)
 write(OUT/'progress.json',dict(completed=len(rows),expected=730,by_asset=summary.to_dict('records')))
 print(summary.to_string(index=False),flush=True)
 if len(rows)==730:write(OUT/'completion.json',dict(status='complete',days=365,assets=2,solves=730,external_api_calls=0,original_results_preserved=True))

def main():
 global OUT
 p=argparse.ArgumentParser();p.add_argument('action',choices=['prepare','run','summarize']);p.add_argument('--start',default='2025-02-01');p.add_argument('--end',default='2026-01-31');p.add_argument('--workers',type=int,default=4);p.add_argument('--asset',choices=['both','thermal','battery'],default='both');p.add_argument('--output',type=Path,default=OUT);a=p.parse_args();OUT=a.output.resolve();OUT.mkdir(parents=True,exist_ok=True)
 if a.action=='prepare':prepare();return
 if a.action=='summarize':summarize();return
 ids=[i for i,d in enumerate(DATES) if a.start<=d.strftime('%Y-%m-%d')<=a.end];assets=['thermal','battery'] if a.asset=='both' else [a.asset]
 cases=[(asset,i,str(OUT)) for i in ids for asset in assets]
 with ProcessPoolExecutor(max_workers=a.workers) as pool:
  for n,row in enumerate(pool.map(solve,cases),1):
   if n%20==0 or n==len(cases):print(json.dumps(dict(completed_in_batch=n,total=len(cases),last_date=row['date']),ensure_ascii=False),flush=True)
 summarize()
if __name__=='__main__':main()
