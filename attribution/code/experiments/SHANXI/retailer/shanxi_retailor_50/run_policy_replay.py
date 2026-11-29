"""File-driven replay; the active proposal generator must author every proposal explicitly.

No language-model client and no automatic policy proposal or template selector.
Prepare exposes only the first three historical days. Evaluate never feeds its
holdout scores back into proposal and records all four validation days.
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
import ast
from datetime import datetime
import json
Path = _workspace.WorkspacePath
import shutil
import sys
from zoneinfo import ZoneInfo
import numpy as np
import pandas as pd

from scenarios import DEFAULT_RUN
from economic_revision import monetary_attribution, COSTS
from without_attribution_revision import general_forecast_feedback
from trading import parameters, validate_decision, settle
from policy_replay_support import fixed
from summarize_all import independent_profit

OUT=DEFAULT_RUN/'agent_reasoned_replay_v2'
HERE=Path(__file__).resolve().parent
BRANCHES=('without_attribution','with_attribution')
FIXED_CODE='from policy_replay_support import fixed\n\ndef solve_strategy(params):\n    return fixed(params)\n'


def jwrite(path,obj):
    def conv(x):
        if isinstance(x,np.ndarray):return x.tolist()
        if isinstance(x,np.generic):return x.item()
        raise TypeError(type(x).__name__)
    Path(path).write_text(json.dumps(obj,ensure_ascii=False,indent=2,default=conv))


def load_policy(path):
    source=Path(path).read_text();scope={'__name__':'agent_policy'}
    exec(compile(source,str(path),'exec'),scope)
    return scope['solve_strategy']


def folder(branch,sid,week):
    return OUT/branch/f'{sid:03d}'/f'week_{week:02d}'


def data(sid):
    z=_workspace.mapped_call(np.load, [0], DEFAULT_RUN/'truth.npz')
    return _workspace.mapped_call(np.load, [0], DEFAULT_RUN/f'scenarios/formal/formal_{sid:03d}.npz')['forecast'][:28],z['actual'][:28],z['dates'][:28]


def init():
    OUT.mkdir(parents=True,exist_ok=True)
    protocol=dict(created_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(),
        backend='Saved policy submission, manually authored case-specific Python; no external API',
        scenario_count=50,window_days=7,scored_weeks=3,scored_dates=['2024-07-14','2024-08-03'],
        proposal_history_days=3,validation_history_days=4,candidates_per_update=1,
        technical_repairs_only=True,profit_based_reproposal=False,
        acceptance='Cumulative historical gain vs fixed >0.01 CNY and at least 3 of 4 validation days >= fixed -0.01 CNY',
        fallback='original fixed policy',inheritance='previous actually deployed strategy, both start with original fixed policy',
        permissions='Both branches may change forecast calibration, objective, internal uncertainty model, internal constraints and two-segment bid prices within common external bounds',
        without_information='first-three-day prediction errors, forecasts/observations for calibration, realized profit and actual cost components, own prior deployed source',
        with_extra_information='monetary input counterfactual report under controlled original model, current-policy counterfactuals and decision/penalty diagnostics',
        proposal_order='All 50 without-attribution proposals finalized before reading that week attribution reports; all 100 proposals fixed before scoring next week',
        budget_interpretation='One submitted code proposal per scene-week-branch, not equal hidden tokens or wall-clock reasoning time',
        limitations=['same active proposal generator has seen prior experiments; not blinded','same 50 scenarios previously used for diagnosis; exploratory replay','CI measures variation across synthetic prediction trajectories conditional on shared market history'],
        primary_comparison='with_attribution minus without_attribution, paired 21-day profit over 50 scenarios',
        external_api_calls=0)
    if not (OUT/'protocol.json').exists():jwrite(OUT/'protocol.json',protocol)
    snap=OUT/'source_snapshot';snap.mkdir(exist_ok=True)
    for name in ('run_policy_replay.py','policy_replay_support.py','trading.py','economic_revision.py'):
        _workspace.mapped_call(shutil.copy2, [0, 1], HERE/name,snap/name)
    (OUT/'initial_strategy.py').write_text(FIXED_CODE)


def current_counterfactual(solver,forecast,actual,dates):
    from itertools import combinations
    from math import factorial
    rows=[]
    for d in range(3):
        profits={};quantities={};prices={}
        for mask in range(8):
            x=forecast[d].copy()
            for k in range(3):
                if mask&(1<<k):x[:,k]=actual[d,:,k]
            r=solver(parameters(x,forecast[:d],actual[:d],upper=1.2*forecast[d,:,0]))
            profits[mask]=settle(r,actual[d])['profit']
            quantities[mask]=np.asarray(r['Q_bid']);prices[mask]=np.asarray(r['P_bid'])
        phi=[]
        for k in range(3):
            others=[j for j in range(3) if j!=k];v=0.
            for n in range(3):
                for subset in combinations(others,n):
                    m=sum(1<<j for j in subset)
                    v+=factorial(n)*factorial(2-n)/6*(profits[m|(1<<k)]-profits[m])
            phi.append(v)
        assert abs(sum(phi)-(profits[7]-profits[0]))<1e-5
        q=quantities[0];p=prices[0];clear=((p>=actual[d,:,1,None])*q[:,None]/2).sum(axis=1)
        rows.append(dict(date=str(dates[d]),contributions_cny=phi,
            all_inputs_corrected_minus_factual_cny=profits[7]-profits[0],
            current_policy_reference='historical replay with only preceding proposal days; not actual deployed-history regret',
            total_quantity_to_actual_load=float(q.sum()/actual[d,:,0].sum()),
            deficit_hours=int((q<.30*actual[d,:,0]-1e-6).sum()),
            excess_hours=int((q>1.08*actual[d,:,0]+1e-6).sum()),
            positive_curve_hours=int((clear>.55*actual[d,:,0]+1e-6).sum()),
            price_below_cap_hours=int((p<2000-1e-6).any(axis=1).sum())))
    return dict(contributions_cny=np.array([r['contributions_cny'] for r in rows]).sum(axis=0),daily=rows)


def prepare(branch,week):
    start=7*week
    if branch=='with_attribution':
        assert all((folder('without_attribution',s,week)/'proposal.py').exists() for s in range(1,51))
    for sid in range(1,51):
        dest=folder(branch,sid,week);dest.mkdir(parents=True,exist_ok=True)
        if (dest/'agent_input.json').exists():continue
        f,a,dates=data(sid);hf,ha,hd=f[start-7:start-4],a[start-7:start-4],dates[start-7:start-4]
        if week==1:
            prev=OUT/'initial_strategy.py';history=[]
            for d in range(3):
                history.append(dict(date=str(hd[d]),**settle(fixed(parameters(hf[d])),ha[d])))
        else:
            prev=folder(branch,sid,week-1)/'accepted_strategy.py'
            history=_workspace.mapped_call(pd.read_csv, [0], folder(branch,sid,week-1)/'realized_daily.csv').iloc[:3].to_dict('records')
        _workspace.mapped_call(shutil.copy2, [0, 1], prev,dest/'previous_strategy.py')
        _workspace.mapped_call(np.savez_compressed, [0], dest/'proposal_inputs.npz',forecast=hf,actual=ha,dates=hd)
        ordinary=general_forecast_feedback(hf,ha,hd)
        residual=ha-hf
        ratio=ha[:,:,0]/np.maximum(hf[:,:,0],1e-9)
        ordinary.update(actual_minus_forecast_daily_means=residual.mean(axis=1),
            load_ratio_daily_means=ratio.mean(axis=1),load_ratio_mean=float(ratio.mean()),
            load_ratio_std=float(ratio.std(ddof=1)),
            residual_6hour_block_means=residual.reshape(3,4,6,3).mean(axis=(0,2)),
            residual_correlation=np.corrcoef(residual.reshape(-1,3),rowvar=False))
        packet=dict(scenario_id=sid,week=week,branch=branch,proposal_information_end=str(hd[-1]),
            ordinary_forecast_feedback=ordinary,
            realized_trading_feedback=[{k:r[k] for k in ['date','profit',*COSTS]} for r in history],
            previous_strategy='previous_strategy.py',proposal_budget=1,external_api_calls=0)
        if branch=='with_attribution':
            report=monetary_attribution(hf,ha,hd)
            report['current_policy_diagnostics']=current_counterfactual(load_policy(prev),hf,ha,hd)
            jwrite(dest/'attribution_report.json',report)
            packet['additional_attribution_report']='attribution_report.json'
        jwrite(dest/'agent_input.json',packet)
    print(json.dumps(dict(prepared=50,branch=branch,week=week)))


def show(branch,week,start,end):
    for sid in range(start,end+1):
        dest=folder(branch,sid,week)
        p=json.loads((dest/'agent_input.json').read_text());g=p['ordinary_forecast_feedback']
        prev=(dest/'previous_strategy.py').read_text()
        line=dict(id=sid,week=week,actual_minus_forecast=np.round(g['actual_minus_forecast_daily_means'],2).tolist(),
            mae=[round(v['mae'],2) for v in g['forecast_error_statistics'].values()],
            error_sd=[round(v['standard_deviation'],2) for v in g['forecast_error_statistics'].values()],
            load_ratio=[round(v,4) for v in g['load_ratio_daily_means']],ratio_sd=round(g['load_ratio_std'],4),
            block_errors=np.round(g['residual_6hour_block_means'],1).tolist(),
            profit=[round(r['profit']) for r in p['realized_trading_feedback']],
            cost_totals=[round(sum(r[k] for r in p['realized_trading_feedback'])) for k in COSTS])
        if week>1:
            last=json.loads((folder(branch,sid,week-1)/'completed.json').read_text())
            decision=json.loads((folder(branch,sid,week-1)/'agent_decision.json').read_text())
            line['previous_deployed']=decision['title'] if last['accepted'] else 'fixed'
        if branch=='with_attribution':
            report=json.loads((dest/'attribution_report.json').read_text())
            line['fixed_model_money_attribution']={k:round(v) for k,v in report['monetary_contributions_cny'].items()}
            line['by_cost']={k:[round(sum(r['contribution_by_cost_cny'][k][c] for r in report['daily'])) for c in COSTS] for k in ('load','lt_price','da_price')}
            cp=report['current_policy_diagnostics']
            line['current_money']=[round(v) for v in cp['contributions_cny']]
            line['current_violations']={k:sum(r[k] for r in cp['daily']) for k in ('deficit_hours','excess_hours','positive_curve_hours','price_below_cap_hours')}
            if week==1:
                line={k:line[k] for k in ('id','fixed_model_money_attribution','by_cost','current_violations')}
            else:
                line={k:line[k] for k in ('id','profit','cost_totals','previous_deployed','fixed_model_money_attribution','current_money','current_violations')}
        print(json.dumps(line,ensure_ascii=False,separators=(',',':')))


def evaluate(week):
    for branch in BRANCHES:
        assert all((folder(branch,s,week)/'proposal.py').exists() and (folder(branch,s,week)/'agent_decision.json').exists() for s in range(1,51))
    start=week*7;completed=0
    for branch in BRANCHES:
        for sid in range(1,51):
            dest=folder(branch,sid,week)
            if (dest/'completed.json').exists():continue
            f,a,dates=data(sid);hf,ha,hd=f[start-7:start],a[start-7:start],dates[start-7:start]
            candidate=load_policy(dest/'proposal.py');daily=[]
            # Run errors are surfaced; economic failures never trigger reproposal.
            for d in range(3,7):
                params=parameters(hf[d],hf[:d],ha[:d]);r=candidate(params);validate_decision(r,params)
                cand=settle(r,ha[d])['profit'];base=settle(fixed(params),ha[d])['profit']
                daily.append(dict(date=str(hd[d]),history_end=str(hd[d-1]),history_days=d,
                    candidate_profit=cand,fixed_profit=base,gain_vs_fixed=cand-base))
            gains=np.array([r['gain_vs_fixed'] for r in daily])
            accepted=bool(gains.sum()>.01 and (gains>=-.01).sum()>=3)
            gate=dict(passed=accepted,cumulative_gain_vs_fixed_cny=float(gains.sum()),noninferior_days=int((gains>=-.01).sum()),
                information_end=str(hd[-1]),proposal_end=str(hd[2]),candidate_count=1,daily=daily)
            jwrite(dest/'economic_acceptance.json',gate)
            pd.DataFrame(daily).to_csv(dest/'validation_daily.csv',index=False)
            (dest/'accepted_strategy.py').write_text((dest/'proposal.py').read_text() if accepted else FIXED_CODE)
            solver=load_policy(dest/'accepted_strategy.py');rows=[];decisions=[];max_error=0.
            for d in range(start,start+7):
                params=parameters(f[d],f[d-7:d],a[d-7:d]);r=solver(params);validate_decision(r,params)
                result=settle(r,a[d]);q,seg,p=(np.asarray(r[k]) for k in ('Q_bid','Q_bid_segment','P_bid'))
                independent=independent_profit(q[None],seg[None],p[None],a[d:d+1])[0]
                max_error=max(max_error,abs(result['profit']-independent));assert max_error<1e-4
                rows.append(dict(scenario_id=sid,method=branch,week=week,date=str(dates[d]),history_end=str(dates[d-1]),**result))
                decisions.append(dict(date=str(dates[d]),Q_bid=q,Q_bid_segment=seg,P_bid=p))
            pd.DataFrame(rows).to_csv(dest/'realized_daily.csv',index=False)
            jwrite(dest/'decisions.json',decisions)
            _workspace.mapped_call(np.savez_compressed, [0], dest/'historical_validation_inputs.npz',forecast=hf,actual=ha,dates=hd)
            jwrite(dest/'completed.json',dict(scenario_id=sid,branch=branch,week=week,accepted=accepted,
                candidate_count=1,independent_settlement_max_error_cny=max_error,external_api_calls=0))
            completed+=1
    # Deliberately suppress holdout and future profit values during authoring.
    print(json.dumps(dict(week=week,completed_updates=completed,total_completed=len(list(OUT.glob('*/*/week_*/completed.json'))),profit_output_suppressed=True)))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=['init','prepare','show','evaluate'])
    p.add_argument('--branch',choices=BRANCHES);p.add_argument('--week',type=int,choices=[1,2,3])
    p.add_argument('--start',type=int,default=1);p.add_argument('--end',type=int,default=50);args=p.parse_args()
    if args.action=='init':init()
    elif args.action=='prepare':prepare(args.branch,args.week)
    elif args.action=='show':show(args.branch,args.week,args.start,args.end)
    else:evaluate(args.week)
