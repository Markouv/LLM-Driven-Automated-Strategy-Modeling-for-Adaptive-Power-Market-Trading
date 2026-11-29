"""Compare saved Gurobi and enumeration gate arithmetic after full completion."""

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

import pandas as pd
from run_fourteen_day_policy_experiment import OUT,BRANCHES,folder
from audit_full_policy_replay import read_json,write_json,require,close
from audit_fourteen_day_experiment import passes_gate


def compare():
    require(all((folder(b,s,w)/'completed.json').exists() for b in BRANCHES for s in range(1,51) for w in range(1,52)), 'Full completion before outcome comparison')
    rows=[]
    for b in BRANCHES:
        for s in range(1,51):
            for w in range(1,52):
                d=folder(b,s,w)
                v=_workspace.mapped_call(pd.read_csv, [0], d/'validation_daily.csv').set_index('date')
                c=_workspace.mapped_call(pd.read_csv, [0], d/'solver_comparison.csv').query("stage == 'validation'").set_index('date').loc[v.index]
                gurobi=v['gain_vs_fixed'].to_numpy()
                reference=gurobi-c['profit_difference_cny'].to_numpy()
                gate=read_json(d/'economic_acceptance.json')
                require(passes_gate(gurobi)==gate['passed'],'Saved gate arithmetic')
                rows.append(dict(branch=b,scenario_id=s,week=w,gurobi_passed=passes_gate(gurobi),enumeration_reference_passed=passes_gate(reference),
                    same_gate=passes_gate(gurobi)==passes_gate(reference),cumulative_gain_difference_cny=float((gurobi-reference).sum()),
                    maximum_day_gain_difference_cny=float(abs(gurobi-reference).max())))
    frame=pd.DataFrame(rows);frame.to_csv(OUT/'solver_gate_comparison.csv',index=False)
    report=dict(status='completed',updates=5100,same_gate_updates=int(frame.same_gate.sum()),different_gate_updates=int((~frame.same_gate).sum()),
        max_cumulative_gain_difference_cny=float(abs(frame.cumulative_gain_difference_cny).max()),
        max_daily_gain_difference_cny=float(frame.maximum_day_gain_difference_cny.max()),
        interpretation='Reference changes only the optimizer for the same frozen proposal and internal scenarios. It is not a new enumeration-authored adaptive rollout.',
        optimizer_calls=0,external_api_calls=0,original_results_modified=False)
    write_json(OUT/'solver_gate_comparison.json',report)
    return report

if __name__=='__main__':print(compare())
