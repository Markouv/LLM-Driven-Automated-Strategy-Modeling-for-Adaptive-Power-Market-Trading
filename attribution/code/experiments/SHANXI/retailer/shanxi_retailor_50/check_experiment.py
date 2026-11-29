"""Meaningful cross-checks before launching the long experiment."""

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

import json
import numpy as np
from scenarios import DEFAULT_RUN,generate_one,CONFIG,VARIABLES
from trading import load_strategy,ORIGINAL,parameters,settle,solve_sample_average,validate_decision,dispose

run=DEFAULT_RUN
truth=_workspace.mapped_call(np.load, [0], run/'truth.npz')['actual'];ref=json.loads((run/'reference.json').read_text())
a,meta,_=generate_one(truth,ref,'dev',1)
saved=_workspace.mapped_call(np.load, [0], run/'scenarios/dev/dev_001.npz')
assert np.array_equal(a['forecast'],saved['forecast'])
b,_,_=generate_one(truth,ref,'dev',2)
assert not np.array_equal(a['forecast'],b['forecast'])
assert sum(meta['durations'])==368 and min(meta['durations'])>=20 and max(meta['durations'])<=65
assert {e['event'] for e in meta['events']}=={f'E{i}' for i in range(1,8)}
assert all(any(e['variables']==[var] for e in meta['events']) for var in VARIABLES)
changed_truth=truth.copy();changed_truth[200:,:,0]*=1.1
changed,_,_=generate_one(changed_truth,ref,'dev',1)
assert np.array_equal(changed['forecast'][:200],a['forecast'][:200]),'Future truth altered past forecasts'

original=load_strategy(ORIGINAL/'strategy_old.py')
comparisons=[]
for day in [0,30,100,200,367]:
    forecast=a['forecast'][day]
    p=parameters(forecast)
    base=original(p);saa=solve_sample_average(p,forecast[None,:,:])
    validate_decision(base,p);validate_decision(saa,p)
    gap=abs(base['obj_value']-saa['obj_value'])
    assert gap<1e-4,max(gap,0)
    assert abs(settle(base,forecast)['profit']+base['obj_value'])<1e-4
    assert abs(settle(saa,forecast)['profit']+saa['obj_value'])<1e-4
    comparisons.append(dict(day=day,objective_difference=gap))
    dispose(base)
record=dict(scenario_repeatability=True,seed_diversity=True,durations_valid=True,
    all_single_variable_events_present=True,future_perturbation_does_not_change_past_forecasts=True,
    deterministic_equals_degenerate_stochastic=comparisons,
    original_settlement_equals_forecast_objective=True)
(run/'verification.json').write_text(json.dumps(record,indent=2))
print(json.dumps(record),flush=True)
