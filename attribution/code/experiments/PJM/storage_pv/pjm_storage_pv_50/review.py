"""Independent structural checks, exact seed replay and descriptive diagnostics.

No strategy/solver/API modules are imported. The summaries do not rank scenarios
by profit. Statistical checks describe achieved errors after physical projection.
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
import json
import shutil
import numpy as np
import pandas as pd
from scenarios import ROOT, OUT, KEYS, NAMES, POINTS, native, six, generate_one, write_json


def load(path):
    with _workspace.mapped_call(np.load, [0], path,allow_pickle=False) as z:return {k:z[k] for k in z.files}


def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=OUT);args=p.parse_args();out=args.out
    t=load(out/'truth.npz');truth={k:t[k] for k in KEYS};dates=t['dates'];d=len(dates)
    ref=json.loads((out/'reference.json').read_text())
    mask={k:(t['daylight_da'] if k=='da_pv' else t['daylight_rt'] if k=='rt_pv' else np.ones_like(t[k],bool)) for k in KEYS}
    assert len(dates)==153 and len(np.unique(dates))==153
    assert np.array_equal(t['da_pv'],t['rt_pv'].reshape(d,24,2).mean(2))
    evaluation=dates>='2025-06-15';assert evaluation.sum()==139
    metrics=[];stages=[];pulses=[];summary=[];daily=[];corrs=[];checks=[]
    max_replay_error=0.;previous=None;night_failures=0;bound_failures=0
    for sid in range(1,51):
        f=load(out/f'scenarios/formal/formal_{sid:03d}.npz')
        latent=load(out/f'diagnostics/latent/formal_{sid:03d}.npz')
        meta=json.loads((out/f'metadata/formal_{sid:03d}.json').read_text())
        assert meta['seed_prefix']==[20261124,410,sid]
        assert np.array_equal(f['dates'],dates) and np.array_equal(f['issued_at_utc'],t['issued_at_utc'])
        assert sorted(meta['event_order'])==[f'E{i}' for i in range(1,8)]
        assert len(meta['stages'])==8 and sum(meta['durations'])==153
        assert min(meta['durations'])>=14 and max(meta['durations'])<=28
        assert len(meta['pulses'])==2 and len({x['stage'] for x in meta['pulses']})==2
        assert {x['kind'] for x in meta['pulses']}=={'bias','volatility'}
        for stage in meta['stages']:
            start,end=stage['start_day'],stage['end_day_exclusive']
            assert stage['start_date']==dates[start] and stage['end_date']==dates[end-1]
            assert (latent['stage_id'][start:end]==stage['stage']).all()
            untouched=[j for j,k in enumerate(KEYS) if k not in stage['variables']]
            assert np.array_equal(np.array(stage['old_bias'])[untouched],np.array(stage['new_bias'])[untouched])
            assert np.array_equal(np.array(stage['old_sd'])[untouched],np.array(stage['new_sd'])[untouched])
            stages.append(dict(scenario_id=f'{sid:03d}',**stage))
        for pulse in meta['pulses']:
            stage=meta['stages'][pulse['stage']-1]
            assert 1<=pulse['days']<=3
            assert pulse['start_day']>=stage['start_day']+stage['ramp_days']+3
            assert pulse['start_day']+pulse['days']<=stage['end_day_exclusive']-3
            pulses.append(dict(scenario_id=f'{sid:03d}',**pulse))
        raw=native(latent['raw_forecast']);record=dict(scenario_id=f'{sid:03d}',event_order=' → '.join(meta['event_order']))
        for j,key in enumerate(KEYS):
            assert f[key].shape==(153,POINTS[j]) and np.isfinite(f[key]).all()
            if 'pv' in key:
                night_failures+=int((f[key][~mask[key]]!=0).sum())
                bound_failures+=int(((f[key]<0)|(f[key]>1)).sum())
                expected=np.where(mask[key],np.clip(raw[key],0,1),0)
            else:expected=raw[key]
            assert np.array_equal(f[key],expected)
            for scope,days in [('全部153天',np.ones(d,bool)),('评价139天',evaluation)]:
                error=f[key][days]-truth[key][days];active=mask[key][days]
                av=error[active];pred=f[key][days];rv=raw[key][days]
                row=dict(scenario_id=f'{sid:03d}',variable=key,variable_cn=NAMES[j],scope=scope,
                    unit='USD/MWh' if j<2 else 'capacity_factor',count=int(error.size),active_count=int(active.sum()),
                    bias=float(error.mean()),mae=float(np.abs(error).mean()),rmse=float(np.sqrt((error**2).mean())),
                    std=float(error.std(ddof=1)),error_p05=float(np.quantile(error,.05)),error_p95=float(np.quantile(error,.95)),
                    active_bias=float(av.mean()),active_mae=float(np.abs(av).mean()),active_rmse=float(np.sqrt((av**2).mean())),
                    forecast_min=float(pred.min()),forecast_max=float(pred.max()),
                    negative_forecast_count=int((pred<0).sum()),
                    daylight_bound_projection_rate=float((((rv<0)|(rv>1)) & active).sum()/active.sum()) if j>=2 else 0.,
                    dark_zero_projection_count=int(((rv!=0)&~active).sum()) if j>=2 else 0,
                    raw_mae_all=float(np.abs(rv-truth[key][days]).mean()),
                    target_light_day_fraction=float((latent['sd_target_state'][days,j]==0).mean()),
                    target_medium_day_fraction=float((latent['sd_target_state'][days,j]==1).mean()),
                    target_heavy_day_fraction=float((latent['sd_target_state'][days,j]==2).mean()))
                metrics.append(row)
                if scope=='全部153天':
                    record[f'{key}_mae']=row['mae'];record[f'{key}_active_mae']=row['active_mae']
                    if j>=2:record[f'{key}_clip_rate']=row['daylight_bound_projection_rate']
            for day in range(d):
                error=f[key][day]-truth[key][day];am=mask[key][day]
                daily.append(dict(scenario_id=f'{sid:03d}',date=dates[day],variable=key,
                    bias=float(error.mean()),mae=float(np.abs(error).mean()),
                    active_bias=float(error[am].mean()),active_mae=float(np.abs(error[am]).mean()),
                    stage=int(latent['stage_id'][day])))
        price_spread=f['da_price']-f['rt_price'].reshape(d,24,2).mean(2)
        true_spread=truth['da_price']-truth['rt_price'].reshape(d,24,2).mean(2)
        record['spread_direction_error_rate']=float((np.sign(price_spread)!=np.sign(true_spread)).mean())
        summary.append(record)
        # Full replay of all 50 seeds checks serialized forecasts and latent arrays.
        replay,_,rl=generate_one(sid,truth,mask,ref,dates)
        for key in KEYS:
            diff=float(np.max(np.abs(replay[key]-f[key])));max_replay_error=max(max_replay_error,diff)
            assert np.array_equal(replay[key],f[key])
        for key in latent:assert np.array_equal(rl[key],latent[key])
        combined=six({k:f[k] for k in KEYS})
        if previous is not None:assert not np.array_equal(combined,previous)
        previous=combined
        normalized=((latent['error_raw']-latent['mu'])/latent['sigma']).reshape(-1,6)
        corrs.append(np.corrcoef(normalized,rowvar=False))
        checks.append(dict(scenario_id=f'{sid:03d}',complete=True,events=7,pulses=2,replay_max_abs_error=0.))
    assert night_failures==bound_failures==0
    manifest=json.loads((out/'source_manifest.json').read_text())
    assert all((ROOT/r['path']).stat().st_size==r['bytes'] for r in manifest)
    metric_frame=pd.DataFrame(metrics);(out/'review').mkdir(exist_ok=True)
    metric_frame.to_csv(out/'review/error_metrics.csv',index=False)
    pd.DataFrame(summary).to_csv(out/'review/scenario_summary.csv',index=False)
    pd.DataFrame(daily).to_csv(out/'review/daily_errors.csv',index=False)
    for name,rows in [('stages',stages),('pulses',pulses)]:
        simple=[{k:json.dumps(v,ensure_ascii=False) if isinstance(v,list) else v for k,v in row.items()} for row in rows]
        pd.DataFrame(simple).to_csv(out/f'review/{name}.csv',index=False)
    aggregate=[]
    for key,name in zip(KEYS,NAMES):
        sub=metric_frame[(metric_frame.variable==key)&(metric_frame.scope=='全部153天')]
        aggregate.append(dict(variable=key,name=name,unit='USD/MWh' if 'price' in key else 'capacity_factor',
            mae_mean=float(sub.mae.mean()),mae_min=float(sub.mae.min()),mae_median=float(sub.mae.median()),mae_max=float(sub.mae.max()),
            mean_bias=float(sub.bias.mean()),active_mae_mean=float(sub.active_mae.mean()),
            active_clip_rate_mean=float(sub.daylight_bound_projection_rate.mean()),active_clip_rate_max=float(sub.daylight_bound_projection_rate.max()),
            forecast_min=float(sub.forecast_min.min()),forecast_max=float(sub.forecast_max.max())))
    audit=dict(status='passed',scenario_count=50,native_shapes={'da':[153,24],'rt':[153,48]},
        dates=[str(dates[0]),str(dates[-1])],forecast_values=1101600,
        total_stages=len(stages),total_events=350,total_pulses=len(pulses),
        all_fifty_seed_replays_exact=True,replay_max_abs_error=max_replay_error,
        nighttime_nonzero_count=night_failures,pv_bound_violation_count=bound_failures,
        hourly_pv_energy_consistency_max_abs_error=0.,all_original_sources_unchanged=True,
        strategy_runs=0,optimizer_calls=0,external_model_api_calls=0,approval_status='awaiting_user_review',
        achieved_standardized_noise_correlation_mean=np.mean(corrs,axis=0),checks=checks)
    write_json(out/'audit.json',audit)
    write_json(out/'review/review_payload.json',dict(aggregate=aggregate,metrics=metrics,summary=summary,
        stages=stages,pulses=pulses,anchors=ref['anchors'],reference=ref,audit=audit,
        alignment=json.loads((out/'alignment.json').read_text())))
    warnings=[
        '这是接口价格与气象估算光伏上的受控合成预测，不是实际预测服务输出或电站实测数据。',
        '零辐照掩码来自已冻结的模拟基准气象；不等同于天文日出日落，且不交给策略作为未来观测。',
        '原半小时价格沿用档案中的逐条观测均值，包含非整5分钟调度记录；不是官方时间加权结算价。',
        '轻中重是生成参数状态，物理投影后的误差强度并非严格同比例；全部场景保留。',
        '末日当地20—23时对应11月1日UTC的4个日前历史预测缺失点，仅因气象与出力均为零而补零，用于参考误差标定。',
    ]
    text=['Kov：PJM 50条预测场景审查说明','状态：场景已构建，等待你审查；未运行交易策略、Gurobi或外部模型API。','',
        '覆盖2025-06-01—10-31的153天。每条包含日前／实时价格及日前／实时光伏，合计1,101,600个预测值。',
        '50条均有8阶段、7种变化事件及2次短时冲击。50条均由预登记随机流生成，已逐条精确重生成核对。',
        '纽约当地时间与UTC统一；真实小时光伏严格为两个半小时值的平均。原始数据文件未改写。','',
        '建议依次审查：','1. 打开审查页.html，查看50条事件日历和误差分布，再逐条切换场景图。',
        '2. 在PJM_50条预测场景审查.xlsx中查看误差、投影比例、阶段和冲击，填写审查意见。',
        '3. 对需要细查的编号，在forecast_csv目录读取该编号的日前／实时CSV。','',
        '实际误差（全153天，50条轨迹的MAE最小／中位数／最大）：']
    for a in aggregate:
        mult=100 if 'pv' in a['variable'] else 1;unit='容量因子百分点' if mult==100 else '美元/MWh'
        text.append(f"{a['name']}：{a['mae_min']*mult:.3f} / {a['mae_median']*mult:.3f} / {a['mae_max']*mult:.3f} {unit}")
    text += ['', '需要你重点判断：误差幅度是否合适；变化持续时间与频率是否合适；光伏投影比例是否可接受。',
             '审核只依据场景特征，不依据策略利润。你确认前不会运行有归因或无归因实验。','', '数据与方法说明：']+warnings+['',
             '文件分工：scenarios/formal为策略可读取的预测；truth.npz为共同基准；metadata与diagnostics/latent为研究者审查资料，未来作者不可读取。',
             'source_snapshot保存本次生成与审查源码。运行代码位于code/experiments/pjm_storage_pv_50；复现方式见该目录README.txt。']
    (out/'审查说明.txt').write_text('\n'.join(text)+'\n')
    _workspace.mapped_call(shutil.copy2, [0, 1], Path(__file__),out/'source_snapshot/review.py')
    print(json.dumps(dict(audit='passed',aggregate=aggregate,replay_max_error=max_replay_error),ensure_ascii=False))


if __name__=='__main__':main()
