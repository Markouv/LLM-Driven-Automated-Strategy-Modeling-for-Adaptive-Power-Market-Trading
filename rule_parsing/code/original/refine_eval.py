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
input_dir = _workspace.resolve_path(f'code/rule_parsing/results/result_{chunk_tag}_{time_str}_refine_eval_refine')
# input_dir = f"code/rule_parsing/results/result_{time_str}_refine_eval_refine_eval"
# 输出目录
output_dir = _workspace.resolve_path(f'code/rule_parsing/results/result_{chunk_tag}_{time_str}_refine_eval_refine_eval')
# output_dir = f"code/rule_parsing/results/result_{time_str}_refine_eval_refine_eval_refine"
_workspace.mapped_call(os.makedirs, [0], output_dir, exist_ok=True)
rule_file_path = f"rules/{rule_name}/{chunk_tag}.txt"

# 读取规则文本
with _workspace.open_file(rule_file_path, "r", encoding="utf-8") as f:
    rule = f.read()

# 模型列表
model_list = ["claude", "gpt", "gemini", "grok", "qwen", "deepseek", "kimi", "seed"]
# model_list = ["claude"]
eval_model_list = ["claude", "gpt", "gemini", "grok", "qwen", "deepseek", "kimi", "seed"]
# eval_model_list = ["claude", "gpt", "gemini", "grok", "qwen", "deepseek", "seed"]
N = len(eval_model_list)


# 评估修正后的优化目标
print("-"*66 + "\n" + "开始评估修正后的优化目标" + "\n" + "-"*66 + "\n")

def eval_refined_objective_task(model, eval_model, model_refined_objective_results):
    try:
        eval_result = generate_text(
            model_name=eval_model,
            prompt=evaluate_refined_optimization_objective_prompt["user_prompt"].format(
                rule_text=rule,
                optimization_objective=model_refined_objective_results["optimization_objective"]
            ),
            system_prompt=evaluate_refined_optimization_objective_prompt["system_prompt"]
        )
        if "```json\n" in eval_result:
            eval_result = json.loads(eval_result.split("```json\n")[1].split("\n```")[0])
        else:
            eval_result = json.loads(eval_result)
        print("-"*66 + "\n" + f"{eval_model}评估{model}的优化目标完成" + "\n" + "-"*66 + "\n")
        return (eval_model, eval_result)
    except Exception as e:
        print("-"*66 + "\n" + f"{eval_model}评估{model}的优化目标失败: {e}" + "\n" + "-"*66 + "\n")
        if eval_result is not None:
            return (eval_model, eval_result)
        else:
            return None

for model in model_list:
    model_refine_objective_file_path = f"{input_dir}/{model}_{rule_name}_objective_refine.json"
    model_refine_eval_objective_result_file_path = f"{output_dir}/{model}_{rule_name}{chunk_tag}_objective_eval.json"
    with _workspace.open_file(model_refine_objective_file_path, "r", encoding="utf-8") as f:
        model_refined_objective_results = json.load(f)
        
    if _workspace.mapped_call(os.path.exists, [0], model_refine_eval_objective_result_file_path):
        with _workspace.open_file(model_refine_eval_objective_result_file_path, "r", encoding="utf-8") as f:
            model_refine_eval_objective_result = json.load(f)
    else:
        model_refine_eval_objective_result = {}

    with concurrent.futures.ThreadPoolExecutor(max_workers=len(eval_model_list)) as executor:
        future_to_eval_model = {
            executor.submit(eval_refined_objective_task, model, eval_model, model_refined_objective_results): eval_model 
            for eval_model in eval_model_list if eval_model not in model_refine_eval_objective_result.keys()
        }
        for future in concurrent.futures.as_completed(future_to_eval_model):
            if future.result() is not None:
                eval_model, eval_result = future.result()
                model_refine_eval_objective_result[eval_model] = eval_result
            else:
                continue
    with _workspace.open_file(model_refine_eval_objective_result_file_path, "w", encoding="utf-8") as f:
        json.dump(model_refine_eval_objective_result, f, ensure_ascii=False, indent=4)
        

# 显式约束和隐式约束评估
print("-"*66 + "\n" + "开始显式约束和隐式约束评估" + "\n" + "-"*66 + "\n")

def eval_refined_constraint_task(model, eval_model, model_refined_constraint_results):
    eval_result = {"explicit_constraints": None, "implicit_constraints": None}
    try:
        explicit_eval_result = generate_text(
            model_name=eval_model,
            prompt=evaluate_refined_explicit_and_implicit_constraints_prompt["user_prompt"].format(
                rule_text=rule,
                explicit_constraints=str(model_refined_constraint_results["explicit_constraints"]).replace("{", '{{').replace("}", '}}'),
                implicit_constraints=""
            ),
            system_prompt=evaluate_refined_explicit_and_implicit_constraints_prompt["system_prompt"]
        )
        
        implicit_eval_result = generate_text(
            model_name=eval_model,
            prompt=evaluate_refined_explicit_and_implicit_constraints_prompt["user_prompt"].format(
                rule_text=rule,
                explicit_constraints="",
                implicit_constraints=str(model_refined_constraint_results["implicit_constraints"]).replace("{", '{{').replace("}", '}}')
            ),
            system_prompt=evaluate_refined_explicit_and_implicit_constraints_prompt["system_prompt"]
        )
        
        if "```json\n" in explicit_eval_result:
            eval_result["explicit_constraints"] = json.loads(explicit_eval_result.split("```json\n")[1].split("\n```")[0])
        else:
            eval_result["explicit_constraints"] = json.loads(explicit_eval_result)
            
        if "```json\n" in implicit_eval_result:
            eval_result["implicit_constraints"] = json.loads(implicit_eval_result.split("```json\n")[1].split("\n```")[0])
        else:
            eval_result["implicit_constraints"] = json.loads(implicit_eval_result)
        print("-"*66 + "\n" + f"{eval_model}评估{model}的显式约束和隐式约束完成" + "\n" + "-"*66 + "\n")
        return (eval_model, eval_result)
    except Exception as e:
        print("-"*66 + "\n" + f"{eval_model}评估{model}的显式约束和隐式约束失败: {e}" + "\n" + "-"*66 + "\n")
        if explicit_eval_result is not None and implicit_eval_result is not None:
            eval_result["explicit_constraints"] = explicit_eval_result
            eval_result["implicit_constraints"] = implicit_eval_result
            return (eval_model, eval_result)
        else:
            return None
    
for model in model_list:
    model_refine_constraint_file_path = f"{input_dir}/{model}_{rule_name}_constraint_refine.json"
    model_refine_eval_constraint_result_file_path = f"{output_dir}/{model}_{rule_name}{chunk_tag}_constraint_eval.json"
    with _workspace.open_file(model_refine_constraint_file_path, "r", encoding="utf-8") as f:
        model_refined_constraint_results = json.load(f)
        
    if _workspace.mapped_call(os.path.exists, [0], model_refine_eval_constraint_result_file_path):
        with _workspace.open_file(model_refine_eval_constraint_result_file_path, "r", encoding="utf-8") as f:
            model_refine_eval_constraint_result = json.load(f)
    else:
        model_refine_eval_constraint_result = {}

    with concurrent.futures.ThreadPoolExecutor(max_workers=len(eval_model_list)) as executor:
        future_to_eval_model = {
            executor.submit(eval_refined_constraint_task, model, eval_model, model_refined_constraint_results): eval_model 
            for eval_model in eval_model_list if eval_model not in model_refine_eval_constraint_result.keys()
        }
        for future in concurrent.futures.as_completed(future_to_eval_model):
            if future.result() is not None:
                eval_model, eval_result = future.result()
                model_refine_eval_constraint_result[eval_model] = eval_result
            else:
                continue
    with _workspace.open_file(model_refine_eval_constraint_result_file_path, "w", encoding="utf-8") as f:
        json.dump(model_refine_eval_constraint_result, f, ensure_ascii=False, indent=4)
       
        
# 变量和参数评估
print("-"*66 + "\n" + "开始变量和参数评估" + "\n" + "-"*66 + "\n")

def eval_refined_variable_and_parameter_task(model, eval_model, model_refined_variable_and_parameter_results):
    try:
        eval_result = generate_text(
            model_name=eval_model,
            prompt=evaluate_refined_variables_and_parameters_prompt["user_prompt"].format(
                rule_text=rule,
                variables_and_parameters=model_refined_variable_and_parameter_results["variables_and_parameters"]
            ),
            system_prompt=evaluate_refined_variables_and_parameters_prompt["system_prompt"]
        )
        if "```json\n" in eval_result:
            eval_result = json.loads(eval_result.split("```json\n")[1].split("\n```")[0])
        else:
            eval_result = json.loads(eval_result)
        print("-"*66 + "\n" + f"{eval_model}评估{model}的变量和参数完成" + "\n" + "-"*66 + "\n")
        return (eval_model, eval_result)
    except Exception as e:
        print("-"*66 + "\n" + f"{eval_model}评估{model}的变量和参数失败: {e}" + "\n" + "-"*66 + "\n")
        if eval_result is not None:
            return (eval_model, eval_result)
        else:
            return None
    
for model in model_list:
    model_refine_variable_and_parameter_file_path = f"{input_dir}/{model}_{rule_name}_variable_and_parameter_refine.json"
    model_refine_eval_variable_and_parameter_result_file_path = f"{output_dir}/{model}_{rule_name}{chunk_tag}_variable_and_parameter_eval.json"
    with _workspace.open_file(model_refine_variable_and_parameter_file_path, "r", encoding="utf-8") as f:
        model_refined_variable_and_parameter_results = json.load(f)
    
    if _workspace.mapped_call(os.path.exists, [0], model_refine_eval_variable_and_parameter_result_file_path):
        with _workspace.open_file(model_refine_eval_variable_and_parameter_result_file_path, "r", encoding="utf-8") as f:
            model_refine_eval_variable_and_parameter_result = json.load(f)
    else:
        model_refine_eval_variable_and_parameter_result = {}

    with concurrent.futures.ThreadPoolExecutor(max_workers=len(eval_model_list)) as executor:
        future_to_eval_model = {
            executor.submit(eval_refined_variable_and_parameter_task, model, eval_model, model_refined_variable_and_parameter_results): eval_model 
            for eval_model in eval_model_list if eval_model not in model_refine_eval_variable_and_parameter_result.keys()
        }
        for future in concurrent.futures.as_completed(future_to_eval_model):
            if future.result() is not None:
                eval_model, eval_result = future.result()
                model_refine_eval_variable_and_parameter_result[eval_model] = eval_result
            else:
                continue
    with _workspace.open_file(model_refine_eval_variable_and_parameter_result_file_path, "w", encoding="utf-8") as f:
        json.dump(model_refine_eval_variable_and_parameter_result, f, ensure_ascii=False, indent=4)