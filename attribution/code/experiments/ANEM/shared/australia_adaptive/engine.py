"""Causal weekly controller. Authorship is deliberately outside this program."""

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

import argparse,datetime,json,math,shutil
from concurrent.futures import ProcessPoolExecutor
Path = _workspace.WorkspacePath
import numpy as np
import pandas as pd
from common import *

def init():
    OUT.mkdir(exist_ok=True,parents=True)
    if (OUT/'protocol.json').exists():raise RuntimeError('Preserve existing experiment')
    with _workspace.mapped_call(np.load, [0], BASE/'aligned_inputs.npz') as z:f=z['forecast_energy'];a=z['actual'];dates=z['dates']
    price=(ROOT / _workspace.resolve_path('code/data/market_data/ANEM/PRICE'));times=pd.date_range('2025-01-18','2025-01-24 23:30',freq='30min')
    ff=_workspace.mapped_call(pd.read_csv, [0], price/'202501average_forcast.csv',parse_dates=['INTERVAL_DATETIME']).set_index('INTERVAL_DATETIME')
    aa=_workspace.mapped_call(pd.read_csv, [0], price/'202501.csv',parse_dates=['SETTLEMENTDATE']).set_index('SETTLEMENTDATE')
    extra_f=ff.loc[times,'RRP'].to_numpy().reshape(7,48);extra_a=aa.loc[times,COLS].to_numpy().reshape(7,48,11)
    f=np.concatenate([extra_f,f]);a=np.concatenate([extra_a,a]);dates=np.r_[pd.date_range('2025-01-18','2025-01-24').strftime('%Y-%m-%d').to_numpy(dtype='U10'),dates]
    assert f.shape==(379,48) and a.shape==(379,48,11) and np.isfinite(f).all() and np.isfinite(a).all()
    _workspace.mapped_call(np.savez_compressed, [0], OUT/'aligned_inputs.npz',forecast_energy=f,actual=a,dates=dates)
    write(OUT/'protocol.json',dict(status='registered_before_adaptive_results',assets=ASSETS,branches=BRANCHES,days=365,weeks=53,
        evaluation=['2025-02-01','2026-01-31'],proposal_budget=1,reasoning_days=3,validation_days=4,calibration_days=7,
        initial_and_fallback='rolling_v2',gate='sum validation gain > 0.01 AUD and >=3 of 4 days gain >= -0.01 AUD',
        policy_permissions='Both may freely author residual calibration, joint scenario weighting, per-time valuation, CVaR weight and planning-only startup/throughput penalties; physical model/cash/initial states fixed',
        attribution='Exact four time-block Shapley, historical deployed effective distribution, 16 coalitions; replace selected block centers with truth after calibration; freeze centered residuals, weights, options',
        causal_scope='Policy author sees only first3 historical days and own previously deployed source; execution calibration uses preceding7 days, same in diagnosis/validation/deployment',
        external_api_calls_scope='controller operations; proposal generation is recorded per case',external_api_calls=0,target_rank_imposed=False,author='External API proposals; one submission per case; recorded policies are a separate historical realization',
        limitations=['Original offline corrected forecasts retained','Actual FCAS treated as known','Method design follows observed baseline annual results; no untouched holdout claim'],
        original_results_preserved=True))
    (OUT/'baseline_strategy.py').write_text(BASE_CODE)
    snap=OUT/'source_snapshot';snap.mkdir()
    for p in Path(__file__).parent.glob('*.py'):_workspace.mapped_call(shutil.copy2, [0, 1], p,snap/p.name)
    _workspace.mapped_call(shutil.copytree, [0, 1], BASE/'source_snapshot',snap/'baseline_dependencies',dirs_exist_ok=True)
    print('Initialized 379 input dates; 365 evaluation days, 53 weeks, 212 proposals')

def save_solve(asset,d,actual,dest,inputs=None):
    dest.mkdir(parents=True,exist_ok=True)
    if (dest/'completed.json').exists():return dest
    d=validate(d);write(dest/'distribution.json',d)
    if inputs is not None:_workspace.mapped_call(np.savez_compressed, [0], dest/'inputs.npz',**inputs)
    r=solve(asset,d,actual[:,1:],dest/'model.lp');cash=settle(asset,r,actual)
    write(dest/'result.json',r);write(dest/'settlement.json',cash)
    write(dest/'completed.json',dict(profit_aud=cash['profit_aud'],solver=r['solver']))
    return dest

def baseline(asset,i):
    f,a,dates=data();dest=OUT/'baseline'/asset/str(dates[i])
    if all((dest/k).exists() for k in ('completed.json','selection.json','distribution.json')):return dest
    if dates[i]>='2025-02-01':
        _workspace.mapped_call(shutil.copytree, [0, 1], BASE/asset/str(dates[i]),dest,ignore=shutil.ignore_patterns('validation'),dirs_exist_ok=True)
        with _workspace.mapped_call(np.load, [0], dest/'inputs.npz') as z:sc=z['energy_scenarios'];w=z['weights']
        write(dest/'distribution.json',dict(scenarios=sc,weights=w,options={}))
        write(dest/'baseline_provenance.json',dict(source=str(BASE/asset/str(dates[i])),unaltered_result=True))
        return dest
    assert i>=7;start=i-7;candidates=[]
    for alpha in [0.,.25,.5,1.]:
        vals=[]
        for j in range(i-4,i):
            raw=f[j][None]+alpha*(a[start:j,:,0]-f[start:j]);sc=np.clip(raw,-1000,20300)
            vd=dest/'calibration_validation'/str(dates[j])/str(alpha)
            save_solve(asset,dict(scenarios=sc),a[j],vd,dict(forecast=f[j],actual=a[j],history_forecasts=f[start:j],history_actuals=a[start:j],history_dates=dates[start:j]))
            vals.append(read(vd/'settlement.json')['profit_aud'])
        candidates.append(dict(alpha=alpha,profits=vals,total=sum(vals)))
    best=max(x['total'] for x in candidates);alpha=next(x['alpha'] for x in candidates if x['total']>=best-.01)
    sc=np.clip(f[i][None]+alpha*(a[start:i,:,0]-f[start:i]),-1000,20300)
    save_solve(asset,dict(scenarios=sc),a[i],dest,dict(forecast_energy=f[i],actual=a[i],history_forecast=f[start:i],history_actual=a[start:i],history_dates=dates[start:i],energy_scenarios=sc,weights=np.full(7,1/7),alpha=alpha))
    write(dest/'selection.json',dict(selected_alpha=alpha,candidates=candidates,history_dates=dates[start:i],warmup=True))
    return dest

def execute(asset,i,source,dest):
    if (dest/'completed.json').exists():return dest
    f,a,dates=data();base=baseline(asset,i);bd=read(base/'distribution.json');alpha=read(base/'selection.json')['selected_alpha']
    d=policy(source)(f[i].copy(),f[i-7:i].copy(),a[i-7:i,:,0].copy(),np.asarray(bd['scenarios']).copy(),alpha)
    save_solve(asset,d,a[i],dest,dict(forecast=f[i],actual=a[i],history_forecasts=f[i-7:i],history_actuals=a[i-7:i],history_dates=dates[i-7:i],baseline_scenarios=bd['scenarios'],baseline_alpha=alpha,date=dates[i]))
    _workspace.mapped_call(shutil.copy2, [0, 1], source,dest/'strategy.py');return dest

def attribution(asset,src,i,dest):
    f,a,dates=data();d=validate(read(src/'distribution.json'));sc=d['scenarios'];mean=d['weights']@sc;residual=sc-mean
    rows=[]
    for mask in range(16):
        p=dest/f'coalition_{mask:02d}'
        if mask==0:
            if not p.exists():_workspace.mapped_call(shutil.copytree, [0, 1], src,p,ignore=shutil.ignore_patterns('validation','calibration_validation'))
        else:
            center=mean.copy()
            for k in range(4):
                if mask&(1<<k):center[k*12:(k+1)*12]=a[i,k*12:(k+1)*12,0]
            cf=dict(scenarios=center[None]+residual,weights=d['weights'],options=d['options'])
            save_solve(asset,cf,a[i],p,dict(actual=a[i],frozen_scenarios=sc,frozen_weights=d['weights'],corrected_mask=mask,date=dates[i]))
        rows.append(components(asset,read(p/'settlement.json')))
    keys=list(rows[0]);values=np.array([[r[k] for k in keys] for r in rows]);shap=np.zeros((4,len(keys)))
    for k in range(4):
        for mask in range(16):
            if mask&(1<<k):continue
            n=mask.bit_count();shap[k]+=math.factorial(n)*math.factorial(3-n)/24*(values[mask|(1<<k)]-values[mask])
    closure=float(np.max(np.abs(shap.sum(0)-(values[-1]-values[0]))));assert closure<1e-5
    assert abs(rows[0]['profit']-read(src/'settlement.json')['profit_aud'])<1e-6
    result=dict(date=dates[i],contributions={b:dict(zip(keys,shap[k])) for k,b in enumerate(BLOCKS)},null_profit=values[0,-1],all_corrected_profit=values[-1,-1],closure_error=closure,
        state_source=str(src),coalitions=rows,interpretation='Replace effective centers after calibration; centered residuals, weights, planning options and actual settlement fixed. Not a future-information deployable policy.')
    write(dest/'report.json',result);return result

def prepare_asset(args):
    asset,week=args;f,a,dates=data();start,end=bounds(week)
    for i in range(start-7,start):baseline(asset,i)
    for branch in BRANCHES:
        dest=folder(asset,branch,week);dest.mkdir(parents=True,exist_ok=True)
        if (dest/'agent_input.json').exists():continue
        prev=folder(asset,branch,week-1)
        if week>1:assert (prev/'completed.json').exists()
        source=prev/'accepted_strategy.py' if week>1 else OUT/'baseline_strategy.py';_workspace.mapped_call(shutil.copy2, [0, 1], source,dest/'previous_strategy.py')
        records=[];effective=[];reports=[]
        for i in range(start-7,start-4):
            src=prev/'deployment'/str(dates[i]) if week>1 else baseline(asset,i)
            dist=validate(read(src/'distribution.json'));center=dist['weights']@dist['scenarios'];effective.append(center)
            records.append(dict(date=dates[i],cash=components(asset,read(src/'settlement.json')),baseline_alpha=read(baseline(asset,i)/'selection.json')['selected_alpha']))
            if branch=='with_attribution':reports.append(attribution(asset,src,i,dest/'attribution_cache'/str(dates[i])))
        e=a[start-7:start-4,:,0]-f[start-7:start-4];ec=a[start-7:start-4,:,0]-np.array(effective)
        stats={}
        for k,b in enumerate(BLOCKS):
            x=e[:,k*12:(k+1)*12];y=ec[:,k*12:(k+1)*12]
            stats[b]=dict(raw_bias=float(x.mean()),raw_mae=float(abs(x).mean()),effective_bias=float(y.mean()),effective_mae=float(abs(y).mean()),raw_daily_bias=x.mean(1),effective_daily_bias=y.mean(1),raw_q10_q50_q90=np.quantile(x,[.1,.5,.9]))
        packet=dict(asset=asset,branch=branch,week=week,reasoning_dates=dates[start-7:start-4],information_end=dates[start-5],
            error_direction='actual minus forecast',error_unit='AUD/MWh',block_errors=stats,realized_feedback=records,
            previous_accepted=read(prev/'completed.json')['accepted'] if week>1 else False,proposal_budget=1,author='proposal_submission',
            shared_permissions='Forecast calibration, scenario/weight design and optional risk/startup/throughput planning penalties; no physical or cash changes',
            author_exclusions='No validation/deployment for current week, future truth, other-branch proposals or future profits')
        _workspace.mapped_call(np.savez_compressed, [0], dest/'author_inputs.npz',forecasts=f[start-7:start-4],actual_prices=a[start-7:start-4,:,0],effective_prices=effective,dates=dates[start-7:start-4])
        if branch=='with_attribution':
            report=dict(days=reports,contributions={b:{k:sum(r['contributions'][b][k] for r in reports) for k in reports[0]['contributions'][b]} for b in BLOCKS},information_end=dates[start-5])
            write(dest/'attribution_report.json',report)
        write(dest/'agent_input.json',packet)
    return asset

def show(week,branch):
    def compact(x):
        if isinstance(x,dict):return {k:compact(v) for k,v in x.items()}
        if isinstance(x,list):return [compact(v) for v in x]
        if isinstance(x,float):return round(x,3)
        return x
    for asset in ASSETS:
        p=folder(asset,branch,week);row=read(p/'agent_input.json')
        row['previous_strategy']=(p/'previous_strategy.py').read_text()
        if branch=='with_attribution':row['attribution']=read(p/'attribution_report.json')['contributions']
        print(json.dumps(compact(plain(row)),ensure_ascii=False,separators=(',',':')))

def record(asset,branch,week,source,evidence,expected,uncertainty):
    dest=folder(asset,branch,week);packet=read(dest/'agent_input.json')
    assert not (dest/'proposal.py').exists(),'One proposal only; no outcome-based replacement'
    compile(source,'proposal.py','exec');(dest/'proposal.py').write_text(source)
    try:
        f,a,dates=data();start,_=bounds(week)
        for i in range(start-7,start-4):
            b=baseline(asset,i);d=read(b/'distribution.json');alpha=read(b/'selection.json')['selected_alpha']
            validate(policy(dest/'proposal.py')(f[i].copy(),f[i-7:i].copy(),a[i-7:i,:,0].copy(),np.asarray(d['scenarios']),alpha))
    except Exception:
        (dest/'proposal.py').rename(dest/'proposal_interface_error.py');raise
    write(dest/'agent_decision.json',dict(author='proposal_submission',proposal_count=1,information_end=packet['information_end'],evidence=evidence,expected_effect=expected,uncertainty=uncertainty,source='proposal.py',external_api_calls=0))
    (dest/'strategy_reasoning.txt').write_text(f'{asset} {branch} 第{week}周\n证据：{evidence}\n修改及预期：{expected}\n不确定性：{uncertainty}\n')

def freeze(week):
    entries=[]
    for asset in ASSETS:
        for branch in BRANCHES:
            p=folder(asset,branch,week);r=read(p/'agent_decision.json');assert r['proposal_count']==1
            entries.append(dict(asset=asset,branch=branch,source=(p/'proposal.py').read_text()))
    path=OUT/'frozen_weeks'/f'week_{week:02d}.json'
    if path.exists():assert read(path)['entries']==entries
    else:write(path,dict(week=week,entries=entries,frozen_before_validation=True))

def evaluate_asset(args):
    asset,week=args;start,end=bounds(week);f,a,dates=data();manifest=read(OUT/'frozen_weeks'/f'week_{week:02d}.json')
    for branch in BRANCHES:
        dest=folder(asset,branch,week)
        assert next(e['source'] for e in manifest['entries'] if e['asset']==asset and e['branch']==branch)==(dest/'proposal.py').read_text()
        if (dest/'completed.json').exists():continue
        val=[]
        for i in range(start-4,start):
            cp=execute(asset,i,dest/'proposal.py',dest/'validation'/str(dates[i]));bp=baseline(asset,i)
            cv=read(cp/'settlement.json')['profit_aud'];bv=read(bp/'settlement.json')['profit_aud']
            val.append(dict(date=dates[i],candidate_profit_aud=cv,baseline_profit_aud=bv,gain_aud=cv-bv))
        gains=np.array([r['gain_aud'] for r in val]);accepted=bool(gains.sum()>.01 and (gains>=-.01).sum()>=3)
        write(dest/'economic_acceptance.json',dict(accepted=accepted,candidate_count=1,daily=val,total_gain_aud=gains.sum(),noninferior_days=int((gains>=-.01).sum())))
        source=(dest/'proposal.py').read_text() if accepted else BASE_CODE;(dest/'accepted_strategy.py').write_text(source)
        for i in range(start,end):
            dp=dest/'deployment'/str(dates[i])
            if accepted:execute(asset,i,dest/'accepted_strategy.py',dp)
            else:
                bp=baseline(asset,i)
                if not dp.exists():_workspace.mapped_call(shutil.copytree, [0, 1], bp,dp,ignore=shutil.ignore_patterns('calibration_validation'))
                _workspace.mapped_call(shutil.copy2, [0, 1], dest/'accepted_strategy.py',dp/'strategy.py')
                write(dp/'fallback.json',dict(reason='Did not pass prespecified historical gate',source=str(bp)))
        write(dest/'completed.json',dict(asset=asset,branch=branch,week=week,accepted=accepted,proposal_count=1,deployment_days=end-start,external_api_calls=0))
    return asset

def progress():
    count=sum((folder(a,b,w)/'completed.json').exists() for a in ASSETS for b in BRANCHES for w in range(1,54))
    write(OUT/'progress.json',dict(completed_branch_weeks=count,expected=212));print('Completed branch-weeks',count,'/212')

def main():
    p=argparse.ArgumentParser();p.add_argument('action',choices=['init','prepare','show','freeze','evaluate','progress']);p.add_argument('--week',type=int);p.add_argument('--branch',choices=BRANCHES);args=p.parse_args()
    if args.action=='init':init()
    elif args.action=='show':show(args.week,args.branch)
    elif args.action=='freeze':freeze(args.week)
    elif args.action in ('prepare','evaluate'):
        fn=prepare_asset if args.action=='prepare' else evaluate_asset
        with ProcessPoolExecutor(max_workers=2) as pool:
            for v in pool.map(fn,[(a,args.week) for a in ASSETS]):print(args.action,args.week,v,flush=True)
        progress()
    else:progress()
if __name__=='__main__':main()
