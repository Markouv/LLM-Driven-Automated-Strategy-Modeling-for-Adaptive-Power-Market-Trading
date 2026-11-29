"""Recompute the fixed policy using the completed Australian common model."""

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
import argparse, importlib.metadata, json, shutil, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import pandas as pd

CODE = Path(__file__).resolve().parent
ROOT = _workspace.WorkspacePath(_workspace.PROJECT_ROOT)
ADAPT = (ROOT / _workspace.resolve_path('code/attribution/results/ANEM/shared/australia_adaptive_v1'))
DEFAULT = (ROOT / _workspace.resolve_path('code/attribution/results/ANEM/shared/australia_fixed_v1'))
sys.path.insert(0, str((ROOT / _workspace.resolve_path('code/attribution/code/experiments/ANEM/shared/australia_adaptive'))))
import common as C
from strategy import build_distribution

def read(p):
    return json.loads(Path(p).read_text())

def prepare(out):
    assert not (out / 'protocol.json').exists(), 'Use run to resume an existing run.'
    out.mkdir(parents=True, exist_ok=True)
    with _workspace.mapped_call(np.load, [0], ADAPT / 'aligned_inputs.npz') as z:
        mask=(z['dates'] >= '2025-02-01') & (z['dates'] <= '2026-01-31')
        f=z['forecast_energy'][mask]; a=z['actual'][mask]; dates=z['dates'][mask]
    assert len(dates)==365 and len(set(dates))==365
    _workspace.mapped_call(np.savez_compressed, [0], out/'aligned_inputs.npz', forecast_energy=f, actual=a, dates=dates)
    _workspace.mapped_call(shutil.copy2, [0, 1], CODE/'strategy.py', out/'strategy.py')
    C.write(out/'protocol.json', dict(status='registered_before_fixed_results',
        assets=['thermal','battery'], period=['2025-02-01','2026-01-31'], days=365,
        definition='Fixed model and parameters; solve the current daily point forecast, without history calibration, risk tuning, validation selection or weekly updates.',
        input_source=str(ADAPT/'aligned_inputs.npz'), history_days_used=0,
        energy_forecast='Existing offline-corrected energy forecast; no new correction fitted here.',
        fcas='Original common assumption: actual FCAS prices are known for planning.',
        price_bounds=[-1000,20300], price_projection_points=int(((f<-1000)|(f>20300)).sum()),
        daily_horizon_hours=24, periods=48, interval_hours=.5, independent_day_state=True,
        shared_model=str((ROOT / _workspace.resolve_path('code/attribution/code/experiments/ANEM/shared/australia_adaptive/common.py'))),
        solver='Gurobi', threads_per_model=1, relative_gap=1e-4,
        physical_constraints_initial_state_and_settlement='Unchanged common v2/adaptive model.',
        new_external_api_calls=0, ranking_used_for_selection=False, old_results_preserved=True))
    C.write(out/'runtime_environment.json', dict(python=sys.version, executable=sys.executable,
        packages={n:importlib.metadata.version(n) for n in ['numpy','pandas','gurobipy']}))
    snap=out/'source_snapshot';snap.mkdir()
    for p in CODE.iterdir():
        if p.is_file():_workspace.mapped_call(shutil.copy2, [0, 1], p,snap/p.name)
    for name in ['shared/australia_adaptive','thermal/rolling_stochastic','storage/rolling_stochastic']:
        dep=snap/'dependencies'/name;dep.mkdir(parents=True)
        for p in ((ROOT / _workspace.resolve_path('code/attribution/code/experiments/ANEM'))/name).glob('*.py'):_workspace.mapped_call(shutil.copy2, [0, 1], p,dep/p.name)
    for name in ['BW','Battery']:
        dep=snap/'dependencies'/'settlement'/name;dep.mkdir(parents=True)
        _workspace.mapped_call(shutil.copy2, [0, 1], (ROOT / _workspace.resolve_path('code/attribution/code/strategies/ANEM'))/name/'settlement.py',dep/'settlement.py')
    _workspace.mapped_call(shutil.copy2, [0, 1], (ROOT / _workspace.resolve_path('code/attribution/results/ANEM/shared/australia_rolling_v1/thermal_unit_params.json')),out/'thermal_unit_params.json')
    print('Prepared 365 dates for each asset; zero history calibration.',flush=True)

def solve_day(task):
    asset,i,output=task;out=Path(output)
    with _workspace.mapped_call(np.load, [0], out/'aligned_inputs.npz') as z:
        f=z['forecast_energy'][i];a=z['actual'][i];date=str(z['dates'][i])
    dest=out/asset/date;dest.mkdir(parents=True,exist_ok=True)
    if (dest/'completed.json').exists():return read(dest/'completed.json')
    assert (out/'strategy.py').read_text()==(CODE/'strategy.py').read_text()
    d=C.validate(build_distribution(f))
    _workspace.mapped_call(np.savez_compressed, [0], dest/'inputs.npz',forecast_energy=f,planning_fcas=a[:,1:],actual=a,date=date)
    C.write(dest/'distribution.json',d)
    result=C.solve(asset,d,a[:,1:],dest/'model.lp')
    cash=C.settle(asset,result,a)
    C.write(dest/'result.json',result);C.write(dest/'settlement.json',cash)
    done=dict(asset=asset,date=date,profit_aud=cash['profit_aud'],solver=result['solver'],
              history_days_used=0,calibration_strength=0,weekly_strategy_updates=0)
    C.write(dest/'completed.json',done)
    return done

def run(out,workers):
    assert read(out/'protocol.json')['history_days_used']==0
    tasks=[(asset,i,str(out)) for i in range(365) for asset in C.ASSETS]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for n,r in enumerate(pool.map(solve_day,tasks),1):
            if n%50==0 or n==730:
                C.write(out/'progress.json',dict(completed=n,total=730,last_date=r['date']))
                print('Completed',n,'/730; last date',r['date'],flush=True)
    C.write(out/'execution_completion.json',dict(status='complete_pending_audit',daily_solves=730,external_api_calls=0))

def audit(out):
    assert (out/'execution_completion.json').exists()
    sys.modules['models']=C.V2
    check=C.load('fixed_independent_audit',(ROOT / _workspace.resolve_path('code/attribution/code/experiments/ANEM/shared/market_audit.py')))
    errors=np.zeros(2);replays=[];count=0
    with _workspace.mapped_call(np.load, [0], out/'aligned_inputs.npz') as z:f=z['forecast_energy'];a=z['actual'];dates=z['dates']
    for asset in C.ASSETS:
        for i,date in enumerate(dates):
            dest=out/asset/str(date);d=C.validate(read(dest/'distribution.json'))
            assert np.array_equal(d['scenarios'],np.clip(f[i],-1000,20300)[None])
            assert np.array_equal(d['weights'],[1.]) and d['options']=={}
            with _workspace.mapped_call(np.load, [0], dest/'inputs.npz') as z:
                assert np.array_equal(z['forecast_energy'],f[i]) and np.array_equal(z['actual'],a[i])
                assert np.array_equal(z['planning_fcas'],a[i,:,1:])
                assert not any('history' in k for k in z.files)
            r=read(dest/'result.json');cash=read(dest/'settlement.json');done=read(dest/'completed.json')
            errors=np.maximum(errors,check.verify(asset,r,d['scenarios'],a[i],cash))
            assert abs(done['profit_aud']-cash['profit_aud'])<1e-8
            assert done['history_days_used']==done['calibration_strength']==done['weekly_strategy_updates']==0
            assert (dest/'model.lp').stat().st_size>0
            count+=1
            if date in ['2025-02-01','2025-07-15','2026-01-31'] or (asset=='thermal' and date in ['2025-03-06','2025-03-07']):
                replay=out/'audit_replays'/asset/str(date);replay.mkdir(parents=True,exist_ok=True)
                new=C.solve(asset,d,a[i,:,1:],replay/'model.lp');money=C.settle(asset,new,a[i])
                C.write(replay/'result.json',new);C.write(replay/'settlement.json',money)
                delta=abs(money['profit_aud']-cash['profit_aud']);assert delta<.001
                actions=[]
                if asset=='thermal':
                    for uid in r['units']:
                        actions.extend(np.max(abs(np.array(new['units'][uid][k])-r['units'][uid][k])) for k in ['Q_E','Q_AS','u','v','w'])
                else:actions.extend(np.max(abs(np.array(new[k])-r[k])) for k in ['P_d','P_c','A','E','u'])
                assert max(actions)<.001
                replays.append(dict(asset=asset,date=str(date),profit_error_aud=delta,max_action_error=float(max(actions))))
            if count%100==0:print('Audited',count,flush=True)
    assert count==730 and len(replays)==8
    report=dict(status='passed',daily_solves=count,cold_replays=replays,
                max_objective_reconstruction_error_aud=float(errors[0]),max_cash_error_aud=float(errors[1]),
                history_calibration=False,external_api_calls=0)
    C.write(out/'audit.json',report);print(json.dumps(report,ensure_ascii=False),flush=True)

def summarize(out):
    assert read(out/'audit.json')['status']=='passed'
    rows=[read(p) for asset in C.ASSETS for p in sorted((out/asset).glob('*/completed.json'))]
    df=pd.DataFrame([{k:v for k,v in r.items() if k!='solver'} for r in rows]);assert len(df)==730
    assert not df.duplicated(['asset','date']).any()
    df.to_csv(out/'daily_profit.csv',index=False)
    old=_workspace.mapped_call(pd.read_csv, [0], ADAPT/'comparison_daily.csv')
    rolling = _workspace.mapped_call(pd.read_csv, [0], ROOT / _workspace.resolve_path('code/attribution/results/ANEM/shared/paper_rolling.csv'))
    old = old.drop(columns=['rolling_stochastic_profit_aud'], errors='ignore').merge(rolling, on=['asset','date'], validate='one_to_one')
    joined=df[['asset','date','profit_aud']].rename(columns={'profit_aud':'fixed_profit_aud'}).merge(old,on=['asset','date'],validate='one_to_one')
    assert len(joined)==730
    joined.to_csv(out/'comparison_daily.csv',index=False)
    methods=['fixed_profit_aud','rolling_stochastic_profit_aud','without_attribution','with_attribution']
    names=dict(fixed_profit_aud='新固定策略',rolling_stochastic_profit_aud='滚动随机',without_attribution='新无归因自适应',with_attribution='新有归因自适应')
    totals=[];pairs=[];archive=[]
    for asset,g in joined.groupby('asset'):
        assert len(g)==365 and not g[methods].isna().any().any()
        for m in methods:totals.append(dict(asset=asset,method=m,days=365,profit_aud=g[m].sum()))
        for i,m in enumerate(methods):
            for n in methods[i+1:]:
                delta=g[m]-g[n]
                pairs.append(dict(asset=asset,method_a=m,method_b=n,paired_days=365,total_difference_aud=delta.sum(),
                                  positive_days=int((delta>.01).sum()),negative_days=int((delta<-.01).sum()),equal_days=int((abs(delta)<=.01).sum())))
        if 'archived_fixed_profit_aud' not in g:
            continue
        valid=g.dropna(subset=['archived_fixed_profit_aud'])
        archive.append(dict(asset=asset,common_days=len(valid),new_fixed_common_profit_aud=valid.fixed_profit_aud.sum(),
                            archived_fixed_common_profit_aud=valid.archived_fixed_profit_aud.sum(),
                            difference_aud=(valid.fixed_profit_aud-valid.archived_fixed_profit_aud).sum(),
                            missing_archived_dates=g.loc[g.archived_fixed_profit_aud.isna(),'date'].tolist()))
    table=pd.DataFrame(totals);table.to_csv(out/'profit_summary.csv',index=False)
    pd.DataFrame(pairs).to_csv(out/'paired_differences.csv',index=False)
    C.write(out/'archived_fixed_common_period_comparison.json',archive)
    lines=['澳大利亚固定策略重跑结果','',
           '评价期2025-02-01—2026-01-31，两案例均完整365天，单位澳元AUD。',
           '固定的是模型、参数与规则；每天根据已有预测重新求解交易量。无历史误差校准、风险调参、验收选参或每周策略更新。',
           '沿用刚完成自适应实验的共同模型、独立日初态、原始结算及既有离线修正能量预测；FCAS真实价格仍视为已知。',
           '按共同价格范围[-1000,20300]投影，67个预测点被投影；未做额外预测修正。全部730日重新Gurobi求解，没有复用旧固定或基线的交易决策。','']
    for asset,label in [('thermal','火电'),('battery','储能')]:
        lines.append(label)
        for r in totals:
            if r['asset']==asset:lines.append(f"{names[r['method']]}：{r['profit_aud']:,.2f}，365天")
        lines.append('')
    lines+=['本轮固定基线与三种现有方法使用相同365天。四方法实际日利润配对差额见paired_differences.csv。',
            '旧固定存档另行保留。火电旧记录缺2025-03-06和03-07，且部分日期估值版本混用，不能用其363天总利润作为本轮365天固定基线。共同日期比较见archived_fixed_common_period_comparison.json。',
            '全部730个日模型通过物理约束、Gurobi状态及现金核对；8个独立冷重放（含旧固定缺失的两天）交易与利润一致。',
            '本轮只有一条真实年度数据路径，不将365个相关日或内部情景当作独立年度样本声称场景置信区间。',
            '历史自适应生成过程并非独立盲测；这里仅追加固定基线，不改动旧策略、自适应或滚动结果。','',
            '每日路径：{thermal,battery}/YYYY-MM-DD/inputs.npz、distribution.json、model.lp、result.json、settlement.json、completed.json。',
            f'代码：{CODE}',f'结果：{out}']
    (out/'结果汇总.txt').write_text('\n'.join(lines)+'\n')
    C.write(out/'completion.json',dict(status='complete',days_per_asset=365,daily_solves=730,cold_replays=8,external_api_calls=0,original_results_preserved=True))
    protocol=read(out/'protocol.json');protocol['status']='complete';C.write(out/'protocol.json',protocol)
    print(table.to_string(index=False,float_format=lambda x:f'{x:,.2f}'))

def main():
    p=argparse.ArgumentParser();p.add_argument('action',choices=['prepare','run','audit','summarize']);p.add_argument('--output',type=Path,default=DEFAULT);p.add_argument('--workers',type=int,default=2);args=p.parse_args()
    out=args.output.resolve()
    assert out not in [ADAPT,C.BASE] and ADAPT not in out.parents and C.BASE not in out.parents
    if args.action=='prepare':prepare(out)
    elif args.action=='run':run(out,args.workers)
    elif args.action=='audit':audit(out)
    else:summarize(out)

if __name__=='__main__':main()
