"""Kov: week 33 with-attribution, explicit one-proposal case decisions."""
from record_fourteen_day_proposals import record

B = 'with_attribution'
W = 33

record(B,W,1,'负荷比例六日0.9429—0.9437且离散0.0046，固定负荷贡献379350元、当前输入敏感性43881元；稳定负偏支持把负荷整体与分块中心系数由0.20/0.60提高至0.30/0.70，保留残差和价格模型；六日不保证持续，归因不当部署后悔值。',edits=[('+.20*np.median(r.mean(axis=1))+.60*np.repeat','+.30*np.median(r.mean(axis=1))+.70*np.repeat')])
record(B,W,2,'负荷比例六日1.0763—1.1012、小时离散0.0392，固定负荷贡献54497元；当前负荷敏感性−71977元不能独立证明过校准。保留正向分块中心，将中心化负荷残差系数0.45降至0.30以减少小时噪声，价格结构不变；短窗口不能确认未来波动。',edits=[('+.45*(r-r.mean(axis=0))','+.30*(r-r.mean(axis=0))')])
record(B,W,3,'负荷比例六日0.9007—0.9564、小时离散0.1244，固定负荷贡献638544元，当前178011元；大离散下将负荷分块日均中心改为跨日中位数，保留0.95校准幅度和联合残差。末两日走低不足以外推趋势，日前分块正负差异模型保留。',edits=[('np.clip(safe_ratio(ha[:,:,0].reshape(n,4,6).sum(axis=2),hf[:,:,0].reshape(n,4,6).sum(axis=2)),.60,1.40)-1).mean(axis=0)','np.clip(safe_ratio(ha[:,:,0].reshape(n,4,6).sum(axis=2),hf[:,:,0].reshape(n,4,6).sum(axis=2)),.60,1.40)-1),axis=0)'),('block = np.repeat((np.clip','block = np.repeat(np.median((np.clip')])
record(B,W,4,'固定策略下负荷比例六日均高于1，范围1.0084—1.0236、小时离散0.0378，固定负荷贡献47151元高于日前6285元；改用温和正向分块中位数负荷中心和0.65联合负荷残差，校准随历史长度收缩；日前误差正负混合且单日14.69元，不据此增加价格中心。',body='''
n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.8,1.2)-1
center = .60*n/(n+2.)*np.repeat(np.median(r.reshape(n,4,6).mean(axis=2),axis=0),6)
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+center+.65*(r-r.mean(axis=0))))
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+center))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])
''')
record(B,W,5,'负荷比例接近1但末日0.9894，日前日误差−14.81至4.83且符号混合，长期价约+1.5至+2.0；当前日前敏感性6285元、负荷20726元。仅将日前分块中心0.80降至0.45，保留已有关联负荷波动与长期价中心；负荷末日单次变化不当新趋势。',edits=[('out[:,2] += .80*n/(n+2.)','out[:,2] += .45*n/(n+2.)')])
record(B,W,6,'负荷比例0.9989—1.0027接近中性，日前日误差−61.01至28.37交替，当前日前输入敏感性139638元；将日前分块跨日均值改为中位数，削弱两日大负残差对中心的影响，保留完整中心化残差；不由敏感性推断可达收益。',edits=[('block = np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)','block = np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])
record(B,W,7,'负荷比例0.9313—0.9416持续偏低；日前六小时块误差27.81/−9.36/−42.07/−38.99，当前日前敏感性108673元。保留负荷校准，仅把锚点日前标量中心改为分块跨日中位数中心，避免全日同方向平移；当前负荷负贡献不用于削减校准，分块样本仍少。',edits=[('anchor[:,2] += .55*np.median(e.mean(axis=1))','anchor[:,2] += .55*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])
record(B,W,8,'负荷比例六日0.9191—0.9306且同向，固定负荷贡献509657元、当前80230元；将负荷中心历史伪样本0.50降为0.25，更快吸收稳定负偏，保留中位数和0.45波动；日前正偏虽稳定但当前敏感性仅795元，保留原价格模型，未来延续未知。',edits=[('n/(n+.50)','n/(n+.25)')])
record(B,W,9,'负荷比例0.9988—1.0021近中性，日前六日五负一正且四块均负，当前日前敏感性194772元；将收缩的日前分块中位中心系数0.50升至0.70，保留0.70残差及原预测锚点；−101.57单日大误差不外推，使用中位数防其主导。',edits=[('+.50*n/(n+2.)*np.repeat','+.70*n/(n+2.)*np.repeat')])
record(B,W,10,'日前日误差六日−35.01至−33.33、各块−35.75至−33.18，近似统一负偏；当前日前敏感性19269元、负荷48206元。把日前0.90分块中心改为0.60分块加0.30全局均值，同总强度增加共享信息，保留负荷及残差；六日不足以确认长期结构。',edits=[('+.90*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)','+.60*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)+.30*e.mean()')])
record(B,W,11,'负荷小时比例离散0.2332，保留原加法负荷不扩大比率；日前六日均正22.29—41.81、四块均正，固定日前贡献8019元而现策略未校准价格。增加0.65乘历史收缩的日前日均中位中心，保留负荷联合波动；当前敏感性8278元不是可达收益，短窗未支持更细价格拟合。',edits=[('    return expected_cap','    out[:,:,2] += .65*n/(n+2.)*np.median((ha[:,:,2]-hf[:,:,2]).mean(axis=1))\n    return expected_cap')])
record(B,W,12,'负荷日均残差12.71降到−4.99后回6.71，小时比例离散0.1496，当前负荷敏感性160652元；将加法负荷分块中心由均值改为跨日中位数，避免首日正偏主导小幅中心，保留0.90波动；日前符号混合不追加方向判断。',edits=[('b = np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)','b = np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)')])
record(B,W,13,'日前六日五负一正，日均−92.10至10.05，四块−84.18至−2.63，当前日前敏感性194668元；保留整体负向校准和残差，将0.50分块中心改为跨日中位数以缓和极端负日影响；负荷比例约1不扩大负荷中心，六日不足判定异常永久性。',edits=[('.50*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)','.50*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])
record(B,W,14,'负荷前四日比例0.9812—0.9840、后两日0.9979/1.0029，负偏出现减弱；当前负荷敏感性18862元。把情景及锚点的0.75全窗负荷中心改为0.50全窗加0.25最近至多三日中心，有限响应已有变化而不外推趋势，日前正负分块结构保留。',edits=[('+.75*r.mean()','+.50*r.mean()+.25*r[-min(n,3):].mean()')])
record(B,W,15,'日前日均六日全负−16.96至−3.18，四块同负，固定日前贡献17526元、当前14900元；原0.05全局价格中心过于接近零，改为0.55乘历史收缩的日均中位数，保留0.35联合残差。负荷比例噪声0.1266且加法符号混合，不据负荷归因强行加大方向。',edits=[('+.05*e.mean()','+.55*n/(n+2.)*np.median(e.mean(axis=1))')])
record(B,W,16,'负荷比例1.0925—1.0972稳定偏高，当前负荷负贡献不能证明应取消校准；日前单日−115.25而其他−17.01至23.76，当前日前敏感性158823元。仅把日前分块均值中心替换为跨日中位数，保留残差及正向负荷中心；极端单日不外推。',edits=[('.50*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)','.50*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])
record(B,W,17,'负荷日均残差−2.27至10.53反复变号、比例离散0.1539，四块负荷中心也有正负，当前负荷敏感性171480元；将加法负荷中心0.65降至0.40并保留完整波动，减少稀少日样本对方向中心的影响；保留已有稳定长期价正偏校准，归因非实际后悔值。',edits=[('+.65*n/(n+2.)*np.repeat(np.median(d.reshape','+.40*n/(n+2.)*np.repeat(np.median(d.reshape')])
record(B,W,18,'负荷加法日误差六日全负−18.93至−6.64，比例离散0.1818故继续使用加法，当前负荷敏感性315861元；负荷分块中位中心系数0.65提高至0.85，保留0.85联合波动和价格模型；比例偶尔超过1不推断整体反转，未来偏差未知。',edits=[('+.65*np.repeat(np.median(d.reshape','+.85*np.repeat(np.median(d.reshape')])
record(B,W,19,'长期价六日日均实际减预测2.61—3.25，各块2.50—3.43，当前长期价敏感性2406元；将该稳定正偏的收缩中位中心系数0.75提高至1.00，其余负荷波动及日前混合误差模型不变；仅六日不支持小时级长期价模型。',edits=[('out[:,:,1] += .75*n/(n+2.)','out[:,:,1] += 1.00*n/(n+2.)')])
record(B,W,20,'负荷日误差与日前日误差均反复变号，日前最近三日6.05/5.29/−8.43，当前日前敏感性7916元；把日前0.20最近三日均值项改为0.20全窗均值，减少最近两正日权重，保留分块差异与联合波动；无证据确认持续的近期方向。',edits=[('+.20*e[-min(n,3):].mean()','+.20*e.mean()')])
record(B,W,21,'固定策略下日前六日日均−27.12至−24.05，四块−26.51至−25.32，日前贡献17083元；负荷比例0.9991—1.0037近中性但负荷贡献17739元。增加0.85历史收缩的日前日均中位中心及0.65中心化负荷残差，不添加负荷方向中心；六日不保证持续。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.9,1.1)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.65*(r-r.mean(axis=0))))
shift = .85*n/(n+1.)*np.median((ha[:,:,2]-hf[:,:,2]).mean(axis=1))
out[:,:,2] += shift
anchor = current.copy()
anchor[:,2] += shift
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])
''')
record(B,W,22,'负荷比例六日0.9788—0.9794、日误差−4.11至−3.82，固定负荷贡献130626元、当前96217元；把加法负荷分块中心0.20提高至0.85并同样校准锚点，保留历史收缩和0.95波动。日前末块+69.31与前块负向复杂，暂保留原价格结构；未来稳定性未知。',edits=[('+.20*n/(n+2.)*b','+.85*n/(n+2.)*b'),('    anchor[:,2] += shift','    anchor[:,0] = np.maximum(0,current[:,0]+.85*n/(n+2.)*b)\n    anchor[:,2] += shift')])
record(B,W,23,'负荷日误差−4.29至−3.00、比例0.9782—0.9836稳定负偏，固定负荷贡献108939元、当前10423元；将情景与锚点全局负荷中心0.50增至0.60，分块0.40不变，吸收持续偏差；末两日敏感性为负不等于过校准，价格正偏原模型保留。',edits=[('+.50*d.mean()','+.60*d.mean()')])
record(B,W,24,'日前六日日均全负−37.60至−5.62、块均值−23.88至−15.99，当前日前敏感性46598元；情景和锚点0.75分块中心改为0.35分块加0.40日均中位中心，保留总强度并减少分块均值噪声；负荷稳定正偏保留，负的负荷敏感性不用于否定校准。',edits=[('.75*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)','.35*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)+.40*np.median(e.mean(axis=1))')])
record(B,W,25,'负荷日误差2.90—3.85稳定，现有加法中心保留；长期价六日0.89—1.96全正且固定贡献1494元、当前1565元，现有模型未校准长期价。为情景和锚点加入0.65历史收缩的长期价日均中位偏移，保留日前模型；样本有限不拟合小时形状。',edits=[('    anchor = current.copy()','    long_shift = .65*n/(n+2.)*np.median((ha[:,:,1]-hf[:,:,1]).mean(axis=1))\n    out[:,:,1] += long_shift\n    anchor = current.copy()\n    anchor[:,1] += long_shift')])
record(B,W,26,'负荷比例0.9936—0.9967持续小负偏，保持已有负荷校准；长期价日均1.07—2.69全正，当前长期价敏感性240元高于日前46元。将现有0.65历史收缩中位价格校准也用于长期价，情景及锚点同步；绝对归因小，仍用收缩而非完整价格修正。',edits=[('for j in (2,):','for j in (1,2):')])
record(B,W,27,'负荷比例0.9259—0.9289、离散0.0065而日绝对误差−15.42至−13.95，固定负荷贡献488179元；将原加法负荷中心改为当前负荷乘0.95全窗比例偏差，保留加法联合残差，使中心适应当前负荷规模；保留价格，六日不能保证同比例偏差持续。',edits=[('+.45*bd+.40*np.median(d.mean(axis=1))','+current[None,:,0]*.95*r.mean()'),('anchor[:,0] = np.maximum(0,current[:,0]+current[None,:,0]*.95*r.mean())','anchor[:,0] = np.maximum(0,current[:,0]*(1+.95*r.mean()))')])
record(B,W,28,'固定策略下负荷六日日均全正0.33—7.29且比例离散0.0405，日前六日日均全负−40.08至−18.32；固定负荷贡献91171元、日前21038元。增加收缩的0.70分块负荷中位中心及0.75残差，日前使用0.70收缩日均中位中心加0.50残差，保留同日配对；六日不保证偏差延续。',body='''
n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
center = .70*n/(n+2.)*np.repeat(np.median(r.reshape(n,4,6).mean(axis=2),axis=0),6)
e = ha[:,:,2]-hf[:,:,2]
price_center = .70*n/(n+2.)*np.median(e.mean(axis=1))
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+center+.75*(r-r.mean(axis=0))))
out[:,:,2] += price_center+.50*(e-e.mean(axis=0))
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+center))
anchor[:,2] += price_center
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])
''')
record(B,W,29,'负荷加法日误差−2.40至1.65变号、比例离散0.1139，当前负荷敏感性126506元集中于一日；改负荷分块均值中心为跨日中位数，保留完整残差和收缩，不把后3日负偏外推；价格固定贡献较小，继续原价格输入。',edits=[('b = np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)','b = np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)')])
record(B,W,30,'固定策略下日前日均−43.27至42.58、末块−40.99而首块+12.02，日前贡献128243元；负荷比例六日1.0108—1.0353同向。使用0.85日前中心化残差及0.45收缩分块中位中心，配对0.65负荷残差与0.65收缩全局比例中位中心；少量样本不外推近期正价差。',body='''
n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
center = .65*n/(n+2.)*np.median(r.mean(axis=1))
e = ha[:,:,2]-hf[:,:,2]
price_center = .45*n/(n+2.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+center+.65*(r-r.mean(axis=0))))
out[:,:,2] += price_center+.85*(e-e.mean(axis=0))
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+center))
anchor[:,2] += price_center
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])
''')
record(B,W,31,'日前首日日均−127.49而随后四日+11.20至+24.23、末日−20.56，当前日前敏感性253506元；将中心化日前残差幅度0.75降至0.55，保留日均中位中心以减少单个极端日对情景范围的影响；负荷末日+7.29不足以确认持续新偏差，负荷中位中心保留。',edits=[('shift_da+.75*((ha[:,:,2]','shift_da+.55*((ha[:,:,2]')])
record(B,W,32,'固定策略下负荷日误差2.28—4.78全正、日前−13.53至−10.42全负，固定负荷贡献35638元、日前4329元；加入0.65历史收缩的全局负荷比例中位中心及0.60负荷残差，日前加入0.70收缩日均中位中心。长期价负贡献不当过校准证据，本次先改重复误差最清晰的量与日前。',body='''
n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.8,1.2)-1
center = .65*n/(n+2.)*np.median(r.mean(axis=1))
shift = .70*n/(n+2.)*np.median((ha[:,:,2]-hf[:,:,2]).mean(axis=1))
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+center+.60*(r-r.mean(axis=0))))
out[:,:,2] += shift
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+center))
anchor[:,2] += shift
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])
''')
record(B,W,33,'固定策略下负荷比例0.9989—1.0145、离散0.0287，固定负荷贡献63710元；日前六日均正11.54—29.71、贡献14771元。加入0.75负荷中心化残差和0.55收缩分块中位中心，日前0.70收缩日均中位中心；不外推日前增长，长期价近零保持原输入。',body='''
n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.8,1.2)-1
center = .55*n/(n+2.)*np.repeat(np.median(r.reshape(n,4,6).mean(axis=2),axis=0),6)
shift = .70*n/(n+2.)*np.median((ha[:,:,2]-hf[:,:,2]).mean(axis=1))
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+center+.75*(r-r.mean(axis=0))))
out[:,:,2] += shift
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+center))
anchor[:,2] += shift
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])
''')
record(B,W,34,'日前日误差六日−39.92至−36.27、各块−38.45至−35.53，稳定负偏；固定日前贡献34228元、当前25894元。仅把收缩日前中位中心系数0.75提高至0.90；负荷高离散0.1935且末日变号继续保留稳健加法模型，不由长期价负贡献判断过校准。',edits=[('out[:,:,2] += .75*n/(n+1.)','out[:,:,2] += .90*n/(n+1.)')])
record(B,W,35,'日前四块误差−35.39/−36.44/+3.71/−18.68而六日日均均负，当前日前敏感性51558元；将锚点0.95全局日前中心改为与情景一致的0.95分块中心，避免锚点抹平午后符号差异。负荷最近两日正偏和长期价上升未足以外推趋势。',edits=[('anchor[:,2] += .95*e.mean()','anchor[:,2] += .95*b')])
record(B,W,36,'负荷比例日均0.9719—1.0664但小时离散0.1455，当前负荷敏感性274622元；原比例截断0.90—1.10压缩已见大波动，改为0.70—1.30，保留0.75残差及弱0.25收缩中心。日前正负大幅交替，原价格模型保留；宽尾不代表未来必然出现。',edits=[('safe_ratio(ha[:,:,0],hf[:,:,0]),.90,1.10','safe_ratio(ha[:,:,0],hf[:,:,0]),.70,1.30')])
record(B,W,37,'日前六日日均全负−35.01至−19.04，各块−35.25至−23.57，当前日前敏感性17500元；将0.80收缩全局日前中心改为0.60全局加0.20分块中位中心，保留总体校准而允许温和时段差异。长期价末两日反号，不贸然加入稳定价差中心。',edits=[('shift = .80*n/(n+1.)*np.median(e.mean(axis=1))','shift = n/(n+1.)*(.60*np.median(e.mean(axis=1))+.20*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6))')])
record(B,W,38,'负荷前两日比例1.0947/1.0939、后四日0.9899—1.0007，已有重复回归近中性的证据；当前负荷敏感性5523元不能视为可达利润。情景和锚点0.95全窗均值负荷中心改为0.95日均比例中位中心，降低两日旧正偏影响，保留波动与价格模型；不保证变化永久。',edits=[('+.95*r.mean()','+.95*np.median(r.mean(axis=1))')])
record(B,W,39,'负荷六日日均−5.44至−3.91且分块−3.30至−5.74，固定负荷贡献176967元、当前48502元；把0.85全局加法中心改为0.45全局加0.40分块跨日中位中心，情景锚点同步，保留总校准幅度及残差。日前稳定小负偏保持现模型，分块仅六日仍有估计误差。',edits=[('+.85*d.mean()','+.45*d.mean()+.40*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)')])
record(B,W,40,'负荷六日日误差3.09—6.87全正，分块2.32—7.41同向，当前负荷敏感性17977元；将负荷分块中位中心0.75提高至0.90，保留历史收缩和0.70残差，锚点同步。日前日误差−14.35至19.07交替，继续温和价格模型；不外推负荷正偏持续期。',edits=[('center = .75*n/(n+2.)','center = .90*n/(n+2.)')])
record(B,W,41,'固定策略下日前日误差−57.39至42.10交替、块均值−50.19至29.43，日前贡献161218元；负荷比例0.9985—1.0130弱正偏。增加0.85日前联合残差与0.45收缩分块中位中心，配对0.70负荷残差和0.35收缩全局比例中位中心，避免用单一日前方向；六日不能确认时段结构持续。',body='''
n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.8,1.2)-1
lc = .35*n/(n+2.)*np.median(r.mean(axis=1))
e = ha[:,:,2]-hf[:,:,2]
pc = .45*n/(n+2.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+lc+.70*(r-r.mean(axis=0))))
out[:,:,2] += pc+.85*(e-e.mean(axis=0))
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+lc))
anchor[:,2] += pc
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])
''')
record(B,W,42,'固定负荷贡献192750元，负荷日误差−1.95至12.87、比例离散0.1282；日前六日−28.02至−26.26，长期价2.10—2.33均稳定。采用0.90加法负荷残差及0.35收缩分块中位中心，日前0.85收缩中位校准、长期价0.65收缩中位校准；保持同日负荷场景且不推定比例正偏持续。',body='''
n = len(hf)
e = ha-hf
d = e[:,:,0]
lc = .35*n/(n+2.)*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)
pc = .85*n/(n+1.)*np.median(e[:,:,2].mean(axis=1))
zc = .65*n/(n+2.)*np.median(e[:,:,1].mean(axis=1))
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]+lc+.90*(d-d.mean(axis=0)))
out[:,:,1] += zc
out[:,:,2] += pc
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]+lc)
anchor[:,1] += zc
anchor[:,2] += pc
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])
''')
record(B,W,43,'日前前四日负误差、末两日+28.77/+24.75，当前日前敏感性263872元且存在大交互；将情景及锚点的日前中位混合中心乘n/(n+2)收缩，保留完整联合残差。负荷比例接近1继续原小中心，避免仅两正日就反转价格方向；敏感性不当部署后悔值。',edits=[('+.15*np.median(e.mean(axis=1))+.55*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)','+n/(n+2.)*(.15*np.median(e.mean(axis=1))+.55*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6))'),('anchor[:,2] += .15*np.median(e.mean(axis=1))+.55*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)','anchor[:,2] += n/(n+2.)*(.15*np.median(e.mean(axis=1))+.55*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6))')])
record(B,W,44,'负荷比例0.9989—1.0023近中性，维持原0.75波动；日前日误差1.91—3.95、长期价1.55—1.97均正，当前日前敏感性2243元。为两种价格加入0.60历史收缩的日均中位中心并同步锚点，负的长期价敏感性不当撤销预测偏差的证据；幅度小且不拟合小时噪声。',edits=[('    return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[3.,np.ones(n)])','    anchor = current.copy()\n    for j in (1,2):\n        shift = .60*n/(n+2.)*np.median((ha[:,:,j]-hf[:,:,j]).mean(axis=1))\n        out[:,:,j] += shift\n        anchor[:,j] += shift\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[3.,np.ones(n)])')])
record(B,W,45,'日前六日日均5.83—13.61全正且四块6.26—12.21同向，当前日前敏感性6898元；把日前分块中位中心0.45提升至0.65，保留收缩及0.60波动。负荷持续小正偏原校准保留；日前有所减弱但未据此外推趋势。',edits=[('pc = .45*n/(n+2.)','pc = .65*n/(n+2.)')])
record(B,W,46,'负荷比例离散1.2732而加法日误差−5.40至13.16，保留加法负荷模型；日前五日−33.44至−25.59、末日−9.60，当前日前敏感性11513元。把情景与锚点0.80日前全局均值中心改为0.80日均中位中心，避免单日减弱主导方向幅度；末日变化是否持续未知。',edits=[('+.80*e.mean()','+.80*np.median(e.mean(axis=1))'),('anchor[:,2] += .80*e.mean()','anchor[:,2] += .80*np.median(e.mean(axis=1))')])
record(B,W,47,'负荷日均误差−5.23至6.85、最后两日负向且比例离散0.1146，当前负荷敏感性134051元；情景负荷中心由0.70分块+0.30全局、锚点0.65分块+0.30全局，统一为0.45分块+0.20全局，保留0.95联合残差。减少六日弱中心影响，不把末日当永久转折；日前强分块差异保留。',edits=[('+.70*b_load+.30*load_error.mean()','+.45*b_load+.20*load_error.mean()'),('+.65*b_load+.30*load_error.mean()','+.45*b_load+.20*load_error.mean()')])
record(B,W,48,'日前四块误差+63.23/−45.79/−38.21/+11.29，日误差−83.88至36.44，当前日前敏感性187067元；情景和锚点价格中心从0.45全局中位+0.35分块均值改为0.20全局中位+0.60分块中位，更保留时段方向并缓和极端日；保留0.85联合残差，六日不能确认长期形状。',edits=[('.45*np.median(e.mean(axis=1))+.35*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)','.20*np.median(e.mean(axis=1))+.60*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])
record(B,W,49,'负荷比例0.9342—0.9392稳定，当前负荷−13366元敏感性不意味着校准过度；日前日误差−40.02至51.95、分块一负三正，当前日前敏感性215036元。仅把日前0.45分块均值中心改为跨日中位中心，保留负荷校准及价格残差，缓和极端日对中心的影响；不由该诊断预测部署收益。',edits=[('.45*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)','.45*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])
record(B,W,50,'长期价六日日均2.27—2.50、四块2.15—2.52稳定正偏，负荷比例0.9973—1.0020且日前误差约零；当前长期价敏感性208元很小。情景和锚点长期价中心系数0.80升至0.95，保留历史收缩；不因固定长期价负贡献推断过校准，价格校准改动幅度有限。',edits=[('.80*n/(n+2.)*np.median(z.mean(axis=1))','.95*n/(n+2.)*np.median(z.mean(axis=1))')])
