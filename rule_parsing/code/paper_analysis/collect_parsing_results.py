"""Recompute Section 4.2 metrics from the existing annotations and review files.

Run with Python 3. No source annotations are changed. Hallucination rates count
existing records; recall uses the fixed, decomposed third-round rule union.
Final-round acceptance is reconstructed from the final-round evaluator files,
not from possibly inherited evaluation_label fields in the parsed outputs.
"""
from __future__ import annotations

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


from collections import Counter, defaultdict
Path = _workspace.WorkspacePath
import json
import re
import sys
import unicodedata
from json_repair import repair_json

ROOT = _workspace.WorkspacePath(_workspace.PROJECT_ROOT)
OUT = _workspace.WorkspacePath(_workspace.resolve_path('code/rule_parsing/results/paper/analysis'))
MODELS = ["gemini", "grok", "gpt", "claude", "qwen", "deepseek", "kimi", "seed"]
MARKETS = ["ner", "pjm", "shanxi"]
SECTIONS = ["optimization_objective", "explicit_constraints", "implicit_constraints"]
NAMES = {
    "gemini": "Gemini 3.1 Pro", "grok": "Grok 4.2", "gpt": "GPT 5.4",
    "claude": "Claude Sonnet 4.6", "qwen": "Qwen3-Max",
    "deepseek": "DeepSeek-V3.2", "kimi": "Kimi-K2.5", "seed": "Seed 2.0 Pro",
}


def normalize(value):
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", str(value))).strip()


def normalize_braces(value):
    text = normalize(value)
    while "{{" in text or "}}" in text:
        text = text.replace("{{", "{").replace("}}", "}")
    return text


def flatten(value, path="", inherited=None):
    if isinstance(value, list):
        for index, child in enumerate(value, 1):
            yield from flatten(child, f"{path}{index}", inherited)
    elif isinstance(value, dict):
        label = value.get("evaluation_label", inherited)
        if "description" in value and ("math_expression" in value or "formulation" in value):
            yield path, value, label
        else:
            for key, child in value.items():
                if isinstance(child, (dict, list)):
                    yield from flatten(child, f"{path}.{key}.", label)


def decode_response(value):
    errors = []

    def expand(item):
        if isinstance(item, dict):
            if "description" in item:
                return item
            return {k: expand(v) if isinstance(v, (dict, list)) or k in SECTIONS else v
                    for k, v in item.items()}
        if isinstance(item, list):
            return [expand(v) for v in item]
        if not isinstance(item, str) or not item.strip():
            return {}
        raw = item.strip()
        if raw.startswith("```"):
            raw = re.sub(r"^```(?:json)?\s*", "", raw, flags=re.I)
            raw = re.sub(r"\s*```\s*$", "", raw)
        try:
            return expand(json.loads(raw))
        except json.JSONDecodeError as exc:
            recovered = repair_json(raw, return_objects=True)

            def recorded_labels(obj):
                if isinstance(obj, dict):
                    for key, child in obj.items():
                        if key == "evaluation_label" and isinstance(child, str):
                            yield child
                        elif isinstance(child, (dict, list)):
                            yield from recorded_labels(child)
                elif isinstance(obj, list):
                    for child in obj:
                        yield from recorded_labels(child)

            # Recover JSON syntax only. Every label and its order must already
            # appear literally in the saved response; never invent a vote.
            raw_labels = re.findall(r'"evaluation_label"\s*:\s*"([^"\n]*)"', raw)
            if raw_labels and list(recorded_labels(recovered)) == raw_labels:
                errors.append(f"syntax_recovered_labels_preserved:{len(raw_labels)}")
                return expand(recovered)
            errors.append(f"invalid_json:{exc.lineno}:{exc.colno}")
            return {}

    expanded = expand(value)
    if not isinstance(expanded, dict):
        return {}, "non_object_response"
    if not expanded and not errors:
        errors.append("empty_response")
    return expanded, ";".join(errors) or None


def binary_label(value):
    text = normalize(value).casefold() if value is not None else ""
    if text in {"consistent", "符合"}:
        return 1
    if text in {"partially inconsistent", "inconsistent", "不完全符合", "部分符合", "不符合"}:
        return 0
    return None


def same_math(a, b):
    def canonical(x):
        s = normalize(x.get("math_expression", x.get("formulation", "")))
        s = re.sub(r"\s+", "", s)
        while "\\\\" in s:
            s = s.replace("\\\\", "\\")
        while "{{" in s or "}}" in s:
            s = s.replace("{{", "{").replace("}}", "}")
        return s
    aa, bb = canonical(a), canonical(b)
    return len(aa) > 8 and aa == bb


def align_reviews(source, reviewed):
    """Use position plus exact description, then unique exact descriptions.

    Reordered entries may be matched by a unique description. No similarity
    threshold is used to manufacture a match. An evaluator entry is used once.
    """
    by_path = {p: (r, label) for p, r, label in reviewed}
    by_desc = defaultdict(list)
    for p, r, label in reviewed:
        by_desc[normalize(r.get("description", ""))].append((p, r, label))
    result = {}; used = set()
    for p, r, _ in source:
        desc = normalize(r.get("description", ""))
        if p in by_path and normalize(by_path[p][0].get("description", "")) == desc:
            er, label = by_path[p]
            result[p] = (p, er, label, "position_and_description")
            used.add(p)
    for p, r, _ in source:
        if p in result:
            continue
        candidates = [v for v in by_desc[normalize(r.get("description", ""))] if v[0] not in used]
        if len(candidates) > 1:
            candidates = [v for v in candidates if same_math(r, v[1])]
        if len(candidates) == 1:
            ep, er, label = candidates[0]
            result[p] = (ep, er, label, "unique_description")
            used.add(ep)
    # Saved prompt escaping sometimes doubles braces in both the repeated
    # description and equation. Accept only a unique match after this purely
    # syntactic cleanup, with the equation independently matching as well.
    for p, r, _ in source:
        if p in result:
            continue
        candidates = [(ep, er, label) for ep, er, label in reviewed
                      if ep not in used
                      and normalize_braces(er.get("description", "")) == normalize_braces(r.get("description", ""))
                      and same_math(r, er)]
        if len(candidates) == 1:
            ep, er, label = candidates[0]
            result[p] = (ep, er, label, "escaped_braces_description_and_math")
            used.add(ep)
    return result


def percent(numerator, denominator):
    return 100 * numerator / denominator if denominator else None


def main():
    manifest = (ROOT / "规则解析三轮结果.md").read_text()
    paths = [Path(p) for p in dict.fromkeys(re.findall(r"<(/[^>]+_mathematical_model\.json)>", manifest))]
    assert len(paths) == 39
    counts = defaultdict(Counter)
    raw_by_key = {}
    source_paths = []
    final_records = []
    join_counts = Counter()
    missing_reviews = []
    response_errors = []
    unrecognized_labels = Counter()
    for path in paths:
        round_no = path.parent.name.count("_refine_eval") + 1
        document = re.sub(r"_\d{8}(?:_refine_eval)*$", "", path.parent.name.removeprefix("result_"))
        market = document.split("_")[0]
        data = json.loads(path.read_text())
        source_paths.append(str(path.relative_to(ROOT)))
        stem = path.name.removesuffix("_mathematical_model.json")
        for model in MODELS:
            evaluations = {}
            if round_no == 3:
                for part in ("objective", "constraint"):
                    fp = path.parent / f"{model}_{stem}_{part}_eval.json"
                    raw = json.loads(fp.read_text())
                    for evaluator in MODELS:
                        payload, error = decode_response(raw.get(evaluator))
                        evaluations[(part, evaluator)] = payload
                        if error:
                            response_errors.append({"file": str(fp.relative_to(ROOT)), "evaluator": evaluator, "error": error})
            for section in SECTIONS:
                source = list(flatten(data.get(model, {}).get(section, [])))
                key = (market, model, round_no)
                for position, record, stored_label in source:
                    human = record.get("check_label", "unmatched")
                    assert human in {"yes", "no", "unmatched"}
                    counts[key][human] += 1
                    raw_by_key[(str(path), model, section, position)] = record
                if round_no != 3:
                    continue
                part = "objective" if section == "optimization_objective" else "constraint"
                aligned = {}
                for evaluator in MODELS:
                    reviewed = list(flatten(evaluations[(part, evaluator)].get(section, [])))
                    aligned[evaluator] = align_reviews(source, reviewed)
                for position, record, stored_label in source:
                    votes = {}; details = {}
                    identifier = f"{document}/{model}/{section}/{position}"
                    for evaluator in MODELS:
                        match = aligned[evaluator].get(position)
                        if match:
                            ep, er, label, method = match
                            vote = binary_label(label)
                            join_counts[method] += 1
                            if vote is None:
                                unrecognized_labels[str(label)] += 1
                            details[evaluator] = {"position": ep, "method": method, "label": label}
                        else:
                            vote = None
                            missing_reviews.append({"record": identifier, "evaluator": evaluator,
                                                    "description": record["description"]})
                            details[evaluator] = {"position": None, "method": "unmatched", "label": None}
                        votes[evaluator] = vote
                    yes_votes = sum(v == 1 for v in votes.values())
                    missing = sum(v is None for v in votes.values())
                    accepted = True if yes_votes >= 4 else False if yes_votes + missing < 4 else None
                    final_records.append({
                        "id": identifier, "market": market, "model": model,
                        "source": str(path.relative_to(ROOT)), "section": section, "position": position,
                        "human_label": record["check_label"], "stored_label": stored_label,
                        "stored_accepted": binary_label(stored_label) == 1,
                        "accept_votes": yes_votes, "missing_votes": missing,
                        "accepted": accepted, "votes": votes, "review_alignment": details,
                    })

    coverage = json.loads(((ROOT / _workspace.resolve_path('code/rule_parsing/results/coverage/current/union_coverage_audit.json'))).read_text())
    units = json.loads(((ROOT / _workspace.resolve_path('code/rule_parsing/results/coverage/evidence/source_instances.json'))).read_text())["units"]
    for unit in units.values():
        for instance in unit["instances"]:
            actual = raw_by_key[(str(Path(instance["source"])), unit["model"], instance["section"], instance["position"])]
            assert actual["check_label"] == "yes"
            for field in ("description", "calculation_method", "math_expression", "formulation"):
                assert normalize(actual.get(field, "")) == normalize(unit["generated"].get(field, ""))

    metrics = {}
    for market in MARKETS:
        atoms = [a for a in coverage["atoms"] if a["market"] == market]
        denominator = len(atoms)
        assert denominator == {"ner": 437, "pjm": 717, "shanxi": 437}[market]
        metrics[market] = {"reference_count": denominator, "models": {}}
        for model in MODELS:
            rounds = []
            for r in (1, 2, 3):
                c = counts[(market, model, r)]
                covered = sum(a["coverage"][model][str(r)]["confirmed"] for a in atoms)
                old = next(row for row in coverage["summary"][market]["models"] if row["model"] == model)["rounds"][r-1]
                assert covered == old["covered"]
                rounds.append({"round": r, "yes": c["yes"], "no": c["no"], "unmatched": c["unmatched"],
                               "labelled": c["yes"] + c["no"], "hallucination_pct": percent(c["no"], c["yes"] + c["no"]),
                               "covered": covered, "reference_count": denominator,
                               "coverage_pct": percent(covered, denominator)})
            metrics[market]["models"][model] = rounds
    pooled = {}
    for model in MODELS:
        pooled[model] = []
        for r in (1, 2, 3):
            rows = [metrics[market]["models"][model][r-1] for market in MARKETS]
            summed = {k: sum(row[k] for row in rows) for k in ("yes", "no", "unmatched", "labelled", "covered", "reference_count")}
            pooled[model].append({"round": r, **summed,
                                  "hallucination_pct": percent(summed["no"], summed["labelled"]),
                                  "coverage_pct": percent(summed["covered"], summed["reference_count"])})

    false_acceptance = {}
    for market in MARKETS + ["pooled"]:
        false_acceptance[market] = {}
        for model in MODELS:
            rows = [a for a in final_records if a["model"] == model and (market == "pooled" or a["market"] == market)]
            fa = sum(a["accepted"] is True and a["human_label"] == "no" for a in rows)
            uncertain_error = sum(a["accepted"] is None and a["human_label"] == "no" for a in rows)
            false_acceptance[market][model] = {
                "total": len(rows), "human_no": sum(a["human_label"] == "no" for a in rows),
                "accepted": sum(a["accepted"] is True for a in rows), "false_accepted": fa,
                "unresolved_acceptance": sum(a["accepted"] is None for a in rows),
                "unresolved_human_no": uncertain_error,
                "fraction_pct": percent(fa, len(rows)), "upper_pct": percent(fa + uncertain_error, len(rows)),
                "stored_false_accepted": sum(a["stored_accepted"] and a["human_label"] == "no" for a in rows),
            }
    result = {
        "models": MODELS, "model_names": NAMES, "markets": MARKETS,
        "definitions": {
            "hallucination": "human check_label=no / (yes + no); existing objective and constraint records, no deduplication",
            "coverage": "rule-level recall: distinct correctly covered independent reference rules (TP) / all rules in the fixed market-specific reference union (TP + FN); the union is formed from all eight models' human-correct third-round outputs, with compound outputs split and source rules deduplicated",
            "pooled_plot": "sum numerators and denominators across three markets for each model and round",
            "accepted_error_fraction": "third-round ensemble-accepted and human-incorrect records / all third-round records for the parsing model",
            "ensemble": "at least 4 of 8 final-round evaluator labels are Consistent/符合; missing or unmatchable labels remain unknown",
            "unknown_vote_policy": "accept if at least four observed accepts; reject if even all unknowns accepting would not reach four; otherwise unresolved",
        },
        "source_files": source_paths, "reference_round": 3,
        "annotation_provenance": "User-confirmed: GPT-6 Astra assisted checking; final correctness labels reviewed and determined by an electricity-market PhD student, an electricity-market postdoctoral researcher, and a senior power-system economist.",
        "coverage_annotation_provenance": coverage["atomization_and_matching"],
        "metrics": metrics, "pooled": pooled, "false_acceptance": false_acceptance,
        "review_diagnostics": {"join_methods": dict(join_counts), "missing_votes": len(missing_reviews),
                               "unrecognized_labels": dict(unrecognized_labels), "response_errors": response_errors,
                               "record_count": len(final_records),
                               "unresolved_acceptance": sum(r["accepted"] is None for r in final_records),
                               "unresolved_human_no": sum(r["accepted"] is None and r["human_label"] == "no" for r in final_records)},
    }
    (OUT / "parsing_metrics.json").write_text(json.dumps(result, ensure_ascii=False, indent=2))
    (OUT / "final_round_vote_audit.json").write_text(json.dumps({"records": final_records, "unmatched_reviews": missing_reviews}, ensure_ascii=False, indent=2))
    print("Pooled hallucination rates and fixed-reference recall:")
    for model in MODELS:
        print(model, "HR", [round(r["hallucination_pct"], 3) for r in pooled[model]],
              "Recall", [round(r["coverage_pct"], 3) for r in pooled[model]])
    print("Reconstructed final-round accepted errors:")
    for model in MODELS:
        print(model, false_acceptance["pooled"][model])
    print("Diagnostics:", json.dumps({k: v for k, v in result["review_diagnostics"].items()
                                      if k != "response_errors"}, ensure_ascii=False))
    print("Response decoding notes:", len(response_errors))


if __name__ == "__main__":
    main()
