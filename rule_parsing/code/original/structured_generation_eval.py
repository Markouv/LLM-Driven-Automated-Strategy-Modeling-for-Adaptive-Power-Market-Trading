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
import numpy as np
import json
import random
import concurrent.futures
from datetime import datetime
import os
import re

rule_name = "rule_shanxi"
chunk_tag = "shanxi_jiesuan"
time_str = "20260609"

# 输出目录
output_dir = _workspace.resolve_path(f'code/rule_parsing/results/result_{chunk_tag}_{time_str}')
_workspace.mapped_call(os.makedirs, [0], output_dir, exist_ok=True)
rule_file_path = f"rules/{rule_name}/{chunk_tag}.txt"
# 模型列表
model_list = ["claude", "gpt", "gemini", "grok", "qwen", "deepseek", "kimi", "seed"]
# model_list = ["claude", "gpt", "gemini", "grok", "qwen", "deepseek", "seed"]
eval_model_list = ["claude", "gpt", "gemini", "grok", "qwen", "deepseek", "kimi", "seed"]
# eval_model_list = ["claude", "gpt", "gemini", "grok", "qwen", "deepseek", "seed"]
N = len(model_list)

# 读取规则文本
with _workspace.open_file(rule_file_path, "r", encoding="utf-8") as f:
    rule = f.read()

def merge_nested(base, new):
    """
    递归合并字典/列表：
    - dict: 逐键合并
    - list: 追加
    - 其他: 覆盖
    """
    if new is None:
        return base
    if base is None:
        return new
    if isinstance(base, dict) and isinstance(new, dict):
        for k, v in new.items():
            if k in base:
                base[k] = merge_nested(base[k], v)
            else:
                base[k] = v
        return base
    if isinstance(base, list) and isinstance(new, list):
        base.extend(new)
        return base
    return new


# 提取摘要JSON
def get_json_result(model, model_json_results, rule_text):
    try:
        if model not in model_json_results.keys():
            json_result = generate_text(
                model_name=model,
                prompt=generate_json_prompt["user_prompt"].format(rule_text=rule_text),
                system_prompt=generate_json_prompt["system_prompt"]
            )
            if "```json\n" in json_result:
                json_result = json.loads(json_result.split("```json\n")[1].split("\n```")[0])
            else:
                json_result = json.loads(json_result)
            print("-"*66 + "\n" + f"{model}摘要JSON提取完成" + "\n" + "-"*66 + "\n")
            return model, json_result
    except Exception as e:
        print("-"*66 + "\n" + f"{model}摘要JSON提取失败: {e}" + "\n" + "-"*66 + "\n")
        if json_result is not None:
            return model, json_result
        else:
            return None


# 构建数学模型
def get_mathematical_model_result(model, model_mathematical_model_results, model_json_results):
    try:
        if model not in model_mathematical_model_results.keys() and model in model_json_results.keys():
            # 将字典转换为JSON字符串，确保特殊字符被正确转义
            json_schema_str = json.dumps(model_json_results[model], ensure_ascii=False, indent=2)
            mathematical_model_result = generate_text(
                model_name=model,
                prompt=mathematical_model_prompt["user_prompt"].format(
                    json_schema=json_schema_str,
                    notation_normalization=notation_normalization
                ),
                system_prompt=mathematical_model_prompt["system_prompt"]
            )
            # 提取JSON字符串
            if "```json\n" in mathematical_model_result:
                json_str = mathematical_model_result.split("```json\n")[1].split("\n```")[0]
            elif "```json" in mathematical_model_result:
                # 处理没有换行的情况
                json_str = mathematical_model_result.split("```json")[1].split("```")[0]
            else:
                json_str = mathematical_model_result.strip()

            # 解析JSON
            mathematical_model_result = json.loads(json_str)

            print("-"*66 + "\n" + f"{model}数学模型构建完成" + "\n" + "-"*66 + "\n")
            return model, mathematical_model_result
    except Exception as e:
        print("-"*66 + "\n" + f"{model}数学模型构建失败: {e}" + "\n" + "-"*66 + "\n")
        if json_str is not None:
            return model, json_str
        else:
            return None


# 优化目标评估
def eval_objective_task(model, eval_model, model_objective_evaluation_results, model_mathematical_model_results, rule_text):
    try:
        if eval_model not in model_objective_evaluation_results.keys() and model in model_mathematical_model_results.keys():
            eval_result = generate_text(
                model_name=eval_model,
                prompt=evaluate_optimization_objective_prompt["user_prompt"].format(
                    rule_text=rule_text,
                    optimization_objective=model_mathematical_model_results[model]["optimization_objective"]
                ),
                system_prompt=evaluate_optimization_objective_prompt["system_prompt"]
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


# 显式约束和隐式约束评估
def eval_constraint_task(model, eval_model, model_constraint_evaluation_results, model_mathematical_model_results, rule_text):
    try:
        if eval_model not in model_constraint_evaluation_results.keys() and model in model_mathematical_model_results.keys():
            eval_result = generate_text(
                model_name=eval_model,
                prompt=evaluate_explicit_and_implicit_constraints_prompt["user_prompt"].format(
                    rule_text=rule_text,
                    explicit_constraints=model_mathematical_model_results[model]["explicit_constraints"],
                    implicit_constraints=model_mathematical_model_results[model]["implicit_constraints"]
                ),
                system_prompt=evaluate_explicit_and_implicit_constraints_prompt["system_prompt"]
            )
            if "```json\n" in eval_result:
                eval_result = eval_result.split("```json\n")[1].split("\n```")[0]
            else:
                eval_result = eval_result
            print("-"*66 + "\n" + f"{eval_model}评估{model}的显式约束和隐式约束完成" + "\n" + "-"*66 + "\n")
            return (eval_model, eval_result)
    except Exception as e:
        print("-"*66 + "\n" + f"{eval_model}评估{model}的显式约束和隐式约束失败: {e}" + "\n" + "-"*66 + "\n")
        if eval_result is not None:
            return (eval_model, eval_result)
        else:
            return None


# 变量和参数评估
def eval_variable_param_task(model, eval_model, model_variable_and_parameter_evaluation_results, model_mathematical_model_results, rule_text):
    try:
        if eval_model not in model_variable_and_parameter_evaluation_results.keys() and model in model_mathematical_model_results.keys():
            eval_result = generate_text(
                model_name=eval_model,
                prompt=evaluate_variables_and_parameters_prompt["user_prompt"].format(
                    rule_text=rule_text,
                    variables_and_parameters=model_mathematical_model_results[model]["variables_and_parameters"]
                ),
                system_prompt=evaluate_variables_and_parameters_prompt["system_prompt"]
            )
            if "```json\n" in eval_result:
                eval_result = eval_result.split("```json\n")[1].split("\n```")[0]
            else:
                eval_result = eval_result
            print("-"*66 + "\n" + f"{eval_model}评估{model}的变量和参数完成" + "\n" + "-"*66 + "\n")
            return (eval_model, eval_result)
    except Exception as e:
        print("-"*66 + "\n" + f"{eval_model}评估{model}的变量和参数失败: {e}" + "\n" + "-"*66 + "\n")
        if eval_result is not None:
            return (eval_model, eval_result)
        else:
            return None

if __name__ == "__main__":
    # JSON结果文件路径
    json_result_file_path = f"{output_dir}/{rule_name}{chunk_tag}_model_json.json"
    # 数学模型结果文件路径
    mathematical_model_result_file_path = f"{output_dir}/{rule_name}{chunk_tag}_mathematical_model.json"

    # 提取摘要JSON
    if _workspace.mapped_call(os.path.exists, [0], json_result_file_path):
        with _workspace.open_file(json_result_file_path, "r", encoding="utf-8") as f:
            model_json_results = json.load(f)
    else:
        model_json_results = {}
    print("-"*66 + "\n" + "开始提取摘要JSON" + "\n" + "-"*66 + "\n")
    with concurrent.futures.ThreadPoolExecutor(max_workers=len(model_list)) as executor:
        future_to_model = {
            executor.submit(get_json_result, model, model_json_results, rule): model
            for model in model_list
        }
        for future in concurrent.futures.as_completed(future_to_model):
            if future.result() is not None:
                model, json_result = future.result()
                model_json_results[model] = json_result
            else:
                continue
    with _workspace.open_file(json_result_file_path, "w", encoding="utf-8") as f:
        json.dump(model_json_results, f, ensure_ascii=False, indent=4)
    print("-"*66 + "\n" + "摘要JSON提取完成" + "\n" + "-"*66 + "\n")

    # 构建数学模型
    if _workspace.mapped_call(os.path.exists, [0], mathematical_model_result_file_path):
        with _workspace.open_file(mathematical_model_result_file_path, "r", encoding="utf-8") as f:
            model_mathematical_model_results = json.load(f)
    else:
        model_mathematical_model_results = {}
    print("-"*66 + "\n" + f"开始构建数学模型" + "\n" + "-"*66 + "\n")
    with concurrent.futures.ThreadPoolExecutor(max_workers=len(model_list)) as executor:
        future_to_model = {
            executor.submit(
                get_mathematical_model_result,
                model,
                model_mathematical_model_results,
                model_json_results
            ): model
            for model in model_list
        }
        for future in concurrent.futures.as_completed(future_to_model):
            if future.result() is not None:
                model, mathematical_model_result = future.result()
                model_mathematical_model_results[model] = mathematical_model_result
            else:
                continue
    with _workspace.open_file(mathematical_model_result_file_path, "w", encoding="utf-8") as f:
        json.dump(model_mathematical_model_results, f, ensure_ascii=False, indent=4)
    print("-"*66 + "\n" + f"数学模型构建完成" + "\n" + "-"*66 + "\n")

    # 评估JSON
    print("-"*66 + "\n" + f"开始评估JSON" + "\n" + "-"*66 + "\n")

    # 优化目标评估
    print("-"*66 + "\n" + f"开始优化目标评估" + "\n" + "-"*66 + "\n")
    chunk_objective_evaluations = {}
    for model in model_list:
        model_objective_evaluation_result_file_path = f"{output_dir}/{model}_{rule_name}{chunk_tag}_objective_eval.json"
        if _workspace.mapped_call(os.path.exists, [0], model_objective_evaluation_result_file_path):
            with _workspace.open_file(model_objective_evaluation_result_file_path, "r", encoding="utf-8") as f:
                model_objective_evaluation_results = json.load(f)
        else:
            model_objective_evaluation_results = {}
        with concurrent.futures.ThreadPoolExecutor(max_workers=len(eval_model_list)) as executor:
            future_to_eval_model = {
                executor.submit(
                    eval_objective_task,
                    model,
                    eval_model,
                    model_objective_evaluation_results,
                    model_mathematical_model_results,
                    rule
                ): eval_model
                for eval_model in eval_model_list
            }
            for future in concurrent.futures.as_completed(future_to_eval_model):
                if future.result() is not None:
                    eval_model, eval_result = future.result()
                    model_objective_evaluation_results[eval_model] = eval_result
                else:
                    continue
        with _workspace.open_file(model_objective_evaluation_result_file_path, "w", encoding="utf-8") as f:
            json.dump(model_objective_evaluation_results, f, ensure_ascii=False, indent=4)
        chunk_objective_evaluations[model] = model_objective_evaluation_results
    print("-"*66 + "\n" + f"优化目标评估完成" + "\n" + "-"*66 + "\n")

    # 显式约束和隐式约束评估
    print("-"*66 + "\n" + f"开始显式约束和隐式约束评估" + "\n" + "-"*66 + "\n")
    chunk_constraint_evaluations = {}
    for model in model_list:
        model_constraint_evaluation_result_file_path = f"{output_dir}/{model}_{rule_name}{chunk_tag}_constraint_eval.json"
        if _workspace.mapped_call(os.path.exists, [0], model_constraint_evaluation_result_file_path):
            with _workspace.open_file(model_constraint_evaluation_result_file_path, "r", encoding="utf-8") as f:
                model_constraint_evaluation_results = json.load(f)
        else:
            model_constraint_evaluation_results = {}
        with concurrent.futures.ThreadPoolExecutor(max_workers=len(eval_model_list)) as executor:
            future_to_eval_model = {
                executor.submit(
                    eval_constraint_task,
                    model,
                    eval_model,
                    model_constraint_evaluation_results,
                    model_mathematical_model_results,
                    rule
                ): eval_model
                for eval_model in eval_model_list
            }
            for future in concurrent.futures.as_completed(future_to_eval_model):
                if future.result() is not None:
                    eval_model, eval_result = future.result()
                    model_constraint_evaluation_results[eval_model] = eval_result
                else:
                    continue
        with _workspace.open_file(model_constraint_evaluation_result_file_path, "w", encoding="utf-8") as f:
            json.dump(model_constraint_evaluation_results, f, ensure_ascii=False, indent=4)
        chunk_constraint_evaluations[model] = model_constraint_evaluation_results
    print("-"*66 + "\n" + f"显式约束和隐式约束评估完成" + "\n" + "-"*66 + "\n")

    # 变量和参数评估
    print("-"*66 + "\n" + f"开始变量和参数评估" + "\n" + "-"*66 + "\n")
    chunk_variable_param_evaluations = {}
    for model in model_list:
        model_variable_and_parameter_evaluation_result_file_path = f"{output_dir}/{model}_{rule_name}{chunk_tag}_variable_and_parameter_eval.json"
        if _workspace.mapped_call(os.path.exists, [0], model_variable_and_parameter_evaluation_result_file_path):
            with _workspace.open_file(model_variable_and_parameter_evaluation_result_file_path, "r", encoding="utf-8") as f:
                model_variable_and_parameter_evaluation_results = json.load(f)
        else:
            model_variable_and_parameter_evaluation_results = {}
        with concurrent.futures.ThreadPoolExecutor(max_workers=len(eval_model_list)) as executor:
            future_to_eval_model = {
                executor.submit(
                    eval_variable_param_task,
                    model,
                    eval_model,
                    model_variable_and_parameter_evaluation_results,
                    model_mathematical_model_results,
                    rule
                ): eval_model
                for eval_model in eval_model_list
            }
            for future in concurrent.futures.as_completed(future_to_eval_model):
                if future.result() is not None:
                    eval_model, eval_result = future.result()
                    model_variable_and_parameter_evaluation_results[eval_model] = eval_result
                else:
                    continue
        with _workspace.open_file(model_variable_and_parameter_evaluation_result_file_path, "w", encoding="utf-8") as f:
            json.dump(model_variable_and_parameter_evaluation_results, f, ensure_ascii=False, indent=4)
        chunk_variable_param_evaluations[model] = model_variable_and_parameter_evaluation_results
    print("-"*66 + "\n" + f"变量和参数评估完成" + "\n" + "-"*66 + "\n")
