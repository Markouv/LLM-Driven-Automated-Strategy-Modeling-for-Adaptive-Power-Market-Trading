"""Root-only authorship bookkeeping; does not generate or evaluate strategies."""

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
from datetime import datetime
Path = _workspace.WorkspacePath
from zoneinfo import ZoneInfo
import shutil
from io_utils import OUT,folder,require,read_json,write_json

HERE=Path(__file__).resolve().parent

def manage(action,week,short,agent_prefix='/root'):
    require(1<=week<=52,'Known week required')
    branch={'with':'with_attribution','without':'without_attribution'}[short]
    directory=OUT/'author_assignments'
    if action=='register':
        dest=directory/f'week_{week:02d}_{short}.json'
        if dest.exists():
            old=read_json(dest)
            require(old['week']==week and old['branch']==branch,'Existing author assignment differs')
            return
        write_json(dest,dict(week=week,branch=branch,agent_task=f'{agent_prefix}/fire_w{week:02d}_{short}',
            fork_turns='none',model_override=None,reasoning_effort_override=None,
            task_template='author_task_template.txt',template_substitutions=dict(branch=branch,
            week=week,week02=f'{week:02d}',short=short),candidates_per_scenario=1,scenarios=50,
            python='python',assigned_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat()),frozen=True)
    else:
        require((directory/f'week_{week:02d}_{short}.json').exists(),'Register the actual author before archive')
        require(all((folder(branch,s,week)/'agent_decision.json').exists() for s in range(1,51)),
            'All50 submitted proposals required')
        source=HERE/f'fire_w{week:02d}_{short}.py'
        dest=OUT/'author_scripts'/source.name;dest.parent.mkdir(exist_ok=True)
        if dest.exists():require(dest.read_text()==source.read_text(),'Frozen author script changed')
        else:_workspace.mapped_call(shutil.copy2, [0, 1], source,dest)
        completed=directory/f'week_{week:02d}_{short}_completed.json'
        if not completed.exists():
            write_json(completed,dict(week=week,branch=branch,submitted_cases=50,author_script=str(dest),
                completed_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(),
                technical_problems_reported=False),frozen=True)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=['register','archive']);p.add_argument('week',type=int)
    p.add_argument('short',choices=['with','without','both'])
    p.add_argument('--agent-prefix',default='/root',help='Actual parent task path of the fresh author')
    a=p.parse_args()
    for short in (('without','with') if a.short=='both' else (a.short,)):
        manage(a.action,a.week,short,a.agent_prefix)
    print(f'Week {a.week}: author {a.action} complete ({a.short}).')
