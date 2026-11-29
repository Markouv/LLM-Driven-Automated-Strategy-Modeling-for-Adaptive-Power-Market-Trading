Kov：澳大利亚火电和储能365天滚动随机基线

数据：项目 code/data/market_data/ANEM/PRICE 中现有预测和实际值。评价2025-02-01—2026-01-31，365天。只生成日级优化所需7个内部情景，不生成外部预测轨迹或调用API。
首周历史使用2025-01-25—31的原始预测误差，其后窗口自然过渡到现有离线修正预测误差。真实FCAS价格按旧实验视为已知。修正电价包含离线真实信息，因此这是原实验条件下的补充基线，不是无未来信息的市场部署评估。

模型定义
每日固定物理/经济模型，固定日初态，无每周Agent改进。每次采用历史7日的完整48时段误差块，形成7个等权价格情景。
两资产均提交一份共同日计划，不按未来情景挑选动作。储能所有价格仅线性进入目标，期望目标等价于情景均价；代码使用该精确约简，并独立按7情景重算目标。
火电保留原strategy_old的能量和FCAS约束，要求相同计划在全部内部情景下可成交，目标为平均利润；能量报价可行条件等价于用每时段最低情景价格，目标仍用平均价。这是共同计划、所有情景可行的随机规划，不是可在未来按情景自由调度的两阶段完美信息模型。
原报价价格不含目标成本。报价统一取允许下界、同类量集中到一个有效段，保留可行总量和原目标值；10段输出结构保留。该确定性最优解选择规则事前固定，不根据真实利润选报价。validate.py对三天、单情景及7情景做原式/简化式对照。
储能保留50MW/50MWh、初始25MWh、最低5MWh、效率0.93、退化20澳元/MWh、LF0.9762，以及原FCAS索引/响应时长约定；不另加终端SOC约束。火电保留BW01—04容量、日初开机、热启动费、最小启停时长、爬坡和12段燃料成本。
实际结算复用原settlement.py：火电按实际价格再次出清报价，储能对已定动作按实际价格结算，不用真实能量价格重新选择计划。

代码
run.py：数据对齐、源快照、逐日情景和求解、利润汇总。
thermal_model.py、battery_model.py：由原strategy_old生成的可检查构模源码。
validate.py：六组原式/简化式Gurobi目标对照。
audit.py：完整365×2日输入和物理约束、独立现金重算、预登记六例Gurobi重放。
compare.py：以保存的旧固定策略动作按真实价格重结算，不重跑或修改旧策略。

输出默认位置
code/attribution/results/ANEM/shared/australia_rolling_v1
thermal/YYYY-MM-DD 和 battery/YYYY-MM-DD：inputs.npz、history.json、model.lp、result.json、settlement.json、completed.json、solver_stdout.txt。
inputs.npz包含当日预测、历史预测/真实值、7情景及权重；model.lp可直接用Gurobi读取；result.json保存实际提交计划与Gurobi状态/目标界/gap。
aligned_inputs.npz：预热及全期372天输入；input_sources.json和data_check.json：来源与时间检查。
source_snapshot：本次数值代码和原两资产模型/结算快照。
comparison_full_period.csv、comparison_monthly.csv、comparison_daily.csv：最终利润及差额。
thermal_archive_version_inventory.json：旧固定火电365份存档中57天具有P_E_tilde版本，不能把新旧利润差完全归于随机优化。

验证范围
全期交易完成、全量输入/模型/结算核对和六例重放分别以completion.json、audit.json为准。单条年度路径只报告实际累计利润；不把365日或7内部情景当成50条独立试验，也不生成虚假的路径置信区间。

环境
python；Python3.11.8、NumPy1.26.4、pandas2.3.3、gurobipy12.0.1，需有效Gurobi许可证。

当前状态：730个日模型及全量检查通过，6例冷重放一致。旧火电固定存档仅363个有效日，缺失2025-03-06、03-07；新滚动365日完整。
独立目录复现示例：
python "code/attribution/code/experiments/ANEM/shared/australia_rolling/run.py" prepare --output "outputs/experiments/australia_rolling_replay_new"
python "code/attribution/code/experiments/ANEM/shared/australia_rolling/run.py" run --output "outputs/experiments/australia_rolling_replay_new"
python "code/attribution/code/experiments/ANEM/shared/australia_rolling/validate.py" --run-dir "outputs/experiments/australia_rolling_replay_new"
python "code/attribution/code/experiments/ANEM/shared/australia_rolling/audit.py" --run-dir "outputs/experiments/australia_rolling_replay_new"
python "code/attribution/code/experiments/ANEM/shared/australia_rolling/compare.py" --run-dir "outputs/experiments/australia_rolling_replay_new"
