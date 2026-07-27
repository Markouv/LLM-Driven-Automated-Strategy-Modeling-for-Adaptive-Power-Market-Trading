import json
import os

time_str = "20260321"
chunk_tag = "pjm_m15_clean_part2"
input_dir = f"../model_result/model_eval_result/result_{chunk_tag}_{time_str}_refine_eval_refine"
output_dir = f"../model_result/model_eval_result/result_{chunk_tag}_{time_str}_refine_eval_refine_eval"
rule_name = "rule_pjm"


model_list = ["claude", "gpt", "gemini", "grok", "qwen", "deepseek", "kimi", "seed"]
eval_model_list = ["claude", "gpt", "gemini", "grok", "qwen", "deepseek", "kimi", "seed"]


mathematical_model_result = {}
for model in model_list:
    mathematical_model_result[model] = {}
    for element in ["objective", "constraint", "variable_and_parameter"]:
        input_file_path = f"{input_dir}/{model}_{rule_name}_{element}_refine.json"
        with open(input_file_path, "r", encoding="utf-8") as f:
            input_data = json.load(f)
        if element == "objective":
            mathematical_model_result[model]["optimization_objective"] = input_data["optimization_objective"]
        elif element == "constraint":
            mathematical_model_result[model]["explicit_constraints"] = input_data["explicit_constraints"]
            mathematical_model_result[model]["implicit_constraints"] = input_data["implicit_constraints"]
        elif element == "variable_and_parameter":
            mathematical_model_result[model]["variables_and_parameters"] = input_data["variables_and_parameters"]

with open(f"{output_dir}/{rule_name}{chunk_tag}_mathematical_model.json", "w", encoding="utf-8") as f:
    json.dump(mathematical_model_result, f, ensure_ascii=False, indent=4)