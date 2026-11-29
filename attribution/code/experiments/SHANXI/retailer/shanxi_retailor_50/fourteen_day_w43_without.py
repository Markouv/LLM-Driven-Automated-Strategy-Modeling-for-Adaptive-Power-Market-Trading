"""Kov: explicit case-level week 43 proposals; no policy selection or backtest."""
from record_fourteen_day_proposals import record

BRANCH = 'without_attribution'
WEEK = 43

record(BRANCH,WEEK,1,
    '六天负荷实际/预测为0.9413—0.9454且比值标准差0.0065，持续小于1；日前实际减预测均为负但波动较大，现有价格修正保留；仅将负荷比例估计的收缩分母0.75改为0.25，提高已重复出现的负荷偏差修正，六天不足以判断其长期稳定性。',
    edits=[('base[:,0] = current[:,0]*(1.+(ratio-1.)*len(hf)/(len(hf)+0.75))','base[:,0] = current[:,0]*(1.+(ratio-1.)*len(hf)/(len(hf)+0.25))')])
record(BRANCH,WEEK,2,
    '负荷日均残差正负交替且小时标准差31.35，实际负荷比值标准差0.2141；六天不足成本88918元、超额20520元同时出现，不能归因于单一均值偏差；保留小幅位置修正，将联合残差总权重0.20提高至0.35、中心降至0.65，以表达已观察负荷离散，样本仅六天仍有不确定性。',
    edits=[('weights = np.r_[0.80,np.full(len(hf),0.20/len(hf))]','weights = np.r_[0.65,np.full(len(hf),0.35/len(hf))]')])
record(BRANCH,WEEK,3,
    '日前实际减预测六日均为−32.71至−46.98，负荷日均残差也连续为负但仅−0.26至−1.26；将日前中心修正系数0.85增至1.00、负荷系数0.4增至0.6，保留短样本收缩与联合残差，避免把六日一致性当作永久偏差。',
    edits=[('np.array([0.4,0.8,0.85])','np.array([0.6,0.8,1.00])')])
record(BRANCH,WEEK,4,
    '前版为固定策略；负荷五天日均残差为负、LT六天均为正1.21—2.69，日前均值跨零且小时标准差24.95；新增负荷及LT稳健日均中位修正，日前中心只给0.15系数，短历史收缩并保留低权重同日联合残差，不能把孤立日前上涨解释成趋势。',
    body='''r = ha-hf
center = np.median(r.mean(axis=1),axis=0)
base = current+center*np.array([0.65,0.8,0.15])*len(hf)/(len(hf)+2.)
noise = (r-r.mean(axis=0))*np.array([0.8,0.6,0.65])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.75,np.full(len(hf),0.25/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH,WEEK,5,
    '日前日均残差−69.94至31.71、小时标准差144.72，负荷小时标准差25.57且方向不稳定；现有均值修正已明显收缩，保留该中心，将日前联合残差幅度0.6增至0.85以容纳观察到的高波动，不依据六日亏损断定任何反事实改进。',
    edits=[('np.array([0.8,0.5,0.6])','np.array([0.8,0.5,0.85])')])
record(BRANCH,WEEK,6,
    '六天负荷比值0.9376—0.9417，日均残差−10.75至−12.23，而现有负荷中心修正为零；增加跨日中位负荷比值校准并以历史长度/(历史长度+0.75)收缩，保留不稳定日前误差原处理，未假定未来负荷偏差继续。',
    edits=[('    noise = (r-r.mean(axis=0))*np.array([0.7,0.6,1.0])','    ratio = np.median(safe_ratio(ha[:,:,0],hf[:,:,0]).mean(axis=1))\n    base[:,0] = current[:,0]*(1.+(ratio-1.)*len(hf)/(len(hf)+0.75))\n    noise = (r-r.mean(axis=0))*np.array([0.7,0.6,1.0])')])
record(BRANCH,WEEK,7,
    '负荷实际/预测连续为1.0682—1.0726，晚段加性残差13.88高于白天10.98；将原加性负荷中心覆盖为收缩的跨日中位比值，随当天预测负荷调整，价格及残差不改；六天支持比例修正但不能证明长期比例不变。',
    edits=[('    noise = (r-r.mean(axis=0))*np.array([0.8,0.6,0.6])','    ratio = np.median(safe_ratio(ha[:,:,0],hf[:,:,0]).mean(axis=1))\n    base[:,0] = current[:,0]*(1.+(ratio-1.)*len(hf)/(len(hf)+0.75))\n    noise = (r-r.mean(axis=0))*np.array([0.8,0.6,0.6])')])
record(BRANCH,WEEK,8,
    '日前六日实际减预测均为20.16—34.30，四时段均值32.90、21.35、15.50、36.37，存在时段差异；负荷比值继续约0.93，保留比例校准；把价格位置估计中的分时段占比0.25增至0.40、全日降至0.60，仍保留共同收缩以限制六日分时估计噪声。',
    edits=[('0.75*np.median(r.mean(axis=1),axis=0)+0.25*np.repeat','0.60*np.median(r.mean(axis=1),axis=0)+0.40*np.repeat')])
record(BRANCH,WEEK,9,
    '负荷日均误差跨零，LT六天均为约−1，日前五天为正且晚段均值9.37高于其他段2.63—3.98；保留负荷零中心与LT修正，将日前中心改为75%全日稳健估计加25%分时段估计，保持0.45收缩系数，六天时段结构仍可能偶然。',
    edits=[('    outcomes = np.concatenate([base[None],base[None]+np.array([1.05,0.9,0.9])*(r-r.mean(axis=0))],axis=0)','    block_da = np.repeat(np.median(r[:,:,2].reshape(len(hf),4,6).mean(axis=2),axis=0),6)\n    pooled_da = np.median(r[:,:,2].mean(axis=1))\n    base[:,2] = current[:,2]+0.45*(0.75*pooled_da+0.25*block_da)*len(hf)/(len(hf)+0.75)\n    outcomes = np.concatenate([base[None],base[None]+np.array([1.05,0.9,0.9])*(r-r.mean(axis=0))],axis=0)')])
record(BRANCH,WEEK,10,
    '日前六日日均残差−35.10至−54.83且小时标准差29.32，现有均值修正完整但残差幅度仅0.35；将日前残差幅度提高至0.55，保留负荷和LT处理及同日联合结构，以表达均值之外的变动，六天不足以估计极端尾部。',
    edits=[('np.array([1.0,0.6,0.35])','np.array([1.0,0.6,0.55])')])

record(BRANCH,WEEK,11,
    '日前六日日均残差12.03—34.66均为正，四时段均值31.32、25.02、15.97、34.68；负荷小时标准差29.90较大；保留负荷中心和联合风险分散，只将日前中心单独改为60%全日中位加40%分时段中位，0.9强度及短历史收缩不变，避免将噪声负荷一并强化。',
    edits=[('    noise = (r-r.mean(axis=0))*np.array([1.,0.5,0.7])','    block_da = np.repeat(np.median(r[:,:,2].reshape(len(hf),4,6).mean(axis=2),axis=0),6)\n    pooled_da = np.median(r[:,:,2].mean(axis=1))\n    base[:,2] = current[:,2]+0.9*(0.6*pooled_da+0.4*block_da)*len(hf)/(len(hf)+1.)\n    noise = (r-r.mean(axis=0))*np.array([1.,0.5,0.7])')])
record(BRANCH,WEEK,12,
    '日前日均实际减预测六天全负−7.92至−54.42，但小时标准差129.73且晚段均值为正23.99；将稳健全日中心系数0.20提高到0.40，保留分母+3的收缩和既有联合噪声，不将整体方向强行扩展成每小时同样确定。',
    edits=[('np.array([0.30,0.90,0.20])','np.array([0.30,0.90,0.40])')])
record(BRANCH,WEEK,13,
    '日前前四日日均残差−1.91至−10.95，第五日−111.23、第六日23.66，小时标准差140.49；现有稳健中心保留，仅将日前残差幅度1.0缩至0.85，仍保留所有同日联合样本及40%总权重，限制单日异常在仅六天样本中的外推幅度而不认定异常不会重现。',
    edits=[('np.array([0.6,0.5,1.0])','np.array([0.6,0.5,0.85])')])
record(BRANCH,WEEK,14,
    '负荷日均残差六日2.63—6.47均正，四时段2.49、3.65、5.23、7.12；日前也六日正且晚段43.85明显高于中段13.12；位置估计改为70%全日中位加30%分时段中位，沿用原各维强度和历史收缩，承认六日时段估计仍噪声较大。',
    edits=[('base = current+np.median(r.mean(axis=1),axis=0)*np.array([0.65,0.85,0.90])*len(hf)/(len(hf)+1.)','block = np.repeat(np.median(r.reshape(len(hf),4,6,3).mean(axis=2),axis=0),6,axis=0)\n    base = current+(0.7*np.median(r.mean(axis=1),axis=0)+0.3*block)*np.array([0.65,0.85,0.90])*len(hf)/(len(hf)+1.)')])
record(BRANCH,WEEK,15,
    '六天负荷日均残差0.23—2.78均正，但小时标准差5.57，原负荷中心为零；将负荷系数设为0.45并保留+3的历史收缩，价格修正与残差不变，以小幅响应重复偏差，未把不足成本19022元直接归因为该偏差。',
    edits=[('np.array([0.,0.85,0.75])','np.array([0.45,0.85,0.75])')])
record(BRANCH,WEEK,16,
    '前版为固定；日前日均残差15.35—23.26六日均正，LT0.81—1.78亦六日正，负荷0.22—3.23偏小且小时噪声5.71；新增稳健全日中心，分别按0.4、0.8、0.85强度修正并收缩，保留25%同日联合残差，六日证据不支持激进逐小时拟合。',
    body='''r = ha-hf
center = np.median(r.mean(axis=1),axis=0)
base = current+center*np.array([0.4,0.8,0.85])*len(hf)/(len(hf)+np.array([3.,1.5,1.]))
noise = (r-r.mean(axis=0))*np.array([0.75,0.6,0.75])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.75,np.full(len(hf),0.25/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH,WEEK,17,
    '负荷五天日均残差正、仅一天−0.25，最近四天1.26—3.96，原中心修正为零；将负荷系数增至0.40，保留历史收缩和价格方案；日前存在−149.25的单日大偏差，六天不足以据此改写全部价格中心。',
    edits=[('np.array([0.,1.00,0.85])','np.array([0.40,1.00,0.85])')])
record(BRANCH,WEEK,18,
    '六天负荷日均残差−7.62至−25.94全部为负，四时段均值约−16至−18，但小时标准差30.90；负荷中心系数0.75升至0.90、收缩分母+3改为+2，保留联合噪声表达较大离散，六日不能排除下一期偏差变化。',
    edits=[('np.array([0.75,0.8,0.25])','np.array([0.90,0.8,0.25])'),('np.array([3.,0.75,4.])','np.array([2.,0.75,4.])')])
record(BRANCH,WEEK,19,
    '负荷实际/预测日均0.9781—0.9793、标准差0.0065，晚段加性误差−4.77大于白天约−3.6；将负荷加性修正改为相同0.95强度和+0.75收缩的跨日中位比例修正，价格及高波动日前残差保留；比例关系只获六日支持。',
    edits=[('base[:,0] += 0.95*np.median(r[:,:,0].mean(axis=1))*len(hf)/(len(hf)+0.75)','ratio = np.median(safe_ratio(ha[:,:,0],hf[:,:,0]).mean(axis=1))\n    base[:,0] = current[:,0]*(1.+0.95*(ratio-1.)*len(hf)/(len(hf)+0.75))')])
record(BRANCH,WEEK,20,
    '负荷日均残差六天全部负−1.58至−13.15但小时标准差22.82；日前六日也全负−1.67至−11.49，现有日前中心为零；将负荷中心0.20增为0.40、日前0增为0.40，保留+3收缩及60%联合残差权重，避免把重复方向等同于精确幅度。',
    edits=[('np.array([0.20,1.00,0.])','np.array([0.40,1.00,0.40])')])

record(BRANCH,WEEK,21,
    '负荷前两日日均残差10.10、0.29而后四天为负，小时标准差32.60，不能据此确认持续趋势；原负荷中心为零，新增0.25强度的全窗口中位负荷修正并用+3收缩，保留价格与联合残差以表达正负变化。',
    edits=[('np.array([0.,0.90,1.00])','np.array([0.25,0.90,1.00])'),('np.array([0.5,0.5,2.])','np.array([3.,0.5,2.])')])
record(BRANCH,WEEK,22,
    '日前五天日均残差负−9.33至−82.40，最后一天0.64近零，小时标准差123.58；负荷方向不稳，保留其小幅修正；日前中位中心系数0.25升为0.45，维持+4收缩及65%联合残差，避免把六日负向中心等同于稳定的逐时偏差。',
    edits=[('shift[2] = 0.25*np.median','shift[2] = 0.45*np.median')])
record(BRANCH,WEEK,23,
    '负荷日均残差−3.62至7.99交替、小时标准差26.13，六天不足成本54360元而超额成本零；保留稳健小幅中心，将负荷联合残差幅度0.6增至0.85，以覆盖观察到的需求离散，成本本身不证明此修改必然改善未来收益。',
    edits=[('np.array([0.6,0.5,0.7])','np.array([0.85,0.5,0.7])')])
record(BRANCH,WEEK,24,
    '日前六日日均残差−18.40至−35.38全部负且四时段均值同为负；负荷比值1.0182—1.0204已得到现有修正；仅将日前历史收缩分母+2改为+1，让重复的价格偏差更充分进入中心，维持噪声场景以保留短样本不确定性。',
    edits=[('np.array([0.5,0.75,2.])','np.array([0.5,0.75,1.])')])
record(BRANCH,WEEK,25,
    '前版固定；LT六日日均残差1.37—3.18、日前1.54—13.89全正，负荷五天正但小时标准差21.55较大；增加收缩全日中位校准，负荷0.35、LT0.8、日前0.55，并给35%同日联合残差权重，负荷不用不稳定的小时比值进行放大，未来偏差方向未知。',
    body='''r = ha-hf
base = current+np.median(r.mean(axis=1),axis=0)*np.array([0.35,0.8,0.55])*len(hf)/(len(hf)+np.array([3.,1.,2.]))
noise = (r-r.mean(axis=0))*np.array([0.9,0.6,0.8])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.65,np.full(len(hf),0.35/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH,WEEK,26,
    '六天负荷比值0.9417—0.9436且标准差0.0056，持续相近；日前残差跨零而LT稳定偏正，保留原价格处理；将负荷比例修正系数0.95升为1.00、分母+0.75降为+0.25，加强重复证据支持的比例修正，仍依赖有限历史。',
    edits=[('base[:,0] = current[:,0]*(1.+0.95*(ratio-1.)*len(hf)/(len(hf)+0.75))','base[:,0] = current[:,0]*(1.+(ratio-1.)*len(hf)/(len(hf)+0.25))')])
record(BRANCH,WEEK,27,
    '负荷日均误差仅−0.60至2.11，但小时标准差5.99，现有负荷残差幅度0.45明显收缩；将该幅度升至0.70以保留小时波动，现有小比例中心保留；日前正负跳动、小时标准差132.93，六天不足以认定晚段60.10均值会持续。',
    edits=[('np.array([0.45,0.70,0.90])','np.array([0.70,0.70,0.90])')])
record(BRANCH,WEEK,28,
    '负荷实际/预测六日0.9747—0.9798、标准差0.0058，日均偏差连续为负；把加性负荷修正覆盖为0.90强度、+1收缩的中位比例校准，保留LT负向修正和不稳定日前零中心，六日比例规律仍需短历史收缩。',
    edits=[('    noise = (r-r.mean(axis=0))*np.array([0.7,0.6,0.8])','    ratio = np.median(safe_ratio(ha[:,:,0],hf[:,:,0]).mean(axis=1))\n    base[:,0] = current[:,0]*(1.+0.90*(ratio-1.)*len(hf)/(len(hf)+1.))\n    noise = (r-r.mean(axis=0))*np.array([0.7,0.6,0.8])')])
record(BRANCH,WEEK,29,
    '日前日均残差−55.18至18.49变号、小时标准差118.83，现有中心完全使用分时中位；将其改为65%全日中位与35%分时中位混合，保留0.35总强度和+3收缩，减少仅六天分时估计的独立波动，同时保留四时段差异。',
    edits=[('base[:,2] += 0.35*np.repeat(np.median(r[:,:,2].reshape(len(hf),4,6).mean(axis=2),axis=0),6)*(len(hf)/(len(hf)+3.))','block_da = np.repeat(np.median(r[:,:,2].reshape(len(hf),4,6).mean(axis=2),axis=0),6)\n    base[:,2] += 0.35*(0.65*np.median(r[:,:,2].mean(axis=1))+0.35*block_da)*(len(hf)/(len(hf)+3.))')])
record(BRANCH,WEEK,30,
    '日前六日日均实际减预测集中在−36.45至−43.59，四时段均值也均负且接近，而当前仅0.20强度分时修正；改为80%全日中位加20%分时中位、0.75强度及+1.5收缩，负荷高噪声处理保留，不把六日一致偏差外推为永久偏差。',
    edits=[('base[:,2] = current[:,2]+0.20*np.repeat(np.median(r[:,:,2].reshape(len(hf),4,6).mean(axis=2),axis=0),6)*(len(hf)/(len(hf)+3.))','block_da = np.repeat(np.median(r[:,:,2].reshape(len(hf),4,6).mean(axis=2),axis=0),6)\n    base[:,2] = current[:,2]+0.75*(0.80*np.median(r[:,:,2].mean(axis=1))+0.20*block_da)*(len(hf)/(len(hf)+1.5))')])

record(BRANCH,WEEK,31,
    '日前六日日均实际减预测全部为负−17.19至−132.42，稳健中位约−29.6但小时标准差131.46；将日前中心系数0.35升至0.55，保留中位统计、+1.5收缩及0.85残差幅度，不以单日极端值确定中心。',
    edits=[('np.array([0.,0.90,0.35])','np.array([0.,0.90,0.55])')])
record(BRANCH,WEEK,32,
    '前版固定；负荷日均残差3.30—4.74连续正，LT−1.23至−2.46、日前−5.35至−24.39连续负；新增三维全日中位校准，强度0.70、0.85、0.60并分别收缩，配30%同日联合残差，日前小时标准差33.39提示不能只使用校准中心。',
    body='''r = ha-hf
base = current+np.median(r.mean(axis=1),axis=0)*np.array([0.70,0.85,0.60])*len(hf)/(len(hf)+np.array([1.5,1.,2.]))
noise = (r-r.mean(axis=0))*np.array([0.8,0.6,0.8])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.70,np.full(len(hf),0.30/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH,WEEK,33,
    '负荷小时标准差25.21、比值标准差0.1513，日均误差正负均有，六天不足73909元与超额17676元并存；保留负荷零中心和已重复出现的日前正向中心，仅将负荷残差幅度0.60增至0.85，以呈现更完整的观察波动，不把成本直接解释成校准因果效应。',
    edits=[('np.array([0.6,0.5,0.75])','np.array([0.85,0.5,0.75])')])
record(BRANCH,WEEK,34,
    '负荷六日日均残差−0.78至−1.80均为负、小时标准差2.12，现有负荷中心为零；新增0.55系数的收缩中位负荷修正，价格已有高强度修正且日前偏差−35.58至−39.82相近，维持该处理，短窗口仍不能证明偏差长期不变。',
    edits=[('np.array([0.,0.95,0.95])','np.array([0.55,0.95,0.95])')])
record(BRANCH,WEEK,35,
    '前版固定；负荷六日日均残差0.93—3.79、LT1.19—2.92全正，日前−13.62至−75.78全负但小时标准差131.71；采用全日中位修正，负荷0.50、LT0.85、日前0.45并对日前用+3收缩，35%联合噪声保留高波动，不假设六日均值可无误差外推。',
    body='''r = ha-hf
base = current+np.median(r.mean(axis=1),axis=0)*np.array([0.50,0.85,0.45])*len(hf)/(len(hf)+np.array([2.,1.,3.]))
noise = (r-r.mean(axis=0))*np.array([0.8,0.6,0.85])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.65,np.full(len(hf),0.35/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH,WEEK,36,
    '日前六日日均残差−6.73至−55.57全负，小时标准差159.75、第一时段均值仍为正10.26；将日前全日中位系数0.10升至0.35，维持+3收缩及50%完整联合残差，不用分时噪声直接拟合新趋势。',
    edits=[('base[:,2] += 0.10*np.median','base[:,2] += 0.35*np.median')])
record(BRANCH,WEEK,37,
    '负荷五日日均残差−5.41至−10.36，一日2.00，四时段均值均负而小时标准差25.30；将负荷中心系数0.35升为0.55，保留+2收缩与50%联合残差，价格持续负向偏差已有修正，六日仍不足以判断负荷偏差持续。',
    edits=[('np.array([0.35,0.85,1.00])','np.array([0.55,0.85,1.00])')])
record(BRANCH,WEEK,38,
    '负荷六日日均残差−0.58至−1.69全负且小时标准差1.63，LT也连续约−1；将负荷中心系数0.75升至0.90，保留+2收缩、LT单独修正及日前高波动处理，避免以日前大幅变号证据改动稳定负荷方向判断。',
    edits=[('np.array([0.75,1.10,0.])','np.array([0.90,1.10,0.])')])
record(BRANCH,WEEK,39,
    '负荷六日日均残差−0.16至−3.69均负，现有中心系数0.30且+4收缩很弱；将负荷系数增至0.55、分母改为+2，价格修正与残差保留；小时负荷标准差4.49大于均值偏差，仍保留收缩而不做完整校正。',
    edits=[('np.array([0.30,1.00,1.25])','np.array([0.55,1.00,1.25])'),('np.array([4.,1.,4.])','np.array([2.,1.,4.])')])
record(BRANCH,WEEK,40,
    '负荷日均残差−4.11至12.51，小时标准差22.76，比值标准差0.25；LT均值近零、日前也跨零，保留原小幅中心；将联合残差总权重0.25升至0.40、中心降至0.60以表达负荷不确定性，六日不足成本73710元不能直接用作候选收益选择。',
    edits=[('weights = np.r_[0.75,np.full(len(hf),0.25/len(hf))]','weights = np.r_[0.60,np.full(len(hf),0.40/len(hf))]')])

record(BRANCH,WEEK,41,
    '负荷六日日均实际减预测0.11—3.78均为正，现有中心系数0.35；将其增至0.55并保持+2收缩，因小时标准差6.35不做完整修正；日前五负一正且有53.75异常日，保留原稳健价格中心与联合残差。',
    edits=[('np.array([0.35,0.90,0.20])','np.array([0.55,0.90,0.20])')])
record(BRANCH,WEEK,42,
    '负荷日均残差六天均负−1.63至−3.76，但四时段均值−3.42、−3.16、−3.31、0.07呈现差异；负荷中心改为70%全日中位加30%分时段中位，保持0.85强度与+1.5收缩；日前大幅变号仍沿用原处理，六日分时证据只支持部分权重。',
    edits=[('    noise = (r-r.mean(axis=0))*np.array([0.90,0.50,0.80])','    block_load = np.repeat(np.median(r[:,:,0].reshape(len(hf),4,6).mean(axis=2),axis=0),6)\n    base[:,0] = current[:,0]+0.85*(0.70*np.median(r[:,:,0].mean(axis=1))+0.30*block_load)*len(hf)/(len(hf)+1.5)\n    noise = (r-r.mean(axis=0))*np.array([0.90,0.50,0.80])')])
record(BRANCH,WEEK,43,
    '日前六日日均残差1.43—8.16均正，小时标准差6.26；负荷与LT总体接近零且变号，保留其零中心；将日前残差幅度0.6增至0.8，维持现有正向中心与25%残差权重，以表示日内不确定性，六天不能确认每小时校准都相同。',
    edits=[('np.array([0.6,0.5,0.6])','np.array([0.6,0.5,0.8])')])
record(BRANCH,WEEK,44,
    '负荷六日日均残差−3.50至−6.09均负而小时标准差5.93，现有中心已有修正但残差幅度仅0.50；将负荷残差幅度增至0.75，保留稳定LT校准和高噪声日前收缩，防止将六日负荷中心误作确定小时负荷。',
    edits=[('np.array([0.50,0.5,0.80])','np.array([0.75,0.5,0.80])')])
record(BRANCH,WEEK,45,
    '负荷比值前三天0.9342—0.9377、后三天0.9740—0.9765，已出现幅度变化而未证明会持续；把原全窗口中位比例改为全窗口与最近至多三天中位各50%，保持+0.5收缩，有限度响应近期较小负偏差，价格与联合噪声保留。',
    edits=[('base[:,0] *= 1.+(np.median(safe_ratio(ha[:,:,0],hf[:,:,0]).mean(axis=1))-1.)*(len(hf)/(len(hf)+0.5))','daily_ratio = safe_ratio(ha[:,:,0],hf[:,:,0]).mean(axis=1)\n    ratio = 0.5*np.median(daily_ratio)+0.5*np.median(daily_ratio[-min(3,len(hf)):])\n    base[:,0] *= 1.+(ratio-1.)*(len(hf)/(len(hf)+0.5))')])
record(BRANCH,WEEK,46,
    '日前六日日均实际减预测均负−21.00至−36.19、四时段均负；将日前中心系数0.70增至0.90，保持+1.5收缩和0.8残差幅度，负荷与LT已校准的稳定小偏差保留；小时标准差35.44提示仍需概率场景。',
    edits=[('np.array([0.80,0.90,0.70])','np.array([0.80,0.90,0.90])')])
record(BRANCH,WEEK,47,
    'LT六日日均残差2.25—3.32均正，末两天2.25、2.86没有一致新方向；将LT中心全窗口中位/末两日均值权重由50/50改为80/20，保留0.90强度与+0.75收缩，减少两天噪声对稳定正向偏差估计的影响；负荷高波动仍按原联合情景处理。',
    edits=[('0.50*np.median(r[:,:,1].mean(axis=1))+0.50*r[-2:,:,1].mean()','0.80*np.median(r[:,:,1].mean(axis=1))+0.20*r[-2:,:,1].mean()')])
record(BRANCH,WEEK,48,
    '负荷日均残差−1.39至1.64跨零但小时标准差5.93，LT持续负、日前持续小正已获中心修正；保留负荷零中心，将负荷残差幅度0.8升到1.0，保持35%联合残差权重以覆盖观察日内波动，不把不足成本17815元直接视为均值上调证据。',
    edits=[('np.array([0.8,0.5,0.6])','np.array([1.0,0.5,0.6])')])
record(BRANCH,WEEK,49,
    '前版固定；日前六日日均残差4.49—7.68持续正且小时标准差5.19，LT四负两正，负荷小时标准差30.01、比值标准差0.425；新增较强0.85日前稳健中心、小幅0.25负荷和0.30LT中心并收缩，40%联合残差表达波动，不用高离散负荷比值放大预测，也不假定LT切换延续。',
    body='''r = ha-hf
base = current+np.median(r.mean(axis=1),axis=0)*np.array([0.25,0.30,0.85])*len(hf)/(len(hf)+np.array([4.,3.,1.]))
noise = (r-r.mean(axis=0))*np.array([0.9,0.8,0.8])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.60,np.full(len(hf),0.40/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH,WEEK,50,
    '日前六日日均实际减预测0.68—13.46均为正，负荷日均−5.76至9.92变号且小时标准差24.86；保留负荷零中心与联合波动，将日前中心系数0.50增至0.70，维持+2收缩；日前小时标准差31.55使六日均值仍有不确定性。',
    edits=[('base[:,2] += 0.50*np.median','base[:,2] += 0.70*np.median')])
