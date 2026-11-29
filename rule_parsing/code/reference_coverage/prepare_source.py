"""Preserve the actual per-round human source-rule annotations for coverage v2."""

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

import json
Path = _workspace.WorkspacePath
from prepare import flatten, signature, SECTIONS

OUT = _workspace.WorkspacePath(_workspace.resolve_path('code/rule_parsing/results/coverage/current'))
DATA = json.loads((OUT / "records.json").read_text())
cache, sections = {}, {}
result = {"units": {}, "references": {}, "rule_texts": {}}
for doc, data in DATA.items():
    for unit in data["units"]:
        uid = doc + "::" + unit["id"]
        instances = []
        for item in unit["instances"]:
            path = item["source"]
            if path not in cache:
                cache[path] = json.loads(Path(path).read_text())
            key = (path, unit["model"], item["section"])
            if key not in sections:
                sections[key] = dict(flatten(cache[path][unit["model"]][item["section"]]))
            original = sections[key][item["position"]]
            assert original.get("check_label") == "yes"
            assert signature(original) == signature(unit["record"])
            instances.append(dict(item, check_label="yes", check_reason=original.get("check_reason", "")))
        result["units"][uid] = {"model": unit["model"], "market": data["market"],
                                 "generated": {k:v for k,v in unit["record"].items() if k in
                                               ("description", "calculation_method", "math_expression", "formulation")},
                                 "instances": instances}
    source_path = next(i["source"] for u in data["units"] for i in u["instances"] if i["round"] == 3)
    raw_references = [(section, position, record)
                      for section in SECTIONS
                      for position, record in flatten(cache[source_path]["gpt"].get(section, []))
                      if record.get("check_label") == "yes"]
    assert len(raw_references) == len(data["references"])
    for ref, (section, position, record) in zip(data["references"], raw_references):
        uid = doc + "::" + ref["unit"]
        assert signature(record) == signature(result["units"][uid]["generated"])
        result["references"][doc + "::" + ref["id"]] = {
            "unit": uid, "market": data["market"], "section": section,
            "position": position, "source": source_path,
            "check_reason": record.get("check_reason", "")}
    path = (OUT.parent / _workspace.resolve_path('code/data/market_data/rules')) / ("rule_" + data["market"]) / (doc + ".txt")
    assert path.is_file()
    result["rule_texts"][doc] = str(path)
(OUT / "source_instances.json").write_text(json.dumps(result, ensure_ascii=False, indent=2))
print("Preserved", len(result["references"]), "non-deduplicated reference records and",
      sum(len(u["instances"]) for u in result["units"].values()), "human-yes instances")
print("Check-reason versions changing across rounds:", sum(len({i["check_reason"] for i in u["instances"]}) > 1 for u in result["units"].values()))
