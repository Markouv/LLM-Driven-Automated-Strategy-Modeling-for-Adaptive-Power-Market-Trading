from prompt.structure_prompt import *
from prompt.equ_test_code import *
from API.api import *
import numpy as np
import json
import random
import concurrent.futures

def extract_obj(rule_math):
    return rule_math.split("3. 目标函数分析")[1].split("4. 问题的最终形式")[0]

with open("rules/rule1.txt", "r", encoding="utf-8") as f:
    rule = f.read()

model_list = ["gemini", "gpt", "claude", "grok", "qwen", "deepseek", "kimi", "seed"]
N = len(model_list)


# 数学模型生成
with open("rules/fault1.txt", "r", encoding="utf-8") as f:
    gen_result = f.read()

# 多模型集成纠错
reflection_results = {}

def generate_reflection(model_name):
    try:
        result = generate_text(
            model_name,
            prompt=reflection_prompt["user_prompt"].format(math_model=gen_result, description=rule, optimization_objective="最小化售电公司在特定日期和时间点参与旬度中长期市场所面临的套利收益损失与考核回收成本的总和"),
            system_prompt=reflection_prompt["system_prompt"]
        )
        return model_name, result
    except Exception as e:
        return model_name, f"Error: {e}"

with concurrent.futures.ThreadPoolExecutor() as executor:
    future_to_model = {
        executor.submit(generate_reflection, model): model
        for model in model_list
    }
    for future in concurrent.futures.as_completed(future_to_model):
        model_name, result = future.result()
        reflection_results[model_name] = result

revise_results = {}
for model_name in model_list:
    revise_result = generate_text(model_name="gemini", prompt=revise_prompt["user_prompt"].format(math_model=gen_result, advice=reflection_results[model_name]), system_prompt=revise_prompt["system_prompt"])
    revise_results[model_name] = revise_result
    print(f"# {model_name} revise_result:\n{extract_obj(revise_result)}\n{'～'*60}")
    
# random.shuffle(model_list)

# 代码生成
code_list = []
for i in range(N):
    if i == 0:
        prompt = code_prompt1["user_prompt"].format(math_model=revise_results[model_list[i]])
        code = generate_text(model_name="gemini", prompt=prompt, system_prompt=code_prompt1["system_prompt"])
        # print(code)
        parts = code.split("```python")[1].split("```")[0]
        example_code = parts
        code_list.append(parts)
    else:
        prompt = code_prompt2["user_prompt"].format(math_model=revise_results[model_list[i]], code=example_code)
        code = generate_text(model_name="gemini", prompt=prompt, system_prompt=code_prompt2["system_prompt"])
        # print(code)
        parts = code.split("```python")[1].split("```")[0]
        code_list.append(parts)
    
score_matrix = np.zeros((N, N))
for i in range(N):
    for j in range(i+1, N):
        try:
            score_matrix[i][j] = split_similarity(code_list[i], code_list[j])
        except:
            score_matrix[i][j] = code_similarity(code_list[i], code_list[j])
        score_matrix[j][i] = score_matrix[i][j]

print(score_matrix)    
sum_score = score_matrix.sum(axis=1)

idx = np.argmax(sum_score)
# idx_second = np.argsort(sum_score)[-2]
print(f"# {model_list[idx]} Final result")
print(extract_obj(revise_results[model_list[idx]]))

