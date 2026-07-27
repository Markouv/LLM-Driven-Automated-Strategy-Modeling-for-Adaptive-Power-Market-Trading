#!/bin/bash
data_tag=0614

python3.11 ../model_result/code_result/code/rule1/rule1_0108.py --data_tag $data_tag
python3.11 ../model_result/code_result/code/rule1/evolve/0602.py   --data_tag $data_tag
python3.11 ../model_result/code_result/code/rule1/gap_calculate.py --data_tag $data_tag
python3.11 get_gap.py --data_tag $data_tag