"""Offline equivalence and chronological-validation checks for the revision."""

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
import numpy as np

from economic_revision import (RULES, FIXED, ROLLING, model_outcomes, solve_joint_outcomes,
    solve_policy, build_week, monetary_attribution, propose_candidates)
from scenarios import DEFAULT_RUN
from trading import (ORIGINAL, load_strategy, parameters, solve_sample_average,
    validate_decision, settle, dispose)


def main():
    actual=_workspace.mapped_call(np.load, [0], DEFAULT_RUN/'truth.npz')['actual'][:7]
    dates=_workspace.mapped_call(np.load, [0], DEFAULT_RUN/'truth.npz')['dates'][:7]
    old=load_strategy((ORIGINAL/'strategy_old.py').read_text())
    checked=0;max_profit_error=0.;max_objective_error=0.
    for sid in (1,21,41):
        forecast=_workspace.mapped_call(np.load, [0], DEFAULT_RUN/f'scenarios/formal/formal_{sid:03d}.npz')['forecast'][:7]
        for day in range(7):
            p=parameters(forecast[day]);original=old(p)
            revised=solve_policy(FIXED,forecast[day],forecast[:day],actual[:day])
            try:
                validate_decision(revised,p)
                error=abs(settle(original,actual[day])['profit']-settle(revised,actual[day])['profit'])
                assert error<1e-4;max_profit_error=max(max_profit_error,error)
            finally:dispose(original)
            if day:
                for spec in [ROLLING,dict(name='calibrated',family='calibrated_joint',columns=[0,2])]:
                    outcomes=model_outcomes(spec,forecast[day],forecast[:day],actual[:day])
                    solver=solve_sample_average(p,outcomes)
                    exact=solve_joint_outcomes(forecast[day],p['bid_quantity_upper_bound'],outcomes)
                    error=abs(solver['obj_value']-exact['obj_value'])
                    assert error<1e-4;max_objective_error=max(max_objective_error,error);checked+=1
        f_copy,a_copy=forecast.copy(),actual.copy()
        bundle=build_week(forecast,actual,dates)
        assert np.array_equal(forecast,f_copy) and np.array_equal(actual,a_copy),'Input arrays mutated'
        assert all(r['history_days'] in (3,4,5,6) and r['last_history_date']<r['date']
                   for r in bundle['acceptance']['daily_validation'])
        changed=actual.copy();changed[3:]*=1.2
        proposal=monetary_attribution(forecast[:3],changed[:3],dates[:3])
        assert propose_candidates(proposal)[0]==bundle['candidates'],'Validation outcomes entered candidate proposal'
        full=bundle['historical_attribution']
        assert abs(sum(full['monetary_contributions_cny'].values())-full['total_decision_regret_cny'])<1e-4
    # A known positive-spread trading opportunity must not become an implicit
    # hard 0.55-load cap: the true 0.9 marginal penalty still permits gains.
    current=np.tile([100.,300.,400.],(24,1))
    result=solve_policy(FIXED,current,np.empty((0,24,3)),np.empty((0,24,3)))
    assert np.allclose(result['Q_bid'],108.)
    # Stress the fixed bid-price clearing indicator, zero spread and quantity cap.
    outcomes=np.stack([np.tile([100.,2100.,2200.],(24,1)),
                       np.tile([120.,1900.,1800.],(24,1)),
                       np.tile([80.,1500.,1500.],(24,1))])
    p=parameters(current);solver=solve_sample_average(p,outcomes)
    exact=solve_joint_outcomes(current,p['bid_quantity_upper_bound'],outcomes)
    assert abs(solver['obj_value']-exact['obj_value'])<1e-4;checked+=1
    output=dict(status='passed',gurobi_joint_objective_checks=checked,original_point_replay_days=21,
        maximum_objective_difference_cny=float(max_objective_error),maximum_profit_difference_cny=float(max_profit_error),
        monetary_attribution_additivity=True,proposal_excludes_validation_outcomes=True,
        validation_history_strictly_prior=True,no_input_mutation=True,positive_spread_marginal_profit=True,
        external_api_calls=0,rules=RULES)
    path=DEFAULT_RUN/'offline_revision_validation.json';path.write_text(json.dumps(output,indent=2))
    print(json.dumps(output,indent=2))


if __name__=='__main__':main()
