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

from rule_parsing.code.prompts.structure_prompt import *
from utils.code.API.api import *
import json
import concurrent.futures
from datetime import datetime
import os

rule_name = "rule_shanxi"
chunk_tag = "shanxi_jiesuan"
time_str = "20260609"

# 输入目录
input_dir = _workspace.resolve_path(f'code/rule_parsing/results/result_{chunk_tag}_{time_str}_refine_eval')
# 输出目录
output_dir = _workspace.resolve_path(f'code/rule_parsing/results/result_{chunk_tag}_{time_str}_refine_eval_refine')
_workspace.mapped_call(os.makedirs, [0], output_dir, exist_ok=True)
rule_file_path = f"rules/{rule_name}/{chunk_tag}.txt"
# 数学模型结果文件路径
mathematical_model_result_file_path = f"{input_dir}/{rule_name}{chunk_tag}_mathematical_model.json"
# 优化目标评估结果文件路径
objective_evaluation_result_file_path = f"{input_dir}/{rule_name}{chunk_tag}_objective_evaluation.json"
# 显式约束和隐式约束评估结果文件路径
constraint_evaluation_result_file_path = f"{input_dir}/{rule_name}{chunk_tag}_constraint_evaluation.json"
# 变量和参数评估结果文件路径
variable_and_parameter_evaluation_result_file_path = f"{input_dir}/{rule_name}{chunk_tag}_variable_and_parameter_evaluation.json"

# 读取规则文本
with _workspace.open_file(rule_file_path, "r", encoding="utf-8") as f:
    rule = f.read()

# 读取数学模型结果
with _workspace.open_file(mathematical_model_result_file_path, "r", encoding="utf-8") as f:
    mathematical_model_result = json.load(f)

# 读取优化目标评估结果
with _workspace.open_file(objective_evaluation_result_file_path, "r", encoding="utf-8") as f:
    objective_evaluation_result = json.load(f)

# 读取显式约束和隐式约束评估结果
with _workspace.open_file(constraint_evaluation_result_file_path, "r", encoding="utf-8") as f:
    constraint_evaluation_result = json.load(f)

# 读取变量和参数评估结果
with _workspace.open_file(variable_and_parameter_evaluation_result_file_path, "r", encoding="utf-8") as f:
    variable_and_parameter_evaluation_result = json.load(f)

# 模型列表
model_list = ["claude", "gpt", "gemini", "grok", "qwen", "deepseek", "kimi", "seed"]
model_list = ["gpt"]
eval_model_list = ["claude", "gpt", "gemini", "grok", "qwen", "deepseek", "kimi", "seed"]
# eval_model_list = ["deepseek", "seed", "grok"]
N = len(eval_model_list)


# 修正优化目标
def refine_objective_task(model):
    model_objective_refine_file_path = f"{output_dir}/{model}_{rule_name}_objective_refine.json"
    model_objective_refine = {"optimization_objective": []}
    for i in range(len(mathematical_model_result[model]["optimization_objective"])):
        evaluation_result = ""
        vote_count = 0
        for eval_model in eval_model_list:
            if i < len(objective_evaluation_result[model][eval_model]["optimization_objective"]):
                if "evaluation_label" in objective_evaluation_result[model][eval_model]["optimization_objective"][i].keys():
                    if "evaluation_reason" in objective_evaluation_result[model][eval_model]["optimization_objective"][i].keys():
                        if objective_evaluation_result[model][eval_model]["optimization_objective"][i]["evaluation_label"] != "符合":
                            vote_count += 1
                            evaluation_result += f"{eval_model}: {objective_evaluation_result[model][eval_model]['optimization_objective'][i]['evaluation_reason']}\n"
                
        if vote_count > N / 2:
            try:
                # model_objective_refine_result = generate_text(
                #     model_name=model,
                #     prompt=refine_optimization_objective_prompt["user_prompt"].format(
                #         rule_text=rule,
                #         optimization_objective=mathematical_model_result[model]["optimization_objective"][i],
                #         evaluation_results=evaluation_result
                #     ),
                #     system_prompt=refine_optimization_objective_prompt["system_prompt"]
                # )
                # if "```json\n" in model_objective_refine_result:
                #     model_objective_refine_result = json.loads(model_objective_refine_result.split("```json\n")[1].split("\n```")[0])
                # else:
                #     model_objective_refine_result = json.loads(model_objective_refine_result)
                # model_objective_refine["optimization_objective"].append(model_objective_refine_result)
                print("-"*66 + "\n" + f"{model}第{i+1}个优化目标修正完成" + "\n" + "-"*66 + "\n")
            except Exception as e:
                print("-"*66 + "\n" + f"{model}第{i+1}个优化目标修正失败: {e}" + "\n" + "-"*66 + "\n")
                # if model_objective_refine_result is not None:
                #     model_objective_refine["optimization_objective"].append(model_objective_refine_result)
                # else:
                #     model_objective_refine["optimization_objective"].append({"description": "待修正"})
        else:
            mathematical_model_result[model]["optimization_objective"][i]["evaluation_label"] = "符合"
            model_objective_refine["optimization_objective"].append(mathematical_model_result[model]["optimization_objective"][i])
    # with open(model_objective_refine_file_path, "w", encoding="utf-8") as f:
    #     json.dump(model_objective_refine, f, ensure_ascii=False, indent=4)
    print("-"*66 + "\n" + f"{model}优化目标修正完成" + "\n" + "-"*66 + "\n")

with concurrent.futures.ThreadPoolExecutor() as executor:
    futures = [executor.submit(refine_objective_task, model) for model in model_list]
    for f in concurrent.futures.as_completed(futures):
        f.result()

# 修正显式约束和隐式约束
def refine_constraint_task(model):
    model_constraint_refine_file_path = f"{output_dir}/{model}_{rule_name}_constraint_refine.json"
    model_constraint_refine = {"explicit_constraints": [], "implicit_constraints": []}
    for i in range(len(mathematical_model_result[model]["explicit_constraints"])):
        evaluation_result = ""
        vote_count = 0
        for eval_model in eval_model_list:
            if i < len(constraint_evaluation_result[model][eval_model]["explicit_constraints"]):
                if "evaluation_label" in constraint_evaluation_result[model][eval_model]["explicit_constraints"][i].keys():
                    if constraint_evaluation_result[model][eval_model]["explicit_constraints"][i]["evaluation_label"] != "符合" \
                    and "evaluation_reason" in constraint_evaluation_result[model][eval_model]["explicit_constraints"][i].keys():
                        vote_count += 1
                        evaluation_result += f"{eval_model}: {constraint_evaluation_result[model][eval_model]['explicit_constraints'][i]['evaluation_reason']}\n"
        if vote_count > N / 2:
            model_constraint_refine_result = None
            try:
                # model_constraint_refine_result = generate_text(
                #     model_name=model,
                #     prompt=refine_explicit_and_implicit_constraints_prompt["user_prompt"].format(
                #         rule_text=rule,
                #         explicit_and_implicit_constraints=mathematical_model_result[model]["explicit_constraints"][i],
                #         evaluation_results=evaluation_result
                #     ),
                #     system_prompt=refine_explicit_and_implicit_constraints_prompt["system_prompt"]
                # )
                # if "```json\n" in model_constraint_refine_result:
                #     model_constraint_refine_result = json.loads(model_constraint_refine_result.split("```json\n")[1].split("\n```")[0])
                # else:
                #     model_constraint_refine_result = json.loads(model_constraint_refine_result)
                # model_constraint_refine["explicit_constraints"].append(model_constraint_refine_result)
                print("-"*66 + "\n" + f"{model}第{i+1}个显式约束修正完成" + "\n" + "-"*66 + "\n")
            except Exception as e:
                print("-"*66 + "\n" + f"{model}第{i+1}个显式约束修正失败: {e}" + "\n" + "-"*66 + "\n")
                # if model_constraint_refine_result is not None:
                #     model_constraint_refine["explicit_constraints"].append(model_constraint_refine_result)
                # else:
                #     model_constraint_refine["explicit_constraints"].append({"description": "待修正"})
        else:
            mathematical_model_result[model]["explicit_constraints"][i]["evaluation_label"] = "符合"
            model_constraint_refine["explicit_constraints"].append(mathematical_model_result[model]["explicit_constraints"][i])

    for i in range(len(mathematical_model_result[model]["implicit_constraints"])):
        evaluation_result = ""
        vote_count = 0
        for eval_model in eval_model_list:
            if "implicit_constraints" in constraint_evaluation_result[model][eval_model].keys():
                if i < len(constraint_evaluation_result[model][eval_model]["implicit_constraints"]):
                    if constraint_evaluation_result[model][eval_model]["implicit_constraints"][i]["evaluation_label"] != "符合":
                        vote_count += 1
                        evaluation_result += f"{eval_model}: {constraint_evaluation_result[model][eval_model]['implicit_constraints'][i]['evaluation_reason']}\n"
        if vote_count > N / 2:
            # model_constraint_refine_result = None
            try:
                # model_constraint_refine_result = generate_text(
                #     model_name=model,
                #     prompt=refine_explicit_and_implicit_constraints_prompt["user_prompt"].format(
                #         rule_text=rule,
                #         explicit_and_implicit_constraints=mathematical_model_result[model]["implicit_constraints"][i],
                #         evaluation_results=evaluation_result
                #     ),
                #     system_prompt=refine_explicit_and_implicit_constraints_prompt["system_prompt"]
                # )
                # if "```json\n" in model_constraint_refine_result:
                #     model_constraint_refine_result = json.loads(model_constraint_refine_result.split("```json\n")[1].split("\n```")[0])
                # else:
                #     model_constraint_refine_result = json.loads(model_constraint_refine_result)
                # model_constraint_refine["implicit_constraints"].append(model_constraint_refine_result)
                print("-"*66 + "\n" + f"{model}第{i+1}个隐式约束修正完成" + "\n" + "-"*66 + "\n")
            except Exception as e:
                print("-"*66 + "\n" + f"{model}第{i+1}个隐式约束修正失败: {e}" + "\n" + "-"*66 + "\n")
                # if model_constraint_refine_result is not None:
                #     model_constraint_refine["implicit_constraints"].append(model_constraint_refine_result)
                # else:
                #     model_constraint_refine["implicit_constraints"].append({"description": "待修正"})
        else:
            mathematical_model_result[model]["implicit_constraints"][i]["evaluation_label"] = "符合"
            model_constraint_refine["implicit_constraints"].append(mathematical_model_result[model]["implicit_constraints"][i])
    # with open(model_constraint_refine_file_path, "w", encoding="utf-8") as f:
    #     json.dump(model_constraint_refine, f, ensure_ascii=False, indent=4)
    print("-"*66 + "\n" + f"{model}显式约束和隐式约束修正完成" + "\n" + "-"*66 + "\n")

with concurrent.futures.ThreadPoolExecutor() as executor:
    futures = [executor.submit(refine_constraint_task, model) for model in model_list]
    for f in concurrent.futures.as_completed(futures):
        f.result()
    
# 修正变量和参数
def refine_variable_and_parameter_task(model):
    model_variable_and_parameter_refine_file_path = f"{output_dir}/{model}_{rule_name}_variable_and_parameter_refine.json"
    model_variable_and_parameter_refine = {"variables_and_parameters": []}
    for i in range(len(mathematical_model_result[model]["variables_and_parameters"])):
        evaluation_result = ""
        vote_count = 0
        for eval_model in eval_model_list:
            if i < len(variable_and_parameter_evaluation_result[model][eval_model]["variables_and_parameters"]):
                if "evaluation_label" in variable_and_parameter_evaluation_result[model][eval_model]["variables_and_parameters"][i].keys():
                    if variable_and_parameter_evaluation_result[model][eval_model]["variables_and_parameters"][i]["evaluation_label"] != "符合":
                        vote_count += 1
                        evaluation_result += f"{eval_model}: {variable_and_parameter_evaluation_result[model][eval_model]['variables_and_parameters'][i]['evaluation_reason']}\n"
        if vote_count > N / 2:
            model_variable_and_parameter_refine_result = None
            try:
                # model_variable_and_parameter_refine_result = generate_text(
                #     model_name=model,
                #     prompt=refine_variables_and_parameters_prompt["user_prompt"].format(
                #         rule_text=rule,
                #         variables_and_parameters=mathematical_model_result[model]["variables_and_parameters"][i],
                #         evaluation_results=evaluation_result
                #     ),
                #     system_prompt=refine_variables_and_parameters_prompt["system_prompt"]
                # )
                # if "```json\n" in model_variable_and_parameter_refine_result:
                #     model_variable_and_parameter_refine_result = json.loads(model_variable_and_parameter_refine_result.split("```json\n")[1].split("\n```")[0])
                # else:
                #     model_variable_and_parameter_refine_result = json.loads(model_variable_and_parameter_refine_result)
                # model_variable_and_parameter_refine["variables_and_parameters"].append(model_variable_and_parameter_refine_result)
                print("-"*66 + "\n" + f"{model}第{i+1}个变量和参数修正完成" + "\n" + "-"*66 + "\n")
            except Exception as e:
                print("-"*66 + "\n" + f"{model}第{i+1}个变量和参数修正失败: {e}" + "\n" + "-"*66 + "\n")
                # if model_variable_and_parameter_refine_result is not None:
                #     model_variable_and_parameter_refine["variables_and_parameters"].append(model_variable_and_parameter_refine_result)
                # else:
                #     model_variable_and_parameter_refine["variables_and_parameters"].append({"description": "待修正"})
        else:
            mathematical_model_result[model]["variables_and_parameters"][i]["evaluation_label"] = "符合"
            model_variable_and_parameter_refine["variables_and_parameters"].append(mathematical_model_result[model]["variables_and_parameters"][i])
    # with open(model_variable_and_parameter_refine_file_path, "w", encoding="utf-8") as f:
    #     json.dump(model_variable_and_parameter_refine, f, ensure_ascii=False, indent=4)
    print("-"*66 + "\n" + f"{model}变量和参数修正完成" + "\n" + "-"*66 + "\n")

with concurrent.futures.ThreadPoolExecutor() as executor:
    futures = [executor.submit(refine_variable_and_parameter_task, model) for model in model_list]
    for f in concurrent.futures.as_completed(futures):
        f.result()