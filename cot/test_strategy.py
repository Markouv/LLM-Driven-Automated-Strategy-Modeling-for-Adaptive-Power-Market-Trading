from prompt.strategy_prompt_en import *
from API.api import *
import numpy as np
import json
import random
import concurrent.futures

rule_name = "rule_ner"
    
with open(f"rules/{rule_name}/{rule_name}_result.json", "r", encoding="utf-8") as f:
    rule_math = f.read()


# model_list = ["gemini", "gpt", "grok", "claude", "qwen", "deepseek", "kimi", "seed"]
model_list = ["claude"]


for id in range(0, 1):
    # strategy_result = generate_text(model_name=model_list[id], prompt=strategy_prompt_rule1["user_prompt"].format(preference=human_input_rule1, rule_math=rule_json), system_prompt=strategy_prompt_rule1["system_prompt"])

    strategy_result = generate_text(model_name=model_list[id], prompt=strategy_prompt_rule["user_prompt"].format(instruction=instruction, rule_math=rule_math), system_prompt=strategy_prompt_rule["system_prompt"])
    print(f"# {model_list[id]} Final result")
    print(strategy_result)