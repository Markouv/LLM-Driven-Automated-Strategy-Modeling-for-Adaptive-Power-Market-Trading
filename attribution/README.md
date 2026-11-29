# 归因改进

`code/llm` 保留原归因、提取、反思、修正、大模型代码生成与流水线脚本；`code/strategies` 按市场和主体保存原优化模型、结算代码和笔记本；`code/experiments` 保留各实验代码完整目录及原说明；`code/scenario_generation` 汇集场景代码入口和旧预处理脚本；`code/figures` 保存原绘图程序。

`results` 按 ANEM、PJM、SHANXI 分市场，再按 thermal、storage、retailer、storage_pv 分主体。`with_attribution` 与 `without_attribution` 分开；多场景实验包含 `001`—`050`、周目录、每日记录和源代码快照。

- ANEM：各主体下分别保存 baseline、rolling_stochastic、with_attribution、without_attribution、optimal；多主体汇总放在 ANEM/shared。
- SHANXI/retailer：lookback_3d、lookback_7d、lookback_14d 分开；固定/滚动基线及共同参考在 baseline_and_reference；早期试跑在 history。
- SHANXI/thermal：正式七天实验和边界修正前历史试跑分开。论文四主体主表不包含该火电实验。
- PJM/storage_pv：七天实验保留 fixed、rolling、groundtruth 和两种自适应的所有原档案，最新汇总在 rolling_completion_v1/summary。
- legacy_strategies 和 legacy_llm：保存旧策略逐份结果及其大模型记录，不能直接视为新版实验。

[STRATEGY_CASES.csv.gz](results/STRATEGY_CASES.csv.gz) 区分候选 proposal.py 与实际部署 accepted_strategy.py；候选未通过验收时，部署文件可能是回退策略。不能只用提案重建利润。

固定与滚动基线可能共用同一份 CSV/NPZ；`STRATEGY_RUNS.csv` 中相应记录指向同一存档。论文选用口径见 `../PAPER_RESULTS.md`。

当前论文窗口敏感性图的源码在 `code/figures/window_sensitivity`，结果在 `results/SHANXI/retailer/figures/window_sensitivity_v6`；附录场景图源码在 `code/figures/forecast_scenarios`，结果在 `results/scenario_figures/forecast_scenarios_v2`。

澳洲滚动随机代码位于 `code/experiments/ANEM/thermal/rolling_stochastic` 和 `code/experiments/ANEM/storage/rolling_stochastic`，分别对应论文火电与储能。通用物理模型与核查函数位于 `code/experiments/ANEM/shared`。原始结果目录保留归档时的名称。
