"""Kov: explicit case-by-case week 27 authoring; no candidate evaluation."""
from record_fourteen_day_proposals import record

BRANCH = 'with_attribution'
WEEK = 27

record(BRANCH,WEEK,1,'日前误差以离散为主且六日五日实际低于预测；固定日前归因25.92万元、当前20.70万元，负荷均值接近零；将分块日前均值系数0.45提高到0.60，保留联合残差与负荷处理，六日不足以认定偏差持续。',edits=[('.45*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)','.60*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)')])

record(BRANCH,WEEK,2,'负荷六日实际均高于预测8.10至23.96MW，日前亦高16.94至38.25元；固定负荷归因6.90万元高于日前1.56万元；从固定策略加入收缩的六小时总量比校准、负荷联合残差和温和日前日均中位数修正；短窗幅度不完全外推。',body='''
n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.65,1.40)-1
block = np.repeat((safe_ratio(ha[:,:,0].reshape(n,4,6).sum(axis=2),hf[:,:,0].reshape(n,4,6).sum(axis=2))-1).mean(axis=0),6)
center = .80*n/(n+2.)*np.clip(block,-.30,.35)
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+center+.60*(r-r.mean(axis=0))))
e = ha[:,:,2]-hf[:,:,2]
out[:,:,2] += .65*n/(n+2.)*np.median(e.mean(axis=1))
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+center))
anchor[:,2] += .65*n/(n+2.)*np.median(e.mean(axis=1))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])
''')

record(BRANCH,WEEK,3,'负荷六日均高估且已有分块修正；日前日均误差正负交替、MAE103.59而bias4.50，当前日前归因20.62万元；提高日前中心化残差系数0.55至0.75，将全局与分块位置系数降到各0.15，降低短窗位置外推并保留离散信息。',edits=[('.55*(e-e.mean(axis=0))+.40*e.mean()+.35*block_price','.75*(e-e.mean(axis=0))+.15*e.mean()+.15*block_price')])

record(BRANCH,WEEK,4,'中长期实际六日高于预测1.50至1.89元、负荷误差均值1MW且逐日变号，日前五日低估但幅度有限；固定归因负荷2.34万元、日前3.00万元；新增中长期收缩偏差与温和日前日均偏差，同时仅用中心化负荷扰动表达不确定性，不能据六日保证方向继续。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
e = ha-hf
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.85,1.15)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.50*(r-r.mean(axis=0))))
out[:,:,1] += .80*n/(n+2.)*np.median(e[:,:,1].mean(axis=1))
out[:,:,2] += .35*n/(n+3.)*np.median(e[:,:,2].mean(axis=1))
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

# Cases 31--40: each edit is authored from that case's six-day packet.
record(BRANCH,WEEK,31,'负荷六日低估8.57至12.68MW，源策略已修正；中长期六日高估0.78至2.15元，日前日均正负混合且MAE21.43；新增0.75倍样本收缩的中长期日均中位数校准到情景，保留负荷与日前模型；当前负荷和中长期负归因不是校准过量证据。',edits=[('anchor = current.copy()', 'out[:,:,1] += .75*n/(n+2.)*np.median((ha[:,:,1]-hf[:,:,1]).mean(axis=1))\n    anchor = current.copy()')])

record(BRANCH,WEEK,32,'日前六日高估10.54至12.39元、bias与MAE同为11.47，负荷均值接近零；当前日前归因1526元而固定6087元；将日前中心化残差0.95降到0.45并为锚点增加同样0.75倍日均中位数，突出稳定位置误差但不承诺未来重复。',edits=[('.95*(e-e.mean(axis=0))', '.45*(e-e.mean(axis=0))'),('anchor[:,0] = np.maximum(0,current[:,0]+.95*d.mean())', 'anchor[:,0] = np.maximum(0,current[:,0]+.95*d.mean())\n    anchor[:,2] += .75*np.median(e.mean(axis=1))')])

record(BRANCH,WEEK,33,'负荷六日高估0.46至1.09MW已用加性中心校准；日前六日低估8.60至11.20元，MAE9.98近于bias绝对值9.78；将日前中心化残差系数0.90降到0.45，保留0.65均值与锚点；当前日前负敏感性不用于证明过校准，修改依据为误差主要表现为位置偏差。',edits=[('.90*(e-e.mean(axis=0))', '.45*(e-e.mean(axis=0))')])

record(BRANCH,WEEK,34,'负荷六日比率稳定0.926至0.929，固定负荷归因18.85万元、当前3.79万元，实际超额成本3.08万元；将负荷均值系数0.75提高至0.90、中心化扰动0.85降至0.50，并用同样0.90中心校准锚点，保留短期差项和原价格。',edits=[('.85*(r-r.mean(axis=0))+.75*r.mean()', '.50*(r-r.mean(axis=0))+.90*r.mean()'),('return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])', 'anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]*(1+.90*r.mean()))\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])')])

record(BRANCH,WEEK,35,'日前六日高估37.44至39.79元、四分块均接近负38元，固定日前归因8.24万元、当前0.72万元；将情景分块与锚点全局日前中心0.80提高至0.95，保留原负荷加性分布及价格扰动；只依据重复误差增强校准，不将诊断金额视作可实现收益。',edits=[('+.80*b', '+.95*b'),('anchor[:,2] += .80*e.mean()', 'anchor[:,2] += .95*e.mean()')])

record(BRANCH,WEEK,36,'负荷MAE2.04MW、日前MAE4.23且方向混合；中长期六日实际均较低，但第五日仅0.25元，其余1.41至1.98元；把0.80倍中长期总均值改为0.80倍样本收缩日均中位数，限制单日对位置的影响，保留负荷分布；小额负归因不作过校准判断。',edits=[('.80*(ha[:,:,1]-hf[:,:,1]).mean()', '.80*n/(n+1.)*np.median((ha[:,:,1]-hf[:,:,1]).mean(axis=1))')])

record(BRANCH,WEEK,37,'负荷bias0.42MW而MAE16.94，日均加性误差正负切换但小时比率均值多偏正；固定负荷归因13.19万元、当前10.50万元；把原比率校准改为0.85倍加性中心化误差加0.25倍分块均值，降低分母效应造成的虚假整体上移，保留价格处理，六日尾部仍有限。',edits=[('out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.60*(r-r.mean(axis=0))+.85*r.mean()))', 'd = ha[:,:,0]-hf[:,:,0]\n    out[:,:,0] = np.maximum(0,current[None,:,0]+.85*(d-d.mean(axis=0))+.25*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6))')])

record(BRANCH,WEEK,38,'负荷六日比率稳定1.092至1.095且实际高约15MW，源场景中心0.85而锚点0.75；将锚点负荷中心同步到0.85，保留原日前离散与稳健位置估计；当前负荷负归因仅为在原校准背景下替换输入的敏感性，不据此削弱重复偏差校准。',edits=[('anchor[:,0] = np.maximum(0,current[:,0]*(1+.75*r.mean()))', 'anchor[:,0] = np.maximum(0,current[:,0]*(1+.85*r.mean()))')])

record(BRANCH,WEEK,39,'日前六日高估10.84至37.69元、当前日前归因5.35万元，源场景已用0.60倍日均中位数而锚点仍原价；给锚点加同样日前中心，保留负荷加性扰动及有限中心修正；负荷近三日走低可观察但不足以预测持续趋势。',edits=[('return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])', 'anchor = current.copy()\n    anchor[:,2] += .60*np.median(e.mean(axis=1))\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])')])

record(BRANCH,WEEK,40,'日前六日均高估28.95至90.65元，四分块实际减预测均为负，固定日前归因33.41万元、当前20.39万元；为权重3的锚点增加0.35倍全局与0.35倍分块日前偏差，保留已有场景的联合残差及负荷修正；六日并不保证偏差延续。',edits=[('anchor[:,0] = np.maximum(0,current[:,0]*(1+.85*r.mean()))', 'anchor[:,0] = np.maximum(0,current[:,0]*(1+.85*r.mean()))\n    anchor[:,2] += .35*e.mean()+.35*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)')])

record(BRANCH,WEEK,41,'负荷MAE4.41MW大于0.98MW偏差，最后两日日均转负；当前负荷归因1.84万元，实际不足成本3.17万元；将加性中心化负荷残差0.45提高到0.75，保留中心及锚点，扩大既有六日不确定性表达而不追随最后两日判断趋势。',edits=[('.45*(d-d.mean(axis=0))', '.75*(d-d.mean(axis=0))')])

record(BRANCH,WEEK,42,'日前六日高估25.13至27.81元、中长期六日低估1.91至2.40元，均为重复偏差；当前日前归因1.19万元且锚点仅修正负荷；日前残差0.85降至0.40、位置0.75增至0.85，并同步两类价格中心到锚点；负荷负敏感性不构成过校准证据。',edits=[('.85*(e-e.mean(axis=0))+.75*e.mean()', '.40*(e-e.mean(axis=0))+.85*e.mean()'),('return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.5,np.ones(n)])', 'anchor[:,1] += .80*np.median(z.mean(axis=1))\n    anchor[:,2] += .85*e.mean()\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.5,np.ones(n)])')])

record(BRANCH,WEEK,43,'日前MAE109.42元且日均正负切换，六小时误差前三块负51.00/31.15/28.41、末块正15.08；当前日前归因18.04万元；将情景和锚点全局中心0.15降至0.10、分块中心0.25增至0.40，保留0.85残差；只作有限分块校准，不认定该分时方向将持续。',edits=[('.15*e.mean()+.25*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)', '.10*e.mean()+.40*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)')])

record(BRANCH,WEEK,44,'负荷MAE17.96MW而bias仅负0.67，日均从负11.06至正8.74MW；当前负荷归因9.50万元、价格敏感性很小；把加性中心化负荷残差0.85增至1.00，保留温和中心与价格处理，完整呈现已见离散但不引入未见尾部或确定偏移。',edits=[('.85*(d-d.mean(axis=0))', '1.00*(d-d.mean(axis=0))')])

record(BRANCH,WEEK,45,'日前MAE68.10元，六日日均仅第二日负70.97元突出，其余正负混合；当前日前归因13.45万元；将日前分块均值0.35降至0.20、中心化残差0.90增至1.00，保留日均中位数与原预测锚点，以离散表达异常日而不外推其位置。',edits=[('.90*(e-e.mean(axis=0))', '1.00*(e-e.mean(axis=0))'),('.35*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)', '.20*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)')])

record(BRANCH,WEEK,46,'负荷MAE18.24MW但bias1.51且日均正负切换，当前负荷归因6.08万元；源负荷中心化扰动乘1.10超出已见幅度，本次降至0.95保留近完整离散，维持弱负荷中心和六日均高估的日前校准；六日不足以识别更宽尾部。',edits=[('1.10*(d-d.mean(axis=0))', '.95*(d-d.mean(axis=0))')])

record(BRANCH,WEEK,47,'负荷六日低估且已作加性校准；日前日均正负交替、MAE139.28，当前日前归因16.30万元；把0.25倍最近三日与全窗差改成0.20倍日均中位数，保留中心化残差与分块项，降低无持续方向证据的近期追踪。',edits=[('.25*(e[-min(n,3):].mean()-e.mean())', '.20*np.median(e.mean(axis=1))')])

record(BRANCH,WEEK,48,'日前六日高估7.14至69.96元、MAE123.48，当前日前归因27.52万元远高于负荷1.86万元；将日前残差0.65增至0.85，并使锚点也使用0.55倍日均中位数中心，保留负荷校准；不把近期高估加深视为必然趋势。',edits=[('.65*(e-e.mean(axis=0))', '.85*(e-e.mean(axis=0))'),('anchor[:,0] = np.maximum(0,current[:,0]+.50*d.mean())', 'anchor[:,0] = np.maximum(0,current[:,0]+.50*d.mean())\n    anchor[:,2] += .55*np.median(e.mean(axis=1))')])

record(BRANCH,WEEK,49,'负荷六日高估11.90至13.11MW已有完整加性校准；中长期六日高估1.97至2.29元、日前高估2.33至3.78元而原代码未校准中长期；为情景和锚点增加0.80倍样本收缩的中长期日均中位数，保留负荷和日前处理；负归因不是调低负荷校准的理由。',edits=[('return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])', 'shift = .80*n/(n+1.)*np.median((ha[:,:,1]-hf[:,:,1]).mean(axis=1))\n    out[:,:,1] += shift\n    anchor[:,1] += shift\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])')])

record(BRANCH,WEEK,50,'负荷MAE0.77MW，日前MAE22.52元但bias1.73且日均混合，当前日前归因1.92万元；中长期六日低估稳定2.06至2.42元；日前中心化残差0.65增至0.85，中长期收缩系数0.50增至0.80，保留弱日前位置与原预测锚点，不预设日前误差方向。',edits=[('.65*(e-e.mean(axis=0))', '.85*(e-e.mean(axis=0))'),('.50*n/(n+2.)', '.80*n/(n+2.)')])

record(BRANCH,WEEK,5,'负荷MAE仅0.79MW；中长期六日均低估1.45至2.24元，日前六日均高估0.28至11.33元，当前日前归因2.13万元；保留确定性收缩校准，将中长期0.50和日前0.65系数均改为0.80；归因负值不作为过校准证明。',edits=[('.50*n/(n+2.)','.80*n/(n+2.)'),('.65*n/(n+2.)','.80*n/(n+2.)')])

record(BRANCH,WEEK,6,'负荷MAE1.07MW而日前110.66元，固定日前归因27.50万元；日前首六小时实际高41.58元其余块低26至39元，日均正负交替；中心化日前残差0.65增至0.85、全局0.15降至0.10、分块0.20增至0.35，保留原预测锚点以限制短窗外推。',edits=[('.65*(e-e.mean(axis=0))+.15*e.mean()+.20*block','.85*(e-e.mean(axis=0))+.10*e.mean()+.35*block')])

record(BRANCH,WEEK,7,'负荷比六日稳定0.932至0.937且源策略已校准；日前五日实际较低、固定日前归因35.46万元与当前25.13万元；为原本仅校准负荷的锚点加入半幅日前全局偏差，保留原有日前离散场景，不能把敏感性当作可达收益。',edits=[('anchor[:,0] = np.maximum(0,current[:,0]*(1+r.mean()))','anchor[:,0] = np.maximum(0,current[:,0]*(1+r.mean()))\n    anchor[:,2] += .50*e.mean()')])

record(BRANCH,WEEK,8,'六日负荷比0.921至0.936、日前实际高28.14至32.71元；固定负荷归因18.69万元、当前2.74万元仍高于日前；将负荷中心收缩分母0.75降至0.50、中心系数0.95至1.00，并将中心化残差0.65降至0.45，反映稳定偏差但保持有限收缩。',edits=[('n/(n+.75)','n/(n+.50)'),('1+.95*center+.65*(r-r.mean(axis=0))','1+1.00*center+.45*(r-r.mean(axis=0))'),('1+.95*center)','1+1.00*center)')])

record(BRANCH,WEEK,9,'负荷与日前偏差均较小，源策略已包含负荷分布；中长期六日日均实际高2.19至2.76元且当前中长期归因607.54元；在历史场景中新增0.75倍样本收缩的中长期日均中位数校准，保留原预测锚点，不从小归因推断大额改善。',edits=[('out[:,:,2] = current[None,:,2]','out[:,:,2] = current[None,:,2]\n    out[:,:,1] += .75*n/(n+2.)*np.median((ha[:,:,1]-hf[:,:,1]).mean(axis=1))')])

record(BRANCH,WEEK,10,'负荷六日均高估0.31至1.49MW而源策略中心仅两项各0.10，固定负荷归因1.63万元；日前MAE123.13且仍为主要敏感项，保留原日前不确定性处理；将负荷分块和全局中心系数各增至0.40，修正小而重复的偏差并不外推绝对幅度。',edits=[('.10*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)+.10*r.mean()', '.40*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)+.40*r.mean()')])

record(BRANCH,WEEK,11,'负荷MAE19.31MW但bias0.45，日均比率偏正而日均加性误差变号；固定负荷归因12.12万元远高于日前0.61万元；从固定加入加性负荷中心化扰动与弱分块中心，避免逐小时比率推动整体偏移；日前六日低估26.97至39.51元采用收缩中位数修正，未来持续性不确定。',body='''
n = len(hf)
d = ha[:,:,0]-hf[:,:,0]
block = np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]+.80*(d-d.mean(axis=0))+.25*n/(n+2.)*block)
e = ha[:,:,2]-hf[:,:,2]
out[:,:,2] += .70*n/(n+2.)*np.median(e.mean(axis=1))
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(BRANCH,WEEK,12,'负荷六日低估12.04至16.08MW、日前六日低估23.27至29.05元且源策略已修正情景；当前负荷和日前负归因仅为受控输入敏感性，不证明过校准；将未校准日前的锚点加入0.75倍日前均值偏差，使同一正偏差信息一致进入锚点，保留负荷结构。',edits=[('anchor[:,0] = np.maximum(0,current[:,0]+center)','anchor[:,0] = np.maximum(0,current[:,0]+center)\n    anchor[:,2] += .75*e.mean()')])

record(BRANCH,WEEK,13,'负荷MAE0.87MW，日前MAE128.74且日均五负一正、正日64.52元；当前日前归因19.31万元；原策略叠加三种位置估计，本次改为收缩的日均中位数0.45与分块均值0.20，残差0.70增至0.85，避免把单日波动当稳定偏移。',edits=[('.70*(e-e.mean(axis=0))+.20*e.mean()+.35*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)+.30*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)', '.85*(e-e.mean(axis=0))+n/(n+2.)*(.45*np.median(e.mean(axis=1))+.20*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6))')])

record(BRANCH,WEEK,14,'负荷与中长期六日均高估且源代码已有修正；日前六日实际高1.80至31.20元、当前日前归因13.32万元；在0.35倍分块日前偏差基础上增加0.30倍日均中位数，保留残差及锚点权重，承认短窗价格噪声仍大。',edits=[('out[:,:,2] += .80*(e-e.mean(axis=0))+.35*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)', 'out[:,:,2] += .80*(e-e.mean(axis=0))+.35*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)+.30*np.median(e.mean(axis=1))')])

record(BRANCH,WEEK,15,'负荷bias接近零但仍有4.10MW离散，日前bias0.01元；中长期六日实际低0.99至1.87元；保留已建模负荷不确定性，在情景新增0.75倍样本收缩的中长期日均中位数，避免忽略重复小偏差；当前该项敏感性仅288元，不假定大收益。',edits=[('out[:,:,2] += .35*(e-e.mean(axis=0))+.05*e.mean()', 'out[:,:,2] += .35*(e-e.mean(axis=0))+.05*e.mean()\n    out[:,:,1] += .75*n/(n+2.)*np.median((ha[:,:,1]-hf[:,:,1]).mean(axis=1))')])

record(BRANCH,WEEK,16,'负荷实际连续高约15MW，负荷负归因不能证明该校准过量；日前六日均高估但第五日86.69元明显较大，当前日前归因21.32万元；保留负荷修正，将日前中心改为0.20倍分块均值加0.30倍日均中位数，分散单日对位置估计的影响。',edits=[('.30*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)', '.20*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)+.30*np.median(e.mean(axis=1))')])

record(BRANCH,WEEK,17,'负荷六日五日实际较低、MAE20.08MW，分块误差0.04/-9.75/-1.85/-8.23MW；固定负荷归因27.01万元、当前14.07万元；保留加性联合残差，把负荷分块中心系数0.20提高至0.45，仍不把五日同向外推为确定过程。',edits=[('.20*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)', '.45*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)')])

record(BRANCH,WEEK,18,'负荷MAE0.99MW而日前120.47元，固定日前归因37.95万元、当前28.55万元；日前日均有正负且小时误差远大于均值；将日前中心化残差0.70增至0.90，保留稳健中心与原预测锚点，体现价格分布宽度而不直接外推日均。',edits=[('.70*(e-e.mean(axis=0))+center', '.90*(e-e.mean(axis=0))+center')])

record(BRANCH,WEEK,19,'负荷MAE36.48MW而bias接近零、逐日实际误差正负切换，单日小时比率均值2.201不代表总量倍增；固定负荷归因20.04万元主导；从固定加入加性中心化负荷扰动与弱分块中心，价格只校准六日稳定低估约2.62元的中长期项，日前MAE4.06保持原值；大离散下六日分布仍不充分。',body='''
n = len(hf)
d = ha[:,:,0]-hf[:,:,0]
block = np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]+.85*(d-d.mean(axis=0))+.15*n/(n+3.)*block)
out[:,:,1] += .75*n/(n+2.)*np.median((ha[:,:,1]-hf[:,:,1]).mean(axis=1))
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(BRANCH,WEEK,20,'负荷MAE16.52MW但bias0.26，源策略已有加性负荷场景；中长期六日实际高0.61至2.16元，固定该项归因5704元、当前3224元；将中长期0.20倍均值改为0.75倍样本收缩日均中位数，保留负荷和日前处理，末日回落使全量校准证据有限。',edits=[('.20*(ha[:,:,1]-hf[:,:,1]).mean()', '.75*n/(n+2.)*np.median((ha[:,:,1]-hf[:,:,1]).mean(axis=1))')])

record(BRANCH,WEEK,21,'负荷六日实际均较高0.74至10.82MW，固定负荷归因13.65万元、当前8.43万元；源策略对负荷中心仅均值和中位数各0.20；分别提高为0.40与0.30，保留加性联合离散及日前模型，不用较高小时比率直接推整体倍数。',edits=[('.20*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)+.20*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)', '.40*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)+.30*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)')])

record(BRANCH,WEEK,22,'日前六日高估34.42至37.93元且源策略已接近全量位置修正，当前日前归因仅124元；负荷MAE17.36MW、当前负荷归因5.96万元，六小时误差方向不一；为仅校准日前的锚点增加0.35倍负荷分块及全局加性偏差，与已有场景方向协调但保留大幅收缩。',edits=[('anchor[:,2] += .95*e.mean()', 'anchor[:,2] += .95*e.mean()\n    anchor[:,0] = np.maximum(0,current[:,0]+.35*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)+.35*d.mean())')])

record(BRANCH,WEEK,23,'负荷六日均高估3.04至3.90MW且MAE约等于bias，固定负荷归因4.32万元、当前0.77万元；将负荷残差0.95降至0.50、情景和锚点中心统一为0.55倍分块加0.35倍全局，强调重复小偏差；日前六日低估，沿用原日前模型并不由敏感性增减反推效果。',edits=[('.95*(d-d.mean(axis=0))+.40*block_load+.25*d.mean()', '.50*(d-d.mean(axis=0))+.55*block_load+.35*d.mean()'),('.30*block_load+.20*d.mean()', '.55*block_load+.35*d.mean()')])

record(BRANCH,WEEK,24,'负荷和中长期连续低估且源代码已有处理；日前前四日实际低30至40元，后两日反为高12.09和2.02元，当前日前归因19.11万元；将场景和锚点日前分块中心0.65降到0.45，保留0.90残差与有限近期差项，承认方向变化但不预设新阶段持续。',edits=[('.65*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)', '.45*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)')])

record(BRANCH,WEEK,25,'负荷六日实际高2.47至3.20MW、日前亦六日低估3.68至26.51元，当前负荷/日前敏感性5797/4676元；日前中位数系数由0.40改为0.70乘样本收缩，并让锚点承接已使用的0.80倍负荷均值修正，保留价格锚点以限制六日证据外推。',edits=[('.40*np.median(e.mean(axis=1))', '.70*n/(n+1.)*np.median(e.mean(axis=1))'),('return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])', 'anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]+.80*d.mean())\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])')])

record(BRANCH,WEEK,26,'负荷六日小幅高估已在源策略校准；中长期六日低估0.89至3.02元、日前低估2.50至5.79元，归因两项很小且方向有交互；在情景与锚点同步增加0.65倍样本收缩的两类价格日均中位数，保持价差一致处理，不声称小敏感性带来大改善。',edits=[('return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])', 'for j in (1,2):\n        shift = .65*n/(n+2.)*np.median((ha[:,:,j]-hf[:,:,j]).mean(axis=1))\n        out[:,:,j] += shift\n        anchor[:,j] += shift\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])')])

record(BRANCH,WEEK,27,'负荷六日均高估但日均从0.22至20.53MW变化大，MAE24.45；固定负荷归因30.59万元、当前7.41万元；将情景和锚点的0.60分块加0.40总均值中心改为0.45分块加0.40日均中位数，保留完整加性残差并适度收缩位置估计，避免六日均值精度过强假设。',edits=[('.60*bd+.40*d.mean()', '.45*bd+.40*np.median(d.mean(axis=1))')])

record(BRANCH,WEEK,28,'日前六日均高估19.73至40.94元，bias32.11接近MAE35.77；固定日前归因7.89万元、当前2.38万元；将情景及锚点的全局日前中心0.15增至0.30，中心化离散0.85降至0.60；负荷负归因不代表过校准，保留原负荷处理。',edits=[('.85*(e-e.mean(axis=0))', '.60*(e-e.mean(axis=0))'),('+.15*e.mean()', '+.30*e.mean()')])

record(BRANCH,WEEK,29,'负荷MAE27.82MW远大于2MW偏差，小时比率均值与加性误差不一致；固定负荷归因19.71万元，实际超额成本15.20万元；从固定改用加性负荷残差场景并弱收缩分块和全局中心，保留原预测锚点与价格，六日不能识别完整尾部。',body='''
n = len(hf)
d = ha[:,:,0]-hf[:,:,0]
b = np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]+.85*(d-d.mean(axis=0))+n/(n+2.)*(.20*b+.20*d.mean()))
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(BRANCH,WEEK,30,'负荷六日低估1.19至4.65MW，日前前五日低估而末日高估48.31元；固定日前归因4.21万元、负荷1.63万元；加入负荷收缩中位数和联合中心化残差，日前用0.55倍残差与弱日均中位数保留末日冲击，不能仅凭末日认定新偏差。',body='''
n = len(hf)
d = ha[:,:,0]-hf[:,:,0]
e = ha[:,:,2]-hf[:,:,2]
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]+.60*(d-d.mean(axis=0))+.70*n/(n+2.)*np.median(d.mean(axis=1)))
out[:,:,2] += .55*(e-e.mean(axis=0))+.25*n/(n+2.)*np.median(e.mean(axis=1))
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')
