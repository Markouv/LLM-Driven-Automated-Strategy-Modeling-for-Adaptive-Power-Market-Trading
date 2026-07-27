#!/bin/bash

for i in {2..20}
do
#   for j in $(seq 0.1 0.1 1.0)
  for j in {6..6}
  do
    echo "正在运行第 $i 次..."
    # python3.11 ./test.py >> ../model_result/vote_result5/gemini_deepseek_gpt_temp0_$i.md
    # python3.11 ./test_structure.py >> ../model_result/structure_result/extract_add_simplified_multirevise_code1017/rule2_gpt_gemini_allmodel_revise_gpt1017_$i.md
    python3.11 ./test_revise.py >> ../model_result/structure_result/revise_result/allmodel_fault1_$i.md
    
    echo "第 $i 次运行结束。"
    echo "----------------------"
  done
done

echo "所有运行已完成！"