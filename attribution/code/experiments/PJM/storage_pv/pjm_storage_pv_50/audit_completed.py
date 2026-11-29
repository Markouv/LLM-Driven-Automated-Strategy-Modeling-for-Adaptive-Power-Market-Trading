"""Completion audit and predeclared saved-code replay; no strategy selection."""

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
Path = _workspace.WorkspacePath
import numpy as np
from run_experiment import OUT,BRANCHES,read,jwrite,folder,data,week_bounds,baseline_dir,plain,day_values,history_values
from policy_support import load_policy,construct
from model import run_day,clear_caches,validate_result,settle

REPLAY_IDS=(1,25,50)
REPLAY_WEEKS=(1,10,20)


def run(replay=True,through_week=20):
    if not 1<=through_week<=20: raise ValueError('through_week must be 1..20')
    _,_,dates=data(1);updates=0;days_count=0;worst_cash=0.;worst_gap=0.
    retry_solves=0;worst_residual_mean=0.
    for week in range(1,through_week+1):
        start,end=week_bounds(week)
        freeze=read(OUT/'frozen_weeks'/f'week_{week:02d}.json')
        assert freeze['count']==100
        for entry in freeze['proposals']:
            p=folder(entry['branch'],entry['scenario_id'],week)
            assert (p/'proposal.py').read_text()==entry['source']
        for branch in BRANCHES:
            for sid in range(1,51):
                p=folder(branch,sid,week); done=read(p/'completed.json');gate=read(p/'economic_acceptance.json')
                forecast_data,actual_data,_=data(sid)
                packet=read(p/'agent_input.json');decision=read(p/'agent_decision.json')
                assert done['candidate_count']==decision['proposal_count']==1
                assert packet['reasoning_dates']==list(map(str,dates[start-7:start-4]))
                assert decision['information_end']==str(dates[start-5])
                assert done['deployment_days']==end-start
                gain=np.array([x['gain_vs_fixed'] for x in gate['daily']])
                passed=bool(gain.sum()>.01 and (gain>=-.01).sum()>=3)
                assert gate['passed']==passed==done['accepted']
                expected=(p/'proposal.py') if passed else OUT/'initial_strategy.py'
                assert (p/'accepted_strategy.py').read_text()==expected.read_text()
                parent=OUT/'initial_strategy.py' if week==1 else folder(branch,sid,week-1)/'accepted_strategy.py'
                parent_proposal=OUT/'initial_strategy.py' if week==1 else folder(branch,sid,week-1)/'proposal.py'
                assert (p/'previous_strategy.py').read_text()==parent.read_text()
                assert (p/'previous_proposal.py').read_text()==parent_proposal.read_text()
                assert (p/'attribution_report.json').exists()==(branch=='with_attribution')
                if branch=='with_attribution':
                    attr=read(p/'attribution_report.json')
                    assert attr['information_dates']==packet['reasoning_dates']
                    for layer in ('fixed_reference','current_policy'):
                        assert attr[layer]['shapley_closure_error_usd']<=1e-5
                for phase,indices in [('validation',range(start-4,start)),('deployment',range(start,end))]:
                    phase_source=p/('proposal.py' if phase=='validation' else 'accepted_strategy.py')
                    saved_policy=load_policy(phase_source)
                    for d in indices:
                        q=p/phase/str(dates[d]);cal=read(q/'calibration.json');result=read(q/'result.json')
                        distribution=read(q/'distribution.json');weights=np.asarray(distribution['weights'])
                        assert 1<=len(weights)<=7 and np.all(weights>=0) and abs(weights.sum()-1)<=1e-10
                        for residual in distribution['residuals'].values():
                            residual_mean=float(np.max(np.abs(weights@np.asarray(residual))))
                            worst_residual_mean=max(worst_residual_mean,residual_mean)
                            assert residual_mean<=1e-8
                        assert (q/'strategy.py').read_text()==phase_source.read_text()
                        assert cal['history_dates']==list(map(str,dates[d-7:d])) and cal['history_days']==7
                        with _workspace.mapped_call(np.load, [0], q/'inputs.npz') as z:
                            actual={k:z['actual_'+k] for k in ('da_price','rt_price','da_pv','rt_pv')}
                            for k in actual:
                                assert np.array_equal(actual[k],actual_data[k][d])
                                assert np.array_equal(z['forecast_'+k],forecast_data[k][d])
                                assert np.array_equal(z['history_actual_'+k],actual_data[k][d-7:d])
                                assert np.array_equal(z['history_forecast_'+k],forecast_data[k][d-7:d])
                        reconstructed=construct(saved_policy,day_values(forecast_data,d),
                            history_values(forecast_data,d),history_values(actual_data,d))
                        for field in ('center','residuals'):
                            for k in actual:
                                assert np.array_equal(reconstructed[field][k],distribution[field][k])
                        assert np.array_equal(reconstructed['weights'],distribution['weights'])
                        assert plain(reconstructed.get('options',{}))==distribution.get('options',{})
                        validate_result(result,actual)
                        cash=settle(result['actions'],actual)
                        worst_cash=max(worst_cash,abs(cash['net_profit']-result['profit']))
                        for ev in [result['solver']['da'],*result['solver']['rt']]:
                            assert ev['status_name']=='OPTIMAL' and ev['backend']=='Gurobi'
                            assert ev['absolute_gap']<=1e-5
                            worst_gap=max(worst_gap,ev['absolute_gap'])
                            retry_solves+=int('numerical_retry' in ev)
                        days_count+=1
                updates+=1
    samples=[]
    if replay:
        for sid in REPLAY_IDS:
            for week in (w for w in REPLAY_WEEKS if w<=through_week):
                start,_=week_bounds(week);date=str(dates[start+2])
                for branch in BRANCHES:
                    p=folder(branch,sid,week);dest=p/'deployment'/date
                    with _workspace.mapped_call(np.load, [0], dest/'inputs.npz') as z:
                        keys=('da_price','rt_price','da_pv','rt_pv')
                        f={k:z['forecast_'+k] for k in keys};a={k:z['actual_'+k] for k in keys}
                        hf={k:z['history_forecast_'+k] for k in keys};ha={k:z['history_actual_'+k] for k in keys}
                    dist=construct(load_policy(p/'accepted_strategy.py'),f,hf,ha)
                    saved_dist=read(dest/'distribution.json')
                    for field in ('center','residuals'):
                        for k in keys: assert np.array_equal(dist[field][k],saved_dist[field][k])
                    assert np.array_equal(dist['weights'],saved_dist['weights'])
                    assert plain(dist.get('options',{}))==saved_dist.get('options',{})
                    clear_caches();fresh=run_day(f,a,dist);saved=read(dest/'result.json')
                    action_error=max(float(np.max(np.abs(np.asarray(v)-np.asarray(saved['actions'][k])))) for k,v in fresh['actions'].items())
                    cash_error=abs(fresh['profit']-saved['profit'])
                    assert cash_error<1e-5 and action_error<1e-5
                    samples.append(dict(scenario_id=sid,week=week,branch=branch,date=date,cash_error_usd=cash_error,max_action_error=action_error))
    _,end=week_bounds(through_week)
    reference_days={};oracle_bounds={}
    for d in range(14,end):
        q=OUT/'groundtruth'/str(dates[d]);result=read(q/'result.json')
        with _workspace.mapped_call(np.load, [0], q/'inputs.npz') as z:
            actual={k:z[k] for k in ('da_price','rt_price','da_pv','rt_pv')}
        validate_result(result,actual);ev=result['solver']['joint']
        assert ev['status_name']=='OPTIMAL' and ev['absolute_gap']<=1e-5
        assert abs(result['profit']-ev['objective'])<=1e-5
        oracle_bounds[str(dates[d])]=ev['objective_bound']
    for method in ('fixed','rolling'):
        count=0
        for sid in range(1,51):
            for d in range(14,end):
                q=baseline_dir(method,sid,str(dates[d]))
                if not (q/'completed.json').exists():
                    if method=='fixed': raise AssertionError(f'Missing fixed reference: {q}')
                    continue
                result=read(q/'result.json')
                with _workspace.mapped_call(np.load, [0], q/'inputs.npz') as z:
                    actual={k:z['actual_'+k] for k in ('da_price','rt_price','da_pv','rt_pv')}
                validate_result(result,actual)
                assert result['profit']<=oracle_bounds[str(dates[d])]+1e-3
                for ev in [result['solver']['da'],*result['solver']['rt']]:
                    assert ev['status_name']=='OPTIMAL' and ev['absolute_gap']<=1e-5
                count+=1
        reference_days[method]=dict(days_audited=count,expected_days=50*(end-14),complete=count==50*(end-14))
    result=dict(status='passed',scope='full_period' if through_week==20 else 'completed_weeks_only',
                through_week=through_week,updates=updates,days_audited=days_count,max_cash_error_usd=worst_cash,
                saved_code_distributions_reconstructed=days_count,
                max_solver_absolute_gap=worst_gap,logical_solves_with_recorded_numerical_retry=retry_solves,
                max_weighted_residual_mean=worst_residual_mean,
                reference_days=reference_days,groundtruth_days=len(oracle_bounds),
                cold_saved_code_replays=samples,external_api_calls=0)
    dest=OUT/'final_audit.json' if through_week==20 else OUT/'partial_audits'/f'through_week_{through_week:02d}.json'
    jwrite(dest,result)
    print({'status':'passed','updates':updates,'cold_replays':len(samples)})

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--skip-replay',action='store_true')
    p.add_argument('--through-week',type=int,default=20)
    a=p.parse_args();run(not a.skip_replay,a.through_week)
