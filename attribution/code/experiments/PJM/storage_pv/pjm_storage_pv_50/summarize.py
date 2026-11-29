"""Paired uncertainty across complete forecast trajectories; no strategy selection."""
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
from itertools import combinations
import numpy as np
import pandas as pd
from scipy.stats import t

from run_experiment import OUT, BRANCHES, CASH_KEYS, data, folder, read, jwrite, week_bounds, baseline_dir, now


def mean_ci(x):
    x=np.asarray(x,dtype=float)
    if x.shape!=(50,) or not np.isfinite(x).all(): raise ValueError('Exactly 50 finite complete-trajectory observations required')
    m=float(x.mean());half=float(t.ppf(.975,49)*x.std(ddof=1)/np.sqrt(50))
    return dict(mean_usd=m,ci95_low_usd=m-half,ci95_high_usd=m+half,ci95_half_width_usd=half,n_scenarios=50)


def summarize(through_week=20,allow_missing_references=False):
    _,end=week_bounds(through_week);_,_,dates=data(1);scored=list(map(str,dates[14:end]))
    all_rows=[];accept=[]
    for b in BRANCHES:
        for s in range(1,51):
            parts=[]
            for w in range(1,through_week+1):
                dest=folder(b,s,w)
                completion=read(dest/'completed.json')
                assert completion['candidate_count']==1
                gate=read(dest/'economic_acceptance.json')
                accept.append(dict(method=b,scenario_id=s,week=w,passed=gate['passed'],
                    cumulative_gain_vs_fixed_usd=gate['cumulative_gain_vs_fixed_usd'],
                    noninferior_days=gate['noninferior_days']))
                parts.append(_workspace.mapped_call(pd.read_csv, [0], dest/'realized_daily.csv'))
            rows=pd.concat(parts,ignore_index=True)
            assert list(rows.date)==scored and rows.profit.notna().all()
            all_rows.append(rows)
    omitted=[]
    for method in ('fixed','rolling'):
        rows=[]
        for s in range(1,51):
            for date in scored:
                dest=baseline_dir(method,s,date)
                if not (dest/'completed.json').exists(): break
                r=read(dest/'result.json')
                d=int(np.where(dates==date)[0][0])
                rows.append(dict(scenario_id=s,method=method,week=(d-14)//7+1,date=date,
                    history_end=str(dates[d-1]),accepted=None,profit=r['profit'],**r['cash_components']))
        if len(rows)!=50*len(scored):
            if not allow_missing_references: raise RuntimeError(f'{method} reference incomplete')
            omitted.append(method)
        else: all_rows.append(pd.DataFrame(rows))
    daily=pd.concat(all_rows,ignore_index=True)
    totals=daily.groupby(['scenario_id','method']).profit.sum().unstack('method').sort_index()
    assert totals.index.tolist()==list(range(1,51)) and not totals.isna().any().any()
    summaries=[]
    for method in totals:
        summaries.append(dict(method=method,**mean_ci(totals[method]),unit='USD',days=len(scored)))
    methods=list(totals.columns);pairs=[];paired_values=[]
    # Lead with the predeclared primary contrast, then all remaining pairings.
    contrasts=[('with_attribution','without_attribution')]
    contrasts += [(a,b) for a,b in combinations(methods,2) if {a,b}!=set(BRANCHES)]
    for a,b in contrasts:
        difference=totals[a]-totals[b]
        pairs.append(dict(method_a=a,method_b=b,contrast=f'{a} minus {b}',
            primary=(a,b)==tuple(BRANCHES),**mean_ci(difference),
            positive_scenarios=int((difference>0).sum()),negative_scenarios=int((difference<0).sum()),
            equal_scenarios=int((difference==0).sum())))
        paired_values.extend(dict(scenario_id=int(s),method_a=a,method_b=b,difference_usd=float(v)) for s,v in difference.items())
    gt_rows=[]
    for date in scored:
        dest=OUT/'groundtruth'/date
        if not (dest/'completed.json').exists(): break
        r=read(dest/'result.json');certificate=r['solver']['joint']
        gt_rows.append(dict(date=date,profit=r['profit'],objective_bound=certificate['objective_bound'],
            absolute_gap=certificate['absolute_gap'],**r['cash_components']))
    oracle=None
    if len(gt_rows)==len(scored):
        gt=pd.DataFrame(gt_rows);oracle=dict(profit_usd=float(gt.profit.sum()),
            objective_bound_sum_usd=float(gt.objective_bound.sum()),
            absolute_gap_sum_usd=float(gt.absolute_gap.sum()),days=len(scored),path_count=1)
        # Check daily attainable cash never exceeds the common optimal upper bound.
        bound=gt.set_index('date').objective_bound
        excess=daily.profit-daily.date.map(bound)
        oracle['max_daily_profit_minus_upper_bound_usd']=float(excess.max())
        if excess.max()>1e-3: raise AssertionError('A method exceeds the common daily Groundtruth upper bound')
    elif not allow_missing_references: raise RuntimeError('Groundtruth reference incomplete')
    else: omitted.append('groundtruth')
    dest=OUT/'summary' if through_week==20 else OUT/'partial_summary'/f'through_week_{through_week:02d}'
    dest.mkdir(parents=True,exist_ok=True)
    daily.to_csv(dest/'daily_profit.csv',index=False)
    totals.to_csv(dest/'profit_by_scenario.csv')
    pd.DataFrame(summaries).to_csv(dest/'profit_summary.csv',index=False)
    pd.DataFrame(pairs).to_csv(dest/'paired_profit_comparisons.csv',index=False)
    pd.DataFrame(paired_values).to_csv(dest/'paired_profit_by_scenario.csv',index=False)
    pd.DataFrame(accept).to_csv(dest/'economic_acceptance.csv',index=False)
    pd.DataFrame(gt_rows).to_csv(dest/'groundtruth_daily.csv',index=False)
    costs=daily.groupby(['scenario_id','method'])[list(CASH_KEYS)].sum().groupby('method').mean()
    costs.to_csv(dest/'mean_full_period_cash_components.csv')
    # Weekly contrasts are descriptive only; the 50 trajectories remain the sampling units.
    weekly=daily.groupby(['scenario_id','week','method']).profit.sum().unstack('method')
    weekly.to_csv(dest/'weekly_profit_by_scenario.csv')
    weekly_pairs=[]
    for w in range(1,through_week+1):
        rows=weekly.xs(w,level='week')
        weekly_pairs.append(dict(week=w,**mean_ci(rows.with_attribution-rows.without_attribution)))
    pd.DataFrame(weekly_pairs).to_csv(dest/'weekly_primary_paired_comparisons.csv',index=False)
    rates=pd.DataFrame(accept).groupby('method').passed.agg(['sum','count','mean']).reset_index()
    rates.to_csv(dest/'acceptance_rates.csv',index=False)
    payload=dict(created_at=now(),scored_dates=[scored[0],scored[-1]],days=len(scored),weeks=through_week,
        n_scenarios=50,summary=summaries,paired_comparisons=pairs,groundtruth=oracle,
        acceptance_rates=rates.to_dict('records'),omitted_references=omitted,
        requested_adaptive_scope_status='complete' if through_week==20 else 'partial',
        full_five_method_framework_status='complete' if through_week==20 and not omitted else 'partial',
        inference_scope='Student t confidence intervals across 50 synthetic full-trajectory cumulative profits on one fixed actual history; not 139 independent daily observations',
        author_uncertainty='Conditional on this saved proposal generator author realization; these intervals do not estimate repeated-LLM-author variation or uncertainty across new actual market histories',
        external_api_calls=0,status='complete' if through_week==20 and not omitted else 'partial')
    jwrite(dest/'result_payload.json',payload)
    lines=['PJM 储能＋光伏实验利润汇总',f'共同评价：{scored[0]}—{scored[-1]}，{len(scored)}天，50条完整预测轨迹。',
        '下表为各完整轨迹累计利润的均值和均值95% Student t置信区间，单位美元；不是利润分位数。','']
    for r in summaries: lines.append(f"{r['method']}：{r['mean_usd']:.2f} [{r['ci95_low_usd']:.2f}, {r['ci95_high_usd']:.2f}]")
    p=pairs[0];lines.extend(['',f"主要配对差（有归因减无归因）：{p['mean_usd']:.2f} [{p['ci95_low_usd']:.2f}, {p['ci95_high_usd']:.2f}]",
        '配对差的区间以同编号场景内利润差为基础，不能由两个均值区间的重叠代替。',
        '区间条件于同一真实历史和本次保存的proposal generator策略生成结果，不包含重新生成proposal generator策略或更换真实市场历史带来的不确定性。'])
    if oracle: lines.append(f"Groundtruth：{oracle['profit_usd']:.2f}，共同真值路径仅求一次，无自身抽样置信区间。")
    if omitted:
        if through_week==20: lines.append('本轮请求的两个自适应分支已完成；五方法框架尚未全部完成。')
        lines.append('尚缺参考：'+', '.join(omitted))
    (dest/'结果汇总.txt').write_text('\n'.join(lines)+'\n')
    if through_week==20 and not omitted: jwrite(OUT/'completion.json',payload)
    if through_week==20:
        jwrite(OUT/'completion_two_adaptive.json',dict(created_at=payload['created_at'],
            status='complete',branches=list(BRANCHES),n_scenarios=50,weeks=20,days=len(scored),
            proposal_count=len(accept),summary='summary/result_payload.json',
            omitted_references=omitted,external_api_calls=0,
            note='Completion of requested adaptive executions and statistics; final_audit.json records the separate technical audit.'))
    return payload


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--through-week',type=int,default=20)
    parser.add_argument('--allow-missing-references',action='store_true');args=parser.parse_args()
    result=summarize(args.through_week,args.allow_missing_references)
    print((OUT/'summary'/'结果汇总.txt').read_text() if args.through_week==20 else result['status'])
