"""Kov: week 40, with-attribution, fifty explicit one-day-informed proposals.

Only case-specific source edits or authored bodies are applied here. This script
does not evaluate strategies or select among candidate policies.
"""
from record_three_day_proposals import record

BRANCH = 'with_attribution'
WEEK = 40


record(BRANCH, WEEK, 1,
    '001：当日负荷实际/预测0.9445，四块比率0.944/0.947/0.944/0.943，基准负荷贡献26613元；现策略负荷反事实-1443元只表示给定校准背景的输入敏感性，不证明过度校准。保留负荷块中心，残差系数0.35改0.25，使这次近似同幅的负荷偏差主要由中心承担；一天不足以认定跨日稳定。',
    edits=[('.95*(rb[None]-1.)+.35*np.clip(r-rm[None],-.30,.30)',
            '.95*(rb[None]-1.)+.25*np.clip(r-rm[None],-.30,.30)')])

record(BRANCH, WEEK, 2,
    '002：当日负荷MAE23.89MW但均值偏差仅0.96MW，四块实际/预测0.924/1.016/1.075/1.047，现策略负荷贡献31163元，超额成本27397元；从固定策略加入负荷联合经验情景，用0.25的六小时中心和0.85的截断小时残差，保留45%原预测，处理日均掩盖的小时误差。价格误差较小不另校准；仅一天证据，运行统计仍用前7天。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.25*(rb[None]-1.)+.85*np.clip(r-rm[None],-.35,.35),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])''')

record(BRANCH, WEEK, 3,
    '003：当日日前预测高估39.68元/MWh，四块实际减预测均负（-32.84至-45.68），6小时价差方向错误；当前日前输入贡献6353元，负荷仅428元。将日前中心系数0.60升到0.75，保留原小时/块各半中心、残差和40%原预测权重；一天不足以确定未来同向偏差。',
    edits=[('+.60*(.50*dm[None]+.50*db[None])',
            '+.75*(.50*dm[None]+.50*db[None])')])

record(BRANCH, WEEK, 4,
    '004：当日负荷日均接近无偏，但块实际减预测由-5.01到+2.74MW，现策略负荷输入贡献2102元并有7个不足及4个超额小时；日前贡献1286元。仅将负荷残差系数0.45升到0.60，以保留更多小时量误差的不确定性，维持弱中心与70%原预测权重；这是一日观察而非持续模式。',
    edits=[('+.45*(r-rm[None])','+.60*(r-rm[None])')])

record(BRANCH, WEEK, 5,
    '005：当日日前MAE103.00元/MWh、9小时价差方向错，四块实际减预测-16.72/-13.77/-96.07/-141.34，现策略日前贡献17648元高于负荷5959元。将日前0.55块中心改为0.65倍的35%小时加65%块中心，保留原联合残差和权重，适度表达块内时点差异；仅一天，不推断后续重复。',
    edits=[('+.55*db[None]+1.05*np.clip(d-dm[None],-400.,400.)',
            '+.65*(.35*dm[None]+.65*db[None])+1.05*np.clip(d-dm[None],-400.,400.)')])

record(BRANCH, WEEK, 6,
    '006：当日负荷MAE0.89MW，日前MAE77.74元/MWh，块实际减预测+92.17/+15.47/-84.99/-85.42，固定策略日前输入贡献42123元且7小时价差方向错。新增日前分块中心0.50与截断残差0.85的经验情景，原预测占50%，保留负荷和长协预测；该分时误差仅观测一天，前7天用于运行估计。',
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.50*db[None]+.85*np.clip(d-dm[None],-200.,200.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])''')

record(BRANCH, WEEK, 7,
    '007：当日负荷实际/预测1.0682，四块1.063至1.071，15个不足小时、负荷不足成本5313元，当前负荷输入贡献3663元；将负荷混合中心系数0.55升至0.70，保持残差、情景权重与价格不变。长协负贡献不作为反向价格校准依据；仅一天证据，不声称偏差持续。',
    edits=[('1.+.55*(.40*rm[None]+.60*rb[None]-1.)',
            '1.+.70*(.40*rm[None]+.60*rb[None]-1.)')])

record(BRANCH, WEEK, 8,
    '008：当日负荷比率0.9298，四块0.926至0.932，块间变化小；当前不足成本1101元、超额331元，负荷反事实-3320元不代表可直接实现的收益或过度校准。保留完整负荷中心，将残差系数0.35降至0.20以减少中心以外的量摆动；不因一天小样本改动日前校准方向。',
    edits=[('+.35*np.clip(r-rm[None],-.10,.10)',
            '+.20*np.clip(r-rm[None],-.10,.10)')])

record(BRANCH, WEEK, 9,
    '009：当日日前实际减预测8.51元/MWh且四块均正（3.99至12.26），3个价差方向错误，日前输入贡献3798元；负荷均值几乎无偏。由固定策略加入较弱日前块校准0.35及0.50截断残差，70%权重仍放原预测，暂不校准负荷；仅一天信号，不将其外推为长期趋势。',
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.35*db[None]+.50*np.clip(d-dm[None],-100.,100.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.70,np.full(len(hf),.30/len(hf))])''')

record(BRANCH, WEEK, 10,
    '010：当日负荷实际/预测0.9808、四块均低于1，现策略6个超额小时且超额成本3680元，负荷输入贡献3662元；日前贡献3222元且已有0.85块校准。仅将负荷中心幅度0.80升至0.90，保留截断与残差防止把一日负荷高估直接当成永久比例。',
    edits=[('1.+.80*(.25*rm[None]+.75*rb[None]-1.)',
            '1.+.90*(.25*rm[None]+.75*rb[None]-1.)')])

record(BRANCH, WEEK, 11,
    '011：当日负荷MAE33.01MW，四块比率0.901/0.909/1.021/0.896，超额成本13001元，当前负荷输入贡献16067元显著高于日前1874元。将负荷混合中心幅度0.60增至0.75，保留25%小时与75%块结构及宽残差，让多数块的负荷高估获得更充分但非完整校准；单日不能确定偏差持续。',
    edits=[('1.+.60*(.25*rm[None]+.75*rb[None]-1.)',
            '1.+.75*(.25*rm[None]+.75*rb[None]-1.)')])

record(BRANCH, WEEK, 12,
    '012：当日日前块实际减预测+112.21/-85.86/-34.62/-57.96，日均不能代表分时方向，当前日前输入贡献4361元、负荷1119元。将日前中心中块权重0.85升为0.95、全日中位权重0.15降为0.05，保留中心总幅度与原两段价格模型，减少异号块互相稀释；仅一天证据，估计使用运行前7天。',
    edits=[('bias = .85*np.repeat(np.median(block,axis=0),6)+.15*np.median(e)',
            'bias = .95*np.repeat(np.median(block,axis=0),6)+.05*np.median(e)')])

record(BRANCH, WEEK, 13,
    '013：当日日前MAE78.42元/MWh，四块残差-78.56/-24.79/-33.23/+6.96，6小时价差方向错，当前日前输入贡献20740元；长协-1299元不作为过度校准证据。将日前混合中心幅度0.50升至0.65，保留联合残差及两段报价，以温和加强分时偏差表达；一日不能推断长期收益改善。',
    edits=[('+.50*(.25*dm[None]+.75*db[None])',
            '+.65*(.25*dm[None]+.75*db[None])')])

record(BRANCH, WEEK, 14,
    '014：当日负荷MAE6.88MW、四块比率0.990/1.023/1.024/1.019，现策略9个不足小时且不足成本2533元，负荷输入贡献3128元。负荷中心已有0.90，故仅把残差系数0.50增至0.65以覆盖中心外的小时量误差；日前负贡献-933元不是撤销校准的证明，本次保留。一天证据有限。',
    edits=[('+.50*np.clip(r-rm[None],-.15,.15)',
            '+.65*np.clip(r-rm[None],-.15,.15)')])

record(BRANCH, WEEK, 15,
    '015：当日负荷MAE4.70MW、块比率0.994至1.015，均值接近1；仍有单个超额小时成本3557元，当前负荷输入贡献3567元。将负荷残差放大系数1.05缩到0.90，保留负荷混合中心与两段模型，使较小的一日量误差不支持继续放大校准残差；这不是依据反事实宣称可达收益，仍需留后验收。',
    edits=[('+1.05*np.clip(r-hour_med[None],-.35,.35)',
            '+.90*np.clip(r-hour_med[None],-.35,.35)')])

record(BRANCH, WEEK, 16,
    '016：当日日前实际减预测17.60元/MWh，四块均正（4.90至28.42），当前日前输入贡献4451元高于负荷2220元。将日前块中心幅度0.40提高到0.55，保持残差截断、负荷结构与50%原预测，温和处理同日各块低估；一天不足以认定多日趋势。',
    edits=[('+.40*db[None]+.55*np.clip(d-dm[None],-120.,120.)',
            '+.55*db[None]+.55*np.clip(d-dm[None],-120.,120.)')])

record(BRANCH, WEEK, 17,
    '017：当日负荷MAE仅0.80MW，日前预测高估14.67元/MWh、四块实际减预测均负，日前输入贡献7462元而原策略仅校准负荷。增加日前0.45块中心和0.50截断残差，沿用70%原预测及原负荷情景；只表达一日价格证据，运行中心由之前7天估计。',
    edits=[('    x[:,:,0] *= 1.+.60*(r-1.)\n',
            '    x[:,:,0] *= 1.+.60*(r-1.)\n    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.45*db[None]+.50*np.clip(d-dm[None],-100.,100.),0.)\n')])

record(BRANCH, WEEK, 18,
    '018：当日负荷MAE19.16MW，块比率0.924/0.925/1.027/1.040，6个超额小时成本19841元；固定策略负荷贡献23722元。加入负荷0.50块中心和0.80截断小时残差情景，原预测占50%，使前后半日相反误差分别进入模型；价格贡献较小本次保留。仅有一天反馈，不作持续性判断。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.50*(rb[None]-1.)+.80*np.clip(r-rm[None],-.30,.30),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])''')

record(BRANCH, WEEK, 19,
    '019：当日负荷实际/预测0.9791，四块均低于1，10个超额小时成本10079元；负荷输入贡献10449元高于日前4085元，虽日前MAE92.76但仅2个价差方向错。由固定策略加入负荷块中心0.70、有限残差0.30与35%原预测权重，针对同日量高估；保留价格以免从一天宽价格误差推断收益方向。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.70*(rb[None]-1.)+.30*np.clip(r-rm[None],-.08,.08),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(BRANCH, WEEK, 20,
    '020：当日负荷实际/预测1.0163，四块0.989/1.049/1.017/1.010，11个不足小时且不足成本4402元、无超额成本；当前负荷与日前贡献均约2480元。仅将负荷块中心幅度0.65升为0.75，维持宽联合残差及日前校准，适度响应量不足；比率和一天成本不证明跨日可重复。',
    edits=[('1.+.65*(rb[None]-1.)+1.00*np.clip(r-rm[None],-.45,.60)',
            '1.+.75*(rb[None]-1.)+1.00*np.clip(r-rm[None],-.45,.60)')])

record(BRANCH, WEEK, 21,
    '021：当日负荷MAE28.54MW远大于均值偏差2.44MW，块比率0.997/0.932/1.092/1.069，超额成本42736元，当前负荷输入贡献44341元。将加性负荷残差系数0.50升为0.85，保持块中心和65%原预测，增强量误差情景而不按日均统一调量；只有一天，不能断言以后分布相同。',
    edits=[('+.55*lb[None]+.50*(le-lm[None])',
            '+.55*lb[None]+.85*(le-lm[None])')])

record(BRANCH, WEEK, 22,
    '022：当日负荷预测高估15.49MW、MAE30.43MW，块实际减预测-38.12/-5.01/+3.17/-22.01，超额成本44672元，当前负荷输入贡献39393元。将加性负荷混合中心幅度0.40升至0.60，保持原宽残差、日前结构和两段报价；这针对当日主要量偏差，非由一天反事实保证未来改善。',
    edits=[('+.40*(.10*lm[None]+.90*lb[None])',
            '+.60*(.10*lm[None]+.90*lb[None])')])

record(BRANCH, WEEK, 23,
    '023：当日负荷MAE22.39MW、日前MAE134.02元/MWh，日前块残差跨-110.18至+52.97；现策略负荷/日前输入贡献16235/18940元，不足和超额成本同时存在。保留原联合负荷与价差情景，将固定封顶报价改为允许0与2000两价的两段模型，使优化器可使用半量成交表达这些不确定情景；只提出这一模型修改，未试算，单日不能预言收益。',
    edits=[('return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])',
            'return expected_two_price(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))],price_grid=np.array([0.,2000.]))')])

record(BRANCH, WEEK, 24,
    '024：当日日前预测高估20.31元/MWh，四块实际减预测均负（-10.67至-37.15），4个价差方向错误；当前日前输入贡献2608元而负荷512元。将日前块中心幅度0.50升为0.65，维持已较充分的负荷校准、长协与情景权重；此幅度是一天证据支持的温和修改，不代表跨日偏差已确认。',
    edits=[('+.50*db[None]+.35*(d-dm[None])',
            '+.65*db[None]+.35*(d-dm[None])')])

record(BRANCH, WEEK, 25,
    '025：当日日前MAE18.29元/MWh，块实际减预测+6.09/+22.18/+16.20/-8.49，4个价差方向错误；当前日前输入贡献6998元，原策略仅有负荷校准。保留负荷情景并加入日前0.35块中心和0.45截断残差，用同日联合样本避免忽略价格分时不确定性；只见一天，保留30%原预测。',
    edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])',
            '    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.35*db[None]+.45*np.clip(d-dm[None],-90.,90.),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])')])

record(BRANCH, WEEK, 26,
    '026：当日日前实际减预测11.96元/MWh且各块为正，长协实际减预测1.40元/MWh，当前日前输入贡献4519元。将价差校准的块中心系数0.30升至0.45、小时中心仍0.25，保留负荷结构与两段模型；负荷反事实-1121元不说明应该反向改负荷，单日价格方向也不能视为长期规律。',
    edits=[('+.30*db[None]+.25*dm[None]+.75*np.clip(d-dm[None],-90.,90.)',
            '+.45*db[None]+.25*dm[None]+.75*np.clip(d-dm[None],-90.,90.)')])

record(BRANCH, WEEK, 27,
    '027：当日日前MAE130.70元/MWh但均值偏差15.24元/MWh，块实际减预测+53.24/-13.09/-118.75/+17.63，9小时价差方向错，当前日前输入贡献41285元。价差中心总幅度维持0.75，将小时/块系数0.10/0.65改0.30/0.45，以减少粗块对小时差异的平滑；原残差及负荷不动，只有一天，未验证持续性。',
    edits=[('+.10*dm[None]+.65*db[None]+.85*(d-dm[None])',
            '+.30*dm[None]+.45*db[None]+.85*(d-dm[None])')])

record(BRANCH, WEEK, 28,
    '028：当日日前MAE90.38元/MWh、块残差正负混合，6个价差方向错误，当前日前输入贡献11640元；负荷四块比率0.977至0.980且已有0.95中心。仅将价差残差系数0.70升至0.90，保留块中心、负荷校准与45%原预测，增加价格不确定性表达；负荷负贡献不证明过校准，一天不足以判断长期结果。',
    edits=[('+.60*db[None]+.70*(d-dm[None])',
            '+.60*db[None]+.90*(d-dm[None])')])

record(BRANCH, WEEK, 29,
    '029：当日日前预测高估55.12元/MWh，四块实际减预测-62.19/-24.63/-45.77/-87.90，6个价差方向错误；当前日前输入贡献41127元而负荷约12元。将日前块中心系数0.70升至0.85，保留原宽残差、负荷与两段报价，集中修改有同日方向证据的价格中心；不将一天结果视为未来保证。',
    edits=[('+.70*db[None]+1.05*(d-dm[None])',
            '+.85*db[None]+1.05*(d-dm[None])')])

record(BRANCH, WEEK, 30,
    '030：当日负荷MAE24.66MW，块比率0.919/1.096/1.030/0.927，超额成本47251元，当前负荷输入贡献50362元大于日前6403元。现负荷残差仅以0.35倍且截断±0.05进入情景；改为0.75倍、截断±0.25以表示较大的量误差，保留0.65块中心与50%原预测。一天不能识别完整分布，修改仍有界。',
    edits=[('+.35*np.clip(r-rm[None],-.05,.05)',
            '+.75*np.clip(r-rm[None],-.25,.25)')])

record(BRANCH, WEEK, 31,
    '031：当日日前MAE175.48元/MWh、8个价差方向错误，块实际减预测-115.46/-26.82/-125.77/+150.89；当前日前输入贡献66897元。保留原价格中心、截断残差和权重，将封顶模型改为0/2000两价的两段模型，允许在现有宽价格情景下半量成交；长协-6403元仅为条件反事实，不作反向校准。只见一天且未试算该修改。',
    edits=[('return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])',
            'return expected_two_price(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))],price_grid=np.array([0.,2000.]))')])

record(BRANCH, WEEK, 32,
    '032：当日日前均值偏差约0但MAE14.80元/MWh，块实际减预测-16.86/+2.65/+4.50/+10.05；当前日前输入贡献2363元高于负荷1010元，原策略尚无价格情景。新增日前0.25块中心与0.45截断残差，保留负荷及45%原预测；不用近零日均抹掉分时误差，也不从一天认定分时规律。',
    edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])',
            '    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None]+.45*np.clip(d-dm[None],-60.,60.),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])')])

record(BRANCH, WEEK, 33,
    '033：当日日前实际减预测11.01元/MWh、MAE31.28，四块+25.39/+23.15/+3.16/-7.68且5小时价差方向错，当前日前输入贡献7064元。沿用负荷情景，增加日前0.45块中心和0.65截断残差，维持45%原预测权重；按块处理异号误差，一天不足以确认其跨日出现。',
    edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])',
            '    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.45*db[None]+.65*np.clip(d-dm[None],-100.,100.),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])')])

record(BRANCH, WEEK, 34,
    '034：当日负荷实际减预测13.33MW，四块+7.68/+13.98/+41.13/-9.47，负荷比率第三块1.691但全日MAE23.90MW；当前负荷输入贡献16255元。沿用加性表示避免小预测分母夸大量比，将负荷混合中心0.60升至0.75，保留残差截断和35%原预测；只依据一天，不外推异常块比例。',
    edits=[('+.60*(.25*lm[None]+.75*lb[None])',
            '+.75*(.25*lm[None]+.75*lb[None])')])

record(BRANCH, WEEK, 35,
    '035：当日日前MAE73.12元/MWh而均值偏差5.86，块实际减预测+35.20/-101.31/+72.35/-29.69，9个价差方向错误；当前日前输入贡献38741元。中心已有0.90，因此仅将日前残差幅度0.85升至1.00，保留±300截断、负荷与原预测权重，更充分表达价格分时不确定性；一天不支持再作全日同向强校准。',
    edits=[('+.85*np.clip(d-dm[None],-300.,300.)',
            '+1.00*np.clip(d-dm[None],-300.,300.)')])

record(BRANCH, WEEK, 36,
    '036：当日日前预测高估29.48元/MWh、MAE117.00，四块实际减预测-25.36/+19.63/-57.79/-54.41，9小时价差方向错；当前日前输入贡献24574元高于负荷4295元。将日前块中心0.60升至0.70、小时中心仍0.15，保留宽残差与两段模型；是温和增强分块校准，不能由一天证明多日收益。',
    edits=[('+.60*db[None]+.15*dm[None]+.95*np.clip(d-dm[None],-400.,400.)',
            '+.70*db[None]+.15*dm[None]+.95*np.clip(d-dm[None],-400.,400.)')])

record(BRANCH, WEEK, 37,
    '037：当日负荷MAE19.14MW，四块实际减预测-3.68/+5.91/+24.34/-2.95，固定策略6个不足与7个超额小时，负荷输入贡献17445元。加入加性负荷0.60块中心和0.75截断小时残差，50%原预测，避免第三块比率1.326被当作全日乘法校准；价格暂保留。仅一天反馈，运行估计仍来自前7天。',
    body='''le = ha[:,:,0]-hf[:,:,0]
lm = np.median(le,axis=0)
lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.60*lb[None]+.75*np.clip(le-lm[None],-65.,65.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])''')

record(BRANCH, WEEK, 38,
    '038：当日日前四块实际减预测+103.24/-49.16/-126.31/+157.94，MAE115.84元/MWh且9小时价差方向错；当前日前输入贡献20650元、负荷415元。将日前混合中心幅度0.70升至0.85，保留25%小时/75%块结构、截断残差和35%原预测；长协负贡献不作方向依据，单日分时幅度不等于已确认趋势。',
    edits=[('+.70*(.25*dm[None]+.75*db[None])',
            '+.85*(.25*dm[None]+.75*db[None])')])

record(BRANCH, WEEK, 39,
    '039：当日负荷MAE4.59MW但末块实际减预测均值-9.53MW，该块小时残差从-2.97到-21.50MW；6个超额小时成本8846元，当前负荷输入贡献8789元。保留0.95负荷中心，将加性残差截断由±12放宽到±24MW以容纳局部较大量误差，不进一步加强日均中心；只有一天，不断言尾部频率。',
    edits=[('+.65*np.clip(le-lm[None],-12.,12.)',
            '+.65*np.clip(le-lm[None],-24.,24.)')])

record(BRANCH, WEEK, 40,
    '040：当日负荷实际减预测9.51MW，块比率1.060/1.096/0.998/1.111，10个不足小时成本6408元，当前负荷输入贡献11021元大于日前3695元。将负荷块中心幅度0.75升为0.90，保留不对称残差边界、价格情景与60%原预测；仅当日多数块低估的证据，不能保证后续持续。',
    edits=[('1.+.75*(rb[None]-1.)+.65*np.clip(r-rm[None],-.22,.35)',
            '1.+.90*(rb[None]-1.)+.65*np.clip(r-rm[None],-.22,.35)')])

record(BRANCH, WEEK, 41,
    '041：当日日前实际减预测21.37元/MWh，四块均正（2.19至46.21），8小时价差方向错；当前日前输入贡献16139元高于负荷4702元。将日前块中心0.55升至0.70，保留残差和40%原预测，温和加强同日低估方向的校准；作者只见一天，后续统计仍由运行前7天提供。',
    edits=[('+.55*db[None]+.75*np.clip(d-dm[None],-400.,400.)',
            '+.70*db[None]+.75*np.clip(d-dm[None],-400.,400.)')])

record(BRANCH, WEEK, 42,
    '042：当日日前MAE105.11元/MWh，块实际减预测-82.27/-58.27/+14.60/+59.34，6小时价差方向错；当前日前输入贡献20719元。保留中心幅度0.70，将中心内小时/块权重0.20/0.80改0.40/0.60，容纳价格误差的时点差异；保留两段报价、负荷与残差，单日反事实大小不用于比较部署表现。',
    edits=[('+.70*(.20*dm[None]+.80*db[None])',
            '+.70*(.40*dm[None]+.60*db[None])')])

record(BRANCH, WEEK, 43,
    '043：当日负荷比率0.9964，前三块0.993至0.995、末块1.002，现策略超额成本1590元而不足104元，负荷输入贡献1819元高于价格279元。将负荷小时中心幅度0.25升至0.40，保留0.96至1.04截断、残差与65%原预测；只作小幅量校准，不从一天小误差推出稳定规律。',
    edits=[('1.+.25*(rm[None]-1.)+.60*(r-rm[None])',
            '1.+.40*(rm[None]-1.)+.60*(r-rm[None])')])

record(BRANCH, WEEK, 44,
    '044：当日日前MAE124.29元/MWh，四块实际减预测+11.70/-154.76/+4.31/-25.45，10小时价差方向错；当前日前输入贡献56994元，负荷1409元。价差中心总幅度0.85不变，将小时/块系数0.30/0.55改0.45/0.40，减少六小时聚合对具体时点的平滑，保留残差截断和两段报价；单日不足以保证该结构改善未来收益。',
    edits=[('+.30*dm[None]+.55*db[None]+1.00*np.clip(d-dm[None],-320.,450.)',
            '+.45*dm[None]+.40*db[None]+1.00*np.clip(d-dm[None],-320.,450.)')])

record(BRANCH, WEEK, 45,
    '045：当日日前预测高估101.22元/MWh、四块实际减预测全部为负（-186.38至-33.20），7个价差方向错误，当前日前输入贡献39969元。将日前混合中心幅度0.50升至0.70，保留40%小时/60%块组合、残差和负荷结构；长协负贡献-3353元仅是条件输入敏感性，不据此反向校准，一天不能确认长期偏差。',
    edits=[('+.50*(.40*dm[None]+.60*db[None])',
            '+.70*(.40*dm[None]+.60*db[None])')])

record(BRANCH, WEEK, 46,
    '046：当日负荷MAE1.42MW、块实际减预测-0.11至+1.57MW，当前负荷输入贡献1098元；原负荷残差幅度0.80且截断宽至60MW。仅把幅度降至0.65，保留中心、截断与价格情景，减少在小量误差证据下的残差扩散；日前-245元不证明校准过度，只有一天不能确定更窄误差分布。',
    edits=[('+.80*np.clip(le-lm[None],-60.,60.)',
            '+.65*np.clip(le-lm[None],-60.,60.)')])

record(BRANCH, WEEK, 47,
    '047：当日负荷MAE15.07MW、均值预测高估5.62MW，块实际减预测-11.61/-1.46/-10.99/+1.57，当前负荷输入贡献2322元而两价格项均小。保持负荷中心总幅度0.65，小时/块比例0.30/0.70改0.50/0.50，让量校准更细分到小时，保留残差与价格；现有4个不足小时说明不能仅按日均统一减量，单日证据有限。',
    edits=[('+.65*(.30*lm[None]+.70*lb[None])',
            '+.65*(.50*lm[None]+.50*lb[None])')])

record(BRANCH, WEEK, 48,
    '048：当日负荷日均偏差0.51MW但MAE3.83MW，块比率0.997/0.993/1.015/0.990；超额成本3916元、不足954元，当前负荷输入贡献4112元而价格均为0。仅将负荷残差幅度0.80升至0.95，保留中心及±0.12截断，表达近零日均下的小时不确定性；不据一天误差认定持续性或收益保证。',
    edits=[('+.80*np.clip(r-rm[None],-.12,.12)',
            '+.95*np.clip(r-rm[None],-.12,.12)')])

record(BRANCH, WEEK, 49,
    '049：当日负荷均值近无偏但MAE23.12MW，块实际减预测+12.21/+6.14/+8.78/-25.93，当前负荷输入贡献10551元；不足和超额成本均较明显，价格输入贡献接近零。将负荷混合中心幅度0.45升至0.60，保留加性小时残差与25%原预测，以分块处理日均相消的量偏差；只观测一天，不声称可重复收益。',
    edits=[('+.45*(.30*lm[None]+.70*lb[None])',
            '+.60*(.30*lm[None]+.70*lb[None])')])

record(BRANCH, WEEK, 50,
    '050：当日负荷实际/预测1.0572，块比率1.009/1.025/1.170/1.025，当前负荷输入贡献5996元大于日前1079元。负荷中心块/小时/中性权重0.65/0.25/0.10改为0.75/0.20/0.05，适度加强块校准同时保留残差、两段模型和20%原预测；第三块量偏差只见一天，不把该幅度直接固定到未来。',
    edits=[('.65*block[None]+.25*rm[None]+.10+.85*(r-rm[None])',
            '.75*block[None]+.20*rm[None]+.05+.85*(r-rm[None])')])
