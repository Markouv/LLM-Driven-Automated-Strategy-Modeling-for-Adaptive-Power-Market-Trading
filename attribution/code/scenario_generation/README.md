# 场景构建代码

按市场和主体列出的 `scenarios.py` 是指向 `code/attribution/code/experiments` 对应原文件的相对链接，其导入和配套模块位于实验代码目录中。

- SHANXI/retailer：shanxi_retailor_50/scenarios.py；已保存数据在 data/scenarios/SHANXI/retailer。
- SHANXI/thermal：shanxi_fire_50/scenarios.py；已保存数据在 data/scenarios/SHANXI/thermal/scenarios_v1。
- PJM/storage_pv：pjm_storage_pv_50/scenarios.py；已保存数据在 data/scenarios/PJM/storage_pv/scenario_review_v1。
- legacy_preprocessing：历史预测构建、调整、绘图、测试脚本及笔记本，不代表论文当前场景生成主入口。

此处路径说明相对于 code 根目录。生成参数、种子和相关噪声设定以原代码、场景 metadata/config、scenario_plans 与论文附录快照为准。
