"""NER intact-output deduplication. Original/union reports remain read-only.

The union mapping supplies retrieval candidates only. Explicit amendments below
record complete generated scopes; A, B and A+B remain different signatures.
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
B=_workspace.WorkspacePath(_workspace.resolve_path('code/rule_parsing/results/coverage/current'))
SOURCE=json.loads((B/'source_instances.json').read_text())
OLD=json.loads((B/'ner_union_review.json').read_text())
UNITS={u:x for u,x in SOURCE['units'].items()if x['market']=='ner'and any(i['round']==3 for i in x['instances'])}
ATOMS={a['id']:a for a in OLD['atoms']}
BASE=defaultdict(set)
for a in OLD['atoms']:
 for e in a['evidence']:
  if 3 in e['rounds']:BASE[e['unit']].add(a['id'].removeprefix('ner:'))
assert set(BASE)==set(UNITS)
CANDIDATES=defaultdict(list)
for u,ks in BASE.items():CANDIDATES[tuple(sorted(ks))].append(u)
BASE_GROUPS={f'C{i:03d}':{'signature':ks,'units':sorted(us)}for i,(ks,us)in enumerate(sorted(CANDIDATES.items()),1)}
SIG={u:set(ks)for u,ks in BASE.items()}
LABELS={k.removeprefix('ner:'):v['statement']for k,v in ATOMS.items()}
NOTES=defaultdict(list)
REVIEWED=set()
def uid(doc,x):
 if '::'not in x:x=doc+'::'+x
 if x not in UNITS and x+'.v3'in UNITS:x+='.v3'
 assert x in UNITS,x
 return x
def patch(doc,ids,remove=(),add=(),reason=''):
 if isinstance(ids,str):ids=[ids]
 for x in ids:
  u=uid(doc,x)
  SIG[u].difference_update(remove);SIG[u].update(add)
  if reason:NOTES[u].append(reason)
def replace(doc,ids,keys,reason):
 if isinstance(ids,str):ids=[ids]
 for x in ids:
  u=uid(doc,x);SIG[u]=set(keys);NOTES[u]=[reason]
def define(key,label):LABELS[key]=label
def reviewed(*groups):
 for g in groups:
  assert g in BASE_GROUPS,g
  REVIEWED.add(g)
d1,d2,d3='ner_part1','ner_part2','ner_part3'

# Revisions are added here after reviewing the complete generated record.
# C001–C065: reviewed generated text, methods and formulae.
define('generation_technical_capacity_upper','发电实际出力不超过机组/聚合成员所报最大技术能力。')
replace(d2,'gemini.I1',['generation_technical_capacity_upper'],'最大技术能力约束，与可重新申报的可用容量区分。')
replace(d3,['claude.I2','claude.E20'],['generation_technical_capacity_upper'],'相同最大可调度发电能力上界，不因索引或措辞另计。')
for key,label in [('available_generation','发电方向实际出力不超过申报可用容量。'),('available_load','计划负荷实际用电不超过申报可用容量。'),('available_bd_generation','双向机组发电方向实际出力不超过申报可用容量。'),('available_bd_consumption','双向机组用电方向实际数量不超过申报可用容量。'),('load_bid_and_physical_range','计划负荷实际用电不超过物理容量和已报价格档数量合计。'),('online_generation_range','在线机组出力处于技术最小/最大范围，离线出力为零。'),('online_generation_upper','在线机组出力不超过额定最大能力，离线出力为零。'),('sg_ssg_capacity_range','计划机组在线最低出力及技术/申报可用上界，半计划机组技术/可用上界。')]:define(key,label)
replace(d1,'claude.I1',['available_generation'],'同一发电方向可用容量规定；非负记号不单列独立规定。')
replace(d1,'claude.I3',['available_bd_generation','available_bd_consumption'],'同时表达双向机组发电、用电两个方向。')
replace(d1,'claude.I4',['available_load'],'计划负荷用电方向可用容量规定。')
replace(d1,'kimi.I1',['available_generation','available_bd_generation'],'明确同时表达计划发电和双向机组发电方向。')
replace(d1,'kimi.I2',['load_bid_and_physical_range'],'正文同时含物理上界和已报档合计上界。')
replace(d2,['deepseek.I1','kimi.I1'],['online_generation_range'],'相同在线最小最大及离线零出力规则。')
replace(d2,['claude.I1','claude.I24'],['online_generation_upper'],'均只表达在线最大能力/离线零；总量和逐机写法同一原文容量限制。')
replace(d1,'seed.I1',['sg_ssg_capacity_range'],'完整记录另含计划机组最低稳定出力与半计划分支，不与仅最大容量合并。')
define('actual_ramp_up','实际调度向上变化不超过适用上爬坡率乘时段。')
define('actual_ramp_down','实际调度向下变化不超过适用下爬坡率乘时段。')
for u in BASE_GROUPS['C010']['units']:replace('',u,['actual_ramp_up','actual_ramp_down'],'双向变化式拆成范围标识，但整条仍只计一条。')
replace(d2,'claude.I3',['actual_ramp_up'],'本条只有上爬坡；不能与下爬坡或双向合并。')
replace(d2,'claude.I4',['actual_ramp_down'],'本条只有下爬坡；不能与上爬坡或双向合并。')
# Detailed parameter values within the same governing price rule are not new whole-rule scope.
for u,ks in SIG.items():
 if ks & {'admin_energy_lower_price','admin_energy_upper_price','admin_as_upper_price'}:
  ks.difference_update({'admin_cap_value','admin_floor_negative_cap'})
# Nonnegative amounts are not the full compensation calculation formula.
define('mss_base_nonnegative','市场暂停基础补偿最终金额非负。')
define('mss_additional_nonnegative','市场暂停附加补偿最终金额非负。')
for u in ['ner_part3::gpt.I1.v3','ner_part3::deepseek.I1.v3']:
 patch('',u,remove=['mss_base_compensation','mss_additional_compensation'],add=['mss_base_nonnegative','mss_additional_nonnegative'],reason='仅表示金额域，不误标为完整基础/附加补偿公式。')
patch(d3,'gpt.E52',remove=['admin_network_cost_region'],reason='正文只有成本大于收入，无网络商方向分支。')
replace(d3,'claude.E17',['admin_direct_cost_claim','admin_opportunity_cost_claim'],'只表达直接及机会成本按指南核定，无另述资格/收入门槛。')
patch(d3,['gpt.E53','gpt.E54'],remove=['admin_decision_extension'],reason='记录仅列期限，不表达延长期限的独立程序。')
patch(d3,'claude.O7',add=['admin_direct_cost_claim','admin_opportunity_cost_claim'],reason='计算方法明确补偿以直接和机会成本为基础。')
patch(d3,'claude.O11',remove=['administration_fee_nonnegative'],reason='非负费用是同一收费规定的参数域，不另增来源规则。')
patch(d3,'claude.O10',remove=['administration_fee_nonnegative'],reason='非负费用是同一收费规定的参数域，不另增来源规则。')
# C018/C019 normal-price fallback does not constitute a second market mechanism.
patch(d3,'gpt.I7',remove=['spot_price_dispatch_run'],reason='正常状态分支仅为同一适用市场状态价格要求的默认值。')
# G11 concerns notice/rebids, not actual ramp feasibility.
patch(d1,'grok.E6',remove=['actual_ramp'],reason='正文通知爬坡参数；不表达实际出力爬坡约束。')
# Broad monetary/time-domain statements are represented as their actual scopes, not inferred formulas.
define('claims_prescribed_deadlines','请求、通知和提交须遵守对应规则指定的期限；一般时间可行域。')
replace(d3,'gpt.I11',['claims_prescribed_deadlines'],'一般期限域没有列出单项5/15/35日期限或延长期限机制。')
reviewed(*(f'C{i:03d}' for i in range(1,66)))

# C066–C175 full-record review; subordinate input definitions remain with the main rule.
for u in ['ner_part2::seed.O2.v3','ner_part2::grok.O2.v3','ner_part2::grok.E7.v3']:
 patch('',u,remove=['as_component_cap_reset'],reason='只对总辅助服务价格封顶，并未另给各局部/全局分量封顶规则。')
patch(d2,['grok.O2','deepseek.O2'],remove=['as_price_dispatch_run'],reason='说明收入使用调度产生价格，不另述每次运行重新定价义务。')
patch(d3,'seed.O2',add=['admin_as_upper_price','suspension_impracticable_price_schedule'],reason='完整计算方法另列行政上限及无法集中调度时暂停价表，区别于单纯服务收入。')
replace(d2,'gpt.I15',['as_technical_capability'],'正文只要求规范性能合格，未另列测试/报告/安装设备义务。')
define('generic_bid_price_eligibility','仅符合规则的报价可参与边际定价，被排除报价仍可影响调度。')
replace(d2,'gpt.I5',['generic_bid_price_eligibility'],'一般资格集合声明没有逐项列出不同排除事由。')
define('as_opportunity_cost','辅助服务占用能量能力产生放弃能量交易的机会成本。')
define('nonmarket_as_running_cost','非市场辅助服务的实际增量运行成本。')
patch(d2,'seed.O6',add=['as_opportunity_cost','nonmarket_as_running_cost'],reason='正文明确市场/非市场服务运行成本及能量机会成本，超出仅市场服务直接增量成本。')
for u in ['ner_part1::claude.I5.v3','ner_part3::kimi.I3.v3']:
 patch('',u,remove=['as_quantity_nonnegative'],reason='非负域为同一容量上界规定的参数详略。')
patch(d2,'kimi.I6',remove=['offer_quantity_nonnegative'],reason='本条主规则为辅助服务技术能力上界；非负数量域不另加范围。')
patch(d1,'qwen.I1',remove=['as_quantity_nonnegative'],reason='正文仅能量数量非负，没有辅助服务数量。')
replace(d1,'seed.I3',['offer_quantity_nonnegative'],'只约束申报价格档增量，不是实际已调度数量。')
patch(d1,'seed.E6',remove=['offer_quantity_nonnegative'],reason='整MW的非负整数记号为参数域详略。')
patch(d2,'seed.E14',remove=['as_technical_capability'],reason='在能力测试中满足规范是同一测试义务的目标，不另列持续运行合规义务。')
define('unavailable_energy_zero','未可用或未调度的能量资源其对应实际调度数量为零。')
patch(d2,'gpt.I2',remove=['online_status_output'],add=['unavailable_energy_zero'],reason='不可用不等于承诺模型离线，保留实际表述。')
patch(d3,'gpt.E47',remove=['intervals_per_hour_definition'],reason='n的每小时时段数定义是BVAS公式参数解释。')
replace(d3,'claude.E13',['benchmark_generation_value'],'BC及其燃料/效率/缺项默认值用于说明BVG主公式输入；不是另并列的输出。')
replace(d3,'gpt.E46',['benchmark_unit_cost'],'BC输入缺项值及来源是同一成本公式参数详略。')
replace(d3,'claude.O5',['mss_base_compensation'],'CO、BVG、BVAS和BVDR展开均为基础补偿公式内部输入，无另列索赔程序。')
for u in BASE_GROUPS['C136']['units']:
 replace('',u,['private_generation_running_cost'],'同一实际变动发电费用；燃料热耗和变动运维是输入成本展开。')
replace(d1,'claude.I8',['actual_available_cap'],'公式为总实际出力不超过可用容量，不是各价格档申报上界。')
patch(d1,'grok.E5',add=['bid_submission_deadline','rebid_allowed_fields'],reason='完整正文还要求按时间表提交并允许变更MW数量。')
patch(d1,'gpt.I19',remove=['slow_start_sync_notice'],reason='同步/解列决策一致性不等于另述提前通知义务。')
patch(d3,'gpt.E2',remove=['generally_available_must_provide'],reason='公众已可取得的信息例外是同一信息暂不披露许可的必要例外详略。')
patch(d2,'grok.O4',remove=['network_constrained_price_exclusion','nonmarket_constrained_price_exclusion'],reason='正文仅无低价补偿及遵守调度，未另述排除定价。')
patch(d2,'grok.I7',remove=['contract_service_quantity_nonnegative'],reason='合同可用数量域是同一按合同履行服务义务的具体表示。')
for u in BASE_GROUPS['C168']['units']:
 replace('',u,['cpt_index_formula'],'指数更新主公式的取整及不得下降是方法细节，未新增另一输出指标。')
patch(d3,'claude.I11',remove=['cpt_positive_domain'],reason='正数域为整百表示的参数限制详略。')
for u in BASE_GROUPS['C174']['units']:
 patch('',u,remove=['dip_time_range'],reason='T1–T4限值是同一遵循调度刚性曲线规则中的参数详略。')
reviewed(*(f'C{i:03d}' for i in range(66,176)))

# C176–C315: compound scopes and cross-document normal-settlement counterparts.
patch(d1,'deepseek.O3',remove=['dispatch_as_bid_cost'],reason='本条只列能量/负荷、需求响应、网络服务报价成本，未列辅助服务成本。')
patch(d1,'kimi.O1',remove=['load_normal_on_off_flag','load_normally_off_increase','load_normally_on_reduce'],reason='常开/常闭解释负荷报价价值的输入符号，不另申报状态/控制义务。')
replace(d1,'kimi.E20.explicit_and_implicit_constraints.',['network_cooptimization_form'],'本条主规则是网络约束表示方法，负剩余管理为所遵循指南的说明。')
patch(d1,'gpt.I22',remove=['dispatch_nonscheduled_demand'],reason='非计划负荷只是同一功率平衡式需求侧输入。')
patch(d1,'gpt.I8',remove=['self_dispatch_offload_sum'],reason='式中仅实际减载不超过基点，不是申报减载档总和等于基点的独立规定。')
patch(d1,'gpt.I27',remove=['dual_irlf_selection'],reason='未具体表达两个区内损耗因子的选择程序。')
patch(d1,'claude.O4',remove=['sns_connection_price_map'],reason='一般连接点损耗价格调整，不是另列计划网络服务两端规则。')
define('loss_factor_quantity_conversion','连接点和参考节点数量按适用区内/配电损耗乘积互相换算。')
patch(d1,'deepseek.I10',remove=['sns_connection_price_map'],add=['loss_factor_quantity_conversion'],reason='实际文本同时给出价格和数量换算；未另述计划网络服务。')
patch(d3,'seed.O1',add=['admin_energy_lower_price','admin_energy_upper_price','suspension_impracticable_price_schedule'],reason='完整方法显式另列行政价区间和暂停价表机制。')
patch(d2,'gpt.I4',remove=['manifest_error_recalculate_energy'],reason='价格唯一性声明未具体表达错误输入重算程序。')
patch(d3,'gpt.O7',remove=['mss_direct_fuel'],reason='主输出为燃料运行费用，补偿引用解释适用背景。')
define('bid_quantity_format_range','申报数量须满足规则及程序指定的数量区间和格式。')
patch(d2,'deepseek.I7',add=['bid_quantity_format_range'],reason='完整正文及式子除价格外还独立约束报价数量区间/格式。')
patch(d2,'deepseek.E10',add=['network_constrained_dispatch'],reason='网络强制运行与非市场服务强制运行均须遵守调度，原候选漏记前者。')
patch(d2,'claude.E17',add=['nonmarket_constrained_dispatch'],reason='正文明确同时要求遵守AEMO调度。')
define('no_universal_minimum_generation','规则不对全部在线机组统一强制技术最小出力；按服务和调度可低于该值。')
patch(d2,'seed.E2',add=['no_universal_minimum_generation'],reason='第一编号段另述无统一最小技术出力规定，与定价资格是并列范围。')
patch(d2,'gpt.I16',remove=['inertia_strength_above_min_price'],reason='只述注册及附随定价不合格，未述高于最小负荷分支。')
patch(d3,'claude.O12',remove=['information_fee_nonnegative'],reason='非负费用域为收费规定数值细节，不另算一项来源。')
for u in BASE_GROUPS['C252']['units']:
 patch('',u,remove=['interregional_loss_equations'],reason='损耗方程为相邻地区价格关系的因子输入说明。')
# Complete compensation products; direct-cost and sign definitions remain subordinate inputs.
define('intervention_eligible_entitlement_difference','合格互联线权益人的干预补偿按3.18.1(b)无干预估计权益与实际权益差计算。')
patch(d2,'kimi.O3.optimization_objective.',add=['intervention_eligible_entitlement_difference','intervention_reserve_exclusion','intervention_duplicate_comp_exclusion'],reason='完整方法另列合格权益人、储备合同及其他赔偿资格排除。')
patch(d2,'gpt.O3',remove=['intervention_reserve_exclusion','intervention_duplicate_comp_exclusion'],reason='生成正文未列储备合同及3.15.7系列排除。')
patch(d2,'grok.O3',add=['intervention_5000_threshold'],reason='计算方法明确每事件5000门槛。')
patch(d2,'deepseek.E11.explicit_and_implicit_constraints.',add=['intervention_eligible_entitlement_difference','intervention_load_formula','intervention_5000_threshold'],reason='完整公式含合格权益人、负荷独立算法及最低门槛。')
replace(d2,'gpt.I9',['intervention_time_alignment'],'正文仅时段索引对齐，没有计算估计减实际的式子。')
patch(d2,'grok.E9',add=['intervention_affected_trade_difference','intervention_as_trade_difference','intervention_load_formula'],reason='正文并列各主体3.12.2(c)/(d)计算与5000门槛，不能并入单独门槛组。')
patch(d2,'claude.E29',add=['intervention_load_formula'],reason='完整正文和式子确有负荷补偿主算法，不只是负用电差额置零。')
for u,ks in SIG.items():
 if ks & {'intervention_affected_trade_difference','intervention_as_trade_difference','intervention_load_formula','intervention_eligible_entitlement_difference'}:
  ks.difference_update({'intervention_direct_fuel','intervention_direct_maintenance','intervention_direct_manning','intervention_payable_receivable_sign','intervention_time_alignment','intervention_directed_as_exclusion'})
  if 'intervention_load_formula'in ks:ks.discard('intervention_negative_load_difference')
 if 'intervention_counterfactual_price'in ks:
  ks.difference_update({'intervention_local_exception','intervention_unpriced_exception'})
 if 'nonmarket_constrained_price_exclusion'in ks:ks.discard('inertia_strength_above_min_price')
# Independent all-costs-vs-income and regulator deadline rules are retained; formula inputs are not.
define('published_annual_loss_factors_used','适用年度损耗因子按AEMO公布值使用；新增/变更连接点按更新值。')
replace(d1,'grok.I5',['published_annual_loss_factors_used'],'主规则是使用公布的年度损耗数据，区别于AEMO必须4月1日前公布区内因子。')
patch(d1,'gpt.E19',remove=['load_interval_bid_data'],reason='本条只列最多十档及常开/常闭，未列逐时段MW数据。')
patch(d1,'claude.E7',remove=['load_reference_bid_conversion'],reason='参考价换算是同一负荷报价合法区间的输入解释。')
patch(d1,'claude.O5',remove=['loop_net_allocation'],reason='PA−NA只是同一剩余结算分配中的净额定义。')
replace(d1,'seed.O5',['srd_positive_distribution','negative_residue_recovery'],'只有一般正分配/负回收，未述并联环网区域份额算法。')
define('loop_net_trade_nonnegative','并联环网互联线净交易金额不得为负。')
replace(d1,'claude.I24',['loop_net_trade_nonnegative'],'只述非负域，没有正暂定交易额的比例分配式。')
patch(d1,'grok.E14',add=['loop_provisional_trade_allocation','loop_net_trade_positive'],reason='正文并列净交易量、暂定交易额、最终交易额三个输出，不能并成单一净交易量。')
# CPT indexed formula and independent rounding/non-decrease requirements are explicitly recorded.
for u in BASE_GROUPS['C168']['units']:
 replace('',u,['cpt_index_formula','cpt_round_hundred','cpt_nondecreasing'],'指数计算之外另明确整百及跨年不得降低的独立约束；不是仅解释输入符号。')
reviewed(*(f'C{i:03d}' for i in range(176,316)))

# C316–C390.
for u,ks in SIG.items():
 if ks & {'spot_lower_bound','spot_below_floor_reset'}:ks.discard('market_floor_value')
# Minimum up/down obligations are independent directions, not one generic atom.
define('minimum_up_time','启动后须保持在线至少机组适用最小连续运行时间。')
define('minimum_down_time','停机后须保持离线至少机组适用最小停机时间。')
replace(d1,'deepseek.I6',['minimum_up_time','minimum_down_time'],'本条同时写出最小在线和最小离线两个独立时间约束。')
replace(d2,'claude.I6',['minimum_up_time'],'仅最小连续在线时间。')
replace(d2,'claude.I7',['minimum_down_time'],'仅最小连续离线时间。')
replace(d3,'claude.I7',['mss_additional_nonnegative'],'只有附加金额非负，没有直接成本减已收款的算法。')
for u,ks in SIG.items():
 if 'mss_base_compensation'in ks:
  ks.difference_update({'mss_deemed_cost_formula','benchmark_generation_value','benchmark_as_value','benchmark_wdr_value','benchmark_unit_cost','mss_double_energy_assignment'})
 if 'mss_additional_compensation'in ks:
  ks.difference_update({'mss_claimant_supply_eligibility','mss_period_eligibility','mss_direct_fuel','mss_direct_maintenance','mss_direct_manning','mss_other_direct_cost'})
patch(d3,'seed.I6',add=['admin_claim_substantiation'],reason='正文同时约束暂停和行政限价两种请求的核验材料及适用方法。')
define('wdr_event_direct_cost','需求响应服务在暂停或行政限价合格事件的实际直接提供费用，按响应电量及合格单位费用计。')
replace(d3,'seed.O8',['wdr_event_direct_cost'],'专门的需求响应产品及两类事件适用范围，不与一般发电/服务全部直接成本合并。')
patch(d3,'deepseek.O8',add=['mss_direct_maintenance','mss_direct_manning'],reason='计算方法明确另列维护、人员成本，不能仅保留启动/空载/其他三项。')
patch(d2,['claude.E15','gemini.E5'],add=['network_constrained_dispatch'],reason='完整正文同时要求遵守网络强制调度，修复旧索引漏记。')
patch(d1,'grok.I9',add=['negative_residue_recovery','residue_eligible_recipients'],reason='第一分句另述方向互联线正负剩余分配，超出不合格资源排除定价规则。')
# Precisely retain energy versus ancillary bid products.
define('energy_offer_nonnegative','能源调度报价各价格档的申报数量取非负幅值。')
define('as_offer_nonnegative','市场辅助服务报价数量取非负幅值。')
replace(d1,'qwen.I2',['energy_offer_nonnegative'],'Qbid参数明确是能源dispatch bid，AS另有变量。')
replace(d1,'seed.I3',['energy_offer_nonnegative','as_offer_nonnegative'],'公式同时列能量及辅助服务报价非负。')
replace(d2,'claude.I10',['as_offer_nonnegative'],'仅辅助服务报价数量域。')
replace(d2,'claude.I8',['energy_offer_nonnegative'],'仅能源报价数量域。')
replace(d2,'seed.E4',['energy_offer_nonnegative','as_offer_nonnegative'],'同时列两个产品的报价数量域。')
replace(d3,'claude.I5',['energy_offer_nonnegative'],'仅能源报价数量域。')
define('offered_technical_upper','能源报价档数量合计不超过机组注册最大技术能力。')
define('offered_technical_range','能源报价档数量合计位于机组最小和最大技术能力之间。')
replace(d2,'claude.I9',['offered_technical_upper'],'注册物理能力，与可重报的申报可用容量区别。')
replace(d2,'grok.I2',['offered_technical_range'],'完整式同时有技术下界和上界，不能并入仅上界。')
replace(d2,'grok.I1',['offered_technical_upper','as_technical_capability'],'正文约束能源及辅助服务技术能力；非负域为同一范围的记法细节。')
define('generation_operating_range','实际发电出力处于机组适用的最小和最大运行能力之间。')
replace(d1,'deepseek.I4',['generation_operating_range'],'正文及式子同时有最小、最大出力，区别于仅最小出力。')
replace(d1,'kimi.E1',['online_generation_range','self_commit_slow_start'],'完整式有在线最小/最大及离线零，另述慢启动机组自承诺。')
# Normal price/loss definitions within revenue explain its input; special state mechanisms remain.
for u,ks in SIG.items():
 if 'energy_generation_revenue'in ks:
  ks.difference_update({'distribution_effective_loss','transmission_price_loss_map','pricing_network_effect','spot_marginal_load_value','spot_price_dispatch_run'})
 if 'as_market_revenue'in ks:
  ks.difference_update({'as_global_local_marginal_price','as_price_dispatch_run'})
 if ks & {'generation_bid_reference_conversion','load_reference_bid_conversion','sns_connection_price_map','wdr_bid_reference_conversion','transmission_price_loss_map'}:
  ks.discard('distribution_effective_loss')
 if 'transmission_price_loss_map'in ks:ks.discard('dual_irlf_selection')
 if 'wdr_bid_reference_conversion'in ks:ks.discard('wdr_aggregate_bid_loss_one')
reviewed(*(f'C{i:03d}' for i in range(316,391)))

# C391–C504, then cross-set review of same whole rules.
define('information_submission_timetable','信息提交/修订必须满足适用时间表的提交期限。')
patch(d3,'gpt.I6',remove=['participant_notify_information_changes'],add=['information_submission_timetable'],reason='本条要求提交格式及期限；没有另述已报资料发生变化后的主动通知。')
patch(d1,'seed.O3',add=['private_noload_cost','private_startup_cost','private_shutdown_cost'],reason='完整公式另列空载、启动、停机三项独立费用，不能与仅变动成本合并。')
patch(d2,'seed.O5',add=['private_noload_cost'],reason='式子除变动生产成本外另含随在线状态发生的固定费用。')
patch(d1,'deepseek.E19',add=['slow_start_sync_notice'],reason='正文明确另要求自启停决定按规定时间通知AEMO。')
patch(d1,'claude.I18',add=['self_commit_slow_start'],reason='正文同时明确慢启动机组须先自承诺才能进入调度。')
patch(d1,'gpt.I18',remove=['slow_start_sync_notice'],reason='已通知的同步时间是同一启动调度资格的参数条件，并未另述通知行为。')
for u in BASE_GROUPS['C437']['units']:
 replace('',u,['sns_net_revenue'],'两端流量损耗及增量价格不变是假设/输入详略，同一网络服务净收入计算。')
patch(d3,'seed.I5',add=['as_price_dispatch_run'],reason='正文及式子同时定义正常能量和辅助服务价格，原候选只保留能量价格。')
# Price bound and reset-to-bound formulations are the same applicable cap/floor rule.
for u,ks in SIG.items():
 if 'spot_above_cap_reset'in ks:ks.remove('spot_above_cap_reset');ks.add('spot_upper_bound')
 if 'spot_below_floor_reset'in ks:ks.remove('spot_below_floor_reset');ks.add('spot_lower_bound')
patch(d3,'claude.E26',remove=['suspension_declaration'],reason='这里AEMO声明是暂停条件的执行方式，未另表达无延迟公布声明。')
patch(d3,'gpt.E36',remove=['suspension_not_ordinary_intervention'],reason='列举普通干预/价格触限不足以暂停，是同一三项合法理由的反面解释。')
define('suspension_start_interval','市场暂停从AEMO宣布所在交易时段的起点生效。')
define('suspension_end_declaration','市场暂停持续到AEMO宣布、通知参加者恢复市场及恢复时间。')
replace(d3,'claude.I28',['suspension_start_interval'],'只定义暂停起点。')
replace(d3,'gpt.E38',['suspension_start_interval','suspension_end_declaration'],'同时定义暂停起点和恢复终点两个边界。')
LABELS['suspension_impracticable_price_schedule']='暂停且无法正常集中调度时，能量现货价格采用适用暂停价表。'
define('suspension_as_price_schedule','暂停且无法正常集中调度时，市场辅助服务价格采用适用暂停价表。')
for u in ['ner_part3::gpt.E39.v3','ner_part3::grok.E5.v3','ner_part3::seed.E8.v3','ner_part3::gpt.I7.v3','ner_part3::gpt.I8.v3','ner_part2::grok.O5.v3']:
 patch('',u,add=['suspension_as_price_schedule'],reason='明确包括能量及辅助服务两个价格产品。')
patch(d3,'seed.O2',remove=['suspension_impracticable_price_schedule'],add=['suspension_as_price_schedule'],reason='本条只有辅助服务收入，暂停价表仅就该服务价格。')
define('suspension_methodology_publication','AEMO须制定并公布市场暂停定价方法。')
patch(d3,'gpt.E41',add=['suspension_methodology_publication'],reason='除价表提前14天公布外，正文还要求制定并公布方法文件，两个独立发布对象。')
define('wdr_bid_dispatch_threshold','WDR报价为达到/超过报价时按该档增量减少用电或增加出口的阈值。')
replace(d1,'claude.O6',['wdr_energy_revenue','wdr_bid_reference_conversion'],'完整正文区分实际成员损耗结算收入与聚合报价LF=1的参考价转换，两个不同输出。')
replace(d1,'gpt.O3',['wdr_energy_revenue','wdr_bid_reference_conversion','wdr_bid_dispatch_threshold'],'另显式解释WDR报价触发减用电/增出口，区别于单纯收入和报价转换。')
patch(d3,'seed.O3',add=['admin_energy_lower_price','admin_energy_upper_price','suspension_impracticable_price_schedule'],reason='WDR收入方法明确另列行政限价及暂停价表。')
for u,ks in SIG.items():
 if 'wdr_bid_price_range'in ks:ks.discard('wdr_bid_reference_conversion')
# Full objective is the same original 3.8.1(b) method despite enumerating its prerequisites at different lengths.
define('central_dispatch_welfare_method','3.8.1(b)集中调度以负荷报价价值减发电、WDR、网络和辅助服务报价成本，遵守该条适用约束，最大化现货交易价值。')
replace(d1,['gpt.E1','claude.E38'],['central_dispatch_welfare_method'],'两者均完整列出消费价值减四类成本，并明确受3.8.1(b)全部适用限制；列举限制详略不新增目标规则。')
define('dispatch_loss_adjustments','集中调度考虑区内及区间电力损耗。')
define('dispatch_commitment_conditions','集中调度须考虑资源承诺运行状态。')
define('dispatch_current_output_conditions','集中调度须考虑当前调度/出力水平。')
patch(d1,'gpt.O13',add=['dispatch_loss_adjustments','dispatch_commitment_conditions','dispatch_current_output_conditions','negative_residue_dispatch_management'],reason='完整方法明确还含损耗、承诺、当前出力及负剩余管理。')
patch(d1,'grok.E10',remove=['dispatch_security','dispatch_nonscheduled_demand'],add=['dispatch_loss_adjustments'],reason='正文明确损耗；未独立列非计划负荷需求或第4章安全标准。')
patch(d1,'gpt.I16',remove=['nonconforming_semi_exclusion'],reason='只述既已判为不合格资源的定价排除，未表达半调度超目标量的独立判定条件。')
reviewed(*(f'C{i:03d}' for i in range(391,505)))

# Final cross-candidate consistency pass.
patch(d2,'grok.O1',add=['wdr_energy_revenue'],reason='计算方法明确除了发电/双向机组，还包含WDR结算收入；保留额外产品范围。')
for u,ks in SIG.items():
 if 'available_bd_generation'in ks:ks.remove('available_bd_generation');ks.add('available_generation')
 if 'available_bd_consumption'in ks:ks.remove('available_bd_consumption');ks.add('available_load')
# Resource subtype names alone do not create a second generation/consumption product.
LABELS['available_generation']='发电方向实际出力不超过适用申报可用容量（包括计划/双向发电）。'
LABELS['available_load']='用电方向实际用电不超过适用申报可用容量（包括计划负荷/双向用电）。'
patch(d1,'grok.I2',add=['physical_delivery_capability'],reason='完整正文还要求报价数量具备实际物理交付能力，不能只保留低于最小爬坡的安全例外。')
patch(d3,'kimi.I12',remove=['admin_direct_cost_claim'],reason='只规定直接成本-only类别排除机会成本，未另要求直接成本按指南核定的证明程序。')
define('submitted_ramp_whole','申报爬坡率按规定的整数MW单位表示。')
patch(d1,'grok.E4',add=['submitted_ramp_whole'],reason='正文同时给出数量整数格式、爬坡整数格式及爬坡范围。')
patch(d1,'kimi.E8',add=['actual_ramp_up','actual_ramp_down'],reason='除自调度加分档及档上界外，正文还要求调度符合已报爬坡率。')

STATUS='complete'
def export():
 buckets=defaultdict(list)
 for u,ks in SIG.items():
  assert ks,u
  buckets[tuple(sorted(ks))].append(u)
 groups=[]
 for i,(ks,us)in enumerate(sorted(buckets.items()),1):
  unknown=[k for k in ks if k not in LABELS];assert not unknown,unknown
  notes=list(dict.fromkeys(n for u in us for n in NOTES[u]))
  groups.append({'id':f'ner:record_{i:03d}',
    'summary':'；'.join(LABELS[k]for k in ks),
    'units':sorted(us),'reason':'各记录实际表达同一组具体原文规则；符号、文字或等价式差异不另计。'+(' 修订：'+'；'.join(notes)if notes else ''),
    'scope_keys':list(ks)})
 result={'market':'ner','status':STATUS,'reference_round':3,'groups':groups,
  'review_notes':['整条解析为计数单位，不拆为新行。原子映射仅用于检索；依据完整description、calculation_method和数学表达式审阅规则范围。','A、B、A+B分别保留，不按部分重合传递合并；不按90%调整分组。','仅使用原始第三轮人工check_label=yes；不同写法且同一完整原文规则范围合并。',
   '同一主计算方法中输入参数、损耗因子、等价式、参数单位/默认值、必要例外说明的详略不新增整条组；独立产品、方向、提交/收费/利息机制及另列控制义务仍形成不同整条范围。',
   '跨册合并例：ner_part1::claude.O2.v3、ner_part2::kimi.O2.v3、ner_part3::deepseek.O2.v3均为正常市场辅助服务价乘启用量收入；特殊行政/暂停定价记录另组。',
   '跨册合并例：ner_part1::claude.E30.v3、ner_part2::gpt.E11.v3均为连接点价格=区域参考价格×适用损耗因子，符合3.6.2(c)/3.9.1的同一价格换算。',
   '同一公式参数详略例：ner_part3::gpt.E45.v3、claude.E13.v3均为BVG=1.15×BC_av；后者展开BC和缺项输入，仍为同一BVG主计算方法。',
   'A、B、A+B保留例：ner_part2::claude.I3.v3仅上爬坡，claude.I4.v3仅下爬坡，kimi.I2.v3同时两向；三者为不同整条组。',
   '误并修复例：ner_part1::seed.O3.v3包含变动、空载、启动、停机四费用项；不能与ner_part2::qwen.O4.v3仅变动发电成本合并。',
   '误并修复例：ner_part3::seed.O2.v3还含行政AS上限和暂停AS价表，区别于普通AS收入。',
   '审查为助手基于原生成文本、原人工核验定位和本地NER规则所作的整条语义去重，不改写原始人工yes/no，也不宣称为额外独立人工标注。'],
  'pending':[],'review_progress':{'base_groups_total':len(BASE_GROUPS),'base_groups_reviewed':len(REVIEWED),'third_round_units':len(UNITS)}}
 if STATUS=='complete':assert len(REVIEWED)==len(BASE_GROUPS)
 (B/'ner_intact_review.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':export()
