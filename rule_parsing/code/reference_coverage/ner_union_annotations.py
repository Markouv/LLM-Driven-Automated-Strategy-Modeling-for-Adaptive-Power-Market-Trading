"""Manual NER source-rule atomization of all models, without GPT-match closure."""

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
from prepare import core_reason
B=_workspace.WorkspacePath(_workspace.resolve_path('code/rule_parsing/results/coverage/current'))
D=json.loads((B/'records.json').read_text())
S=json.loads((B/'source_instances.json').read_text())
U={k:v for k,v in S['units'].items()if v['market']=='ner'}
REF={doc+'::'+r['id']:doc+'::'+r['unit']for doc,d in D.items()if d['market']=='ner'for r in d['references']}
G={}
for doc,d in D.items():
 if d['market']!='ner':continue
 gs=defaultdict(list)
 for u in d['units']:
  if u['model']!='gpt':gs[core_reason(u['record'].get('check_reason',''))or u['record']['description']].append(doc+'::'+u['id'])
 G[doc]=dict(enumerate(gs.values(),1))
A={};d1,d2,d3='ner_part1','ner_part2','ner_part3'
def rr(doc,*refs):return [REF[f'{doc}::R{x:03d}']for x in refs]
def uu(doc,*ids):
 out=[]
 for x in ids:
  if '::'not in x:x=doc+'::'+x
  if x not in U and x+'.v3'in U:x+='.v3'
  assert x in U,x
  out.append(x)
 return out
def gg(doc,*groups):return [u for g in groups for u in G[doc][g]]
def atom(key,statement,doc,clause,refs=(),groups=(),units=(),note=''):
 assert key not in A,key
 A[key]={'id':'ner:'+key,'statement':statement,'anchors':[{'document':doc,'clause':clause,'note':note}],'evidence':{}}
 evidence(key,rr(doc,*refs)+gg(doc,*groups)+list(units),note)
def evidence(key,units,reason='',rounds=None,anchor=None):
 a=A[key]
 if anchor and anchor not in a['anchors']:a['anchors'].append(anchor)
 for u in units:
  assert u in U,u
  rs=sorted({i['round']for i in U[u]['instances']} & (set(rounds)if rounds else {1,2,3}))
  if not rs:continue
  if u not in a['evidence']:a['evidence'][u]={'unit':u,'rounds':rs,'reason':reason or a['statement']}
  else:a['evidence'][u]['rounds']=sorted(set(a['evidence'][u]['rounds'])|set(rs))

# Part 1. Each call identifies an actual provision, not a GPT composite cluster.
atom('energy_generation_revenue','发电实际结算电量乘连接点有效现货价计能源收入。',d1,'3.4.1(a)(3)',[1],units=uu(d1,'claude.O1','claude.O1.v1','grok.O1','qwen.O1','qwen.O1.v2','deepseek.O1','deepseek.O1.v2'))
atom('energy_load_cost','实际购电/消费电量乘同地点现货价计能源支出。',d1,'3.4.1(a)(3)',[3])
atom('wdr_energy_revenue','合格结算需求响应量乘对应连接点现货价计市场价值。',d1,'3.4.1、3.8.7B',[2],[5])
atom('as_market_revenue','市场辅助服务实际启用容量乘所属区域、服务、时段的服务价格计收入，单位一致时折算时长。',d1,'3.4.1、3.8.1(e1)',[4],[2])
atom('sns_net_revenue','网络服务净收入为交付端价格乘交付量减接收端价格乘接收量。',d1,'3.8.6A(g)',[5,24],[30])
atom('sns_fixed_price_increment','网络服务增量输送净收入计算假定增量不改变两端市场价格。',d1,'3.8.6A(g)',[5,24],units=uu(d1,'claude.E28'))
atom('sns_receipt_delivery_loss','网络服务送端与收端电量按AEMO公布的流量损耗关系相联系。',d1,'3.8.6A(g)',[5,24,87],units=uu(d1,'claude.E28'))
atom('transmission_price_loss_map','输电连接点及虚拟输电节点现货价为区域参考价乘适用区内损耗因子。',d1,'3.6.2(c)',[1,6,64,93],units=uu(d1,'claude.O1','claude.O4','claude.E30','grok.O1','grok.O3','grok.O3.v2','grok.E7','qwen.O1','qwen.O1.v2','deepseek.O1','deepseek.O1.v2','deepseek.I10','kimi.E7','kimi.I8'))
atom('dual_irlf_selection','同一输电点有两个区内损耗因子时按AEMO公布程序选用对应因子。',d1,'3.6.2(b1)',[6,79,93],units=uu(d1,'grok.E7'))
atom('distribution_effective_loss','配电连接点有效损耗映射为配电因子乘指定输电点区内因子。',d1,'3.8.6(h)(3)、3.8.6A(h)、3.8.7(f)、3.8.7B(e)',[1,20,25,30,39,78,93],units=uu(d1,'claude.O1','claude.O4','claude.E29','qwen.O1','qwen.O1.v2','qwen.E4','deepseek.O1','deepseek.O1.v2','deepseek.I10','seed.E5'))
atom('distribution_gross_energy','配电计量电量乘配电损耗因子得到调整后的总电量。',d1,'3.6.3(h)',[7,65,92],[43],units=uu(d1,'kimi.I8'))
atom('irlf_annual_weighted_average','区内损耗因子依据年度负荷/能量加权的边际损耗确定。',d1,'3.6.2',groups=[42])
atom('distribution_annual_balance','年度配电损耗调整后的注入与提取电量满足规定的总体平衡。',d1,'3.6.3',groups=[44])
atom('irlf_positive','用于输电价格/损耗换算的区内损耗因子取正。',d1,'3.6.2（有效换算的隐含域）',groups=[53])
atom('dlf_positive','用于配电电量换算的配电损耗因子取正。',d1,'3.6.3（有效换算的隐含域）',groups=[54])
atom('boundary_loss_positive','连接边界的有效损耗换算因子取正。',d1,'3.6.2、3.6.3（有效换算的隐含域）',groups=[64])
atom('interregional_loss_equations','区际损耗因子由集中调度按相应已公布损耗方程和运行变量确定。',d1,'3.6.1(b)、(d)',[66],[78])
atom('interregional_price_loss_relation','相邻区域参考价的纯边际损耗分量按相应方向的区际损耗因子折算。',d1,'3.6.1(b)',[66,94],[78,105])
atom('small_dg_specific_dlf','符合不超过40GWh或不超过10MW条件的小型配电发电可支付相应费用申请站点专属DLF。',d1,'3.6.3',[67])
atom('residue_eligible_recipients','结算剩余仅依规则向指定网络服务商及合格SRD权利人分配或追收，不作为普通发电收入。',d1,'3.6.5、3.6.6',[8],[74,89,121],units=uu(d1,'claude.O5'))
atom('positive_residue_distribution','正方向互联线结算剩余扣适用拍卖费并分给SRD权利人及未售出部分对应网络服务商。',d1,'3.6.5、3.6.6',units=uu(d1,'claude.O5','deepseek.O4.optimization_objective..v3','seed.O5'))
atom('negative_residue_recovery','负方向互联线结算剩余依分配规则向有关网络服务商追收。',d1,'3.6.5、3.6.6',units=uu(d1,'claude.O5','deepseek.O4.optimization_objective..v3','deepseek.O4.v1','qwen.O3'))
atom('loop_net_allocation','环网净分配额等于正分配总额减负分配总额绝对值。',d1,'3.6.6',units=uu(d1,'claude.O5','claude.E31'))
atom('loop_net_export','环网区域净输出量等于出口总量减进口总量。',d1,'3.6.6',groups=[32])
atom('loop_net_trade_quantity','环网净交易量按各区域净输出/净输入及原文分配情形计算。',d1,'3.6.6',groups=[33,82])
atom('loop_provisional_trade_allocation','环网暂定净交易分配按规则中的净交易量与价格关系计算。',d1,'3.6.6',groups=[34])
atom('loop_net_trade_positive','环网净交易分配金额按原文正额分支确定，负结果置零。',d1,'3.6.6',groups=[35,63])
atom('loop_regional_recovery_share','环网追收区域份额为本区域年度需求除相关区域总需求，形成非负且总和为一的份额。',d1,'3.6.6',[95],[36])
atom('loop_negative_recovery_share','负环网净分配依区域份额向有关网络服务商分摊追收。',d1,'3.6.6',groups=[37],units=uu(d1,'claude.O5','deepseek.O4.optimization_objective..v3','seed.O5'))
atom('self_commit_slow_start','三十分钟内不能同步增发的慢启动机组须自行承诺后才有资格获调。',d1,'3.8.17(b)',[9,57,84],[26],units=uu(d1,'kimi.E1'))
atom('slow_start_sync_notice','慢启动机组自行启停和同步/脱网决定须按规定通知AEMO并与可用性一致。',d1,'3.8.17(e)-(h)、3.8.18',[9,84,85],[84],units=uu(d1,'claude.I18'))
atom('slow_decommit_two_days','慢启动机组计划自行退出须至少提前两天通知AEMO。',d1,'3.8.18(b)',groups=[27])
atom('private_generation_running_cost','参与者可按实际运行电量与生产成本参数计内部运行成本；不是统一市场额外付款。',d1,'3.8.1、3.8.17（参与者成本模型）',groups=[110])
atom('dispatch_load_bid_value','集中调度的消费价值分项使用负荷报价与实际获调量。',d1,'3.8.1(b)',[12],[65,103],units=uu(d1,'deepseek.O3'))
atom('dispatch_generation_bid_cost','集中调度发电成本分项使用发电报价与实际获调量。',d1,'3.8.1(b)',[12],[66])
atom('dispatch_wdr_bid_cost','集中调度需求响应成本分项使用响应报价与实际获调量。',d1,'3.8.1(b)',[12],[67],units=uu(d1,'deepseek.O3'))
atom('dispatch_sns_bid_cost','集中调度网络服务成本分项使用网络服务报价与实际获调量。',d1,'3.8.1(b)',[12],[68],units=uu(d1,'deepseek.O3'))
atom('dispatch_as_bid_cost','集中调度辅助服务成本分项使用服务报价与实际启用量。',d1,'3.8.1(b)',[12],[69,88],units=uu(d1,'deepseek.O3'))
for k in ('dispatch_load_bid_value','dispatch_generation_bid_cost','dispatch_wdr_bid_cost','dispatch_sns_bid_cost','dispatch_as_bid_cost'):
 evidence(k,gg(d1,38),'完整3.8.1(b)总式实际列出该对象分项；不另外计汇总目标原子。')
atom('dispatch_supply_demand_balance','调度区域供需平衡计及发用电、双向净注入、网络交换、实际损耗及适用响应量。',d1,'3.8.1(a)',[12,88],[72,79])
atom('dispatch_nonscheduled_demand','集中调度必须考虑所在区域非计划负荷需求。',d1,'3.8.1(b)(3)',[12,88],[104],units=uu(d1,'grok.E10'))
atom('dispatch_security','集中调度须符合电力系统安全要求。',d1,'3.8.1(b)(4)',[11,12],[71],units=uu(d1,'grok.E10'))
atom('dispatch_network_limits','调度量和潮流须满足实际有效的网络约束及区内/区际传输限制。',d1,'3.8.1(b)(5)、3.8.10',[11,12,58,89],[55,79,109])
atom('network_constraint_record','AEMO按时段记录网络约束的描述及适用持续期。',d1,'3.8.10',[59])
atom('network_cooptimization_form','网络约束使用全面协同优化形式，或在规定条件满足时采用允许的替代形式。',d1,'3.8.10(c)-(e)',[59],[109],units=uu(d1,'deepseek.E16','kimi.E5'))
atom('negative_residue_dispatch_management','负结算剩余调度干预遵守网络约束制定指南中的相应管理政策。',d1,'3.8.1(b)(11)、3.8.10(c)(5)',[12,96],[109])
atom('dispatch_as_requirements','各项辅助服务的启用量同时满足适用的全局与本地区需求。',d1,'3.8.1(b)(9)、(e2)',[11,12,60,90],[56,79])
atom('dispatch_tied_price_prorata','同区域同参考节点价格档按有关档容量比例调度，保留成本和其他约束例外。',d1,'3.8.1(b)(10)、3.8.16',[12,61,91],[39,96,107,112])
atom('telemetry_dispatch_eligibility','充足通信和遥测是相应报价/资源纳入调度的必要条件。',d1,'3.8.2(d)',[13,99])
atom('self_dispatch_offload_sum','正自调度基点的减载档总容量等于该基点，至少有一个正容量减载档。',d1,'3.8.6(a)',[14,75],[9])
atom('generation_loading_price_range','发电增载报价为非负且不超过损耗调整市场上限。',d1,'3.8.6(b)',[15],[7],units=uu(d1,'qwen.E4'))
atom('generation_offloading_price_range','发电减载报价严格为负，且不低于损耗调整市场底价。',d1,'3.8.6(c)',[16],[8],units=uu(d1,'qwen.E4'))

# Actor-specific bid provisions stay separate even when one generic output covers all.
for key,statement,clause,refs in [
 ('gen_bands_ten','计划/半计划发电报价最多十个价格档。','3.8.6',[17,76]),
 ('bd_bands_ten','双向资源在发电和用电方向分别最多十个报价档。','3.8.6',[18,76]),
 ('sns_bands_ten','网络服务每个流向分别最多十个报价档。','3.8.6A(a)',[22,76]),
 ('load_bands_ten','计划负荷报价最多十个价格档。','3.8.7(b)',[28,76]),
 ('as_bands_ten','每项辅助服务报价最多十个启用价格档。','3.8.7A(a)',[33,76]),
 ('wdr_bands_ten','需求响应报价最多十个价格档。','3.8.7B(a)',[38,76])]:
 atom(key,statement,d1,clause,refs,[40])
for key,statement,clause,refs in [
 ('gen_interval_bid_data','发电按交易时段提供各档MW及上升/下降速率。','3.8.6',[17]),
 ('bd_interval_bid_data','双向资源分方向按时段提供MW及相应升降速率。','3.8.6',[18]),
 ('sns_interval_bid_data','网络服务分流向按时段提供交付MW范围及升降速率。','3.8.6A(b)',[22]),
 ('load_interval_bid_data','计划负荷按时段提供报价MW范围及升降速率。','3.8.7(c)',[28]),
 ('as_interval_bid_data','辅助服务逐时段逐价格档申报启用MW数量。','3.8.7A(b)',[33]),
 ('wdr_interval_bid_data','需求响应按时段提供报价MW及升降速率。','3.8.7B(b)',[38])]:
 atom(key,statement,d1,clause,refs,[41])
atom('generation_monotonic_bids','发电及双向资源同方向的价格档随可用MW单调排列。',d1,'3.8.6(h)',[19,77],units=uu(d1,'claude.E1','grok.E1','deepseek.E1','kimi.E15','seed.E4'))
atom('sns_monotonic_bids','网络服务每一流向内的报价档价格单调排列。',d1,'3.8.6A(d)',[23,77],units=uu(d1,'claude.E25','deepseek.E1','kimi.E15'))
atom('load_monotonic_bids','计划负荷的报价档价格单调排列。',d1,'3.8.7(e)',[29,77],units=uu(d1,'deepseek.E1','kimi.E15'))
atom('as_monotonic_bids','同项辅助服务的启用价格档单调排列。',d1,'3.8.7A(e)',[34,77],units=uu(d1,'claude.E9','seed.E4'))
atom('sns_negative_cross_direction_bids','网络服务存在负报价时，对向报价须满足原文规定的跨方向价格关系。',d1,'3.8.6A(e)',groups=[28])
atom('generation_bid_reference_conversion','发电连接点报价除适用损耗因子得到参考节点报价并受市场上下限约束。',d1,'3.8.6(h)(3)',[20],[11,90,93])
atom('sns_connection_price_map','网络服务两端价格分别按连接点适用损耗映射由参考价换算。',d1,'3.8.6A(h)',[25],units=uu(d1,'claude.E29','claude.O4','deepseek.I10'))
atom('sns_bid_price_range','网络服务报价介于损耗调整市场底价与上限之间。',d1,'3.8.6A(i)',[26],[29])
atom('load_reference_bid_conversion','负荷连接点报价除适用损耗因子得到参考节点报价。',d1,'3.8.7(f)',[30],[12,119,90,93])
atom('load_strict_price_range','负荷连接点报价严格处于损耗调整市场底价和上限之间。',d1,'3.8.7(h)',[31],[12,119])
atom('load_normal_on_off_flag','计划负荷申报其通常开机或通常停机状态。',d1,'3.8.7(a)',[28],[103])
atom('load_normally_on_reduce','通常开启负荷在连接点价格超过相应报价时减少用电。',d1,'3.8.7(i)',[3],[103])
atom('load_normally_off_increase','通常关闭负荷在连接点价格低于相应报价时增加用电。',d1,'3.8.7(j)',[3],[103])
atom('load_bid_total_capacity','计划负荷所有价格档申报容量总和不超过最大负荷能力。',d1,'3.8.7(l)',[32],units=uu(d1,'claude.E11','deepseek.E8'))
atom('as_bid_price_range','辅助服务启用报价为零至市场价格上限的闭区间。',d1,'3.8.7A(g)',[35],[14])
atom('as_technical_capability','辅助服务启用须处于相应产品可实现的响应能力和技术性能范围。',d1,'3.8.7A(j)-(m)',[37],[91],units=uu(d1,'kimi.I3','deepseek.I9'))
for key,stmt,clause,refs,ids in [
 ('gen_whole_mw','发电/双向资源各时段各报价档容量按整MW申报。','3.8.6(h)(4)',[21],['claude.E5','grok.E4','kimi.E16','seed.E6']),
 ('sns_whole_mw','网络服务每方向各价格档的交付功率按整MW申报。','3.8.6A(j)',[27],['claude.E5','claude.E27','grok.E4','kimi.E16']),
 ('load_whole_mw','计划负荷每时段各报价档容量按整MW申报。','3.8.7(k)',[32],['claude.E5','grok.E4','kimi.E16','seed.E6']),
 ('as_whole_mw','辅助服务每时段各启用价格档容量按整MW申报。','3.8.7A(i)',[36],['claude.E5','grok.E4','kimi.E16','seed.E6']),
 ('wdr_whole_mw','需求响应每时段各价格档容量按整MW申报。','3.8.7B(h)',[],['claude.E5','grok.E4','kimi.E16'])]:
 atom(key,stmt,d1,clause,refs,units=uu(d1,*ids))
atom('wdr_bid_reference_conversion','需求响应量以连接点计，报价按适用损耗因子折至参考节点。',d1,'3.8.7B(c)、(e)',[39],[13,90,93])
atom('wdr_aggregate_bid_loss_one','按规则聚合的需求响应在报价/调度换算时采用指定损耗因子1。',d1,'3.8.7B(e)',[2,39,78],[90],units=uu(d1,'claude.O6'))
atom('wdr_member_settlement_loss','聚合需求响应因子1不替代成员实际连接点结算损耗因子。',d1,'3.8.7B(e)、结算连接点口径',[2],[5])
atom('wdr_bid_price_range','需求响应连接点报价受适用损耗调整市场上下限的闭区间限制。',d1,'3.8.7B(g)',[40],[13,90,93])
atom('wdr_bid_total_capacity','需求响应各价格档总申报量不超过最大可响应量。',d1,'3.8.7B(i)',[41],units=uu(d1,'claude.E12','deepseek.E8'))
atom('wdr_single_available_cap','单一需求响应单元申报可用量不超过最大响应能力。',d1,'3.8.2A(b)(1)',[42],units=uu(d1,'claude.E13'))
atom('wdr_aggregate_available_cap','聚合需求响应可用量受聚合最大响应能力及批准条件限制。',d1,'3.8.2A(b)(2)、3.8.3(b2)-(b4)',[42,100],[17])
atom('aggregation_approval_conditions','资源聚合须满足适用类别的地点、主体、损耗、技术/控制和安全条件并获AEMO批准。',d1,'3.8.3',units=uu(d1,'grok.I7'))
atom('aggregate_capacity_parameters','聚合申报总能力参数须与所包含成员的能力合计一致。',d1,'3.8.3（聚合参数一致性）',units=uu(d1,'deepseek.I8'))
atom('aggregate_ramp_parameters','聚合申报爬坡等可加总参数须与相应成员参数一致。',d1,'3.8.3（聚合参数一致性）',units=uu(d1,'deepseek.I8'))
atom('wdr_single_bad_baseline_zero','单体需求响应基线不合规时须申报零可用量。',d1,'3.8.2A(c)(1)',[43],[18])
atom('wdr_aggregate_bad_baseline_zero','聚合需求响应任一成员基线不合规时整个聚合须申报零可用量。',d1,'3.8.2A(c)(2)',[43])
atom('wdr_single_spot_exposure_zero','单体需求响应已经或可能暴露于现货价时相应时段须申报零可用量。',d1,'3.8.2A(d)(1)',[44],[19])
atom('wdr_aggregate_spot_exposure_zero','聚合任一需求响应成员已经或可能现货价暴露时整个聚合相应时段报零。',d1,'3.8.2A(d)(2)',[44])
atom('wdr_nonconforming_available_limit','不合规需求响应须遵守AEMO通知的可用容量上界。',d1,'3.8.2A(e)、3.8.23A(e)',[45],units=uu(d1,'seed.O4'))
atom('submitted_ramp_range','申报升降速率处于适用最低与最高范围内，物理/安全例外按规则处理。',d1,'3.8.3A',[46],[20,76])
atom('below_min_safe_ramp','不能达到最低爬坡要求时须申报当时安全可达到的最大速率并提供相应理由。',d1,'3.8.3A',[47],[21,83])
atom('invalid_bid_exclusion','不符合适用报价要求的报价不予纳入集中调度。',d1,'3.8.2、3.8.3A',[48])
atom('bid_prices_fixed','报价带单价在适用交易日内固定，不得通过重报改变。',d1,'3.8.6、3.8.6A、3.8.7、3.8.7A、3.8.7B、3.8.22',[49,97],[22,62])
atom('rebid_allowed_fields','重报只能更新规则准许的容量、能量、爬坡和技术字段。',d1,'3.8.22(b)',[97],[62],units=uu(d1,'seed.E12','grok.E6'))
atom('rebid_material_change_prompt','获知导致改报的重大条件变化后须在切实可行时尽快重报。',d1,'3.8.22A',[50],[113])
atom('truthful_bids','报价和重报不得虚假或误导，须有真实履约意图和合理依据。',d1,'3.8.22A',[51],[85,117,120])
atom('rebid_reason_record','重报及相关不灵活声明须提供相应原因和记录。',d1,'3.8.22、3.8.22A',groups=[80])
atom('ordinary_inflex_fixed','非半计划资源按规定声明不灵活时，在适用时段遵守固定调度水平。',d1,'3.8.19',[10,52,81],[24])
atom('semi_inflex_max','半计划机组不灵活声明指定最大水平，调度不得超过该水平。',d1,'3.8.19',[10,53,81],units=uu(d1,'claude.E22','deepseek.E11','kimi.E19','seed.I5'))
atom('semi_uigf_cap','半计划发电实际调度不超过适用无约束间歇发电预测。',d1,'3.8.1(b)(2)',[11,12,53,80],[25],units=uu(d1,'seed.I5'))
atom('dip_time_range','不灵活曲线四阶段时长非负，前两阶段合计不超过30分钟且总时长小于60分钟。',d1,'3.8.19',[54],[23,81,92,94])
atom('dip_trajectory','采用不灵活曲线时，特别是从零启动时，AEMO调度须与申报曲线尽合理努力保持一致。',d1,'3.8.19',[55,86],[58,81,92,94])
atom('dip_price_exclusion','受不灵活曲线约束的适用资源不用于设定现货价。',d1,'3.8.19',[56])
atom('nonconforming_scheduled_exclusion','计划发电、双向、网络服务或负荷超容差不响应指令时认定不合规并排除定价。',d1,'3.8.23(a)',[62,82],units=uu(d1,'claude.I20','grok.I9','seed.E14','seed.O4'))
atom('nonconforming_semi_exclusion','半调度时段中半计划机组超调度水平且不响应指令时认定不合规并排除定价。',d1,'3.8.23(b)',[63,82])
atom('nonconforming_reasons','不合规资源须依要求履行通知义务并提供原因。',d1,'3.8.23(c)(1)',units=uu(d1,'grok.I6'))
atom('nonconforming_remedy','不合规资源遵从补救输出/潮流指令直到原因消除。',d1,'3.8.23(c)(3)-(4)、(f)',units=uu(d1,'grok.I6','seed.O4'))
atom('nonconforming_as_fixed','不合规辅助服务单元须遵从AEMO设置的固定约束，直到确认能力恢复。',d1,'3.8.23(g)-(h)',[83],units=uu(d1,'seed.O4'))
atom('nonconforming_wdr_keeps_price','需求响应被认定不合规本身不取消其设价资格，也不据此更改既定价格。',d1,'3.8.23A(b)',units=uu(d1,'seed.O4'))
atom('actual_available_cap','计划资源实际调度不超过当期有效申报可用能力，重报后采用更新值。',d1,'3.8.1(b)(2)、3.8.4',[11,12,69],units=uu(d1,'claude.I1','claude.I3','claude.I4','qwen.E1','qwen.I3','deepseek.E7','kimi.I1','kimi.I2','seed.I1','grok.E10'))
atom('bid_band_dispatch_cap','各获调价格档的实际数量不超过该档申报可用量。',d1,'3.8.6、3.8.7',groups=[70],units=uu(d1,'claude.I8','kimi.E8'))
atom('offered_available_cap','各适用方向报价档总容量不得超过该资源可用能力。',d1,'3.8.4、3.8.6',units=uu(d1,'grok.I1','seed.I4','seed.E13','seed.E13.v2'))
atom('as_enable_bid_cap','辅助服务实际启用量不超过有效申报的可用服务容量。',d1,'3.8.7A',units=uu(d1,'claude.I5'))
atom('generation_daily_energy','受日能量约束的发电资源累计实际调度电量不超过所报日可用MWh。',d1,'3.8.4(e)、3.8.6',[11,70],units=uu(d1,'claude.I9','gemini.E4','deepseek.E9','kimi.E10'))
atom('bd_daily_net_energy','有日能量约束的双向资源发电减用电净量受其所报日能量限额约束。',d1,'3.8.4(e)、3.8.6',[11,71],units=uu(d1,'claude.I9','gemini.E4','deepseek.E9'))
atom('load_daily_energy','受日能量约束的计划负荷累计用电量不超过所报日可用能量。',d1,'3.8.4(e)、3.8.7',[11,72],units=uu(d1,'claude.I9','gemini.E4','deepseek.E9'))
atom('wdr_daily_energy','需求响应申报日能量限额时，累计响应电量不超过该限额。',d1,'3.8.4(e)、3.8.7B',[11,73],units=uu(d1,'claude.I10','gemini.E4','deepseek.E9'))
atom('actual_ramp','相邻时段实际出力变化受当期有效升降速率和适用调度例外限制。',d1,'3.8.3A、3.8.21、3.8.22',[11,74],[48,77,79])
atom('dispatch_self_increment_identity','实际出力等于自调度基点加获调增载量减获调减载量。',d1,'3.8.2、3.8.6',[75],[49,106])
atom('online_status_output','机组离线时实际出力为零，在线时按可用能力范围运行。',d1,'3.8.4、3.8.17（有效机组状态）',[85],units=uu(d1,'claude.I17','deepseek.I2','kimi.E1','seed.I1'))
atom('commit_transition_identity','开机/停机事件与相邻在线状态跃迁保持一致，启停事件不能同时发生。',d1,'3.8.17、3.8.18（状态恒等式）',[85],units=uu(d1,'kimi.I6'))
atom('online_minimum_output','在线机组实际出力不低于其适用技术最小出力。',d1,'3.8.1、3.8.4（技术可行域）',groups=[99],units=uu(d1,'deepseek.I3'))
atom('bd_shared_physical_capacity','双向设备发电和用电方向共用的物理能力受共同技术上限约束。',d1,'3.8.1、3.8.4（双向技术可行域）',groups=[100])
atom('minimum_up_down_time','当设备具有实际最小开机/停机时长时，启停序列须满足相应持续时间。',d1,'3.8.17、3.8.18（设备参数）',groups=[101])
atom('physical_delivery_capability','能源与辅助服务实际调度必须处于设备真实可交付物理能力范围内。',d1,'3.8.1、3.8.7A',units=uu(d1,'deepseek.I9'))
atom('bid_whole_cent_price','适用报价价格按规则规定的整分精度申报。',d1,'3.8.6、3.8.7',groups=[60])
atom('availability_profile_two_days','容量等调度资料按规定提前两天提交，按交易日各时段形成可用性曲线。',d1,'3.8.4',groups=[61,77])
atom('default_substitute_bid','无新有效报价时采用规则允许的默认、替代或先前有效报价。',d1,'3.8.9、3.8.22',[98])
atom('irlf_publication_april','AEMO按规定每年四月一日前及因子发生变化时公布区内损耗因子。',d1,'3.6.2、3.13.3',groups=[86])

# Parsed domains are explicit rule outputs, distinct from unparsed parameter fields.
atom('energy_quantity_nonnegative','分方向的实际发电/用电/响应数量按非负幅值表示，净量可另带符号。',d1,'3.8.1、3.8.4（数量域）',[68],units=uu(d1,'claude.I1','claude.I3','claude.I4','qwen.I1','deepseek.I1','gemini.I2','seed.I3','kimi.I1','kimi.I2'))
atom('as_quantity_nonnegative','辅助服务实际启用数量按非负幅值表示。',d1,'3.8.7A（数量域）',[68],units=uu(d1,'claude.I5','qwen.I1','deepseek.I1','gemini.I2','seed.I3'))
atom('offer_quantity_nonnegative','各报价档分方向申报数量取非负幅值。',d1,'3.8.6、3.8.7、3.8.7A（数量域）',units=uu(d1,'qwen.I2','grok.I1','seed.I3','seed.E6'))
atom('available_capacity_nonnegative','申报可用容量作为分方向能力幅值取非负值。',d1,'3.8.4（数量域）',[68],units=uu(d1,'grok.I1'))
atom('ramp_magnitude_nonnegative','升速率和降速率按两个非负幅值分别记录。',d1,'3.8.3A（速率域）',units=uu(d1,'grok.I1'))
atom('spot_price_market_range','区域最终现货价处于适用市场底价和市场上限之间。',d1,'3.9.4、3.9.6A',groups=[52])
atom('nonconforming_no_uniform_cash_cost','不合规调度条款不提供统一的每次违约现金成本；不存在其他适用支付机制时该独立目标分项可置零。',d1,'3.8.23、3.8.23A',units=uu(d1,'grok.O5','seed.O4'))
atom('scarcity_valid_bids_dispatch','供应短缺时AEMO尽合理努力调用所有有效且物理可实现的报价，包括上限价报价。',d1,'3.8.14',units=uu(d1,'deepseek.E17'))
atom('daily_available_energy_nonnegative','所报日可用能量作为非负能力幅值表示。',d1,'3.8.4(e)（数量域）',[68])
atom('directional_transfer_nonnegative','网络输送按分方向量表示时各方向传输幅值非负，净潮流可带符号。',d1,'3.8.6A（数量域）',[68])
evidence('sns_bid_price_range',uu(d1,'qwen.E4'))
evidence('sns_whole_mw',uu(d1,'seed.E6'))
evidence('wdr_whole_mw',uu(d1,'seed.E6'))

# Part 2: independent price-setting, procurement and compensation provisions.
evidence('energy_generation_revenue',rr(d2,1)+gg(d2,1))
evidence('energy_load_cost',rr(d2,1))
evidence('transmission_price_loss_map',rr(d2,1,22)+gg(d2,1,12))
evidence('as_market_revenue',rr(d2,2)+gg(d2,2))
atom('energy_same_purchase_sale_price','同地点、同交易时段的同一现货价适用于电能量购买和销售。',d2,'3.9.1(a)(6)',[1,19])
atom('as_purchase_price','确定的相应辅助服务价格适用于购买该服务。',d2,'3.9.1(a)(6A)',[2,20])
atom('regulation_delayed_purchase_price','调节服务价格在适当情形下亦适用于购买延迟服务。',d2,'3.9.1(a)(6B)',[2,21])
atom('spot_price_dispatch_run','各区域参考节点每交易时段现货价由集中调度程序确定。',d2,'3.9.1(a)(2)、3.9.2(c)',[1,12],units=uu(d2,'grok.O1','deepseek.O1'))
atom('as_price_dispatch_run','调度算法每次运行分别确定各地区各项辅助服务价格，沿用到下一次运行。',d2,'3.9.1(a)(2A)、3.9.2A(a)',[2,13,30],units=uu(d2,'grok.O2','deepseek.O2'))
atom('spot_price_last_on_algorithm_failure','调度算法未能运行时沿用最后确定的现货价格。',d2,'3.9.2(c)',[23])
atom('as_price_last_on_algorithm_failure','调度算法未能运行时沿用最后确定的相应辅助服务价格。',d2,'3.9.2A(a)',[31])
atom('spot_marginal_load_value','参考节点现货价等于当地当时满足微小负荷增量的边际供电价值。',d2,'3.9.2(d)',[24],units=uu(d2,'grok.O1'))
atom('pricing_network_effect','网络约束、网络服务可用性和报价影响调度及能源/辅助服务定价。',d2,'3.9.1(a)(4)',[17],units=uu(d2,'grok.O1'))
atom('pricing_energy_loss_effect','网络损耗影响能源现货定价，但不作为辅助服务价格的直接损耗调整项。',d2,'3.9.1(a)(4)',[17])
atom('directed_energy_price_exclusion','受AEMO指令的能源资源仍计入调度，但有关能源报价不参与定价。',d2,'3.9.1(a)(3A)',[14,93],[17,65],units=uu(d2,'seed.I1'))
atom('fixed_as_price_exclusion','受固定约束的辅助服务仍参与调度，但该服务报价不设定相应服务价格。',d2,'3.9.1(a)(3B)',[15,93],[18,65],units=uu(d2,'seed.I1'))
atom('directed_as_price_exclusion','按指令提供辅助服务时有关服务报价不参与该服务定价。',d2,'3.9.1(a)(5)',[16,93],[19,65],units=uu(d2,'seed.E6','seed.I1'))
atom('as_direction_energy_exclusion','辅助服务指令导致能源出力偏离原报价调度时，能源报价不参与现货定价。',d2,'3.9.1(a)(5A)',[18,93],[20],units=uu(d2,'seed.I1'))
atom('test_energy_price_exclusion','因测试被排除集中调度的资源，其能源报价不参与定价。',d2,'3.9.2(k)',[29,93],units=uu(d2,'claude.E18','grok.E5','seed.E5','seed.I1'))
atom('test_as_price_exclusion','因测试被排除集中调度的资源，其相应辅助服务报价不参与定价。',d2,'3.9.2A(d)',[36,93],units=uu(d2,'claude.E19','grok.E5','seed.E6','seed.I1'))
atom('load_shedding_cap_price','在价格尚未确定、供给不足且已对该时段下达削负荷指令时将区域价设为市场上限。',d2,'3.9.2(e)',[25],[25,64])
atom('as_global_local_marginal_price','地区辅助服务价等于对应全局需求边际价格与该地区适用本地需求边际价格之和。',d2,'3.9.2A(b)',[2,32],[13],units=uu(d2,'claude.O2','grok.O2','seed.O2'))
atom('as_negative_price_reset','辅助服务算法价格为负时重置为零。',d2,'3.9.2A(c)(1)',[2,33,94],units=uu(d2,'claude.E7','grok.E7','grok.O2','qwen.I2','deepseek.E5','kimi.E5','seed.O2'))
atom('as_above_cap_reset','辅助服务算法价格超过市场上限时重置为上限。',d2,'3.9.2A(c)(2)',[2,34,94],units=uu(d2,'claude.E8','grok.E7','grok.O2','qwen.I2','deepseek.E5','kimi.E5','seed.O2'))
atom('as_component_cap_reset','全局或本地辅助服务需求的单项边际价超市场上限时，也须逐项重置。',d2,'3.9.2A(c1)',[35],[15],units=uu(d2,'grok.E7','grok.O2','seed.O2'))
evidence('as_negative_price_reset',rr(d2,107)+uu(d2,'claude.I15','gemini.E3','qwen.I2','deepseek.E5','kimi.E5','seed.E11','seed.I1'),'同一3.9.2A(c)(1)以最终零下限表达，不另加范围汇总原子。')
evidence('as_above_cap_reset',rr(d2,107)+uu(d2,'claude.I15','gemini.E4','qwen.I2','deepseek.E5','kimi.E5','seed.E11','seed.I1'),'同一3.9.2A(c)(2)以最终上限表达，不另加范围汇总原子。')
atom('manifest_error_replace_prices','发布后三十分钟内确认的显著错误输入，先用最近正确时段的能源和辅助服务价格替换受影响价格。',d2,'3.9.2B',[1,37],[29,64])
atom('manifest_error_recalculate_energy','显著错误输入价格替换后，按规则重算和调整受影响能源现货价格。',d2,'3.9.2B(e)',[1,37,92],units=uu(d2,'claude.E24','grok.O5'))
atom('intervention_interval_declare','干预事件正在实施的适用交易时段须由AEMO声明为干预定价时段。',d2,'3.9.3(a)',[38])
atom('intervention_counterfactual_price','为现货能源或市场辅助服务直接替代品实施干预时按无干预反事实价格定价。',d2,'3.9.3(b)',[1,26,39],[26,64])
atom('intervention_local_exception','干预取得的服务仅能在不含区域参考节点的受约束局部提供时，继续通常定价。',d2,'3.9.3(b2)',[26,40],[45],units=uu(d2,'grok.E8','deepseek.E9.explicit_and_implicit_constraints..v3'))
atom('intervention_unpriced_exception','干预采购调度算法不确定价格的服务时，继续通常定价。',d2,'3.9.3(b2)',[26,40],[45],units=uu(d2,'deepseek.E9.explicit_and_implicit_constraints..v3'))
atom('intervention_multiple_events','多个同时干预事件下按条款处理可定价服务和附带无定价服务的反事实范围。',d2,'3.9.3(b3)-(b4)',[41])
atom('intervention_transition_window','干预后暂用通常定价的截止为规定首个干预与恢复安全时点各后第二时段中的较晚者。',d2,'3.9.3(c)',[42],[46])
atom('spot_above_cap_reset','未限制现货价超过市场上限时必须将其重置为市场上限。',d2,'3.9.5(a)',[44,94],units=uu(d2,'claude.E1','grok.E2'))
atom('spot_below_floor_reset','未限制现货价低于市场底价时必须将其重置为市场底价。',d2,'3.9.6A(a)',[47,94],units=uu(d2,'claude.E2','grok.E3'))
atom('spot_upper_bound','区域参考节点现货价不得超过适用财年市场上限。',d2,'3.9.4(a)',[43],[8])
atom('spot_lower_bound','区域参考节点现货价不得低于市场底价。',d2,'3.9.6、3.9.6A',[46],units=uu(d2,'claude.E2','gemini.E2','deepseek.E2','kimi.E2'))
evidence('spot_price_market_range',rr(d2,1,106)+gg(d2,56))
atom('market_cap_import_propagation','上限绑定时，向该区域送电的其他区域参考价不超过市场上限除对应方向平均损耗因子。',d2,'3.9.5(c)-(d)',[45],[10],units=uu(d2,'deepseek.I6'))
atom('market_floor_export_propagation','底价绑定时，沿其向外送电方向的其他区域参考价不低于底价乘相应平均损耗因子。',d2,'3.9.6A(c)-(d)',[48],[11],units=uu(d2,'deepseek.I6'))
atom('propagation_average_loss_definition','价格联动所用平均损耗因子按相应时段、流向和受管制互联线的区际损耗方程确定。',d2,'3.9.5(d)、3.9.6A(d)',[101])
atom('market_floor_value','本规则版本市场底价为每MWh负1000澳元。',d2,'3.9.6(a)',[86],units=uu(d2,'claude.E2','claude.E28','claude.I14','kimi.E2','seed.I1'))
atom('market_cap_index_formula','年度市场价格上限按规定基值与RSI比率公式计算。',d2,'3.9.4',groups=[30])
atom('market_cap_round_hundred','年度市场价格上限按最近100澳元取整。',d2,'3.9.4',[84],[31])
atom('market_cap_nondecreasing','新年度市场价格上限不得低于上年度适用上限。',d2,'3.9.4',[85,105],[32])
atom('reliability_standard_eue','年度逐区域预期未供电量不超过相应总需求的0.002%。',d2,'3.9.3C',[87],[39])
atom('interim_reliability_eue','适用临时可靠性标准的预期未供电量不超过相应需求的0.0006%。',d2,'3.9.3C',[88],[40])
atom('panel_cap_cpt_recommendation','可靠性专家组提出上限与累计阈值建议时兼顾可靠性目标及市场完整性风险。',d2,'3.9.3A、3.9.3B',groups=[41])
atom('panel_floor_recommendation','市场底价建议须支持市场出清并考虑避免危及市场完整性。',d2,'3.9.3A、3.9.3B',groups=[42])

atom('network_constrained_dispatch','网络约束强制运行的资源须在有效申报可用性范围服从调度。',d2,'3.9.7(a)',[7,49,95],units=uu(d2,'grok.E6','kimi.E6','grok.O4'))
atom('network_constrained_price_exclusion','网络约束强制运行资源的相应报价不用于现货定价。',d2,'3.9.7(a)',[7,49,93],[21],units=uu(d2,'qwen.E4','seed.E5','seed.I1','grok.O4'))
atom('nonmarket_constrained_dispatch','为列明非市场服务强制运行的资源须按有效可用性服从AEMO调度。',d2,'3.9.7(c)',[7,50,95],units=uu(d2,'grok.O4','deepseek.E10'))
atom('nonmarket_constrained_price_exclusion','为列明非市场服务强制运行的相关资源一般排除其能源报价定价。',d2,'3.9.7(c)',[7,50,93],[23],units=uu(d2,'deepseek.E10','seed.E5','seed.I1','grok.O4'))
atom('inertia_strength_above_min_price','惯量或系统强度机组因服务强制运行时，仅超出最低出力的部分可适用定价例外。',d2,'3.9.7(c)',[7,50,96,103],units=uu(d2,'claude.E17','deepseek.E10','seed.E2'))
atom('constrained_no_low_price_comp','规则所列强制运行资源不能仅因现货价低于报价向AEMO要求价差补偿。',d2,'3.9.7(b)、(d)',[7],[22])

atom('nscas_contract_payment','NSCAS报酬按适用辅助服务、网络支持或连接协议的实际计费条款确定。',d2,'3.11.1(c)、(e)、3.11.5',[4],units=uu(d2,'deepseek.O7','seed.O3'))
atom('sras_contract_payment','系统重启服务报酬按其辅助服务协议确定，区分可用费与实际调用费。',d2,'3.11.1(c)(1)、3.11.7、3.11.9',[5],units=uu(d2,'deepseek.O7','seed.O3'))
atom('transitional_contract_payment','过渡服务报酬按实际辅助服务协议的计价与计费量确定。',d2,'3.11.1(c)(4)、3.11.11',[6],units=uu(d2,'deepseek.O7','seed.O3'))
atom('as_monitoring_equipment','市场辅助服务商按要求安装和维护频率响应监测设备。',d2,'3.11.2(f)',[9,51,102],[77])
atom('as_response_report','市场辅助服务商收到要求后尽快且至迟20工作日内提供规定频率响应报告。',d2,'3.11.2(h)',[9,52,102],[81],units=uu(d2,'seed.O7'))
atom('as_standard_demo','市场辅助服务商按AEMO标准测试程序演示报价服务能力。',d2,'3.11.2(i)',[9,53,102],units=uu(d2,'seed.E14','seed.O7'))
atom('as_compliance_cost','实际发生的辅助服务监测、报告与能力演示支出可计入参与者合规成本。',d2,'3.11.2（参与者实际成本）',[9],units=uu(d2,'seed.O7'))
atom('procurement_preparation_cost','服务投标、资料准备、协商和相关研究实际支出可作为参与者采购参与成本。',d2,'3.11.5、3.11.9、3.11.11（实际成本）',[10])
atom('nscas_testing_cost_recovery','网络服务商可向准NSCAS投标人回收参与或协助测试的合理费用。',d2,'3.11.5(f)',[10])
atom('sras_testing_cost_recovery','网络服务商可向准SRAS提供者回收参与或协助测试的合理费用。',d2,'3.11.9(i)',[10])
atom('nscas_inertia_strength_registration','为填补指定NSCAS缺口而采购的惯量/系统强度生产单元须相应登记，并标示服务强制运行的定价限制。',d2,'3.11.3(c)',[54,103])
atom('nscas_aemo_exclusive_enablement','规定网络支持协议下惯量/系统强度服务自2025-12-02起须能由AEMO启用，除约定外仅AEMO可启用。',d2,'3.11.3(d)',[55])
atom('nscas_call_offers_guidelines','AEMO拟采购必要NSCAS时按招标指南向有能力的主体征集报价。',d2,'3.11.5(a1)',[56])
atom('nscas_test_guidelines','NSCAS准提供者按招标指南测试其设备和服务能力。',d2,'3.11.5(b)',[57])
atom('nscas_nsp_cooperate','网络服务商为NSCAS采购善意协商并提供规定测试协助。',d2,'3.11.5(f)',[58])
atom('nscas_good_faith_negotiate','AEMO及首选NSCAS投标人须善意协商协议条款。',d2,'3.11.5(g)',[59])
atom('nscas_noncompetitive_terms','NSCAS投标不具竞争性时须协商合理条款，尽可能降低总体成本并适当补偿提供者。',d2,'3.11.5(h)',[4,60])
atom('nscas_no_lowest_obligation','AEMO无义务接受最低NSCAS报价。',d2,'3.11.5(e)、(h)',[4,108])
atom('nscas_agreement_compliance','NSCAS提供者须按所订协议履行服务、能力和可用性义务。',d2,'3.11.5(l)',[61],units=uu(d2,'grok.I7','seed.I4'))
atom('nscas_capability_demo','NSCAS提供者依AEMO要求及时演示相关设备能力。',d2,'3.11.5(m)',[9,62])
atom('nscas_models_data','NSCAS投标人提供足够设备数据、模型和参数供网络/电站影响评估。',d2,'3.11.5(b)(5)',[9,10])
atom('sras_minimum_longterm_cost','AEMO尽合理努力以最低长期成本采购满足系统重启标准的SRAS。',d2,'3.11.7(b)',[5,63])
atom('sras_agreement_after_procurement','SRAS采购依规则程序完成后订立辅助服务协议。',d2,'3.11.9(a)',[64])
atom('sras_provider_registration','SRAS提供者须满足注册要求，原文允许的未来注册安排除外。',d2,'3.11.9(b)',[65])
atom('sras_agreement_compliance','SRAS提供者须履行相应辅助服务协议。',d2,'3.11.9(e)',[66],units=uu(d2,'grok.I7','seed.I4'))
atom('sras_capability_demo','SRAS提供者依AEMO要求及时演示重启服务能力。',d2,'3.11.9(f)',[9,67])
atom('sras_models_data','SRAS提供者按要求提供足够设备数据、模型和参数供评估。',d2,'3.11.9(g)',[9,10,68])
atom('sras_good_faith_negotiate','SRAS有关主体须按规则善意协商。',d2,'3.11.9(h)-(i)',[69])
atom('sras_unsolicited_discretion','AEMO无义务接受主动提出的SRAS服务，须依采购目标选择。',d2,'3.11.7(e)(7)',[108])
atom('transitional_procurement_objectives','过渡服务采购同时考虑减排目标、系统安全和尽量降低用户成本。',d2,'3.11.11(a)-(c)',[70])
atom('transitional_security_eligibility','为安全需要采购过渡服务须满足规则关于无合适替代方案的条件。',d2,'3.11.11(b)',[71])
atom('transitional_trial_eligibility','过渡服务可按规定用于新技术或新服务能力的试验。',d2,'3.11.11(b)(2)',[71])
atom('transitional_tender_or_negotiate','过渡服务按指南在可行时竞争招标，或采用准许的直接协商程序。',d2,'3.11.11(d)-(f)',[6])
atom('transitional_good_faith_negotiate','AEMO及过渡服务首选投标人须善意协商条款。',d2,'3.11.11(g)',[72])
atom('transitional_noncompetitive_terms','过渡服务投标不具竞争性时协商合理条款，尽可能降低成本并适当补偿提供者。',d2,'3.11.11(h)',[6,73])
atom('transitional_no_lowest_obligation','AEMO无义务接受最低过渡服务报价。',d2,'3.11.11(f)、(j)',[6,108])
atom('transitional_security_term','安全需要类过渡服务期限不超过三年且终止日不晚于2029-12-01。',d2,'3.11.11(m)(1)',[74,104],units=uu(d2,'claude.E40'))
atom('transitional_trial_term','试验类过渡服务期限不超过十年且终止日不晚于2039-12-01。',d2,'3.11.11(m)(2)',[75,104],units=uu(d2,'claude.E41'))
atom('transitional_registration','过渡服务生产单元须按相应类别登记，并注明强制运行时的定价限制。',d2,'3.11.11(n)',[76,103])
atom('transitional_agreement_compliance','过渡服务提供者须遵守相应辅助服务协议。',d2,'3.11.11(o)',[77],units=uu(d2,'grok.I7','seed.I4'))

atom('intervention_affected_trade_difference','受影响生产单元及网络服务补偿以无干预估计交易额与实际交易额之差为基础。',d2,'3.12.2(a)(1)、(c)(1)',[3,97],[34,69])
atom('intervention_as_trade_difference','合格辅助服务单元干预补偿以无干预估计服务交易额减实际服务交易额为基础。',d2,'3.12.2(a)(3)、(c)(4)',[3,97],[35],units=uu(d2,'grok.O3','deepseek.O6','deepseek.E11.explicit_and_implicit_constraints..v3','kimi.O3.optimization_objective..v3'))
atom('intervention_directed_as_exclusion','构成干预事件的指令所针对辅助服务提供者不享受该项干预补偿。',d2,'3.12.2(a)(3)',[3],units=uu(d2,'grok.O3','deepseek.O6','kimi.O3.optimization_objective..v3'))
atom('intervention_direct_fuel','干预补偿计及事件引起的实际新增或避免燃料费用。',d2,'3.12.2(a1)(1)(i)',[3,8],[69],units=uu(d2,'gemini.O4','grok.O3','deepseek.O6','deepseek.E11.explicit_and_implicit_constraints..v3','kimi.O3.optimization_objective..v3'))
atom('intervention_direct_maintenance','干预补偿计及事件引起的增量维护费用。',d2,'3.12.2(a1)(1)(ii)',[3,8],units=uu(d2,'gemini.O4','grok.O3','deepseek.O6','deepseek.E11.explicit_and_implicit_constraints..v3','kimi.O3.optimization_objective..v3'))
atom('intervention_direct_manning','干预补偿计及事件引起的增量人员费用。',d2,'3.12.2(a1)(1)(iii)',[3,8],units=uu(d2,'gemini.O4','grok.O3','deepseek.O6','deepseek.E11.explicit_and_implicit_constraints..v3','kimi.O3.optimization_objective..v3'))
atom('intervention_load_formula','受影响负荷补偿按非零报价档计算损耗调整参考价减档价乘用电差额，再逐档与零取大并求和。',d2,'3.12.2(d)',[3,78],[3,62,69],units=uu(d2,'deepseek.O6','kimi.O3.optimization_objective..v3'))
atom('intervention_negative_load_difference','出现原文规定的负用电差额时，该负荷整个时段干预补偿为零。',d2,'3.12.2(d) proviso',[3,78,100],[3,33])
atom('intervention_5000_threshold','单次干预事件每参与者净补偿绝对额不足5000澳元时不收付。',d2,'3.12.2(b)',[79],[36,70],units=uu(d2,'kimi.O3.optimization_objective..v3'))
atom('intervention_reserve_exclusion','在相关时段按计划备用合同获调的资源不享受该条干预补偿。',d2,'3.12.2(b1)',[3],[60,80])
atom('intervention_duplicate_comp_exclusion','相同设备/服务及时段已按列明其他制度应获补偿时排除本条重复补偿。',d2,'3.12.2(b1)',[3],[60,80])
atom('intervention_payable_receivable_sign','干预补偿净额为正表示应收，负额绝对值表示向AEMO应付。',d2,'3.12.2(e)',[3,98],units=uu(d2,'grok.O3','deepseek.O6','deepseek.E11.explicit_and_implicit_constraints..v3','kimi.O3.optimization_objective..v3'))
atom('intervention_payment_interest','规则所列干预结算付款按规定起止时间的平均银行票据利率计息。',d2,'3.12.2(e1)',[3])
atom('intervention_time_alignment','干预补偿所用估计、实际交易额及直接成本与规则指定的同一时段或账单期对齐。',d2,'3.12.2(a)、(c)',[97],units=uu(d2,'grok.O3','deepseek.O6','kimi.O3.optimization_objective..v3'))
atom('intervention_adjustment_threshold','干预补偿调整请求的差额须严格大于5000澳元。',d2,'3.12.2(g)',[80],[37,70])
atom('intervention_expert_threshold','调整至少20000澳元且包含该项的额外索赔总额至少100000澳元时交独立专家。',d2,'3.12.2(k)',[81],[38])
atom('intervention_adjustment_deadline','收到干预补偿通知后十五工作日内提出调整请求。',d2,'3.12.2(g)',groups=[59])
atom('intervention_claim_substantiation','调整请求须逐项计算并提供证明其与事件及设施相关的材料。',d2,'3.12.2(g)',groups=[83])
atom('no_reckless_intervention_cause','无合理原因不得故意或鲁莽造成或显著促成干预事件。',d2,'3.12.2(r)-(s)',[82],[67,76])
atom('court_intervention_comp_repayment','法院依法认定相关违规时，须返还已收干预补偿并付从收款至偿还日的银行票据利息。',d2,'3.12.2(r)-(s)',[11,83],[7,67])
atom('claim_magnitude_nonnegative','将请求差额、利息与追收额定义为金额幅值时取非负值，收付方向另记。',d2,'3.12.2（金额记账域）',[99])
atom('actual_submitted_bid_identity','定价或补偿中采用的报价属于相应资源、产品和时段实际提交的有效报价。',d2,'3.9.1(a)(3)-(5A)、3.12.2(d)',[91],units=uu(d2,'seed.I1'))
atom('final_price_unique','每个节点、服务和时段采用经过所有适用重置/替换程序后的唯一最终有效价格。',d2,'3.9.1、3.9.2B(e)',[92])

# Same concrete operational definitions recur as correctly parsed implicit rules.
evidence('generation_monotonic_bids',gg(d2,61))
evidence('generation_bid_reference_conversion',gg(d2,54))
evidence('as_bid_price_range',gg(d2,55))
evidence('actual_ramp',gg(d2,48))
evidence('dispatch_network_limits',gg(d2,57))
evidence('dispatch_supply_demand_balance',gg(d2,58,73))
evidence('dispatch_as_requirements',gg(d2,72))
evidence('online_status_output',rr(d2,90)+uu(d2,'claude.I1','claude.I24','deepseek.I1','kimi.I1'))
evidence('online_minimum_output',uu(d2,'claude.I2','deepseek.I1','kimi.I1'))
evidence('actual_available_cap',uu(d2,'claude.I1','claude.I24','gemini.I1','deepseek.I1','kimi.I1'))
evidence('commit_transition_identity',gg(d2,49))
evidence('minimum_up_down_time',gg(d2,50))
evidence('offered_available_cap',uu(d2,'claude.I9','grok.I1','grok.I2'))
evidence('offer_quantity_nonnegative',gg(d2,84)+uu(d2,'claude.I8','claude.I10','grok.I1','kimi.I6','seed.E4'))
evidence('energy_quantity_nonnegative',rr(d2,89)+uu(d2,'claude.I1','qwen.I1','deepseek.I9'))
evidence('as_quantity_nonnegative',rr(d2,89)+uu(d2,'qwen.I1','deepseek.I9'))
evidence('as_enable_bid_cap',uu(d2,'claude.I16'))
evidence('as_technical_capability',rr(d2,102)+gg(d2,82)+uu(d2,'gemini.I2','qwen.E2','deepseek.I2','kimi.I6','seed.E3'))
atom('as_energy_shared_capacity','同时占用同一不可共享上调余量的辅助服务与能源出力之和不超过机组可用能力。',d2,'3.9.1、3.11.2（联合能力）',groups=[53,63,74,75,78])
atom('as_incremental_running_cost','提供辅助服务实际发生的增量运行/参与成本可作为内部策略成本。',d2,'3.11.2（实际成本）',groups=[71])
atom('private_startup_cost','根据实际启动事件及设备成本参数累计内部启动成本。',d2,'3.9.1、3.12.2（参与者成本模型）',units=uu(d2,'claude.O6','qwen.O5','kimi.O5'))
atom('private_shutdown_cost','根据实际停机事件及设备成本参数累计内部停机成本。',d2,'3.9.1、3.12.2（参与者成本模型）',units=uu(d2,'claude.O6','qwen.O5','kimi.O6'))
atom('private_noload_cost','根据实际在线时长及设备费率累计内部空载成本。',d2,'3.9.1、3.12.2（参与者成本模型）',groups=[6])
atom('contract_service_quantity_nonnegative','非市场合同服务实际供给/交付数量按非负幅值记录。',d2,'3.11.1（数量域）',[89],units=uu(d2,'grok.I7'))
atom('as_not_enabled_zero','未启用或无可用能力时对应辅助服务有效启用量为零。',d2,'3.12.2(c)(4)（数量定义）',[90])
atom('merit_order_dispatch','低于当地现货价的适用能源报价通常获调，受网络、指令及其他可行性条件限制。',d2,'3.9.1(a)(3)',groups=[16])
# A combined energy-price range is a witness of its two separately enacted bounds,
# not an additional summary rule in the denominator.
for target in ('spot_upper_bound','spot_lower_bound'):
 evidence(target,list(A['spot_price_market_range']['evidence']),'同一输出明确列出上下界中的该独立原文界限。')
del A['spot_price_market_range']
evidence('private_generation_running_cost',uu(d2,'claude.O5','qwen.O4','deepseek.O4','kimi.O4','seed.O5'),'生成内容是正常机组实际运行成本，并未表达干预新增/避免费用的资格条件。')
A['network_constrained_price_exclusion']['evidence'].pop('ner_part2::kimi.E6.v3',None)

# Part 3: information obligations, administrative prices and suspension settlement.
evidence('energy_generation_revenue',rr(d3,1)+gg(d3,1,3,4,68))
evidence('energy_load_cost',rr(d3,1))
evidence('wdr_energy_revenue',rr(d3,1)+gg(d3,76,102))
evidence('sns_net_revenue',rr(d3,1))
evidence('as_market_revenue',rr(d3,2)+gg(d3,2,68,81))
# Split actual residue payment mechanisms; the old combined allocation summary is
# not an additional atom alongside its component payment rules.
del A['positive_residue_distribution']
atom('residue_auction_fee_deduction','正结算剩余依规则优先扣回适用拍卖费用。',d1,'3.6.5、3.6.6',units=uu(d1,'claude.O5','deepseek.O4.optimization_objective..v3'))
atom('srd_positive_distribution','合格SRD权利人按其权利/持有单位取得相应正结算剩余分配收入。',d1,'3.6.5、3.6.6',units=uu(d1,'claude.O5','deepseek.O4.optimization_objective..v3','seed.O5'))
evidence('srd_positive_distribution',rr(d3,3),anchor={'document':d3,'clause':'3.13.5A(b)','note':'报告每单位支付额；按持有单位计算同一分配收入。'})
atom('unsold_residue_network_distribution','未售出SRD权利所对应正结算剩余按规则分配给有关协调网络服务商。',d1,'3.6.5、3.6.6',units=uu(d1,'claude.O5','deepseek.O4.optimization_objective..v3'))
atom('srd_auction_acquisition_cost','实际购入SRD单位按相应拍卖清算价计取得成本。',d3,'3.13.5A(a)',[3])

atom('mss_base_compensation','暂停价表基础补偿为认定成本CO减应收交易额RD，负差额置零。',d3,'3.14.5A(d)',[4,57,70],[5,44,82,94,98])
atom('mss_deemed_cost_formula','暂停认定成本CO为发电SOG×BVG、启用服务MWE×BVAS和响应MWDR×BVDR三项之和。',d3,'3.14.5A(d) CO definition',[4,57],[5,82,84])
atom('mss_double_energy_assignment','同时属于送出发电和需求响应的同一电量只归入MWDR，不再计SOG。',d3,'3.14.5A(d) SOG/MWDR definitions',[4,58],[55],units=uu(d3,'claude.E12'))
atom('mss_payment_interest','暂停补偿按规定原账单付款日至补偿付款日的平均银行票据利率计息。',d3,'3.14.5A(b)-(c)',[4,6],[83])
atom('mss_additional_compensation','暂停附加请求为实际直接成本减基础补偿、相关交易额和其他补偿的正差额，实收经AEMO或专家裁定。',d3,'3.14.5B(a)、(f)-(g)',[5,70],[6,45,103],units=uu(d3,'seed.O5'))
atom('mss_directed_additional_exclusion','暂停价表期任一时段受指令者不能按3.14.5B申请该期间附加补偿。',d3,'3.14.5B(b)',[5,64,77],[27],units=uu(d3,'kimi.O4'))
atom('mss_directed_alternative_claim','被排除3.14.5B的受指令参与者可循3.15.7B(a)申请。',d3,'3.14.5B(b)',[64],units=uu(d3,'claude.E19'))
atom('mss_additional_deadline','收到AEMO指定暂停补偿通知后十五工作日内提交附加请求。',d3,'3.14.5B(a)',[63,79],[87],units=uu(d3,'claude.O6','claude.E18'))
atom('mss_expert_threshold','附加请求至少50000澳元时AEMO可交独立专家，较小请求按规则自行审定。',d3,'3.14.5B(f)',[65],[88],units=uu(d3,'claude.O6'))
atom('mss_period_eligibility','暂停补偿及相应附加请求只适用于实际采用暂停价表的期间。',d3,'3.14.5A、3.14.5B',[71],[89],units=uu(d3,'claude.O6','deepseek.O6','kimi.O4','kimi.E13'))
atom('mss_claimant_supply_eligibility','暂停补偿请求人须具备相应资格并在规定期间实际供应能源、辅助服务或需求响应。',d3,'3.14.5A(a)-(d)、3.14.5B(a)',[71],units=uu(d3,'claude.O6','deepseek.O6','kimi.O4','kimi.E13'))
atom('mss_claim_itemized_certified','暂停附加请求须有可核实的相关费用资料，金额受核实和裁定约束。',d3,'3.14.5B(c)',groups=[101])
atom('fuel_cost_formula','燃料单价FC乘热耗E再乘发电电量，得到相应期间的实际燃料费用。',d3,'3.14.5A(e)、3.14.5B(d)',[7],units=uu(d3,'claude.O8','deepseek.O7','kimi.O6','seed.O6'))
atom('voc_cost_formula','每MWh变动运行成本VOC乘实际发电MWh得到相应期间变动运行费用。',d3,'3.14.5A(e)、3.14.5B(d)',[8],units=uu(d3,'claude.O8','deepseek.O7','kimi.O6','seed.O6'))
atom('mss_direct_fuel','暂停期间供应能源/辅助服务/需求响应的合理燃料费用属于可核实直接费用。',d3,'3.14.5B(d)(1)、(d1)(1)',[7],[9,69,95],units=uu(d3,'claude.O6'))
atom('mss_direct_maintenance','暂停期间供应相关服务所需的增量维护费用属于可核实直接费用。',d3,'3.14.5B(d)(2)、(d1)(2)',[9],[9,69,95],units=uu(d3,'claude.O6'))
atom('mss_direct_manning','暂停期间供应相关服务所需的增量用工费用属于可核实直接费用。',d3,'3.14.5B(d)(3)、(d1)(3)',[10],[9,69,95],units=uu(d3,'claude.O6'))
atom('mss_other_direct_cost','暂停期间供应相关服务所合理发生的其他直接费用可纳入请求。',d3,'3.14.5B(d)(4)、(d1)(4)',[11],[9,69,77,95],units=uu(d3,'claude.O6'))
evidence('private_startup_cost',gg(d3,77))
evidence('private_noload_cost',gg(d3,77))
atom('mss_aemo_administration_fee','AEMO按暂停补偿方法向附加请求人回收管理费用，该费与补偿差额机制区别核算。',d3,'3.14.5B(e)',[12],[10,78,96],units=uu(d3,'kimi.O4'))
atom('aemc_actual_claim_fee','AEMC可向有关请求人回收审查行政限价补偿的实际费用。',d3,'3.14.6',[13],[11,96])
atom('aemc_claim_fee_prepayment','AEMC可要求有关请求人在审查前预付全部或部分费用。',d3,'3.14.6',[13],[11])
atom('market_information_request_fee','AEMO可按提供成本就参与者请求的非保密市场信息收费。',d3,'3.13.1(a)',[14],[12,78])
atom('registered_information_request_fee','向注册参与者提供规定请求资料可回收合理成本，指定网络服务商请求适用豁免。',d3,'3.13.3(l)(11)',[14],[12])
atom('nonregistered_report_copy_fee','向非注册参与者提供SRD拍卖/结算报告副本可收取适当成本份额。',d3,'3.13.5A(c)',[14],[12])
atom('nonregistered_published_information_fee','向非注册参与者提供规则要求公开的市场信息采用8.7.6规定的收费基础。',d3,'3.13.8(b)',[14])

atom('participant_notify_information_changes','参与者在适用时间表期限内通知AEMO已报信息的变化。',d3,'3.13.2(h)',[15,74],[73])
atom('aemo_publish_information_changes','AEMO在适用时间表期限内公布已报信息的变化。',d3,'3.13.2(h)',[15],[73])
atom('confidentiality_withholding_ground','满足商业敏感/保密及非基本市场运作所必需等原文条件的信息可适用拒绝提供例外。',d3,'3.13.3(i)',[16],[36])
atom('detriment_withholding_ground','按原文权衡损害和更大公共利益后满足条件的信息可适用拒绝提供例外。',d3,'3.13.3(i)',[16],[36])
atom('generally_available_must_provide','一般可获得的信息不能援引保密或损害例外拒绝提交。',d3,'3.13.3(i)',[16,17],[37])
atom('aggregation_individual_gen_max','聚合资源须逐成员确定/提供其最大可调度发电能力；该值界定成员发电能力上界。',d3,'3.13.3(b)-(b1)',[18],units=uu(d3,'claude.E20','gpt.E4.v1'))
atom('aggregation_individual_bd_consumption_max','聚合中的每个双向单元须单列其最大可调度用电能力。',d3,'3.13.3(b)-(b1)',[18],[29],units=uu(d3,'gpt.E4.v1'))
for key,stmt in [('aggregation_load_count','聚合计划负荷须报告所含个体负荷数量。'),('aggregation_sns_count','聚合网络服务须报告所含个体网络服务数量。'),('aggregation_wdr_count','聚合需求响应须报告所含个体响应单元数量。')]:
 atom(key,stmt,d3,'3.13.3(b)-(b1)',[18],units=uu(d3,'gpt.E4.v1'))
atom('bvd_planned_six_weeks','计划变更报价校验数据须至少提前六周通知AEMO。',d3,'3.13.3', [19],[30,73],units=uu(d3,'gpt.E5.v1'))
atom('bvd_unplanned_prompt','非计划报价校验数据变化须不无故迟延通知AEMO。',d3,'3.13.3',[20],[30,73],units=uu(d3,'gpt.E5.v1'))
atom('bvd_annual_review','AEMO至少每年与参与者协商审查报价校验数据。',d3,'3.13.3',[21])
atom('bvd_required_information','参与者须提交规则要求的完整报价校验数据。',d3,'3.13.3',groups=[35])
atom('bids_consistent_bvd','实际报价须与适用报价校验数据一致。',d3,'3.13.3（校验约束）',groups=[75])
atom('held_information_request','AEMO持有合法请求的资料时尽快向注册参与者提供，遵守获准格式、保密及模型源代码限制。',d3,'3.13.3(k)-(l)',[22])
atom('connection_information_embargo','连接和设备资料按规则保留至协议签署与投运前三个月两者较早的允许披露时点。',d3,'3.13.3',[23])
evidence('irlf_publication_april',rr(d3,24)+uu(d3,'gpt.E10.v1'))
atom('esoo_annual_report','AEMO在每年8月31日前发布覆盖未来十年的ESOO及规定内容。',d3,'3.13.3',[25])
atom('esoo_material_change_notice','ESOO所涉重大变化须按规则尽快通知。',d3,'3.13.3',[26])
atom('publish_mt_pasa','按时间表每周公布中期PASA规定输出。',d3,'3.13.4(a)-(b)',[27])
atom('publish_st_pasa','按时间表每日公布短期PASA覆盖期间每半小时的规定输出。',d3,'3.13.4(c)-(d)',[28])
for key,stmt,clause in [
 ('predispatch_load_forecast','每日半小时预调度表含计及规定响应及备用的峰值负荷预测。','3.13.4(f)(1)'),
 ('predispatch_energy_forecast','每日半小时预调度表含各区域及全系统用电能量预测。','3.13.4(f)(2)'),
 ('predispatch_loss_forecast','每日半小时预调度表含区际损耗因子预测。','3.13.4(f)(3)'),
 ('predispatch_gen_availability','每日预调度表含各区域发电及双向机组可用量汇总。','3.13.4(f)(4)'),
 ('predispatch_as_availability','每日预调度表含各区域各辅助服务可用量汇总。','3.13.4(f)(4)'),
 ('predispatch_supply_surplus','每日预调度表含各区域供求余缺及备用短缺预测。','3.13.4(f)(5)'),
 ('predispatch_as_surplus','每日预调度表含各地区辅助服务供求余缺预测。','3.13.4(f)(5)'),
 ('predispatch_nonscheduled_allowance','每日预调度表披露规定预测中的非计划发电MW预留量。','3.13.4(f)(5A)'),
 ('predispatch_allowance_adjusted_value','每日预调度表披露规定预测值加相关非计划发电预留量的值。','3.13.4(f)(5B)'),
 ('predispatch_interregional_support','每日预调度表披露邻区补充本区短缺的可行性及预期互联线潮流。','3.13.4(f)(6)(i)'),
 ('predispatch_interconnector_capability','每日预调度表披露互联线传输能力及网络测试的预计影响。','3.13.4(f)(6)(ii)'),
 ('predispatch_binding_network','每日预调度表披露网络约束可能绑定的时间和地点。','3.13.4(f)(6)(iii)')]:
 atom(key,stmt,d3,clause,[29],note='原记录明确引用预调度表列明的对应内容；按原文独立字段义务拆分，不另外计整表汇总。')
atom('publish_energy_price_forecast','每日按预调度数据公布各参考节点适用时段的现货价格预测。',d3,'3.13.4(g)',[30])
atom('publish_as_price_forecast','每日按预调度数据公布各参考节点各服务的辅助服务价格预测。',d3,'3.13.4(g)',[30])
atom('publish_price_sensitivity','随半小时价格预测公布对负荷或发电/双向机组可用量变化的预期敏感度。',d3,'3.13.4(h)',[31])
atom('predispatch_update_three_hours','预调度表和现货价预测按时间表及重大变化更新，间隔最多三小时。',d3,'3.13.4(j)',[32])
atom('publish_significant_price_cause','发生AEMO认定的显著预测价变化时公布供需及网络方面的原因。',d3,'3.13.4(k)',[33])
atom('publish_dispatch_spot_five_minutes','每次调度算法运行后五分钟内公布各参考节点现货价。',d3,'3.13.4(m)',[34])
atom('publish_dispatch_as_five_minutes','每次调度算法运行后五分钟内公布各参考节点各辅助服务价格。',d3,'3.13.4(m)',[34])
atom('publish_interval_rrp_five_minutes','每交易时段结束后五分钟内公布该时段各地区参考价。',d3,'3.13.4(o)',[35])
for key,stmt in [
 ('publish_daily_actual_prices','每日公布前一交易日各时段实际区域能源参考价。'),
 ('publish_daily_actual_as_prices','每日公布前一交易日各时段实际辅助服务价格。'),
 ('publish_daily_actual_load_generation','每日公布前一交易日各区域及全系统实际负荷和发电MW。'),
 ('publish_daily_actual_loss_factors','每日公布前一交易日各时段实际区际损耗因子。'),
 ('publish_daily_actual_network_constraints','每日公布前一交易日各时段网络约束及列明的附加网络信息。')]:
 atom(key,stmt,d3,'3.13.4(p)',[36])
for key,stmt,clause in [
 ('publish_daily_rebids','每日公布前一交易日重报次数、时点及提供的原因。','3.13.4(s)(1)'),
 ('publish_daily_bidder_identity','每日公布前一交易日报价提交者身份。','3.13.4(s)(2)'),
 ('publish_daily_bid_prices','每日公布前一交易日最终报价价格。','3.13.4(s)(3)'),
 ('publish_daily_bid_quantities','每日公布前一交易日逐时段最终申报数量。','3.13.4(s)(4)'),
 ('publish_daily_telemetered_ramp','每日公布前一交易日各适用资源的遥测爬坡率。','3.13.4(s)(5)'),
 ('publish_daily_inflexibility','每日公布前一交易日不灵活时段标识及对应理由。','3.13.4(s)(6)'),
 ('publish_daily_semi_unit_uigf','每日公布前一交易日每半计划单元按UIGF确定的逐时段可用量。','3.13.4(s)(7)'),
 ('publish_daily_semi_regional_uigf','每日公布前一交易日各区域半计划单元可用量汇总。','3.13.4(s)(8)'),
 ('publish_daily_bd_soc','每日公布适用双向单元前一交易日逐时段实际SOC，排除规定抽蓄类别。','3.13.4(s)(9)')]:
 atom(key,stmt,d3,clause,[37])
evidence('publish_daily_telemetered_ramp',gg(d3,99),'候选只明确表达遥测爬坡率披露，不覆盖同报告其他字段。')
for key,stmt in [('publish_daily_generation_dispatch','每日公布前一交易日各资源逐时段获调发电量。'),('publish_daily_wdr_dispatch','每日公布前一交易日各资源逐时段获调需求响应量。'),('publish_daily_sns_dispatch','每日公布前一交易日各资源逐时段获调网络服务量。'),('publish_daily_load_dispatch','每日公布前一交易日各资源逐时段获调负荷量。')]:
 atom(key,stmt,d3,'3.13.4(t)(1)',[38])
atom('publish_daily_semi_flag','每日公布前一交易日半计划机组每时段是否适用半调度条件。',d3,'3.13.4(t)(2)',[38])
atom('actual_publication_held_data_only','规定实际资源数据的公开义务仅适用于AEMO实际持有/可获得的数据。',d3,'3.13.4(v)、(y)',[39,78])
atom('dispatch_publish_nonscheduled_allowance','每次调度运行后五分钟内公布预测地区需求所用非计划发电MW预留量。',d3,'3.13.4(x)(1)',[40])
atom('dispatch_publish_nonscheduled_total','每次调度运行后五分钟内公布各参考节点非计划发电/双向资源实际发电汇总。',d3,'3.13.4(x)(2)',[40])
atom('dispatch_publish_load_plus_nonscheduled','每次调度运行后五分钟内公布算法负荷加非计划实发汇总的值。',d3,'3.13.4(x)(3)',[40])
atom('publish_inclusive_exclusive_demand','每时段公布各参考节点含/不含非计划实发的两种需求，两者相差相应实际发电汇总。',d3,'3.13.4(aa)',[41])
atom('confidential_uigf_notification','按时间表以电子保密方式通知半计划发电商上次预调度所用UIGF，两次通知最多相隔三小时。',d3,'3.13.4(ab)',[42])
atom('publish_as_requirement_forecast','每日公布预调度范围内各地区逐时段各辅助服务需求预测。',d3,'3.13.4',[43])

atom('admin_cap_value','项目规则版本行政价格上限为每MWh600澳元。',d3,'3.14.1(a)',[44],units=uu(d3,'claude.O3','claude.I4','claude.E1','kimi.O1','kimi.E1','seed.I2'))
atom('admin_floor_negative_cap','行政底价为行政上限的相反数，本版本为每MWh负600澳元。',d3,'3.14.1(b)',[44],units=uu(d3,'claude.O3','claude.I4','claude.E2','kimi.O1','kimi.E1','kimi.E2'))
atom('cpt_index_formula','累计价格阈值按规定基值和RSI比率进行年度指数计算。',d3,'3.14.1',[45],[21,22])
atom('cpt_round_hundred','年度累计价格阈值取整至最近100澳元。',d3,'3.14.1',[45],[22],units=uu(d3,'claude.I11'))
atom('cpt_nondecreasing','新年度累计价格阈值不得低于上年度值。',d3,'3.14.1',[45],[22,50])
atom('cpt_positive_domain','累计价格阈值按正金额表示。',d3,'3.14.1（阈值域）',groups=[49])
atom('admin_energy_trigger','能源连续2016交易时段的累计价格达到规定阈值时触发相应行政定价期。',d3,'3.14.2(c)(1)',groups=[18],units=uu(d3,'seed.E7'))
atom('admin_as_trigger','相应辅助服务连续2016交易时段的累计价格达到规定阈值时触发行政定价期。',d3,'3.14.2(c)(3)',groups=[19],units=uu(d3,'seed.E7'))
atom('admin_same_day_continuation','当日此前发生规定行政价格期时按规则延续相应行政期。',d3,'3.14.2(c)(2)',groups=[20],units=uu(d3,'seed.E7'))
atom('admin_procedures_continue','行政期PASA、集中调度及能源/辅助服务定价程序继续依规则运行。',d3,'3.14.2(d)',[46])
atom('admin_energy_upper_price','适用能源行政期中未限制价格超过行政上限时按行政上限定价。',d3,'3.14.2(d1)(1)',[47,75,76],[3,13,42,47,71])
atom('admin_energy_lower_price','适用能源行政期中未限制价格低于行政底价时按行政底价定价。',d3,'3.14.2(d1)(2)',[47,75,76],[3,14,42,47,71])
atom('admin_as_upper_price','适用行政期中相应辅助服务价格超过行政上限时按该上限定价。',d3,'3.14.2(d2)',[75,76],[15,48,81])
evidence('as_negative_price_reset',gg(d3,48),'行政期仍沿用3.9.2A(c)(1)同一服务零下限，不新建状态特定重复原子。')
atom('admin_cap_import_propagation','行政上限绑定时进口来源区参考价不超过行政上限除方向平均损耗因子。',d3,'3.14.2(e)',[48],[16])
atom('admin_floor_export_propagation','行政底价绑定时出口方向其他地区参考价不低于底价乘方向平均损耗因子。',d3,'3.14.2(e)',[48],[17])
atom('suspension_black_system_ground','发生黑系统可构成依法暂停市场的事由。',d3,'3.14.3(a)',[49,50],[33])
atom('suspension_emergency_direction_ground','正式紧急状态下的辖区暂停指令可构成法定暂停事由。',d3,'3.14.3(a)',[49,50],[33])
atom('suspension_impossible_rules_ground','市场不能依规则运作时可构成法定暂停事由。',d3,'3.14.3(a)',[49,50],[33])
atom('suspension_not_ordinary_intervention','普通限价、指令或干预本身不单独构成暂停市场事由。',d3,'3.14.3',[50])
atom('suspension_declaration','市场暂停须由AEMO作出声明并依规则无迟延发布。',d3,'3.14.3',[51],[33])
atom('suspension_effective_period','暂停从声明所在交易时段开始，并持续至宣布恢复的适用时点。',d3,'3.14.4',[52],[66])
atom('suspension_impracticable_price_schedule','暂停且普通调度/定价不可行时采用相应能源与辅助服务暂停价表。',d3,'3.14.5(a)-(b)',[53,75,76],[72],units=uu(d3,'claude.O4'))
atom('suspension_admin_limits','暂停价表价格仍服从当期适用行政限价及损耗联动规定。',d3,'3.14.5(c)',[54,75,76],[34])
atom('suspension_no_specified_adjustment','暂停价表价格不按列明削负荷/干预调整条款再定价。',d3,'3.14.5(c)',[54],[67])
atom('suspension_no_error_review','暂停价表价格不适用3.9.2B错误输入价格复核。',d3,'3.14.5(c)',[54],[67])
atom('suspension_schedule_publication','暂停定价方法及价表在首次适用日前至少十四日公布。',d3,'3.14.5',[55],[65])
atom('suspension_import_price_propagation','向暂停价表地区净送电的相邻地区参考价不超过暂停价除方向平均损耗因子。',d3,'3.14.5(d)',[56],[23])
evidence('spot_price_dispatch_run',rr(d3,75)+gg(d3,100),'实际表达正常状态按集中调度定价。')
evidence('admin_energy_upper_price',rr(d2,1,27)+gg(d2,27,64),'明确引用3.14.2(d1)的能源行政限价。')
evidence('admin_energy_lower_price',rr(d2,1,27)+gg(d2,27,64),'明确引用3.14.2(d1)的能源行政限价。')
evidence('suspension_impracticable_price_schedule',rr(d2,1,28)+gg(d2,28,64)+uu(d2,'grok.I5'),'明确引用3.14.5的市场暂停定价。')

atom('benchmark_generation_value','发电补偿基准BVG等于同区同类容量加权平均基准成本BCav乘1.15。',d3,'3.14.5A(e)',[59],[24],units=uu(d3,'claude.O5'))
atom('benchmark_unit_cost','单位基准成本BC等于燃料单价FC乘热耗E加每MWh变动运行费VOC。',d3,'3.14.5A(e)',[60],[8],units=uu(d3,'claude.E13','claude.O5'))
atom('benchmark_isp_inputs','基准成本的燃料、热耗和变动运行费取规定ISP等价输入。',d3,'3.14.5A(e)',[60],[90],units=uu(d3,'claude.E13'))
atom('benchmark_missing_inputs','无等价输入时FC和E分别默认1，VOC默认0。',d3,'3.14.5A(e)',[60,73],[91],units=uu(d3,'claude.E13'))
atom('benchmark_as_value','辅助服务补偿基准BVAS等于同区同类BCav乘0.15再除每小时交易时段数n。',d3,'3.14.5A(f)',[61],[25],units=uu(d3,'claude.O5'))
atom('benchmark_wdr_value','需求响应补偿基准BVDR等于AEMO所选可比类别平均基准成本BCEav乘1.15。',d3,'3.14.5A(f1)',[62],[26],units=uu(d3,'claude.O5'))
atom('intervals_per_hour_definition','辅助服务基准换算中的n为每小时包含的正整数交易时段数。',d3,'3.14.5A(f) n definition',[61],[56])
atom('admin_claim_cost_exceeds_revenue','行政限价补偿请求资格要求适用期间成本严格超过同期现货收入。',d3,'3.14.6(a)-(b)',[66],[7,46,79])
atom('admin_claim_eligible_event_actor','行政限价请求必须发生相应地区限价事件且主体属于列明合格类别。',d3,'3.14.6(a)-(b)',[72],[7])
atom('admin_network_cost_region','市场网络服务商行政限价请求仅计向相关地区输电的适用成本。',d3,'3.14.6(b)',[66],[92])
atom('admin_opportunity_cost_claim','行政限价补偿可依适用指南/方法核算经证明的机会成本，不能任意把未约束价格差当获赔额。',d3,'3.14.6(d)',groups=[70,74],units=uu(d3,'claude.E17'))
atom('admin_direct_cost_claim','行政限价补偿的直接费用按适用指南/方法及真实资料核定。',d3,'3.14.6(d)',groups=[74,93],units=uu(d3,'claude.E17'))
atom('admin_claim_notice_five_days','在获知规定限价资格期间结束后的五工作日内履行申请通知义务。',d3,'3.14.6(h)-(i)',[79],[31],units=uu(d3,'claude.O7'))
atom('admin_direct_decision_45days','仅直接成本案件通常在正式开始审查后45工作日内公布最终决定，依法公告延长的除外。',d3,'3.14.6(k)-(n)、(t)-(u)',[67])
atom('admin_opportunity_method_35days','涉及机会成本案件通常在正式开始后35工作日内发布方法并征求意见。',d3,'3.14.6(o)',[68])
atom('admin_opportunity_submissions_20days','机会成本方法征询的意见期通常不得少于二十工作日。',d3,'3.14.6(p)',[68])
atom('admin_opportunity_decision_35days','机会成本案件通常在意见截止后三十五工作日内发布最终决定。',d3,'3.14.6(q)',[68])
atom('admin_decision_extension','复杂性或重大变化等规定情形可按公告程序延长相关审查期限。',d3,'3.14.6(t)-(u)',[67,68,79])
atom('aemo_information_six_years','AEMO以合理便利检索的形式保留依规则提交的信息至少六年。',d3,'3.13.8(d)',[69])

atom('submit_approved_format','按正常或获准的后备安排，以适用电子模板/格式向AEMO提交信息。',d3,'3.13.2(a)-(c)',[74])
atom('revisions_same_format','修订已提交的信息使用与原始信息相同的适用格式，获准替代安排除外。',d3,'3.13.2(j)',[74],[63])
atom('bid_submission_deadline','报价及重报应在对应申报类型的最终有效截止时点前提交。',d3,'3.13.2、3.13.4',groups=[61])
atom('receipt_timestamp','电子收件有时间戳时，以该时间戳认定实际提供时间。',d3,'3.13.2',groups=[62])
atom('information_not_misleading','对规定信息请求的答复不得有实质虚假或误导。',d3,'3.13.3A(g)(1)',groups=[39])
atom('technical_information_good_practice','对规定请求提供的技术信息按良好电力行业实践准备。',d3,'3.13.3A(g)(2)',groups=[39])
atom('information_current_intentions','对规定信息请求的答复须反映参与者当前意图与最佳估计。',d3,'3.13.3A(g)(3)',units=uu(d3,'claude.E32'))
atom('nmi_permitted_uses','NMI等受限制识别资料只可用于原文许可的用途。',d3,'3.13.12(g)',groups=[38])
atom('emissions_weighted_intensity','公布的排放强度按实际发电量对各机组排放系数加权平均。',d3,'3.13.14',groups=[32])
atom('emission_factor_nonnegative','适用发电排放系数取非负值。',d3,'3.13.14（模型域）',groups=[58])
atom('emission_intensity_nonnegative','发电排放强度按非负量表示。',d3,'3.13.14（模型域）',groups=[60])
evidence('energy_quantity_nonnegative',gg(d3,40,59))
evidence('as_quantity_nonnegative',gg(d3,41,86))
evidence('offer_quantity_nonnegative',gg(d3,43))
evidence('actual_available_cap',uu(d3,'claude.I2'))
evidence('as_technical_capability',gg(d3,86))
atom('wdr_settlement_quantity_nonnegative','合格需求响应结算量按非负响应幅值记录。',d3,'3.14.5A(d)（MWDR域）',groups=[85])
atom('average_interconnector_loss_positive','用于区际价格传播的平均损耗因子取正值。',d3,'3.14.2、3.14.5（有效换算域）',groups=[57])
atom('mss_customer_cost_recovery','AEMO按规定从市场客户回收暂停补偿成本。',d3,'3.14.5A',groups=[64])
for key,stmt in [('benchmark_fc_nonnegative','所解析基准燃料价格FC取非负值。'),('benchmark_heat_nonnegative','所解析基准热耗E取非负值。'),('benchmark_voc_nonnegative','所解析基准变动运行费VOC取非负值。')]:
 atom(key,stmt,d3,'3.14.5A(e)（模型输入域）',groups=[51])
for key,stmt,g in [('bvg_nonnegative','发电补偿基准BVG按非负价值表示。',52),('bvas_nonnegative','辅助服务补偿基准BVAS按非负价值表示。',53),('bvdr_nonnegative','需求响应补偿基准BVDR按非负价值表示。',54)]:
 atom(key,stmt,d3,'3.14.5A（价值域）',[70],[g])
for key,stmt in [('direct_cost_nonnegative','将实际直接费用定义为成本幅值时取非负值。'),('opportunity_cost_nonnegative','经认定机会费用作为成本幅值时取非负值。'),('administration_fee_nonnegative','管理费用按应付费用幅值取非负值。'),('information_fee_nonnegative','信息费用按应付费用幅值取非负值。')]:
 atom(key,stmt,d3,'3.14.5B、3.14.6、信息收费（金额域）',[70])
evidence('mss_base_compensation',gg(d3,80),'直接表达同一基础补偿的非负处理，不另加补偿汇总域原子。')
evidence('mss_additional_compensation',gg(d3,80),'直接表达同一附加补偿的非负处理，不另加补偿汇总域原子。')
atom('admin_award_nonnegative','行政限价补偿实际获准金额按非负应收幅值表示，未获补偿记零。',d3,'3.14.6（获准金额域）',[70],[80])
atom('direct_only_excludes_opportunity','仅直接费用的行政限价请求不计机会费用。',d3,'3.14.6 direct cost only claim definition',groups=[93])
atom('admin_claim_substantiation','行政限价请求须以实际直接费用和依指南认可机会费用为基础，并有足够资料证明。',d3,'3.14.6(d)-(e)',groups=[74])
evidence('intervention_as_trade_difference',uu(d2,'qwen.O3'))
evidence('intervention_direct_maintenance',uu(d2,'qwen.O3'))
evidence('intervention_direct_manning',uu(d2,'qwen.O3'))
evidence('administration_fee_nonnegative',gg(d3,10,11))
evidence('information_fee_nonnegative',gg(d3,12))

STATUS='complete'
REVIEWED=[d1,d2,d3]
PENDING=[]
def export():
 atoms=[]
 for x in A.values():
  y=dict(x);y['evidence']=sorted(x['evidence'].values(),key=lambda z:z['unit']);atoms.append(y)
 witnessed=defaultdict(set)
 for a in atoms:
  assert a['anchors'] and a['evidence'],a['id']
  for e in a['evidence']:
   allowed={i['round']for i in U[e['unit']]['instances']}
   assert set(e['rounds'])<=allowed,(a['id'],e)
   witnessed[e['unit']].update(e['rounds'])
 missing={u:sorted({i['round']for i in x['instances']}-witnessed[u])for u,x in U.items()if {i['round']for i in x['instances']}-witnessed[u]}
 if STATUS=='complete':assert not missing,missing
 reference_atoms=[a for a in atoms if any(3 in e['rounds']for e in a['evidence'])]
 counts={m:[sum(any(U[e['unit']]['model']==m and r in e['rounds']for e in a['evidence'])for a in reference_atoms)for r in(1,2,3)]for m in('gpt','claude','gemini','grok','qwen','deepseek','kimi','seed')}
 result={'market':'ner','status':STATUS,'reviewed_documents':REVIEWED,'atoms':atoms,'pending':PENDING,
  'reference_atom_count':len(reference_atoms),'coverage_counts':counts,
  'reviewed_correct_content_versions':len(U),'unmapped_rounds':missing,
  'review_notes':[
   '参照并集来自全部八模型第三轮人工yes，按独立原文规则拆分后去重；第一二轮仅有的内容版本也逐条登记，当前均可对应第三轮并集中的规则。',
   '直接逐单位登记原子证据，不导入旧GPT宽松对应，不建立复合记录传递闭包。正确性沿用原人工标签；原子拆分和来源对应为助手研究标注。',
   '复合记录按实际表达的不同对象、产品、资格、收费机制或原文披露字段拆分；同一完整公式及其符号改写不按代数运算拆碎。未另外计welfare目标汇总、合并价格区间标题或整份报价披露标题。',
   '例：NER1的3.8.1(b)完整总目标分别支持消费价值及发电、需求响应、网络服务、辅助服务成本分项；不会因同一记录含这些分项而将它们互相合并。',
   '例：NER3 GPT的每日最终报价明细依3.13.4(s)(1)-(9)拆分；Seed只明确遥测爬坡率的记录仅覆盖publish_daily_telemetered_ramp，不覆盖身份、价量或SOC。',
   '跨册去重例1：NER1/NER2/NER3实际启用量乘相应地区和产品市场服务价的收入共用as_market_revenue；市场服务报价成本另属dispatch_as_bid_cost。',
   '跨册去重例2：三册实际发电结算电量乘连接点价格共用energy_generation_revenue；采购电能成本、需求响应和网络服务净收益各自保留独立原子。',
   '跨册去重例3：NER1的区内损耗因子年度/变更公告与NER3四月一日前公告共用irlf_publication_april；公告义务不与损耗因子计算公式混合。',
   '实际分支边界：单体/聚合需求响应基线或价格暴露报零分别登记，Claude仅单体表述不覆盖聚合任一成员触发分支；聚合批准条件、聚合参数加总与可用容量上界分别登记。',
   '记录本身表达的有效隐含域约束可以入池；未从未计数的参数字段单独创造原子。参数含义用于解释已解析表达式，且不重新否决原人工yes。',
   '对生成内容相同而前两轮核验说明为空的版本，明确定位原文后沿用其当轮已有人工yes；不同内容版本分别审查。每个证据的rounds仅为该精确版本的实际人工yes轮次。']}
 (B/'ner_union_review.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':export()
