"""Kov: 50 explicit with-attribution proposals, week 02.

Author reads only the current one-day packets and inherited deployed code.
Each record below is a separately authored decision; there is no candidate
catalogue, automatic policy selection, optimizer invocation or economic test.
"""
from record_three_day_proposals import record

BRANCH = 'with_attribution'
WEEK = 2

record(BRANCH, WEEK, 1,
    '001：负荷优先、价格轻校准；当日负荷实际/预测0.9952，六小时块为0.9774/1.0308/0.9913/0.9815；固定参考及当前敏感性负荷3563元、日前1036元、中长期9元，超额成本1710元，价差仅1小时反向。由当前固定代码改为七天负荷小时/块中位数收缩及联合残差情景，日前仅25%块中心，原预测权重30%。一天不足以判断偏差持续，维持封顶报价。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
center = .6*rm+.4*rb
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.65*(center[None]-1.)+.50*(r-rm[None]),0.)
d = ha[:,:,2]-hf[:,:,2]
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None],0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])
''')

record(BRANCH, WEEK, 2,
    '002：负荷中心增加块信息与中性收缩；当日负荷比0.9993、标准差0.0313，四块1.0149/0.9912/0.9930/0.9980；固定参考负荷4938元，当前负荷输入敏感性928元，且7小时不足、4小时超额。继承部署版，将负荷中心从小时/全局各半改为40%小时、35%六小时块、25%中性比率，保留原残差幅度和价格规则。近零日均不能抵消块内风险，一天不支持固定方向偏移。',
    edits=[('base = .5*np.median(r,axis=0)+.5*np.median(r)',
            'block_ratio = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)\n    base = .40*np.median(r,axis=0)+.35*block_ratio+.25')])

record(BRANCH, WEEK, 3,
    '003：用负荷分布覆盖双侧阈值；当日负荷比1.0050、标准差0.0459，3小时不足和6小时超额，超额成本3828元；固定及当前负荷敏感性4590元，日前仅169元，虽然日前MAE29.09。由固定代码增加小时与六小时块各半的七天负荷中心，中心向1收缩25%、残差保留65%，原预测保留25%；价格保持输入值。仅一天，不能把大日前MAE直接视作主要经济损失。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
center = .5*rm+.5*rb
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.25+.75*center[None]+.65*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])
''')

record(BRANCH, WEEK, 4,
    '004：交替负荷块与价格散布分开表示；当日四块负荷实际减预测为-3.43/+5.42/-4.59/+6.28，8小时不足，成本3067元；当前负荷/日前敏感性3725/1385元，中长期为0，参考中长期3443元不能直接当作当前可达改善。继承部署版，把全日负荷中心改成六小时块中心，并在原35%日前块校准外加入25%同日配对的中心化日前残差。保持既有负荷残差和封顶价；单日5次价差反向只支持有限不确定性扩展。',
    edits=[('load_center = .5*lm+.5*np.median(e[:,:,0])',
            'load_block = np.repeat(np.median(e[:,:,0].reshape(len(hf),4,6),axis=(0,2)),6)\n    load_center = .5*lm+.5*load_block'),
           ('current[None,:,2]+.35*np.repeat(block_da,6)[None]',
            'current[None,:,2]+.35*np.repeat(block_da,6)[None]+.25*(e[:,:,2]-np.median(e[:,:,2],axis=0)[None])')])

record(BRANCH, WEEK, 5,
    '005：联合负荷与日前误差，避免只改日均；负荷比0.9982接近1，固定及当前负荷/日前归因3318/2479元，中长期为0；日前实际减预测四块+28.40/+19.56/-5.16/+25.24，5小时价差反向，超额成本2130元。由固定版新增七天配对的负荷比率与日前残差，负荷60%幅度，日前35%块中心加60%中心化散布，原预测30%权重。一天不足以确认正向日前偏差延续。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.40+.60*r,0.)
x[:,:,2] = np.maximum(current[None,:,2]+.35*db[None]+.60*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])
''')

record(BRANCH, WEEK, 6,
    '006：在既有负荷分位情景上加入小幅分块日前校准；当日负荷比0.9935，当前负荷/日前敏感性2022/1407元，4小时价差反向；日前实际减预测四块+27.16/-9.39/-14.93/+29.75，不适宜全日同向平移。继承部署版五个负荷分位及权重，仅增加七天六小时块中位日前误差35%修正，保留封顶价；这是单日证据下的有限扩展，不宣称重复性。',
    edits=[('return expected_cap(current,upper,x,[.15,.20,.30,.20,.15])',
            'd = ha[:,:,2]-hf[:,:,2]\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.35*db[None],0.)\n    return expected_cap(current,upper,x,[.15,.20,.30,.20,.15])')])

record(BRANCH, WEEK, 7,
    '007：日前校准改为收缩的块中心和配对散布；当日固定参考负荷/日前6660/7907元，当前敏感性3285/2925元；5次价差反向中4次在首六小时，日前四块实际减预测+11.86/+1.79/-4.02/+1.97。继承部署版负荷模型，把日前原逐小时残差减半均值改为45%七天块中位中心加70%中心化同日残差。减少将单日小时噪声直接当中心的力度，保留联合情景；一天不建立长期方向。',
    edits=[('x[:,:,2] = np.maximum(current[None,:,2]+d-.5*np.mean(d,axis=0)[None],0.)',
            'db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.45*db[None]+.70*(d-np.median(d,axis=0)[None]),0.)')])

record(BRANCH, WEEK, 8,
    '008：日前中心结合小时和块信息；当日当前日前敏感性2281元大于负荷1517元，中长期为0；5小时价差反向，日前四块残差+16.38/-3.93/+5.68/-3.79，负荷比0.9935且6小时不足、1小时超额。继承部署版负荷与15%锚点，把日前中心改成小时/块中位各半并使用40%中心、75%中心化配对残差。一天不足以支持整日同向价格平移，保留原风险分散结构。',
    edits=[('dm = np.median(e,axis=0)',
            'dm = np.median(e,axis=0)\n    db = np.repeat(np.median(e.reshape(len(hf),4,6),axis=(0,2)),6)'),
           ('current[None,:,2]+.35*dm[None]+(e-dm[None])',
            'current[None,:,2]+.40*(.5*dm+.5*db)[None]+.75*(e-dm[None])')])

record(BRANCH, WEEK, 9,
    '009：扩大负荷双侧情景范围；当日负荷比0.9952、块比1.0001/0.9739/1.0183/0.9883，6小时超额成本5236元、3小时不足成本725元；当前负荷敏感性5191元远大于日前914元。继承部署版，把负荷25/75分位改为15/85分位，偏离中心幅度0.60改0.85，三情景权重改为0.30/0.40/0.30；保留价格校准。两侧阈值均出现，不以一天超额成本推断持续下调负荷。',
    edits=[('q25,q75 = np.quantile(r,[.25,.75],axis=0)',
            'q25,q75 = np.quantile(r,[.15,.85],axis=0)'),
           ('center+.6*(q25-med),center,center+.6*(q75-med)',
            'center+.85*(q25-med),center,center+.85*(q75-med)'),
           ('return expected_cap(current,upper,x,[.25,.5,.25])',
            'return expected_cap(current,upper,x,[.30,.40,.30])')])

record(BRANCH, WEEK, 10,
    '010：提高负荷情景保真度；当日负荷比1.0030但标准差0.0544，末块1.0379，缺额成本4187元、超额1980元；当前负荷敏感性3486元而日前183元，固定参考日前仅16元。继承部署版，只将负荷比率情景从65%误差幅度提高到80%，仍保留20%基准锚点及原价格处理。扩大的是七天运行情景的负荷散布，并未把单日末块上偏固化成未来负荷加成。',
    edits=[('np.maximum(.35+.65*r,0.)','np.maximum(.20+.80*r,0.)')])

record(BRANCH, WEEK, 11,
    '011：日前散布优先于日均偏差；当日日前实际减预测日均1.33，但四块-18.74/+31.93/-25.01/+17.13，当前日前敏感性4502元、负荷1916元，3小时价差反向。继承部署版负荷及20%原预测锚点，将日前50%原始残差改为50%小时/块混合中位中心加75%中心化配对残差；仅扩展内部价格不确定性，不将近零日均解释为无价格风险。中长期负敏感性极小，不能证明过度校准，价格通道保持原状。单日不确定性保留。',
    edits=[('x[:,:,2] = np.maximum(current[None,:,2]+.5*(ha[:,:,2]-hf[:,:,2]),0.)',
            'd = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.50*(.5*dm+.5*db)[None]+.75*(d-dm[None]),0.)')])

record(BRANCH, WEEK, 12,
    '012：允许申报与成交分开响应价格风险；当日当前日前敏感性6063元、负荷1152元，4小时不足成本1901元而超额仅26元；日前两次价差反向，不能由总MAE或负荷日均推定最优成交比例。完整继承部署版联合情景与校准，仅将全封顶求解改为两段等量、价格限定0或2000的expected_two_price，使同一情景模型可在半成交与全成交间数值优化。没有增加经验价格阈值；单日归因不是可达利润承诺。',
    edits=[('return expected_cap(current,upper,x)',
            'return expected_two_price(current,upper,x,price_grid=np.array([0.,2000.]))')])

record(BRANCH, WEEK, 13,
    '013：增加对数负荷残差的双侧宽度；当日负荷比1.0097、四块0.9978/1.0108/1.0006/1.0298，9小时不足成本2229元、2小时超额成本1469元；当前负荷敏感性2209元高于日前736元。继承部署版对数比率中心、25%原预测锚点和价格处理，仅把中心化对数负荷残差系数0.55提高为0.75。两侧成本均非零，选择扩大运行七天散布，未将单日负荷偏高固定成水平加成。',
    edits=[('np.exp(.7*med[None]+.55*(logr-med[None]))',
            'np.exp(.7*med[None]+.75*(logr-med[None]))')])

record(BRANCH, WEEK, 14,
    '014：保留中心，放宽负荷分位情景；当日负荷比0.9980但8小时不足、3小时超额，超额成本3716元高于不足114元；当前负荷敏感性4365元，日前501元，固定参考负荷8389元包含不同模型效果。继承部署版五分位和邻时中心，只把分位偏离中心幅度从0.70增至0.90，双侧均扩展，价格处理不变。一天不足以证实应整体下调负荷，故不根据成本不对称加入固定偏移。',
    edits=[('factors = center[None]+.7*(q-med[None])',
            'factors = center[None]+.90*(q-med[None])')])

record(BRANCH, WEEK, 15,
    '015：使用粗价格档位分离数量和成交；当日当前日前敏感性4285元超过负荷1424元，4小时价差反向；8小时不足成本2437元同时正偏差成本93456元，不能把较少成交与较少申报简单等同。继承部署版三小时负荷块及联合日前情景，仅将封顶报价改为0/2000两档的等量两段数值优化，使量与成交可部分解耦。没有根据单日拟合细价格阈值；一天证据不保证此机制的未来收益。',
    edits=[('return expected_cap(current,upper,x)',
            'return expected_two_price(current,upper,x,price_grid=np.array([0.,2000.]))')])

record(BRANCH, WEEK, 16,
    '016：负荷中心兼顾小时与六小时块；当日负荷四块实际减预测-2.92/+0.03/+2.10/+6.09，7小时不足成本3066元；当前负荷敏感性2204元，日前仅20元，中长期-97元不证明过度校准。继承部署版价格残差与25%原预测锚点，将负荷中心从50%小时中位改成65%幅度的60%小时/40%块中位混合，残差宽度不变。中心仍由运行七天估计，不把单日后半日偏高直接固化。',
    edits=[('m = np.median(e[:,:,0],axis=0)',
            'm = np.median(e[:,:,0],axis=0)\n    mb = np.repeat(np.median(e[:,:,0].reshape(len(hf),4,6),axis=(0,2)),6)'),
           ('current[None,:,0]+.5*m[None]+.6*(e[:,:,0]-m[None])',
            'current[None,:,0]+.65*(.6*m+.4*mb)[None]+.6*(e[:,:,0]-m[None])')])

record(BRANCH, WEEK, 17,
    '017：日前单独建模中心和散布；当日日前实际减预测均值-1.62，四块+8.29/-15.47/-8.17/+8.88且5小时价差反向；当前日前敏感性2822元、负荷850元，中长期-6元不可解释为过度校准。继承部署版负荷、中长期50%残差和20%锚点，仅把日前改成50%小时/块混合中心加70%中心化残差。价格均值接近零仍需覆盖离散性，一天不支持某个价差方向延续。',
    edits=[('x[:,:,1:] = np.maximum(current[None,:,1:]+.5*(ha[:,:,1:]-hf[:,:,1:]),0.)',
            'x[:,:,1] = np.maximum(current[None,:,1]+.5*(ha[:,:,1]-hf[:,:,1]),0.)\n    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.50*(.5*dm+.5*db)[None]+.70*(d-dm[None]),0.)')])

record(BRANCH, WEEK, 18,
    '018：为仅负荷校准版增添配对日前情景；当日6小时价差反向，当前日前敏感性3655元大于负荷2002元，中长期8元；日前四块残差+6.76/-6.01/-1.49/-11.27。继承部署版负荷中心与残差，新增35%七天块中位日前中心及65%同日配对中心化残差，并以20%原预测锚点限制新通道影响。单日不支持强方向校准，封顶报价保留。',
    edits=[('return expected_cap(current,upper,x)',
            'd = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.35*db[None]+.65*(d-dm[None]),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.20,np.full(len(hf),.80/len(hf))])')])

record(BRANCH, WEEK, 19,
    '019：负荷中心分块并增加配对散布；当日负荷比0.9978、块比1.0068/0.9830/0.9959/1.0056，7小时不足成本1899元、2小时超额成本2287元；当前负荷敏感性2785元大于日前777元。继承部署版日前处理，将70%小时负荷中心改为45%小时、25%块、30%中性，并把中心化负荷残差0.55提高至0.70。保留双侧信息，一天不足以认定固定上调或下调。',
    edits=[('rm = np.median(r,axis=0)',
            'rm = np.median(r,axis=0)\n    rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)'),
           ('np.maximum(.7*rm[None]+.3+.55*(r-rm[None]),0.)',
            'np.maximum(.45*rm[None]+.25*rb[None]+.30+.70*(r-rm[None]),0.)')])

record(BRANCH, WEEK, 20,
    '020：日前中心部分汇聚到六小时块；当日负荷比0.9970、标准差0.0217，当前负荷敏感性866元而日前1404元，中长期5元；日前四块残差+5.01/-7.01/+4.87/+6.36，3小时价差反向。继承部署版负荷、中长期和20%锚点，日前中心以小时/块中位各半代替纯小时中位，保持45%中心幅度和65%原小时中心化配对散布。一天只提示应区分时段，不证明下一日同向误差。',
    edits=[('x[:,:,1:] = np.maximum(current[None,:,1:]+.45*price_center[None]+.65*(price_error-price_center[None]),0.)',
            'x[:,:,1:] = np.maximum(current[None,:,1:]+.45*price_center[None]+.65*(price_error-price_center[None]),0.)\n    db = np.repeat(np.median(price_error[:,:,1].reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.45*(.5*price_center[:,1]+.5*db)[None]+.65*(price_error[:,:,1]-price_center[None,:,1]),0.)')])

record(BRANCH, WEEK, 21,
    '021：负荷中心按块汇聚，日前只作轻校准；当日负荷四块实际减预测+2.98/-4.90/+3.16/+4.04，当前负荷敏感性3543元、日前1429元，8小时不足和3小时超额，成本2147/3104元。继承部署版三负荷分位，将35%全局负荷中心改为35%六小时块中位；另加25%七天块中位日前修正以有限覆盖4次价差反向。保留分位宽度与权重，不从一天推定整日同向误差。',
    edits=[('center = .65*mid+.35*np.median(e)',
            'block_load = np.repeat(np.median(e.reshape(len(hf),4,6),axis=(0,2)),6)\n    center = .65*mid+.35*block_load'),
           ('return expected_cap(current,upper,x,[.3,.4,.3])',
            'd = ha[:,:,2]-hf[:,:,2]\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None],0.)\n    return expected_cap(current,upper,x,[.3,.4,.3])')])

record(BRANCH, WEEK, 22,
    '022：从固定版增加收缩联合情景；当日负荷比1.0073，5小时不足及5小时超额，超额成本2479元；固定及当前负荷/日前敏感性3622/1404元，中长期9元。日前实际减预测四块+6.39/+2.87/-15.71/-19.58，4小时价差反向。用七天负荷小时/块中位混合中心保留70%幅度及60%配对散布，日前30%块中心加50%中心化散布，原预测25%权重。一天不足以确认后半日价格方向持续。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.30+.70*(.6*rm+.4*rb)[None]+.60*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.30*db[None]+.50*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])
''')

record(BRANCH, WEEK, 23,
    '023：保留混合负荷表示，补充日前风险；当日6小时不足、6小时超额，当前负荷敏感性2262元、日前1206元，中长期为0；日前实际减预测四块均负，为-26.02/-14.40/-19.19/-8.86，但仅一天。继承部署版加法/乘法混合负荷，增加35%七天日前块中位中心与45%中心化配对残差，再加入20%原预测锚点。只作收缩的运行校准，不宣称当日负向价格误差将延续。',
    edits=[('return expected_cap(current,upper,x)',
            'd = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.35*db[None]+.45*(d-dm[None]),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.20,np.full(len(hf),.80/len(hf))])')])

record(BRANCH, WEEK, 24,
    '024：混合负荷情景小幅向同小时中位汇聚；当日负荷比0.9918、末块0.9740，当前负荷敏感性1274元高于日前773元；日前MAE33.33但固定参考日前贡献仅637元，不能据此放大价格校准。继承部署版两种负荷误差表示和价格模型，将每个混合负荷情景按75%原值、25%同小时七天情景中位汇聚，维持20%原预测锚点。一天仅2小时不足、无超额，未提供强尾部扩张依据；此为有限平滑而非过度校准判断。',
    edits=[('x[:,:,0] = np.maximum(.6*current[None,:,0]*r+.4*(current[None,:,0]+e[:,:,0]),0.)',
            'load_joint = .6*current[None,:,0]*r+.4*(current[None,:,0]+e[:,:,0])\n    x[:,:,0] = np.maximum(.75*load_joint+.25*np.median(load_joint,axis=0)[None],0.)')])

record(BRANCH, WEEK, 25,
    '025：增加负荷残差宽度，保留中性锚点；当日负荷比1.0009且四块0.9956/1.0045/0.9942/1.0093，当前负荷敏感性2044元、日前1093元；6小时不足成本870元、3小时超额1322元。继承部署版邻时中位负荷中心、价格规则及30%原预测权重，仅将中心化负荷比率残差系数从0.50增至0.70。近零日均不消除阈值风险，双侧拓宽不预设未来偏差方向。',
    edits=[('np.maximum(.8*center[None]+.2+.5*(r-med[None]),0.)',
            'np.maximum(.8*center[None]+.2+.70*(r-med[None]),0.)')])

record(BRANCH, WEEK, 26,
    '026：给确定性日前块校准加入联合散布；当日固定参考日前15036元，当前日前5053元、负荷3318元，前者不是当前可达改善；5次价差反向包括末小时，末六小时日前实际减预测-36.44，与中间两块正误差相反。继承部署版负荷和35%三小时日前块中心，新增65%按历史同日配对、逐小时中位中心化的日前残差。避免仅用块中心抹掉方向不确定性；仅一天，未把末小时事件硬编码。',
    edits=[('current[None,:,2]+.35*block[None]',
            'current[None,:,2]+.35*block[None]+.65*(e-np.median(e,axis=0)[None])')])

record(BRANCH, WEEK, 27,
    '027：负荷中心引入块结构，价格规则不由负贡献判定；当日当前负荷敏感性1633元，中长期/日前为-150/-93元，负值本身不证明过度校准；负荷块比1.0168/0.9952/1.0051/0.9782，5小时不足和1小时超额。继承部署版价差情景及20%锚点，仅把负荷中心由隐含小时中位改成60%小时、40%六小时块中位，维持65%中心修正和65%残差幅度。一天的反向块差异只支持有限汇聚。',
    edits=[('x[:,:,0] *= np.maximum(.35+.65*r,0.)',
            'rm = np.median(r,axis=0)\n    rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,0] *= np.maximum(.35+.65*(.6*rm+.4*rb)[None]+.65*(r-rm[None]),0.)')])

record(BRANCH, WEEK, 28,
    '028：固定版改为负荷与价差联合情景；当日6小时不足、8小时超额，成本1893/3302元；固定及当前负荷敏感性4907元、日前3202元，中长期为0。虽仅2小时价差反向，货币影响仍明显；负荷块比0.9905/0.9946/1.0066/1.0224。使用七天负荷混合中心及60%配对残差，价差45%小时中位中心加60%中心化误差，保留30%原预测；中长期输入不额外校准。一天不足以固定后半日负荷或价格方向。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
se = (ha[:,:,1]-ha[:,:,2])-(hf[:,:,1]-hf[:,:,2])
sm = np.median(se,axis=0)
spread = current[None,:,1]-current[None,:,2]+.45*sm[None]+.60*(se-sm[None])
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.25+.75*(.7*rm+.3*rb)[None]+.60*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,1]-spread,0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])
''')

record(BRANCH, WEEK, 29,
    '029：加小权重上侧负荷情景；当日无价差反向，固定参考和当前两种价格贡献均为0；当前负荷敏感性853元，6小时不足成本1691元而无超额，负荷比1.0101、第三块1.0282。继承部署版原始负荷比率情景，增加15%权重的七天85%分位负荷压力情景且其比率不低于1，原预测20%、原联合情景65%。这是有限上侧覆盖，并非预测负荷必然持续偏低；价格保持不变。',
    edits=[('return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])',
            'high = current.copy()\n    high[:,0] *= np.maximum(np.quantile(r,.85,axis=0),1.)\n    return expected_cap(current,upper,np.concatenate([current[None],x,high[None]]),np.r_[.20,np.full(len(hf),.65/len(hf)),.15])')])

record(BRANCH, WEEK, 30,
    '030：在对数负荷模型中补入价格散布；当日当前负荷/日前敏感性1984/1661元，中长期8元，5小时价差反向；日前日均实际减预测0.24，但四块+10.15/-24.87/+4.62/+11.06。继承部署版对数负荷中心和残差，增加25%七天六小时块日前中心与60%同日配对中心化残差，并给原预测20%权重。价格风险由分块和货币反馈支持，不以接近零日均取消；仅一天不声称跨日持续。',
    edits=[('return expected_cap(current,upper,x)',
            'd = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None]+.60*(d-dm[None]),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.20,np.full(len(hf),.80/len(hf))])')])

record(BRANCH, WEEK, 31,
    '031：分离日前中心与原有双幅度散布；当日日前实际减预测均值3.05而MAE25.73，当前日前敏感性2686元、负荷1271元，价差在3/17/23小时反向。继承部署版完整/半幅度负荷场景及20%原预测权重，将完整情景的日前校准改成40%六小时块中位中心加100%逐小时中心化残差；半幅情景继续由完整情景平分得到。保留散布层次，有限汇聚中心，一天不足以推定较强确定性价格方向。',
    edits=[('full[:,:,2] = np.maximum(current[None,:,2]+e[:,:,2],0.)',
            'dm = np.median(e[:,:,2],axis=0)\n    db = np.repeat(np.median(e[:,:,2].reshape(len(hf),4,6),axis=(0,2)),6)\n    full[:,:,2] = np.maximum(current[None,:,2]+.40*db[None]+e[:,:,2]-dm[None],0.)')])

record(BRANCH, WEEK, 32,
    '032：减少全日中心对分块信息的淹没；当日负荷块比0.9936/1.0212/0.9889/1.0052，当前负荷敏感性2193元；日前第三块实际减预测-13.35而其他块较小，当前日前3042元且5小时价差反向。继承部署版残差宽度，负荷70%全日比率中心分成35%全日和35%六小时块；日前中心改为65%块与35%小时中位，不再混入全日价格中位。所有中心来自运行七天，单日不确定性仍保留。',
    edits=[('x[:,:,0] *= np.maximum(.3+.7*np.median(daily_ratio)+.65*(r-np.median(r,axis=0)[None]),0.)',
            'rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,0] *= np.maximum(.3+.35*np.median(daily_ratio)+.35*rb[None]+.65*(r-np.median(r,axis=0)[None]),0.)'),
           ('center = .5*block+.5*np.median(e)',
            'center = .65*block+.35*np.median(e,axis=0)')])

record(BRANCH, WEEK, 33,
    '033：在既定负荷中心周围增加散布；当日负荷比1.0014、标准差0.0238，6小时不足成本1095元、1小时超额75元；当前负荷敏感性950元而日前101元，仅1小时价差反向。继承部署版价格模型和15%原预测锚点，将负荷原始比率系数0.50升至0.65、小时中位系数0.35降至0.20，保持85%中位中心与15%中性中心总量。改变的是残差幅度，避免把单日不足直接固化为确定上调。',
    edits=[('np.maximum(.5*r+.35*np.median(r,axis=0)[None]+.15,0.)',
            'np.maximum(.65*r+.20*np.median(r,axis=0)[None]+.15,0.)')])

record(BRANCH, WEEK, 34,
    '034：两段报价下单独表示日前中心和散布；当日当前日前敏感性9229元高于负荷3040元，中长期-130元不证明过度校准；5小时价差反向，日前四块残差-10.44/-15.99/+21.17/-21.76。已部署0/2000两段报价，9小时低于封顶价，负偏差成本1408元。保留报价、负荷、中长期及25%锚点，把日前70%原始残差替换为50%六小时块中位中心加85%中心化配对残差；一天不足以固定全日方向。',
    edits=[('x[:,:,1:] = np.maximum(current[None,:,1:]+.7*e,0.)',
            'x[:,:,1:] = np.maximum(current[None,:,1:]+.7*e,0.)\n    dm = np.median(e[:,:,1],axis=0)\n    db = np.repeat(np.median(e[:,:,1].reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.50*db[None]+.85*(e[:,:,1]-dm[None]),0.)')])

record(BRANCH, WEEK, 35,
    '035：价格校准侧重不确定性而非强中心；当日当前日前敏感性7130元、负荷2126元，中长期-369元包含交互，不据此判断过度校准；日前块残差-16.67/+11.48/-4.24/-6.69，4次价差反向。继承部署版负荷、20%原预测锚点，将日前原80%隐含中心和50%散布改为40%小时/块混合中心加80%中心化同日残差。只用单日混合方向支持保守中心和较宽分布，不声称原校准的方向已被证伪。',
    edits=[('x[:,:,2] = np.maximum(current[None,:,2]+.5*e+.3*np.median(e,axis=0)[None],0.)',
            'dm = np.median(e,axis=0)\n    db = np.repeat(np.median(e.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.40*(.5*dm+.5*db)[None]+.80*(e-dm[None]),0.)')])

record(BRANCH, WEEK, 36,
    '036：已部署两段报价仅小幅汇聚日前中心；当日负荷比1.0013、标准差0.0160，当前负荷/日前敏感性496/580元，中长期-1元不能证明过度校准；3次价差反向，日前后两块实际减预测-7.98/-9.74，前两块近零。保留0/2000报价、负荷及85%价格残差幅度，将日前50%中心中的40%按六小时块汇聚、60%仍用小时中位；15%原预测权重不变。单日证据较弱，采用局部调整。',
    edits=[('x[:,:,1:] = np.maximum(current[None,:,1:]+.5*price_center[None]+.85*(e[:,:,1:]-price_center[None]),0.)',
            'x[:,:,1:] = np.maximum(current[None,:,1:]+.5*price_center[None]+.85*(e[:,:,1:]-price_center[None]),0.)\n    db = np.repeat(np.median(e[:,:,2].reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.50*(.6*price_center[:,1]+.4*db)[None]+.85*(e[:,:,2]-price_center[None,:,1]),0.)')])

record(BRANCH, WEEK, 37,
    '037：提高负荷误差情景幅度而不固定加量；当日负荷比1.0140、标准差0.0478，前三块比1.0169/1.0238/1.0345而末块0.9808；当前负荷敏感性3100元、日前2276元，7小时不足成本1437元且无超额。继承部署版日前平滑与联合情景、20%原预测权重，仅把负荷比率误差系数0.75提升至0.90。保留误差正负方向和运行七天结构，单日末块转负不支持统一加量。',
    edits=[('np.maximum(.75*r+.25,0.)','np.maximum(.90*r+.10,0.)')])

record(BRANCH, WEEK, 38,
    '038：用两段粗报价保持申报同时调整成交；当日当前日前敏感性1169元、负荷699元，2小时价差反向，7小时不足成本911元、超额仅36元，正偏差成本99514元。完整继承部署版对数负荷与配对价格情景及20%原预测锚点，仅把全封顶优化改为0/2000两档等量两段优化。使申报下限与成交量可分别选择，未拟合细价格阈值；单日反事实并非未来收益或可达后悔值。',
    edits=[('return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.2,np.full(len(hf),.8/len(hf))])',
            'return expected_two_price(current,upper,np.concatenate([current[None],x]),np.r_[.2,np.full(len(hf),.8/len(hf))],price_grid=np.array([0.,2000.]))')])

record(BRANCH, WEEK, 39,
    '039：固定版仅扩展负荷情景；当日负荷比1.0059、标准差0.0401，5小时不足成本2343元、7小时超额3088元；固定及当前负荷敏感性4349元，日前317元，中长期0元且仅1小时价差反向。新增等比例与加法负荷误差各半的七天情景，按60%原情景、25%同小时中位、15%当前负荷收缩，另保留25%原预测权重。重点覆盖负荷双侧阈值，单日不足以确定哪一种误差表示更稳定。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
e = ha[:,:,0]-hf[:,:,0]
load = .5*current[None,:,0]*r+.5*(current[None,:,0]+e)
lm = np.median(load,axis=0)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(.60*load+.25*lm[None]+.15*current[None,:,0],0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])
''')

record(BRANCH, WEEK, 40,
    '040：两段报价保留，日前中心收缩并分块；当日当前日前敏感性918元大于负荷363元，中长期-49元不意味着过度校准；2小时价差反向，日前四块实际减预测-6.51/+6.65/-15.28/+0.96。继承部署版0/2000报价、负荷和25%锚点，中长期仍为75%残差；日前改为45%小时/块混合中位中心及75%中心化残差。仅减少把混合方向的单日证据解释成确定中心的力度，未依据负贡献删去通道。',
    edits=[('x[:,:,1:] = np.maximum(current[None,:,1:]+.75*e,0.)',
            'x[:,:,1:] = np.maximum(current[None,:,1:]+.75*e,0.)\n    dm = np.median(e[:,:,1],axis=0)\n    db = np.repeat(np.median(e[:,:,1].reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.45*(.5*dm+.5*db)[None]+.75*(e[:,:,1]-dm[None]),0.)')])

record(BRANCH, WEEK, 41,
    '041：主要扩大负荷散布；当日当前负荷敏感性3775元，日前159元，虽日前MAE28.05但仅1小时价差反向；5小时不足成本670元、6小时超额3228元，负荷第三块实际减预测-5.91。继承部署版三小时/小时负荷中心和轻日前校准，仅把中心化负荷残差系数0.55提高至0.75。覆盖双侧阈值而不固定下调；中长期-8元不证明过度校准，单日无跨日趋势结论。',
    edits=[('current[None,:,0]+.55*block[None]+.25*hour[None]+.55*(e-hour[None])',
            'current[None,:,0]+.55*block[None]+.25*hour[None]+.75*(e-hour[None])')])

record(BRANCH, WEEK, 42,
    '042：通过粗两段报价分离量与成交；当日当前日前敏感性2880元超过负荷868元，中长期约1元；4小时价差反向，8小时不足成本1912元、2小时超额661元，正偏差成本98192元。完整继承部署版负荷和日前联合情景，仅将封顶价求解换成0/2000两档等量两段优化，使申报与成交能分别权衡。没有增加价格阈值拟合；一天的输入敏感性不等于部署后悔值或收益保证。',
    edits=[('return expected_cap(current,upper,x)',
            'return expected_two_price(current,upper,x,price_grid=np.array([0.,2000.]))')])

record(BRANCH, WEEK, 43,
    '043：两段报价下采用稳健日前中心；当日当前日前敏感性3426元、负荷1182元，中长期-9元不能证明过度校准；日前四块残差-18.22/-3.34/-10.16/-29.52，幅度差异明显且3小时价差反向。继承0/2000报价、负荷和20%原预测锚点，把日前原均值中心及全幅散布改为55%幅度的60%小时/40%块中位中心加85%中心化残差。只承认一天内的方向和幅度，不宣称负偏差持续。',
    edits=[('x[:,:,2] = np.maximum(current[None,:,2]+e-.4*np.mean(e,axis=0)[None],0.)',
            'dm = np.median(e,axis=0)\n    db = np.repeat(np.median(e.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.55*(.6*dm+.4*db)[None]+.85*(e-dm[None]),0.)')])

record(BRANCH, WEEK, 44,
    '044：有限度地给日前中心加入块信息；当日固定参考日前9891元，但当前日前仅1301元、负荷1358元，不能把参考金额当可达提升；首六小时日前实际减预测-52.92，后续-5.53/+1.54/+9.08，两次价差反向。继承部署版负荷、散布和20%锚点，将日前50%中心改为60%小时中位与40%块中位的混合，残差仍65%。中长期-165元不证明过度校准，不据此删除通道；单日极端块不硬编码。',
    edits=[('x[:,:,2] = np.maximum(current[None,:,2]+.5*dm[None]+.65*(e-dm[None]),0.)',
            'db = np.repeat(np.median(e.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.5*(.6*dm+.4*db)[None]+.65*(e-dm[None]),0.)')])

record(BRANCH, WEEK, 45,
    '045：仅负荷模型补入配对日前不确定性；当日当前日前敏感性1536元大于负荷802元，中长期98元；12小时不足成本2494元，4小时价差反向，日前四块残差+7.64/-39.93/-9.37/+15.68。继承部署版加法负荷情景，新增40%七天六小时块日前中心及65%中心化同日残差，另给原预测20%权重以限制新通道影响。一天不支持全日价格偏移，也不改结算或物理约束。',
    edits=[('return expected_cap(current,upper,x)',
            'd = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.40*db[None]+.65*(d-dm[None]),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.20,np.full(len(hf),.80/len(hf))])')])

record(BRANCH, WEEK, 46,
    '046：两段报价中增加负荷残差覆盖；当日负荷末块实际/预测1.0432，其余块接近1，当前负荷敏感性1627元而日前561元；无申报不足但负偏差成本2699元，超额成本1425元，说明申报与成交阈值均需保留。继承0/2000报价、价格规则、25%锚点及65%负荷块中心，仅把负荷中心化残差系数0.60提高至0.80。保留双侧情景，不将单日末块作为确定性加量。',
    edits=[('current[None,:,0]+.65*center[None]+.6*(e[:,:,0]-np.median(e[:,:,0],axis=0)[None])',
            'current[None,:,0]+.65*center[None]+.80*(e[:,:,0]-np.median(e[:,:,0],axis=0)[None])')])

record(BRANCH, WEEK, 47,
    '047：为负荷情景增加同日配对的日前误差；当日当前日前敏感性5593元、负荷1630元，中长期8元，3次价差反向在2/16/23小时；日前四块残差+3.48/-27.34/-11.26/-1.71。继承部署版负荷和25%负荷中心锚点，仅在七天经验情景中加入35%块中位日前中心与65%逐小时中心化残差，锚点仍用原价格。一天不足以确认价格下偏持续，保留中性价格情景。',
    edits=[('center = current.copy()',
            'd = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.35*db[None]+.65*(d-dm[None]),0.)\n    center = current.copy()')])

record(BRANCH, WEEK, 48,
    '048：不由负日前贡献删校准，局部扩展负荷；当日固定参考日前3221元而当前日前-107元，这不是过度校准证明；当前负荷敏感性1035元，负荷比1.0020、第三块1.0199，4小时不足成本848元、1小时超额344元。继承部署版加法/乘法日前模型和20%原预测锚点，仅把负荷加法/乘法权重从40%/40%改为45%/45%，中性权重由20%降至10%。小幅增加双侧负荷误差覆盖，不从一天确立偏差方向。',
    edits=[('np.maximum(.4*load_add+.4*load_mult+.2*current[None,:,0],0.)',
            'np.maximum(.45*load_add+.45*load_mult+.10*current[None,:,0],0.)')])

record(BRANCH, WEEK, 49,
    '049：双侧价格压力情景共享收缩块中心；当日当前日前敏感性4982元大于负荷1351元，中长期为0，5小时价差反向，日前块残差-8.03/+5.41/+14.95/+0.75。继承部署版0/2000报价、70%联合经验权重及各15%压力情景，保留价差MAD尺度；仅将上下日前压力情景共同中心从原预测移到原预测加35%七天块中位误差，仍对称加减同一尺度。单日只支持有限中心结构，不调权重追逐收益。',
    edits=[('low = current.copy()',
            'stress_center = .35*np.repeat(np.median(e[:,:,2].reshape(len(hf),4,6),axis=(0,2)),6)\n    low = current.copy()'),
           ('low[:,2] = np.maximum(current[:,2]-scale,0.)',
            'low[:,2] = np.maximum(current[:,2]+stress_center-scale,0.)'),
           ('high[:,2] = np.maximum(current[:,2]+scale,0.)',
            'high[:,2] = np.maximum(current[:,2]+stress_center+scale,0.)')])

record(BRANCH, WEEK, 50,
    '050：日前中心分块，并允许两段粗报价；当日当前日前敏感性10861元、负荷2922元，中长期为0，6小时价差反向，9小时不足成本2356元及2小时超额1311元。日前四块残差-3.51/+4.91/+22.62/-11.36，日均3.17掩盖差异。继承部署版负荷、价格散布及20%原预测锚点，将日前中心的一半全局中位改为六小时块中位，并用0/2000两档等量两段优化分离申报与成交。参考日前14667元非可达利润承诺，单日不支持方向延续。',
    edits=[('da_center = .5*np.median(e,axis=0)+.5*np.median(e)',
            'da_block = np.repeat(np.median(e.reshape(len(hf),4,6),axis=(0,2)),6)\n    da_center = .5*np.median(e,axis=0)+.5*da_block'),
           ('return expected_cap(current,upper,np.concatenate([x,current[None]]),np.r_[np.full(len(hf),.8/len(hf)),.2])',
            'return expected_two_price(current,upper,np.concatenate([x,current[None]]),np.r_[np.full(len(hf),.8/len(hf)),.2],price_grid=np.array([0.,2000.]))')])
