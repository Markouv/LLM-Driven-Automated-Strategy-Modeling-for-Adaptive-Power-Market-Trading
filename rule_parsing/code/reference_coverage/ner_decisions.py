"""Explicit semantic review decisions. No similarity score creates a match."""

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
DATA=json.loads((BASE/'records.json').read_text())
matches=defaultdict(list)
reasons=defaultdict(list)
equivalences=[]
reviewed=[]
unresolved=[]
round_restrictions={}
gpt_self_round_exclusions=[]

def add(doc, refs, units, reason):
    if isinstance(refs,int): refs=[refs]
    if isinstance(units,str): units=[units]
    for ref in refs:
        reference=f'{doc}::R{ref:03d}'
        for unit in units:
            identifier=unit if '::' in unit else f'{doc}::{unit}'
            ud,uid=identifier.split('::')
            u=next(u for u in DATA[ud]['units'] if u['id']==uid)
            key=(reference,u['model'])
            if [identifier] not in matches[key]:matches[key].append([identifier])
            if reason not in reasons[key]:reasons[key].append(reason)

def bundle(doc,refs,units,reason):
    if isinstance(refs,int):refs=[refs]
    ids=[u if '::' in u else f'{doc}::{u}' for u in units]
    models={next(x for x in DATA[d]['units'] if x['id']==u)['model'] for d,u in (s.split('::') for s in ids)}
    assert len(models)==1
    model=models.pop()
    for ref in refs:
        key=(f'{doc}::R{ref:03d}',model)
        if ids not in matches[key]:matches[key].append(ids)
        if reason not in reasons[key]:reasons[key].append(reason)

def eq(doc,refs,reason):
    equivalences.append({'members':[f'{doc}::R{r:03d}' for r in refs],'reason':reason})

# ner_part1: complete generated records, with applicable parameter definitions.
d='ner_part1'
eq(d,[7,65,92],'同一配电连接点、同一交易时段的计量电量乘适用配电损耗因子，得到调整后总电量。')
eq(d,[13,99],'合格通信/遥测是能源与辅助服务报价进入调度的必要条件；零容量写法为同一排除条件的等价式。')
eq(d,[60,90],'逐时段按服务及合格资源范围满足全局和本地辅助服务需求。')
eq(d,[61,91],'同区域同价档按申报容量比例调度，保留不当成本和其他约束例外。')
add(d,1,['claude.O1.v3','claude.O1.v1','grok.O1.v3','qwen.O1.v3','qwen.O1.v2','deepseek.O1.v3','deepseek.O1.v2'],'发电收益为实际调度电量乘连接点价格；连接点价按适用区内及配电损耗因子折算。')
add(d,2,'claude.O6.v3','需求响应价值按每个成员连接点的实际损耗因子结算，并明确聚合报价因子1不用于成员结算。')
add(d,4,['claude.O2.v3','grok.O2.v3','seed.O2.v3'],'按区域、服务、时段的市场辅助服务价格与实际启用容量计算收益。')
add(d,[6,64,79],'grok.E7.v3','输电连接点及虚拟节点以区内损耗因子乘区域价；双因子按AEMO程序选取。')
add(d,64,'grok.O3.v3','生成内容明确输电连接点及虚拟输电节点价格乘数。')
add(d,[7,65,92],['claude.E43.v3','claude.I26.v3','grok.E9.v3'],'原始计量电量乘配电损耗因子得到调整总电量，范围和结算用途一致。')
add(d,8,['claude.O5.v3','deepseek.O4.optimization_objective..v3','deepseek.O4.v1'],'明确结算剩余仅向指定网络服务商/权利持有人分配或追收，按主体资格核算。')
add(d,14,['claude.E4.v3','grok.E3.v3','qwen.E3.v3','deepseek.E2.v3','kimi.E17.v3','seed.E1.v3'],'正自调度基点时所有减载档容量之和等于基点；非负档容量之和为正也蕴含至少一个正容量档。')
add(d,15,['claude.E2.v3','deepseek.E3.v3','kimi.E13.v3'],'计划机组增载报价闭区间为零至市场上限乘区内损耗因子。')
add(d,16,['claude.E3.v3','deepseek.E4.v3','kimi.E14.v3'],'计划机组减载报价严格负值，下界含损耗因子且闭合。')
bundle(d,17,['claude.E40.v3','claude.E41.v3'],'最多十个报价带与每时段逐档MW及上下爬坡率提交要求由两条记录共同表达。')
add(d,19,['grok.E1.v3','deepseek.E1.v3','kimi.E15.v3','seed.E4.v3'],'能源报价档顺序单调递增，通用资源索引覆盖相应发电资源。')
add(d,20,['qwen.E4.v3','seed.E5.v3'],'报价除适用损耗因子折至参考节点，并显式给出输电/配电因子与上下限。')
bundle(d,20,['claude.E6.v3','claude.O4.v3'],'能源报价参考节点折算和上下限，加上输电/配电连接点损耗因子组合定义。')
bundle(d,20,['deepseek.E5.v3','deepseek.I10.v3'],'报价除损耗因子及上下限，与连接点区内/配电复合损耗映射共同表达。')
add(d,21,['claude.E5.v3','grok.E4.v3','kimi.E16.v3','seed.E6.v3'],'能源每时段每个报价档数量为整MW。')
add(d,23,'claude.E25.v3','显式按网络服务每个潮流方向保持报价带单调。')
add(d,25,['claude.E29.v3','claude.O4.v3','deepseek.I10.v3'],'网络服务连接点价按区域价乘输电或配电适用损耗映射。')
add(d,26,'claude.E26.v3','网络服务双向报价受市场底价和上限闭区间约束。')
add(d,27,['claude.E5.v3','claude.E27.v3'],'生成文字明确网络服务每时段各报价带交付功率为整MW。')
bundle(d,30,['claude.E7.v3','claude.O4.v3'],'计划负荷报价除连接点适用因子折至参考节点，配电与输电损耗组合明确。')
bundle(d,30,['claude.E7.v1','claude.O4.v3'],'第一轮负荷记录保留RP=DOP/LF关系，结合另条连接点损耗组合定义。')
add(d,30,'qwen.E4.v3','通用计划资源报价的参考节点折算同时给出输电/配电接入损耗因子。')
bundle(d,30,['deepseek.E5.v3','deepseek.I10.v3'],'通用报价折算含计划负荷，另一条提供配电/区内损耗映射。')
add(d,31,['claude.E7.v3','claude.E7.v1'],'计划负荷连接点报价严格处于损耗调整后的底价与上限之间；两个端点不包含。')
bundle(d,32,['claude.E5.v3','claude.E11.v3'],'分别给出计划负荷逐档整数MW和各档容量和不超过负荷最大容量。')
bundle(d,33,['claude.E40.v3','claude.E41.v3'],'辅助服务最多十个报价带及逐时段逐档MW提交要求共同表达。')
add(d,34,['claude.E9.v3','seed.E4.v3'],'辅助服务启用价格按报价带单调排列。')
add(d,35,['claude.E10.v3','seed.E7.v3'],'辅助服务启用报价单位和零至市场上限的闭区间一致。')
add(d,36,'seed.E6.v3','辅助服务逐时段逐报价档容量为非负整MW。')
add(d,37,['kimi.I3.v3','qwen.E6.v3','deepseek.I9.v3'],'启用量受对应服务响应能力与技术可行能力上界约束。')
bundle(d,38,['claude.E40.v3','claude.E41.v3'],'需求响应最多十个报价带与逐时段申报容量和上下爬坡率。')
add(d,39,'qwen.E4.v3','同一通用报价映射明确需求响应聚合因子为1，其他接入用相应损耗因子。')
add(d,40,['claude.E8.v3','qwen.E4.v3'],'需求响应报价闭区间与适用损耗因子相乘一致。')
add(d,41,['claude.E12.v3','deepseek.E8.v3'],'需求响应各报价档容量总和不超过最大可响应量。')
bundle(d,42,['claude.E13.v3','claude.E14.v3'],'单体与聚合需求响应的申报可用容量上界分别给出，合并覆盖两种主体。')
add(d,46,['deepseek.E20.v3','seed.E8.v3'],'申报上下爬坡率受适用最小/最大值约束并保留物理和安全例外。')
bundle(d,46,['claude.E17.v3','claude.E18.v3'],'一般上下爬坡率区间加上物理/安全例外共同覆盖。')
add(d,47,'claude.E18.v3','文字明确低于最低爬坡要求时必须申报当时安全可达的最大值。')
add(d,49,'seed.E12.v3','能源与辅助服务原价格带价格固定，重报只能改变允许数量/技术字段。')
add(d,50,'seed.I7.v3','获知重大变化后尽快提交重报，未伪造统一固定时限。')
add(d,51,['grok.I4.v3','grok.I4.v1','deepseek.I7.v3','seed.E13.v3','seed.E13.v2'],'禁止虚假或误导报价/重报，有真实履约意图和合理依据。')
add(d,52,'seed.I5.v3','显式异常条件触发、向AEMO声明不灵活、指定固定水平及非半计划资源范围。')
add(d,53,['claude.E22.v3','seed.I5.v3'],'半计划机组不灵活时指定最大水平，实际调度同时受该上界及UIGF上界。')
add(d,54,['claude.E20.v3','grok.E12.v3','qwen.E7.v3','deepseek.E12.v3','kimi.I7.v3','seed.E11.v3'],'四段时长非负，前两段和不超过30分钟、四段和严格小于60分钟。')
add(d,57,['claude.E23.v3','claude.I18.v3','qwen.E8.v3','deepseek.E19.v3','kimi.E1.v3','seed.E10.v3'],'慢启动机组自行承诺是获得调度资格的必要条件。')
add(d,58,['claude.I15.v3','gemini.E5.v3','qwen.E5.v3','deepseek.E16.v3','kimi.E5.v3'],'区内和区际传输的实际网络限额作为调度限制。')
add(d,[60,90],['claude.I16.v3','gemini.E6.v3','deepseek.E14.v3','kimi.E11.v3'],'启用容量同时满足每个服务的全局和本地需求。')
add(d,[61,91],['claude.E39.v3','seed.E15.v3'],'同区域参考节点同价档按容量比例调用，明确不当成本和可行性例外。')
add(d,62,'seed.E14.v3','未在AEMO时间和精度容差内响应即不合规，并失去定价资格。')
add(d,66,'grok.E8.v3','集中调度中按损耗方程确定区际因子，并用于相邻区域价的名义损耗调整。')
add(d,69,['qwen.E1.v3','qwen.I3.v3','deepseek.E7.v3'],'每资源每时段实际调度量不超过相应有效申报可用容量。')
add(d,70,['claude.I9.v3','gemini.E4.v3','deepseek.E9.v3','kimi.E10.v3'],'能量受限机组每日实际调度电量累计受申报日能量预算约束。')
add(d,72,['claude.I9.v3','gemini.E4.v3','deepseek.E9.v3'],'通用日能量预算覆盖计划负荷逐日消费电量累计上界。')
add(d,73,'claude.I10.v3','需求响应逐日累计仅在有日响应能量限制时不超过相应可用量。')
bundle(d,75,['claude.I7.v3','claude.E4.v3'],'自调度基点加实际增载减实际减载得到调度量，减载档容量总和为基点，保证能减至零。')
add(d,76,'claude.E40.v3','所有适用能源和辅助服务报价最多十个价格带。')
add(d,80,['claude.E22.v3','claude.I2.v3','gemini.E3.v3','deepseek.E13.v3','kimi.E2.v3','seed.E9.v3','seed.I5.v3'],'半计划机组实际调度受无约束间歇发电预测上界约束。')
bundle(d,81,['claude.E21.v3','claude.E22.v3'],'普通资源不灵活固定水平与半计划机组不灵活最大水平共同覆盖。')
add(d,81,['deepseek.E11.v3','seed.I5.v3'],'分普通计划资源和半计划发电分别采用固定水平等式、最大水平不等式。')
add(d,82,['claude.I20.v3','grok.I9.v3','seed.O4.v3'],'不合规资源不得参与现货定价；该限制不等同禁止按指令调度。')
add(d,86,['claude.I19.v3','qwen.E7.v3','deepseek.E12.v3'],'从零启动后的调度轨迹须服从T1至T4申报不灵活曲线。')
add(d,89,['gemini.E5.v3','qwen.E5.v3','deepseek.E16.v3','kimi.E5.v3'],'调度解须满足适用的网络约束方程。')
add(d,93,['claude.O4.v3','claude.E29.v3','grok.O1.v3','qwen.O1.v3','qwen.O1.v2','deepseek.O1.v3','deepseek.O1.v2','deepseek.I10.v3'],'连接点价按相应接入类别的损耗因子映射乘区域参考价。')
add(d,94,['grok.E8.v3','kimi.E6.v3'],'相邻区域参考价间通过区际边际损耗因子作名义调整。')
add(d,95,'claude.E36.v3','区域份额为非负年度区域需求除以三个区域总需求，因此份额非负且和为1。')
add(d,97,['claude.I23.v3','seed.E12.v3'],'重报仅能变更允许的数量/技术维度，原报价带单价固定。')

d='ner_part2'
add(d,12,['grok.O1.v3','deepseek.O1.v3'],'每个交易时段的节点现货价由集中调度确定。')
add(d,13,['grok.O2.v3','deepseek.O2.v3'],'集中调度按节点、品种、时段确定辅助服务价格。')
add(d,14,['claude.E11.v3','grok.E5.v3','deepseek.E7.v3'],'受指令资源仍计入调度，但其相应报价被排除于现货定价。')
add(d,15,['claude.E12.v3','grok.E5.v3','deepseek.E7.v3','seed.E6.v3'],'固定约束的辅助服务仍参与调度，其服务报价不参与该服务定价。')
add(d,16,['claude.E13.v3','grok.E5.v3','seed.E6.v3'],'依指令提供辅助服务的相应报价不用于该服务定价。')
add(d,18,['claude.E14.v3','seed.I1.v3'],'辅助服务指令使能源出力偏离原调度时，能源报价不参与该时段价格形成。')
add(d,22,['claude.E5.v3','claude.O1.v3','gemini.O1.v3','grok.I4.v3','grok.O1.v3','qwen.O1.v3','deepseek.E8.v3','deepseek.O1.v3','kimi.I7.v3','kimi.O1.v3','seed.O1.v3'],'输电连接点本地价等于所属区域价乘适用区内损耗因子。')
add(d,24,'grok.O1.v3','生成的计算方法明确节点价为集中调度的边际供给价值。')
add(d,25,'claude.E20.v3','尚未定价、不能供应全部负荷且有效削负荷指令同时触发区域价取上限。')
add(d,26,['claude.E21.v3','grok.E8.v3','qwen.E5.v3','deepseek.E9.explicit_and_implicit_constraints..v3','kimi.E9.v3'],'干预时段按适用干预定价规则及其例外设置价格。')
add(d,27,['claude.E22.v3','grok.I5.v3','grok.O5.v3'],'行政定价期依相应规则限制现货价。')
add(d,28,['claude.E23.v3','grok.I5.v3','grok.O5.v3'],'市场暂停时按暂停定价条款确定区域价格。')
add(d,29,['claude.E18.v3','seed.E5.v3'],'为测试而被排除集中调度的资源，其能源报价不参与现货定价。')
add(d,32,['claude.E6.v3','claude.O2.v3','grok.E7.v3','grok.O2.v3','seed.O2.v3'],'每服务区域价为相应全局需求和本地需求边际价格之和。')
add(d,33,['claude.E7.v3','grok.E7.v3','grok.O2.v3','qwen.I2.v3','deepseek.E5.v3','kimi.E5.v3','seed.O2.v3'],'辅助服务未限制价格若为负，则重置至零。')
add(d,34,['claude.E8.v3','grok.E7.v3','grok.O2.v3','qwen.I2.v3','deepseek.E5.v3','kimi.E5.v3','seed.O2.v3'],'辅助服务未限制价格超过市场上限时重置至上限。')
add(d,35,'claude.E9.v3','全局或本地单项边际服务价超过上限也须逐项重置。')
add(d,36,['claude.E19.v3','seed.E6.v3'],'测试资源被排除集中调度时，相应辅助服务报价也不能定价。')
add(d,37,'claude.E24.v3','明显错误输入、公布30分钟内、先用最近正确能源和服务价替换，再重算受影响能源价，步骤齐全。')
add(d,39,['deepseek.E9.explicit_and_implicit_constraints..v3','kimi.E9.v3'],'干预采购可由算法定价服务的直接替代品时使用无干预反事实价格。')
bundle(d,39,['claude.E21.v3','claude.E42.v3'],'反事实干预定价与不适用该定价的服务/地点例外共同给出适用范围。')
add(d,40,['claude.E42.v3','qwen.E5.v3'],'明确3.9.3(b2)例外情况下继续常规定价。')
add(d,43,['claude.E1.v3','claude.I14.v3','gemini.E1.v3','grok.E1.v3','qwen.E3.v3','deepseek.E1.v3','deepseek.I6.v3','kimi.E1.v3','seed.E12.v3','seed.I1.v3'],'区域参考节点现货价不得超过市场上限。')
add(d,44,['claude.E1.v3','grok.E2.v3'],'未限制现货价超过上限时必须设为上限，不只是满足一个上界。')
add(d,45,['claude.E3.v3','grok.E2.v3','deepseek.E3.v3','kimi.E3.v3','deepseek.I6.v3'],'上限绑定时，向该节点输送能源的连通区域价不超过上限除以相应方向平均损耗因子。')
add(d,46,['claude.E2.v3','claude.I14.v3','gemini.E2.v3','grok.E1.v3','qwen.E3.v3','deepseek.E2.v3','deepseek.I6.v3','kimi.E2.v3','seed.E12.v3','seed.I1.v3'],'区域参考节点现货价不得低于市场底价。')
add(d,47,['claude.E2.v3','grok.E3.v3'],'未限制现货价低于底价时重置为底价。')
add(d,48,['claude.E4.v3','grok.E3.v3','deepseek.E4.v3','kimi.E4.v3','deepseek.I6.v3'],'底价绑定时，沿向外流动方向的其他节点价不低于底价乘适用平均损耗因子。')
add(d,49,'grok.E6.v3','因网络约束强制运行时按有效报价可用性服从调度，并排除相应报价定价。')
bundle(d,49,['claude.E15.v3','ner_part1::claude.I8.v3'],'网络约束强制运行的定价排除，与同一模型的资源实际调度可用容量上界共同覆盖。')
bundle(d,49,['deepseek.E10.v3','ner_part1::deepseek.E7.v3'],'强制运行按调度且不定价，与有效可用容量限制共同表达。')
bundle(d,49,['qwen.E4.v3','ner_part1::qwen.E1.v3','ner_part1::qwen.I1.v3'],'网络强制运行定价排除和实际调度非负/可用容量上界共同表达。')
bundle(d,50,['deepseek.E10.v3','ner_part1::deepseek.E7.v3'],'非市场服务强制运行遵守可用容量，惯量和系统强度仅最低出力以上部分是定价例外。')
add(d,51,'seed.I3.v3','持续维护符合AEMO要求的辅助服务监测设备。')
add(d,52,'seed.E13.v3','按要求提交频率响应报告，最晚20个工作日。')
add(d,53,'seed.E14.v3','须服从AEMO按标准试验程序要求的市场辅助服务能力验证。')
add(d,[61,66,77],'grok.I7.v3','显式规定NSCAS、SRAS和过渡服务提供者须遵守各自辅助服务协议条款。')
add(d,74,'claude.E40.v3','安全需要类过渡服务协议同时受3年期限和2029-12-01截止日限制。')
add(d,75,'claude.E41.v3','试验类过渡服务协议同时受10年期限和2039-12-01截止日限制。')
add(d,78,'claude.O4.v3','非零报价档的适用区域价差乘净增加用电量，各档截零；存在负QD则该负荷整个时段归零。')
add(d,79,['claude.E32.v3','grok.E9.v3','qwen.I3.v3','deepseek.E13.v3','kimi.O3.optimization_objective..v3','seed.E8.v3'],'单次事件每主体净补偿绝对额不足5000美元时无收付义务，等号不排除。')
add(d,80,['claude.E33.v3','qwen.I3.v3'],'单次事件调整索赔金额须严格大于5000美元。')
add(d,81,['claude.E34.v3','kimi.E13.v3'],'单项调整至少20000且包含该项的额外干预索赔至少100000才转独立专家。')
add(d,82,['grok.I3.v3','kimi.I8.v3','seed.I6.v3'],'禁止无合理原因故意或鲁莽造成、显著促成干预事件。')
add(d,83,['claude.O8.v3','grok.I3.v3'],'法院认定有关违规后返还已收干预补偿，并加规定的银行票据利息。')
add(d,84,'claude.E26.v3','计算年度上限非整百时取最近的100美元/MWh。')
add(d,85,'claude.E27.v3','计算新年度上限低于前期时沿用前期值。')
add(d,86,['claude.E28.v3','claude.E2.v3','deepseek.E2.v3','deepseek.I6.v3','kimi.E2.v3','seed.I1.v3'],'底价为-1000美元/MWh；DeepSeek E2由同轮参数栏明确该常数，其他列明记录直接写明。')
add(d,87,['claude.E36.v3','claude.I22.v3'],'逐区域财年预期缺供电量不得超过总需求0.002%。')
add(d,88,'claude.E37.v3','临时可靠性指标逐区域财年预期缺供电量不得超过总需求0.0006%。')
add(d,93,'seed.I1.v3','明确仅具有定价资格的能源/辅助服务报价才能进入价格计算。')
bundle(d,94,['claude.E1.v3','claude.E2.v3','claude.E7.v3','claude.E8.v3'],'分别明确能源上下限和辅助服务零下限/上限的精确重置值。')
bundle(d,94,['grok.E2.v3','grok.E3.v3','grok.E7.v3'],'能源超限/低限及辅助服务价格均按精确边界重置。')
add(d,95,['grok.E6.v3','kimi.E6.v3','ner_part1::qwen.E1.v3','ner_part1::deepseek.E7.v3','ner_part1::claude.I8.v3'],'可用容量上界适用于强制运行资源；相应记录明确按有效报价可用性调度。')
add(d,96,['claude.E17.v3','deepseek.E10.v3'],'惯量/系统强度强制运行时，只有最低出力以上部分可参与定价。')
add(d,97,['deepseek.E11.explicit_and_implicit_constraints..v3','deepseek.O6.v3','qwen.O3.v3','kimi.O3.optimization_objective..v3'],'估计/实际交易金额及直接成本均按同一干预时段或事件区间核算。')
add(d,98,['deepseek.O6.v3','kimi.O3.optimization_objective..v3'],'明确正补偿为AEMO支付给参与者，负补偿为参与者支付给AEMO。')
add(d,100,['claude.O4.v3','claude.E29.v3','deepseek.E12.v3'],'负荷任一适用报价档QD为负时，该负荷该时段补偿整体归零。')
bundle(d,102,['seed.O2.v3','seed.I2.v3'],'实际辅助服务供给必须满足服务技术规范，服务收益由该合格供给量计算。')
bundle(d,104,['claude.E40.v3','claude.E41.v3'],'两类过渡服务分别同时受期限长度及绝对截止日限制。')
add(d,106,['claude.I14.v3','grok.E1.v3','qwen.E3.v3','deepseek.I6.v3','seed.E12.v3','seed.I1.v3','ner_part1::claude.I11.v3','ner_part1::qwen.I5.v3','ner_part1::kimi.I5.v3'],'最终区域参考价在底价及上限的闭区间内。')
for model in ['claude','gemini','deepseek','kimi']:
    bundle(d,106,[f'{model}.E1.v3',f'{model}.E2.v3'],'同一模型的区域现货价上界和下界共同给出闭区间。')
add(d,107,['claude.I15.v3','grok.E7.v3','grok.O2.v3','qwen.I2.v3','deepseek.E5.v3','kimi.E5.v3','seed.E11.v3','seed.O2.v3','seed.I1.v3'],'最终市场辅助服务价格在零至市场上限闭区间。')
bundle(d,107,['gemini.E3.v3','gemini.E4.v3'],'辅助服务价格非负与不超过上限共同给出闭区间。')

# ner_part3: information duties, administered/suspension pricing and compensation.
d='ner_part3'
eq(d,[49,50],'两条均以黑系统、辖区紧急指令、无法依规则运作为仅有的合法暂停理由；后一条展开排除了仅有普通限价/干预的情形，未增加合法理由。')
add(d,2,['claude.O2.v3','grok.O1.v3','deepseek.O2.v3','seed.O2.v3','kimi.O2.v3','ner_part1::claude.O2.v3','ner_part1::grok.O2.v3','ner_part1::seed.O2.v3'],'逐时段、区域、服务的实际启用容量乘对应市场辅助服务价，表示服务收入。')
bundle(d,4,['kimi.O3.v3','kimi.I4.v3','kimi.O8.v3'],'基础补偿的三项基准成本减交易额截零、双重电量仅计需求响应及法定银行票据利息由三条联合完整覆盖。')
add(d,5,'kimi.O4.v3','附加补偿扣除基础补偿、交易额和其他补偿，含受指令参与者排除及AEMO/专家审批。')
bundle(d,5,['claude.O6.v3','claude.E19.v3'],'附加补偿正差额及专家审定渠道，与受指令参与者全期排除共同覆盖。')
add(d,6,'kimi.O8.v3','按平均银行票据利率，从原账单付款日至法定补偿付款日计息。')
add(d,[7,8],['claude.O8.v3','grok.O3.v3','deepseek.O7.v3','kimi.O6.v3','seed.O6.v3'],'生成式分别含燃料单价乘热耗乘MWh，以及VOC乘MWh，且用于运行或基准成本。')
add(d,[9,10,11],['claude.O9.v3','kimi.O7.v3'],'生成内容明确暂停价表期供应能源、辅助服务或需求响应所合理发生的增量维护、用工及其他直接成本。')
add(d,12,['claude.O10.v3','seed.O9.v3','deepseek.O10.v3'],'AEMO可按暂停补偿方法收取附加索赔办理管理费。')
add(d,13,'claude.O11.v3','AEMC可收回本案实际办理费用并要求全部或部分预付。')
add(d,14,'claude.O12.v3','各类信息/报告可按提供成本收费并说明相应条款及豁免。')
add(d,15,'grok.E6.v3','已提交信息变更按时间表通知，并由AEMO发布。')
bundle(d,16,['claude.E29.v3','claude.E30.v3'],'两类保密/损害例外的逻辑及一般可获得信息不得援例外拒交，共同覆盖完整条件。')
add(d,17,'claude.E30.v3','明确一般可获得的信息不能援引保密/损害例外拒绝提交。')
add(d,[19,20],['claude.E22.v3','grok.E8.v3','grok.E6.v3'],'报价校验数据计划变更至少提前六周、非计划变更不无故拖延。')
add(d,18,'gpt.E4.v1','旧版生成文字与最终参照同样列全各类聚合资源的个体最大出力/用电及聚合个数，虽旧公式仅显示前两项，文字已完整。')
add(d,[19,20],'gpt.E5.v1','第一轮旧条目文字同时给出计划六周与非计划无延迟，等价覆盖拆分后的两条参照。')
add(d,24,'gpt.E10.v1','第一轮文字明确每年四月一日前及发生变化时公布区内损耗因子。')
add(d,44,['claude.O3.v3','claude.I4.v3','kimi.O1.v3','kimi.E1.v3'],'行政上下限正负600在生成条目或同轮参数中直接给出。')
bundle(d,44,['seed.E1.v3','seed.E2.v3'],'上下界分别引用同轮参数，参数明确APC为600、AFP为-600。')
add(d,45,['claude.E10.v3','kimi.E15.v3'],'累计价格阈值按规定RSI计算，整百取整且不低于上财年。')
bundle(d,47,['claude.E1.v3','claude.E2.v3'],'能源触发行政期的上限和地板精确重置，结合参数及生成文本为正负600。')
add(d,47,['claude.O3.v3','claude.I4.v3','kimi.O1.v3','kimi.E1.v3'],'能源行政价格把未限价的价格上下截断在对应行政界限，中间保留。')
bundle(d,47,['seed.E1.v3','seed.E2.v3'],'文字分别要求超过行政上限置为上限、低于地板置为地板；参数给出600及-600。')
for model,high,low in [('claude','E4','E5'),('grok','E3','E4'),('deepseek','E4','E5'),('kimi','E16','E17'),('seed','E4','E5')]:
    bundle(d,48,[f'{model}.{high}.v3',f'{model}.{low}.v3'],'上限按向限价节点流入方向除以平均损耗因子，地板按向外流向乘因子，两部分共同覆盖。')
add(d,[49,50],'claude.E26.v3','只允许黑系统、正式紧急声明后辖区指令或不能按规则运作三类法定理由，并要求AEMO声明。')
add(d,53,['grok.E5.v3','seed.E8.v3'],'暂停且常规集中调度/价格确定不可行时，能源及辅助服务采用当前暂停价表。')
bundle(d,54,['claude.E27.v3','claude.I29.v3'],'暂停价表仍服从适用行政上下限/损耗调整，同时排除指定重定价和错误输入复核。')
add(d,56,['claude.E11.v3','deepseek.E15.v3','seed.E9.v3'],'向暂停价表节点净送电的相邻参考价不高于该节点价除以方向平均损耗因子。')
add(d,57,['claude.O5.v3','claude.E12.v3','deepseek.O5.v3','deepseek.E9.v3','kimi.O3.v3'],'同申领人同暂停期的SOG、MWE、MWDR分别乘基准后相加，扣除RD并取非负。')
bundle(d,57,['kimi.E5.v3','kimi.E6.v3'],'认定成本的三类量乘对应基准与基础补偿max(0,CO-RD)联合表达。')
add(d,58,['claude.E12.v3','kimi.I4.v3'],'明确重叠能量归入MWDR且排除SOG，超出仅禁止双计的弱约束。')
add(d,59,['claude.O5.v3','claude.E13.v3','deepseek.E10.v3','kimi.E7.v3'],'发电基准等于同区同类容量加权平均基准成本乘1.15。')
add(d,[60,73],'claude.E13.v3','生成文字给出BC=FC*E+VOC，缺FC/E各取1、缺VOC取0。')
bundle(d,60,['kimi.E8.v3','kimi.I10.v3'],'基准成本算式和按字段区分的ISP缺值默认规则合并完整表达。')
add(d,61,['claude.O5.v3','claude.E14.v3','deepseek.E12.v3','kimi.E9.v3'],'辅助服务基准等于同类同区BCav乘0.15再除每小时时段数。')
add(d,62,'claude.E15.v3','需求响应基准用同区域AEMO按方法选取类别的BCav乘1.15。')
add(d,63,['claude.O6.v3','claude.E18.v3','kimi.I5.v3','seed.E12.v3'],'自收到3.14.5A(g)通知日起15个工作日内申报。')
add(d,64,'claude.E19.v3','任一时段受指令时全期不能按3.14.5B申索，可走3.15.7B(a)。')
add(d,66,['claude.O7.v3','deepseek.E14.v3','kimi.E11.v3','seed.E11.v3'],'补偿资格要求同期总成本严格超过现货总收入，不追加收入必须正值的条件。')
add(d,72,'claude.O7.v3','限定行政限价事件和全部列明的合格参与者类别。')
add(d,73,'kimi.I10.v3','缺等价ISP输入时FC/E各默认1、VOC默认0。')
bundle(d,75,['seed.I5.v3','seed.E1.v3','seed.E2.v3','seed.E3.v3','seed.E8.v3'],'正常、行政、暂停且不可行的状态分别使用常规、上下限重置及暂停价表，能源与服务共同覆盖。')
bundle(d,76,['seed.O1.v3','seed.O2.v3'],'能源及辅助服务收益均明确采用实际行政调整价或暂停且常规定价不可行时的价表。')
bundle(d,76,['claude.O3.v3','claude.O4.v3','claude.O2.v3','claude.I10.v3'],'能源收益使用行政截断或暂停价表，服务启用收入结合行政服务价格限制。')
add(d,77,['claude.E19.v3','kimi.E12.v3','kimi.O4.v3'],'期间任一时段受指令即排除整个期间附加补偿。')

# Cross-document and multi-record reconciliation after reading all NER outputs.
d='ner_part1'
for model in ['claude','gemini','grok','qwen','deepseek','kimi','seed']:
    add(d,4,f'ner_part2::{model}.O2.v3','同一NER市场另一分册明确逐服务、区域、时段的实际启用量乘相应出清价。')
add(d,[15,16],'qwen.E4.v3','参考节点报价闭区间经正的适用损耗因子折回连接点，加上增载非负/减载严格负的生成条件。')
bundle(d,18,['claude.E40.v3','claude.E41.v3'],'最多十个档及逐时段MW/上下爬坡的通用报价要求，结合各轮参数中双向机组发电/用电分别的数量和四个方向爬坡定义。')
add(d,29,['deepseek.E1.v3','kimi.E15.v3'],'适用于计划资源的通用调度报价单调性，包括计划负荷。')
add(d,35,'ner_part2::claude.I13.v3','另一分册明确市场辅助服务报价位于零至市场上限，使用同类服务报价变量。')
add(d,36,'claude.E41.v3','第三轮参数将E41所要求的辅助服务逐带MW明确为整数；前两轮相应参数只为非负连续量。')
round_restrictions[(d+'::R036','claude')]=[3]
add(d,37,['ner_part2::gemini.I2.v3','ner_part2::qwen.E2.v3','ner_part2::deepseek.I2.v3','ner_part2::seed.I2.v3','ner_part2::seed.E3.v3','ner_part3::kimi.I3.v3'],'同一市场输出以对应服务经认证/技术规格确定的响应能力为限，或直接要求满足相应服务性能规范。')
add(d,58,['grok.E10.v3','ner_part2::claude.I17.v3','ner_part2::deepseek.I5.v3'],'实际调度须满足区内/区际网络及传输能力限制。')
add(d,[60,90],'ner_part2::deepseek.I3.v3','另一分册生成文字明确各服务全局与本地需求。')
add(d,73,['gemini.E4.v3','deepseek.E9.v3'],'通用规则对所有具有有效日能量限制的计划资源适用，因而包括按日限额申报的需求响应。')
add(d,78,'qwen.E4.v3','完整给出配电因子乘区内因子的报价折算，并列明聚合需求响应的指定因子1例外。')
add(d,83,'seed.O4.v3','不合规辅助服务单元必须遵守AEMO补救指令或固定约束，文字给出这一调度义务。')
add(d,89,['grok.E10.v3','ner_part2::claude.I17.v3','ner_part2::deepseek.I5.v3'],'生成的通用调度可行性要求包含全部适用网络方程。')
add(d,96,['deepseek.E16.v3','qwen.E5.v3'],'较一般的真命题要求遵守AEMO所表示/确定的全部实际网络约束，因此覆盖负结算剩余干预时被激活的网络约束。')
add(d,25,'ner_part2::grok.I4.v3','通用连接点价格映射含输电和配电因子组合，网络服务连接点属于该范围。')

d='ner_part2'
add(d,8,['gemini.O4.v3','grok.O3.v3','qwen.O3.v3','deepseek.E11.explicit_and_implicit_constraints..v3','kimi.O3.optimization_objective..v3'],'显式包括干预所新增或避免的燃料、增量维护、增量人员费用并按相应主体和时段核算。')
add(d,22,['ner_part1::claude.O4.v3','ner_part1::claude.E30.v3','ner_part1::grok.E7.v3','ner_part1::grok.O1.v3','ner_part1::qwen.O1.v3','ner_part1::qwen.O1.v2','ner_part1::deepseek.O1.v3','ner_part1::deepseek.O1.v2','ner_part1::deepseek.I10.v3','ner_part1::kimi.E7.v3','ner_part1::kimi.I8.v3'],'跨分册连接点映射至少完整覆盖输电连接点的区内损耗乘数。')
add(d,27,['ner_part3::claude.O3.v3','ner_part3::grok.E1.v3','ner_part3::deepseek.E1.v3','ner_part3::kimi.O1.v3','ner_part3::seed.E1.v3'],'行政定价期按相应行政上限/地板条款限制价格。')
add(d,28,['ner_part3::grok.E5.v3','ner_part3::seed.E8.v3'],'暂停市场按规则3.14.5在常规定价不可行时使用暂停价表。')
add(d,43,['ner_part1::claude.I11.v3','ner_part1::qwen.I5.v3','ner_part1::kimi.I5.v3'],'跨分册区域参考价闭区间规则蕴含其市场上限。')
add(d,46,['ner_part1::claude.I11.v3','ner_part1::qwen.I5.v3','ner_part1::kimi.I5.v3'],'跨分册区域参考价闭区间规则蕴含其市场底价。')
add(d,51,'seed.O7.v3','成本项生成文字同时明确安装维护所要求的辅助服务监测设备。')

d='ner_part3'
for model in ['claude','gemini','grok','qwen','deepseek','kimi','seed']:
    add(d,2,f'ner_part2::{model}.O2.v3','同一NER市场另一分册完整给出市场辅助服务实际启用量与对应出清价的收入关系。')
add(d,47,'grok.E1.v3','行政期两侧越界的精确重置规则；参数指向同一法规定义的行政上下界，数值常数在独立R044评价。')
bundle(d,47,['deepseek.E1.v3','deepseek.E2.v3'],'行政期上下界精确重置分别给出，引用同一法规定义的APC/AFP，不要求重复独立常数条。')
bundle(d,70,['claude.I6.v3','claude.I7.v3','claude.I14.v3','claude.I15.v3','claude.I16.v3','claude.O7.v3','claude.O9.v3','claude.O10.v3','claude.O11.v3','claude.O12.v3'],'基础/附加/限价补偿、三类基准及成本和收费记录共同覆盖；同轮参数明示直接成本、机会成本与各费用非负，基础差额先计算再截零。')

# Conservative exclusions: timing/actor conditions cannot be supplied by check_reason.
for key in [('ner_part2::R052','seed'),('ner_part2::R053','seed'),('ner_part3::R015','grok'),('ner_part3::R062','claude')]:
    matches.pop(key,None);reasons.pop(key,None)

# Restrict case-specific outputs that do not cover the reference's complete scope.
for key,alternative in [
    (('ner_part1::R008','deepseek'),['ner_part1::deepseek.O4.v1']),
    (('ner_part2::R026','kimi'),['ner_part2::kimi.E9.v3']),
    (('ner_part2::R028','seed'),['ner_part3::seed.E8.v3']),
    (('ner_part3::R002','kimi'),['ner_part3::kimi.O2.v3']),
    (('ner_part1::R031','claude'),['ner_part1::claude.E7.v1'])
]:
    if alternative in matches.get(key,[]):matches[key].remove(alternative)
    if key in matches and not matches[key]:matches.pop(key);reasons.pop(key,None)

key=('ner_part3::R076','claude')
matches[key]=[[
    'ner_part3::claude.O3.v3','ner_part3::claude.O4.v3',
    'ner_part3::claude.O2.v3','ner_part3::claude.I10.v3',
    'ner_part3::claude.I29.v3','ner_part3::claude.E27.v3'
]]
reasons[key]=['能源收益分别采用行政价/暂停价表；实际辅助服务收入式结合行政服务界限、暂停服务价表及其行政调整，联合确定收益所用的实际适用价。']

unresolved.append({
    'reference':'ner_part1::R031','model':'claude','rounds':[1],
    'candidate_units':['ner_part1::claude.E7.v1'],
    'reason':'第一轮文字把严格损耗调整上下界施加给RP，但公式施加给Pbid（同轮参数定义为连接点报价DOP）；RP=DOP/LF关系另行清楚，因此报价折算参照R030可匹配，严格端点参照R031存在真实文字/公式冲突，未计确认覆盖。'
})

reviewed.extend(['ner_part1','ner_part2','ner_part3'])

def export():
    result={'market':'ner','reviewed_documents':reviewed,
            'reference_equivalence_groups':equivalences,
            'matches':[{'reference':r,'model':m,'alternatives':a,'reason':'；'.join(reasons[(r,m)]),
                        **({'valid_rounds':round_restrictions[(r,m)]} if (r,m) in round_restrictions else {})}
                       for (r,m),a in sorted(matches.items())],
            'unresolved':unresolved,
            'gpt_self_round_exclusions':gpt_self_round_exclusions,
            'review_notes':['比较生成 description、calculation_method 和数学表达式；人工 check_reason 仅作辅助，不将其补充事实视作已生成内容。',
                            '参考项为GPT第三轮人工yes记录；部分重合、子类/全体和额外条件均不自动合并。',
                            '同一模型同一轮中可由多条人工yes输出合并表达一条复合参考项；不同模型或不同轮不能拼接。',
                            '已阅读全部287条GPT参照及三个NER分册所有非GPT正确输出版本：part1 121组、part2 84组、part3 103组。不存在因未读候选而暂缓的条目；一项文字/公式真实冲突单列unresolved。未确认对应表示未找到完整语义覆盖，不能解释为该模型在原文中没有任何相关内容。',
                            '检查了全部模型跨轮生成参数定义的变化；忽略人工评语/自动标签增量。同名法规定义参数的条件/动作规则不要求重复独立数值条，但显式数值、变量含义、适用主体冲突不被同名掩盖。',
                            '例如仅单体WDR基线不合规归零不足以覆盖任一聚合成员不合规整组归零；仅禁止双计不等于要求重叠电量专归MWDR；仅20工作日上限未同时表达promptly。',
                            '第三轮Claude辅助服务报价整MW定义在参数中，相关覆盖限定第三轮；GPT第一轮三条改写记录已逐条对最终参照确认，其中计划/非计划通知合并旧条分别覆盖两条新参照。',
                            '本文件是基于用户既有人工真值标签的助手语义对应复核，不能表述为另行进行的独立人工双盲标注。']}
    (BASE/'ner_review.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__':export()
