"""Full-period continuation, with proposals supplied by the active proposal generator.

No external model client and no automatic policy authoring/selection. Preparation
exposes three settled days only. Every proposal is fixed before validation.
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
from datetime import datetime
from functools import lru_cache
import json
Path = _workspace.WorkspacePath
import shutil
from zoneinfo import ZoneInfo
import numpy as np
import pandas as pd

from scenarios import DEFAULT_RUN
from run_policy_replay import BRANCHES, HERE, jwrite, current_counterfactual
from run_gurobi_policy_replay import OUT as PREFIX, load_policy, execute
import gurobi_policy_replay_support as gurobi
from full_replay_support import safe_ratio
from economic_revision import monetary_attribution, COSTS
from without_attribution_revision import general_forecast_feedback
from trading import parameters, validate_decision, settle
from summarize_all import independent_profit

OUT = DEFAULT_RUN/'agent_full_period_v4'
import os as _run_environment
if _run_environment.environ.get('APEN_EXPERIMENT_OUTPUT'):
    OUT = Path(_run_environment.environ['APEN_EXPERIMENT_OUTPUT']).resolve()
FIXED_CODE = 'from full_replay_support import fixed\n\ndef solve_strategy(params):\n    return fixed(params)\n'


@lru_cache(None)
def data(sid):
    z = _workspace.mapped_call(np.load, [0], DEFAULT_RUN/'truth.npz')
    return _workspace.mapped_call(np.load, [0], DEFAULT_RUN/f'scenarios/formal/formal_{sid:03d}.npz')['forecast'], z['actual'], z['dates']


def folder(branch, sid, week):
    return OUT/branch/f'{sid:03d}'/f'week_{week:02d}'


def normalize_technical(source):
    """Only replace backend imports and undefined historical load divisions."""
    for module in ('gurobi_policy_replay_support', 'policy_replay_support', 'gurobi_agent_replay_support', 'agent_replay_support'):
        source = source.replace(f'from {module} import ', 'from full_replay_support import ')
    if 'safe_ratio' not in source:
        source = 'from full_replay_support import safe_ratio\n'+source
    for expr in ('ha[:,:,0]/np.maximum(hf[:,:,0],1e-9)', 'ha[:,:,0]/hf[:,:,0]'):
        source = source.replace(expr, 'safe_ratio(ha[:,:,0],hf[:,:,0])')
    return source


def initialize():
    OUT.mkdir(exist_ok=True); snapshot = OUT/'source_snapshot'; snapshot.mkdir(exist_ok=True)
    for name in ('run_full_policy_replay.py', 'full_replay_support.py', 'gurobi_policy_replay_support.py', 'run_gurobi_policy_replay.py', 'policy_replay_support.py', 'trading.py'):
        _workspace.mapped_call(shutil.copy2, [0, 1], HERE/name, snapshot/name)
    if not (OUT/'protocol.json').exists():
        prior = json.loads((PREFIX/'protocol.json').read_text())
        prior.update(created_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(),
            replay_type='Full-period continuation with proposal-based weekly proposals',
            scored_dates=['2024-07-14','2025-07-09'], scored_days=361, scored_weeks=52,
            prefix_weeks_reused=3, new_proposals_required=4900, new_policy_proposals='one per scene-week-branch',
            final_week_days=4, backend='Saved policy submission authoring; local Gurobi execution',
            primary_comparison='with_attribution minus without_attribution, paired 361-day cumulative profit across 50 scenarios',
            new_output=str(OUT),
            baseline_replay='unchanged full-period Gurobi baseline archives; coverage and independent settlement verified',
            only_strategy_source_change='not applicable after week3; proposal generator authors one new policy change per scenario-week-branch',
            reasoning_history='first3 weeks archived; later proposals reasoned from newly prepared strictly past three-day packets',
            branch_authors='distinct collaborating proposal generators with same permissions and one-proposal budget',
            current_policy_attribution_interpretation='Input replacement while retaining historical calibration; sensitivity diagnostic, not an attainable oracle or evidence of overcorrection from a negative sign alone.',
            proposal_order='week4 no-attribution proposals precede attribution reports; from week5 branch-isolated proposal generators author in parallel; both sets of50 proposals fixed before any validation or deployment',
            zero_historical_load_forecast='neutral multiplicative ratio for undefined observations; original forecasts/bounds unchanged',
            output=str(OUT), prefix_output=str(PREFIX), external_api_calls_scope='controller operations; proposal generation is recorded per case',external_api_calls=0)
        jwrite(OUT/'protocol.json', prior)
    (OUT/'initial_strategy.py').write_text(FIXED_CODE)
    for branch in BRANCHES:
        for sid in range(1,51):
            for week in (1,2,3):
                dest = folder(branch,sid,week)
                if not dest.exists():
                    dest.parent.mkdir(parents=True,exist_ok=True)
                    _workspace.mapped_call(shutil.copytree, [0, 1], PREFIX/branch/f'{sid:03d}'/f'week_{week:02d}',dest)


def prepare_one(task):
    branch, week, sid = task; dest = folder(branch,sid,week)
    dest.mkdir(parents=True,exist_ok=True)
    if (dest/'agent_input.json').exists(): return sid
    f,a,dates = data(sid); start = 7*week
    assert 7 <= start < len(dates)
    hf,ha,hd = f[start-7:start-4],a[start-7:start-4],dates[start-7:start-4]
    previous = folder(branch,sid,week-1)
    assert (previous/'completed.json').exists()
    source = normalize_technical((previous/'accepted_strategy.py').read_text())
    (dest/'previous_strategy.py').write_text(source)
    prior_proposal = previous/'proposal.py'
    (dest/'previous_proposal.py').write_text(normalize_technical(prior_proposal.read_text()))
    hist = _workspace.mapped_call(pd.read_csv, [0], previous/'realized_daily.csv').iloc[:3]
    assert list(hist.date) == list(hd)
    ordinary = general_forecast_feedback(hf,ha,hd)
    errors = ha-hf; ratio = safe_ratio(ha[:,:,0],hf[:,:,0])
    ordinary.update(actual_minus_forecast_daily_means=errors.mean(1),
        load_ratio_daily_means=ratio.mean(1), load_ratio_std=float(ratio.std(ddof=1)),
        zero_load_forecast_observations=int((hf[:,:,0] <= 1e-9).sum()),
        residual_6hour_block_means=errors.reshape(3,4,6,3).mean((0,2)))
    packet = dict(scenario_id=sid,week=week,branch=branch,
        proposal_information_end=str(hd[-1]), ordinary_forecast_feedback=ordinary,
        realized_trading_feedback=hist[['date','profit',*COSTS]].to_dict('records'),
        previous_strategy='previous_strategy.py',previous_proposal='previous_proposal.py',
        previous_accepted=json.loads((previous/'completed.json').read_text())['accepted'],
        proposal_budget=1, external_api_calls=0)
    _workspace.mapped_call(np.savez_compressed, [0], dest/'proposal_inputs.npz',forecast=hf,actual=ha,dates=hd)
    if branch == 'with_attribution':
        # Fixed-model input attribution has the same exact physical reference as
        # the three-week experiment; current-policy counterfactuals use Gurobi.
        report = monetary_attribution(hf,ha,hd)
        report['current_policy_diagnostics'] = current_counterfactual(load_policy(dest/'previous_strategy.py'),hf,ha,hd)
        jwrite(dest/'attribution_report.json',report)
        packet['additional_attribution_report'] = 'attribution_report.json'
    if branch == 'with_attribution':
        assert packet.get('additional_attribution_report') == 'attribution_report.json'
        assert (dest/'attribution_report.json').exists()
    jwrite(dest/'agent_input.json',packet)
    return sid


def prepare(branch,week,workers):
    assert week >= 4
    if branch == 'with_attribution' and week == 4:
        assert all((folder('without_attribution',sid,week)/'proposal.py').exists() for sid in range(1,51))
    with ProcessPoolExecutor(max_workers=workers) as pool:
        list(pool.map(prepare_one,[(branch,week,sid) for sid in range(1,51)]))
    print(json.dumps(dict(prepared=50,branch=branch,week=week)),flush=True)


def show(branch,week):
    for sid in range(1,51):
        dest=folder(branch,sid,week);p=json.loads((dest/'agent_input.json').read_text())
        e=p['ordinary_forecast_feedback'];stats=e['forecast_error_statistics']
        row=dict(id=sid,ratio=np.round(e['load_ratio_daily_means'],3).tolist(),
            ratio_sd=round(e['load_ratio_std'],3),
            price_bias=np.round(np.array(e['actual_minus_forecast_daily_means'])[:,1:].T,1).tolist(),
            sd=[round(stats[k]['standard_deviation'],1) for k in ('load','lt_price','da_price')],
            costs=[round(sum(r[k] for r in p['realized_trading_feedback'])) for k in COSTS],
            accepted=p['previous_accepted'],zero=e['zero_load_forecast_observations'])
        if branch=='with_attribution':
            r=json.loads((dest/'attribution_report.json').read_text())
            row['attr']=[round(r['monetary_contributions_cny'][k]) for k in ('load','lt_price','da_price')]
            row['current_attr']=np.round(r['current_policy_diagnostics']['contributions_cny']).astype(int).tolist()
        print(json.dumps(row,ensure_ascii=False,separators=(',',':')))


def evaluate_one(task):
    branch,week,sid=task;dest=folder(branch,sid,week)
    if (dest/'completed.json').exists():return sid
    f,a,dates=data(sid);start=week*7;end=min(start+7,len(dates));hf,ha,hd=f[start-7:start],a[start-7:start],dates[start-7:start]
    fixed_data=_workspace.mapped_call(pd.read_csv, [0], DEFAULT_RUN/f'results/formal/baselines_{sid:03d}.csv')
    fixed_profit=fixed_data[fixed_data.method=='fixed'].set_index('date').profit
    candidate=load_policy(dest/'proposal.py');validation=[];comparisons=[]
    for d in range(3,7):
        date=str(hd[d]);p=parameters(hf[d],hf[:d],ha[:d])
        result,ref,cmp=execute(candidate,p,dest,'validation',date)
        value=settle(result,ha[d])['profit'];cmp['profit_difference_cny']=value-settle(ref,ha[d])['profit']
        comparisons.append(cmp)
        validation.append(dict(date=date,history_end=str(hd[d-1]),history_days=d,
            candidate_profit=value,fixed_profit=float(fixed_profit[date]),gain_vs_fixed=value-fixed_profit[date]))
    gains=np.array([r['gain_vs_fixed'] for r in validation]);passed=bool(gains.sum()>.01 and (gains>=-.01).sum()>=3)
    gate=dict(passed=passed,cumulative_gain_vs_fixed_cny=float(gains.sum()),noninferior_days=int((gains>=-.01).sum()),
        information_end=str(hd[-1]),proposal_end=str(hd[2]),candidate_count=1,daily=validation)
    jwrite(dest/'economic_acceptance.json',gate);pd.DataFrame(validation).to_csv(dest/'validation_daily.csv',index=False)
    (dest/'accepted_strategy.py').write_text((dest/'proposal.py').read_text() if passed else FIXED_CODE)
    solver=load_policy(dest/'accepted_strategy.py');rows=[];decisions=[];max_error=0.
    for d in range(start,end):
        date=str(dates[d]);p=parameters(f[d],f[d-7:d],a[d-7:d])
        result,ref,cmp=execute(solver,p,dest,'deployment',date)
        actual=settle(result,a[d]);cmp['profit_difference_cny']=actual['profit']-settle(ref,a[d])['profit'];comparisons.append(cmp)
        q,seg,pr=(np.asarray(result[k]) for k in ('Q_bid','Q_bid_segment','P_bid'))
        independent=independent_profit(q[None],seg[None],pr[None],a[d:d+1])[0]
        max_error=max(max_error,abs(actual['profit']-independent));assert max_error<1e-4
        rows.append(dict(scenario_id=sid,method=branch,week=week,date=date,history_end=str(dates[d-1]),**actual))
        decisions.append(dict(date=date,Q_bid=q,Q_bid_segment=seg,P_bid=pr))
    pd.DataFrame(rows).to_csv(dest/'realized_daily.csv',index=False)
    pd.DataFrame(comparisons).to_csv(dest/'solver_comparison.csv',index=False)
    jwrite(dest/'decisions.json',decisions)
    _workspace.mapped_call(np.savez_compressed, [0], dest/'historical_validation_inputs.npz',forecast=hf,actual=ha,dates=hd)
    jwrite(dest/'completed.json',dict(scenario_id=sid,branch=branch,week=week,accepted=passed,
        candidate_count=1,deployment_days=end-start,executed_solver='Gurobi',external_api_calls=0,
        independent_settlement_max_error_cny=max_error))
    return sid


def evaluate(week,workers):
    assert all((folder(b,s,week)/'proposal.py').exists() and (folder(b,s,week)/'agent_decision.json').exists() for b in BRANCHES for s in range(1,51))
    with ProcessPoolExecutor(max_workers=workers) as pool:
        list(pool.map(evaluate_one,[(b,week,s) for b in BRANCHES for s in range(1,51)]))
    jwrite(OUT/'progress.json',dict(last_completed_week=week,
        completed_updates=len(list(OUT.glob('*/*/week_*/completed.json'))),external_api_calls=0))
    print(json.dumps(dict(completed_week=week,updates=100,profit_output_suppressed=True)),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=['init','prepare','show','evaluate']);p.add_argument('--week',type=int)
    p.add_argument('--branch',choices=BRANCHES);p.add_argument('--workers',type=int,default=4);args=p.parse_args()
    if args.action=='init':initialize()
    elif args.action=='prepare':prepare(args.branch,args.week,args.workers)
    elif args.action=='show':show(args.branch,args.week)
    elif args.action=='evaluate':evaluate(args.week,args.workers)
