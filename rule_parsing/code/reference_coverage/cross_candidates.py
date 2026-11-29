"""Retrieve cross-document candidates for inspection, never classify coverage."""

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
Path = _workspace.WorkspacePath
from prepare import tokens, similarity, core_reason

p=argparse.ArgumentParser()
p.add_argument("market")
p.add_argument("--doc")
p.add_argument("--min-score",type=float,default=.3)
p.add_argument("--limit",type=int,default=2)
p.add_argument("--start",type=int,default=1)
p.add_argument("--end",type=int,default=10000)
p.add_argument("--refs-only",action="store_true")
a=p.parse_args()
data=json.loads((Path(__file__).parent/"records.json").read_text())
docs={d:v for d,v in data.items() if v["market"]==a.market}
units={d+"::"+u["id"]:u for d,v in docs.items() for u in v["units"]}
refs={d+"::"+r["id"]:units[d+"::"+r["unit"]] for d,v in docs.items() for r in v["references"]}
pool=refs if a.refs_only else {k:v for k,v in units.items() if v["model"]!="gpt"}
def body(u):
 r=u["record"]
 return r["description"]+" "+r.get("calculation_method","")
pool_tokens={k:tokens(body(u)) for k,u in pool.items()}
for rid,u in refs.items():
 if a.doc and rid.split("::")[0]!=a.doc:continue
 n=int(rid.split("::R")[1])
 if not a.start<=n<=a.end:continue
 rt=tokens(body(u));candidates=[]
 for uid,v in pool.items():
  if uid.split("::")[0]==rid.split("::")[0]:continue
  s=similarity(rt,pool_tokens[uid])
  if s>=a.min_score:candidates.append((s,uid,v))
 if candidates:
  print(rid+": "+body(u))
  for s,uid,v in sorted(candidates,key=lambda z:z[0],reverse=True)[:a.limit]:
   print(f"  {s:.2f} {uid}: {body(v)}")
