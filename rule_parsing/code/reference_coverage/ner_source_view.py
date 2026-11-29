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
x=json.loads((Path(__file__).parent/'records.json').read_text())[sys.argv[1]]
g=defaultdict(list)
for u in x['units']:
 if u['model']!='gpt':g[core_reason(u['record'].get('check_reason',''))or u['record']['description']].append(u)
for n,(reason,us)in enumerate(g.items(),1):
 if not int(sys.argv[2])<=n<=int(sys.argv[3]):continue
 print('G%03d'%n,', '.join(u['id']for u in us))
 print(us[0]['record'].get('check_reason',us[0]['record']['description']))
