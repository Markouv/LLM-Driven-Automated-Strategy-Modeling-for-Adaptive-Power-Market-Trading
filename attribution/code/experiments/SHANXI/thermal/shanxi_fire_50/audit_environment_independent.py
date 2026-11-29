"""Independent, deterministic checks of the common Fire market environment.

No formal experiment, strategy generation, model API or optimizer is called.
The reference arithmetic below deliberately does not call model.clear/settle.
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
import json
import math
import numpy as np

import model

ROOT=_workspace.WorkspacePath(_workspace.PROJECT_ROOT)
DEST=(ROOT / _workspace.resolve_path('code/attribution/results/SHANXI/thermal/supporting/model_validation'))


def reference(decision, actual):
    quotes=list(map(float,decision['c_E']))
    online=list(map(int,decision['u']))
    participation=list(map(int,decision['x']))
    length=sum(online)
    bounds=((0,6),(6,12),(12,16),(16,21),(21,24))
    fr=[9*45*1.25,10*65*1.30,13*80*1.35,14*90*1.35,9*55*1.25]
    money={k:0. for k in ('Pi_DA','Pi_RT','Pi_FR','Pi_comp','C_gen','C_start','C_NL_total')}
    money['Pi_FR']=sum(fr[s]*participation[s] for s in range(5))
    output=[];marginal=[]
    for h,(load,day_ahead,real_time) in enumerate(actual):
        period=next(s for s,(start,end) in enumerate(bounds) if start<=h<end)
        if not online[h]:output.append(0.);marginal.append(0.);continue
        accepted=sum(1 for quote in quotes if day_ahead-quote+1e-9>=.01)
        power=90+21*accepted
        price=quotes[min(accepted,9)]
        if length<24 and h==length-1:power=90.;price=quotes[0]
        output.append(power);marginal.append(price)
        money['Pi_DA']+=day_ahead*power
        money['Pi_RT']+=real_time*(load-power)
        if participation[period]:
            if load>=power:money['Pi_comp']+=(load-power)*max(min(price,398.4)-real_time,0.)
            else:money['Pi_comp']+=(power-load)*max(real_time-max(price,282.2),0.)
        money['C_gen']+=225*90+260*(load-90)
        money['C_NL_total']+=15000.
    money['profit']=sum(money[k] for k in ('Pi_DA','Pi_RT','Pi_FR','Pi_comp'))-sum(money[k] for k in ('C_gen','C_start','C_NL_total'))
    return money,np.array(output),np.array(marginal)


def decision(length,quotes,all_eligible=True):
    return dict(c_E=list(quotes),u=[1]*length+[0]*(24-length),
        x=[int(all_eligible and length>=end) for end in (6,12,16,21,24)],r_up=[0.]*5,r_dn=[0.]*5,
        v=[0]*24,w=[int(h==length and length<24) for h in range(24)])


def main():
    rng=np.random.default_rng(2026112407)
    quote_sets=[np.zeros(10),np.full(10,1500.),np.array([0.,.01,100.,282.2,300.,398.4,500.,1000.,1499.99,1500.])]
    quote_sets += [np.sort(rng.integers(0,150001,size=10))*.01 for _ in range(25)]
    price_sets=[np.zeros(24),np.full(24,.01),np.full(24,1500.),np.full(24,1500.01),np.full(24,2879.711181)]
    price_sets += [rng.uniform(-1,2900,24) for _ in range(6)]
    tested=0;max_cost_error=0.;max_output_error=0.;forced=0;rejected=[]
    for length in model.ONLINE_LENGTHS:
        for quotes in quote_sets:
            for prices in price_sets:
                for active in (False,True):
                    d=decision(length,quotes,active)
                    actual=np.column_stack([rng.uniform(90,300,24),prices,rng.uniform(-100,3000,24)])
                    expected,p,c=reference(d,actual)
                    found=model.settle(d,actual)
                    for key,val in expected.items():max_cost_error=max(max_cost_error,abs(val-found[key]))
                    max_output_error=max(max_output_error,float(np.max(abs(p-np.asarray(found['p'])))),float(np.max(abs(c-np.asarray(found['c_marginal'])))))
                    assert max(found['clearing']['constraint_violations'].values())<1e-7
                    if length<24:
                        assert found['p'][length-1]==90 and found['c_marginal'][length-1]==quotes[0]
                        forced+=1
                    if not active:assert found['Pi_FR']==0 and found['Pi_comp']==0
                    # Poison all strategy-provided dispatch data: settlement must recompute.
                    poisoned=dict(d,p=[300.]*24,p_rt=[300.]*24,c_marginal=[1500.]*24,profit=1e30)
                    assert model.settle(poisoned,actual)['profit']==found['profit']
                    tested+=1
    for length in (0,17,18,19,20,21,22,23):
        try:model.validate_decision(decision(length,[300.]*10))
        except ValueError:rejected.append(length)
        else:raise AssertionError(f'Invalid length accepted: {length}')
    assert rejected==[0,17,18,19,20,21,22,23]
    assert max_cost_error<1e-7 and max_output_error<1e-8
    # Explicit epsilon boundaries, including equality and a sub-cent market price.
    d=decision(24,[300.]*10)
    boundaries=[]
    for da in [299.99,300.,300.009,300.01,300.0101]:
        cleared=model.clear(d,np.full(24,da))['p'][0]
        expected=300. if da-300+1e-9>=.01 else 90.
        assert cleared==expected
        boundaries.append(dict(DA=da,bid=300.,cleared_MW=cleared))
    constant=dict(x=model.protocol(),frequency_full_day_payment=float(np.sum(model.FR_PAYMENT)))
    assert abs(constant['frequency_full_day_payment']-5075)<1e-8
    record=dict(status='passed',model_version=model.MODEL_VERSION,independent_cases=tested,
        forced_shutdown_precursor_cases=forced,max_money_error_cny=max_cost_error,
        max_dispatch_or_marginal_error=max_output_error,invalid_prefixes_rejected=rejected,
        explicit_epsilon_boundaries=boundaries,full_day_frequency_payment_cny=5075.,
        poisoned_result_fields_ignored=True,optimizer_calls=0,external_api_calls=0,
        interpretation='DA dispatch obeys the common commitment/ramp domain; RT delivery remains exogenous Q*u proxy, not a complete RT dispatch/ramp model.',
        source=str(Path(__file__).resolve()))
    DEST.mkdir(exist_ok=True,parents=True)
    (DEST/'independent_environment_review.json').write_text(json.dumps(record,ensure_ascii=False,indent=2))
    print(json.dumps(record,ensure_ascii=False,indent=2))


if __name__=='__main__':main()
