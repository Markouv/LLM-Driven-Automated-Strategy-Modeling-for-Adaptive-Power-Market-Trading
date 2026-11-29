"""Kov: week 25 with-attribution, explicit case decisions; no economic evaluation."""
from record_fourteen_day_proposals import record
B='with_attribution'
W=25

record(B,W,1,'六日日前误差日均正负交替，MAE144.39而均值高估27.53；固定归因日前414326元、负荷270857元，当前日前敏感性363279元；保留负荷和联合日残差，把日前离散系数0.85增至0.95、块均值0.65降至0.45，降低对短窗方向的依赖；不认定偏差将持续。',edits=[('.85*(e-e.mean(axis=0))+.65*np.repeat','.95*(e-e.mean(axis=0))+.45*np.repeat')])
record(B,W,2,'负荷日均实际减预测从-0.36升至23.39MW，后五日均为正，负荷归因114724元、当前111949元；日前归因9188元较小；将负荷均值修正0.20增至0.65，另加0.25倍最近三日相对全窗均值差，保留残差离散和原申报上限；六日趋势不外推为持续增长。',edits=[('+.20*r.mean()))','+.65*r.mean()+.25*(r[-min(n,3):].mean()-r.mean())))')])
record(B,W,3,'六日负荷日均均高估5.29—18.25MW，但第四日逐时比率均值1.045与总量方向相反；固定负荷归因383941元、当前269837元；把负荷块中心改为各日六小时总实际/总预测比率后跨日平均，减少小预测时段对中心的影响，保留原分散情景和日前处理；短窗仍有噪声。',edits=[('block = np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)','block = np.repeat((np.clip(safe_ratio(ha[:,:,0].reshape(n,4,6).sum(axis=2),hf[:,:,0].reshape(n,4,6).sum(axis=2)),.60,1.40)-1).mean(axis=0),6)')])
record(B,W,4,'六日负荷均低估0.55—1.26MW，MAE1.30；固定负荷归因7843元、日前16845元但日前日均正负交替；从固定策略新增0.70倍历史日均负荷误差中位数的加性修正，价格保持预测；保留小样本收缩，不把日均误差视为精确小时误差。',body='''n = len(hf)
center = np.median((ha[:,:,0]-hf[:,:,0]).mean(axis=1))
out = current.copy()
out[:,0] = np.maximum(0,current[:,0]+.70*n/(n+1.)*center)
return expected_cap(current,upper,out[None])''')
record(B,W,5,'日前六日日均均高估2.34—10.82元，长协六日均低估0.79—1.51元，负荷偏差仅-0.03MW；固定日前归因8154元、长协6076元但后者集中一天；以0.65倍日前日均残差中位数和0.50倍长协残差中位数校准价差，均按历史长度收缩，负荷不改；归因不保证未来可得收益。',body='''n = len(hf)
out = current.copy()
e = ha-hf
out[:,1] += .50*n/(n+2.)*np.median(e[:,:,1].mean(axis=1))
out[:,2] += .65*n/(n+2.)*np.median(e[:,:,2].mean(axis=1))
return expected_cap(current,upper,out[None])''')
record(B,W,6,'负荷MAE1.09MW且均值近零，日前MAE96.84、日均误差交替，固定日前归因201570元远高于负荷10281元；从固定新增日前历史联合日残差情景，中心采用0.15全均值加0.20六小时块均值，离散0.65并保留权重2的原预测；不将大MAE等同稳定偏差。',body='''n = len(hf)
out = np.repeat(current[None],n,axis=0)
e = ha[:,:,2]-hf[:,:,2]
block = np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)
out[:,:,2] += .65*(e-e.mean(axis=0))+.15*e.mean()+.20*block
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])''')
record(B,W,7,'负荷六日稳定高估11.40—15.54MW，原负荷中心已完整修正；日前MAE125.83、均值高估7.97但各块异号，当前日前敏感性230582元；将日前离散0.85增至0.95、块中心0.55降至0.35，保留全均值及负荷处理；当前负荷负贡献不能单独解释为过度校准。',edits=[('.85*(e-e.mean(axis=0))+.30*e.mean()+.55*np.repeat','.95*(e-e.mean(axis=0))+.30*e.mean()+.35*np.repeat')])
record(B,W,8,'负荷六日均高估12.66—16.54MW，实际/预测均值0.920—0.936；固定负荷归因266205元、当前171969元，日前当前敏感性2018元；负荷中心已有中位数块估计，缩短样本收缩分母n+2至n+0.75，使重复同向证据更充分进入中心，保留日前和离散；仍不保证后续偏差不变。',edits=[('*n/(n+2.)','*n/(n+.75)')])
record(B,W,9,'负荷六日日均均高估0.77—3.10MW，固定归因64152元、当前54114元；两类价格当前归因均为零；将负荷全均值0.35增至0.65、块均值0.15增至0.25，加强小而重复的负荷偏差修正，保留残差分散和原价格。',edits=[('+.35*r.mean()+.15*np.repeat','+.65*r.mean()+.25*np.repeat')])
record(B,W,10,'日前MAE132.22而均值高估8.97，六日日均存在正负，固定日前归因312379元、当前254225元；负荷误差仅1.45MW；将日前中心化残差离散0.55增至0.80，保留现有块及最近三日中心，利用日前不确定性而不额外放大方向判断；六日样本对尾部仍不足。',edits=[('.55*(e-e.mean(axis=0))','.80*(e-e.mean(axis=0))')])

record(B,W,11,'负荷MAE20.95而均值低估2.44MW，日均由-0.54至9.31后回到-4.51；固定负荷归因195220元、当前174412元；将加性负荷离散0.85增至1.00、块中心0.85降至0.50，保留六日均低估的日前校准；不将日间变化视为稳定方向。',edits=[('+.85*(d-d.mean(axis=0))+.85*bd','+1.00*(d-d.mean(axis=0))+.50*bd')])
record(B,W,12,'负荷六日稳定低估12.86—14.74MW，日前低估25.69—30.51元；固定负荷归因48957元、当前负贡献-65778元仅为校准背景下输入替换；保留向上负荷校准，将乘性比率中心改为0.50全均值加0.50块均值的加性MW中心、离散仍0.30，锚点同步修改；依据绝对误差稳定性，不据负贡献判定过校准。',edits=[('out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.30*(r-r.mean(axis=0))+.50*r.mean()+.50*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)))','d = ha[:,:,0]-hf[:,:,0]\n    center = .50*d.mean()+.50*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)\n    out[:,:,0] = np.maximum(0,current[None,:,0]+.30*(d-d.mean(axis=0))+center)'),('anchor[:,0] = np.maximum(0,current[:,0]*(1+.50*r.mean()+.50*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)))','anchor[:,0] = np.maximum(0,current[:,0]+center)')])
record(B,W,13,'日前六日日均均高估7.63—136.47元，其中一天幅度突出；固定日前归因306103元、当前162824元，负荷均值近零；将日前块中心0.65倍均值改为0.35倍均值加0.30倍逐日块均值中位数，保留0.70离散和0.20总体中心；保留负偏方向但降低单日对块校准的影响。',edits=[('+.65*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)','+.35*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)+.30*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])
record(B,W,14,'六日负荷稳定高估2.46—3.92MW，固定负荷归因67417元、当前34142元；原情景负荷已有0.75均值修正但权重2锚点仍原始值；将锚点负荷同步按0.75历史比率均值校准，其余情景和日前处理不变；日前存在79.64元单日日均，暂不加强方向。',edits=[('return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])','anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]*(1+.75*r.mean()))\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])')])
record(B,W,15,'六日负荷五日均高估，均值1.52MW、MAE4.01，固定负荷归因64079元、当前56099元；日前当前敏感性666元很小；负荷全局中心0.10增至0.45、块中心0.25增至0.35，保留离散和价格部分；有一天反向0.29MW，中心仍收缩。',edits=[('+.10*r.mean()+.25*b_load','+.45*r.mean()+.35*b_load')])
record(B,W,16,'六日负荷低估15.70—16.45MW，既有加性0.90中心保留；日前MAE106.64而均值低估5.13且日均正负交替，固定日前归因182985元、当前161880元；把日前离散0.75增至0.90、块中心0.60降至0.30；不根据当前负荷负贡献削弱已由原始误差支持的校准。',edits=[('.75*(e-e.mean(axis=0))+.60*np.repeat','.90*(e-e.mean(axis=0))+.30*np.repeat')])
record(B,W,17,'负荷MAE22.42而均值高估1.34MW，日均误差正负交替，固定负荷归因222449元、当前199143元；将负荷块中心0.45降至0.20，保留全幅加性残差情景，避免把六日局部均值作为强方向；长协六日均低估约3元的已有处理保留。',edits=[('+1.00*(d-d.mean(axis=0))+.45*np.repeat','+1.00*(d-d.mean(axis=0))+.20*np.repeat')])
record(B,W,18,'日前六日日均实际减预测均非正，均值-27.99、MAE101.17，固定日前归因201021元远高于负荷4778元；从固定新增日前0.70中心化残差、0.35日均中位数和0.25块均值的情景，负荷按0.60总体误差修正，保留原预测锚点权重2；不把六日尾部当作完整分布。',body='''n = len(hf)
out = np.repeat(current[None],n,axis=0)
d = ha[:,:,0]-hf[:,:,0]
out[:,:,0] = np.maximum(0,current[None,:,0]+.60*d.mean())
e = ha[:,:,2]-hf[:,:,2]
center = .35*np.median(e.mean(axis=1))+.25*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)
out[:,:,2] += .70*(e-e.mean(axis=0))+center
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])''')
record(B,W,19,'负荷MAE25.33而均值仅低估0.53MW，日均误差-9.67至13.19、逐时比率偏向上；固定负荷归因233057元，价格归因258及10元；从固定新增加性负荷0.85中心化残差加0.20块均值，价格不改、原预测权重2；用MW误差防止小预测基数放大比率中心，不认定存在稳定总量偏差。',body='''n = len(hf)
out = np.repeat(current[None],n,axis=0)
d = ha[:,:,0]-hf[:,:,0]
block = np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)
out[:,:,0] = np.maximum(0,current[None,:,0]+.85*(d-d.mean(axis=0))+.20*block)
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])''')
record(B,W,20,'负荷MAE21.37而均值高估1.72MW，日均误差正负交替；固定负荷归因237122元、当前215545元，价格敏感性约百元；将负荷块中心由0.35均值改为0.20均值加0.20逐日块均值中位数，保留0.95残差幅度和原价格；有限六日里降低单日对块中心的影响。',edits=[('+.95*(d-d.mean(axis=0))+.35*bd','+.95*(d-d.mean(axis=0))+.20*bd+.20*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)')])

record(B,W,21,'日前MAE135.64、总体高估36.94元，末三日日均实际减预测均负，固定日前归因333111元、当前235189元；将日前中心0.30块均值改为0.45块均值加0.20日均中位数，保留0.80中心化离散和负荷结构；前两日方向不同，中心仍部分修正而不外推趋势。',edits=[('+.30*b','+.45*b+.20*np.median(e.mean(axis=1))')])
record(B,W,22,'六日负荷均高估0.80—7.71MW，负荷固定归因249153元、当前220728元；日前六日稳定高估35.32—37.83元，现有0.95中心有原始误差支持；负荷块中心0.25增至0.40、全均值0.25增至0.45，保留全幅加性离散；不据日前负贡献撤回校准。',edits=[('+.25*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)+.25*d.mean()','+.40*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)+.45*d.mean()')])
record(B,W,23,'负荷六日四日高估且均值5.63MW，末块实际减预测6.73与前三块相反，当前负荷敏感性188510元；将负荷中心0.65块均值改为0.40块均值加0.25全均值，锚点0.50块改为0.30块加0.20全均值，保留0.95离散及日前稳定正偏处理；减少六日块样本的过细方向。',edits=[('+.95*(d-d.mean(axis=0))+.65*block_load','+.95*(d-d.mean(axis=0))+.40*block_load+.25*d.mean()'),('current[:,0]+.50*block_load','current[:,0]+.30*block_load+.20*d.mean()')])
record(B,W,24,'日前六日均高估23.63—98.14元，固定日前归因218515元、当前115271元；现有校准只作用经验情景；把权重2锚点日前价格同步修正为0.65块均值，保留经验情景离散及近期项，负荷和长协不改；大波动下仍保留中心与样本分散。',edits=[('return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])','anchor = current.copy()\n    anchor[:,2] += .65*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])')])
record(B,W,25,'负荷六日均低估2.23—3.46MW，固定负荷归因9098元；日前五日日均低估、归因12878元，但一天反向且MAE20.07；从固定新增0.80负荷全均值加0.50中心化残差，日前仅0.40日均误差中位数，保留权重2原预测；长协负贡献不作因果过校准结论。',body='''n = len(hf)
out = np.repeat(current[None],n,axis=0)
d = ha[:,:,0]-hf[:,:,0]
out[:,:,0] = np.maximum(0,current[None,:,0]+.50*(d-d.mean(axis=0))+.80*d.mean())
e = ha[:,:,2]-hf[:,:,2]
out[:,:,2] += .40*np.median(e.mean(axis=1))
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])''')
record(B,W,26,'负荷六日日均高估0.60—1.12MW，MAE1.21、方向稳定且后期幅度略减；固定负荷归因22197元、当前12205元，价格当前贡献仅约正负131元；保留0.70总体加0.30近期中心，负荷中心化离散0.75降至0.50，避免小幅稳定误差附带过多逐时噪声；不将六日下降作为必然延续。',edits=[('+.75*(r-r.mean(axis=0))','+.50*(r-r.mean(axis=0))')])
record(B,W,27,'六日负荷日均均高估1.89—20.10MW、四块均为负残差；固定负荷归因440484元、当前321539元，价格贡献小；负荷全局均值系数0.20增至0.40并同步锚点，保留0.60块和1.05离散；在重复负偏下补足总体中心，不追随单日极值。',edits=[('+.60*bd+.20*d.mean()','+.60*bd+.40*d.mean()')])
record(B,W,28,'日前六日日均均高估22.40—36.91元，固定日前归因16215元、当前7042元；现有情景中心0.65块加0.15全均值而锚点价格未校准；将该中心同步到权重2锚点，保留负荷稳定低估4.45MW的原处理；当前负荷负贡献不作为撤回校准证据。',edits=[('anchor[:,0] = np.maximum(0,current[:,0]*(1+.75*r.mean()))','anchor[:,0] = np.maximum(0,current[:,0]*(1+.75*r.mean()))\n    anchor[:,2] += .65*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)+.15*e.mean()')])
record(B,W,29,'负荷MAE21.31而均值低估仅0.63MW，六日日均正负交替、固定归因232993元和当前203778元；将负荷离散0.90增至1.00、块中心0.35降至0.20，保留0.25全均值和长协小修正；突出负荷不确定性，避免把单块6.17MW误差过度当作方向。',edits=[('+.90*(d-d.mean(axis=0))+.25*d.mean()+.35*np.repeat','+1.00*(d-d.mean(axis=0))+.25*d.mean()+.20*np.repeat')])
record(B,W,30,'负荷六日均低估1.86—5.89MW，固定负荷归因31248元高于日前5439元；从固定新增0.60全均值加0.20块均值的加性中心及0.65中心化负荷残差，价格保持原预测并保留权重2原情景；日前日均方向混合，不扩大其方向修正。',body='''n = len(hf)
out = np.repeat(current[None],n,axis=0)
d = ha[:,:,0]-hf[:,:,0]
center = .60*d.mean()+.20*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)
out[:,:,0] = np.maximum(0,current[None,:,0]+.65*(d-d.mean(axis=0))+center)
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])''')

record(B,W,31,'六日负荷均低估9.38—12.63MW，MAE11.95与均值11.68接近，固定负荷归因39385元远高于价格归因；从固定新增0.85日均负荷误差中位数的加性中心及0.35中心化残差，锚点同步中心；六日同向支持修正但不假定未来误差固定，价格不作额外方向判断。',body='''n = len(hf)
d = ha[:,:,0]-hf[:,:,0]
center = .85*np.median(d.mean(axis=1))
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]+center+.35*(d-d.mean(axis=0)))
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]+center)
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')
record(B,W,32,'负荷六日五日日均高估、总体1.16MW，固定负荷归因40708元、当前34804元；原经验中心0.95全均值而锚点仅0.60；将锚点负荷中心同步0.95，保留0.80残差与价格校准；日前稳定高估11.88元已有处理，当前小额正负贡献不作经济重提依据。',edits=[('current[:,0]+.60*d.mean()','current[:,0]+.95*d.mean()')])
record(B,W,33,'六日负荷均高估0.30—1.14MW，固定负荷归因18606元、当前9273元；改用加性MW负荷误差，仍用0.75中心化残差和0.50块加0.50总体中心，并同步锚点，避免微小误差按预测基数重缩放；日前六日低估约10元的原校准保留，不凭当前负贡献撤回。',edits=[('out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.75*(r-r.mean(axis=0))+.50*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)+.50*r.mean()))','d = ha[:,:,0]-hf[:,:,0]\n    center = .50*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)+.50*d.mean()\n    out[:,:,0] = np.maximum(0,current[None,:,0]+.75*(d-d.mean(axis=0))+center)'),('anchor[:,0] = np.maximum(0,current[:,0]*(1+.50*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)+.50*r.mean()))','anchor[:,0] = np.maximum(0,current[:,0]+center)')])
record(B,W,34,'六日负荷均低估0.64—2.93MW，末两日接近2.9，固定负荷归因36228元、当前34901元，价格各165元；将负荷总体中心0.35增至0.75并加0.20最近三日相对全窗差，保留0.85残差；只有限响应近期变化，不外推增长。',edits=[('+.35*r.mean()))','+.75*r.mean()+.20*(r[-min(n,3):].mean()-r.mean())))')])
record(B,W,35,'负荷MAE19.04而均值高估2.68MW、六日日均正负混合，固定负荷归因272421元、当前259029元；将负荷0.50全均值中心改为0.25全均值加0.25日均中位数，锚点0.70均值改为0.35均值加0.35中位数，保留0.35块及离散；日前六日稳定高估约38元的校准不动。',edits=[('+.50*d.mean()+.35*bd','+.25*d.mean()+.25*np.median(d.mean(axis=1))+.35*bd'),('current[:,0]+.70*d.mean()','current[:,0]+.35*d.mean()+.35*np.median(d.mean(axis=1))')])
record(B,W,36,'负荷六日均值仅低估0.06MW、MAE4.26，日均由小幅负值转为正值但尚无重复稳定方向；固定负荷归因54803元、当前47812元，价格贡献小；保留0.95中心化残差，负荷全均值0.10降至0.05、块中心0.20降至0.10，避免中性总量下过细校准；不外推末两日变化。',edits=[('+.10*r.mean()+.20*np.repeat','+.05*r.mean()+.10*np.repeat')])
record(B,W,37,'六日日前均高估22.87—34.55元，长协均低估1.71—2.22元，当前日前敏感性34084元、长协3781元；原经验价格中心已校准但权重2锚点未校准；锚点加0.90日前均值和0.75长协均值，与重复价差偏差一致，经验残差和负荷保持；不假定后续偏差完全持久。',edits=[('return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])','anchor = current.copy()\n    anchor[:,2] += .90*e.mean()\n    anchor[:,1] += .75*(ha[:,:,1]-hf[:,:,1]).mean()\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])')])
record(B,W,38,'负荷六日稳定低估15.67—16.30MW，原向上中心有事实支持；日前MAE94.92而均值高估5.63，六日四正两负且-68.73突出，当前日前敏感性169882元；日前离散0.75增至0.85，块中心0.65改为0.30块加0.15日均中位数；不据负荷负贡献解释为过校准。',edits=[('.75*(e-e.mean(axis=0))+.65*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)','.85*(e-e.mean(axis=0))+.30*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)+.15*np.median(e.mean(axis=1))')])
record(B,W,39,'负荷MAE21.72而均值低估1.60MW，逐时比率日均1.005—1.088偏上，固定负荷归因219669元、当前206908元；将受0.85—1.15比率裁剪的负荷情景改为0.90中心化MW残差加0.25全均值，保留日前中位数校准及联合日对应；避免小预测基数与截断改变负荷中心。',edits=[('out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.80*(r-r.mean(axis=0))+.20*r.mean()))','d = ha[:,:,0]-hf[:,:,0]\n    out[:,:,0] = np.maximum(0,current[None,:,0]+.90*(d-d.mean(axis=0))+.25*d.mean())')])
record(B,W,40,'负荷六日稳定高估3.21—3.69MW，固定负荷归因67706元、当前41745元；原负荷中心仅0.55且有权重3原预测稀释；把经验负荷中心增至0.85，并将锚点负荷同步0.85均值，保留日前0.80离散和现有块中心；日前MAE104.89，暂不扩大短窗方向。',edits=[('+.55*r.mean()))','+.85*r.mean()))'),('return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[3.,np.ones(n)])','anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]*(1+.85*r.mean()))\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[3.,np.ones(n)])')])

record(B,W,41,'六日负荷均高估13.15—16.42MW，固定负荷归因266471元、当前88710元；现有完整比率中心方向有支持；将负荷改为加性0.45中心化MW残差加0.60全均值和0.40块均值，锚点同步，保留价格处理；依据绝对负偏稳定性，不据后四日负贡献判定过度校准。',edits=[('out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.45*(r-r.mean(axis=0))+.60*r.mean()+.40*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)))','out[:,:,0] = np.maximum(0,current[None,:,0]+.45*(d-d.mean(axis=0))+.60*d.mean()+.40*bd)'),('anchor[:,0] = np.maximum(0,anchor[:,0]*(1+.60*r.mean()+.40*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)))','anchor[:,0] = np.maximum(0,anchor[:,0]+.60*d.mean()+.40*bd)')])
record(B,W,42,'负荷六日稳定低估3.07—3.74MW，当前负荷敏感性7758元；原中心0.80总强度受权重2.5原锚点稀释；将负荷离散0.95降至0.45并将原0.50全均值加0.30块均值同步到锚点，保留价格校准；六日近恒定误差支持集中中心而非放大逐时噪声。',edits=[('+.95*(r-r.mean(axis=0))','+.45*(r-r.mean(axis=0))'),('return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.5,np.ones(n)])','anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]*(1+.50*r.mean()+.30*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)))\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.5,np.ones(n)])')])
record(B,W,43,'六日负荷四日日均高估6.25—12.60MW、另两日低估不足1MW，四块均高估，固定负荷归因336947元、当前311839元；负荷全均值中心0.50增至0.75并同步到已有锚点，保留0.90残差及日前情景；负偏有重复证据但仍只部分修正。',edits=[('+.90*(d-d.mean(axis=0))+.50*d.mean()','+.90*(d-d.mean(axis=0))+.75*d.mean()'),('anchor = current.copy()','anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]+.75*d.mean())')])
record(B,W,44,'负荷MAE18.67而均值低估0.91MW，比率日均多在1.04附近，与微小总量偏差不同；固定负荷归因206197元、当前185593元；将0.95比率中心改为0.50加性MW均值及0.85中心化MW残差，锚点同步0.50均值，保留价格；避免低预测时段夸大总体校准，不把末三日小正值外推。',edits=[('out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.80*(r-r.mean(axis=0))+.95*r.mean()))','out[:,:,0] = np.maximum(0,current[None,:,0]+.85*(d-d.mean(axis=0))+.50*d.mean())'),('anchor[:,0] = np.maximum(0,current[:,0]*(1+.70*r.mean()))','anchor[:,0] = np.maximum(0,current[:,0]+.50*d.mean())')])
record(B,W,45,'日前MAE121.62、日均误差-87.62至42.62，固定日前归因333898元、当前262586元；负荷均值近零且已有分散处理；将原预测锚点权重2降至1.5，增加已构造联合残差情景的相对份额，保留鲁棒日前中心和长协校准；仅调整已观察不确定性的表达，不把归因当作可达收益。',edits=[('np.r_[2.,np.ones(n)]','np.r_[1.5,np.ones(n)]')])
record(B,W,46,'负荷MAE19.95、均值高估1.19MW，六日日均三正三负且块均值异号；固定负荷归因225908元、当前204105元；把负荷块中心0.25均值改为0.10均值加0.15逐日块均值中位数，保留1.10离散及0.15全均值；日前六日均高估的既有0.80中心保留，不把局部尾值当作稳定块形状。',edits=[('+.15*d.mean()+.25*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)','+.15*d.mean()+.10*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)+.15*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)')])
record(B,W,47,'六日负荷均低估7.30—19.75MW、四块低估10.42—15.30，固定负荷归因121032元、当前90242元；经验情景已有0.70块加0.30全均值，锚点仅0.65块；为锚点补0.30全均值，保留残差和波动较大的日前处理；不外推末日高误差。',edits=[('current[:,0]+.65*b_load','current[:,0]+.65*b_load+.30*load_error.mean()')])
record(B,W,48,'日前前五日日均低估8.10—10.72元、末日转为高估60.56，固定日前归因57198元、当前53322元主要集中末日；原仅0.75全均值会把这两种情况压成近零；改为0.55日均中位数中心加0.65中心化日残差，保留负荷及原锚点，表达突变不确定性但不断言下一日延续或回归。',edits=[('out[:,:,2] += .75*e.mean()','out[:,:,2] += .55*np.median(e.mean(axis=1))+.65*(e-e.mean(axis=0))')])
record(B,W,49,'六日负荷稳定高估12.42—13.32MW，四块偏差-11.99至-14.45MW，固定负荷归因246417元、当前72872元；将负荷中心块系数0.65改为0.40、全局0.35改为0.60，情景和锚点同时执行，保留总修正强度和0.40离散；依据近似恒定绝对偏差降低块噪声，不据当前负贡献缩小总体修正。',edits=[('+.65*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)+.35*d.mean()','+.40*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)+.60*d.mean()')])
record(B,W,50,'六日长协均低估2.18—2.45元，负荷均值近零且MAE0.79；固定长协归因79元、当前-73元说明经济影响小且有交互，日前当前6875元；在既有情景中新增0.50倍长协日均误差中位数并按n/(n+2)收缩，保留负荷和日前分散；依据重复价格偏差作小幅校准，不预言收益提升。',edits=[('e = ha[:,:,2]-hf[:,:,2]','z = ha[:,:,1]-hf[:,:,1]\n    out[:,:,1] += .50*n/(n+2.)*np.median(z.mean(axis=1))\n    e = ha[:,:,2]-hf[:,:,2]')])
