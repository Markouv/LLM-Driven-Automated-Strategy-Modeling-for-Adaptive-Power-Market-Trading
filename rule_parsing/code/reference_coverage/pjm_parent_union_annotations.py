"""Explicit atomization of M10 and M12; merged and deduplicated with other PJM manuals."""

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

import json,re
Path = _workspace.WorkspacePath
B=_workspace.WorkspacePath(_workspace.resolve_path('code/rule_parsing/results/coverage/current'))
S=json.loads((B/'source_instances.json').read_text());U=S['units']
G=json.loads((B/'source_groups.json').read_text())
A={};doc='';prefix=''
def select(d,p):
 global doc,prefix
 doc=d;prefix=p
def catalog(table):
 for line in table.strip().splitlines():
  key,clause,statement=line.split('|',2)
  aid='pjm:'+prefix+key
  A[aid]={'id':aid,'statement':statement,'anchors':[{'document':doc,'clause':clause}],'evidence':{}}
def bind(units,keys,reason='Actual generated content expresses this specific source rule.'):
 if isinstance(units,str):units=units.split()
 if isinstance(keys,str):keys=keys.split()
 for uid in units:
  if '::' not in uid:uid=doc+'::'+uid
  if uid not in U and uid+'.v3' in U:uid+='.v3'
  assert uid in U,uid
  for key in keys:
   aid=key if key.startswith('pjm:') else 'pjm:'+prefix+key
   assert aid in A,aid
   A[aid]['evidence'][uid]={'unit':uid,'rounds':sorted({i['round'] for i in U[uid]['instances']}),'reason':reason}
def group(n,keys,exclude=()):
 g=G[doc+f'::S{n:03d}'];bind([u for u in g['units'] if u.split('::')[1] not in exclude],keys,'Actual generated content reviewed within retrieval group; '+g['reason'])
def groups(table):
 for line in table.strip().splitlines():
  n,keys=line.split(':',1);group(int(n),keys)
def refs(table):
 for line in table.strip().splitlines():
  ns,keys=line.split(':',1)
  for n in ns.split(','):bind(S['references'][doc+f'::R{int(n):03d}']['unit'],keys,'GPT record split by explicitly expressed source provisions.')
def pick(n,keys,pattern):
 g=G[doc+f'::S{n:03d}'];us=[u for u in g['units'] if re.search(pattern,json.dumps(U[u]['generated'],ensure_ascii=False),re.I)]
 assert us,(doc,n,pattern)
 bind(us,keys,'Specific generated branch reviewed; '+g['reason'])

select('pjm_m10_clean','m10_')
catalog('''
da_revenue|1.3; M11 2.1.4|日前实际出清电量按同节点日前价格结算能源收入。
rt_revenue|1.3; M11 2.1.5|实际相对日前计划的偏差电量按同节点实时价结算。
sr_revenue|3.1.1; M11 4.8|同步备用合资格获配容量按适用备用单价与时长估算收益。
nsr_revenue|3.1.1; M11 4.8|非同步备用合资格获配容量按适用备用单价与时长估算收益。
sec_revenue|3.1.1; M11 4.8|二级备用合资格获配容量按适用备用单价与时长估算收益。
reg_revenue|4.1; M11 3.10|获配或合资格调频容量乘有效单位收益计调频市场价值；自安排不当然同价支付。
variable_cost|1.3; M15 1.7.4|实际发电电量承担机组可变生产成本，未调用备用不作为发电量。
no_load_cost|1.3|空载费按机组实际在线时长计入成本。
startup_cost|1.3|启动费按每次实际启动事件计入成本。
outage_opportunity|2.2.2; 2.3.2; 2.4|停运失去的预期售电毛收入可作为内部机会成本，不是规则规定的罚款。
bilateral_value|1.3; Bilateral Transaction Inputs|双边合同量乘约定价表示对应交割合同的价值。
peak_start|1.4.1|高峰月通知加启动时间上限为六天，超过时归强迫停运至可满足。
ready_call|1.4|已经就绪的资源获调用后须在48小时内上线，否则列强迫停运。
miss_target|1.4.1; 1.4.2|资源错过已排程上线目标时列为强迫停运。
planned_lead|2.2.1|计划停运初次申请应至少提前30个运行日申报。
peak_no_planned|2.2|计划停运不得安排在第24至36个星期三所在的规定高峰检修季。
planned_extension_peak|2.2; 2.2.3|计划延期不得跨入高峰检修季，跨入部分按强迫停运处理。
planned_extension_lead|2.2.3|计划延期须在现行批准结束前至少48小时申请，逾期可按适用情景转强迫。
planned_recall|2.2.2|因备用或可靠性撤销计划停运批准时，至少提前24小时通知。
forced_before_planned|2.2.2|计划停运前已有强迫故障，须修复原故障后才切换到计划类别。
maintenance_nine|2.3|高峰季同一维修作业的连续停运累计不超过九天，不能拆接续工单规避。
maintenance_not_extend|2.3|维修工单不得用来延长同一计划停运超过批准结束时点。
maintenance_lead|2.3.2|维修停运通常至少提前三天申报，不足三天进入人工评估而非自动批准。
maintenance_recall|2.3.2|撤销进行中的维修停运时至少提前72小时通知，并须在通知后72小时内可用，否则余段转强迫。
maintenance_extension|2.3.3|维修延期须在最近获批结束前申报，逾期延期转强迫停运。
forced_notice|2.4|已知将发生强迫停运须尽早且在一小时内通知；故障须及时报工单。
forced_return_info|2.4|强迫停运后尽快提供预计返回日期和原因，未知返回时间可先报未知后更新。
ticket_start|2.1.1|预计停运开始后一小时内须在eDART激活开始记录。
ticket_end|2.1.1|实际停运结束后一小时内须完成eDART结束记录。
outage_report|2.1|达不到适用可报告MW的全部或部分限制须报eDART，离线和未经济调度也适用。
report_exception|2.1|无日前必须报价义务、标记不可用但被调仍能达到全部可报告MW者，可免报eDART。
called_underreport|2.1|被调后不上线或达不到可报告MW须报强迫停运。
ambient_negative|2.1|预计能力超过可报告MW时以负降容的维修类Ambient Air工单表示。
ambient_no_overlap|2.1|同一资源负Ambient Air工单不能与正降容工单同时生效。
deactivate_cancel|2.1|退役请求后七日内取消退役日后已获批的停运工单，适用例外除外。
deactivate_end|2.1|退役请求后七日内把活动工单结束时刻截至退役日或更早，适用例外除外。
offer_lock|1.4|启动预警程序实际排程后，对应运行日报价锁定。
planned_no_offer|2.2.2|获批计划停运的不可用容量不得售能、提供服务或履约。
maintenance_no_offer|2.3.2|获批维修停运的不可用容量不得售能、提供服务或履约。
forced_no_offer|2.4|获确认强迫停运的不可用容量不得售能、提供服务或履约。
sr_online|3.1.1|同步备用由已电气同步在线资源提供。
sr_ten|3.1.1|同步备用须能在调用后十分钟内全部兑现。
nsr_offline|3.1.1|非同步备用由尚未电气同步的资源提供。
nsr_ten|3.1.1|非同步备用须能在启动调用后十分钟内全部兑现。
sec_thirty|3.1.1|二级备用须在调用后10至30分钟窗口内可兑现。
sr_hierarchy|3.1.1|同步备用产品可同时满足同步、一级应急和三十分钟服务。
nsr_hierarchy|3.1.1|非同步备用产品可同时满足一级应急和三十分钟服务。
sec_hierarchy|3.1.1|二级备用产品仅满足三十分钟服务。
primary_ten|3.1.1|一级应急备用服务可由在线或离线十分钟可响应资源满足。
thirty_service|3.1.1|三十分钟备用服务可由在线或离线三十分钟可响应资源满足。
bilateral_report|1.3; Bilateral Transaction Inputs|跨越下一运行日的双边交易须报送规定的详细资料。
gateway_status|Bilateral Transaction Inputs; 2.1|全部或部分不可用时须在Markets Gateway准确反映资源状态。
new_offer_data|1.3|新发电资源须提交适用的Offer Data信息。
startup_fee_data|1.3|资源须向PJM报送启动费用。
no_load_fee_data|1.3|资源须向PJM报送空载费用。
outage_approval|2.1; 2.2.1; 2.3.1|计划和维修停运须经PJM批准，未获批准不得视为已获批停运。
rampdown_ticket|2.1|多日降载进入计划停运时须报维修工单，并按首日预期降容及后续进度更新。
rampup_ticket|2.1|逐步恢复满载时须定期按恢复进度更新工单降容量。
commonmode_report|2.1|共同设备的一项故障可使多资源一分钟内停运时，须口头和eDART双重通知。
external_outage|2.1|输电或管道造成发电不可用须按受限期报工单，突发外部故障归强迫，其他依有效申报类别。
offpeak_notification|1.4.2|非高峰月延长通知时间必须反映实际物理准备时间。
offpeak_response|1.4.2|非高峰月获调用后须在通知加启动时间与六天的较短期限内响应。
energy_nonnegative|1.3; 2.1（隐式数量域）|分方向的实际发电量取非负值。
energy_offer_nonnegative|1.3（隐式数量域）|分段能源申报数量取非负值。
reserve_nonnegative|3.1.1（隐式数量域）|分产品备用申报或提供数量取非负值。
reg_nonnegative|4.1（隐式数量域）|调频申报或提供容量取非负值。
online_capacity|1.4; 2.1（设备可行域）|离线或全停机组输出为零，在线输出不超过有效可用容量。
minimum_output|1.4（设备可行域）|正常在线机组输出不低于适用最小稳定出力。
actual_ramp|1.4; M11 2.5.3.1|相邻调度出力变化须满足机组的适用升降速率。
minimum_up|1.4; M11 9.1|启动后须满足机组最短连续运行时间。
minimum_down|1.4; M11 9.1|停机后须满足机组最短连续停机时间。
commit_transition|1.4; 2.6（状态恒等式）|启动、停机事件与相邻在线状态变化保持一致。
online_other_dispatch|1.4; 2.6|在线状态也可来自市场出清、自安排或其他调度，不仅来自启动预警调用。
outage_exclusive|2.1; 2.2.2; 2.3.1|同一不可用容量同一时刻只按适用的一种停运类型记录。
physical_shared_capacity|2.1; 3.1.1; 4.1|同时承诺的实际能量、备用和调频占用不得超过当期可用容量，兼容层级同一MW不重复相加。
offer_monotonic|1.3; M15 1.7.1|有效分段供给报价按输出增加非递减排列。
cleared_segments|1.3; M11 2.1.4|资源日前总出清数量等于其各互不重叠入选报价段之和。
bilateral_nonnegative|Bilateral Transaction Inputs（数量域）|单向合同交割数量取非负值，净交换另行编码。
reduction_domain|2.1（降容域）|普通降容数量在零与可报告容量之间，负环境工单作为明确例外。
reg_boundary|4.1|调频资源须位于PJM的电气计量边界内。
startup_nonnegative|1.3（成本域）|启动费作为正向成本金额取非负值。
no_load_nonnegative|1.3（成本域）|空载费作为正向成本金额取非负值。
notification_nonnegative|1.4（时间域）|通知准备时长取非负值。
early_return_estimate|2.2.2|计划停运的提前返回时长须是非负且反映实际情况的参考估计。
sec_increment|3.1.1; M11 4.2.5|二级备用计三十分钟可达能力中尚未计入十分钟备用的增量，并受余量限制。
readiness_deadline|1.4|预警后须在通知加启动与六天的较小值减48小时内达到就绪。
ambient_positive|2.1|纯环境降容一经识别须报非计划Ambient Air工单，预计降容取当日最严格限制。
ambient_update|2.1|环境工单降容量须定期更新，尤其临近高峰时。
informational_zero|2.1|无MW损失的运行信息通过零降容信息性维修工单记录。
prestart_revision|2.1.1|停运开始前可按工单类型规定修改日期和降容量。
active_update|2.1.1|活动工单的降容量或预计返回时间变化时须更新。
no_retroactive_event|2.1.1|未经事先有效安排批准、且已结束的停运不得事后补录。
no_retroactive_mw|2.1.1|已完成工单的历史降容量不得追溯修改。
end_scheduled|2.6|已被PJM或自行排程的资源在完工且并网时结束停运。
end_unscheduled|2.6|未排程资源在完工且具备被调用后启动能力时结束停运。
major_work_partial|2.6|重大工作后经PJM同意可保留部分降容工单并随输出恢复而下调降容量。
outage_reliability|2.1; 2.2.2; 2.3.2|停运审批或撤回以备用充足性和系统可靠性评估为条件。
reg_headroom|4.1; M12 4.3.1|调频须在运行点上下两个方向保留可实现的完整调节空间。
reg_ramp|4.1; M12 4.3.1|调频获配容量须在规定响应时间内由实际爬坡能力兑现。
conditional_forced_cost|1.4; 2.2.3; 2.3.2|企业可用外部给定的适用单位损失估计强迫/违规状态内部成本；M10不规定统一罚率。
available_derate|2.1|当期可用容量由适用可报告基准结合有效工单及物理降额确定，不重复扣减。
outage_reschedule_cost|2.2.2; 2.3.2|停运因可靠性重排造成的经济影响可按企业实际损失估计为内部成本。
status_exclusive|1.4; 2.1; 2.6（状态域）|非部分的在线、准备和全停等离散运行状态在同一时点互斥。
outage_time_order|2.2; 2.3（时间域）|持续停运的预计结束时刻不早于其开始时刻。
bilateral_capacity|1.3; Bilateral Transaction Inputs|须本机物理履约的合同量受扣除其他同期不重复占用后的可用能力限制。
forecast_conversion|2.2.1|预测计划停运在开始日前30天自动转为计划类别。
maintenance_monday|2.3.1|维修分类要求当前能力能持续到对应周一08:00以后，周内与周末申请参照周一不同。
forced_before_maintenance|2.3.1|维修窗口前的强迫故障在故障部件修复前持续记作强迫停运。
maintenance_cancel|2.3.2|维修取消或撤回状态持续至PJM重新允许批准的通知。
denied_resubmit|2.2.1; 2.3.1|被拒停运方案须重排并重新送审，不得视为已批准。
report_capacity|2.1 table|普通容量资源的eDART可报告MW为自有ICAP的承诺与可用部分之和。
report_energy|2.1 table|能量、储能、风光资源可报告MW取铭牌与MFO较小值并考虑物理降容。
report_inbound|2.1 table|动态转入PJM的资源有容量承诺时按承诺ICAP报送，无承诺不需按该分支报告。
report_outbound|2.1 table|PJM内部动态转出资源按全铭牌并考虑物理降容报送。
report_microgrid|2.1 table|微网和部分表后资源以铭牌减全年最大预期自供负荷并考虑降容确定可报告MW。
report_hybrid_inverter|2.1 table|混合资源逆变器组件按组件铭牌并考虑物理降容确定可报告MW。
report_hybrid_noninverter|2.1 table|混合资源非逆变器组件按自有ICAP的承诺与可用部分之和报送。
''')
groups('''
1:da_revenue
4:reg_revenue
5:variable_cost
6:no_load_cost
7:startup_cost
8:outage_opportunity
9:bilateral_value
10:peak_start
11:ready_call
12:miss_target
13:planned_lead
14:peak_no_planned
15:planned_extension_peak
16:planned_extension_lead
17:planned_recall outage_reliability
18:forced_before_planned
19:maintenance_nine
20:maintenance_not_extend
21:maintenance_lead
22:maintenance_recall
23:maintenance_extension
24:forced_notice
25:ticket_start
26:ticket_end
27:outage_report
28:ambient_no_overlap
29:deactivate_cancel deactivate_end
30:offer_lock
33:nsr_offline nsr_ten
36:bilateral_report
37:gateway_status
39:outage_approval outage_reliability
41:rampup_ticket
42:commonmode_report
43:external_outage
44:offpeak_response
47:actual_ramp
48:minimum_up
49:minimum_down
51:outage_exclusive
53:physical_shared_capacity
54:offer_monotonic
55:cleared_segments
56:bilateral_nonnegative
58:reduction_domain
59:reg_boundary
62:sec_increment sec_thirty
63:readiness_deadline
64:startup_cost no_load_cost
65:bilateral_report
66:outage_approval
67:ready_call
68:miss_target
69:outage_report
71:commonmode_report
72:informational_zero
74:no_retroactive_event no_retroactive_mw
75:end_scheduled end_unscheduled major_work_partial
76:outage_reliability
77:rt_revenue
78:reg_revenue
79:offer_lock
80:reg_ramp
81:planned_lead maintenance_lead
82:forced_before_planned
83:conditional_forced_cost
85:maintenance_not_extend
86:sec_increment
88:variable_cost startup_cost no_load_cost
89:outage_reschedule_cost
90:miss_target ready_call maintenance_recall
91:planned_extension_lead
92:forced_before_planned
93:maintenance_lead
94:maintenance_extension
95:status_exclusive outage_exclusive
96:outage_time_order
97:bilateral_capacity
98:miss_target ready_call maintenance_recall
''')
group(2,'rt_revenue',exclude=('claude.I17.v3',))
bind('claude.I17','rt_revenue')
bind('gemini.O1 grok.O1','da_revenue')
bind('grok.O1','sr_revenue nsr_revenue sec_revenue reg_revenue')
group(3,'sr_revenue nsr_revenue sec_revenue',exclude=('deepseek.O3.v3','deepseek.O4.v3','deepseek.O5.v3'))
bind('deepseek.O3','sr_revenue');bind('deepseek.O4','nsr_revenue');bind('deepseek.O5','sec_revenue')
bind('grok.I4','offpeak_response ready_call')
bind('grok.E28','forecast_conversion')
bind('kimi.E5 seed.E5','planned_extension_peak')
bind('grok.E39','forced_return_info')
bind('seed.E16','report_exception called_underreport')
bind('grok.E14 seed.E17','ambient_negative')
bind('claude.E21 seed.E17','ambient_positive')
bind('grok.I7','ambient_update')
bind('seed.I9','reduction_domain outage_exclusive')
group(31,'planned_no_offer maintenance_no_offer forced_no_offer',exclude=('grok.E30.v3','grok.E36.v3','grok.E40.v3'))
bind('grok.E30','planned_no_offer');bind('grok.E36','maintenance_no_offer');bind('grok.E40','forced_no_offer')
bind('grok.I2 grok.I8','gateway_status');bind('grok.I8','outage_report')
group(32,'sr_online',exclude=('seed.I111.v3',))
group(32,'sr_ten',exclude=('claude.I12.v3','qwen.I2.v3','deepseek.I5.v3'))
bind('seed.I111','nsr_ten sec_thirty reg_ramp');bind('grok.E43','sr_hierarchy')
bind('grok.E44','nsr_hierarchy')
group(34,'sec_thirty',exclude=('deepseek.E17.v3','deepseek.E20.v3'))
bind('deepseek.E17','thirty_service');bind('deepseek.E20 grok.E45 kimi.E12 kimi.E12.v2','sec_hierarchy')
bind('claude.E28 deepseek.E16','primary_ten');bind('claude.E29','thirty_service')
bind('claude.E30','sr_hierarchy nsr_hierarchy sec_hierarchy')
bind('deepseek.I17','sr_ten nsr_ten sec_thirty')
bind('claude.E33 grok.E2','new_offer_data');bind('claude.E33 grok.E3','startup_fee_data no_load_fee_data')
group(40,'rampdown_ticket',exclude=('deepseek.I13.v3',));bind('grok.E16 deepseek.I13','rampup_ticket')
bind('claude.E40','offpeak_notification')
bind('claude.I1 gemini.I2','energy_nonnegative');bind('claude.I14 qwen.I1 seed.I6','energy_offer_nonnegative')
bind('gemini.I2 qwen.I1 seed.I6','reserve_nonnegative reg_nonnegative')
group(46,'online_capacity',exclude=('claude.I3.v3',));bind('claude.I3 qwen.E1 kimi.I1','minimum_output')
group(50,'commit_transition',exclude=('deepseek.I16.explicit_and_implicit_constraints.3.v3',))
bind('deepseek.I16.explicit_and_implicit_constraints.3.v3','online_other_dispatch')
bind('deepseek.I8.explicit_and_implicit_constraints..v3','gateway_status online_capacity available_derate')
group(52,'online_capacity',exclude=('qwen.E6.v3',));bind('qwen.E6','planned_no_offer maintenance_no_offer')
bind('claude.I9','available_derate')
bind('claude.I19 deepseek.E21','report_capacity report_energy report_inbound report_outbound report_microgrid report_hybrid_inverter report_hybrid_noninverter')
bind('qwen.E9','called_underreport')
bind('grok.E12','report_capacity report_energy report_outbound report_microgrid report_hybrid_inverter report_hybrid_noninverter reduction_domain')
bind('claude.I25','startup_nonnegative');bind('claude.I26','no_load_nonnegative')
bind('claude.I28','notification_nonnegative offpeak_notification');bind('claude.I29','early_return_estimate')
bind('gemini.E6 gemini.E6.v1','ready_call')
bind('grok.E13','ambient_positive');bind('grok.E15 deepseek.I10','ambient_update')
bind('grok.E21','prestart_revision');bind('grok.E23','active_update')
bind('grok.I3','planned_lead maintenance_lead forced_notice')
bind('qwen.I3 kimi.I9','reg_headroom')
group(87,'available_derate');bind('seed.I2 seed.I3','physical_shared_capacity');bind('seed.I4','online_capacity minimum_output')
refs('''
1:da_revenue
2:sr_revenue nsr_revenue sec_revenue
3:reg_revenue
4:bilateral_value
5:variable_cost
6:startup_cost
7:no_load_cost
8:peak_start
9:readiness_deadline
10:ready_call
11,55:offer_lock
12:outage_report
13:report_exception called_underreport
14:ambient_positive
15:ambient_negative ambient_no_overlap
16:rampdown_ticket rampup_ticket
17:external_outage
18:commonmode_report informational_zero outage_report
19:informational_zero
20,51:ticket_start ticket_end
21:active_update
22:no_retroactive_event no_retroactive_mw
23:planned_lead
24:forecast_conversion
25:planned_recall outage_reliability
26:planned_no_offer
27:forced_before_planned
28:maintenance_nine
29:maintenance_monday
30:forced_before_maintenance
31:maintenance_cancel
32:maintenance_lead
33:maintenance_no_offer
34:maintenance_extension
35:forced_notice forced_return_info
36:forced_no_offer
37:end_scheduled
38:end_unscheduled
39,57:major_work_partial
40:sr_online sr_ten
41:primary_ten
42:thirty_service
43,44,53:sr_hierarchy nsr_hierarchy sec_hierarchy
45,54:reg_boundary
46:gateway_status
47:available_derate
48:physical_shared_capacity
49:planned_no_offer maintenance_no_offer forced_no_offer
50:outage_exclusive ambient_no_overlap
51:outage_time_order
52:denied_resubmit
56:offpeak_notification offpeak_response miss_target
57:online_capacity
''')

select('pjm_m12_clean','m12_')
catalog('''
reg_opportunity|4.3.4|提供调频而放弃的实际能源收益计入调频机会成本。
reg_offer_cost|4.3.4|调频报价乘适用获配容量构成资源提供调频的报价成本。
reg_lost_revenue|4.4.4; 4.4.9|失去调频资格或自行退出少得的实际收益可估为内部机会损失，不是统一定额罚金。
redispatch_objective|Attachment B notes 7–9|受约束再调度用当前调度价减机组报价后除发电转移因子评价每MW缓解成本。
reg_range|4.3.1|资源总调频可调范围至少为获配调频量的两倍。
reg_upper_space|4.3.1|提供调频时，上调空间至少覆盖全部获配MW，能源上限等于调频最大值减获配量。
reg_lower_space|4.3.1|提供调频时，下调空间至少覆盖全部获配MW，能源下限等于调频最小值加获配量。
reg_immediate|4.3.1|获配调频资源须能立即响应控制信号。
cert_two|4.4.1–4.4.2|初次调频认证须连续两次有效测试各达到75%或以上。
capability_retest|4.4.3|提高认证调频容量须通过一次PJM主持且分数至少75%的测试。
disqualify|4.4.4|历史调频绩效严格低于40%时取消报价资格。
history_200|4.4.4|历史调频绩效采用最近200个运行区间平均，新入场或重获资格时以资格分与实际分过渡加权。
score_delay|4.4.8|临时通知分配从调度记录开始后十分钟起评分，服务结算时长不据此缩短。
self_deassign_zero|4.4.9|资源自行退出后，该承诺期剩余区间绩效计零。
dispatch_deassign_neutral|4.4.9|由PJM调度员解除分配不减损绩效分。
sufficient_data|4.4.7|计算实际时段绩效须有至少连续十五分钟充分数据。
insufficient_history|4.4.7|没有连续十五分钟充分数据时，以当日历史绩效替代时段分数；部分获配也适用。
test_basepoint|4.4.1|资格测试须全程保持MW基点不变，改变基点使测试无效。
test_duration|4.4.1|资格测试须连续提供完整40分钟调频服务。
test_full_range|4.4.1|资格测试须达到测试范围正负TReg两端。
test_fleet_off|4.4.1–4.4.3|PJM主持调频测试期间，同一机群所有资源退出调频市场。
test_one_per_fleet|4.4.1|同一机群同一小时最多测试一项资源。
self_exclusive|4.3.2|资源选择自行安排调频后，当日剩余时段不再参加集中调频分配。
economic_min_cap|Attachment B note 2|实时申报经济最小出力不高于物理最小与CIR的较大值。
dispatchable_range|Attachment B notes 1–2|资源须能在物理最小与CIR较大值至MFO的范围接受调度。
no_fixed_flag|Attachment B note 1|适用可调资源不得选择固定发电标志。
hybrid_response|Attachment B note 5|混合资源须在五分钟内或按已报爬坡率达到调度点，预计超时须通知PJM。
intermittent_curtail|Attachment B note 10|间歇资源须在十五分钟内或按已报爬坡率完成限发，预计超时须通知PJM。
hybrid_generation_mode|Attachment B note 6|含可调电池的混合资源须申报发电模式时段，该模式不以电池维持跟踪输出。
hybrid_follow_dispatch|Attachment B note 6|可调混合资源在全部运行模式中均须跟踪PJM调度。
pfr_low|3.6.1|低频越过死区时按可用响应容量、60Hz减事件频率及调差率计算预期一次响应。
pfr_high|3.6.1|高频越过死区时按可用响应容量、事件频率减60Hz及调差率计算预期一次响应。
pfr_actual|3.6.1|实测一次响应为事后20至52秒均值减事前16秒均值，并扣除事前爬坡影响。
pfr_threshold|3.6.2|至少三个适用事件的平均响应表现达到50%才视为有一次频率响应能力。
pfr_window|3.6.2|一次响应按季度复核通常回溯十二个月，至少需三个适用事件，必要时扩大窗口。
requalify_test|4.4.4|调频失格后须通过一次符合认证标准的复测才重获资格。
requalify_reset|4.4.4|重新取得资格后历史绩效另起滚动记录，不再纳入失格前区间。
performance_group|4.4.6|绩效组须符合LOC不合资格与容量/输电边界条件，或同机群等同报价及同接入点等允许情形之一。
reg_economic_order|4.3.4|调频按完整报价加实时机会成本的总成本经济顺序分配。
reg_change_report|4.3.4|获配调频能力变化至少1MW并持续超过十五分钟须报调度员。
owner_change_retest|4.4.1|已认证资源更换所有者且信号路径改变时须PJM主持复测，过渡期暂停报价资格。
signal_change_retest|4.4.1|原所有者改变EMS/GMS或信号路径时须按与PJM约定的程序测试验证。
retest_score_reset|4.4.1|所有者或信号路径变更复测后按适用规则将绩效置为复测分数，保留规则列明例外。
pt_reg_eligibility|Attachment F F.5|伪联络资源按PJM内部资源相同标准参加调频资格核验和评分。
pt_sr_eligibility|Attachment F F.5|伪联络资源满足PJM标准时可参加同步备用。
pt_nsr_eligibility|Attachment F F.5|伪联络资源满足PJM标准时可参加非同步备用。
pt_sec_eligibility|Attachment F F.5|伪联络资源满足PJM标准时可参加二级备用。
dynamic_no_reg|Attachment F F.5|动态计划资源不具备调频参与资格。
dynamic_no_sr|Attachment F F.5|动态计划资源不具备同步备用参与资格。
dynamic_no_nsr|Attachment F F.5|动态计划资源不具备非同步备用参与资格。
dynamic_no_sec|Attachment F F.5|动态计划资源不具备二级备用参与资格。
sr_headroom|4.1.2|同步备用容量不超过同步资源当前出力以上的可用余量。
nsr_capability|4.1.2|非同步备用容量不超过相应资源的可实现快速启动能力。
pfr_exclusions|3.6.1|一次响应评估排除核电、离线、无上/下裕度、已获配调频或调速器停运的资源。
score_domain|4.4.4–4.4.5（正常归一化域）|正常且平均误差不超过1的调频绩效分及其滚动均值处于0至1，不强制截断异常原始分。
reg_online|4.3.1–4.3.2|需要在线的发电资源获配调频时须保持在线。
reg_qualified|4.4.1; 4.3.2|调频获配或自安排量限于有效资格及已核定能力。
test_notice_24|4.4.1–4.4.3|资格测试须至少提前24小时通知绩效部门。
test_notice_60|4.4.2–4.4.3|PJM主持测试须至少提前60分钟联系PJM调度。
self_then_pjm|4.4.2|选择一次自测加一次PJM测试的路径时，自测必须先完成。
self_online_report|4.3.2|自安排调频的资源上线且可提供服务时须通知PJM调度员。
intermittent_economic_min|Attachment B note 3|间歇或混合资源经济最小值代表该资源最低可运行MW点。
inverter_emergency_zero|Attachment B note 4|仅含光伏、风电、电池的资源应急最小出力设为零。
noninverter_emergency_cap|Attachment B note 4|含非逆变器组件的混合资源应急最小值不超过该组件经济最小出力。
zero_assignment_no_score|4.4.5|获配调频为零时不计算绩效，空值不进入平均。
allocation_normalized|4.3.2; 4.4.5|已获配机群/绩效组的资源分配比例合计为100%。
zero_allocation|4.3.2|未获配调频的成员报送0%的资源分配比例。
stability_limit|5.5|机组须在通知有效期内遵守PJM折算的MW稳定性限制。
signal_abs_mean|4.4.5|时段控制指令绝对值均值为各采样绝对值的算术平均。
sample_error|4.4.5|逐样本响应与指令之差按平均绝对指令和获配容量各半之和归一化形成误差。
interval_score|4.4.5|时段绩效为1减逐样本绝对归一化误差的平均值。
latency_ten|4.4.5|绩效评价允许十秒控制信号传播延迟。
reserve_event|4.1.2|备用事件调用后按要求比例尽快加载对应已承诺品种，直到调度要求停止。
resume_regulation|4.1.2|提供调频资源仅可承担事件后能迅速恢复准确调频的同步备用。
dispatch_tracking|3.1.3; 4.3.1|资源应按良好运行惯例尽量接近PJM经济基点及调度目标。
reg_tracking|4.3.2|机群实际调频反馈应在实际能力和容差内跟踪PJM调频控制信号。
telemetry_control|3.1.3; 4.3.2|提供调频需具备适用AGC、遥测、通信和控制系统能力。
default_bid_zero|Attachment B note 9|Markets Gateway未提供机组报价时采用零默认报价。
bid_basis|Attachment B notes 7–9|机组按PJM指定的实际成本或报价口径提交报价，不存在通用额外成本下限。
shutdown_cost|Attachment F F.5; M15 1.7.2|实际单次停机企业成本按停机事件计，不与已含于启动费的同一成本重复。
reg_assigned_cap|4.3.2|正常可用分配时点，资源获配调频不超过当时可提供的能力。
proportional_default|4.4.5|未另提供非比例分配时，按实际获配量比例分配调频控制信号。
reserve_internal_cost|4.1.2|备用真实发生的机会成本或启动成本可列为参与者内部费用，费率并非本手册统一规定。
test_cost|4.4.1–4.4.2|实际资格测试支出可作为参与者内部调频测试成本。
telemetry_cost|3.1.3; 4.3.2|实际EMS接入与遥测控制维护支出可列为参与者内部成本。
pfr_internal_cost|3.6.1–3.6.2|保持一次响应能力的实际设备及机会成本可作内部成本，不跨事件重复设备购置费。
pjm_one_test|4.4.2|每项资源每日最多一次PJM主持测试。
self_three_tests|4.4.2|每项资源每日最多三次成员自测。
creg_range|4.3.2|机群实际CReg位置处于正负实时TReg能力范围内。
deployment_range|4.3.1–4.3.2|单资源实际调频部署处于正负获配能力范围内。
pfr_capability|3.6.1–3.6.2|适用资源须保留本机工况下可满足一次响应要求的实际能力。
pt_self_notice|Attachment F F.5|伪联络资源自行安排升降出力须提前二十分钟通知。
ems_reassign|4.3.4|EMS通信丢失期间须把当前调频分配转至其他资源所有者，直至通信恢复。
reg_bilateral|4.3.4; M11 3.9.1|两PJM成员可约定调频双边交易，以合同单价和数量计交易价值。
pt_impl_cost|Attachment F F.5|伪联络实施和遥测接入成本由资源所有者承担。
pt_must_offer|Attachment F F.5|伪联络容量资源日前必须报价量覆盖RPM/FRR承诺ICAP。
treg_sum|4.3.2|机群TReg以各资源非零获配量总和为正常基准，并须即时反映能力降额。
treg_scan|4.3.2|机群TReg每两秒计算并每两秒发送。
creg_scan|4.3.2|机群CReg每两秒计算并每两秒发送。
test_assignment_fixed|4.4.1|宣布测试后不得改变资源调频分配。
self_test_off|4.4.2|自测期间仅被测资源须在调频市场设为不可用，其他机群资源可继续。
group_metering|4.4.6|绩效组应提供各成员运行中点及分配资料，并独立计量成员。
reserve_accounts_reg|4.1.2|瞬时备用能力报告须扣除当前已获配调频占用。
pt_outage_report|Attachment F F.5|伪联络参与须履行适用停运报告要求。
pt_meter_check|Attachment F F.5|伪联络接入须完成电表核查。
pt_redundant_telemetry|Attachment F F.5|伪联络接入须具备规定的冗余路径遥测。
pt_transmission|Attachment F F.5|伪联络所提供产品须具有适用的输电服务覆盖。
creg_sum|4.3.2|同一时点与符号基线下，机群CReg为成员相对各自中点的实际偏移之和。
nonproportional_data|4.3.2; 4.4.5|非比例调频调度须提供实际运行中点和成员分配资料，否则采用默认比例与经济设点。
shift_nonzero|Attachment B notes 7–9（定义域）|进入再调度成本效果比较的机组转移因子须非零。
''')
# Upper and lower regulating headroom are two explicit operational bounds in
# M12 4.3.1. Replace the prior two-sided M10 witness by those same two bounds.
old=A.pop('pjm:m10_reg_headroom')
for key in ['reg_upper_space','reg_lower_space']:
 for e in old['evidence'].values():bind(e['unit'],key,'Two-sided regulating headroom explicitly expressed; same M12 4.3.1 provision.')
groups('''
1:pjm:m10_da_revenue
3:pjm:m10_variable_cost
4:pjm:m10_no_load_cost
5:pjm:m10_startup_cost
6:reg_opportunity
8:redispatch_objective
9:reg_range
11:pjm:m10_reg_ramp
12:cert_two
13:disqualify
14:history_200
15:score_delay
16:self_deassign_zero dispatch_deassign_neutral
17:sufficient_data insufficient_history
18:test_basepoint test_duration
19:test_full_range test_duration
20:test_fleet_off test_one_per_fleet
21:self_exclusive
22:economic_min_cap
23:dispatchable_range
24:hybrid_response
25:intermittent_curtail
28:pfr_threshold
29:disqualify requalify_test requalify_reset
30:performance_group
31:reg_economic_order reg_offer_cost reg_opportunity reg_tracking
32:reg_change_report
33:owner_change_retest
34:signal_change_retest
35:pt_reg_eligibility pt_sr_eligibility pt_nsr_eligibility pt_sec_eligibility
36:dynamic_no_reg dynamic_no_sr dynamic_no_nsr dynamic_no_sec
38:pjm:m10_actual_ramp
39:pjm:m10_reg_nonnegative
41:pfr_exclusions
42:score_domain
43:pjm:m10_commit_transition
44:reg_qualified
45:test_notice_24 test_notice_60
46:cert_two self_then_pjm
47:self_online_report
48:intermittent_economic_min
49:inverter_emergency_zero
50:zero_assignment_no_score
51:allocation_normalized zero_allocation
52:pjm:m10_rt_revenue
53:pjm:m10_reg_revenue
54:disqualify
55:stability_limit
57:pjm:m10_da_revenue pjm:m10_rt_revenue
59:reserve_event
60:self_deassign_zero
61:pjm:m10_sr_online reg_online dispatch_tracking reg_tracking
62:reg_change_report telemetry_control
63:default_bid_zero bid_basis no_fixed_flag
64:pjm:m10_variable_cost
65:shutdown_cost
66:hybrid_response
67:reg_tracking telemetry_control
68:self_exclusive
69:reg_assigned_cap
70:proportional_default zero_allocation
71:reserve_internal_cost
72:test_cost
73:reg_lost_revenue test_cost
74:pfr_internal_cost
75:pjm_one_test
76:self_three_tests
77:test_one_per_fleet
78:test_fleet_off
80:reg_upper_space reg_lower_space
81:pfr_capability
82:bid_basis
83:pt_self_notice
84:telemetry_control ems_reassign
85:pjm:m10_rt_revenue
86:reg_opportunity
87:reg_bilateral
88:pt_impl_cost
89:capability_retest
90:signal_change_retest
91:self_deassign_zero
92:reg_tracking
93:resume_regulation
94:pt_must_offer
95:pjm_one_test self_three_tests
''')
bind('claude.O4 qwen.O4 deepseek.O2 kimi.O4 seed.O4 gemini.O3','pjm:m10_sr_revenue')
bind('claude.O5 qwen.O5 deepseek.O3 kimi.O5 seed.O5 gemini.O3','pjm:m10_nsr_revenue')
bind('claude.O6 deepseek.O4 seed.O6','pjm:m10_sec_revenue')
bind('gemini.O5','pjm:m10_no_load_cost')
bind('grok.O2','pjm:m10_variable_cost')
group(7,'disqualify self_deassign_zero');group(7,'reg_lost_revenue',exclude=('seed.O14.v3',))
bind('claude.E21','default_bid_zero')
group(9,'reg_upper_space reg_lower_space',exclude=('claude.I6.v3','deepseek.E1.v3'))
bind('claude.I6','reg_qualified reg_assigned_cap')
group(10,'reg_upper_space',exclude=('gemini.E3.v3',));group(10,'reg_lower_space',exclude=('gemini.E2.v3','gemini.I2.v3'))
bind('claude.E3 claude.E26 grok.E2','reg_immediate')
bind('claude.E3 grok.E2','pjm:m10_actual_ramp')
bind('claude.E4 grok.E4 grok.E4.v1','capability_retest')
bind('grok.E4 grok.E4.v1','self_then_pjm')
bind('seed.E3.explicit_and_implicit_constraints.1.v3','requalify_test requalify_reset')
bind('grok.E8','test_full_range test_fleet_off test_one_per_fleet')
bind('claude.E17','no_fixed_flag');bind('grok.E11','economic_min_cap');bind('kimi.E1','pjm:m10_online_capacity')
bind('grok.I5 grok.I5.v2','intermittent_curtail hybrid_generation_mode')
group(26,'pjm:m10_sr_online');bind('claude.E20','pjm:m10_sr_ten');bind('gemini.I3','reg_online')
group(27,'pfr_low pfr_high',exclude=('deepseek.E9.v3','deepseek.E10.v3','deepseek.E11.v3'))
bind('deepseek.E9','pfr_low');bind('deepseek.E10','pfr_high');bind('claude.E22 grok.E7 grok.E7.v1 deepseek.E11','pfr_actual')
bind('grok.E7 grok.E7.v1','pfr_exclusions');bind('claude.E23','pfr_window')
bind('claude.E29 claude.E30','retest_score_reset')
group(37,'pjm:m10_online_capacity',exclude=('claude.I2.v3','deepseek.I8.v3'))
group(37,'pjm:m10_minimum_output',exclude=('claude.I1.v3','qwen.E6.v3','qwen.I5.v3'))
bind('claude.I1','pjm:m10_energy_nonnegative');bind('deepseek.I8 seed.I5','pjm:m10_physical_shared_capacity')
bind('seed.E9.explicit_and_implicit_constraints.1.v3','pjm:m10_reg_ramp')
bind('claude.I7','sr_headroom pjm:m10_reserve_nonnegative');bind('claude.I8','nsr_capability pjm:m10_reserve_nonnegative')
bind('claude.I9','pjm:m10_sec_increment pjm:m10_reserve_nonnegative')
group(40,'pjm:m10_physical_shared_capacity',exclude=('claude.I7.v3','claude.I8.v3','claude.I9.v3'))
bind('qwen.I3','reg_upper_space reg_lower_space')
bind('claude.I17','reg_online')
bind('claude.I24 seed.E22','noninverter_emergency_cap')
bind('grok.E5 deepseek.E7','history_200')
bind('gemini.I1','pjm:m10_energy_nonnegative pjm:m10_reg_nonnegative pjm:m10_reserve_nonnegative')
bind('qwen.I1 seed.I4','pjm:m10_energy_offer_nonnegative pjm:m10_reg_nonnegative pjm:m10_reserve_nonnegative')
bind('grok.O1','pjm:m10_sr_revenue pjm:m10_nsr_revenue pjm:m10_sec_revenue pjm:m10_reg_revenue')
group(58,'sample_error interval_score',exclude=('deepseek.E5.v3',))
bind('grok.E6','signal_abs_mean zero_assignment_no_score')
bind('grok.E6 seed.E10 deepseek.E5','latency_ten')
bind('grok.E9 grok.E9.v1','resume_regulation')
bind('grok.E10','dispatch_deassign_neutral score_delay')
bind('deepseek.I5','creg_range');bind('deepseek.I9','deployment_range');bind('kimi.E3','reg_range')
bind('seed.I13.explicit_and_implicit_constraints.1.v3','pfr_low pfr_actual');bind('seed.I13.explicit_and_implicit_constraints.2.v3','pfr_high pfr_actual')
refs('''
1:pjm:m10_rt_revenue
2:pjm:m10_reg_revenue
3:reg_bilateral
4:pjm:m10_sr_revenue pjm:m10_nsr_revenue pjm:m10_sec_revenue
5:reg_opportunity
6:reg_offer_cost
7:test_cost telemetry_cost
8:pt_impl_cost
9:dispatch_tracking reg_tracking
10:reg_tracking
11:reg_immediate
12:pjm:m10_reg_ramp
13:pjm:m10_actual_ramp
14:reg_range
15,16,75:reg_upper_space reg_lower_space
17,21:treg_sum
18:treg_scan
19:creg_range creg_scan
20:zero_allocation
22:ems_reassign
23:zero_assignment_no_score
24:score_delay
25:dispatch_deassign_neutral
26,45:disqualify
27:test_duration test_basepoint
28,32:test_basepoint
29:test_assignment_fixed
30:test_duration
31:test_full_range
33,40,44:test_fleet_off
34:test_one_per_fleet
35:cert_two
36:self_then_pjm
37:self_three_tests
38:pjm_one_test
39:self_test_off
41:owner_change_retest
42:signal_change_retest
43:capability_retest
46:requalify_test
47:signal_abs_mean
48:sample_error
49:interval_score
50:latency_ten
51:sufficient_data
52,53:insufficient_history
54:performance_group
55:allocation_normalized group_metering
56:reserve_accounts_reg
57,81:reserve_event
58:resume_regulation
59:economic_min_cap
60:intermittent_economic_min
61:inverter_emergency_zero
62:noninverter_emergency_cap
63:hybrid_response
64:intermittent_curtail
65:hybrid_generation_mode hybrid_follow_dispatch
66,67:stability_limit
67:dispatch_tracking
68:pt_reg_eligibility
69,85:dynamic_no_reg dynamic_no_sr dynamic_no_nsr dynamic_no_sec
70:pt_outage_report pt_meter_check pt_redundant_telemetry pt_impl_cost
71:pjm:m10_online_capacity pjm:m10_minimum_output reg_upper_space reg_lower_space stability_limit
72:pjm:m10_physical_shared_capacity
73:reg_qualified reg_online ems_reassign telemetry_control
74:self_test_off test_fleet_off
76:creg_sum
77:allocation_normalized
78:telemetry_control
79:nonproportional_data proportional_default
80:pfr_exclusions
82:shift_nonzero
83:default_bid_zero
84:pt_transmission pt_redundant_telemetry pt_outage_report
''')
# Add M12 source anchors to cross-manual atoms that gained direct M12 evidence.
for a in A.values():
 if a['id'].startswith('pjm:m10_') and any(e['unit'].startswith(doc+'::') for e in a['evidence'].values()):
  a['anchors'].append({'document':doc,'clause':'See specific M12 evidence and its original check_reason','note':'Same source rule also expressed in M12; exact human provenance retained for each witness.'})
REVIEWED=['pjm_m10_clean','pjm_m12_clean']
def export():
 atoms=[]
 for a in A.values():
  x=dict(a);x['evidence']=list(a['evidence'].values());atoms.append(x)
 assigned={e['unit'] for a in atoms for e in a['evidence']}
 docs=['pjm_m10_clean','pjm_m12_clean']
 pending=[{'unit':u,'reason':'Not yet reviewed'}for u in U if u.split('::')[0] in docs and u not in assigned]
 r={'market':'pjm','status':'in_progress' if pending else 'complete','reviewed_documents':REVIEWED,'atoms':atoms,'pending':pending,'review_notes':['M10/M12 reviewed independently. Cross-manual identity is resolved during integration with the other four PJM documents.']}
 (B/'pjm_parent_union_review.json').write_text(json.dumps(r,ensure_ascii=False,indent=2))
 print('Parent PJM atoms',len(atoms),'assigned versions',len(assigned),'pending',len(pending))
if __name__=='__main__':export()
