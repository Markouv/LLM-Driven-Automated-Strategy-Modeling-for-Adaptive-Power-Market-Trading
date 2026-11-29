"""Complete the frozen Shanxi Q/DA scenarios with a new RT error channel.

This is an offline, conditional simulation design, not a forecast model fitted
with information available to a trading agent. No strategy, profit, optimizer,
or model-client module is imported. Existing Q/DA trajectories are never edited.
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
from datetime import datetime, timezone
import json
Path = _workspace.WorkspacePath
import shutil

import numpy as np
import pandas as pd
from scipy.signal import lfilter

ROOT = _workspace.WorkspacePath(_workspace.PROJECT_ROOT)
DEFAULT_SOURCE = (ROOT / _workspace.resolve_path('code/attribution/results/SHANXI/retailer/baseline_and_reference'))
DEFAULT_DATA = (ROOT / _workspace.resolve_path('code/data/market_data/SHANXI'))
DEFAULT_OUTPUT = (ROOT / _workspace.resolve_path('code/data/scenarios/SHANXI/thermal/scenarios_v1'))
VARIABLES = ('Q', 'DA', 'RT')
CONFIG = dict(schema='shanxi_fire_scenarios_v1', seed=20261124,
    start='2024-07-07', end='2025-07-09', days=368, hours_per_day=24,
    scenario_count=50, variables=list(VARIABLES),
    parameter_channel=10, noise_channel=20, pulse_channel=30,
    seed_sequence='[20261124, scenario_id, channel]',
    initial_rt_bias=0.0, initial_rt_sigma_level='medium',
    anchor_quantiles=[.25,.5,.75], anchor_interpolation='linear',
    jitter=[.8,1.2], innovation_df=5, noise_burnin=1000,
    reference_cross_correlation_shrinkage=.9,
    minimum_conditional_variance=.05, reference_lag1_bounds=[-.8,.8],
    rt_pulses=['bias','volatility'], pulse_days=[1,3], pulse_gap_days=7,
    bias_pulse_multiplier=2.0, sd_pulse_multiplier=2.0,
    q_adapter_bounds_mw=[90.0,300.0], rt_forecast_floor=0.0,
    rt_forecast_upper=None, q_da_regeneration=False,
    score_start='2024-07-14', score_end='2025-07-09', scored_days=361,
    external_api_calls=0, optimizer_calls=0,
    scenario_selection_by_profit=False,
    reference_kind='current original synthetic Fire forecast errors; not production forecast errors')


def read_json(path):
    return json.loads(Path(path).read_text())


def json_text(value):
    return json.dumps(value,ensure_ascii=False,indent=2,
        default=lambda x:x.item() if isinstance(x,np.generic) else x.tolist() if isinstance(x,np.ndarray) else str(x))+'\n'


def frozen_json(path,value):
    """Idempotent writes; conflicting runs cannot silently overwrite evidence."""
    path=Path(path)
    if path.exists():
        if read_json(path)!=json.loads(json_text(value)):
            raise ValueError(f'Existing frozen record differs: {path}')
    else:path.write_text(json_text(value))


def frozen_npz(path,arrays):
    path=Path(path)
    if path.exists():
        with _workspace.mapped_call(np.load, [0], path,allow_pickle=False) as old:
            if set(old.files)!=set(arrays):raise ValueError(f'Array keys differ: {path}')
            for key,value in arrays.items():
                if not np.array_equal(old[key],value):raise ValueError(f'Array differs: {path}:{key}')
    else:_workspace.mapped_call(np.savez_compressed, [0], path,**arrays)


def reference_stage_intervals(source):
    old=read_json(Path(source)/'reference.json')
    stages=[dict(stage=x['stage'],start=x['start'],end=x['end'])
        for x in old['records'] if x['variable']=='Q']
    assert len(stages)==8
    all_dates=[]
    for s in stages:all_dates.extend(pd.date_range(s['start'],s['end']).strftime('%Y-%m-%d').tolist())
    expected=pd.date_range(CONFIG['start'],CONFIG['end']).strftime('%Y-%m-%d').tolist()
    assert all_dates==expected,'Reference stage dates must exactly partition all 368 days'
    return stages


def load_reference_inputs(source=DEFAULT_SOURCE,data=DEFAULT_DATA):
    source,data=Path(source),Path(data)
    dates=pd.date_range(CONFIG['start'],CONFIG['end']).strftime('%Y-%m-%d').to_numpy(dtype='U10')
    truth=[];legacy=[]
    for date in dates:
        key=date.replace('-','');p=_workspace.mapped_call(pd.read_csv, [0], data/f'price/{key[:6]}/{key}.csv')
        q=_workspace.mapped_call(pd.read_csv, [0], data/f'load/{key[:6]}/{key}.csv')
        assert len(p)==len(q)==24, date
        expected=pd.date_range(str(date),periods=24,freq='h').to_numpy()
        assert np.array_equal(pd.to_datetime(p.datetime).to_numpy(),expected),date
        assert np.array_equal(pd.to_datetime(q.datetime).to_numpy(),expected),date
        truth.append(np.column_stack([q['load(MW)'],p.da_price,p.rt_price]))
        legacy.append(np.column_stack([q['forecast_load(MW)'],p.changed_forecast_da_price,p.forecast_rt_price]))
    actual=np.stack(truth);legacy=np.stack(legacy)
    assert actual.shape==legacy.shape==(368,24,3)
    assert np.isfinite(actual).all() and np.isfinite(legacy).all()
    assert np.all((actual[:,:,0]>=90)&(actual[:,:,0]<=300))
    with _workspace.mapped_call(np.load, [0], source/'truth.npz',allow_pickle=False) as old:
        assert np.array_equal(old['dates'].astype('U10'),dates)
        assert np.array_equal(old['actual'][:,:,0],actual[:,:,0])
        assert np.array_equal(old['actual'][:,:,2],actual[:,:,1])
    return dict(actual=actual,legacy_fire_forecast=legacy,dates=dates)


def build_reference(source=DEFAULT_SOURCE,data=DEFAULT_DATA):
    arrays=load_reference_inputs(source,data)
    actual,legacy,dates=(arrays[k] for k in ('actual','legacy_fire_forecast','dates'))
    errors=legacy-actual
    errors[:,:,0]/=actual[:,:,0]
    standardized=np.empty_like(errors)
    stages=reference_stage_intervals(source)
    records=[]
    for item in stages:
        mask=(dates>=item['start'])&(dates<=item['end'])
        e=errors[mask].reshape(-1,3);center=e.mean(axis=0);sd=e.std(axis=0,ddof=1)
        assert (sd>0).all()
        standardized[mask]=(errors[mask]-center)/sd
        records.append(dict(**item,days=int(mask.sum()),n=int(len(e)),
            q_relative_bias=float(center[0]),q_relative_sd=float(sd[0]),
            da_bias_cny_mwh=float(center[1]),da_sd_cny_mwh=float(sd[1]),
            rt_bias_cny_mwh=float(center[2]),rt_abs_bias_cny_mwh=float(abs(center[2])),
            rt_sd_cny_mwh=float(sd[2])))
    bias=np.quantile([r['rt_abs_bias_cny_mwh'] for r in records],CONFIG['anchor_quantiles'],method='linear')
    sd=np.quantile([r['rt_sd_cny_mwh'] for r in records],CONFIG['anchor_quantiles'],method='linear')
    z=standardized.reshape(-1,3);empirical=np.corrcoef(z,rowvar=False)
    old_reference=read_json(Path(source)/'reference.json')
    predictor_cov=np.asarray(old_reference['correlation'])[np.ix_([0,2],[0,2])]
    raw_cross=empirical[:2,2]
    shrunk_cross=CONFIG['reference_cross_correlation_shrinkage']*raw_cross
    beta=np.linalg.solve(predictor_cov,shrunk_cross)
    explained=float(shrunk_cross@beta)
    extra_scale=1.0
    if explained>1-CONFIG['minimum_conditional_variance']:
        extra_scale=float(np.sqrt((1-CONFIG['minimum_conditional_variance'])/explained))
        shrunk_cross*=extra_scale;beta=np.linalg.solve(predictor_cov,shrunk_cross)
        explained=float(shrunk_cross@beta)
    conditional_variance=1-explained
    target_cov=np.eye(3);target_cov[:2,:2]=predictor_cov
    target_cov[:2,2]=target_cov[2,:2]=shrunk_cross
    assert np.linalg.eigvalsh(target_cov).min()>0
    observed_lag1=float(np.corrcoef(z[:-1,2],z[1:,2])[0,1])
    target_lag1=float(np.clip(observed_lag1,*CONFIG['reference_lag1_bounds']))
    source_rho=float(read_json(Path(source)/'config.json')['ar_rho'])
    residual_rho=(target_lag1-source_rho*explained)/conditional_variance
    assert abs(residual_rho)<1
    reference=dict(schema=CONFIG['schema'],reference_kind=CONFIG['reference_kind'],
        source_data=str(Path(data).resolve()),source_scenarios=str(Path(source).resolve()),
        reference_dates=[str(dates[0]),str(dates[-1])],reference_hours=int(z.shape[0]),
        observed_error_positive='forecast minus actual; Q relative to actual, prices CNY/MWh',
        legacy_forecast_columns=['load.forecast_load(MW)','price.changed_forecast_da_price','price.forecast_rt_price'],
        actual_columns=['load.load(MW)','price.da_price','price.rt_price'],
        calibration_notice='All reference-period errors are used only to freeze an offline synthetic generator. Trading authors receive no future references, event labels, or generator parameters.',
        stage_records=records,
        anchors=[dict(metric='absolute_bias_cny_mwh',light=float(bias[0]),medium=float(bias[1]),heavy=float(bias[2])),
                 dict(metric='standard_deviation_cny_mwh',light=float(sd[0]),medium=float(sd[1]),heavy=float(sd[2]))],
        standardized_error_correlation_empirical=empirical.tolist(),
        existing_q_da_noise_covariance=preditor_list(predictor_cov),
        rt_cross_correlation_before_shrinkage=raw_cross.tolist(),
        rt_cross_correlation_after_shrinkage=shrunk_cross.tolist(),
        additional_positive_definiteness_scale=extra_scale,
        target_noise_covariance=target_cov.tolist(),conditional_beta=beta.tolist(),
        explained_rt_noise_variance=explained,conditional_rt_noise_variance=conditional_variance,
        empirical_rt_noise_lag1=observed_lag1,target_rt_noise_lag1=target_lag1,
        existing_q_da_ar_rho=source_rho,independent_rt_residual_ar_rho=float(residual_rho),
        independent_noise='variance-one Student t innovations, df=5, filtered AR(1); independent of existing Q/DA noise',
        joint_distribution_notice='RT is a linear conditional extension of unchanged Q/DA standardized noise plus independent t-AR noise; not asserted to be an exact multivariate Student t distribution.',
        original_rt_summary_csvs_used=False)
    return reference,arrays


def preditor_list(array):
    # Kept separate to make the covariance's ordering explicit in the record.
    return np.asarray(array,float).tolist()


def freeze_reference(output=DEFAULT_OUTPUT,source=DEFAULT_SOURCE,data=DEFAULT_DATA):
    output=Path(output);output.mkdir(parents=True,exist_ok=True)
    reference,arrays=build_reference(source,data)
    frozen_json(output/'config.json',CONFIG)
    frozen_json(output/'reference.json',reference)
    frozen_npz(output/'reference_inputs.npz',arrays)
    frozen_npz(output/'truth.npz',dict(actual=arrays['actual'],dates=arrays['dates']))
    pd.DataFrame(reference['stage_records']).to_csv(output/'reference_stage_statistics.csv',index=False)
    pd.DataFrame(reference['anchors']).to_csv(output/'rt_error_anchor_table.csv',index=False)
    frozen_json(output/'reference_frozen.json',dict(status='frozen_before_scenario_generation',
        input_source='current daily CSVs, not older rounded summary tables',
        strategy_profit_read=False,optimizer_calls=0,external_api_calls=0))
    snapshot=output/'source_snapshot';snapshot.mkdir(exist_ok=True)
    target=snapshot/'scenarios.py'
    if target.exists():
        if target.read_text()!=Path(__file__).read_text():raise ValueError('Frozen scenario generator source differs')
    else:_workspace.mapped_call(shutil.copy2, [0, 1], __file__,target)
    return reference,arrays


def rt_regime_and_pulses(sid,metadata,reference):
    durations=metadata['durations'];bounds=np.cumsum([0]+durations)
    assert len(durations)==8 and bounds[-1]==CONFIG['days']
    mean_anchor=np.array([reference['anchors'][0][x] for x in ('light','medium','heavy')])
    sd_anchor=np.array([reference['anchors'][1][x] for x in ('light','medium','heavy')])
    rng=np.random.default_rng(np.random.SeedSequence([CONFIG['seed'],sid,CONFIG['parameter_channel']]))
    pulse_rng=np.random.default_rng(np.random.SeedSequence([CONFIG['seed'],sid,CONFIG['pulse_channel']]))
    mu=np.zeros(CONFIG['days']*24);sigma=np.zeros_like(mu)
    mean_state=0;sd_state=1;current_mu=0.;current_sd=float(sd_anchor[1])
    event_by_stage={x['stage']:x for x in metadata['events']}
    rt_events=[];ramp_days=[0]*8
    for k in range(8):
        a,b=bounds[k]*24,bounds[k+1]*24;old_mu=current_mu;old_sd=current_sd
        event=event_by_stage.get(k+1);ramp=0;change_mean=False;change_sd=False
        if event is not None:
            ramp=int(event['ramp_days']);ramp_days[k]=ramp
            rt_changes='LT' in event['variables']
            change_mean=bool(rt_changes and event['change_bias'])
            change_sd=bool(rt_changes and event['change_sd'])
            if change_mean:
                mean_state=int(rng.choice([n for n in range(-3,4) if n!=mean_state]))
                current_mu=0. if mean_state==0 else float(np.sign(mean_state)*mean_anchor[abs(mean_state)-1]*rng.uniform(*CONFIG['jitter']))
            if change_sd:
                sd_state=int(rng.choice([n for n in range(3) if n!=sd_state]))
                current_sd=float(sd_anchor[sd_state]*rng.uniform(*CONFIG['jitter']))
        w=np.ones(b-a) if ramp==0 else np.clip(np.arange(b-a)/(24*ramp-1),0,1)
        mu[a:b]=(1-w)*old_mu+w*current_mu
        sigma[a:b]=np.exp((1-w)*np.log(old_sd)+w*np.log(current_sd))
        rt_events.append(dict(stage=k+1,start_day=int(bounds[k]),end_day_exclusive=int(bounds[k+1]),
            source_event=None if event is None else event['event'],
            variables_changed=[] if event is None else ['RT' if v=='LT' else v for v in event['variables']],
            rt_change_bias=change_mean,rt_change_sd=change_sd,ramp_days=ramp,
            rt_old_mu=old_mu,rt_new_mu=current_mu,rt_old_sd=old_sd,rt_new_sd=current_sd,
            rt_bias_state=mean_state,rt_sigma_state=sd_state))
    # Two newly sampled RT pulses, placed away from all existing source pulses
    # and from stage transitions. Existing Q/DA pulses are untouched.
    pulses=[];gap=CONFIG['pulse_gap_days']
    blocked=[(int(p['start_day'])-gap,int(p['start_day']+p['duration_days'])+gap)
        for p in metadata['pulses']]
    for kind in CONFIG['rt_pulses']:
        length=int(pulse_rng.integers(CONFIG['pulse_days'][0],CONFIG['pulse_days'][1]+1))
        eligible=[]
        for k in range(8):
            if any(p['stage']==k+1 for p in pulses):continue
            lo=int(bounds[k])+ramp_days[k]+gap;hi=int(bounds[k+1])-gap-length
            for day in range(lo,hi+1):
                if not any(day<end and day+length>start for start,end in blocked):eligible.append((k,day))
        assert eligible, f'No eligible RT pulse position for scenario {sid}'
        k,day=eligible[int(pulse_rng.integers(len(eligible)))];a,b=day*24,(day+length)*24
        if kind=='bias':
            magnitude=float(pulse_rng.choice([-1,1]))*CONFIG['bias_pulse_multiplier']*mean_anchor[1]
            mu[a:b]+=magnitude
        else:
            magnitude=CONFIG['sd_pulse_multiplier'];sigma[a:b]*=magnitude
        pulses.append(dict(variable='RT',kind=kind,stage=k+1,start_day=day,duration_days=length,magnitude=float(magnitude)))
        blocked.append((day-gap,day+length+gap))
    return mu,sigma,rt_events,pulses


def generate_one(sid,reference,actual,dates,source=DEFAULT_SOURCE):
    source=Path(source)
    with _workspace.mapped_call(np.load, [0], source/f'scenarios/formal/formal_{sid:03d}.npz',allow_pickle=False) as z:
        source_arrays={k:z[k] for k in z.files}
    metadata=read_json(source/f'scenarios/formal/formal_{sid:03d}.json')
    f=source_arrays['forecast'];assert f.shape==actual.shape==(368,24,3)
    latent=(source_arrays['error_raw']-source_arrays['mu'])/source_arrays['sigma']
    predictor=latent[:,:,[0,2]].reshape(-1,2)
    mu,sigma,events,pulses=rt_regime_and_pulses(sid,metadata,reference)
    rng=np.random.default_rng(np.random.SeedSequence([CONFIG['seed'],sid,CONFIG['noise_channel']]))
    nu=CONFIG['innovation_df'];burn=CONFIG['noise_burnin'];rho=reference['independent_rt_residual_ar_rho']
    innovation=rng.standard_t(nu,size=len(mu)+burn)*np.sqrt((nu-2)/nu)
    independent=lfilter([np.sqrt(1-rho*rho)],[1,-rho],innovation)[burn:]
    noise=predictor@np.asarray(reference['conditional_beta'])+np.sqrt(reference['conditional_rt_noise_variance'])*independent
    rt_error=mu+sigma*noise
    rt_unclipped=actual[:,:,2]+rt_error.reshape(368,24)
    raw=np.stack([f[:,:,0],f[:,:,2],rt_unclipped],axis=2)
    forecast=raw.copy();forecast[:,:,0]=np.clip(raw[:,:,0],*CONFIG['q_adapter_bounds_mw'])
    forecast[:,:,2]=np.maximum(raw[:,:,2],CONFIG['rt_forecast_floor'])
    arrays=dict(forecast=forecast,raw_forecast=raw,actual=actual,dates=dates,
        stage_id=source_arrays['stage_id'],rt_mu=mu.reshape(368,24),rt_sigma=sigma.reshape(368,24),
        rt_error_raw=rt_error.reshape(368,24),rt_error_post=forecast[:,:,2]-actual[:,:,2],
        rt_standardized_noise=noise.reshape(368,24),rt_independent_ar_noise=independent.reshape(368,24),
        q_da_source_standardized_noise=predictor.reshape(368,24,2),
        q_physical_clipped=forecast[:,:,0]!=raw[:,:,0],rt_zero_clipped=rt_unclipped<0)
    meta=dict(scenario_id=sid,namespace='formal',schema=CONFIG['schema'],
        variables=list(VARIABLES),source_scenario=f'formal_{sid:03d}',
        dates=[str(dates[0]),str(dates[-1])],shape=list(forecast.shape),
        duration_days=metadata['durations'],events=events,rt_pulses=pulses,
        unchanged_source_q_da_pulses=[p for p in metadata['pulses'] if p['variable']!='LT'],
        unused_source_lt_pulses=[p for p in metadata['pulses'] if p['variable']=='LT'],
        error_positive='forecast minus actual',
        generation='frozen offline controlled RT perturbation; unchanged Q/DA source trajectories with separate common Q physical adaptation',
        seed_streams={name:[CONFIG['seed'],sid,CONFIG[f'{name}_channel']] for name in ('parameter','noise','pulse')},
        noise_source='new independent RT stochastic stream conditionally coupled only to existing standardized Q/DA noise; no LT price values used',
        prediction_array='forecast: Q common physical adapter, unchanged DA, RT zero-floor',
        raw_prediction_array='raw_forecast: original Q/DA forecasts and newly generated RT before zero-floor',
        authors_may_read_generator_labels=False,optimizer_calls=0,external_api_calls=0)
    return arrays,meta


def error_stats(values):
    x=np.asarray(values,float).ravel()
    return dict(mean=float(x.mean()),sd=float(x.std(ddof=1)),mae=float(np.abs(x).mean()),
        q05=float(np.quantile(x,.05)),q50=float(np.quantile(x,.5)),q95=float(np.quantile(x,.95)))


def diagnostics(sid,arrays,meta):
    actual,raw,forecast=(arrays[k] for k in ('actual','raw_forecast','forecast'))
    rows=[]
    for j,var in enumerate(VARIABLES):
        row=dict(scenario_id=sid,variable=var,unit='MW' if j==0 else 'CNY/MWh',
            forecast_min=float(forecast[:,:,j].min()),forecast_max=float(forecast[:,:,j].max()),
            adapted_hours=int((forecast[:,:,j]!=raw[:,:,j]).sum()))
        for prefix,x in [('raw',raw[:,:,j]-actual[:,:,j]),('adapted',forecast[:,:,j]-actual[:,:,j])]:
            row.update({prefix+'_'+key:value for key,value in error_stats(x).items()})
        rows.append(row)
    noise=np.column_stack([arrays['q_da_source_standardized_noise'].reshape(-1,2),arrays['rt_standardized_noise'].ravel()])
    cor=np.corrcoef(noise,rowvar=False);rt=noise[:,2];v=arrays['rt_independent_ar_noise'].ravel()
    joint=dict(scenario_id=sid,q_noise_variance=float(np.var(noise[:,0],ddof=1)),
        da_noise_variance=float(np.var(noise[:,1],ddof=1)),rt_noise_mean=float(rt.mean()),rt_noise_variance=float(np.var(rt,ddof=1)),
        independent_noise_mean=float(v.mean()),independent_noise_variance=float(np.var(v,ddof=1)),
        q_da_correlation=float(cor[0,1]),q_rt_correlation=float(cor[0,2]),da_rt_correlation=float(cor[1,2]),
        rt_lag1=float(np.corrcoef(rt[:-1],rt[1:])[0,1]),rt_lag24=float(np.corrcoef(rt[:-24],rt[24:])[0,1]),
        q_rt_post_adaptation_correlation=float(np.corrcoef((forecast[:,:,0]-actual[:,:,0]).ravel(),(forecast[:,:,2]-actual[:,:,2]).ravel())[0,1]),
        da_rt_post_adaptation_correlation=float(np.corrcoef((forecast[:,:,1]-actual[:,:,1]).ravel(),(forecast[:,:,2]-actual[:,:,2]).ravel())[0,1]))
    stages=[]
    for item in meta['events']:
        mask=arrays['stage_id']==item['stage']
        record=dict(scenario_id=sid,stage=item['stage'],start_day=item['start_day'],end_day_exclusive=item['end_day_exclusive'],n=int(mask.sum()),
            rt_mu_mean=float(arrays['rt_mu'][mask].mean()),rt_sigma_mean=float(arrays['rt_sigma'][mask].mean()),
            q_adapter_hours=int(arrays['q_physical_clipped'][mask].sum()),rt_zero_floor_hours=int(arrays['rt_zero_clipped'][mask].sum()))
        for prefix,x in [('q_raw',raw[:,:,0]-actual[:,:,0]),('q_adapted',forecast[:,:,0]-actual[:,:,0]),
            ('q_raw_relative',(raw[:,:,0]-actual[:,:,0])/actual[:,:,0]),('q_adapted_relative',(forecast[:,:,0]-actual[:,:,0])/actual[:,:,0]),
            ('rt_raw',raw[:,:,2]-actual[:,:,2]),('rt_adapted',forecast[:,:,2]-actual[:,:,2])]:
            record.update({prefix+'_'+key:value for key,value in error_stats(x[mask]).items()})
        stages.append(record)
    return rows,joint,stages


def write_documentation(output,reference):
    mapping=[dict(variable='Q',truth='load(MW)',source='existing formal_XXX.npz forecast[:,:,0]',adapter='clip to [90,300] MW; original stored in raw_forecast'),
        dict(variable='DA',truth='da_price',source='existing formal_XXX.npz forecast[:,:,2]',adapter='none; exact original values'),
        dict(variable='RT',truth='rt_price',source='new conditional RT t-AR channel, seed 20261124',adapter='zero lower bound; raw version retained')]
    pd.DataFrame(mapping).to_csv(output/'field_mapping.csv',index=False)
    anchors=reference['anchors']
    txt=f'''Kov，山西火电50场景数据（scenarios_v1）

范围：2024-07-07至2025-07-09，共368天，每天24小时；7天预热，后361天评价。
数组列顺序固定为Q、DA、RT。Q是原模型采用的负荷代理出力，不是机组实际出力观测。
truth.npz的actual与dates是公共真实路径。formal/formal_NNN.npz中forecast是策略可用预测；raw_forecast保留适配前预测；actual与dates仅供数据核查和按截止日切片。
策略作者只能由运行器接收截至其历史截止日的切片，不能直接读取完整数据文件、reference、mu、sigma、stage、events、pulses或独立噪声。

Q与DA来自现有同编号场景，未重新抽样。raw_forecast的Q和DA逐元素等于原forecast的第0和第2列。
Q统一适配到90—300 MW，DA不改。RT以真实RT加合成误差构造，适配只做零下界，无预测上限。
RT并非由LT价格改名或线性重标定。仅复用了原50场景的阶段日历：LT相关变动日期映射为新RT变动日期。
每条RT另有新种子子流。现有Q/DA噪声作为条件项，新独立t5 AR残差提供其余方差；这是线性条件扩展，不声称为严格三变量Student t分布。

当前CSV实际计算的RT偏差绝对值锚点（元/MWh）：轻{anchors[0]['light']:.8f}，中{anchors[0]['medium']:.8f}，重{anchors[0]['heavy']:.8f}。
RT标准差锚点：轻{anchors[1]['light']:.8f}，中{anchors[1]['medium']:.8f}，重{anchors[1]['heavy']:.8f}。
参考为原火电合成预测误差的8段统计25/50/75分位，不是生产预测误差分布的估计；旧汇总CSV过时，本次未采用。
初始RT偏差0、波动为中档；变动时在轻中重等级和正负/零偏差状态中按固定随机流切换，目标幅度抖动0.8—1.2。
渐变复用原阶段的3—10天变动时长。每条RT增加一段1—3天偏差脉冲和一段波动脉冲，错开原脉冲及变点；不改既有Q/DA脉冲。
参考相关性按8段分别中心化和标准化后估计，RT交叉相关收缩10%；现有Q/DA理论协方差保持不变。
理论RT噪声方差为1；有限样本方差、相关性、时序偏差照实记录，不重挑seed。
reference_stage_statistics.csv保存8段日期边界及样本数；rt_error_anchor_table.csv保存冻结参数表。
scenario_diagnostics.csv保存原始/适配后误差；stage_diagnostics.csv包含各场景各阶段Q绝对/相对误差及RT误差。
joint_noise_diagnostics.csv包含实际噪声方差、相关性、lag1/lag24。covariance_diagnostics.json对照目标与全体实测范围。

场景生成器不导入任何交易模型、优化器或API客户端，不读取任何策略收益。
数据生成时基于完整真实历史进行条件合成；这与交易时只使用过去信息是两个不同阶段，不能混称真实在线预测。
重建检查独立执行生成命令的rebuild-check动作，不重跑交易；比较所有保存数组和元数据，结果见reconstruction_check.json。

源码：{Path(__file__).resolve()}
输入场景：{reference['source_scenarios']}
输入CSV：{reference['source_data']}
命令：python "{Path(__file__).resolve()}" generate --output "{output.resolve()}"
核查：python "{Path(__file__).resolve()}" verify --output "{output.resolve()}"
重建：python "{Path(__file__).resolve()}" rebuild-check --output "{output.resolve()}"
'''
    (output/'README.txt').write_text(txt)


def generate(output=DEFAULT_OUTPUT,source=DEFAULT_SOURCE,data=DEFAULT_DATA):
    output,source,data=Path(output),Path(source),Path(data)
    reference,base=freeze_reference(output,source,data)
    folder=output/'formal';folder.mkdir(exist_ok=True)
    rows=[];joint=[];stage=[]
    for sid in range(1,CONFIG['scenario_count']+1):
        arrays,meta=generate_one(sid,reference,base['actual'],base['dates'],source)
        frozen_npz(folder/f'formal_{sid:03d}.npz',arrays)
        frozen_json(folder/f'formal_{sid:03d}.json',meta)
        a,b,c=diagnostics(sid,arrays,meta);rows.extend(a);joint.append(b);stage.extend(c)
    pd.DataFrame(rows).to_csv(output/'scenario_diagnostics.csv',index=False)
    noise=pd.DataFrame(joint);noise.to_csv(output/'joint_noise_diagnostics.csv',index=False)
    pd.DataFrame(stage).to_csv(output/'stage_diagnostics.csv',index=False)
    cov={name:dict(mean=float(noise[name].mean()),minimum=float(noise[name].min()),maximum=float(noise[name].max()))
        for name in ('q_noise_variance','da_noise_variance','rt_noise_variance','independent_noise_variance','q_da_correlation','q_rt_correlation','da_rt_correlation','rt_lag1','rt_lag24')}
    cov.update(target_rt_noise_variance=1.0,target_noise_covariance=reference['target_noise_covariance'],
        target_rt_lag1=reference['target_rt_noise_lag1'],seed_redraws=0,profit_read=False,
        note='Diagnostics are descriptive, not a criterion for seed selection or resampling.')
    frozen_json(output/'covariance_diagnostics.json',cov)
    manifest=dict(schema=CONFIG['schema'],status='generated',scenario_count=50,days=368,scored_days=361,variables=list(VARIABLES),
        source_scenarios=str(source.resolve()),source_data=str(data.resolve()),
        truth='truth.npz',scenarios='formal/formal_NNN.npz',metadata='formal/formal_NNN.json',
        reference='reference.json',config='config.json',source_snapshot='source_snapshot/scenarios.py',
        rt_parameter_reference='rt_error_anchor_table.csv',start=CONFIG['start'],end=CONFIG['end'],
        actual_path_count=1,forecast_path_count=50,scenario_selection_by_profit=False,
        external_api_calls=0,optimizer_calls=0,source_arrays_written=False)
    frozen_json(output/'manifest.json',manifest)
    write_documentation(output,reference)
    return verify(output,source,data)


def verify(output=DEFAULT_OUTPUT,source=DEFAULT_SOURCE,data=DEFAULT_DATA):
    output,source,data=Path(output),Path(source),Path(data)
    current=load_reference_inputs(source,data)
    with _workspace.mapped_call(np.load, [0], output/'truth.npz',allow_pickle=False) as z:
        actual,dates=z['actual'],z['dates']
    assert np.array_equal(actual,current['actual']) and np.array_equal(dates,current['dates'])
    source_files=list((output/'formal').glob('formal_*.npz'))
    assert len(source_files)==50
    q_below=q_above=rt_floor=0;rt_series=[];noise_arrays=[];errors=[]
    for sid in range(1,51):
        with _workspace.mapped_call(np.load, [0], output/f'formal/formal_{sid:03d}.npz',allow_pickle=False) as z:
            arrays={k:z[k] for k in z.files}
        with _workspace.mapped_call(np.load, [0], source/f'scenarios/formal/formal_{sid:03d}.npz',allow_pickle=False) as z:
            old=z['forecast'];stage=z['stage_id']
        f,raw=arrays['forecast'],arrays['raw_forecast']
        assert f.shape==raw.shape==(368,24,3)
        assert np.isfinite(f).all() and np.isfinite(raw).all()
        assert np.array_equal(raw[:,:,0],old[:,:,0]),sid
        assert np.array_equal(f[:,:,1],old[:,:,2]) and np.array_equal(raw[:,:,1],old[:,:,2]),sid
        assert np.array_equal(f[:,:,0],np.clip(old[:,:,0],90.,300.)),sid
        assert np.array_equal(f[:,:,2],np.maximum(raw[:,:,2],0.)),sid
        assert np.array_equal(arrays['actual'],actual) and np.array_equal(arrays['dates'],dates)
        assert np.array_equal(arrays['stage_id'],stage)
        assert (arrays['rt_sigma']>0).all()
        reconstruction=actual[:,:,2]+arrays['rt_mu']+arrays['rt_sigma']*arrays['rt_standardized_noise']
        error=float(np.abs(reconstruction-raw[:,:,2]).max());errors.append(error);assert error<1e-10
        q_below+=int((old[:,:,0]<90).sum());q_above+=int((old[:,:,0]>300).sum());rt_floor+=int((raw[:,:,2]<0).sum())
        rt_series.append(f[:,:,2]);noise_arrays.append(arrays['rt_independent_ar_noise'])
    duplicate_pairs=[]
    for i in range(50):
        for j in range(i):
            if np.array_equal(rt_series[i],rt_series[j]) or np.array_equal(noise_arrays[i],noise_arrays[j]):duplicate_pairs.append([j+1,i+1])
    assert not duplicate_pairs
    result=dict(status='passed',scenarios=50,days=368,hours_per_trajectory=8832,shape=[50,368,24,3],
        csv_truth_exact=True,original_q_and_da_exact=True,common_q_adapter_exact=True,rt_zero_floor_exact=True,
        q_below_90_hours=q_below,q_above_300_hours=q_above,total_scenario_hours=441600,rt_zero_floor_hours=rt_floor,
        rt_zero_floor_fraction=rt_floor/441600,rt_forecast_min=float(np.min(rt_series)),rt_forecast_max=float(np.max(rt_series)),
        raw_error_identity_max_error_cny=max(errors),duplicate_rt_or_independent_noise_pairs=duplicate_pairs,
        seed_redraws=0,external_api_calls=0,optimizer_calls=0,source_arrays_written=False)
    frozen_json(output/'validation.json',result)
    print(json_text(result),flush=True)
    return result


def rebuild_check(output=DEFAULT_OUTPUT,source=DEFAULT_SOURCE):
    output,source=Path(output),Path(source)
    reference=read_json(output/'reference.json')
    assert read_json(output/'config.json')==CONFIG
    with _workspace.mapped_call(np.load, [0], output/'reference_inputs.npz',allow_pickle=False) as z:
        actual,dates=z['actual'],z['dates']
    checked=0;array_count=0
    for sid in range(1,51):
        expected,meta=generate_one(sid,reference,actual,dates,source)
        with _workspace.mapped_call(np.load, [0], output/f'formal/formal_{sid:03d}.npz',allow_pickle=False) as saved:
            assert set(saved.files)==set(expected)
            for key,value in expected.items():
                assert np.array_equal(saved[key],value),f'{sid}:{key}'
                array_count+=1
        assert read_json(output/f'formal/formal_{sid:03d}.json')==json.loads(json_text(meta))
        checked+=1
    result=dict(status='passed',mode='separate-process deterministic in-memory reconstruction from frozen reference and original unchanged Q/DA sources',
        scenarios=checked,arrays_compared_exactly=array_count,metadata_records_compared_exactly=checked,
        all_values_exact=True,optimizer_calls=0,external_api_calls=0,output_arrays_overwritten=False)
    frozen_json(output/'reconstruction_check.json',result)
    print(json_text(result),flush=True)
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('action',choices=['freeze','generate','verify','rebuild-check'])
    parser.add_argument('--output',type=Path,default=DEFAULT_OUTPUT)
    parser.add_argument('--source',type=Path,default=DEFAULT_SOURCE)
    parser.add_argument('--data',type=Path,default=DEFAULT_DATA)
    args=parser.parse_args()
    if args.action=='freeze':
        reference,_=freeze_reference(args.output,args.source,args.data)
        print(json_text(reference['anchors']),flush=True)
    elif args.action=='generate':generate(args.output,args.source,args.data)
    elif args.action=='verify':verify(args.output,args.source,args.data)
    else:rebuild_check(args.output,args.source)
