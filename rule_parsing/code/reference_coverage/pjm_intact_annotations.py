"""PJM intact-record source-scope review. Existing atom signatures are candidates only.
Original human yes labels and original generated records remain unchanged.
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
P=_workspace.WorkspacePath(_workspace.resolve_path('code/rule_parsing/results/coverage/current'))
S=json.loads((P/'source_instances.json').read_text())['units']
U=json.loads((P/'pjm_union_review.json').read_text())
R3={u for u,x in S.items() if x['market']=='pjm' and any(i['round']==3 for i in x['instances'])}
ATOM={a['id']:a for a in U['atoms']}
US=defaultdict(set)
for a in U['atoms']:
 for e in a['evidence']:
  if e['unit'] in R3 and 3 in e['rounds']:US[e['unit']].add(a['id'])
by=defaultdict(list)
for u in sorted(R3):by[tuple(sorted(US[u]))].append(u)
C={f'C{i:04d}':{'signature':list(k),'units':v} for i,(k,v) in enumerate(sorted(by.items()),1)}
GROUP={k:{'summary':'；'.join(ATOM[a]['statement'] for a in x['signature']), 'units':list(x['units']), 'reason':'候选来源集合，待整条核对。'} for k,x in C.items()}
REVIEWED=set(); NOTES=[]

def ack(ids,reason='已核对候选组全部生成正文、计算说明和公式；所表达的是同一组具体原文规定。'):
 for k in ids.split():
  assert k in C,k
  REVIEWED.add(k)
  if k in GROUP:GROUP[k]['reason']=reason

def split(base,label,units,summary,reason):
 if isinstance(units,str):units=units.split()
 assert base in GROUP,base
 assert set(units)<=set(GROUP[base]['units']),(base,set(units)-set(GROUP[base]['units']))
 GROUP[base]['units']=[u for u in GROUP[base]['units'] if u not in units]
 key=base+'_'+label
 assert key not in GROUP,key
 GROUP[key]={'summary':summary,'units':units,'reason':reason}
 NOTES.append({'action':'split','candidate':base,'new':key,'units':units,'reason':reason})
 if not GROUP[base]['units']:del GROUP[base]

def revise(key,summary,reason=None):
 GROUP[key]['summary']=summary
 if reason:GROUP[key]['reason']=reason

def merge(keys,summary,reason):
 if isinstance(keys,str):keys=keys.split()
 first=keys[0];us=[]
 for k in keys:
  us.extend(GROUP.pop(k)['units'])
 GROUP[first]={'summary':summary,'units':sorted(us),'reason':reason}
 NOTES.append({'action':'merge','groups':keys,'reason':reason})

def finish(status='in_progress'):
 ordered=sorted(GROUP.items(),key=lambda p:min(p[1]['units']))
 out=[]
 for i,(k,g) in enumerate(ordered,1):
  out.append({'id':f'pjm:record_{i:04d}','summary':g['summary'],'units':sorted(g['units']),'reason':g['reason'],'candidate_group':k})
 allus=[u for g in out for u in g['units']]
 assert len(allus)==len(set(allus)) and set(allus)==R3
 pending=[{'candidate_group':k,'units':x['units'],'reason':'整条来源范围待核对。'} for k,x in C.items() if k not in REVIEWED]
 if status=='complete':assert not pending
 data={'market':'pjm','status':status,'reference_round':3,'groups':out,'review_notes':[
 '每条第三轮原始人工yes输出只归一整条组；未将一条输出拆成多行。',
 '原子集合仅用于候选检索；以下明列整条正文/计算说明/公式核对形成的拆并修订。',
 '同一组具体原文规定的不同写法可合并；A、B与A+B保留各自整条范围。',
 '同一主要公式的符号、参数展开、必要例外与附带数量域不另造组；独立产品、方向、义务、机制或约束对象保留差异。',
 '本文件是基于既有人工正确性标签的整条来源范围审查，不声称新增了人工正确性或语义标注。',
 '不以任何目标比例调整聚类；不改变原始check_label。',
 *NOTES], 'pending':pending}
 (P/'pjm_intact_review.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
 print('PJM intact',status,'groups',len(out),'units',len(allus),'candidate reviewed',len(REVIEWED),'pending',len(pending))

# Whole-record review, batch 1 (candidate retrieval is not equivalence).
ack('C0001 C0002 C0003 C0004 C0005 C0006 C0007 C0008 C0009 C0010 C0011 C0012 C0013 C0014 C0015 C0016 C0017 C0018 C0019 C0021 C0022 C0023 C0024 C0025 C0026 C0027 C0028 C0029 C0030 C0031')
split('C0004','financial_rt',['pjm_m11_clean_part1::deepseek.I5.explicit_and_implicit_constraints..v3'],'实时调度可偏离日前金融承诺；并按 ATM 两段爬坡确定可达出力。','除 ATM 方法外，正文另明确实时物理调度与日前金融计划的独立关系。')
merge('C0004 C0005 C0006','以状态估计、前次指令与申报爬坡率确定 ATM 及实时可达出力。','同一 ATM 调度规定；裁剪、缺少前次指令的回退与两段计算是该方法的具体说明，不另造独立义务。')
split('C0013','exclusion',['pjm_m11_clean_part1::gpt.I20.v3'],'市场报价同时超过 1000 美元及适用最低成本报价时不得领取 BOR。','该记录只表达 BOR 排除条件，不是一般 BOR 收益或分配条款。')
merge('C0015 C0013_exclusion','市场报价同时超过 1000 美元及适用最低成本报价时不得领取 BOR。','原文同一明确排除规定，隐式/显式标签不改变整条来源。')
merge('C0011 C0013','PJM 指令运行的 BOR 信用及其按偏差或负荷加出口分配。','同一 BOR 信用与 BORCA 分配机制；四个五分钟判断属于该分配方法的细化。')
split('C0018','status',['pjm_m15_clean_part2::kimi.I2.v3'],'机组开机状态为二元变量。','仅开机状态域，与同时约束启动/停机变量的组合范围不同。')
split('C0018','status_start',['pjm_m15_clean_part2::grok.I3.v3'],'机组开机与启动变量为二元变量。','同时约束开机与启动，未包含独立停机变量域。')
revise('C0018','机组开机、启动、停机变量均为二元变量。')
split('C0021','times',['pjm_m15_clean_part2::deepseek.E2.v3','pjm_m15_clean_part2::seed.I3.v3'],'机组启动、停机须满足最小连续开机和停机时间。','两条都是最小开/停时间；没有另列相邻时段状态差恒等式。')
revise('C0021','相邻状态差与启停决定一致，同时满足最小开机和停机时间。')
split('C0023','merit_and_settlement',['pjm_m11_clean_part2::claude.O15.v3'],'同步调相耗能成本按 LMP 计值，并按备用能力归一用于择优排序。','该整条同时明示运行能耗结算与 ASO 单位能力成本；E68 只有后者。')
revise('C0023','同步调相的 ASO 能耗择优分量等于预测 LMP 乘耗能再除同步备用能力。')

# Batch 2.
ack('C0032 C0033 C0034 C0035 C0036 C0037 C0038 C0039 C0040 C0041 C0042 C0043 C0044 C0045 C0046 C0047 C0048 C0049 C0050 C0051 C0052 C0053 C0054 C0057 C0059 C0060 C0061 C0062 C0065 C0067 C0069')
merge('C0035 C0036 C0037','按合规历史费用及相同服务量计算主/次维护和运行附加费，并使用适用格式与 Handy-Whitman 升值。','同一组三类 VOM 计算规定；历史长度、计量单位和默认值说明详略不改变对应规则范围。')
split('C0038','with_adders',['pjm_m15_clean_part1::seed.O1.v3'],'启动、空载、增量能源的成本报价和对应10%加成及能源加成限额。','正文另包含各分项的可选加成规定，与仅汇总三个基础生产成本不同。')
merge('C0042 C0044','增量能源成本组成（含税抵和机会成本）及斜坡/阶梯热耗计算方法。','GPT 正文与公式已写税抵及机会成本；旧原子标签漏标导致假性未合并。')
split('C0048','adjustment',['pjm_m15_clean_part2::claude.O5.v3','pjm_m15_clean_part2::deepseek.O9.v3','pjm_m15_clean_part2::grok.O4.v3','pjm_m15_clean_part2::seed.O7.v3'],'热机空载费计算、风光储空载费为零，以及为增量报价单调性调整空载费。','额外明示通过调整空载费维持增量曲线单调的机制，不能与仅基础空载公式及资源例外合并。')
split('C0049','opportunity_cap',['pjm_m15_clean_part2::gpt.I6.v3','pjm_m15_clean_part2::qwen.E7.v3','pjm_m15_clean_part2::seed.E8.v3'],'报价采用的机会成本附加费不得超过批准方法计算的额度。','仅针对机会成本分项，与整份成本报价上界不是相同约束对象；非负说明属于本额度的定义域。')
revise('C0049','实际提交成本报价可低于、但不得超过计算的成本报价。')
merge('C0051 C0052 C0053','按燃料、维护、排放和站用电等构成计算启动费用，适用机组温度和启动过程范围。','同一启动成本定义及计算；热温冷类别与浸泡过程是适用边界细化。站用电单价的独立均价算法未在本组合并。')

# Batches 3 and 4: independent provisions, not parameter expansions.
ack('C0070 C0071 C0073 C0074 C0075 C0076 C0077 C0078 C0079 C0080 C0081 C0082 C0083 C0084 C0085 C0086 C0087 C0088 C0089 C0090 C0091 C0092 C0093 C0094 C0095 C0096 C0097 C0098 C0099 C0100 C0101 C0102 C0103 C0104 C0105 C0106 C0111 C0115 C0116 C0117 C0119 C0120 C0123 C0124 C0125 C0127 C0129 C0130 C0131 C0132 C0133 C0134 C0135 C0136 C0137 C0138 C0140 C0141 C0142 C0149 C0152 C0153 C0154 C0155 C0156 C0157 C0158 C0159 C0160 C0161 C0162 C0163 C0164 C0165 C0166 C0167 C0168 C0169 C0170')
split('C0074','general_mapping',['pjm_m11_clean_part1::gpt.I19.v3'],'日前/实时结算按适用节点、接口及替代节点映射取价。','该记录含普通节点和接口结算规则；另条只定义失电母线按最小阻抗寻找替代节点。')
revise('C0074','失电母线按最小阻抗路径使用相邻有电母线 LMP。')
split('C0076','shutdown_zero',['pjm_m15_clean_part1::seed.O6.v3'],'需求响应同步备用服务成本及停机费用为零。','人工来源为同一 DR 同步备用成本上限，但生成正文另明示停机费用零值，故归入两项组合。')
split('C0080','generator',['pjm_m15_clean_part1::claude.O9.v3'],'需求响应同步备用预期罚额成本上限，并说明发电机按有凭据实际费用补偿。','另明确发电机成本凭证补偿，与只有 DR 预期罚额上限的整条范围不同。')
merge('C0076 C0079 C0080','需求响应同步备用成本不得超过预期不履约罚额。','同一 DR 成本上限；预期罚额及其参数展开属于该上限计算详略。')
merge('C0077 C0078 C0076_shutdown_zero','需求响应同步备用成本上限为预期不履约罚额，且停机费用为零。','同一成本上限与停机费用零值组合；预期值算法的展开详略不另分组。')
split('C0093','deadline',['pjm_m15_clean_part1::claude.E44.v3'],'排放率到期前30天提交更新，到期未批准时排放加成为零。','30天申报期限是额外独立义务，不能与仅说明有效批准条件或到期零值的记录合并。')
merge('C0094 C0096','按有效批准排放率和许可价格计算排放加成，并使用对应燃料/燃料混合的排放率。','相同排放加成公式、有效批准与燃料专属性；批准到期的零值是同一有效性条件说明。')
split('C0106','order',['pjm_m15_clean_part1::claude.I12.v3'],'经济最小出力不得大于经济最大出力。','只约束两限值次序，未另约束下限非负。')
split('C0106','nonnegative',['pjm_m15_clean_part1::claude.I13.v3'],'经济最小出力非负。','只有下限非负，与限值排序及其组合不同。')
split('C0133','energy_cap',['pjm_m11_clean_part1::gpt.E21.v3','pjm_m11_clean_part1::kimi.E10.v3','pjm_m11_clean_part1::seed.E15.v3'],'用于实时 LMP 的边际能源报价不得超过2000美元/MWh。','仅能源定价上限；未表达快速启动复合报价组成/摊销调整。')
split('C0133','composite',['pjm_m11_clean_part1::qwen.E6.v3'],'快速启动复合能源报价包含摊销启动及空载费用，且受2000美元/MWh定价上限约束。','快速启动复合报价组成与上限的组合，未另列普通能源报价上限。')
revise('C0133','能源 LMP 报价上限及快速启动复合报价摊销调整后的2000美元上限。')
split('C0136','hierarchy',['pjm_m11_clean_part2::grok.I10.v3'],'能源备用联合优化，并遵守备用产品和子区域替代层级。','独立包含产品服务替代及子区对RTO替代，不能只当一般联合优化目标的措辞详略。')
split('C0138','endpoints',['pjm_m15_clean_part2::claude.I26.v3'],'增量成本报价分段覆盖经济最小至经济最大出力。','首末点覆盖范围与每一分段数量非负且不超宽度为不同约束。')
split('C0156','inputs',['pjm_m15_clean_part1::gpt.I20.v3'],'需求响应同步备用报价、预期罚额及全部罚额计算输入均非负。','另约束多个独立输入统计量域，不仅最终预期罚额非负。')

# Batch 5.
ack('C0171 C0172 C0173 C0174 C0175 C0176 C0177 C0178 C0179 C0180 C0181 C0182 C0183 C0184 C0185 C0186 C0187 C0188 C0189 C0190 C0191 C0192 C0193 C0194 C0195 C0196 C0197 C0198 C0199 C0200 C0201 C0202 C0203 C0204 C0205 C0206 C0207 C0208 C0209 C0210')
merge('C0176 C0177','快速启动复合能源报价由增量报价、摊销启动费与摊销空载费构成。','同一复合报价定义；摊销分母、适用时间和条件展开均为该定义的计算详略。')
merge('C0179 C0181','发电与需求响应快速启动资格所需的通知/启动及最小运行/停机时间。','GPT 正文只表达两类时间条件，旧候选额外带入四类排除标签；没有独立生成这些排除条款。')
split('C0187','reg_recovery',['pjm_m11_clean_part1::gpt.O12.v3'],'空载费用按在线计取、用于快速启动复合报价摊销，并可由为调频开机的资源回收。','另包含为调频开机的费用回收机制。')
split('C0189','reg_recovery',['pjm_m11_clean_part1::gpt.O11.v3'],'启动事件成本、快速启动报价摊销及为调频开机的启动费回收。','另包含为调频开机的费用回收机制。')
split('C0200','fuel_only',['pjm_m15_clean_part1::qwen.I6.v3'],'燃料成本非负要求对固废、生物质、填埋气负成本燃料例外。','只约束燃料单项域，未包含税抵或其他成本变量域。')
split('C0200','incremental',['pjm_m15_clean_part1::qwen.I4.v3'],'增量能源成本可因负燃料成本或税抵为负，报价不强制为负。','对象为增量能源成本并含税抵机制，区别于只说明燃料成本域。')
revise('C0200','启动、空载和增量成本域容许负燃料/税抵影响，同时加成非负。')
merge('C0207 C0209','临时成本报价按指定商品指数价格和热耗计算。','使用指数价格及在参与/不参与日内更新时选用收盘指数是同一临时成本计算的参数说明。')
merge('C0106 C0106_order','经济最小出力不得超过经济最大出力。','一般非负域作为该上限的附带说明不另造复合组；纯下限非负记录仍单列。')

# Batch 6.
ack('C0211 C0212 C0213 C0214 C0215 C0216 C0217 C0218 C0219 C0220 C0221 C0222 C0223 C0224 C0225 C0226 C0227 C0228 C0229 C0230 C0231 C0232 C0233 C0234 C0468 C0469 C0470 C0471 C0472 C0473 C0474 C0475 C0476 C0477 C0478 C0479 C0480 C0481 C0482 C0483')
split('C0211','startup',['pjm_m15_clean_part1::claude.I10.v3'],'启动燃料热量非负。','启动与空载是两个独立成本过程的输入，纯输入域定义不能互并。')
revise('C0211','空载热耗非负。')
split('C0218','noload_regression',['pjm_m15_clean_part1::kimi.E3.v3'],'以物理最小出力以上数据回归热输入曲线，截距为无负载热输入。','额外定义无负载热输入回归截距；另两条只规定曲线样本的筛选。')
merge('C0219 C0222','水电部分能量报价与自排备用合计受完整经济最大能力约束。','同一水电容量分配规定；EcoMax=能量+备用及能量≤EcoMax−备用是等价边界表达。')
revise('C0224','同步调相资源与水电为备用留出容量的机会成本，按预测或实际 LMP 估值。','生成正文包含同步调相和水电两类机会成本，旧原子只标水电，现明确整条实际范围。')
merge('C0225 C0226','水电为备用保留出力的机会成本，以适用平均 LMP 为基准，未排定发电时为零。','同一水电机会成本规定；泄水及未排定发电为该计算的条件分支。')
split('C0483','maintenance_operating_approval',['pjm_m15_clean_part1::deepseek.E7.v3'],'维护与运行加成只含随发电变化的合格费用，并须备存依据且事前获批。','独立包含运行费用类别、文件支持和事前批准，不只是维护费用变量性的详略。')
split('C0483','both_variable',['pjm_m15_clean_part1::grok.I3.v3','pjm_m15_clean_part1::seed.E7.v3'],'成本报价的运行和维护加成不得含固定或非发电相关费用。','两条都表述维护以外的运行/成本报价总体可变费用范围。')
revise('C0483','维护加成只能含随运行小时或启动变化的发电相关费用，排除固定成本。')

# Batch 7.
ack('C0484 C0485 C0486 C0487 C0488 C0490 C0491 C0492 C0494 C0495 C0496 C0497 C0498 C0499 C0500 C0501 C0502 C0503 C0504 C0505 C0506 C0507 C0508 C0509 C0510 C0511 C0512 C0513 C0514 C0516 C0519 C0520 C0521 C0522 C0523 C0524 C0525 C0526 C0527 C0528')
split('C0487','technical',['pjm_m11_clean_part1::deepseek.I7.v3'],'市场参与须为 PJM 成员，且符合技术资格（含调频遥测和 AGC）。','正文另约束技术/调频能力，区别于只需成员资格和成员申请条件。')
split('C0490','up_only',['pjm_m11_clean_part1::claude.I9.v3'],'启动后必须至少连续运行最小运行时间。','生成正文及公式只有最小开机时间，原子表误带最小停机标签。')
merge('C0490 C0021_times','机组运行满足最小连续开机和停机时间。','两种等价时间窗公式表达同一开机、停机约束组合；不另含状态差恒等式。')
split('C0498','rt_only',['pjm_m11_clean_part1::gpt.I22.v3'],'实时市场暂停按时长及日前价格存在性选择互斥的替代定价分支。','实际正文只表达实时替代价格分支，未生成日前未出清价格为零的独立规则。')
revise('C0521','备用事件可计入履约的数量不得超过已分配量与实测响应。','正文及公式覆盖全部备用产品，不能只因旧标签中有NSR而视为NSR单项条款。')

# Batch 8.
ack('C0529 C0530 C0531 C0532 C0533 C0534 C0537 C0538 C0540 C0541 C0542 C0543 C0544 C0545 C0547 C0548 C0549 C0551 C0552 C0553 C0554 C0555 C0556 C0557 C0558 C0559 C0560 C0561 C0562 C0563 C0564 C0565 C0566 C0567 C0568 C0569 C0570 C0571 C0572 C0573')
revise('C0530','同步/非同步/二级备用的事件响应核验、维持和未履约处罚概述。','实际正文还包含处罚、追溯退款与分配减少，旧原子摘要未完整呈现；整条保留。')
revise('C0537','同一资源同时段在线与离线状态互斥且互补。','公式定义资源二元状态关系，没有独立分别生成SR/NSR产品资格条款。')
merge('C0543 C0544','同步、非同步和二级备用的市场出清价分别受1700、1275、850美元上限约束。','相同三产品价格上限；一般非负域与须适用暂停例外的说明不增加新机制。')
split('C0551','subzone',['pjm_m11_clean_part2::claude.E24.v3'],'活动子区的三种备用产品合计满足当地30分钟备用需求。','子区局部需求是独立于全RTO总量的约束；不是同一限制的参数数值差异。')
revise('C0551','全RTO同步、非同步和二级备用合计满足30分钟备用需求。')
split('C0552','subzone',['pjm_m11_clean_part2::claude.E23.v3'],'活动子区同步与非同步备用满足当地一级备用需求。','子区局部需求是独立于全RTO总量的约束。')
revise('C0552','全RTO同步与非同步备用合计满足一级备用需求。')
merge('C0555 C0557','受限机组机会成本为三个预测情景下约束影子价格的均值，取非负值。','最优净收益、影子价格、滚动约束选最早边界是同一机会成本计算的定义和参数展开。')
merge('C0558 C0559','按峰/谷小时平均有效历史节点对西部枢纽价格比计算月度基差。','Kimi 在均值中内联小时比值，是同一月度统计公式的参数展开；单独小时比值定义仍保留。')
merge('C0565 C0566','缺少及时排放、运行小时或启动数据时不得计算或计入机会成本加成。','条件与逆向蕴含写法等价；这两条没有另列例行报送频率义务。')

# Batch 9.
ack('C0574 C0575 C0576 C0577 C0578 C0579 C0580 C0581 C0582 C0583 C0584 C0585 C0586 C0587 C0588 C0589 C0590 C0591 C0592 C0593 C0594 C0595 C0596 C0597 C0598 C0599 C0600 C0601 C0602 C0603 C0604 C0605 C0606 C0607 C0608 C0609 C0610 C0611 C0612 C0613')
merge('C0579 C0589','IMM 机会成本计算器选择运行时段，在资源限制下最大化能源收益减短期运行成本的净收益。','两条 GPT 解析均描述同一优化目标；一条以收入命名但实际正文与公式是净收益最大化。')
split('C0192','weights',['pjm_m15_clean_part1::claude.I31.v3'],'混燃燃料权重反映实际燃料比例、非负且总和为一。','此条公式单独约束燃料权重，未计算加权价格；移入对应权重定义。')
merge('C0583 C0192_weights','混合燃料权重非负且总和为一。','跨成本开发和机会成本计算的同一燃料权重标准，符号与时标差异不另计。')
split('C0586','window',['pjm_m15_clean_part2::claude.E27.v3'],'长期机会成本使用对应三个历史年度及适用日历/滚动历史窗口。','选择哪些历史日期，与后续映射时保持峰谷/节假日类型是独立数据处理规则。')
merge('C0592 C0593 C0595 C0597','按达到运行时数限额前最后纳入的最低价值时块平均利润，求三情景平均机会成本并取非负值。','长期和短期文段重复同一边际时块算法；数据频率标签不增加不同数学机制，零下截断为域说明。')
merge('C0598 C0599','机会成本计算的小时运行成本排除启动费用，启动费用另在运行块计取。','长期/短期重复同一成本边界；展开小时运行成本组成是定义详略。')
split('C0612','vom_only',['pjm_m15_clean_part2::seed.O9.v3'],'变动运行维护费用按单位 VOM 费率乘发电量计取。','仅 VOM 单项，不能与含燃料、排放、维护和FMU的总运行成本合并。')

# Batch 10.
ack('C0614 C0615 C0616 C0617 C0618 C0619 C0620 C0621 C0622 C0623 C0624 C0625 C0626 C0627 C0628 C0629 C0630 C0631 C0632 C0633 C0634 C0635 C0636 C0637 C0638 C0639 C0640 C0641 C0642 C0643 C0644 C0645 C0646 C0647 C0648 C0649 C0650 C0651 C0652 C0653')
merge('C0615 C0616 C0617','短期机会成本燃料价使用日前燃料价格加运送费，缺失日期沿用上一可用值。','同一燃料价输入计算，缺失回退及不施加波动系数是参数取值例外。')
merge('C0584 C0596 C0618','双燃料每日到厂燃料价按各燃料权重加权，采用对应预测方法的运送费和波动调整。','长期与短期重复同一按燃料权重计算的规则；模型输入详略不产生新独立义务。')
merge('C0592 C0621','机会成本取达到运行时数限额前最低价值时块利润的三情景平均，负值归零。','同一短期/长期重复的边际块算法；零下截断是结果域说明。')
merge('C0598 C0623','机会成本的小时运行费用排除启动费用，启动费随后在运行块计取。','长期和短期对同一运行费用边界的重复规定。')
merge('C0625 C0626 C0631','按新启动事件计取对应资源启动费用；热机采用适用温度成本，风机为站用电，光伏及储能燃料费用为零。','按事件累计或从含启动的运行块净值扣除，是同一启动成本的等价记账；各资源类型范围相同。')
merge('C0628 C0629 C0630','IMM 计算器仅在适用最小运行窗口（含短运行机组前两小时条件）净收益覆盖启动费用时启动。','同一有利启动准则；MRT长短决定计算窗口，未增加不同产品或独立义务。')
revise('C0647','按适用燃料或抽测法计算性能因子，并按核/汽轮机与CT/柴油/联合循环类别更新。','保留正文中方法与资源分类更新要求的完整范围。')
revise('C0651','采用季节性能因子时须覆盖所有相关季节，不得只选择其中一季。','实际只生成季节适用一致性，未另定义三种性能因子计算方法。')

# Batch 11.
ack('C0654 C0655 C0656 C0657 C0659 C0660 C0661 C0662 C0663 C0664 C0666 C0667 C0668 C0669 C0671 C0672 C0673 C0676 C0677 C0678 C0679 C0680 C0681 C0682 C0683 C0685 C0687 C0688 C0689 C0690 C0691 C0692 C0693 C0694 C0695 C0696 C0697 C0698 C0699 C0700')
merge('C0663 C0664','调频资源须在PJM电气边界内，具有最小能力、AGC及遥测能力，并通过资格与最低绩效要求。','发电机调速器是 AGC 能力的实施细节，不另造一组资格条件。')
revise('C0669','资源能源、备用和调频服务须遵守当期已通信的可用/不可用状态。','实际正文覆盖三类服务可用性，原摘要只列调频资格不完整。')
merge('C0671 C0672','调频双边交易由买方申报、卖方确认，并在开始后次日13:30前完成。','同一申报确认期限；交易MW非负是数量域说明。')
split('C0676','validation_tps',['pjm_m11_clean_part1::deepseek.O8.v3'],'调频能力和里程费用，成本报价计算及12美元加成、价格报价100美元上限和TPS选取最终报价。','除两类费用外另有成本/价格报价管制及TPS选择机制。')
merge('C0678 C0680','调频能力与里程成本分别使用允许的成本类别。','两者对应同一两类调频成本开发规则；域说明及各成本项展开不另成独立组。')
merge('C0687 C0688 C0690','成本型调频报价不得超过参数验证成本加12美元；未填支持参数默认零。','同一成本报价验证上限，缺参默认值是该上限公式的必要条件分支。')
split('C0692','carryover',['pjm_m11_clean_part1::grok.E7.v3'],'调频每日、小时及半小时申报期限，并在未更新时沿用每日报价。','额外说明跨期自动沿用报价的独立机制，不仅是截止时间详略。')
revise('C0693','日前能源报价截止及调频每日14:15、小时提前35分钟申报期限。','生成正文额外包括日前能源市场申报，不仅调频两项时限。')
merge('C0694 C0695','已分配调频的有效MW合计须满足系统调频需求。','有效MW乘历史绩效是同一需求约束所用数量的参数展开；单独有效MW定义仍保留。')

# Batch 12.
ack('C0701 C0702 C0703 C0704 C0705 C0706 C0707 C0708 C0709 C0710 C0711 C0712 C0713 C0714 C0716 C0717 C0719 C0720 C0721 C0722 C0723 C0724 C0725 C0726 C0730 C0731 C0732 C0733 C0734 C0735 C0736 C0737 C0738 C0739 C0740 C0741 C0742 C0743 C0746 C0747')
merge('C0704 C0705','调频半小时可用状态更新须在运行区间开始前35分钟提交。','Seed 实际只表达半小时状态截止，旧标签误含小时报价截止。')
merge('C0702 C0732 C0733','调频里程费用由非稳态热耗、适用VOM及储能损耗构成，并按请求里程计量。','Manual11和15同一调频里程成本；总费用与单位里程报价换算是同一成本定义的数学展开，类别例外不另计。')
merge('C0711 C0712 C0716 C0717','调频运行范围须满足适用经济与调频限值的最严交集，水电使用经济限值。','同一双侧调频范围规定；水电免填独立调频限值是必要资源例外，中点位于限值内为范围表达。')
split('C0735','all_reg_revenue',['pjm_m11_clean_part1::seed.O3.v3'],'调频能力、里程与LOC三项收益按绩效调整。','生成正文及公式明确三项收入，旧里程单项标签漏掉能力与LOC，不能与单里程收入互并。')
split('C0737','offer_validation',['pjm_m11_clean_part1::gpt.E64.v3','pjm_m11_clean_part1::seed.E3.v3'],'调频最小报价MW不得超过提交的报价MW。','申报字段有效性与出清不得低于最小值是两个独立约束。')
split('C0737','clearing_min',['pjm_m11_clean_part1::deepseek.E7.v3'],'指定最小报价时调频出清应为零或不低于该最小值。','仅规定出清不可分条件，不另限制申报字段次序。')
revise('C0737','调频最小报价不得超报价量，且出清为零或不低于该最小报价。')
split('C0740','costs_only',['pjm_m11_clean_part1::qwen.O6.v3'],'为调频从离线开机的资源可回收启动、空载和能源成本。','没有另生成LOC补偿；LOC是独立费用机制，不能以部分交集合并。')
split('C0742','offline_only',['pjm_m11_clean_part1::claude.E14.v3','pjm_m11_clean_part1::deepseek.E14.v3','pjm_m11_clean_part1::kimi.E21.v3','pjm_m11_clean_part1::qwen.E5.v3','pjm_m11_clean_part1::seed.E13.v3'],'离线资源提供调频须MRT≤30分钟、启动加通知≤10分钟。','这些记录实际只有离线调频两项时间要求；旧标签的在线服务要求未单独生成。')
merge('C0741 C0742_offline_only','离线资源被ASO调用提供调频须MRT≤30分钟、启动加通知≤10分钟。','同一具体离线资源时间资格；去除旧标签误差后整条一致。')
revise('C0742','调频服务要求在线，或符合MRT≤30分钟、启动加通知≤10分钟的离线开机资格。')

# Batch 13.
ack('C0748 C0750 C0751 C0752 C0753 C0754 C0756 C0758 C0759 C0760 C0761 C0763 C0764 C0765 C0766 C0767 C0768 C0769 C0770 C0771 C0772 C0774 C0775 C0776 C0777 C0778 C0779 C0780 C0781 C0782 C0783 C0784 C0785 C0786 C0787 C0788 C0789 C0790 C0791 C0792')
split('C0751','with_exclusivity',['pjm_m11_clean_part1::claude.E9.v3','pjm_m11_clean_part1::deepseek.E8.v3','pjm_m11_clean_part1::kimi.E22.v3'],'调频优先于备用，且同一资源不能同时分配两种服务。','实际公式/正文另规定资源服务互斥，不能只归为系统满足需求的优先级。')
split('C0752','exclusive_only',['pjm_m11_clean_part2::gpt.I13.v3'],'资源不能在同一区间同时出清调频与实时备用。','没有另生成调频先满足的系统优先级条款。')
merge('C0752 C0751_with_exclusivity','调频先于备用满足需求，同一资源同一区间不得同时出清两项服务。','跨Manual11前后册的同一优先与互斥组合。')
merge('C0759 C0752_exclusive_only','同一资源同一区间不得同时出清调频与实时备用。','同一资源服务互斥，二元和乘积等价表达。')
split('C0754','ancillary_only',['pjm_m11_clean_part1::gpt.E44.v3'],'调频和备用合计不超资源能力，并优先分配调频。','公式只包括调频与备用，另一条还限制能源出力总和，不能只因共享两项合并。')
merge('C0659 C0758','能源爬坡与调频爬坡共同受资源经济爬坡率约束。','调整后能源爬坡上限与能源加调频爬坡不超总上限是等价表达；参数1/5展开不另计。')
split('C0772','nocarry',['pjm_m11_clean_part1::claude.I23.v3'],'调频更新页覆盖每日报价页的值，且更新不沿用到下一日。','额外生成日末不沿用规则；另一条只说明采用最后有效更新。')
revise('C0772','市场使用截止前最后有效的报价和运行参数，容许调度指令例外。')
split('C0777','offline_sr_only',['pjm_m11_clean_part2::qwen.E8.v3'],'在线聚合资源内有备用能力的离线机组必须作为同步备用报价。','该记录未另生成聚合资源NSR不合格；至少一台在线是适用条件。')
merge('C0776 C0777_offline_sr_only','在线聚合资源内的可用离线能力应纳入同步备用报价。','相同聚合资源离线能力处理，明示在线判定只是适用条件说明。')
revise('C0783','在线/离线状态须一致，自排状态须与在线和可用状态相符。','正文是状态和自排一致性，不能误称单纯SR资格。')
split('C0792','loc_only',['pjm_m11_clean_part2::gpt.O8.v3'],'原未计划运行而被PJM调用提供备用的资源可回收适用备用LOC。','只LOC，未包含其他独立启动、空载或能源费用。')
split('C0792','costs_only',['pjm_m11_clean_part2::qwen.O5.v3'],'被PJM调用提供备用的资源可回收启动、空载和能源成本。','只三项生产成本，未生成LOC支付。')
revise('C0792','被PJM调用提供备用的资源可回收LOC及启动、空载、能源费用。')

# Batch 14.
ack('C0793 C0794 C0795 C0796 C0797 C0798 C0799 C0800 C0801 C0802 C0803 C0804 C0805 C0806 C0807 C0808 C0809 C0810 C0811 C0812 C0813 C0814 C0815 C0816 C0817 C0818 C0819 C0820 C0821 C0822 C0823 C0824 C0825 C0826 C0827 C0828 C0829 C0830 C0831 C0832')
merge('C0800 C0801','日前备用报价在前日11:00、实时初始报价在前日14:15前提交，实时报价可按规定小时更新。','同一日前与实时申报时限组合；初始报价之后允许小时更新是相同实时截止规则的例外说明。')
split('C0818','self_mustrun',['pjm_m11_clean_part2::grok.I6.v3'],'非灵活资源的自排同步备用在ASO中按必须运行承诺处理。','该条是自排处理，未说明整小时锁定；旧原子分配误并。')
revise('C0820','同步调相及水电备用机会成本，以及其他资源按预期同步备用罚额限制的成本报价。','实际生成还包含一般同步备用报价成本上限，不能只按LOC标签概括。')
split('C0829','energy_reserve_fuel',['pjm_m11_clean_part2::deepseek.I6.v3'],'能源和备用总出力受可得燃料及环境、实际运行条件限制。','包含能源加备用共同限制，不仅备用报价自身上界。')
split('C0829','assignment',['pjm_m11_clean_part2::gpt.I7.v3'],'各产品备用分配量不得超按状态、爬坡和适用限值计算的能力。','对象是分配量而非提交报价量；移入备用出清能力上界。')
merge('C0784 C0829_assignment','各备用产品出清或分配不得超过其报价/计算能力。','计算能力的参数展开不改变同一分配上限；报价量受物理限制另有整条组。')

# Batch 15.
ack('C0833 C0835 C0837 C0838 C0839 C0840 C0841 C0842 C0843 C0844 C0847 C0850 C0851 C0852 C0853 C0854 C0855 C0856 C0857 C0858 C0859 C0860 C0861 C0863 C0865 C0866 C0871 C0872 C0873 C0874 C0875 C0876 C0877 C0878 C0879 C0880 C0881 C0882 C0883 C0884')
split('C0833','offers',['pjm_m11_clean_part2::claude.I1.v3'],'三种备用报价MW均非负。','报价量与已出清承诺量不是同一变量，纯域定义分别去重。')
split('C0833','bilateral',['pjm_m11_clean_part2::claude.I20.v3'],'双边备用交易数量非负。','双边交易量是独立域，不等于市场出清量。')
split('C0833','cleared_price_offer_cap',['pjm_m11_clean_part2::deepseek.I1.v3'],'备用出清量、报价价格、报价量及能力数值均非负。','明确四类变量域，不能与只含数量或只含出清量的条目合并。')
split('C0833','all_quantities',['pjm_m11_clean_part2::gpt.I1.v3'],'备用分配、自排、报价、能力和双边交易数量均非负。','多个独立数量域的组合，未生成价格域。')
split('C0833','offer_bilateral',['pjm_m11_clean_part2::seed.I1.v3'],'备用报价及双边交易数量均非负。','公式明确增加双边交易量，与单报价域不同。')
revise('C0833','三种备用出清承诺量均非负。')
merge('C0816 C0838','实时备用初始报价须前日14:15前提交，另可按允许的小时更新期限更新。','65分钟只是同一小时更新例外的期限详略。')
split('C0841','money',['pjm_m11_clean_part2::gpt.I25.v3'],'同步备用短缺罚费、追溯退款和二级备用回购费用非负。','货币成本域与备用短缺MW物理数量域不同。')
revise('C0841','备用未履约短缺数量非负。')
split('C0844','last_energy_point',['pjm_m15_clean_part1::claude.I29.v3'],'能源报价曲线最后的MW断点不得超过经济最大出力。','只有能源报价上界，与能源、调频、备用三类报价物理能力组合不同。')
revise('C0844','能源、调频及备用申报量均应符合资源物理运行能力。')
split('C0853','with_gen_retro',['pjm_m11_clean_part2::claude.O11.v3'],'二级备用未履约须回购日前或丧失实时付款，发电机还按指定历史区间追溯清零。','额外明确发电机未达经济最小后既往区间追溯清零机制。')
split('C0879','wind_policy',['pjm_m15_clean_part2::kimi.I3.v3'],'太阳能燃料费用为零，风电成本须依燃料政策处理REC/PTC。','除太阳能零燃料费外，正文独立提及风电信用政策要求。')

# Batch 16.
ack('C0885 C0886 C0887 C0888 C0889 C0890 C0891 C0892 C0893 C0894 C0895 C0896 C0897 C0898 C0899 C0900 C0901 C0902 C0903 C0904 C0905 C0906 C0907 C0911 C0912 C0913 C0914 C0915 C0916 C0917 C0918 C0919 C0921 C0923 C0924 C0925 C0926 C0927 C0928 C0929')
revise('C0887','热机热耗为正且有限；风光储不采用燃料热耗变量。','正文和公式均含储能类别，旧标签摘要只列风光，现补齐整条范围。')
split('C0897','with_thermal',['pjm_m15_clean_part2::grok.O3.v3','pjm_m15_clean_part2::kimi.O3.v3'],'按事件计取热机及风光储各类型启动费用。','两条实际还包括热机启动费用；另一条仅风光储三类规定。')
merge('C0625 C0895 C0897_with_thermal','按新启动事件计取适用热机费用，风电站用电及光伏/储能零燃料启动费用。','相同完整资源类型范围；冷热温类别和按运行块扣除是启动成本参数展开。')
merge('C0899 C0900','同步备用事件响应为9至11分钟最大出力减事件前后1分钟最小出力。','DeepSeek 实际只有响应测量，没有额外响应义务；旧原子多标response10。')
merge('C0903 C0904','成本型同步备用报价不得超过预期同步备用罚额。','同一报价上界；非负域和罚额乘积展开不另造组。')
merge('C0914 C0917','同步备用未履约按规定历史窗口和实时SRMCP追溯退款，短于10分钟事件免追溯。','短事件豁免是同一追溯退款机制的必要例外。')
merge('C0915 C0916','同步备用未履约的当次短缺费加历史追溯退款。','同一两项处罚组合；短事件豁免为追溯项适用条件。')
split('C0919','subzone',['pjm_m11_clean_part2::claude.E22.v3'],'活动子区已出清同步备用须满足当地同步备用需求。','局部与全RTO约束可分别违反，不能因同一备用产品合并。')
revise('C0919','全RTO已出清同步备用须满足RTO同步备用需求。')
merge('C0051 C0923','启动费用按适用过程范围及燃料、站用电、维护等组成计算。','浸泡/无浸泡的费用时间边界是同一启动费用定义，不是另行独立支付项目。')
merge('C0045 C0927','阶梯增量能源成本按热输入差除电量段宽，再乘燃料相关费用及适用加成/抵扣。','两条同为阶梯成本公式；费用项展开与符号详略不改变来源范围。')

# Batch 17: final four-manual packet.
ack('C0930 C0931 C0932 C0933 C0934 C0935 C0936 C0937 C0938 C0939 C0940 C0941 C0942 C0943 C0944 C0945 C0946 C0947 C0948 C0949 C0950 C0951 C0952 C0953 C0954 C0955 C0956 C0957 C0958 C0959 C0960 C0961 C0962 C0963 C0964 C0965 C0966 C0967 C0968 C0969 C0970 C0971 C0972 C0973')
merge('C0930 C0931','储能的燃料费用为充电费用，并须在燃料成本政策中注明计算方法。','充放电效率和单位电价展开是同一充电成本方法的说明，不是另行费用。')
merge('C0934 C0936','储能充放电效率因子为正，适用物理效率域。','同一效率变量域的详略，未增加独立服务或计算过程。')
split('C0938','general_maintenance',['pjm_m15_clean_part2::grok.E13.v3'],'维护费用可含大修、检查与短期磨损但不含资本费用，储能还须排除可计容量报价费用。','正文先规定一般维护费用范围，再加储能排除；GPT另一条只定义储能维护费用。')
split('C0940','all_nonnelectrical',['pjm_m15_clean_part2::deepseek.O6.v3'],'风电、太阳能及储能维护费用按滚动历史成本与电量计算。','生成描述明列太阳能，且只给统一历史费率法，与另两条不同的资源/算法分支范围不相同。')
split('C0940','wind_storage',['pjm_m15_clean_part2::qwen.O5.v3'],'风电维护成本按12个月成本除电量，储能维护费用排除容量报价所含费用。','该条只有风电和储能；Seed 另一条额外包含传统机组维护成本。')
merge('C0939 C0940_wind_storage','风电维护费按12个月历史成本与电量计算，储能采用适用维护费用并排除容量报价成本。','相同两类资源维护规则；允许费用的例举详略不另分组。')
revise('C0940','风电12个月维护费率、储能适用维护费用与传统机组维护费用。','保留生成正文额外传统机组成本分支。')
merge('C0160 C0955','电池/飞轮同步备用成本不得超过预期未履约罚额。','相同储能同步备用成本上限，预期值的乘积或公布参数说明详略不另计。')
split('C0964','with_energy',['pjm_m11_clean_part1::gpt.E28.v3'],'降压/切负荷期间三类备用按短缺罚因子定价，同时按短缺处理能源LMP直至紧急状态结束。','正文另明确能源LMP与短缺状态持续规则，不能与只有三产品备用价公式的条目合并。')
merge('C0966 C0967','风电维护费率为滚动12个月合格维护成本除同期发电量。','同一风电费率公式，允许维护费用的例举及资本排除为分子定义说明。')
split('C0972','rec_only',['pjm_m15_clean_part2::seed.O2.v3'],'风电REC信用收入按REC单价乘发电量处理。','仅REC产品，与同时处理REC和PTC的组合范围不同。')
split('C0972','ptc_only',['pjm_m15_clean_part2::seed.O3.v3'],'风电PTC税抵按PTC金额乘发电量处理。','仅PTC，与REC是独立信用/税收工具。')

# M10/M12 review is independently maintained by the parent reviewer.
import sys
sys.path.insert(0, str(P))
import pjm_intact_parent_review
pjm_intact_parent_review.apply(globals())

# Final cross-manual review: whole-record equivalence, never atom closure.
merge('C0019 C0020_start_stop_exclusion','同一资源同一时段不能同时启动和停机。','三册均为启停互斥这一条独立状态限制，符号和时段粒度不改变规则。')
merge('C0490 C0493_up_and_down','机组启停必须同时满足最小连续开机时间和最小连续停机时间。','两项时间义务的相同整条组合，计时和状态递推只是表达方式。')
merge('C0493 C0490_up_only','机组启动后须连续运行至少最小开机时间。','相同单向开机时间规定；不并入另含最小停机时间的组合。')
merge('C0534 C0535_offline_only','非同步备用供应者在提供该产品时须处于未同步或离线状态。','同一产品资格状态规定，未附加响应时限。')
merge('C0150 C0038','机组生产费用由可变能量费用、空载费用和启动费用组成。','相同三项费用，热耗与费用分项的参数展开不新增独立费用。停机费用另组。')
merge('C0675 C0679','调频能力费用按适用能力成本费率与获授调频数量计算。','单价的允许费用与12美元加成展开、单位成本和总额写法均定位于同一能力成本项。')
merge('C0845 C0231','实时偏差电量按适用实时节点LMP结算。','价格的能量、阻塞、损耗分量只是LMP参数展开；全量实际出力收入另列。')
merge('C0004 C0658_ramp_atm','基于状态估计、前次指令和上下爬坡能力计算ATM及实时可达出力范围。','同一ATM可达区间方法，裁剪式、分段式和简写可达带表达不另造规则。')
merge('C0055 C0057','日前计划或已出清能量按适用节点小时LMP结算。','相同日前结算规定；LMP分量和停运部分不报价是价格与适用性的展开说明。')
split('C0718','opportunity_wear_agc',['pjm_m12_clean::deepseek.O7.v3'],'调频服务费用包括能源机会损失、调频运动磨损和维持AGC能力三项。','实际计算方法和公式独立列出磨损及AGC费用，不等同于仅机会损失。')
split('C0056','with_bilateral',['pjm_m10_clean::grok.O1.v3'],'日前及实时能源、三种备用、调频与双边交易结算的总收益。','实际公式另含bilateral settlement terms，不能与不含双边交易的市场收益组合合并。')
revise('C0056','日前计划能源、实时实际出力、调频与备用的市场收益。','按实际生成的完整市场收益公式登记；旧原子摘要中的实时偏差表述不替代该条实际出力量口径。')
split('C0870','offered_total',['pjm_m10_clean::kimi.I11.v3','pjm_m12_clean::deepseek.I7.v3'],'能源、调频及备用等各市场申报量合计不得超过可用技术容量。','约束对象是未出清申报量；实际出力和已出清服务承诺的合计是另一对象。')
split('C0870','up_and_down',['pjm_m10_clean::qwen.E5.v3'],'能源、各备用及上调频合计不得超过上限，同时须为下调频保留经济最小以上裕度。','正文对应公式独立包含下调频下界，不能并入只有总体上界的整条记录。')
split('C0870','energy_sr_reg',['pjm_m15_clean_part2::seed.I6.v3'],'实际能量、同步备用与调频申报量合计不得超过经济最大出力。','实际描述只指定同步备用，并未包含非同步及二级备用产品；保留其完整产品范围。')
revise('C0870','实际能量出力和已出清调频、备用承诺合计不得超过适用可用容量。','物理、停运降容、经济范围或基点是同一共享可用容量上界的输入条件；申报对象和附加下界另列。')

if __name__=='__main__':finish('complete')
