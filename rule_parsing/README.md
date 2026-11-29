# 规则解析

`code/original` 保留原解析、修正及评估脚本；`code/prompts` 保留原规则提示词；共享大模型 API 位于 `../utils/code/API`。`code/reference_coverage` 收齐原覆盖率计算代码，含当前和历史口径。`code/paper_analysis` 是 APEN 原统计和绘图脚本副本。

`results/NER`、`results/PJM`、`results/SHANXI` 按三轮归档。每轮保留原始日期目录名；以 `_refine` 结尾的是该轮修正过程，以 `_refine_eval` 结尾的是修正后评估。初始解析是 round_1。

论文所用 39 份带人工标签的数学表达文件列在 [PARSING_SOURCES.csv](results/paper/PARSING_SOURCES.csv)，各目录中的所有模型评估回答、中间 JSON、修正输出一并保留。

当前覆盖率口径在 `results/coverage/current`：第三轮人工正确输出拆分、去重形成的固定参照，NER 437、PJM 717、SHANXI 437。`results/coverage/evidence/source_instances.json` 保存跨轮原始正确输出证据。其他分母及历史口径在 `results/coverage/history`，不得混入当前论文数据。

`results/paper/analysis/parsing_metrics.json` 对应论文三轮 HR/Recall 及汇总图；`final_round_vote_audit.json` 对应最终轮接受错误审计。原审计记录中的缺失评价和不确定结果照原样保留。

