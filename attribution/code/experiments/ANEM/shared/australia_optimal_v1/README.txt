Kov：澳大利亚两个完全信息Optimal及指定版本五方法汇总。

只新增两个Optimal，不重算固定、滚动随机或两自适应。
储能引用原固定存档、australia_rolling_v1及australia_adaptive_v1两分支。
火电引用australia_fixed_v1、australia_rolling_v2及australia_adaptive_v1两分支。
评价2025-02-01—2026-01-31完整365天，逐日48个半小时，原独立日初态。

Optimal预先知道当天真实能量价格和十类真实FCAS价格，最大化原结算利润。
储能原strategy_old.py与strategy_optimal.py的求解函数一致；本地battery_model.py只添加模型/日志/证书输出并把相对间隙收紧至1e-6，物理约束和成本不变。
原strategy_optimal.py的main仍读预测文件，所以本实验不执行那个main。
thermal_model.py复制最新共同模型的thermal()函数；原整数电量、FCAS、启停、爬坡、最小开停机、12段燃料成本和日初态均保留。
储能没有新增循环日末储能约束；火电没有新增跨日状态。结果是365个独立日最优值之和。

从项目根目录执行：
python "code/attribution/code/experiments/ANEM/shared/australia_optimal_v1/run.py" prepare
python "code/attribution/code/experiments/ANEM/shared/australia_optimal_v1/run.py" run --workers 2
python "code/attribution/code/experiments/ANEM/shared/australia_optimal_v1/run.py" audit
python "code/attribution/code/experiments/ANEM/shared/australia_optimal_v1/run.py" summarize

全新重放：四步都加 --output /绝对路径/新的实验目录。需要现有工作区数据及原实验结果、Python3.11、NumPy、pandas、gurobipy和有效Gurobi许可证。
已准备目录可以run续跑；--start和--end只限制本次运行日期。完整audit要求730份日结果。
准备时冻结真实输入、模型/结算/核查源码、参数、版本清单及参考日利润。执行和冷重放从本次output/source_snapshot加载模型，不依赖之后对原模型的修改。
不调用项目外部API。原代码、旧存档和比较策略保持不变。

每个{battery,thermal}/YYYY-MM-DD目录保存：
inputs.npz：真实规划价和真实结算价；distribution.json：单条完全信息价格及权重。
model.lp、solver.log：数学优化模型与Gurobi日志。
result.json：计划和求解证书，包括目标值、最优界、间隙。
settlement.json、completed.json：按原结算计算的实际利润及完成状态。

顶层profit_summary.csv、comparison_daily.csv、comparison_monthly.csv和paired_differences.csv汇总五方法。
optimal_solver_bounds.csv保留全年求解目标、最优界及其差额，不把有数值容差的求解描述为精确算术证明。
reference_sources.csv记录每一参考交易存档；selected_versions.json记录用户指定版本。
audit.json核查全部730日模型、1460份被选储能参考计划、2920个Optimal日差额及6个冷重放。
存档兼容性检查发现：原固定储能有212天出现超出现存50 MW模型的动作，最高充电及能量—FCAS联合功率达到100 MW。存档没有完整模型参数，不能仅由这些动作重建其历史可行集。
故储能Optimal明确标为“现存原源码50 MW模型Optimal”；适用于滚动v1与现有两自适应，不是整个旧固定混合存档的严格上界。原固定利润仍按用户要求原样保留。
audit将旧固定的兼容性失败单独记录，不修改阈值把不可行计划冒充通过；现金与新Optimal模型审计分别记录。comparison_exceptions.json及selected_battery_compatibility.json给出详情。
一条实际年度路径不等于多条独立重复实验，故只报告年度利润与配对实际差额，不生成虚假的年度路径置信区间。
版本选择发生在已查看旧结果后，五方法表应明确此事实及版本信息。
