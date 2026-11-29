"""Explicit PJM source-rule atomization under Kov's eight-model union metric.

All mappings below are reviewed source correspondences, not similarity scores or
closures of earlier GPT-reference alignments. Original human labels are retained.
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
import re
Path = _workspace.WorkspacePath
from collections import defaultdict
P=_workspace.WorkspacePath(_workspace.resolve_path('code/rule_parsing/results/coverage/current'))
S=json.loads((P/'source_instances.json').read_text())
G=json.loads((P/'source_groups.json').read_text())
D=json.loads((P/'records.json').read_text())
A={}
reviewed=[]
notes=[
 '分母由八模型第三轮原始人工yes输出实际表达的独立原文规则构成；先拆复合输出，再按同一具体原文规定去重。',
 '保留原人工正确性判定；原子拆分与来源对应为助手审查，不冒称新增人工语义标注。',
 '每条原子规则按模型、轮次二元计数；同一输出可提供多条独立规则证据，复合输出不构成规则间的等价关系。',
 '只在输出实际表达相应义务、定义或机制时计证据；参数栏仅解释已解析符号，不独立创造规则。',
]
doc=''
def select(d):
 global doc
 doc=d

def define(key,statement,clause='',document=None):
 aid='pjm:'+key
 anchor={'document':document or doc,'clause':clause or 'See evidence source check_reason'}
 if aid not in A:A[aid]={'id':aid,'statement':statement,'anchors':[],'evidence':[]}
 if anchor not in A[aid]['anchors']:A[aid]['anchors'].append(anchor)
 return key

def catalog(data):
 for line in data.strip().splitlines():
  key,clause,statement=line.split('|',2);define(key.strip(),statement.strip(),clause.strip())

def bind(units,keys,reason='Reviewed generated rule expresses this specific source provision.'):
 if isinstance(units,str):units=units.split()
 if isinstance(keys,str):keys=keys.split()
 for u in units:
  if '::' not in u:u=doc+'::'+u
  assert u in S['units'],u
  rounds=sorted({i['round'] for i in S['units'][u]['instances']})
  for key in keys:
   aid='pjm:'+key
   assert aid in A,(u,key)
   A[aid]['evidence'].append({'unit':u,'rounds':rounds,'reason':reason})

def group(n,keys,exclude=()):
 x=G[doc+f'::S{n:03d}']
 units=[u for u in x['units'] if u.split('::')[1] not in exclude]
 bind(units,keys,'Reviewed members of candidate group; specific source evidence: '+x['reason'])

def groups(table):
 for line in table.strip().splitlines():
  n,keys=line.split(':',1);group(int(n),keys.strip())

def pick(n,keys,pattern):
 x=G[doc+f'::S{n:03d}'];us=[]
 for u in x['units']:
  txt=json.dumps(S['units'][u]['generated'],ensure_ascii=False)
  if re.search(pattern,txt,re.I):us.append(u)
 assert us,(doc,n,keys,pattern)
 bind(us,keys,'Reviewed branch expressed in generated fields; '+x['reason'])

def refs(table):
 for line in table.strip().splitlines():
  ns,keys=line.split(':',1)
  for n in ns.split(','):
   r=S['references'][doc+f'::R{int(n):03d}']
   u=r.get('unit') if isinstance(r,dict) else r
   if not u:
    rr=next(x for x in D[doc]['references'] if x['id']==f'R{int(n):03d}');u=rr['unit']
   bind(u,keys.strip(),'GPT第三轮记录按实际表达拆分；same original source provision.')

def checkpoint(status='in_progress'):
 # Multiple explicit annotations for one unit/atom collapse to one evidence row.
 for a in A.values():
  seen={}
  for e in a['evidence']:
   if e['unit'] not in seen:seen[e['unit']]=e
   else:seen[e['unit']]['rounds']=sorted(set(seen[e['unit']]['rounds'])|set(e['rounds']))
  a['evidence']=list(seen.values())
 assigned={e['unit'] for a in A.values() for e in a['evidence']}
 pending=[{'unit':u,'reason':'Source-rule atomization not yet completed for this content version.'} for u,x in S['units'].items() if x['market']=='pjm' and u not in assigned]
 out={'market':'pjm','status':status,'reviewed_documents':reviewed,'atoms':list(A.values()),'review_notes':notes,'pending':pending}
 (P/'pjm_union_review.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 print('PJM',status,'atoms',len(A),'units',len(assigned),'pending',len(pending))

checkpoint()

# Manual 11 part 1: energy pricing and Regulation.
select('pjm_m11_clean_part1')
catalog('''
da_energy|2.1.4|日前能量按该节点小时LMP与调度计划电量结算。
rt_deviation|2.1.5|实时能量按同期节点LMP与实际量相对日前计划的偏差结算。
lmp_components|2.1.4;2.1.5|节点LMP由系统能量、阻塞和边际损耗分量组成。
reg_cap_revenue|3.10|调频容量信用为容量清算价与绩效调整后的获授容量之积。
reg_mile_revenue|3.10|调频里程信用按里程清算价、实际相对历史里程比、获授容量及绩效计算。
reg_loc|3.6.1;3.10|合资格调频LOC补偿能量曲线和节点价格之间因调频而损失的净能量收益。
reg_loc_shoulder|3.7.4|调频前后各两个五分钟肩部区间按设定点偏离跟踪出力与价差计算LOC。
bor_credit|2.14|为可靠性或约束逆经济调度的合资格资源可取得平衡运行备用信用。
bor_allocation|2.14|BOR成本按调度原因分配给日前偏差或实时负荷加外送，并按适用区域分配。
energy_variable_cost|2.7|实际发电的能量变动费用由增量生产成本曲线按实际量累计。
startup_event_cost|2.7.1|启动费用按真实启动事件计一次。
noload_online_cost|2.7.1|空载费用按机组在线运行时长累计。
fs_start_amort|2.7.1|快速启动定价启动费按适用最大出力与最短运行时间摊销，至少五分钟，仅在适用最短运行窗口计入。
fs_noload_amort|2.7.1|定价空载费除适用最大出力，计入全部池调度区间。
fs_composite|2.7.1|合格快速启动复合能量报价包含增量报价、适用启动摊销与空载摊销。
elr_fs_substitute|2.7.1|经济负荷响应定价以停机费和最短停机时间替代启动费与最短运行时间。
reg_cap_cost|3.2.4.1|调频容量成本按获授调频容量与适用单位成本计算。
reg_mile_cost|3.2.4.1|调频里程成本按调节运动量及适用里程单位成本计算。
reg_merit_loc|3.7.2|调频排序价包含最终调频报价与估计LOC。
reg_bilateral|3.9.1|调频物理双边转移由买方报告、卖方确认，截止开始日次日13:30。
reg_bilateral_revision|3.9.1|已报调频双边交易修改须先删除再重新报告。
reg_bilateral_nonnegative|3.9.1|调频双边转移MW非负。
member|2.1|能源市场卖方须具PJM成员及获批市场卖方资格。
reg_boundary|3.2.1|调频资源须位于PJM电气边界内。
dispatch_pricing_network|2.1.4|调度和定价使用相同的物理输电限制并进行最小成本优化。
pricing_no_new_commit|2.1.5|定价运行不得承诺调度运行未承诺的资源。
fs_integer_relax|2.7|仅已获调度承诺的合格快速启动资源可在定价运行采用整数松弛。
fs_gen_timing|2.7|快速启动发电资源通知加启动及最短运行时间均不超过一小时。
fs_elr_timing|2.7|快速启动经济负荷响应通知及最短停机时间均不超过一小时。
fs_excl_self|2.7|当期自安排能量的资源不具快速启动定价资格。
fs_excl_pumped|2.7|日前水电优化工具安排的抽蓄资源不具快速启动定价资格。
fs_excl_pseudotie|2.7|未将全部出力提供PJM的伪联络资源不具快速启动定价资格。
fs_excl_dynamic|2.7|动态计划资源不具快速启动定价资格。
power_balance|2.1.5|系统发电与输入须平衡负荷、外送及损耗。
transmission|2.1.5|净注入产生的物理输电潮流须满足线路限制。
inflex_ancillary|2.1.5|实时优化保留既有不可变辅助服务指派。
reserve_requirements|2.1.5|实时协同优化须满足同步、一次和三十分钟备用需求。
atm_clip|2.1.5|ATM由状态估计和爬坡可达带裁剪上一批准调度指令得到。
atm_fallback|2.1.5|无上一调度指令时ATM取状态估计MW。
follow_dispatch|2.1.5|资源跟踪PJM批准的五分钟实时调度指令。
reserve_dispatch_case|2.1.5|备用指派采用最新批准的实时调度方案。
lpc_case|2.1.5|LPC采用最新批准的实时调度方案及规定失效回退输入。
lpc_coopt|2.1.5|LPC共同优化能量和适用辅助服务价格。
energy_price_cap|2.7.1|用于LMP定价的能量及复合报价以2000美元/MWh为上限。
fs_cap_adjust|2.7.1|复合报价超过定价上限时先调整启动摊销、再调整空载摊销。
elr_cap_adjust|2.7.1|经济负荷响应超过复合报价上限时调整适用停机摊销。
verified_overcap_dispatch|2.7.1|已核验大于2000的成本报价仍可用于经济调度，但定价受上限约束。
fs_verify_1000|2.7.1|1000至2000范围内未通过合理性核验的复合报价按已核实分项并保留规定下界重算。
fs_verify_2000|2.7.1|超过2000的快速启动报价须核验分项并按适用上限用于定价。
emergency_loaded_price|2.8|最大应急出力只有被运行人员实际加载时才可参与边际定价。
emergency_purchase_cap|2.8|边际应急购电取报价与适用能量上限孰低定价。
vr_sr_price|2.8|降压或人工切负荷地区同步备用价按三层罚因子之和并受两倍罚因子限制。
vr_nsr_price|2.8|降压或人工切负荷地区非同步备用价按一次与三十分钟罚因子之和并受1.5倍限制。
vr_sec_price|2.8|降压或人工切负荷地区二级备用价取三十分钟备用罚因子。
shortage_lmp|2.9|备用不足时适用备用罚因子进入能量LMP。
shortage_end|2.9|仅在备用需求满足且无降压或人工切负荷时结束短缺定价。
shortage_energy_cap|2.9.1|备用短缺能量分量上限为2000加1700美元/MWh。
shortage_nodal_cap|2.9.1|短缺节点LMP还包含正负阻塞及边际损耗分量。
ms_da_zero|2.13|停市导致日前未在规定时点出清时日前价格为零，按实时结算。
ms_rt_short|2.13|实时停市不超过六小时使用相邻前后小时实时价均值。
ms_rt_medium|2.13|实时停市六至二十四小时有对应日前价时用它，否则用相邻实时均价。
ms_rt_long|2.13|实时停市超过二十四小时以重构聚合供给曲线定价。
reg_min_cap|3.2.1|参与调频须具备至少0.1MW可供调频能力。
reg_governor|3.2.1|调频发电资源须具有适用AGC调速装置。
reg_agc|3.2.1|调频资源须能接收并响应AGC控制信号。
reg_telemetry|3.2.1|调频资源须向PJM遥测实际MW。
reg_initial_tests|3.2.2|新调频资源须通过规定的初始资格测试。
reg_perf40|3.2.2;3.7.3|历史调频绩效低于40%时取消资格。
reg_daily_deadline|3.2.3|调频日报价须于运行日前14:15提交。
reg_hour_deadline|3.2.3|调频小时报价MW与限值更新截止于小时开始前35分钟。
reg_half_deadline|3.2.3|调频半小时可用状态更新截止于该区间开始前35分钟。
reg_withdraw|3.2.3|调频退出须按适用截止时间将MW置零并标不可用。
reg_offer_nonnegative|3.2.4|调频报价价格与MW不得为负。
reg_priority|3.2.7|两项服务均经济或不能同时满足时调频优先于备用。
reg_reserve_exclusive|3.2.7|调频与实时备用不可在同一适用指派区间同时承诺。
reg_cost_validation|3.2.4.1|调频成本报价按支持参数验证，包含至多12美元/MWh适用加成。
reg_cost_required|3.2.4.1|调频ASO入选须具有有效已验证的成本报价。
reg_cap_cost_nonnull|3.2.4.1|可参与调频清算的能力成本字段须非空。
reg_cost_no_params|3.2.4.1|缺少支持参数时按零成本默认并以12美元/MWh封顶。
reg_price_cap100|3.2.4.2|价格型调频报价至多100美元/MWh。
reg_tps_pass|3.2.4.3|通过TPS时有价格型报价则采用它，否则用已验证成本报价。
reg_tps_fail|3.2.4.3|未通过TPS时采用可用价格型与成本型报价的较低者。
reg_missing_price_zero|3.2.4|已标可用但缺失的调频报价字段赋零。
reg_limit_intersection|3.2.6|调频运行采用调频与经济边界的最严格交集。
reg_hydro_econ_limits|3.2.6|水电调频使用经济上下限，不另报调频限值。
reg_fixedgen_excluded|3.2.6|非水电可调度资源选固定发电标志时不具调频资格。
reg_elr25|3.2.7|经济负荷响应提供的调频合计不得超过调频需求25%。
reg_elr_emergency|3.2.7|经济负荷响应进入应急负荷管理时取消调频指派。
reg_aso_merit|3.7.2|ASO按升序调频排序价满足需求并最小化总成本。
reg_effective_mw|3.7.2|调频有效MW为获配能力乘适用历史绩效。
reg_demand|3.7.2|入选资源有效调频MW之和须满足调频需求。
reg_tie_perf|3.7.2|调频排序同价时优先历史绩效较高资源。
reg_cert_limit|3.2.2|调频申报或清算能力不得超过测试认证能力。
reg_min_offer|3.2.3|指定最小调频报价不得超过报价MW，入选为零或至少该最小量。
reg_self_merit0|3.7.2|自安排调频的排序价为零。
reg_self_qualified|3.7.2|自安排调频仍须满足资格和性能条件。
reg_offline_timing|3.7.2|专为调频启动的离线机组最短运行不超过30分钟、启动加通知不超过10分钟。
reg_offline_recovery|3.7.2|专为调频从离线启动的资源可回收适用启动、空载、能量及LOC成本。
reg_online_service|3.7.2|实际提供调频服务时机组须已在线且可用。
reg_aso_timing|3.7.2|ASO在区间开始前约30分钟清算并通常提前10分钟公布。
reg_rmcp|3.7.6|最高入选调频排序价确定RMCP。
reg_rmmcp|3.7.6|RMMCP由调频资源最高调整后里程报价确定。
reg_rmccp|3.7.6|调频容量清算价为RMCP减里程清算价。
ms_reg_short|3.7.6|停市不超过24小时且仍指派调频时用前后调频价均值。
ms_reg_long|3.7.6|停市超过24小时且仍指派调频时用最高在线调频清算成本。
ms_reg_perf|3.7.6|停市缺少实绩时采用历史调频绩效。
ms_reg_none|3.7.6|停市未指派调频时调频价为零且不付LOC。
reg_tps150|3.4|TPS及相关清算供给排除高于参考成本型RMCP150%的供给。
reg_tps_rsi|3.4|TPS按供应商扣除被测及两大供应商有效供给，以RSI不超过1判定联合关键。
reg_loc_self_zero|3.6.1|自安排调频资源的LOC为零。
reg_loc_elr_zero|3.6.1|经济负荷响应调频LOC为零。
reg_loc_nonenergy_zero|3.6.1|非能量调频专用资源LOC为零。
reg_loc_nocurve_zero|3.6.1|未提交能量报价曲线的调频资源LOC为零。
reg_loc_online_schedule|3.6.1|在线调频LOC采用最终能量计划，且须有记录的能量计划。
reg_loc_offline_schedule|3.6.1|离线调频LOC采用可用完整能量计划中的最低成本计划。
reg_trld|3.6.1|TRLD按指定信号与爬坡跟踪过程更新并按规定重置。
reg_hydro_spill|3.6.1|非储能水电溢流状态的LOC能量派遣价格取零。
reg_hydro_da_loc|3.6.1|日前计划内非储能水电LOC按实时价相对日前平均价的正差计算。
reg_hydro_out_loc|3.6.1|日前计划外非储能水电LOC按日前平均价相对实时价的正差计算。
bor_exclusion|2.14|市场报价大于1000且高于最低适用成本报价时不具BOR信用资格。
bor_daily_cap|2.14|指定约束或可靠性池调度资源整日报价受卖方预选的三种规定上限之一限制。
da_max_emergency|2.8|日前最大出力应急按增加在线、调用离线、切价格敏感需求、比例削负荷顺序处理并按步骤定价。
da_min_emergency|2.8|日前最小出力应急先降至应急最小，再必要时比例降到其下并按阶段定价。
reg_perf25_forfeit|3.10|五分钟实际调频绩效低于25%时该段调频信用与LOC均丧失。
energy_nonnegative|2.1|单向发电或供应数量非负。
reg_quantity_nonnegative|3.2.4|调频获授能力和里程数量非负。
reserve_quantity_nonnegative|4.2|备用报价与指派数量非负。
reserve_offer_nonnegative|4.2|适用备用报价不得为负。
energy_econ_bounds|2.1.5|在线能量出力满足经济/适用应急上下限，离线出力为零。
resource_offer_physical|2.1.5|所报能量及辅助服务参数须反映资源实际技术能力。
shared_capacity|2.1.5|同一资源能量、调频及实际独立备用共享可用出力容量。
ramp|2.1.5|相邻能量出力变化满足适用上、下爬坡率与时间间隔。
commit_transition|2.1.5|真实启动、停机事件与相邻在线状态转换一致。
commit_binary|2.1.5|物理启停与在线决策为二元状态。
min_up|2.1.5|启动后须连续在线达到最短运行时间。
min_down|2.1.5|停机后须连续离线达到最短停机时间。
energy_segment_bounds|2.1|每能量报价段获配量非负且不超过该段可用宽度。
energy_segment_sum|2.1|总申报或入选能量量等于相应分段量之和。
energy_monotone|2.1|能量增量报价随输出段非递减。
reg_score_range|3.7|归一化调频绩效分按0至1范围表示。
reg_symmetric_headroom|3.2.6|调频中点两侧均须有足够余量提供全部所获调频MW。
capacity_da_mustoffer|2.1.4|RPM/FRR容量资源每日提交日前报价计划，包括自安排和停运日。
reg_update_override|3.2.3|有效日内调频更新覆盖当日默认值但不自动延续次日。
market_offer_mitigation|2.14;3.4|已触发适用市场力或信用筛查时报价按相应成本限制或资格规则处理。
dead_bus_lmp|2.1.5|失电节点按最小阻抗路径使用相邻带电节点LMP。
reg_availability|3.2.3|只有已标可用且符合资格的资源可获得调频指派。
''')
groups('''1:da_energy
2:rt_deviation
3:reg_cap_revenue
4:reg_mile_revenue
5:reg_loc
6:bor_credit bor_allocation
7:fs_noload_amort
8:fs_start_amort startup_event_cost
10:energy_price_cap
11:fs_verify_1000
12:atm_clip
13:energy_econ_bounds
14:reg_cert_limit
15:reg_offer_nonnegative
16:reg_price_cap100
17:reg_priority
18:reg_min_cap
19:reg_perf40 reg_perf25_forfeit
20:reg_min_offer
22:reg_offline_timing reg_online_service
23:reg_elr25
24:reg_bilateral
26:reg_tps_fail
27:bor_exclusion
28:bor_daily_cap
29:reg_tps150 reg_tps_rsi
30:shortage_lmp shortage_energy_cap shortage_nodal_cap
31:vr_sr_price vr_nsr_price vr_sec_price
32:fs_start_amort
34:reg_effective_mw reg_demand
35:reg_perf40
36:reg_fixedgen_excluded
37:fs_excl_self fs_excl_pumped fs_excl_pseudotie fs_excl_dynamic
38:fs_gen_timing
39:reg_mile_revenue
40:reg_loc_shoulder
41:energy_nonnegative
43:commit_transition
47:energy_monotone
48:reg_score_range
49:reg_symmetric_headroom
50:member reg_boundary
51:capacity_da_mustoffer
52:reg_update_override
54:ms_da_zero ms_rt_short ms_rt_medium ms_rt_long
55:reg_self_merit0
56:reg_missing_price_zero
57:reg_cap_revenue
58:da_energy rt_deviation
59:energy_variable_cost startup_event_cost noload_online_cost
60:bor_credit bor_allocation
61:energy_variable_cost
62:fs_start_amort fs_noload_amort elr_fs_substitute
63:member
64:reg_cost_validation
65:reg_limit_intersection reg_hydro_econ_limits
66:fs_integer_relax pricing_no_new_commit
67:emergency_loaded_price emergency_purchase_cap
68:dead_bus_lmp
69:da_max_emergency
70:da_min_emergency
71:energy_nonnegative reg_quantity_nonnegative reserve_quantity_nonnegative resource_offer_physical
72:reg_limit_intersection
73:market_offer_mitigation
74:shared_capacity
75:ms_da_zero ms_rt_short ms_rt_medium ms_rt_long ms_reg_short ms_reg_long ms_reg_none
76:reg_offline_recovery
77:energy_variable_cost startup_event_cost noload_online_cost
78:fs_excl_self fs_excl_pumped fs_excl_pseudotie fs_excl_dynamic
79:reg_perf40 reg_perf25_forfeit
80:transmission
81:fs_composite
82:fs_gen_timing fs_elr_timing fs_excl_self fs_excl_pumped fs_excl_pseudotie fs_excl_dynamic fs_integer_relax
83:reg_perf40 reg_perf25_forfeit
84:energy_price_cap reg_price_cap100 fs_verify_1000 fs_verify_2000
85:power_balance
86:reg_demand reg_effective_mw reserve_requirements
87:reg_online_service
88:startup_event_cost
89:noload_online_cost
90:fs_gen_timing fs_elr_timing
91:atm_clip
92:reg_daily_deadline
93:reg_perf25_forfeit
94:min_up min_down''')
# Heterogeneous candidate groups are explicitly split by actual output scope.
group(21,'reg_limit_intersection',exclude=('kimi.E9.v3',));bind('kimi.E9.v3','reg_hydro_econ_limits')
group(26,'reg_tps_fail',exclude=('claude.I31.v3',))
# Remove the pass-only member from the preliminary group assignment.
A['pjm:reg_tps_fail']['evidence']=[e for e in A['pjm:reg_tps_fail']['evidence'] if e['unit']!=doc+'::claude.I31.v3']
bind('claude.I31.v3 grok.E10.v3 grok.E10.v1','reg_tps_pass')
bind('grok.E10.v3 grok.E10.v1','reg_self_merit0')
A['pjm:fs_gen_timing']['evidence']=[e for e in A['pjm:fs_gen_timing']['evidence'] if e['unit']!=doc+'::claude.E33.v3']
bind('claude.E33.v3 grok.E4.v3 qwen.E1.v3','fs_elr_timing')
bind('grok.E4.v3','fs_excl_self fs_excl_pumped fs_excl_pseudotie fs_excl_dynamic fs_integer_relax')
pick(9,'reg_cap_cost',r'capability|service \(capability')
pick(9,'reg_mile_cost',r'mileage')
pick(25,'reg_daily_deadline',r'14:15')
pick(25,'reg_hour_deadline',r'hourly|hourly updates')
pick(25,'reg_half_deadline',r'half.hour')
bind('claude.E34.v3','da_energy')
bind('claude.O1.v3 grok.O1.v3 claude.O2.v3 grok.O2.v3','lmp_components')
bind('claude.O5.v3 grok.O8.v3','reg_loc_shoulder')
bind('grok.O8.v3','reg_loc_elr_zero reg_loc_nonenergy_zero reg_loc_nocurve_zero reg_merit_loc')
bind('claude.O6.v3 deepseek.O9.v3 seed.O5.v3','bor_exclusion')
bind('claude.E3.v3','atm_fallback ramp')
bind('grok.E2.v3','reg_offer_nonnegative')
bind('gemini.I1.v3','reg_quantity_nonnegative')
bind('grok.E6.v3 qwen.E3.v3 seed.E7.v3','reg_agc reg_telemetry reg_initial_tests reg_perf40')
bind('grok.E6.v3 qwen.E3.v3','reg_governor')
bind('seed.E7.v3','reg_boundary')
bind('grok.I6.v3','reg_fixedgen_excluded reg_loc_elr_zero reg_self_merit0')
bind('claude.I29.v3','reg_bilateral_nonnegative')
bind('grok.E18.v3','reg_bilateral_revision')
bind('claude.E26.v3','reg_rmmcp reg_rmccp');bind('claude.E27.v3','reg_rmcp')
bind('claude.I4.v3 seed.I7.v3','reserve_quantity_nonnegative');bind('seed.I7.v3','reserve_offer_nonnegative')
# Reserve revenues by product are declared in the next document.
bind('kimi.I9.v3','commit_binary')
A['pjm:commit_transition']['evidence']=[e for e in A['pjm:commit_transition']['evidence'] if e['unit']!=doc+'::kimi.I9.v3']
pick(44,'min_up',r'Run|up');pick(44,'min_down',r'Down')
bind('grok.I4.v3','reg_offline_timing')
group(45,'ramp')
bind('claude.I13.v3','energy_segment_bounds');bind('claude.I14.v3 kimi.I6.v3','energy_segment_sum');bind('seed.I10.v3','resource_offer_physical')
bind('grok.I5.v3','fs_composite fs_start_amort fs_noload_amort energy_price_cap')
bind('claude.I25.v3','reg_loc_self_zero reg_loc_elr_zero reg_loc_nonenergy_zero reg_loc_nocurve_zero');bind('kimi.E20.v3','reg_loc_self_zero')
bind('grok.E5.v3','reg_cost_no_params')
bind('qwen.E9.v3','reserve_requirements inflex_ancillary');bind('grok.I9.v3','reg_priority')
bind('seed.O10.v3','fs_start_amort fs_noload_amort');bind('kimi.O6.v3 kimi.O6.v1','fs_start_amort');bind('kimi.O7.v3 kimi.O7.v1','fs_noload_amort')
bind('deepseek.I1.v3','reg_quantity_nonnegative')
refs('''1:da_energy
2,3:rt_deviation
4:reg_cap_revenue
5:reg_mile_revenue
7:reg_loc reg_loc_shoulder
8,123:bor_credit
9:reg_bilateral
10:energy_variable_cost
11:startup_event_cost fs_start_amort
12:noload_online_cost fs_noload_amort
13:elr_fs_substitute
14:reg_cap_cost
15:reg_mile_cost
16,74:reg_merit_loc
17:member
18:dispatch_pricing_network
19:pricing_no_new_commit
20:fs_integer_relax
21:fs_gen_timing fs_elr_timing fs_excl_self fs_excl_pumped fs_excl_pseudotie fs_excl_dynamic
22:power_balance
23,110:transmission
24:inflex_ancillary
25:reserve_requirements
26:atm_clip atm_fallback
27:follow_dispatch
28:reserve_dispatch_case
29:lpc_case
30:lpc_coopt
31:lmp_components
32:fs_composite
33,34:fs_start_amort
35:elr_fs_substitute
36:fs_noload_amort
37:energy_price_cap
38:fs_cap_adjust
39:elr_cap_adjust
40:verified_overcap_dispatch
41,117:fs_verify_1000
42:fs_verify_2000
43:emergency_loaded_price
44:vr_sr_price vr_nsr_price vr_sec_price
45:shortage_lmp
46:shortage_end
47:shortage_energy_cap
48:shortage_nodal_cap
49:ms_da_zero
50:ms_rt_short
51:ms_rt_medium
52:ms_rt_long
53:reg_boundary reg_min_cap reg_governor reg_agc reg_telemetry reg_initial_tests reg_perf40
54:reg_perf40
55:reg_daily_deadline
56:reg_hour_deadline
57:reg_half_deadline
58:reg_withdraw
59:reg_offer_nonnegative
60:reg_priority shared_capacity
61:reg_cost_validation
62:reg_cost_required
63:reg_cap_cost_nonnull
64:reg_cost_no_params
65:reg_price_cap100
66:reg_tps_pass
67,118:reg_tps_fail
68:reg_missing_price_zero
69:reg_limit_intersection reg_hydro_econ_limits
70:reg_fixedgen_excluded
71,121:reg_elr25
72:reg_elr_emergency
73:reg_aso_merit
75:reg_priority
76:reg_demand
77:reg_tie_perf
78:reg_cert_limit
79:reg_min_offer
80:reg_self_merit0
81,114:reg_self_qualified
82,116:reg_offline_timing
83:reg_offline_recovery
84:reg_aso_timing
85:reg_rmcp
86:reg_rmmcp reg_rmccp
87:ms_reg_short
88:ms_reg_long
89,112:ms_reg_perf
90:ms_reg_none
91:reg_tps150
92:reg_loc_self_zero reg_loc_elr_zero reg_loc_nonenergy_zero reg_loc_nocurve_zero
93,115:reg_loc_online_schedule
94:reg_loc_offline_schedule
95:reg_loc_shoulder
96:reg_trld
97:reg_hydro_spill
98:reg_hydro_da_loc
99:reg_hydro_out_loc
100:bor_exclusion
101:bor_daily_cap
102:da_max_emergency
103:da_min_emergency
104,124:reg_perf25_forfeit
105:energy_nonnegative reg_quantity_nonnegative reserve_quantity_nonnegative
106:resource_offer_physical
107:shared_capacity ramp
108:shared_capacity
109:ramp
111:reg_availability
113:reg_effective_mw
119:reg_hydro_spill reg_hydro_da_loc reg_hydro_out_loc
120:reg_loc_elr_zero
122:dead_bus_lmp
125:ms_da_zero ms_rt_short ms_rt_medium ms_rt_long
126:reg_update_override''')
reviewed.append(doc)
checkpoint()

select('pjm_m11_clean_part2')
catalog('''
da_sr_pay|4.1;4.5|日前同步备用按适用位置出清价与中标容量结算。
da_nsr_pay|4.1;4.5|日前非同步备用按适用位置出清价与中标容量结算。
da_sec_pay|4.1;4.5|日前二级备用按适用位置出清价与中标容量结算。
rt_sr_pay|4.5|实时同步备用按适用位置实时价与适用指派/自安排结算容量结算。
rt_nsr_pay|4.5|实时非同步备用按适用位置实时价与适用容量结算。
rt_sec_pay|4.5|实时二级备用按适用位置实时价与适用容量结算。
reserve_loc|4.4.4|备用导致离开经济能量出力时按适用能量报价曲线与LMP补偿机会成本。
reserve_call_recovery|4.4.4|PJM为可靠性调用原未排程资源提供备用时可回收适用LOC、启动、空载及能量成本。
condense_merit_cost|4.4.4|调相用电排序成本为预测LMP乘用电量再除同步备用能力。
condense_energy_cost|4.4.4|调相实际耗电按实时LMP和耗电量计费。
hydro_reserve_loc|4.4.4|原定发电的非储能水电备用LOC按实时价高于适用峰谷参考价的正差与GENOFF计算。
hydro_reserve_spill|4.4.4|非储能水电溢流时备用LOC的参考能量价格取零。
hydro_unscheduled_loc0|4.4.4|未排程发电而调相提供备用的水电没有发电机会成本。
reserve_nocurve_loc0|4.4.4|未报能量报价的常规能量资源不具备用LOC资格。
condense_start_cost|4.2.2|调相启动按适用启动事件产生所报启动成本。
condense_to_gen_cost|4.2.2|调相转发电的实际转换计取相应一次转换费用。
elr_reserve_shutdown0|4.2.2|经济负荷响应备用停机报价成本为零。
sr_shortfall|4.5.1|同步备用事件日短缺费用为实时同步价乘欠交量与封顶指派量的较小者。
sr_retro|4.5.1|同步备用未履约按两年平均事件间隔与上次未履约以来时间较短的回溯窗口退回适用历史信用。
sr_short_event|4.5.1|不足十分钟的同步备用事件按指派量记响应且不追溯处罚。
nsr_credit_response|4.5.2|非同步备用事件未足额响应时仅按实际响应的适用容量取得信用。
sec_da_buyback|4.5.3|二级备用未履约时按实时二级价买回对应日前分配。
sec_rt_forfeit|4.5.3|仅实时获配的二级备用未履约时失去适用区间报酬。
sec_gen_retro0|4.5.3|发电二级备用30分钟未达经济最小时，回溯至上次在线与当日开始孰晚的指派归零。
sec_elr_retro0|4.5.3|负荷响应二级备用未履约时按上次削减/日开始至下次调用/日结束的规定窗口归零。
reserve_boundary|4.2.1|备用资源须在PJM计量边界内。
reserve_emergency_excl|4.2.1|全部出力只报应急容量的资源不具市场备用资格。
reserve_available|4.2.1|不可提供能量或削负荷的资源不可获得备用指派。
reserve_nuclear_excl|4.2.1|核电默认不可提供备用，取得批准例外时除外。
reserve_wind_excl|4.2.1|风电默认不可提供备用，取得批准例外时除外。
reserve_solar_excl|4.2.1|太阳能默认不可提供备用，取得批准例外时除外。
reserve_ws_hybrid_excl|4.2.1|仅风光混合资源默认不可提供备用，取得批准例外时除外。
nsr_elr_excl|4.2.1|经济负荷响应不具非同步备用资格。
nsr_hybrid_excl|4.2.1|混合资源不具非同步备用资格。
nsr_esr_excl|4.2.1|参与ESR模式的储能不具非同步备用资格。
nsr_pumped_da|4.2.1|日前非同步备用抽蓄须参加PJM优化抽蓄模式。
nsr_pumped_rt|4.2.1|实时初始MW大于零的抽蓄不具非同步备用资格。
reserve_min_cap|4.2.1|参与备用市场须具至少0.1MW可提供能力。
reserve_capacity_mustoffer|4.2.1|具RPM/FRR承诺的合资格容量资源须报足适用十/三十分钟备用能力，批准停运除外。
reserve_explicit_hydro|4.2.2|水电须单独申报备用报价，不能仅凭能量报价自动参与。
reserve_explicit_elr|4.2.2|经济负荷响应须单独申报备用报价。
reserve_explicit_hybrid|4.2.2|混合资源须单独申报备用报价。
reserve_explicit_esr|4.2.2|ESR须单独申报备用报价。
reserve_auto_energy|4.2.2|其他合资格发电资源的备用报价由能量报价和运行参数计算。
reserve_aggregate_online|4.2.1|聚合资源有任一成员在线即按在线处理，不能提供非同步备用。
reserve_aggregate_offline_sr|4.2.1|在线聚合资源中可供备用的离线成员按同步备用申报。
reserve_offer_fields|4.2.2|备用报价包含适用的可用性、MW及价格信息。
reserve_energy_availability|4.2.2|普通资源备用可用性与能量可用性相联系，特殊资源可独立申报。
reserve_withdraw65|4.2.2|有独立备用可用性申报的特殊资源退出须在运行小时前65分钟置零MW并标不可用。
reserve_self_sr_only|4.2.2|只能自安排同步备用，不能自安排非同步或二级备用。
reserve_self_mw|4.2.2|可指定数量资源的同步备用自安排量等于其所报同步MW。
energy_self_reserve|4.2.2|自安排能量不免除适用的备用供给义务。
hydro_product_offers|4.2.2|水电按适用同步、非同步、二级产品分别报出备用量。
reserve_hour65|4.2.2|允许的小时备用参数更新截止该小时开始前65分钟。
sr_offer_range|4.2.2|同步备用报价按非负成本报价，至多为预期同步备用处罚值。
sr_missing_zero|4.2.2|可用同步备用资源未报价格时其报价赋零。
nsr_offer_zero|4.2.2|非同步备用报价固定为零。
sec_offer_zero|4.2.2|二级备用报价固定为零。
reserve_da11|4.2.2|日前备用报价于运行日前11:00提交。
reserve_rt1415|4.2.2|实时备用常规报价于运行日前14:15提交。
reserve_max_intrahour|4.2.2|获准同步及二级备用最大MW可以在运行小时内更新。
sr_online_cap|4.2.2.1|在线同步备用能力按十分钟爬坡与经济/同步上限扣初始出力的较小值并截零计算。
sec_online_cap|4.2.2.1|在线二级备用能力按三十分钟可达空间扣实际同步备用并截零计算。
nsr_offline_cap|4.2.2.1|离线非同步备用能力按十分钟扣启动通知的可爬坡量加经济最小并受经济最大限制。
sec_offline_cap|4.2.2.1|离线二级备用能力按三十分钟启动可达出力与专用上限扣非同步备用并截零计算。
sr_condense_cap|4.2.2.1|调相机同步备用能力按十分钟扣调相转发电时间的可达出力与适用上限计算。
sec_condense_cap|4.2.2.1|调相机二级备用能力按三十分钟可达出力扣同步备用与适用上限计算。
hydro_full_reserve_cap|4.2.2.1|全能力报能量的水电备用能力取经济上下限差与产品报价量较小值并截零。
hydro_partial_energy|4.2.2.1|部分能力报能量的水电最大能量等于调整后经济最大扣保留备用。
hydro_adjust_ecomax|4.2.2.1|部分能力报能量的水电调整经济最大至排程能量加自安排备用。
pumped_pump_mustoffer|4.2.2.1|抽蓄具备削减抽水提供备用的能力时须申报该能力。
reserve_one_subzone|4.3|同一时刻只启用一个备用子区。
reserve_demand_step1|4.3|备用需求曲线可靠性需求缺口按850美元/MWh罚因子估值。
reserve_demand_step2|4.3|备用需求曲线可靠性需求加190MW及重载追加量对应300美元/MWh罚因子。
energy_reserve_coopt|4.4|能量与备用联合优化以满足能量、备用和输电限制的总生产成本最小为目标。
sr_service_scope|4.3;4.4|同步备用产品可满足同步、一次和三十分钟备用服务。
nsr_service_scope|4.3;4.4|非同步备用产品可满足一次和三十分钟备用服务。
sec_service_scope|4.3;4.4|二级备用产品只满足三十分钟备用服务。
sr_shadow_price|4.4|同步备用价格为同步、一次及三十分钟需求约束的适用影子价格之和。
nsr_shadow_price|4.4|非同步备用价格为一次及三十分钟需求约束的适用影子价格之和。
sec_shadow_price|4.4|二级备用价格取三十分钟需求的适用影子价格。
reserve_marginal_price|4.4|无短缺时备用由适用边际资源及替代服务的边际成本定价。
sr_price_cap|4.4|同步备用列示清算价上限为两倍首阶罚因子1700美元/MWh。
nsr_price_cap|4.4|非同步备用列示清算价上限为1.5倍首阶罚因子1275美元/MWh。
sec_price_cap|4.4|二级备用列示清算价上限为首阶罚因子850美元/MWh。
reserve_price_order|4.4|同位置同区间同步价不低于非同步价，非同步价不低于二级价。
reserve_cap_override|4.4|备用实际适用上限比较列示上限与本地罚因子加较低质量产品价格并取高者。
sr_response10|4.2.2;4.5.1|同步备用由电气同步设备在十分钟内转为能量或削减负荷。
nsr_response10|4.2.2;4.5.2|非同步备用由未同步设备在十分钟内转为能量。
sec_response30|4.2.2;4.5.3|二级备用在十分钟后至三十分钟窗口转为能量或负荷削减。
sr_event_measure|4.5.1|同步事件响应取第9至11分钟最大出力减开始前后1分钟最低出力。
nsr_event_measure|4.5.2|非同步事件响应取第9至11分钟最大出力。
nsr_maintain|4.5.2|非同步响应应维持十分钟达到的出力至事件结束或开始后三十分钟孰早。
nsr_end_credit|4.5.2|非同步响应后续下降时按事件结束或三十分钟时的响应扣减信用。
nsr_short_event|4.5.2|非同步备用事件短于十分钟时按获配量计响应。
sec_gen_30min|4.5.3|离线发电二级备用被调能量时须在三十分钟达到经济最小出力。
sec_elr_30min|4.5.3|经济负荷响应二级备用须在三十分钟削减至少经济最小量。
energy_offer_mw_freeze|9|发电重报价窗口关闭后不可修改增量能量报价MW。
energy_ramp_breakpoint_freeze|9|日前报价窗口关闭后不可修改爬坡率曲线MW分段界点。
energy_committed_price_update|9|已承诺小时价格型增量报价只能降低，不能超过承诺时曲线。
energy_committed_mrt_freeze|9|已获日前或实时承诺小时不可修改最短运行时间。
energy_availability_freeze|9|重报价后计划可用性不再修改，双燃料未承诺小时按规定例外处理。
energy_optout_mrt|9|未选择日内更新的资源不可作不允许的最短运行时间小时更新。
energy_self_update_window|9|自安排能量允许在前日22时至对应运行小时前65分钟调整。
reserve_bilat_min|4.6|备用物理双边交易每笔至少0.1MW。
reserve_bilat_reporting|4.6|备用物理双边交易由买方报告、卖方确认，截止开始日次日13:30。
reserve_bilat_location|4.6|备用物理双边交易须指定产品及交割地点。
reserve_bilat_revision|4.6|已确认备用双边交易不得直接修改，须删除后重新报告。
reserve_bilat_payment|4.6|备用双边合同付款由双方约定的合同价格和数量决定。
reserve_award_bound|4.4|每产品备用中标量不得超过所报或计算的适用能力。
sr_online|4.2.2|同步备用提供者须处于电气同步状态。
nsr_offline|4.2.2|非同步备用提供者须处于未同步状态。
reserve_offer_physical|4.2.2|备用报价和能力须反映实际爬坡、燃料、环境及其他物理运行限制。
sr_max_bound|4.2.2.1|同步备用适用最大值受经济最大及获准物理限值约束。
sec_max_bound|4.2.2.1|二级备用适用最大值受经济最大及获准物理限值约束。
reserve_nodouble|4.3|多层服务替代不得重复计算同一物理备用MW。
reserve_subzone_scope|4.3|子区可交付备用可满足RTO需求，区外供应不能无可达性地反向满足子区。
reserve_deselection|4.4|因调频、测试、不跟调度或物理限制取消资格的资源不计备用供应。
reserve_price_nonnegative|4.4|备用清算价格非负。
reserve_shortfall_nonnegative|4.5|备用短缺量及处罚计费量非负。
reserve_failure_zero|4.5|判定不履约的规定区间相应备用指派按规则归零。
reserve_hour_override|4.2.2|有效备用小时更新覆盖相应日报价值。
reserve_no_carry|4.2.2|备用日内更新不自动结转下一运行日。
energy_postrebid_optin|9|重报价后更新成本报价须选择日内更新且符合批准燃料成本政策，规定运行参数有例外。
reserve_inflex_hour|4.4|ASO非灵活资源备用承诺按整个运行小时固定，人工改调等规定例外除外。
reserve_inflex_timing|4.4|适用日前承诺调相机/非灵活负荷响应转实时承诺须满足一小时运行/停机及10至30分钟通知条件。
elr_as_cert|4.2.1|经济负荷响应参加备用须完成DR Hub辅助服务认证。
elr_meter2days|4.5|经济负荷响应事件后一分钟计量数据须在两个工作日内提交。
elr_emergency_deselect|4.4|强制紧急/预紧急负荷管理通知起重叠区间取消经济负荷响应备用。
energy_limits_order|4.2.2|普通发电出力边界非负且经济最小不超过经济最大。
ramp_nonnegative|4.2.2|爬坡率按非负方向幅值表示。
startup_time_nonnegative|4.2.2|启动与通知及转换所需时长非负。
min_time_nonnegative|4.2.2|最短运行和最短停机时长非负。
condense_use_nonnegative|4.2.2|调相耗电按非负消耗幅值表示。
commit_mutual_excl|4.4|同一离散边界不可同时启动和停机。
lmp_marginal|4.4|节点LMP为联合优化中增加单位节点负荷的边际成本。
reserve_contingency_da|4.3|日前最大单一故障由合资格可用机组/活动组团的经济最大出力确定。
reserve_contingency_rt|4.3|实时最大单一故障由合资格在线机组/组团的实际与经济最大孰高确定。
reserve_group800|4.3|活动备用组团总容量超过800MW且单一出口/故障可能导致多机跳闸。
reserve_flexible_rt|4.4|灵活备用资源随五分钟RT SCED更新承诺。
reg_ramp_share|9|能量与调频爬坡共享经济爬坡能力，优先调频，默认调频爬坡取调频MW除五分钟。
reg_min_ramp_pct|9|自选最小能量爬坡保留比例为非负整数百分比，缺省零。
esr_soc_bounds|4.2.2|储能荷电状态不得超出零与可用能量容量。
esr_soc_balance|4.2.2|储能SOC按效率调整的充入能量与放出能量递推守恒。
elr_flex_telemetry|4.4|负荷响应具获准接收备用承诺遥测时归灵活资源，否则为非灵活。
sr_offer_cost|4.4|同步备用报价与获配量构成系统备用采购成本。
''')
# Administrative suspension branches are separate per product and time branch.
for product in ['sr','nsr','sec']:
 for branch,statement in [('da0','停市适用日前备用价格置零'),('short','已指派且停市不超过6小时用前后相邻小时价格均值'),('medium','已指派且停市超过6至24小时用可用日前价，否则前后均价'),('long0','停市超过24小时实时备用价格置零'),('none0','未指派备用的停市区间价格置零')]:
  define('ms_'+product+'_'+branch,product.upper()+'：'+statement,'4.4.6')
groups('''1:reserve_loc hydro_reserve_loc hydro_reserve_spill condense_merit_cost
2:reserve_call_recovery
3:nsr_credit_response
4:sec_da_buyback sec_rt_forfeit
5:energy_variable_cost noload_online_cost
6:startup_event_cost
7:condense_to_gen_cost
8:condense_merit_cost condense_energy_cost
9:sr_online_cap
10:sec_online_cap
11:nsr_offline_cap
12:sec_offline_cap
13:sr_condense_cap
14:sec_condense_cap
15:hydro_full_reserve_cap
16:hydro_partial_energy
17:reserve_min_cap
18:sr_offer_range
19:nsr_offer_zero sec_offer_zero
20:sr_price_cap
21:nsr_price_cap
22:sec_price_cap
23:reserve_price_order
24:sr_shadow_price nsr_shadow_price sec_shadow_price
25:sr_service_scope nsr_service_scope sec_service_scope
26:reserve_subzone_scope
27:sr_service_scope
28:sr_service_scope nsr_service_scope
29:sr_service_scope nsr_service_scope sec_service_scope
30:reserve_demand_step1
31:reserve_demand_step2
33:energy_econ_bounds
34:ramp
35:min_up
36:min_down
37:sec_response30
38:sr_response10
39:nsr_response10
40:sec_response30
41:reserve_capacity_mustoffer
42:reserve_da11
43:reserve_rt1415 reserve_hour65
44:reserve_hour65
45:reserve_max_intrahour
46:sr_shortfall
47:sec_gen_retro0
48:sec_elr_retro0
50:reserve_bilat_reporting
51:reserve_inflex_hour
52:reserve_inflex_timing
53:nsr_maintain
55:reserve_withdraw65
56:energy_committed_price_update
57:energy_offer_mw_freeze
58:energy_committed_mrt_freeze
59:energy_ramp_breakpoint_freeze
60:energy_availability_freeze
64:hydro_reserve_loc hydro_reserve_spill
65:nsr_elr_excl nsr_hybrid_excl nsr_esr_excl
66:reserve_nuclear_excl reserve_wind_excl reserve_solar_excl reserve_ws_hybrid_excl
67:reserve_aggregate_online
69:elr_reserve_shutdown0
70:elr_as_cert
71:elr_meter2days
72:elr_emergency_deselect
73:reserve_quantity_nonnegative
74:energy_nonnegative
75:energy_limits_order
76:reserve_award_bound
77:sr_online
78:nsr_offline
79:shared_capacity
80:reg_symmetric_headroom
81:ramp_nonnegative
82:startup_time_nonnegative
83:min_time_nonnegative
84:condense_use_nonnegative
85:commit_mutual_excl
86:commit_transition
87:reserve_price_nonnegative
88:lmp_marginal
89:reserve_boundary
90:reserve_emergency_excl
91:reserve_available
92:reserve_one_subzone
93:reserve_contingency_da
94:reserve_contingency_rt
95:reserve_group800
96:hydro_unscheduled_loc0
97:reserve_nocurve_loc0
98:reserve_inflex_hour reserve_flexible_rt
99:energy_monotone energy_segment_bounds
100:reg_min_ramp_pct
101:esr_soc_bounds
102:pumped_pump_mustoffer
103:hydro_adjust_ecomax
104:da_sr_pay
105:da_nsr_pay
106:da_sec_pay
108:sr_retro
109:sec_da_buyback
110:sr_price_cap nsr_price_cap sec_price_cap
111:da_energy rt_deviation
112:energy_variable_cost startup_event_cost noload_online_cost
113:sr_offer_cost
114:sr_shortfall sr_retro
115:reserve_available
116:sr_response10 nsr_response10 sec_response30
117:hydro_full_reserve_cap hydro_partial_energy hydro_adjust_ecomax pumped_pump_mustoffer reserve_offer_physical
118:sr_offer_range sr_missing_zero nsr_offer_zero sec_offer_zero elr_reserve_shutdown0
119:reserve_da11 reserve_rt1415
120:reserve_demand_step1 reserve_demand_step2 sr_service_scope nsr_service_scope sec_service_scope reserve_subzone_scope
121:sr_event_measure nsr_event_measure nsr_maintain sec_gen_30min sec_elr_30min
122:commit_transition min_up min_down
123:ramp
124:follow_dispatch reserve_deselection
125:reserve_inflex_hour
127:reserve_bilat_revision reserve_bilat_location
128:energy_postrebid_optin
129:energy_reserve_coopt
130:da_sr_pay rt_sr_pay
131:da_nsr_pay rt_nsr_pay
132:da_sec_pay rt_sec_pay
133:hydro_reserve_loc hydro_reserve_spill hydro_unscheduled_loc0 condense_merit_cost
134:reserve_call_recovery
135:da_sr_pay da_nsr_pay da_sec_pay rt_sr_pay rt_nsr_pay rt_sec_pay
136:reserve_capacity_mustoffer reserve_explicit_hydro reserve_explicit_esr reserve_explicit_hybrid reserve_explicit_elr
137:sr_online_cap sec_online_cap
138:nsr_offline_cap sec_offline_cap
140:reserve_offer_physical
141:reg_ramp_share
142:da_sr_pay da_nsr_pay da_sec_pay
143:reserve_bilat_payment
144:reserve_loc
145:reserve_min_cap
146:reserve_auto_energy reserve_explicit_hydro reserve_explicit_esr reserve_explicit_hybrid reserve_explicit_elr
147:ramp reg_ramp_share
148:sr_online_cap
149:sec_online_cap
150:transmission
151:reserve_offer_physical
152:reserve_capacity_mustoffer
153:sr_online reserve_available
154:energy_variable_cost
155:noload_online_cost
156:hydro_reserve_loc
157:reserve_capacity_mustoffer
158:reserve_min_cap
159:elr_flex_telemetry
160:hydro_partial_energy
162:esr_soc_balance esr_soc_bounds
163:sr_condense_cap
164:nsr_offline_cap sec_offline_cap
165:rt_sr_pay rt_nsr_pay rt_sec_pay
166:sr_offer_cost nsr_offer_zero sec_offer_zero sr_offer_range
167:reserve_bilat_reporting reserve_bilat_min
168:reserve_quantity_nonnegative
169:reg_ramp_share
170:sec_online_cap''')
# Split individual products, actor branches, and independent obligations in compounds.
bind('claude.E27.v3 grok.E11.v3 qwen.E9.v3 deepseek.E13.explicit_and_implicit_constraints..v3','reg_reserve_exclusive')
bind('claude.E27.v3 claude.I32.v3 grok.E11.v3 deepseek.E13.explicit_and_implicit_constraints..v3','reg_priority')
bind('grok.E11.v3','reserve_inflex_hour reserve_flexible_rt reserve_deselection')
bind('claude.E46.v3','reserve_bilat_min');bind('claude.I20.v3','reserve_quantity_nonnegative')
bind('claude.E55.v3 claude.I4.v3','sr_max_bound');bind('claude.E56.v3 claude.I5.v3','sec_max_bound')
bind('claude.E69.v3','nsr_pumped_da nsr_pumped_rt')
bind('claude.E71.v3 grok.E4.v3 qwen.E8.v3','reserve_aggregate_offline_sr')
bind('claude.E72.v3','reserve_self_sr_only');bind('kimi.E11.v3','reserve_self_mw')
bind('grok.I1.v3 kimi.I1.v3','reserve_quantity_nonnegative')
bind('grok.E1.v3','elr_as_cert elr_meter2days')
bind('deepseek.E10.v3','sr_event_measure')
bind('grok.E3.v3','reserve_auto_energy reserve_explicit_hydro reserve_explicit_elr reserve_explicit_hybrid reserve_explicit_esr reserve_offer_physical')
bind('seed.E3.explicit_and_implicit_constraints.2.v3 grok.E6.v3','sec_online_cap')
bind('seed.E3.explicit_and_implicit_constraints.3.v3 grok.E6.v3','sec_offline_cap')
bind('grok.E6.v3','nsr_offline_cap sr_condense_cap sec_condense_cap')
bind('gemini.O4.v3','rt_sr_pay');bind('gemini.O5.v3','rt_nsr_pay');bind('gemini.O6.v3','rt_sec_pay')
bind('grok.O1.v3','da_sr_pay rt_sr_pay sr_service_scope sr_shadow_price sr_price_cap')
bind('grok.O2.v3','da_nsr_pay rt_nsr_pay nsr_service_scope nsr_shadow_price nsr_price_cap')
bind('grok.O3.v3','da_sec_pay rt_sec_pay sec_service_scope sec_shadow_price sec_price_cap')
bind('deepseek.O2.v3','rt_sr_pay rt_nsr_pay rt_sec_pay')
bind('seed.O8.v3','sec_rt_forfeit');bind('deepseek.E11.v3','sr_short_event')
for u in ['grok.E2.v3','deepseek.E1.v3']:
 bind(u,'reserve_boundary reserve_emergency_excl reserve_nuclear_excl reserve_wind_excl reserve_solar_excl reserve_ws_hybrid_excl nsr_elr_excl nsr_hybrid_excl nsr_esr_excl nsr_pumped_rt')
bind('grok.E2.v3','nsr_pumped_da')
pick(119,'reserve_hour65',r'65|hourly updates');bind('grok.E9.v3','reserve_max_intrahour reserve_hour_override')
group(139,'reserve_explicit_hydro reserve_explicit_esr reserve_explicit_hybrid')
pick(139,'reserve_explicit_elr nsr_elr_excl nsr_esr_excl nsr_hybrid_excl',r'Economic Load Response|ELR')
bind('seed.E12.v3','reserve_explicit_hydro reserve_explicit_esr reserve_explicit_hybrid')
bind('kimi.I4.v3','min_up');bind('kimi.I5.v3','min_down')
bind('seed.I3.explicit_and_implicit_constraints.4.v3','nsr_offline_cap');bind('seed.I3.explicit_and_implicit_constraints.5.v3','sec_offline_cap')
for prod,n in [('sr',61),('nsr',62),('sec',63)]:
 group(n,' '.join('ms_'+prod+'_'+b for b in ['short','medium','long0']))
 if prod!='sr':group(n,'ms_'+prod+'_da0')
for n in [126]:
 group(n,' '.join('ms_'+p+'_'+b for p in ['sr','nsr','sec'] for b in ['short','medium','long0','none0']))
refs('''1:da_sr_pay
2:da_nsr_pay
3:da_sec_pay
4:rt_sr_pay
5:rt_nsr_pay
6:rt_sec_pay
7:da_energy rt_deviation
8,9:reserve_call_recovery
10:condense_merit_cost reserve_loc
11:hydro_reserve_loc hydro_reserve_spill
12:energy_variable_cost
13:startup_event_cost
14:noload_online_cost
15,45:elr_reserve_shutdown0
16:condense_start_cost condense_to_gen_cost
17:condense_energy_cost
18,75:sr_shortfall
19,76:sr_retro
20,78:nsr_credit_response
21,79:sec_da_buyback sec_rt_forfeit
22:sec_gen_retro0 sec_elr_retro0
24:reserve_boundary reserve_emergency_excl reserve_available reserve_nuclear_excl reserve_wind_excl reserve_solar_excl reserve_ws_hybrid_excl
25:nsr_elr_excl nsr_hybrid_excl nsr_esr_excl nsr_pumped_da nsr_pumped_rt
26:reserve_min_cap
27:reserve_capacity_mustoffer
28:reserve_explicit_hydro reserve_explicit_elr reserve_explicit_hybrid reserve_explicit_esr
29:reserve_aggregate_online
30:reserve_aggregate_offline_sr
31:reserve_offer_fields
32:reserve_energy_availability
33:reserve_withdraw65
34:reserve_self_sr_only
35:reserve_self_mw
36:energy_self_reserve
37:hydro_product_offers
38:reserve_explicit_elr reserve_explicit_hybrid reserve_explicit_esr nsr_elr_excl nsr_hybrid_excl nsr_esr_excl
39,48:reserve_hour65
40,41,42,100:sr_offer_range
43,102:sr_missing_zero
44,101:nsr_offer_zero sec_offer_zero
46:reserve_da11
47:reserve_rt1415
49:reserve_max_intrahour
50:sr_online_cap sec_online_cap
51:nsr_offline_cap sec_offline_cap
52:sr_condense_cap sec_condense_cap
53:hydro_full_reserve_cap
54:hydro_partial_energy
55:hydro_adjust_ecomax
56:pumped_pump_mustoffer
57:reserve_one_subzone
58:reserve_demand_step1 reserve_demand_step2
59:energy_reserve_coopt
60:sr_service_scope nsr_service_scope sec_service_scope
61:sr_shadow_price nsr_shadow_price sec_shadow_price
62,99:reg_reserve_exclusive reg_priority
63:reserve_marginal_price
64:sr_price_cap nsr_price_cap sec_price_cap
65,103:reserve_price_order
66:reserve_cap_override
68:sr_event_measure
69:nsr_event_measure
70:nsr_maintain
71:nsr_end_credit
72:nsr_short_event
73:sec_gen_30min
74:sec_elr_30min
77:sr_short_event
80:sec_gen_retro0
81:sec_elr_retro0
82:energy_offer_mw_freeze
83:energy_ramp_breakpoint_freeze
84:energy_optout_mrt
85:energy_self_update_window
86:reserve_bilat_min reserve_bilat_reporting
87:reserve_quantity_nonnegative
88:reserve_available
89,90:reserve_award_bound
91:sec_response30
92:sr_online nsr_offline
93:reserve_offer_physical
94:sr_max_bound sec_max_bound shared_capacity
95:hydro_partial_energy
96:reserve_nodouble
97:reserve_subzone_scope
98:reserve_deselection
104:reserve_price_nonnegative
109:reserve_award_bound nsr_credit_response
110,111:reserve_shortfall_nonnegative
112:reserve_failure_zero
113:reserve_offer_physical
114:reserve_hour_override
115:reserve_no_carry
116:energy_postrebid_optin
117:reserve_bilat_location''')
for n in [23,67]:
 refs(str(n)+':'+ ' '.join('ms_'+p+'_'+b for p in ['sr','nsr','sec'] for b in ['da0','short','medium','long0','none0']))
refs('105:sr_price_cap nsr_price_cap sec_price_cap reserve_price_nonnegative')
for n,bs in [(106,['da0','long0','none0']),(107,['short']),(108,['medium'])]:
 refs(str(n)+':'+ ' '.join('ms_'+p+'_'+b for p in ['sr','nsr','sec'] for b in bs))
# Earlier M11 part 1 reserve revenue outputs explicitly encompass all three products.
select('pjm_m11_clean_part1')
bind('grok.O4.v3 seed.O4.v3','da_sr_pay da_nsr_pay da_sec_pay rt_sr_pay rt_nsr_pay rt_sec_pay')
refs('6:da_sr_pay da_nsr_pay da_sec_pay rt_sr_pay rt_nsr_pay rt_sec_pay')
select('pjm_m11_clean_part2')
reviewed.append(doc)
checkpoint()

select('pjm_m15_clean_part1')
catalog('''
cost_start_formula|1.7.2;2.4|启动成本由性能调整燃耗、适用运行维护排放和厂用电费用组成。
cost_noload_formula|1.7.3;2.5|空载成本按零净出力同步运行的燃耗、性能因子及适用燃料运行维护排放费用计算。
cost_increment_formula|1.7.4;2.3|增量能量成本按性能调整增量热耗和适用燃料、运行、维护、排放、抵免及机会成本计算。
fcp_current|2.2.1|成本报价使用当前有效的PJM批准燃料成本政策及适用输入。
fuel_locational|2.2.2|燃料价格按实际合同或可验证现货价格反映机组到厂地点和增量交付成本。
fuel_temporary|2.2.1.3|临时燃料成本法按PJM指定价格点结算指数乘申报热输入曲线。
fuel_temp_optout|2.2.1.3|未选日内更新的临时法对全运行日使用最后公布收盘指数。
fuel_temp_optin|2.2.1.3|选择日内更新的临时法按燃料类别及规定小时使用降低后的最新收盘指数。
emission_formula|2.2.5|排放配额成本按同单位获批排放率乘配额价格计入。
emission_fuel_specific|2.2.5|双燃料或混烧机组排放率须对应实际燃料或混合物。
maintenance_adder|2.6|维护单位加成由同一历史窗口的合资格可变维护费用除匹配的服务量计算。
maintenance_formats|2.6|维护加成可采用批准的按启动、小时、等效服务小时、热量或电量格式。
operating_adder|2.6.8|运行成本加成由适用默认值或获批机组专属可变运行支出计算。
operating_formats|2.6.8|运行成本加成只采用美元/MMBtu或美元/MWh。
station_service_cost|2.4.1|启动/停机合资格净厂用电按对应厂用电费率计费。
station_service_rate|2.4.1|厂用电费率采用12个月滚动非峰电价并按季度更新。
tax_credit_adjust|1.7.4;2.2.2|已计入政策且未重复使用的税收抵免抵减增量成本。
energy_oc_allowed|1.7.4;2.3|按第12章规定确定的能量机会成本可计入增量报价。
reg_cap_development|2.8|调频容量成本包括低负荷燃料/热耗恶化成本与适用风险加成。
reg_mile_development|2.8|调频里程成本由适用额外VOM、非稳态热耗和储能损耗按信号里程折算。
reg_heatloss035|2.8|非稳态调频热耗损失不超过调频负荷顶点热耗率0.35%。
reg_margin12|2.8|调频风险加成每MWh不超过12美元。
reg_storage_loss_only|2.8|调频储能损耗仅适用于储能资源，非储能该项为零。
reg_energy_vom0|2.8|参与能量市场的资源调频额外VOM项为零。
reg_only_vom|2.8|仅调频资源可列入合资格增量VOM，并按规定提交审批。
dr_sr_evp|8.1|需求响应同步备用成本报价以预期未履约处罚为上限。
evp_product|8.1|预期同步处罚为平均罚率、平均未履约率和合资格事件概率的乘积。
evp_avg_penalty|8.1|平均罚率为样本总处罚金额除总短缺电量。
evp_nonperformance|8.1|平均未履约率等于一减平均同步备用响应率。
evp_probability|8.1|事件概率为至少十分钟合资格同步事件总小时数除样本总小时数。
evp_nonnegative|8.1|预期处罚及其样本罚额、短缺量和概率输入非负。
energy_offer10|1.7.1|发电报价曲线最多十个报价点。
heatcurve_samples|2.1.1|热输入曲线仅使用物理最小出力以上运行数据，排除启动、暖机及停机样本。
heatcurve_one|2.1.1|每机组、燃料和运行模式采用对应一致的热输入曲线。
heatcurve_netgross|2.1.1|成本开发净/毛MW口径一致，向PJM申报采用净MW。
heatcurve_pf1|2.1.2|更新热输入曲线方法可对应将性能因子置1。
pf_steam_annual|2.1.2|核电和蒸汽机组性能因子至少每12个月审查更新。
pf_ct_update|2.1.2|CT、柴油、联合循环性能因子按12个月或1000运行小时的规定较长周期更新且最长五年。
pf_engineering|2.1.2|工程判断估计性能因子超过三个月须有相应文件依据。
pf_method|2.1.5|性能因子按选定总燃耗、分别核算或启动固定为1的方法一致应用。
pf_season_consistency|2.1.5|选择季节性性能因子时须对相关季节一致应用而不可选择性采用。
pf_positive|2.1.2|实际相对基准燃耗性能因子为有效正比率。
fcp_nonzero_required|2.2.1|非零且超过临时法的成本报价须对相应燃料有批准燃料政策。
fcp_missing|2.2.1|无有效批准燃料政策时按规定报零或临时方法。
fcp_effective|2.2.1|批准燃料政策自规定次日或较晚批准生效时点起适用至替代或到期。
fcp_expired|2.2.1|燃料政策过期后报价按规定转为零或临时方法。
fuel_method12mo|2.2.2|燃料计算方法滚动12个月最多变更一次，规定强制变更除外。
fuel_month_review|2.2.2|燃料成本至少每月审查记录一次，两次间隔不超过40天。
fuel_pipeline_exclude|2.2.2|管道违规罚款和均匀取气平衡收费不可进入成本报价。
fuel_park_incurred|2.2.2|存储、park/loan等合资格费仅在实际发生后计入。
fuel_owned_balance_exclude|2.2.2|属于所有权/非增量平衡费用的项目不计入成本报价。
fuel_intraday_method|2.2.2|选择日内更新的燃料政策须规定标准算法与客观触发条件。
fuel_illiquid|2.2.2|缺乏流动性指数时须记录合资格替代定价方法。
fcp_change_approval|2.2.2|燃料政策方法变更须获最终批准后使用。
fuel_cofire|2.2.2|混烧燃料成本按实际MMBtu热量份额加权，包含适用负燃料成本。
fuel_negative_allowed|2.2.2|固废、生物质、填埋气等适用燃料成本可为负，相关成本报价不强制为负。
rec_ptc_policy|2.2.2|收取REC/PTC且报非零成本报价时燃料政策须规定相应抵免处理。
emission_active|2.2.5|正排放加成须有适用有效批准排放率，过期后未再批准前报零。
sloped_flag|2.3.1|采用斜率报价时须设置相应斜率报价标志。
sloped_start0|2.3.1|斜率能量报价从零MW段起始。
sloped_derivative|2.3.1|斜率报价增量热耗取热输入曲线对输出的一阶导数。
stepped_flag|2.3.2|采用阶梯报价时斜率标志关闭。
stepped_first_positive|2.3.2|阶梯报价首段MW须非零。
stepped_difference|2.3.2|阶梯报价增量热耗取相邻热输入差与出力差之比。
block_average|2.3.3|无可调范围的分块机组采用平均热耗、零空载报价并将小时成本计入增量报价。
cogen_start0|2.4;2.5|为宿主/内部负荷必须在线的热电联产机组不列启动成本。
cogen_noload0|2.4;2.5|为宿主/内部负荷必须在线的热电联产机组不列空载成本。
pseudotie_start|2.4|伪联络机组仅在整台转入PJM时可列启动成本。
startup_soak_window|2.4.1|有暖机过程的启动成本窗口自通知至可调度水平并计规定停机尾段。
startup_nosoak_window|2.4.1|无暖机过程的启动成本窗口自通知至首次合闸并计规定停机尾段。
startup_temperature|2.4.1|启动冷热温类别依停机时长和机组特性确定，每次启动使用适用类别。
noload_develop|2.5.2|卖方须为机组开发空载成本，规定零报价分支除外。
noload_normal_fuel|2.5.2|空载计算采用正常运行燃料，不能误用启动燃料。
heatcurve_min_points|2.1.1|热输入拟合可调出力至少两点、固定出力至少一点。
maintenance_variable|2.6.1|维护加成只包括与发电、启动或工时直接相关的合资格可变支出，排除固定和不合资格费用。
maintenance_nodouble|2.6|采用多个维护加成时须拆分原始费用以免重复计入。
maintenance_shared|2.6|同厂同技术机组可共用维护加成，但须纳入全部对应运行历史。
minor_default_exclusive|2.6|采用默认小修时不可再列同类别机组专属小修费用。
major10history|2.6|采用默认小修的机组，其大修加成至少含10年运行历史。
major_immature0|2.6|实际运行历史不足一年的不成熟机组大修加成为零。
operating_approval|2.6.8|非默认运行成本须经PJM/IMM批准后计入。
operating_newowner|2.6.8|所有权改变后采用非默认运行加成须按规定重新提交。
maintenance_format_year|2.6|大修加成计量格式每日历年最多变更一次。
maintenance_approved_component|2.6|维护加成只列入批准的对应启动、空载或增量组成。
operating_format_year|2.6.8|运行成本加成格式每日历年最多变更一次。
operating_approved_component|2.6.8|运行加成只列入批准的对应成本组成。
adder_expiry_submission|2.6|加成到期年度6月15日前提交支持资料并于12月31日前完成决定。
maintenance_config_approval|2.6|机组配置或程序重大改变涉及维护加成时须事先批准。
startup_labor|2.6|启动人工只列因启动增加的合资格额外人员成本，不含正常工时。
maintenance_labor|2.6|维护加成只列合资格加班/承包维护人工，不列补充运行人员费用。
maintenance_history_fixed|2.6.4|维护采用规定十/二十年或可用历史窗口，选定后除认可变更外保持固定。
unit_mature|2.6.4|成熟机组按至少十年历史或五万运行小时的规定判定。
operating_history|2.6.8|运行成本采用规定1至5年或12至60个月固定/滚动窗口并按相应频率复核。
operating_monthly_submission|2.6.8|采用月度滚动法时每月提交，即使不变，新项目须重新提交。
operating_transport|2.6.8|租赁燃料运输只计合资格可变部分，交付成本归燃料项而非重复运营项。
maintenance_ltsa|2.6|LTSA维护加成格式须符合实际可变付款依据。
adder_default_wait|2.6.11|现行机组专属加成未到期前不得转用同类默认加成。
adder_default_exclusive|2.6.11|同成本类别不能同时采用默认与机组专属加成。
cost_adder_increment|2.9|低于2000的增量报价加成至多为10%、100美元及距2000余量的较小值；超限分支加成为零。
cost_adder_start|2.9|启动报价可采用至多10%的规定加成。
cost_adder_noload|2.9|空载报价可采用至多10%的规定加成。
offer_points_order|1.7.1|报价输出断点按从低到高排列，差商有效段须为正宽度。
cost_basis_consistency|1.7.3;2.1.1|同机组各成本分项使用相容的热输入、燃料、性能因子和获批加成。
operating_nodouble|2.6.8|已由启动或其他组成回收的运行费用不再重复列运营加成。
operating_variable|2.6.8|仅电力生产直接引起的可变运行费用可以计入运行加成。
cost_documentation|2.2.8;2.6.9|报价成本须有可追溯支持文件并保留供PJM/MMU审查。
minor_tolling0|2.6|有tolling协议时默认小修加成为零，合资格可变tolling费用可按规定列支。
maintenance_esh_factors|2.6|循环启动/尖峰因子仅用于有LTSA/OEM依据的等效服务小时大修加成并一致应用。
fuel_no_retro_adjust|2.2.2|不可用修正以前燃料成本估计误差的金额调整当前基础燃料成本。
energy_tps_fail|1.4|为约束控制开机且供应商未通过TPS时按成本型与价格型报价孰低调度。
cost_intraday_validate|2.2.2|选择日内更新后按规定每日验证，成本下降须下调、上升可提高报价。
heat_input_nonnegative|2.1|实际启动和空载燃料热输入为非负物理耗用。
heat_input_monotone|2.1|所采用正常运行段热输入随输出非递减。
maintenance_nonnegative|2.6|按合资格实际支出定义的维护加成非负。
operating_nonnegative|2.6.8|按合资格实际支出定义的运行加成非负。
startup_nonnegative|2.4|适用正向支出的启动成本非负。
noload_nonnegative|2.5|适用正向支出的空载成本非负。
station_rate_nonnegative|2.4.1|本模型适用非负厂用电均价场景下厂用电费率非负。
emission_nonnegative|2.2.5|适用非负排放率及配额费用场景下排放加成非负。
cost_escalation|2.6|核算窗口超过12个月的合资格历史成本可按适用Handy-Whitman指数调整币值。
''')
groups('''1:cost_start_formula cost_noload_formula cost_increment_formula
2:cost_start_formula
3:cost_noload_formula
4:cost_increment_formula
5:cost_adder_increment
6:emission_formula
7:maintenance_adder maintenance_formats operating_adder operating_formats cost_escalation
8:energy_oc_allowed
9:dr_sr_evp evp_product
10:energy_monotone
11:energy_offer10
12:sloped_start0
13:energy_econ_bounds
14:cost_adder_increment
15:cost_adder_increment
16:stepped_difference cost_increment_formula
17:cost_basis_consistency
18:emission_fuel_specific
20:fuel_pipeline_exclude
21:pf_steam_annual pf_ct_update
22:fuel_method12mo
23:fuel_month_review
24:maintenance_history_fixed
25:maintenance_variable
26:maintenance_nodouble maintenance_ltsa
27:maintenance_format_year
28:operating_format_year
29:major10history
30:major_immature0
31:operating_formats
32:operating_history
33:block_average
34:reg_margin12
35:reg_heatloss035
36:elr_reserve_shutdown0
37:pseudotie_start
38:cogen_start0 cogen_noload0
39:fuel_temporary fuel_temp_optout fuel_temp_optin
40:cost_intraday_validate
41:heatcurve_samples
42:heatcurve_min_points
43:maintenance_approved_component operating_approved_component
44:adder_expiry_submission
45:emission_active
46:minor_tolling0
47:maintenance_esh_factors
48:reg_energy_vom0
49:rec_ptc_policy
51:energy_tps_fail
52:energy_nonnegative
53:energy_segment_bounds
54:energy_segment_sum
56:startup_temperature
57:pf_positive
58:heat_input_nonnegative
59:energy_monotone
61:station_rate_nonnegative
62:reg_offer_nonnegative
63:evp_nonnegative
64:evp_nonperformance
65:evp_probability
66:heat_input_monotone
67:offer_points_order
68:emission_nonnegative
69:maintenance_adder cost_documentation
70:maintenance_shared
73:heatcurve_samples
74:emission_active
75:fuel_negative_allowed
76:maintenance_adder operating_adder maintenance_history_fixed operating_history cost_escalation
77:da_energy rt_deviation
78:cost_start_formula cost_noload_formula cost_increment_formula
79:startup_soak_window startup_nosoak_window
80:maintenance_adder maintenance_formats operating_adder operating_formats maintenance_history_fixed operating_history cost_escalation
81:reg_cap_development reg_margin12
82:reg_mile_development reg_energy_vom0 reg_only_vom reg_storage_loss_only
83:pf_method
84:reg_heatloss035
85:reg_storage_loss_only
86:energy_econ_bounds
87:heatcurve_netgross
88:operating_approval maintenance_approved_component
89:minor_default_exclusive
90:fuel_locational
91:cost_documentation
92:cost_start_formula cost_noload_formula cost_increment_formula
93:dr_sr_evp
94:sloped_start0
95:stepped_first_positive
96:noload_normal_fuel
97:reg_heatloss035 reg_margin12
98:dr_sr_evp
99:fcp_current maintenance_approved_component operating_approved_component''')
group(19,'fuel_cofire',exclude=('qwen.I6.v3',));bind('qwen.I6.v3','fuel_negative_allowed')
bind('claude.E50.v3','fuel_no_retro_adjust');bind('grok.E9.v3 deepseek.E5.v3','fcp_current fuel_pipeline_exclude')
bind('deepseek.E5.v3','fuel_locational fuel_temporary')
bind('claude.I4.v3 gemini.I2.v3','commit_transition');bind('claude.I5.v3','commit_mutual_excl')
bind('claude.I14.v3','maintenance_nonnegative');bind('claude.I15.v3','operating_nonnegative');bind('qwen.I2.v3','startup_nonnegative');bind('qwen.I3.v3','noload_nonnegative')
bind('kimi.I1.v3','startup_nonnegative noload_nonnegative maintenance_nonnegative operating_nonnegative fuel_negative_allowed')
group(71,'reg_cap_development reg_mile_development',exclude=('deepseek.O2.v3',))
bind('deepseek.O2.v3','reg_cap_revenue reg_mile_revenue da_sr_pay rt_sr_pay')
bind('gemini.I3.v3','shared_capacity');bind('seed.I3.v3 seed.I4.v3','reg_symmetric_headroom')
# Explicitly expressed ancillary branches in detailed cost outputs.
bind('grok.I5.v3','rec_ptc_policy');bind('claude.E17.v3','fuel_park_incurred');bind('grok.E6.v3','heatcurve_pf1');bind('grok.I2.v3','pf_engineering')
bind('claude.O2.v3 grok.O1.v3 qwen.O2.v3 kimi.O1.v3','startup_soak_window startup_nosoak_window startup_temperature')
bind('claude.O2.v3 grok.O1.v3','station_service_cost');bind('grok.O1.v3','station_service_rate')
bind('grok.O2.v3 seed.O4.optimization_objective..v3 kimi.E4.v3','block_average')
bind('claude.O4.v3 grok.O3.v3 kimi.O3.v3 kimi.E4.v3','sloped_derivative stepped_difference')
bind('claude.O4.v3 grok.O3.v3','energy_offer10');bind('claude.O4.v3','energy_monotone')
bind('kimi.E4.v3','sloped_start0 stepped_first_positive')
pick(4,'tax_credit_adjust',r'tax');pick(4,'energy_oc_allowed',r'opportun')
pick(5,'cost_adder_start cost_adder_noload',r'start.up.*no.load')
bind('claude.O6.v3 deepseek.E8.v3 kimi.O6.v3','emission_fuel_specific')
bind('kimi.O10.v3 seed.I2.v3','elr_reserve_shutdown0')
bind('claude.O9.v1','evp_avg_penalty evp_nonperformance evp_probability reserve_loc cost_documentation')
bind('qwen.E3.v3','energy_offer10');bind('grok.E8.v3','heatcurve_netgross')
bind('kimi.I3.v3','pf_season_consistency')
# Remove broad-parent category assignments from source records that only express a child domain.
A['pjm:energy_econ_bounds']['evidence']=[e for e in A['pjm:energy_econ_bounds']['evidence'] if e['unit'] not in [doc+'::claude.I12.v3',doc+'::claude.I29.v3']]
bind('claude.I12.v3 claude.I13.v3','energy_limits_order');bind('claude.I29.v3','resource_offer_physical')
bind('gemini.I1.v3','reg_quantity_nonnegative reserve_quantity_nonnegative')
refs('''1:cost_start_formula startup_soak_window startup_nosoak_window startup_temperature
2:cost_noload_formula
3:cost_increment_formula sloped_derivative stepped_difference
4:fcp_current fuel_locational fuel_temporary
5:emission_formula emission_fuel_specific emission_active
6:maintenance_adder maintenance_formats maintenance_variable maintenance_nodouble
7:operating_adder operating_formats operating_variable
8:station_service_cost station_service_rate
9:tax_credit_adjust
10:energy_oc_allowed
11:reg_cap_development reg_margin12
12:reg_mile_development
13,76:reg_heatloss035
14,77:reg_margin12
15,78,104:reg_storage_loss_only
16,79,105:reg_energy_vom0
17:dr_sr_evp evp_product evp_avg_penalty evp_nonperformance evp_probability
18:energy_offer10
19:energy_monotone
20:heatcurve_samples
21:heatcurve_one
22:heatcurve_netgross
23:heatcurve_pf1
24:pf_steam_annual
25:pf_ct_update
26:pf_engineering
27:fcp_nonzero_required
28:fcp_missing
29:fcp_effective
30:fcp_expired
31:fuel_temporary
32:fuel_temp_optout
33:fuel_method12mo
34:fuel_month_review
35:fuel_locational
36:fuel_pipeline_exclude
37:fuel_park_incurred
38:fuel_owned_balance_exclude
39:fuel_intraday_method
40:fuel_illiquid
41:fcp_change_approval
42:fuel_cofire
43:rec_ptc_policy
44,96:emission_active
45:emission_fuel_specific
46:sloped_flag
47:sloped_start0
48:stepped_flag
49:stepped_first_positive
50:cogen_start0 cogen_noload0
51:noload_develop
52:noload_normal_fuel
53:heatcurve_min_points
54,98:maintenance_variable
55:maintenance_nodouble
56:maintenance_shared
57:minor_default_exclusive
58:major10history
59:operating_approval
60:operating_newowner
61:maintenance_format_year
62:maintenance_approved_component
63:operating_format_year
64:operating_approved_component
65:adder_expiry_submission
66:maintenance_config_approval
67:startup_labor
68:maintenance_labor
69:maintenance_history_fixed
70:unit_mature
71:operating_formats
72:operating_monthly_submission
73:operating_transport
74:maintenance_ltsa
75:adder_default_wait
80:reg_only_vom
81,82:cost_adder_increment
83:dr_sr_evp
84:evp_product
85:evp_avg_penalty
86:evp_nonperformance
87:evp_probability
88:elr_reserve_shutdown0
89,90:offer_points_order
91:sloped_derivative
92:stepped_difference
93:cost_basis_consistency
94:pf_method
95:fcp_current fcp_missing
97:maintenance_nodouble operating_nodouble
99:operating_variable
100:maintenance_history_fixed maintenance_format_year operating_format_year fuel_method12mo
101:minor_default_exclusive adder_default_exclusive
102:fuel_cofire emission_fuel_specific
103:reg_offer_nonnegative reg_cap_development reg_mile_development
106:evp_nonnegative
107:cost_documentation''')
reviewed.append(doc)
checkpoint()

select('pjm_m15_clean_part2')
catalog('''
oc_forecast_revenue|12.7|机会成本优化按每组远期节点价与所选小时发电量估计能量收益。
oc_imm_optimization|12.7|IMM在机组有效环境与运行限制下优化各情景净能量收益。
oc_srmc|12.7.4|机会成本计算的短期边际成本包括到厂燃料热耗、排放配额及适用VOM维护FMU费用。
oc_start_block|12.3;12.6|历史区块利润仅在真实新启动区块扣一次启动费，按单位出力口径时除经济最大MW。
oc_start_type|12.3;12.7|机会成本输入对CT/CC采用冷启动费、蒸汽机组采用热启动费。
oc_shadow|12.7.7|IMM机会成本取有效环境或运行限额收紧一个等效小时造成净收益损失的影子价。
oc_rolling_earliest|12.7.7|滚动合规期取时间最早的有效约束影子价。
oc_average3|12.7.7|IMM报价机会成本为三组远期电价和燃料价情景所得机会成本的等权均值。
oc_legacy_floor0|12.3;12.6|历史机会成本最终计算值为负时置零。
oc_environment_eligible|12.1|外部许可规定的环境排放、热输入或运行小时限制可产生合资格机会成本。
oc_equipment_eligible|12.1|有OEM或保险文件支持且限制启动/运行小时的物理设备限制可产生机会成本。
oc_fuel_eligible|12.1|不可抗力导致的燃料供应限制可产生至多一年合资格机会成本。
cost_offer_computed_cap|12.1|卖方可低于计算成本报价，但不得超过按适用方法计算的值。
oc_method_approval|12.2|采用未列出的机组专属机会成本方法须先获PJM/MMU审查批准。
oc_imm_required|12.1|旧12.3至12.6计算器自2020年6月1日暂停，现行适用IMM计算器。
oc_lt_weekly|12.3|旧长期法机会成本至少每七天重算一次。
oc_st_daily|12.6|旧短期法机会成本每日重算。
oc_basis_ratio|12.3|历史小时基差为节点价除西部枢纽价；双零取1、仅枢纽零取空并排除。
oc_basis_average|12.3|峰/谷基差分别对同月有效小时比值取均值，排除空值。
oc_hour_volatility|12.3|历史小时波动因子为该小时节点价除相应月峰/谷平均节点价。
oc_fuel_volatility|12.3|日燃料波动因子为历史当日到厂价除对应月历史均价。
oc_lt_fuelblend|12.3|旧长期法按预计双燃料份额加权远期价格并应用适用日波动与交付调整。
oc_lt_unitcost|12.3|旧长期单位小时运行成本不包含启动费，启动费另在区块利润计入。
oc_outage|12.3|未来计划停运小时从全部三组预测可运行小时中剔除，停运时不可运行。
oc_lt_marginalblock|12.3|旧长期法按达到限额前最后入选最低价值区块的平均利润计算并三年平均。
oc_st_fuel|12.6|旧短期普通分支使用日前燃料价加交付调整，不加日波动。
oc_st_fuel_missing|12.6|旧短期法缺少某日燃料价时沿用前一可用值。
oc_st_fuelblend|12.6|旧短期双燃料分支按对应燃料份额加权价格。
oc_st_contractblend|12.6|旧短期合同燃料和日前价按份额加权并按适用正文规则施加日波动及交付调整。
oc_st_unitcost|12.6|旧短期单位运行成本不含启动费，启动费另计。
oc_st_incremental_hours|12.6|旧短期区块可在价值比较有利时增添连续小时，至多两倍最短运行时间。
oc_st_split_blocks|12.6|达到两倍最短运行时间的相邻区块可拆分，拆分不增加真实启动费用。
oc_st_marginalblock|12.6|旧短期法按限额前最后入选最低价值区块平均利润计算并三年平均。
oc_period|12.7.1|优化与合规期须对应环境许可、OEM/保险规定或获认可的燃料限制期间。
oc_data_update|12.7.8|参与者须定期及按MMU要求提供最新排放、运行小时和启动数据。
oc_emission_estimate|12.7.8|排放数据粒度不足时用实际发电、热耗及排放率估计日排放。
oc_data_missing0|12.7.8|缺最新必要运行/排放数据时不计算机会成本且不得将其计入报价。
oc_documents|12.7|机会成本须提供许可、OEM/保险、运行、燃料及历史等适用支持资料。
oc_start_short|12.7.9|最短运行不超过一小时，只有首小时或首两小时扣启动及运行成本后净收益为正才启动。
oc_start_long|12.7.9|最短运行超过一小时，完整最短运行期扣启动及运行成本后净收益为正才启动。
oc_continue|12.7.9|最短运行后仅本小时或本小时加下一小时净运行收益为正时继续，不再扣启动费。
oc_run_limit|12.7|合规期累计运行小时不得超过适用剩余运行小时限制。
oc_emission_limit|12.7|合规期累计排放不得超过相应污染物剩余许可额度。
oc_heat_limit|12.7|合规期累计热输入不得超过适用剩余热量额度。
oc_fuel_limit|12.7|合规期累计燃料耗用不得超过适用剩余燃料额度。
oc_start_limit|12.7|合规期累计启动事件不得超过适用剩余启动次数限制。
oc_daily_starts|12.7|每日启动次数不得超过批准的日上限。
oc_weekly_starts|12.7|规定周窗口启动次数不得超过批准的周上限。
oc_rolling_limits|12.7|滚动合规限制须对各个对应滚动窗口分别满足。
oc_hist_mapping|12.3;12.7|三组历史时段映射须保持峰谷、工作日周末和节假日对应。
oc_peak_definition|12.3|工作日非NERC假日当地HE0800至2300为峰，其余规定小时为谷。
oc_fuel_weights|12.3;12.6|预计双燃料份额非负且合计为1。
oc_fixed_contract|12.7.3|IMM固定合同燃料价格采用合同常值且不施加波动。
oc_persistent_adjust|12.7.4|符合持续历史非经济运行等条件时IMM可按核准依据调整运行成本和参数。
oc_dualfuel_secondary|12.7|双燃料次要燃料机会成本首日按次要燃料运行最短时长，此后逐日选适用较便宜燃料。
oc_prices_exogenous|12.7|远期节点电价与燃料价是机会成本优化的外生输入。
oc_history_exogenous|12.3;12.7|按历史数据形成的基差及波动因子为情景固定输入。
wind_nofuel|9.1|风电不燃烧燃料，燃料热耗不适用。
wind_pf1|9.1|风电性能因子固定为1。
wind_start_station|9.3|风电启动成本为适用厂用电成本。
wind_noload0|9.4|风电空载成本为零。
wind_maintenance|9.5|风电维护成本为滚动12个月合资格维护费除同期发电MWh。
wind_maint_eligible|9.5|风电维护允许规定大修检查磨损支出，排除资本性项目。
wind_rec_policy|9.2|风电燃料政策须说明REC与PTC的核算处理。
solar_nofuel|10.1|光伏不燃烧燃料，燃料热耗不适用。
solar_pf1|10.1|光伏性能因子固定为1。
solar_fuel0|10.2|光伏燃料成本为零。
solar_start_fuel0|10.3|光伏启动燃料及启动中的总燃料相关成本为零。
solar_noload0|10.4|光伏空载成本为零。
storage_pf1|11.1|电池和飞轮性能因子固定为1，充放电效率另行核算。
storage_start_fuel0|11.3|电池和飞轮启动燃料及启动中的总燃料相关成本为零。
storage_noload0|11.4|电池和飞轮空载成本为零。
storage_charge_cost|11.2|储能燃料成本为按批准政策确定的充电购电成本，使用效率连接充入与放出电量。
storage_efficiency|11.2|储能效率为规定政策期间总发电量除总充电量，方法按政策规定期间保持一致。
storage_efficiency_domain|11.2|有效有损耗循环的储能效率为大于零且不超过1的比例。
storage_operating|11.5|储能合资格运行支出包括适用酸、锂等实际运行替换项目。
storage_maintenance|11.5|储能可列合资格电芯、逆变器及发电侧升压/并网设施等维护费用。
storage_maint_capacity_excl|11.5|可在容量报价回收的储能费用不得再次列能量维护成本。
storage_reg_losses|11.8|储能调频损耗报价取最近168个获接受小时的逐小时节点价乘净耗电量除当小时获接受MW的平均。
storage_reg_heat0|11.8|储能调频非稳态热耗增加项为零。
storage_reg_lowload0|11.8|储能调频低负荷燃料及热耗恶化项为零。
storage_reg_loss_approval|11.8|改变储能调频损耗算法须获PJM和MMU批准。
storage_reg_loss_year|11.8|储能调频损耗算法通常最多每12个月更新一次，政府监管要求例外。
storage_sr_evp|11.7|电池和飞轮同步备用报价成本不得超过公布预期未履约罚额。
storage_reg_positive_denom|11.8|储能调频损耗计算的获接受MW分母须正且来自有效获接受小时。
storage_reg_bound|11.8|储能调频报价MW非负且不超过实际调频能力。
storage_net_consumed_domain|11.8|本模型净消耗方向计量场景下调频净耗电量非负。
volatility_price_domain|12.3|本模型使用同号历史电价且有效均价时小时波动系数非负。
volatility_fuel_domain|12.3|本模型采用非负燃料价与正月均价时日燃料波动系数非负。
forward_fuel_domain|12.7.3|本模型非负实际合同/到厂燃料价场景下远期燃料价格非负。
fmu_adder|12.7.4|满足最近12个月报价受限运行小时份额门槛的资源可列适用FMU加成。
thermal_heat_positive|12.7.4|采用正常燃烧工作段的热电热耗须为正且有限。
renewable_available|9;10|风光实际输出受当时可用自然资源和装机容量限制。
storage_charge_power|11|储能充电功率受零至实际最大充电功率限制。
wind_emission0|9|不燃料风电的直接排放费用为零。
solar_emission0|10|不燃料光伏的直接排放费用为零。
storage_emission0|11|本模型电池飞轮的直接排放费用为零。
emission_price_domain|12.7.4|采用正向费用核算场景下配额价格非负。
''')
groups('''1:oc_forecast_revenue
2:oc_shadow
3:oc_srmc
4:startup_event_cost
6:storage_charge_cost
7:wind_maintenance
9:storage_reg_losses
10:storage_sr_evp evp_product
12:solar_start_fuel0
13:storage_pf1
14:storage_start_fuel0
15:storage_noload0
16:storage_sr_evp
17:storage_reg_losses
18:storage_reg_heat0 storage_reg_lowload0
19:storage_reg_loss_approval storage_reg_loss_year
20:oc_environment_eligible oc_equipment_eligible oc_fuel_eligible
21:cost_offer_computed_cap
22:oc_lt_weekly
23:oc_st_daily
24:oc_fuel_eligible
25:oc_legacy_floor0
26:oc_lt_marginalblock
27:oc_st_marginalblock
28:oc_start_short oc_start_long
29:oc_continue
30:oc_st_split_blocks
31:oc_st_incremental_hours
32:oc_outage
33:oc_basis_ratio
34:oc_basis_average
35:oc_hist_mapping
36:oc_lt_fuelblend oc_st_fuelblend oc_fuel_weights
37:oc_st_contractblend
38:oc_st_fuel
39:oc_lt_unitcost oc_st_unitcost
40:oc_start_block
41:oc_average3
42:oc_data_missing0
43:oc_emission_estimate
44:energy_monotone
45:wind_maintenance wind_maint_eligible
46:storage_maint_capacity_excl
47:wind_rec_policy
48:storage_efficiency
49:oc_peak_definition
50:oc_imm_required
51:oc_method_approval
52:oc_persistent_adjust
53:energy_econ_bounds
54:oc_outage
55:min_up
56:min_down
57:oc_weekly_starts
58:oc_start_limit
59:oc_run_limit
60:oc_heat_limit
61:oc_fuel_weights
62:storage_reg_bound
63:storage_net_consumed_domain
64:volatility_price_domain
66:startup_nonnegative
68:fmu_adder
69:energy_segment_bounds
70:oc_fixed_contract
71:oc_data_missing0 oc_data_update
72:oc_srmc
73:wind_start_station solar_start_fuel0 storage_start_fuel0
74:storage_reg_losses storage_reg_heat0 storage_reg_lowload0
75:oc_shadow oc_average3 oc_lt_weekly oc_st_daily oc_legacy_floor0
76:oc_st_incremental_hours oc_st_split_blocks
77:oc_run_limit oc_emission_limit oc_fuel_limit
78:storage_reg_losses storage_reg_heat0 storage_reg_lowload0
79:energy_monotone
80:storage_maintenance storage_maint_capacity_excl
82:oc_period
83:oc_dualfuel_secondary
84:storage_efficiency storage_reg_loss_approval storage_reg_loss_year
85:oc_hist_mapping
86:wind_maintenance
87:cost_offer_computed_cap
88:oc_srmc
89:storage_reg_losses
90:wind_start_station
92:esr_soc_balance
93:oc_environment_eligible oc_equipment_eligible
94:oc_prices_exogenous
95:oc_history_exogenous
96:min_up
97:min_down
98:solar_fuel0
99:oc_hour_volatility
100:oc_basis_ratio oc_basis_average
101:storage_reg_losses
102:solar_start_fuel0 storage_start_fuel0
103:storage_reg_losses
104:shared_capacity''')
# Explicit technology branches are selected from actual generated text.
pick(5,'wind_noload0',r'wind');pick(5,'solar_noload0',r'solar');pick(5,'storage_noload0',r'batter|flywheel')
pick(5,'cost_noload_formula',r'thermal|conventional|other units|regression')
bind('claude.I18.v3','noload_nonnegative');bind('gemini.O4.optimization_objective..v2','noload_online_cost')
pick(6,'solar_fuel0',r'solar');pick(6,'wind_nofuel',r'Wind.*no fuel|wind.*do not burn|wind.*do not consume|wind.*zero fuel')
pick(6,'wind_rec_policy',r'REC|PTC')
bind('claude.E1.v3','wind_nofuel wind_pf1');bind('claude.E2.v3','solar_nofuel solar_pf1 solar_fuel0')
bind('claude.I28.v3','thermal_heat_positive wind_nofuel solar_nofuel')
bind('grok.E8.v3','wind_nofuel wind_pf1 solar_nofuel solar_pf1 solar_fuel0 solar_start_fuel0 wind_start_station wind_noload0 solar_noload0 storage_noload0')
bind('qwen.E2.v3 kimi.I5.v3 seed.E1.v3','wind_pf1 solar_pf1 storage_pf1')
bind('qwen.E1.v3','wind_nofuel solar_nofuel wind_start_station solar_start_fuel0 storage_start_fuel0')
bind('claude.O8.v3 seed.O5.v3','emission_formula');bind('claude.I9.v3 gemini.E5.v3','oc_emission_limit');bind('claude.I27.v3','emission_price_domain')
bind('claude.O8.v3','wind_emission0 solar_emission0 storage_emission0')
bind('claude.O9.v3','storage_reg_heat0 storage_reg_lowload0')
bind('claude.E8.v3 grok.E6.v3','evp_product')
bind('claude.O2.v3','oc_rolling_earliest oc_imm_optimization');pick(2,'oc_average3',r'three')
pick(2,'oc_legacy_floor0',r'floor|zero')
bind('seed.O13.v3 seed.O13.v1','cost_offer_computed_cap');bind('kimi.O6.v3','oc_dualfuel_secondary')
pick(4,'oc_start_type',r'cold');pick(4,'wind_start_station solar_start_fuel0 storage_start_fuel0',r'wind')
bind('claude.O4.v3','oc_start_block')
bind('claude.O7.v3','wind_maint_eligible storage_maintenance storage_maint_capacity_excl')
bind('grok.E11.v3','oc_st_daily');bind('grok.E5.v3','oc_st_marginalblock oc_legacy_floor0')
bind('claude.E30.v3','oc_st_fuel_missing');bind('grok.E3.v3 grok.E3.v2','oc_start_short oc_start_long oc_continue')
bind('claude.E37.v3','oc_data_update');bind('claude.I14.v3','storage_efficiency_domain')
bind('claude.I20.v3','energy_limits_order');bind('deepseek.I1.v3 kimi.I1.v3','energy_nonnegative')
A['pjm:energy_econ_bounds']['evidence']=[e for e in A['pjm:energy_econ_bounds']['evidence'] if e['unit'] not in [doc+'::claude.I20.v3',doc+'::deepseek.I1.v3',doc+'::kimi.I1.v3']]
bind('deepseek.E2.v3 seed.I3.v3','min_down commit_transition')
bind('claude.I7.v3 gemini.E6.v3 deepseek.I8.v3 kimi.E4.v3','oc_daily_starts');bind('gemini.E6.v3 deepseek.I8.v3 kimi.E4.v3','oc_weekly_starts')
bind('seed.I9.v3','oc_fuel_limit');A['pjm:oc_heat_limit']['evidence']=[e for e in A['pjm:oc_heat_limit']['evidence'] if e['unit']!=doc+'::seed.I9.v3']
bind('claude.I16.v3','volatility_fuel_domain');bind('claude.I17.v3','forward_fuel_domain')
bind('claude.I21.v3','maintenance_nonnegative');bind('claude.I22.v3','operating_nonnegative')
bind('grok.I3.v3 kimi.I2.v3','commit_binary');bind('qwen.I2.v3 deepseek.I2.v3 kimi.E6.v3','commit_transition')
pick(86,'storage_maintenance storage_maint_capacity_excl',r'batter|flywheel|cell repair')
bind('deepseek.I3.v3 seed.I2.v3','ramp');bind('deepseek.I7.v3','renewable_available');bind('seed.I5.v3','storage_charge_power')
bind('deepseek.I6.v3 seed.I4.v3','esr_soc_bounds')
refs('''1:oc_imm_optimization oc_forecast_revenue
2:oc_srmc
3:oc_start_block oc_start_type wind_start_station solar_start_fuel0 storage_start_fuel0
4:storage_charge_cost storage_efficiency
5:storage_operating
6,15:wind_maintenance wind_maint_eligible
7:storage_maintenance storage_maint_capacity_excl
8:storage_reg_losses storage_reg_heat0 storage_reg_lowload0
9,28,80:storage_sr_evp evp_product
10,17:wind_rec_policy
11:wind_nofuel
12:wind_pf1
13:wind_start_station
14:wind_noload0
16:wind_maint_eligible
18:solar_nofuel
19:solar_pf1
20:solar_fuel0
21:solar_start_fuel0
22:solar_noload0
23,82:storage_pf1
24:storage_start_fuel0
25:storage_noload0
26:storage_charge_cost
27:storage_maint_capacity_excl
29:storage_reg_heat0
30:storage_reg_lowload0
31,32:storage_reg_losses
33:storage_reg_loss_approval
34:storage_reg_loss_year
35:oc_environment_eligible oc_equipment_eligible oc_fuel_eligible
36:oc_method_approval
37,72:cost_offer_computed_cap
38:oc_lt_weekly
39:oc_st_daily
40,41:oc_basis_ratio
42,74:oc_basis_average
43:oc_fuel_volatility
44:oc_lt_fuelblend
45:oc_lt_unitcost
46,68:oc_outage
47:oc_lt_marginalblock oc_legacy_floor0
48:oc_st_fuel
49:oc_st_fuel_missing
50:oc_st_fuelblend
51:oc_st_contractblend
52:oc_st_unitcost
53:oc_st_incremental_hours
54:oc_st_split_blocks
55:oc_st_marginalblock oc_legacy_floor0
56:oc_imm_optimization
57:oc_period
58:oc_shadow oc_rolling_earliest
59:oc_average3
60:oc_data_update
61:oc_emission_estimate
62,87:oc_data_missing0
63:oc_documents
64:oc_start_short
65:oc_start_long
66:oc_continue
67:energy_nonnegative startup_nonnegative noload_nonnegative maintenance_nonnegative operating_nonnegative storage_net_consumed_domain
69:energy_econ_bounds
70:oc_run_limit oc_emission_limit oc_heat_limit oc_fuel_limit oc_start_limit
71:oc_rolling_limits oc_rolling_earliest
73:oc_legacy_floor0
75:oc_hist_mapping
76:oc_fuel_weights
77:oc_fixed_contract
78:oc_srmc oc_persistent_adjust
79:storage_reg_positive_denom
81:wind_pf1 solar_pf1
83:storage_efficiency_domain
84:oc_st_incremental_hours oc_st_split_blocks
85:min_up
86:oc_daily_starts oc_weekly_starts''')
reviewed.append(doc)
checkpoint()

# Second pass: split one-sided constraints and product-to-service relations.
def take(old):
 return A.pop('pjm:'+old)
def inherit(new,old,evs=None):
 for an in old['anchors']:
  if an not in A['pjm:'+new]['anchors']:A['pjm:'+new]['anchors'].append(an)
 A['pjm:'+new]['evidence'].extend(old['evidence'] if evs is None else evs)
def drop(key,units):
 us={u if '::' in u else doc+'::'+u for u in units.split()}
 A['pjm:'+key]['evidence']=[e for e in A['pjm:'+key]['evidence'] if e['unit'] not in us]
select('pjm_m11_clean_part1')
catalog('''
reg_upper_space|3.2.6|调频中点以上的适用余量须足够提供全部获配调频MW。
reg_lower_space|3.2.6|调频中点以下的适用余量须足够提供全部获配调频MW。
energy_upper_bound|2.1.5|实际出力不超过在线状态与有效最大容量确定的上界，离线或全停时出力为零。
energy_lower_bound|2.1.5|正常在线出力不低于适用的经济/技术最小出力。
reg_cap_price_nonnegative|3.2.4|调频容量报价价格非负。
reg_mile_price_nonnegative|3.2.4|调频里程报价价格非负。
reg_bilat_value|3.9.1|调频物理双边合同的收入或支出由双方约定的价格和交割量确定。
reg_communication|3.2.1|提供调频须保持接收PJM控制信号及传送数据所需通信。
reg_qualified|3.2.1|只有具有效调频资格的资源可以获得调频分配。
''')
old=take('reg_symmetric_headroom')
upper_only={'pjm_m11_clean_part1::gemini.E1.v3','pjm_m11_clean_part1::deepseek.I6.v3','pjm_m11_clean_part2::claude.I10.v3','pjm_m15_clean_part1::seed.I3.v3'}
lower_only={'pjm_m11_clean_part1::gemini.E2.v3','pjm_m15_clean_part1::seed.I4.v3'}
for e in old['evidence']:
 u=e['unit']
 if u=='pjm_m11_clean_part1::claude.I18.v3':bind(u,'reg_limit_intersection reg_quantity_nonnegative')
 else:
  if u not in lower_only:inherit('reg_upper_space',old,[e])
  if u not in upper_only:inherit('reg_lower_space',old,[e])
old=take('energy_econ_bounds')
upper_only={'pjm_m15_clean_part2::claude.I1.v3','pjm_m15_clean_part2::gemini.I2.v3','pjm_m15_clean_part2::qwen.I1.v3'}
lower_only={'pjm_m11_clean_part1::claude.I6.v3','pjm_m15_clean_part2::claude.I2.v3'}
for e in old['evidence']:
 if e['unit'] not in lower_only:inherit('energy_upper_bound',old,[e])
 if e['unit'] not in upper_only:inherit('energy_lower_bound',old,[e])
old=take('reg_offer_nonnegative')
for e in old['evidence']:
 u=e['unit']
 if u=='pjm_m11_clean_part1::gemini.I1.v3':bind(u,'reg_quantity_nonnegative');continue
 if u!='pjm_m15_clean_part1::claude.I19.v3':inherit('reg_cap_price_nonnegative',old,[e])
 if u!='pjm_m15_clean_part1::claude.I18.v3':inherit('reg_mile_price_nonnegative',old,[e])
 if u.startswith('pjm_m11_clean_part1'):bind(u,'reg_quantity_nonnegative')
refs('106:energy_upper_bound energy_lower_bound reg_limit_intersection reserve_award_bound')
r=S['references'][doc+'::R009']['unit'];drop('reg_bilateral',r);bind(r,'reg_bilat_value')
# A name-only nonnegative adder output expresses the domain, not every cap branch.
define('increment_adder_nonnegative','增量报价的可选加成以非负金额表示。','2.9','pjm_m15_clean_part1')
drop('cost_adder_increment','pjm_m15_clean_part1::claude.I25.v3');bind('pjm_m15_clean_part1::claude.I25.v3','increment_adder_nonnegative')
# Source-level identity of the six specific substitution relations.
select('pjm_m11_clean_part2')
for key,txt in [('sr_to_sr','同步备用产品满足同步备用服务'),('sr_to_primary','同步备用产品可满足一次备用服务'),('sr_to_30','同步备用产品可满足三十分钟备用服务'),('nsr_to_primary','非同步备用产品可满足一次备用服务'),('nsr_to_30','非同步备用产品可满足三十分钟备用服务'),('sec_to_30','二级备用产品可满足三十分钟备用服务')]:define(key,txt,'4.3;4.4')
for oldkey,newkeys in [('sr_service_scope',['sr_to_sr','sr_to_primary','sr_to_30']),('nsr_service_scope',['nsr_to_primary','nsr_to_30']),('sec_service_scope',['sec_to_30'])]:
 old=take(oldkey)
 for e in old['evidence']:
  u=e['unit'];short=u.split('::')[1]
  # Claude separately parsed each service requirement, so do not infer other layers.
  if short in ['claude.E19.v3','claude.E22.v3']:chosen=[k for k in newkeys if k=='sr_to_sr']
  elif short in ['claude.E20.v3','claude.E23.v3']:chosen=[k for k in newkeys if k.endswith('_primary')]
  elif short in ['claude.E21.v3','claude.E24.v3']:chosen=[k for k in newkeys if k.endswith('_30')]
  else:chosen=newkeys
  for k in chosen:inherit(k,old,[e])
A['pjm:sr_response10']['statement']='同步备用须在调用后十分钟内全部转为能量或适用负荷削减。'
A['pjm:nsr_response10']['statement']='非同步备用须在调用后十分钟内全部转为能量。'
# Splitting capacity-domain versus actual parameter values avoids domain double counts.
old=take('startup_time_nonnegative')
define('startup_time_nonnegative','实际启动与转换所需时长非负。','4.2.2')
define('notification_time_nonnegative','通知准备所需时长非负。','4.2.2')
inherit('startup_time_nonnegative',old);inherit('notification_time_nonnegative',old)

# Import separately reviewed M10/M12 atoms, with explicit source-rule aliases.
parent=json.loads((P/'pjm_parent_union_review.json').read_text())
assert parent['status']=='complete'
alias={
 'm10_da_revenue':['da_energy'],'m10_rt_revenue':['rt_deviation'],
 'm10_sr_revenue':['da_sr_pay','rt_sr_pay'],'m10_nsr_revenue':['da_nsr_pay','rt_nsr_pay'],'m10_sec_revenue':['da_sec_pay','rt_sec_pay'],
 'm10_reg_revenue':['reg_cap_revenue'],'m10_variable_cost':['energy_variable_cost'],
 'm10_no_load_cost':['noload_online_cost'],'m10_startup_cost':['startup_event_cost'],
 'm10_sr_online':['sr_online'],'m10_sr_ten':['sr_response10'],'m10_nsr_offline':['nsr_offline'],'m10_nsr_ten':['nsr_response10'],'m10_sec_thirty':['sec_response30'],
 'm10_sr_hierarchy':['sr_to_sr','sr_to_primary','sr_to_30'],'m10_nsr_hierarchy':['nsr_to_primary','nsr_to_30'],'m10_sec_hierarchy':['sec_to_30'],
 'm10_energy_nonnegative':['energy_nonnegative'],'m10_energy_offer_nonnegative':['energy_nonnegative'],'m10_reserve_nonnegative':['reserve_quantity_nonnegative'],'m10_reg_nonnegative':['reg_quantity_nonnegative'],
 'm10_online_capacity':['energy_upper_bound'],'m10_minimum_output':['energy_lower_bound'],
 'm10_actual_ramp':['ramp'],'m10_minimum_up':['min_up'],'m10_minimum_down':['min_down'],'m10_commit_transition':['commit_transition'],
 'm10_physical_shared_capacity':['shared_capacity'],'m10_offer_monotonic':['energy_monotone'],'m10_cleared_segments':['energy_segment_sum'],
 'm10_reg_boundary':['reg_boundary'],'m10_startup_nonnegative':['startup_nonnegative'],'m10_no_load_nonnegative':['noload_nonnegative'],'m10_notification_nonnegative':['notification_time_nonnegative'],
 'm12_reg_opportunity':['reg_loc'],'m12_reg_offer_cost':['reg_cap_cost'],
 'm12_reg_upper_space':['reg_upper_space'],'m12_reg_lower_space':['reg_lower_space'],
 'm12_cert_two':['reg_initial_tests'],'m12_disqualify':['reg_perf40'],
 'm12_score_domain':['reg_score_range'],'m12_reg_online':['reg_online_service'],
 'm12_reg_bilateral':['reg_bilat_value'],
 'm12_sr_headroom':['sr_online_cap'],'m12_nsr_capability':['nsr_offline_cap'],
}
special={'m12_telemetry_control','m12_reg_qualified','m10_sec_increment','m12_reg_economic_order'}
for a in parent['atoms']:
 key=a['id'].split(':',1)[1]
 if key in special:continue
 if key in alias:
  for target in alias[key]:inherit(target,a)
 else:
  assert a['id'] not in A,a['id']
  A[a['id']]=a
select('pjm_m12_clean')
for a in parent['atoms']:
 key=a['id'].split(':',1)[1]
 if key=='m12_reg_economic_order':
  for target in ['reg_aso_merit','reg_merit_loc']:inherit(target,a)
 elif key=='m10_sec_increment':
  for e in a['evidence']:
   inherit('sec_online_cap',a,[e])
   if e['unit']=='pjm_m10_clean::kimi.I8.v3':inherit('sec_offline_cap',a,[e])
 elif key=='m12_reg_qualified':
  for e in a['evidence']:
   inherit('reg_qualified',a,[e])
   if e['unit'].endswith(('claude.I6.v3','seed.I12.v3')):inherit('reg_cert_limit',a,[e])
 elif key=='m12_telemetry_control':
  for e in a['evidence']:
   short=e['unit'].split('::')[1]
   if short in ['qwen.E10.v3','gpt.I8.v3']:inherit('reg_agc',a,[e])
   if short in ['grok.I4.v3','deepseek.I16.explicit_and_implicit_constraints..v3','gpt.I8.v3']:inherit('reg_telemetry',a,[e])
   if short in ['deepseek.I16.explicit_and_implicit_constraints..v3','gpt.I3.v3','gpt.I8.v3']:inherit('reg_communication',a,[e])
# Link M11 qualifications to the independently parsed status requirement, not to unrelated criteria.
select('pjm_m11_clean_part1')
refs('''53:reg_qualified
81,114:reg_qualified
111:reg_qualified''')
bind('grok.E6.v3 qwen.E3.v3 seed.E7.v3','reg_qualified')
reviewed[:]=list(dict.fromkeys(reviewed+parent['reviewed_documents']))
notes.extend([
 '跨册按同一具体规则合并，例如历史调频绩效40%、能量日前/实时偏差结算、物理容量、最短运行/停机、非递减能量曲线；不以旧GPT匹配图求传递闭包。',
 '复合备用产品替代关系拆成六项 SR→SR/Primary/30分钟、NSR→Primary/30分钟、Secondary→30分钟；单个服务需求输出只提供实际表达的对应关系。',
 '上、下调频余量及能量出力上下限分别登记；仅表达上界的输出不被计为下界证据。',
 'M10/M12一般调频收益只并入容量价值规则，未据此推断里程结算；一般备用收益按其明确产品及通用市场适用范围并入对应日前/实时规则。',
 '前两轮更早正确版本使用其本版本实际表达登记；原始人工标签和轮次未修改。',
])
checkpoint()

# Final source-boundary corrections agreed with the coordinating reviewer.
select('pjm_m11_clean_part1')
catalog('''
energy_offer_quantity_nonnegative|2.1|尚未出清的能源申报数量或报价段数量非负。
energy_schedule_nonnegative|2.1.4|日前已排程或出清的发电供应量非负。
''')
A['pjm:energy_nonnegative']['statement']='实际单向发电出力为非负数量；未出清申报量与日前排程量另行登记。'
pa=next(a for a in parent['atoms'] if a['id']=='pjm:m10_energy_offer_nonnegative')
actual={e['unit'] for a in parent['atoms'] if a['id']=='pjm:m10_energy_nonnegative' for e in a['evidence']}
for e in pa['evidence']:
 inherit('energy_offer_quantity_nonnegative',pa,[e])
 if e['unit'] not in actual:drop('energy_nonnegative',e['unit'])
bind('grok.I1.v3 gpt.I1.v3','energy_offer_quantity_nonnegative')
bind('claude.I1.v3 deepseek.I1.v3 gpt.I1.v3','energy_schedule_nonnegative')
drop('energy_nonnegative','claude.I1.v3 grok.I1.v3')
select('pjm_m11_clean_part2')
bind('grok.I1.v3 kimi.I1.v3','energy_offer_quantity_nonnegative')
drop('energy_nonnegative','kimi.I1.v3')
# Grok's generic cleared-quantity scope includes scheduled quantities, not actual dispatch.
bind('grok.I1.v3','energy_schedule_nonnegative');drop('energy_nonnegative','grok.I1.v3')
drop('energy_nonnegative','pjm_m15_clean_part1::claude.I13.v3')
A['pjm:reg_loc']['statement']='调频LOC/机会损失按因提供调频而放弃的净能量收益测算；实际信用资格另依专门规则。'
# The range was split after reviewing the members that express only a lower bound.
catalog('''
sr_offer_cap|4.2.2|同步备用须采用成本型报价，报价不超过预期同步备用未履约罚额。
sr_offer_nonnegative|4.2.2|同步备用报价价格不得为负。
sr_offer_price_field|4.2.2|资源可申报以美元/MWh表示的同步备用报价价格。
''')
old=take('sr_offer_range')
only_nonnegative={'pjm_m11_clean_part2::gemini.E6.v3','pjm_m11_clean_part2::kimi.I2.v3','pjm_m11_clean_part2::gpt.E19.v3'}
only_cap={'pjm_m11_clean_part2::gemini.E5.v3'}
only_field={'pjm_m11_clean_part2::gpt.E17.v3'}
for e in old['evidence']:
 if e['unit'] in only_field:inherit('sr_offer_price_field',old,[e]);continue
 if e['unit'] not in only_nonnegative:inherit('sr_offer_cap',old,[e])
 if e['unit'] not in only_cap:inherit('sr_offer_nonnegative',old,[e])
old=take('reserve_offer_nonnegative');inherit('sr_offer_nonnegative',old)
# TFRC is an explicitly parsed self-contained source formula, not a generic consistency rule.
select('pjm_m15_clean_part1')
define('tfrc_formula','每MMBtu的燃料相关总成本为基础燃料、排放配额及以同一单位计的适用维护和运行成本之和。','2.2.3')
drop('cost_basis_consistency','claude.E12.v3');bind('claude.E12.v3','tfrc_formula')
# Do not promote a nonnegative thermal cost parameter into a complete cost formula.
drop('cost_noload_formula','pjm_m15_clean_part2::claude.I18.v3')
# A daily/weekly limit does not assert another independent whole-compliance-period limit.
for u in ['claude.I7.v3','gemini.E6.v3','deepseek.I8.v3','kimi.E4.v3']:
 drop('oc_start_limit','pjm_m15_clean_part2::'+u)
notes.extend([
 '报价量、日前排程量与实际出力量的非负域分别登记；不以总称覆盖未表达的其他数量对象。',
 '同步备用报价非负与预期处罚成本上限分开；仅给非负约束的解析不获上限规则覆盖。',
 '调频LOC在此登记机会损失测算，不能由此推断所有资源必然获得同额信用；相关资格与零信用条件独立登记。',
])
# M12 Claude explicitly indexes reserve receipts by T^{RT}; do not give it DA evidence.
for key,u in [('da_sr_pay','pjm_m12_clean::claude.O4.v3'),('da_nsr_pay','pjm_m12_clean::claude.O5.v3'),('da_sec_pay','pjm_m12_clean::claude.O6.v3')]:
 drop(key,u)
# Explicit formula parts in GPT's quantity domain include fuel and allowance input domains.
bind('pjm_m15_clean_part2::gpt.I1.v3','reg_quantity_nonnegative forward_fuel_domain emission_price_domain oc_legacy_floor0')
# Final schema/label/version audit, including earlier-round-only content versions.
for aid,a in list(A.items()):
 if not a['evidence']:del A[aid]
for a in A.values():
 for e in a['evidence']:
  u=S['units'][e['unit']]
  assert u['market']=='pjm'
  assert set(e['rounds']) <= {i['round'] for i in u['instances']}
  assert all(i['check_label']=='yes' for i in u['instances'])
all_pjm={u for u,x in S['units'].items() if x['market']=='pjm'}
covered={e['unit'] for a in A.values() for e in a['evidence']}
assert covered==all_pjm,(len(all_pjm-covered),sorted(all_pjm-covered))
checkpoint('complete')
# Compact local audit for the parent reviewer; denominator includes only round 3 evidence.
fixed=[a for a in A.values() if any(3 in e['rounds'] for e in a['evidence'])]
print('FIXED_DENOMINATOR',len(fixed))
for model in ['gpt','claude','gemini','grok','qwen','deepseek','kimi','seed']:
 print(model,[sum(any(S['units'][e['unit']]['model']==model and r in e['rounds'] for e in a['evidence']) for a in fixed) for r in [1,2,3]])
