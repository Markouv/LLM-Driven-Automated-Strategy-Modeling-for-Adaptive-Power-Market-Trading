PJM 四变量预测场景生成与审查

50条预测轨迹已构建并获确认。原场景审查交付保存在outputs/experiments/pjm_storage_pv_50/scenario_review_v1/，其原audit.json保留生成时的待审查状态，后续批准记录见user_review_decision.json。
现已实现共同Gurobi模型、两层归因、自由策略记录、经济验收及逐周执行。两个自适应已完成全部50条轨迹、139天、20周；2000份提案、2000次更新、8000验收日和13900部署日全部保存。完成记录见completion_two_adaptive.json，完整审计见final_audit.json，数值汇总见summary/result_payload.json。

运行文件
scenarios.py：读取原数据，统一时间轴，标定误差尺度，按预登记随机流生成50条轨迹。
review.py：独立检查结构与物理投影，逐条重生成所有50条进行精确比较，并输出统计。
plot_review.py：用Matplotlib生成53幅静态科研图，建立可离线切换的审查页。
工作簿生成源码在输出的authoring/build_review.mjs及source_snapshot/build_review.mjs；只负责审查表，不改变场景。

本次环境
生成与核查使用Python及NumPy/Pandas，版本记录在generation_complete.json。
Matplotlib未包含于该捆绑环境，绘图使用本机python中的Matplotlib。
Excel使用捆绑Node和@oai/artifact-tool；没有用openpyxl写入工作簿。

从项目根目录复现（输出到独立目录，原场景不会被覆盖）
1. 用同版本Python运行：
   python3 "code/attribution/code/experiments/PJM/storage_pv/pjm_storage_pv_50/scenarios.py" --out code/data/scenarios/PJM/storage_pv/rebuild_check
2. 运行检查：
   python3 "code/attribution/code/experiments/PJM/storage_pv/pjm_storage_pv_50/review.py" --out code/data/scenarios/PJM/storage_pv/rebuild_check
3. 在有Matplotlib的环境绘图：
   python3 "code/attribution/code/experiments/PJM/storage_pv/pjm_storage_pv_50/plot_review.py" --out code/data/scenarios/PJM/storage_pv/rebuild_check
4. 若需重建审查表，将唯一build_review.mjs复制到新输出的authoring目录，为该目录链接捆绑node_modules后运行；脚本以父目录为输入输出目录。
步骤3单独执行时审查页中的Excel链接需在步骤4完成后才能打开。

数组接口
truth.npz：dates、da_price[153,24]、rt_price[153,48]、da_pv[153,24]、rt_pv[153,48]；同时记录本地时刻、UTC发行时点和辐照掩码。
scenarios/formal/formal_NNN.npz：同名四个float64预测数组、dates、issued_at_utc。此NPZ是后续计算的权威输入。
forecast_csv/NNN_da.csv与NNN_rt.csv：供人审查的完整逐点导出，包含预测、共同基准、时刻；以10位有效数字显示。
metadata/formal_NNN.json：阶段顺序、持续日长、参数状态和脉冲；仅供研究者查看。
diagnostics/latent/formal_NNN.npz：六维原始预测、投影前误差、偏差与波动、阶段标签；仅供研究者查看。
六维小时顺序：日前价格、实时价格前半小时、实时价格后半小时、日前光伏、实时光伏前半小时、实时光伏后半小时。

数据处理约定
价格为NYISO的PJM接口PTID61847，按America/New_York时区解释。2025-11-02原始日前文件有25小时并重复01:00，作为本地DST时钟证据。
官方时区表另见alignment.json记录的NYISO来源链接；浏览时取得索引文本，原PDF直连要求浏览器验证。
评价期6—10月均为UTC−4。PV的UTC时间转换到当地时间后按时间戳连接；跨日所需11月1日UTC数据来自已有文件。
原半小时价格保持档案提取规则：逐条记录均值、四舍五入至美分，包含非整5分钟记录。未冒称官方时间加权结算价格。
小时PV由半小时PV取平均；旧日前预测的误差先按其原始同时间基准计算，再移植到共同聚合基准，避免把采样差异算成预测误差。
末日4个旧日前光伏预测参考缺失点对应零辐照、零出力，补零只用于误差参考构造；真实数据没有被插值伪造。
PV的零辐照掩码取源GHI为零的区间，是辐照支持代理，不是新运行的天文太阳位置模型。模型真值仍为气象估算，原始文件不改写。
所有误差统一定义为预测减共同基准；价差方向统计采用日前价减该小时两个实时价的平均。
日发行时点为模拟约定的前一天当地10:00，不是真实预测供应商发布记录。
参考误差的整段离线标定只定义模拟生成器；后续交易校准仍只能使用交易日期之前已完成数据。

当前数据检验包括完整覆盖、事件及脉冲结构、光伏边界、零辐照归零、小时／半小时一致性、源文件未修改及50种子完整精确重生成。
不检验任何策略的利润排序，也不以收益筛选场景。

交易实验新增模块
model.py：共同日前申报、逐半小时实时Gurobi执行、独立现金结算、Groundtruth与物理检查。
policy_support.py：日级策略分布接口；每次运行只读取此前7个完整日校准。
attribution.py：固定参考及当时实际部署状态两层、四因素16组合现金Shapley，空替换复现已存状态。
run_experiment.py：准备3日作者信息、冻结全部100提案、4日验收、后续7日部署（末周6日）。
record_proposal.py：保存proposal generator逐例提出的一份完整修改，不自动生成或选择经济候选。
summarize.py：以50条完整轨迹累计利润为样本，汇总均值及配对95% Student t区间。
audit_completed.py：完整流程、原始输入数组、策略承接、验收回退、物理及现金账本核对；重建全部21900个验收/部署日的预测分布，并按预登记18例保存代码冷缓存重放Gurobi。
author_interface.txt：两分支相同修改权限、信息边界和每周一份提案预算。

当前正式实验目录：code/attribution/results/PJM/storage_pv/lookback_7d/agent_seven_day_v1/。
其中with_attribution与without_attribution分别保存NNN/week_WW下的信息包、策略文本及代码、归因（仅有归因）、验收、部署、日级校准和现金账本。source_snapshot保存数值与执行源码；原版及必要数值修复另存technical_revisions与technical_events。

五种方法现已全部完成相同139天评价期。滚动基线原有623个完整日保持原样，本轮新增6327日，合计6950日；完整情景重建、结算及9例Gurobi冷重放通过。原summary及原两自适应审计报告保留，全五方法最新汇总见rolling_completion_v1/summary/，追加审计见rolling_completion_v1/rolling_audit.json，完成记录见completion_five_methods.json。
正式模型只采用已验证的必要数值续求修复，没有采用performance_probe中可选的速度改动。

当前完整五方法的复算命令（项目根目录，使用python）：
python3 "code/attribution/code/experiments/PJM/storage_pv/pjm_storage_pv_50/summarize_five_methods.py"
python3 "code/attribution/code/experiments/PJM/storage_pv/pjm_storage_pv_50/audit_rolling_completion.py"
python3 "code/attribution/code/experiments/PJM/storage_pv/pjm_storage_pv_50/plot_five_results.py"
这些命令将结果写入rolling_completion_v1，保留原summary和final_audit.json。历史summarize.py、audit_completed.py及其报告保留两自适应阶段的实现与审计依据。保存代码的抽样Gurobi重放不等于全期所有日结果再次求解；重新生成proposal generator策略也可能不同。交易与统计复现以保存策略、原数据、共同模型和记录的数值环境为准。

最终验证：21900个保存策略的日级预测分布重建一致；所有验收/部署日物理约束与独立现金核算通过；18例Gurobi冷重放的利润和动作差均为0。固定策略6950评价日及Groundtruth139日也通过核对。该验证不等于21900日全部重新执行了Gurobi。
作者窗口：3日直接诊断材料同时附带其当时的7日校准摘要；作者没有收到完整7日逐点校准数组。区间条件于同一真实历史和本次保存的proposal generator策略，不估计重新生成作者策略的不确定性。
图表源码为plot_results.py；生成的PNG/PDF位于summary，已检查可读性。

滚动补全新增代码：summarize_five_methods.py输出五方法利润及全部10组配对区间；audit_rolling_completion.py核对6950日、原文件保留及9例冷重放；plot_five_results.py绘制五方法累计利润及有归因对三种预测驱动参照的配对区间。Groundtruth仅有一条共同路径，与其差值区间只由预测驱动方法的50条结果产生。
