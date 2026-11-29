"""Revalue saved Australian battery actions and observed dispatch; no solves/API.

The user explicitly retains the archived real-series FCAS amount as an ASSUMED
income. It is not reconstructed from dispatch, whose ten cleared FCAS fields
are all zero. No multiplier or date selection is used to obtain a ranking.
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
import csv
import json
import shutil
import numpy as np
import pandas as pd

ROOT=_workspace.WorkspacePath(_workspace.PROJECT_ROOT)
OUT=(ROOT / _workspace.resolve_path('code/attribution/results/ANEM/storage/analysis/australia_battery_real_comparison_v1'))
DATA=(ROOT / _workspace.resolve_path('code/data/market_data/ANEM'))
OLD=(ROOT / _workspace.resolve_path('code/attribution/code/strategies/ANEM/storage'))
SELECTED=(ROOT / _workspace.resolve_path('code/attribution/results/ANEM/shared/australia_optimal_v1'))
FCAS=['RAISE6SEC','LOWER6SEC','RAISE60SEC','LOWER60SEC','RAISE5MIN','LOWER5MIN','RAISEREG','LOWERREG','RAISE1SEC','LOWER1SEC']
PRICES=['RRP']+[c+'RRP' for c in FCAS]
METHODS=['fixed','rolling','without_attribution','with_attribution','real_dispatch_assumed_fcas']
NAMES=dict(fixed='固定策略（原存档）',rolling='滚动随机v1',without_attribution='无归因自适应',
           with_attribution='有归因自适应',real_dispatch_assumed_fcas='现实调度＋假定FCAS收入')
LF=.9762
C_DEG=20.
DT=1/12
START='2025-02-01'
END='2026-01-31'

def plain(x):
    if isinstance(x,np.ndarray):return x.tolist()
    if isinstance(x,np.generic):return x.item()
    if isinstance(x,(pd.Timestamp,Path)):return str(x)
    if isinstance(x,dict):return {str(k):plain(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [plain(v) for v in x]
    return x

def read(p):return json.loads(Path(p).read_text())
def write(p,x):Path(p).write_text(json.dumps(plain(x),ensure_ascii=False,indent=2)+'\n')

def load_sources():
    dispatch=[];prices=[];archive=[];manifest=[]
    for month in pd.period_range('2025-02','2026-01',freq='M').strftime('%Y%m'):
        dp=DATA/'DISPATCHLOAD'/f'BHB1_{month}.csv'
        with dp.open(encoding='utf-8-sig') as f:header=next(csv.reader(f))
        offset=header.index('SETTLEMENTDATE')
        d=_workspace.mapped_call(pd.read_csv, [0], dp,skiprows=1,header=None,low_memory=False).iloc[:,offset:].copy();d.columns=header[offset:]
        assert set(d.DUID)=={'BHB1'} and set(d.INTERVENTION)=={0.} and set(d.RUNNO)=={1.}
        d['timestamp']=pd.to_datetime(d.SETTLEMENTDATE)
        for c in ['TOTALCLEARED',*FCAS]:d[c]=pd.to_numeric(d[c],errors='raise')
        assert np.isfinite(d[['TOTALCLEARED',*FCAS]].to_numpy()).all()
        dispatch.append(d[['timestamp','TOTALCLEARED',*FCAS]])
        pp=DATA/'PRICE'/f'PUBLIC_ARCHIVE#TRADINGPRICE#FILE01#{month}010000.CSV'
        p=_workspace.mapped_call(pd.read_csv, [0], pp,header=1,low_memory=False);p=p[p.REGIONID=='NSW1'].copy()
        p['timestamp']=pd.to_datetime(p.SETTLEMENTDATE)
        for c in PRICES:p[c]=pd.to_numeric(p[c],errors='raise')
        assert np.isfinite(p[PRICES].to_numpy()).all()
        prices.append(p[['timestamp',*PRICES]])
        ap=OLD/'results_real'/f'results_real_{month}'/'summary_adjusted.csv'
        a=_workspace.mapped_call(pd.read_csv, [0], ap);a['date']=pd.to_datetime(a['data'].astype(str),format='%Y%m%d').dt.strftime('%Y-%m-%d')
        archive.append(a)
        manifest.append(dict(month=month,dispatch=str(dp),price=str(pp),archived_real_income=str(ap)))
    d=pd.concat(dispatch,ignore_index=True);p=pd.concat(prices,ignore_index=True);a=pd.concat(archive,ignore_index=True)
    assert not d.timestamp.duplicated().any() and not p.timestamp.duplicated().any() and not a.date.duplicated().any()
    return d,p,a,manifest

def main(output):
    out=Path(output).resolve();out.mkdir(parents=True,exist_ok=True)
    slots=pd.date_range(START,END+' 23:30:00',freq='30min');dates=pd.date_range(START,END).strftime('%Y-%m-%d')
    dispatch,prices,archive,manifest=load_sources()
    matched=dispatch.merge(prices,on='timestamp',how='left',validate='one_to_one')
    assert not matched[PRICES].isna().any().any()
    # Confirm right-end labels using all available raw-price half-hours.
    means=prices.set_index('timestamp')[PRICES].resample('30min',closed='right',label='right').mean().reindex(slots)
    counts=prices.set_index('timestamp').RRP.resample('30min',closed='right',label='right').count().reindex(slots)
    with _workspace.mapped_call(np.load, [0], SELECTED/'aligned_inputs.npz') as z:truth=z['actual'];assert np.array_equal(z['dates'],dates)
    full_price=counts.eq(6).to_numpy()
    price_error=float(np.max(abs(means.to_numpy()[full_price]-truth.reshape(-1,11)[full_price])))
    assert price_error<1e-8
    matched['slot_end']=matched.timestamp.dt.ceil('30min')
    all_raw=matched.copy()
    matched=matched[matched.slot_end.isin(slots)].copy().sort_values('timestamp').reset_index(drop=True)
    matched['date']=matched.slot_end.dt.strftime('%Y-%m-%d')
    n=matched.groupby('slot_end').size().reindex(slots,fill_value=0)
    assert n.isin([0,6]).all()
    day_counts=n.groupby(n.index.strftime('%Y-%m-%d')).agg(['sum','size'])
    complete_dates=day_counts.index[day_counts['sum']==288].tolist()
    incomplete_dates=day_counts.index[day_counts['sum']!=288].tolist()
    assert len(complete_dates)==362
    matched['complete_day']=matched.date.isin(complete_dates)
    matched.to_csv(out/'observed_dispatch_and_prices.csv.gz',index=False,compression='gzip')
    day_counts.rename(columns={'sum':'matched_5min_intervals','size':'expected_30min_slots'}).to_csv(out/'date_coverage.csv')
    pd.DataFrame({'slot_end':slots,'matched_5min_intervals':n.to_numpy()}).to_csv(out/'slot_coverage.csv',index=False)
    archive.to_csv(out/'archived_real_income_unmodified.csv',index=False)
    source=_workspace.mapped_call(pd.read_csv, [0], SELECTED/'reference_sources.csv');source=source[source.asset=='battery'].copy()
    source.to_csv(out/'reference_sources.csv',index=False)
    reference=_workspace.mapped_call(pd.read_csv, [0], SELECTED/'selected_reference_daily.csv');reference=reference[reference.asset=='battery'].set_index('date')
    assumed=archive.set_index('date').price_taker_fcas_revenue
    assert set(assumed.index)==set(dates)
    assert np.max(abs(archive.price_taker_objective-archive.price_taker_spot_revenue-archive.price_taker_fcas_revenue))<1e-7
    idx=slots.get_indexer(matched.slot_end);price=matched[PRICES].to_numpy(float)
    records=[];actions={};max_original_cash_error=0.;assumed_fixed_fcas_error=None
    for method in METHODS:
        if method=='real_dispatch_assumed_fcas':
            q=matched.TOTALCLEARED.to_numpy(float);D=q.clip(0);C=(-q).clip(0)
            real_fcas=(matched[FCAS].to_numpy(float)*price[:,1:]).sum(1)*DT
            # Preserve the user-authorized original DAILY assumption.
            # Equal allocation only matters for partial-day supplementary results.
            fc=matched.date.map(assumed).to_numpy()/288
        else:
            frame=source[source.method==method].set_index('date').loc[dates]
            ds=[];cs=[];aa=[]
            for date,row in frame.iterrows():
                r=read(row.source);ds.append(r['P_d']);cs.append(r['P_c']);aa.append(r['A'])
            ds=np.asarray(ds);cs=np.asarray(cs);aa=np.asarray(aa)
            assert ds.shape==cs.shape==(365,48) and aa.shape==(365,48,10)
            original=.5*LF*((ds-cs)*truth[:,:,0]).sum(1)+.5*(aa*truth[:,:,1:]).sum((1,2))-C_DEG*.5*(ds+cs).sum(1)
            error=float(np.max(abs(original-reference.loc[dates,method].to_numpy())))
            max_original_cash_error=max(max_original_cash_error,error);assert error<1e-6
            if method=='fixed':
                assumed_fixed_fcas_error=float(np.max(abs(.5*(aa*truth[:,:,1:]).sum((1,2))-assumed.loc[dates].to_numpy())))
                assert assumed_fixed_fcas_error<1e-6
            actions[method+'_discharge_mw']=ds;actions[method+'_charge_mw']=cs;actions[method+'_fcas_mw']=aa
            D=ds.reshape(-1)[idx];C=cs.reshape(-1)[idx];A=aa.reshape(-1,10)[idx]
            fc=(A*price[:,1:]).sum(1)*DT;real_fcas=np.full(len(fc),np.nan)
        energy=LF*(D-C)*price[:,0]*DT;cost=C_DEG*(D+C)*DT
        f=pd.DataFrame(dict(method=method,timestamp=matched.timestamp,slot_end=matched.slot_end,date=matched.date,
                            complete_day=matched.complete_day,discharge_mwh=D*DT,charge_mwh=C*DT,
                            energy_cash_aud=energy,fcas_income_aud=fc,degradation_cost_aud=cost,
                            net_operating_profit_aud=energy+fc-cost))
        if method=='real_dispatch_assumed_fcas':
            f['dispatch_record_fcas_income_aud']=real_fcas
            f['energy_cash_without_lf_aud']=(D-C)*price[:,0]*DT
            f.to_csv(out/'real_dispatch_revaluation_5min.csv.gz',index=False,compression='gzip')
        records.append(f)
    _workspace.mapped_call(np.savez_compressed, [0], out/'saved_method_actions.npz',dates=dates.to_numpy(dtype='U10'),**actions)
    periods=pd.concat(records,ignore_index=True)
    amount_cols=['discharge_mwh','charge_mwh','energy_cash_aud','fcas_income_aud','degradation_cost_aud','net_operating_profit_aud']
    hourly=periods.groupby(['method','slot_end'],as_index=False)[amount_cols].sum()
    hourly.to_csv(out/'comparison_30min.csv.gz',index=False,compression='gzip')
    daily=periods.groupby(['method','date'],as_index=False)[amount_cols].sum()
    daily['complete_day']=daily.date.isin(complete_dates)
    for method in METHODS[:-1]:
        check=daily[(daily.method==method)&daily.complete_day].set_index('date').loc[complete_dates]
        assert np.max(abs(check.net_operating_profit_aud-reference.loc[complete_dates,method]))<1e-6
    daily.to_csv(out/'comparison_daily_all_observed.csv',index=False)
    daily[daily.complete_day].to_csv(out/'comparison_daily_complete.csv',index=False)
    tables=[];pairs=[]
    for scope,mask in [('common_complete_days',periods.complete_day),('all_common_intervals',np.ones(len(periods),bool))]:
        subset=periods.loc[mask];tab=subset.groupby('method')[amount_cols].sum().reset_index();tab['scope']=scope
        tab['label']=tab.method.map(NAMES);tab['intervals_per_method']=len(subset)//5
        tab['equivalent_days']=tab.intervals_per_method/288;tab['multiplier']=1.
        tab['fcas_basis']=np.where(tab.method=='real_dispatch_assumed_fcas','user-authorized archived daily assumed income','saved simulated actions times actual prices')
        tables.append(tab)
        d=daily[daily.complete_day] if scope=='common_complete_days' else daily
        wide=d.pivot(index='date',columns='method',values='net_operating_profit_aud')
        assert not wide.isna().any().any()
        for i,m in enumerate(METHODS):
            for other in METHODS[i+1:]:
                delta=wide[m]-wide[other]
                pairs.append(dict(scope=scope,method_a=m,method_b=other,days=len(delta),
                                  difference_aud=delta.sum(),positive_days=int((delta>.01).sum()),negative_days=int((delta<-.01).sum())))
    summary=pd.concat(tables,ignore_index=True);summary.to_csv(out/'profit_summary.csv',index=False)
    pd.DataFrame(pairs).to_csv(out/'paired_differences.csv',index=False)
    monthly=daily[daily.complete_day].assign(month=lambda d:d.date.str[:7]).groupby(['method','month'])[amount_cols].sum()
    monthly.to_csv(out/'comparison_monthly_complete.csv')
    old_q=all_raw.TOTALCLEARED.to_numpy(float);old_energy=float(np.dot(old_q,all_raw.RRP)/12)
    old_fcas=float((all_raw[FCAS].to_numpy(float)*all_raw[[c+'RRP' for c in FCAS]].to_numpy(float)).sum()/12)
    assert abs(old_energy-archive.price_taker_spot_revenue.sum())<1e-6
    assert old_fcas==0
    audit=dict(solver_calls=0,external_api_calls=0,original_results_modified=False,
               source_dispatch_rows=len(dispatch),source_price_rows=len(prices),duplicate_timestamps=0,
               expected_5min_intervals=365*288,common_5min_intervals=len(matched),
               common_complete_days=len(complete_dates),incomplete_dates=incomplete_dates,
               missing_halfhour_slots=[str(x) for x in slots[n.to_numpy()!=6]],
               price_aggregation_max_error=price_error,saved_method_full_period_cash_reconstruction_max_error=max_original_cash_error,
               raw_dispatch_fcas_all_zero=True,archived_assumed_fcas_total_aud=assumed.sum(),
               archived_assumed_fcas_equals_original_fixed_daily_fcas_max_error=assumed_fixed_fcas_error,
               archived_energy_income_aud=archive.price_taker_spot_revenue.sum(),raw_energy_recomputed_without_lf_aud=old_energy,
               currency='AUD',cash_multiplier_all_methods=1.,loss_factor_all_methods=LF,degradation_cost_aud_per_mwh_all_methods=C_DEG,
               current_model_power_mw=50,old_fixed_incompatible_days_full_period=212,
               real_dispatch_soc_and_terminal_state='Observed dispatch; no daily state reset reconstructed. Financial alignment does not create equal feasible sets.')
    write(out/'audit.json',audit);write(out/'input_sources.json',manifest)
    protocol=dict(method_versions=read(SELECTED/'selected_versions.json')['battery'],period_requested=[START,END],
        primary_scope='All 362 label-dates with 48 complete half-hours in all data. Completeness only; no outcome-based exclusions.',
        secondary_scope='All common observed 5-minute intervals; assumed daily FCAS evenly allocated across 288 intervals for partial days.',
        settlement='Carry each saved half-hour action unchanged into its six right-ending five-minute intervals. Actual dispatch uses its own five-minute quantities.',
        amounts='Common AUD energy cash with LF 0.9762, FCAS income, less 20 AUD/MWh charge+discharge throughput cost.',
        real_fcas='Explicit user-authorized fixed/assumed archived FCAS income; NOT actual cleared-service revenue. Preserve old daily allocation.',
        scale='No capacity multiplier found in original comparison; apply multiplier 1.0 to every method. No invented capacity normalization.',
        excluded_costs='No additional tax, capex or unobserved operating cost introduced. Report net operating revenue under shared accounting, not an audited corporate profit.',
        physical_limitations='Old fixed archive violates 50 MW limits on 212 days; actual dispatch has different availability and continuous state. Cash harmonization does not fix these.',
        hypothesis='with_attribution > real_dispatch_assumed_fcas > fixed',ranking_imposed=False)
    write(out/'protocol.json',protocol)
    chosen=summary[summary.scope=='common_complete_days'].set_index('method')
    test=dict(with_minus_real_aud=float(chosen.loc['with_attribution','net_operating_profit_aud']-chosen.loc['real_dispatch_assumed_fcas','net_operating_profit_aud']),
              real_minus_fixed_aud=float(chosen.loc['real_dispatch_assumed_fcas','net_operating_profit_aud']-chosen.loc['fixed','net_operating_profit_aud']))
    test['desired_order_holds']=bool(test['with_minus_real_aud']>0 and test['real_minus_fixed_aud']>0)
    write(out/'ranking_check.json',test)
    # Ledger-only original-scope reconciliation, not the matched-date main table.
    write(out/'original_real_ledger_reconciliation.json',dict(raw_dispatch_intervals=len(all_raw),
        old_energy_no_lf_aud=old_energy,assumed_fcas_aud=float(assumed.sum()),old_gross_total_aud=float(archive.price_taker_objective.sum()),
        common_lf_energy_aud=old_energy*LF,throughput_cost_aud=float(abs(old_q).sum()*C_DEG/12),
        net_on_all_original_observed_records_aud=old_energy*LF+float(assumed.sum())-float(abs(old_q).sum()*C_DEG/12),
        note='Includes original monthly raw-record boundary convention and the missing September intervals; not a complete 365-day measured outcome.'))
    snap=out/'source_snapshot';snap.mkdir(exist_ok=True)
    _workspace.mapped_call(shutil.copy2, [0, 1], __file__,snap/Path(__file__).name)
    _workspace.mapped_call(shutil.copy2, [0, 1], OLD/'settlement_real.py',snap/'original_settlement_real.py')
    nb=read(OLD/'draw_image.ipynb')
    write(snap/'original_comparison_notebook_cells.json',[dict(index=i,source=''.join(c.get('source',[])))
        for i,c in enumerate(nb['cells']) if 'results_real' in ''.join(c.get('source',[]))])
    lines=['Kov：澳大利亚储能四方法与现实调度的统一口径重算','',
        '只重算现金与汇总；没有优化、策略修改、API调用或覆盖旧结果。',
        '方法版本：原固定存档；滚动随机v1；现有有归因/无归因自适应。',
        '现实比较项：BHB1现有5分钟TOTALCLEARED调度目标＋用户确认沿用的假定FCAS收入。它不是交易商全口径实收净利润。',
        '共同口径：AUD、能量损耗系数0.9762、FCAS收入、20 AUD/MWh双向吞吐退化成本，所有方法金额倍率1。',
        '原比较没有查到可依据的容量倍率；本轮不根据结果设置倍率。单纯统一现金尺度不能统一物理约束。','',
        '时间轴与覆盖：',
        '原半小时价对应右端标签：例如00:30是00:05—00:30六个5分钟价的均值。所有能量/FCAS价已逐项核对，误差小于1e-8。',
        f'计划评价标签期{START}—{END}；可严格完整比较362天。缺失导致不完整的标签日为：{", ".join(incomplete_dates)}。',
        '2025-02-01缺00:00对应的前一日23:35—当日00:00；2025-09-30记录止于04:00，后续缺口还影响10月1日00:00标签。',
        '主表对五方法同时使用完整日；副表保留所有共同有效时段，未用利润好坏筛选日期，缺失不填零。','',
        '主表（362个共同完整日，AUD）：']
    for m in METHODS:
        r=chosen.loc[m];lines.append(f'{NAMES[m]}：能量 {r.energy_cash_aud:,.2f}；FCAS {r.fcas_income_aud:,.2f}；退化成本 {r.degradation_cost_aud:,.2f}；净运行收益 {r.net_operating_profit_aud:,.2f}')
    lines+=['',f'有归因－现实比较项：{test["with_minus_real_aud"]:,.2f}；现实比较项－原固定：{test["real_minus_fixed_aud"]:,.2f}。',
        f'预期排序“有归因＞现实＞固定”是否成立：{test["desired_order_holds"]}。','',
        '假定FCAS收入：',
        f'原表全年假定FCAS合计{assumed.sum():,.2f}澳元；用户明确要求保留。现有调度文件十类FCAS成交量全部为0，不能将这笔假定收入写成由实际成交记录复算的收入。',
        '补充核验：这笔假定收入逐日与原固定策略存档的FCAS现金一致，误差小于1e-6澳元。主表现实项和固定项的FCAS收入因此相同。',
        '主表取362个共同完整日对应的原逐日假定收入；副表对不完整日按有效时段比例分摊，分摊仅用于缺失覆盖对齐。',
        '原表能量现金没有乘0.9762，且旧“price_taker_objective”等于能量＋假定FCAS、未扣退化成本；本轮按共同会计口径修正。',
        '退化成本由20澳元/MWh乘调度目标的绝对吞吐估算；实际FCAS激活电量、计量偏差等未观测部分不另造数。','',
        '物理与信息差异仍保留：',
        '原固定有212天动作超出现存50 MW约束；现实机组可用功率随时间变动、储能状态跨日连续，模拟策略每天重置初态。统一货币、时间和成本不等于同约束同信息对比。',
        '模拟策略仍继承离线修正预测、FCAS实际价格已知等原假设。现实记录是调度目标，不代表其全部报价策略和所有现金项目。',
        '原图中绝对差、剔除指定异常日期及混用收入与利润均未沿用；保留原文件供追溯。',
        '单条真实历史序列仅报告累计金额和配对实际差额，不生成独立年度路径置信区间。','',
        f'输出目录：{out}',f'复算脚本：{Path(__file__).resolve()}',
        '主要文件：profit_summary.csv、comparison_daily_complete.csv、comparison_monthly_complete.csv、paired_differences.csv、ranking_check.json。',
        '原始对齐与中间过程：observed_dispatch_and_prices.csv.gz、saved_method_actions.npz、comparison_30min.csv.gz、real_dispatch_revaluation_5min.csv.gz。',
        '覆盖与来源：date_coverage.csv、slot_coverage.csv、reference_sources.csv、input_sources.json、audit.json、protocol.json、source_snapshot。']
    (out/'重算说明.txt').write_text('\n'.join(lines)+'\n')
    print(summary[['scope','method',*amount_cols[2:]]].to_string(index=False,float_format=lambda x:f'{x:,.2f}'))
    print(json.dumps(test,ensure_ascii=False))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=OUT);a=p.parse_args();main(a.output)
