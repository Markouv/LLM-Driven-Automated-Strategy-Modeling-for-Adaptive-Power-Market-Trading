"""Kov: week 08 WITH, explicit per-scenario author decisions; no evaluation."""
from record_three_day_proposals import record

BRANCH = 'with_attribution'
WEEK = 8

record(BRANCH, WEEK, 1,
    '001日前价格六小时块实际减预测均为正，末块106.01元/MWh，当前输入反事实的日前贡献3987.45元、负荷875.73元；仅有一天不能证明日间持续偏差，保留负荷与联合残差，把运行前7日日前分块中位修正系数从0.25小幅升至0.35，不将反事实贡献当作可达收益。',
    edits=[('.20*dm[None]+.25*db[None]+1.00*(d-dm[None])', '.20*dm[None]+.35*db[None]+1.00*(d-dm[None])')])

record(BRANCH, WEEK, 2,
    '002负荷MAE为4.80MW、均值预测高1.30MW，六小时负荷残差从-5.65至+2.16MW，实际超额成本4019.58元；当前负荷输入贡献3948.81元高于日前3369.66元，优先把负荷中心化残差幅度0.65提高至0.85，保持中心与日前项。仅一天不支持统一下调负荷，归因仅用于定位敏感输入。',
    edits=[('+.65*(r-rm[None])', '+.85*(r-rm[None])')])

record(BRANCH, WEEK, 3,
    '003固定策略当日9小时超额、超额成本2749.87元，负荷均值误差仅-0.09MW但负荷货币贡献2756.62元，日前贡献1027.83元；从固定策略建立温和负荷情景，运行前7日小时与分块比率中心混合后收缩至0.35、中心化残差取0.75，原预测权重0.45。此案优先处理负荷铰点附近分散误差，单日不足以估计持续方向，价格仍用输入预测。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.35*(.4*rm[None]+.6*rb[None]-1.)+.75*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])
''')

record(BRANCH, WEEK, 4,
    '004日前MAE168.27元/MWh且价差方向错12小时，日前当前输入贡献32069.40元明显大于负荷846.10元；四块日前残差为-6.63、-8.84、40.66、106.47，不能用全天同一平移概括，故把日前中心化残差幅度0.80升至1.00以保留运行7日尾部，其他中心、负荷与权重保持。只有一天，不能声称将来同样高波动或把归因当作部署后悔值。',
    edits=[('+.80*(d-dm[None])', '+1.00*(d-dm[None])')])

record(BRANCH, WEEK, 5,
    '005固定策略当日负荷MAE20.87MW、实际/预测均值1.1021，但仍有12677.06元超额成本，不能由负荷低估直接推出应统一增仓；负荷与日前受控贡献分别13738.11、10775.21元，日前均值误差2.98而MAE153.60。重写为配对负荷与日前残差情景：负荷平滑中心0.65、分散0.85，日前分块中心0.20与完整中心化残差，留原预测0.30权重。仅一天支持同时表述两类不确定性，校准仍取运行前7日。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.65*(.4*rm[None]+.6*rb[None]-1.)+.85*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.20*db[None]+1.00*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])
''')

record(BRANCH, WEEK, 11,
    '011日前MAE201.50元/MWh、价差方向错12小时，当前日前输入贡献43034.93元远大于负荷1514.95元；四块日前实际减预测63.05、-51.65、131.74、117.54，全天低估65.17但块间异号。保留中心化残差0.90，将运行7日分块中位校准0.25小幅升至0.40，允许各块自行确定方向。仅一天不能推断跨日低估，贡献不作收益承诺。',
    edits=[('+.25*db[None]+.90*(d-dm[None])', '+.40*db[None]+.90*(d-dm[None])')])

record(BRANCH, WEEK, 12,
    '012日前预测当日全为低估，MAE与低估均值同为31.14元/MWh，四块偏差仅28.58至32.84；当前日前贡献-2281.29元是固定校准背景输入反事实，不能据此判断过校准或反向补偿。保留0.65校准强度、残差和两段机制，只把日前中心中的分块/全局权重0.40/0.60改为0.25/0.75，以匹配当日较共同的偏移形态并减少分块噪声；一天证据有限。',
    edits=[('bias = .40*np.repeat(np.median(block,axis=0),6)+.60*np.median(e)', 'bias = .25*np.repeat(np.median(block,axis=0),6)+.75*np.median(e)')])

record(BRANCH, WEEK, 13,
    '013固定策略当日9个超额小时与3624.77元超额成本，负荷贡献4109.68元；日前贡献2258.34元、四块实际减预测均负而MAE21.30大于均值高估7.86。加入配对情景：负荷平滑中心0.45与中心化残差0.90，日前分块0.35与残差0.65，原预测权重0.40；负荷均值仅高0.79MW，不统一砍量。LT负贡献不解释为过校准，保持原输入；仅一天，运行7日重新估计各中心。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.45*(.4*rm[None]+.6*rb[None]-1.)+.90*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.35*db[None]+.65*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])
''')

record(BRANCH, WEEK, 14,
    '014负荷与日前均值误差仅0.31MW及0.41元/MWh，但MAE分别4.28与18.88；固定策略10个超额小时、超额6678.12元，负荷和日前贡献6898.16、7781.89元，价差错6小时。用前7日配对中心化残差构建情景，负荷幅度0.95、日前0.90，原预测权重0.30；不加入未被单日近零均值识别的方向平移。此为分散误差建模，不能保证未来均值为零或收益提升。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.95*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.90*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])
''')

record(BRANCH, WEEK, 15,
    '015当前负荷输入贡献250.42元、日前2910.29元，实际超额成本4.44元而日前MAE18.34元/MWh，块残差-4.34、0.72、-20.19、7.55呈混合方向；保留负荷和两段报价，将日前中心化残差0.75升至0.90，继续使用原平滑中心以免把单日某块直接外推。仅一天且输入反事实不是历史部署后悔值。',
    edits=[('+.75*(d-dm[None])', '+.90*(d-dm[None])')])

record(BRANCH, WEEK, 16,
    '016当日负荷全为低估，均值和MAE同为15.94MW，四块低估13.93至17.68MW，当前负荷输入贡献3187.04元而日前275.65元；7个缺额小时、无超额。将负荷平滑中心修正0.80升至0.90，保留分散0.75与原预测情景。修正仍由运行前7日估计，不把当日15.94MW直接加入后续，单日不证明持续性。',
    edits=[('1.+.80*(.2*rm[None]+.8*rb[None]-1.)', '1.+.90*(.2*rm[None]+.8*rb[None]-1.)')])

record(BRANCH, WEEK, 17,
    '017负荷MAE20.03MW但均值低估仅1.47MW，四块实际减预测-2.98、19.34、1.76、-12.25；当前负荷贡献8172.82元仍显著，日前15158.10元且前版已保留1.10倍日前中心化残差。此案保持日前和两段机制，将负荷中心化残差0.70升至0.90以扩展配对情景两侧，保留收缩中心。仅一天不足识别方向或长期相关结构，归因只用于定位。',
    edits=[('+.70*(r-hour[None])', '+.90*(r-hour[None])')])

record(BRANCH, WEEK, 18,
    '018固定策略当日14个超额小时、超额成本42458.97元，负荷贡献40635.48元远大于日前4498.87元；负荷均值预测高13.52MW、MAE22.43，四块实际减预测均负且幅度不同。优先建立负荷情景：小时/分块中心0.35/0.65混合后修正0.75，完整中心化残差，原预测0.20权重；价格保持预测。校准来自运行前7日而非把单日均值硬编码，不能由一天保证负荷继续高估。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.75*(.35*rm[None]+.65*rb[None]-1.)+1.00*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.20,np.full(len(hf),.80/len(hf))])
''')

record(BRANCH, WEEK, 19,
    '019固定策略当日负荷MAE4.09MW、均值低估2.45MW，仍有4个超额小时及1948.39元超额成本，负荷贡献2503.76元；日前贡献1926.29元且价差错3小时。加入配对情景，负荷平滑中心修正0.55、残差0.75，日前分块0.25与残差0.60，保留原预测0.45权重，兼顾两类误差而不由全天均值直接增仓。仅一天不能证实持续低估，运行前7日重新估计。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.55*(.4*rm[None]+.6*rb[None]-1.)+.75*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None]+.60*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])
''')

record(BRANCH, WEEK, 20,
    '020负荷均值误差0.07MW而MAE4.12MW，四块残差约2.04、-0.10、-4.01、1.79；当前负荷输入贡献3613.17元，8个超额小时与4038.81元超额成本。前版用0.45同时缩小负荷中心和分散，改为小时比率中位中心修正0.40、中心化残差0.80，保留日前与情景权重，避免均值近零掩盖数量尾部。仅一天，中心运行时用前7日，货币贡献不视为可达收益。',
    edits=[('r = safe_ratio(ha[:,:,0],hf[:,:,0])', 'r = safe_ratio(ha[:,:,0],hf[:,:,0])\n    rm = np.median(r,axis=0)'),
           ('1.+.45*(r-1.)', '1.+.40*(rm[None]-1.)+.80*(r-rm[None])')])

record(BRANCH, WEEK, 6,
    '006日前MAE仅2.98元/MWh，当前负荷输入贡献1360.97元、日前174.27元，超额成本1541.87元而缺额48.78元；负荷MAE3.78MW而均值误差仅-0.41MW，优先保留更完整负荷分散，把中心化比率残差幅度0.85升至1.00，中心和价格项不变。单日没有识别持续均值偏差，7日运行样本的两侧误差都保留。',
    edits=[('+.85*(r-rm[None])', '+1.00*(r-rm[None])')])

record(BRANCH, WEEK, 7,
    '007当前负荷输入贡献27.94元、日前5098.21元，日前方向错6小时，四块残差-9.68、13.51、17.59、-11.94而全天均值仅2.37元/MWh；现有负荷层保持，把日前中心化残差幅度0.60提高至0.85，避免用更大统一偏移替代混合方向的不确定性。仅一天，归因是固定7日背景的输入敏感性。',
    edits=[('+.60*(d-dm[None])', '+.85*(d-dm[None])')])

record(BRANCH, WEEK, 8,
    '008固定策略当日负荷MAE4.14MW、7个超额小时与5个缺额小时，负荷贡献3111.81元、日前1647.52元且价差方向错5小时；从固定策略加入配对情景，负荷中心以分块为主并收缩至0.40、残差0.85，日前分块0.25与中心化残差0.55，原预测权重0.40。LT虽有2.25元均值高估但受控贡献为0，保持其输入。一天的块间异号不足以确定跨日方向，所有中心运行时用前7日。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.40*(.25*rm[None]+.75*rb[None]-1.)+.85*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None]+.55*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])
''')

record(BRANCH, WEEK, 9,
    '009负荷MAE4.79MW、均值预测低1.20MW，当前负荷贡献2291.42元、日前1966.36元，实际超额1473.87元但缺额成本为0；不把平均低估转为统一增量，将负荷中心化残差0.60升至0.80，让7日情景更充分体现双侧误差，保留原中心和日前层。仅一天不能判断持续负荷水平，反事实贡献并非可达收益。',
    edits=[('+.60*(r-rm[None])', '+.80*(r-rm[None])')])

record(BRANCH, WEEK, 10,
    '010固定策略当日11个超额小时、超额成本8333.01元，负荷贡献8192.85元且其超额项8374.12元，日前贡献5406.47元并错6个价差方向；负荷均值高估1.08MW、MAE4.70，日前均值1.52而MAE21.76，均值不能代表小时误差。建立负荷半收缩中心与完整中心化残差、日前分块0.20及残差0.75的配对情景，原预测留0.30权重，运行用前7日；仅一天不作收益或趋势推断。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.50*(.5*rm[None]+.5*rb[None]-1.)+1.00*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.20*db[None]+.75*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])
''')

record(BRANCH, WEEK, 21,
    '021前版只有负荷校准，当日当前日前输入贡献7293.93元、负荷837.76元，日前MAE23.28元/MWh且价差错6小时；日前块残差5.38、6.52、10.16、-10.88，均值低估2.79不能解释全部分散。在现有负荷情景逐日配对加入日前分块中位中心0.25与中心化残差0.80，沿用原情景权重。仅一天不足外推各块方向，运行用前7日，不把归因当作部署收益。',
    edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])', '''    d = ha[:,:,2]-hf[:,:,2]
    dm = np.median(d,axis=0)
    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
    x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None]+.80*(d-dm[None]),0.)
    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')])

record(BRANCH, WEEK, 22,
    '022当前负荷输入贡献4420.37元、日前1569.95元，当日仅2个超额小时却有4588.80元超额成本；负荷四块残差4.08、1.10、-2.93、6.05，而现有情景已保留完整中心化比率残差。把负荷中心的三小时池化改为六小时池化，降低稀疏中心估计的时段细分，保持0.75中心强度与完整分散。一天无法识别稳定小时模式，不将超额成本直接解释为全时段应减量。',
    edits=[('rb = np.repeat(np.median(r.reshape(len(hf),8,3),axis=(0,2)),3)', 'rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)')])

record(BRANCH, WEEK, 23,
    '023当日日前预测高估均值64.53元/MWh，四块实际减预测-27.58、-101.22、-31.32、-97.98；当前日前输入贡献6269.43元大于负荷1539.68元，日前MAE158.95。保留1.10倍中心化日前残差和两段报价，将平滑日前中心校准0.55升至0.65，由运行7日估计方向和幅度；只把当日四块同号作为温和增强中心的依据，不能推断未来持续高估。',
    edits=[('+.55*(.25*dm+.75*db)[None]+1.10*(d-dm[None])', '+.65*(.25*dm+.75*db)[None]+1.10*(d-dm[None])')])

record(BRANCH, WEEK, 24,
    '024当前日前输入贡献13129.78元、负荷5788.22元，日前MAE94.16元/MWh但低估均值仅7.35，价差方向错9小时，块残差39.94、-42.04、-30.52、62.02；将日前中心化残差0.80提高至1.00，保持现有温和中心、负荷和两段机制，以配对情景表述异号不确定性。LT的负贡献不证明过校准，单日不能推出未来方向。',
    edits=[('+.80*(d-dm[None])', '+1.00*(d-dm[None])')])

record(BRANCH, WEEK, 25,
    '025当日负荷全为低估，均值与MAE同为14.60MW、四块低估13.12至16.85；当前负荷输入贡献3042.14元、日前1589.99元，虽无申报缺额或超额但清算负偏差成本230.81元。将负荷平滑中心强度0.85升至0.95并把对应中性项0.15改0.05，保留分散及两段机制；不把清算不足混同申报不足。仅一天，7日运行中心不硬编码当日低估。',
    edits=[('.15+.85*(.25*rm+.75*rb)[None]', '.05+.95*(.25*rm+.75*rb)[None]')])

record(BRANCH, WEEK, 26,
    '026当日负荷MAE10.23MW而均值低估仅0.14MW，四块残差-2.17、4.38、1.85、-3.50；当前负荷输入贡献2032.49元大于日前764.70元，超额成本1933.66元。保持现有中心，将负荷中心化残差0.85升至1.00，增强双侧负荷情景而不追加统一偏移；LT小负贡献不作反向校准依据。只有一天，运行依旧使用前7日。',
    edits=[('+.85*(r-rm[None])', '+1.00*(r-rm[None])')])

record(BRANCH, WEEK, 27,
    '027负荷MAE5.42MW、均值高估仅0.15MW，四块残差-4.25、0.91、-3.27、6.03；当前负荷输入贡献2927.19元、日前948.46元，实际超额成本3129.25元。原版负荷中心保留，中心化比率残差0.75升至0.95，表示块内与块间双侧误差；日前MAE6.74且方向仅错2小时，本次不新增价格校准。单日不足支持固定小时偏移。',
    edits=[('+.75*(r-rm[None])', '+.95*(r-rm[None])')])

record(BRANCH, WEEK, 28,
    '028日前当日高估均值13.19元/MWh，四块实际减预测为-15.39、-8.65、-11.29、-17.43，当前日前输入贡献2935.29元而负荷360.37元；超额成本仅41.35元，优先把运行7日日前分块中心系数0.20升至0.35，保持0.80中心化残差与负荷层。一天四块同号不等同跨日持续高估，贡献不是可达收益。',
    edits=[('+.20*db[None]+.80*(d-dm[None])', '+.35*db[None]+.80*(d-dm[None])')])

record(BRANCH, WEEK, 29,
    '029当日负荷预测均值高1.62MW，四块实际减预测均不正，MAE4.83MW，当前负荷输入贡献1933.59元及超额成本2566.52元；价差方向当日全对，日前贡献-515.41元不证明价差校准过度。只将负荷中心强度0.60升至0.70并把中性项0.40改0.30，保留价差模型和负荷分散；方向仍由运行7日中心确定，不外推单日高估。',
    edits=[('.40+.60*(.5*rm+.5*rb)[None]', '.30+.70*(.5*rm+.5*rb)[None]')])

record(BRANCH, WEEK, 30,
    '030固定策略当日3个超额小时产生3728.46元超额成本，负荷输入贡献4473.71元；日前贡献2967.18元、MAE25.30元/MWh与5个方向错误。建立温和负荷平滑中心0.50、残差0.85和日前分块中心0.25、残差0.80的配对情景，原预测保留0.35权重；负荷虽均值低估2.30MW也不统一上调申报。仅一天证据，运行校准用前7日，不声称收益提升。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.50*(.35*rm[None]+.65*rb[None]-1.)+.85*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None]+.80*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])
''')

record(BRANCH, WEEK, 31,
    '031当日日前均值误差0.02元/MWh而MAE19.09，四块残差7.55、-0.15、-7.35、-0.13，价差错3小时；当前日前贡献684.43元、负荷614.12元，负荷层已保留完整残差。本次将日前中心化残差0.70升至0.85而不增强中心平移，保留其与负荷同日配对及原预测权重。仅一天，均值抵消不能证明未来无偏，反事实仅提供敏感性。',
    edits=[('+.70*(d-dm[None])', '+.85*(d-dm[None])')])

record(BRANCH, WEEK, 32,
    '032当日日前低估均值56.59元/MWh、四块均正33.32至88.91，方向错12小时，当前日前输入贡献26959.56元而负荷232.18元；将运行7日日前分块中位中心系数0.25提高至0.45，保留0.85中心化残差和现有负荷层。单日MAE103.93也表明较大分散，故不以固定56.59元平移替代样本、不声称跨日持续。',
    edits=[('+.25*db[None]+.85*(d-dm[None])', '+.45*db[None]+.85*(d-dm[None])')])

record(BRANCH, WEEK, 33,
    '033固定策略当日11个超额小时及4223.59元超额成本，负荷贡献4775.33元明显大于日前1135.43元；负荷MAE4.86MW、均值高估1.63，但第三块实际反高3.55MW。优先加入负荷情景：小时/六小时中心0.35/0.65混合后收缩至0.55，中心化残差0.90，原预测0.35权重；保持价格预测，不将一天总体高估转为硬性减仓。运行中心用前7日。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.55*(.35*rm[None]+.65*rb[None]-1.)+.90*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])
''')

record(BRANCH, WEEK, 34,
    '034当前负荷输入贡献1253.12元、日前537.62元，负荷MAE4.40MW而均值误差0.14，四块残差正负混合，4个超额小时有1590.92元成本。保持0.75总负荷中心强度及0.80分散，将中心的小时/六小时系数0.45/0.30改0.25/0.50，减少单小时中心细分；价格和两段机制保留。单日不足识别稳定小时误差，池化是保守结构修改而非已验证改进。',
    edits=[('.25+.45*rm[None]+.30*rb[None]', '.25+.25*rm[None]+.50*rb[None]')])

record(BRANCH, WEEK, 35,
    '035日前MAE23.86元/MWh、均值高估3.81，四块实际减预测5.64、-22.16、-7.53、8.83，价差错7小时；当前日前输入贡献2911.84元大于负荷1786.60元。将日前中心化残差0.75升至0.95，保持分块中心0.30与负荷层，表达混合方向而不施加全天偏移。只有一天，不据输入反事实推断未来可获得同额收益。',
    edits=[('+.75*(d-dm[None])', '+.95*(d-dm[None])')])

record(BRANCH, WEEK, 36,
    '036日前MAE仅3.32元/MWh、均值高估0.57，四块残差0.87、-1.14、-2.66、0.65且仅1个价差方向错误；当前日前输入贡献948.20元、负荷25.39元，仍提示价格边界敏感。将日前平滑中心修正0.30收缩至0.20，保留完整中心化残差及两段报价，不删除不确定性。依据为单日小幅混合偏差，不将归因解释成过校准结论，运行中心仍取前7日。',
    edits=[('+.30*(.30*price_center[:,1]+.70*db)[None]', '+.20*(.30*price_center[:,1]+.70*db)[None]')])

record(BRANCH, WEEK, 37,
    '037当日日前高估均值60.71元/MWh，前三块实际减预测-137.54、-102.29、-60.46而末块57.44，当前日前贡献1889.02元大于负荷1053.82元；保留分块为主的中心形态与0.85分散，将日前中心强度0.40升至0.50，让7日中心可区分不同块。单日异号不支持全天统一下调价格，更不证明跨日持续偏差。',
    edits=[('+.40*(.20*dm+.80*db)[None]', '+.50*(.20*dm+.80*db)[None]')])

record(BRANCH, WEEK, 38,
    '038当前负荷输入贡献913.25元、日前56.67元，负荷MAE3.91MW、均值低估0.74且六小时块异号，实际只有1个超额小时和232.20元超额成本；对现有对数负荷模型只做中心平滑，把小时/分块中位权重0.40/0.60改0.20/0.80，保持0.50收缩强度和0.95残差。避免由一天细小时模式作强调整，价格和两段机制保持。',
    edits=[('.50*(.40*med+.60*block)[None]', '.50*(.20*med+.80*block)[None]')])

record(BRANCH, WEEK, 39,
    '039负荷MAE1.13MW而日前MAE26.96元/MWh，日前均值高估仅2.19且块残差2.57、-2.11、10.12、-19.31，价差错4小时；当前日前输入贡献1208.05元、负荷615.00元。保留联合价差中心校准，将价差中心化残差幅度0.80升至0.95，继续通过实际LT-DA共同误差构造场景。只有一天，不对负荷小误差建立额外硬偏移，归因不是可达oracle。',
    edits=[('+.80*(se-sm[None])', '+.95*(se-sm[None])')])

record(BRANCH, WEEK, 40,
    '040当前负荷输入贡献2235.06元、日前67.86元；负荷MAE7.34MW而均值高估1.78，块残差-5.05、-0.81、3.94、-5.18，3个超额小时成本1899.41元。将负荷中心化残差0.95小幅扩至1.05，保留原平滑中心与价格两段层，表示负荷双侧尾部而不统一减量。仅一天且日前MAE3.49，优先局部改负荷，不推断跨日方向。',
    edits=[('+.95*(r-rm[None])', '+1.05*(r-rm[None])')])

record(BRANCH, WEEK, 41,
    '041当日超额成本3860.68元集中在3小时，当前负荷输入贡献3590.86元、日前2060.52元；负荷MAE3.92MW大于均值低估1.30，第三块实际减预测-1.55而其他块为正。将负荷中心化残差0.85升至1.00，保持现有平滑中心、完整日前分散和两段机制。只有一天，不由平均低估推断所有小时要增仓，运行仍取前7日配对样本。',
    edits=[('+.85*(r-rm[None])', '+1.00*(r-rm[None])')])

record(BRANCH, WEEK, 42,
    '042当前日前输入贡献2781.04元、负荷1776.02元，价差方向错6小时；日前MAE20.10元/MWh，第二块实际减预测15.46而末块-32.21，均值高估5.37不足概括分散。保持现有中心与负荷层，把日前中心化残差0.75提高至0.90，保留两段及原预测权重。一日各块异号不足作持久偏差判断，不把负LT贡献直接解释成过校准。',
    edits=[('+.75*(d-dm[None])', '+.90*(d-dm[None])')])

record(BRANCH, WEEK, 43,
    '043当前LT输入贡献587.98元、负荷540.65元、日前123.60元，前版未校准LT；当日LT预测低估均值2.47元/MWh，四块实际减预测0.65、2.62、3.04、3.56均正，MAE2.95。保留现有负荷与日前层，新增运行7日LT分块中位中心0.45及中心化残差0.35，和同日情景配对；报价仍只用0与2000两段端点。仅一天不足证明LT长期低估，输入归因不当作可实现收益。',
    edits=[('    x = np.repeat(current[None],len(hf),axis=0)', '''    x = np.repeat(current[None],len(hf),axis=0)
    le = ha[:,:,1]-hf[:,:,1]
    lm = np.median(le,axis=0)
    lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)
    x[:,:,1] = np.maximum(current[None,:,1]+.45*lb[None]+.35*(le-lm[None]),0.)''')])

record(BRANCH, WEEK, 44,
    '044固定策略当日17个超额小时及36075.71元超额成本，负荷贡献33597.15元明显高于日前4047.27元；负荷全为高估，均值和MAE同为14.03MW，四块实际减预测-12.69至-16.50。建立负荷情景，分块为主的中心修正0.90、中心化残差0.65，原预测保留0.20权重，优先表述共同偏移并保留两侧波动。数值中心运行用前7日，不把14.03MW固定扣除，也不以一天宣称跨日稳定。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.90*(.25*rm[None]+.75*rb[None]-1.)+.65*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.20,np.full(len(hf),.80/len(hf))])
''')

record(BRANCH, WEEK, 45,
    '045日前当日均值误差约-0.01元/MWh而MAE23.82，块残差0.18、-19.61、11.28、8.21且价差错5小时；当前日前输入贡献4973.23元、负荷1743.43元。保留校准中心、残差幅度与两段机制，只将配对历史情景总权重0.60升至0.70、原预测点0.40降至0.30，使混合误差形态有更多权重而不增加统一偏移。仅一天不能检验分布持续性，历史样本仍是运行前7日。',
    edits=[('np.r_[.40,np.full(len(hf),.60/len(hf))]', 'np.r_[.30,np.full(len(hf),.70/len(hf))]')])

record(BRANCH, WEEK, 46,
    '046当日日前高估均值64.54元/MWh，四块实际减预测均负，范围-31.90至-119.62，MAE135.42；当前日前输入贡献6200.59元、负荷347.75元。把日前平滑中心系数0.35升至0.50，保留0.95中心化残差与负荷层，方向由7日分块中位估计；LT贡献-491.40元不当作过校准结论，保留其原模型。仅一天不保证后续仍高估。',
    edits=[('+.35*(.25*price_med[:,1]+.75*db)[None]', '+.50*(.25*price_med[:,1]+.75*db)[None]')])

record(BRANCH, WEEK, 47,
    '047负荷MAE25.24MW且受控参考负荷贡献53562.41元，但当前固定校准背景负荷输入贡献仅335.06元，日前1299.55元；不把参考归因当作当前策略需重做负荷的证据。日前四块实际减预测8.78、8.23、12.01、9.82均正，均值低估9.71，将日前分块中心系数0.35升至0.50，保留前版负荷混合模型与残差。仅一天支持小幅中心调整，不作多日推断或可达收益推断。',
    edits=[('+.35*db[None]+.65*(d-dm[None])', '+.50*db[None]+.65*(d-dm[None])')])

record(BRANCH, WEEK, 48,
    '048固定策略当日11个超额小时、超额成本5532.08元，负荷输入贡献5210.77元而日前723.97元；负荷均值低估仅0.04MW但MAE3.53，四块残差0.90、0.26、-2.19、1.18。加入负荷情景，中心向六小时池化并只修正0.30，中心化残差0.95、原预测权重0.35，保留价格。LT均值低1.95但贡献76.21元，本次优先负荷；仅一天，中心用运行前7日而非当日硬偏移。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.30*(.3*rm[None]+.7*rb[None]-1.)+.95*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])
''')

record(BRANCH, WEEK, 49,
    '049日前均值高估仅0.33元/MWh、MAE15.14，四块实际减预测9.79、3.65、-7.63、-7.11，方向错5小时；当前日前输入贡献1533.36元与负荷1804.07元均非零。前版额外低/高日前压力情景权重为0.20/0.10，单日混合方向不支持继续加重低侧，因此改为0.15/0.15，保留配对历史0.70权重及全部情景位置和负荷层。此为中性收缩判断，不声称已验证原侧重错误或多日对称。',
    edits=[('np.r_[np.full(len(hf),.70/len(hf)),.20,.10]', 'np.r_[np.full(len(hf),.70/len(hf)),.15,.15]')])

record(BRANCH, WEEK, 50,
    '050当前日前输入贡献3651.52元大于负荷809.98元，日前MAE20.64元/MWh而均值低估仅2.64，价差错6小时；原日前中心已有0.70强度，故只把中心化残差幅度0.80升至1.00，保留中心与负荷三小时池化及两段报价，让配对情景更充分表达价格分散。单日证据不支持追加全天固定偏移，所有残差来自运行前7日。',
    edits=[('+.8*(e-np.median(e,axis=0)[None])', '+1.00*(e-np.median(e,axis=0)[None])')])
