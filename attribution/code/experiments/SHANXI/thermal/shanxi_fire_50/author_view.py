"""Compact view of one authorized branch-week's historical author packets.

Only summarizes pre-proposal records.  It never reads validation, deployment,
the other branch, the full-year data, or any scenario-generation metadata.
It does not select or generate policies.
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

import argparse
import json
import numpy as np
from io_utils import BRANCHES,folder,read_json,COMPONENTS

def compact(value):
    if isinstance(value,dict):return {k:compact(v) for k,v in value.items()}
    if isinstance(value,(list,tuple)):return [compact(v) for v in value]
    if isinstance(value,(float,np.floating)):return round(float(value),3)
    if isinstance(value,np.ndarray):return compact(value.tolist())
    return value

def view(branch,week,sid,source=False):
    p=folder(branch,sid,week)
    ready=read_json(p/'authoring_ready.json')
    if not ready['ready']:raise ValueError('Author packet not ready')
    packet=read_json(p/'agent_input.json')
    feedback=packet['realized_trading_feedback']
    row=dict(sid=sid,week=week,branch=branch,information_end=packet['proposal_information_end'],
        previous_accepted=packet['previous_accepted'],errors=packet['ordinary_forecast_feedback'],
        realized_daily_profit=[r['profit'] for r in feedback],
        realized_three_day_components={k:sum(r[k] for r in feedback) for k in COMPONENTS})
    if branch=='with_attribution':
        report=read_json(p/'attribution_report.json')
        row[_workspace.resolve_path('code/attribution/code/llm/attribution')]=dict(total=report['monetary_contributions_cny'],
            daily=[r['monetary_contributions_cny'] for r in report['daily']],
            components={k:{v:sum(r['contribution_by_component_cny'][k][v] for r in report['daily'])
                for v in ('Q','DA','RT')} for k in COMPONENTS},
            current_policy_sensitivity=report['current_policy_diagnostics']['contributions_cny'])
    if source:
        row['previous_strategy']=(p/'previous_strategy.py').read_text()
        row['previous_proposal']=(p/'previous_proposal.py').read_text()
    return compact(row)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('branch',choices=BRANCHES);p.add_argument('week',type=int)
    p.add_argument('--first',type=int,default=1);p.add_argument('--last',type=int,default=50)
    p.add_argument('--source',action='store_true');args=p.parse_args()
    for sid in range(args.first,args.last+1):
        print(json.dumps(view(args.branch,args.week,sid,args.source),ensure_ascii=False))
