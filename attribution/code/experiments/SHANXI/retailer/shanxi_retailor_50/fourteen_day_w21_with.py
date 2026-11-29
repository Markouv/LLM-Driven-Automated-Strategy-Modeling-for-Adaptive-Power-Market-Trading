"""Kov: explicit week 21 with-attribution judgments; no candidate testing."""
from record_fourteen_day_proposals import record

B = 'with_attribution'
W = 21

record(B,W,1,'DA实际减预测六日为54、-50、-111、-53、-57、-1，固定归因DA约47.7万元、当前输入敏感性约34.9万元；负向均值出现五日但首日相反，不外推趋势；保留日残差分散，将DA六小时块均值系数0.40增至0.65，负荷与申报规则沿用。',edits=[('.40*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)','.65*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)')])
record(B,W,2,'六日负荷比均在1.004至1.015，负荷归因3.19万元而DA仅422元，实际缺额成本3.44万元；一致小幅低估支持温和均值修正，但六日不足确认长期偏差；负荷全局均值系数由0.10增至0.45，保留0.85中心化残差。',edits=[('+.10*r.mean()','+.45*r.mean()')])
record(B,W,3,'负荷六日实际减预测均为负13至20MW、负荷比0.913至0.949，固定负荷归因36.5万元、当前28.8万元；现有情景已校准但基准情景仍原负荷；把权重2的基准负荷按0.75倍六小时块比值校准，保留原联合情景与价格处理，不认定未来持续。',edits=[('return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])','anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]*(1+.75*block))\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])')])
record(B,W,4,'六日负荷实际均略高0.37至1.57MW，负荷归因7778元、DA5417元，DA日均残差正负反复；从已知固定策略新增负荷小幅全局校准与中心化日误差，负荷均值0.60、分散0.50，保留原价格和权重2原预测锚点；短样本不支持价格均值方向。',body='''
n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.85,1.15)-1
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.50*(r-r.mean(axis=0))+.60*r.mean()))
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')
record(B,W,5,'DA六日实际减预测全负、均值-8.50元，固定DA归因2.50万元；负荷均值近零但归因1.15万元，故从固定新增0.50倍DA全局均值及0.50中心化DA残差、0.65中心化负荷残差的联合情景；保留权重2原预测，不把六日负误差视为永久偏差。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.85,1.15)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.65*(r-r.mean(axis=0))))
e = ha[:,:,2]-hf[:,:,2]
out[:,:,2] += .50*(e-e.mean(axis=0))+.50*e.mean()
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')
record(B,W,6,'DA六日均低于预测28至46元，MAE39.45与偏差38.03接近，当前DA输入敏感性2.64万元；负荷日均正负混合且归因较大，保留其分散建模；仅把既有DA历史及近三日混合中心系数0.80增至1.00，原预测锚点仍保留，不推断趋势。',edits=[('+.80*center','+1.00*center')])
record(B,W,7,'负荷比六日0.927至0.940支持沿用负荷校准；DA六小时块残差约-51、-85、12、-43元，固定DA归因39.1万元、当前27.6万元，存在时段差异且首末日均值近零；把DA纯全局0.55均值改成0.30全局加0.35块均值，保留0.85残差分散。',edits=[('+.55*e.mean()','+.30*e.mean()+.35*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)')])
record(B,W,8,'负荷六日比值1.012至1.023、四块实际均高，负荷归因4.56万元而DA仅2595元；从固定增加0.65块负荷均值与0.80中心化负荷残差，保留原预测锚点及价格；DA稳定低估30元但归因有限，本次优先负荷，小样本不作长期保证。',body='''
n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.80,1.20)-1
block = np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.80*(r-r.mean(axis=0))+.65*block))
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')
record(B,W,9,'六日价差方向全对、DA误差MAE3.81且固定DA归因为0，负荷归因2.86万元；负荷日均残差正负混合，沿用其分散；删除原策略DA0.95中心化残差及0.10均值注入，使价格保持当前预测；依据精度和方向证据，并非以当前负归因认定过校准。',edits=[('out[:,:,2] += .95*(e-e.mean(axis=0))+.10*e.mean()','out[:,:,2] = current[None,:,2]')])
record(B,W,10,'负荷日均残差-0.4、-6.4、-11.1、0.3、2.2、5.5MW，均值小于18.76MW的MAE，负荷归因15.3万元显著大于DA；不把后半段回升外推，保留完整中心化负荷分散，将块均值0.25和全局0.20均降至0.10，价格处理不变。',edits=[('+.25*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)+.20*r.mean()','+.10*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)+.10*r.mean()')])

record(B,W,11,'DA的MAE103.81远高于10.98元净偏差、日均有反向，固定归因24.5万元及当前18.0万元；负荷归因亦大且已有加性情景；本次把DA中心化逐日残差由0.90恢复至1.00，保留0.25稳健块中心和负荷校准，不将六日均值外推。',edits=[('.90*(e-e.mean(axis=0))','1.00*(e-e.mean(axis=0))')])
record(B,W,12,'负荷六日实际比预测稳定高14至15MW，比值1.080至1.085，四块残差14.01、13.87、14.05、16.09MW；固定负荷归因5.59万元，当前负敏感性不代表可达后悔值或过校准；保持整体校准强度1，将情景及锚点负荷中心改为0.50全局比值加0.50块比值，捕捉块差异，价格处理沿用。',edits=[('+.50*(r-r.mean(axis=0))+r.mean()','+.50*(r-r.mean(axis=0))+.50*r.mean()+.50*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)'),('current[:,0]*(1+r.mean())','current[:,0]*(1+.50*r.mean()+.50*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6))')])
record(B,W,13,'DA六日残差全负、均值-44.23元，块均值-4、-36、-64、-73元，固定DA归因34.35万元、当前29.27万元；负荷近乎无偏；把DA块均值系数0.20增至0.50，保留全局0.20及分散0.70，避免纯均值掩盖时段差异，六日尚不足判断持续性。',edits=[('+.20*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)','+.50*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)')])
record(B,W,14,'负荷六日稳定低估3.6至4.4MW；DA日均正负交替且MAE98元、固定DA归因25.54万元明显占主导；从固定新增联合情景，负荷0.75全局均值与0.60中心化残差，DA0.80中心化残差加0.35块均值，权重2原预测锚点保留，不外推日序趋势。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.80,1.20)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.60*(r-r.mean(axis=0))+.75*r.mean()))
e = ha[:,:,2]-hf[:,:,2]
out[:,:,2] += .80*(e-e.mean(axis=0))+.35*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')
record(B,W,15,'负荷总体偏差仅-0.17MW但块残差2.19、0.84、-1.46、-0.90MW，负荷归因4.07万元远高于价格，价差方向六日全对；温和增加负荷块均值系数0.30至0.50、保留完整负荷中心化分散和原价格建模；块差异仍可能为短样本波动。',edits=[('+.30*b_load','+.50*b_load')])
record(B,W,16,'负荷六日稳定低估16.4至17.1MW；DA六日均低于预测且四块残差-48、-56、-23、1元，固定DA归因35.19万元、负荷3.91万元；从固定新增负荷加性均值0.90及中心化0.50、DA中心化0.75与块均值0.60，锚点负荷修正0.70均值；不因六日一致而假定未来永久偏差。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
d = ha[:,:,0]-hf[:,:,0]
out[:,:,0] = np.maximum(0,current[None,:,0]+.50*(d-d.mean(axis=0))+.90*d.mean())
e = ha[:,:,2]-hf[:,:,2]
out[:,:,2] += .75*(e-e.mean(axis=0))+.60*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]+.70*d.mean())
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])
''')
record(B,W,17,'负荷日均误差交替正负、MAE22.47MW远大于0.71MW偏差，固定负荷归因22.41万元、当前21.08万元；原策略已有完整加性日残差，块均值7.17、-9.40、1.53、-2.13可能含噪声；把负荷块中心系数0.45降至0.25，保留分散及已稳定负向DA中心。',edits=[('+.45*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)','+.25*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)')])
record(B,W,18,'DA日均残差4、14、16、-16、-27、35元无一致方向，MAE59.67元，固定DA归因11.41万元、当前6.49万元；负荷中心已采用均值与中位数混合；本次DA中心化日残差0.65增至0.85以保留双向误差，块均值维持0.20，不外推最后一日。',edits=[('.65*(e-e.mean(axis=0))','.85*(e-e.mean(axis=0))')])
record(B,W,19,'负荷六日日均五正一负、块均值均正但首块8.88MW更高，MAE22.87MW显示分散大；固定负荷归因28.20万元且实际缺额成本16.51万元；在现有0.25全局负荷中心上加0.25六小时块均值，保留0.90加性中心化分散及价格，短样本仅作部分修正。',edits=[('+.25*d.mean()','+.25*d.mean()+.25*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)')])
record(B,W,20,'DA六日五负一正且四块均负，末块-56.33元明显低于前三块，固定DA归因37.64万元、当前26.81万元；将DA块均值系数0.35增至0.55，保留中心化分散0.65与近三日均值0.20，兼顾时段差异和均值不稳定，不推断未来走势。',edits=[('+.35*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)','+.55*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)')])

record(B,W,21,'负荷MAE24.74MW、日均残差含-15.91与9.21MW反向极值，负荷归因16.98万元远高于DA4893元；保留完整加性中心化误差，将0.40块均值中心改成0.20块均值加0.20每日块均值的跨日中位数，减小单日影响且不减少总中心系数；六日不能判定末块正偏持续。',edits=[('+.40*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)','+.20*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)+.20*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)')])
record(B,W,22,'DA六日均低于预测约35至37元且已有强均值校准，当前DA输入敏感性2676元；负荷MAE15.25MW、固定归因11.93万元及当前11.78万元，第一日比值1.304提示乘法不稳；保留加性负荷处理，把中心化残差0.90恢复至1.00，均值中心与价格不变，承认六日尾部分布不确定。',edits=[('.90*(d-d.mean(axis=0))','1.00*(d-d.mean(axis=0))')])
record(B,W,23,'负荷六日日均五负一正、四块前三块为负，MAE22.44MW且固定负荷归因34.46万元、当前33.42万元；现有情景校准而锚点未校准；给权重2锚点增加0.50倍负荷块加性均值，保留原分散及DA处理，均值偏移仅部分应用以保留短样本不确定性。',edits=[('return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])','anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]+.50*block_load)\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])')])
record(B,W,24,'DA六日均为负22.69至81.19元、固定归因44.70万元；LT实际六日均高1.18至2.50元且归因2.27万元，负荷稳定小幅低估；从固定构造联合情景：DA0.90中心化残差加0.65块中心，LT0.80均值，负荷0.60分散加0.70全局中心，保留权重2原预测；不外推负误差长期持续。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.80,1.20)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.60*(r-r.mean(axis=0))+.70*r.mean()))
out[:,:,1] += .80*(ha[:,:,1]-hf[:,:,1]).mean()
e = ha[:,:,2]-hf[:,:,2]
out[:,:,2] += .90*(e-e.mean(axis=0))+.65*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')
record(B,W,25,'负荷六日实际均高15.6至16.6MW、比值1.090至1.095，块残差末块17.99MW较高，固定负荷归因6.24万元；当前负敏感性不能直接解释为过校准；保持整体负荷校准为1，把情景和锚点纯全局均值改为0.60全局加0.40块比值，保留价格处理和中心化分散。',edits=[('+.50*(r-r.mean(axis=0))+r.mean()','+.50*(r-r.mean(axis=0))+.60*r.mean()+.40*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)'),('current[:,0]*(1+r.mean())','current[:,0]*(1+.60*r.mean()+.40*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6))')])
record(B,W,26,'负荷六日实际均低0.72至1.42MW、比值0.992至0.996，固定负荷归因1.71万元而两价格各214元；把情景与锚点负荷全局均值系数0.85增至1.00，保留0.75中心化分散及价格不变；六日同向允许本次修正，不保证持续。',edits=[('+.85*r.mean()','+1.00*r.mean()')])
record(B,W,27,'负荷六日五日实际减预测为负12.9至16.9MW、一次正1.74MW，MAE27.66MW且固定负荷归因30.28万元；现有比值截断可能压缩大误差，改用原MW加性中心化误差及0.80块均值，锚点同样0.80块均值，保持分散系数1.05与价格；不假定异常日重复。',edits=[('r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1','r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1\n    d = ha[:,:,0]-hf[:,:,0]\n    bd = np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)'),('current[None,:,0]*(1+1.05*(r-r.mean(axis=0))+.90*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6))','current[None,:,0]+1.05*(d-d.mean(axis=0))+.80*bd'),('current[:,0]*(1+.90*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6))','current[:,0]+.80*bd')])
record(B,W,28,'DA六日残差14、-49、-112、-86、-101、-99元，四块均负、固定DA归因58.23万元；负荷稳定低估约4.4MW但归因较小；从固定新增DA0.85中心化残差加0.65块及0.15全局均值，负荷0.60分散加0.75均值，原预测锚点权重2；保留首日反向不外推单调过程。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.80,1.20)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.60*(r-r.mean(axis=0))+.75*r.mean()))
e = ha[:,:,2]-hf[:,:,2]
out[:,:,2] += .85*(e-e.mean(axis=0))+.65*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)+.15*e.mean()
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')
record(B,W,29,'负荷六日均值正负交替但块残差-1.94、1.98、-3.94、-2.00MW体现时段差异，负荷归因7.98万元远高于DA648元；现有全局中心0.25难表达块差异，增加0.25块比值中心并保留0.90分散及价格；仅部分吸收六日块均值。',edits=[('+.25*r.mean()','+.25*r.mean()+.25*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)')])
record(B,W,30,'负荷六日低估3.16至5.51MW、比值1.018至1.031，负荷归因3.82万元、实际缺额成本4.33万元；现有情景中心已校准，新增权重2锚点0.75全局负荷比值修正，保留原联合分散及价格；小幅一致偏差支持部分锚点校准而非未来保证。',edits=[('return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])','anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]*(1+.75*r.mean()))\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])')])

record(B,W,31,'DA净偏差0.33元远小于18.78元MAE，六日日均正负反复且四块均值幅度不超过1.54元；负荷归因4.17万元为主、DA归因5185元；删去DA0.15全局及0.20块均值修正，保留0.85中心化分散和负荷策略；短窗缺乏均值方向证据，并非据负贡献判断过校准。',edits=[('+.15*e.mean()+.20*b','')])
record(B,W,32,'DA六日实际减预测-8.78至-12.20元、四块约-10至-11元，偏差与MAE接近；固定DA归因6041元而负荷4.81万元，负荷方向混合；仅将稳健DA日均中位数中心系数0.35增至0.75，保留既有分散、负荷和LT校准，不把一致六日当长期保证。',edits=[('+.35*np.median(e.mean(axis=1))','+.75*np.median(e.mean(axis=1))')])
record(B,W,33,'负荷六日比值0.992至0.997且MAE1.30接近1.03MW净偏差，固定负荷归因1.55万元；DA虽然稳定低估约10元但固定归因0、方向全对；保持完整负荷块和全局中心，将中心化负荷分散由1.00降至0.75以温和收缩小样本噪声，价格不变。',edits=[('1.00*(r-r.mean(axis=0))','.75*(r-r.mean(axis=0))')])
record(B,W,34,'负荷六日均低估0.32至2.40MW，比值全高于1，四块均正且末块2.52MW较高，负荷归因3.61万元、实际缺额成本3.63万元；把原0.25全局中心改为0.55全局加0.15块中心，保留0.95分散，价格不变；部分校准保留六日估计误差。',edits=[('+.25*r.mean()','+.55*r.mean()+.15*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)')])
record(B,W,35,'负荷六日实际均低11至20MW、DA六日均低36.5至39.8元，固定负荷归因41.29万元及DA3.70万元；原情景已校准但原预测锚点未校准；给权重2锚点负荷加0.70全局比值修正、DA加0.80全局均值修正，保留原联合分散，不外推负荷均值的逐日变化。',edits=[('return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])','anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]*(1+.70*r.mean()))\n    anchor[:,2] += .80*e.mean()\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])')])
record(B,W,36,'六日价差方向全对、DA偏差0.07元及MAE3.82元、固定DA归因0，负荷归因5.14万元为主；沿用负荷分散与块校准，删去DA0.65中心化残差和0.20全局均值注入，保持当前DA预测；依据精度与方向一致性，不将当前诊断当可实现后悔值。',edits=[('out[:,:,2] += .65*(e-e.mean(axis=0))+.20*e.mean()','out[:,:,2] = current[None,:,2]')])
record(B,W,37,'DA六日实际均低24至35元，LT实际均高约2元，固定归因分别30958、6543元；负荷稳定小幅低估约0.95MW；从固定新增DA0.50中心化残差及0.75全局加0.15块中心、LT0.75均值、负荷0.60中心化与0.60均值，保留权重2原预测；不假定末日更负代表趋势。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.85,1.15)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.60*(r-r.mean(axis=0))+.60*r.mean()))
out[:,:,1] += .75*(ha[:,:,1]-hf[:,:,1]).mean()
e = ha[:,:,2]-hf[:,:,2]
out[:,:,2] += .50*(e-e.mean(axis=0))+.75*e.mean()+.15*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')
record(B,W,38,'负荷六日比值1.092至1.098且实际缺额成本13.64万元；DA六日实际均低19至70元、第三块-70.49元，固定DA归因27.69万元、负荷4.37万元；从固定建立负荷0.85全局中心和0.50分散、DA0.75中心化及0.65块中心，锚点负荷0.75全局修正；六日时段规律保留不确定性。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.50*(r-r.mean(axis=0))+.85*r.mean()))
e = ha[:,:,2]-hf[:,:,2]
out[:,:,2] += .75*(e-e.mean(axis=0))+.65*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+.75*r.mean()))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])
''')
record(B,W,39,'DA均值偏差4.31元小于22.78元MAE、六日日均四负两正，固定DA归因7644元、当前7662元；负荷均值近零且已有分散；把DA中心化残差0.50增至0.75，保留0.30日均中位数中心与原预测锚点，不据最后两日正残差外推。',edits=[('.50*(e-e.mean(axis=0))','.75*(e-e.mean(axis=0))')])
record(B,W,40,'DA六日五负一正且块均值-74、-20、-57、-42元，固定DA归因44.39万元、当前30.49万元；负荷稳定小幅高估但本次聚焦DA；在既有0.20全局中心上新增0.35块均值，保留0.80分散及权重3原预测，防止六日时段均值被完全采信。',edits=[('+.20*e.mean()','+.20*e.mean()+.35*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)')])

record(B,W,41,'负荷六日实际低13.81至15.10MW、固定负荷归因21.04万元及当前9.28万元，价格固定归因均为0；末块负荷残差-15.86MW比第二块-13.59更大；把情景与锚点的1.00全局负荷比值中心改为0.60全局加0.40块中心，整体强度不变，保留分散并承认六日块估计误差。',edits=[('+1.00*r.mean()','+.60*r.mean()+.40*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)')])
record(B,W,42,'负荷六日日均五正一近零，比值均超过1，固定负荷归因2.80万元、当前2.75万元；末块残差略负、前三块正，保留既有0.30块中心，增加全局中心0.25至0.50；价格误差相较负荷经济贡献较小，沿用，六日仅支持温和调整。',edits=[('+.25*r.mean()','+.50*r.mean()')])
record(B,W,43,'DA六日残差-6、48、-88、-36、-42、-56元，MAE114.54明显大于净偏差29.84元，固定DA归因33.06万元、当前22.00万元；把DA中心化分散0.50增至0.85，保留0.35均值及已校准锚点、加性负荷；保留正向日而不推断负误差将一直持续。',edits=[('.50*(e-e.mean(axis=0))','.85*(e-e.mean(axis=0))')])
record(B,W,44,'DA六日日均全负且四块均负，固定DA归因53.48万元、当前36.17万元；后两日更负不足证明趋势；把DA全局均值0.15增至0.30、块均值0.30增至0.40，保留0.85中心化分散及负荷校准，LT负贡献不作为取消校准依据。',edits=[('+.15*e.mean()+.30*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)','+.30*e.mean()+.40*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)')])
record(B,W,45,'DA固定归因37.39万元、当前27.33万元，块残差6、-13、-36、-72元而日均有反向；将纯0.35日均中位数中心改为0.20日均中位数加0.35块均值，保留0.90分散及负荷和LT策略；用部分块修正体现时段差异，不把负LT敏感性解读成可达收益。',edits=[('+.35*np.median(e.mean(axis=1))','+.20*np.median(e.mean(axis=1))+.35*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)')])
record(B,W,46,'负荷均值误差近零但MAE19.27MW、六日日均交替正负，负荷固定归因20.46万元及当前19.67万元，实际缺额成本12.96万元；把加性中心化负荷残差0.95恢复至1.00，保留低强度均值及块中心和已有DA校准；完整保留已见分散但不扩张未见尾部。',edits=[('.95*(d-d.mean(axis=0))','1.00*(d-d.mean(axis=0))')])
record(B,W,47,'负荷六日日均全正4.61至24.36MW、固定负荷归因11.44万元及实际缺额成本15.14万元；原情景已有加性中心而锚点仍未校准；给权重1.5锚点增加0.65倍负荷块均值，保留DA双向分散与LT处理；不用末日比值1.275外推增长。',edits=[('return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[1.5,np.ones(n)])','anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]+.65*b_load)\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[1.5,np.ones(n)])')])
record(B,W,48,'负荷六日实际均高2.05至18.67MW、四块均正，固定负荷归因7.71万元且实际缺额成本11.45万元；把负荷块比值中心0.60增至0.85、保留0.95分散和权重2原预测锚点及价格；后两日较高仅纳入普通均值，不外推趋势。',edits=[('+.60*b_load','+.85*b_load')])
record(B,W,49,'负荷六日实际稳定低12.61至13.44MW、MAE等于13.12MW净偏差，固定负荷归因19.28万元、当前8.17万元；既有锚点和情景中心已全量按块与全局加性校准；把中心化负荷分散0.90降至0.65，保留偏差中心及价格，减少六日细小跨日波动对情景的影响。',edits=[('.90*(d-d.mean(axis=0))','.65*(d-d.mean(axis=0))')])
record(B,W,50,'DA日均残差6、-1、-10、3、0、-4元，无稳定方向，MAE19.83元且固定DA归因2.10万元；负荷误差小、归因6412元；从固定增加DA0.65中心化分散加0.15块均值及负荷0.50中心化比值分散加0.15全局均值，原预测锚点权重2，LT保持预测；不将LT负归因当过校准结论。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.90,1.10)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.50*(r-r.mean(axis=0))+.15*r.mean()))
e = ha[:,:,2]-hf[:,:,2]
out[:,:,2] += .65*(e-e.mean(axis=0))+.15*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')
