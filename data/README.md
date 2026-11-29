# 数据归档

`rules` 保存三市场的原文、处理文本及原有规则数据。

`market_data` 保存原 AEMO、PJM、SHANXI 和 NYISO_price 数据。`scenarios` 保存场景、真值、参考预测及诊断。`scenario_plans` 保存生成计划、参数表和论文附录。

场景构建脚本位于 `../attribution/code/scenario_generation`。

GitHub 只收录本说明；完整数据与实验结果一起放在 `APEN_data_and_experiments.zip`。
下载和解压位置见 [DATA_DOWNLOAD.md](../DATA_DOWNLOAD.md)，数据来源和授权范围见
[DATA_SOURCES.md](../DATA_SOURCES.md)。PJM 储能光伏场景实际使用 NYISO 的 PJM 接口价格
与 NASA POWER 估算光伏，不能将其描述为电站实测光伏或原生 PJM 节点价格。
