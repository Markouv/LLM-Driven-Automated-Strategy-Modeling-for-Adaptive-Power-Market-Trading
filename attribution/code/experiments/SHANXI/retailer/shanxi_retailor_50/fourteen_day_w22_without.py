"""Kov: explicit week-22 without-attribution proposals, six-day evidence only."""
from record_fourteen_day_proposals import record

BRANCH = 'without_attribution'
WEEK = 22

def submit(sid, evidence, **kwargs):
    record(BRANCH, WEEK, sid, evidence, **kwargs)

submit(1, '负荷和长协均偏差小，日前MAE116.01且六日日均残差四负两正，末日−94.68；方向尚不稳定，将日前去均值比例从1改为0.75，仅保留四分之一均值，维持原中心化波动与70%预测锚。', edits=[('r = r-r.mean(axis=(0,1),keepdims=True)', 'r = r-r.mean(axis=(0,1),keepdims=True)*np.array([1.0,1.0,0.75])')])
submit(2, '负荷MAE4.69、均残差+0.85，逐日有正有负，价格MAE仅0.95/4.50；原固定未表示负荷误差，加入25%权重的半幅负荷残差情景，价格仍用当日预测，不外推小样本均值。', body='''r = ha-hf
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(x[:,:,0]+0.5*r[:,:,0],0.0)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[0.75,np.full(len(hf),0.25/len(hf))])''')
submit(3, '负荷六日日均残差均负（−10.04至−23.59），比率0.889至0.968，四时段也均负；将原锚负荷均偏差系数0.75提高到0.90，保留情景价格分散，六日证据不足以增加价格校准。', edits=[('anchor[:,0]+0.75*','anchor[:,0]+0.90*')])
submit(4, '长协六日日均残差+1.73至+1.95，负荷六日也小幅低报，日前残差有反向日；从固定增加长协75%及负荷50%的全历史均值校准，暂不放大日前噪声。', body='''r = ha-hf
x = current.copy()
x[:,0] = np.maximum(x[:,0]+0.5*r[:,:,0].mean(),0.0)
x[:,1] += 0.75*r[:,:,1].mean()
return expected_cap(current,upper,x[None])''')
submit(5, '负荷MAE0.98、接近无偏，长协连续低报；日前六日五负一正、均残差−8.20且后几日偏负，当前仅去均值场景遗漏方向；在原基准增加50%日前均残差，保留75%锚及原分散，不能假定偏差持续。', edits=[('base[:,1] += 0.75*r[:,:,1].mean()', 'base[:,1] += 0.75*r[:,:,1].mean()\n    base[:,2] += 0.50*r[:,:,2].mean()')])
submit(6, '日前日均残差六日均为−28.83至−41.46，四时段亦负，长协六日低报；原一半情景仍为未校准预测，将其锚长协/日前分别加75%/50%均残差，负荷均值近零且MAE16.69故保留波动。', edits=[('outcomes = np.concatenate([current[None], x])','anchor = current.copy()\n    anchor[:,1:] += r[:,:,1:].mean(axis=(0,1))*np.array([0.75,0.50])\n    outcomes = np.concatenate([anchor[None], x])')])
submit(7, '负荷六日稳定高报，原负荷修正已有支持；日前六日日均残差均负但MAE130.93、时段有反向；仅为原锚增加30%日前全历史均残差，保留分散与负荷校准，不把均差视为精确价格预测。', edits=[('outcomes = np.concatenate([anchor[None], x])','anchor[:,2] += 0.30*(ha[:,:,2]-hf[:,:,2]).mean()\n    outcomes = np.concatenate([anchor[None], x])')])
submit(8, '日前六日日均残差+26.64至+32.86、四时段+29.27至+33.03，负荷六日也均低报；固定改为日前75%及负荷60%全历史均残差校准，方向重复但仅六日，保留收缩不全量修正。', body='''r = ha-hf
x = current.copy()
x[:,0] = np.maximum(x[:,0]+0.60*r[:,:,0].mean(),0.0)
x[:,2] += 0.75*r[:,:,2].mean()
return expected_cap(current,upper,x[None])''')
submit(9, '负荷六日日均残差均负但幅度0.54至7.78，原负荷收缩仍有依据；日前均残差+0.08而MAE4.09、正负混合，日前去均值系数0.5改1.0，消除缺乏重复方向的小均值校准。', edits=[('np.array([0.25,1.0,0.5])','np.array([0.25,1.0,1.0])')])
submit(10, '负荷日均残差正负混合、MAE22.16，四时段含+9.07及−8.61；长协六日均高报1.10至1.61。将仅用末三日的负荷锚偏移替换为75%长协全历史均残差，负荷保留中心化联合情景，避免追随不稳定均值。', edits=[('anchor[:,0] = np.maximum(anchor[:,0]+0.25*(ha[-3:,:,0]-hf[-3:,:,0]).mean(),0.0)', 'anchor[:,1] += 0.75*(ha[:,:,1]-hf[:,:,1]).mean()')])

submit(11, '长协六日日均残差均负（−0.70至−1.67），四时段均负；负荷和日前波动较大。原长协场景仍去掉25%均值，改为保留其全均值，同时保留50%原预测锚，避免将六日当作确定规律。', edits=[('np.array([0.1,0.25,0.75])','np.array([0.1,0.0,0.75])')])
submit(12, '六日负荷实际/预测比稳定在1.081至1.087，日前连续低报24.04至29.31；负荷中心由统一加性偏移改为同一收缩强度的平均比例校准，使不同时点负荷按规模调整，保留原日前校准和情景。', edits=[('center[:,0] = np.maximum(center[:,0],0.0)', 'center[:,0] = np.maximum(current[:,0]*(1.0+gain*(safe_ratio(ha[:,:,0],hf[:,:,0])-1.0).mean()),0.0)')])
submit(13, '负荷接近无偏且MAE0.80；长协六日均高报，日前五日日均残差负但MAE132.92。固定改为75%长协、25%日前均残差中心及40%权重的65%中心化日前波动情景，负荷不加噪声；价格方向只作收缩证据。', body='''r = ha-hf
mu = r.mean(axis=(0,1))
base = current.copy()
base[:,1:] += mu[1:]*np.array([0.75,0.25])
x = np.repeat(base[None],len(hf),axis=0)
x[:,:,2] += 0.65*(r[:,:,2]-mu[2])
return expected_cap(current,upper,np.concatenate([base[None],x]),np.r_[0.60,np.full(len(hf),0.40/len(hf))])''')
submit(14, '负荷低报及长协高报均连续六日，原校准保留；日前六日日均残差均负（−0.70至−24.76）但末时段为正且MAE83.04。中心日前均值系数由0改0.30，保持较强收缩及原场景分散。', edits=[('np.array([0.75,0.85,0.0])','np.array([0.75,0.85,0.30])')])
submit(15, '负荷均残差−0.04且逐日正负交替，日前也近无偏，长协则六日日均均负；负荷去均值比例0.5改1.0，保留负荷波动与原长协校准，不将零附近均值当方向。', edits=[('np.array([0.5,0.25,1.0])','np.array([1.0,0.25,1.0])')])
submit(16, '负荷比1.093至1.097支持既有比例校准，日前前四日正后两日负且MAE119.12；长协MAE仅0.95、均差0.04，减少其中心化残差幅度0.65至0.35，其余保留以免将弱价格噪声放大。', edits=[('np.array([0.65,0.45])','np.array([0.35,0.45])')])
submit(17, '长协连续低报、日前六日日均均负已有校准依据；负荷MAE19.76而日均残差混合正负，四时段含+8.16和−7.08。负荷去均值比例从0.5提高0.8，收缩不稳定均值而保留联合残差波动。', edits=[('np.array([0.5,0.0,0.25])','np.array([0.8,0.0,0.25])')])
submit(18, '长协六日日均残差+1.09至+1.70、四时段均正，原价格完全中心化遗漏同向偏差；增加75%长协全历史均残差基准，锚及场景共同应用；日前MAE117.49且一日反向，保留原分散不增加方向押注。', edits=[('x = np.repeat(current[None], len(hf), axis=0)','base = current.copy()\n    base[:,1] += 0.75*pr[:,:,0].mean()\n    x = np.repeat(base[None], len(hf), axis=0)'),('np.concatenate([current[None], x])','np.concatenate([base[None], x])')])
submit(19, '负荷日均残差四正两负（−4.51至+8.27）、MAE22.31，原日均中位数偏移弱化了反向两日；负荷中心改为35%全历史均残差，保留原长协校准和分散，不依据正向多数忽略负向观察。', edits=[('0.35*np.median(r[:,:,0].mean(axis=1))','0.35*r[:,:,0].mean()')])
submit(20, '日前均残差仅+0.32但MAE33.00、逐日和时段均有反向；原场景保留一半日前均值，改为完全去均值，仅保留其波动。负荷近两日增加尚不足确认延续，原负荷及长协收缩保持。', edits=[('np.array([0.5,0.25,0.5])','np.array([0.5,0.25,1.0])')])

submit(21, '负荷六日日均残差均正、均值11.75但MAE37.70，单日平均比率达1.910而不宜直接比例外推；长协六日低报。固定改为50%加性负荷均差与75%长协均差中心，加40%权重的中心化残差（负荷0.7、日前0.5），保留预测锚式收缩。', body='''r = ha-hf
mu = r.mean(axis=(0,1))
base = current+mu*np.array([0.50,0.75,0.0])
base[:,0] = np.maximum(base[:,0],0.0)
x = base[None]+(r-mu)*np.array([0.7,0.4,0.5])
x[:,:,0] = np.maximum(x[:,:,0],0.0)
return expected_cap(current,upper,np.concatenate([base[None],x]),np.r_[0.60,np.full(len(hf),0.40/len(hf))])''')
submit(22, '日前六日日均残差稳定在−33.58至−36.61，已有方向校准保留；负荷五日正一日负、四时段均正但MAE16.63。原锚增加35%全历史负荷均残差，补足原未校准锚同时保留负荷分散及收缩。', edits=[('anchor = current.copy()', 'anchor = current.copy()\n    anchor[:,0] = np.maximum(anchor[:,0]+0.35*r[:,:,0].mean(),0.0)')])
submit(23, '长协六日日均均负，日前六日日均均正16.86至31.50、四时段正；负荷均差小且逐日反向。固定改为75%长协、70%日前均差中心，并用一半权重半幅日前及六成中心化负荷残差，不外推负荷方向。', body='''r = ha-hf
mu = r.mean(axis=(0,1))
base = current+mu*np.array([0.0,0.75,0.70])
x = base[None]+(r-mu)*np.array([0.6,0.4,0.5])
x[:,:,0] = np.maximum(x[:,:,0],0.0)
return expected_cap(current,upper,np.concatenate([base[None],x]),np.r_[0.50,np.full(len(hf),0.50/len(hf))])''')
submit(24, '负荷及长协六日日均均低报已有校准；日前五日负一日接近零，四时段均负但MAE102.69。原中心日前系数0改0.35，增加有限负均差校准并保留情景波动，不把−91.84单日当持续水平。', edits=[('len(hf)/(len(hf)+1.0),0.50,0.0','len(hf)/(len(hf)+1.0),0.50,0.35')])
submit(25, '负荷比稳定1.092至1.094，长协六日高报、日前六日低报但MAE19.61大于均差5.84；保留已有方向校准，将锚权重0.15提高0.35、经验情景0.85降0.65，减轻单日价格噪声主导。', edits=[('np.r_[0.15, np.full(len(hf), 0.85/len(hf))]','np.r_[0.35, np.full(len(hf), 0.65/len(hf))]')])
submit(26, '负荷连续小幅高报、两价格连续低报；日前六日日均残差+3.25至+4.52、四时段均正。日前日均中位数校准从0.75提高0.90，维持其余稳健中心和波动，仍不采用全量修正。', edits=[('center[:,2] += 0.75*','center[:,2] += 0.90*')])
submit(27, '负荷六日日均残差均负（−12.63至−20.70）、四时段均负；原锚负荷校准只有60%。把该日均中位数系数升至0.80，保留原经验情景和价格校准，均值方向重复但不全量追随。', edits=[('current[:,0]+0.60*np.median','current[:,0]+0.80*np.median')])
submit(28, '负荷六日日均残差+3.63至+4.41，长协+1.66至+2.00，方向稳定；原三分之一权重锚未校准。锚加入75%负荷及长协全历史均差，日前混合符号且末日−84.94，继续仅保留中心化分散。', edits=[('return expected_cap(current, upper, np.concatenate([current[None], x])','anchor = current+(ha-hf).mean(axis=(0,1))*np.array([0.75,0.75,0.0])\n    anchor[:,0] = np.maximum(anchor[:,0],0.0)\n    return expected_cap(current, upper, np.concatenate([anchor[None], x])')])
submit(29, '负荷五日日均残差正、一日−4.66，均值+4.25而MAE20.21，六日亏缺成本67376但不能单独据此判断校准收益；原锚加入25%负荷均差的小幅修正，保留原长协校准和残差分散。', edits=[('anchor = current.copy()', 'anchor = current.copy()\n    anchor[:,0] = np.maximum(anchor[:,0]+0.25*r[:,:,0].mean(),0.0)')])
submit(30, '负荷六日日均残差+3.51至+5.02，四时段也均正，长协低报重复；原负荷中心系数0.60升至0.80，价格均值与情景保留。日前虽五日正仍有−6.69反向日，不加强该方向。', edits=[('np.array([0.60,0.75,0.20])','np.array([0.80,0.75,0.20])')])

submit(31, '负荷均残差−0.14、日前−1.32，逐日和时段均反向；长协六日高报较一致。负荷与日前场景改为完全去均值，并取消日前锚25%均差，保留长协校准和联合波动，避免弱均差形成方向。', edits=[('np.array([0.5,0.25,0.5])','np.array([1.0,0.25,1.0])'),('np.array([0.75,0.25])','np.array([0.75,0.0])')])
submit(32, '长协及日前六日日均残差均负且幅度稳定，原价格校准有依据；负荷均差−0.54而MAE4.10，末两日包含+2.22反向。负荷中心原历史长度增益再乘0.35，减轻方向不稳定的小均值修正，保留负荷分散。', edits=[('center[:,0]+len(hf)/(len(hf)+1.0)*mu[0]','center[:,0]+0.35*len(hf)/(len(hf)+1.0)*mu[0]')])
submit(33, '日前六日日均残差+9.38至+11.20、四时段均正，原半数权重预测锚未校准；新增锚日前75%均残差及负荷60%日均中位残差，负荷六日均小幅高报，保留原场景以体现小样本不确定性。', edits=[('return expected_cap(current, upper, np.concatenate([current[None],x])','anchor = current.copy()\n    anchor[:,0] = np.maximum(anchor[:,0]+0.60*np.median(r[:,:,0].mean(axis=1)),0.0)\n    anchor[:,2] += 0.75*r[:,:,2].mean()\n    return expected_cap(current, upper, np.concatenate([anchor[None],x])')])
submit(34, '负荷均残差+0.56、MAE4.29且六日和时段反向，长协与日前均差接近零；固定增加20%权重的半幅中心化负荷残差情景，保留80%预测锚，价格不变，不从弱均差推定持续偏差。', body='''r = ha[:,:,0]-hf[:,:,0]
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(x[:,:,0]+0.50*(r-r.mean()),0.0)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[0.80,np.full(len(hf),0.20/len(hf))])''')
submit(35, '日前六日日均残差−36.83至−39.60，四时段同向且幅度接近；原日前中位数校准历史长度增益的分母平滑量1.0降为0.5，更充分反映重复偏差。负荷同向但日间幅度变化大，原负荷与联合情景保持。', edits=[('len(hf)/(len(hf)+1.0)*np.median(r[:,:,2].mean(axis=1))','len(hf)/(len(hf)+0.5)*np.median(r[:,:,2].mean(axis=1))')])
submit(36, '长协前四日日均残差约−1.36至−1.69、后两日约−5.4，六日同向但幅度变化是否持续未知；长协中心由90%全均值改90%日均中位数，保留原中心化情景覆盖较大偏差，负荷和日前无强方向。', edits=[('center = current+mu[None,:]*np.array([0.0, 0.90, 0.0])','center = current.copy()\n    center[:,1] += 0.90*np.median(r[:,:,1].mean(axis=1))')])
submit(37, '日前六日日均残差均负（−25.87至−37.00），四时段均负，后半段幅度较小仍不足判持续转变；原历史长度收缩内日前系数0.8升0.95，保留长度增益及场景收缩，不作趋势外推。', edits=[('np.array([0.5,1.0,0.8])','np.array([0.5,1.0,0.95])')])
submit(38, '负荷六日实际/预测比1.091至1.097，日均残差也稳定正；将负荷中心90%加性均差改90%平均比例偏差，使修正随当日负荷规模变化。长协校准和高噪声日前的20%均值收缩保持。', edits=[('center[:,0] = np.maximum(center[:,0],0.0)', 'center[:,0] = np.maximum(current[:,0]*(1.0+0.90*(safe_ratio(ha[:,:,0],hf[:,:,0])-1.0).mean()),0.0)')])
submit(39, '日前六日日均残差−6.01至−85.45、四时段均负，原65%锚仅校准长协；给锚增加40%日前均残差，保留场景波动与负荷去均值。MAE99.91且日间幅度大，仍只部分校准。', edits=[('anchor[:,1] += 0.65*(ha[:,:,1]-hf[:,:,1]).mean()', 'anchor[:,1] += 0.65*(ha[:,:,1]-hf[:,:,1]).mean()\n    anchor[:,2] += 0.40*(ha[:,:,2]-hf[:,:,2]).mean()')])
submit(40, '日前六日日均残差均负（−29.91至−101.83），四时段均负，而原中心完全未校准日前均值；增加50%日前全历史均残差，保留60%残差幅度与原负荷长协校准，六日不能支持全量修正。', edits=[('center[:,1] += 0.75*mu[1]', 'center[:,1] += 0.75*mu[1]\n    center[:,2] += 0.50*mu[2]')])

submit(41, '负荷六日高报、长协六日低报均已校准；日前六日日均残差−0.60至−4.00且四时段均负。日前中心系数0.75升0.90，保留负荷比例校准和残差分散，仅小幅加强重复方向。', edits=[('center[:,2] += 0.75*mu[2]','center[:,2] += 0.90*mu[2]')])
submit(42, '负荷六日低报但前两日约1.3、后四日约3.3；长协六日均低报2左右，日前前两日近零、后四日约−27，变化持续性未知。固定改为负荷65%、长协85%、日前60%全历史均残差中心及40%权重中心化情景，不直接采用末四日水平。', body='''r = ha-hf
mu = r.mean(axis=(0,1))
base = current+mu*np.array([0.65,0.85,0.60])
base[:,0] = np.maximum(base[:,0],0.0)
x = base[None]+(r-mu)*np.array([0.5,0.4,0.5])
x[:,:,0] = np.maximum(x[:,:,0],0.0)
return expected_cap(current,upper,np.concatenate([base[None],x]),np.r_[0.60,np.full(len(hf),0.40/len(hf))])''')
submit(43, '日前日均残差三正三负（−62.96至+63.73），MAE103.38远大于均差9.23；取消中心50%日前方向校准，保留完整中心化联合残差。负荷日间与时段变化也大，既有稳健负荷中心不加强。', edits=[('np.array([1.0,0.0,0.50])','np.array([1.0,0.0,0.0])')])
submit(44, '负荷及长协连续高报已校准；日前六日日均残差−9.35至−61.49、四时段均负，原日前中心为零修正。系数改0.35，保留55%中心化残差和情景权重，MAE122.69提示仅部分采纳方向。', edits=[('center[:,2] += 0.0*mu[2]','center[:,2] += 0.35*mu[2]')])
submit(45, '长协六日日均残差−1.36至−1.71支持原修正；负荷均差−0.36、MAE4.10且逐日有反向，日前前后三日符号反转。取消中心负荷50%均值项，保留负荷分散、长协校准和日前去均值，避免小均差被当持续信号。', edits=[('np.array([0.5,1.0,0.0])','np.array([0.0,1.0,0.0])')])
submit(46, '日前六日日均残差−23.00至−31.72且四时段均负；原场景先去除25%均值再乘0.9，均值修正弱于90%锚。将去均值比例降为0.10，让场景保留81%均差，负荷和长协近无偏继续中心化。', edits=[('np.array([1.0,1.0,0.25])','np.array([1.0,1.0,0.10])')])
submit(47, '负荷及长协六日日均均低报，既有校准保留；日前四日日均正、两日负且末日−77.96，均值与日均中位数方向可能不同。取消15%日前中位数中心修正，仅保留原分散，不据多数日忽视尾部反向。', edits=[('center[:,2] += 0.15*np.median','center[:,2] += 0.0*np.median')])
submit(48, '日前六日日均残差+9.19至+11.31，四时段+9.69至+11.68，原中心未含该偏差；增加85%日前全历史均残差，保留原负荷收缩和价格波动。六日证据重复但仍保留15%收缩。', edits=[('center[:,1] += len(hf)/(len(hf)+0.5)*mu[1]','center[:,1] += len(hf)/(len(hf)+0.5)*mu[1]\n    center[:,2] += 0.85*mu[2]')])
submit(49, '负荷六日高报约12且日前六日高报，原校准保留；长协前五日日均残差+2.64至+3.08，末日−2.13反向，延续性未知。长协均差中心由100%降65%，保留其完整中心化残差来表达反向观察。', edits=[('center[:,1] += 1.0*mu[1]','center[:,1] += 0.65*mu[1]')])
submit(50, '负荷近无偏且MAE0.89，日前日均正负混合；长协前两日近零、后四日+2.02至+2.44，原中心无长协修正。加入65%全历史长协均残差，保留原情景与日前收缩，不假定末四日水平必然持续。', edits=[('center = current.copy()','center = current.copy()\n    center[:,1] += 0.65*mu[1]')])
