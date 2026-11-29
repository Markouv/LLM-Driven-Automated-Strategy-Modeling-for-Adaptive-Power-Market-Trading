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
import re

rule_name = "rule_shanxi"
time_str = "20260609"
chunk_tag = "shanxi_jiesuan"

# 输出目录
output_dir = _workspace.resolve_path(f'code/rule_parsing/results/result_{chunk_tag}_{time_str}_refine_eval')
# 评估结果文件路径
objective_evaluation_result_file_path = f"{output_dir}/{rule_name}{chunk_tag}_objective_evaluation.json"
constraint_evaluation_result_file_path = f"{output_dir}/{rule_name}{chunk_tag}_constraint_evaluation.json"
variable_and_parameter_evaluation_result_file_path = f"{output_dir}/{rule_name}{chunk_tag}_variable_and_parameter_evaluation.json"
# 模型列表
model_list = ["claude", "gpt", "gemini", "grok", "qwen", "deepseek", "kimi", "seed"]
# 评估模型列表
eval_model_list = ["claude", "gpt", "gemini", "grok", "qwen", "deepseek", "kimi", "seed"]

def clean_json_string(test_str):
    if "```json\n" in test_str:
        json_str = test_str.split("```json\n")[1].split("\n```")[0]
    elif "```json" in test_str:
        json_str = test_str.split("```json")[1].split("```")[0]
    else:
        json_str = test_str.strip()
    
    # 修复 JSON 字符串中的无效转义序列
    import re
    
    def fix_invalid_escapes(json_string):
        r"""
        修复 JSON 字符串中的无效转义序列。 
        JSON 只支持这些转义序列：\", \\, \/, \b, \f, \n, \r, \t, \uXXXX
        其他单独的 \ 后面跟的字符需要转义成 \\
        """
        # 有效 JSON 转义字符
        valid_escapes = set(['"', '\\', '/', 'b', 'f', 'n', 'r', 't'])
        
        result = []
        i = 0
        while i < len(json_string):
            if json_string[i] == '\\':
                # 检查下一个字符
                if i + 1 < len(json_string):
                    next_char = json_string[i + 1]
                    # 如果是 \u，检查是否是有效的 \uXXXX 格式
                    if next_char == 'u':
                        # 检查后面是否有4位十六进制数字
                        if i + 5 < len(json_string) and all(c in '0123456789abcdefABCDEF' for c in json_string[i+2:i+6]):
                            # 有效的 \uXXXX，保留
                            result.append(json_string[i:i+6])
                            i += 6
                            continue
                        else:
                            # 无效的 \u，转义反斜杠
                            result.append('\\\\')
                            result.append(next_char)
                            i += 2
                            continue
                    # 如果是有效转义字符，保留
                    elif next_char in valid_escapes:
                        result.append(json_string[i:i+2])
                        i += 2
                        continue
                    else:
                        # 无效转义，将 \ 转义成 \\
                        result.append('\\\\')
                        result.append(next_char)
                        i += 2
                        continue
                else:
                    # 反斜杠在字符串末尾，转义它
                    result.append('\\\\')
                    i += 1
            else:
                result.append(json_string[i])
                i += 1
        
        return ''.join(result)
    
    # 修复字符串中的无效转义
    fixed_str = fix_invalid_escapes(json_str)
    
    return fixed_str

def repair_truncated_by_last_evaluation_reason(json_string: str) -> str:
    """
    当大模型输出被截断时，定位倒数最后一个:
        "evaluation_reason": "..."
    并将其后的内容替换为:
        \n    }\n  ]\n}
    """
    marker = '"evaluation_reason": "'
    last_pos = json_string.rfind(marker)
    if last_pos == -1:
        return json_string

    # 从 marker 后开始，找到该字符串值结束的引号（忽略转义引号）
    i = last_pos + len(marker)
    escaped = False
    end_quote_pos = -1
    while i < len(json_string):
        ch = json_string[i]
        if escaped:
            escaped = False
        elif ch == "\\":
            escaped = True
        elif ch == '"':
            end_quote_pos = i
            break
        i += 1

    # 没找到结束引号，说明连 evaluation_reason 本身都截断了，无法按该规则修复
    if end_quote_pos == -1:
        return json_string

    return json_string[: end_quote_pos + 1] + "\n    }\n  ]\n}"

# 优化目标评估结果
objective_evaluation_results = {}
for model in model_list:
    model_objective_evaluation_result_file_path = f"{output_dir}/{model}_{rule_name}{chunk_tag}_objective_eval.json"
    objective_evaluation_results[model] = {}
    with _workspace.open_file(model_objective_evaluation_result_file_path, "r", encoding="utf-8") as f:
        model_objective_evaluation_results = json.load(f)
    for eval_model in eval_model_list:
        try:
            if type(model_objective_evaluation_results[eval_model]) == str:
                if "```json\n" in model_objective_evaluation_results[eval_model]:
                    model_objective_evaluation_results[eval_model] = model_objective_evaluation_results[eval_model].split("```json\n")[1].split("\n```")[0]
                objective_evaluation_results[model][eval_model] = json.loads(clean_json_string(model_objective_evaluation_results[eval_model]))
            else:
                objective_evaluation_results[model][eval_model] = model_objective_evaluation_results[eval_model]
            for i in range(len(objective_evaluation_results[model][eval_model]["optimization_objective"])):
                if "evaluation_label" in objective_evaluation_results[model][eval_model]["optimization_objective"][i]:
                    if objective_evaluation_results[model][eval_model]["optimization_objective"][i]["evaluation_label"] == "无需评估":
                        objective_evaluation_results[model][eval_model]["optimization_objective"][i]["evaluation_label"] = "符合"
        except Exception as e:
            print(f"{model}优化目标{eval_model}评估结果读取失败: {e}")
            continue
with _workspace.open_file(objective_evaluation_result_file_path, "w", encoding="utf-8") as f:
    json.dump(objective_evaluation_results, f, ensure_ascii=False, indent=4)

# 显式约束和隐式约束评估结果
constraints_evaluation_results = {}
for model in model_list:
    model_constraint_evaluation_result_file_path = f"{output_dir}/{model}_{rule_name}{chunk_tag}_constraint_eval.json"
    with _workspace.open_file(model_constraint_evaluation_result_file_path, "r", encoding="utf-8") as f:
        model_constraint_evaluation_results = json.load(f)
    constraints_evaluation_results[model] = {}
    for eval_model in eval_model_list:
        constraints_evaluation_results[model][eval_model] = {}
        try:
            # if type(model_constraint_evaluation_results[eval_model]) == str:
            #     if "```json\n" in model_constraint_evaluation_results[eval_model]:
            #         model_constraint_evaluation_results[eval_model] = model_constraint_evaluation_results[eval_model].split("```json\n")[1].split("\n```")[0]
            #     constraints_evaluation_results[model][eval_model] = json.loads(repair_truncated_by_last_evaluation_reason(clean_json_string(model_constraint_evaluation_results[eval_model])))
            # else:
            #     constraints_evaluation_results[model][eval_model] = model_constraint_evaluation_results[eval_model]
            # for i in range(len(constraints_evaluation_results[model][eval_model]["explicit_constraints"])):
            #     if "evaluation_label" in constraints_evaluation_results[model][eval_model]["explicit_constraints"][i]:
            #         if constraints_evaluation_results[model][eval_model]["explicit_constraints"][i]["evaluation_label"] == "无需评估":
            #             constraints_evaluation_results[model][eval_model]["explicit_constraints"][i]["evaluation_label"] = "符合"
            # if "implicit_constraints" in constraints_evaluation_results[model][eval_model]:
            #     for i in range(len(constraints_evaluation_results[model][eval_model]["implicit_constraints"])):
            #         if "evaluation_label" in constraints_evaluation_results[model][eval_model]["implicit_constraints"][i]:
            #             if constraints_evaluation_results[model][eval_model]["implicit_constraints"][i]["evaluation_label"] == "无需评估":
            #                 constraints_evaluation_results[model][eval_model]["implicit_constraints"][i]["evaluation_label"] = "符合"
            if type(model_constraint_evaluation_results[eval_model]["explicit_constraints"]) == str:
                if "```json\n" in model_constraint_evaluation_results[eval_model]["explicit_constraints"]:
                    model_constraint_evaluation_results[eval_model]["explicit_constraints"] = model_constraint_evaluation_results[eval_model]["explicit_constraints"].split("```json\n")[1].split("\n```")[0]
                constraints_evaluation_results[model][eval_model]["explicit_constraints"] = json.loads(clean_json_string(model_constraint_evaluation_results[eval_model]["explicit_constraints"]))["explicit_constraints"]
            else:
                constraints_evaluation_results[model][eval_model]["explicit_constraints"] = model_constraint_evaluation_results[eval_model]["explicit_constraints"]["explicit_constraints"]
            for i in range(len(constraints_evaluation_results[model][eval_model]["explicit_constraints"])):
                if constraints_evaluation_results[model][eval_model]["explicit_constraints"][i]["evaluation_label"] == "无需评估":
                    constraints_evaluation_results[model][eval_model]["explicit_constraints"][i]["evaluation_label"] = "符合"
                    
            if type(model_constraint_evaluation_results[eval_model]["implicit_constraints"]) == str:
                if "```json\n" in model_constraint_evaluation_results[eval_model]["implicit_constraints"]:
                    model_constraint_evaluation_results[eval_model]["implicit_constraints"] = model_constraint_evaluation_results[eval_model]["implicit_constraints"].split("```json\n")[1].split("\n```")[0]
                constraints_evaluation_results[model][eval_model]["implicit_constraints"] = json.loads(clean_json_string(model_constraint_evaluation_results[eval_model]["implicit_constraints"]))["implicit_constraints"]
            else:
                constraints_evaluation_results[model][eval_model]["implicit_constraints"] = model_constraint_evaluation_results[eval_model]["implicit_constraints"]["implicit_constraints"]
            for i in range(len(constraints_evaluation_results[model][eval_model]["implicit_constraints"])):
                if "evaluation_label" in constraints_evaluation_results[model][eval_model]["implicit_constraints"][i].keys():
                    if constraints_evaluation_results[model][eval_model]["implicit_constraints"][i]["evaluation_label"] == "无需评估":
                        constraints_evaluation_results[model][eval_model]["implicit_constraints"][i]["evaluation_label"] = "符合"
        except Exception as e:
            print(f"{model}显式约束和隐式约束{eval_model}评估结果读取失败: {e}")
            continue
with _workspace.open_file(constraint_evaluation_result_file_path, "w", encoding="utf-8") as f:
    json.dump(constraints_evaluation_results, f, ensure_ascii=False, indent=4)

# 变量和参数评估结果
variables_and_parameters_evaluation_results = {}
for model in model_list:
    variable_and_parameter_model_evaluation_result_file_path = f"{output_dir}/{model}_{rule_name}{chunk_tag}_variable_and_parameter_eval.json"
    with _workspace.open_file(variable_and_parameter_model_evaluation_result_file_path, "r", encoding="utf-8") as f:
        variable_and_parameters_evaluation_results = json.load(f)
    variables_and_parameters_evaluation_results[model] = {}
    for eval_model in eval_model_list:
        try:
            if type(variable_and_parameters_evaluation_results[eval_model]) == str:
                if "```json\n" in variable_and_parameters_evaluation_results[eval_model]:
                    variable_and_parameters_evaluation_results[eval_model] = variable_and_parameters_evaluation_results[eval_model].split("```json\n")[1].split("\n```")[0]
                variables_and_parameters_evaluation_results[model][eval_model] = json.loads(repair_truncated_by_last_evaluation_reason(clean_json_string(variable_and_parameters_evaluation_results[eval_model])))
            else:
                variables_and_parameters_evaluation_results[model][eval_model] = variable_and_parameters_evaluation_results[eval_model]
            for i in range(len(variables_and_parameters_evaluation_results[model][eval_model]["variables_and_parameters"])):
                if "evaluation_label" in variables_and_parameters_evaluation_results[model][eval_model]["variables_and_parameters"][i]:
                    if variables_and_parameters_evaluation_results[model][eval_model]["variables_and_parameters"][i]["evaluation_label"] == "无需评估":
                        variables_and_parameters_evaluation_results[model][eval_model]["variables_and_parameters"][i]["evaluation_label"] = "符合"
        except Exception as e:
            print(f"{model}变量和参数{eval_model}评估结果读取失败: {e}")
            continue
with _workspace.open_file(variable_and_parameter_evaluation_result_file_path, "w", encoding="utf-8") as f:
    json.dump(variables_and_parameters_evaluation_results, f, ensure_ascii=False, indent=4)