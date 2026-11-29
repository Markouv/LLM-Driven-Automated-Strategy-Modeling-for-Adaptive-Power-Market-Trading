"""Offline post-hoc diagnosis; never calls an LLM or edits formal strategies.

Counterfactual replays explain observed mechanisms. They are not newly validated
formal strategies and must not replace the original 50-scenario observations.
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

import ast
from itertools import combinations
import json
from math import factorial
Path = _workspace.WorkspacePath

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

from scenarios import DEFAULT_RUN
from summarize_all import independent_profit
from trading import parameters,load_strategy,validate_decision,settle,dispose

RUN=DEFAULT_RUN
OUT=RUN/'diagnostics/first_week'
ACTUAL=_workspace.mapped_call(np.load, [0], RUN/'truth.npz')['actual']
DATES=_workspace.mapped_call(np.load, [0], RUN/'truth.npz')['dates']


def capped_policy_profit(inputs,actual,upper):
    spread=inputs[:,:,1]-inputs[:,:,2]
    assert (spread!=0).all(), 'Need the original solver tie convention at exactly zero spread'
    q=np.minimum(np.where(spread>0,.30,1.08)*inputs[:,:,0],upper)
    seg=np.repeat((q/2)[:,:,None],2,axis=2)
    return independent_profit(q,seg,np.full(seg.shape,2000.),actual)


def historical_monetary_attribution():
    rows=[]
    for sid in range(1,51):
        forecast=_workspace.mapped_call(np.load, [0], RUN/f'scenarios/formal/formal_{sid:03d}.npz')['forecast'][:7]
        upper=1.2*forecast[:,:,0]
        values={}
        for count in range(4):
            for subset in combinations(range(3),count):
                inputs=forecast.copy()
                for j in subset:inputs[:,:,j]=ACTUAL[:7,:,j]
                values[frozenset(subset)]=capped_policy_profit(inputs,ACTUAL[:7],upper)
        path=RUN/f'adaptive/formal/{sid:03d}/with_attribution/week_007'
        history=json.loads((path/'historical_feedback.json').read_text())
        reported=_workspace.mapped_call(pd.read_csv, [0], path/'attribution_summary.csv')
        saved=np.array([d['profit'] for d in history['realized_daily_performance']])
        assert np.max(abs(saved-values[frozenset()]))<1e-4
        contributions=[]
        for j in range(3):
            contribution=np.zeros(7)
            others=[k for k in range(3) if k!=j]
            for count in range(3):
                for subset in combinations(others,count):
                    s=frozenset(subset)
                    weight=factorial(count)*factorial(2-count)/factorial(3)
                    contribution+=weight*(values[s|{j}]-values[s])
            contributions.append(contribution)
        regret=values[frozenset(range(3))]-values[frozenset()]
        assert regret.min()>-1e-4
        assert np.max(abs(sum(contributions)-regret))<1e-4
        sign_flips=((forecast[:,:,1]>forecast[:,:,2])!=(ACTUAL[:7,:,1]>ACTUAL[:7,:,2])).sum(axis=1)
        for day in range(7):
            rows.append(dict(scenario_id=sid,date=str(DATES[day]),reported_objective_difference=float(reported.objective_diff.iloc[day]),
                realized_profit=float(saved[day]),same_model_oracle_profit=float(values[frozenset(range(3))][day]),
                actual_decision_regret=float(regret[day]),load_error_contribution=float(contributions[0][day]),
                lt_error_contribution=float(contributions[1][day]),da_error_contribution=float(contributions[2][day]),
                spread_sign_error_hours=int(sign_flips[day])))
    frame=pd.DataFrame(rows);frame.to_csv(OUT/'historical_monetary_attribution.csv',index=False)
    summary=dict(mean_daily_reported_absolute_objective_difference=float(frame.reported_objective_difference.abs().mean()),
        mean_daily_decision_regret=float(frame.actual_decision_regret.mean()),
        negative_reported_objective_differences=int((frame.reported_objective_difference<0).sum()),
        total_days=len(frame),economic_contributions=frame[['load_error_contribution','lt_error_contribution','da_error_contribution']].sum().to_dict(),
        rank_correlation_absolute_objective_gap_vs_decision_regret=float(spearmanr(frame.reported_objective_difference.abs(),frame.actual_decision_regret).statistic),
        no_sign_error_days=int((frame.spread_sign_error_hours==0).sum()),
        no_sign_error_mean_absolute_objective_difference=float(frame.loc[frame.spread_sign_error_hours==0,'reported_objective_difference'].abs().mean()))
    return summary


def exact_replace(code,old,new):
    assert code.count(old)==1,(old,code.count(old))
    return code.replace(old,new)


def replace_objective(code,expression):
    class Edit(ast.NodeTransformer):
        def visit_Call(self,node):
            self.generic_visit(node)
            if isinstance(node.func,ast.Attribute) and node.func.attr=='setObjective' and 'cvar' in ast.unparse(node.args[0]).lower():
                node.args[0]=ast.parse(expression,mode='eval').body
                self.count+=1
            return node
    editor=Edit();editor.count=0
    tree=editor.visit(ast.parse(code));assert editor.count>=1
    return ast.unparse(ast.fix_missing_locations(tree))


def replay(sid,name,code,overrides=None,baseline=False):
    forecast=_workspace.mapped_call(np.load, [0], RUN/f'scenarios/formal/formal_{sid:03d}.npz')['forecast']
    solver=load_strategy(code)
    target=OUT/'ablations'/f'{sid:03d}';target.mkdir(parents=True,exist_ok=True)
    (target/f'{name}.py').write_text(code)
    rows=[]
    original=json.loads((RUN/f'adaptive/formal/{sid:03d}/with_attribution/week_007/decisions.json').read_text())
    saved=_workspace.mapped_call(pd.read_csv, [0], RUN/f'adaptive/formal/{sid:03d}/with_attribution/week_007/realized_daily.csv')
    max_bid_gap=0.
    for day in range(7,14):
        p=parameters(forecast[day],forecast[day-7:day],ACTUAL[day-7:day]);p.update(overrides or {})
        result=solver(p)
        try:
            validate_decision(result,p);outcome=settle(result,ACTUAL[day])
            if baseline:
                max_bid_gap=max(max_bid_gap,float(np.max(abs(np.asarray(result['Q_bid'])-np.asarray(original[day-7]['Q_bid'])))))
                assert abs(outcome['profit']-saved.profit.iloc[day-7])<1e-4
            rows.append(dict(scenario_id=sid,variant=name,date=str(DATES[day]),**outcome))
        finally:dispose(result)
    frame=pd.DataFrame(rows);frame.to_csv(target/f'{name}_daily.csv',index=False)
    result=dict(scenario_id=sid,variant=name,profit=float(frame.profit.sum()),
        original_profit=float(saved.profit.sum()),gain=float(frame.profit.sum()-saved.profit.sum()),
        parameter_overrides=overrides or {},max_replayed_bid_difference=max_bid_gap if baseline else None)
    print(json.dumps({k:v for k,v in result.items() if k!='parameter_overrides'}),flush=True)
    return result


def case_ablations():
    results=[]
    for sid in (1,30,41):
        code=(RUN/f'adaptive/formal/{sid:03d}/with_attribution/week_007/accepted_strategy.py').read_text()
        results.append(replay(sid,'recorded_policy_replay',code,baseline=True))
        if sid==1:
            results.append(replay(sid,'remove_added_positive_deviation_weight',code,{'omega_4':.9,'lambda_dev_plus':0.}))
            results.append(replay(sid,'restore_settlement_thresholds',code,{'margin_minus_cap':0.,'dev_plus_margin':0.}))
            consistent=exact_replace(code,'delta_rob_plus = np.maximum(tilde_p_lt - p_da_q25, 0.0)','delta_rob_plus = np.maximum(delta_cen, 0.0)')
            consistent=exact_replace(consistent,'delta_rob_minus = np.maximum(p_da_q75 - tilde_p_lt, 0.0)','delta_rob_minus = np.maximum(-delta_cen, 0.0)')
            results.append(replay(sid,'consistent_centered_spread_only',consistent))
            results.append(replay(sid,'centered_prediction_original_settlement_objective',consistent,
                {'omega_1':1.5,'omega_2':1.2,'omega_3':1.1,'omega_4':.9,'lambda_dev_plus':0.,'margin_minus_cap':0.,'dev_plus_margin':0.}))
        if sid==30:
            results.append(replay(sid,'remove_additional_positive_deviation_penalty',code,{'lambda_pos':0.}))
            centered=exact_replace(code,'p_da_tilde = da_price - q25_da','p_da_tilde = da_price - b_da')
            results.append(replay(sid,'median_price_instead_of_25th_residual_quantile',centered))
            results.append(replay(sid,'median_price_and_remove_additional_penalty',centered,{'lambda_pos':0.}))
        if sid==41:
            centered=exact_replace(code,'delta_profit = lt_price - (da_price_tilde - e_da_q_high)','delta_profit = lt_price - da_price_tilde')
            centered=exact_replace(centered,'delta_risk = lt_price - (da_price_tilde - e_da_q_low)','delta_risk = delta_profit.copy()')
            results.append(replay(sid,'one_consistent_centered_price_world',centered))
            not_double=exact_replace(code,'delta_profit = lt_price - (da_price_tilde - e_da_q_high)','delta_profit = lt_price - (da_price - e_da_q_high)')
            not_double=exact_replace(not_double,'delta_risk = lt_price - (da_price_tilde - e_da_q_low)','delta_risk = lt_price - (da_price - e_da_q_low)')
            results.append(replay(sid,'remove_double_mean_adjustment',not_double))
            no_margins=exact_replace(code,'lambda_q = 0.5','lambda_q = 0.0')
            results.append(replay(sid,'remove_load_margins_only',no_margins))
            results.append(replay(sid,'consistent_price_and_original_thresholds',exact_replace(centered,'lambda_q = 0.5','lambda_q = 0.0')))
    return results


def cvar_ablations():
    objectives={4:'mean_cost',5:'average_cost',6:'avg_cost',8:'expected_cost',10:'base_cost_expr',13:'avg_cost',14:'base_obj',15:'mean_cost',20:'avg_cost',
        21:'num_days * (spread_cost + deficit_cost + excess_cost + dev_neg_cost + dev_pos_cost + dev_pos_robust_cost)',
        24:'num_days * avg_cost',29:'num_days * (spread_cost + deficit_cost + excess_cost + dev_neg_cost + dev_pos_cost)',33:'num_days * avg_cost',
        36:'avg_cost + lambda_soft_plus * soft_term',37:'num_days * (spread_cost + deficit_cost + excess_cost + dev_neg_cost + dev_pos_cost) + soft_buffer_cost',
        38:'num_days * expected_cost',42:'avg_cost',49:'expected_cost'}
    results=[]
    for sid,expression in objectives.items():
        code=(RUN/f'adaptive/formal/{sid:03d}/with_attribution/week_007/accepted_strategy.py').read_text()
        results.append(replay(sid,'recorded_policy_replay',code,baseline=True))
        modified=replace_objective(code,expression)
        results.append(replay(sid,'remove_cvar_objective_only',modified))
    return results


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    historic=historical_monetary_attribution()
    results=case_ablations()+cvar_ablations()
    pd.DataFrame(results).to_csv(OUT/'offline_ablation_results.csv',index=False)
    summary=dict(api_calls=0,formal_results_modified=False,
        interpretation='Post-hoc explanatory interventions on the already observed first week, not confirmatory performance improvements or selected replacement strategies',
        historical_monetary_attribution=historic,ablations=results)
    (OUT/'diagnosis_results.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
    print(json.dumps(historic,ensure_ascii=False,indent=2))


if __name__=='__main__':main()
