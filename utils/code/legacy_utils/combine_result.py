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
import os

time_str = "20260321"
chunk_tag = "pjm_m15_clean_part2"
input_dir = _workspace.resolve_path(f'code/rule_parsing/results/result_{chunk_tag}_{time_str}_refine_eval_refine')
output_dir = _workspace.resolve_path(f'code/rule_parsing/results/result_{chunk_tag}_{time_str}_refine_eval_refine_eval')
rule_name = "rule_pjm"


model_list = ["claude", "gpt", "gemini", "grok", "qwen", "deepseek", "kimi", "seed"]
eval_model_list = ["claude", "gpt", "gemini", "grok", "qwen", "deepseek", "kimi", "seed"]


mathematical_model_result = {}
for model in model_list:
    mathematical_model_result[model] = {}
    for element in ["objective", "constraint", "variable_and_parameter"]:
        input_file_path = f"{input_dir}/{model}_{rule_name}_{element}_refine.json"
        with _workspace.open_file(input_file_path, "r", encoding="utf-8") as f:
            input_data = json.load(f)
        if element == "objective":
            mathematical_model_result[model]["optimization_objective"] = input_data["optimization_objective"]
        elif element == "constraint":
            mathematical_model_result[model]["explicit_constraints"] = input_data["explicit_constraints"]
            mathematical_model_result[model]["implicit_constraints"] = input_data["implicit_constraints"]
        elif element == "variable_and_parameter":
            mathematical_model_result[model]["variables_and_parameters"] = input_data["variables_and_parameters"]

with _workspace.open_file(f"{output_dir}/{rule_name}{chunk_tag}_mathematical_model.json", "w", encoding="utf-8") as f:
    json.dump(mathematical_model_result, f, ensure_ascii=False, indent=4)