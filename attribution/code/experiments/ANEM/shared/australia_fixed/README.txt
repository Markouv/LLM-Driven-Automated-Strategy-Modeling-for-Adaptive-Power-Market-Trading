Kov：澳大利亚共同模型固定策略重跑。

用户确认的固定口径：当前共同模型，使用现有预测逐日求解，不做历史误差校准、风险调参或策略更新。固定的是规则与参数，交易决策随每日预测变化。
火电与储能均覆盖2025-02-01—2026-01-31共365天，每天48个半小时时段。使用australia_adaptive_v1保存的相同输入、模型、日初态、申报及结算规则。能量预测仍继承原实验的离线修正；真实FCAS仍视为已知。按共同市场边界对预测限幅，不进行新的统计校准。
strategy.py只接收当天预测，无历史或真实能量价格参数。模型规划使用该单点预测及既有已知FCAS假设，真实能量价格只用于事后结算。单点分布不是新增的外部预测轨迹。
全部730个日模型实际重新求解，均使用Gurobi、每模型1线程、1e-4相对间隙。新结果独立存放，不覆盖australia_adaptive_v1、rolling_v2或旧固定记录。

从项目根目录依次执行（需Python 3.11、NumPy、pandas、gurobipy与有效Gurobi许可证）：
python "code/attribution/code/experiments/ANEM/shared/australia_fixed/run.py" prepare
python "code/attribution/code/experiments/ANEM/shared/australia_fixed/run.py" run --workers 2
python "code/attribution/code/experiments/ANEM/shared/australia_fixed/run.py" audit
python "code/attribution/code/experiments/ANEM/shared/australia_fixed/run.py" summarize

已存在的目录直接run可续跑。完全独立重放时，为以上四步一致指定--output /绝对路径/新的目录。prepare不覆盖已有实验。audit检查全部输入、策略分布、物理约束、现金及求解状态，并冷重放两案例年初/年中/年末6例和原火电缺失的两天，共8例。
依赖当前的 attribution/code/experiments/ANEM/shared/australia_adaptive/common.py、shared/market_models.py、shared/market_audit.py 与 utils/code/anem_support.py；归档参数位于 attribution/results/ANEM/shared/australia_rolling_v1/thermal_unit_params.json。输入复制到独立输出目录，依赖源码、参数和运行环境另存快照。
输出目录：code/attribution/results/ANEM/shared/australia_fixed_v1。各资产/日期下有输入、分布、model.lp、Gurobi决策和真实结算；顶层有统一strategy.py、daily_profit.csv、profit_summary.csv、四方法配对差额和结果汇总.txt。
原固定火电有363天有效结果，本次新增固定基线为365天，主表不混用两者。旧记录仅在共同日期上另行比较。单一年度路径的总利润和配对差额不称为50条场景置信区间。
