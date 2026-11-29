"""NER source-rule correspondence; human yes is authoritative; no reference deduplication."""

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
OLD=json.loads((B/'ner_review.json').read_text())
M=defaultdict(list);WHY=defaultdict(list);EVIDENCE=defaultdict(list)
U={doc+'::'+u['id']:u for doc,d in D.items() if d['market']=='ner' for u in d['units']}
REF={doc+'::'+r['id']:doc+'::'+r['unit'] for doc,d in D.items() if d['market']=='ner' for r in d['references']}
G={}
for doc,d in D.items():
 if d['market']!='ner':continue
 groups=defaultdict(list)
 for u in d['units']:
  if u['model']!='gpt':groups[core_reason(u['record'].get('check_reason',''))or u['record']['description']].append(doc+'::'+u['id'])
 G[doc]=dict(enumerate(groups.values(),1))
def rid(doc,n):return f'{doc}::R{n:03d}'
def add(doc,refs,units,why):
 if isinstance(refs,int):refs=[refs]
 if isinstance(units,str):units=[units]
 for ref in refs:
  rr=rid(doc,ref) if isinstance(ref,int) else ref
  assert rr in REF,rr
  for unit in units:
   unit=unit if '::'in unit else doc+'::'+unit
   assert unit in U,unit
   key=(rr,U[unit]['model'])
   if [unit]not in M[key]:M[key].append([unit])
   if why not in WHY[key]:WHY[key].append(why)
   ek=(rr,U[unit]['model'],(unit,))
   if why not in EVIDENCE[ek]:EVIDENCE[ek].append(why)
def grp(doc,refs,groups,why):
 if isinstance(groups,int):groups=[groups]
 add(doc,refs,[u for g in groups for u in G[doc][g]],why)
def source_rule(name,refs,units):
 # A universal candidate can cover several actor-specific branches. This does
 # not imply those GPT branches cover each other; add GPT counterparts explicitly.
 allunits=list(dict.fromkeys(units))
 for ref in refs:add(ref.split('::')[0],[ref],allunits,name)
def rr(doc,*ns):return [rid(doc,n)for n in ns]
def uu(doc,*ids):return [doc+'::'+x for x in ids]
def gg(doc,*ns):return [u for n in ns for u in G[doc][n]]
# Preserve prior AND evidence groups; explicit source mappings below independently
# establish when a constituent is itself the same concrete original requirement.
for x in OLD['matches']:
 key=(x['reference'],x['model'])
 for a in x['alternatives']:
  if a not in M[key]:M[key].append(a)
  EVIDENCE[(x['reference'],x['model'],tuple(a))].append('旧复核联合证据保留：'+x['reason'])
 WHY[key].append('保留旧复核的联合证据（组内AND），不因宽泛辅助条件拆开：'+x['reason'])
# Identity is rule identity, conditional only on each round's existing human yes.
for ref,unit in REF.items():add(ref.split('::')[0],[ref],unit,'GPT自身同一正确内容版本对应同一原文规则。')
d1,d2,d3='ner_part1','ner_part2','ner_part3'
# Part 1: retain concrete actors/actions; shared chapter numbers alone are not tags.
source_rule('3.4.1 能源按连接点现货价格与实际电量计收入',rr(d1,1),gg(d1,1,114,115,116,118))
source_rule('3.4.1及3.8.7B 需求响应按连接点实际电量计市场价值',rr(d1,2),gg(d1,5))
source_rule('3.8.7 常开负荷高价减载、常关负荷低价增载的报价参与规则',rr(d1,3,28),gg(d1,103))
source_rule('3.8.6A(g) 网络服务交付端收入减接收端支出',rr(d1,5,24),gg(d1,30))
source_rule('3.6.2(c) 输电/虚拟节点价格按区内损耗因子折算',rr(d1,6,64,93),uu(d1,'claude.E30.v3','grok.E7.v3','kimi.E7.v3','kimi.I8.v3')+gg(d1,114))
source_rule('3.6.2(b1) 双区内损耗因子按AEMO程序选用',rr(d1,6,79),uu(d1,'grok.E7.v3'))
source_rule('3.6.3 原始电量乘配电损耗因子得到调整总电量',rr(d1,7,65,92),gg(d1,43)+uu(d1,'kimi.I8.v3'))
source_rule('3.6.5及3.6.6 结算剩余向规则指定网络服务商/SRD权利人分配或追收',rr(d1,8),uu(d1,'claude.O5.v3')+gg(d1,74,89,111,121))
source_rule('3.8.17 慢启动机组自行承诺方能获调度并通知同步安排',rr(d1,9,57,84,85),gg(d1,26,27,84)+uu(d1,'claude.I18.v3','kimi.E1.v3'))
source_rule('3.8.4(c)及3.8.1(b)(2) 有效申报可用容量限制实际调度',rr(d1,11,12,69),gg(d1,45,46,50,98)+uu(d1,'grok.E10.v3'))
source_rule('3.8.1 以消费报价价值减发电、需求响应、网络服务与辅助服务报价成本',rr(d1,12),gg(d1,38,65,66,67,68,69,88,103))
source_rule('3.8.2(d) 遥测足以支持实际调度方可接受资源报价',rr(d1,13,99),[])
source_rule('3.8.6(a) 正自调度水平的减载档总量等于自调度水平',rr(d1,14,75),gg(d1,9))
source_rule('3.8.6 增载报价介于零和损耗调整市场上限',rr(d1,15),gg(d1,7))
source_rule('3.8.6 减载报价为负且不低于损耗调整市场底价',rr(d1,16),gg(d1,8))
source_rule('3.8.6、6A、7、7A、7B 各适用资源每方向/服务最多十个价格档',rr(d1,17,18,22,28,33,38,76),gg(d1,40))
source_rule('3.8.6、6A、7、7A、7B 按各交易时段申报逐档MW及适用升降速率',rr(d1,17,18,22,28,33,38),gg(d1,41))
source_rule('3.8.6 发电及双向资源报价档价格单调排列',rr(d1,19,77),uu(d1,'claude.E1.v3','grok.E1.v3','deepseek.E1.v3','kimi.E15.v3','seed.E4.v3'))
source_rule('3.8.6A 网络服务逐方向报价档价格单调排列',rr(d1,23,77),uu(d1,'claude.E25.v3','deepseek.E1.v3','kimi.E15.v3'))
source_rule('3.8.7 计划负荷报价档价格单调排列',rr(d1,29,77),uu(d1,'deepseek.E1.v3','kimi.E15.v3'))
source_rule('3.8.7A 辅助服务报价档价格单调排列',rr(d1,34,77),uu(d1,'claude.E9.v3','seed.E4.v3'))
source_rule('3.8.6(h) 发电报价由连接点价格除适用损耗因子折至参考节点',rr(d1,20,78),gg(d1,11,90,93))
source_rule('3.8.6及3.8.7 各报价档申报整数MW',rr(d1,21,32),uu(d1,'claude.E5.v3','grok.E4.v3','kimi.E16.v3','seed.E6.v3'))
source_rule('3.8.6A(h) 网络服务连接点价格按适用输电/配电损耗映射',rr(d1,25,78,93),uu(d1,'claude.E29.v3'))
source_rule('3.8.6A(i) 网络服务报价受损耗调整市场上下限约束',rr(d1,26),gg(d1,29))
source_rule('3.8.6A(j) 网络服务每档申报整数MW交付数量',rr(d1,27),uu(d1,'claude.E5.v3','claude.E27.v3','grok.E4.v3','kimi.E16.v3'))
source_rule('3.8.7(f) 负荷报价由连接点价格除适用损耗因子折至参考节点',rr(d1,30,78),gg(d1,12,90,93,119))
source_rule('3.8.7(h) 负荷报价严格介于损耗调整市场底价与上限之间',rr(d1,31),gg(d1,12,119))
source_rule('3.8.7(l) 负荷各报价档总量不超过最大容量',rr(d1,32),uu(d1,'claude.E11.v3','deepseek.E8.v3'))
source_rule('3.8.7A(g) 辅助服务报价介于零与市场上限之间',rr(d1,35),gg(d1,14))
source_rule('3.8.7A(i) 辅助服务每个价格档申报整数MW',rr(d1,36),uu(d1,'claude.E5.v3','grok.E4.v3','kimi.E16.v3','seed.E6.v3'))
source_rule('3.8.7A 辅助服务启用须在规定响应/技术能力范围内',rr(d1,37),gg(d1,47,91)+uu(d1,'deepseek.I9.v3'))
source_rule('3.8.7B(e) 需求响应报价按连接点损耗折算、聚合采用因子1',rr(d1,39,78),gg(d1,13,90,93))
source_rule('3.8.7B 需求响应报价受损耗调整市场上下限约束',rr(d1,40),gg(d1,13,90,93))
source_rule('3.8.7B 需求响应各报价档总容量不超过最大响应量',rr(d1,41),uu(d1,'claude.E12.v3','deepseek.E8.v3'))
source_rule('3.8.2A(b) 单体需求响应申报可用量不超过最大响应能力',rr(d1,42),uu(d1,'claude.E13.v3'))
source_rule('3.8.2A(b)(2) 聚合需求响应申报可用量受聚合最大响应能力限制',rr(d1,42,100),gg(d1,17)+uu(d1,'deepseek.I8.v3'))
source_rule('3.8.2A(c) 基线不合规的单体或含该单体的聚合响应申报为零',rr(d1,43),gg(d1,18))
source_rule('3.8.2A(d) 可能受现货价暴露的单体或聚合响应申报为零',rr(d1,44),gg(d1,19))
source_rule('3.8.3A 申报升降速率处于适用区间并保留物理/安全例外',rr(d1,46),gg(d1,20,76,83))
source_rule('3.8.3A 低于最低爬坡要求时申报安全可达的最大速率',rr(d1,47),gg(d1,21,83))
source_rule('3.8.22 价格档单价固定、重报仅改变获准容量及技术字段',rr(d1,49,97),gg(d1,22,62))
source_rule('3.8.22A 获知引起改报的重大变化后尽快重报',rr(d1,50),gg(d1,113))
source_rule('3.8.22A 禁止虚假或误导的报价/重报',rr(d1,51),gg(d1,85,117,120))
source_rule('3.8.19 普通资源声明不灵活后按固定水平调度',rr(d1,10,52,81),gg(d1,24))
source_rule('3.8.19 半计划资源不灵活声明为最大水平限制',rr(d1,10,53,81),uu(d1,'claude.E22.v3','deepseek.E11.v3','kimi.E19.v3','seed.I5.v3'))
source_rule('3.8.1(b)(2) 半计划资源调度不超过无约束间歇发电预测',rr(d1,11,12,53,80),gg(d1,25))
source_rule('3.8.19 不灵活曲线四段非负、前两段至多30分钟、总时长小于60分钟',rr(d1,54),gg(d1,23,81,92,94))
source_rule('3.8.19 从零启动调度与所申报不灵活曲线保持一致',rr(d1,55,86),gg(d1,58,81,92,94))
source_rule('3.8.1(b)(5)及3.8.10 实际调度须满足区内/区际网络约束',rr(d1,11,12,58,89),gg(d1,55,79,109))
source_rule('3.8.10 网络约束采用全面协同优化形式或满足条件的替代形式',rr(d1,59),uu(d1,'deepseek.E16.v3','kimi.E5.v3','kimi.E20.explicit_and_implicit_constraints..v3'))
source_rule('3.8.1(b)(9)、(e2) 满足各服务的全局和本地辅助服务需求',rr(d1,11,12,60,90),gg(d1,56,79))
source_rule('3.8.1(b)(10)及3.8.16 同区同参考报价档按容量比例调度',rr(d1,12,61,91),gg(d1,39,96,107,112))
source_rule('3.8.23 不合规响应的资源失去相关定价资格并遵从补救调度',rr(d1,62,82),gg(d1,59)+uu(d1,'seed.O4.v3'))
source_rule('3.8.23 不合规辅助服务资源服从固定约束/补救指令',rr(d1,83),uu(d1,'grok.I6.v3','seed.O4.v3'))
source_rule('3.6.1 区际损耗因子用于相邻区域参考价的边际损耗调整',rr(d1,66,94),gg(d1,78,105))
source_rule('3.8.4等 分方向申报容量/调度幅值及辅助服务启用量非负',rr(d1,68),gg(d1,45,46,47,50,73,97,100)+uu(d1,'seed.I3.v3','grok.E4.v3','kimi.E16.v3'))
source_rule('3.8.4(e) 有日能量约束的发电资源累计调度受日可用能量限制',rr(d1,11,70),gg(d1,51))
source_rule('3.8.4(e) 双向资源净发电量受相应日能量约束',rr(d1,11,71),uu(d1,'claude.I9.v3','gemini.E4.v3','deepseek.E9.v3'))
source_rule('3.8.4(e) 有日能量约束的负荷累计用电受日可用能量限制',rr(d1,11,72),uu(d1,'claude.I9.v3','gemini.E4.v3','deepseek.E9.v3'))
source_rule('3.8.4(e) 需求响应在申报日能量限额时累计响应受其限制',rr(d1,11,73),uu(d1,'claude.I10.v3','gemini.E4.v3','deepseek.E9.v3'))
source_rule('3.8.3A、3.8.22 相邻调度量变化受有效申报升降速率限制',rr(d1,11,74),gg(d1,48,77,79))
source_rule('3.8.2及3.8.6 实际调度由自调度基点加增载减减载构成',rr(d1,75),gg(d1,49,106))
source_rule('3.8.4及3.8.17、18 机组可用容量须与开停和同步状态一致',rr(d1,11,12,85),gg(d1,57,84,98))
source_rule('3.8.6A(g) 网络服务送收电量遵守公布的流量损耗关系',rr(d1,5,24,87),gg(d1,30))
source_rule('3.8.1(a) 区域供需平衡纳入发用电、交换、损耗和非计划负荷',rr(d1,12,88),gg(d1,72,79,104))
source_rule('3.8.1(b)(4) 集中调度遵守电力系统安全约束',rr(d1,11,12),gg(d1,71))
source_rule('3.6.6 区域需求份额为本区域年需求除相关总需求',rr(d1,95),gg(d1,36))
# Generic network inequalities did not identify the negative-residue intervention rule.
for model in ('deepseek','qwen'):
 M.pop((rid(d1,96),model),None);WHY.pop((rid(d1,96),model),None)
source_rule('3.8.1(b)(11)、3.8.10(c)(5) 网络约束指南包含负结算剩余管理',rr(d1,12,96),gg(d1,109))
source_rule('3.8.3(b2)-(b4) 聚合须遵守AEMO批准条件及成员能力限制',rr(d1,100),gg(d1,87))
source_rule('3.8.2A(e) 不合规需求响应资源遵守AEMO通知的可用容量限制',rr(d1,45),uu(d1,'seed.O4.v3'))
# Prune grouped candidates whose generated rule concerned a different quantity.
def remove(refs,units):
 for ref in refs:
  for unit in units:
   k=(ref,U[unit]['model'])
   if k in M:
    M[k]=[a for a in M[k]if a!=[unit]]
    if not M[k]:M.pop(k);WHY.pop(k,None)
remove(rr(d1,11,12,69),uu(d1,'qwen.I1.v3','qwen.I2.v3'))
remove(rr(d1,70),uu(d1,'claude.I10.v3'))
remove(rr(d1,68),uu(d1,'deepseek.I9.v3'))
# Part 2: price-setting, intervention compensation, and service agreements.
source_rule('3.9.1(a)(6) 同地点同时段电能量现货价用于售购电交易额',rr(d2,1,19),gg(d2,1))
source_rule('3.9.1(b)-(c) 输电连接点价格等于区域参考价乘适用区内损耗因子',rr(d2,1,22),gg(d2,1,12))
source_rule('3.9.1(a)(7A)及3.12.2(c)(4) 实际辅助服务启用量乘该服务有效地区价格',rr(d1,4)+rr(d2,2)+rr(d3,2),gg(d1,2)+gg(d2,2)+gg(d3,2,68,81))
source_rule('3.11.1、3.11.5 按NSCAS合同计价和结算',rr(d2,4),uu(d2,'deepseek.O7.v3','seed.O3.v3'))
source_rule('3.11.1、3.11.7 按SRAS辅助服务协议计价和结算',rr(d2,5),uu(d2,'deepseek.O7.v3','seed.O3.v3'))
source_rule('3.11.1、3.11.11 按过渡服务协议计价和结算',rr(d2,6),uu(d2,'deepseek.O7.v3','seed.O3.v3'))
source_rule('3.9.7 受约束强制运行不能仅因现货价低于报价领取补偿',rr(d2,7),gg(d2,22))
source_rule('3.12.2 干预补偿纳入实际发生/避免的直接运行成本',rr(d2,3,8,97),gg(d2,4,34)+uu(d2,'qwen.O3.v3','seed.I5.v3'))
source_rule('3.11.2(f) 安装维护频率响应监测设备',rr(d2,9,51,102),gg(d2,77))
source_rule('3.11.2(h) 按要求尽快且20工作日内提交频率响应报告',rr(d2,9,52,102),uu(d2,'seed.O7.v3')+gg(d2,81))
source_rule('3.11.2(i) 按标准程序演示市场辅助服务能力',rr(d2,9,53,102),uu(d2,'seed.O7.v3','seed.E14.v3'))
source_rule('3.12.2(r)-(s) 法院认定违规后返还补偿并付银行票据利息',rr(d2,11,83),gg(d2,7,67))
source_rule('3.9.1(a)(2)及3.9.2(c) 各时段参考节点现货价由集中调度形成',rr(d2,12),uu(d2,'grok.O1.v3')+gg(d3,100))
source_rule('3.9.2A(a) 调度运行逐地区逐服务确定辅助服务价格',rr(d2,13,30),uu(d2,'claude.O2.v3','grok.O2.v3'))
source_rule('3.9.1(a)(3A) 指令能源资源仍计调度但有关报价不参与定价',rr(d2,14,93),gg(d2,17,65))
source_rule('3.9.1(a)(3B) 固定约束辅助服务仍参与调度但有关服务报价不定价',rr(d2,15,93),gg(d2,18,65))
source_rule('3.9.1(a)(5) 指令辅助服务报价不参与相应服务定价',rr(d2,16,93),gg(d2,19,65)+uu(d2,'seed.E6.v3'))
source_rule('3.9.1(a)(5A) 辅助服务指令改变能源出力时能源报价不定价',rr(d2,18,93),gg(d2,20))
source_rule('3.9.2(d) 节点现货价是当地增量负荷的边际供电价值',rr(d2,24),uu(d2,'grok.O1.v3'))
source_rule('3.9.2(e) 未定价且不能供应全部负荷并已削负荷时设市场上限',rr(d2,25),gg(d2,25,64))
source_rule('3.9.3 干预直接替代能源/辅助服务时按无干预反事实价格定价',rr(d2,26,39),gg(d2,26,64))
source_rule('3.9.2及3.14.2 行政定价期采用行政价格限制',rr(d2,27)+rr(d3,47),gg(d2,27,64)+gg(d3,3,13,14,42,47,71))
source_rule('3.9.2及3.14.5 市场暂停时采用暂停定价规定',rr(d2,28),gg(d2,28,64)+gg(d3,4,72))
source_rule('3.9.2(k) 因测试被排除集中调度的能源报价不定价',rr(d2,29,93),uu(d2,'claude.E18.v3','grok.E5.v3','seed.E5.v3'))
source_rule('3.9.2A(d) 因测试被排除集中调度的服务报价不定价',rr(d2,36,93),uu(d2,'claude.E19.v3','grok.E5.v3','seed.E6.v3'))
source_rule('3.9.2A(b) 区域服务价格为适用全局和本地需求边际价之和',rr(d2,2,32),gg(d2,13)+uu(d2,'claude.O2.v3','grok.O2.v3','seed.O2.v3'))
source_rule('3.9.2A(c)(1) 辅助服务负价重置为零',rr(d2,2,33,94,107),uu(d2,'claude.E7.v3','claude.I15.v3','gemini.E3.v3','qwen.I2.v3','deepseek.E5.v3','kimi.E5.v3','seed.E11.v3','seed.I1.v3','grok.E7.v3','grok.O2.v3','seed.O2.v3'))
source_rule('3.9.2A(c)(2) 辅助服务价格不得超过市场上限并按上限重置',rr(d2,2,34,94,107),uu(d2,'claude.E8.v3','claude.I15.v3','gemini.E4.v3','qwen.I2.v3','deepseek.E5.v3','kimi.E5.v3','seed.E11.v3','seed.I1.v3','grok.E7.v3','grok.O2.v3','seed.O2.v3'))
source_rule('3.9.2A(c1) 辅助服务全局/本地单项边际价格超限也重置',rr(d2,2,35),gg(d2,15)+uu(d2,'grok.E7.v3','grok.O2.v3','seed.O2.v3'))
source_rule('3.9.2B 显著错误输入按最近正确价格替换并按规则重算',rr(d2,37,92),gg(d2,29,64))
source_rule('3.9.3(b2)-(b3) 不含参考节点的局部需要或无市场价服务继续普通定价',rr(d2,26,40),gg(d2,42)+uu(d2,'grok.E8.v3','deepseek.E9.explicit_and_implicit_constraints..v3'))
source_rule('3.9.3(c) 干预初期普通定价过渡窗以两个规定时点较晚者为限',rr(d2,42),gg(d2,43))
source_rule('3.9.4及3.9.5 区域现货价不得超过市场上限',rr(d2,43,106),gg(d2,8,56))
source_rule('3.9.5 区域现货价超限须重置到市场上限',rr(d2,44,94),uu(d2,'claude.E1.v3','grok.E2.v3'))
source_rule('3.9.5(c)-(d) 上限绑定节点的进口来源区按方向平均损耗因子联动限价',rr(d2,45,101),gg(d2,10)+uu(d2,'deepseek.I6.v3'))
source_rule('3.9.6及3.9.6A 区域现货价不得低于市场底价',rr(d2,46,106),uu(d2,'claude.E2.v3','gemini.E2.v3','deepseek.E2.v3','kimi.E2.v3')+gg(d2,56))
source_rule('3.9.6A 区域现货价低于底价须重置到市场底价',rr(d2,47,94),uu(d2,'claude.E2.v3','grok.E3.v3'))
source_rule('3.9.6A(c)-(d) 底价绑定节点的出口方向按平均损耗因子联动限价',rr(d2,48,101),gg(d2,11)+uu(d2,'deepseek.I6.v3'))
source_rule('3.9.7(a) 网络约束强制运行按有效可用量调度且报价不定价',rr(d2,49,95),gg(d2,21)+uu(d2,'qwen.E4.v3','seed.E5.v3','grok.O4.v3'))
source_rule('3.9.7(c) 非市场服务强制运行依可用量调度且适用定价排除',rr(d2,50,95),gg(d2,23)+uu(d2,'deepseek.E10.v3','grok.O4.v3','seed.E5.v3'))
source_rule('3.9.7(c) 惯量/系统强度强制运行仅最低出力以上部分适用定价例外',rr(d2,50,96,103),uu(d2,'claude.E17.v3','deepseek.E10.v3','seed.E2.v3'))
source_rule('3.11.5、3.11.9、3.11.11 非市场服务提供者须遵守各自辅助服务协议',rr(d2,61,66,77),uu(d2,'grok.I7.v3','seed.I4.v3'))
source_rule('3.11.11 安全需要类过渡服务同时受三年期限与2029-12-01终止日限制',rr(d2,74,104),uu(d2,'claude.E40.v3'))
source_rule('3.11.11 新技术试验类过渡服务同时受十年期限与2039-12-01终止日限制',rr(d2,75,104),uu(d2,'claude.E41.v3'))
source_rule('3.12.2(c)(3)、(d) 受影响负荷逐非零报价档计算干预用电差额补偿',rr(d2,3,78,97),gg(d2,3,62,69)+uu(d2,'deepseek.O6.v3','kimi.O3.optimization_objective..v3'))
source_rule('3.12.2(d) 负荷规定电量差为负时该时段补偿归零',rr(d2,3,78,100),gg(d2,3,33))
source_rule('3.12.2(a) 受影响发电/网络按未干预估计与实际交易额之差补偿',rr(d2,3,97),gg(d2,34))
source_rule('3.12.2(c)(4) 辅助服务按估计与实际交易额之差补偿',rr(d2,3,97),gg(d2,35))
source_rule('3.12.2(e) 单次事件每参与者净补偿绝对额不足5000美元不收付',rr(d2,79),gg(d2,36,70)+uu(d2,'kimi.O3.optimization_objective..v3'))
source_rule('3.12.2(g) 调整索赔须大于5000美元',rr(d2,80),gg(d2,37,70))
source_rule('3.12.2 调整至少20000且额外索赔合计至少100000时转独立专家',rr(d2,81),gg(d2,38))
source_rule('3.12.2 无合理原因不得故意或鲁莽造成或显著促成干预事件',rr(d2,82),gg(d2,67,76))
source_rule('3.9.4 年度市场上限取整至最近100美元',rr(d2,84),gg(d2,31))
source_rule('3.9.4 新年度市场上限不得低于上年度',rr(d2,85,105),gg(d2,32))
source_rule('3.9.6 市场底价规定为-1000美元每MWh',rr(d2,86),uu(d2,'claude.E2.v3','claude.E28.v3','deepseek.E2.v3','kimi.E2.v3','claude.I14.v3'))
source_rule('3.9.3C 常规可靠性标准预期缺供电量不超过0.002%',rr(d2,87),gg(d2,39))
source_rule('3.9.3C 临时可靠性标准预期缺供电量不超过0.0006%',rr(d2,88),gg(d2,40))
source_rule('3.9.7、3.12.2及3.11.1 分方向调度、启用和合同服务数量取非负幅值',rr(d2,89),gg(d2,51,84)+uu(d2,'grok.I7.v3','claude.I10.v3','kimi.I6.v3'))
source_rule('3.9.7 离线而不可用时相应有效调度量为零',rr(d2,90),uu(d2,'claude.I1.v3','claude.I24.v3','deepseek.I1.v3','kimi.I1.v3'))
source_rule('3.12.2(e) 正净补偿为应收、负净补偿为应付',rr(d2,3,98),uu(d2,'grok.O3.v3','deepseek.O6.v3','deepseek.E11.explicit_and_implicit_constraints..v3','kimi.O3.optimization_objective..v3'))
source_rule('3.11.2 市场辅助服务实际供给符合公布的服务能力/性能规范',rr(d1,37)+rr(d2,102),gg(d2,82)+uu(d2,'seed.E3.v3','gemini.I2.v3','qwen.E2.v3','deepseek.I2.v3','kimi.I6.v3'))
source_rule('3.9.1、3.9.2、3.9.2A、3.9.7 所列指令、固定约束、测试、强制运行报价排除定价',rr(d2,14,15,16,18,29,36,49,50,93),uu(d2,'seed.I1.v3'))
source_rule('3.12.2(a0)-(b1) 储备调度或列明其他制度已赔偿时排除重复补偿',rr(d2,3),gg(d2,60,80))
source_rule('3.8.6(h) 同一发电资源各价格档单调',rr(d1,19,77),uu(d2,'claude.I23.v3'))
source_rule('3.8.3A 采用已申报升降速率约束相邻时段出力变化',rr(d1,11,74),gg(d2,48))
source_rule('3.8.6(h) 已折至区域参考点的发电能源报价受市场上下限校验',rr(d1,20),gg(d2,54))
source_rule('3.8.7A 启用报价本身在零和市场上限之间',rr(d1,35),gg(d2,55))
remove(rr(d1,69,85),uu(d1,'deepseek.I3.v3'))
remove(rr(d2,3,8,97),uu(d2,'seed.I5.v3'))
remove(rr(d2,89),uu(d2,'claude.I9.v3'))
add(d1,12,REF[rid(d1,69)],'GPT同轮正确可用容量规则定位3.8.1(b)(2)，对应复合调度参照中的同一具体容量要求。')
add(d3,16,REF[rid(d3,17)],'GPT关于一般可获得信息不得援保密例外拒交的正确解析，对应R016复合规则中的同一具体分支。')
add(d3,50,REF[rid(d3,49)],'GPT R049与R050均明确同一三类法定暂停触发事由；无需重现R050补充的其他排除说明。')
# Part 3: information, administrative/suspension prices, and compensation.
source_rule('按已发布现货价格和实际结算发电量计算正常能源收入',rr(d3,1),gg(d3,1,68,76,102))
source_rule('3.14.5A(d) 暂停基础补偿为三项认定成本减应付交易额并将负差额置零',rr(d3,4,57),gg(d3,5,44,82,94,98)+uu(d3,'kimi.E6.v3'))
source_rule('3.14.5A(b)-(c) 暂停补偿按法定期间平均银行票据利率计息',rr(d3,4,6),gg(d3,83))
source_rule('3.14.5A(d) 兼为发电与需求响应的同一电量只计入MWDR',rr(d3,4,58),gg(d3,55)+uu(d3,'claude.E12.v3'))
source_rule('3.14.5B(a) 暂停附加补偿为实际直接成本扣既有补偿、交易额和其他补偿的正差额',rr(d3,5),gg(d3,6,103)+uu(d3,'seed.O5.v3'))
source_rule('3.14.5B(b) 任一时段受指令者整个期间不得申领附加暂停补偿',rr(d3,5,64,77),gg(d3,27)+uu(d3,'kimi.O4.v3'))
source_rule('3.14.5A(e)、3.14.5B(d) 燃料成本按燃料单价、热耗与实际电量计算',rr(d3,7),gg(d3,8,9,69,95))
source_rule('3.14.5A(e) 单位变动运行成本乘发电量形成期间VOC费用',rr(d3,8),gg(d3,8))
source_rule('3.14.5B(d)、(d1) 暂停供应能源/辅助服务/需求响应的增量维护为直接成本',rr(d3,9),gg(d3,9,69,95)+uu(d3,'claude.O6.v3'))
source_rule('3.14.5B(d)、(d1) 暂停供应能源/辅助服务/需求响应的增量用工为直接成本',rr(d3,10),gg(d3,9,69,95)+uu(d3,'claude.O6.v3'))
source_rule('3.14.5B(d)、(d1) 与暂停期间供应相关的其他合理直接成本可列入请求',rr(d3,11),gg(d3,9,69,77,95)+uu(d3,'claude.O6.v3'))
source_rule('3.14.5B(e) AEMO按暂停补偿方法回收附加请求管理费',rr(d3,12),gg(d3,10,78,96)+uu(d3,'kimi.O4.v3'))
source_rule('3.14.6 AEMC可回收实际审查成本并要求预付',rr(d3,13),gg(d3,11,96))
source_rule('3.13 提供信息/报告按适用规定回收提供成本',rr(d3,14),gg(d3,12,78))
source_rule('3.13.2(h) 已报信息变化按时间表通知AEMO并由其发布',rr(d3,15),gg(d3,73))
source_rule('3.13.3 保密/商业敏感或适用损害条件下的信息豁免',rr(d3,16),gg(d3,36))
source_rule('3.13.3 一般可获得的信息不能援保密/损害例外拒交',rr(d3,16,17),gg(d3,37))
source_rule('3.13.3(b)-(b1) 聚合资源仍须逐成员报告最大发电及双向最大用电能力',rr(d3,18),uu(d3,'claude.E20.v3','claude.E21.v3','gpt.E4.v1'))
source_rule('3.13.3 计划变更报价校验数据至少提前六周通知',rr(d3,19),gg(d3,30,73)+uu(d3,'gpt.E5.v1'))
source_rule('3.13.3 非计划报价校验数据变化不无故迟延通知',rr(d3,20),gg(d3,30,73)+uu(d3,'gpt.E5.v1'))
source_rule('3.13.3及3.6.2 每年四月一日前及发生变化时发布区内损耗因子',rr(d3,24),uu(d3,'gpt.E10.v1')+gg(d1,86))
source_rule('3.13.4(s) 每日发布前一交易日最终报价及实际可用量明细中的遥测爬坡率',rr(d3,37),gg(d3,99))
source_rule('3.14.1 行政上限600且行政底价为其相反数',rr(d3,44),uu(d3,'claude.O3.v3','claude.I4.v3','claude.E1.v3','claude.E2.v3','kimi.O1.v3','kimi.E1.v3','kimi.E2.v3','seed.E1.v3','seed.E2.v3','seed.I2.v3'))
source_rule('3.14.1 累计价格阈值按RSI公式计算、整百取整且不得降低',rr(d3,45),gg(d3,21,22,50))
source_rule('3.14.2(d1)-(d2) 能源行政定价采用对应行政上限与底价',rr(d3,47,75,76),gg(d3,3,13,14,42,47,71))
source_rule('3.14.2(e) 行政期辅助服务价格按行政上限限制',rr(d3,75,76),gg(d3,15,48,81))
source_rule('3.14.2 绑定行政上限的进口路径按平均损耗因子向外传递限制',rr(d3,48),gg(d3,16))
source_rule('3.14.2 绑定行政底价的出口路径按平均损耗因子向外传递限制',rr(d3,48),gg(d3,17))
source_rule('3.14.3 仅黑系统、正式紧急状态指令或无法依规则运行等法定事由可暂停市场',rr(d3,49,50),gg(d3,33))
source_rule('3.14.3 市场暂停以AEMO声明为前提',rr(d3,51),gg(d3,33))
source_rule('3.14.4 暂停从声明所在交易时段开始生效',rr(d3,52),gg(d3,66))
source_rule('3.14.5(a)-(b) 暂停且常规定价不可行才采用能源及服务暂停价表',rr(d3,53,75,76),gg(d3,72)+uu(d3,'claude.O4.v3'))
source_rule('3.14.5(c) 暂停价格仍受适用行政限制和损耗调整',rr(d3,54,75,76),gg(d3,34))
source_rule('3.14.5(c) 暂停价表排除指定价格调整及3.9.2B复核',rr(d3,54),gg(d3,67))
source_rule('3.14.5 暂停定价方法及价格表至少提前十四日发布',rr(d3,55),gg(d3,65))
source_rule('3.14.5(d) 向暂停价表节点送电的其他区域受价格除方向平均损耗因子的上限',rr(d3,56),gg(d3,23))
source_rule('3.14.5A(e) 发电基准值为容量加权同类同区平均成本乘1.15',rr(d3,59),gg(d3,24)+uu(d3,'claude.O5.v3'))
source_rule('3.14.5A(e) 基准成本等于FC乘E加VOC',rr(d3,60),uu(d3,'claude.O5.v3','claude.E13.v3','deepseek.E11.v3','kimi.E8.v3'))
source_rule('3.14.5A(e) 无等价输入时FC/E各取1、VOC取0',rr(d3,60,73),gg(d3,91)+uu(d3,'claude.E13.v3'))
source_rule('3.14.5A(f) 辅助服务基准为加权平均成本乘0.15除每小时交易时段数',rr(d3,61),gg(d3,25)+uu(d3,'claude.O5.v3'))
source_rule('3.14.5A(f1) 需求响应基准为AEMO所选可比类别平均成本乘1.15',rr(d3,62),gg(d3,26)+uu(d3,'claude.O5.v3'))
source_rule('3.14.5B(a) 暂停附加请求在收到AEMO通知后15工作日内提交',rr(d3,63,79),gg(d3,87)+uu(d3,'claude.O6.v3','claude.E18.v3'))
source_rule('3.14.5B(f) 附加请求至少50000美元时可转独立专家',rr(d3,65),gg(d3,88)+uu(d3,'claude.O6.v3'))
source_rule('3.14.6(a)-(b) 行政限价补偿以资格期间实际成本高于同期现货收入为必要条件',rr(d3,66),gg(d3,7,46,79))
source_rule('3.14.5A(d) 基础暂停补偿负差额归零',rr(d3,70),gg(d3,5,44,82,94,98))
source_rule('3.14.5B(a) 附加暂停请求限于未获其他补偿覆盖的正差额',rr(d3,70),gg(d3,6,45,103))
source_rule('3.14.5A、3.14.5B 暂停补偿仅用于相应暂停价表期间的合格请求人',rr(d3,71),gg(d3,89)+uu(d3,'claude.O6.v3','deepseek.O6.v3','kimi.O4.v3','kimi.E13.v3'))
source_rule('3.14.6(a)-(b) 行政限价补偿须发生适用限价事件且属于合格类别',rr(d3,72),gg(d3,7))
source_rule('3.13.2 资料提交/变更符合适用时间表及电子系统格式',rr(d3,74),gg(d3,61,63,73))
source_rule('3.14.6(h)-(i) 行政限价索赔依规定五工作日通知窗口提出',rr(d3,79),gg(d3,31))
source_rule('正常市场状态按集中调度确定现货价',rr(d3,75),gg(d3,100))
source_rule('3.9.1(a)(4) 网络约束影响实际调度及由该调度形成的价格',rr(d2,17),gg(d2,57)+uu(d2,'grok.O1.v3'))
source_rule('3.9.1(a)(3)-(5A) 定价候选使用相应资源、时段、产品的有关能源/服务报价',rr(d2,91),uu(d2,'seed.I1.v3'))
source_rule('3.8.23(b) 已认定不合规的半计划资源不得设定现货价',rr(d1,63),uu(d1,'claude.I20.v3','grok.I9.v3','seed.O4.v3'))
# Offered quantities alone do not establish positivity of actual dispatched volume.
remove(rr(d2,89),uu(d2,'claude.I8.v3','claude.I10.v3','grok.I1.v3','kimi.I6.v3','seed.E4.v3','seed.E4.v1'))
source_rule('3.9.7 实际发电出力按非负方向幅值记录、停机为零',rr(d2,89),uu(d2,'claude.I1.v3','deepseek.I1.v3','kimi.I1.v3'))
PENDING=[{
 'reference':rid(d2,20),
 'models':['claude','gemini','grok','qwen','deepseek','kimi','seed'],
 'candidate_units':gg(d2,2),
 'reason':'各候选明确解析提供者按启用量取得收入；其共用人工说明同时引用3.9.1(a)(6A)购买价与(a)(7A)交易金额，但未将候选定位到“该价格适用于购买该服务”这一具体购买方规则。仅共享18–21行不足以确认对应，本次不计入。'
}]
PROGRESS='complete'
ABSENCE_NOTES={
 **{rid(d1,n):'候选中的遥测内容是爬坡率披露，未定位到以充足遥测作为报价接纳/调度资格的具体要求。'for n in(13,99)},
 rid(d1,48):'报价价格/数量约束不等于不符合报价要求时必须排除该报价的处理规则。',
 rid(d1,56):'未发现明确把不灵活曲线约束状态与定价排除相联系的正确候选。',
 rid(d1,67):'未发现40GWh/10MW小型配电发电申请站点专属DLF的具体规则。',
 rid(d1,98):'未发现无新有效报价时采用默认/替代/前次有效报价的具体规则。',
 rid(d2,20):PENDING[0]['reason'],
 rid(d2,21):'辅助服务收入记录未解析调节服务价格在适当情形适用于延迟服务购买这一跨产品分支。',
 **{rid(d2,n):'未发现调度算法运行失败时沿用上次相应价格的具体替代规则；错误输入后替换最近正确价格是另一条款。'for n in(23,31)},
 rid(d2,38):'干预反事实定价候选未解析AEMO须声明相应干预时段的具体动作。',
 rid(d2,41):'单一干预定价及通常例外未定位到多个同时干预时附带无定价服务的特定处理。',
 rid(d2,99):'金额阈值与补偿净额正负的记录未明确解析本参照的请求/利息/追收正幅值记账约定。',
 rid(d3,3):'结算剩余资格和总分配款候选未定位到3.13.5A报告的每单位SRD支付价与拍卖取得成本。',
 rid(d3,46):'行政价格限制候选未表达行政期PASA和调度等程序继续运行的具体要求。',
 rid(d3,67):'直接成本或索赔提交期限不同于AEMC直接成本审查45工作日最终决定期限。',
 rid(d3,68):'未发现机会成本方法征询/意见期/最终决定的35、20、35工作日程序期限。',
 rid(d3,69):'未发现AEMO保存信息至少六年的具体要求。',
 **{rid(d3,n):'信息提交、报价校验或行情/调度值的经济使用不等于本参照指定的AEMO发布/交付对象、字段与频率；未找到同一具体披露规则。'for n in(21,22,23,25,26,27,28,29,30,31,32,33,34,35,36,38,39,40,41,42,43,78)},
}
for n in (10,54,55,56,57,58,59,60,62,63,64,65,67,68,69,70,71,72,73,76,108):
 ABSENCE_NOTES[rid(d2,n)]='已检查NSCAS/SRAS/过渡服务合同收入、通用按约履行和市场辅助服务性能候选；未发现本参照特定采购、登记、谈判、数据或服务类别要求的对应，未按“同属辅助服务”归并。'
def export():
 models=['gpt','claude','gemini','grok','qwen','deepseek','kimi','seed']
 coverage={m:{r:set()for r in(1,2,3)}for m in models}
 for(ref,model),alts in M.items():
  for alt in alts:
   assert alt and all(U[u]['model']==model for u in alt),(ref,model,alt)
   rounds=set.intersection(*[{i['round']for i in S['units'][u]['instances']}for u in alt])
   for r in rounds:coverage[model][r].add(ref)
 audit=[]
 for ref in REF:
  covered={m:[r for r in(1,2,3)if ref in coverage[m][r]]for m in models}
  row={'reference':ref,'third_round_human_source_anchor':S['references'][ref]['check_reason'],'covered_rounds':covered}
  if not any(covered[m]for m in models if m!='gpt'):
   row['unmatched_review']=ABSENCE_NOTES.get(ref,'已逐条审阅同市场人工yes候选，未发现这一具体原文规则的可确认对应。')
  audit.append(row)
 old_pairs={(x['reference'],x['model'])for x in OLD['matches']}
 old_alts={(x['reference'],x['model'],tuple(a))for x in OLD['matches']for a in x['alternatives']}
 new_alts={(r,m,tuple(a))for(r,m),alts in M.items()for a in alts}
 result={'market':'ner','status':PROGRESS,'completed':PROGRESS=='complete','reviewed_documents':[],
  'reference_count':len(REF),
  'matches':[{'reference':r,'model':m,'alternatives':a,'reason':'；'.join(WHY[(r,m)]),
   'source_evidence':[{'units':alt,'source_rules':EVIDENCE[(r,m,tuple(alt))]}for alt in a]}for(r,m),a in sorted(M.items())],
  'pending':PENDING,'unresolved':[],
  'coverage_counts':{m:[len(coverage[m][r])for r in(1,2,3)]for m in models},
  'reference_audit':audit,
  'additional_mapping_counts':{
   'new_non_gpt_reference_model_pairs':sum(m!='gpt'and(r,m)not in old_pairs for r,m in M),
   'new_non_gpt_alternatives':sum(m!='gpt'and(r,m,a)not in old_alts for r,m,a in new_alts),
   'total_reference_model_pairs':len(M),'total_alternatives':len(new_alts)},
  'review_notes':['固定保留GPT第三轮全部287条人工yes参照，不进行语义去重。',
   '匹配同一具体原文规则的人工yes正确解析；不要求复现GPT复合记录的全部内容，一条输出可对应多条GPT参照。',
   'GPT复合记录明确包含的原文分支可单独对应；一般参数域、未在参照中表达的辅助条件和宽泛同章节关系不计。保留旧AND组合，只有独立确认为同一原文分支才另加OR。',
   '人工check_reason用于定位具体原文要求，与生成内容和原文联合复核；相同章节或宽泛行区间本身不生成对应。',
   '同一生成内容版本已有明确原文定位，其他轮次人工yes时沿用；空check_reason不再次否决既有人工真值。',
   '三个分册全部GPT参照和人工yes候选内容已在既有逐条审查基础上重查来源；source_evidence逐alternative保留源规则依据，reference_audit列出每条参照各模型可覆盖轮次。',
   'pending仅为购买方辅助服务价格规则的来源归属疑点，未计入已确认覆盖；未对应不改变既有人工yes标签。']}
 if PROGRESS=='complete':result['reviewed_documents']=['ner_part1','ner_part2','ner_part3']
 (B/'ner_source_review.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':export()
