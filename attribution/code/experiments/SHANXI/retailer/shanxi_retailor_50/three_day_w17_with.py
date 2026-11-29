"""Week 17: 50 explicit one-day-evidence proposals, with attribution."""
from record_three_day_proposals import record

BRANCH = 'with_attribution'
WEEK = 17

record(BRANCH, WEEK, 1,
    '001 日前价格日均误差小但离散大；当日日前MAE201.35、价差错向11小时，固定模型日前贡献66906元，负荷贡献4112元；日前实际减预测六小时均值87.05、4.71、-1.79、-112.02，不能用日均偏差概括；从已部署固定策略新增七天逐小时去中心日前残差及20%分块中心，负荷仅保留35%去中心比例残差，原预测占50%；仅一天证据，不推断持续偏差。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.35*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.20*db[None]+1.00*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])''')

record(BRANCH, WEEK, 2,
    '002 负荷小偏差与双向波动并存；当日负荷实际预测比1.0115、标准差0.0448，六小时残差两正两负，超额成本2739元；价差无错向且固定模型价格贡献为零；在已部署负荷情景中把中心收缩系数0.50改为0.30、去中心比例残差0.50改为0.65，保留原预测65%与价格输入；仅一天不能确认正向负荷偏差持续。',
    edits=[('1.+.50*(.35*rm[None]+.65*rb[None]-1.)+.50*(r-rm[None])', '1.+.30*(.35*rm[None]+.65*rb[None]-1.)+.65*(r-rm[None])')])

record(BRANCH, WEEK, 3,
    '003 已有负荷校准后仍需表示日前波动；当日负荷四块残差均负，固定模型负荷贡献42657元，而当前策略输入敏感性负荷5805元、日前13639元；日前MAE83.67且价差错向7小时、块残差正负交替；保留已部署负荷处理，把日前分块中心0.30收至0.20、去中心残差0.80扩至1.00；当前敏感性不是可实现后悔值，单日不足以认定校准过强。',
    edits=[('+.30*db[None]+.80*(d-dm[None])', '+.20*db[None]+1.00*(d-dm[None])')])

record(BRANCH, WEEK, 4,
    '004 日前误差主导当日反事实差异；日前MAE151.42、价差错向7小时、固定模型贡献43641元，负荷MAE1.49及贡献526元；从固定策略加入20%七天日前分块中心与95%逐小时去中心残差，原预测占50%，负荷及中长期价格保持预测；六小时日前误差交替变号，只是一天，故不作全量均值校准。',
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.20*db[None]+.95*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])''')

record(BRANCH, WEEK, 5,
    '005 当日负荷低估且日前误差有时段差别；负荷四块实际减预测3.85至7.18、实际预测比1.0290；固定模型负荷与日前贡献3287和6099元，日前错向3小时；从固定策略加入50%负荷分块比例中心和40%去中心比例残差，日前25%分块中心加65%去中心残差，原预测占60%；一日样本仅支持温和联合情景，运行仍取此前七天。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.50*(rb[None]-1.)+.40*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None]+.65*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.60,np.full(len(hf),.40/len(hf))])''')

record(BRANCH, WEEK, 6,
    '006 负荷波动之外存在当日日前同向块误差；负荷比例标准差0.2711、超额成本8254元，保留已部署负荷情景；日前四块实际减预测均为负且日均-29.14，当前价格两变量各贡献3713元含交互并非独立增益；加入35%七天日前分块中心与50%去中心残差，中长期价格不动；仅一天且价差错向1小时，维持55%原预测锚。',
    edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.55,np.full(len(hf),.45/len(hf))])',
'''    d = ha[:,:,2]-hf[:,:,2]
    dm = np.median(d,axis=0)
    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
    x[:,:,2] = np.maximum(current[None,:,2]+.35*db[None]+.50*(d-dm[None]),0.)
    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.55,np.full(len(hf),.45/len(hf))])''')])

record(BRANCH, WEEK, 7,
    '007 日前时段误差仍影响已部署策略；当日负荷四块均高估，保留原负荷校准；日前块残差50.81、-95.41、76.08、-102.74且错向7小时，当前输入敏感性日前43931元而负荷1946元；把日前小时中心0.05改0.10、分块中心0.15改0.25，保留1.15去中心残差与原权重；归因用于定位变量，一天不证明未来同样方向。',
    edits=[('+.05*dm[None]+.15*db[None]+1.15*(d-dm[None])', '+.10*dm[None]+.25*db[None]+1.15*(d-dm[None])')])

record(BRANCH, WEEK, 8,
    '008 当日负荷四块一致高估；实际预测比0.9794、标准差0.0101，已部署策略超额9小时、超额成本3375元，当前负荷输入贡献2333元；日前四块也高估但原代码已作较强分块校准，暂保持；把负荷混合中心系数0.50增至0.70，保留0.50比例残差与原情景权重；这是单日有限证据下的小幅改动，运行用七天中心。',
    edits=[('1.+.50*(.3*rm[None]+.7*rb[None]-1.)+.50*(r-rm[None])', '1.+.70*(.3*rm[None]+.7*rb[None]-1.)+.50*(r-rm[None])')])

record(BRANCH, WEEK, 9,
    '009 当日价格准确而负荷误差仍有成本；日前MAE4.08、价差零错向，固定模型两价格贡献为零，负荷贡献7592元；当前负荷敏感性4111元，价格负贡献不单独证明过校准；根据当日价格误差幅度小这一额外证据，取消已部署日前残差和中心调整，保留全部负荷情景及50%原预测锚；仅一天，不声称价格长期准确。',
    edits=[('x[:,:,2] = np.maximum(current[None,:,2]+.05*dm[None]+.20*db[None]+1.10*(d-dm[None]),0.)', 'x[:,:,2] = current[None,:,2]')])

record(BRANCH, WEEK, 10,
    '010 负荷误差主要表现为离散而非统一偏移；当日负荷MAE17.33、日均预测减实际-2.50、比例标准差0.1640，六小时残差正负交替，当前负荷贡献8965元且超额成本10170元；保留1.05去中心比例残差，把负荷中心系数0.45降至0.25，价格情景与原预测50%均保留；一天证据不足以维持强定向中心。',
    edits=[('1.+.45*(.30*rm[None]+.70*rb[None]-1.)+1.05*(r-rm[None])', '1.+.25*(.30*rm[None]+.70*rb[None]-1.)+1.05*(r-rm[None])')])

record(BRANCH, WEEK, 11,
    '011 当日早段日前误差与负荷波动共同存在；日前六小时首块实际减预测199.53、第二块-55.94，错向10小时，固定模型日前贡献42319元；负荷比例1.0606但标准差0.1425、贡献10444元；从固定策略加入25%负荷分块中心与75%比例残差、25%日前分块中心与全幅去中心日前残差，保留50%原预测；不把首块误差推断为跨日方向。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.25*(rb[None]-1.)+.75*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None]+(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])''')

record(BRANCH, WEEK, 12,
    '012 当日前价格误差以水平偏移为主；日前实际减预测均值30.17、标准差4.14，四块27.11至33.29；负荷比例1.0789且标准差0.0091，保留已有负荷中心与0/2000两段选择；当前日前输入贡献1008元并非可实现后悔值；把日前去中心残差系数0.85减至0.55而保持0.85中心校准，使水平与离散的处理区分；仅一天，不能断言低波动持续。',
    edits=[('+.85*(e-np.median(e,axis=0)[None])', '+.55*(e-np.median(e,axis=0)[None])')])

record(BRANCH, WEEK, 13,
    '013 当日剩余变化集中在日前价格；负荷MAE0.78、比例标准差0.0057，已有负荷微扰继续保留；日前MAE26.29、错向1小时、固定模型贡献2614元，块残差有正有负；在已部署代码加入20%七天日前分块中心与50%去中心残差，保留75%原预测锚与原上限报价；一日样本不支持大幅价格偏移。',
    edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.75,np.full(len(hf),.25/len(hf))])',
'''    d = ha[:,:,2]-hf[:,:,2]
    dm = np.median(d,axis=0)
    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
    x[:,:,2] = np.maximum(current[None,:,2]+.20*db[None]+.50*(d-dm[None]),0.)
    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.75,np.full(len(hf),.25/len(hf))])''')])

record(BRANCH, WEEK, 14,
    '014 日前均值掩盖块间反向误差；日前实际减预测首块-189.54、其余约66至73，MAE110.06、错向4小时，固定模型日前贡献6569元；负荷四块均低估且比例标准差0.0092；从固定策略加入15%日前分块中心与全幅去中心残差，以及60%负荷分块中心和30%比例残差，原预测占60%；仅一天不支持整日方向外推。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.60*(rb[None]-1.)+.30*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.15*db[None]+(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.60,np.full(len(hf),.40/len(hf))])''')

record(BRANCH, WEEK, 15,
    '015 当日价格原预测已较准；日前MAE4.23、价差无错向，固定模型价格贡献约正负23元，当前约正负31元含交互；不能凭负贡献认定过校准，但小误差提供缩小扰动依据；将日前混合中心系数0.35减至0.10、残差0.90减至0.40，保留负荷情景和0/2000两段机制；单日准确不等于长期准确。',
    edits=[('+.35*(.25*dm+.75*db)[None]+.90*(d-dm[None])', '+.10*(.25*dm+.75*db)[None]+.40*(d-dm[None])')])

record(BRANCH, WEEK, 16,
    '016 当日负荷一致低估且离散小；负荷四块实际减预测14.44至17.61、实际预测比1.0970和标准差0.0065，短缺成本2971元；固定模型负荷贡献4337元而日前仅49元；从固定策略加入75%的七天全局与小时混合比例中心、30%去中心比例残差，原预测占25%，价格维持预测；仅一天支持方向性尝试，不承诺未来仍低估。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
center = .20*rm+.80*np.median(r)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.75*(center[None]-1.)+.30*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])''')

record(BRANCH, WEEK, 17,
    '017 当日负荷均值小而时段波动大；负荷MAE23.48、日均预测减实际-0.96，块残差1.44、-8.80、-7.52、18.71，当前负荷敏感性11602元；保留原加法残差1.15和价格情景，把负荷混合中心系数0.65降至0.35，避免一天的双向偏移支撑强中心；价格负贡献本身不作过校准结论。',
    edits=[('+.65*(.25*lm[None]+.75*lb[None])+1.15*(le-lm[None])', '+.35*(.25*lm[None]+.75*lb[None])+1.15*(le-lm[None])')])

record(BRANCH, WEEK, 18,
    '018 当日负荷分布仍值得较高权重；负荷MAE20.33、标准差24.03，超额成本13317元、超额6小时，当前负荷输入贡献14444元而日前597元；保留已部署负荷加法中心与1.15去中心残差，把负荷情景总权重50%增至65%、原预测50%减至35%，价格仍取预测；这是一天的误差结构依据，不能宣称更高权重必然提高后续利润。',
    edits=[('np.r_[.50,np.full(len(hf),.50/len(hf))]', 'np.r_[.35,np.full(len(hf),.65/len(hf))]')])

record(BRANCH, WEEK, 19,
    '019 当日负荷与日前均有小到中等影响；负荷MAE3.35、固定模型贡献2473元，日前MAE24.88、错向2小时、贡献3511元；从固定策略加入25%负荷分块比例中心与55%去中心比例残差，日前15%分块中心与65%去中心残差，保留60%原预测；中长期虽均低估2.56但固定模型贡献为零，暂不另加校准；仅一天不推断长期结构。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.25*(rb[None]-1.)+.55*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.15*db[None]+.65*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.60,np.full(len(hf),.40/len(hf))])''')

record(BRANCH, WEEK, 20,
    '020 当日负荷四块均高估且幅度不同；实际减预测-2.43、-6.95、-12.51、-16.98，固定模型负荷贡献22803元、当前3838元，日前当前贡献259元；保留负荷加法残差1.25、价格和权重，把负荷分块为主的中心系数0.30增至0.50；只描述当日小时差异，运行中心仍由此前七天估计，不称跨日趋势。',
    edits=[('+.30*(.2*lm[None]+.8*lb[None])+1.25*(le-lm[None])', '+.50*(.2*lm[None]+.8*lb[None])+1.25*(le-lm[None])')])

record(BRANCH, WEEK, 21,
    '021 负荷比例均值与能量均值方向不同；当日实际预测比均值1.0104，但实际减预测日均-7.40，负荷标准差37.36、块残差21.51、-13.53、-33.83、-3.76；当前负荷贡献29170元且超额成本33034元；把原比例负荷建模明确改为MW加法残差，45%混合中心加1.10去中心残差，价格与权重保持；避免比例均值受各小时规模差异影响，仅一天不认定其长期优劣。',
    edits=[('''    r = safe_ratio(ha[:,:,0],hf[:,:,0])
    rm = np.median(r,axis=0)
    rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)''',
'''    le = ha[:,:,0]-hf[:,:,0]
    lm = np.median(le,axis=0)
    lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)'''),
    ('x[:,:,0] *= np.maximum(1.+.65*(.15*rm[None]+.85*rb[None]-1.)+1.00*(r-rm[None]),0.)',
     'x[:,:,0] = np.maximum(current[None,:,0]+.45*(.20*lm[None]+.80*lb[None])+1.10*(le-lm[None]),0.)')])

record(BRANCH, WEEK, 22,
    '022 日前绝对误差没有对应当日方向损失；日前预测高估37.36但价差零错向、固定模型价格贡献均为零；负荷MAE16.31、标准差21.58、贡献8402元，前三块实际减预测为正而末块略负；从固定策略新增40%负荷加法混合中心与全幅去中心残差，原预测45%，不额外校准价格；只据当日成本相关性定位负荷，运行统计仍用此前七天。',
    body='''le = ha[:,:,0]-hf[:,:,0]
lm = np.median(le,axis=0)
lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.40*(.25*lm[None]+.75*lb[None])+(le-lm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])''')

record(BRANCH, WEEK, 23,
    '023 负荷误差日均不足以代表小时变化；负荷MAE15.90而日均实际减预测1.83，块残差2.18、-8.55、18.93、-5.26，当前负荷输入贡献4415元；保留1.10去中心比例残差、日前校准与情景权重，把负荷中心0.65减至0.35；日前四块均低估已有中心处理，一天不能支持强负荷定向调整。',
    edits=[('1.+.65*(.25*rm[None]+.75*rb[None]-1.)+1.10*(r-rm[None])', '1.+.35*(.25*rm[None]+.75*rb[None]-1.)+1.10*(r-rm[None])')])

record(BRANCH, WEEK, 24,
    '024 已部署两段策略对日前输入较敏感；当日前MAE102.68、标准差134.33、块残差22.01、5.20、-57.61、-43.74，当前日前输入贡献30946元不是可达后悔值；负荷各块高估且已有加法校准，继续保留；日前混合中心0.65收至0.40，保留1.15去中心残差与0/2000两段选择，以混合符号的一日证据限制中心信任；不以任何负归因作为过校准证明。',
    edits=[('+.65*(.15*dm+.85*db)[None]+1.15*(d-dm[None])', '+.40*(.15*dm+.85*db)[None]+1.15*(d-dm[None])')])

record(BRANCH, WEEK, 25,
    '025 当日负荷误差集中于水平；负荷实际减预测日均14.91、标准差1.31，比例标准差0.0086，当前负荷输入贡献3322元且无短缺或超额小时；保留原完整负荷中心、日前处理与两段报价，将负荷去中心比例残差0.70收至0.40，以较小扰动围绕已估计中心；一日低离散不证明七天或未来低离散，故仍保留残差。',
    edits=[('1.+1.00*(rc[None]-1.)+.70*(r-rm[None])', '1.+1.00*(rc[None]-1.)+.40*(r-rm[None])')])

record(BRANCH, WEEK, 26,
    '026 当日负荷误差很小且当前输入敏感性近零；负荷MAE0.97、标准差1.07，当前负荷贡献0.68元，日前贡献265元；保留已部署加法中心、联合价差残差和两段机制，仅把负荷去中心加法残差1.00减至0.65，减少微小负荷误差带来的情景扩张；这基于误差尺度而非负价格归因推断，单日不能证实长期精度。',
    edits=[('+.20*(.25*lm[None]+.75*lb[None])+1.00*(le-lm[None])', '+.20*(.25*lm[None]+.75*lb[None])+.65*(le-lm[None])')])

record(BRANCH, WEEK, 27,
    '027 当日负荷残差幅度值得更充分表示；负荷MAE20.68、标准差27.35，当前负荷贡献12085元，超额成本13858元而短缺2650元；价格错向1小时、当前日前贡献270元，继续保持原价格；在已部署负荷加法情景中把去中心残差1.05增至1.25，中心及权重不变，双向残差交由相同结算目标权衡；一日证据不足以推断未来波动幅度。',
    edits=[('+.80*(.30*lm[None]+.70*lb[None])+1.05*(le-lm[None])', '+.80*(.30*lm[None]+.70*lb[None])+1.25*(le-lm[None])')])

record(BRANCH, WEEK, 28,
    '028 当日负荷块偏差多数向下；实际减预测四块-1.71、0.16、-1.69、-2.97，比例均值0.9926，当前负荷贡献1176元、超额6小时；保持原价差联合残差与0.80比例离散，把负荷混合中心0.35增至0.50，以七天中心承接这一天的小幅方向线索；中长期负归因不单独解释为校准过度，一日不能证明偏差持续。',
    edits=[('1.+.35*(.35*rm[None]+.65*rb[None]-1.)+.80*(r-rm[None])', '1.+.50*(.35*rm[None]+.65*rb[None]-1.)+.80*(r-rm[None])')])

record(BRANCH, WEEK, 29,
    '029 当日原预测误差较小；负荷MAE4.06、比例标准差0.0315，短缺成本288元与超额152元，当前负荷贡献1198元；价格零错向且贡献均为零；保留已部署负荷中心和残差结构，把原预测权重45%增至60%、情景总权重55%减至40%，使有限校准更贴近当日较准的原预测；只作一天信息下的保守权重修改。',
    edits=[('np.r_[.45,np.full(len(hf),.55/len(hf))]', 'np.r_[.60,np.full(len(hf),.40/len(hf))]')])

record(BRANCH, WEEK, 30,
    '030 当日前价格误差正负抵消；实际减预测四块8.60、5.81、7.55、-16.71，日均1.31、价差零错向，固定模型日前贡献零而当前472元；保留0.90日前去中心残差、负荷建模和两段选择，把日前小时中心0.20与分块中心0.25均减至0.10，降低日均方向不足时的中心影响；一日敏感性不是部署收益或过校准证明。',
    edits=[('+.20*dm[None]+.25*db[None]+.90*(d-dm[None])', '+.10*dm[None]+.10*db[None]+.90*(d-dm[None])')])

record(BRANCH, WEEK, 31,
    '031 当日前四块均低估；实际减预测21.85、4.59、9.55、14.84，日前MAE25.93、错向3小时，当前日前输入贡献5878元；保留原联合价格残差以维持同日两价格关联，仅把日前分块中心系数0.25提高至0.45，中长期仍为0.25，负荷与权重保持；中长期负贡献不解释为过度校准，单日方向仅支持部分中心修改。',
    edits=[('+.25*eb[None]+np.array([.75,1.00])[None,None,:]*(e-em[None])', '+np.array([.25,.45])[None,None,:]*eb[None]+np.array([.75,1.00])[None,None,:]*(e-em[None])')])

record(BRANCH, WEEK, 32,
    '032 当日负荷日均偏差近零但有双向误差；负荷MAE3.26、预测减实际0.29、比例标准差0.0218，当前负荷贡献1432元而两价格输入贡献较小；把负荷分块中心0.50降至0.25、去中心比例残差0.40增至0.60，保留价格处理及权重；价格负贡献本身不能证明过校准，本案只依据负荷误差结构改动负荷，且不外推多日。',
    edits=[('1.+.50*(rb[None]-1.)+.40*(r-rm[None])', '1.+.25*(rb[None]-1.)+.60*(r-rm[None])')])

record(BRANCH, WEEK, 33,
    '033 当日负荷误差离散很小；负荷MAE1.14、标准差1.09、比例标准差0.0061，四块均轻微高估，当前负荷贡献-265元不能证明校准过强；结合小误差尺度，仅将负荷去中心比例残差1.00降至0.50，原0.70中心、日前校准及权重保持；保留残差以承认单日不足，未以负归因作为独立改动理由。',
    edits=[('1.+.70*(.20*rm[None]+.80*rb[None]-1.)+1.00*(r-rm[None])', '1.+.70*(.20*rm[None]+.80*rb[None]-1.)+.50*(r-rm[None])')])

record(BRANCH, WEEK, 34,
    '034 当日少数负荷超额小时具有较大成本；负荷MAE4.89、比例标准差0.0338，超额3小时成本6183元，当前负荷贡献6206元而价格贡献较小；保留已有负荷中心、价格联合情景和两段报价，把负荷去中心比例残差0.95扩至1.10，显式增加双向误差分布宽度供原结算目标权衡；不把一天的超额小时当作未来规律。',
    edits=[('.45+.10*rm[None]+.45*rb[None]+.95*(r-rm[None])', '.45+.10*rm[None]+.45*rb[None]+1.10*(r-rm[None])')])

record(BRANCH, WEEK, 35,
    '035 当日负荷高估集中且经济影响明显；负荷四块实际减预测均负、比例0.9206，超额12小时成本25960元，当前负荷贡献22469元；日前虽然高估38.77但价差零错向，暂保留价格处理；把负荷分块中心系数0.45提高至0.75，残差0.75、55%原预测锚与两段机制均保留；只用一天支持部分方向校准，不据负日前贡献认定过校准。',
    edits=[('1.+.45*(rb[None]-1.)+.75*(r-rm[None])', '1.+.75*(rb[None]-1.)+.75*(r-rm[None])')])

record(BRANCH, WEEK, 36,
    '036 当日原预测整体误差较小；负荷MAE4.12、日均偏差-0.08，日前MAE3.90，当前负荷及两价格输入贡献分别388、158、159元；保留全部校准公式和0/2000两段机制，把情景总权重85%降至70%、原预测15%提高至30%，在单日接近无偏的证据下增加原预测份额；不把当日精度推广到未来。',
    edits=[('np.r_[np.full(len(hf),.85/len(hf)),.15]', 'np.r_[np.full(len(hf),.70/len(hf)),.30]')])

record(BRANCH, WEEK, 37,
    '037 当日较大的日前绝对误差未造成方向损失；日前高估36.55但价差零错向且固定模型价格贡献零，负荷MAE0.87、比例标准差0.0050、贡献277元；从固定策略仅加入25%负荷分块比例中心和25%去中心比例残差，原预测占80%，价格不另校准；这是很小的一日证据下的有限修改，不能认定价格误差长期无害。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.25*(rb[None]-1.)+.25*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.80,np.full(len(hf),.20/len(hf))])''')

record(BRANCH, WEEK, 38,
    '038 当日前误差显著改变价差方向；日前MAE148.39、错向9小时、固定模型贡献41439元，块残差14.43、-186.97、14.48、91.91；负荷虽MAE1.33但贡献4035元；从固定策略加入15%日前分块中心与全幅去中心残差、40%负荷分块中心与30%比例残差，并允许0/2000两段各半报价表示半量成交，原预测占45%；一日误差只能支持该具体尝试，不声称实现反事实最优。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.40*(rb[None]-1.)+.30*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.15*db[None]+(d-dm[None]),0.)
return expected_two_price(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))],price_grid=np.array([0.,2000.]))''')

record(BRANCH, WEEK, 39,
    '039 当日前价格多数块轻度低估；实际减预测四块-0.93、12.25、9.69、1.07，日前MAE19.86、错向1小时，当前日前输入贡献714元；负荷MAE0.80且接近无偏，保留负荷和中长期处理；把日前分块中心0.20小幅增至0.30，去中心残差和60%原预测锚均不变；仅一天支持有限中心调整，不等同于可获得714元改善。',
    edits=[('+.20*db[None]+1.00*(d-dm[None])', '+.30*db[None]+1.00*(d-dm[None])')])

record(BRANCH, WEEK, 40,
    '040 当前策略仍对日前输入敏感；日前MAE142.42、标准差166.00、错向6小时，块残差25.81、-129.80、-36.14、-42.92，当前日前贡献36212元；保留负荷及两段机制，将日前原0.30混合中心改为0.10小时中心加0.35分块中心，去中心残差0.90增至1.05，以兼顾多数块方向及较大离散；负荷负贡献不是过校准证据，单日不能保证该修改的收益。',
    edits=[('+.30*(.25*dm+.75*db)[None]+.90*(e[:,:,1]-dm[None])', '+.10*dm[None]+.35*db[None]+1.05*(e[:,:,1]-dm[None])')])

record(BRANCH, WEEK, 41,
    '041 当日负荷同向高估而价格预测较准；负荷实际减预测四块约-11至-14，保留已有强负荷中心；日前MAE3.73、价差零错向，固定模型价格贡献零，当前负价格贡献不证明过校准；根据小误差尺度，把日前混合中心0.55减至0.20、去中心残差1.00减至0.50，保留负荷与两段报价；仅一天，仍保留部分价格不确定性。',
    edits=[('+.55*(.25*dm+.75*db)[None]+1.00*(d-dm[None])', '+.20*(.25*dm+.75*db)[None]+.50*(d-dm[None])')])

record(BRANCH, WEEK, 42,
    '042 当日负荷近乎无偏且块残差混合；实际预测比1.0013、比例标准差0.0210，四块-1.32、0.15、-0.29、2.25，当前负荷输入贡献1367元；把负荷中心权重0.75收至0.40、单位比例锚0.25增至0.60，保留0.75残差、价格情景与两段机制；不因日前负贡献认定过校准，只针对一天未支持强负荷方向的证据改动。',
    edits=[('.75*center[None]+.25+.75*(r-med[None])', '.40*center[None]+.60+.75*(r-med[None])')])

record(BRANCH, WEEK, 43,
    '043 当日两价格共同改变价差；日前四块实际减预测约30至40、中长期约0至-2，价差错向4小时，固定模型中长期和日前贡献1003及1587元包含交互；从固定策略加入60%价差分块残差中心与45%去中心价差残差，并加50%负荷分块中心与35%比例残差，原预测50%；价差修正通过日前内部情景表达，中长期输入保持预测，单日归因不是两个独立可获增益。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = (ha[:,:,2]-hf[:,:,2])-(ha[:,:,1]-hf[:,:,1])
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.50*(rb[None]-1.)+.35*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.60*db[None]+.45*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])''')

record(BRANCH, WEEK, 44,
    '044 当日前各块均高估且当前价格影响仍较大；日前实际减预测-56.51、-27.69、-109.89、-112.25，MAE156.73、错向5小时，当前日前贡献9908元而负荷795元；保留已部署负荷、联合价差去中心残差1.10和两段机制，把价差分块中心0.35增至0.55，小时中心0.10不变；此为单日同向块证据的部分校准，不声称跨日持续。',
    edits=[('+.10*dm[None]+.35*db[None]+1.10*(d-dm[None])', '+.10*dm[None]+.55*db[None]+1.10*(d-dm[None])')])

record(BRANCH, WEEK, 45,
    '045 当日前离散及方向错误占主导；日前MAE166.92、标准差208.88、错向10小时，固定模型日前贡献64852元，负荷贡献2989元且比例均值1.0053；从固定策略加入30%日前分块中心与1.05去中心残差、40%负荷去中心比例残差，原预测45%，允许0/2000两段半量成交；不以较小日均负荷偏差作定向校准，一天不保证新两段机制获利。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.40*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.30*db[None]+1.05*(d-dm[None]),0.)
return expected_two_price(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))],price_grid=np.array([0.,2000.]))''')

record(BRANCH, WEEK, 46,
    '046 当日负荷尾部成本较大；负荷MAE21.63、标准差29.62而日均预测减实际仅1.50，超额4小时成本33997元，当前负荷输入贡献34552元；保留较弱的0.35负荷中心及原日前处理，把负荷去中心加法残差1.05扩至1.30，增加双向负荷分布宽度而非外推日均方向；一日无法证明这些尾部将重复，后续仅提交此一案。',
    edits=[('+.35*(.35*lm[None]+.65*lb[None])+1.05*(le-lm[None])', '+.35*(.35*lm[None]+.65*lb[None])+1.30*(le-lm[None])')])

record(BRANCH, WEEK, 47,
    '047 当日负荷低估与日前高估同时存在；负荷四块实际减预测9.83至16.91、比例1.0812，日前四块均负且MAE123.88、错向4小时，固定模型日前贡献36878元、负荷2593元；从固定策略加入65%混合负荷比例中心与50%去中心比例残差，日前45%分块中心与90%去中心残差，原预测35%，保留上限报价；只据一天作联合修改，七天校准方向仍由运行历史决定。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.65*(.20*rm[None]+.80*rb[None]-1.)+.50*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.45*db[None]+.90*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(BRANCH, WEEK, 48,
    '048 当日前日均偏差掩盖最后一块反向误差；实际减预测-2.97、-10.46、-5.11、28.70，MAE27.91、错向3小时，当前日前输入贡献3833元；保留负荷0.60中心与0.75残差，把日前分块中心0.40减至0.25、去中心残差1.00增至1.15，小时中心及权重不变；中长期负贡献不作为过校准结论，一日块间反向只支持降低中心依赖。',
    edits=[('+.05*dm[None]+.40*db[None]+1.00*(d-dm[None])', '+.05*dm[None]+.25*db[None]+1.15*(d-dm[None])')])

record(BRANCH, WEEK, 49,
    '049 当日负荷偏差方向清楚但离散小；实际减预测四块约-11至-12，负荷标准差1.37、比例标准差0.0063；当前负荷贡献-1834元并不证明中心过强；保留0.90混合负荷中心、压力情景结构和两段报价，仅把负荷去中心比例残差0.95减至0.60，随之收窄由这些情景导出的负荷分位数；理由是单日小离散而非负贡献，仍保留不确定性。',
    edits=[('.10+.90*(.10*rm+.40*rb+.50*np.median(r))[None]+.95*(r-rm[None])', '.10+.90*(.10*rm+.40*rb+.50*np.median(r))[None]+.60*(r-rm[None])')])

record(BRANCH, WEEK, 50,
    '050 当日负荷误差较小且六小时偏差有正有负；负荷MAE3.91、比例标准差0.0273，四块实际减预测-0.74、-2.41、0.51、-3.32，当前负荷输入贡献1086元；将原负荷中心由三小时池化改为六小时池化，保留中心系数0.75、残差0.85、日前处理和两段机制，减少短块中心受局部误差影响；仅一天可见反馈，不将其当作跨日稳定结构。',
    edits=[('np.repeat(np.median(r.reshape(len(hf),8,3),axis=(0,2)),3)', 'np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)')])
