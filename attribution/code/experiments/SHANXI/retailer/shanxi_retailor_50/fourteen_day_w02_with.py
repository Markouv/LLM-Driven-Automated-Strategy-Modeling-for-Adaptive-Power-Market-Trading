"""Kov: week 02 WITH, fifty manually specified one-shot proposals.

Every entry below is an authored final decision, not a candidate or a rule for
choosing a policy. This file does not inspect scores, fit parameters, or solve.
The shared fragments only expand the explicitly specified arithmetic into each
self-contained proposal. All centres are estimated from the supplied past days.
"""
from record_fourteen_day_proposals import record

BRANCH = 'with_attribution'
WEEK = 2

PREFIX = '''
n = len(hf)
shrink = n / (n + 4.0)
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0
residual = ha - hf
load_hour_mean = ratio.mean(axis=0)
da_hour_mean = residual[:, :, 2].mean(axis=0)
outcomes = np.repeat(current[None], n + 1, axis=0)
'''

SUFFIX = '''
outcomes[1:, :, 0] = np.maximum(0.0, current[None, :, 0] * (1.0 + load_center + ratio - load_hour_mean))
outcomes[1:, :, 2] = current[None, :, 2] + da_center + residual[:, :, 2] - da_hour_mean
weights = np.r_[0.25, np.full(n, 0.75 / n)]
return expected_cap(current, upper, outcomes, weights=weights)
'''

METHOD = ('；具体改为同日配对的负荷比率与日前价格残差内部情景，去除逐小时样本均值后加入下述收缩中心，'
          '保留25%原预测情景、其余历史日等权，使用全部已提供历史并以n/(n+4)收缩中心。'
          '两段仍为2000元且各半，外部upper不变；无历史返回fixed。'
          '六日不足以确认未来持续性，归因仅为本窗口固定模型输入敏感性而非可兑现收益；'
          '未调用求解器或查看留后结果。')

# Values are (case-specific observed evidence and reasoning, explicit arithmetic).
CASES = {
1: ('001负荷与日前共同不确定性；六日负荷归因16078元、日前19275元、长协432元；'
    '负荷日比率0.999—1.019，日前块残差5.9/-15.8/-4.2/6.1，只有局部时段方向明显。'
    '负荷用半强度全局中心，日前用半强度六小时块中心，保留联合残差分散而不放大长协微小误差', '''
load_center = 0.5 * shrink * ratio.mean()
da_center = 0.5 * shrink * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6)
'''),
2: ('002低偏差仍有数量尾部成本；负荷归因22941元、日前20658元、长协15元，负荷比率标准差0.036但均值偏差很小；'
    '日前日均误差正负交替，过量成本17281元。两中心都只取四分之一强度全局均值，重点加入联合离散度', '''
load_center = 0.25 * shrink * ratio.mean()
da_center = 0.25 * shrink * residual[:, :, 2].mean()
'''),
3: ('003数量误差比长协更具经济影响；负荷归因31266元、日前24268元、长协243元，过量成本27326元；'
    '负荷日均误差多数偏负但末日转正，日前日均也反复。负荷半强度全局收缩、日前四分之一全局收缩，保留样本上下尾', '''
load_center = 0.5 * shrink * ratio.mean()
da_center = 0.25 * shrink * residual[:, :, 2].mean()
'''),
4: ('004不让单日负荷正偏主导中心；日负荷比率多数1.002附近，仅一天1.021，归因负荷21912元、日前18194元；'
    '长协归因-1103元不能解释为过度校准，当前代码本来固定。负荷中心取每日均比率的中位数并半收缩，日前四分之一全局中心', '''
load_center = 0.5 * shrink * np.median(ratio.mean(axis=1))
da_center = 0.25 * shrink * residual[:, :, 2].mean()
'''),
5: ('005负荷末段偏低但不外推趋势；末三日负荷比率0.994/0.988/0.983，六日归因负荷31157元、日前24021元；'
    '日前块残差10.0/-9.1/7.0/10.2、日均多为正。用全窗口收缩负荷中心及半强度日前块中心，保留全部六日而非仅追末日', '''
load_center = shrink * ratio.mean()
da_center = 0.5 * shrink * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6)
'''),
6: ('006均值方向不稳定而负荷尾部损失突出；负荷归因29620元、日前22190元，负荷日比率0.989—1.018，过量成本23934元；'
    '日前日均从-9.96到10.14反转。负荷半强度全局中心、日前四分之一中心，并保留同日误差关联', '''
load_center = 0.5 * shrink * ratio.mean()
da_center = 0.25 * shrink * residual[:, :, 2].mean()
'''),
7: ('007日前平均偏差不足以支持方向修正；日前预测减实际仅0.18元但归因21824元，负荷归因25173元、长协47元；'
    '负荷日比率近中性略高，设半强度全局负荷中心，日前中心固定零而仍保留逐日波动', '''
load_center = 0.5 * shrink * ratio.mean()
da_center = 0.0
'''),
8: ('008双变量波动大于系统偏移；负荷偏差-0.23MW、日前-0.47元，负荷归因28309元、日前23336元；'
    '过量成本24325元且日前每日符号变化，长协负贡献不代表已有校准过量。负荷四分之一全局中心、日前零中心保留联合方差', '''
load_center = 0.25 * shrink * ratio.mean()
da_center = 0.0
'''),
9: ('009日前后四日日均残差为负但早两日相反；六日日前归因16772元、负荷20806元、长协1元，负荷平均近中性；'
    '用半强度全窗口日前中心，不把四日连负当作永久过程，负荷只四分之一中心且保留负荷离散度', '''
load_center = 0.25 * shrink * ratio.mean()
da_center = 0.5 * shrink * residual[:, :, 2].mean()
'''),
10: ('010日前方向错误的经济影响较大；日前归因33950元、负荷21768元、长协5元，最后两日日前贡献各逾万元但日均误差不同号；'
     '负荷比率多略高于1，选半强度负荷全局中心和四分之一日前全局中心，避免按高损失日直接平移价格', '''
load_center = 0.5 * shrink * ratio.mean()
da_center = 0.25 * shrink * residual[:, :, 2].mean()
'''),
}

CASES.update({
11: ('011负荷时段差异需平滑表示；负荷归因35577元、日前20526元，过量成本33189元；'
     '负荷块残差-2.7/0.7/-1.8/2.1并非全日同向。用半强度负荷比率块中心与四分之一日前全局中心，避免仅据一日13701元日前贡献追逐偏差', '''
load_center = 0.5 * shrink * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6)
da_center = 0.25 * shrink * residual[:, :, 2].mean()
'''),
12: ('012负荷连续五日略高于预测；日比率末五天1.005—1.010、负荷归因23030元，日前归因19454元但均值偏差仅-0.08元；'
     '采用全强度但按历史长度收缩的全局负荷中心，日前用零中心残差情景，长协-1130元不用于断言过度校准', '''
load_center = shrink * ratio.mean()
da_center = 0.0
'''),
13: ('013负荷离散度需显式纳入；负荷比率标准差0.043而均值偏差仅-0.13MW，负荷归因30269元、日前19051元、长协18元；'
     '日前前三日与后三日符号相反。两中心均用四分之一全局收缩，保留配对残差而不以最近三日推断持续抬价', '''
load_center = 0.25 * shrink * ratio.mean()
da_center = 0.25 * shrink * residual[:, :, 2].mean()
'''),
14: ('014日前下偏有重复证据；六日日前实际减预测为0.55/-2.04/-4.80/-0.53/-7.67/-10.66且四块均为负；'
     '日前归因19485元、负荷30740元。日前采用全局均值长度收缩，负荷近无偏只四分之一中心，保留离散度且不外推负偏继续加速', '''
load_center = 0.25 * shrink * ratio.mean()
da_center = shrink * residual[:, :, 2].mean()
'''),
15: ('015负荷各时段平均均略低于预测；负荷块残差约-0.6/-0.8/-0.3/-0.7，归因30753元、过量成本27503元；'
     '日前归因19509元但日均正负反复。采用收缩全局负荷比率中心、四分之一日前中心及配对残差，保留末日负荷回到中性的不确定性', '''
load_center = shrink * ratio.mean()
da_center = 0.25 * shrink * residual[:, :, 2].mean()
'''),
16: ('016日前晚段偏低值得有限建模；日前归因30270元高于负荷17607元，晚六小时残差-15.4而其他块0.3—4.1；'
     '日均大负值主要在一日，故日前只半强度块平滑，负荷五日日均为正但幅度小，用半强度全局中心', '''
load_center = 0.5 * shrink * ratio.mean()
da_center = 0.5 * shrink * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6)
'''),
17: ('017日前波动和负荷波动均有货币影响；归因日前38687元、负荷32047元，价差错向日小时数1/7/5/3/1/5；'
     '日前块残差-9.4/-5.0/5.4/-5.1，负荷日比率反复。用半强度日前块中心、四分之一负荷全局中心，避免把长协负贡献解释成已有校准错误', '''
load_center = 0.25 * shrink * ratio.mean()
da_center = 0.5 * shrink * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6)
'''),
18: ('018负荷正均值不能掩盖低负荷日风险；归因负荷38764元、日前23695元，负荷比率有1.022也有0.988，过量成本36266元；'
     '负荷中心仅半强度全局收缩，日前四分之一全局收缩，联合情景保留低负荷日而不机械提高全部申报量', '''
load_center = 0.5 * shrink * ratio.mean()
da_center = 0.25 * shrink * residual[:, :, 2].mean()
'''),
19: ('019日前五天日均高于预测；日前日均末五日1.33—10.14元，归因24480元，负荷归因28666元；'
     '采用长度收缩的全局日前中心、半强度负荷中心。长协1522元贡献几乎全在一日，不据此做普遍长协平移', '''
load_center = 0.5 * shrink * ratio.mean()
da_center = shrink * residual[:, :, 2].mean()
'''),
20: ('020负荷和日前弱偏移均需收缩；负荷归因25073元、日前19056元，负荷日比率0.993—1.009；'
     '日前日均-13.29与5.80并存，三个块略负而晚块近零。两变量用半强度全局中心并保留配对残差，长协255元不足以支持复杂阈值报价', '''
load_center = 0.5 * shrink * ratio.mean()
da_center = 0.5 * shrink * residual[:, :, 2].mean()
'''),
})

CASES.update({
21: ('021数量误差为主要贡献来源；负荷归因20818元、日前13064元、长协7元；日负荷比率近1但一次达1.018，过量成本16977元；'
     '负荷使用半强度日均比率中位数，减少单日牵引，日前四分之一全局中心并纳入配对价格波动', '''
load_center = 0.5 * shrink * np.median(ratio.mean(axis=1))
da_center = 0.25 * shrink * residual[:, :, 2].mean()
'''),
22: ('022日前早段正偏随后翻转；前三日日前日均13.01/8.02/7.62、末日-10.25，日前归因27413元、负荷22338元；'
     '不外推早三日偏高或末日偏低，只给四分之一日前全局中心及半强度负荷中心，保留联合离散度', '''
load_center = 0.5 * shrink * ratio.mean()
da_center = 0.25 * shrink * residual[:, :, 2].mean()
'''),
23: ('023负荷偏低与日前时段差异并存；负荷归因30078元、日前16641元、长协0元，过量成本25891元；'
     '负荷负均值受-3.31MW单日影响较大，故仅半强度全局收缩；日前块残差-7.6/6.7/-4.6/5.9用半强度块中心，不以接近零全日均值抹去时段差别', '''
load_center = 0.5 * shrink * ratio.mean()
da_center = 0.5 * shrink * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6)
'''),
24: ('024小负荷均偏下仍有尾部成本；负荷比率大多略高于1、归因24779元，日前归因22987元但日均从-12.15到12.90；'
     '负荷半强度全局中心，日前四分之一全局中心；长协1054元集中于一日，保留原长协预测而不建立全日偏移', '''
load_center = 0.5 * shrink * ratio.mean()
da_center = 0.25 * shrink * residual[:, :, 2].mean()
'''),
25: ('025负荷方差主导于偏差；负荷比率标准差0.039、平均误差仅-0.28MW，归因28679元，日前15436元；'
     '负荷日均正负两端都有、日前均值也无稳定方向。两中心只四分之一全局收缩，保留同日残差关联与零误差锚点', '''
load_center = 0.25 * shrink * ratio.mean()
da_center = 0.25 * shrink * residual[:, :, 2].mean()
'''),
26: ('026日前负偏有五日重复证据；实际减预测五日为负，一日5.40元为正，日前归因12877元、负荷29746元；'
     '采用长度收缩的日前全局中心，不跟随单日-10.59元；负荷平均很小，四分之一中心并保留其0.031比率标准差', '''
load_center = 0.25 * shrink * ratio.mean()
da_center = shrink * residual[:, :, 2].mean()
'''),
27: ('027长协低MAE也有局部经济敏感性；长协MAE0.95元但归因8897元，第四日9626元、第五日-732元；'
     '负荷归因25950元、日前31747元。显式加入与负荷和日前同日配对的长协残差，长协中心仅四分之一全局收缩；'
     '负荷半强度、日前四分之一全局中心，不据一次大归因强行改报价阈值', '''
load_center = 0.5 * shrink * ratio.mean()
da_center = 0.25 * shrink * residual[:, :, 2].mean()
outcomes[1:, :, 1] = current[None, :, 1] + residual[:, :, 1] - residual[:, :, 1].mean(axis=0) + 0.25 * shrink * residual[:, :, 1].mean()
'''),
28: ('028负荷超额成本值得显式分散；负荷归因34929元、日前17902元，过量成本30728元，负荷日比率0.988—1.011；'
     '负荷方向反复，用半强度全局中心并保留低尾情景；日前近零均值只四分之一中心。长协-719元本身不支持逆向补偿', '''
load_center = 0.5 * shrink * ratio.mean()
da_center = 0.25 * shrink * residual[:, :, 2].mean()
'''),
29: ('029日前分时误差比其全日均值更有信息；日前块残差8.4/-3.6/6.1/-6.2，归因21256元高于负荷16947元；'
     '负荷预测均偏仅0.03MW，中心设零但保留散布；日前用半强度块中心，长协664元局部贡献不足以支撑额外报价规则', '''
load_center = 0.0
da_center = 0.5 * shrink * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6)
'''),
30: ('030日前四块平均均略低于预测；块残差-2.5/-2.5/-6.7/-1.2，日前归因16482元、负荷27653元；'
     '负荷日比率多数近1、单日0.988，不强化单日偏低。负荷四分之一全局中心、日前半强度全局中心并保留价格正负波动', '''
load_center = 0.25 * shrink * ratio.mean()
da_center = 0.5 * shrink * residual[:, :, 2].mean()
'''),
})

CASES.update({
31: ('031日前日均高于预测出现五次；首日-11.17元后五日2.72—8.91元，日前归因18199元、负荷31440元；'
     '用全历史长度收缩的日前全局中心，保留首日反向误差而不外推单向上升；负荷半强度全局中心及联合残差表示25715元过量成本所反映的数量敏感性', '''
load_center = 0.5 * shrink * ratio.mean()
da_center = shrink * residual[:, :, 2].mean()
'''),
32: ('032两类误差贡献接近而平均偏差弱；负荷归因27671元、日前28620元，日前预测减实际-0.35元，日均正负往返；'
     '负荷比率0.991—1.012，用四分之一全局中心；日前中心置零但保留同日分散。长协636元主要一次出现，不据此拟合定向长协补偿', '''
load_center = 0.25 * shrink * ratio.mean()
da_center = 0.0
'''),
33: ('033负荷高比率集中最后两日；前四日日比率0.998—1.003、末两日1.014/1.013，归因负荷20932元、日前22557元；'
     '负荷采用半强度日均比率中位数，减少对末两日变化的外推；日前日均四日为正，半强度全局中心并保留末日负向场景', '''
load_center = 0.5 * shrink * np.median(ratio.mean(axis=1))
da_center = 0.5 * shrink * residual[:, :, 2].mean()
'''),
34: ('034日前后四日偏高但六日不足以确认新水平；日均-7.07/-2.09/4.06/14.45/7.07/14.94，归因日前20458元、负荷26143元；'
     '日前仅半强度全局收缩而不采用末日幅度，负荷半强度中心。长协-1857元只是输入交互下的负贡献，当前仍为固定策略', '''
load_center = 0.5 * shrink * ratio.mean()
da_center = 0.5 * shrink * residual[:, :, 2].mean()
'''),
35: ('035负荷近零偏移下仍有超额成本；负荷归因28894元、过量成本23466元；日前归因16795元，块残差2.1/-5.2/-6.7/0.6；'
     '负荷四分之一全局中心、日前半强度六小时块中心，保留日内差别并防止仅末日-10.47元决定全日价格', '''
load_center = 0.25 * shrink * ratio.mean()
da_center = 0.5 * shrink * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6)
'''),
36: ('036日前错误方向的经济影响超过负荷；归因日前26366元、负荷18554元、长协572元，错向小时两天各6小时；'
     '负荷中间四日比率略高、日前日均四负两正。两中心用半强度全局收缩并保留联合波动，不让单日长协归因驱动全面校准', '''
load_center = 0.5 * shrink * ratio.mean()
da_center = 0.5 * shrink * residual[:, :, 2].mean()
'''),
37: ('037高日前离散与分时结构同时可见；日前MAE27.67元、归因26364元，四块残差-5.1/11.9/-9.9/-9.1；'
     '负荷归因28141元、首块负残差-2.9MW而次块1.0MW。两变量均采用半强度六小时块中心，保留每天配对残差，不把全日负偏扩展到所有小时', '''
load_center = 0.5 * shrink * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6)
da_center = 0.5 * shrink * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6)
'''),
38: ('038稳定均值证据较弱；负荷归因30000元、日前21211元，负荷均偏-0.08MW、比率在0.993—1.009间反复；'
     '日前先负后正而日均总体小，两中心只四分之一全局收缩；长协-1009元不当作可通过逆向修正兑现的收益', '''
load_center = 0.25 * shrink * ratio.mean()
da_center = 0.25 * shrink * residual[:, :, 2].mean()
'''),
39: ('039负荷六日均低于预测具有重复证据；日比率0.987—0.996，负荷归因46493元且过量成本42942元；'
     '负荷使用按历史长度收缩的全局中心。日前归因43718元但31295元集中末日，故日前中心仅四分之一全局收缩并保留整组残差，避免把单日冲击当普遍趋势', '''
load_center = shrink * ratio.mean()
da_center = 0.25 * shrink * residual[:, :, 2].mean()
'''),
40: ('040日前残差双向且货币贡献较大；日前归因24421元、负荷18978元，日前末两日日均13.94/-11.00反向；'
     '负荷比率多数略高而一日1.016，采用半强度日均比率中位数；日前四分之一全局中心，并保留配对不确定性而不依赖最近一天', '''
load_center = 0.5 * shrink * np.median(ratio.mean(axis=1))
da_center = 0.25 * shrink * residual[:, :, 2].mean()
'''),
})

CASES.update({
41: ('041日前多日偏高且后半日更明显；日前日均五正一负，块残差2.3/-4.7/14.3/7.9，归因12520元；'
     '负荷归因24029元、比率标准差0.028但平均近中性。负荷四分之一全局中心，日前半强度块中心，保留反向的第二块与负误差日', '''
load_center = 0.25 * shrink * ratio.mean()
da_center = 0.5 * shrink * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6)
'''),
42: ('042负荷均偏受一次低负荷日明显影响；第五日实际减预测-4.26MW、日比率0.980，其余在0.994—1.006；'
     '负荷归因33122元、日前17429元且日前总体几乎无偏。负荷半强度日均比率中位数，日前零中心，仍通过全部残差保留该低尾观察', '''
load_center = 0.5 * shrink * np.median(ratio.mean(axis=1))
da_center = 0.0
'''),
43: ('043两变量平均偏移弱而尾部决策敏感；负荷归因24730元、日前21133元、长协7元，负荷日均先负后正；'
     '日前均偏仅0.05元，使用零日前中心及四分之一负荷全局中心，保留联合波动但不认定后三日负荷上偏会持续', '''
load_center = 0.25 * shrink * ratio.mean()
da_center = 0.0
'''),
44: ('044日前上偏获得多日和分块双重支持；日前日均五正一负，四块实际减预测均为正2.5—6.2元，归因22506元；'
     '采用长度收缩的日前全局中心，负荷归因27647元但方向反复，负荷只半强度全局中心并保留上下尾', '''
load_center = 0.5 * shrink * ratio.mean()
da_center = shrink * residual[:, :, 2].mean()
'''),
45: ('045数量误差的货币影响更重复；负荷归因30304元、过量成本27438元，日前15604元大多来自前两日；'
     '负荷第三块残差-2.5MW而第二块1.0MW，采用半强度块中心；日前仅四分之一全局中心与残差分散，不由前两日集中损失推断后续价格偏移', '''
load_center = 0.5 * shrink * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6)
da_center = 0.25 * shrink * residual[:, :, 2].mean()
'''),
46: ('046日前不确定性的货币影响突出；日前归因30594元、负荷23276元，日前日均五负一正但平均仅-1.02元；'
     '日前半强度全局中心，负荷均偏0.04MW近零故中心为零但保留0.029比率标准差。长协负贡献不用于推断错误校准', '''
load_center = 0.0
da_center = 0.5 * shrink * residual[:, :, 2].mean()
'''),
47: ('047负荷方向转变不宜追逐；前三个负负荷日与末两日正值并存，负荷归因26547元、日前13312元；'
     '日前平均残差仅0.14元，设零中心保留分散；负荷四分之一全局中心，低尾样本仍参与以表示20507元过量成本下的数量不确定性', '''
load_center = 0.25 * shrink * ratio.mean()
da_center = 0.0
'''),
48: ('048负荷偏低重复出现但也有反向日；负荷日均四负两正、最小比率0.986，负荷归因33067元、过量成本28810元；'
     '负荷半强度全局中心，日前归因17629元且正负日数各半，日前仅四分之一全局中心，保留同日残差而非确定性减量', '''
load_center = 0.5 * shrink * ratio.mean()
da_center = 0.25 * shrink * residual[:, :, 2].mean()
'''),
49: ('049负荷低于预测有五日连续证据；首日比率1.011随后0.992—0.998，负荷归因28560元；'
     '负荷采用全窗口长度收缩中心并保留首日反向样本。日前归因35754元但日均符号反复且局部贡献集中，日前只四分之一全局中心与配对分散', '''
load_center = shrink * ratio.mean()
da_center = 0.25 * shrink * residual[:, :, 2].mean()
'''),
50: ('050长协MAE升高不等于主要货币损失；末三日长协实际减预测3.33/3.94/3.90元，但六日长协归因仅4元，负荷27157元、日前26979元；'
     '优先负荷和日前联合残差，负荷半强度全局中心、日前四分之一全局中心，长协保持原预测；不由三日变化假定永久漂移，也不把MAE直接当经济权重', '''
load_center = 0.5 * shrink * ratio.mean()
da_center = 0.25 * shrink * residual[:, :, 2].mean()
'''),
})

def submit(ids):
    for sid in ids:
        evidence, arithmetic = CASES[sid]
        record(BRANCH, WEEK, sid, evidence + METHOD,
               body=PREFIX + arithmetic + SUFFIX, source_kind='previous_strategy.py')

if __name__ == '__main__':
    submit(sorted(CASES))
