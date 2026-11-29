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
import statistics

rule_name = "rule_ner"
chunk_tag = "ner_part1"
time_str = "20260331"

math_result_file_path = _workspace.resolve_path(f'code/rule_parsing/results/result_{chunk_tag}_{time_str}/{rule_name}{chunk_tag}_mathematical_model.json')
voting_result1_dir = _workspace.resolve_path(f'code/rule_parsing/results/result_{chunk_tag}_{time_str}')
voting_result2_dir = _workspace.resolve_path(f'code/rule_parsing/results/result_{chunk_tag}_{time_str}_refine_eval')
voting_result3_dir = _workspace.resolve_path(f'code/rule_parsing/results/result_{chunk_tag}_{time_str}_refine_eval_refine_eval')

final_math_result_dir = _workspace.resolve_path(f'code/rule_parsing/results/result_{chunk_tag}_{time_str}_refine_eval_refine')

model_list = ["claude", "gpt", "gemini", "grok", "qwen", "deepseek", "kimi", "seed"]
eval_model_list = ["claude", "gpt", "gemini", "grok", "qwen", "deepseek", "kimi", "seed"]
N = len(eval_model_list)
K = 3

def beta_variance(alpha: float, beta_: float) -> float:
    """
    Beta(alpha, beta) 方差：
      Var = (a*b) / ((a+b)^2 * (a+b+1))
    """
    denom = (alpha + beta_) ** 2 * (alpha + beta_ + 1.0)
    if denom <= 0:
        return 0.0
    return (alpha * beta_) / denom


class ElementBayesianScorer:
    """
    针对 initial_math_result 中“每一个元素(列表项)”初始化 Beta(α,β)，并用 voting_result
    中每轮、每个评估模型对该元素给出的评价标签更新后验参数。
    """

    element_keys = [
        "optimization_objective",
        "explicit_constraints",
        "implicit_constraints",
        "variables_and_parameters",
    ]

    def __init__(self, initial_math_result: dict, models_list: list, prior_alpha: float = 1.0, prior_beta: float = 1.0):
        self.models_list = models_list
        self.prior_alpha = float(prior_alpha)
        self.prior_beta = float(prior_beta)

        # priors[model][element_key][idx] = {"alpha": a, "beta": b}
        self.priors = {m: {} for m in models_list}
        for m in models_list:
            for ek in self.element_keys:
                n_items = len(initial_math_result[m].get(ek, []))
                self.priors[m][ek] = [
                    {"alpha": float(prior_alpha), "beta": float(prior_beta)}
                    for _ in range(n_items)
                ]

    def update_from_label(self, model_name: str, element_key: str, idx: int, evaluation_label, weight: float = 1.0):
        """
        label 规则：
        - "符合" => alpha += weight
        - 其他非空标签 => beta += weight
        - None/空字符串 => 跳过
        """
        if evaluation_label is None:
            return
        if model_name not in self.priors:
            return
        if element_key not in self.priors[model_name]:
            return
        if idx < 0 or idx >= len(self.priors[model_name][element_key]):
            return

        label = str(evaluation_label).strip()
        if label == "":
            return
        if label == "Consistent":
            self.priors[model_name][element_key][idx]["alpha"] += float(weight)
        else:
            self.priors[model_name][element_key][idx]["beta"] += float(weight)

if __name__ == "__main__":
    with _workspace.open_file(math_result_file_path, "r", encoding="utf-8") as f:
        initial_math_result = json.load(f)

    scorer = ElementBayesianScorer(
        initial_math_result=initial_math_result,
        models_list=model_list,
        prior_alpha=2.0,
        prior_beta=1.0,
    )
        
    voting_result_dirs = [voting_result1_dir, voting_result2_dir, voting_result3_dir]
    elements_list = ["objective", "constraint", "variable_and_parameter"]
    
    voting_results = []
    for voting_result_dir in voting_result_dirs:
        voting_result = {}
        for element in elements_list:
            voting_result[element] = json.load(_workspace.open_file(f"{voting_result_dir}/{rule_name}{chunk_tag}_{element}_evaluation.json", "r", encoding="utf-8"))
        voting_results.append(voting_result)

    # voting_result 内部字段名映射到 initial/final_math_result 的字段
    vote_element_to_keys = {
        "objective": ["optimization_objective"],
        "constraint": ["explicit_constraints", "implicit_constraints"],
        "variable_and_parameter": ["variables_and_parameters"],
    }

    # 按“每轮 * 每个评估模型 * 每个元素项”更新 Beta 后验
    for k in range(K):
        for element in elements_list:
            element_keys = vote_element_to_keys[element]
            for model in model_list:
                for eval_model in eval_model_list:
                    eval_block = voting_results[k][element].get(model, {}).get(eval_model, {})
                    if not isinstance(eval_block, dict):
                        continue
                    for element_key in element_keys:
                        items = eval_block.get(element_key, [])
                        if not isinstance(items, list):
                            continue
                        for i, item in enumerate(items):
                            label = None
                            if isinstance(item, dict):
                                label = item.get("evaluation_label", None)
                            scorer.update_from_label(model, element_key, i, label, weight=1.0)
    
    final_math_result = {}
    for model in model_list:
        final_math_result[model] = {}
        for element in elements_list:
            if element == "objective":
                final_math_result[model]["optimization_objective"] = json.load(_workspace.open_file(f"{final_math_result_dir}/{model}_{rule_name}_{element}_refine.json", "r", encoding="utf-8"))["optimization_objective"]
            elif element == "constraint":
                final_math_result[model]["explicit_constraints"] = json.load(_workspace.open_file(f"{final_math_result_dir}/{model}_{rule_name}_{element}_refine.json", "r", encoding="utf-8"))["explicit_constraints"]
                final_math_result[model]["implicit_constraints"] = json.load(_workspace.open_file(f"{final_math_result_dir}/{model}_{rule_name}_{element}_refine.json", "r", encoding="utf-8"))["implicit_constraints"]
            elif element == "variable_and_parameter":
                final_math_result[model]["variables_and_parameters"] = json.load(_workspace.open_file(f"{final_math_result_dir}/{model}_{rule_name}_{element}_refine.json", "r", encoding="utf-8"))["variables_and_parameters"]
                
        final_math_result[model]["set_and_index"] = initial_math_result[model]["set_and_index"]

        # 写入每个元素项对应的 Beta(α,β) 与方差
        for element_key in scorer.element_keys:
            if element_key not in final_math_result[model]:
                continue
            if not isinstance(final_math_result[model][element_key], list):
                continue
            for i in range(len(final_math_result[model][element_key])):
                if i >= len(scorer.priors[model][element_key]):
                    break
                if not isinstance(final_math_result[model][element_key][i], dict):
                    continue
                a = scorer.priors[model][element_key][i]["alpha"]
                b = scorer.priors[model][element_key][i]["beta"]
                final_math_result[model][element_key][i]["beta_alpha"] = a
                final_math_result[model][element_key][i]["beta_beta"] = b
                final_math_result[model][element_key][i]["beta_mean"] = a / (a + b) * 100
                final_math_result[model][element_key][i]["beta_variance"] = beta_variance(a, b) * 400
        
    with _workspace.open_file(f"{final_math_result_dir}/{chunk_tag}_{rule_name}_mathematical_model.json", "w", encoding="utf-8") as f:
        json.dump(final_math_result, f, ensure_ascii=False, indent=4)
                  
    # 可选：输出每个模型的总体均值（将所有元素项的 Beta 均值做平均）
    for model in model_list:
        means = []
        for element_key in scorer.element_keys:
            for p in scorer.priors[model][element_key]:
                a = p["alpha"]
                b = p["beta"]
                means.append(a / (a + b) if (a + b) > 0 else 0.0)
        avg_mean = float(statistics.fmean(means)) if len(means) > 0 else 0.0
        print(f"{model} overall mean (avg over elements): {avg_mean*100:.2f}")
