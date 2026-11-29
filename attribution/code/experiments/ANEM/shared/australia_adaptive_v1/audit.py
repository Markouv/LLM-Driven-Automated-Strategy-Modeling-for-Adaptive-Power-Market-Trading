"""Replay saved strategies; check physical feasibility, cash and author cutoffs."""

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

import argparse,copy,sys
from common import *
from engine import bounds,baseline
from planning import empirical_tail
sys.modules['models']=V2
CHECK=load('v2_audit',(ROOT / _workspace.resolve_path('code/attribution/code/experiments/ANEM/shared/australia_rolling_v2/audit.py')))

def check_day(asset,path):
    r=read(path/'result.json');cash=read(path/'settlement.json');d=validate(read(path/'distribution.json'))
    with _workspace.mapped_call(np.load, [0], path/'inputs.npz') as z:actual=z['actual']
    adjusted=copy.deepcopy(r);penalty=r.get('planning_penalty_aud',0.);adjusted['objective']+=penalty
    mean=d['weights']@d['scenarios'];objective_error,cash_error=CHECK.verify(asset,adjusted,mean[None],actual,cash)
    if asset=='thermal':
        exposure=sum(np.array(u['Q_E']) for u in r['units'].values());starts=sum(u['startup_cost'] for u in r['units'].values());throughput=0.
    else:
        exposure=np.array(r['P_d'])-np.array(r['P_c']);starts=0.;throughput=.5*np.sum(np.array(r['P_d'])+r['P_c'])
    o=d['options'];losses=.5*.9762*((mean[None]-d['scenarios'])*exposure).sum(1)
    expected=o.get('risk_weight',0)*empirical_tail(losses,d['weights'],o.get('tail_mass',.25))+o.get('startup_premium',0)*starts+o.get('throughput_premium',0)*throughput
    err=abs(expected-penalty);assert err<=max(.01,1e-7*max(abs(expected),1)),(path,expected,penalty)
    assert (path/'model.lp').exists()
    return objective_error,cash_error,err

def main():
    p=argparse.ArgumentParser();p.add_argument('--through',type=int,default=53);args=p.parse_args()
    f,a,dates=data();counts=dict(proposals=0,validation=0,deployment=0,coalitions=0);errors=np.zeros(3);replays=[]
    for week in range(1,args.through+1):
        start,end=bounds(week);frozen=read(OUT/'frozen_weeks'/f'week_{week:02d}.json')
        for asset in ASSETS:
            for branch in BRANCHES:
                dest=folder(asset,branch,week);packet=read(dest/'agent_input.json');decision=read(dest/'agent_decision.json');gate=read(dest/'economic_acceptance.json');done=read(dest/'completed.json')
                assert packet['reasoning_dates']==dates[start-7:start-4].tolist() and packet['information_end']==dates[start-5]
                assert decision['information_end']==dates[start-5] and decision['proposal_count']==1
                assert (dest/'attribution_report.json').exists()==(branch=='with_attribution')
                assert (dest/'proposal.py').read_text()==next(v['source'] for v in frozen['entries'] if v['asset']==asset and v['branch']==branch)
                counts['proposals']+=1;gains=[]
                for i in range(start-4,end):
                    stage='validation' if i<start else 'deployment';path=dest/stage/str(dates[i])
                    errors=np.maximum(errors,check_day(asset,path));counts[stage]+=1
                    with _workspace.mapped_call(np.load, [0], path/'inputs.npz') as z:
                        assert np.array_equal(z['history_dates'],dates[i-7:i])
                        hk='history_forecasts' if 'history_forecasts' in z else 'history_forecast';ak='history_actuals' if 'history_actuals' in z else 'history_actual'
                        assert np.array_equal(z[hk],f[i-7:i]) and np.array_equal(z[ak],a[i-7:i])
                        assert np.array_equal(z['actual'],a[i])
                    cash=read(path/'settlement.json')['profit_aud'];bcash=read(baseline(asset,i)/'settlement.json')['profit_aud']
                    if stage=='validation':gains.append(cash-bcash)
                    elif not gate['accepted']:assert abs(cash-bcash)<1e-6
                    if stage=='deployment' and dates[i] in ('2025-02-01','2025-07-15','2026-01-31'):
                        base=baseline(asset,i);bd=read(base/'distribution.json');alpha=read(base/'selection.json')['selected_alpha']
                        d=validate(policy(dest/'accepted_strategy.py')(f[i].copy(),f[i-7:i].copy(),a[i-7:i,:,0].copy(),np.asarray(bd['scenarios']),alpha))
                        saved=validate(read(path/'distribution.json'));assert np.array_equal(d['scenarios'],saved['scenarios']) and np.array_equal(d['weights'],saved['weights']) and d['options']==saved['options']
                        r=solve(asset,d,a[i,:,1:]);new=settle(asset,r,a[i]);err=abs(new['profit_aud']-cash);assert err<.001
                        old=read(path/'result.json');actions=[]
                        if asset=='thermal':
                            for uid in r['units']:
                                actions.extend(np.max(np.abs(np.asarray(r['units'][uid][k])-old['units'][uid][k])) for k in ('Q_E','Q_AS','u','v','w'))
                        else:actions.extend(np.max(np.abs(np.asarray(r[k])-old[k])) for k in ('P_d','P_c','A','E','u'))
                        assert max(actions)<.001
                        replays.append(dict(asset=asset,branch=branch,date=dates[i],profit_error_aud=err,max_action_error=max(actions)))
                passed=bool(sum(gains)>.01 and sum(x>=-.01 for x in gains)>=3)
                assert gate['accepted']==done['accepted']==passed and abs(sum(gains)-gate['total_gain_aud'])<1e-6
                for j,g in enumerate(gains):assert abs(g-gate['daily'][j]['gain_aud'])<1e-6
                assert (dest/'accepted_strategy.py').read_text()==((dest/'proposal.py').read_text() if passed else BASE_CODE)
                if branch=='with_attribution':
                    report=read(dest/'attribution_report.json');assert report['information_end']==dates[start-5]
                    for day in report['days']:
                        i=int(np.where(dates==day['date'])[0][0]);assert start-7<=i<start-4
                        source=Path(day['state_source']);original=validate(read(source/'distribution.json'));center=original['weights']@original['scenarios'];residual=original['scenarios']-center
                        for mask in range(16):
                            path=dest/'attribution_cache'/day['date']/f'coalition_{mask:02d}';errors=np.maximum(errors,check_day(asset,path));counts['coalitions']+=1
                            corrected=center.copy()
                            for k in range(4):
                                if mask&(1<<k):corrected[k*12:(k+1)*12]=a[i,k*12:(k+1)*12,0]
                            expected=original['scenarios'] if mask==0 else np.clip(corrected[None]+residual,-1000,20300)
                            saved=validate(read(path/'distribution.json'));assert np.allclose(expected,saved['scenarios'],rtol=0,atol=1e-10)
                            assert original['options']==saved['options'] and np.array_equal(original['weights'],saved['weights'])
                        assert day['closure_error']<1e-5
        if week%5==0:print('Audited week',week,flush=True)
    assert counts['proposals']==4*args.through and counts['validation']==16*args.through and counts['coalitions']==96*args.through
    result=dict(status='passed',through_week=args.through,counts=counts,max_objective_interpolation_error_aud=errors[0],max_cash_error_aud=errors[1],max_planning_penalty_error_aud=errors[2],cold_replays=replays,external_api_calls=0)
    write(OUT/('audit.json' if args.through==53 else f'audit_through_week_{args.through:02d}.json'),result);print(result)
if __name__=='__main__':main()
