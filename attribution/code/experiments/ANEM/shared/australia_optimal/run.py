"""Perfect-information benchmarks and the user's explicit version selection.

Only the two Optimal policies are solved. Other methods are read from archives.
Daily independent states and the original physical/settlement models are kept.
"""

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
import argparse
import ast
import contextlib
import importlib.metadata
import importlib.util
import json
import shutil
import sys
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import numpy as np
import pandas as pd

CODE=Path(__file__).resolve().parent
ROOT=_workspace.WorkspacePath(_workspace.PROJECT_ROOT)
DEFAULT=(ROOT / _workspace.resolve_path('code/attribution/results/ANEM/shared/australia_optimal_v1'))
EXP=Path(_workspace.CODE_ROOT / 'attribution/results/ANEM/shared')
LEGACY=(ROOT / _workspace.resolve_path('code/attribution/code/strategies/ANEM'))
ASSETS=('battery','thermal')
METHODS=('fixed','rolling','without_attribution','with_attribution')
COLS=['RRP','RAISE6SECRRP','LOWER6SECRRP','RAISE60SECRRP','LOWER60SECRRP',
      'RAISE5MINRRP','LOWER5MINRRP','RAISEREGRRP','LOWERREGRRP','RAISE1SECRRP','LOWER1SECRRP']

def plain(x):
    if isinstance(x,np.ndarray):return x.tolist()
    if isinstance(x,np.generic):return x.item()
    if isinstance(x,dict):return {str(k):plain(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [plain(v) for v in x]
    return x

def read(path):return json.loads(Path(path).read_text())
def write(path,x):
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(plain(x),ensure_ascii=False,indent=2)+'\n')

def load(name,path):
    s=_workspace.mapped_call(importlib.util.spec_from_file_location, [1], name,path);m=importlib.util.module_from_spec(s)
    s.loader.exec_module(m);return m

def versions():
    return {'battery':dict(fixed='original_archived_fixed',rolling='australia_rolling_v1',
                           without_attribution='australia_adaptive_v1',with_attribution='australia_adaptive_v1',
                           optimal='original_source_50mw_battery_true_prices'),
            'thermal':dict(fixed='australia_fixed_v1',rolling='australia_rolling_v2',
                           without_attribution='australia_adaptive_v1',with_attribution='australia_adaptive_v1',
                           optimal='latest_common_thermal_model_true_prices')}

def selected_references():
    latest=_workspace.mapped_call(pd.read_csv, [0], EXP/'australia_fixed_v1/comparison_daily.csv')
    original=_workspace.mapped_call(pd.read_csv, [0], EXP/'australia_rolling_v1/archived_fixed_resettled.csv')
    v1=_workspace.mapped_call(pd.read_csv, [0], EXP/'australia_rolling_v1/daily_profit.csv')
    rows=[];sources=[]
    for asset in ASSETS:
        for _,r in latest[latest.asset==asset].sort_values('date').iterrows():
            date=r['date'];week=(pd.Timestamp(date)-pd.Timestamp('2025-02-01')).days//7+1
            item=dict(asset=asset,date=date,without_attribution=r.without_attribution,with_attribution=r.with_attribution)
            if asset=='battery':
                old=original[(original.asset==asset)&(original.date==date)].iloc[0]
                item.update(fixed=old.archived_fixed_profit_aud,
                            rolling=v1[(v1.asset==asset)&(v1.date==date)].iloc[0].profit_aud)
                paths=dict(fixed=old.source,rolling=str(EXP/'australia_rolling_v1'/asset/date/'result.json'))
            else:
                item.update(fixed=r.fixed_profit_aud,rolling=(r.rolling_stochastic_profit_aud if 'rolling_stochastic_profit_aud' in r else r.rolling_v2_profit_aud))
                paths=dict(fixed=str(EXP/'australia_fixed_v1'/asset/date/'result.json'),
                           rolling=str(EXP/'australia_rolling_v2'/asset/date/'result.json'))
            paths.update({b:str(EXP/'australia_adaptive_v1'/asset/b/f'week_{week:02d}'/'deployment'/date/'result.json')
                          for b in ['without_attribution','with_attribution']})
            rows.append(item)
            for method,path in paths.items():
                assert Path(path).is_file(),path
                sources.append(dict(asset=asset,date=date,method=method,version=versions()[asset][method],source=path))
    frame=pd.DataFrame(rows)
    assert len(frame)==730 and not frame[list(METHODS)].isna().any().any()
    return frame,pd.DataFrame(sources)

def prepare(out):
    assert not (out/'protocol.json').exists(),'Use run to resume, or choose a new --output directory.'
    out.mkdir(parents=True,exist_ok=True)
    with _workspace.mapped_call(np.load, [0], EXP/'australia_adaptive_v1/aligned_inputs.npz') as z:
        mask=(z['dates']>='2025-02-01')&(z['dates']<='2026-01-31')
        actual=z['actual'][mask];dates=z['dates'][mask]
    assert actual.shape==(365,48,11) and np.isfinite(actual).all()
    assert np.array_equal(dates,pd.date_range('2025-02-01','2026-01-31').strftime('%Y-%m-%d'))
    for experiment in ['australia_rolling_v1','australia_rolling_v2','australia_fixed_v1']:
        with _workspace.mapped_call(np.load, [0], EXP/experiment/'aligned_inputs.npz') as z:
            mask=(z['dates']>=dates[0])&(z['dates']<=dates[-1])
            assert np.array_equal(z['dates'][mask],dates) and np.array_equal(z['actual'][mask],actual)
    assert actual[:,:,0].min()>=-1000 and actual[:,:,0].max()<=20300
    _workspace.mapped_call(np.savez_compressed, [0], out/'aligned_inputs.npz',actual=actual,dates=dates)
    references,sources=selected_references()
    references.to_csv(out/'selected_reference_daily.csv',index=False)
    sources.to_csv(out/'reference_sources.csv',index=False)
    write(out/'selected_versions.json',versions())
    _workspace.mapped_call(shutil.copy2, [0, 1], EXP/'australia_rolling_v1/thermal_unit_params.json',out/'thermal_unit_params.json')
    battery=dict(P_d_max=50.,P_c_max=50.,E_max=50.,E_min=5.,eta_d=.93,eta_c=.93,E_0=25.,
                 c_deg=20.,LF=.9762,lambda_bar=20300.,lambda_under=-1000.,UEL=[50.]*10,LEL=[0.]*10)
    write(out/'battery_parameters.json',battery)
    snap=out/'source_snapshot';snap.mkdir(exist_ok=True)
    for p in CODE.iterdir():
        if p.is_file():_workspace.mapped_call(shutil.copy2, [0, 1], p,snap/p.name)
    for asset,name in [('Battery','battery_settlement.py'),('BW','thermal_settlement.py')]:
        _workspace.mapped_call(shutil.copy2, [0, 1], LEGACY/asset/'settlement.py',snap/name)
    originals=snap/'originals';originals.mkdir()
    _workspace.mapped_call(shutil.copy2, [0, 1], LEGACY/'Battery/strategy_old.py',originals/'battery_strategy_old.py')
    _workspace.mapped_call(shutil.copy2, [0, 1], LEGACY/'Battery/strategy_optimal.py',originals/'battery_strategy_optimal.py')
    _workspace.mapped_call(shutil.copy2, [0, 1], (ROOT / _workspace.resolve_path('code/attribution/code/experiments/ANEM/shared/market_models.py')),originals/'thermal_common_models.py')
    old=ast.parse((LEGACY/'Battery/strategy_old.py').read_text())
    opt=ast.parse((LEGACY/'Battery/strategy_optimal.py').read_text())
    fn=lambda t:ast.dump(next(n for n in t.body if isinstance(n,ast.FunctionDef) and n.name=='solve_bess_bidding'))
    assert fn(old)==fn(opt)
    write(out/'model_comparison.json',dict(battery_original_old_and_optimal_function_identical=True,
        battery_adapter='Original constraints/objective unchanged; model/log/certificate outputs added; MIPGap tightened to 1e-6.',
        thermal_adapter='Exact thermal() function copied from latest common model; logging added and MIPGap tightened to 1e-6.',
        same_actual_prices_all_selected_versions=True,
        archived_optimal_entrypoint_note='Original Battery/strategy_optimal.py main still reads forecasts; it is not executed here.',
        reference_versions_selected_after_results=True,
        interpretation='Version-selected retrospective comparison; do not describe as one prospectively frozen common protocol.'))
    write(out/'runtime_environment.json',dict(python=sys.version,executable=sys.executable,
        packages={n:importlib.metadata.version(n) for n in ['numpy','pandas','gurobipy']}))
    write(out/'protocol.json',dict(status='prepared',period=[str(dates[0]),str(dates[-1])],days=365,
        assets=ASSETS,definition='Perfect knowledge of same-day actual energy and all ten FCAS prices; maximize actual settlement profit in the unchanged daily model.',
        independent_daily_states=True,periods=48,interval_hours=.5,calibration=False,risk_preferences=False,
        battery_initial_energy_mwh=25,battery_terminal='Original bounds only; no added cyclic terminal constraint.',
        thermal_initial='Original common initial-on assumption; original within-day ramp and minimum up/down constraints; no new cross-day state.',
        thermal_cost='Original 12-segment piecewise-linear fuel/variable cost and hot-start cost.',
        true_prices_projected=False,solver='Gurobi',relative_gap=1e-6,threads_per_model=1,
        versions=versions(),existing_methods_rerun=False,external_api_calls=0,original_results_preserved=True))
    print('Prepared 365 true-price days per asset and frozen selected-reference totals.',flush=True)

@lru_cache(maxsize=4)
def modules(output):
    out=Path(output);snap=out/'source_snapshot'
    b=load('optimal_battery',snap/'battery_model.py')
    t=load('optimal_thermal',snap/'thermal_model.py');t.PARAMS=read(out/'thermal_unit_params.json')
    bs=load('optimal_battery_settle',snap/'battery_settlement.py')
    ts=load('optimal_thermal_settle',snap/'thermal_settlement.py')
    check=load('optimal_independent_check',snap/'verify.py');check.PARAMS=t.PARAMS
    return b,t,bs,ts,check

def settle(asset,result,actual,date,dest,output):
    _,_,bs,ts,_=modules(output)
    price_rows=[dict(zip(COLS,row),DATE_KEY=date.replace('-','')) for row in actual]
    if asset=='battery':
        archived_path=dest/f'BHB1_{date.replace("-","")}_results_adjusted.json'
        write(archived_path,result);detail=bs.settle_bess_result_file(archived_path,price_rows)
        D,C,A=[np.asarray(result[k]) for k in ['P_d','P_c','A']]
        energy=.5*.9762*np.dot(D-C,actual[:,0]);fcas=.5*np.sum(A*actual[:,1:]);cost=10*np.sum(D+C)
        assert abs(detail['price_taker_objective']-(energy+fcas-cost))<1e-6
        return dict(profit_aud=energy+fcas-cost,
                    components=dict(energy_revenue_aud=energy,fcas_revenue_aud=fcas,degradation_cost_aud=cost),
                    original_settlement=detail)
    units={uid:ts.settle_unit_price_taker(plain(u),price_rows) for uid,u in result['units'].items()}
    fields=['spot_revenue_actual','fcas_revenue_actual','variable_cost_pwl','variable_cost_exact',
            'startup_cost','profit_price_taker_pwl','profit_price_taker_exact']
    total={k:sum(x[k] for x in units.values()) for k in fields}
    return dict(profit_aud=total['profit_price_taker_pwl'],components=total,units=units)

def solve_to(asset,actual,date,dest,output):
    dest.mkdir(parents=True,exist_ok=True);out=Path(output);b,t,_,_,_=modules(output)
    _workspace.mapped_call(np.savez_compressed, [0], dest/'inputs.npz',planning_energy=actual[:,0],planning_fcas=actual[:,1:],actual=actual,date=date)
    write(dest/'distribution.json',dict(scenarios=actual[:,0][None],weights=[1.],options={},perfect_information=True))
    with (dest/'solver_stdout.txt').open('w') as log,contextlib.redirect_stdout(log):
        if asset=='battery':
            bc=read(out/'battery_parameters.json');bc.update(P_E_hat=actual[:,0],P_AS_hat=actual[:,1:],model_path=str(dest/'model.lp'))
            result=b.solve_bess_bidding(bc)
        else:result=t.thermal(actual[:,0],actual[:,1:],dest/'model.lp')
    cash=settle(asset,result,actual,date,dest,output)
    write(dest/'result.json',result);write(dest/'settlement.json',cash)
    write(dest/'completed.json',dict(asset=asset,date=date,profit_aud=cash['profit_aud'],solver=result['solver'],
                                   perfect_information=True,external_api_calls=0))
    return result,cash

def solve_day(task):
    asset,i,output=task;out=Path(output)
    with _workspace.mapped_call(np.load, [0], out/'aligned_inputs.npz') as z:date=str(z['dates'][i]);actual=z['actual'][i]
    dest=out/asset/date
    if not (dest/'completed.json').exists():solve_to(asset,actual,date,dest,output)
    return read(dest/'completed.json')

def run(out,workers,start,end):
    with _workspace.mapped_call(np.load, [0], out/'aligned_inputs.npz') as z:dates=z['dates']
    tasks=[(a,i,str(out)) for i,d in enumerate(dates) if start<=d<=end for a in ASSETS]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for n,r in enumerate(pool.map(solve_day,tasks),1):
            if n%25==0 or n==len(tasks):
                print(f"Completed batch {n}/{len(tasks)}; {r['asset']} {r['date']}",flush=True)
                write(out/'progress.json',dict(batch_completed=n,batch_total=len(tasks),last_date=r['date']))
    n=sum((out/a/str(d)/'completed.json').exists() for a in ASSETS for d in dates)
    write(out/'execution_completion.json',dict(status='complete_pending_audit' if n==730 else 'partial',daily_solves=n,external_api_calls=0))

def battery_feasibility(r):
    D,C,A,E,U=[np.asarray(r[k]) for k in ['P_d','P_c','A','E','u']]
    ri=[0,2,4,6,8];li=[1,3,5,7,9];tol=1e-4
    assert np.max(abs(U-np.round(U)))<tol and U.min()>=-tol and U.max()<=1+tol
    assert min(D.min(),C.min(),A.min())>=-tol
    assert (D<=50*U+tol).all() and (C<=50*(1-U)+tol).all()
    assert (D+A[:,ri].sum(1)<=50+tol).all() and (C+A[:,li].sum(1)<=50+tol).all()
    assert (A[:,ri]<=50-D[:,None]+tol).all() and (A[:,li]<=C[:,None]+tol).all()
    tau=np.array([1/3600,1/3600,6/3600,6/3600,1/60,1/60,1/12,1/12,1/12,1/12])
    assert np.max(abs(E-(np.r_[25,E[:-1]]+.5*(.93*C-D/.93)-(A[:,ri]*tau[ri]).sum(1)/.93)))<tol
    assert E.min()>=5-tol and E.max()<=50+tol

def battery_violations(r):
    """Report archived-plan compatibility; do not change or repair old actions."""
    D,C,A,E,U=[np.asarray(r[k]) for k in ['P_d','P_c','A','E','u']]
    ri=[0,2,4,6,8];li=[1,3,5,7,9]
    tau=np.array([1/3600,1/3600,6/3600,6/3600,1/60,1/60,1/12,1/12,1/12,1/12])
    raw=dict(binary_integrality=abs(U-np.round(U)),binary_lower=-U,binary_upper=U-1,
             nonnegative_discharge=-D,nonnegative_charge=-C,nonnegative_fcas=-A,
             discharge_mode_mw=D-50*U,charge_mode_mw=C-50*(1-U),
             raise_joint_mw=D+A[:,ri].sum(1)-50,lower_joint_mw=C+A[:,li].sum(1)-50,
             raise_enable_mw=A[:,ri]-(50-D[:,None]),lower_enable_mw=A[:,li]-C[:,None],
             soc_balance_mwh=abs(E-(np.r_[25,E[:-1]]+.5*(.93*C-D/.93)-(A[:,ri]*tau[ri]).sum(1)/.93)),
             soc_lower_mwh=5-E,soc_upper_mwh=E-50)
    return {k:float(np.max(v)) for k,v in raw.items() if np.max(v)>1e-4}

def audit(out):
    assert read(out/'execution_completion.json')['daily_solves']==730
    _,_,_,_,check=modules(str(out));errors=np.zeros(2);replays=[];max_gap=0.;upper=[];daily=[]
    with _workspace.mapped_call(np.load, [0], out/'aligned_inputs.npz') as z:dates=z['dates'];actual=z['actual']
    refs=_workspace.mapped_call(pd.read_csv, [0], out/'selected_reference_daily.csv').set_index(['asset','date'])
    sources=_workspace.mapped_call(pd.read_csv, [0], out/'reference_sources.csv')
    compatibility=[];compatible={};battery_checks=0
    for row in sources[sources.asset=='battery'].itertuples():
        r=read(row.source);violations=battery_violations(r)
        if not violations:battery_feasibility(r)
        else:assert row.method=='fixed',('Unexpected incompatible current-method plan',row.date,row.method,violations)
        a=actual[np.flatnonzero(dates==row.date)[0]];D,C,A=[np.asarray(r[k]) for k in ['P_d','P_c','A']]
        cash=.5*.9762*np.dot(D-C,a[:,0])+.5*np.sum(A*a[:,1:])-10*np.sum(D+C)
        assert abs(cash-refs.loc[('battery',row.date),row.method])<.001
        compatible[('battery',row.date,row.method)]=not violations
        compatibility.append(dict(date=row.date,method=row.method,source=row.source,
                                  feasible_in_50mw_model=not violations,max_charge_mw=C.max(),
                                  max_raise_joint_mw=(D+A[:,[0,2,4,6,8]].sum(1)).max(),
                                  max_lower_joint_mw=(C+A[:,[1,3,5,7,9]].sum(1)).max(),
                                  violations=violations))
        battery_checks+=1
    write(out/'selected_battery_compatibility.json',compatibility)
    pd.DataFrame([{k:v for k,v in r.items() if k!='violations'} for r in compatibility]).to_csv(out/'selected_battery_compatibility.csv',index=False)
    for asset in ASSETS:
        for i,date in enumerate(dates):
            date=str(date);dest=out/asset/date;r=read(dest/'result.json');cash=read(dest/'settlement.json')
            with _workspace.mapped_call(np.load, [0], dest/'inputs.npz') as z:
                assert np.array_equal(z['actual'],actual[i]) and np.array_equal(z['planning_energy'],actual[i,:,0])
                assert np.array_equal(z['planning_fcas'],actual[i,:,1:])
            d=read(dest/'distribution.json');assert np.array_equal(d['scenarios'],actual[i,:,0][None])
            assert d['weights']==[1.] and d['options']=={} and d['perfect_information']
            errors=np.maximum(errors,check.verify(asset,r,np.array(d['scenarios']),actual[i],cash))
            assert r['solver']['gap']<=1.0001e-6;max_gap=max(max_gap,r['solver']['gap'])
            assert (dest/'model.lp').stat().st_size>0 and (dest/'solver.log').stat().st_size>0
            ref=refs.loc[(asset,date)]
            for method in METHODS:
                difference=cash['profit_aud']-ref[method]
                slack=r['solver']['bound']-r['solver']['objective']
                applicable=compatible.get((asset,date,method),True)
                if applicable:assert difference>=-slack-.1,(asset,date,method,difference,slack)
                upper.append(dict(asset=asset,date=date,method=method,optimal_minus_method_aud=difference,
                                  optimal_solver_bound_aud=r['solver']['bound'],optimal_mip_gap=r['solver']['gap'],
                                  reference_plan_feasible_in_optimal_model=applicable))
            daily.append(dict(asset=asset,date=date,profit_aud=cash['profit_aud'],solver_bound_aud=r['solver']['bound'],
                              solver_objective_aud=r['solver']['objective'],solver_gap=r['solver']['gap']))
            if date in ['2025-02-01','2025-06-12','2026-01-31']:
                replay=out/'audit_replays'/asset/date;new,money=solve_to(asset,actual[i],date,replay,str(out))
                delta=abs(money['profit_aud']-cash['profit_aud']);assert delta<.001
                action=[]
                if asset=='battery':action=[np.max(abs(np.array(new[k])-r[k])) for k in ['P_d','P_c','A','E','u']]
                else:
                    for uid in r['units']:
                        action.extend(np.max(abs(np.array(new['units'][uid][k])-r['units'][uid][k])) for k in ['Q_E','Q_AS','u','v','w'])
                assert max(action)<.001
                replays.append(dict(asset=asset,date=date,profit_error_aud=delta,max_action_error=max(action)))
        print('Audited Optimal',asset,365,'days',flush=True)
    pd.DataFrame(daily).to_csv(out/'daily_profit.csv',index=False)
    pd.DataFrame(upper).to_csv(out/'optimal_gaps_daily.csv',index=False)
    incompatible=[r for r in compatibility if not r['feasible_in_50mw_model']]
    exceptions=[r for r in upper if not r['reference_plan_feasible_in_optimal_model'] and r['optimal_minus_method_aud']<-.1]
    write(out/'comparison_exceptions.json',dict(incompatible_battery_fixed_days=len(incompatible),
        incompatible_dates=[r['date'] for r in incompatible],archived_fixed_above_50mw_optimal_days=exceptions,
        interpretation='Old fixed archive contains actions beyond the extant 50 MW original-source model. Keep requested archive totals unchanged; the 50 MW Optimal is not its universal upper bound.'))
    comparison=read(out/'model_comparison.json')
    comparison.update(archived_battery_fixed_same_physical_feasible_set=False,
                      archived_battery_fixed_incompatible_days=len(incompatible),
                      optimal_battery_scope='Extant original-source 50 MW model, rolling v1, and current adaptive methods; not the mixed old fixed archive.')
    write(out/'model_comparison.json',comparison)
    write(out/'audit.json',dict(status='passed_with_reference_incompatibilities' if incompatible else 'passed',
        optimal_model_audit='passed',daily_solves=730,cold_replays=replays,
        selected_battery_plan_cash_checks_passed=battery_checks,
        selected_battery_plan_feasibility_passed=battery_checks-len(incompatible),
        selected_battery_plan_feasibility_failed=len(incompatible),
        method_day_comparisons=len(upper),applicable_upper_bound_checks=sum(r['reference_plan_feasible_in_optimal_model'] for r in upper),
        max_objective_reconstruction_error_aud=errors[0],max_cash_error_aud=errors[1],max_solver_gap=max_gap,
        minimum_optimal_minus_method_aud=min(x['optimal_minus_method_aud'] for x in upper),
        existing_methods_rerun=False,external_api_calls=0))

def summarize(out):
    assert read(out/'audit.json')['optimal_model_audit']=='passed'
    opt=_workspace.mapped_call(pd.read_csv, [0], out/'daily_profit.csv');refs=_workspace.mapped_call(pd.read_csv, [0], out/'selected_reference_daily.csv')
    df=refs.merge(opt[['asset','date','profit_aud']].rename(columns={'profit_aud':'optimal'}),on=['asset','date'],validate='one_to_one')
    assert len(df)==730;df.to_csv(out/'comparison_daily.csv',index=False)
    totals=[];pairs=[];names={'fixed':'固定策略','rolling':'滚动随机','without_attribution':'无归因自适应','with_attribution':'有归因自适应','optimal':'Optimal（真实输入）'}
    lines=['澳大利亚两案例五方法指定版本汇总','',
           '完整评价期2025-02-01—2026-01-31，每案例365天；利润单位澳元AUD。',
           '仅新算两个Optimal；现有四方法全部读取已完成存档，原代码和结果未覆盖。',
           '储能：原固定存档、滚动随机v1、现有两自适应。火电：最新共同模型固定、滚动随机v2、现有两自适应。',
           'Optimal：当天48时段真实能量价和真实FCAS价均预先已知，按原独立日初态和结算最大化利润。',
           '储能Optimal使用现存原源码的50 MW物理模型；火电使用最新共同模型；没有统计校准或附加风险偏好。',
           'Gurobi相对间隙目标1e-6；最优界和实际间隙逐日保存。它是给定日内模型的完全信息参考，不是跨日连续运行的全年联合最优。','']
    for asset,label in [('battery','储能'),('thermal','火电')]:
        g=df[df.asset==asset];assert len(g)==365 and not g[list(METHODS)+['optimal']].isna().any().any()
        lines.append(label)
        for m in (*METHODS,'optimal'):
            total=float(g[m].sum());totals.append(dict(asset=asset,method=m,version=versions()[asset][m],days=365,profit_aud=total))
            lines.append(f'{names[m]}：{total:,.2f}（{versions()[asset][m]}）')
        all_methods=(*METHODS,'optimal')
        for i,m in enumerate(all_methods):
            for n in all_methods[i+1:]:
                delta=g[m]-g[n]
                pairs.append(dict(asset=asset,method_a=m,method_b=n,paired_days=365,total_difference_aud=delta.sum(),
                                  positive_days=int((delta>.01).sum()),negative_days=int((delta<-.01).sum()),equal_days=int((abs(delta)<=.01).sum())))
        lines.append('')
    pd.DataFrame(totals).to_csv(out/'profit_summary.csv',index=False)
    pd.DataFrame(pairs).to_csv(out/'paired_differences.csv',index=False)
    monthly=df.assign(month=df.date.str[:7]).groupby(['asset','month'])[list(METHODS)+['optimal']].sum()
    monthly.to_csv(out/'comparison_monthly.csv')
    gap=opt.groupby('asset')[['profit_aud','solver_objective_aud','solver_bound_aud']].sum()
    gap['solver_bound_minus_objective_aud']=gap.solver_bound_aud-gap.solver_objective_aud
    gap.to_csv(out/'optimal_solver_bounds.csv')
    incompatible=read(out/'audit.json')['selected_battery_plan_feasibility_failed']
    exceptions=read(out/'comparison_exceptions.json')['archived_fixed_above_50mw_optimal_days']
    lines+=['重要的原固定存档口径差异：',
            f'储能原固定存档有{incompatible}天的动作超出现存原源码50 MW模型，最高充电和能量—FCAS联合功率达到100 MW。存档没有完整边界参数，不能仅据动作重建其全部历史约束。',
            f'其中{len(exceptions)}天原固定实际利润高于新50 MW Optimal。新Optimal适用于现存原源码、滚动v1和现有两自适应，不是混合旧固定存档的严格上界。',
            '原固定仍按用户选择保留原利润，不修改、删日或重新求解。其他储能方法的全部保存计划通过50 MW物理约束检查。',
            '所有方法真实价格和现金结算口径一致；旧固定、滚动v1与最新方法的预测投影/校准/选参流程不同。',
            '', '其他比较口径与局限：',
            '版本是在已查看结果后由用户指定；应在论文中明确版本选择，不将这张表描述成事前统一冻结协议得到的比较。',
            '储能滚动v1仍低于原固定；保留真实排序。四种实际方法仍继承离线修正能量预测、真实FCAS已知假设。',
            '每案例只有一条真实年度路径；本表报告累计利润和配对实际差额，不将365个相关日期作为独立年度重复试验给出路径置信区间。',
            '新Optimal全部730日通过输入、约束、现金、Gurobi状态和最优界核对；6例冷重放一致。',
            f'全部1460份被选储能交易计划现金复核通过，物理兼容检查{1460-incompatible}份通过、{incompatible}份原固定不通过，详细记录全部保留。',
            '两个Optimal与四参考的2920个日差额已记录；仅对同一模型可行的参考计划检验最优上界。','',
            '逐日路径：{battery,thermal}/YYYY-MM-DD/inputs.npz、distribution.json、model.lp、solver.log、result.json、settlement.json、completed.json。',
            'reference_sources.csv记录每个被引用存档；selected_versions.json固定版本选择；source_snapshot保存此次模型及原结算代码。',
            f'代码：{CODE}',f'结果：{out}']
    (out/'结果汇总.txt').write_text('\n'.join(lines)+'\n')
    write(out/'completion.json',dict(status='complete_with_reference_comparability_note',days_per_asset=365,daily_solves=730,cold_replays=6,
                                    incompatible_archived_battery_fixed_days=incompatible,existing_methods_rerun=False,external_api_calls=0))
    protocol=read(out/'protocol.json');protocol.update(status='complete',versions=versions(),
        battery_optimal_scope='Extant original-source 50 MW model; not a universal bound for the mixed old fixed archive.',
        reference_comparability='Archived battery fixed has '+str(incompatible)+' incompatible daily plans; retained as requested.')
    write(out/'protocol.json',protocol);write(out/'selected_versions.json',versions())
    print(pd.DataFrame(totals).to_string(index=False,float_format=lambda x:f'{x:,.2f}'),flush=True)

def main():
    p=argparse.ArgumentParser();p.add_argument('action',choices=['prepare','run','audit','summarize'])
    p.add_argument('--output',type=Path,default=DEFAULT);p.add_argument('--workers',type=int,default=2)
    p.add_argument('--start',default='2025-02-01');p.add_argument('--end',default='2026-01-31');args=p.parse_args()
    out=args.output.resolve()
    assert out not in [EXP/n for n in ['australia_rolling_v1','australia_rolling_v2','australia_adaptive_v1','australia_fixed_v1']]
    if args.action=='prepare':prepare(out)
    elif args.action=='run':run(out,args.workers,args.start,args.end)
    elif args.action=='audit':audit(out)
    else:summarize(out)

if __name__=='__main__':main()
