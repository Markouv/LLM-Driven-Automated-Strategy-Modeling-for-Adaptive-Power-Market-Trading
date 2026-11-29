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

from attribution.code.prompts.strategy_prompt_en import *
from utils.code.API.api import *
import numpy as np
import json
import random
import concurrent.futures

rule_name = "rule_ner"
    
with _workspace.open_file(f"rules/{rule_name}/{rule_name}_result.json", "r", encoding="utf-8") as f:
    rule_math = f.read()


# model_list = ["gemini", "gpt", "grok", "claude", "qwen", "deepseek", "kimi", "seed"]
model_list = ["claude"]


for id in range(0, 1):
    # strategy_result = generate_text(model_name=model_list[id], prompt=strategy_prompt_rule1["user_prompt"].format(preference=human_input_rule1, rule_math=rule_json), system_prompt=strategy_prompt_rule1["system_prompt"])

    strategy_result = generate_text(model_name=model_list[id], prompt=strategy_prompt_rule["user_prompt"].format(instruction=instruction, rule_math=rule_math), system_prompt=strategy_prompt_rule["system_prompt"])
    print(f"# {model_list[id]} Final result")
    print(strategy_result)