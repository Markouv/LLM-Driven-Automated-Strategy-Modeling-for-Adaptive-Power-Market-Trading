"""Three-week, 50-path offline economic revision. Never invokes an API.

Original results are read-only. New policies, intermediate stages and frozen
first-week controls are written under a separate experiment directory.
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

from economic_revision import (RULES, FIXED, VARIABLES, COSTS, build_week,
                               cost_components, solve_policy)
from scenarios import DEFAULT_RUN
from summarize_all import independent_profit
from trading import load_strategy, parameters, validate_decision, settle, dispose

HERE = Path(__file__).resolve().parent
REVISION = "corrected_attribution"


def jsonable(value):
    if isinstance(value, np.ndarray): return value.tolist()
    if isinstance(value, np.generic): return value.item()
    if isinstance(value, dict): return {k:jsonable(v) for k,v in value.items()}
    if isinstance(value, (list, tuple)): return [jsonable(v) for v in value]
    return value


def write_json(path, value):
    Path(path).write_text(json.dumps(jsonable(value), ensure_ascii=False, indent=2))


def policy_source(spec):
    core = (HERE / "economic_revision.py").read_text()
    return core + '\n\nDEPLOYED_SPEC = ' + repr(spec) + '''

def solve_strategy(params):
    current = np.column_stack([params['forecast_load'], params['lt_price'], params['da_price']])
    hf = np.asarray(params.get('history_forecast', np.zeros((0,24,3))))
    ha = np.asarray(params.get('history_actual', np.zeros((0,24,3))))
    return solve_policy(DEPLOYED_SPEC, current, hf, ha, params['bid_quantity_upper_bound'])
'''


def archive_week(folder, bundle, forecast, actual, dates, observed_history):
    folder.mkdir(parents=True, exist_ok=True)
    _workspace.mapped_call(np.savez_compressed, [0], folder / "historical_inputs.npz", forecast=forecast, actual=actual, dates=dates)
    write_json(folder / "proposal_attribution.json", bundle["proposal_attribution"])
    write_json(folder / "attribution_report.json", bundle["historical_attribution"])
    write_json(folder / "historical_trading_feedback.json", observed_history)
    focus = bundle["attribution_focus"]
    advice = dict(author="Codex Agent", inference_backend="agent_authored_bounded_policy_family",
        per_case_generation="Computed evidence and deterministic rendering of the shared Agent-authored design; not a new LLM response",
        external_api_calls=0, proposal_information_end=str(dates[2]),
        monetary_contributions_cny=bundle["proposal_attribution"]["monetary_contributions_cny"],
        priority_variables=focus,
        rationale="在固定物理模型下按货币损失贡献确定优先变量；覆盖正贡献的80%。不按原始MAE或对偶变化直接增加惩罚。",
        risk_revision="按联合历史误差块统一计算价差收益及四项真实考核。校准模型收缩逐小时均值，不增加独立保守分位数或额外CVaR罚项。",
        acceptance="前3天确定候选结构，后4天逐日验证。累计利润高于固定且至少3天不低于固定才可部署；否则使用固定策略。",
        candidates=bundle["candidates"])
    write_json(folder / "agent_advice.json", advice)
    write_json(folder / "refined_strategy.json", dict(rules=RULES, candidates=bundle["candidates"],
        quantity_cap="1.2 times the raw current load forecast", price_bounds=[0,2000],
        used_price=2000, equal_quantity_segments=2,
        settlement=dict(theta_minus=.30, theta_plus=1.08, gamma_minus=.20, gamma_plus=.55,
                        kappa=[1.5,1.2,1.1,.9]),
        intended_objective="maximize expected original independently settled trading profit"))
    (folder / "mathematical_model.txt").write_text(
        "每个小时只有一个共同总申报量，两段等量、报价2000，且不超过当期原始负荷预测的1.2倍。\n"
        "每个联合情景同时给出负荷、中长期价、日前价。价差收益、缺额、超额、负曲线偏差、正曲线偏差均用该情景计算。\n"
        "各情景真实结算成本等权平均后最小化。保留0.30、1.08、0.20、0.55四个触发比例和1.5、1.2、1.1、0.9四个系数。\n"
        "没有额外正偏差惩罚或额外CVaR权重。候选的区别仅为采用的预测校准、变量集合及点预测/联合情景表达。\n"
        "校准采用实际负荷与预测负荷之比、实际价格减预测价格；逐小时校准均值向所有小时的合并均值收缩。\n"
        "逐小时均值权重为历史日数除以历史日数加7，剩余权重给合并均值；保留中心化后的联合每日残差块。\n")
    candidate_dir = folder / "candidates"; candidate_dir.mkdir(exist_ok=True)
    for spec in bundle["candidates"]:
        (candidate_dir / (spec["name"] + ".py")).write_text(policy_source(spec))
    acceptance = bundle["acceptance"]
    write_json(folder / "economic_acceptance.json", acceptance)
    pd.DataFrame(acceptance["daily_validation"]).to_csv(folder / "validation_daily.csv", index=False)
    (folder / "accepted_strategy.py").write_text(policy_source(acceptance["selected_spec"]))
    write_json(folder / "accepted.json", dict(accepted_new_policy=acceptance["accepted_new_policy"],
        selected_spec=acceptance["selected_spec"], information_end=str(dates[-1]),
        backend="offline_agent_authored_rules", economic_validation=True, api_calls=0))


def one_scene(task):
    run, out, sid, weeks = task; run, out = Path(run), Path(out)
    end = 7 + 7 * weeks
    truth = _workspace.mapped_call(np.load, [0], run / "truth.npz"); actual, dates = truth["actual"][:end], truth["dates"][:end]
    forecast = _workspace.mapped_call(np.load, [0], run / f"scenarios/formal/formal_{sid:03d}.npz")["forecast"][:end]
    folder = out / f"formal/{sid:03d}"; folder.mkdir(parents=True, exist_ok=True)
    rows, weekly_status, max_error = [], [], 0.
    # Weekly choices are completed and archived before trading each next week.
    corrected_rows = []
    for start in range(7, end, 7):
        hf, ha, hd = forecast[start-7:start], actual[start-7:start], dates[start-7:start]
        bundle = build_week(hf, ha, hd)
        week = folder / f"week_{start:03d}"
        observed = corrected_rows[-7:] if corrected_rows else bundle["historical_attribution"]["daily"]
        archive_week(week, bundle, hf, ha, hd, observed)
        spec = bundle["acceptance"]["selected_spec"]
        decisions, week_rows = [], []
        for day in range(start, start+7):
            result = solve_policy(spec, forecast[day], forecast[day-7:day], actual[day-7:day])
            p = parameters(forecast[day], forecast[day-7:day], actual[day-7:day])
            validate_decision(result, p)
            # The archived original settlement remains the authoritative scorer.
            outcome = settle(result, actual[day])
            comp = cost_components(result["Q_bid"], actual[day]).sum(axis=0)
            error = abs(outcome["profit"] + comp.sum()); max_error = max(max_error, float(error))
            assert error < 1e-4
            record = dict(scenario_id=sid, date=str(dates[day]), method=REVISION,
                week=start//7, update_information_end=str(dates[start-1]),
                daily_history_end=str(dates[day-1]), policy=spec["name"], **outcome)
            corrected_rows.append(record); week_rows.append(record)
            decisions.append(dict(date=str(dates[day]), Q_bid=result["Q_bid"],
                Q_bid_segment=result["Q_bid_segment"], P_bid=result["P_bid"]))
        pd.DataFrame(week_rows).to_csv(week / "realized_daily.csv", index=False)
        write_json(week / "decisions.json", decisions)
        weekly_status.append(dict(scenario_id=sid, week=start//7, selected_spec=spec,
            attribution_focus=bundle["attribution_focus"],
            accepted_new_policy=bundle["acceptance"]["accepted_new_policy"]))
    rows.extend(corrected_rows)
    # Baselines are copied into the comparison only after the new selections.
    baseline = _workspace.mapped_call(pd.read_csv, [0], run / f"results/formal/baselines_{sid:03d}.csv")
    bids = _workspace.mapped_call(np.load, [0], run / f"results/formal/baseline_bids_{sid:03d}.npz")
    for method in ("fixed", "rolling_stochastic"):
        frame = baseline.loc[(baseline.method == method) & baseline.date.isin(dates[7:])].sort_values("date")
        assert frame.date.tolist() == dates[7:].tolist()
        q = bids[method][:end-7]
        seg = np.repeat((q/2)[:,:,None],2,axis=2)
        profits = independent_profit(q, seg, np.full(seg.shape,2000.), actual[7:])
        error = float(np.max(abs(profits-frame.profit.to_numpy()))); max_error=max(max_error,error)
        assert error < 1e-4
        rows.extend(frame.to_dict(orient="records"))
    replay_checks = []
    for branch in ("with_attribution", "without_attribution"):
        old_week = run / f"adaptive/formal/{sid:03d}/{branch}/week_007"
        solver = load_strategy((old_week / "accepted_strategy.py").read_text())
        recorded = _workspace.mapped_call(pd.read_csv, [0], old_week / "realized_daily.csv")
        target = folder / ("frozen_" + branch); target.mkdir(exist_ok=True)
        frozen_rows, decisions = [], []
        for day in range(7,end):
            p = parameters(forecast[day], forecast[day-7:day], actual[day-7:day])
            result = solver(p)
            try:
                validate_decision(result,p); outcome=settle(result,actual[day])
                if day < 14:
                    error=abs(outcome["profit"]-float(recorded.profit.iloc[day-7]))
                    max_error=max(max_error,error); assert error<1e-4,(sid,branch,day,error)
                frozen_rows.append(dict(scenario_id=sid,date=str(dates[day]),
                    method="frozen_"+branch,week=(day-7)//7+1,**outcome))
                decisions.append(dict(date=str(dates[day]),Q_bid=result["Q_bid"],
                    Q_bid_segment=result["Q_bid_segment"],P_bid=result["P_bid"]))
            finally:dispose(result)
        pd.DataFrame(frozen_rows).to_csv(target/"realized_daily.csv",index=False)
        write_json(target/"decisions.json",decisions);rows.extend(frozen_rows)
        for start in range(7,end,7):
            path=run/f"adaptive/formal/{sid:03d}/{branch}/week_{start:03d}/realized_daily.csv"
            if path.exists():
                saved=_workspace.mapped_call(pd.read_csv, [0], path)
                if len(saved)==7:
                    saved["method"]="original_"+branch;saved["week"]=start//7
                    rows.extend(saved.to_dict(orient="records"))
        replay_checks.append(dict(branch=branch,first_week_days_reproduced=7,frozen_extension_days=end-14))
    pd.DataFrame(rows).to_csv(folder/"comparison_daily.csv",index=False)
    write_json(folder/"completed.json",dict(scenario_id=sid,weeks=weekly_status,
        maximum_settlement_or_replay_difference_cny=max_error,replay_checks=replay_checks,
        external_api_calls=0))
    return dict(scenario_id=sid,weeks=weekly_status,maximum_difference_cny=max_error)


def interval(values):
    x=np.asarray(values,dtype=float);n=len(x)
    mean=float(x.mean());sd=float(x.std(ddof=1));se=sd/np.sqrt(n)
    half=float(t.ppf(.975,n-1)*se)
    return dict(n=n,mean_profit=mean,ci95_low=mean-half,ci95_high=mean+half,
        sample_sd=sd,standard_error=se)


def summarize(out,count,weeks):
    out=Path(out)
    daily=pd.concat([_workspace.mapped_call(pd.read_csv, [0], out/f"formal/{sid:03d}/comparison_daily.csv") for sid in range(1,count+1)],ignore_index=True)
    daily.to_csv(out/"comparison_daily.csv",index=False)
    statuses=[json.loads((out/f"formal/{sid:03d}/completed.json").read_text()) for sid in range(1,count+1)]
    summaries,pairs,scenario_rows=[],[],[]
    for scope,start,length in (("first_week",0,7),("three_weeks",0,7*weeks)):
        dates=sorted(daily.date.unique())[start:start+length]
        frame=daily[daily.date.isin(dates)]
        totals=frame.groupby(["scenario_id","method"]).profit.agg(["sum","count"])
        complete=totals[totals["count"]==length]["sum"].unstack()
        valid=[c for c in complete if complete[c].notna().sum()==count]
        for method in valid:
            summaries.append(dict(scope=scope,method=method,days=length,**interval(complete[method])))
        for sid,row in complete.iterrows():
            scenario_rows.append(dict(scope=scope,scenario_id=int(sid),**{k:float(v) for k,v in row.items() if pd.notna(v)}))
        for comparator in valid:
            if comparator==REVISION:continue
            delta=complete[REVISION]-complete[comparator]
            pairs.append(dict(scope=scope,comparator=comparator,**interval(delta),
                positive_scenarios=int((delta>.01).sum()),negative_scenarios=int((delta<-.01).sum()),
                tied_scenarios=int((abs(delta)<=.01).sum())))
    # Preserve the exact available paired sample in original later weeks.
    partial=[]
    for week in range(2,weeks+1):
        dates=sorted(daily.date.unique())[(week-1)*7:week*7]
        g=daily[daily.date.isin(dates)].groupby(["scenario_id","method"]).profit.agg(["sum","count"])
        table=g[g["count"]==7]["sum"].unstack()
        for branch in ("original_with_attribution","original_without_attribution"):
            if branch in table:
                paired=table[[REVISION,branch]].dropna()
                if len(paired)>1:
                    diff=paired[REVISION]-paired[branch]
                    partial.append(dict(week=week,comparator=branch,scenario_ids=paired.index.tolist(),
                        corrected_mean=float(paired[REVISION].mean()),original_mean=float(paired[branch].mean()),
                        **interval(diff)))
    selections=[]
    for week in range(1,weeks+1):
        choices=[w for s in statuses for w in s["weeks"] if w["week"]==week]
        selections.append(dict(week=week,total=len(choices),accepted=sum(x["accepted_new_policy"] for x in choices),
            selected_policy_counts=dict(Counter(x["selected_spec"]["name"] for x in choices))))
    complete_counts={m:int((daily[daily.method==m].groupby("scenario_id").size()==7*weeks).sum()) for m in daily.method.unique()}
    audit=dict(external_api_calls=0,weeks=weeks,scored_days=7*weeks,scenarios=count,
        original_results_modified=False,complete_three_week_trajectories=complete_counts,
        maximum_settlement_or_replay_difference_cny=max(s["maximum_settlement_or_replay_difference_cny"] for s in statuses),
        protocol="Agent-authored bounded candidate family, first-three-day proposals, last-four-day prequential economic acceptance, weekly deployment, seven-day rolling calibration",
        frozen_control_definition="Only the originally accepted first-week code is reused for all three weeks, with its original daily rolling history inputs. This is not the unfinished original weekly-adaptation experiment.",
        interpretation="Post-diagnosis offline revision on the existing scenarios; descriptive paired intervals conditional on these forecast paths, not a fresh confirmatory benchmark",
        reference_attribution_model="Original fixed-price physical trading model; forecast contributions are distinguished from observed revised-policy trading outcomes",
        interval_definition="Student t 95% interval for mean cumulative profit across paired scenario trajectories; not percentiles of individual scenario profit",
        profit_unit="CNY",profit_definition="Negative original settlement cost, excluding fixed retail sales revenue")
    payload=dict(summary=summaries,paired_comparisons=pairs,partial_original_comparisons=partial,
        scenarios=scenario_rows,selections=selections,audit=audit,rules=RULES)
    pd.DataFrame(summaries).to_csv(out/"profit_summary.csv",index=False)
    pd.DataFrame(pairs).to_csv(out/"paired_profit_comparisons.csv",index=False)
    pd.DataFrame(scenario_rows).to_csv(out/"profit_by_scenario.csv",index=False)
    pd.DataFrame(partial).to_csv(out/"partial_original_comparisons.csv",index=False)
    write_json(out/"result_payload.json",payload)
    print(json.dumps(dict(summary=summaries,paired_comparisons=pairs,selections=selections,audit=audit),ensure_ascii=False,indent=2))
    return payload


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--run",type=Path,default=DEFAULT_RUN)
    parser.add_argument("--out",type=Path);parser.add_argument("--weeks",type=int,default=3)
    parser.add_argument("--count",type=int,default=50);parser.add_argument("--workers",type=int,default=4)
    parser.add_argument("--summarize-only",action="store_true");args=parser.parse_args()
    out=args.out or args.run/"offline_revision_v1"
    if args.summarize_only:
        summarize(out,args.count,args.weeks);return
    out.mkdir(parents=True,exist_ok=True)
    protocol=dict(created_at=datetime.now(ZoneInfo("Asia/Hong_Kong")).isoformat(),rules=RULES,
        scenarios=args.count,weeks=args.weeks,backend="offline_agent_authored_policy_family",external_api_calls=0,
        comparison="Completed original results plus explicitly labelled first-week-code frozen controls",
        candidate_family=["raw joint SAA","pooled calibrated joint SAA","attribution-selected calibrated joint SAA","attribution-selected calibrated point"],
        selection_parameters_tuned_on_evaluation_profit=False)
    manifest=out/"protocol.json"
    if manifest.exists():
        prior=json.loads(manifest.read_text())
        assert prior["rules"]==RULES and prior["weeks"]==args.weeks and prior["scenarios"]==args.count
    else:write_json(manifest,protocol)
    snapshot=out/"source_snapshot";snapshot.mkdir(exist_ok=True)
    for name in ("economic_revision.py","run_offline_revision.py"):
        target=snapshot/name;source=(HERE/name).read_text()
        if target.exists():assert target.read_text()==source,"Use a new output directory for a changed implementation"
        else:target.write_text(source)
    tasks=[(str(args.run),str(out),sid,args.weeks) for sid in range(1,args.count+1)
           if not (out/f"formal/{sid:03d}/completed.json").exists()]
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        futures=[pool.submit(one_scene,task) for task in tasks]
        for future in as_completed(futures):
            result=future.result()
            print(json.dumps(dict(event="offline_scene_completed",**result),ensure_ascii=False),flush=True)
    summarize(out,args.count,args.weeks)


if __name__=="__main__":main()
