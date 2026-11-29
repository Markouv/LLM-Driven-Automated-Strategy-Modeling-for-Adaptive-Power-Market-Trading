"""Complete only the no-attribution counterpart; reuse saved revised attribution.

All output goes to a new directory. The attribution branch is not rerun. Its
records are read only after no-attribution choices and trades have been saved.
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
from concurrent.futures import ProcessPoolExecutor, as_completed
from collections import Counter
from datetime import datetime
import json
Path = _workspace.WorkspacePath
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd
from scipy.stats import t

from scenarios import DEFAULT_RUN
from economic_revision import RULES, FIXED, solve_policy
from without_attribution_revision import (PROPOSAL_PROTOCOL, build_week_without,
                                          policy_source_without)
from trading import parameters, validate_decision, settle
from summarize_all import independent_profit, check_decisions

HERE=Path(__file__).resolve().parent
METHODS=("with_attribution","without_attribution","fixed","rolling_stochastic")
COMPARISONS=(("with_attribution","without_attribution"),
             ("with_attribution","fixed"),("with_attribution","rolling_stochastic"),
             ("without_attribution","fixed"),("without_attribution","rolling_stochastic"))


def jsonable(value):
    if isinstance(value,np.ndarray):return value.tolist()
    if isinstance(value,np.generic):return value.item()
    if isinstance(value,dict):return {k:jsonable(v) for k,v in value.items()}
    if isinstance(value,(tuple,list)):return [jsonable(v) for v in value]
    return value


def write_json(path,value):
    Path(path).write_text(json.dumps(jsonable(value),ensure_ascii=False,indent=2))


def archive_week(folder,bundle,hf,ha,hd,history):
    folder.mkdir(parents=True,exist_ok=True)
    _workspace.mapped_call(np.savez_compressed, [0], folder/'historical_inputs.npz',forecast=hf,actual=ha,dates=hd)
    _workspace.mapped_call(np.savez_compressed, [0], folder/'proposal_inputs.npz',forecast=hf[:3],actual=ha[:3],dates=hd[:3])
    write_json(folder/'proposal_feedback.json',bundle['proposal_feedback'])
    write_json(folder/'general_feedback.json',bundle['general_feedback'])
    write_json(folder/'historical_trading_feedback.json',history)
    packet=dict(author='Saved policy submission',backend=PROPOSAL_PROTOCOL['backend'],external_api_calls=0,
        execution='Shared proposal-based controller with computed case evidence; no per-case free-form LLM response is claimed',
        proposal_information_end=str(hd[2]),
        ordinary_forecast_feedback=bundle['proposal_feedback'],
        ordinary_trading_feedback=history[:3],
        excluded_information=PROPOSAL_PROTOCOL['excluded_information'])
    write_json(folder/'agent_input.json',packet)
    advice=dict(author='Saved policy submission',external_api_calls=0,priority_variables=bundle['error_priority_variables'],
        priority_source='normalized mean absolute forecast error only',
        scores={k:v['normalized_mae'] for k,v in bundle['proposal_feedback']['forecast_error_statistics'].items()},
        rationale='按无量纲预测误差的大小排序，选取累计覆盖80%误差得分的变量。未使用货币反事实、约束敏感性或归因排序。',
        common_design='保持与已保存有归因版本相同的候选模板、模板顺序、去重规则、联合情景校准和真实结算目标。',
        acceptance='仅用后4个已结算历史日按时间顺序验证。累计利润高于固定策略且至少3日不低于固定策略才部署，否则保留固定。',
        candidates=bundle['candidates'])
    write_json(folder/'agent_advice.json',advice)
    write_json(folder/'refined_strategy.json',dict(rules=RULES,candidates=bundle['candidates'],
        settlement=dict(theta_minus=.30,theta_plus=1.08,gamma_minus=.20,gamma_plus=.55,kappa=[1.5,1.2,1.1,.9]),
        bounds='Two equal-volume segments; total quantity <= 1.2 times raw load forecast; cap price 2000',
        risk='Expected original settlement cost under joint outcomes; no added CVaR or duplicate penalty'))
    (folder/'mathematical_model.txt').write_text(
        '与既有有归因离线版本使用同一交易模型。两段等量申报，报价2000，总申报量不超过原始负荷预测的1.2倍。\n'
        '每个联合情景同时给出负荷、中长期价、日前价；收益与四项真实考核均用同一情景计算，最小化等权平均结算成本。\n'
        '保持0.30、1.08、0.20、0.55触发比例和1.5、1.2、1.1、0.9考核系数。\n'
        '校准使用实际负荷与预测负荷之比，以及实际价格减预测价格。逐小时均值按历史日数除以历史日数加7的权重收缩，剩余权重给合并均值。\n'
        '变量关注范围只由一般预测误差统计确定，不使用归因模块。\n')
    candidate_dir=folder/'candidates';candidate_dir.mkdir(exist_ok=True)
    for spec in bundle['candidates']:
        (candidate_dir/f"{spec['name']}.py").write_text(policy_source_without(spec))
    acceptance=bundle['acceptance'];write_json(folder/'economic_acceptance.json',acceptance)
    pd.DataFrame(acceptance['daily_validation']).to_csv(folder/'validation_daily.csv',index=False)
    (folder/'accepted_strategy.py').write_text(policy_source_without(acceptance['selected_spec']))
    write_json(folder/'accepted.json',dict(selected_spec=acceptance['selected_spec'],
        accepted_new_policy=acceptance['accepted_new_policy'],information_end=str(hd[-1]),
        backend='offline_fixed_controller',received_attribution_information=False,external_api_calls=0))


def one_scene(task):
    run,out,sid=task;run,out=Path(run),Path(out)
    truth=_workspace.mapped_call(np.load, [0], run/'truth.npz');actual,dates=truth['actual'][:28],truth['dates'][:28]
    forecast=_workspace.mapped_call(np.load, [0], run/f'scenarios/formal/formal_{sid:03d}.npz')['forecast'][:28]
    root=out/f'without_attribution/formal/{sid:03d}';root.mkdir(parents=True,exist_ok=True)
    rows=[];status=[];max_error=0.
    for start in (7,14,21):
        hf,ha,hd=forecast[start-7:start],actual[start-7:start],dates[start-7:start]
        # This function receives only this branch's raw, observed history.
        bundle=build_week_without(hf,ha,hd)
        if rows:
            history=rows[-7:]
        else:
            history=[]
            for day in range(7):
                decision=solve_policy(FIXED,forecast[day],forecast[:day],actual[:day])
                history.append(dict(date=str(dates[day]),method='fixed_warmup',**settle(decision,actual[day])))
        folder=root/f'week_{start:03d}';archive_week(folder,bundle,hf,ha,hd,history)
        selected=bundle['acceptance']['selected_spec'];decisions=[];week_rows=[]
        for day in range(start,start+7):
            result=solve_policy(selected,forecast[day],forecast[day-7:day],actual[day-7:day])
            p=parameters(forecast[day],forecast[day-7:day],actual[day-7:day]);validate_decision(result,p)
            outcome=settle(result,actual[day])
            independent=float(independent_profit(result['Q_bid'][None],result['Q_bid_segment'][None],
                                                  result['P_bid'][None],actual[day:day+1])[0])
            error=abs(outcome['profit']-independent);assert error<1e-4;max_error=max(max_error,error)
            record=dict(scenario_id=sid,date=str(dates[day]),method='without_attribution',week=start//7,
                update_information_end=str(dates[start-1]),daily_history_end=str(dates[day-1]),
                policy=selected['name'],**outcome)
            rows.append(record);week_rows.append(record)
            decisions.append(dict(date=str(dates[day]),Q_bid=result['Q_bid'],Q_bid_segment=result['Q_bid_segment'],P_bid=result['P_bid']))
        pd.DataFrame(week_rows).to_csv(folder/'realized_daily.csv',index=False)
        write_json(folder/'decisions.json',decisions)
        status.append(dict(scenario_id=sid,week=start//7,selected_spec=selected,
            priority_variables=bundle['error_priority_variables'],candidate_count=len(bundle['candidates']),
            accepted_new_policy=bundle['acceptance']['accepted_new_policy']))
    pd.DataFrame(rows).to_csv(root/'realized_daily.csv',index=False)
    write_json(root/'completed.json',dict(scenario_id=sid,weeks=status,scored_days=21,
        maximum_independent_settlement_difference_cny=max_error,external_api_calls=0))
    return dict(scenario_id=sid,weeks=status,maximum_difference_cny=max_error)


def statistics(values):
    values=np.asarray(values,dtype=float);n=len(values)
    assert n==50 and np.isfinite(values).all()
    mean=float(values.mean());sd=float(values.std(ddof=1));se=sd/np.sqrt(n)
    margin=float(t.ppf(.975,n-1)*se)
    p=float(2*t.sf(abs(mean/se),n-1)) if se>0 else (1. if abs(mean)<1e-9 else 0.)
    return dict(n=n,mean_profit=mean,ci95_low=mean-margin,ci95_high=mean+margin,
        sample_sd=sd,standard_error=se,paired_two_sided_p_value=p)


def candidate_role(spec):
    name=spec['name']
    if name=='joint_saa':return 'raw_joint'
    if name=='pooled_joint_saa':return 'pooled_joint'
    if name in ('attribution_joint_saa','error_priority_joint_saa'):return 'focused_joint'
    if name in ('attribution_point','error_priority_point'):return 'focused_point'
    if name=='fixed':return 'fixed'
    raise ValueError(name)


def fairness_comparison(reference,out,count=50):
    reference,out=Path(reference),Path(out);rows=[]
    for sid in range(1,count+1):
        for start in (7,14,21):
            with_dir=reference/f'formal/{sid:03d}/week_{start:03d}'
            no_dir=out/f'without_attribution/formal/{sid:03d}/week_{start:03d}'
            left=json.loads((with_dir/'economic_acceptance.json').read_text())
            right=json.loads((no_dir/'economic_acceptance.json').read_text())
            for key in ('proposal_end','validation_start','information_end','selection'):
                assert left[key]==right[key],key
            wl=[x['spec'] for x in left['candidates']];nl=[x['spec'] for x in right['candidates']]
            # The first two candidates are fully identical, including parameters.
            assert wl[:2]==nl[:2]
            roles_with=[candidate_role(s) for s in wl];roles_without=[candidate_role(s) for s in nl]
            lf=json.loads((with_dir/'agent_advice.json').read_text())['priority_variables']
            rf=json.loads((no_dir/'agent_advice.json').read_text())['priority_variables']
            chosen_with=left['selected_spec'];chosen_without=right['selected_spec']
            same_policy=(chosen_with['family']==chosen_without['family'] and chosen_with['columns']==chosen_without['columns'])
            a=json.loads((with_dir/'decisions.json').read_text());b=json.loads((no_dir/'decisions.json').read_text())
            qa=np.array([x['Q_bid'] for x in a]);qb=np.array([x['Q_bid'] for x in b])
            changed=abs(qa-qb)>1e-6
            rows.append(dict(scenario_id=sid,week=start//7,information_end=left['information_end'],
                with_focus=lf,without_focus=rf,same_focus=lf==rf,
                with_candidate_count=len(wl),without_candidate_count=len(nl),
                same_template_order=roles_with==roles_without,
                with_selected=chosen_with,without_selected=chosen_without,same_selected_policy=same_policy,
                changed_quantity_hours=int(changed.sum()),changed_decision_days=int(changed.any(axis=1).sum()),
                with_accepted=left['accepted_new_policy'],without_accepted=right['accepted_new_policy']))
    write_json(out/'weekly_information_comparison.json',rows)
    return dict(weekly_pairs=len(rows),same_candidate_count_pairs=sum(r['with_candidate_count']==r['without_candidate_count'] for r in rows),
        same_candidate_template_order_pairs=sum(r['same_template_order'] for r in rows),
        same_focus_pairs=sum(r['same_focus'] for r in rows),same_selected_policy_pairs=sum(r['same_selected_policy'] for r in rows),
        different_selected_policy_pairs=sum(not r['same_selected_policy'] for r in rows),
        changed_quantity_hours=sum(r['changed_quantity_hours'] for r in rows),
        changed_decision_days=sum(r['changed_decision_days'] for r in rows),
        with_total_candidates=sum(r['with_candidate_count'] for r in rows),
        without_total_candidates=sum(r['without_candidate_count'] for r in rows),
        with_accepted_updates=sum(r['with_accepted'] for r in rows),without_accepted_updates=sum(r['without_accepted'] for r in rows))


def summarize(run,reference,out,count=50):
    run,reference,out=Path(run),Path(reference),Path(out)
    # This is the first point at which the completed no-attribution experiment
    # reads the other branch's outputs. They never enter proposal or acceptance.
    saved=_workspace.mapped_call(pd.read_csv, [0], reference/'comparison_daily.csv')
    baseline=saved[saved.method.isin(['corrected_attribution','fixed','rolling_stochastic'])].copy()
    baseline['method']=baseline.method.replace({'corrected_attribution':'with_attribution'})
    added=pd.concat([_workspace.mapped_call(pd.read_csv, [0], out/f'without_attribution/formal/{sid:03d}/realized_daily.csv') for sid in range(1,count+1)],ignore_index=True)
    daily=pd.concat([baseline,added],ignore_index=True)
    assert len(daily)==count*21*4
    assert not daily.duplicated(['scenario_id','method','date']).any()
    daily.to_csv(out/'comparison_daily.csv',index=False)
    all_dates=sorted(daily.date.unique());assert len(all_dates)==21
    summaries=[];pairs=[];totals_rows=[]
    scopes=[('three_weeks',all_dates)]+[(f'week_{i+1}',all_dates[i*7:(i+1)*7]) for i in range(3)]
    total_primary=None
    for scope,dates in scopes:
        frame=daily[daily.date.isin(dates)]
        totals=frame.groupby(['scenario_id','method']).profit.agg(['sum','count'])
        assert (totals['count']==len(dates)).all()
        wide=totals['sum'].unstack().reindex(columns=METHODS)
        assert wide.shape==(50,4) and wide.notna().all().all()
        for method in METHODS:
            stats=statistics(wide[method]);stats.pop('paired_two_sided_p_value')
            summaries.append(dict(scope=scope,method=method,days=len(dates),**stats))
        for left,right in COMPARISONS:
            difference=wide[left]-wide[right]
            pairs.append(dict(scope=scope,left=left,right=right,comparison=f'{left}_minus_{right}',
                **statistics(difference),positive_scenarios=int((difference>.01).sum()),
                negative_scenarios=int((difference<-.01).sum()),tied_scenarios=int((difference.abs()<=.01).sum())))
            if scope=='three_weeks' and left=='with_attribution' and right=='without_attribution':
                total_primary=difference.to_numpy()
        for sid,row in wide.iterrows():totals_rows.append(dict(scope=scope,scenario_id=int(sid),**row.to_dict()))
    # Secondary paired intervals remain unadjusted 95% intervals as requested.
    # Holm p-values are provided for the four adaptive-versus-baseline tests.
    secondary=[p for p in pairs if p['scope']=='three_weeks' and p['right'] in ('fixed','rolling_stochastic')]
    previous=0.
    for rank,row in enumerate(sorted(secondary,key=lambda x:x['paired_two_sided_p_value'])):
        adjusted=max(previous,min(1.,(4-rank)*row['paired_two_sided_p_value']))
        row['holm_adjusted_p_four_secondary']=adjusted;previous=adjusted
    rng=np.random.default_rng(20261122)
    bootstrap=total_primary[rng.integers(0,50,size=(20000,50))].mean(axis=1)
    primary=next(p for p in pairs if p['scope']=='three_weeks' and p['right']=='without_attribution')
    primary['paired_bootstrap_ci95_low']=float(np.quantile(bootstrap,.025))
    primary['paired_bootstrap_ci95_high']=float(np.quantile(bootstrap,.975))
    primary['bootstrap_resamples']=20000;primary['bootstrap_seed']=20261122
    fairness=fairness_comparison(reference,out,count)
    statuses=[json.loads((out/f'without_attribution/formal/{sid:03d}/completed.json').read_text()) for sid in range(1,count+1)]
    selections=[]
    for week in range(1,4):
        w=[x for r in statuses for x in r['weeks'] if x['week']==week]
        selections.append(dict(week=week,accepted=sum(x['accepted_new_policy'] for x in w),total=len(w),
            policies=dict(Counter(x['selected_spec']['name'] for x in w)),
            priorities=dict(Counter(','.join(x['priority_variables']) for x in w))))
    audit=dict(external_api_calls=0,attribution_branch_rerun=False,reference_results_modified=False,
        scenarios=50,days=21,window_days=7,weekly_updates=150,
        complete_trajectories={m:50 for m in METHODS},
        maximum_no_attribution_settlement_difference_cny=max(x['maximum_independent_settlement_difference_cny'] for x in statuses),
        interval='Student t 95% interval for the mean of paired 21-day scenario profit differences; observations are scenarios, not hours or days',
        primary_test='with minus without attribution, three-week cumulative profit, two-sided paired t test at alpha .05',
        primary_estimated_mean_positive=primary['mean_profit']>0,
        primary_positive_difference_supported_by_t_ci=primary['ci95_low']>0,
        primary_negative_difference_supported_by_t_ci=primary['ci95_high']<0,
        scope='Marginal effect of monetary-attribution-driven variable prioritization versus normalized forecast-error prioritization in the fixed proposal-based revision controller',
        limitation='Existing attribution results and scenario paths are reused after diagnosis; this is not a fresh independent confirmatory benchmark or a test of unrestricted LLM strategy generation',
        profit_definition='Negative original independent settlement cost, excluding fixed retail revenue',currency='CNY')
    payload=dict(summary=summaries,paired_comparisons=pairs,primary_comparison=primary,scenarios=totals_rows,
        without_attribution_selections=selections,fairness=fairness,audit=audit,rules=RULES,
        proposal_protocol=PROPOSAL_PROTOCOL,t_critical_95_df49=float(t.ppf(.975,49)))
    pd.DataFrame(summaries).to_csv(out/'four_method_profit_summary.csv',index=False)
    pd.DataFrame(pairs).to_csv(out/'paired_profit_comparisons.csv',index=False)
    pd.DataFrame(totals_rows).to_csv(out/'four_method_profit_by_scenario.csv',index=False)
    write_json(out/'result_payload.json',payload)
    print(json.dumps({k:payload[k] for k in ('primary_comparison','fairness','audit')},ensure_ascii=False,indent=2))
    return payload


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--run',type=Path,default=DEFAULT_RUN)
    parser.add_argument('--reference',type=Path);parser.add_argument('--out',type=Path)
    parser.add_argument('--workers',type=int,default=4);parser.add_argument('--summarize-only',action='store_true')
    args=parser.parse_args();reference=args.reference or args.run/'offline_revision_v1'
    out=args.out or args.run/'offline_attribution_ablation_v1'
    if args.summarize_only:summarize(args.run,reference,out);return
    prior=json.loads((reference/'protocol.json').read_text());assert prior['rules']==RULES
    # Exact text comparison, not a new attribution run, verifies the shared
    # decision and acceptance engine has not changed since the reference run.
    assert (reference/'source_snapshot/economic_revision.py').read_text()==_workspace.original_source_path(HERE/'economic_revision.py').read_text()
    out.mkdir(parents=True,exist_ok=True)
    protocol=dict(created_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(),
        rules=RULES,no_attribution_proposal=PROPOSAL_PROTOCOL,reference=str(reference),
        scenarios=50,weeks=3,evaluation_start='2024-07-14',evaluation_end='2024-08-03',
        attribution_branch='reuse saved revised results; do not rerun',
        primary_comparison='paired mean three-week profit, with minus without attribution',
        primary_alpha=.05,paired_bootstrap=dict(seed=20261122,resamples=20000),external_api_calls=0)
    manifest=out/'protocol.json'
    if manifest.exists():
        old=json.loads(manifest.read_text());assert old['rules']==RULES and old['no_attribution_proposal']==PROPOSAL_PROTOCOL
    else:write_json(manifest,protocol)
    snapshot=out/'source_snapshot';snapshot.mkdir(exist_ok=True)
    for name in ('economic_revision.py','without_attribution_revision.py','run_attribution_ablation.py','trading.py','summarize_all.py'):
        target=snapshot/name;code=(HERE/name).read_text()
        if target.exists():assert target.read_text()==code,'Use a new output directory for changed experiment code'
        else:target.write_text(code)
    tasks=[(str(args.run),str(out),sid) for sid in range(1,51)
           if not (out/f'without_attribution/formal/{sid:03d}/completed.json').exists()]
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        futures=[pool.submit(one_scene,task) for task in tasks]
        for future in as_completed(futures):
            result=future.result();print(json.dumps(dict(event='without_attribution_completed',**result),ensure_ascii=False),flush=True)
    summarize(args.run,reference,out)


if __name__=='__main__':main()
