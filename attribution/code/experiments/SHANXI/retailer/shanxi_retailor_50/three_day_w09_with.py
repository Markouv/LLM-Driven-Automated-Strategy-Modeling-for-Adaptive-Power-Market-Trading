"""Kov: week 09, with-attribution, 50 individually authored proposals.

Only the current one-day author packets and inherited own strategy are used.
This file records explicit decisions; it performs no strategy search or solve.
"""
from record_three_day_proposals import record

BRANCH = 'with_attribution'
WEEK = 9

record(BRANCH, WEEK, 1,
    '日前误差需要分块收缩；当日DA MAE167.80、价差方向错12小时，固定模型DA归因51025.35元、原部署策略输入敏感性29387.84元；六小时DA实际减预测为45.14、-95.99、-67.06、28.88，不能据此认定跨日持续。将日前中心的逐小时/六小时系数从.20/.35改为.10/.45，保留中心总强度和联合离散，减弱单小时中心估计；归因不是可达收益。',
    edits=[('.20*dm[None]+.35*db[None]', '.10*dm[None]+.45*db[None]')])

record(BRANCH, WEEK, 2,
    '从固定点预测加入温和联合残差；当日负荷实际/预测1.01265，DA MAE24.41，价差方向错5小时；固定归因负荷775.81、LT872.70、DA1887.92元，表明小LT误差也参与当天阈值。采用7天同日配对负荷和双价格残差，负荷中心.50及离散.70、价格六小时中心.25及离散.65，原预测与历史情景各半；单日证据不足以设硬性方向或低价门槛。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
e = ha[:,:,1:]-hf[:,:,1:]
em = np.median(e,axis=0)
eb = np.repeat(np.median(e.reshape(len(hf),4,6,2),axis=(0,2)),6,axis=0)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.50*(rm[None]-1.)+.70*(r-rm[None]),0.)
x[:,:,1:] = np.maximum(current[None,:,1:]+.25*eb[None]+.65*(e-em[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])''')

record(BRANCH, WEEK, 3,
    '扩大负荷中心周围的温和离散；当日负荷MAE3.96、实际/预测1.00625，原策略超额成本1462.58元且超额5小时、缺额7小时，负荷输入敏感性1628.61元高于DA1014.35元。保持负荷中心收缩和价格预测，仅把负荷残差系数.75改为.90，以覆盖同日两侧误差；一天不足以提高方向性偏差校准。',
    edits=[('+.75*(r-rm[None])', '+.90*(r-rm[None])')])

record(BRANCH, WEEK, 4,
    '日前分布替代单点；当日负荷MAE1.57而DA MAE151.87，固定模型DA归因22991.75元、负荷236.36元，价差方向错6小时；六小时DA实际减预测前三块为负、末块68.11。仅加入7天日前联合小时残差情景，六小时中心系数.25、离散.85，保留40%原预测；不把一天分块方向外推为趋势，不改负荷或LT。',
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None]+.85*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])''')

record(BRANCH, WEEK, 5,
    '小幅加强日前分块中心；当日DA实际减预测均值34.86、四个六小时块均为正，DA MAE97.37且原策略DA输入敏感性19762.46元；负荷实际/预测1.09080、负荷敏感性4201.34元。保留既有联合负荷和日前离散，把DA分块中心.20改为.35；该方向仅是单日证据，仍保留30%原预测和完整日前离散，不视归因为部署后悔值。',
    edits=[('+.20*db[None]+1.00*(d-dm[None])', '+.35*db[None]+1.00*(d-dm[None])')])

record(BRANCH, WEEK, 6,
    '减少近零负荷偏差的中心权重；当日负荷实际/预测1.00045，六小时负荷残差正负交替，负荷MAE3.56；固定模型负荷归因3381.19元而双价格为零，原策略负荷敏感性533.51元。将负荷中心系数.60改为.40，保持1.00离散和价格处理，避免用一天近零均值建立较强方向；保留对个别小时缺额与超额的覆盖。',
    edits=[('1.+.60*(.35*rm[None]+.65*rb[None]-1.)', '1.+.40*(.35*rm[None]+.65*rb[None]-1.)')])

record(BRANCH, WEEK, 7,
    '温和加强负荷下调中心；当日负荷预测减实际12.89且MAE同为12.89，实际/预测.93516，四个六小时负荷残差均为负；固定负荷归因17383.87元，原策略仍超额7小时、超额成本1805.65元。把负荷中心系数.60增至.75，保留联合离散、20%原预测及原价格模型；仅同日同向证据，不宣称跨日持续。',
    edits=[('1.+.60*(center[None]-1.)', '1.+.75*(center[None]-1.)')])

record(BRANCH, WEEK, 8,
    '加强已有分块负荷校准；当日负荷MAE5.52、首六小时实际减预测-7.15，其余块接近零，原策略超额6小时、成本2031.38元；负荷输入敏感性2141.50元大于DA1197.73元。仅把负荷中心系数.40增为.55，保留以六小时为主的中心、离散和40%原预测，避免一天局部高估变成全天固定减量。',
    edits=[('1.+.40*(.25*rm[None]+.75*rb[None]-1.)', '1.+.55*(.25*rm[None]+.75*rb[None]-1.)')])

record(BRANCH, WEEK, 9,
    '小幅加强日前分块校准；当日DA实际减预测六小时块为-9.66、-3.92、-5.93、2.30，方向错3小时；原策略DA与负荷输入敏感性分别1455.39和1459.26元。保留负荷模型并把日前分块中心.25改为.35，保留.65离散及45%原预测；单日不足以施加统一负偏移，LT负贡献亦不作为过校准证据。',
    edits=[('+.25*db[None]+.65*(d-dm[None])', '+.35*db[None]+.65*(d-dm[None])')])

record(BRANCH, WEEK, 10,
    '收缩弱负荷中心信号；当日负荷实际/预测.99880、均值偏差仅.267、四块残差均在1MW以内，原策略缺额与超额成本26.48和7.43元；负荷输入敏感性430.40元仍提示保留分布。仅将负荷中心系数.50降至.35，保留完整负荷离散和日前模型；不从单日小偏差推出长期无偏，也不根据LT负贡献断言过度校准。',
    edits=[('1.+.50*(.5*rm[None]+.5*rb[None]-1.)', '1.+.35*(.5*rm[None]+.5*rb[None]-1.)')])

record(BRANCH, WEEK, 11,
    '优先刻画日前价格不确定性；当日DA MAE161.88、固定DA归因13229.38元，明显超过负荷814.75元，价差方向错5小时；四个六小时DA实际减预测均负但幅度24.77至86.75。由固定策略加入7天DA分块中心.40及完整中心化残差，40%权重保留原预测；不把单日同向误差当作跨日偏差，也不将归因当成可获得利润。',
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.40*db[None]+1.00*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])''')

record(BRANCH, WEEK, 12,
    '让日前中心更侧重共同水平；当日DA预测减实际-30.59且MAE30.59，四块实际减预测均在27.52至33.50，固定模型DA归因2817.71元。原策略DA输入敏感性-580.54元是固定校准背景的反事实交互，不能据此诊断过校准；依据当日各块接近的形状，将bias的分块/全局中位数权重.25/.75改为.10/.90，保留校准强度、离散及两段报价。单日不足以确定持续性。',
    edits=[('bias = .25*np.repeat(np.median(block,axis=0),6)+.75*np.median(e)',
            'bias = .10*np.repeat(np.median(block,axis=0),6)+.90*np.median(e)')])

record(BRANCH, WEEK, 13,
    '加入负荷为主的联合误差分布；当日负荷MAE5.53、实际/预测1.00256，首六小时负荷残差-6.31而其余块为正，固定策略超额10小时、超额成本5932.29元；固定负荷归因6002.78元高于DA2533.42元。采用偏向六小时的负荷中心.55和离散.95，并以DA分块中心.35、离散.60保留同日配对；35%原预测作为收缩，单日不支持统一方向的负荷调整。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.55*(.30*rm[None]+.70*rb[None]-1.)+.95*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.35*db[None]+.60*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(BRANCH, WEEK, 14,
    '补入弱日前分块中心；当日DA MAE78.05、价差方向错6小时，原策略DA输入敏感性21245.57元而负荷966.41元；DA六小时实际减预测51.54、-37.97、-3.38、13.41，全天均值掩盖块间差异。原模型仅含中心化价格离散，现增加.30倍7天六小时DA中位残差，保留.90离散与30%原预测；一天不能确认分块偏差持续。',
    edits=[('dm = np.median(d,axis=0)', 'dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)'),
           ('current[None,:,2]+.90*(d-dm[None])', 'current[None,:,2]+.30*db[None]+.90*(d-dm[None])')])

record(BRANCH, WEEK, 15,
    '给两价策略加入原预测情景；当日DA MAE16.69而偏差1.93，六小时价格残差方向混合，DA输入敏感性1450.06元高于负荷534.77元。原策略7小时报价低于上限、负偏差成本257.43元，当前全部权重在校准情景。保留现有联合校准及0/2000报价网格，把20%权重给未校准预测、80%给历史情景，以适度收缩弱方向信号；单日成本不证明报价结构失效。',
    edits=[('return expected_two_price(current,upper,x,price_grid=np.array([0.,2000.]))',
            'return expected_two_price(current,upper,np.concatenate([x,current[None]]),np.r_[np.full(len(hf),.80/len(hf)),.20],price_grid=np.array([0.,2000.]))')])

record(BRANCH, WEEK, 16,
    '温和补足负荷中心；当日负荷预测减实际-15.90且MAE15.90、实际/预测1.09841，四块均低估；原策略缺额6小时、缺额成本932.42元且无超额，负荷输入敏感性971.14元。将负荷中心系数.90提高至1.00，保留分块平滑、.75离散、20%原预测和原价格模型；这只是单日同向证据，实际校准仍用运行前7天而非写死9.84%上调。',
    edits=[('1.+.90*(.2*rm[None]+.8*rb[None]-1.)', '1.+1.00*(.2*rm[None]+.8*rb[None]-1.)')])

record(BRANCH, WEEK, 17,
    '日前中心更侧重六小时结构；当日DA MAE118.63、方向错12小时，原策略DA输入敏感性44045.55元远高于负荷1431.78元；四块DA实际减预测38.16、-122.00、-78.16、22.53。将DA中心内部小时/分块权重.5/.5改为.2/.8，保留总强度.50、离散1.10、联合LT与负荷及原预测权重；一天不足以确认持续块偏差，LT负贡献不作为过校准结论。',
    edits=[('.50*(.5*dm+.5*db)[None]', '.50*(.2*dm+.8*db)[None]')])

record(BRANCH, WEEK, 18,
    '保留负荷模型并补充配对日前风险；当日负荷MAE16.24、负荷输入敏感性4415.49元，现模型已有完整负荷离散；DA MAE22.54、方向错4小时、DA输入敏感性2513.35元，现模型却保持DA单点。加入7天同日DA分块中心.20与中心化离散.60，和已有负荷情景逐日配对；保留20%原预测，不从一天推出长期联合关系或固定正偏移。',
    edits=[('return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.20,np.full(len(hf),.80/len(hf))])',
            'd = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.20*db[None]+.60*(d-dm[None]),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.20,np.full(len(hf),.80/len(hf))])')])

record(BRANCH, WEEK, 19,
    '增加日前离散覆盖；当日DA MAE20.62但日均实际减预测3.31，分块正负混合，方向错4小时；原策略DA输入敏感性2159.39元高于负荷892.52元。将中心化日前残差系数.60改为.80，保持分块中心、负荷模型和45%原预测；重点覆盖两侧价格误差，单日不支持更强方向校准。',
    edits=[('+.25*db[None]+.60*(d-dm[None])', '+.25*db[None]+.80*(d-dm[None])')])

record(BRANCH, WEEK, 20,
    '恢复完整负荷残差尺度；当日负荷MAE21.08、负荷比标准差.140，六小时残差-7.64、-25.71、26.93、-6.75，日均比接近1不能描述风险；原策略负荷敏感性9270.99元，缺额/超额均7小时、超额成本7208.67元。把负荷中心化离散.80增至1.00，保留.40中心收缩及40%原预测，不把单日大波动当成持久趋势。',
    edits=[('+.80*(r-rm[None])', '+1.00*(r-rm[None])')])

record(BRANCH, WEEK, 21,
    '由单点转为负荷日前联合情景；当日DA MAE24.89、四块实际减预测31.08、-5.03、-22.00、11.46，固定DA归因7036.50元、负荷3701.08元；负荷MAE5.13且超额成本3367.74元。使用7天配对残差，负荷中心收缩.40与离散.90，DA小时/六小时中心.15/.25及离散.90，保留35%原预测；块间反向和单日窗口不支持全天确定偏移。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.40*(.35*rm[None]+.65*rb[None]-1.)+.90*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.15*dm[None]+.25*db[None]+.90*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(BRANCH, WEEK, 22,
    '温和增加日前中心校准；当日DA预测减实际35.32且MAE35.32，四个六小时实际减预测均在-38.26至-31.98，原策略DA输入敏感性2290.18元、负荷1680.83元。将DA中心总系数.30增至.45，保留小时/分块比例、.70离散、负荷模型和25%原预测；一致性只在一天内成立，运行校准仍从前7天估计。',
    edits=[('+.30*(.25*dm+.75*db)[None]', '+.45*(.25*dm+.75*db)[None]')])

record(BRANCH, WEEK, 23,
    '日前中心做适度收缩；当日DA MAE128.87但均值偏差12.97，分块实际减预测-19.94、-97.13、34.86、30.32，方向错7小时；原策略DA输入敏感性26797.50元为主要来源。将DA中心系数.65降至.45，保留1.10离散、负荷联合情景、20%原预测和两段报价。选择依据是单日误差以离散和块间反向为主，归因大小本身不证明中心过校准或可实现收益。',
    edits=[('+.65*(.25*dm+.75*db)[None]', '+.45*(.25*dm+.75*db)[None]')])

record(BRANCH, WEEK, 24,
    '对日前中心增加分块平滑；当日DA MAE85.52、方向错6小时，原策略DA敏感性11300.69元高于负荷2385.33元；DA四块实际减预测10.85、35.61、39.35、-2.84。将DA中心内逐小时/六小时权重.6/.4改为.3/.7，保持.35总强度和完整离散，不提高方向校准总量；单日噪声不支持精细小时中心，原负荷和两价规则保留。',
    edits=[('.35*(.6*dm+.4*db)[None]', '.35*(.3*dm+.7*db)[None]')])

record(BRANCH, WEEK, 25,
    '让负荷中心更多共享比例水平；当日负荷实际/预测1.09157、比例标准差仅.008，四个六小时负荷残差均为正，原策略负荷输入敏感性1829.28元高于DA647.94元；负偏差成本1157.64元但无申报缺额/超额。将负荷中心小时/分块/全局中位数权重改为.15/.35/.50，保持.95中心强度、.85离散及两价规则。仅因一天内比例接近而增加池化，不声称跨日稳定或根据成本直接加固定申报量。',
    edits=[('(.25*rm+.75*rb)[None]', '(.15*rm+.35*rb+.50*np.median(r))[None]')])

record(BRANCH, WEEK, 26,
    '日前校准改为配对价差误差；当日DA均值偏差近零而MAE18.14，LT实际减预测在四块均约1至2元，方向错4小时；原策略DA输入敏感性2178.50元、负荷1952.23元，固定LT归因238.87元。把d改为DA残差减LT残差，在保持LT预测的情景中重构联合价差，继续原中心与离散权重及负荷模型。该改动利用两价格配对关系，LT负敏感性不证明过校准，单日也不证明长期相关性。',
    edits=[('d = ha[:,:,2]-hf[:,:,2]', 'd = (ha[:,:,2]-hf[:,:,2])-(ha[:,:,1]-hf[:,:,1])')])

record(BRANCH, WEEK, 27,
    '用负荷分布缓和单点超额；当日负荷MAE4.45、实际/预测.98895，中间两个六小时负荷残差-4.22和-4.46、其余近零，固定负荷归因5301.50元远高于价格项；超额10小时、成本4932.67元。仅对负荷加入偏向分块的.65中心校准和.90离散，以30%原预测收缩，保留原价格和上限报价；不从一天局部高估建立全天固定减量。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.65*(.25*rm[None]+.75*rb[None]-1.)+.90*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')

record(BRANCH, WEEK, 28,
    '小幅增强局部日前中心；当日DA六小时实际减预测.68、-2.88、1.50、-14.93，DA MAE19.89、方向错3小时；原策略DA输入敏感性2486.98元而负荷385.54元。将日前分块中心.35增至.50，保留.80离散及35%原预测，不采用全日固定负偏移；末块异常只是一天观测，不能确认以后同样出现。',
    edits=[('+.35*db[None]+.80*(d-dm[None])', '+.50*db[None]+.80*(d-dm[None])')])

record(BRANCH, WEEK, 29,
    '温和加强负荷中心；当日负荷MAE4.81、实际/预测.99220，四块中三块实际减预测为负；原策略超额成本1498.44元、负荷输入敏感性1633.25元，大于DA241.82元。将负荷中心从.30中性加.70校准改为.20中性加.80校准，保留.85离散、价差模型和30%原预测；一块反向及单日窗口不支持硬性全日减量。',
    edits=[('.30+.70*(.5*rm+.5*rb)[None]', '.20+.80*(.5*rm+.5*rb)[None]')])

record(BRANCH, WEEK, 30,
    '加入负荷两侧误差分布；当日负荷MAE6.90大于均值低估2.34，固定策略缺额6小时、超额7小时且超额成本2712.11元，固定负荷归因3307.85元高于DA741.24元。采用负荷小时/分块混合中心并仅保留.35强度，加完整中心化比例残差，35%原预测收缩；只修改负荷建模，一天的平均低估不足以直接统一放大申报。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.35*(.4*rm[None]+.6*rb[None]-1.)+1.00*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(BRANCH, WEEK, 31,
    '保留日前中心并增加离散覆盖；当日DA MAE23.09、价差方向错3小时，六小时实际减预测-10.38、6.13、2.74、18.73，原策略DA敏感性2671.22元明显高于负荷247.23元。仅把DA中心化残差.85改为1.00，保持.35分块中心和35%原预测；单日混合方向不足以增强固定均值校准，也不把输入敏感性当作可达后悔值。',
    edits=[('+.35*db[None]+.85*(d-dm[None])', '+.35*db[None]+1.00*(d-dm[None])')])

record(BRANCH, WEEK, 32,
    '小幅提高日前分块中心；当日DA MAE77.14、方向错6小时，四块实际减预测均负且中间两块较大，原策略DA输入敏感性8320.34元、负荷仅121.14元。将DA分块中心系数.45增至.55，保留.85离散、负荷模型及25%原预测。单日同向块均值仅支持温和修改，不假定后续持续，也不由LT负贡献推断过校准。',
    edits=[('+.45*db[None]+.85*(d-dm[None])', '+.55*db[None]+.85*(d-dm[None])')])

record(BRANCH, WEEK, 33,
    '补入日前价格情景；当日DA MAE23.94、实际减预测四块21.14、9.85、8.71、-4.93，方向错2小时；原策略DA输入敏感性2751.72元而负荷270.33元，现有模型只校准负荷。加入7天配对DA分块中心.30及中心化离散.75，保持原负荷模型、35%原预测及上限报价；不把一天前三块正误差硬编码为未来价格抬升。',
    edits=[('return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])',
            'd = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.30*db[None]+.75*(d-dm[None]),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])')])

record(BRANCH, WEEK, 34,
    '增强负荷离散而不增加均值；当日负荷MAE4.49、实际/预测1.00242，但首与第三六小时残差-4.73和3.97互相抵消；固定负荷归因2814.71元、原策略负荷敏感性567.75元，原策略超额成本429.41元。将负荷中心化离散.80增为.95，保留原中心及两价格联合模型；同日无价差方向错误不等于长期无价格风险，LT负贡献不用于过校准判断。',
    edits=[('+.80*(r-rm[None])', '+.95*(r-rm[None])')])

record(BRANCH, WEEK, 35,
    '温和加强日前局部中心；当日DA MAE20.62，前三个六小时实际减预测7.84、10.79、7.87而末块-8.48，原策略DA输入敏感性5390.21元高于负荷763.11元。把DA分块中心.30改为.45，保持.95离散、负荷和35%原预测。依据是当日块间形状而非固定/现策略归因差值；一天不能证明分块模式持续或校准已失效。',
    edits=[('+.30*db[None]+.95*(d-dm[None])', '+.45*db[None]+.95*(d-dm[None])')])

record(BRANCH, WEEK, 36,
    '增加负荷残差尺度；当日负荷MAE4.38、实际/预测.99852，第二、第三、末六小时残差-3.52、3.70、-2.30，原策略负荷敏感性854.74元高于DA213.17元；超额成本538.50元。仅把负荷中心化离散.70增至.90，保持中心和两段报价、15%原预测，覆盖相反方向局部误差；不据一天的近零均值判断长期无偏。',
    edits=[('+.70*(r-rm[None])', '+.90*(r-rm[None])')])

record(BRANCH, WEEK, 37,
    '建立日前为主的联合情景；当日DA MAE115.44、方向错8小时，固定DA归因19327.74元、负荷2666.95元；DA四块实际减预测-54.18、-66.62、-41.43、25.25，负荷日均比1.00028但超额成本2036.66元。加入7天负荷弱中心.35、离散.90以及DA分块中心.35、完整离散，保留30%原预测；单日不足以锁定未来负偏差。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.35*(rm[None]-1.)+.90*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.35*db[None]+1.00*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')

record(BRANCH, WEEK, 38,
    '平滑日前中心的小时噪声；当日DA MAE28.20、六小时实际减预测28.38、22.35、-25.15、3.07，方向错4小时；原策略DA敏感性12064.01元、负荷457.06元，DA是优先修改项。将日前中心内小时/分块权重.35/.65改为.15/.85，保持.45强度、.90离散、20%原预测及联合LT和两价结构。单日块间反向只支持有限平滑，不说明固定模型与原策略归因差异可直接变现。',
    edits=[('.45*(.35*dm+.65*db)[None]', '.45*(.15*dm+.85*db)[None]')])

record(BRANCH, WEEK, 39,
    '只引入日前不确定性；当日负荷MAE仅.832且比例标准差.006，DA MAE21.78、方向错3小时；固定DA归因2812.20元高于负荷530.97元，DA六小时实际减预测-11.23、-8.44、-2.62、15.45。使用7天DA分块中心.20与中心化残差.75，50%保留原预测以收缩新增模型；负荷和LT保持原预测，一天不支持统一价格偏移。',
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.20*db[None]+.75*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])''')

record(BRANCH, WEEK, 40,
    '收缩弱日前中心信号；当日DA MAE4.90、均值实际减预测.894，前三个六小时块均值接近零而末块2.98；原策略DA输入敏感性704.63元高于负荷49.33元，负偏差成本400.57元。把DA中心总系数.45降为.30，保留.90离散、LT处理、负荷和两段报价；此举依据有限偏差信号，不由正归因直接断言校准过强，单日也不足以取消价格不确定性。',
    edits=[('.45*(.5*dm+.5*db)[None]', '.30*(.5*dm+.5*db)[None]')])

record(BRANCH, WEEK, 41,
    '小幅提高日前分块中心强度；当日DA MAE30.02、方向错3小时，六小时实际减预测-2.76、-13.66、-15.22、6.21，原策略DA敏感性10416.48元高于负荷628.19元。将日前中心总系数.45增至.55，保持偏向分块的构成、完整离散、30%原预测及两价结构；仅响应当日局部负偏差，不能据归因差异宣称模型改进收益或持续性。',
    edits=[('+.45*(.25*dm+.75*db)[None]', '+.55*(.25*dm+.75*db)[None]')])

record(BRANCH, WEEK, 42,
    '日前中心更多向六小时池化；当日DA MAE17.66、日均偏差1.90，首六小时实际减预测-11.09，其余块接近零，原策略DA敏感性955.08元高于负荷240.67元。将DA中心内小时/分块权重.4/.6改为.2/.8，保持.50强度、.90离散及原预测25%权重；一天局部偏差不足以采用全日修正或判定长期模式。',
    edits=[('.50*(.4*dm+.6*db)[None]', '.50*(.2*dm+.8*db)[None]')])

record(BRANCH, WEEK, 43,
    '提高日前中心的全局池化；当日DA预测减实际-33.38且MAE33.38，四块实际减预测32.33至34.30，固定DA归因2518.78元、原策略DA敏感性891.64元。将DA小时/分块/全局中心权重.15/.45/.40改为.10/.30/.60，保留.65强度、完整离散与现有LT校准；因一天内各块接近而共享水平，不能据LT负贡献判定过度校准或声称跨日稳定。',
    edits=[('(.15*dm+.45*db+.40*np.median(e))[None]', '(.10*dm+.30*db+.60*np.median(e))[None]')])

record(BRANCH, WEEK, 44,
    '保留负荷校准并补充日前分布；当日负荷实际/预测.93052且四块均高估，原策略负荷输入敏感性-1493.16元不能证明过度校准；DA MAE20.92、方向错5小时、DA敏感性2638.88元，而现有策略没有DA情景。保留负荷代码，加入7天配对日前分块中心.25与中心化离散.65，保留20%原预测；单日价格块间正负混合，不写入固定方向。',
    edits=[('return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.20,np.full(len(hf),.80/len(hf))])',
            'd = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None]+.65*(d-dm[None]),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.20,np.full(len(hf),.80/len(hf))])')])

record(BRANCH, WEEK, 45,
    '日前离散提高到完整残差尺度；当日DA MAE139.09、均值偏差仅2.58、方向错12小时，四块实际减预测-2.21、54.71、-137.54、74.71，原策略DA输入敏感性29729.20元为主要来源。将日前中心化离散.85增至1.00，保持弱分块中心.25、负荷模型、30%原预测及两价规则；一天巨幅反向误差不支持增强统一均值修正。',
    edits=[('+.25*db[None]+.85*(d-dm[None])', '+.25*db[None]+1.00*(d-dm[None])')])

record(BRANCH, WEEK, 46,
    '构造日前为主的联合残差分布；当日DA MAE123.67、方向错9小时，固定DA归因37711.44元；负荷MAE4.06、固定负荷归因5633.89元，超额成本5381.14元。由固定点预测加入7天配对情景，负荷分块混合中心.45与离散.90，DA分块中心.25与完整离散，保留35%原预测；当日DA分块正负交替，不推断跨日偏差持续。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.45*(.4*rm[None]+.6*rb[None]-1.)+.90*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None]+1.00*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(BRANCH, WEEK, 47,
    '降低极端比例对负荷迁移的影响；当日负荷MAE28.75、比例标准差.265，18时预测101.97而实际204.78、比值2.008，5时则预测262.64而实际175.09；原策略负荷敏感性5370.86元明显高于DA473.33元。将负荷误差构成由加法/比例各.50改为.70/.30，保持中心、离散、情景权重与价格模型，减少把单日低分母比值放大到新负荷水平。该混合不代表比例误差长期无效。',
    edits=[('load_error = .5*(ha[:,:,0]-hf[:,:,0])+.5*current[None,:,0]*(r-1.)',
            'load_error = .70*(ha[:,:,0]-hf[:,:,0])+.30*current[None,:,0]*(r-1.)')])

record(BRANCH, WEEK, 48,
    '进一步平滑负荷中心；当日负荷MAE3.70、实际/预测.99737，前两块实际减预测1.73和.66、后两块-2.80和-2.47，原策略负荷敏感性314.32元大于DA103.84元。将负荷中心内小时/分块权重.3/.7改为.2/.8，保留弱中心强度.30、.95离散和35%原预测；单日均值近零但块间反向，支持有限池化而非固定减量。',
    edits=[('(.3*rm[None]+.7*rb[None]-1.)', '(.2*rm[None]+.8*rb[None]-1.)')])

record(BRANCH, WEEK, 49,
    '让价格压力情景共享已校准负荷中心；当日负荷MAE11.57、实际/预测.97100、四个六小时实际减预测均负，原策略负荷敏感性9790.93元且超额成本10321.14元。原价格上下压力情景占30%权重但负荷仍为原预测；将二者负荷改为现有历史负荷情景的逐小时中位数，保留价格压力幅度、权重及其他代码。DA负敏感性不作为过校准结论，单日高估不直接写死减量。',
    edits=[('high = current.copy()', 'high = current.copy()\n    stress_load = np.median(x[:,:,0],axis=0)\n    low[:,0] = stress_load\n    high[:,0] = stress_load')])

record(BRANCH, WEEK, 50,
    '收缩日前中心并保留完整离散；当日DA MAE26.26但均值偏差2.84，六小时实际减预测19.41、-12.28、-4.00、-14.51，方向错5小时；原策略DA敏感性6183.38元为主，负荷/LT负贡献不证明过校准。将DA中心总强度.70降至.55，保留中心构成、完整离散、20%原预测以及负荷和两价结构；单日块间反向只支持谨慎中心估计，不意味着未来均值为零。',
    edits=[('+.70*da_center[None]', '+.55*da_center[None]')])
