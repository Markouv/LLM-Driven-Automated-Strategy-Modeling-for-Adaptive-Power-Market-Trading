"""Local records for the Shanxi fire experiment; no external clients."""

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
import json
import numpy as np

ROOT = _workspace.WorkspacePath(_workspace.PROJECT_ROOT)
BASE = (ROOT / _workspace.resolve_path('code/attribution/results/SHANXI/thermal/supporting'))
DATA = BASE/'scenarios_v1'
OUT = BASE/'agent_seven_day_v1'
import os as _run_environment
if _run_environment.environ.get('APEN_EXPERIMENT_OUTPUT'):
    OUT = Path(_run_environment.environ['APEN_EXPERIMENT_OUTPUT']).resolve()
BRANCHES = ('without_attribution','with_attribution')
COMPONENTS = ('Pi_DA','Pi_RT','Pi_FR','Pi_comp','C_gen','C_start','C_NL_total')

def require(condition, message):
    if not condition: raise AssertionError(message)

def read_json(path):
    return json.loads(Path(path).read_text())

def serializable(x):
    if isinstance(x,np.ndarray): return x.tolist()
    if isinstance(x,np.generic): return x.item()
    if isinstance(x,Path): return str(x)
    raise TypeError(type(x).__name__)

def write_json(path, value, frozen=False):
    path=Path(path)
    payload=json.dumps(value,ensure_ascii=False,indent=2,default=serializable,allow_nan=False)
    if frozen and path.exists():
        require(json.loads(path.read_text())==json.loads(payload),f'Frozen record differs: {path}')
        return
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_name(path.name+'.writing')
    tmp.write_text(payload)
    tmp.replace(path)

def folder(branch,sid,week):
    require(branch in BRANCHES,'Unknown branch')
    require(1<=sid<=50 and 1<=week<=52,'Unknown scenario/week')
    return OUT/branch/f'{sid:03d}'/f'week_{week:02d}'

def indices(week):
    require(1<=week<=52,'Week must be 1..52')
    return 7*week,min(7*week+7,368)
