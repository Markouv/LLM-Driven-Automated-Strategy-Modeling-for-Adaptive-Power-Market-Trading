"""Kov: week 37, explicitly authored with-attribution proposals.

Only the permitted one-day packets informed these edits. This file records
individual decisions and never evaluates or selects among strategies.
"""
from record_three_day_proposals import record


def submit():
    record('with_attribution', 37, 1,
        'Kov：单日负荷实际/预测0.94465、小时比率标准差0.0056，四块负荷误差均为负，固定参考负荷贡献11749元；既有策略当日负荷敏感性-2048元并非过度校准证明。保留0.85块中心校准，仅把负荷中心化残差振幅0.85降至0.55，避免以很窄的一日负荷离散度支持较强扰动；7天运行校准仍独立，未推断跨日稳定。',
        edits=[('.85*np.clip(r-rm[None],-.30,.30)', '.55*np.clip(r-rm[None],-.30,.30)')])

    record('with_attribution', 37, 2,
        'Kov：单日负荷比率1.0981，四块实际负荷均高于预测，缺额成本8550元且15小时缺额；固定参考负荷贡献7968元、日前贡献2481元。原策略已做完整块负荷校准，现改为25%小时中位数与75%块中位数，保留残差和报价结构以增加时段分辨率；负荷负敏感性不作为过校准结论，单日不能确认未来误差。',
        edits=[('1.00*(rb[None]-1.)', '1.00*(.25*rm[None]+.75*rb[None]-1.)')])

    record('with_attribution', 37, 3,
        'Kov：单日负荷MAE19.36、比率离散0.1444，日前MAE97.83，13与16时价差方向错误；固定参考负荷/日前贡献12483/24261元，实际缺额19491元。由固定策略改为7天配对负荷和日前残差情景，负荷温和收缩，日前混合小时与块中心并限制中心化极端残差，原预测占40%；这是针对本日双重误差的一份联合分布提案，不声称多日规律。',
        body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.50*(rb[None]-1.)+.55*np.clip(r-rm[None],-.30,.30),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.60*(.50*dm[None]+.50*db[None])+.75*np.clip(d-dm[None],-180.,180.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])''')

    record('with_attribution', 37, 4,
        'Kov：单日负荷平均比率1.0071但小时离散0.0319、缺额成本3578元；参考归因2407元全部来自负荷，价差方向无错。将固定策略改为仅负荷的7天配对比率情景，比率限制0.85至1.15再取65%修正，保留45%原预测权重；不因日前MAE25.9另增价格参数，一日证据不足以确认持续负荷偏差。',
        body='''r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.85,1.15)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= 1.+.65*(r-1.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])''')

    record('with_attribution', 37, 5,
        'Kov：单日负荷MAE32.77、比率离散0.2405，日前MAE105.62且5小时价差误向，其中20时预测价差-616而实际255；参考负荷/日前贡献52506/104991元。固定策略改为配对7天负荷与日前情景，保留较宽但有界残差以表达两类联合波动，并留30%原预测权重；末块日前误差-128只是一日现象，不固化20时例外。',
        body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.65*(rb[None]-1.)+.75*np.clip(r-rm[None],-.45,.45),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.55*db[None]+.85*np.clip(d-dm[None],-400.,400.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')

    record('with_attribution', 37, 6,
        'Kov：负荷单日MAE仅0.86且比率0.9998，日前MAE106.67、5次价差误向，参考日前贡献77733元而负荷693元。由固定策略改为只建日前7天残差情景，块/小时中心混合及有界残差表达价格不确定性，35%权重保留原预测；不将混合符号误差概括为持续偏置。',
        body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.60*(.30*dm[None]+.70*db[None])+.75*np.clip(d-dm[None],-220.,220.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

    record('with_attribution', 37, 7,
        'Kov：单日负荷比率1.1007且四块实际负荷均偏高，16小时缺额、成本21109元，参考负荷贡献9714元；两个近零价差误向的参考长协/日前贡献各596元。由固定策略改为以负荷校准为主的7天配对情景，并对两价格残差共同作45%收缩，保留30%原预测；一天不能确认这些方向将持续。',
        body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.75*(rb[None]-1.)+.60*np.clip(r-rm[None],-.30,.30),0.)
x[:,:,1:] = np.maximum(current[None,:,1:]+.45*(ha[:,:,1:]-hf[:,:,1:]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')

    record('with_attribution', 37, 8,
        'Kov：单日日前MAE38.81、四次价差误向，第三块日前残差为负而其余为正；参考日前贡献15422元、当前日前敏感性14929元。原策略日前中心化残差系数只有0.30，现提高到0.60并限幅120，增加块内方向不确定性；负荷负敏感性不是过校准证明，本次保留负荷逻辑，单日证据不支持确定性价格平移。',
        edits=[('.30*(d-dm[None])', '.60*np.clip(d-dm[None],-120.,120.)')])

    record('with_attribution', 37, 9,
        'Kov：单日负荷比率0.9991且MAE0.96，日前MAE80.14、四次价差误向，参考日前贡献65892元、当前敏感性55987元。保留原价格中心和50%原预测权重，将日前中心化残差系数0.55增至0.80、限幅140增至180以体现误向时的价格离散；没有新增负荷校准，也不声称单日尾部会重复。',
        edits=[('.55*np.clip(d-dm[None],-140.,140.)', '.80*np.clip(d-dm[None],-180.,180.)')])

    record('with_attribution', 37, 10,
        'Kov：单日负荷比率0.9951、小时离散0.0354，参考负荷贡献4363元、当前负荷敏感性3696元；日前四块误差相近且价差方向无错、参考日前贡献零。仅对既有负荷比率输入加0.90至1.10的温和截断，减少少量历史极端比例影响，其余校准不动；负价格敏感性不被解释为过校准，单日支持有限。',
        edits=[('r = safe_ratio(ha[:,:,0],hf[:,:,0])', 'r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.90,1.10)')])

    record('with_attribution', 37, 11,
        'Kov：单日负荷比率0.9382、MAE24.35，末块实际减预测-42.33而第三块+3.10；参考负荷贡献26553元，当前负荷敏感性22416元。原策略仅以0.20块中心校准，现提高为0.45并混入25%小时中位数，保留残差及原预测权重，让不同时段的负荷水平得到温和修正；不从单日推断持续下降。',
        edits=[('.20*(rb[None]-1.)', '.45*(.25*rm[None]+.75*rb[None]-1.)')])

    record('with_attribution', 37, 12,
        'Kov：单日日前MAE111.09、7小时价差误向，第二/第三块残差+72.19/-71.02；当前日前敏感性53744元，负偏差成本8266元。既有两段报价继续使用0/2000端点，日前中心由65%分块加35%全日改成85%分块加15%全日，以减少相反块误差被全日中心抵消；固定参考长协贡献含交互，当前长协敏感性约-1元，不据此盲目增大长协校准。只有一日证据。',
        edits=[('bias = .65*np.repeat(np.median(block,axis=0),6)+.35*np.median(e)', 'bias = .85*np.repeat(np.median(block,axis=0),6)+.15*np.median(e)')])

    record('with_attribution', 37, 13,
        'Kov：单日负荷比率0.9939且离散0.0046，日前MAE157.56、7次价差误向，17时预测/实际价差-680.9/48.9；参考日前贡献108774元，当前日前敏感性61621元。保留既有分块中心、有界价格残差及两段端点报价，仅将原预测情景权重35%降至20%、历史情景提高至80%，减少单点价格对极端误向的支配；不认为一天极端误差必然持续。',
        edits=[('np.r_[.35,np.full(len(hf),.65/len(hf))]', 'np.r_[.20,np.full(len(hf),.80/len(hf))]')])

    record('with_attribution', 37, 14,
        'Kov：单日负荷比率1.0351，四块实际负荷均高于预测，19小时缺额、成本5944元；日前四块均低估22至31，8/9时价差误向，参考负荷/日前贡献2424/1329元。固定策略改为7天配对校准，负荷块中心与残差收缩、日前块中心与残差收缩共同建模，原预测35%；所有方向仅来自本日，运行仍用前7天估计。',
        body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.80*(rb[None]-1.)+.50*np.clip(r-rm[None],-.15,.15),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.70*db[None]+.40*np.clip(d-dm[None],-90.,90.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

    record('with_attribution', 37, 15,
        'Kov：单日前价格四块实际减预测均为负，7时预测价差-8.9而实际56.3；参考日前贡献8465元，当前日前敏感性8722元。既有负荷和两段报价保留，将日前混合中心修正系数0.35提高为0.65，仍按7天估计且保留0.35残差振幅，针对较一致的块中心偏差而不写死某一小时；负荷离散0.1797及两侧偏差成本使本次避免同时重构负荷。单日不能确认持续性。',
        edits=[('.35*(.25*dm+.75*db)[None]', '.65*(.25*dm+.75*db)[None]')])

    record('with_attribution', 37, 16,
        'Kov：单日负荷比率1.0153、15小时缺额，参考负荷贡献2662元；日前第二块低估42.62、8/9时误向，参考日前贡献1324元。固定策略改为温和的7天联合情景，负荷仅60%块中心加50%有界残差，日前保留分块中心与离散度，45%原预测权重限制单日证据下的幅度；不把单日偏差当作跨日趋势。',
        body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.60*(rb[None]-1.)+.50*np.clip(r-rm[None],-.12,.12),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.70*db[None]+.50*np.clip(d-dm[None],-100.,100.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])''')

    record('with_attribution', 37, 17,
        'Kov：单日负荷比率1.0004、MAE1.07、离散0.0078，参考813元仅来自负荷，价差方向无错。固定策略仅增加很小的负荷不确定性：7天比率截至0.97至1.03后取35%修正，历史总权重30%、原预测70%；价格保持原输入，避免因本日MAE25.02但无货币贡献扩大价格修改。单日支持有限。',
        body='''r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.97,1.03)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= 1.+.35*(r-1.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.70,np.full(len(hf),.30/len(hf))])''')

    record('with_attribution', 37, 18,
        'Kov：单日负荷比率0.9058、四块实际负荷均偏低且MAE31.48，参考负荷贡献34215元、当前敏感性12461元，但实际仍有10093元缺额成本。保留既有负荷水平校准，仅把未限幅的1.05倍负荷中心化加性残差改为0.80倍、上下60MW截断，平衡均值高估与部分缺额并限制尾部驱动；不是由负日前敏感性推定过校准，一日无法确认尾部规律。',
        edits=[('1.05*(le-lm[None])', '.80*np.clip(le-lm[None],-60.,60.)')])

    record('with_attribution', 37, 19,
        'Kov：单日负荷比率1.0137、四块实际负荷均略高，18小时缺额成本4414元；参考负荷3307元、日前仅160元且只在近零价差一小时误向。固定策略改为仅负荷的7天块中心加有界残差情景，35%原预测权重；本次不放大价格参数，且不把小幅一日偏差视为持续规律。',
        body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.80*(rb[None]-1.)+.65*np.clip(r-rm[None],-.12,.12),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

    record('with_attribution', 37, 20,
        'Kov：单日负荷离散0.1221已有负荷情景；日前17时预测价差-12.5而实际48.9，参考日前贡献8397元、当前敏感性7401元。保留负荷代码，新增日前7天配对残差：50%小时/块混合中心加50%有界残差，以表达小MAE下仍有成本的符号错误；原预测40%与原报价方式不变，不把17时写成确定性例外。只有一日反馈。',
        edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])',
'''    d = ha[:,:,2]-hf[:,:,2]
    dm = np.median(d,axis=0)
    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
    x[:,:,2] = np.maximum(current[None,:,2]+.50*(.50*dm[None]+.50*db[None])+.50*np.clip(d-dm[None],-80.,80.),0.)
    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])''')])

    record('with_attribution', 37, 21,
        'Kov：单日负荷四块实际减预测均略正、比率1.00345，13小时缺额、成本1235元；参考负荷贡献895元、当前负荷敏感性876元，价差方向无错。保留高达65%的原预测权重，仅将既有负荷块中心系数0.20提高为0.40，做小幅水平校准；不依据负日前敏感性断言价格过校准，单日窄幅负荷证据不支持大改。',
        edits=[('.20*lb[None]', '.40*lb[None]')])

    record('with_attribution', 37, 22,
        'Kov：单日负荷MAE24.66、缺额成本22007元，日前MAE115.21、6次价差误向，当前日前敏感性31199元。既有联合情景继续使用，将全部封顶报价改为0/2000两个允许端点的两段优化，使同一情景下申报总量与实际成交量可分离，回应缺额与价格方向风险并存；没有运行比较，也未据一天推定收益改善。',
        edits=[('return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])', 'return expected_two_price(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))],price_grid=np.array([0.,2000.]))')])

    record('with_attribution', 37, 23,
        'Kov：单日前实际减预测四块均为负，MAE155.19，8次价差误向；参考日前贡献127794元、当前日前敏感性98482元。既有净价差残差已包含块与小时中心，本次只将原预测权重40%降至25%、校准情景提高至75%，降低错误原价格单点的影响；负荷比率离散0.3206且均值不代表全部小时，保留原负荷模型。仅一日证据，不宣称未来同向。',
        edits=[('np.r_[.40,np.full(len(hf),.60/len(hf))]', 'np.r_[.25,np.full(len(hf),.75/len(hf))]')])

    record('with_attribution', 37, 24,
        'Kov：单日负荷MAE等于低估均值3.195、比率1.0171且离散0.0079，20小时缺额成本4258元；参考负荷贡献1478元、当前1474元，价差方向无错。将原负荷块中心系数0.50增至0.80，维持很窄的中心化残差与其余报价设置，使已有校准更重视共同水平；当日无价格贡献不等于未来无风险，单日证据不足以确认持续低估。',
        edits=[('.50*(rb[None]-1.)', '.80*(rb[None]-1.)')])

    record('with_attribution', 37, 25,
        'Kov：单日负荷比率1.0165、离散0.0108，四块实际均偏高，19小时缺额成本5032元；参考负荷1750元、日前159元，唯一误向为近零价差。由固定策略改为仅负荷7天情景，以75%块中心加40%窄幅中心化残差校准，保留40%原预测；不为一次近零误向增加价格模型，单日结论只用于这份保守提案。',
        body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.75*(rb[None]-1.)+.40*np.clip(r-rm[None],-.06,.06),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])''')

    record('with_attribution', 37, 26,
        'Kov：单日负荷比率0.9947且无缺额/超额成本，日前平均偏差近零但第一/第三块实际减预测约+19.88/-22.15、3次价差误向；当前日前敏感性16281元。保留负荷及两段端点报价，把净价差中心从0.10块中位数改为0.30块加0.25小时中位数，表达均值抵消下的时段差异；负长协敏感性含固定校准交互，不据此声称过校准或多日规律。',
        edits=[('+.10*db[None]+.95*(d-dm[None])', '+.30*db[None]+.25*dm[None]+.95*(d-dm[None])')])

    record('with_attribution', 37, 27,
        'Kov：单日负荷比率1.0028且当前负荷敏感性669元；日前MAE119.14，第二/第四块残差-77.07/+69.33，3次价差误向、当前日前敏感性26255元。保留小时中心和联合残差，将净价差块中心系数0.15提高为0.45，避免接近零的全日均值掩盖块差异；不为单日幅度写入固定小时修正，运行仍仅使用此前7天。',
        edits=[('+.15*db[None]+.85*(d-dm[None])', '+.45*db[None]+.85*(d-dm[None])')])

    record('with_attribution', 37, 28,
        'Kov：单日四块实际负荷均高于预测，负荷比率1.0296、17小时缺额成本8849元；当前负荷敏感性3617元而日前828元。保留已有价格情景和负荷残差，将负荷块中心系数0.50提高为0.85以加强温和水平修正；参考日前8867元与当前敏感性不同，不能直接视为可实现改善。仅一日支持，不声称持续低估。',
        edits=[('.50*(rb[None]-1.)', '.85*(rb[None]-1.)')])

    record('with_attribution', 37, 29,
        'Kov：单日负荷比率0.9445、离散0.0083，原负荷校准下缺额成本为零；日前平均偏差接近零但MAE113.19、6次价差误向，当前日前敏感性26804元。保留配对负荷及价格残差，将原预测权重45%降至30%，增强既有价格不确定性表达；负荷负敏感性-750元不是过校准证明，不另据此重写负荷。一天不足确认未来尾部。',
        edits=[('np.r_[.45,np.full(len(hf),.55/len(hf))]', 'np.r_[.30,np.full(len(hf),.70/len(hf))]')])

    record('with_attribution', 37, 30,
        'Kov：单日负荷MAE等于低估均值3.746、比率1.0205且离散0.0091，21小时缺额成本4674元；当前负荷敏感性1623元，已有日前模型对应较大的价格敏感性11419元。保留既有日前策略，新增小幅负荷块中心与窄幅残差校准，处理此前没有建模的共同负荷低估；只使用7天运行窗口重新估计，不把本日量值固化到未来。',
        edits=[('    x[:,:,2] = np.maximum(current[None,:,2]+.45*(.20*dm[None]+.80*db[None])+.75*np.clip(d-dm[None],-250.,250.),0.)',
'''    r = safe_ratio(ha[:,:,0],hf[:,:,0])
    rm = np.median(r,axis=0)
    rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
    x[:,:,0] *= np.maximum(1.+.65*(rb[None]-1.)+.35*np.clip(r-rm[None],-.05,.05),0.)
    x[:,:,2] = np.maximum(current[None,:,2]+.45*(.20*dm[None]+.80*db[None])+.75*np.clip(d-dm[None],-250.,250.),0.)''')])

    record('with_attribution', 37, 31,
        'Kov：单日前MAE103.79，四块实际减预测+81.45/-120.05/-69.45/+62.85，4次价差误向；当前日前敏感性32531元远高于负荷2136元。保留既有有界残差和50%原预测权重，把小时/块混合中心系数0.35提高为0.60，增强相反块水平的表达；不依据全日偏差作统一平移，单日不能确认这些时段结构持续。',
        edits=[('.35*(.35*dm[None]+.65*db[None])', '.60*(.35*dm[None]+.65*db[None])')])

    record('with_attribution', 37, 32,
        'Kov：单日负荷比率1.0300，四块实际负荷均高、17小时缺额成本7372元；参考负荷贡献3352元、当前3341元，价差方向无错。原负荷情景已经收缩中心和残差，本次把原预测权重60%降至45%、校准情景40%增至55%，让已有负荷信息更充分进入同一优化；价格保持输入，单日不构成持续低估证据。',
        edits=[('np.r_[.60,np.full(len(hf),.40/len(hf))]', 'np.r_[.45,np.full(len(hf),.55/len(hf))]')])

    record('with_attribution', 37, 33,
        'Kov：单日负荷平均比率0.9996但块均值先正后负、离散0.0260，参考负荷3619元、当前3211元；价格贡献较小。保留既有混合负荷中心，将未限幅0.90倍中心化比率残差改为0.65倍且截于正负0.10，避免近中性窄幅负荷下过宽历史扰动主导；该调整是保守分布收缩，不宣称已证实过度校准。只依据一天。',
        edits=[('.90*(r-rm[None])', '.65*np.clip(r-rm[None],-.10,.10)')])

    record('with_attribution', 37, 34,
        'Kov：单日负荷MAE27.10、比率离散0.1890，第三块实际减预测+8.48而末块-34.44，缺额/超额成本12799/578元；参考27230元全部由负荷贡献，价差方向无错。固定策略改为加性负荷联合历史情景，混合小时与块中心并保留有界残差、35%原预测权重，不把接近1的平均比率当作无误差；单日不足判断持续方向。',
        body='''le = ha[:,:,0]-hf[:,:,0]
lm = np.median(le,axis=0)
lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.60*(.25*lm[None]+.75*lb[None])+.75*np.clip(le-lm[None],-65.,65.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

    record('with_attribution', 37, 35,
        'Kov：单日负荷比率离散仅0.0051、当前负荷敏感性447元；日前MAE123.93、6次价差误向，首/次块残差-161.38/+65.93，当前日前敏感性74984元。既有日前中心从0.55块中位数改为0.75倍的20%小时加80%块混合中心，保留原尾部截断与权重；增加时段水平表达而不写死本日极端值，单日结构未被视为稳定。',
        edits=[('.55*db[None]', '.75*(.20*dm[None]+.80*db[None])')])

    record('with_attribution', 37, 36,
        'Kov：单日前全日偏差3.87但四块残差-88.20/+41.78/-25.53/+56.48，6次价差误向，当前日前敏感性47451元；两段策略已有负/正偏差成本8387/4902元。保持既有联合残差和端点报价，将日前中心0.40块中位数改为0.60块加0.15小时中位数，表示被全日均值抵消的时段差别；只用运行7天重新估计，不预设本日结构重复。',
        edits=[('+.40*db[None]+.95*(d-dm[None])', '+.60*db[None]+.15*dm[None]+.95*(d-dm[None])')])

    record('with_attribution', 37, 37,
        'Kov：单日负荷比率0.9935、离散0.1315，缺额7105元与超额6861元同时存在；参考15707元全部来自负荷，价差方向无错。由固定策略改为负荷7天比率情景，温和块中心加双侧有界残差、原预测40%，同时表示少买与多买可能；不对零参考价格贡献另增价格模型，也不从一天声称持续均值偏差。',
        body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.50*(rb[None]-1.)+.75*np.clip(r-rm[None],-.30,.30),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])''')

    record('with_attribution', 37, 38,
        'Kov：单日负荷MAE3.13，日前MAE136.69、6次价差误向，前两块实际减预测+122.09/+140.93而第三块-82.97；当前日前敏感性34069元。既有价格中心仅0.40倍小时/块混合，本次提高为0.70，保留中心化残差、负荷模型和35%原预测权重；分块处理避免直接使用全日59.27平移，单日不能建立持续性。',
        edits=[('.40*(.25*dm[None]+.75*db[None])', '.70*(.25*dm[None]+.75*db[None])')])

    record('with_attribution', 37, 39,
        'Kov：单日负荷MAE3.71、比率离散0.0242，首块误差为正、其余为负，当前负荷敏感性1898元；价差方向无错且参考价格贡献为零。保留既有负荷中心与锚情景，将0.95倍无界加性残差改为0.65倍并截至正负12MW，使残差幅度与本日温和变动相称；负价格敏感性不被解释为过校准，一日证据有限。',
        edits=[('.95*(le-lm[None])', '.65*np.clip(le-lm[None],-12.,12.)')])

    record('with_attribution', 37, 40,
        'Kov：单日负荷比率1.0197、四块实际负荷均高、15小时缺额成本5868元；当前负荷敏感性3178元、日前1063元。此前只建日前情景，现增加75%块负荷中心和50%有界中心化比率残差，保留60%原预测权重及原价格表达；以小幅联合负荷校准处理已观测缺口，未把一日偏差推断为未来趋势。',
        edits=[('    x[:,:,2] = np.maximum(current[None,:,2]+.30*(.40*dm[None]+.60*db[None])+.65*np.clip(d-dm[None],-120.,120.),0.)',
'''    r = safe_ratio(ha[:,:,0],hf[:,:,0])
    rm = np.median(r,axis=0)
    rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
    x[:,:,0] *= np.maximum(1.+.75*(rb[None]-1.)+.50*np.clip(r-rm[None],-.12,.12),0.)
    x[:,:,2] = np.maximum(current[None,:,2]+.30*(.40*dm[None]+.60*db[None])+.65*np.clip(d-dm[None],-120.,120.),0.)''')])

    record('with_attribution', 37, 41,
        'Kov：单日前MAE129.04、5次价差误向，末块实际减预测-236.53且20时预测/实际价差-603/255；当前日前敏感性90919元。既有200元残差截断偏窄于本日可见冲击，扩大为400元并把原预测权重55%降至40%，在保留中心和负荷模型下表达较大价格不确定性；不是把本日冲击当作未来确定值，也未试算候选收益。',
        edits=[('.75*np.clip(d-dm[None],-200.,200.)', '.75*np.clip(d-dm[None],-400.,400.)'),
               ('np.r_[.55,np.full(len(hf),.45/len(hf))]', 'np.r_[.40,np.full(len(hf),.60/len(hf))]')])

    record('with_attribution', 37, 42,
        'Kov：单日前MAE143.60、8次价差误向，当前日前敏感性60113元，实际超额304元、正偏差5579元；负荷比率0.9685且已有负荷校准。保留整个联合情景，仅将封顶单一成交规则改为0/2000端点两段优化，允许相同申报量的不同成交比例，回应价格方向不确定性；这是一份结构提案，未据一天或未运行结果宣称改进。',
        edits=[('return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])', 'return expected_two_price(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))],price_grid=np.array([0.,2000.]))')])

    record('with_attribution', 37, 43,
        'Kov：单日负荷四块实际减预测均略负，平均比率0.9962、离散0.0081，参考负荷贡献1259元、当前1232元；价格MAE小且价差方向无错。保留60%原预测权重，将负荷块中心系数0.15提升至0.40，使轻微水平偏差得到温和校准，不新增价格模型；仅一日证据，未称存在持续高估。',
        edits=[('.15*lb[None]', '.40*lb[None]')])

    record('with_attribution', 37, 44,
        'Kov：单日四块日前实际减预测均负，第三块-81.76、6次价差误向，当前日前敏感性83492元；负荷没有缺额成本。保留两段端点报价及联合残差，将净价差块中心系数0.30提高至0.55、小时中心仍为0.30，强化跨小时共享部分而不增大残差振幅；校准量仍由运行7天估计，不能从一天确认长期方向。',
        edits=[('+.30*db[None]+1.00*(d-dm[None])', '+.55*db[None]+1.00*(d-dm[None])')])

    record('with_attribution', 37, 45,
        'Kov：单日负荷比率0.9259且既有校准下当前负荷敏感性620元；日前全日偏差仅-8.52、MAE108.32、5次价差误向，当前日前敏感性31292元。保留价格中心和权重，把原1.15倍无界中心化日前残差改成0.90倍并截于正负350，继续表达波动但不额外放大单次历史尾部；这不是已证实过校准的判断，单日波动结构不代表多日稳定。',
        edits=[('1.15*(d-dm[None])', '.90*np.clip(d-dm[None],-350.,350.)')])

    record('with_attribution', 37, 46,
        'Kov：单日负荷MAE21.79、比率离散0.1403，第一块实际减预测+2.38、第三块-15.71；缺额8326元与超额5435元并存，参考19300元全部为负荷。固定策略改为仅负荷加性历史情景，用小时/块混合中心与双侧有界残差、40%原预测权重表示两边风险；价差方向无错，不另加价格校准，只有一日反馈。',
        body='''le = ha[:,:,0]-hf[:,:,0]
lm = np.median(le,axis=0)
lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.55*(.40*lm[None]+.60*lb[None])+.80*np.clip(le-lm[None],-60.,60.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])''')

    record('with_attribution', 37, 47,
        'Kov：单日负荷比率1.0365、MAE17.85，末块实际减预测+16.06但第三块为负，12小时缺额成本17111元；当前负荷敏感性9759元、参考价格贡献零。只把既有负荷小时/块混合中心系数0.50增至0.80，保留双侧残差及价格模型，重点调整分时负荷水平；不做全日固定加量，也不把单日欠估当作趋势。',
        edits=[('.50*(.30*lm[None]+.70*lb[None])', '.80*(.30*lm[None]+.70*lb[None])')])

    record('with_attribution', 37, 48,
        'Kov：单日负荷比率0.9966、离散0.0173，前三块实际减预测为负、末块+1.84，参考负荷2335元、当前1640元；价差方向无错且价格归因零。将原负荷小时/块混合中心系数0.20提高为0.40，保留原中心化残差与40%原预测权重，使弱中心能反映块间反向误差；均值近1不等于逐时无误差，仅单日证据。',
        edits=[('.20*(.50*rm[None]+.50*rb[None]-1.)', '.40*(.50*rm[None]+.50*rb[None]-1.)')])

    record('with_attribution', 37, 49,
        'Kov：单日负荷MAE1.79且当前负荷敏感性645元；日前MAE131.74、9次价差误向，末块实际减预测-193.81，当前日前敏感性79072元。保留有界日前残差及混合中心，将原预测权重50%降至30%、历史情景增至70%，弱化高误向原价格的单点作用；没有额外负荷模型，未把本日尾部或反事实敏感性视为可达收益。只有一天。',
        edits=[('np.r_[.50,np.full(len(hf),.50/len(hf))]', 'np.r_[.30,np.full(len(hf),.70/len(hf))]')])

    record('with_attribution', 37, 50,
        'Kov：单日负荷比率1.0403、离散0.1739，块误差+10.92/-18.20/+18.57/-0.29；两段报价21小时低于上限，负偏差成本19267元，当前负荷敏感性4238元高于日前1434元。保留两段报价与配对价格残差，将负荷中心的小时中位数权重0.10增至0.25、中性权重0.35降至0.20、块权重仍0.55，以增加块内负荷水平分辨率；一天不足证明较低成交比例本身有误，不强制改成交量。',
        edits=[('.55*block[None]+.10*rm[None]+.35+', '.55*block[None]+.25*rm[None]+.20+')])


if __name__ == '__main__':
    submit()
