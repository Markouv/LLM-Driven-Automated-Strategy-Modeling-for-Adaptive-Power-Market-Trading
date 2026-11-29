"""Print bounded evidence packets for semantic review; no automated labels."""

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
from collections import defaultdict
Path = _workspace.WorkspacePath
from prepare import core_reason, tokens, similarity

parser = argparse.ArgumentParser()
parser.add_argument("document")
parser.add_argument("--mode", choices=["refs", "groups", "units", "duplicates"], default="refs")
parser.add_argument("--start", type=int, default=1)
parser.add_argument("--end", type=int, default=10000)
parser.add_argument("--ids", default="")
parser.add_argument("--full", action="store_true")
parser.add_argument("--candidates", type=int, default=4)
args = parser.parse_args()
data = json.loads((Path(__file__).parent / "records.json").read_text())[args.document]
by_id = {u["id"]: u for u in data["units"]}
refs = {r["id"]: by_id[r["unit"]] for r in data["references"]}


def brief(u):
    r = u["record"]
    return core_reason(r.get("check_reason", "")) or r["description"]


def detail(u):
    r = u["record"]
    rounds = sorted({i["round"] for i in u["instances"]})
    text = f"{u['id']} [yes rounds {','.join(map(str, rounds))}]\n{r['description']}"
    if args.full:
        text += "\n" + r.get("calculation_method", "") + "\n" + r.get("math_expression", r.get("formulation", ""))
    return text


if args.mode == "refs":
    for i, (rid, u) in enumerate(refs.items(), 1):
        if args.start <= i <= args.end:
            print(f"{rid} ({u['id']}): {brief(u)}")
            if args.full:
                print(detail(u))
elif args.mode == "units":
    requested = set(args.ids.split(","))
    for u in data["units"]:
        if u["id"] in requested:
            print(detail(u))
            print(u["record"].get("check_reason", ""))
elif args.mode == "groups":
    groups = defaultdict(list)
    for u in data["units"]:
        if u["model"] != "gpt":
            groups[brief(u)].append(u)
    ref_tokens = {rid: tokens(brief(u)) for rid, u in refs.items()}
    for index, (reason, units) in enumerate(groups.items(), 1):
        if not args.start <= index <= args.end:
            continue
        print(f"G{index:03d}: {reason}")
        for u in units:
            print(detail(u))
        candidates = sorted(refs, key=lambda rid: similarity(tokens(reason), ref_tokens[rid]), reverse=True)[:args.candidates]
        for rid in candidates:
            print(f"  -> {rid}: {brief(refs[rid])}")
elif args.mode == "duplicates":
    seen = set()
    ref_tokens = {rid: tokens(brief(u)) for rid, u in refs.items()}
    for rid, u in refs.items():
        nearest = sorted((s for s in refs if s != rid),
                         key=lambda s: similarity(ref_tokens[rid], ref_tokens[s]), reverse=True)[:3]
        for other in nearest:
            pair = tuple(sorted([rid, other]))
            score = similarity(ref_tokens[rid], ref_tokens[other])
            if pair not in seen and score >= 0.18:
                seen.add(pair)
                print(f"{rid} / {other} ({score:.2f})\n{brief(u)}\n{brief(refs[other])}")
