Kov：澳大利亚两分支自适应重跑，v1。

已确认：火电、储能；2025-02-01至2026-01-31共365天；滚动随机v2作为共同起点、验收参照和失败回退；7天窗口（3天推理、4天验收），每周每分支1份提案，共53周、212份提案。统一Gurobi，无外部API。
每周4份提案全部冻结后才验证。4天累计比滚动v2多0.01澳元以上，且至少3天不比滚动v2少0.01澳元才通过。失败后这一周部署滚动v2，不在看到验收成绩后重提。末周1天仍使用完整7天历史。
初始预热用既有2025-01-18—31原始预测及实际价格。1月25—31日按原v2算法计算历史滚动策略，供首周诊断和验收；2月以后基线直接复用v2存档，数值保持不变。

信息口径：Agent直接推理只看历史前3天的预测误差、实际利润与成本分项及本分支先前策略。有归因额外看4个时段（00—06、06—12、12—18、18—24）的精确Shapley现金贡献。诊断使用已部署的分布与校准状态；反事实在校准后替换有效中心，冻结中心化残差、权重与规划参数，每天16个联合修正结果都保存。负贡献保留，不称为MILP全局对偶。
执行中的校准与滚动v2一样使用运行日前7个完整日。这与作者直接阅读3天证据不同，不得混称只有3天校准数据。验证日的校准只使用验证日之前数据。
同一会话Agent依次先提交当周无归因提案，再读取有归因报告并提交有归因提案。上下文不是相互独立的盲测作者；不宣称实现了严格的信息隔离或相同隐藏推理token。全期利润仅在全部提案执行后汇总；规则设计已见过v2旧年度结果，不宣称未触碰过的外部留出集。

策略接口：
build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha)
输入依次为当天原始48点能量价格预测、此前7天48点原预测、此前7天48点真实能量价格、滚动v2该日7条内部情景、v2所选校准强度。只接受数组，不向策略提供当前或未来真实能量价格、文件路径或累计利润。
返回dict：scenarios为1至7条48点内部价格；weights为非负、和为1的权重；options为可选规划偏好。公共执行器限制内部价格[-1000,20300]。可以自由编写误差校准、时段估值和场景权重函数，不存在固定候选策略目录或自动作者。
options支持risk_weight（0至2）、tail_mass（0.1至0.5）、startup_premium（0至1）、throughput_premium（0至100澳元/MWh）。风险为共同计划相对于其期望能量收入的最差尾部短缺CVaR，扣除风险权重后的量仅是规划目标；启停和循环附加项同样只影响规划，不记作真实成本。两分支权限完全相同。
Gurobi始终使用共同物理约束、日初态及原现金结算；火电使用v2同一最低价报价表示。原预测仍是离线修正数据，FCAS实际价格仍视为已知；此为继承原实验条件的比较。

engine.py init/prepare/show/freeze/evaluate/progress管理流程；record函数只记录Agent逐周提出的一份源码和证据，不按数据自动生成策略、不在预检中求解候选利润。
逐周目录：code/attribution/results/ANEM/shared/australia_adaptive_v1/{thermal,battery}/{without_attribution,with_attribution}/week_XX。
agent_input.json、author_inputs.npz为作者数据；有归因另有attribution_report.json与attribution_cache；proposal.py、agent_decision.json、strategy_reasoning.txt为提案；economic_acceptance.json为4天验收；accepted_strategy.py为实际执行源；validation和deployment下保存输入、model.lp、Gurobi结果及现金结算。
原始v1/v2和旧有归因结果均保留。最终排序如实报告，不为达到目标排序降低对照或调换测试日期。

第50周求解设置记录：一个带风险项的火电验证实例触发300秒时限，状态9的可行解未进入结果。此后扩展火电求解器对两分支统一采用300秒初次求解；超时则在同一模型上继续1800秒，MIPFocus=2，仍要求原1e-4相对间隙及最优状态。不改变冻结策略、目标、情景、约束或验收。对应日保存solver_attempts.json与time_limit_incumbent.sol，详见输出目录solver_change_note.txt。

复算入口（从项目根目录，使用安装了NumPy、pandas和gurobipy且有Gurobi许可证的Python）：
python "code/attribution/code/experiments/ANEM/shared/australia_adaptive_v1/audit.py"
python "code/attribution/code/experiments/ANEM/shared/australia_adaptive_v1/summarize.py"
replay.py --help 显示独立输出目录重放已保存策略的参数。audit.py检查全部保存的物理与现金记录，并选取年初、年中、年末12个实例冷重求解。作者源码和文字可完整检查；自由Agent作者过程本身不声称可逐字确定性再生成。

续算加速补充：第一次仅延时并聚焦证明的续算较慢，已保留并中断该次未完成搜索。对扩展火电模型的超时重试加入开机状态燃料成本PWL下凸包支撑线（冗余有效不等式），并读入已保存可行解。每条支撑线都在全部原分段端点验证不高于成本曲线，关机时右端为零，因此不删去任何原整数可行交易、不改变原目标。各机组9条支撑线，48时段共1728条；证明证据保存于redundant_cost_bound_certificate.json，失败原模型和中断记录在solver_recovery。该实例在加强后达到原最优性容差。所有原提案仍冻结未改。
