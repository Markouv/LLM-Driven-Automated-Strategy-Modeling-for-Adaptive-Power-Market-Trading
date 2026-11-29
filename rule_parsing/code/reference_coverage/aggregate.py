"""Aggregate explicit semantic annotations; similarity scores never decide coverage.

Reference classes are the transitive closure of reviewed equivalence groups.
Within a match, alternatives are OR; units within an alternative are AND.
Only human-yes instances in the evaluated round are eligible evidence.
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

import json
from collections import defaultdict
Path = _workspace.WorkspacePath

OUT = _workspace.WorkspacePath(_workspace.resolve_path('code/rule_parsing/results/coverage/current'))
MODELS = ["gpt", "claude", "gemini", "grok", "qwen", "deepseek", "kimi", "seed"]
REVIEW_FILES = ["ner_review.json", "parent_review.json", "pjm_review.json", "shanxi_review.json"]


def aggregate(write=True):
    data = json.loads((OUT / "records.json").read_text())
    units = {d + "::" + u["id"]: dict(u, document=d, market=v["market"])
             for d, v in data.items() for u in v["units"]}
    refs = {d + "::" + r["id"]: {"unit": d + "::" + r["unit"],
                                      "market": v["market"], "document": d}
            for d, v in data.items() for r in v["references"]}
    parent = {r: r for r in refs}

    def root(r):
        while parent[r] != r:
            parent[r] = parent[parent[r]]
            r = parent[r]
        return r

    reviews = []
    equivalent = []
    exclusions = defaultdict(set)
    unresolved = []
    excluded_partial = []
    rejected_candidates = []
    for name in REVIEW_FILES:
        review = json.loads((OUT / name).read_text())
        reviews.append((name, review))
        for group in review.get("reference_equivalence_groups", []):
            members = group["members"]
            assert len(members) >= 2, (name, group)
            assert all(r in refs for r in members), (name, group)
            assert len({refs[r]["market"] for r in members}) == 1, (name, group)
            for r in members[1:]:
                parent[root(r)] = root(members[0])
            equivalent.append(dict(group, review_file=name))
        for item in review.get("gpt_self_round_exclusions", []):
            rid = item["reference"]
            if "::" not in rid:
                rid = item["document"] + "::" + rid
            assert rid in refs, (name, item)
            exclusions[rid].update(item["rounds"])
        for item in review.get("unresolved", []):
            unresolved.append(dict(item, review_file=name))
        for item in review.get("excluded_partial_matches", []):
            excluded_partial.append(dict(item, review_file=name))
        for item in review.get("rejected_candidates", []):
            rejected_candidates.append(dict(item, review_file=name))

    assert {d for _, r in reviews for d in r.get("reviewed_documents", [])} == set(data), "Incomplete document review"

    members_by_root = defaultdict(list)
    for r in refs:
        members_by_root[root(r)].append(r)
    classes = {min(ms): sorted(ms) for ms in members_by_root.values()}
    class_of = {r: k for k, ms in classes.items() for r in ms}
    evidence = defaultdict(list)
    for rid, ref in refs.items():
        unit = units[ref["unit"]]
        assert unit["model"] == "gpt"
        for rnd in {i["round"] for i in unit["instances"]} - exclusions[rid]:
            evidence[(class_of[rid], "gpt", rnd)].append({
                "reference": rid, "units": [ref["unit"]],
                "reason": "与第三轮参照具有相同的生成正文，且该轮人工标签为yes。",
                "review_file": "identical_generated_content"})
    for name, review in reviews:
        for match in review["matches"]:
            rid, model = match["reference"], match["model"]
            assert rid in refs and model in MODELS, (name, match)
            rounds = set(match.get("valid_rounds", [1, 2, 3]))
            assert rounds <= {1, 2, 3}, (name, match)
            for alternative in match["alternatives"]:
                assert alternative, (name, match)
                valid = rounds.copy()
                for uid in alternative:
                    assert uid in units, (name, uid)
                    u = units[uid]
                    assert u["model"] == model, (name, match, uid)
                    assert u["market"] == refs[rid]["market"], (name, match, uid)
                    valid &= {i["round"] for i in u["instances"]}
                for rnd in valid:
                    evidence[(class_of[rid], model, rnd)].append({
                        "reference": rid, "units": alternative,
                        "reason": match["reason"], "review_file": name})
    summary = {}
    detail = []
    for market in ["ner", "pjm", "shanxi"]:
        class_ids = sorted(k for k in classes if refs[k]["market"] == market)
        denominator = len(class_ids)
        rows = []
        for model in MODELS:
            counts = []
            for rnd in [1, 2, 3]:
                covered = [k for k in class_ids if evidence[(k, model, rnd)]]
                counts.append({"round": rnd, "covered": len(covered),
                               "reference_count": denominator,
                               "coverage_pct": round(100 * len(covered) / denominator, 6)})
            rows.append({"model": model, "rounds": counts})
        summary[market] = {"raw_reference_count": sum(v["market"] == market for v in refs.values()),
                           "reference_count": denominator, "models": rows}
        assert rows[0]["rounds"][2]["covered"] == denominator, "GPT round-3 identity must cover its own reference"
        for k in class_ids:
            detail.append({"class_id": k, "market": market, "members": classes[k],
                           "coverage": {model: {str(rnd): {"confirmed": bool(evidence[(k, model, rnd)]),
                                       "evidence": evidence[(k, model, rnd)]}
                                       for rnd in [1, 2, 3]} for model in MODELS}})
    result = {"metric": "GPT-round-3-relative confirmed correct semantic coverage",
              "analysis_status": "Review completed; unresolved semantic issues excluded from confirmed coverage",
              "source_correctness": "User-provided independent human check_label=yes",
              "semantic_matching": "Assistant-assisted review; not an independent human semantic gold standard",
              "unit": "Semantically deduplicated full GPT round-3 rule record; compound records require all conditions",
              "unconfirmed_policy": "Missing, partial and ambiguous semantic matches contribute zero to confirmed coverage",
              "summary": summary, "equivalence_groups": equivalent,
              "unresolved": unresolved,
              "excluded_partial_matches": excluded_partial,
              "rejected_candidates": rejected_candidates,
              "review_status": {n: {"reviewed_documents": r.get("reviewed_documents", []),
                                    "review_notes": r.get("review_notes", [])} for n, r in reviews},
              "classes": detail}
    if write:
        (OUT / "coverage_audit.json").write_text(json.dumps(result, ensure_ascii=False, indent=2))
        (OUT / "coverage_summary.json").write_text(json.dumps({k: v for k, v in result.items() if k != "classes"}, ensure_ascii=False, indent=2))
    return result


if __name__ == "__main__":
    result = aggregate()
    for market, data in result["summary"].items():
        print(market, "reference", data["raw_reference_count"], "->", data["reference_count"])
        for row in data["models"]:
            print(row["model"], " | ".join(f'{x["coverage_pct"]:.2f}% ({x["covered"]}/{x["reference_count"]})' for x in row["rounds"]))
    print("Unresolved annotations:", len(result["unresolved"]))
