"""Kov: week 27, explicitly authored without-attribution case proposals."""
from record_fourteen_day_proposals import record

BRANCH = 'without_attribution'
WEEK = 27

record(BRANCH, WEEK, 1,
    '日前实际减预测六日中五日为负，均值−22.71，负荷误差日均正负交替；保持原联合扰动，只增加0.25倍收缩的日前日均中位数修正，避免将167.06的小时标准差误判为稳定偏差。',
    edits=[('np.array([0.60,0.,0.])', 'np.array([0.60,0.,0.25])')])
record(BRANCH, WEEK, 2,
    '负荷六日均低估8.10至23.96，日前六日均低估16.94至38.25；把负荷与日前中心系数从0.85/0.45调到1.00/0.70，保留历史长度收缩和扰动，六日不足以证明偏差永久持续。',
    edits=[('np.array([0.85,0.,0.45])', 'np.array([1.00,0.,0.70])')])
record(BRANCH, WEEK, 3,
    '负荷六日均高估，长期价格实际减预测稳定为−1.10至−1.44，日前日均正负交替；保留原负荷中心和联合情景，新增0.90倍收缩长期价格中心修正，不对不稳定日前均值加趋势。',
    edits=[('np.array([1.25,0.,0.])', 'np.array([1.25,0.90,0.])')])
record(BRANCH, WEEK, 4,
    '长期价格六日均低估1.50至1.89，负荷误差较小且日均变号，日前误差标准差27.77；从固定策略改为仅修正长期价格中心的联合情景，中心权重0.85，其余给去中心残差，少量样本仍作长度收缩。',
    body='''r = ha-hf
base = current+np.median(r.mean(axis=1),axis=0)*np.array([0.,0.90,0.])*(len(hf)/(len(hf)+2.))
noise = (r-r.mean(axis=0))*np.array([0.7,0.5,0.7])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.85,np.full(len(hf),0.15/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH, WEEK, 5,
    '负荷误差日均接近零，长期价格持续低估，日前六日均高估0.28至11.33；保持负荷不偏移和原情景，将日前修正系数0.65增至0.85，保留三日伪样本收缩以应对幅度不稳。',
    edits=[('np.array([0.,0.80,0.65])', 'np.array([0.,0.80,0.85])')])
record(BRANCH, WEEK, 6,
    '负荷实际预测比接近1，长期价格持续低估约1.19；日前日均在−50.51与24.41间变动，小时标准差157.24；保留原中心，将日前去中心残差幅度0.8增至1.0，不把混合符号误差外推为统一漂移。',
    edits=[('np.array([0.7,0.6,0.8])', 'np.array([0.7,0.6,1.0])')])
record(BRANCH, WEEK, 7,
    '负荷六日日均高估11.84至13.10，日前六日五日高估且均值27.46；保留负荷均值校准与分散情景，把日前中位数系数0.15增至0.35，因日前波动大仍仅作部分修正。',
    edits=[('0.15*np.median(r[:,:,2].mean(axis=1))', '0.35*np.median(r[:,:,2].mean(axis=1))')])
record(BRANCH, WEEK, 8,
    '负荷六日均高估12.24至14.60，日前六日均低估28.14至32.71，方向和幅度重复；将中心历史收缩分母的伪样本1.0减为0.5，保留原残差分散与中心权重，六日证据仍不支持无收缩。',
    edits=[('(len(hf)/(len(hf)+1.))', '(len(hf)/(len(hf)+0.5))')])
record(BRANCH, WEEK, 9,
    '长期价格六日均低估2.19至2.76而原中心未校准；负荷日均偏差−0.33且变号，日前日均亦变号；把中心系数由负荷0.75改为0.25并新增长期价格1.10，保留长度收缩和联合残差。',
    edits=[('np.array([0.75,0.,0.])', 'np.array([0.25,1.10,0.])')])
record(BRANCH, WEEK, 10,
    '负荷和长期价格六日均高估，但日前日均从−56.06至12.90且小时标准差169.46；保留可重复的两项校准，将日前中心系数0.25归零，继续以原联合残差表达日前不确定性。',
    edits=[('np.array([0.85,1.15,0.25])', 'np.array([0.85,1.15,0.])')])

record(BRANCH, WEEK, 11,
    '日前六日均低估26.97至39.51，长期价格持续高估而负荷日均变号；日前中心系数0.85增至1.00，维持原长期校准和负荷分散，保留三日伪样本收缩而不假定偏差无限持续。',
    edits=[('np.array([0.,0.8,0.85])', 'np.array([0.,0.8,1.00])')])
record(BRANCH, WEEK, 12,
    '负荷六日均低估12.04至16.08，日前均低估23.27至29.05且小时标准差仅6.24；保持负荷中位数与时块小修正，将日前中心系数1.00增至1.10，在原历史收缩下更充分表示重复偏差。',
    edits=[('np.array([0.75,0.,1.0])', 'np.array([0.75,0.,1.10])')])
record(BRANCH, WEEK, 13,
    '长期价格六日均高估0.98至1.56，负荷近乎无偏；日前虽五日日均高估但有64.52反向日且标准差180.18；将日前中位数修正0.65降至0.45，保留完整日前残差表示不稳定幅度。',
    edits=[('base[:,2] += 0.65*', 'base[:,2] += 0.45*')])
record(BRANCH, WEEK, 14,
    '负荷和长期价格六日均高估，日前六日日均实际减预测1.80至31.20且四时块均正；增加0.40倍收缩日前中心修正，保留原另外两项与分散情景，日前小时标准差109.30限制全额校准。',
    edits=[('np.array([0.9,0.9,0.])', 'np.array([0.9,0.9,0.40])')])
record(BRANCH, WEEK, 15,
    '长期价格六日均高估0.99至1.87；负荷总体实际减预测仅0.17，最后一天转为−1.29，日前总体无偏；将负荷中心系数0.60降至0.15，保留长期校准及原联合扰动，减少小样本均值牵动。',
    edits=[('np.array([0.60,1.10,0.])', 'np.array([0.15,1.10,0.])')])
record(BRANCH, WEEK, 16,
    '负荷日均低估14.84至15.65，日前六日均高估但由6.02至86.69不等；保留稳定负荷校准，将原零日前偏移改为0.30倍日均中位数且四日伪样本收缩，降低极端日对中心的影响。',
    edits=[('shift[2] = 0.', 'shift[2] = 0.30*np.median(r[:,:,2].mean(axis=1))*(len(hf)/(len(hf)+4.))')])
record(BRANCH, WEEK, 17,
    '长期价格持续低估约3.00、日前六日均高估；负荷五日日均高估，均值4.95但小时标准差24.96；保留原价格校准与联合分散，新增0.35倍收缩负荷中心修正，只部分表达负荷方向证据。',
    edits=[('np.array([0.,1.0,0.65])', 'np.array([0.35,1.0,0.65])')])
record(BRANCH, WEEK, 18,
    '负荷与长期价格六日均低估，日前五日日均高估但有18.35反向日，小时标准差160.94；保留原各项中心收缩，将日前去中心扰动0.85扩大至1.00，以保留混合误差而不增加趋势强度。',
    edits=[('np.array([0.6,0.5,0.85])', 'np.array([0.6,0.5,1.00])')])
record(BRANCH, WEEK, 19,
    '负荷小时标准差49.47而总体无偏，日均误差显著变号且实际预测比不稳；长期价格六日均低估2.42至2.70，日前近无偏；从固定策略引入加性联合残差并仅校准长期价格，中心权重0.60，避免以高比值推出负荷比例漂移。',
    body='''r = ha-hf
base = current+np.median(r.mean(axis=1),axis=0)*np.array([0.,1.0,0.])*(len(hf)/(len(hf)+2.))
noise = (r-r.mean(axis=0))*np.array([1.0,0.6,0.6])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.60,np.full(len(hf),0.40/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH, WEEK, 20,
    '负荷日均变号且总体偏差仅−0.26、小时标准差22.08；长期价格六日均低估，日前日均变号；保留原长期中心，将统一0.90残差幅度改为负荷1.00/长期0.60/日前0.70，保留主要负荷分散并缩小低置信价格形状。',
    edits=[('base[None]+0.9*(r-r.mean(axis=0))', 'base[None]+np.array([1.00,0.60,0.70])*(r-r.mean(axis=0))')])

record(BRANCH, WEEK, 21,
    '负荷六日日均低估0.74至10.82，长期价格持续低估，日前均值受较大扰动影响；把负荷中心系数0.60增至0.85，保留原价格收缩和联合残差，小时负荷标准差29.70仍需分散情景。',
    edits=[('np.array([0.60,1.20,0.45])', 'np.array([0.85,1.20,0.45])')])
record(BRANCH, WEEK, 22,
    '日前六日日均高估34.42至37.93，原日前强校准有重复证据；负荷日均变号且整体仅低估1.34，四时块差异明显；保持日前修正，将负荷中心系数0.65降至0.25，避免将分散误差误作统一偏移。',
    edits=[('np.array([0.65,0.,1.0])', 'np.array([0.25,0.,1.0])')])
record(BRANCH, WEEK, 23,
    '负荷六日均高估3.04至3.90、长期价格均高估1.01至1.56，日前均低估13.45至33.09；从固定策略加入三项日均中位数部分校准，日前系数0.65较低并保留联合残差，六日样本保留两日伪样本收缩。',
    body='''r = ha-hf
base = current+np.median(r.mean(axis=1),axis=0)*np.array([1.0,0.9,0.65])*(len(hf)/(len(hf)+2.))
noise = (r-r.mean(axis=0))*np.array([0.6,0.5,0.7])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.80,np.full(len(hf),0.20/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH, WEEK, 24,
    '负荷和长期价格六日日均均低估，日前前四日实际减预测约−30至−40、后两日转为12.09和2.02；将日前中心系数0.70降至0.40，保留稳定两项及残差，符号变化仅说明统一日前偏移可信度有限。',
    edits=[('np.array([0.9,0.85,0.7])', 'np.array([0.9,0.85,0.40])')])
record(BRANCH, WEEK, 25,
    '负荷六日均低估、长期价格均高估，日前六日日均低估3.68至26.51且四时块均正；把日前系数0.50增至0.75，保留三日伪样本收缩和原情景以体现幅度变化。',
    edits=[('np.array([0.9,0.85,0.5])', 'np.array([0.9,0.85,0.75])')])
record(BRANCH, WEEK, 26,
    '负荷六日日均高估0.63至1.50，长期与日前六日均低估，日前日均2.50至5.79；保持三项中心系数，将收缩伪样本2.0减至1.5，使重复的小幅偏差适度进入中心，仍保留原残差情景。',
    edits=[('(len(hf)/(len(hf)+2.))', '(len(hf)/(len(hf)+1.5))')])
record(BRANCH, WEEK, 27,
    '负荷六日日均均高估但幅度0.22至20.53，长期价格均低估1.71至3.11，日前总体偏差小；将原全样本均值中心改为日均中位数中心，保留系数与收缩、联合扰动，降低极端日对统一负荷修正的影响。',
    edits=[('shift = r.mean(axis=(0,1))*', 'shift = np.median(r.mean(axis=1),axis=0)*')])
record(BRANCH, WEEK, 28,
    '负荷和长期价格六日均低估，日前六日均高估19.73至40.94且四时块均负；把日前中心系数0.85增至1.00，保留两日伪样本收缩与完整日前残差，幅度差异仍通过情景表达。',
    edits=[('np.array([1.,1.,0.85])', 'np.array([1.,1.,1.00])')])
record(BRANCH, WEEK, 29,
    '负荷小时标准差39.90、日均实际减预测−3.61至7.80，长期价格六日均低估1.02至1.79，日前均值很小；从固定策略加入加性联合残差并只修正长期中心，中心权重0.65，暂不把偏高负荷比外推为稳定乘数。',
    body='''r = ha-hf
base = current+np.median(r.mean(axis=1),axis=0)*np.array([0.,0.90,0.])*(len(hf)/(len(hf)+2.))
noise = (r-r.mean(axis=0))*np.array([0.85,0.5,0.5])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.65,np.full(len(hf),0.35/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH, WEEK, 30,
    '负荷六日日均低估1.19至4.65、长期价格均低估0.95至1.58；日前前五日低估而末日实际减预测−48.31，不支持统一价格漂移；从固定策略加入负荷和长期中位数收缩校准及联合残差，日前中心不偏移。',
    body='''r = ha-hf
base = current+np.median(r.mean(axis=1),axis=0)*np.array([0.85,0.90,0.])*(len(hf)/(len(hf)+2.))
noise = (r-r.mean(axis=0))*np.array([0.6,0.5,0.75])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.75,np.full(len(hf),0.25/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH, WEEK, 31,
    '负荷六日低估8.57至12.68，长期价格六日高估0.78至2.15，日前日均及四时块有正有负；保持负荷校准，将长期价格中心系数0.70增至0.90，仍留一日伪样本收缩和价格残差。',
    edits=[('np.array([0.95,0.70,0.])', 'np.array([0.95,0.90,0.])')])
record(BRANCH, WEEK, 32,
    '长期价格六日均高估，日前六日日均高估10.54至12.39；负荷整体偏差0.17且日均变号；保留原两项价格校准，把负荷中心系数0.55降至0.15，负荷不确定性继续用原残差表示。',
    edits=[('np.array([0.55,0.,0.])', 'np.array([0.15,0.,0.])')])
record(BRANCH, WEEK, 33,
    '负荷持续小幅高估、日前六日均低估8.60至11.20，原策略已有修正；长期价格六日均低估1.13至1.54但原中心为零；新增0.90倍长期日均中位数及两日伪样本收缩，保留原另两项及残差。',
    edits=[('base = current+shift', 'shift[1] = 0.90*np.median(r[:,:,1].mean(axis=1))*(len(hf)/(len(hf)+2.))\n    base = current+shift')])
record(BRANCH, WEEK, 34,
    '负荷六日日均高估13.33至14.33，长期价格总体近无偏，日前五日低估但幅度0.16至20.55且有反向日；从固定策略改为负荷0.95与日前0.20的中位数收缩中心，联合残差保留幅度不确定性，中心权重0.85。',
    body='''r = ha-hf
base = current+np.median(r.mean(axis=1),axis=0)*np.array([0.95,0.,0.20])*(len(hf)/(len(hf)+1.))
noise = (r-r.mean(axis=0))*np.array([0.6,0.5,0.6])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.85,np.full(len(hf),0.15/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH, WEEK, 35,
    '日前六日日均高估37.44至39.79，原中心修正有一致证据；负荷总体偏差小但标准差25.34、日均变号；把统一0.85扰动改为负荷1.00/长期0.50/日前0.65，完整保留主要负荷分散，价格中心仍按原方法校准。',
    edits=[('base[None]+0.85*(r-r.mean(axis=0))', 'base[None]+np.array([1.00,0.50,0.65])*(r-r.mean(axis=0))')])
record(BRANCH, WEEK, 36,
    '长期价格六日日均均高估0.25至1.98，负荷及日前总体偏差小且日均变号；从固定策略加入仅长期价格的中位数收缩校准，中心权重0.90、少量联合残差，六日证据不支持额外负荷或日前漂移。',
    body='''r = ha-hf
base = current+np.median(r.mean(axis=1),axis=0)*np.array([0.,0.90,0.])*(len(hf)/(len(hf)+2.))
noise = (r-r.mean(axis=0))*np.array([0.6,0.6,0.6])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.90,np.full(len(hf),0.10/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH, WEEK, 37,
    '长期价格持续低估、日前六日日均高估24.45至35.02；负荷总体仅高估0.42而小时标准差24.91；把负荷中心系数0.90降至0.25、负荷残差幅度0.40增至0.75，保留价格校准以区分接近零的均值和较大的分散。',
    edits=[('np.array([0.90,1.,1.])', 'np.array([0.25,1.,1.])'), ('np.array([0.40,0.40,0.65])', 'np.array([0.75,0.40,0.65])')])
record(BRANCH, WEEK, 38,
    '负荷六日日均低估14.50至15.46且标准差1.75，长期价格六日均高估约1.11；日前日均显著变号；把原中心收缩伪样本3.0减为2.0，加强重复的负荷与长期修正，日前保持零偏移与完整残差。',
    edits=[('shrink = len(hf)/(len(hf)+3.)', 'shrink = len(hf)/(len(hf)+2.)')])
record(BRANCH, WEEK, 39,
    '长期价格六日均低估，日前六日日均高估10.84至37.69且四时块均负；把日前中心系数0.65增至0.90，保留四日伪样本收缩与完整联合扰动，负荷近期负误差不作趋势外推。',
    edits=[('np.array([0.40,1.40,0.65])', 'np.array([0.40,1.40,0.90])')])
record(BRANCH, WEEK, 40,
    '负荷与长期价格六日均高估，日前六日日均高估28.95至90.65且四时块均负；将日前中心系数0.65增至0.80，仍用日均中位数和历史收缩，保持完整日前残差以表达145.34的小时标准差。',
    edits=[('np.array([0.90,1.00,0.65])', 'np.array([0.90,1.00,0.80])')])

record(BRANCH, WEEK, 41,
    '长期价格六日均低估、日前六日均高估；负荷前四日低估后两日实际减预测−0.10/−0.58，总体低估0.98；只把负荷中心伪样本0.5增为3.0，保持价格修正和联合残差，弱化不稳定的小幅负荷偏移。',
    edits=[('base[:,0] += np.median(r[:,:,0].mean(axis=1))*(len(hf)/(len(hf)+0.5))', 'base[:,0] += np.median(r[:,:,0].mean(axis=1))*(len(hf)/(len(hf)+3.0))')])
record(BRANCH, WEEK, 42,
    '负荷六日日均低估3.13至3.83，长期价格低估1.91至2.40，日前高估25.13至27.81，三项方向均重复；将中心伪样本0.75减为0.50，保持原残差与权重，仍保留少量历史长度收缩。',
    edits=[('(len(hf)/(len(hf)+0.75))', '(len(hf)/(len(hf)+0.50))')])
record(BRANCH, WEEK, 43,
    '日前日均误差由−84.01至32.60、小时标准差159.52，四时块均值亦有反向；把日前时块形状系数0.15降至0.05，保留原中位数部分修正和联合残差，六日聚合时块不足以确认固定小时形状。',
    edits=[('base[:,2] += 0.15*', 'base[:,2] += 0.05*')])
record(BRANCH, WEEK, 44,
    '负荷总体实际减预测仅0.67而小时标准差23.51、日均变号；长期价格与日前六日均低估，日前日均3.15至4.87；从固定策略改为仅两项价格中位数收缩校准加联合残差，负荷保持零偏移以表达分散而非统一漂移。',
    body='''r = ha-hf
base = current+np.median(r.mean(axis=1),axis=0)*np.array([0.,1.0,0.8])*(len(hf)/(len(hf)+2.))
noise = (r-r.mean(axis=0))*np.array([0.85,0.5,0.6])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.70,np.full(len(hf),0.30/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH, WEEK, 45,
    '负荷五日日均低估、总体低估0.89；长期价格五日高估但一日反向，日前正负各三日且有−70.97极端日；将中心系数改为负荷0.50/长期1.10/日前0，保持四日伪样本收缩和原分散，降低不稳定价格方向的中心作用。',
    edits=[('np.array([0.,1.45,0.55])', 'np.array([0.50,1.10,0.])')])
record(BRANCH, WEEK, 46,
    '日前六日日均高估18.39至38.53，原中心已较充分修正；负荷日均变号，长期价格大部分日接近无偏；保留原中心，将日前去中心扰动0.80增至1.00，以表达37.62的小时标准差而不增加整体日前偏移。',
    edits=[('np.array([1.0,0.5,0.8])', 'np.array([1.0,0.5,1.00])')])
record(BRANCH, WEEK, 47,
    '负荷六日日均低估7.32至18.84，长期价格低估2.55至3.82；日前日均大幅变号且标准差219.81；保持负荷校准和完整日前残差，只将长期中心系数1.25增至1.40，仍由三日伪样本收缩。',
    edits=[('np.array([0.,1.25,0.])', 'np.array([0.,1.40,0.])')])
record(BRANCH, WEEK, 48,
    '负荷日均变号且总体偏差仅0.15，长期价格六日均高估，日前六日均高估7.14至69.96；把负荷中心0.85降至0.15、日前中心0.60增至0.80，保留历史收缩和扰动，不把日前幅度变化外推为趋势。',
    edits=[('np.array([0.85,1.00,0.60])', 'np.array([0.15,1.00,0.80])')])
record(BRANCH, WEEK, 49,
    '负荷六日日均高估11.90至13.11、长期价格均高估1.97至2.29，日前均高估2.33至3.78且四时块均负；保持负荷和长期校准，把日前中心系数0.90增至1.00，仍保留原伪样本与联合残差。',
    edits=[('np.array([0.,1.0,0.90])', 'np.array([0.,1.0,1.00])')])
record(BRANCH, WEEK, 50,
    '负荷日均接近零、日前日均正负交替；长期价格六日日均低估2.06至2.42、小时标准差0.56；把长期中心系数0.90增至1.00，其余保持原零偏移和残差，六日样本仍用两日伪样本收缩。',
    edits=[('np.array([0.,0.90,0.])', 'np.array([0.,1.00,0.])')])
