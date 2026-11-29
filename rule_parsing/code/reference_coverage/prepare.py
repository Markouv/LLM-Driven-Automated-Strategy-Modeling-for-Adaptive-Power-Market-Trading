"""Prepare auditable rule records for GPT-relative semantic coverage analysis.

This script only extracts records and ranks textual candidates. Candidate
similarity is not a coverage decision. Original source files are never edited.
"""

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
from collections import defaultdict, Counter
import json
import re
import unicodedata

ROOT = _workspace.WorkspacePath(_workspace.PROJECT_ROOT)
OUT = _workspace.WorkspacePath(_workspace.resolve_path('code/rule_parsing/results/coverage/current'))
SECTIONS = {"optimization_objective": "O", "explicit_constraints": "E", "implicit_constraints": "I"}
MODELS = ["gpt", "claude", "gemini", "grok", "qwen", "deepseek", "kimi", "seed"]


def flatten(value, path=""):
    if isinstance(value, list):
        for index, child in enumerate(value, 1):
            yield from flatten(child, f"{path}{index}")
    elif isinstance(value, dict):
        if "description" in value and ("math_expression" in value or "formulation" in value):
            yield path, value
        else:
            for key, child in value.items():
                if isinstance(child, (dict, list)):
                    yield from flatten(child, f"{path}.{key}.")


def normalize(value):
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", str(value))).strip()


def signature(record):
    return tuple(normalize(record.get(key, "")) for key in
                 ("description", "calculation_method", "math_expression", "formulation"))


def core_reason(reason):
    return re.split(r"依据为|依据：|依据:|对应原文|原文依据", reason)[0].strip()


def tokens(text):
    text = normalize(text).lower()
    words = re.findall(r"[a-z][a-z0-9]+|\d+(?:\.\d+)+", text)
    for s in re.findall(r"[\u4e00-\u9fff]+", text):
        words.extend(s[i:i+2] for i in range(len(s)-1))
    return set(words)


def similarity(a, b):
    return len(a & b) / max(1, len(a | b))


def main():
    source_text = (ROOT / "规则解析三轮结果.md").read_text()
    paths = list(dict.fromkeys(s for s in re.findall(r"<(/[^>]+\.json)>", source_text)
                              if s.endswith("_mathematical_model.json")))
    documents = defaultdict(dict)
    all_counts = [Counter() for _ in range(3)]
    for name in paths:
        path = Path(name)
        round_no = path.parent.name.count("_refine_eval") + 1
        document = re.sub(r"_\d{8}(?:_refine_eval)*$", "", path.parent.name.removeprefix("result_"))
        documents[document][round_no] = (path, json.loads(path.read_text()))
    dataset = {}
    parameters = {}
    for document, rounds in documents.items():
        parameters[document] = {
            str(rnd): {model: data.get(model, {}).get("variables_and_parameters", []) for model in MODELS}
            for rnd, (_, data) in sorted(rounds.items())
        }
        unit_lookup = {}
        units = []
        references = []
        for round_no in [3, 2, 1]:
            path, data = rounds[round_no]
            for model in MODELS:
                for section, prefix in SECTIONS.items():
                    for position, record in flatten(data.get(model, {}).get(section, [])):
                        label = record.get("check_label", "unmatched")
                        all_counts[round_no-1][label] += 1
                        if label != "yes":
                            continue
                        key = (model, signature(record))
                        if key not in unit_lookup:
                            identifier = f"{model}.{prefix}{position}.v{round_no}"
                            unit_lookup[key] = identifier
                            units.append({"id": identifier, "model": model,
                                          "record": record, "instances": []})
                        identifier = unit_lookup[key]
                        unit = next(u for u in units if u["id"] == identifier)
                        unit["instances"].append({"round": round_no, "section": section,
                                                  "position": position, "source": str(path)})
                        if round_no == 3 and model == "gpt":
                            references.append({"id": f"R{len(references)+1:03d}", "unit": identifier})
        dataset[document] = {"market": document.split("_")[0], "units": units, "references": references}
        assert len({u["id"] for u in units}) == len(units), document
    expected = [(3677, 730, 49), (4026, 402, 18), (4147, 284, 0)]
    for observed, (yes, no, missing) in zip(all_counts, expected):
        assert observed["yes"] == yes and observed["no"] == no and observed["unmatched"] == missing, observed
    (OUT / "records.json").write_text(json.dumps(dataset, ensure_ascii=False, indent=2))
    (OUT / "parameters.json").write_text(json.dumps(parameters, ensure_ascii=False, indent=2))
    print(json.dumps({"documents": len(dataset), "source_files": len(paths),
                      "counts": all_counts,
                      "gpt_reference_records_before_semantic_deduplication":
                          sum(len(d["references"]) for d in dataset.values()),
                      "distinct_correct_output_versions_by_document":
                          {k: len(d["units"]) for k, d in dataset.items()}}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
