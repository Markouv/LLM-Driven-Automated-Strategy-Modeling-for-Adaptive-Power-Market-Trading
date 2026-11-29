"""Kov: week 51 explicit per-case proposals, with attribution. No scoring or search."""
from record_fourteen_day_proposals import record

BRANCH = 'with_attribution'
WEEK = 51

record(BRANCH,WEEK,1,
 '负荷均偏差仅0.44MW而MAE19.12MW，六日日均误差正负交替；固定负荷贡献86410元，当前输入敏感性63082元且六日均正，实际缺额与超额成本并存；将负荷中心化残差幅度由0.20升至0.55，保留原分块中心与价格校准，使离散负荷进入内部情景。六日不证明未来分布持续，系显式温和扩展而非收益搜索。',
 edits=[('1+.20*(r-r.mean(axis=0))','1+.55*(r-r.mean(axis=0))')])

record(BRANCH,WEEK,2,
 '负荷日均误差从10.09到−10.44MW变化，晚间块六日均正而前三块正负混合；固定/当前负荷贡献92884/51400元，实际缺额97136元；把块总量比率跨日均值改为中位数，保留逐小时离散情景，减轻末日前三块极端负残差对中心的牵引，不把最后一天推断成趋势。',
 edits=[("(safe_ratio(ha[:,:,0].reshape(n,4,6).sum(axis=2),hf[:,:,0].reshape(n,4,6).sum(axis=2))-1).mean(axis=0)","np.median(safe_ratio(ha[:,:,0].reshape(n,4,6).sum(axis=2),hf[:,:,0].reshape(n,4,6).sum(axis=2))-1,axis=0)")])

record(BRANCH,WEEK,3,
 '日前实际减预测六日均为−33.80至−42.98元，四块平均均负；固定日前贡献114191元，当前21172元但逐日可负，不能视为部署后悔值；日前中心由0.65全日与0.35分块改为0.85全日与0.15分块，强化重复的共同负偏差并收缩局部形状，残差与负荷保持原设定。',
 edits=[('.65*np.median(e[:,:,2].mean(axis=1))+.35*np.repeat','.85*np.median(e[:,:,2].mean(axis=1))+.15*np.repeat')])

record(BRANCH,WEEK,4,
 '日前MAE108.17元远高于24.60元平均高估，日均实际减预测在−69.06至18.45间变号；固定/当前日前贡献455900/338323元且当前六日均正；将日前中心化残差幅度0.85改为1.00，完整保留观测日内波动的内部联合情景，沿用收缩中心而不外推固定负偏差。该改动不宣称可获得反事实贡献。',
 edits=[('out[:,:,2] += .85*(e-e.mean(axis=0))','out[:,:,2] += 1.00*(e-e.mean(axis=0))')])

record(BRANCH,WEEK,5,
 '日前日均误差−64.64、8.85、−13.25、−3.29、−39.30、28.07元，块形状也反复变号，MAE105.99元；当前日前贡献229495元且六日均正；撤去旧0.35/0.25/0.55/0.90分块差异权重，改为0.50且随历史长度收缩的全日中位中心，保留完整联合残差以表达大波动；六日不足以确立稳定时段系数。',
 edits=[('np.repeat(np.array([.35,.25,.55,.90]),6)*n/(n+2.)*np.repeat(np.median(e[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6)','.50*n/(n+2.)*np.median(e[:,:,2].mean(axis=1))')])

record(BRANCH,WEEK,6,
 '负荷六日日均实际减预测稳定在−11.21至−13.84MW，四块均值−11.79至−12.94MW；原校准按全日平均比率作用于不同负荷时段。固定负荷贡献88609元，当前10845元伴逐日负值，这不直接证明过度校准；将负荷中心改为每日MW残差均值的跨日中位数加法，匹配稳定绝对偏移，保留日前大波动建模。',
 edits=[('out[:,:,0] = np.maximum(0,current[None,:,0]*(1+1.00*np.median(r.mean(axis=1))))','out[:,:,0] = np.maximum(0,current[None,:,0]+np.median((ha[:,:,0]-hf[:,:,0]).mean(axis=1)))')])

record(BRANCH,WEEK,7,
 '负荷MAE16.97MW而均偏差−1.78MW，第一块前五日正但第六日−26.5MW，其他块亦变号；当前负荷敏感性50513元且实际缺额70859元，支持保留离散情景但不保证中心形状持续；分块中心样本收缩分母由n+2改为n+4，维持0.90残差幅度，减少短窗口中心估计对单日反转的依赖。',
 edits=[('center = .65*n/(n+2.)','center = .65*n/(n+4.)')])

record(BRANCH,WEEK,8,
 '负荷六日实际减预测−13.72至−15.95MW，24个日块均为负且幅度接近；固定负荷贡献95275元，当前负值−7143元属于有背景校准的输入反事实，不作为反校准依据；将中心从分块比例改为0.70分块与0.30全日的绝对MW残差中位数再换算当前负荷比例，以匹配稳定加性偏移，保留原日前校准及0.25负荷离散项。',
 edits=[('center = np.repeat(np.median(np.clip(safe_ratio(ha[:,:,0].reshape(n,4,6).sum(axis=2),hf[:,:,0].reshape(n,4,6).sum(axis=2)),.70,1.30)-1,axis=0),6)*1.00\n    center = .85*center+.15*1.00*np.median(r,axis=0)', 'load_error = ha[:,:,0]-hf[:,:,0]\n    offset = .70*np.repeat(np.median(load_error.reshape(n,4,6).mean(axis=2),axis=0),6)+.30*np.median(load_error.mean(axis=1))\n    center = offset/np.maximum(current[:,0],1.)')])

record(BRANCH,WEEK,9,
 '负荷实际减预测六日均正0.70至1.77MW，日前亦六日正4.74至10.62元但MAE22.13元；固定负荷/日前贡献4847/7566元，长协负贡献集中首日并非可反向操作信号；从固定策略加入0.85收缩负荷加性中心和0.65收缩日前全日中心、0.50日前中心化残差，保留长协预测，避免由六日局部噪声拟合逐小时中心。',
 body='''n = len(hf)
e = ha-hf
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]+.85*n/(n+2.)*np.median(e[:,:,0].mean(axis=1)))
anchor[:,2] += .65*n/(n+2.)*np.median(e[:,:,2].mean(axis=1))
out = np.repeat(anchor[None],n,axis=0)
out[:,:,2] += .50*(e[:,:,2]-e[:,:,2].mean(axis=0))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')

record(BRANCH,WEEK,10,
 '日前实际减预测六日−27.65至−41.58元，所有日块均负但时段幅度差异不稳；固定日前贡献76139元，当前16871元含正负交互；将日前中心从0.65分块+0.35总均值改为0.25分块+0.75日均误差中位数，保留0.80随机离散项和原负荷校准，集中表达重复的全日负偏差而非不稳定时段形状。',
 edits=[('.65*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)+.35*e.mean()','.25*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)+.75*np.median(e.mean(axis=1))')])

record(BRANCH,WEEK,11,
 '负荷六日实际减预测均负−0.39至−0.88MW，四块平均均负且仅−0.53至−0.97MW；固定/当前负荷贡献5360/1609元，当前逐日有一项负值并不识别过度校准；负荷中心由0.25分块+0.75全日改为0.10分块+0.90全日，收缩较弱的局部形状并保留绝对误差情景与原价格处理，六日证据仅支持小共同偏移。',
 edits=[('center = .25*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)+.75*np.median(d.mean(axis=1))','center = .10*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)+.90*np.median(d.mean(axis=1))')])

record(BRANCH,WEEK,12,
 '负荷均偏差0.06MW但MAE16.71MW，日均及各块正负反复，未出现一致近期方向；当前负荷/日前敏感性51591/286332元，日前大波动仍主导；负荷中心去掉最近三天中位数额外一半权重，改为全部可用日分块中位数，保留离散情景与日前处理，不把最后三日时段偶然值作为已证实变化。',
 edits=[('b = np.repeat(.50*np.median(d.reshape(n,4,6).mean(axis=2),axis=0)+.50*np.median(d[-min(n,3):].reshape(min(n,3),4,6).mean(axis=2),axis=0),6)','b = np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)')])

record(BRANCH,WEEK,13,
 '负荷六日日均实际减预测均负，除首日−3.59外其余−17.05至−23.14MW，四块均负；固定/当前负荷贡献150793/83297元且当前六日均正。提高负荷加性全日中心系数0.75至0.90并将收缩分母n+2改为n+1，保留0.70残差与原日前中心，表示重复负偏移但不据六日假定其长期持续。',
 edits=[('current[:,0]+.75*n/(n+2.)*np.median(e[:,:,0].mean(axis=1))','current[:,0]+.90*n/(n+1.)*np.median(e[:,:,0].mean(axis=1))')])

record(BRANCH,WEEK,14,
 '负荷实际减预测六日稳定3.29至3.62MW，分块均值3.05至3.96MW；当前负荷贡献−10814元是固定校准背景的输入敏感性，不能证明应倒转已知偏差；把原负荷全日比例修正改成全日日均MW残差中位数加法，保留n/(n+1)收缩和日前校准，避免低负荷时段比率对整个日型的放大。',
 edits=[('current[:,0]*(1+n/(n+1.)*np.median(r.mean(axis=1)))','current[:,0]+n/(n+1.)*np.median((ha[:,:,0]-hf[:,:,0]).mean(axis=1))')])

record(BRANCH,WEEK,15,
 '日前MAE145.15元而平均高估23.36元，日均误差五负一正；当前日前输入贡献325801元且六日均正，远高于当前负荷11617元。日前中心化情景幅度0.65改为1.00，保留已有收缩价格中心及稳定负荷中心，增加对观测大幅随机误差的表达。六日不能确保未来波动幅度相同，也不把反事实贡献等同可实现利润。',
 edits=[('out[:,:,2] += .65*(e-e.mean(axis=0))','out[:,:,2] += 1.00*(e-e.mean(axis=0))')])

record(BRANCH,WEEK,16,
 '负荷六日日均实际减预测2.94至12.16MW均正，第三块六日8.8至21.1MW均正而第二块含明显负值；当前负荷贡献31046元，实际缺额58991元。将全日比例负荷中心改为0.50全日加0.50分块MW残差中位数，仍乘0.75与样本收缩，允许重复的下午偏差和全日偏差共同进入中心，保留原离散情景；六日局部形状仍有不确定性。',
 edits=[('current[:,0]*(1+.75*n/(n+2.)*np.median(r.mean(axis=1)))','current[:,0]+.75*n/(n+2.)*(.50*np.median((ha[:,:,0]-hf[:,:,0]).mean(axis=1))+.50*np.repeat(np.median((ha[:,:,0]-hf[:,:,0]).reshape(n,4,6).mean(axis=2),axis=0),6))')])

record(BRANCH,WEEK,17,
 '日前MAE121.22元，第三、第四块各五日负残差，前两块多次变号；当前日前贡献287461元且六日均正。日前中心分块/全日权重由0.60/0.40改为0.75/0.25，保留n/(n+1)收缩与完整残差情景，使后半日重复负偏差得到局部表达而不扩大整体校准总强度；仅六日不能断言这种时段差异持续。',
 edits=[('(.60*np.repeat(np.median(e[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6)+.40*np.median(e[:,:,2].mean(axis=1)))','(.75*np.repeat(np.median(e[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6)+.25*np.median(e[:,:,2].mean(axis=1)))')])

record(BRANCH,WEEK,18,
 '日前六日日均实际减预测五负一正且第一块五负一正，当前日前贡献201901元；旧联合情景已经使用收缩价格中心，但权重2的锚点仍保留未校准日前预测。为锚点补加相同center，令锚点表示情景共同中心而非额外原始价格点，保留负荷处理及0.90日前离散项；不把当前负负荷敏感性解释为应反校准。',
 edits=[('anchor = current.copy()','anchor = current.copy()\n    anchor[:,2] += center')])

record(BRANCH,WEEK,19,
 '负荷六日日均实际减预测−3.60至−4.40MW且全部日块为负，绝对偏移稳定；固定/当前负荷贡献28593/4325元，日前仍为主要不确定性。将lc由分块负荷比率改为0.75全日+0.25分块的MW残差中位数再除当前负荷，保留n/(n+0.25)、负荷离散项和全部价格情景；该修改依据加性误差形态而非负敏感性符号。',
 edits=[('lc = 1.00*n/(n+.25)*np.repeat(np.median(safe_ratio(ha[:,:,0].reshape(n,4,6).sum(axis=2),hf[:,:,0].reshape(n,4,6).sum(axis=2))-1,axis=0),6)','ld = ha[:,:,0]-hf[:,:,0]\n    lc = n/(n+.25)*(.75*np.median(ld.mean(axis=1))+.25*np.repeat(np.median(ld.reshape(n,4,6).mean(axis=2),axis=0),6))/np.maximum(current[:,0],1.)')])

record(BRANCH,WEEK,20,
 '日前实际减预测前三日负、后三日正，均偏差1.61元而MAE18.89元，难以把全期块均值看作稳定偏差；当前日前贡献19928元，负荷55108元。仅为日前0.25分块+0.20全日中心增加n/(n+3)样本收缩，完整残差与负荷校准保留，避免短样本负中心被当成确定过程，也不把近期正值直接外推。',
 edits=[('.1e1*(e-e.mean(axis=0))+.25*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)+.20*e.mean()','.1e1*(e-e.mean(axis=0))+n/(n+3.)*(.25*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)+.20*e.mean())')])

record(BRANCH,WEEK,21,
 '日前MAE109.19元而均偏差14.04元，日均实际减预测由−69.21到24.03变号；当前日前贡献243143元但不识别持久平均偏差。把shift的全日/分块系数0.75/0.20降为0.40/0.15，保留完整联合残差与原长协校准，让已有高离散情景表达不确定性，避免短样本全日中心过强；该幅度为本案显式设计而非收益筛选。',
 edits=[('(.75*np.median(price_error.mean(axis=1))+.20*np.repeat','(.40*np.median(price_error.mean(axis=1))+.15*np.repeat')])

record(BRANCH,WEEK,22,
 '负荷实际减预测六日均负−2.92至−13.20MW，MAE22.90MW说明同时有大离散；固定负荷贡献126818元显著大于日前13765元，实际超额57297元。由固定策略加入0.80且随n/(n+2)收缩的全日MW残差中位中心、0.90中心化负荷情景，保留未改价格及权重1中心锚点；不根据成本单向压低全部情景，六日亦不证明负偏移持续。',
 body='''n = len(hf)
d = ha[:,:,0]-hf[:,:,0]
center = .80*n/(n+2.)*np.median(d.mean(axis=1))
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]+center)
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]+center+.90*(d-d.mean(axis=0)))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[1.,np.ones(n)])''')

record(BRANCH,WEEK,23,
 '日前日均实际减预测前三日−95.04、−62.98、−46.06元，后三日0.41、6.71、33.32元，MAE129.84元；当前日前贡献332302元，六日输入敏感性不确立未来负偏差。把原混合均值与近期块中心总系数0.95降至0.60，保留完整残差及已有近期信息权重，不把首段大负残差或末段转正直接假定为持续过程。',
 edits=[('.95*n/(n+1.)*b','.60*n/(n+1.)*b')])

record(BRANCH,WEEK,24,
 '负荷均偏差−0.13MW而MAE4.91MW，日均−3.66到4.25MW正负混合；当前负荷贡献15322元且六日均正，仍需表达离散而非强共同平移。将0.95全体比率均值中心改成0.60*n/(n+3)的日均比率中位数，锚点与情景同步，保留负荷残差及主导的日前情景。六日不能支持接近全量的无收缩负荷均值校准。',
 edits=[('.95*r.mean()','.60*n/(n+3.)*np.median(r.mean(axis=1))')])

record(BRANCH,WEEK,25,
 '负荷六日日均实际减预测−0.58至−1.35MW，四块均值仅−0.76至−1.01MW，稳定小负偏移明显；固定/当前负荷贡献7410/3242元，是本案主要贡献。负荷中心从0.75全日+0.25分块改为0.90全日+0.10分块，沿用样本收缩和0.50离散项，减少弱时段差异的估计噪声；价格同号偏差处理维持原代码，不由个别负贡献反转方向。',
 edits=[('(.75*np.median(d.mean(axis=1))+.25*np.repeat','(.90*np.median(d.mean(axis=1))+.10*np.repeat')])

record(BRANCH,WEEK,26,
 '日前MAE121.12元而平均高估29.48元，六日日均从4.28到−92.69元；固定/当前日前贡献432058/346329元且当前六日均正，负荷当前1695元。日前中心化残差幅度由0.90改为1.00，保留现有0.40收缩全日与0.25形状项，使较大波动进入内部联合分布而不增大全日中心；不把反事实贡献当作可达收益。',
 edits=[('out[:,:,2] += .90*(e-e.mean(axis=0))+shape','out[:,:,2] += 1.00*(e-e.mean(axis=0))+shape')])

record(BRANCH,WEEK,27,
 '日前日均实际减预测12.59、−14.05、−4.32、25.79、0.95、−43.90元，MAE128.75元；当前日前贡献288297元但全日平均方向不稳。将中心中的0.30总均值并入全日日均中位数，使0.20中位+0.30均值改为0.50中位，分块0.30及全部残差不变，降低最后一天极端负均值对共同平移的牵引；无未来趋势假设。',
 edits=[('(.20*np.median(e.mean(axis=1))+.30*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)+.30*e.mean())','(.50*np.median(e.mean(axis=1))+.30*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6))')])

record(BRANCH,WEEK,28,
 '负荷六日日均实际减预测−14.78至−15.83MW，四块均值−14.43至−16.65MW；固定负荷贡献99681元，当前−5887元不能单独证明过度校准。将原75%最近三日的比例中心改为全部可用日日均MW误差中位数，并把0.40比例离散改为0.40绝对残差离散，匹配稳定加性偏移且不重押近期，保留全部价格建模。',
 edits=[('current[:,0]*(1+1.00*(.25*np.median(r.mean(axis=1))+.75*np.median(r[-min(n,3):].mean(axis=1))))','current[:,0]+np.median(e[:,:,0].mean(axis=1))'),('current[None,:,0]*.40*(r-r.mean(axis=0))','.40*(e[:,:,0]-e[:,:,0].mean(axis=0))')])

record(BRANCH,WEEK,29,
 '负荷日均实际减预测−5.31至13.58MW、正负交替，均偏差−0.82MW远小于MAE19.89MW；当前负荷贡献56843元且六日均正，日前仅147元。负荷中心收缩由n/(n+0.5)改为n/(n+3)，锚点与情景一致，保留完整负荷离散和已稳定的日前负中心，降低小样本随机平移而不假定最后一天负荷偏高持续。',
 edits=[('n/(n+.5)*(.60*b+.40*d.mean())','n/(n+3.)*(.60*b+.40*d.mean())')])

record(BRANCH,WEEK,30,
 '负荷日均实际减预测六日−2.09至−3.48MW，四块平均−2.83至−3.52MW，固定/当前负荷贡献22808/3743元；价格贡献很小。将每日总量比率中心改为日均MW残差中位数除当前负荷，保留n/(n+0.5)收缩及原离散项，使中心等价于稳定加性负偏移而非随小时负荷放大；不能由最后一天负敏感性反转校准。',
 edits=[('center = 1.00*n/(n+.5)*np.median(safe_ratio(ha[:,:,0].sum(axis=1),hf[:,:,0].sum(axis=1))-1)','center = n/(n+.5)*np.median((ha[:,:,0]-hf[:,:,0]).mean(axis=1))/np.maximum(current[:,0],1.)')])

record(BRANCH,WEEK,31,
 '负荷日均实际减预测−3.96至7.27MW，MAE15.93MW，最后三日仍负正正并无稳定加速证据；当前负荷贡献42794元，日前232085元。取消负荷中心60%近期三日权重，改为0.85*n/(n+2)全部可用日均误差中位数，保留原离散负荷与价格情景，使弱平均偏移随样本长度收缩而不外推近期变化。',
 edits=[('center = .85*(.40*np.median(d.mean(axis=1))+.60*np.median(d[-min(n,3):].mean(axis=1)))','center = .85*n/(n+2.)*np.median(d.mean(axis=1))')])

record(BRANCH,WEEK,32,
 '负荷实际减预测六日3.08至3.78MW均正，四块均值2.96至4.13MW；当前负荷−9263元属于输入反事实，不能据此倒转偏差方向。把原全日平均比率的中心改成日均绝对MW残差中位数加法，保留n/(n+0.5)与原0.55负荷离散、日前中心；此改动依据稳定加性误差形态，不依据负贡献推断过校准。',
 edits=[('current[:,0]*(1+1.00*n/(n+.5)*np.median(r.mean(axis=1)))','current[:,0]+n/(n+.5)*np.median((ha[:,:,0]-hf[:,:,0]).mean(axis=1))')])

record(BRANCH,WEEK,33,
 '日前MAE129.43元明显高于平均低估17.67元，日均实际减预测−14.02至49.45元；固定/当前日前贡献348756/277120元且当前六日均正。把日前中心化残差幅度0.85改为1.00，保留既有收缩中心及负荷情景，完整表达观测宽分布；六日不足以把正均值当作确定持续过程，也不能获得全部归因金额。',
 edits=[('out[:,:,2] += .85*(e-e.mean(axis=0))','out[:,:,2] += 1.00*(e-e.mean(axis=0))')])

record(BRANCH,WEEK,34,
 '长协实际减预测六日1.50至2.17元均正，固定/当前长协贡献6054/3248元；日前六日稳定负偏差，当前负贡献不是反向校准依据。旧情景已校准长协而权重2锚点未校准，为anchor补上与情景相同0.65*n/(n+2)长协日均误差中位修正，消除锚点与共同中心不一致；保留负荷和日前结构。',
 edits=[('anchor = current.copy()','anchor = current.copy()\n    anchor[:,1] += .65*n/(n+2.)*np.median(e[:,:,1].mean(axis=1))')])

record(BRANCH,WEEK,35,
 '负荷日均实际减预测六日1.61至4.47MW均正，MAE5.20MW；固定负荷贡献14980元，价格贡献约数十元，实际缺额26160元。由固定策略加入0.80*n/(n+1)日均MW残差中位中心和0.70中心化负荷情景，保留价格与权重2锚点，联合表达重复正偏移和小时离散；不把缺额成本直接等同可消除损失，六日外推有不确定性。',
 body='''n = len(hf)
d = ha[:,:,0]-hf[:,:,0]
center = .80*n/(n+1.)*np.median(d.mean(axis=1))
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]+center)
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]+center+.70*(d-d.mean(axis=0)))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')

record(BRANCH,WEEK,36,
 '日前实际减预测六日−6.37至−14.59元均负，当前日前贡献24401元；负荷稳定正偏移仍有负反事实贡献，不据此倒转方向。原情景已加0.70*n/(n+2)分块日前中心而锚点没有，给锚点补相同修正，保留全部负荷与日前残差项，使锚点代表共同校准中心；六日不保证未来偏移幅度。',
 edits=[('anchor = current.copy()','anchor = current.copy()\n    anchor[:,2] += .70*n/(n+2.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])

record(BRANCH,WEEK,37,
 '负荷实际减预测六日3.06至3.85MW、四块平均2.97至3.85MW，稳定共同正偏移比块差异更清晰；固定负荷贡献7673元，当前−9112元不等于可实施反向修正收益。负荷中心全日/分块权重由0.70/0.30改为0.90/0.10，保留总强度、样本收缩及0.50残差，降低局部形状噪声，不外推六日缓慢上升趋势。',
 edits=[('(.70*np.median(d.mean(axis=1))+.30*np.repeat','(.90*np.median(d.mean(axis=1))+.10*np.repeat')])

record(BRANCH,WEEK,38,
 '日前MAE162.32元，第三块前五日负且含−209.5元极值、末日转正，第四块前五日正末日转负；当前日前贡献258365元。将中心中0.10分块均值改成分块日均中位数，合计0.45分块中位+0.15全日中位，保留完整残差与收缩，弱化单个极端块对中心牵引但不删去该情景；六日局部形状未必持续。',
 edits=[('np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)','np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])

record(BRANCH,WEEK,39,
 '日前MAE27.85元而均偏差9.45元，日均误差除首日0.25外均负，但各日块波动与变号明显；固定/当前日前贡献44896/36289元且当前六日均正。日前中心化残差幅度0.75改为1.00，保留全日与分块中心和原负荷长协校准，覆盖观测分散程度；不把归因金额当作可达到的部署收益。',
 edits=[('out[:,:,2] += .75*(e-e.mean(axis=0))','out[:,:,2] += 1.00*(e-e.mean(axis=0))')])

record(BRANCH,WEEK,40,
 '日前日均误差五负一正，末块六日−1.1至−22.6元均负，前三块均反复变号；当前日前贡献31455元且六日均正。把四块统一0.45中心系数改成前三块0.25、末块0.70，锚点与情景同步并保留n/(n+2)收缩和0.90残差，使重复的晚间负偏差较充分表达，弱块收缩更强；不假定此时段模式永久持续。',
 edits=[('.45*n/(n+2.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)','np.repeat(np.array([.25,.25,.25,.70]),6)*n/(n+2.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])

record(BRANCH,WEEK,41,
 '负荷日均实际减预测六日紧密集中−0.68至−0.78MW，固定/当前负荷贡献6959/3779元且当前六日均正；日前六日正偏差稳定，其当前负贡献不能证明应降低校准。只将负荷加性中心0.90*n/(n+1)改为0.95*n/(n+0.5)，较快纳入重复小负偏移，保留离散与价格处理；幅度为本案明确设计，未做收益筛选，六日仍非持久性保证。',
 edits=[('.90*n/(n+1.)*np.median(e[:,:,0].mean(axis=1))','.95*n/(n+.5)*np.median(e[:,:,0].mean(axis=1))')])

record(BRANCH,WEEK,42,
 '负荷首日日均实际减预测4.02MW、第二日−4.49MW，后四日稳定约−2.6至−2.7MW，MAE5.76MW；当前负荷贡献16743元且六日均正、价格贡献近零。负荷中心分块/全日中位权重由0.30/0.70改为0.15/0.85，保留现有收缩与0.90残差，以跨日中位数吸收重复共同偏移并降低短样本块形状噪声；不把末段稳定视为已证明新过程。',
 edits=[('(.30*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)+.70*np.median(d.mean(axis=1)))','(.15*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)+.85*np.median(d.mean(axis=1)))')])

record(BRANCH,WEEK,43,
 '负荷六日日均实际减预测3.21至4.36MW，四块均值3.53至3.95MW，绝对偏移清晰；固定负荷贡献7776元，当前−10273元不能直接视为校准反向的依据。把负荷全日比率中位中心改为0.95*n/(n+0.5)日均MW残差中位数加法，保留原离散与小日前修正，避免按小时负荷比例放大稳定绝对偏差。',
 edits=[('current[:,0]*(1+.95*n/(n+.5)*np.median(r.mean(axis=1)))','current[:,0]+.95*n/(n+.5)*np.median((ha[:,:,0]-hf[:,:,0]).mean(axis=1))')])

record(BRANCH,WEEK,44,
 '日前日均实际减预测−61.94至62.84元反复变号，MAE127.77元远大于11.90元均偏差；固定/当前日前贡献341700/296042元且当前六日均正。日前中心化残差幅度0.90改为1.00，保持原收缩全日和分块中心、负荷与长协项不变，使内部联合情景保留完整观测波动；六日不能证明固定负偏移持续，也不等同可实现归因收益。',
 edits=[('out[:,:,2] += .90*(e-e.mean(axis=0))','out[:,:,2] += 1.00*(e-e.mean(axis=0))')])

record(BRANCH,WEEK,45,
 '负荷六日日均实际减预测−3.72至−4.31MW，四块平均−3.64至−4.50MW；当前负荷2749元有正负交互，不能由负日贡献推断反向校准。将lc由全期/近三日各半的比率均值改为全部可用日日均MW误差中位数除当前负荷，沿用n/(n+0.25)与残差项，匹配稳定加性偏移并取消无充分证据的近期额外权重；主导日前分布保持完整。',
 edits=[('lc = 1.00*n/(n+.25)*(.50*r.mean()+.50*r[-min(n,3):].mean())','lc = n/(n+.25)*np.median((ha[:,:,0]-hf[:,:,0]).mean(axis=1))/np.maximum(current[:,0],1.)')])

record(BRANCH,WEEK,46,
 '负荷六日日均实际减预测−13.63至−18.26MW，四块均负，固定负荷贡献101742元、当前3419元含多个负值；负值不是可部署反校准证据。将0.95的全日/分块0.60/0.40中心从比例改为绝对MW残差，再将0.90离散项同样改成绝对残差，保持原结构与强度，匹配本案约15MW加性偏移；仍保留末日较大负误差的不确定性。',
 edits=[('center = .95*(.60*np.median(r.mean(axis=1))+.40*np.repeat(np.median(r.reshape(n,4,6).mean(axis=2),axis=0),6))','d = ha[:,:,0]-hf[:,:,0]\n    center = .95*(.60*np.median(d.mean(axis=1))+.40*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6))/np.maximum(current[:,0],1.)'),('current[None,:,0]*(1+center+.90*(r-r.mean(axis=0)))','current[None,:,0]*(1+center)+.90*(d-d.mean(axis=0))')])

record(BRANCH,WEEK,47,
 '日前实际减预测六日1.98至17.12元均正，其中五日在1.98至7.43元；当前日前贡献5227元，负荷仍以45677元主导。将日前全日中位修正0.25*n/(n+4)提高到0.60*n/(n+2)，保留0.65离散与原负荷情景；中位数避免单日17.12元决定中心，六日同号支持适度校准但不保证未来偏移持续。',
 edits=[('anchor[:,2] += .25*n/(n+4.)','anchor[:,2] += .60*n/(n+2.)')])

record(BRANCH,WEEK,48,
 '负荷日均实际减预测−0.44至0.43MW、均偏差−0.02MW但MAE0.90MW；固定负荷贡献3505元且六日均正，大于价格贡献。由固定策略加入0.65逐小时中心化MW残差情景并保留权重2原预测锚点，不添加缺乏方向证据的负荷平移，价格沿用输入；这只是小样本离散建模，不宣称可实现全部反事实贡献。',
 body='''n = len(hf)
d = ha[:,:,0]-hf[:,:,0]
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]+.65*(d-d.mean(axis=0)))
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])''')

record(BRANCH,WEEK,49,
 '负荷实际减预测六日日均五正一负，范围−6.93至14.21MW且MAE21.68MW；固定负荷贡献83566元且六日均正，日前仅512元，实际缺额与超额并存。由固定策略加入0.65*n/(n+2)日均MW误差中位中心及0.90中心化负荷情景、权重1中心锚点，兼顾偏移与离散而不按成本单向扩量；六日并非持久性证据，价格保持输入。',
 body='''n = len(hf)
d = ha[:,:,0]-hf[:,:,0]
center = .65*n/(n+2.)*np.median(d.mean(axis=1))
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]+center)
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]+center+.90*(d-d.mean(axis=0)))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[1.,np.ones(n)])''')

record(BRANCH,WEEK,50,
 '日前MAE123.32元而平均高估11.95元，固定/当前日前贡献530960/418244元且当前六日均正；负荷稳定正偏移的负敏感性不能用作反校准依据。日前中心化残差幅度由0.70改为1.00，保留原0.70收缩分块中心及负荷校准，让主导的大幅价格波动完整进入联合情景；未外推固定趋势，也未将反事实金额视为可达利润。',
 edits=[('out[:,:,2] += .70*(e-e.mean(axis=0))','out[:,:,2] += 1.00*(e-e.mean(axis=0))')])
