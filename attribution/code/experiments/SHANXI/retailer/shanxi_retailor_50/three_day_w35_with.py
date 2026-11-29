"""Week 35 WITH: explicitly authored case decisions, without strategy search."""
import argparse
from record_three_day_proposals import record

CASES = {
    1: dict(
        evidence='负荷分块校准小幅增强；本案1天负荷预测高估10.67MW、实际预测比0.9446且比值标准差0.0051，四个6小时块均高估；固定模型负荷贡献58747元、当前输入敏感性3520元，实际超额成本8856元。继承已部署代码，将负荷分块中心系数0.75增至0.85，保留原始情景55%及原离散度；1天不能证明跨日偏差，校准数值仍由运行前7天确定。',
        edits=[('1.+.75*(rb[None]-1.)','1.+.85*(rb[None]-1.)')]),
    2: dict(
        evidence='提高日前价分块偏差响应；本案1天日前价实际减预测均值25.49元，四块均为正18.48至37.40元，价差方向错4小时；固定模型日前价贡献9037元、当前输入敏感性8486元。已部署负荷校准较强且24小时负荷均低估，先将日前价分块中心0.40增至0.55，保留负荷及联合残差结构；仅1天支持温和调整，不把货币反事实视为可达收益。',
        edits=[('+.40*db[None]+.55*(d-dm[None])','+.55*db[None]+.55*(d-dm[None])')]),
    3: dict(
        evidence='限制负荷离散情景的极端放大；本案1天负荷MAE15.83MW、比值标准差0.2323，实际减预测仅13小时为正，实际欠额4771元与超额9890元并存；固定模型负荷贡献45103元、当前负荷敏感性13130元。将未截断的1.20倍负荷中心化残差改为1.05倍并截断在正负0.35，保留分块中心和日前价模型；1天不支持持续单向放大，截断是明确的建模收缩。',
        edits=[('+1.20*(r-rm[None])','+1.05*np.clip(r-rm[None],-.35,.35)')]),
    4: dict(
        evidence='适度增加负荷情景离散度；本案1天负荷实际预测比0.99994但MAE3.98MW、12小时误差为正，四块负荷残差由2.56至负3.56MW；实际超额13711元大于欠额338元，当前负荷敏感性12795元。将有界负荷中心化残差系数0.65增至0.85，维持0.25分块中心和正负0.10截断，避免从近零日均偏差推断没有小时风险；1天证据不确立长期分布。',
        edits=[('+.65*np.clip(r-rm[None],-.10,.10)','+.85*np.clip(r-rm[None],-.10,.10)')]),
    5: dict(
        evidence='扩大并约束负荷不确定性；本案1天负荷比均值1.0013、标准差0.1069、MAE16.04MW，分块残差正负交错；实际超额49125元，固定模型负荷贡献97048元、当前负荷敏感性45485元。将负荷中心化残差0.85倍改为1.00倍并加正负0.30截断，保留弱分块偏差和40%原始情景；本次着眼小时离散性，1天不支持确定性负荷平移。',
        edits=[('+.85*(r-rm[None])','+1.00*np.clip(r-rm[None],-.30,.30)')]),
    6: dict(
        evidence='由固定策略加入温和日前价联合情景；本案1天负荷MAE0.85MW，而日前价实际减预测均值46.12元、四块均为正26.69至98.15元，价差方向错5小时；固定模型及当前日前价贡献均8534元。由前7天日前价残差生成0.55分块中位偏差加0.50小时中心化残差，保留40%原始情景，负荷与长协价维持输入；单日价格离散大，不能把四块同号外推为多日规律。',
        body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.55*db[None]+.50*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])'''),
    7: dict(
        evidence='由固定策略加入有界负荷情景；本案1天负荷预测低估16.13MW、17小时低估，四块实际减预测2.69至27.46MW，但比值标准差0.1977；实际欠额6081元及超额7159元并存，固定模型与当前负荷贡献15972元。使用运行前7天负荷比的0.60分块中心及0.60有界中心化残差，正负0.35截断，并保留35%原始情景；保持两种方向的负荷风险，不由1天推断持续低估。',
        body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.60*(rb[None]-1.)+.60*np.clip(r-rm[None],-.35,.35),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])'''),
    8: dict(
        evidence='略增强负荷偏差中心；本案1天24小时负荷均高估，均值15.90MW、负荷比0.9215，四块均高估13.09至18.57MW；实际超额15025元，固定模型负荷贡献97389元、当前负荷敏感性6245元。将现有混合负荷中心系数0.95增至1.00，保留30%原始情景和日前价配置，修正幅度仍由前7天数据确定；仅1天支持这一有限调整。',
        edits=[('1.+.95*(.05*rm[None]+.95*rb[None]-1.)','1.+1.00*(.05*rm[None]+.95*rb[None]-1.)')]),
    9: dict(
        evidence='对日前价优先表达双向波动；本案1天日前价MAE125.25元、标准差172.12元，四块实际减预测为负2.08、负52.79、67.76、负86.91元，价差方向错5小时；日前价固定及当前贡献17710元，负荷贡献3328元。由固定策略改为前7天日前价0.20分块中心加0.75中心化残差并截断正负350元，保留45%原始情景；仅1天且分块异号，不采用强统一方向修正。',
        body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.20*db[None]+.75*np.clip(d-dm[None],-350.,350.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])'''),
    10: dict(
        evidence='保留价格配置并拓宽有界负荷情景；本案1天负荷MAE4.81MW、比值标准差0.0360，分块误差异号，实际超额14092元；当前负荷敏感性12565元，明显大于日前价敏感性的绝对值420元。将负荷中心化残差系数0.80增至0.95且维持正负0.15截断及原中心；日前价负贡献不是过度校准证据，本次不据此反转价格校准，单日不能确定长期效果。',
        edits=[('+.80*np.clip(r-rm[None],-.15,.15)','+.95*np.clip(r-rm[None],-.15,.15)')]),
    11: dict(
        evidence='用负荷离散情景替代单点固定输入；本案1天负荷日均实际减预测仅0.85MW，但MAE18.21MW、比值标准差0.1407，小时负荷残差从负44.94至61.48MW；实际超额83467元，固定及当前负荷贡献80816元。新增运行前7天负荷比0.20分块偏差及0.85中心化残差，截断正负0.35，保留35%原始情景；弱化均值解释并表达双向不确定性，1天不足以推断长期偏差。',
        body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.20*(rb[None]-1.)+.85*np.clip(r-rm[None],-.35,.35),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])'''),
    12: dict(
        evidence='减少日前价中心跨时段混合；本案1天日前价分块实际减预测68.34、负133.78、负130.46、54.27元，价差方向错11小时；固定模型日前价贡献61058元、当前输入敏感性59349元。现有中心65%取全局中位数，改为65%六小时块中位、35%全局中位，保留总校准0.85和残差0.80及两段报价接口；该修改保留当日显著时段异质性的建模能力，但不把单日形态直接写入未来。',
        edits=[('bias = .35*np.repeat(np.median(block,axis=0),6)+.65*np.median(e)','bias = .65*np.repeat(np.median(block,axis=0),6)+.35*np.median(e)')]),
    13: dict(
        evidence='将日前价方向不确定性纳入两段报价；本案1天日前价MAE170.38元、标准差248.85元、四块残差异号，价差方向错9小时；固定及当前日前价贡献28988元，负荷MAE仅1.59MW。由固定策略新增前7天日前价0.25分块中心及0.85中心化残差，截断正负450元，保留35%原始情景并允许0与2000两个申报价位的等半两段组合；1天不足以确定强方向修正，外部量价界限仍由共同接口执行。',
        body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None]+.85*np.clip(d-dm[None],-450.,450.),0.)
return expected_two_price(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))],price_grid=np.array([0.,2000.]))'''),
    14: dict(
        evidence='增强一致的日前价分块中心；本案1天日前价23小时低估、平均低估30.16元，四块实际减预测27.95至32.98元，价差方向错6小时；固定模型日前价贡献8038元、当前日前价敏感性2689元。将价格分块中心系数0.65增至0.80，保留负荷和残差结构；负荷小时误差仍混合，当前长协价负贡献不构成反转校准的依据，单日同号仅支持有限响应。',
        edits=[('+.65*db[None]+.35*(d-dm[None])','+.80*db[None]+.35*(d-dm[None])')]),
    15: dict(
        evidence='拓宽负荷中心化情景并加边界；本案1天负荷MAE19.91MW、比值标准差0.1506，实际预测比范围0.759至1.457，分块误差正负交错；实际超额16437元、负向偏差2143元，当前负荷敏感性14730元。将1.10倍未截断负荷残差改为1.20倍正负0.35截断残差，保留原中心及两段报价；扩大常见离散度同时限制极端乘数，1天证据不支持单向调整所有小时。',
        edits=[('+1.10*(r-hour_med[None])','+1.20*np.clip(r-hour_med[None],-.35,.35)')]),
    16: dict(
        evidence='增加温和联合负荷与日前价情景；本案1天负荷MAE4.02MW、实际超额10576元，对应固定及当前负荷贡献11106元；日前价22小时低估、四块实际减预测20.64至40.88元、方向错5小时，价格贡献7272元。由固定策略加入前7天负荷0.30分块中心加0.65有界残差，日前价0.60分块中心加0.45中心化残差，保留45%原始情景并按历史行联合；只据1天作弱负荷中心与温和价格校准。',
        body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.30*(rb[None]-1.)+.65*np.clip(r-rm[None],-.12,.12),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.60*db[None]+.45*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])'''),
    17: dict(
        evidence='小幅增强日前价分块校准；本案1天日前价预测高估9.18元，实际高于预测仅7小时，三个6小时块残差为负且一个块仅正1.34元；当前日前价敏感性5619元高于负荷2856元，负荷比0.99935。将已部署日前价分块中心0.35增至0.45，其余情景权重与离散度不变；单日价差方向仅错1小时，采用小步修改而非强方向假定。',
        edits=[('+.35*db[None]+.60*(d-dm[None])','+.45*db[None]+.60*(d-dm[None])')]),
    18: dict(
        evidence='适度增强加性负荷中心；本案1天负荷预测高估14.16MW，前三块实际减预测为负14.74至负25.26MW、末块正3.89MW，小时误差范围负71.36至42.06MW；实际超额14863元，当前负荷敏感性21253元远高于日前价984元。将混合小时与分块负荷中心系数0.80增至0.90，保留中心结构、双向残差及35%原始情景；只增强数据估计中心，不把当日负偏差硬编码为所有未来小时。',
        edits=[('+.80*(.30*lm[None]+.70*lb[None])','+.90*(.30*lm[None]+.70*lb[None])')]),
    19: dict(
        evidence='提高弱加性负荷中心的权重；本案1天负荷预测高估1.61MW，16小时高估，三个块负残差、另一个块仅正0.48MW；实际超额9907元及欠额689元，当前负荷敏感性8893元。将加性负荷分块中心0.20增至0.35，保持0.70中心化残差和日前价设置；本案1天只能支持小幅中心调整，负长协价归因不作为过度校准结论。',
        edits=[('+.20*lb[None]+.70*(le-lm[None])','+.35*lb[None]+.70*(le-lm[None])')]),
    20: dict(
        evidence='扩大负荷情景的下侧残差范围；本案1天负荷小时实际减预测最低负143.00MW、最高55.29MW，实际预测比最低0.597，而正负误差小时各12；实际2个超额小时合计68845元，当前负荷敏感性64910元。将负荷中心化残差下限负0.30放宽至负0.45，上限0.30、中心与权重不变，使模型能保留更深的低实际负荷情景；该非对称建模由单日尾部证据支持，不能据此声明长期尾部分布。',
        edits=[('np.clip(r-rm[None],-.30,.30)','np.clip(r-rm[None],-.45,.30)')]),
    21: dict(
        evidence='仅对小幅负荷不确定性建模；本案1天日前价预测高估26.27元但价差方向全对，固定及当前日前价贡献为0；负荷MAE1.13MW、比值标准差0.0086，实际超额2043元、负荷贡献2184元。由固定策略新增前7天负荷0.20加性分块中心与0.50小时中心化残差，保留65%原始情景且不改价格；单日小误差仅支持轻度调整，不能以价格MAE直接断言收益损失。',
        body='''le = ha[:,:,0]-hf[:,:,0]
lm = np.median(le,axis=0)
lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.20*lb[None]+.50*(le-lm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.65,np.full(len(hf),.35/len(hf))])'''),
    22: dict(
        evidence='适度增加日前价离散度；本案1天日前价MAE95.42元、标准差114.26元，四块实际减预测30.97、27.92、负66.52、100.29元，正残差12小时且价差方向错10小时；当前日前价敏感性22190元高于负荷11829元。将日前价中心化残差0.95增至1.10，保留混合中心和负荷配置；分块异号支持表达方向不确定性，1天不足以建立统一价格偏移或持续分布。',
        edits=[('+.80*dc[None]+.95*(d-dm[None])','+.80*dc[None]+1.10*(d-dm[None])')]),
    23: dict(
        evidence='给价差校准中心保留少量小时结构；本案1天日前价21小时低估，四块实际减预测9.77至38.34元，价差方向错6小时；当前日前价敏感性7952元，负荷及长协价敏感性为负但不说明过度校准。将原1.00分块价差中心改成0.75分块加0.25小时中位中心，总中心强度及0.65残差不变，负荷保持；仅1天观察支持有限增加时段分辨率，实际校准仍使用前7天。',
        edits=[('+1.00*db[None]+.65*(d-dm[None])','+.75*db[None]+.25*dm[None]+.65*(d-dm[None])')]),
    24: dict(
        evidence='由固定策略加入温和联合校准；本案1天负荷24小时低估3.27MW、比值1.0184且标准差0.0079，实际欠额709元、无超额；日前价四块实际减预测均负，固定及当前日前价贡献5234元、负荷贡献1724元。新增前7天负荷0.50分块中心与0.30有界残差，日前价0.50分块中心与0.35中心化残差，保留45%原始情景并联合采样；不从单日同向误差声称跨日持续。',
        body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.50*(rb[None]-1.)+.30*np.clip(r-rm[None],-.05,.05),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.50*db[None]+.35*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])'''),
    25: dict(
        evidence='对一致但较小的负荷低估作收缩校准；本案1天负荷23小时低估，四块实际减预测2.78至3.63MW，比值1.0178、标准差0.0089；实际欠额653元、无超额，固定及当前负荷贡献1912元，高于日前价788元。由固定策略增加前7天负荷0.65分块中心和0.30有界中心化残差，截断正负0.05、保留40%原始情景；仅1天证据不支持完全去除原始预测。',
        body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.65*(rb[None]-1.)+.30*np.clip(r-rm[None],-.05,.05),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])'''),
    26: dict(
        evidence='加强价差离散情景而保留弱中心；本案1天日前价标准差45.34元、四块残差正负交错且正误差12小时；当前日前价敏感性2044元高于负荷694元，实际超额657元、负向偏差约2元。将价差中心化残差0.70增至0.85，保留0.10分块中心及两段报价和负荷校准；长协价负贡献不单独证明校准过强，单日异号证据不支持增强统一偏差。',
        edits=[('+.10*db[None]+.70*(d-dm[None])','+.10*db[None]+.85*(d-dm[None])')]),
    27: dict(
        evidence='小幅收缩负荷离散项并保留中心；本案1天负荷24小时高估14.36MW，比值0.9271、标准差仅0.0053，四块均高估；已部署负荷中心为全量校准，实际超额2108元、欠额74元。将负荷中心化残差0.45减至0.35，保留完整混合中心和30%原始情景，以单日较小的比值离散度支持有限收缩；当前负荷负贡献5873元不是过度中心校准的证明，不据此反转中心。',
        edits=[('+.95*rb[None]+.45*(r-rm[None])','+.95*rb[None]+.35*(r-rm[None])')]),
    28: dict(
        evidence='加强有界负荷误差表达；本案1天负荷MAE3.65MW、比值标准差0.0252，小时残差负5.80至9.81MW；实际超额7749元及欠额812元并存，当前负荷敏感性8274元。将负荷残差0.55倍改为0.75倍并截断正负0.10，保留分块中心与日前价配置；日前价负敏感性247元不作为过度校准结论，1天证据仅支持温和扩大双向情景。',
        edits=[('+.55*(r-rm[None])','+.75*np.clip(r-rm[None],-.10,.10)')]),
    29: dict(
        evidence='增强一致的加性负荷中心；本案1天24小时负荷均高估、均值11.53MW，比值标准差0.0052，四块高估9.47至14.08MW；实际11个超额小时合计25958元，当前负荷敏感性19370元。将加性负荷分块中心0.65增至0.80，保留日前价的宽残差模型，因为价格分块误差异号且标准差156.47元；仅1天支持这一有限负荷调整，未将归因金额当成可达收益。',
        edits=[('+.65*lb[None]+.90*(le-lm[None])','+.80*lb[None]+.90*(le-lm[None])')]),
    30: dict(
        evidence='在现有日前价情景中加入弱负荷校准；本案1天负荷24小时低估、均值3.40MW，四块实际减预测3.14至3.64MW、比值标准差0.0102；实际10个欠额小时合计699元，当前负荷敏感性2408元。原策略仅改日前价，本次按前7天负荷比增加0.55分块中心及0.25有界残差，截断正负0.05，保留原价格模型和情景权重；1天不足以确定长期修正幅度。',
        edits=[('    x = np.repeat(current[None],len(hf),axis=0)', '''    r = safe_ratio(ha[:,:,0],hf[:,:,0])
    rm = np.median(r,axis=0)
    rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
    x = np.repeat(current[None],len(hf),axis=0)
    x[:,:,0] *= np.maximum(1.+.55*(rb[None]-1.)+.25*np.clip(r-rm[None],-.05,.05),0.)''')]),
    31: dict(
        evidence='温和增强分时日前价中心；本案1天日前价MAE127.89元、标准差163.47元，四块实际减预测16.12、负4.95、负34.68、负95.32元，价差方向错5小时；当前日前价敏感性13832元远高于负荷1698元。现有离散项已为1.25倍，本次仅将分块中心0.30增至0.45，保留噪声幅度及35%原始情景；分块方向差异仍由前7天估计，不能把单日后段负残差解释为跨日趋势。',
        edits=[('+.30*db[None]+1.25*(d-dm[None])','+.45*db[None]+1.25*(d-dm[None])')]),
    32: dict(
        evidence='按负荷而非价格MAE增加情景；本案1天负荷19小时低估、均值2.72MW，四块实际减预测2.41至2.92MW、比值标准差0.0187；实际欠额733元、超额1963元，固定及当前负荷贡献3517元，而价格贡献为0且价差方向全对。由固定策略新增前7天负荷0.55分块中心与0.55有界中心化残差，截断正负0.08、保留45%原始情景；单日支持收缩修正和双向风险，价格输入维持。',
        body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.55*(rb[None]-1.)+.55*np.clip(r-rm[None],-.08,.08),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])'''),
    33: dict(
        evidence='将部分全局日前价中心转移至分块中心；本案1天日前价19小时低估，四块实际减预测12.88、17.74、23.71、26.55元，价差方向错3小时；当前日前价敏感性4152元而负荷敏感性负55元。把0.50分块加0.20全局中位改为0.60分块加0.10全局，总中心强度不变，保留残差与负荷模型；单日只支持有限保留时段差异，负负荷贡献不说明中心过校准。',
        edits=[('+.50*db[None]+.20*np.median(d)+.90*(d-dm[None])','+.60*db[None]+.10*np.median(d)+.90*(d-dm[None])')]),
    34: dict(
        evidence='增加负荷分块中心而保留双向残差；本案1天负荷MAE19.81MW，四块实际减预测16.00、负4.77、21.29、负13.92MW，单日均值仅4.65MW；实际超额16076元及欠额3837元并存，当前负荷敏感性12185元。将加性负荷分块中心0.20增至0.35，保留1.10残差及价格模型；依据是分块异质性而非统一负荷方向，日前价负贡献1302元不能证明价格过度校准。',
        edits=[('+.20*lb[None]+1.10*(le-lm[None])','+.35*lb[None]+1.10*(le-lm[None])')]),
    35: dict(
        evidence='联合表达小负荷偏差与高价格波动；本案1天负荷24小时低估3.62MW、比值标准差0.0053，实际欠额728元、无超额；日前价MAE78.94元、标准差131.88元，固定及当前日前价贡献8477元、负荷贡献2116元。由固定策略增加前7天负荷0.60分块中心和0.25有界残差，日前价0.30分块中心和0.75中心化残差并截断正负300元，保留40%原始情景；价格分块含近零正值，单日不支持强全日偏差。',
        body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.60*(rb[None]-1.)+.25*np.clip(r-rm[None],-.05,.05),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.30*db[None]+.75*np.clip(d-dm[None],-300.,300.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])'''),
    36: dict(
        evidence='保留联合情景并启用两段部分成交；本案1天日前价MAE104.13元、标准差145.81元而日均实际减预测仅1.84元，四块残差异号、价差方向错8小时；当前日前价敏感性30482元高于负荷6336元，已部署报价均在上限。将固定上限报价接口改为允许0与2000端点的等半两段优化，所有联合情景、权重、数量上限与结算不变；这是一份可执行报价结构修改，单日反事实不是可达收益承诺。',
        edits=[('return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.20,np.full(len(hf),.80/len(hf))])','return expected_two_price(current,upper,np.concatenate([current[None],x]),np.r_[.20,np.full(len(hf),.80/len(hf))],price_grid=np.array([0.,2000.]))')]),
    37: dict(
        evidence='小幅增强分块负荷中心；本案1天负荷正残差仅9小时但均值4.68MW，最大正残差77.18MW、末块均值16.59MW，其他块接近零；实际欠额2461元高于超额660元，当前负荷敏感性4696元。将混合小时与分块中心系数0.55增至0.65，保留1.20双向残差、原始情景权重与价格配置；不把少数大正误差外推成全日持续低估，负价格敏感性也不作为过校准证据。',
        edits=[('1.+.55*(.25*rm[None]+.75*rb[None]-1.)','1.+.65*(.25*rm[None]+.75*rb[None]-1.)')]),
    38: dict(
        evidence='增加负荷尾部不确定性权重；本案1天负荷MAE4.37MW但小时实际减预测最低负23.29MW，四块负残差中末块负7.55MW；实际3个超额小时合计26529元，当前负荷敏感性23907元高于日前价15104元。将加性负荷中心化残差0.65增至0.85，保留0.40分块中心和原价格情景；不单按价格较大MAE安排修改，1天集中损失仅支持温和拓宽负荷分布。',
        edits=[('+.40*lb[None]+.65*(le-lm[None])','+.40*lb[None]+.85*(le-lm[None])')]),
    39: dict(
        evidence='增强锚定情景的负荷中心校准；本案1天负荷16小时高估、平均高估1.09MW，三个分块为负残差且另一个仅正0.50MW；实际超额6866元、无欠额，当前负荷敏感性6827元而两个价格敏感性均约0.26元。将占50%权重的锚定情景负荷分块校准0.55增至0.70，保留其余随机情景与价格配置；1天只支持小幅中心调整，未假定跨日误差持续。',
        edits=[('anchor[:,0] = np.maximum(current[:,0]+.55*lb,0.)','anchor[:,0] = np.maximum(current[:,0]+.70*lb,0.)')]),
    40: dict(
        evidence='给既有负荷情景补充日前价校准；本案1天日前价预测高估22.72元，四块实际减预测均负9.04至38.41元、实际高于预测7小时；当前日前价敏感性5308元高于负荷3751元，原代码仅校准负荷。加入运行前7天日前价0.45分块中位偏差与0.50中心化残差，保持负荷和40%原始情景权重，按历史行联合；价差方向仅错1小时，单日证据支持温和价格修改。',
        edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])', '''    d = ha[:,:,2]-hf[:,:,2]
    dm = np.median(d,axis=0)
    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
    x[:,:,2] = np.maximum(current[None,:,2]+.45*db[None]+.50*(d-dm[None]),0.)
    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])''')]),
    41: dict(
        evidence='温和增强日前价混合中心；本案1天日前价预测高估50.55元，四个6小时块实际减预测均负16.17至78.93元，价差方向错4小时；当前日前价敏感性18125元高于负荷9851元。将0.50倍小时与分块混合价格中心增至0.65，保留1.00中心化残差和两段报价；标准差110.01元仍大，单日四块同号不支持去除不确定性或完全替代原始情景。',
        edits=[('+.50*(.25*dm+.75*db)[None]+1.00*(d-dm[None])','+.65*(.25*dm+.75*db)[None]+1.00*(d-dm[None])')]),
    42: dict(
        evidence='放宽负荷情景上侧尾部；本案1天负荷实际预测比范围0.761至1.432、标准差0.1716，实际欠额1642元且无超额；当前负荷敏感性5765元，价格贡献为0、价差方向全对。将负荷中心化残差上限0.25放宽至0.40，保留下限负0.25、1.10残差系数和0.40中心，使内部情景可保留较高负荷尾部，外部申报上限不变；1天不证明尾部出现频率。',
        edits=[('np.clip(r-rm[None],-.25,.25)','np.clip(r-rm[None],-.25,.40)')]),
    43: dict(
        evidence='对细小负荷误差加入轻量情景；本案1天负荷MAE0.94MW、比值标准差0.0063，16小时高估；实际12个超额小时合计1906元、欠额187元，固定及当前负荷贡献2027元，两个价格贡献为0。由固定策略增加前7天负荷0.25加性分块中心和0.55中心化残差，保留60%原始情景；仅1天且总体误差小，采用有限修正而不追逐无货币贡献的价格误差。',
        body='''le = ha[:,:,0]-hf[:,:,0]
lm = np.median(le,axis=0)
lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.25*lb[None]+.55*(le-lm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.60,np.full(len(hf),.40/len(hf))])'''),
    44: dict(
        evidence='小幅收缩负荷中心并保留离散度；本案1天负荷实际预测比1.00016、日均误差近零，正负残差小时各12，分块残差仅负0.79至正0.42MW；当前负荷敏感性172元，实际超额73元、负向偏差212元。将负荷混合中心系数0.65降至0.55，保留0.70残差及两段价格模型，减少弱方向证据下的中心强度；仅1天支持小步收缩，价格微小负贡献不作为过度校准结论。',
        edits=[('1.+.65*(.10*rm[None]+.85*rb[None]+.05*np.median(r)-1.)','1.+.55*(.10*rm[None]+.85*rb[None]+.05*np.median(r)-1.)')]),
    45: dict(
        evidence='优先增强方向清楚的负荷中心；本案1天24小时负荷均高估13.85MW，四块高估11.57至15.98MW，实际超额17033元而欠额约7元；当前负荷敏感性9775元、日前价12343元，但日前价标准差313.26元且分块异号。将负荷分块中心0.75增至0.90，保留有界负荷残差及宽价格离散项；1天证据支持有限负荷修正，不以单日极端价格块推定持续价格偏移。',
        edits=[('1.+.75*(rb[None]-1.)+.50*np.clip','1.+.90*(rb[None]-1.)+.50*np.clip')]),
    46: dict(
        evidence='增强低实际负荷尾部的内部表达；本案1天负荷MAE25.71MW、标准差39.80MW，小时实际减预测最低负135.45MW、最高63.20MW，实际预测比最低0.610；实际超额140751元，当前负荷敏感性136173元远高于日前价4131元。保留原中心和1.10残差，再加入0.20倍负向中心化负荷残差，使下侧幅度为1.30倍而正侧仍1.10倍；本次非对称调整只由单日尾部支持，不硬编码恒定降量或假定长期频率。',
        edits=[('+1.10*(le-lm[None]),0.)','+1.10*(le-lm[None])+.20*np.minimum(le-lm[None],0.),0.)')]),
    47: dict(
        evidence='适度增强负荷分块中心；本案1天负荷四块实际减预测10.44、6.78、负0.76、负7.74MW，日均仅2.18MW但MAE15.40MW；实际2个超额小时合计16603元，当前负荷敏感性15964元高于日前价7816元。将加性负荷分块中心0.35增至0.50，保留0.95中心化残差和联合价格情景；只增加时段中心响应，不从单日混合方向假定全日低估或跨日趋势。',
        edits=[('+.35*lb[None]+.95*(le-lm[None])','+.50*lb[None]+.95*(le-lm[None])')]),
    48: dict(
        evidence='用负荷离散情景覆盖近零均值下的小时误差；本案1天负荷日均实际减预测0.71MW、MAE4.34MW，比值标准差0.0329且正残差12小时；实际超额8713元、负荷贡献9831元，两个价格贡献为0。由固定策略增加前7天负荷0.20分块中心和0.80有界中心化残差，截断正负0.12、保留40%原始情景；单日只支持双向负荷不确定性，不作强统一中心校准。',
        body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.20*(rb[None]-1.)+.80*np.clip(r-rm[None],-.12,.12),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])'''),
    49: dict(
        evidence='由固定策略加入温和日前价情景；本案1天日前价MAE75.38元、标准差105.74元，四块实际减预测26.49、负19.49、负3.59、负124.97元，价差方向错3小时；固定及当前日前价贡献6415元高于负荷1642元，负荷MAE仅1.18MW。新增前7天日前价0.35分块中心与0.65中心化残差，截断正负300元并保留50%原始情景；只1天且分块异号，不把日均高估直接施加于所有小时。',
        body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.35*db[None]+.65*np.clip(d-dm[None],-300.,300.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])'''),
    50: dict(
        evidence='把部分全局负荷中心转为分块中心；本案1天负荷四块实际减预测4.24、3.59、负0.75、2.87MW，小时误差范围负7.14至21.30MW；实际超额2819元、负向偏差471元，当前负荷敏感性4124元而两个价格为0。将负荷中心的0.45分块加0.20全局改为0.55分块加0.10全局，保留总强度、0.70离散项及两段报价；仅1天支持有限区分分块方向，不提高统一负荷偏移。',
        edits=[('.45*block[None]+.20*np.median(r)+.35','.55*block[None]+.10*np.median(r)+.35')]),
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--start', type=int, default=1)
    parser.add_argument('--stop', type=int, default=50)
    args = parser.parse_args()
    for sid in range(args.start, args.stop + 1):
        record('with_attribution', 35, sid, **CASES[sid])
    print(f'Kov: submitted {args.start:03d}-{args.stop:03d}; static checks passed.')


if __name__ == '__main__':
    main()
