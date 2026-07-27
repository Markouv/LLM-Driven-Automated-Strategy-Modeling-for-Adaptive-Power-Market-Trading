import json

# 评估结果的文件路径
rule_name = "rule2"
time_str = "20251130"
output_dir = f"../model_result/model_eval_result/result_{time_str}"
objective_evaluation_result_file_path = f"{output_dir}/{rule_name}_objective_evaluation.json"
constraint_evaluation_result_file_path = f"{output_dir}/{rule_name}_constraint_evaluation.json"
variable_and_parameter_evaluation_result_file_path = f"{output_dir}/{rule_name}_variable_and_parameter_evaluation.json"

# 模型列表
model_list = ["claude", "gpt", "gemini", "grok", "qwen", "deepseek", "kimi", "seed"]
eval_model_list = ["claude", "gpt", "gemini", "grok", "qwen", "deepseek", "kimi", "seed"]

# 加载评估结果
with open(objective_evaluation_result_file_path, "r", encoding="utf-8") as f:
    objective_evaluation_results = json.load(f)
with open(constraint_evaluation_result_file_path, "r", encoding="utf-8") as f:
    constraint_evaluation_results = json.load(f)
with open(variable_and_parameter_evaluation_result_file_path, "r", encoding="utf-8") as f:
    variable_and_parameter_evaluation_results = json.load(f)

# 评估结果的分数
objective_eval_scores = {}
constraint_eval_scores = {}
variable_and_parameter_eval_scores = {}

# 计算评估结果的分数
for model in model_list:
    objective_eval_scores[model] = {}
    constraint_eval_scores[model] = {}
    variable_and_parameter_eval_scores[model] = {}
    for eval_model in eval_model_list:
        objective_eval_scores[model][eval_model] = {"num": len(objective_evaluation_results[model][eval_model]["optimization_objective"]), "score": 0}
        constraint_eval_scores[model][eval_model] = {"num": len(constraint_evaluation_results[model][eval_model]["explicit_constraints"]), "score": 0}
        variable_and_parameter_eval_scores[model][eval_model] = {"num": len(variable_and_parameter_evaluation_results[model][eval_model]["variables_and_parameters"]), "score": 0}
        for item in objective_evaluation_results[model][eval_model]["optimization_objective"]:
            if "evaluation_label" in item:
                if item["evaluation_label"] == "符合":
                    objective_eval_scores[model][eval_model]["score"] += 1
                elif item["evaluation_label"] == "部分符合":
                    objective_eval_scores[model][eval_model]["score"] += 0.5
        objective_eval_scores[model][eval_model]["normalized_score"] = objective_eval_scores[model][eval_model]["score"] / objective_eval_scores[model][eval_model]["num"]
        for item in constraint_evaluation_results[model][eval_model]["explicit_constraints"]:
            if "evaluation_label" in item:
                if item["evaluation_label"] == "符合":
                    constraint_eval_scores[model][eval_model]["score"] += 1
                elif item["evaluation_label"] == "部分符合":
                    constraint_eval_scores[model][eval_model]["score"] += 0.5
        constraint_eval_scores[model][eval_model]["normalized_score"] = constraint_eval_scores[model][eval_model]["score"] / constraint_eval_scores[model][eval_model]["num"]
        for item in variable_and_parameter_evaluation_results[model][eval_model]["variables_and_parameters"]:
            if "evaluation_label" in item:
                if item["evaluation_label"] == "符合":
                    variable_and_parameter_eval_scores[model][eval_model]["score"] += 1
                elif item["evaluation_label"] == "部分符合":
                    variable_and_parameter_eval_scores[model][eval_model]["score"] += 0.5
        variable_and_parameter_eval_scores[model][eval_model]["normalized_score"] = variable_and_parameter_eval_scores[model][eval_model]["score"] / variable_and_parameter_eval_scores[model][eval_model]["num"]

# 保存单个模型的评估结果
with open(f"{output_dir}/{rule_name}_objective_eval_scores.json", "w", encoding="utf-8") as f:
    json.dump(objective_eval_scores, f, ensure_ascii=False, indent=4)
with open(f"{output_dir}/{rule_name}_constraint_eval_scores.json", "w", encoding="utf-8") as f:
    json.dump(constraint_eval_scores, f, ensure_ascii=False, indent=4)
with open(f"{output_dir}/{rule_name}_variable_and_parameter_eval_scores.json", "w", encoding="utf-8") as f:
    json.dump(variable_and_parameter_eval_scores, f, ensure_ascii=False, indent=4)
    
# 保存整体评估结果
overall_eval_scores = {}
for model in model_list:
    overall_eval_scores[model] = {}
    for eval_model in eval_model_list:
        overall_eval_scores[model][eval_model] = {
            "objective_score": objective_eval_scores[model][eval_model]["normalized_score"],
            "constraint_score": constraint_eval_scores[model][eval_model]["normalized_score"],
            "variable_and_parameter_score": variable_and_parameter_eval_scores[model][eval_model]["normalized_score"],
            "overall_score": (objective_eval_scores[model][eval_model]["normalized_score"] * objective_eval_scores[model][eval_model]["num"] + 
                              constraint_eval_scores[model][eval_model]["normalized_score"] * constraint_eval_scores[model][eval_model]["num"] + 
                              variable_and_parameter_eval_scores[model][eval_model]["normalized_score"] * variable_and_parameter_eval_scores[model][eval_model]["num"]) * 100
        }
        overall_eval_scores[model][eval_model]["overall_score"] /= (objective_eval_scores[model][eval_model]["num"] + constraint_eval_scores[model][eval_model]["num"] + variable_and_parameter_eval_scores[model][eval_model]["num"])

    overall_eval_scores[model]["average_score"] = sum([overall_eval_scores[model][eval_model]["overall_score"] for eval_model in eval_model_list]) / len(eval_model_list)
with open(f"{output_dir}/{rule_name}_overall_eval_scores.json", "w", encoding="utf-8") as f:
    json.dump(overall_eval_scores, f, ensure_ascii=False, indent=4)