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
import argparse

def main():
    parser = argparse.ArgumentParser(description="Summarize the legacy rule1 objective comparison from supplied JSON files.")
    parser.add_argument("--optimal-results", required=True)
    parser.add_argument("--comparison-results", required=True)
    args = parser.parse_args()
    with _workspace.open_file(args.optimal_results, encoding="utf-8") as source:
        optimal_result = json.load(source)
    with _workspace.open_file(args.comparison_results, encoding="utf-8") as source:
        comparison = json.load(source)
    gap = {
        "optimal": -optimal_result["objective_value"],
        "old_strategy": -comparison["result_0108"]["objective_value_under_real"],
        "new_strategy": -comparison["result_data"]["objective_value_under_real"],
    }
    print({key: round(value, 1) for key, value in gap.items()})


if __name__ == "__main__":
    main()
