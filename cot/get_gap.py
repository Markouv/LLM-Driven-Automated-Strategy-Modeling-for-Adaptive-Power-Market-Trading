import json
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--data_tag", type=str, default="0601")
args = parser.parse_args()
data_tag = args.data_tag


with open('../model_result/code_result/code/rule1/rule1_strategy_real_result.json', 'r') as f:
    optimal_result = json.load(f)
with open(f'../model_result/code_result/code/rule1/gap_compare_under_real.json', 'r') as f:
    gap_compare_under_real_result = json.load(f)

gap = {}
gap["optimal"] = -optimal_result["objective_value"]
gap["old_strategy"] = -gap_compare_under_real_result["result_0108"]["objective_value_under_real"]
gap["new_strategy"] = -gap_compare_under_real_result["result_data"]["objective_value_under_real"]

gap_rounded = {k: round(v, 1) for k, v in gap.items()}
print(gap_rounded)
