# APEN/apen.tex 实验对应关系

本索引列出 APEN/apen.tex 的实验与已保存结果的对应关系。路径相对于本 code 目录。

## 低幻觉规则解析

| 论文内容 | 归档位置 | 对应口径 |
|---|---|---|
| tab:parsing_ner / parsing_pjm / parsing_shanxi | rule_parsing/results/paper/tables/parsing_metrics.tex | 三市场、八模型、三轮 |
| fig:parsing_rounds | rule_parsing/results/paper/figures/parsing_rounds.pdf | 分子、分母合并后的跨市场指标 |
| 三轮原始人工标注及全部评估回答 | rule_parsing/results/paper/PARSING_SOURCES.csv；results/NER、PJM、SHANXI/round_1—3 | 39 份标注文件；修正中间结果也全部保留 |
| Recall 固定参照与逐规则证据 | rule_parsing/results/coverage/current；coverage/evidence/source_instances.json | NER 437、PJM 717、SHANXI 437；第三轮正确输出独立规则并集 |
| tab:accepted_errors | rule_parsing/results/paper/tables/parsing_accepted_errors.tex；paper/analysis/final_round_vote_audit.json | 最终轮评估回答的接受票，不使用继承标签替代 |
| fig:eval_result / fig:refine_result | rule_parsing/results/paper/figures；SHANXI 三轮 jiesuan 结果目录 | 山西结算规则修正示例 |

统计结果保存在 `rule_parsing/results/paper/analysis/parsing_metrics.json`；原论文统计脚本在 `rule_parsing/code/paper_analysis`，原覆盖率构建脚本在 `rule_parsing/code/reference_coverage`。历史 coverage/source/intact_ratio 结果在 coverage/history，分母不同，不应用于当前论文表。

## 四主体主表与总体收益图

| 主体 | 主结果目录 | 论文选择 |
|---|---|---|
| ANEM 火电 | attribution/results/ANEM/thermal；ANEM/shared | 365 天，2025-02-01—2026-01-31；baseline=fixed_v1，rolling=rolling_v2，两种 adaptive=adaptive_v1 |
| ANEM 储能 | attribution/results/ANEM/storage；ANEM/shared | 同上；rolling=rolling_v1；Baseline 必须取 fixed_v1 的 7.261 百万，不能取 optimal_v1 汇总内的旧基线 7.154 百万 |
| SHANXI 售电商 | attribution/results/SHANXI/retailer/lookback_7d/agent_full_period_v4 | 原运行档案覆盖 361 天，论文共同评价期为 2024-07-21—2025-07-09 的 354 天、50 场景 |
| PJM 储能光伏 | attribution/results/PJM/storage_pv/lookback_7d/agent_seven_day_v1 | 2025-06-15—2025-10-31，139 天、50 场景；最新五方法汇总为 rolling_completion_v1/summary |

tab:comparison、fig:overall_profit_gain、fig:paired_attribution_gain 的绘图数据保存在 `attribution/results/paper_figures/overall_profit_four_cases`；原程序为 `attribution/code/figures/overall_profit_four_cases/draw_profit_previews.py`。

山西售电商 354 天七天窗口汇总位于 `attribution/results/SHANXI/retailer/lookback_3d/agent_three_day_v1/historical_seven_day_same_dates_summary.csv`，虽然文件位于三天实验存档内，其内容是七天历史实验在共同日期上的汇总。Optimal 对应同目录 `groundtruth_gurobi_v1/five_method_profit_summary.csv` 的 groundtruth 行。不能用七天档案里的全期 361 天总额替换主表。

山西火电也完整归档于 `attribution/results/SHANXI/thermal`，但没有放入论文当前四主体主表。

澳洲 rolling stochastic 现用代码各保留一个入口：

| 主体 | 当前代码入口 | 原始结果目录 |
|---|---|---|
| 火电 | `attribution/code/experiments/ANEM/thermal/rolling_stochastic/run.py` | `attribution/results/ANEM/thermal/rolling_stochastic/australia_rolling_v2` |
| 储能 | `attribution/code/experiments/ANEM/storage/rolling_stochastic/run.py` | `attribution/results/ANEM/storage/rolling_stochastic/australia_rolling_v1` |

当前下载包仅保留上述两个独立 rolling 对照。归因实验仍使用校准滚动策略作为初始化和失败回退，其必要输入与决策保存在各主体的 `reference_baseline/australia_adaptive_v1` 中，不能将其当作另一套论文对照。

## 现实储能对比表

tab:comparison2 使用 `attribution/code/strategies/ANEM/storage/draw_image.ipynb` 第 4 个单元（零基索引 3）的旧版计算口径，与全年四主体主表不同。

数据来自 `attribution/results/ANEM/storage/legacy_strategies` 各策略目录的 `summary_adjusted.csv`。月份为 2025-03 至 2026-01；原排除集合为 20250208、20250513、20251125、20251126、20251218、20251219、20260110，其中 20250208 本身不在所选月份。

按已保存 CSV 只读加总得到：Baseline 4,635,748.427；Real-world 4,870,012.450；Non-attribution 5,041,561.661；Attribution-guided 5,047,401.534；对应 Optimal 6,773,692.615 AUD，与论文显示精度一致。

有归因切换依次使用 improve0（3—5 月）、improve2（6—11 月）、improve3（12—1 月）；无归因对应 improve1_heuristic、improve2_heuristic、improve3_heuristic。核对记录为 `attribution/results/ANEM/storage/real_world_table_check.json`。新的 `analysis/australia_battery_real_comparison_v1` 结果另存，不可替代这张旧口径表。

## 山西场景 017 与窗口敏感性

| 论文内容 | 已保存材料 |
|---|---|
| fig:shanxi_retailor_case | attribution/results/SHANXI/retailer/figures/shanxi_strategy_process_v6；七天实验两分支的 017 场景 |
| fig:shanxi_week30_case | attribution/results/SHANXI/retailer/figures/shanxi_week30_case_v4；七天实验 with_attribution/017/week_30 |
| tab:lookback_profit / fig:lookback_profit | attribution/results/SHANXI/retailer/figures/window_sensitivity_v6 |

窗口图使用共同 354 天、50 场景：3 天为 `lookback_3d/agent_three_day_v1/groundtruth_gurobi_v1/five_method_profit_summary.csv`，7 天为同一实验根中的 `historical_seven_day_same_dates_summary.csv`，14 天为 `lookback_14d/agent_fourteen_day_v1/full_period_profit_summary.csv`。这些路径均位于 attribution/results/SHANXI/retailer 下。

绘图程序位于 `attribution/code/figures`；各版本的数值数据、说明和导出图件位于对应结果目录。

## 场景与现有复现入口

场景代码见 `attribution/code/scenario_generation`，当前论文采用的实验入口保存在 `attribution/code/experiments`；数据见 `data/scenarios`，生成计划和附录见 `data/scenario_plans`。

当前论文窗口图源码为 `attribution/code/figures/window_sensitivity`，附录场景图源码为 `attribution/code/figures/forecast_scenarios`；对应原始图件仍位于完整档案中的 `window_sensitivity_v6` 和 `forecast_scenarios_v2` 目录。

`attribution/results/scenario_figures/backtesting_dataset_v1` 保存回看窗口示意图的预览。

售电商 7 天入口为 `reproduce_saved_experiment.py`，3/14 天为 `replay_three_day_saved.py` / `replay_fourteen_day_saved.py`。PJM 的 `audit_completed.py`、`audit_rolling_completion.py` 及山西火电 `replay.py` 包含原抽样核查流程，不能直接称为全部实验的完整重跑入口。详情见 [REPRODUCING.md](REPRODUCING.md) 和各实验 README/REPRODUCTION 文件。当前运行入口以本说明及逐策略索引为准。

完整输入、原始评估和实验记录从 [Google Drive ZIP 下载说明](DATA_DOWNLOAD.md) 获取；PJM 场景的实际来源见 [DATA_SOURCES.md](DATA_SOURCES.md)。
