"""Physical, cash, oracle and nonanticipation checks on the shared executor."""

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
import time
import numpy as np
import model

ROOT=_workspace.WorkspacePath(_workspace.PROJECT_ROOT)
OUT=(ROOT / _workspace.resolve_path('code/attribution/results/PJM/storage_pv/supporting/model_validation'))
DATA=(ROOT / _workspace.resolve_path('code/data/scenarios/PJM/storage_pv/scenario_review_v1'))


def run():
    OUT.mkdir(parents=True,exist_ok=True)
    z=_workspace.mapped_call(np.load, [0], DATA/'truth.npz');f=_workspace.mapped_call(np.load, [0], DATA/'scenarios/formal/formal_001.npz')
    actual={k:z[k][7].copy() for k in model.KEYS}
    forecast={k:f[k][7].copy() for k in model.KEYS}
    scenarios=[]
    d=model.fixed_distribution(forecast)
    r=model.run_day(forecast,actual,d)
    g=model.run_groundtruth(actual)
    assert r['profit']<=g['profit']+1e-5
    scenarios.append(dict(case='existing_scene001_june08_point',seconds=r['solver']['elapsed_seconds'],
        physical=r['physical_check'],oracle_bound_passed=True))
    # A same-input replay and an explicit empty effective-input replacement must
    # reproduce decisions and settlement, including the actual within-day state.
    model.clear_caches()
    replay=model.run_day(forecast,actual,d,overrides={})
    assert replay['actions']==r['actions'] and replay['profit']==r['profit']
    # Settled prices cannot affect a predictive method's actions.
    prices_changed={k:v.copy() for k,v in actual.items()}
    prices_changed['da_price']+=1234
    prices_changed['rt_price']=prices_changed['rt_price'][::-1]-2000
    p=model.run_day(forecast,prices_changed,d)
    assert p['actions']==r['actions']
    # Future actual PV cannot influence earlier actions, while the current interval
    # is deliberately observable. Inspect decisions only before the first change.
    future_changed={k:v.copy() for k,v in actual.items()}
    future_changed['rt_pv'][24:]=1-future_changed['rt_pv'][24:]
    p=model.run_day(forecast,future_changed,d)
    for key in ['charge','discharge','pv_used','net_injection','energy']:
        assert np.allclose(p['actions'][key][:24],r['actions'][key][:24],atol=1e-7)
    # Independent arithmetic, not an internal optimization objective.
    ac=r['actions']; q=np.repeat(ac['da_commitment'],2)
    cash=sum(float(actual['da_price'][h])*ac['da_commitment'][h] for h in range(24))
    cash+=sum(.5*float(actual['rt_price'][h])*(ac['net_injection'][h]-q[h])
             -1.25*(ac['charge'][h]+ac['discharge'][h]) for h in range(48))
    assert abs(cash-r['profit'])<1e-6
    # Seven internally correlated complete-day residual scenarios and risk, with
    # actual PV common at every first action. No realized outcome chooses a policy.
    residuals={k:(z[k][:7]-f[k][:7]) for k in model.KEYS}
    for mode,risk in [('physical',0),('spread',.2)]:
        ds=dict(center={k:v.tolist() for k,v in forecast.items()},
            residuals={k:v.tolist() for k,v in residuals.items()},weights=[1/7]*7,
            options=dict(da_mode=mode,risk_weight=risk,risk_alpha=.8,
                throughput_penalty=.25,soc_target=[30.]*48,soc_penalty=.02))
        p=model.run_day(forecast,actual,ds)
        assert p['profit']<=g['profit']+1e-5
        scenarios.append(dict(case=f'seven_scenarios_{mode}_risk_{risk}',
            seconds=p['solver']['elapsed_seconds'],physical=p['physical_check'],
            maximum_gap=max([p['solver']['da']['absolute_gap']]+[v['absolute_gap'] for v in p['solver']['rt']]),
            oracle_bound_passed=True))
    for name,pv,prices in [
        ('zero_solar_negative_prices',np.zeros(48),np.full(48,-100.)),
        ('peak_solar_alternating_extreme_prices',np.ones(48),np.tile([-1000.,2000.],24))]:
        a=dict(da_pv=pv.reshape(24,2).mean(1),rt_pv=pv,
               da_price=prices.reshape(24,2).mean(1),rt_price=prices)
        d=model.fixed_distribution(a);p=model.run_day(a,a,d);g=model.run_groundtruth(a)
        assert p['profit']<=g['profit']+1e-5
        scenarios.append(dict(case=name,seconds=p['solver']['elapsed_seconds'],
            physical=p['physical_check'],oracle_bound_passed=True))
    report=dict(status='passed',model_version=model.MODEL_VERSION,
        empty_override_exact=True,settled_price_nonanticipation=True,
        future_PV_nonanticipation=True,independent_cash_recomputed=True,
        every_case_oracle_upper_bound=True,tests=scenarios,
        note='Technical checks use preselected cases; no strategy proposals generated or ranked.')
    (OUT/'model_validation.json').write_text(json.dumps(report,indent=2)+'\n')
    (OUT/'model_protocol.json').write_text(json.dumps(model.protocol(),indent=2)+'\n')
    print(json.dumps(dict(status='passed',seconds_by_case={v['case']:v['seconds'] for v in scenarios})),flush=True)


if __name__=='__main__':
    run()
