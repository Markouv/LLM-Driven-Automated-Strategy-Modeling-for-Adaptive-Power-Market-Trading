"""Local sequential experiment controller; waits for explicit proposal generator proposals."""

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

from datetime import datetime
Path = _workspace.WorkspacePath
import argparse
import json
import time
import traceback
from zoneinfo import ZoneInfo
from io_utils import OUT,BRANCHES,write_json,folder
from runner import initialize,pool_run,groundtruth_record,baseline_one,prepare,evaluate

def state(stage,**extra):
    row=dict(stage=stage,updated_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(),external_api_calls=0,**extra)
    write_json(OUT/'controller_state.json',row)
    print(json.dumps(row,ensure_ascii=False),flush=True)

def run(workers):
    initialize()
    state('groundtruth',workers=workers)
    pool_run(groundtruth_record,range(368),workers)
    write_json(OUT/'baselines'/'groundtruth_completed.json',dict(days=368,scored_days=361),frozen=True)
    state('baselines',workers=workers)
    pool_run(baseline_one,range(1,51),workers)
    write_json(OUT/'baselines'/'all_baselines_completed.json',dict(scenarios=50,fixed_days=368,rolling_days=361),frozen=True)
    for week in range(1,53):
        if all((folder(b,s,week)/'completed.json').exists() for b in BRANCHES for s in range(1,51)):continue
        state('preparing',week=week,workers=workers)
        prepare(week,workers)
        state('awaiting_proposals',week=week,prepared_cases=100)
        while True:
            submitted=sum((folder(b,s,week)/'proposal.py').exists() and (folder(b,s,week)/'agent_decision.json').exists() for b in BRANCHES for s in range(1,51))
            if submitted==100:break
            time.sleep(5)
        state('evaluating',week=week,frozen_proposals=100)
        evaluate(week,workers)
        state('week_complete',week=week,completed_updates=week*100)
    state('all_trading_completed',completed_updates=5200)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--workers',type=int,default=4);args=p.parse_args()
    try:run(args.workers)
    except BaseException as exc:
        state('error',error_type=type(exc).__name__,error=str(exc),traceback=traceback.format_exc())
        raise
