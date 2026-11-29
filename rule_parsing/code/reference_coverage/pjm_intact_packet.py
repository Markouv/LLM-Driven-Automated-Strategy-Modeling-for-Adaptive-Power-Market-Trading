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

import runpy,sys,json,re
x=runpy.run_path(str(_workspace.WorkspacePath(__file__).with_name('pjm_intact_annotations.py')));S=x['S'];C=x['C']
sel=[(k,v) for k,v in C.items() if all(not u.startswith(('pjm_m10_clean::','pjm_m12_clean::')) for u in v['units'])]
if sys.argv[1].startswith('C'):sel=[(k,C[k]) for k in sys.argv[1:]]
else:sel=sel[int(sys.argv[1]):int(sys.argv[2])]
for k,v in sel:
 print('\n'+k+' '+','.join(a.replace('pjm:','') for a in v['signature']))
 for u in v['units']:
  g=S[u]['generated'];print(u.replace('pjm_m11_clean_part','11p').replace('pjm_m15_clean_part','15p'))
  for field in ['description','calculation_method','math_expression']:
   if g.get(field):print(field[0]+': '+g[field].split('Notation definitions:')[0].replace('\n',' '))
