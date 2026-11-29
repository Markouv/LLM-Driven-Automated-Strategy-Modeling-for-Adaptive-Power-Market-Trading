"""Kov: explicitly authored WITH week 04 proposals; no evaluation or selection."""
from record_three_day_proposals import record

BRANCH = 'with_attribution'
WEEK = 4

record(BRANCH, WEEK, 1,
    '单日负荷实际/预测均值1.0165、标准差0.0372，固定归因负荷4691元、日前2654元；继承已部署固定策略，新增同日配对的七天负荷/日前残差情景，负荷中心按小时与六小时块各半并收缩30%，日前用25%块中心及65%离差，保留35%原预测权重；只见一天，不认定偏差持续，反事实金额不是可达收益。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.70*(.5*rm[None]+.5*rb[None]-1.)+.70*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None]+.65*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])
''')

record(BRANCH, WEEK, 2,
    '单日负荷比0.9973接近中性，日前实际减预测四块为-4.73、7.30、12.21、12.37元；当前策略日前敏感性2379元、负荷1707元。保留负荷分布，将日前中心改为35%小时/65%六小时块并将中心强度0.50升至0.60，分块响应当天价格误差，仍用七天校准；一天不足证明后续仍低估，敏感性并非收益保证。',
    edits=[('price_center = .5*np.median(e,axis=0)+.5*price_block',
            'price_center = .35*np.median(e,axis=0)+.65*price_block'),
           ('+.5*price_center[None]+.85*', '+.60*price_center[None]+.85*')])

record(BRANCH, WEEK, 3,
    '单日当前策略日前敏感性2133元、负荷552元，日前四块实际减预测10.06、-5.88、-3.19、-18.50元，超额成本仅15.60元；保留负荷代码，将日前纯块中心0.35改为0.45乘35%小时/65%块中心，同时离差0.65升至0.75以表达符号变化；不把单日分块误差当作跨日规律，也不把反事实金额当作可实现利润。',
    edits=[('+.35*db[None]+.65*(d-dm[None])',
            '+.45*(.35*dm+.65*db)[None]+.75*(d-dm[None])')])

record(BRANCH, WEEK, 4,
    '单日日前MAE83.42元且第三六小时块实际减预测-94.40元，固定日前归因9718元远于负荷1254元；负荷比标准差仅0.0110。继承固定策略，新增日前35%块中位中心和75%配对历史离差，负荷仅30%比例修正，原预测占40%；七天运行校准避免硬写当日大误差，一天不能证明下午误差会持续，归因不是部署收益。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.70+.30*r,0.)
x[:,:,2] = np.maximum(current[None,:,2]+.35*db[None]+.75*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])
''')

record(BRANCH, WEEK, 5,
    '单日日前MAE21.51元而预测减实际均值仅2.29元，当前日前敏感性2129元、负荷540元，分块残差有正有负；仅把原日前中心化离差系数0.75升至0.90，保留中心、负荷和原预测权重，扩大价格不确定性的表示；只有一天，不能断言波动可重复，反事实敏感性不等于收益。',
    edits=[('+.75*(d-dm[None])','+.90*(d-dm[None])')])

record(BRANCH, WEEK, 6,
    '单日负荷比均值1.0036但标准差0.0491，超额成本6262元高于缺额1266元，当前负荷敏感性6134元；在既有五分位负荷情景中将比例展开0.75升至0.85，并明确把权重改为0.22/0.22/0.28/0.16/0.12，增加较低负荷支持以回应过量暴露，日前代码不动；这只是单日成本证据下的保守不对称，不能视为长期概率或可达收益。',
    edits=[('np.maximum(.25+.75*levels,0.)','np.maximum(.15+.85*levels,0.)'),
           ('x,[.15,.20,.30,.20,.15])','x,[.22,.22,.28,.16,.12])')])

record(BRANCH, WEEK, 7,
    '单日价差方向零误判，固定及当前日前归因均为零，当前负荷敏感性3556元；负荷比均值1.0055、标准差0.0344，超额成本3066元、缺额1088元。只改负荷：中心强度0.70降为0.60、中心化离差0.75升为0.90，降低对微小平均偏移的依赖并保留两侧不确定性；一天不支持持续性结论，负荷反事实也非收益上限。',
    edits=[('1.+.70*(center[None]-1.)+.75*(r-rm[None])',
            '1.+.60*(center[None]-1.)+.90*(r-rm[None])')])

record(BRANCH, WEEK, 8,
    '单日负荷四块比例1.0061/1.0313/1.0043/0.9875，日前第三块实际减预测-21.70元；固定归因负荷3547元、日前4093元且超额6小时。由固定策略改为配对历史情景，负荷用65%收缩的小时/块中心及75%离差，日前30%块中心和75%离差，原预测占30%；不硬编码当日方向，一天证据不足判断持续性，归因不是可达利润。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.35+.65*(.40*rm+.60*rb)[None]+.75*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.30*db[None]+.75*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])
''')

record(BRANCH, WEEK, 9,
    '单日日前四块残差19.37/4.71/1.50/-12.65元，当前日前敏感性5029元、负荷3440元；旧策略三负荷分位共用一个日前价格，未表达价格离差。改为同日配对七天残差：负荷75%小时/块中心加80%离差，日前30%小时/块中心加75%离差，并保留25%原预测；配对用于保留样本关联，不声称一天已识别稳定相关性或可达收益。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.25+.75*(.5*rm+.5*rb)[None]+.80*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.30*(.4*dm+.6*db)[None]+.75*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])
''')

record(BRANCH, WEEK, 10,
    '单日负荷第二块实际/预测0.9739而首块1.0173，比例标准差0.0334；当前负荷敏感性3050元、日前701元，超额成本2928元。保留价格及权重代码，仅把历史负荷比例情景由80%展开至90%，使相反块方向与两侧离差在内部模型中更充分出现；不预设当日方向延续，反事实敏感性不是经济承诺。',
    edits=[('np.maximum(.20+.80*r,0.)','np.maximum(.10+.90*r,0.)')])

record(BRANCH, WEEK, 11,
    '单日负荷后两块实际/预测1.0160、1.0201，缺额8小时成本1865元而超额为零，当前负荷敏感性1227元、日前251元；把负荷中心的相邻小时环绕平滑换为45%小时/55%六小时块中位数，离差0.50升为0.65，保留已有价格处理以回应块内负荷偏差和缺额暴露；仅一天，不能推断之后仍偏低，反事实金额不等于收益。',
    edits=[('center = .6*m+.2*np.roll(m,1)+.2*np.roll(m,-1)',
            'block = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)\n    center = .45*m+.55*block'),
           ('center[None]+.5*(r-m[None])','center[None]+.65*(r-m[None])')])

record(BRANCH, WEEK, 12,
    '单日日前实际减预测均值15.20元，四块18.04/-0.84/25.48/18.12元，当前日前敏感性4765元；两段价格既有策略出现负偏差成本1769元。仅将七天日前块中心强度0.30提高至0.45，保持离差0.85及原两段价格选择，使中心可有限响应跨小时偏差；一天不足以确认价格长期偏低，也不从反事实直接推算新增利润。',
    edits=[('+.30*bias[None]+.85*','+.45*bias[None]+.85*')])

record(BRANCH, WEEK, 13,
    '单日负荷比1.0111、标准差0.0342，超额成本4570元、缺额1075元；固定负荷/日前归因5904/3069元，中长期归因-1118元包含交互，不能证明过度校准。继承固定策略，新增负荷70%小时/块中心和80%离差、日前25%块中心和65%离差的配对七天情景，原预测占30%；不改中长期通道，不把单日均值当持续偏差或反事实当可达收益。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.30+.70*(.4*rm+.6*rb)[None]+.80*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None]+.65*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])
''')

record(BRANCH, WEEK, 14,
    '单日负荷比0.9907、标准差0.0492，首两块0.9757/0.9746，超额成本5799元大于缺额1723元；当前负荷敏感性5968元。将五个负荷分位改为0.10/0.30/0.50/0.70/0.90以扩展两侧支持，并将权重明确改为0.20/0.23/0.30/0.17/0.10以侧重较低负荷，价格代码保持；此权重是单日风险取舍，非估计的长期概率，归因不承诺利润。',
    edits=[('np.quantile(r,[.15,.35,.5,.65,.85],axis=0)',
            'np.quantile(r,[.10,.30,.50,.70,.90],axis=0)'),
           ('x,[.15,.2,.3,.2,.15])','x,[.20,.23,.30,.17,.10])')])

record(BRANCH, WEEK, 15,
    '单日日前实际减预测均值5.60元，四块8.03/-5.76/17.19/2.96元，当前日前敏感性2502元、负荷1282元；已部署两段端点报价有1391元负偏差成本。将日前中心强度0.35升至0.45且中心改为35%小时/65%六小时块，保持离差、负荷和报价集合；仅依据一天作有限平滑调整，不认定方向持续或把反事实当可得收益。',
    edits=[('+.35*(.5*dm+.5*db)[None]+.75*(d-dm[None])',
            '+.45*(.35*dm+.65*db)[None]+.75*(d-dm[None])')])

record(BRANCH, WEEK, 16,
    '单日日前MAE28.97元而预测减实际均值3.29元，四块实际残差4.99/-15.47/-8.99/6.30元，当前日前敏感性4845元、负荷2421元；把旧日前均值去偏式改为40%小时/块中位中心加90%中位中心化离差，以稳健中心表达符号不同的块，同时保持价格样本分散；不依据中长期负敏感性-7.70元宣称过度校准，单日及反事实均不足保证收益。',
    edits=[('da = e[:,:,2]\n    x[:,:,2] = np.maximum(current[None,:,2]+da-.6*np.mean(da,axis=0)[None],0.)',
            'da = e[:,:,2]\n    dm = np.median(da,axis=0)\n    db = np.repeat(np.median(da.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.40*(.4*dm+.6*db)[None]+.90*(da-dm[None]),0.)')])

record(BRANCH, WEEK, 17,
    '单日负荷四块比例0.9937/1.0118/1.0174/0.9832，当前负荷/日前敏感性1115/1174元，超额成本54元、缺额406元；在原模型上将负荷中心从55%小时/45%块改为40%小时/60%块，并把负荷离差0.60增至0.70，保留价格通道以更平滑地表达相反的块方向；一天不说明此形态持续，反事实仅用于识别通道。',
    edits=[('center = .55*hour+.45*block','center = .40*hour+.60*block'),
           ('+.6*(r-hour[None])','+.70*(r-hour[None])')])

record(BRANCH, WEEK, 18,
    '单日末块负荷实际/预测0.9775，其余块接近或略高于1，当前负荷敏感性2771元、日前2287元，超额1187元大于缺额163元；把加性负荷中心由小时/块各半改为35%小时/65%块，并把负荷离差0.60提高至0.75，保留日前模型；中长期-704元敏感性含交互不作过度校准证据，一天不足推定晚间偏差会延续。',
    edits=[('center = .5*hour+.5*block','center = .35*hour+.65*block'),
           ('+.6*(e-hour[None])','+.75*(e-hour[None])')])

record(BRANCH, WEEK, 19,
    '单日负荷四块比例0.9981/0.9893/0.9899/1.0084，当前负荷敏感性2815元而日前189元；超额成本2969元、缺额1306元。只调整负荷中心，把小时/块/中性权重0.45/0.25/0.30改为0.30/0.40/0.30，离差0.70升至0.85，避免仅凭日前MAE23.75元扩大价格修改；一天不能确立块偏差的持续性，归因非可实现收益。',
    edits=[('.45*rm[None]+.25*rb[None]+.30+.70*(r-rm[None])',
            '.30*rm[None]+.40*rb[None]+.30+.85*(r-rm[None])')])

record(BRANCH, WEEK, 20,
    '单日日前首块实际减预测13.40元、其余三块-3.33/0.85/-1.06元，价差方向误判3小时，当前日前敏感性1940元、负荷1353元；只将日前中心改成50%强度下30%小时/70%块的混合，日前离差0.65升为0.80，维持负荷与中长期通道；修改在七天历史上计算，不硬写当日数值，也不将单日敏感性视为可得利润。',
    edits=[('+.45*(.5*price_center[:,1]+.5*db)[None]+.65*(price_error[:,:,1]-price_center[None,:,1])',
            '+.50*(.30*price_center[:,1]+.70*db)[None]+.80*(price_error[:,:,1]-price_center[None,:,1])')])

record(BRANCH, WEEK, 21,
    '单日负荷比1.0241、标准差0.0507且四块都高于1，固定负荷归因4119元；中长期虽MAE仅1.07元，仍与日前各有3116元归因，说明价差边界交互不可仅凭MAE忽略。由固定策略新增配对七天情景，负荷70%小时/块中心加75%离差，中长期50%残差，日前35%块中心加70%离差，原预测占35%；一天不支持持续方向结论，归因不是可达收益。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.30+.70*(.45*rm+.55*rb)[None]+.75*(r-rm[None]),0.)
x[:,:,1] = np.maximum(current[None,:,1]+.50*(ha[:,:,1]-hf[:,:,1]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.35*db[None]+.70*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])
''')

record(BRANCH, WEEK, 22,
    '单日负荷四块比例0.9894/1.0186/0.9892/0.9866、标准差0.0386，超额成本3793元、缺额612元；当前负荷敏感性5499元而日前167元，虽日前均值低估12.91元仍聚焦数量。把负荷中心改为75%强度下40%小时/60%块，离差0.60升为0.85，维持价格模型；一天不能证明偏差持续或将反事实转换为利润。',
    edits=[('.30+.70*(.6*rm+.4*rb)[None]+.60*(r-rm[None])',
            '.25+.75*(.40*rm+.60*rb)[None]+.85*(r-rm[None])')])

record(BRANCH, WEEK, 23,
    '单日价差方向误判6小时，固定日前归因8248元、当前日前敏感性4295元，日前第三块实际减预测-24.53元；保留原负荷与配对价格情景，把内部求解从两段均报2000改为两段各可报0或2000，以在同一物理成本下表达不成交/半成交/全成交的差异；只提交这一份报价机制修改，单日敏感性不是实际部署后悔值或可达收益。',
    edits=[('return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.20,np.full(len(hf),.80/len(hf))])',
            'return expected_two_price(current,upper,np.concatenate([current[None],x]),np.r_[.20,np.full(len(hf),.80/len(hf))],price_grid=np.array([0.,2000.]))')])

record(BRANCH, WEEK, 24,
    '单日第三块负荷实际/预测0.9667，其余块大于1，比例标准差0.0429，超额成本6419元、缺额1600元；当前负荷敏感性6234元、日前3219元。把原加性/比例混合负荷中心从小时0.65+块0.35改为小时0.40+块0.45，合计收缩至85%，离差0.75增至0.90，保留价格情景；对应平均接近中性但局部离差大的事实，不认定单日形态会持续或承诺反事实收益。',
    edits=[('+.65*load_med[None]+.35*load_block[None]+.75*(load_error-load_med[None])',
            '+.40*load_med[None]+.45*load_block[None]+.90*(load_error-load_med[None])')])

record(BRANCH, WEEK, 25,
    '单日首两块负荷实际/预测0.9916/0.9830、后两块1.0070/1.0010，当前负荷敏感性3599元、日前1396元，超额2425元高于缺额1091元；将相邻三小时中位负荷中心改为40%小时/60%六小时块中位数，并把负荷离差0.70升至0.80，价格代码保留；仅一天，块平滑是保守建模取舍，不证明跨日方向或可得收益。',
    edits=[('center = np.median(np.stack([med,np.roll(med,-1),np.roll(med,1)]),axis=0)',
            'block = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)\n    center = .40*med+.60*block'),
           ('+.70*(r-med[None])','+.80*(r-med[None])')])

record(BRANCH, WEEK, 26,
    '单日负荷四块比例1.0109/0.9835/0.9970/0.9989，超额成本3173元、缺额732元；固定负荷归因3994元、日前431元、中长期零。由固定策略新增仅负荷的七天比例情景，70%小时/块中位中心加75%离差、原预测占35%，避免因中长期MAE1.62元而无据扩大价格改动；一天不能确认比例偏差持续，归因不是可实现收益。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.30+.70*(.50*rm+.50*rb)[None]+.75*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])
''')

record(BRANCH, WEEK, 27,
    '单日日前MAE28.34元而预测减实际均值2.99元，四块实际残差14.39/-13.61/3.88/-16.61元，当前日前敏感性6938元；维持已有价差建模，将价差中心强度0.40收缩至0.30、中心化离差0.85升为1.00，以表达相反方向的不确定性。负中长期敏感性-632元不作过度校准判据，单日及固定校准反事实均不能保证后续收益。',
    edits=[('+.40*(.5*center+.5*spread_block)[None]+.85*(spread_error-center[None])',
            '+.30*(.5*center+.5*spread_block)[None]+1.00*(spread_error-center[None])')])

record(BRANCH, WEEK, 28,
    '单日负荷首块比例1.0355而后三块0.9757/0.9944/0.9807，标准差0.0519，超额2063元、缺额49元；当前负荷/日前敏感性3188/3949元。把负荷中心的小时/块混合从70%/30%改为40%/60%，同时价差中心化离差0.75升至0.90，保留中心收缩和原预测30%权重；这一日的相反块方向仅支持保留不确定性，不支持持续性或收益结论。',
    edits=[('(.7*rm+.3*rb)[None]','(.40*rm+.60*rb)[None]'),
           ('+.75*(se-sm[None])','+.90*(se-sm[None])')])

record(BRANCH, WEEK, 29,
    '单日日前四块实际残差23.31/-6.65/8.71/-32.69元，预测减实际均值1.83元但MAE27.07元，当前日前敏感性4420元高于负荷2234元；保留现有负荷上行情景与中心，只将日前离差系数0.55升至0.85，补充幅度明显大于均值的价格不确定性。中长期负敏感性-11.70元不说明过度校准，一天不足证明未来分布或可得利润。',
    edits=[('+.25*db[None]+.55*(d-dm[None])',
            '+.25*db[None]+.85*(d-dm[None])')])

record(BRANCH, WEEK, 30,
    '单日负荷比1.0059但标准差0.0433，第三块0.9835，超额成本7714元明显高于缺额872元，固定负荷/日前归因8340/2617元；由固定策略新增配对七天情景，负荷75%中心加80%离差、日前25%块中心加65%离差，另给负荷15%分位压力情景15%权重，原预测25%、配对样本60%；压力权重是明确风险取舍并非估计概率，单日不证明长期偏差或可达收益。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.25+.75*(.4*rm+.6*rb)[None]+.80*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None]+.65*(d-dm[None]),0.)
low = current.copy()
low[:,0] *= np.maximum(np.minimum(np.quantile(r,.15,axis=0),1.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x,low[None]]),np.r_[.25,np.full(len(hf),.60/len(hf)),.15])
''')

record(BRANCH, WEEK, 31,
    '单日负荷四块实际/预测均不低于1（1.0013/1.0069/1.0196/1.0109），当前负荷敏感性1954元、日前1289元，缺额6小时成本1200元而超额1小时960元；保留现有原预测/半幅/全幅场景结构及权重，仅把中间场景从50%校正幅度改为65%，有限提高配对残差的覆盖；该改动不硬编码向上偏差，一天不能支持长期负荷趋势或反事实利润承诺。',
    edits=[('half = .5*full+.5*current[None]','half = .65*full+.35*current[None]')])

record(BRANCH, WEEK, 32,
    '单日负荷首块比例1.0386而第二块0.9907，比例标准差0.0435，当前负荷敏感性3524元高于日前1439元；把负荷中心中的日总量比例权重0.35降为0.15、六小时块权重0.35升为0.55，中性0.30不变，并把负荷离差0.65升至0.75，减少全天平均对相反块方向的混合；只见一天，不把该形态认作持续规律或可达收益。',
    edits=[('.3+.35*np.median(daily_ratio)+.35*rb[None]+.65*(r-np.median(r,axis=0)[None])',
            '.30+.15*np.median(daily_ratio)+.55*rb[None]+.75*(r-np.median(r,axis=0)[None])')])

record(BRANCH, WEEK, 33,
    '单日日前实际减预测均值9.30元，四块16.63/7.29/-14.54/27.83元，固定日前归因4136元、负荷2441元；负荷比1.0002近中性但标准差0.0251。由固定策略新增配对七天情景，负荷50%小时/块中心加65%离差，日前45%小时/块中心加80%离差，保留35%原预测；不把三块正误差推广为跨日趋势，也不将归因金额当作可得收益。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.50+.50*(.5*rm+.5*rb)[None]+.65*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.45*(.35*dm+.65*db)[None]+.80*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])
''')

record(BRANCH, WEEK, 34,
    '单日负荷比均值1.0105、标准差0.0420，第三块1.0325，超额成本4813元集中于1小时；当前负荷/日前敏感性5061/5393元。保留已有两段报价与价格情景，只把负荷改为25%中性+45%小时中位+30%块中位并加80%中心化离差，较原90%中心/65%离差更重两侧不确定性；一天不能识别长期尾部概率，当前反事实不是部署后悔值或可达收益。',
    edits=[('x[:,:,0] *= np.maximum(.65*r+.25*np.median(r,axis=0)[None]+.10,0.)',
            'rm = np.median(r,axis=0)\n    rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,0] *= np.maximum(.25+.45*rm[None]+.30*rb[None]+.80*(r-rm[None]),0.)')])

record(BRANCH, WEEK, 35,
    '单日首块负荷实际/预测0.9719、后两块1.0050/1.0040，负荷比标准差0.0396，当前负荷敏感性2740元、日前519元；缺额1813元与超额1909元均存在。把负荷小时/块/中性权重0.50/0.40/0.10改为0.35/0.50/0.15，离差0.75升至0.85，使中心更平滑且保留双侧风险；一天不足确认偏差方向，不以日前较大MAE替代货币机制判断。',
    edits=[('.50*rm[None]+.40*b[None]+.10+.75*(r-rm[None])',
            '.35*rm[None]+.50*b[None]+.15+.85*(r-rm[None])')])

record(BRANCH, WEEK, 36,
    '单日日前全天实际减预测约0.01元，但四块19.78/5.12/-8.96/-15.91元，当前日前敏感性1414元、负荷1280元；保留两段报价和负荷，只将日前中心改为45%强度下35%小时/65%块混合，离差0.85升至0.90，表达日均值掩盖的块内差异；所有中心仍由运行前七天计算，一天不证明日内形态稳定或新增利润。',
    edits=[('+.50*(.6*price_center[:,1]+.4*db)[None]+.85*(e[:,:,2]-price_center[None,:,1])',
            '+.45*(.35*price_center[:,1]+.65*db)[None]+.90*(e[:,:,2]-price_center[None,:,1])')])

record(BRANCH, WEEK, 37,
    '单日当前负荷敏感性1715元、日前1319元，日前第三/第四块实际残差-14.29/8.85元且有2小时价差误判；原策略只校准负荷。保留原加性负荷方案，新增日前25%六小时块中位中心与65%中心化历史离差，按历史日与负荷样本配对并保留原25%预测权重；仅一天证据，不认定价格方向持续或反事实金额可实现。',
    edits=[('return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])',
            'd = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None]+.65*(d-dm[None]),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])')])

record(BRANCH, WEEK, 38,
    '单日日前第二块实际减预测-27.35元、全天-8.19元，当前日前敏感性3178元而负荷259元，两段报价负偏差成本1550元；保留负荷与中长期处理，将日前统一0.65残差改为45%强度的35%小时/65%块中位中心加75%离差，降低对原始中心的依赖并分开处理价格不确定性；不硬编码当日降价幅度，一天与反事实不足保证后续收益。',
    edits=[('x[:,:,1:] = np.maximum(current[None,:,1:]+.65*price_error,0.)',
            'x[:,:,1:] = np.maximum(current[None,:,1:]+.65*price_error,0.)\n    d = price_error[:,:,1]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.45*(.35*dm+.65*db)[None]+.75*(d-dm[None]),0.)')])

record(BRANCH, WEEK, 39,
    '单日日前实际减预测均值仅0.37元、MAE15.80元且价差误判4小时，当前日前敏感性1477元与负荷1742元相近；仅把日前中心强度0.35降至0.25、离差0.65升至0.80，保留现有混合负荷及原预测权重，避免把接近零的日均误差理解为无价格不确定性；中长期-5.99元敏感性不构成过度校准证据，一天不证明修改的长期收益。',
    edits=[('+.35*(.5*dm+.5*db)[None]+.65*(d-dm[None])',
            '+.25*(.5*dm+.5*db)[None]+.80*(d-dm[None])')])

record(BRANCH, WEEK, 40,
    '单日负荷比0.9991、标准差0.0358，末块0.9886，超额成本3785元而缺额零；当前负荷敏感性4034元、日前121元，日前MAE仅3.92元。保留两段报价和价格代码，把负荷0.65样本+0.35小时中位改为0.80样本+0.10小时中位+0.10中性，中心收缩10%且扩大离差；这是单日尾部暴露下的建模调整，不声称长期概率或可达反事实收益。',
    edits=[('np.maximum(.65*r+.35*np.median(r,axis=0)[None],0.)',
            'np.maximum(.80*r+.10*np.median(r,axis=0)[None]+.10,0.)')])

record(BRANCH, WEEK, 41,
    '单日日前实际减预测均值7.32元，中间两块15.82/13.15元而首末块1.26/-0.95元，当前日前敏感性1894元、负荷1630元；保留原三小时加性负荷与情景权重，将日前中心从40%强度的小时/块各半改为50%强度的35%小时/65%块，离差保持0.80；一天只支持有限的块平滑调整，不证明价格持续低估或可实现反事实利润。',
    edits=[('+.40*(.5*dm+.5*db)[None]+.80*(d-dm[None])',
            '+.50*(.35*dm+.65*db)[None]+.80*(d-dm[None])')])

record(BRANCH, WEEK, 42,
    '单日缺额/超额成本均为零，当前负荷敏感性380元而日前4380元；日前实际减预测均值仅0.24元、MAE18.91元且3小时价差误判。保留原校准公式和两段报价，在原七天情景外加入25%原预测权重、历史合计75%，让原预测与校准不确定性共同进入价格决策；该分散不是对负中长期敏感性-5.12元的过度校准判断，单日不足保证收益。',
    edits=[('return expected_two_price(current,upper,x,price_grid=np.array([0.,2000.]))',
            'return expected_two_price(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))],price_grid=np.array([0.,2000.]))')])

record(BRANCH, WEEK, 43,
    '单日负荷后两块实际/预测0.9779/0.9851，全天0.9939，超额成本2859元而缺额零，当前负荷敏感性3084元、日前2036元；只把历史负荷比例映射由40%中性+60%样本改为25%中性+75%样本，让数量模型更充分表示下行样本，保留价格与两段报价。单日不能证明后续负荷仍低于预测，负敏感性不作过度校准证据。',
    edits=[('np.maximum(.4+.6*r,0.)','np.maximum(.25+.75*r,0.)')])

record(BRANCH, WEEK, 44,
    '单日负荷第二块比例0.9706、末块0.9903，超额成本5489元显著高于缺额174元，当前负荷敏感性6216元、日前2060元；将含全天负荷中位数的旧模型改为20%中性+40%小时中位+40%六小时块中位及85%中心化离差，减少全天混合并表示块差异及两侧风险；不因中长期均值误差1.30元扩大该通道，单日和反事实均不保证未来收益。',
    edits=[('x[:,:,0] *= np.maximum(.65*r+.2*np.median(r,axis=0)[None]+.15*np.median(r),0.)',
            'rm = np.median(r,axis=0)\n    rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,0] *= np.maximum(.20+.40*rm[None]+.40*rb[None]+.85*(r-rm[None]),0.)')])

record(BRANCH, WEEK, 45,
    '单日日前实际减预测均值-9.12元，第二/第三块-14.90/-23.12元而首末块接近零，当前日前敏感性2060元、负荷1622元；将日前中心强度0.40改为0.50、小时/块混合40%/60%改为25%/75%，离差0.65升为0.75，保留负荷代码。运行时仍用七天中位数，不硬写本日负偏差；中长期-30.72元敏感性不证明过度校准，也不许诺可达利润。',
    edits=[('+.40*(.4*dm+.6*db)[None]+.65*(d-dm[None])',
            '+.50*(.25*dm+.75*db)[None]+.75*(d-dm[None])')])

record(BRANCH, WEEK, 46,
    '单日价差误判6小时，当前日前敏感性10890元，负荷敏感性-129元且缺额/超额均零；日前四块实际残差22.79/7.89/-5.43/-0.27元。保留负荷和中长期，新增日前独立中心：45%强度的30%小时/70%块中位数及95%中心化离差，替代原45%小时中心和70%离差，以表达价格块差异和较宽分布；负负荷贡献并不能证明过度校准，一天及反事实不足构成收益保证。',
    edits=[('x[:,:,1:] = np.maximum(current[None,:,1:]+.45*price_med[None]+.7*(e[:,:,1:]-price_med[None]),0.)',
            'x[:,:,1:] = np.maximum(current[None,:,1:]+.45*price_med[None]+.7*(e[:,:,1:]-price_med[None]),0.)\n    db = np.repeat(np.median(e[:,:,2].reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.45*(.30*price_med[:,1]+.70*db)[None]+.95*(e[:,:,2]-price_med[None,:,1]),0.)')])

record(BRANCH, WEEK, 47,
    '单日负荷预测高于实际22.45MW，四块实际/预测0.9023/0.8383/0.9398/0.9165，超额成本8024元、缺额3151元；当前负荷敏感性8887元而两价格通道约27/-31元。保留混合加性/比例残差，把负荷中心的小时/块权重60%/40%改为40%/60%，样本及中心情景的中心强度0.80统一升至0.90，离差0.90不变；四块同号仅是一天证据，不能声称跨日持续，价格负贡献不构成删除校准的依据。',
    edits=[('load_center = .60*load_med+.40*load_block','load_center = .40*load_med+.60*load_block'),
           ('.80*load_center','.90*load_center')])

record(BRANCH, WEEK, 48,
    '单日日前四块实际减预测6.34/2.60/8.81/21.44元、全天9.80元，当前日前敏感性1366元而负荷263元，缺额1103元、超额45元；保留负荷和权重，将日前中心强度0.35升至0.50并改为35%小时/65%块混合，离差0.75保持。中心由求解日前七天估计，不将这一天的同号偏差认作持续趋势，中长期-109元敏感性也不等于过度校准。',
    edits=[('+.35*(.5*dm+.5*db)[None]+.75*(d-dm[None])',
            '+.50*(.35*dm+.65*db)[None]+.75*(d-dm[None])')])

record(BRANCH, WEEK, 49,
    '单日价差方向误判5小时、日前MAE26.89元，当前日前敏感性8055元远于负荷871元；既有模型已有对称价格压力情景。保持情景数、幅度、中心与两段报价不变，仅将配对历史/下行压力/上行压力权重0.70/0.15/0.15改为0.60/0.20/0.20，使两侧价格压力有更大决策权重；这不是估计的长期尾部概率，一天和反事实均不能保证收益。',
    edits=[('weights = np.r_[np.full(len(hf),.7/len(hf)),.15,.15]',
            'weights = np.r_[np.full(len(hf),.60/len(hf)),.20,.20]')])

record(BRANCH, WEEK, 50,
    '单日负荷四块实际/预测1.0029/1.0135/1.0309/1.0033，当前负荷敏感性764元、日前340元，缺额与超额成本均零；为限制改动，仅把现有三小时块负荷中心强度0.75微调至0.80、中性权重0.25降至0.20，保留离差0.85和价格模型。四块同号仅来自一天，不认定持续偏差或可实现反事实收益，中长期负贡献不作过度校准结论。',
    edits=[('.75*block[None]+.25+.85*(r-rm[None])',
            '.80*block[None]+.20+.85*(r-rm[None])')])
