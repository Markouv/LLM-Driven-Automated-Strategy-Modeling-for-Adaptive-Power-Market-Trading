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

from attribution.code.prompts.code_prompt import *
from utils.code.API.api import *
import json

def derive_dynamic_docstring(io_json):
    dynamic_input_docstring = ""
    for key, value in io_json["input_structure"].items():
        dynamic_input_docstring += f"- {key}({value['type']}): {value['desc']}\n"
        if value["is_nested"]:
            for nested_key, nested_value in value["nested_structure"].items():
                dynamic_input_docstring += f"    - {nested_key}({nested_value['type']}): {nested_value['desc']}\n"
                if nested_value["is_nested"]:
                    for nested_nested_key, nested_nested_value in nested_value["nested_structure"].items():
                        dynamic_input_docstring += f"        - {nested_nested_key}({nested_nested_value['type']}): {nested_nested_value['desc']}\n"
    dynamic_output_docstring = ""
    for key, value in io_json["output_structure"].items():
        dynamic_output_docstring += f"- {key}({value['type']}): {value['desc']}\n"
        if value["is_nested"]:
            for nested_key, nested_value in value["nested_structure"].items():
                dynamic_output_docstring += f"    - {nested_key}({nested_value['type']}): {nested_value['desc']}\n"
                if nested_value["is_nested"]:
                    for nested_nested_key, nested_nested_value in nested_value["nested_structure"].items():
                        dynamic_output_docstring += f"        - {nested_nested_key}({nested_nested_value['type']}): {nested_nested_value['desc']}\n"
    return dynamic_input_docstring, dynamic_output_docstring

model_list = ["gemini", "gpt", "grok", "claude", "qwen", "deepseek", "kimi", "seed"]
rule_name = "rule1"

with _workspace.open_file(f"rules/{rule_name}/{rule_name}_strategy_with_uncertainty2.txt", "r", encoding="utf-8") as f:
        rule_math = f.read()

with _workspace.open_file(f"rules/{rule_name}/{rule_name}_code.py", "r", encoding="utf-8") as f:
    code_framework = f.read()


for id in range(0, 1):
    # stage1_result = generate_text(model_name=model_list[id], prompt=stage1_prompt["user_prompt"].format(math_model=rule_math, example=example), system_prompt=stage1_prompt["system_prompt"])
    # print(stage1_result)
    
    # # 提取JSON字符串，增加错误处理
    # try:
    #     if "```json\n" in stage1_result:
    #         json_str = stage1_result.split("```json\n")[1].split("\n```")[0]
    #     elif "```json" in stage1_result:
    #         json_str = stage1_result.split("```json")[1].split("```")[0]
    #     else:
    #         # 如果没有代码块标记，尝试直接使用整个结果
    #         json_str = stage1_result.strip()
        
    #     # 尝试解析JSON
    #     io_json = json.loads(json_str)
    # except IndexError as e:
    #     print(f"错误: 无法从结果中提取JSON字符串")
    #     print(f"原始结果开头: {stage1_result[:200]}")
    #     raise
    # except json.JSONDecodeError as e:
    #     print(f"JSON解析错误: {e}")
    #     print(f"错误位置: line {e.lineno}, column {e.colno}, char {e.pos}")
        
    #     # 显示错误位置附近的上下文
    #     lines = json_str.split('\n')
    #     if e.lineno <= len(lines):
    #         error_line = lines[e.lineno - 1]
    #         print(f"\n错误所在行 (第 {e.lineno} 行):")
    #         print(error_line)
    #         if e.colno <= len(error_line):
    #             print(' ' * (e.colno - 1) + '^' + f' (column {e.colno})')
    #             print(f"\n错误附近的上下文:")
    #             start = max(0, e.colno - 20)
    #             end = min(len(error_line), e.colno + 20)
    #             print(f"  {error_line[start:end]}")
    #             print(f"  {' ' * (e.colno - start - 1)}^")
    #     raise
    # dynamic_input_docstring, dynamic_output_docstring = derive_dynamic_docstring(io_json)
    # stage2_result = generate_text(model_name=model_list[id], prompt=stage2_prompt["user_prompt"].format(math_model=rule_math, dynamic_input_docstring=dynamic_input_docstring, dynamic_output_docstring=dynamic_output_docstring), system_prompt=stage2_prompt["system_prompt"])
    # print(stage2_result)
    code_result = generate_text(model_name=model_list[id], prompt=code_prompt_with_uncertainty["user_prompt"].format(math_model=rule_math, code_framework=code_framework), system_prompt=code_prompt_with_uncertainty["system_prompt"])
    print(code_result)
    
