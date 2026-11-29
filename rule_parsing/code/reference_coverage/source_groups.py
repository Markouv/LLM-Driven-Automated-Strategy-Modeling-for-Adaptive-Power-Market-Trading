"""Candidate packets grouped by human source-rule explanations; no automatic decisions."""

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
import re
from collections import defaultdict
Path = _workspace.WorkspacePath
from prepare import core_reason, tokens, similarity

OUT = _workspace.WorkspacePath(_workspace.resolve_path('code/rule_parsing/results/coverage/current'))
SOURCE = json.loads((OUT / "source_instances.json").read_text())
family_reasons = {}
for uid, u in SOURCE["units"].items():
    reasons = [i["check_reason"] for i in u["instances"] if i["check_reason"]]
    if reasons:
        family_reasons[re.sub(r"\.v[123]$", "", uid)] = reasons[0]
groups, unit_group, doc_counter = {}, {}, defaultdict(int)
keys = {}
for uid, u in SOURCE["units"].items():
    if u["model"] == "gpt":
        continue
    doc = uid.split("::")[0]
    reasons = [i["check_reason"] for i in u["instances"] if i["check_reason"]]
    reason = reasons[0] if reasons else family_reasons.get(re.sub(r"\.v[123]$", "", uid), "")
    body = core_reason(reason) if reason else u["generated"]["description"]
    key = (doc, body)
    if key not in keys:
        doc_counter[doc] += 1
        gid = doc + f"::S{doc_counter[doc]:03d}"
        keys[key] = gid
        groups[gid] = {"document": doc, "reason": reason or body, "core_reason": body,
                       "units": [], "prior_references": [], "annotation_inferred_units": []}
    gid = keys[key]
    groups[gid]["units"].append(uid)
    if not reasons:
        groups[gid]["annotation_inferred_units"].append(uid)
    unit_group[uid] = gid
for name in ["ner_review", "parent_review", "pjm_review", "shanxi_review"]:
    old = json.loads((OUT / (name + ".json")).read_text())
    for m in old["matches"]:
        for alt in m["alternatives"]:
            for uid in alt:
                if uid in unit_group:
                    refs = groups[unit_group[uid]]["prior_references"]
                    if m["reference"] not in refs:
                        refs.append(m["reference"])
for g in groups.values():
    g["prior_references"].sort()
(OUT / "source_groups.json").write_text(json.dumps(groups, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("document");p.add_argument("--start",type=int,default=1);p.add_argument("--end",type=int,default=10000)
    p.add_argument("--unanchored",action="store_true");p.add_argument("--candidates",type=int,default=3)
    p.add_argument("--units",action="store_true");p.add_argument("--refs",action="store_true")
    a=p.parse_args()
    refs={rid:core_reason(r["check_reason"]) for rid,r in SOURCE["references"].items() if rid.startswith(a.document+"::")}
    if a.refs:
        for rid, reason in refs.items():
            if a.start<=int(rid.split("::R")[1])<=a.end:print(rid.split("::")[1]+": "+reason)
    else:
        rt={r:tokens(t) for r,t in refs.items()}
        for gid,g in groups.items():
            if g["document"]!=a.document or not a.start<=int(gid.split("::S")[1])<=a.end:continue
            if a.unanchored and g["prior_references"]:continue
            print(gid.split("::")[1]+": "+g["reason"])
            print("  prior:"," ".join(r.replace(a.document+"::","") for r in g["prior_references"]))
            if a.units:
                for uid in g["units"]:print("  "+uid.split("::")[1]+": "+SOURCE["units"][uid]["generated"]["description"])
            nearest=sorted(refs,key=lambda r:similarity(tokens(g["core_reason"]),rt[r]),reverse=True)
            for r in [r for r in nearest if r not in g["prior_references"]][:a.candidates]:print("  ? "+r.split("::")[1]+": "+refs[r])
