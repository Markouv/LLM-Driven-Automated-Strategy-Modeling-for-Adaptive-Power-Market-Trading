"""Archive completed author contexts without reading economic outcomes."""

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
import shutil
from run_fourteen_day_agent_experiment import OUT,HERE,BRANCHES,folder,count
from audit_full_agent_replay import read_json,write_json,require


def archive():
    initial=read_json(OUT/'initial_author_contexts.json')
    rows=[];scripts=[]
    source=OUT/'author_source_snapshot';source.mkdir(exist_ok=True)
    for branch in BRANCHES:
        current=initial[branch]
        for week in range(1,52):
            handoff=OUT/'author_context_handoffs'/f'{branch}_week_{week:02d}.json'
            if not handoff.exists():break
            row=read_json(handoff)
            require(row['branch']==branch and row['completed_week']==week,'Author context identity')
            require(row['current_agent']==current,'Fresh author context chain')
            require(row['fork_turns']=='none' and row['same_inherited_configuration'] is True,'Author configuration')
            require(row['scenario_ids']==list(range(1,51)) and row['external_api_calls']==0,'Author scope')
            require(row['next_week']==(week+1 if week<51 else None),'Next week')
            require(bool(row['next_agent'])==(week<51),'Final context terminal state')
            require(count(branch,week,'proposal.py')==count(branch,week,'agent_decision.json')==50,'Fifty frozen proposals')
            suffix='without' if branch=='without_attribution' else 'with'
            script=HERE/f'fourteen_day_w{week:02d}_{suffix}.py'
            require(script.exists(),'Explicit per-case author script')
            target=source/script.name
            if target.exists():require(target.read_bytes()==script.read_bytes(),'Archived author script unchanged')
            else:_workspace.mapped_call(shutil.copy2, [0, 1], script,target)
            rows.append(row);scripts.append(script.name);current=row['next_agent']
    require(len({r['current_agent'] for r in rows})==len(rows),'Unique fresh branch-week author contexts')
    payload=dict(status='complete' if len(rows)==102 else 'in_progress',contexts=len(rows),submitted_proposals=len(rows)*50,
        source_scripts=scripts,registry=rows,fork_turns='none',same_inherited_configuration=True,external_api_calls=0,
        limitations='Single proposal budget and recorded model configuration; not equal hidden reasoning token budgets.')
    write_json(OUT/'author_context_registry.json',payload)
    for name in ['FOURTEEN_DAY_AUTHOR_PROTOCOL.txt','FOURTEEN_DAY_AUTHOR_HANDOFF.txt','FOURTEEN_DAY_REPRODUCTION.txt','archive_fourteen_provenance.py']:
        target=OUT/'source_snapshot'/name
        if not target.exists():_workspace.mapped_call(shutil.copy2, [0, 1], HERE/name,target)
    return dict(contexts=len(rows),archived_scripts=len(scripts),submitted_proposals=len(rows)*50)

if __name__=='__main__':print(archive())
