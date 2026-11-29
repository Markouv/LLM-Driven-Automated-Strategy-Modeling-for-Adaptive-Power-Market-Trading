"""Explicit semantic review decisions authored from the source output records.

No similarity scores are converted to coverage labels. The source human yes/no
labels are retained; this file only records semantic entailment of GPT references.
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

BASE = _workspace.WorkspacePath(_workspace.resolve_path('code/rule_parsing/results/coverage/current'))
DATA = json.loads((BASE / 'records.json').read_text())
review = {'market':'shanxi','reviewed_documents':[], 'reference_equivalence_groups':[],
          'matches':[], 'unresolved':[], 'review_notes':[]}

def add(doc, ref, model, alternatives, reason):
    refs = [ref] if isinstance(ref,int) else ref
    bundles = [[a] if isinstance(a,str) else a for a in alternatives]
    available = {u['id'] for u in DATA[doc]['units']}
    for bundle in bundles:
        assert all(a in available for a in bundle), (doc,ref,model,bundle)
        assert all(a.split('.')[0] == model for a in bundle)
    for r in refs:
        review['matches'].append({'reference':f'{doc}::R{r:03}', 'model':model,
            'alternatives':[[f'{doc}::{a}' for a in bundle] for bundle in bundles], 'reason':reason})

def equiv(doc, refs, reason):
    review['reference_equivalence_groups'].append({'members':[f'{doc}::R{r:03}' for r in refs], 'reason':reason})

d='shanxi_tiaopin'
equiv(d,[23,36],'相同主体集合的同一调频分摊豁免；均将居民、农业和光伏扶贫电量的分摊额置零。')
for model, units in {
 'claude':['claude.O1.v3','claude.E14.v3','claude.I9.v3'],
 'gemini':['gemini.O1.v3'], 'grok':['grok.O1.v3','grok.E9.v3','grok.I8.v3'],
 'qwen':['qwen.O1.v3','qwen.I5.v3'], 'deepseek':['deepseek.O1.v3'],
 'kimi':['kimi.O1.v3','kimi.E10.v3']}.items():
    add(d,1,model,units,'同一资源逐时段以实际调节深度、结算性能与结算价格相乘形成收益；按资源/时段加总的写法等价。')
for model, units in {
 'claude':['claude.O1.v3','claude.E14.v3','claude.I9.v3'],
 'gemini':['gemini.O1.v3'], 'qwen':['qwen.O1.v3','qwen.I5.v3'],
 'deepseek':['deepseek.O1.v3'], 'kimi':['kimi.O1.v3','kimi.E10.v3']}.items():
    add(d,12,model,units,'正文或公式明确采用各资源自身申报价，并给出深度乘性能乘该报价的结算收益。')
add(d,2,'claude',['claude.O2.v3'],'包含供给不足、未申报且被调用、历史性能次序、报价上限补偿以及试验期排除条件。')
add(d,3,'claude',['claude.O4.v3'],'逐项覆盖实时违规、事后筛查、抽查和试验期间取消收益/补偿的情形。')
add(d,6,'claude',['claude.E18.v3'],'明确容量等于现货申报的可调上下限之差。')
for model, units in {'grok':['grok.E1.v3'],'qwen':['qwen.E1.v3'],'kimi':['kimi.E1.v3']}.items():
    add(d,7,model,units,'同时给出分时段5/10至15元的边界和0.1元步长。')
add(d,7,'seed',[['seed.E1.v3','seed.E2.v3']],'上下界及0.1元步长联合覆盖；上下界的具体分时值在同一输出参数定义中给出。')
for model, units in {'claude':['claude.E9.v3'],'grok':['grok.I5.v3']}.items():
    add(d,8,model,units,'逐次AGC性能为速率、精度、响应指标三项相乘。')
for model, units in {'claude':['claude.E5.v3','claude.I8.v3'],
 'gemini':['gemini.E7.v3','gemini.O2.optimization_objective..v3','gemini.O2.optimization_objective..v2'],
 'qwen':['qwen.E5.v3','qwen.O2.v3'],'deepseek':['deepseek.E8.v3'],
 'kimi':['kimi.E7.v3','kimi.O3.optimization_objective..v3','kimi.O4.optimization_objective..v3','kimi.O5.optimization_objective..v3']}.items():
    add(d,9,model,units,'正文或公式明确排序价等于申报价除归一化历史性能。')
for model, units in {'grok':['grok.E5.v3'],'qwen':['qwen.I2.v3'],'kimi':['kimi.E8.v3']}.items():
    add(d,10,model,units,'明确价格、性能、容量三层优先顺序。')
add(d,11,'claude',['claude.E4.v3'],'边际资源之前累计严格小于需求，计入该资源达到需求。')
add(d,11,'grok',[['grok.E5.v3','grok.E6.v3']],'文字的首次满足需求与三层排序共同确定边际资源。')
add(d,11,'deepseek',['deepseek.E4.v3'],'正文明确前M-1个累计不足及前M个累计达到需求。')
add(d,11,'kimi',[['kimi.E8.v3','kimi.E9.v3']],'完整排序与边际累计条件联合覆盖。')
add(d,15,'kimi',[['kimi.I1.v3','kimi.E5.explicit_and_implicit_constraints..v3'],['kimi.I2.v3','kimi.E5.explicit_and_implicit_constraints..v3'],['kimi.I3.v3','kimi.E5.explicit_and_implicit_constraints..v3']],'SCUC先确定运行状态与SCED双向预留5%容量联合覆盖。')
add(d,16,'grok',['grok.I4.v3'],'要求调频资源跟踪AGC指令与调度计划；适用于中标服务时段。')
for model, units in {'grok':['grok.E2.v3'],'qwen':['qwen.E2.v3'],
 'deepseek':['deepseek.E2.v3'],'seed':['seed.E4.v3']}.items():
    add(d,17,model,units,'参与调频须满足35%/25%基本调峰能力门槛；Grok门槛数值由同一输出参数定义给出。')
add(d,17,'kimi',[['kimi.E2.v3','kimi.E3.v3']],'基本调峰比例和不满足时不得参与/不得损害能力的条件联合覆盖。')
add(d,17,'gemini',[['gemini.E3.v3','gemini.E4.explicit_and_implicit_constraints..v3']],'基本调峰比例及提供调频不得损害该能力联合覆盖。')
add(d,19,'kimi',['kimi.E13.v3'],'完整包含动作深度累加和30秒最短指令历时。')
add(d,20,'claude',[['claude.E19.v3','claude.E22.v3']],'10%可调范围偏差和性能不合格的判定/处罚联合覆盖。')
add(d,20,'grok',[['grok.E8.v3','grok.I10.v3']],'10%偏差条件与性能不达标不能获收益的条件联合覆盖。')
add(d,20,'seed',[['seed.E7.v3','seed.O3.v3']],'10%范围偏差和性能指标不达标两种情形均明确。')
for model, units in {'claude':['claude.E20.v3','claude.O3.v3'],
 'grok':['grok.E11.v3'],'deepseek':['deepseek.O3.v3','deepseek.O3.v1']}.items():
    add(d,21,model,units,'明确月度调频总费用按该月逐日收益加总。')
add(d,[22,23,35,36],'deepseek',['deepseek.O3.v3','deepseek.O3.v1'],'正文明确外送优先、两侧比例、侧内电量比例和豁免；按全体合资格主体归一化分摊蕴含收支平衡。')
for model, units in {'claude':['claude.E4.v3'],'deepseek':['deepseek.E4.v3'],
 'qwen':['qwen.I2.v3'],'kimi':[['kimi.E8.v3','kimi.E9.v3']],
 'grok':[['grok.E5.v3','grok.E6.v3']]}.items():
    add(d,27,model,units,'中标资源按选择变量或有序中标集合累计满足需求，未选择资源不计常规中标容量。')
add(d,28,'claude',[['claude.E4.v3','claude.E18.v3']],'按二元中标状态选择其完整可调容量，且容量定义为申报上下限差。')
add(d,28,'grok',['grok.I7.v3'],'明确获授调频容量不超过资源申报可调容量边界。')
add(d,28,'deepseek',[['deepseek.E4.v3','deepseek.I2.v3']],'中标容量由选中申报容量给出，申报容量上界不超过现货可调范围。')
for model, units in {'claude':['claude.E7.v3','claude.I7.v3'],'grok':['grok.I6.v3'],
 'qwen':['qwen.E4.v3'],'deepseek':['deepseek.E9.v3','deepseek.I5.v3']}.items():
    add(d,29,model,units,'明确归一化性能在0至1之间，或分段表达式蕴含该范围。')
add(d,30,'qwen',['qwen.E3.v3'],'包含历史性能不高于1不得调用及复测合格后恢复。')
add(d,30,'kimi',['kimi.E6.v3','kimi.I4.v3'],'包含历史性能不高于1不得调用及复测合格后恢复。')
add(d,30,'grok',[['grok.E4.v3','grok.I10.v3']],'历史性能门槛与不合格需重新测试后参与的条件联合覆盖。')
add(d,31,'claude',[['claude.I8.v3','claude.E8.v3']],'排序分母严格为正与性能门槛排除不合格资源联合覆盖。')
add(d,31,'qwen',[['qwen.E3.v3','qwen.E4.v3','qwen.E5.v3']],'正的归一化分母、排序公式与准入排除条件联合覆盖。')
add(d,31,'deepseek',[['deepseek.E3.v3','deepseek.E9.v3','deepseek.E8.v3']],'正的归一化分母、排序公式与准入排除条件联合覆盖。')
for model, units in {'claude':['claude.E16.v3'],'gemini':['gemini.I4.v3'],
 'kimi':['kimi.E5.explicit_and_implicit_constraints..v3']}.items():
    add(d,32,model,units,'SCED能量出力在实际最小最大出力边界内同时留出上、下调余量。')
for model, units in {'claude':['claude.E19.v3'],'gemini':['gemini.E6.v3'],
 'grok':['grok.E8.v3'],'seed':['seed.E7.v3']}.items():
    add(d,33,model,units,'实际最大可调范围相对申报可调范围的偏差不得超过10%。')
for model, units in {'claude':['claude.I14.v3'],'grok':['grok.I3.v3'],
 'kimi':['kimi.I10.v3'],'seed':['seed.E6.v3']}.items():
    add(d,34,model,units,'以热量或满足供热的出力下界约束调频运行，表达不得损害居民供热质量的同一可行性要求。')
review['reviewed_documents'].append(d)
review['review_notes'].append('调频：全部36条GPT参照和全部正确内容版本已阅读。复合参照缺少必要子条件时不计完整覆盖；例如只有价格区间而没有0.1步长，不覆盖R007。仅K<=1禁止调用、未说明复测恢复/ACE整改程序的条目不自动覆盖完整R018/R030。R023/R036语义去重。')

d='shanxi_jiesuan'
equiv(d,[11,48],'相同两个细则净额：辅助服务收入减考核减分摊加返还。')
equiv(d,[13,50],'相同售电方责任少送、责任不明及新能源消纳多送三个分摊分支。')
equiv(d,[46,55],'相同虚拟电厂计划偏差考核款按扣省间现货后月上网量返还发电企业。')
for model, pairs in {
 'claude':{4:['claude.O4.v3'],5:['claude.O5.v3'],8:['claude.O13.v3'],10:['claude.O15.v3'],
    16:['claude.E24.v3'],18:['claude.E8.v3'],21:['claude.O1.v3','claude.E1.v3'],24:['claude.E16.v3'],25:['claude.E19.v3'],26:['claude.E17.v3'],27:['claude.E18.v3'],29:['claude.E5.v3'],30:['claude.E6.v3'],32:['claude.O11.v3'],33:['claude.O11.v3','claude.E11.v3'],34:['claude.O11.v3'],35:['claude.O11.v3','claude.E11.v3'],36:['claude.O11.v3'],38:['claude.O12.v3','claude.E12.v3'],40:['claude.O17.v3'],42:['claude.E13.v3'],43:['claude.E13.v3'],53:['claude.E20.v3'],57:['claude.I16.v3'],63:['claude.E15.v3'],64:['claude.E15.v3'],65:['claude.O12.v3','claude.E12.v3'],67:['claude.O11.v3','claude.E11.v3'],68:['claude.E14.v3'],69:['claude.E14.v3'],70:['claude.E6.v3'],71:['claude.E6.v3'],73:['claude.E21.v3'],77:['claude.I16.v3']},
 'gemini':{6:['gemini.O7.optimization_objective..v3'],7:['gemini.O6.optimization_objective..v3'],21:['gemini.O1.v3'],29:['gemini.E2.v3'],32:['gemini.O6.optimization_objective..v3'],33:['gemini.O6.optimization_objective..v3'],35:['gemini.O6.optimization_objective..v3'],36:['gemini.O6.optimization_objective..v3'],37:['gemini.O6.optimization_objective..v3'],38:['gemini.O6.optimization_objective..v3'],39:['gemini.O6.optimization_objective..v3'],40:['gemini.O6.optimization_objective..v3'],64:['gemini.E5.v3'],67:['gemini.O6.optimization_objective..v3'],71:['gemini.E3.explicit_and_implicit_constraints..v3']},
 'grok':{2:['grok.O1.v3'],3:['grok.O1.v3'],16:['grok.E18.v3'],19:['grok.O1.v3','grok.E1.v3'],20:['grok.O1.v3','grok.E1.v3'],21:['grok.O1.v3','grok.E2.v3'],24:['grok.E4.v3'],25:['grok.E5.v3'],26:['grok.E6.v3'],27:['grok.E7.v3'],42:['grok.O11.v3'],43:['grok.O12.v3'],44:['grok.O13.v3'],45:['grok.O14.v3'],46:['grok.O15.v3'],53:['grok.E14.v3','grok.E15.v3'],55:['grok.O15.v3'],61:['grok.O1.v3','grok.E1.v3'],64:['grok.E11.v3'],68:['grok.E12.v3'],70:['grok.I4.v3','grok.E9.v3'],71:['grok.E9.v3']},
 'qwen':{16:['qwen.E1.v3'],19:['qwen.E2.v3'],21:['qwen.O1.v3'],29:['qwen.E3.v3','qwen.I1.v3','qwen.I2.v3','qwen.I3.v3'],38:['qwen.O5.v3'],40:['qwen.O7.v3'],61:['qwen.I4.v3','qwen.E2.v3'],64:['qwen.I10.v3'],68:['qwen.I9.v3','qwen.O10.v3'],69:['qwen.O10.v3'],70:['qwen.E4.v3'],71:['qwen.E4.v3']},
 'deepseek':{5:['deepseek.O1.v3'],8:['deepseek.O8.v3'],9:['deepseek.O13.v3'],10:['deepseek.O15.v3'],16:['deepseek.E17.v3'],18:['deepseek.E20.v3'],19:['deepseek.E2.v3','deepseek.O1.v3'],20:['deepseek.E2.v3','deepseek.O1.v3'],21:['deepseek.E1.v3','deepseek.O1.v3'],23:['deepseek.E11.v3'],24:['deepseek.E12.v3'],25:['deepseek.E13.v3'],26:['deepseek.E14.v3'],27:['deepseek.E15.v3'],28:['deepseek.E25.v3'],29:['deepseek.E25.v3'],30:['deepseek.E26.v3'],38:['deepseek.E31.v3'],40:['deepseek.E33.v3'],43:['deepseek.O16.v3'],44:['deepseek.O18.v3'],45:['deepseek.O20.v3'],46:['deepseek.O22.v3'],47:['deepseek.E35.v3'],55:['deepseek.O22.v3'],61:['deepseek.E2.v3','deepseek.O1.v3'],63:['deepseek.E35.v3'],64:['deepseek.E35.v3'],65:['deepseek.E31.v3'],70:['deepseek.E26.v3'],71:['deepseek.E26.v3']},
 'kimi':{4:['kimi.O4.v3'],5:['kimi.O5.optimization_objective..v3'],8:['kimi.O8.v3'],9:['kimi.O10.v3'],10:['kimi.O11.v3','kimi.E12.v3'],21:['kimi.O1.v3'],29:['kimi.I1.v3'],41:['kimi.O8.v3'],42:['kimi.O10.v3'],44:['kimi.O12.v3'],45:['kimi.O12.v3'],46:['kimi.O12.v3','kimi.O13.v3'],51:['kimi.E17.v3'],53:['kimi.I4.v3'],55:['kimi.O12.v3','kimi.O13.v3'],64:['kimi.I8.v3'],68:['kimi.I7.v3','kimi.O9.optimization_objective..v3'],69:['kimi.O8.v3','kimi.O9.optimization_objective..v3'],70:['kimi.E6.v3'],71:['kimi.E6.v3'],74:['kimi.E17.v3']},
 'seed':{4:['seed.O1.v3'],19:['seed.O1.v3'],20:['seed.O1.v3'],21:['seed.O1.v3'],53:['seed.E1.v3'],61:['seed.O1.v3'],63:['seed.E4.v3'],66:['seed.I5.v3'],73:['seed.E11.v3']}
}.items():
    for ref, alternatives in pairs.items():
        add(d,ref,model,alternatives,'核对生成的结算描述与公式，相关主体、结算市场/期间、收支方向、比例或触发条件支持该GPT参照规则；复合规则仅列完整支持的记录。')
for model, units in {'claude':['claude.O10.v3','claude.E23.v3'],'gemini':['gemini.O8.v3'],
 'grok':['grok.O6.v3'],'qwen':['qwen.O8.v3','qwen.E8.v3'],'deepseek':['deepseek.O6.v3'],
 'kimi':['kimi.O7.v3','kimi.E18.v3'],'seed':['seed.O6.v3']}.items():
    add(d,[11,48],model,units,'完整包含辅助服务所得、考核、分摊、返还四项，符号依次为正、负、负、正。')
add(d,[13,50],'claude',['claude.E21.v3'],'同时区分售电方责任明确按影响量、责任不明按上网量、消纳新能源多送按新能源上网量分摊。')
add(d,2,'claude',[['claude.E2.v3','claude.E17.v3']],'一般发电侧日前偏差结算与独立储能日前上网结算共同覆盖。')
add(d,2,'deepseek',[['deepseek.E2.v3','deepseek.E14.v3']],'一般发电与独立储能的日前收入分别按对应节点价格计算。')
add(d,2,'kimi',[['kimi.O2.v3','kimi.E9.v3']],'一般发电日前偏差以及储能日前上网收入联合覆盖。')
add(d,3,'claude',[['claude.E3.v3','claude.E19.v3','claude.E17.v3','claude.E18.v3']],'一般实时偏差、地调火电、独立储能及抽蓄分支均分别给出。')
add(d,3,'deepseek',[['deepseek.E2.v3','deepseek.E13.v3','deepseek.E14.v3','deepseek.E15.v3']],'四类资源的实时结算分支联合覆盖。')
add(d,3,'kimi',[['kimi.O3.v3','kimi.E8.v3','kimi.E9.v3','kimi.E10.v3']],'四类资源实时结算联合覆盖；储能需采用充放电方向明确的正确版本。')
add(d,6,'grok',[['grok.O8.v3','grok.O9.v3','grok.O11.v3','grok.O12.v3','grok.O13.v3','grok.O14.v3','grok.O15.v3']],'逐项给出所列市场调节返还及其月度电量/合约/净成交量分配口径。')
add(d,7,'claude',[['claude.O11.v3','claude.O12.v3','claude.O17.v3','claude.E15.v3']],'成本补偿、平衡、监测和新能源涉网试验权重联合覆盖。')
add(d,7,'deepseek',[['deepseek.O5.v3','deepseek.E31.v3','deepseek.E35.v3']],'列明运营支出类别、月度分摊基数及新能源1.2权重。')
add(d,7,'kimi',[['kimi.O6.v3','kimi.I8.v3']],'列明各类成本补偿、平衡、监测支出及新能源试验权重。')
add(d,17,'claude',[['claude.E7.v3','claude.E1.v3']],'计量清分结算15分钟，以及中长期合约分时15分钟同时明确。')
add(d,17,'gemini',[['gemini.E1.v3','gemini.E6.v3']],'全市场结算间隔和中长期分解间隔均为15分钟。')
add(d,17,'qwen',[['qwen.E1.v3','qwen.O1.v3']],'96个15分钟结算时段及中长期分解时段联合明确。')
add(d,17,'deepseek',[['deepseek.E19.v3','deepseek.E27.v3']],'通用15分钟结算时段与合约分时曲线、分时量价申报共同确定。')
for model, bundles in {
 'claude':[['claude.E2.v3','claude.E3.v3']],
 'gemini':[['gemini.O2.v3','gemini.O3.v3']],
 'kimi':[['kimi.E1.v3','kimi.E2.v3'],['kimi.O2.v3','kimi.O3.v3']]}.items():
    add(d,[19,61],model,bundles,'日前减合约与实际减日前两个定义相加消去中间项，既表达分解也保证三段电量恒等。')
add(d,[19,61],'gemini',['gemini.I6.v3'],'表达两个偏差的展开式及三段电量还原实际量。')
for model, bundles in {'claude':[['claude.E2.v3','claude.E3.v3']],
 'gemini':[['gemini.O2.v3','gemini.O3.v3']],
 'qwen':[['qwen.O2.v3','qwen.O3.v3']],
 'kimi':[['kimi.O2.v3','kimi.O3.v3']]}.items():
    add(d,20,model,bundles,'两个偏差分别乘本节点相应日前、实时价格。')
add(d,31,'deepseek',[['deepseek.O5.v3','deepseek.E31.v3','deepseek.E33.v3']],'月度净额中成本补偿、平衡和监测为支出，市场调节为返还。')
add(d,34,'claude',[['claude.E10.v3','claude.E11.v3']],'2亿元上限与2:3:5分侧以及月净上网量比例联合覆盖。')
for ref in [37,39]:
    add(d,ref,'claude',[['claude.O12.v3','claude.E15.v3'],['claude.E12.v3','claude.E15.v3']],'发用各半，发电侧按扣省间现货月上网量及涉网试验权重分摊。')
    add(d,ref,'deepseek',[['deepseek.E31.v3','deepseek.E35.v3']],'分侧比例与适用新能源权重共同覆盖。')
add(d,41,'claude',[['claude.E13.v3','claude.E14.v3']],'新能源一半与灵改一半分配、期限/累计上限及停运排除条件联合覆盖。')
add(d,54,'grok',[['grok.O14.v3','grok.E15.v3']],'将虚拟电厂曲线考核明确为中长期曲线偏差费用，再应用该类别发用各半及月净上网量分配。')
add(d,54,'kimi',[['kimi.O12.v3','kimi.I4.v3']],'用户侧曲线偏差的返还规则与虚拟电厂对应费用计算联合覆盖。')
add(d,66,'qwen',[['qwen.I7.v3','qwen.E7.v3','qwen.O5.v3']],'归一化分摊/返还比例乘对应项目总费用，合计等于待分配金额。')
add(d,68,'seed',[['seed.E5.v3','seed.E6.v3']],'24个月与36万元/MW累计上限联合覆盖。')
review['reviewed_documents'].append(d)
review['review_notes'].append('结算：79条GPT参照及全部正确目标/约束版本已逐条阅读。保留复合资源分支与费用条件，不把只说按规则执行/外生费用标量当作具体比例或触发条件的完整覆盖。明确去重两个细则净额、售电方责任三分支和虚拟电厂计划偏差返还各两条。')
review['unresolved'].append({'document':d,'reference':'R030','model':'grok','unit':'grok.E9.v3','issue':'文本给出低于上限的两个均值共同豁免，但公式用两个均值均不低于上限才缩放；恰有一个均值低于上限时二者不一致。保留人工yes，不据此确认完整二级限价规则覆盖。'})

# 零售：逐条核对全部正确生成内容；变量定义用于解释，不作为新增规则计数。
d='shanxi_lingshou'
equiv(d,[22,59],'同一组合套餐在同一非零月实际电量下按基准/浮动费用比较选择向上或向下系数，并以费用差除实际电量得到差价。')
equiv(d,[24,69],'同一运营初期组合套餐不得约定电量；关闭约电量功能与将相应量变量停用/置零表达同一限制。')
equiv(d,[9,64],'同一虚拟电厂向聚合零售用户传导的红利计算：调节时段实际量乘净合约与能量结算均价的正差及分享系数；总体/逐用户求和不改变规则。')
for model,pairs in {
'claude':{2:['claude.O2.v3'],3:['claude.O3.v3'],4:['claude.O4.v3'],5:['claude.O5.v3'],13:['claude.E6.v3','claude.I18.v3'],17:['claude.E1.v3'],20:['claude.E2.v3'],26:['claude.E8.v3'],30:['claude.I11.v3'],31:['claude.E4.v3'],33:['claude.I16.v3'],44:['claude.E26.v3'],46:['claude.O1.v3'],47:['claude.O9.v3','claude.E18.v3'],48:['claude.E17.v3'],49:['claude.E17.v3'],51:['claude.O9.v3','claude.E19.v3'],52:['claude.I14.v3'],56:['claude.E12.v3'],57:['claude.E12.v3'],58:['claude.E12.v3'],62:['claude.E16.v3'],66:['claude.E28.v3'],75:['claude.E25.v3'],81:['claude.E23.v3'],84:['claude.I5.v3']},
'gemini':{2:['gemini.O5.v3'],3:['gemini.O6.v3'],4:['gemini.O7.v3'],5:['gemini.O8.v3'],17:['gemini.E6.v3'],20:['gemini.E4.v3'],46:['gemini.O4.optimization_objective..v3'],47:['gemini.O10.v3'],51:['gemini.O10.v3'],60:['gemini.O4.optimization_objective..v3'],61:['gemini.O4.optimization_objective..v3'],62:['gemini.O4.optimization_objective..v3'],63:['gemini.O4.optimization_objective..v3'],83:['gemini.E3.explicit_and_implicit_constraints..v3'],84:['gemini.E8.v3']},
'qwen':{2:['qwen.O2.v3'],3:['qwen.O2.v3'],4:['qwen.O2.v3'],12:['qwen.I5.v3'],13:['qwen.I6.v3'],20:['qwen.E1.v3','qwen.I2.v3'],31:['qwen.E5.v3'],33:['qwen.I5.v3'],46:['qwen.O1.v3'],49:['qwen.O2.v3'],55:['qwen.O1.v3'],56:['qwen.O1.v3'],57:['qwen.O1.v3'],58:['qwen.O1.v3'],71:['qwen.O1.v3'],81:['qwen.E9.v3','qwen.E9.v2'],82:['qwen.E9.v3','qwen.E9.v2'],83:['qwen.E2.v3'],84:['qwen.I4.v3'],86:['qwen.E10.v3']},
'deepseek':{7:['deepseek.O4.v3'],46:['deepseek.O3.v3','deepseek.O6.v3','deepseek.I6.v3'],47:['deepseek.O7.v3','deepseek.I7.v3'],48:['deepseek.O1.v3','deepseek.I1.v3'],49:['deepseek.O1.v3','deepseek.O2.v3','deepseek.I2.v3'],51:['deepseek.O4.v3','deepseek.I4.v3'],65:['deepseek.O8.v3'],71:['deepseek.O6.v3'],93:['deepseek.O8.v3','deepseek.I8.v3']},
'kimi':{1:['kimi.O1.optimization_objective..v3'],2:['kimi.O2.v3'],3:['kimi.O3.v3'],4:['kimi.O4.v3'],5:['kimi.O5.v3'],7:['kimi.O8.v3'],13:['kimi.E1.v3'],17:['kimi.E9.v3'],20:['kimi.E3.v3'],26:['kimi.E7.v3'],28:['kimi.E5.v3'],42:['kimi.I6.v3'],46:['kimi.O1.optimization_objective..v3'],47:['kimi.O8.v3'],51:['kimi.O8.v3'],53:['kimi.O1.optimization_objective..v3'],54:['kimi.O1.optimization_objective..v3'],55:['kimi.O1.optimization_objective..v3'],56:['kimi.O1.optimization_objective..v3'],57:['kimi.O1.optimization_objective..v3'],58:['kimi.O1.optimization_objective..v3'],71:['kimi.O1.optimization_objective..v3']},
'seed':{2:['seed.O3.v3'],3:['seed.O3.v3'],4:['seed.O3.v3'],7:['seed.O5.v3'],14:['seed.E7.v3'],17:['seed.E8.v3'],20:['seed.E2.v3'],23:['seed.E14.v3'],26:['seed.E4.v3'],28:['seed.E6.v3'],31:['seed.E3.v3'],42:['seed.I5.v3'],48:['seed.O4.v3'],49:['seed.O2.v3','seed.O3.v3','seed.O4.v3'],51:['seed.O5.v3'],65:['seed.E12.v3'],83:['seed.E1.v3'],84:['seed.E11.v3']},
'grok':{2:['grok.O2.v3'],12:['grok.E2.v3'],13:['grok.E9.v3'],17:['grok.E3.v3'],20:['grok.E5.v3'],23:['grok.E7.v3'],32:['grok.E16.v3'],33:['grok.E2.v3'],42:['grok.E13.v3'],46:['grok.O1.v3','grok.E19.v3'],47:['grok.E21.v3'],48:['grok.E20.v3'],49:['grok.O2.v3'],51:['grok.O3.v3','grok.E22.v3'],52:['grok.E17.v3'],60:['grok.E19.v3'],63:['grok.E19.v3'],75:['grok.E25.v3'],82:['grok.I7.v3'],83:['grok.E6.v3','grok.E17.v3'],87:['grok.I4.v3']}
}.items():
    for ref,alternatives in pairs.items():
        add(d,ref,model,alternatives,'逐项核对生成文本、计算说明、公式及同输出符号定义；支持该参照的适用主体、期间、费用方向、公式或条件。')
for model,units in {'claude':['claude.O8.v3','claude.E20.v3'],'deepseek':['deepseek.O8.v3','deepseek.I8.v3']}.items():
    add(d,[9,64],model,units,'虚拟电厂调节时段实际用户电量乘中长期净合约与批发能量均价的正价差，再乘用户分享系数。')
for model,units in {'claude':['claude.E15.v3'],'gemini':['gemini.O4.optimization_objective..v3'],'qwen':['qwen.E8.v3'],'grok':['grok.E19.v3','grok.I6.v3']}.items():
    add(d,[22,59],model,units,'组合差价在非零实际月量范围按浮动减基准费用的符号采用向下/向上系数；分支方向与除量公式一致。')
for model,units in {'claude':['claude.E31.v3'],'qwen':['qwen.E3.v3'],'kimi':['kimi.E8.v3'],'seed':['seed.E15.v3'],'grok':['grok.E8.v3']}.items():
    add(d,[24,69],model,units,'明确初期组合价格套餐不约定电量，关停约定量或使用零值等价。')
add(d,1,'gemini',[['gemini.O1.v3','gemini.O2.v3','gemini.O3.v3','gemini.O4.optimization_objective..v3']],'三种基础套餐及组合套餐的费用构成和收入汇总共同支持。')
add(d,1,'qwen',[['qwen.O1.v3','qwen.E8.v3']],'收入记录包含三种基础套餐、调平与偏差，并由组合差价公式补齐组合分支。')
add(d,7,'claude',[['claude.O9.v3','claude.I10.v3'],['claude.E19.v3','claude.I10.v3']],'售电公司单方支付公式与无约定量时上年月均量的后备口径联合覆盖。')
add(d,8,'deepseek',[['deepseek.O3.v3','deepseek.O5.v3'],['deepseek.I3.v3','deepseek.I5.v3']],'零售收入是各用户结算费用之和，历史差错的零售收入增减与批发退补相减；逐用户金额差的汇总与汇总收入差等价。')
add(d,12,'claude',[['claude.E7.v3','claude.I9.v3']],'1至12个月上限下限与自然月整数周期联合明确。')
add(d,12,'kimi',[['kimi.E7.v3','kimi.I6.v3']],'签约期限1至12个月，交易交割采用自然月。')
add(d,13,'gemini',[['gemini.E1.v3','gemini.E2.v3']],'资产与履约保障两项售电量上限同时适用。')
add(d,14,'kimi',[['kimi.E4.v3','kimi.E5.v3']],'35kV现货用户分时要求及国家豁免，并采用多电压中的最高值。')
add(d,19,'gemini',[['gemini.O1.v3','gemini.O2.v3']],'无约定量非分时/分时两分支均只按实际量计能源费用，分时另加调平，不存在约定量偏差费。')
add(d,19,'kimi',['kimi.O1.optimization_objective..v3'],'两种不约电量基础套餐均按对应实际量与价格计费；文本将偏差费限于约电量情形。')
for model,bundles in {'qwen':[['qwen.E2.v3','qwen.E9.v3'],['qwen.E2.v3','qwen.E9.v2']], 'seed':[['seed.E1.v3','seed.E16.v3']], 'grok':[['grok.E6.v3','grok.E17.v3','grok.I7.v3']]}.items():
    add(d,25,model,bundles,'价格浮动计算与不分时固定价差、煤基准价正负12%的边界由多条正确输出共同表达。')
add(d,49,'gemini',[['gemini.O5.v3','gemini.O6.v3','gemini.O7.v3','gemini.O8.v3','gemini.O9.v3']],'完整列齐中长期、日前、实时、调平、价差分摊与运营六项批发购电支出。')
add(d,49,'kimi',[['kimi.O2.v3','kimi.O3.v3','kimi.O4.v3','kimi.O5.v3','kimi.O6.v3','kimi.O7.v3']],'六项批发购电成本共同覆盖。')
for ref in [56,57,58]:
    add(d,ref,'gemini',[['gemini.O3.v3','gemini.I6.v3']],'偏差电量的上下免除带分段与超带电量乘偏差单价联合，含带内零费用。')
add(d,60,'qwen',[['qwen.E8.v3','qwen.O1.v3']],'组合最终价为基准价加组合差价，结算能源费用按约定价与实际量计算。')
add(d,65,'claude',[['claude.E27.v3','claude.E20.v3'],['claude.E27.v3','claude.O8.v3']],'0.1至0.9离散分享系数与负价差不支付的公式联合覆盖。')
add(d,71,'gemini',[['gemini.O1.v3','gemini.O2.v3']],'不约电量的两类能源账单不增加约定量偏差费。')
add(d,73,'grok',[['grok.I5.v3','grok.I2.v3']],'用户月实际量=抄见−非市场+线变损，并按全部代理用户求和作为售电公司结算量。')
add(d,76,'claude',[['claude.E13.v3','claude.O5.v3']],'用户与售电公司调平量均定义为月实际量减分时累计量；按文本月量包含应计线变损。')
add(d,76,'gemini',[['gemini.I5.v3','gemini.O8.v3']],'用户调平量定义与售电公司对其求和的等价关系共同覆盖，符号定义保留月实际量与分时累计的差。')
add(d,76,'qwen',[['qwen.E7.v3','qwen.O2.v3']],'分别给出用户与代理用户群月度调平量的差额定义。')
add(d,76,'kimi',[['kimi.O1.optimization_objective..v3','kimi.I2.v3']],'用户和售电公司两级调平量均采用含损月实际量减分时累计，按相关记录的明确文字定义。')
add(d,82,'claude',[['claude.E21.v3','claude.E22.v3','claude.E23.v3','claude.E24.v3']],'给出浮动价格的两套分时和两套非分时计算逻辑，输入分别为中长期拟合/集中交易/上月日前价格。')
add(d,84,'deepseek',[['deepseek.E5.v3','deepseek.E6.v3']],'向上承担与向下分享两个比例分别限定于0至1。')
add(d,93,'claude',['claude.O8.v3','claude.E20.v3'],'仅取正价差，非正价差返回零，分享系数为正。')
review['reviewed_documents'].append(d)
review['review_notes'].append('零售：95条GPT参照及全部正确生成版本逐条核对。没有把按9.7节执行/一般计费函数当作完整的具体分段公式；没有把不含上月后备分支的月均电量资格上限认作完整R027。R029最大销量的测算电量与实际/约定电量未自动等同。')
review['unresolved'] += [
 {'document':d,'reference':'R006','model':'qwen','unit':'qwen.O3.v3','issue':'生成说明把月均签约量直接按历史数据优先级取值，未区分已有约定电量的合同；不能确认与GPT约定量优先、仅无约定量时取上年均量一致。相同歧义影响R007/R047/R051。'},
 {'document':d,'reference':'R053','model':'gemini','unit':'gemini.O1.v3','issue':'计算说明使用月度市场化实际量，但公式写成各时段量的累加，没有说明线变损调平是否已纳入，故没有确认与完整月量公式等价。此处也可能影响其复合R001匹配，待统一复核。'},
 {'document':d,'reference':'R054','model':'gemini','unit':'gemini.O2.v3','issue':'调平价称分时交易均价而没有明确是金额/实际量的加权均价；未确认完整公式覆盖。'},
 {'document':d,'reference':'R013','model':'seed','unit':'seed.E9.v3','issue':'文本双重规模上限与参照相同，但公式只加总约定电量，无法确认无约电量套餐是否仍计入售电规模。'},
 {'document':d,'reference':'R050','model':'claude','unit':'claude.I7.v3','issue':'聚合规则本身为yes，但参数表将用户月实际量写成分时累加并被人工标no；与含损月量口径冲突。没有据此确认完整三关系复合R050，单条相关规则仍按其明确文本匹配。'},
 {'document':d,'reference':'R050','model':'kimi','unit':'kimi.I1.v3','issue':'生成的调平记录明确含线变损，但参数表的月实际量=分时累计被标no；没有确认完整R050。R076按其两个正确记录的明确含损差额定义匹配。'}]

# 现货：保留SCUC/SCED、上/下、当期/下一时段及报价/实际成本的区分。
d='shanxi_xianhuo'
equiv(d,[12,24],'同一分段能量报价乘该段中标量并求和得到运行费用；总体按机组时段加总与逐机组时段定义等价。')
equiv(d,[74,88],'同一实时市场封存日前报价、不重新价格申报且仅准许审核通过的物理边界更新。')
for model,pairs in {
'claude':{13:['claude.O7.v3'],17:['claude.O10.v3'],18:['claude.O11.v3'],22:['claude.E2.v3'],23:['claude.E2.v3'],25:['claude.O8.v3'],26:['claude.E1.v3'],27:['claude.E12.v3'],28:['claude.E13.v3'],31:['claude.E16.v3'],35:['claude.E6.v3'],36:['claude.I12.v3'],37:['claude.E8.v3'],40:['claude.E9.v3'],41:['claude.E10.v3'],44:['claude.E20.v3'],53:['claude.E26.v3'],57:['claude.E28.v3'],59:['claude.E26.v3'],76:['claude.E34.v3'],82:['claude.I4.v3'],83:['claude.E11.v3','claude.I5.v3']},
'gemini':{13:['gemini.O8.v3'],22:['gemini.I3.v3','gemini.I4.explicit_and_implicit_constraints..v3'],23:['gemini.I4.explicit_and_implicit_constraints..v3'],25:['gemini.O7.v3'],33:['gemini.E11.v3'],36:['gemini.E13.v3'],37:['gemini.E13.v3'],38:['gemini.I2.v3'],40:['gemini.E14.v3'],51:['gemini.E3.v3'],53:['gemini.E6.v3'],54:['gemini.E7.v3'],55:['gemini.E8.v3'],57:['gemini.E5.v3'],83:['gemini.I2.v3']},
'qwen':{13:['qwen.O4.v3'],25:['qwen.O5.v3'],26:['qwen.E1.v3'],27:['qwen.E5.v3'],28:['qwen.E6.v3'],33:['qwen.E2.v3'],44:['qwen.E9.v3'],83:['qwen.I4.v3']},
'deepseek':{13:['deepseek.O3.v3'],15:['deepseek.O4.v3'],22:['deepseek.E21.v3'],23:['deepseek.E22.v3'],25:['deepseek.O2.v3','deepseek.I7.v3'],26:['deepseek.E1.v3'],27:['deepseek.E2.v3'],28:['deepseek.E3.v3'],31:['deepseek.E6.v3'],33:['deepseek.E8.v3'],38:['deepseek.E23.v3'],39:['deepseek.E24.v3'],40:['deepseek.E15.v3'],41:['deepseek.E16.v3'],44:['deepseek.E19.v3']},
'kimi':{13:['kimi.O7.v3'],15:['kimi.O9.v3'],22:['kimi.E8.v3'],25:['kimi.O8.v3'],26:['kimi.E1.v3'],27:['kimi.E2.v3'],28:['kimi.E3.v3'],29:['kimi.E4.v3'],30:['kimi.E5.v3'],33:['kimi.E7.v3'],36:['kimi.E10.v3'],37:['kimi.E11.v3'],38:['kimi.I1.v3'],39:['kimi.I1.v3'],40:['kimi.E12.v3'],41:['kimi.E12.v3'],44:['kimi.E15.v3'],82:['kimi.I1.v3'],83:['kimi.I1.v3'],90:['kimi.I6.v3']},
'grok':{8:['grok.O8.v3'],13:['grok.O5.v3'],25:['grok.O4.v3'],26:['grok.E1.v3'],27:['grok.E2.v3'],28:['grok.E3.v3'],31:['grok.E4.v3'],33:['grok.E5.v3'],40:['grok.E8.v3'],41:['grok.E8.v3'],44:['grok.E11.v3'],76:['grok.E19.v3']},
'seed':{10:['seed.O7.v3'],13:['seed.O9.v3'],25:['seed.O8.v3'],26:['seed.E10.v3'],29:['seed.E13.v3'],30:['seed.E13.v3'],31:['seed.E14.v3'],32:['seed.E14.v3'],33:['seed.E15.v3'],35:['seed.E16.v3'],36:['seed.E17.v3'],37:['seed.E17.v3'],38:['seed.I5.v3'],39:['seed.I5.v3'],40:['seed.E18.v3'],49:['seed.E19.v3'],51:['seed.I1.v3'],54:['seed.E4.v3'],55:['seed.E4.v3'],67:['seed.E21.v3'],82:['seed.I4.v3'],83:['seed.I5.v3'],87:['seed.E1.v3']}
}.items():
    for ref,alternatives in pairs.items():
        add(d,ref,model,alternatives,'核对实际生成的条件、公式和参数定义；保留出清/结算场景、主体范围、时间索引与正负方向。')
for model,units in {'claude':['claude.O6.v3'],'gemini':['gemini.O6.v3'],'grok':['grok.O6.v3'],'qwen':['qwen.O3.v3'],'deepseek':['deepseek.O1.v3','deepseek.I6.v3'],'kimi':['kimi.O6.v3'],'seed':['seed.O10.v3']}.items():
    add(d,[12,24],model,units,'按分段申报能量价与对应分段中标量求和计算运行成本；MW与MWh按时段时长的统一换算不改变该规则。')
add(d,27,'kimi',[['kimi.E1.v3','kimi.E2.v1']],'以负荷平衡式代入总开机上限减实际出力的备用表达式，可还原净负荷加正备用需求的容量不等式。')
add(d,28,'kimi',[['kimi.E1.v3','kimi.E3.v2']],'以负荷平衡式代入总实际出力减开机下限的备用表达式，可还原净负荷减负备用需求的下限不等式。')
add(d,27,'grok',[['grok.E1.v3','grok.E2.v2','grok.E5.v3']],'停机出力为零，故带开机状态的余量求和结合系统平衡式等价于净负荷加正备用容量要求。')
add(d,33,'claude',[['claude.E3.v3','claude.E4.v3']],'SCUC二元开机上下界与SCED停机机组两限均零的等价实现分别明确。')
add(d,35,'deepseek',[['deepseek.E11.v3','deepseek.E12.v3']],'分别核对SCED相邻时段上、下爬坡两个方向。')
for ref in [38,39]:
    add(d,ref,'claude',[['claude.E11.v3','claude.I4.v3'],['claude.I5.v3','claude.I4.v3']],'0/1状态、启动/停机互斥及状态差等于启动减停机，共同唯一确定0至1/1至0转换。')
for ref in [82,83]:
    add(d,ref,'deepseek',[['deepseek.E23.v3','deepseek.E24.v3']],'两个0/1转换的乘积定义蕴含互斥及状态差恒等式。')
for ref,pairs in {
42:{'claude':'claude.E18.v3','qwen':'qwen.E7.v3','deepseek':'deepseek.E17.v3','kimi':'kimi.E13.v3'},
43:{'claude':'claude.E19.v3','qwen':'qwen.E8.v3','deepseek':'deepseek.E18.v3','kimi':'kimi.E14.v3'}}.items():
    for model,unit in pairs.items():
        add(d,ref,model,[unit],'相同GSF机组/联络线注入与母线负荷合成潮流，施加双向输送限额。将正负松弛放在潮流表达式内或边界上，对物理潮流的可行投影及最小非负松弛罚额等价。')
add(d,61,'claude',[['claude.E27.v3','claude.E20.v3']],'报量报价的申报段数3至10与新能源非负且不超预测出力两部分共同覆盖。')
add(d,67,'claude',[['claude.E22.v3','claude.E23.v3']],'公告必开、必停时段分别固定为开机和停机。')
add(d,86,'seed',[['seed.E1.v3','seed.I6.v3']],'首段起于分时运行下限最小值、末段止于可调上限，并由段间首尾相接规则补齐连续性。')
for model,bundles in {
'claude':[['claude.E20.v3','claude.E1.v3','claude.E12.v3','claude.E13.v3','claude.E18.v3','claude.E19.v3']],
'qwen':[['qwen.E9.v3','qwen.E1.v3','qwen.E5.v3','qwen.E6.v3','qwen.E7.v3','qwen.E8.v3']],
'deepseek':[['deepseek.E19.v3','deepseek.E1.v3','deepseek.E2.v3','deepseek.E3.v3','deepseek.E17.v3','deepseek.E18.v3']],
'kimi':[['kimi.E15.v3','kimi.E1.v3','kimi.E2.v3','kimi.E3.v3','kimi.E13.v3','kimi.E14.v3'],['kimi.E15.v3','kimi.E1.v3','kimi.E2.v3','kimi.E3.v2','kimi.E13.v3','kimi.E14.v3']],
'grok':[['grok.E11.v3','grok.E1.v3','grok.E2.v3','grok.E3.v3','grok.E9.v3','grok.E10.v3'],['grok.E11.v3','grok.E1.v3','grok.E2.v2','grok.E5.v3','grok.E3.v3','grok.E9.v3','grok.E10.v3']]}.items():
    add(d,89,model,bundles,'新能源预测上限与系统电力平衡、备用及线路/断面约束在同一出清模型中同时施加。')
add(d,90,'claude',[['claude.E30.v3','claude.I17.v3']],'供热机组受热工上下限，供热燃气还明确供热下限；范围按供热工况解释，包括供热/背压机组，而非非供热燃气。')
add(d,92,'claude',[['claude.I15.v3','claude.I16.v3']],'抽蓄单机和独立储能均给出充/放电0-1互斥及状态联动功率上界。')
add(d,93,'kimi',[['kimi.I4.v3','kimi.I5.v3']],'含充放电效率的逐时SOC能量守恒与SOC上下限共同覆盖；将时段功率乘时长换成电量后递推等价。')
review['reviewed_documents'].append(d)
review['review_notes'].append('现货：98条GPT参照及全部正确生成版本已逐条阅读。系统SCED旋转备用的当期界限不与SCUC下一时段界限互换；完整分区上下旋转备用仅在所列适用场景均被表达时计入。种类相似但缺少批准例外、结算量资格、供热分支或5分钟均价的记录视为partial，不以笼统公式补全。')
review['unresolved'] += [
 {'document':d,'reference':'R034','model':'multiple','issue':'GPT下爬坡停机项取前一时段最小出力，其他正确SCUC版本一般取当期最小出力；在五时段下限可变化时不等价。没有用人工作者解释中“相邻下限相同或已对齐”假设强行计为匹配。'},
 {'document':d,'reference':'R041','model':'gemini','unit':'gemini.E14.v3','issue':'停机次数公式复用启动上限N_start_max，第三轮参数表又区分最大启动与最大停机次数；无法确认是否允许两上限不同。未确认R041。'},
 {'document':d,'reference':'R080','model':'claude','unit':'claude.I13.v3','issue':'GPT指定最小停机参数72h、下次最小在线参数24h并取消补偿；Claude给>=72/<=24且将C_U置零，参数/实际连续时长及启动成本/补偿指代不够确定。未计完整覆盖。'},
 {'document':d,'reference':'R086','model':'claude','unit':'claude.I14.v3','issue':'首段起点等于每个时段的最小出力，而GPT取所有分时下限的最小值；只有各时段下限相同时等价。未假设该条件。'},
 {'document':d,'reference':'R027','model':'seed','unit':'seed.E11.v3','issue':'正备用公式仅增加联络线外送量，没有扣减输入量；未假设山西所有联络线均外送。相同问题影响E12对R028的覆盖。'}]

# 跨册核查：计数单位仍为同一市场参照语义规则；跨册证据可构成AND组合。
def cross(ref,model,bundles,reason,valid_rounds=None):
    for bundle in bundles:
        for uid in bundle:
            doc,unit=uid.split('::')
            assert any(u['id']==unit and u['model']==model for u in DATA[doc]['units']),uid
    entry={'reference':ref,'model':model,'alternatives':bundles,'reason':reason}
    if valid_rounds is not None:entry['valid_rounds']=valid_rounds
    review['matches'].append(entry)

for model,unit in {'claude':'claude.E6.v3','gemini':'gemini.E3.explicit_and_implicit_constraints..v3','deepseek':'deepseek.E26.v3','seed':'seed.E3.v3'}.items():
    cross('shanxi_xianhuo::R076',model,[[f'shanxi_jiesuan::{unit}']],'结算册同一二级限价机制明确给出两市用户侧96点均价同时超限、上限除均价的两比例及取较小值，完整支持现货参照。')
for model,unit in {'claude':'claude.O13.v3','deepseek':'deepseek.O8.v3','kimi':'kimi.O8.v3'}.items():
    cross('shanxi_xianhuo::R017',model,[[f'shanxi_jiesuan::{unit}']],'同一新能源预测/申报与实际上网量偏差导致超额收益回收，结算册给出了允许偏差范围与回收背景。')
for model,bundle in {
'claude':['claude.O11.v3','claude.O12.v3','claude.E15.v3','claude.E16.v3','claude.E17.v3'],
'deepseek':['deepseek.O5.v3','deepseek.E35.v3','deepseek.E12.v3','deepseek.E14.v3']}.items():
    cross('shanxi_xianhuo::R016',model,[[f'shanxi_jiesuan::{u}' for u in bundle]],'费用类别、未合格新能源按扣省间现货净月上网量1.2倍、独立储能豁免及燃气供热上下分支共同覆盖；各类别按自身规则解释权重。')
for model,bundle in {
'claude':['claude.O11.v3','claude.O12.v3','claude.E15.v3','claude.E16.v3','claude.E17.v3','claude.E18.v3'],
'deepseek':['deepseek.O5.v3','deepseek.E35.v3','deepseek.E12.v3','deepseek.E14.v3','deepseek.E15.v3'],
'grok':['grok.E4.v3','grok.E6.v3','grok.E7.v3','grok.E11.v3']}.items():
    cross('shanxi_xianhuo::R097',model,[[f'shanxi_jiesuan::{u}' for u in bundle]],'结算册分别规定燃气及其中长期资格/供热分支、独立储能、抽蓄、涉网试验状态对各项费用资格和权重的影响，支持按主体属性分类处理。')
for ref,unit in {33:'gemini.I1.v3',35:'gemini.I2.v3',36:'gemini.I4.v3',37:'gemini.I4.v3',38:'gemini.I3.v3',39:'gemini.I3.v3',82:'gemini.I3.v3',83:'gemini.I3.v3'}.items():
    cross(f'shanxi_xianhuo::R{ref:03}','gemini',[[f'shanxi_jiesuan::{unit}']],'结算册中的正确物理约束表达相同机组运行条件；按实际出力/计划出力及开停动作定义核对，未将结算条款本身替代为物理公式。')
for ref,unit in {35:'seed.I3.v3',36:'seed.I4.v3',37:'seed.I4.v3'}.items():
    cross(f'shanxi_xianhuo::R{ref:03}','seed',[[f'shanxi_jiesuan::{unit}']],'同一山西机组的正确相邻时段爬坡或最短连续开停约束，公式经时间单位对应后等价。')

# 参数审查后的局部修订：同一生成正文不自动代表跨轮相同结算语义。
for entry in review['matches']:
    if entry['reference']=='shanxi_tiaopin::R001' and entry['model']=='grok':
        entry['valid_rounds']=[2]
        entry['reason']='三轮正文相同，但仅第二轮结算价参数明确按各主体自身申报价结算；第一轮仅有时段价，第三轮该参数为待修正，故仅确认第二轮。'
cross('shanxi_tiaopin::R012','grok',[[f'shanxi_tiaopin::{u}'] for u in ['grok.O1.v3','grok.E9.v3','grok.I8.v3']],'第二轮参数将该结算价明确定义为中标主体自己的申报价，与收益公式联合支持按报价结算；其他轮不确认。',[2])
cross('shanxi_lingshou::R083','kimi',[['shanxi_lingshou::kimi.E2.v3']],'第二、三轮参数明确价差固定且不区分时段/用户，同一价差边界约束因此也支持统一时段价差；第一轮参数仍带时段维度，未确认。',[2,3])

# 文字/公式或者参数口径尚有真实冲突，相关复合项不进入确认分子。
review['matches']=[m for m in review['matches'] if not (
    (m['reference']=='shanxi_lingshou::R001' and m['model'] in ['gemini','kimi']) or
    (m['reference']=='shanxi_lingshou::R019' and m['model'] in ['gemini','kimi']) or
    (m['reference']=='shanxi_lingshou::R053' and m['model']=='kimi'))]
review['unresolved'] += [
 {'document':'shanxi_tiaopin','reference':'R001','model':'grok','rounds':[1,3],'units':['grok.O1.v3','grok.E9.v3','grok.I8.v3'],'issue':'结算价第1轮仅是时段价、第3轮参数为待修正；不能从人工理由补入按主体自身报价的定义。对应按报价收益R012亦仅确认第2轮。'},
 {'document':'shanxi_lingshou','reference':'R053','model':'kimi','unit':'kimi.O1.optimization_objective..v3','issue':'非分时部分使用Q_actual月量，但参数将其定义成分时累加并标no；同记录另用Q_monthly定义含损调平，符号口径未统一。R053及依赖该分支的R001/R019不计确认覆盖。分时部分明确写出的含损调平公式按自身定义核对。'},
 {'document':'shanxi_xianhuo','reference':'R007','model':'gemini','unit':'gemini.O4.optimization_objective..v3','issue':'描述称供热期强制调用供热机组不参与补偿，计算说明又称不参与费用回收；与GPT的免回收情形存在文字冲突，未确认完整补偿规则覆盖。'}]
review['gpt_self_round_exclusions']=[]
review['review_notes'] += [
 '四册全部308条GPT第三轮正确参照与全部人工yes生成内容版本已逐条阅读，参数表三轮差异均已核查。没有将变量/参数单列为新增统计单位；同一正确记录只在对应轮次存在人工yes实例时可用于确认。',
 '参数跨轮变动大多是变量/参数类型、符号名或已有正文限制的重述；GPT各原有规则正文已包含相应离散域/限制，未发现必须排除的GPT自匹配。Grok调频收益结算价的实质变化与Kimi固定价差说明的变化已用valid_rounds限制。',
 '跨册没有额外合并GPT参照。调频册SCED预留量在参数中明确为初期装机5%，现货册描述一般中标调频容量预留；结算册与零售册的发电收入/用户购电支出主体不同，均保留为不同规则。相似主题及一般/特定规则不作等价合并。',
 '未确认项不计入确认分子；明确少条件的partial亦不计。记录中的人工yes判断保持原样，本文件是对相对GPT语义覆盖的独立助手核对，不声称为新增人工专家标注。',
 '最终固定参照分母：308条原始正确参照，9项重复合并（调频1、结算3、零售3、现货2），共299条语义参照。'
]
review['review_status']='completed'
review['reference_count_before_deduplication']=308
review['reference_count_after_deduplication']=299
review['reviewed_unique_content_versions']={doc:len(DATA[doc]['units']) for doc in review['reviewed_documents']}

if __name__ == '__main__':
    (BASE/'shanxi_review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2))
    print('documents',review['reviewed_documents'],'matches',len(review['matches']))
