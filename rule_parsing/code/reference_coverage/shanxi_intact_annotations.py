"""Reviewed whole-record source-scope deduplication; original files remain unchanged.

The old atom-set signature is used only to retrieve candidate records. Explicit
decisions below correct overly broad atom classes and incomplete scope mappings.
No target percentage, lexical score, or graph closure determines a group.
"""

# Locate the repository from this file or the notebook working directory.
import sys as _workspace_sys
from pathlib import Path as _WorkspaceNativePath
_workspace_start = _WorkspaceNativePath(globals().get("__file__", ".")).resolve()
_workspace_candidates = (_workspace_start, *_workspace_start.parents,
                         _WorkspaceNativePath.cwd(), *_WorkspaceNativePath.cwd().parents)
_workspace_code = next(p for base in _workspace_candidates for p in (base, base / "code")
                       if (p / "rule_parsing").is_dir() and (p / "attribution").is_dir()
                       and (p / "utils" / "code" / "workspace_paths.py").is_file())
for _workspace_import_dir in (_workspace_start.parent, _workspace_code):
    if str(_workspace_import_dir) not in _workspace_sys.path:
        _workspace_sys.path.insert(0, str(_workspace_import_dir))
from utils.code import workspace_paths as _workspace

import json
Path = _workspace.WorkspacePath
from collections import defaultdict

BASE=_workspace.WorkspacePath(_workspace.resolve_path('code/rule_parsing/results/coverage/current'))
S=json.loads((BASE/'source_instances.json').read_text())
OLD=json.loads((BASE/'shanxi_union_review.json').read_text())
ATOM={a['id']:a for a in OLD['atoms']}
SIG=defaultdict(set)
for a in OLD['atoms']:
    for e in a['evidence']:
        if 3 in e['rounds']: SIG[e['unit']].add(a['id'])
candidates=defaultdict(list)
for u,ids in SIG.items(): candidates[tuple(sorted(ids))].append(u)
BASE_GROUPS={n:{'signature':ids,'units':sorted(us)} for n,(ids,us) in enumerate(sorted(candidates.items()),1)}
GROUPS={f'b{n}':{'units':list(v['units']),'summary':'；'.join(ATOM[a]['statement'] for a in v['signature']),
                 'reason':'逐项检查整条生成的描述、计算说明和公式后，保留相同具体原文规则范围的不同写法。'} for n,v in BASE_GROUPS.items()}
REVIEWED=set()
DECISIONS=[]

def base(n): return list(BASE_GROUPS[n]['units'])
def ids(doc,*short): return [f'shanxi_{doc}::{u}' for u in short]
def change(key, units, summary, reason):
    assert units and len(set(units))==len(units)
    for u in units: assert u in SIG,u
    moved=set(units)
    for old in list(GROUPS):
        GROUPS[old]['units']=[u for u in GROUPS[old]['units'] if u not in moved]
        if not GROUPS[old]['units']: del GROUPS[old]
    assert key not in GROUPS,key
    GROUPS[key]={'units':list(units),'summary':summary,'reason':reason}
    DECISIONS.append({'group':key,'units':list(units),'reason':reason})

def finish_groups(numbers, note):
    REVIEWED.update(numbers)
    DECISIONS.append({'reviewed_candidates':list(numbers),'reason':note})

# Manual decisions are recorded below in review batches.

# Regulation-market candidate groups 199--296: full generated fields reviewed.
change('reg_capacity',base(212)+ids('tiaopin','claude.I2.v3'),
       '调频资源以现货申报可调上下限确定可用容量，中标/提供容量不得超出该范围。',
       '同一容量确定规定的差值定义、能力上限与相应正值域属于同一具体原文范围；符号和等价边界表示不另计。')
change('reg_energy_coordination',base(224)+base(225)+ids('tiaopin','claude.I11.v3'),
       'SCED 与调频容量协调，为中标调频资源保留上、下调节空间。',
       '跨现货和调频两册为相同容量预留机制。保留比例或一般参数的详略不另分；Claude I11 未另表达 SCUC 的先后出清流程，因此不并入该流程复合记录。')
change('reg_mileage',base(219)+base(220)+ids('tiaopin','claude.I5.v3'),
       '实际调频里程由结算时段内有效 AGC 指令调节深度累加得到。',
       '相同里程计算规定；30 秒计量条件和由绝对调节深度得到非负总量的详略不另造组。')
change('reg_generation_allocation',base(227)+base(230),
       '调频费用扣除外送承担部分后，发电侧按非现货上网电量比例分摊。',
       '同一发电侧费用分摊机制；发电侧比例作为给定参数或展开电量比例是同一规定的不同写法。')
change('reg_income_mileage',base(221)+ids('tiaopin','qwen.O1.v3'),
       '调频收益按实际里程、结算性能与价格相乘，并明确里程为各次 AGC 调节深度之和。',
       'Qwen 在公式内展开里程累加，与 GPT 在计算说明中展开相同；两条皆含收益和里程计量两个具体规定。')
change('reg_income', [u for u in base(242) if not u.endswith('qwen.O1.v3')]+base(245),
       '调频资源按实际调节深度、结算性能指标与申报结算价格计算收益。',
       '相同调频结算支付机制。Claude I9 直接给出完整收入公式，非负条件不另增独立机制；不与额外展开里程累加的复合记录合并。')
change('reg_daily_income',base(216),
       '每日五个时段分别按里程、时段折算性能与价格核算并汇总调频收益。',
       '修正旧标签误带月度费用分摊：实际生成内容是五时段收入及性能分别折算，不是月度分摊规则。')
change('reg_penalty_suite',base(247)+base(248)+base(250),
       '调频实时不合格、事后筛查、性能抽查及测试期间四类情形对应收益或补偿取消。',
       '同一组四类取消机制；触发阈值、互斥描述和必要测试例外的详略不另分，未包含全部类别的记录保留其自身范围。')
change('reg_marginal',base(253)+base(256)+ids('tiaopin','claude.E4.v3'),
       '调频资源按排序价格累计容量，首次满足需求的边际资源及之前资源中标。',
       '描述、首达双不等式或累计供需条件表达同一边际中标规定；未额外表达同价性能/容量优先的独立排序规定。')
change('reg_priority_marginal',base(254)+ids('tiaopin','grok.E5.v3','kimi.E8.v3'),
       '调频按排序价格、同价性能和容量优先规则排序，并据边际需求确定中标资源。',
       '实际正文均包含同价优先与满足需求的中标逻辑；修正旧候选把其中部分记录与无同价优先规则的记录混放。')
change('reg_monthly_expanded_income',ids('tiaopin','grok.E11.v3'),
       '调频月度费用为每日时段收入之和，且逐项展开里程、结算性能与价格的收入公式。',
       '公式显式展开独立收入机制，范围比仅使用给定日收入作月度加总的记录多一个具体规定。')
change('reg_normalization',base(260)+base(261),
       '历史调频性能按规定分段归一化至指定范围。',
       '归一化分段定义与其参数范围为同一具体原文规定的不同详略，不因只显示取值区间而另造组。')
change('reg_peak_and_energy',ids('tiaopin','gemini.E4.explicit_and_implicit_constraints..v3'),
       '调频资源基本调峰能力满足供热/非供热比例，且计划出力扣除向下调频容量仍满足最小技术出力。',
       '实际公式另含能量计划与向下调频容量的耦合边界，区别于仅就基本调峰能力准入的记录。')
change('reg_procurement',base(282)+base(283),
       '调频以供应成本最小化出清，费用按申报价格除以归一化性能所得排序价格与中标容量计算。',
       '相同优化目标与排序价格定义；叙述按低成本顺序选取是目标的实现方式，未另增加同价优先规定。')
change('reg_rank_formula',base(288)+ids('tiaopin','claude.I8.v3'),
       '调频排序价格等于申报价格除以归一化历史性能指标。',
       'Claude I8 给出相同完整商式及正值域；该参数域不构成新增独立原文机制。')
change('reg_shortage_compensation',base(291)+base(292),
       '调频短缺时按历史性能调用未申报资源，并按价格上限补偿。',
       '同一短缺强制调用补偿条款，测试期间不予补偿属于必要适用例外，详略不另分整条。')
finish_groups(range(199,297),'逐条核对这批候选全部实际 description、calculation_method、math_expression；按同一具体来源范围合并，方向、独立支付及明确复合规定保留差异。')


# Parent's unified granularity: an input's arithmetic expansion remains the same
# method, and does not by itself make an A+B record.
change('reg_income_final',base(221)+base(222)+base(242)+base(245)+base(216),
       '按实际调节深度、折算性能指标和结算价格计算调频收益，并可展开里程和性能输入。',
       '同一收益计算方法：里程求和、性能折算、分时收入累加及非负性是输入/计算详略，不新增结算机制。')
change('reg_monthly_final',base(257),'调频月度总费用按当月每日调频收入汇总。',
       '日收入用给定变量或展开为里程×性能×价格，均是相同月度总费方法。')
change('responsibility_both',base(6)+ids('jiesuan','qwen.O9.v3'),
       '省间购电方责任返还及售电方明确/未明确责任的偏差费用分摊。',
       'Qwen O9 与 E9 具有相同买卖双方责任范围；O9 未额外明确新能源消纳多送规则，修正旧候选误归。')
change('flex_fund_full',base(43)+base(44),
       '新能源与用户侧超额获利回收资金用于灵活改造新增调节容量补偿，按有效容量分配并受期限和累计额度约束。',
       '同一双来源灵活改造补偿方法；资金池和调峰比例的展开、停运例外及上限截断属于计算/适用详略。')
change('flex_limits',base(46)+base(47),
       '灵活改造新增容量补偿同时受 24 个结算月期限与每兆瓦累计 36 万元限制。',
       '期限与额度两个独立限制均包含；停运月份排除是必要适用例外，不另造组。仅期限或仅额度记录仍分别保留。')
change('gas_heat_range_and_payment',ids('xianhuo','claude.I17.v3'),
       '供热期燃气机组出力不低于供热下限，且以下电量按政府价、以上按现货价结算。',
       '实际公式除两段结算机制外另含物理最低出力义务，不能与仅分段电费公式混并。')
change('balance_payment',base(72)+base(75),'发电企业调平电量按实时市场月度加权均价结算。',
       '加权均价的展开仅定义同一支付方法输入，不增加另一整条。')
change('generator_da_rt',base(77)+base(78),'发电侧日前和实时偏差电量分别按相应节点电价结算。',
       'GPT E5 实际正文和公式只包含省内日前/实时结算，没有省间结算机制；修正旧标签造成的漏并。')
change('grid_dispatch_bounds_ramp',ids('jiesuan','grok.I2.v3'),
       '发电企业服从调度，实际出力满足出力上下限及爬坡边界。',
       '实际公式为机组出力和爬坡约束，不是另一个候选记录的灾害/保供时期备用和网络限值调整。')
change('grid_emergency_security',ids('xianhuo','grok.I8.v3'),
       '保供电、自然灾害等特殊时期采用调整后的备用需求和网络断面限值。',
       '与一般调度出力/爬坡义务是不同具体规定，修正旧宽泛安全标签误并。')
change('heat_output_range',base(99)+ids('xianhuo','claude.E30.v3','gpt.I10.v3'),
       '供热机组可调电出力同时满足热工条件限定的上、下边界。',
       '热工函数或给定供热上下限为相同完整范围；不与只要求供热下限优先的记录合并。')
change('heat_priority_minimum',ids('xianhuo','grok.E16.v3','seed.E22.v3'),
       '供热机组至少达到政府核定供热下限，并保障该部分优先出清。',
       '相同最低供热出力规定；区别于同时约束上界的完整运行范围。')
change('startup_cost',base(106)+base(107),'启动成本按实际启动次数/状态乘以单次启动费用计算。',
       '冷温热状态定义只是启动费用输入展开，与一般单次费用参数表示合并；另含补偿收益的记录保留。')
change('line_limits',base(113)+base(238),'输电线路潮流必须处于正、反向传输限额内。',
       '现货和调频记录均表达相同线路安全义务，PTDF 展开、绝对值或上下限形式等价。')
change('lt_payment_final',base(125)+base(126)+base(132)+base(28),
       '中长期合约依约定分时电量和价格结算；可按合约电费或与现货衔接的差价分解表达。',
       '相同合约结算支付机制，15 分钟计量和环保价包含仅说明输入口径；全量现货+合约差价与偏差现货+合约价是等价分解。明确“不影响调度”的独立运行规定仍保留。')
change('retailer_wholesale_total',base(127)+base(131),'售电公司批发购电总支出包含合约、日前、实时、调平、价差调整及市场运营费用。',
       '同一六项购电支出方法；代理用户聚合电量、各项偏差电费和调平电量公式均为该总支出输入的计算详略。')
change('retailer_net_total',base(128)+base(129)+base(458),'售电公司月度净结算电费等于代理用户零售收入减批发购电支出。',
       '同一费差结算方法；收入按用户加总和六项批发成本展开均为输入详略。GPT O10 另含解约和虚拟电厂分成项，保留独立整条。')
change('meter_fixed_ratio',base(140)+base(141),'现货用户定量扣减按月量分摊至各时段，定比扣减按时段抄见电量乘月比例。',
       '同一组定量和定比扣减规定；扣减后负值归零是必要计算边界，不另造组。')
change('mustoff_only',ids('xianhuo','claude.E23.v3'),'必停机组在必停时段保持停机状态。',
       '不能与按可用/调试状态判定市场准入的另一条记录混为一组。')
change('available_entry',ids('xianhuo','gpt.I5.v3'),'可用或调试状态机组可参与日前出清，不可用状态机组不得参与。',
       '实际内容为可用状态准入，与必停指令状态是不同具体规定。')
change('mustrun_status_only',base(153),'必开机组在指定必开时段保持开机状态。',
       '实际公式只固定开机状态，没有最小必开出力约束；修正组摘要的旧标签扩张。')
change('mustrun_payment',base(150)+base(151),'电网安全必开机组对超过合约量的最小必开电量，按核定成本/首段报价与日前价的正差补偿。',
       '同一必开补偿方法；非供热范围、实际未开机扣回等必要适用例外不另造组。')
change('ops_net',ids('jiesuan','seed.O5.v3')+base(163)+base(165),'发电企业市场运营费用净额为各类可获返还减需承担的运营费用分摊。',
       '同一运营费用净额输出，成本及返还类别的例示/展开为输入详略；与全市场分摊比例归一化或总额守恒不是同一规则。')
change('ops_gross_share',base(56)+base(97)+base(164)+base(167)+base(168),'发电企业承担成本补偿、市场平衡及运行监测等市场运营费用分摊。',
       '同一总运营费用分摊方法，各子项、权重计算和主体必要豁免的展开不另造组；只含其中明确子类的记录继续单列。')
change('ops_balance_class',base(166)+base(169),'市场平衡费用包含结构平衡、日前阻塞和实时阻塞三类，分别按指定主体及电量基数分摊。',
       '完整相同三类费用范围；按月实施是周期说明而非另一费用机制。')
change('ops_monitor',base(171)+base(172),'第三方运行监测费用按年度预算月均列入结构平衡费用，发用两侧分摊。',
       '同一监测费用方法，年度预算除以十二属于月费输入展开。')
change('ops_compensation_class',base(98)+base(175),'成本补偿费用包含启动、必开、调频、储能应急及新能源保底五类指定分摊。',
       '相同五类成本范围；涉网试验系数及调频分摊上限为相应子项参数/必要边界的详略。')
finish_groups(range(1,199),'已阅读本批全部生成字段并复核跨集合范围，保留独立现金流和义务差异；仅同一方法的输入计算、周期、必要例外详略合并。')


# Retail and remaining settlements: each candidate's generated fields reviewed.
change('renewable_curve',base(301),'新能源报量报价曲线申报 3 至 10 段，且出清出力不得超过预测出力。',
       '修正旧摘要遗漏：实际整条同时包含分段申报和预测出力上界。')
change('renewable_forecast_capacity_only',base(303),'新能源申报预测出力不得超过装机容量。',
       '实际内容没有停机/检修预测扣减，去除旧摘要误带的维护规则。')
change('renewable_output_cap',base(304)+base(305),'新能源出清出力非负且不超过申报预测出力。',
       '同一新能源出力边界，报量不报价是适用模式说明，并未另定义零价或优先排序规则。')
change('ops_reg_returns',base(313)+base(314),'发电企业获得市场调节类各项回收费用按规则比例形成的返还收入。',
       '两条均是全部市场调节返还收入的汇总方法，所列子项为该方法输入展开，不以举例详略另分。')
change('retail_single',base(324)+base(325)+base(431),'一个零售周期内用户只与一家售电公司建立关系，全部市场化电量由该公司购买。',
       '同一零售关系排他性规定，唯一签约公式和全量购买表述是同一规定不同写法。')
change('retail_order_checks',base(326)+base(327)+base(328),'零售下单须通过基础规则和套餐自定义准入条件检查。',
       '完整校验义务相同；月均电量、等级、购买月份等只是所检查参数的展开。')
change('retailer_balance_quantity',base(332)+base(335),'售电公司调平电量为代理用户月度实际电量与累计分时实际电量之差。',
       '三市场购电量的展开式可代数消去合约和日前量，得到同一月度调平恒等关系；代理用户加总或公司聚合写法等价。')
change('retailer_balance_charge',base(334)+base(462),'售电公司批发调平电量按省内实时市场月度加权均价结算。',
       '输入调平电量用变量或展开月度量减累计分时量，仍是同一调平支付方法。')
change('retail_all_income',base(331)+base(343)+base(345)+base(448),'售电公司零售售电收入为代理用户依套餐规则计算的交易电费之和。',
       '同一全类型零售收入输出，基础/组合、分时/非分时与偏差费用展开是各输入计算详略；仅特定套餐产品的收入记录仍单列。')
change('retail_combo_total',base(342)+base(344),'组合套餐综合结算：比较基准与浮动方案，计算差价后按分时/非分时电能量及组合偏差电费求交易电费。',
       '同一完整组合产品结算方法，零用电处理和调平价等为必要边界/参数展开。')
change('retail_combo_tou',base(340)+base(352),'任一组成基础套餐具有分时属性，则组合套餐按分时类型执行。',
       '旧标签把两个基础套餐这一背景定义误当额外独立规则；实际三条规定范围相同。')
change('retail_contract_duration',base(356)+base(357),'零售合约以自然月为周期，签约与交割期限为 1 至 12 个整月。',
       'Qwen I5 的“有效期”由原人工理由明确定位到合同签约/交割期，同为合同期限，非套餐挂牌有效期。')
change('retail_quantity_deviation',base(368)+base(394),'基础约定电量套餐按少用、免除区间和超用三种情况计算偏差电量及对应偏差费用。',
       '同一完整分段偏差计算方法；免除比例展开和二元线性化、先求偏差量或直接乘偏差价是计算表示差别。单独超用或少用方向仍保留。')
change('retail_spread_parameter',base(376)+base(378)+base(433),'零售价差参数为不分时固定值，按燃煤基准价正负 12% 范围设置。',
       '同一价差参数定义及其范围的详略，不增另一价格产品或支付机制。')
change('retail_price_addition',base(377)+base(419),'零售电价参数由浮动价格值加固定价差值构成。',
       '相同价格构成关系；固定价差范围的说明属于输入定义。')
change('retail_flat_charge',base(379)+base(381),'基础非分时且不约定电量套餐按约定价乘月度实际电量结算电能量费用。',
       '逐用户费用与同类用户收入求和对应同一套餐支付机制；月量用时段累计仅输入展开。')
change('retail_contract_tou_charge',base(366)+base(367),'基础分时且约定电量套餐按分时电能量加调平和偏差费用结算。',
       '相同产品和完整电费范围，给出偏差免除上下限或展开全部分项为计算详略。')
change('retailer_interval_quantity',base(396)+base(456),'售电公司分时结算电量等于代理零售用户对应时段市场化实际电量之和。',
       '扣减非市场化量的公式仅展开用户实际电量输入；目标仍是公司分时结算量。')
change('retailer_month_quantity',base(399)+base(401)+base(457),'售电公司月度结算电量等于代理用户月度市场化实际用电量之和。',
       '实际生成均为月度电量聚合，不是旧标签中的零售收入/结算周期；抄见量扣减和线变损展开为输入详略。')
change('retail_no_negotiation',ids('lingshou','gpt.I2.v3'),'不允许双边协商的套餐只能直接下单，不能以议价改变条款。',
       '与公开套餐对各用户参数一致性的规则不是同一独立义务，修正旧标签误并。')
change('retail_public_uniform',ids('lingshou','seed.I4.v3'),'公开在售套餐对所有符合条件用户保持相同参数，双边协商套餐除外。',
       '实际内容为公开参数一致性，不是是否允许协商的控制规则。')
change('retail_bill_total',base(408)+base(447),'零售用户交易电费等于电能量电费加偏差电费。',
       'Deepseek I6 及 O6 并未局限于不约定电量套餐；纠正旧范围标签。偏差费适用约定电量是必要适用说明。')
change('retail_seller_termination',base(426)+base(427),'售电公司单方解约时向用户支付违约价乘月均签约量乘未履约月数。',
       '同一付款方向和公式；无约定电量时使用历史月均量仅展开输入。')
change('retail_both_termination',base(428)+base(429),'零售单方解约费用按违约价、月均量和剩余月数计算，用户违约为公司收入，公司违约为支出。',
       '两种付款方向均包含；月均量优先级和剩余月数定义只是输入展开，不另分组。')
change('retail_user_termination',base(441)+base(450),'零售用户单方解约时向售电公司支付违约价乘月均签约量乘未履约月数。',
       '同一收款方向和公式；未约定电量的历史取值为输入详略。')
change('retail_tou_noquantity_charge',base(443)+base(445),'基础分时不约定电量套餐按时段价乘实际量，并计入调平电费。',
       '同一套餐结算方法，调平均价和时段累加展开不增加另一整条。')
change('secondary_price_method',base(480)+base(481)+base(482)+base(483)+base(484),
       '二级价格限值触发后按日前/实时较小比例统一折算，按规定对阻塞低价机组豁免且只执行一次。',
       '同一价格限值机制及其必要适用例外；系数展开、阻塞豁免和不可重复折算的详略不另造独立支付机制。')
finish_groups(range(297,486),'已逐条读取全部生成字段；复核零售不同套餐、付款方向和物理备用方向，修正旧范围标签，并按统一口径合并同一方法的参数展开。')


# Final physical-operation and settlement batch.
change('monthly_generator_quantity',ids('jiesuan','claude.I12.v3'),
       '发电侧月度总结算电量包含合约、日前/实时偏差、调平和省间结算电量。',
       '此条实际另含月度调平和省间电量，不与仅单时段省内三项衔接的恒等式混并。')
change('variable_generation_cost',base(495)+base(496),'机组运行变动成本按各报价段中标出力与相应能量价格的乘积累加。',
       '报价曲线分段、单调性质只是这项成本计算的输入表示，不另增加新的成本输出。')
change('storage_spot_payment',base(499)+base(500),'独立储能日前充/放电分别按统一结算点/节点电价结算，实际偏差按实时相应电价结算。',
       '相同完整储能现货结算机制；暂不分摊运营费用属于必要主体适用说明，不因该详略另造组。仅实时偏差的记录仍单列。')
change('bid_monotone_continuous',base(515)+ids('xianhuo','claude.I6.v3'),'能量报价随出力单调非减，且相邻出力分段连续衔接。',
       'Claude I6 实际同时给出单调性和连续性两个条件，与 Gemini E2 同范围，不能只因旧单调标签并入仅价格单调的记录。')
change('unit_output_upper_only',ids('xianhuo','deepseek.I4.v3'),'机组出力不得超过开机状态对应的最大出力，停机时上界为零。',
       '只表达上界，不包含最低出力方向；从旧上下限候选中拆出。')
change('unit_output_lower_segmented',base(536),'机组分段出力总和不得低于开机状态下的最小技术出力。',
       '实际只给出最低出力方向，以分段和表示总量，没有另外给出分段求和等式；纠正旧摘要扩张。')
change('ramp_up_sced',ids('xianhuo','deepseek.E11.v3'),'SCED 相邻时段出力增加不得超过向上爬坡速率。',
       '与仅向下方向及同时含双向约束的整条范围不同。')
change('ramp_down_sced',ids('xianhuo','deepseek.E12.v3'),'SCED 相邻时段出力减少不得超过向下爬坡速率。',
       '独立下调方向，不因旧共同爬坡标签并入上调或双向记录。')
change('ramp_up_scuc',ids('xianhuo','deepseek.E9.v3'),'SCUC 向上爬坡约束考虑前后开机状态及启动过程出力修正。',
       '实际只包含向上方向；保留与向下和双向不同的整条范围。')
change('ramp_down_scuc',ids('xianhuo','deepseek.E10.v3'),'SCUC 向下爬坡约束考虑前后开机状态及停机过程出力修正。',
       '实际只包含向下方向；保留与向上和双向不同的整条范围。')
change('segment_sum_bounds',base(540)+ids('xianhuo','claude.E2.v3'),
       '机组总出力为各报价分段中标出力之和，且每个分段满足申报上下界。',
       'Claude E2 的公式另含分段边界，修正旧标签漏记；与仅总量加和记录区分。')
change('unit_start_definition',ids('xianhuo','gpt.E19.v3','deepseek.E23.v3'),'启动变量在上一时段停机且当前开机时为一，其余为零。',
       'max 状态差和两个二元状态的乘积为同一启动定义；不并入单独停机定义。')
change('unit_stop_definition',ids('xianhuo','gpt.E20.v3','deepseek.E24.v3'),'停机变量在上一时段开机且当前停机时为一，其余为零。',
       '反向状态差和二元状态乘积为同一停机定义，与启动方向区分。')
change('unit_joint_transition',[u for u in base(547) if u not in ids('xianhuo','gpt.E19.v3','deepseek.E23.v3','gpt.E20.v3','deepseek.E24.v3')]+base(545),
       '启动、停机与相邻在线状态共同满足启停逻辑一致性。',
       '同一双向状态转换方法；差分恒等式、文字说明及必要互斥条件的详略合并，单独启动或停机方向保留。')
change('unit_startstop_exclusion',base(529)+base(544),'同一时段不允许同时启动和停机，动作变量按二元域定义。',
       '二元变量域是互斥公式的必要参数定义，未新增一个状态转移输出。')
change('user_flex_payment',base(49)+base(556),'用户侧超额获利回收费用的 50% 用于合格灵活改造机组新增容量补偿。',
       '相同单一资金来源补偿方法；期限、累计上限和停运例外属于必要支付边界。')
change('usp_weighted_prices',base(558)+base(559),'日前/实时统一结算点价格按相应出清或计量电量加权节点价格形成。',
       '同一双市场价格计算方法，日/月均值聚合和结算限值说明属于输出参数边界；仅日前或仅实时的独立记录仍保留。')
change('settlement_price_caps',base(157)+base(560),'省内现货结算价格按规定 0 至 1500 元/MWh 范围处理，越界按限值取值。',
       '相同结算价格限制，节点、统一点及其日/月均价是该统一边界的适用参数；报价上限属于另一申报规则，不合并。')
change('vpp_dividend',base(570)+base(566)+ids('lingshou','deepseek.O8.v3'),
       '负荷类虚拟电厂零售用户按调节电量、正结算价差和红利系数分享红利。',
       '同一红利支付公式；系数离散范围和随次月电费传导属于参数/周期详略，不新增另一红利机制。')
change('vpp_dividend_coefficient',base(563)+ids('lingshou','gpt.E55.v3','seed.E12.v3'),
       '虚拟电厂红利系数取 0.1 至 0.9 的十分之一倍数，负价差不适用分享。',
       '同一分享系数范围，必要负价差适用条件不另分；未完整计算红利的系数规定与完整支付公式分别保留。')
change('wholesale_cycle',base(573)+base(574),'批发市场按日清分、按月结算市场交易电费。',
       '15 分钟时段在此用于说明日/月加总输入粒度，不新增另一支付机制；单独计量时段定义仍保留。')
change('joint_storage_exclusion',base(194),'独立储能及抽蓄同一时段不可同时充放电，充/放功率分别受对应状态和最大功率约束。',
       '修正旧摘要漏记的功率约束：实际完整公式含互斥及两方向状态关联功率界限。')
finish_groups(range(486,582),'已逐条读取全部生成字段，修复上/下爬坡、单向启动/停机、输出单边界及分段范围误并；付款和回收机制按实际对象及方向区分。')


# Root audit: distinguish a standalone input quantity/domain from a monetary
# output. A full formula plus an input expansion still stays together.
change('lt_full_contract_payment',
       [u for u in base(125) if not u.startswith('shanxi_xianhuo::')]+base(132)+base(28),
       '中长期合约全额电费按分时合约电量乘约定合约价格计算。',
       '完整合约电费同源同范围；15 分钟、环保价等说明输入口径。单独 CFD 金额与全额合约费不相等，已另组。')
change('lt_contract_difference_payment',
       [u for u in base(125) if u.startswith('shanxi_xianhuo::')]+base(126),
       '中长期差价结算按合约价格与对应现货价格的差值乘合约电量。',
       '相同 CFD 金额机制。它与全额合约费只在配套日前现金流共同考虑时形成等价分解，不能据此合并单独金额。')
change('da_full_energy_payment',[u for u in base(76) if u.startswith('shanxi_xianhuo::')],
       '发电侧日前全量收入为日前中标电量乘对应日前节点电价。',
       '全量日前现金流不同于扣除中长期合约量后的日前偏差费用；全套分解等价不等于单条金额等价。')
change('da_deviation_quantity_only',ids('jiesuan','kimi.E1.v3'),
       '日前偏差结算电量等于日前出清电量减中长期合约分解电量。',
       '实际只定义偏差电量，没有金额或价格乘积；从费用计算组移出。')
change('rt_deviation_quantity_only',ids('jiesuan','kimi.E2.v3'),
       '实时偏差结算电量等于实际上网电量减日前出清电量。',
       '实际只定义偏差电量，不是实时偏差费用输出；与完整金额式区分。')
change('da_rt_deviation_quantities',ids('jiesuan','gpt.E4.v3'),
       '并列定义日前与实时两类偏差结算电量。',
       '实际公式和描述都只给出两类电量差额，没有价格或金额；保留不同于两项费用的整条范围。')
change('reg_normalization_definition',base(260),'历史调频性能按规定分段函数归一化。',
       '归一化输出的计算定义，与只限定输出取值域的记录区分。')
change('reg_normalization_domain',base(261),'归一化历史调频性能指标处于规定零到一范围。',
       '纯参数范围没有分段计算公式；按跨市场统一口径单列。')
change('reg_capacity_definition',ids('tiaopin','gpt.E3.v3','claude.E18.v3','claude.I2.v3'),
       '调频可用容量等于现货申报可调上限减可调下限。',
       '同一容量定义，Claude I2 含完整差值式及正值域；与中标容量不得超过可用范围的约束分别列组。')
change('retail_deviation_quantity_only',base(368)+ids('lingshou','gemini.I6.v3'),
       '按少用、免除区间和超用情况定义约定量偏差及分段逻辑。',
       '两条实际输出偏差电量/分段指示变量，未计算偏差电费；不与价格乘偏差的金额输出混并。')
change('retail_float_spread_parameters',base(377),
       '零售价格值采用浮动值，配置固定且不分时的价差参数，价差限于燃煤基准价正负 12%。',
       '本条实际约束价格/价差参数类型与范围，没有给出零售总价格的加法输出；与完整总价格等式区分。')
change('retail_combo_comparison_logic',ids('lingshou','gemini.I7.v3'),
       '用互斥二元条件表示组合套餐基准费用与浮动费用的高低比较。',
       '仅定义比较逻辑，没有组合差价或费用金额式，按完整输出范围从差价计算组移出。')
change('retail_floating_weight_only',ids('lingshou','claude.I15.v3'),
       '浮动价格公式采用的中长期价格参考权重暂定为 0.9。',
       '单独参数取值定义，没有浮动价格计算输出；不因输入同源并入完整价格公式。')
change('vpp_positive_dividend_eligibility',ids('lingshou','gpt.I28.v3'),
       '虚拟电厂红利非负，只有中长期净合约均价高于电能量结算均价时分享。',
       '实际只给出红利资格和非负域，没有金额乘积；从完整支付方法移出。')
change('vpp_coefficient_only',base(563),'虚拟电厂红利系数为 0.1 至 0.9 的十分之一倍数。',
       '仅系数离散取值域；不与额外同时规定负价差红利为零的整条混并。')
change('vpp_coefficient_and_eligibility',ids('lingshou','gpt.E55.v3','seed.E12.v3'),
       '红利系数为 0.1 至 0.9 的十分之一倍数，且负价差时红利为零。',
       '两条同时含系数取值和红利资格两项限制，但均不包含完整金额公式。')
# Remaining members of narrowed groups retain truthful summaries.
for key,summary in {
 'b76':'发电侧日前偏差费用为日前出清量减合约量后乘日前节点价格。',
 'reg_capacity':'中标或实际提供的调频容量不得超出申报可调范围。',
 'retail_quantity_deviation':'基础约定电量套餐偏差电费按少用、免除区间和超用三种情形分段计算。'
}.items():
    if key in GROUPS: GROUPS[key]['summary']=summary


for key,reason in {
 'reg_capacity':'这些剩余记录均限制中标或提供容量不得超过可调范围；可用容量本身的差值定义已独立分组。',
 'retail_quantity_deviation':'此条给出完整偏差费用公式；纯偏差电量和分段指示定义已独立分组。',
 'retail_price_addition':'相同完整电价加法输出；仅对浮动价格与固定价差参数类型、范围作限制的记录已独立分组。'
}.items():
    if key in GROUPS: GROUPS[key]['reason']=reason

def save():
    flat=[u for g in GROUPS.values() for u in g['units']]
    assert set(flat)==set(SIG) and len(flat)==len(set(flat))==1179
    out=[]
    for i,g in enumerate(sorted(GROUPS.values(),key=lambda x:sorted(x['units'])),1):
        out.append({'id':f'shanxi:record_{i:03}','summary':g['summary'],'units':sorted(g['units']),'reason':g['reason']})
    pending=[{'candidate':f'b{n}','reason':'整条内容范围复核尚未完成。','units':v['units']} for n,v in BASE_GROUPS.items() if n not in REVIEWED]
    result={'market':'shanxi','status':'in_progress' if pending else 'complete','reference_round':3,
            'groups':out,'review_notes':[
                '固定参照候选为八模型第三轮全部原人工 yes 解析；一条原始解析保留为一个整体，不拆分新行。',
                '只合并同一组具体原文规则的不同写法。A、B、A+B 不因部分重合或同章节合并。',
                '旧规则覆盖表的标签集合仅作检索候选，整条去重以实际 description、calculation_method、math_expression 的完整范围复核。',
                '原人工正确性标签保持不变，不为达到任何百分比调整分组。',
                '整条来源范围由助手复核；原人工 yes 仅用于固定候选正确性，不将本次分组冒充独立人工复审。',
                '同一完整方法的输入展开、必要例外和参数详略合并；单独输入电量、纯定义域与完整金额/价格输出分别保留。',
                '保留单向启动、单向停机与双向状态逻辑；上爬坡、下爬坡与双向爬坡分别计组。',
                '合约全额电费与 CFD 单独金额不相等；日前全量收入与日前偏差费用亦分组，不能把成套分解等价误用于单条去重。',
                '例如零售双限额的两个不等式与 min 写法合并，但双限额整条与仅资产限额、仅担保限额分别保留。'
            ],'pending':pending,'review_decisions':[d for d in DECISIONS if 'reviewed_candidates' in d or d.get('group') in GROUPS]}
    (BASE/'shanxi_intact_review.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print('status',result['status'],'records',len(flat),'whole groups',len(out),'reviewed candidate groups',len(REVIEWED),'pending',len(pending))

if __name__=='__main__': save()
