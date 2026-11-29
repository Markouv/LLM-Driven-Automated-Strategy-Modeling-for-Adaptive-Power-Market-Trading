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

import json,sys
Path = _workspace.WorkspacePath
from collections import defaultdict
from prepare import core_reason
d=json.loads((Path(__file__).parent/'records.json').read_text())[sys.argv[1]]
groups=defaultdict(list)
for u in d['units']:
    if u['model']!='gpt':groups[core_reason(u['record'].get('check_reason','')) or u['record']['description']].append(u)
start,end=map(int,sys.argv[2:4])
for i,(reason,units) in enumerate(groups.items(),1):
    if not start<=i<=end:continue
    print(f'G{i:03d} {reason}')
    for u in units:
        r=u['record'];rr=','.join(str(x) for x in sorted({x['round'] for x in u['instances']}))
        print(f"{u['id']} [r{rr}] {r['description']}")
        if r.get('calculation_method'):print(r['calculation_method'])
        print(r.get('math_expression',r.get('formulation','')))
