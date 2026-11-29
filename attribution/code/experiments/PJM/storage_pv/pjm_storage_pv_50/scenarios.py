"""Generate review-only PJM-interface/PV synthetic forecasts. No trading imports.

The generator uses the pre-registered v2 seeds. Raw sources are read-only.
Forecasts and latent diagnostic labels are saved separately. All error signs
are forecast minus the common reference truth. PV is a weather-based estimate.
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
from datetime import datetime
from functools import lru_cache
import json
Path = _workspace.WorkspacePath
import platform
import shutil
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd

ROOT = _workspace.WorkspacePath(_workspace.PROJECT_ROOT)
SOURCE = (ROOT / _workspace.resolve_path('code/data/market_data/PJM'))
PLAN = (ROOT / _workspace.resolve_path('code/data/scenario_plans/PJM/storage_pv/pjm_storage_pv_plan_v2/scenario_plan.json'))
OUT = (ROOT / _workspace.resolve_path('code/data/scenarios/PJM/storage_pv/scenario_review_v1'))
TZ = 'America/New_York'
START, END = '2025-06-01', '2025-10-31'
KEYS = ('da_price', 'rt_price', 'da_pv', 'rt_pv')
NAMES = ('日前价格', '实时价格', '日前光伏', '实时光伏')
COLS = ('day_ahead_price', 'real_time_price', 'day_ahead_pv', 'real_time_pv')
POINTS = (24, 48, 24, 48)
COMPONENTS = ('da_price', 'rt_price_half1', 'rt_price_half2',
              'da_pv', 'rt_pv_half1', 'rt_pv_half2')
GROUP = np.array([0, 1, 1, 2, 3, 3])
EVENTS = [
    ('E1', (0,), True, False, False), ('E2', (1,), True, False, False),
    ('E3', (2,), True, False, False), ('E4', (3,), False, True, False),
    ('E5', (0, 1), False, True, False), ('E6', (2, 3), True, True, True),
    ('E7', (0, 1, 2, 3), True, True, True),
]
CONFIG = dict(schema='pjm_joint_forecasts_review_v1', master_seed=20261124,
              namespace=410, scenario_count=50, stages=8, stage_days=[14, 28],
              ramp_days=[3, 7], jitter=[.8, 1.2], pulse_days=[1, 3],
              pulse_buffer_days=3, pulses=2, innovation_df=5, burnin_hours=1000,
              correlation_identity_shrinkage=.1, levels=[.5, 1., 1.5],
              forecast_error_sign='forecast minus reference truth',
              extra_diurnal_scale_profile=False, pv_capacity_mw=150.,
              projection='price unchanged; PV clip [0,1], zero at zero irradiation',
              source_dates=[START, END], timezone=TZ,
              proposed_evaluation_dates=['2025-06-15', END],
              proposal_days=3, validation_days=4, calibration_days=7,
              status='awaiting_user_review', trading_runs=0, optimizer_calls=0,
              external_model_api_calls=0)


def write_json(path, value):
    def default(obj):
        if isinstance(obj, np.ndarray): return obj.tolist()
        if isinstance(obj, np.generic): return obj.item()
        if isinstance(obj, Path): return str(obj)
        raise TypeError(type(obj).__name__)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2,
                               default=default, allow_nan=False) + '\n')


def native(x):
    """A six-component hourly array -> four native 24/48-point arrays."""
    d = x.shape[0]
    return dict(da_price=x[:, :, 0], rt_price=x[:, :, 1:3].reshape(d, 48),
                da_pv=x[:, :, 3], rt_pv=x[:, :, 4:6].reshape(d, 48))


def six(values):
    d = len(values['da_price'])
    return np.concatenate([values['da_price'][:, :, None],
                           values['rt_price'].reshape(d, 24, 2),
                           values['da_pv'][:, :, None],
                           values['rt_pv'].reshape(d, 24, 2)], axis=2)


def load_aligned_sources():
    days = pd.date_range(START, END, freq='D')
    hourly = pd.date_range(START, pd.Timestamp(END) + pd.Timedelta(days=1),
                           freq='h', inclusive='left', tz=TZ)
    half = pd.date_range(hourly[0], hourly[-1] + pd.Timedelta(hours=1),
                         freq='30min', inclusive='left')
    assert len(hourly) == len(days) * 24 and len(half) == len(days) * 48
    truth, reference, manifests = {}, {}, []
    rt_integrity = []
    for key, suffix, fc, idx, n in [
        ('da_price', 'damlbmp_pjm', 'LBMP_forecast ($/MWHr)', hourly, 24),
        ('rt_price', 'realtime_pjm_30min', 'LBMP_realtime_forecast ($/MWHr)', half, 48),
    ]:
        frames = []
        for day in days:
            p = SOURCE / 'PRICE' / day.strftime('%Y%m') / f'{day:%Y%m%d}_{suffix}.csv'
            frame = _workspace.mapped_call(pd.read_csv, [0], p)
            stamp = pd.to_datetime(frame['Time Stamp'], format='mixed').dt.tz_localize(TZ)
            assert (frame['Name'] == 'PJM').all() and (frame['PTID'] == 61847).all()
            assert len(frame) == n and not stamp.duplicated().any()
            frame.index = pd.DatetimeIndex(stamp)
            frames.append(frame)
            manifests.append(dict(path=str(p.relative_to(ROOT)), bytes=p.stat().st_size,
                                  modified_ns=p.stat().st_mtime_ns, role=key))
        f = pd.concat(frames)
        assert f.index.equals(idx)
        truth[key] = f['LBMP ($/MWHr)'].to_numpy().reshape(len(days), n)
        reference[key] = f[fc].to_numpy().reshape(len(days), n)

    # Read the UTC support through the next UTC day to complete the last local day.
    utc_days = pd.date_range(START, '2025-11-01', freq='D')
    pv = {}
    for kind, suffix, fc, idx in [
        ('da', '_da_nasa_power_pv_estimate.csv', 'capacity_factor_ac_forecast', hourly),
        ('rt', '_nasa_power_pv_estimate.csv', 'capacity_factor_ac_realtime_forecast', half),
    ]:
        frames = []
        for day in utc_days:
            p = SOURCE / 'PV' / day.strftime('%Y%m') / f'{day:%Y%m%d}{suffix}'
            f = _workspace.mapped_call(pd.read_csv, [0], p)
            f.index = pd.to_datetime(f['datetime_utc'], utc=True).dt.tz_convert(TZ)
            if fc not in f: f[fc] = np.nan
            frames.append(f)
            manifests.append(dict(path=str(p.relative_to(ROOT)), bytes=p.stat().st_size,
                                  modified_ns=p.stat().st_mtime_ns, role=f'{kind}_pv'))
        f = pd.concat(frames)
        assert not f.index.duplicated().any() and idx.isin(f.index).all()
        pv[kind] = f.loc[idx].copy()

    truth['rt_pv'] = pv['rt']['capacity_factor_ac'].to_numpy().reshape(len(days), 48)
    truth['da_pv'] = truth['rt_pv'].reshape(len(days), 24, 2).mean(2)
    ghi_rt = pv['rt']['ghi_w_m2'].to_numpy().reshape(len(days), 48)
    daylight = dict(da_price=np.ones((len(days), 24), bool),
                    rt_price=np.ones((len(days), 48), bool),
                    da_pv=ghi_rt.reshape(len(days), 24, 2).mean(2) > 0,
                    rt_pv=ghi_rt > 0)
    missing_night = {}
    for kind, fc in [('da', 'capacity_factor_ac_forecast'),
                     ('rt', 'capacity_factor_ac_realtime_forecast')]:
        f = pv[kind]
        missing = f[fc].isna()
        # The last four DA hours have no legacy forecast column, but are dark.
        assert ((f.loc[missing, 'ghi_w_m2'] == 0) &
                (f.loc[missing, 'capacity_factor_ac'] == 0)).all(), 'Missing daylight reference'
        missing_night[kind] = int(missing.sum())
        old_pred = f[fc].fillna(0).to_numpy()
        old_truth = f['capacity_factor_ac'].to_numpy()
        # Preserve the old synthetic error instead of treating resampling as error.
        legacy_residual = old_pred - old_truth
        key = f'{kind}_pv'
        adjusted = truth[key] + legacy_residual.reshape(truth[key].shape)
        reference[key] = np.where(daylight[key], np.clip(adjusted, 0, 1), 0)
    assert all(np.isfinite(truth[k]).all() and np.isfinite(reference[k]).all() for k in KEYS)
    assert np.max(np.abs(truth['rt_pv'][~daylight['rt_pv']]), initial=0) == 0

    # Validate the existing half-hour price extraction directly on raw rows.
    price_differences = []
    for day in (days[0], days[61], days[-1]):
        files = list(((ROOT / _workspace.resolve_path('code/data/market_data/NYISO'))).glob(f'*/{day:%Y%m%d}realtime_zone.csv'))
        assert len(files) == 1
        f = _workspace.mapped_call(pd.read_csv, [0], files[0]); f = f[f['Name'] == 'PJM'].copy()
        stamps = pd.to_datetime(f['Time Stamp'], format='mixed')
        # Source daily files already include the next midnight observation.
        # Reproduce the archived extractor, including irregular dispatch stamps.
        def archived_bucket(t):
            if t.minute == 0 and t.second == 0: return t-pd.Timedelta(minutes=30)
            return t.replace(minute=0 if t.minute<=30 else 30, second=0)
        bucket = stamps.map(archived_bucket)
        agg = f.assign(bucket=bucket).groupby('bucket')['LBMP ($/MWHr)'].agg(['mean', 'count'])
        selected = agg.loc[pd.date_range(day, periods=48, freq='30min')]
        diff = np.abs(selected['mean'].round(2).to_numpy() - truth['rt_price'][days.get_loc(day)])
        price_differences.extend(diff)
        rt_integrity.append(dict(date=f'{day:%Y-%m-%d}', count_min=int(selected['count'].min()),
                                 count_max=int(selected['count'].max()), maximum_price_difference=float(diff.max())))
    assert max(price_differences) < .011
    dstfile = (ROOT / _workspace.resolve_path('code/data/market_data/NYISO/20251101damlbmp_zone_csv/20251102damlbmp_zone.csv'))
    dst = _workspace.mapped_call(pd.read_csv, [0], dstfile); dst = dst[dst.Name == 'PJM']
    assert len(dst) == 25 and (dst['Time Stamp'] == '11/02/2025 01:00').sum() == 2

    alignment = dict(timezone=TZ, utc_offsets_hours=sorted(set(t.utcoffset().total_seconds()/3600 for t in hourly)),
        first_local=half[0].isoformat(), first_utc=half[0].tz_convert('UTC').isoformat(),
        last_local=half[-1].isoformat(), last_utc=half[-1].tz_convert('UTC').isoformat(),
        half_hour_points=len(half), hour_points=len(hourly), days=len(days),
        timezone_evidence=dict(local_source=str(dstfile.relative_to(ROOT)), fall_back_rows=25,
            repeated_hour='2025-11-02 01:00 twice',
            official_source='https://www.nyiso.com/documents/20142/1399212/CustomReportChanges_email.pdf/2ccbfca5-e02b-b4f7-672a-85534eb93ee0',
            official_evidence='Indexed NYISO table shows EST 01:00 followed by EDT 03:00; direct PDF retrieval requires browser verification.'),
        realtime_price_aggregation='preserved archived row-average half-hour extraction, including irregular dispatch observations; not an official time-weighted series',
        realtime_price_checks=rt_integrity,
        pv_hourly_definition='mean of two aligned half-hour estimated capacity factors',
        pv_reference_definition='transplant timestamp-aligned old synthetic residual onto aggregated truth, then common PV projection',
        missing_legacy_pv_forecasts_filled_zero_at_zero_irradiance=missing_night,
        daylight_definition='positive source GHI in the aligned interval; an irradiation-support proxy, not astronomical sunrise',
        source_semantics='NYISO PJM interface price PTID61847 + NASA POWER estimated PV, not plant measurements',
        forecast_release='synthetic shared daily issuance at 10:00 local on the preceding calendar day; assumed, not an observed provider vintage')
    times = dict(dates=np.array(days.strftime('%Y-%m-%d'), dtype='U10'),
        da_timestamps_local=np.array(hourly.astype(str)).reshape(len(days), 24).astype('U25'),
        rt_timestamps_local=np.array(half.astype(str)).reshape(len(days), 48).astype('U25'),
        issued_at_utc=np.array([(d.tz_localize(TZ)-pd.Timedelta(days=1)+pd.Timedelta(hours=10)).tz_convert('UTC').isoformat()
                               for d in days], dtype='U25'))
    return truth, reference, daylight, times, alignment, manifests


def calibrate(truth, reference, daylight):
    errors = {k: reference[k] - truth[k] for k in KEYS}
    d = len(truth['da_price']); anchors = []; locals_ = []
    for key in KEYS:
        means, stds = [], []
        for end in range(7, d+1):
            vals = errors[key][end-7:end][daylight[key][end-7:end]]
            means.append(float(vals.mean())); stds.append(float(vals.std(ddof=1)))
        bias = float(np.median(np.abs(means))); sd = float(np.median(stds))
        assert sd > 0, f'Degenerate scale requires explicit handling: {key}'
        anchors.append(dict(variable=key, unit='USD/MWh' if 'price' in key else 'capacity_factor',
            medium_bias=bias, medium_sd=sd, bias_levels=np.array(CONFIG['levels'])*bias,
            sd_levels=np.array(CONFIG['levels'])*sd, window_count=len(means),
            reference_mae_all=float(np.abs(errors[key]).mean()),
            reference_mae_active=float(np.abs(errors[key][daylight[key]]).mean())))
        # First six days use the first complete window for offline standardization only.
        z = np.stack([(errors[key][i] - means[max(0, i-6)])/stds[max(0, i-6)] for i in range(d)])
        locals_.append(z)
    z6 = six(dict(zip(KEYS, locals_))).reshape(-1, 6)
    m6 = six(daylight).reshape(-1, 6).astype(bool)
    complete = m6.all(1)
    corr = np.corrcoef(z6[complete], rowvar=False)
    shrink = .9*corr + .1*np.eye(6)
    eigenvalues = np.linalg.eigvalsh(shrink)
    assert eigenvalues.min() > 0
    lags = []
    for j in range(6):
        ok = m6[:-1, j] & m6[1:, j]
        lags.append(float(np.corrcoef(z6[:-1, j][ok], z6[1:, j][ok])[0,1]))
    rho = float(np.clip(np.median(lags), 0, .95))
    return dict(anchors=anchors, error_sign=CONFIG['forecast_error_sign'],
        calibration='offline reference from existing synthetic errors, not operational seven-day strategy calibration',
        joint_components=COMPONENTS, complete_daylight_hour_samples=int(complete.sum()),
        reference_correlation=corr, innovation_correlation=shrink,
        correlation_min_eigenvalue=float(eigenvalues.min()),
        lag1_by_component=lags, hourly_ar_rho=rho, hourly_ar_estimator='median of six eligible consecutive-hour correlations, clipped [0,.95]',
        local_standardization='trailing complete seven-day window; first six days use first seven-day window',
        optional_diurnal_profile='disabled; zero-irradiation projection retained')


@lru_cache(None)
def duration_count(n, total):
    if n == 0: return int(total == 0)
    if not 14*n <= total <= 28*n: return 0
    return sum(duration_count(n-1, total-v) for v in range(14, 29))


def generate_one(sid, truth, daylight, reference, dates):
    rngs = [np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261124, 410, sid, k]))) for k in range(4)]
    calendar, params, noise_rng, pulses_rng = rngs
    d = len(dates); remaining = d; durations = []
    for n in range(8, 0, -1):
        values = np.arange(14, 29)
        counts = np.array([duration_count(n-1, remaining-int(v)) for v in values], float)
        chosen = int(calendar.choice(values, p=counts/counts.sum()))
        durations.append(chosen); remaining -= chosen
    assert remaining == 0
    bounds = np.cumsum([0]+durations); order = calendar.permutation(7)
    a_bias = np.array([a['bias_levels'] for a in reference['anchors']])
    a_sd = np.array([a['sd_levels'] for a in reference['anchors']])
    state_mu = np.zeros(4, int); state_sd = np.ones(4, int)
    cur_mu = np.zeros(4); cur_sd = a_sd[:, 1].copy()
    mu, sd = np.zeros((d*24, 4)), np.zeros((d*24, 4))
    stage_ids = np.zeros(d, np.int16); mu_states = np.zeros((d,4), np.int8)
    sd_states = np.zeros((d,4), np.int8); stages=[]
    for k in range(8):
        lo, hi = int(bounds[k]), int(bounds[k+1]); old_mu, old_sd = cur_mu.copy(), cur_sd.copy()
        eid, variables, cm, cs, gradual = ('E0', (), False, False, False) if k == 0 else EVENTS[int(order[k-1])]
        ramp = int(calendar.integers(3,8)) if gradual else 0
        for j in variables:
            if cm:
                state_mu[j] = int(params.choice([v for v in range(-3,4) if v != state_mu[j]]))
                state = state_mu[j]
                cur_mu[j] = 0 if state == 0 else np.sign(state)*a_bias[j,abs(state)-1]*params.uniform(.8,1.2)
            if cs:
                state_sd[j] = int(params.choice([v for v in range(3) if v != state_sd[j]]))
                cur_sd[j] = a_sd[j,state_sd[j]]*params.uniform(.8,1.2)
        w = np.ones((hi-lo)*24) if not ramp else np.clip(np.arange((hi-lo)*24)/(ramp*24-1),0,1)
        mu[lo*24:hi*24] = old_mu*(1-w[:,None])+cur_mu*w[:,None]
        sd[lo*24:hi*24] = np.exp(np.log(old_sd)*(1-w[:,None])+np.log(cur_sd)*w[:,None])
        stage_ids[lo:hi] = k+1; mu_states[lo:hi] = state_mu; sd_states[lo:hi] = state_sd
        stages.append(dict(stage=k+1,event=eid,start_day=lo,end_day_exclusive=hi,
            start_date=str(dates[lo]),end_date=str(dates[hi-1]),days=hi-lo,ramp_days=ramp,
            variables=[KEYS[j] for j in variables],old_bias=old_mu,new_bias=cur_mu.copy(),
            old_sd=old_sd,new_sd=cur_sd.copy(),bias_target_state=state_mu.copy(),sd_target_state=state_sd.copy()))
    pulses=[]
    for kind in ('bias','volatility'):
        length = int(pulses_rng.integers(1,4)); j=int(pulses_rng.integers(0,4)); eligible=[]
        for stage in stages:
            if pulses and stage['stage'] == pulses[0]['stage']: continue
            low = stage['start_day']+stage['ramp_days']+3
            high = stage['end_day_exclusive']-3-length
            eligible.extend((stage['stage'], start) for start in range(low,high+1))
        assert eligible
        stage, start = eligible[int(pulses_rng.integers(len(eligible)))]; sl=slice(start*24,(start+length)*24)
        magnitude = float(pulses_rng.choice([-1,1])*2*a_bias[j,1]) if kind=='bias' else 2.
        if kind=='bias': mu[sl,j] += magnitude
        else: sd[sl,j] *= magnitude
        pulses.append(dict(kind=kind,stage=stage,start_day=start,days=length,
            start_date=str(dates[start]),end_date=str(dates[start+length-1]),variable=KEYS[j],magnitude=magnitude))
    t=d*24;burn=CONFIG['burnin_hours'];nu=5;rho=reference['hourly_ar_rho']
    innovations=noise_rng.normal(size=(t+burn,6)) @ np.linalg.cholesky(reference['innovation_correlation']).T
    innovations *= np.sqrt((nu-2)/noise_rng.chisquare(nu,size=t+burn))[:,None]
    noise=np.empty_like(innovations);prev=np.zeros(6)
    for k in range(len(noise)):
        prev=rho*prev+np.sqrt(1-rho*rho)*innovations[k];noise[k]=prev
    mu6=mu[:,GROUP].reshape(d,24,6);sd6=sd[:,GROUP].reshape(d,24,6)
    err=mu6+sd6*noise[burn:].reshape(d,24,6)
    raw=six(truth)+err; forecast_raw=native(raw); forecast={}
    for key in KEYS:
        forecast[key]=forecast_raw[key].copy() if 'price' in key else np.where(daylight[key],np.clip(forecast_raw[key],0,1),0)
    meta=dict(scenario_id=f'{sid:03d}',seed_prefix=[20261124,410,sid],substreams=list(range(4)),
        stages=stages,pulses=pulses,durations=durations,event_order=[s['event'] for s in stages[1:]],
        generation='offline controlled perturbation, not provider forecast',external_model_api_calls=0,
        latent_labels_are_strategy_inputs=False)
    latent=dict(raw_forecast=raw,error_raw=err,mu=mu6,sigma=sd6,stage_id=stage_ids,
        bias_target_state=mu_states,sd_target_state=sd_states)
    return forecast,meta,latent


def export_csvs(out, sid, forecast, truth, times):
    folder=out/'forecast_csv';folder.mkdir(exist_ok=True)
    for prefix,pts in [('da',24),('rt',48)]:
        frame=pd.DataFrame(dict(timestamp_local=times[f'{prefix}_timestamps_local'].ravel(),
            issued_at_utc=np.repeat(times['issued_at_utc'],pts),
            price_forecast_usd_mwh=forecast[f'{prefix}_price'].ravel(),
            pv_forecast_cf=forecast[f'{prefix}_pv'].ravel(),
            price_reference_usd_mwh=truth[f'{prefix}_price'].ravel(),
            pv_reference_cf=truth[f'{prefix}_pv'].ravel()))
        frame.to_csv(folder/f'{sid:03d}_{prefix}.csv',index=False,float_format='%.10g')


def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=OUT);args=p.parse_args()
    out=args.out
    if (out/'generation_complete.json').exists():
        raise SystemExit('Existing review set preserved; use a new output directory for another version.')
    out.mkdir(parents=True,exist_ok=True)
    plan=json.loads(PLAN.read_text());assert len(plan['scenarios'])==50
    truth,ref,daylight,times,alignment,manifest=load_aligned_sources()
    calibration=calibrate(truth,ref,daylight)
    write_json(out/'config.json',CONFIG);write_json(out/'reference.json',calibration)
    write_json(out/'alignment.json',alignment);write_json(out/'source_manifest.json',manifest)
    _workspace.mapped_call(np.savez_compressed, [0], out/'truth.npz',**truth,**times,daylight_da=daylight['da_pv'],daylight_rt=daylight['rt_pv'])
    _workspace.mapped_call(np.savez_compressed, [0], out/'reference_forecasts.npz',**ref,dates=times['dates'])
    for folder in ['scenarios/formal','diagnostics/latent','metadata','source_snapshot']:
        (out/folder).mkdir(parents=True,exist_ok=True)
    _workspace.mapped_call(shutil.copy2, [0, 1], PLAN,out/'source_snapshot/scenario_plan.json')
    _workspace.mapped_call(shutil.copy2, [0, 1], Path(__file__),out/'source_snapshot/scenarios.py')
    for sid in range(1,51):
        assert plan['scenarios'][sid-1]['seed_prefix']==[20261124,410,sid]
        f,m,l=generate_one(sid,truth,daylight,calibration,times['dates'])
        _workspace.mapped_call(np.savez_compressed, [0], out/f'scenarios/formal/formal_{sid:03d}.npz',**f,dates=times['dates'],issued_at_utc=times['issued_at_utc'])
        write_json(out/f'metadata/formal_{sid:03d}.json',m)
        _workspace.mapped_call(np.savez_compressed, [0], out/f'diagnostics/latent/formal_{sid:03d}.npz',**l)
        export_csvs(out,sid,f,truth,times)
        if sid%10==0:print(f'Generated {sid}/50 complete trajectories',flush=True)
    unchanged=all((ROOT/x['path']).stat().st_mtime_ns==x['modified_ns'] and (ROOT/x['path']).stat().st_size==x['bytes'] for x in manifest)
    assert unchanged
    write_json(out/'generation_complete.json',dict(status='generated_pending_review',created_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(),
        scenarios=50,days=153,forecast_values=1101600,all_original_sources_unchanged=unchanged,
        python=platform.python_version(),numpy=np.__version__,pandas=pd.__version__,
        trading_runs=0,optimizer_calls=0,external_model_api_calls=0))
    print(json.dumps(dict(output=str(out),anchors=calibration['anchors'],rho=calibration['hourly_ar_rho']),ensure_ascii=False,default=lambda x:x.tolist()))


if __name__=='__main__':main()
