"""Kov: explicit week-20 without-attribution author decisions; no replay."""
from record_fourteen_day_proposals import record

B = 'without_attribution'
W = 20

record(B,W,1,'六日DA误差MAE151.62且逐日均值正负交替，负荷均偏仅−0.109；不把总体DA偏差当持久漂移；从固定策略增加去全局均值的联合残差情景，负荷/LT/DA幅度0.5/0.5/0.7，当前预测权重0.70，保留波动而弱化单日影响。',body='''
r = ha-hf
r = r-r.mean(axis=(0,1),keepdims=True)
x = current[None]+r*np.array([0.5,0.5,0.7])
x[:,:,0] = np.maximum(x[:,:,0],0.0)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[0.70,np.full(len(hf),0.30/len(hf))])
''')

record(B,W,2,'负荷实际减预测六日中五日为正，均值1.319，日比率约0.9985—1.0148；价格误差小，尚不足支持强偏置；保留已知策略联合情景，把原预测锚点负荷向历史平均残差移动40%，使重复的小幅低估进入锚点。',edits=[('outcomes = np.concatenate([current[None],x])','anchor = current.copy()\n    anchor[:,0] = np.maximum(anchor[:,0]+0.40*r[:,:,0].mean(),0.0)\n    outcomes = np.concatenate([anchor[None],x])')])

record(B,W,3,'负荷实际减预测六日全部为负（−7.63至−22.53），总体−12.417，小时标准差31.46显示仍有明显波动；保留原联合残差情景，把锚点负荷平均偏差系数0.60改0.75，增强反复出现的负荷高估修正而不沿日序外推。',edits=[('0.60*(ha[:,:,0]-hf[:,:,0]).mean()','0.75*(ha[:,:,0]-hf[:,:,0]).mean()')])

record(B,W,4,'六日负荷实际减预测全部小幅为正（0.30—1.21），LT全部为正（1.63—2.03），DA日均方向不一；从固定策略建立单个校准情景，负荷采用均差50%、LT采用均差75%，DA保持预测；样本仅六日，不推断长期漂移。',body='''
x = current.copy()
bias = (ha-hf).mean(axis=(0,1))
x[:,0] = np.maximum(x[:,0]+0.50*bias[0],0.0)
x[:,1] = x[:,1]+0.75*bias[1]
return expected_cap(current,upper,x[None])
''')

record(B,W,5,'负荷均偏0.057近零、DA日均误差方向反复而MAE18.01，LT实际减预测六日均正且均值1.493；固定策略新增75%的LT均差校正，并以25%权重纳入缩幅去均值负荷与DA情景，不把弱负荷均偏强行放大。',body='''
r = ha-hf
base = current.copy()
base[:,1] += 0.75*r[:,:,1].mean()
r = r-r.mean(axis=(0,1),keepdims=True)
x = base[None]+r*np.array([0.25,0.0,0.4])
x[:,:,0] = np.maximum(x[:,:,0],0.0)
return expected_cap(current,upper,np.concatenate([base[None],x]),np.r_[0.75,np.full(len(hf),0.25/len(hf))])
''')

record(B,W,6,'DA实际减预测六日均负（−30.13至−47.38），负荷日均误差双向且小时标准差31.22；保留负荷/LT原收缩及50%预测锚点，仅把DA残差幅度由0.50升为0.80，让持续同向DA高估得到更多修正；六日不能保证偏差持续。',edits=[('0.50 * (r - r.mean(axis=(0,1), keepdims=True)*np.array([0.5,0.25,0.0]))','np.array([0.50,0.50,0.80]) * (r - r.mean(axis=(0,1), keepdims=True)*np.array([0.5,0.25,0.0]))')])

record(B,W,7,'负荷实际减预测连续六日为负（−12.90至−16.47），日负荷比率0.9257—0.9381，DA均值方向反复；保留原联合情景和权重，仅把负荷锚点均差系数0.50升至0.80，匹配重复的负荷高估，不增加DA方向判断。',edits=[('0.50*(ha[:,:,0]-hf[:,:,0]).mean()','0.80*(ha[:,:,0]-hf[:,:,0]).mean()')])

record(B,W,8,'负荷日均误差前三日为负后三日为正，DA亦由前两日约−50转到末三日18.86—33.62；六日均值掩盖局部变化但不证明趋势延续；原情景改为去全期均值后加入最近至多三日均值的负荷/LT/DA 50%/50%/35%，保留原情景幅度与预测锚点。',edits=[('r = r - r.mean(axis=(0,1), keepdims=True)*np.array([0.15,0.0,0.5])','r = r-r.mean(axis=(0,1),keepdims=True)+r[-3:].mean(axis=(0,1),keepdims=True)*np.array([0.50,0.50,0.35])')])

record(B,W,9,'负荷实际减预测六日均负（−0.07至−2.68），总体−1.227，LT及DA误差较小；保留已知情景结构，将60%权重锚点负荷移动原始负荷均差的60%，补足锚点忽略的小幅重复高估，避免逐小时强校准。',edits=[('outcomes = np.concatenate([current[None],x])','anchor = current.copy()\n    anchor[:,0] = np.maximum(anchor[:,0]+0.60*(ha[:,:,0]-hf[:,:,0]).mean(),0.0)\n    outcomes = np.concatenate([anchor[None],x])')])

record(B,W,10,'负荷日均残差前三日−8.74至−11.00而后三日4.15—10.52，小时标准差32.24；LT六日同向负、原策略已保留该方向；保留残差情景，仅将预测锚点负荷向最近至多三日均差移动25%，温和响应近期反转而不假定其持续。',edits=[('outcomes = np.concatenate([current[None],x])','anchor = current.copy()\n    anchor[:,0] = np.maximum(anchor[:,0]+0.25*(ha[-3:,:,0]-hf[-3:,:,0]).mean(),0.0)\n    outcomes = np.concatenate([anchor[None],x])')])

record(B,W,11,'负荷实际减预测六日皆正（1.82—13.21），总体7.65；DA正负交替且MAE134.64，不支持强方向判断；把原情景负荷均值扣除率0.50降至0.10，保留90%的负荷均差及原预测锚点，价格处理保持原有收缩。',edits=[('np.array([0.5,0.25,0.75])','np.array([0.1,0.25,0.75])')])

record(B,W,12,'负荷实际减预测13.66—15.16、DA28.68—30.91连续六日为正，小时标准差分别1.73和4.18；已有负荷和DA均差校准方向获重复支持，将历史长度收缩分母附加项0.50减为0.25，仍随可用样本长度收缩并保留联合残差波动。',edits=[('len(hf)/(len(hf)+0.5)','len(hf)/(len(hf)+0.25)')])

record(B,W,13,'负荷均差接近零，LT六日实际减预测皆负；DA前三日约−3.93至3.16，末三日−18.71至−53.82，尚不能判为稳定趋势；保留现有LT校准和去均值波动，中心增加25%的DA均差且继续受样本长度增益收缩，避免完全忽略近期负误差。',edits=[('gain*mu*np.array([0.5,1.0,0.0])','gain*mu*np.array([0.5,1.0,0.25])')])

record(B,W,14,'负荷实际减预测六日3.41—4.66、LT−2.55至−2.74均同向稳定；DA均差0.395但MAE90.11且逐日变号；从固定策略改为负荷75%、LT85%均差校准中心，加40%权重缩幅去均值联合情景，DA只反映波动，不校正其微弱均值。',body='''
r = ha-hf
mu = r.mean(axis=(0,1))
center = current+mu*np.array([0.75,0.85,0.0])
center[:,0] = np.maximum(center[:,0],0.0)
x = center[None]+(r-mu)*np.array([0.5,0.5,0.7])
x[:,:,0] = np.maximum(x[:,:,0],0.0)
return expected_cap(current,upper,np.concatenate([center[None],x]),np.r_[0.60,np.full(len(hf),0.40/len(hf))])
''')

record(B,W,15,'负荷与DA日均残差正负交替、总体偏差较小，LT六日中五日为负且总体−0.974；仅将原联合情景LT均值扣除比例0.50降为0.25，增加对小幅LT高估的校正，保留预测锚点和原负荷/DA建模，不把五日同向当作未来保证。',edits=[('np.array([0.5,0.5,1.0])','np.array([0.5,0.25,1.0])')])

record(B,W,16,'负荷日比率1.0937—1.0969很稳定，已有比率校准；DA日均残差−125.93至60.60、小时标准差261.78，六日难以支持大幅逐时残差复用；保持负荷和LT处理，将DA去均值残差幅度从0.65降为0.45，仍保留方向不确定性。',edits=[('x[:,:,1:] += 0.65*(pr-pr.mean(axis=(0,1),keepdims=True))','x[:,:,1:] += np.array([0.65,0.45])*(pr-pr.mean(axis=(0,1),keepdims=True))')])

record(B,W,17,'LT实际减预测六日2.59—2.97，DA六日均负（−4.32至−22.07），而负荷日均误差双向；原联合残差已保留这些价格方向；将中心DA均差系数0.50提高至0.70，其他校准和权重保留，温和加强重复出现的DA高估修正。',edits=[('np.array([0.0,0.75,0.50])','np.array([0.0,0.75,0.70])')])

record(B,W,18,'负荷日均实际减预测六日全部负（−2.26至−12.05），总体−6.976，小时标准差25.34仍大；原策略将负荷均差全部去除；修改为仅扣除40%的均差，让历史情景保留60%同向偏差，当前预测锚点和价格去均值情景不变。',edits=[('1.0*(lr-lr.mean())','1.0*(lr-0.40*lr.mean())')])

record(B,W,19,'负荷六日日均误差混合，单日20.98明显高于其余−6.20至4.28，使总体均差3.286容易受单日支配；LT六日皆正、DA正负交替；保留原情景分散和价格校准，仅把负荷中心的均值改为各日日均误差中位数，维持35%收缩以减轻单日影响。',edits=[('center = current+mu*np.array([0.35,0.8,0.0])','center = current+mu*np.array([0.35,0.8,0.0])\n    center[:,0] = current[:,0]+0.35*np.median(r[:,:,0].mean(axis=1))')])

record(B,W,20,'负荷实际减预测六日约0.87—1.20，LT六日皆正（0.66—1.80），DA五日负而波动明显；原策略完全去除LT均差；仅把LT均值扣除系数1.0降至0.25，让联合情景保留75%的反复LT低估，保留其余收缩及等日权重。',edits=[('np.array([0.5,1.0,0.5])','np.array([0.5,0.25,0.5])')])

record(B,W,21,'负荷日均误差前四日5.06—13.34而末两日−3.47和−6.30，小时标准差35.61；全窗正均差不够稳定，LT六日同为正；仅把中心负荷均差系数0.50降至0.20，保留LT校准及联合波动，不推断末两日反向将持续。',edits=[('gain*mu*np.array([0.5,1.0,0.0])','gain*mu*np.array([0.2,1.0,0.0])')])

record(B,W,22,'DA实际减预测六日稳定在−34.02至−36.40且小时标准差5.27，负荷日均方向不一、标准差34.07；保留原负荷及情景处理，仅将DA锚点的样本收缩分母附加项1.0减到0.5，让锚点更充分反映重复的DA高估。',edits=[('len(hf)/(len(hf)+1.0)*r[:,:,2].mean()','len(hf)/(len(hf)+0.5)*r[:,:,2].mean()')])

record(B,W,23,'负荷实际减预测首日2.74、其后五日−1.05至−5.07，总体−2.006且小时波动26.02；LT六日均负、DA六日均正，原策略已校准价格；将负荷中心均差系数0.50提高至0.65且保留样本长度收缩，温和纳入多数日的负荷高估。',edits=[('gain*mu*np.array([0.5,1.0,1.0])','gain*mu*np.array([0.65,1.0,1.0])')])

record(B,W,24,'负荷实际减预测连续六日3.08—4.01、比率1.0174—1.0223，LT均差1.751同向但日内噪声较大；DA日均正负交替且MAE112.89；固定策略改为随样本长度收缩的负荷均差校准和50%LT均差，并以40%权重纳入去均值联合情景，DA不作方向修正。',body='''
r = ha-hf
mu = r.mean(axis=(0,1))
center = current+mu*np.array([len(hf)/(len(hf)+1.0),0.50,0.0])
center[:,0] = np.maximum(center[:,0],0.0)
x = center[None]+(r-mu)*np.array([0.5,0.6,0.6])
x[:,:,0] = np.maximum(x[:,:,0],0.0)
return expected_cap(current,upper,np.concatenate([center[None],x]),np.r_[0.60,np.full(len(hf),0.40/len(hf))])
''')

record(B,W,25,'负荷六日日均比率1.0919—1.0951，均差15.926明显且稳定；已有情景采用逐时比率，锚点只校准75%；把锚点比率均差系数0.75升至0.95，保留15%锚点权重及现有价格修正，不根据当期收益挑选幅度。',edits=[('1.0+0.75*lr.mean()','1.0+0.95*lr.mean()')])

record(B,W,26,'负荷实际减预测六日均负（−0.42至−1.07），小时标准差1.107；LT与DA六日同为正，已用日均中位数校准；仅将负荷中心中位数偏差系数0.50提高至0.80，保留价格修正和联合离差，重复的小负荷高估得到更充分反映。',edits=[('0.5*np.median(r[:,:,0].mean(axis=1))','0.8*np.median(r[:,:,0].mean(axis=1))')])

record(B,W,27,'负荷实际减预测六日都负，但第三日−36.90远大于末两日约−7，均值−16.018存在单日影响；LT各日皆负，DA方向不完全一致；保持负荷残差情景与价格设置，把负荷锚点的60%均差改成60%日均残差中位数，稳健保留高估方向而不过度追随极端日。',edits=[('anchor[:,0] = np.maximum(anchor[:,0],0.0)','anchor[:,0] = np.maximum(current[:,0]+0.60*np.median(r[:,:,0].mean(axis=1)),0.0)')])

record(B,W,28,'负荷实际减预测六日3.94—4.66、LT1.81—2.01均同向；DA误差大且日均变号，原策略对负荷均差完全去除；将负荷均差扣除率1.0降为0.15，情景保留85%的稳定负荷低估，保留原DA去均值处理及预测锚点。',edits=[('np.array([1.0,0.0,1.0])','np.array([0.15,0.0,1.0])')])

record(B,W,29,'负荷与DA日均残差方向反复，LT六日实际减预测1.31—1.72稳定为正；原历史情景已保留LT均差而50%预测锚点未校准；将锚点LT提高历史均差的65%，不扩张负荷或DA均值修正，六日只支持局部温和纠偏。',edits=[('return expected_cap(current, upper, np.concatenate([current[None], x]), np.r_[0.5, np.full(len(hf), 0.5/len(hf))])','anchor = current.copy()\n    anchor[:,1] += 0.65*r[:,:,1].mean()\n    return expected_cap(current, upper, np.concatenate([anchor[None], x]), np.r_[0.5, np.full(len(hf), 0.5/len(hf))])')])

record(B,W,30,'负荷六日实际减预测2.96—5.62、LT1.15—1.43均正，DA五日小幅为负但小时标准差29.31；从固定策略建立负荷/LT/DA均差系数0.60/0.75/0.20的中心，再以35%权重加入缩幅去均值联合情景；稳定负荷和LT偏差获较多修正，DA只弱修正且保留波动。',body='''
r = ha-hf
mu = r.mean(axis=(0,1))
center = current+mu*np.array([0.60,0.75,0.20])
center[:,0] = np.maximum(center[:,0],0.0)
x = center[None]+(r-mu)*np.array([0.8,0.5,0.65])
x[:,:,0] = np.maximum(x[:,:,0],0.0)
return expected_cap(current,upper,np.concatenate([center[None],x]),np.r_[0.65,np.full(len(hf),0.35/len(hf))])
''')

record(B,W,31,'LT实际减预测六日均负（−0.62至−2.53），DA五日负、总体−6.684，负荷偏差小；原策略65%预测锚点不校准价格；在锚点增加LT均差75%及DA均差25%，保留联合残差情景，不把DA单周多数负误差当作确定持续偏差。',edits=[('return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[0.65,np.full(len(hf),0.35/len(hf))])','anchor = current.copy()\n    anchor[:,1:] += (ha[:,:,1:]-hf[:,:,1:]).mean(axis=(0,1))*np.array([0.75,0.25])\n    return expected_cap(current,upper,np.concatenate([anchor[None],x]),np.r_[0.65,np.full(len(hf),0.35/len(hf))])')])

record(B,W,32,'LT六日实际减预测−2.50至−2.94、DA−10.48至−14.17均稳定负；负荷误差较小且一日为正；将中心DA均差系数0.80提高至1.0，仍乘历史长度收缩增益，保留原负荷校准及情景幅度，让重复DA高估得到更充分修正。',edits=[('mu[1:]*np.array([1.0,0.8])','mu[1:]*np.array([1.0,1.0])')])

record(B,W,33,'DA六日日均实际减预测9.05—11.55稳定为正，负荷约−0.71至−1.03且已有中位数校准；原情景完全去除DA均差；将DA均差扣除系数1.0减为0.25，在原85%幅度下保留75%的均差，维持50%原预测锚点以保留短窗不确定性。',edits=[('np.array([0.0,0.5,1.0])','np.array([0.0,0.5,0.25])')])

record(B,W,34,'负荷日均实际减预测五日为正、一日−0.69，总体0.534但小时标准差6.778，价格均偏较小；保留原联合情景，给60%预测锚点增加原始负荷均差25%的轻微修正，不由小时波动推断强持久负荷偏差。',edits=[('return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[0.60,np.full(len(hf),0.40/len(hf))])','anchor = current.copy()\n    anchor[:,0] = np.maximum(anchor[:,0]+0.25*(ha[:,:,0]-hf[:,:,0]).mean(),0.0)\n    return expected_cap(current,upper,np.concatenate([anchor[None],x]),np.r_[0.60,np.full(len(hf),0.40/len(hf))])')])

record(B,W,35,'负荷实际减预测六日均负（−3.45至−17.32），DA六日约−36.06至−41.03已在原策略校准；负荷原锚点未校准；新增负荷日均残差中位数50%的锚点修正，情景随该锚点移动且保留原残差幅度，兼顾持续方向和23.25的小时波动。',edits=[('anchor = current.copy()','anchor = current.copy()\n    anchor[:,0] = np.maximum(anchor[:,0]+0.50*np.median(r[:,:,0].mean(axis=1)),0.0)')])

record(B,W,36,'LT实际减预测六日均负（−0.35至−1.57），总体−0.879；负荷及DA日均误差双向而均偏近零；将原中心LT均差系数0.75提高至0.90，其余去均值联合情景不变，以小幅加强反复LT高估的校准，不外推变化斜率。',edits=[('np.array([0.0, 0.75, 0.0])','np.array([0.0, 0.90, 0.0])')])

record(B,W,37,'负荷实际减预测六日0.11—1.09，LT1.69—2.07，DA−25.89至−33.92，均为各自一致方向；从固定策略加入随样本长度收缩的均差中心，负荷/LT/DA系数0.5/1.0/0.8，再以35%权重加入缩幅去均值残差；保留DA小时25.49波动，不把六日均差当确定值。',body='''
r = ha-hf
mu = r.mean(axis=(0,1))
gain = len(hf)/(len(hf)+2.0)
center = current+gain*mu*np.array([0.5,1.0,0.8])
center[:,0] = np.maximum(center[:,0],0.0)
x = center[None]+(r-mu)*np.array([0.5,0.5,0.65])
x[:,:,0] = np.maximum(x[:,:,0],0.0)
return expected_cap(current,upper,np.concatenate([center[None],x]),np.r_[0.65,np.full(len(hf),0.35/len(hf))])
''')

record(B,W,38,'负荷实际减预测六日15.48—16.55、小时标准差1.847，日比率1.0920—1.0971；DA虽各日负但小时标准差178.99，精确方向幅度较不确定；仅将原中心负荷均差系数0.60升到0.90，价格与联合情景保持不变，加强明确的负荷低估校准。',edits=[('mu*np.array([0.60,0.75,0.20])','mu*np.array([0.90,0.75,0.20])')])

record(B,W,39,'负荷总体均差−0.070近零，DA日均正负交替；LT六日实际减预测1.10—1.84稳定为正，原65%预测锚点未修正；把锚点LT增加原始历史均差65%，保留原情景及负荷/DA处理，温和回应LT低估。',edits=[('return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[0.65,np.full(len(hf),0.35/len(hf))])','anchor = current.copy()\n    anchor[:,1] += 0.65*(ha[:,:,1]-hf[:,:,1]).mean()\n    return expected_cap(current,upper,np.concatenate([anchor[None],x]),np.r_[0.65,np.full(len(hf),0.35/len(hf))])')])

record(B,W,40,'负荷实际减预测六日−2.68至−3.45，日比率0.9827—0.9854稳定；LT六日亦负、原模型已校准，DA波动很大；原负荷中心系数为0，改为均差的80%，保留原联合离差，避免把反复负荷高估完全消去。',edits=[('center[:,0]+0.0*mu[0]','center[:,0]+0.8*mu[0]')])

record(B,W,41,'负荷六日日均比率0.9289—0.9319、逐时比率标准差0.0051，实际减预测−13.17至−14.33；已有加性95%负荷校准；将该中心改为95%的历史平均比例偏差校准，保留价格和加性离差情景，让中心修正随当前小时负荷规模变化，短窗比例稳定仍非未来保证。',edits=[('center[:,0] = np.maximum(center[:,0]+0.95*mu[0],0.0)','center[:,0] = np.maximum(center[:,0]*(1.0+0.95*(safe_ratio(ha[:,:,0],hf[:,:,0])-1.0).mean()),0.0)')])

record(B,W,42,'LT实际减预测六日2.06—2.53、小时标准差0.856，负荷均差0.876但日均双向，DA均差0.311近零且MAE23.70；从固定策略建立LT80%、负荷25%均差校准中心，以35%权重纳入缩幅去均值联合情景，DA只表征波动，不根据单日正负校准方向。',body='''
r = ha-hf
mu = r.mean(axis=(0,1))
center = current+mu*np.array([0.25,0.80,0.0])
center[:,0] = np.maximum(center[:,0],0.0)
x = center[None]+(r-mu)*np.array([0.8,0.5,0.65])
x[:,:,0] = np.maximum(x[:,:,0],0.0)
return expected_cap(current,upper,np.concatenate([center[None],x]),np.r_[0.65,np.full(len(hf),0.35/len(hf))])
''')

record(B,W,43,'负荷小时标准差37.29、日均残差−4.02至20.73，原策略已用日均中位数；DA日均−44.11至16.92且小时标准差170.19，均差方向置信有限；将DA中心均差系数1.0降到0.50并保留样本收缩，联合情景波动和负荷稳健中心保留。',edits=[('gain*mu[None,:]*np.array([1.0,0.0,1.0])','gain*mu[None,:]*np.array([1.0,0.0,0.50])')])

record(B,W,44,'负荷日均残差六日−13.44至−16.55，LT六日皆负，原中心已做相应修正；DA日均−86.30至53.18、小时标准差185.41且方向混合；保持中心和权重，仅将去均值DA情景幅度0.70降到0.55，减弱六个日期中大幅波动的直接复用。',edits=[('np.array([1.0,1.0,0.7])','np.array([1.0,1.0,0.55])')])

record(B,W,45,'DA日均误差前五日5.15—35.04而末日−75.02，小时标准差197.06；负荷均差很小、LT六日稳定负且已有校准；保留DA零均值设定，将DA去均值残差幅度0.80降到0.60，降低少数大幅日期对内部情景的影响，不外推末日反转。',edits=[('np.array([0.85,0.75,0.8])','np.array([0.85,0.75,0.60])')])

record(B,W,46,'DA实际减预测六日均负（−20.19至−35.68），负荷日均双向且小时标准差33.28，LT近零均差；保留负荷去均值及日等权情景，仅把DA锚点均差系数0.75提高到0.90，进一步响应连续DA高估，仍保留场景分散。',edits=[('anchor[:,2] += 0.75*mu[2]','anchor[:,2] += 0.90*mu[2]')])

record(B,W,47,'负荷实际减预测六日6.15—22.97、LT1.97—3.45均正，DA多数日约−13但有−84.61和33.16，波动大；从固定策略改用65%负荷日均中位数、80%LT均差及15%DA日均中位数校准中心，以40%权重加入缩幅去均值联合情景；用收缩和中位数控制六日样本不确定性。',body='''
r = ha-hf
mu = r.mean(axis=(0,1))
center = current.copy()
center[:,0] = np.maximum(center[:,0]+0.65*np.median(r[:,:,0].mean(axis=1)),0.0)
center[:,1] += 0.80*mu[1]
center[:,2] += 0.15*np.median(r[:,:,2].mean(axis=1))
x = center[None]+(r-mu)*np.array([0.85,0.65,0.60])
x[:,:,0] = np.maximum(x[:,:,0],0.0)
return expected_cap(current,upper,np.concatenate([center[None],x]),np.r_[0.60,np.full(len(hf),0.40/len(hf))])
''')

record(B,W,48,'LT实际减预测六日1.31—1.53稳定正，负荷和DA日均方向混合；仅把LT中心样本收缩分母附加项1.0改为0.5，负荷仍用原增益，保留联合离差；更充分反映反复LT低估而不加强不稳定的负荷/DA方向判断。',edits=[('center[:,1] += gain*mu[1]','center[:,1] += len(hf)/(len(hf)+0.5)*mu[1]')])

record(B,W,49,'负荷日均比率0.9346—0.9373、LT实际减预测2.78—3.03均稳定，DA六日为小幅负；原负荷95%及DA中位数校准保留，仅将LT中心均差系数0.90改为1.0，完整纳入重复的小幅LT低估，不扩张残差波动。',edits=[('center[:,1] += 0.9*mu[1]','center[:,1] += 1.0*mu[1]')])

record(B,W,50,'负荷均差0.003、LT0.021均近零，DA六日五日为负（整体−4.719）但小时标准差24.392；从固定策略增加30%的DA均差校准，75%权重留在校准中心，25%纳入缩幅去均值联合情景；不校正微弱负荷/LT均差，DA方向只作轻度修正。',body='''
r = ha-hf
mu = r.mean(axis=(0,1))
center = current.copy()
center[:,2] += 0.30*mu[2]
x = center[None]+(r-mu)*np.array([0.35,0.35,0.55])
x[:,:,0] = np.maximum(x[:,:,0],0.0)
return expected_cap(current,upper,np.concatenate([center[None],x]),np.r_[0.75,np.full(len(hf),0.25/len(hf))])
''')
