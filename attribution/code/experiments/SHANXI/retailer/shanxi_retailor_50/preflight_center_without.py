"""Static check of explicitly authored drafts; never selects policy expressions."""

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

import ast,sys
Path = _workspace.WorkspacePath
from run_full_agent_replay import folder
week=int(sys.argv[1]);p=Path(__file__).with_name(f'full_agent_w{week:02}_without.py')
tree=ast.parse(p.read_text());unchanged=[];seen=[]
for n in ast.walk(tree):
    if not isinstance(n,ast.Call) or not isinstance(n.func,ast.Name) or n.func.id!='C':continue
    i,e,f=map(ast.literal_eval,n.args[:3]);seen.append(i)
    old=(len(n.args)>3 and isinstance(n.args[3],ast.Constant) and n.args[3].value is True) or any(k.arg=='old' and ast.literal_eval(k.value) for k in n.keywords)
    src=(folder('without_attribution',i,week)/('previous_proposal.py' if old else 'previous_strategy.py')).read_text()
    same=[]
    for k,v in f.items():
        target=f'current[None,:,0]*({v})' if k==0 else f'current[None,:,{k}]+({v})'
        same.append(f'x[:,:,{k}]=x[:,:,{k}]-x[:,:,{k}].mean(0)+{target}' in src)
    has_edits=any(k.arg=='edits' for k in n.keywords) or len(n.args)>3 and not isinstance(n.args[3],ast.Constant)
    if all(same) and not has_edits:unchanged.append(i)
assert len(seen)==len(set(seen)), 'Repeated explicit case'
print('center drafts:',len(seen),'unchanged:',unchanged)
sys.exit(bool(unchanged))
