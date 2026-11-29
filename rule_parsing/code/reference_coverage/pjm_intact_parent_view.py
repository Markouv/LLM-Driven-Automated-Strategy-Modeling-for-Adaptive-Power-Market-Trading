"""Read-only packets for the M10/M12 whole-record grouping audit."""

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

import json, sys
Path = _workspace.WorkspacePath
from collections import defaultdict
P = _workspace.WorkspacePath(_workspace.resolve_path('code/rule_parsing/results/coverage/current'))
S = json.loads((P / 'source_instances.json').read_text())['units']
U = json.loads((P / 'pjm_union_review.json').read_text())
us = defaultdict(set)
for a in U['atoms']:
    for e in a['evidence']:
        if 3 in e['rounds']:
            us[e['unit']].add(a['id'])
by = defaultdict(list)
for uid, ids in us.items():
    by[tuple(sorted(ids))].append(uid)
C = {f'C{i:04d}': {'signature': k, 'units': sorted(ids)}
     for i, (k, ids) in enumerate(sorted(by.items()), 1)}
for query in sys.argv[1:]:
    matches = [(k, v) for k, v in C.items()
               if k == query or 'pjm:' + query in v['signature']
               or any(query in uid for uid in v['units'])]
    for key, group in matches:
        print('\n', key, ','.join(group['signature']))
        for uid in group['units']:
            if '::' in query and query not in uid:
                continue
            rec = S[uid]
            print(uid)
            for field, value in rec['generated'].items():
                if field in ('description', 'calculation_method', 'math_expression', 'formulation'):
                    print(field + ':', str(value).split('Notation definitions:')[0])
