"""Kov: fifty separately reasoned first-week proposals; no author-time solves."""
from record_fourteen_day_proposals import record

B = 'with_attribution'
W = 1

record(B,W,1,'负荷误差归因26973元，高于日前7306元；负荷日均比率0.9942—1.0078无稳定方向、超额成本23489元。将固定点预测改为75%幅度的逐日同小时负荷比率情景，日前残差取40%，保留两个原预测伪样本；中长期输入不改。六天有限，不把归因当作可实现收益。',body='''
n = len(hf)
out = np.repeat(current[None], n, axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]), .75, 1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.75*r))
out[:,:,2] += .40*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,2,'负荷六日日均残差全负（−0.16至−2.18MW）、归因41590元、超额成本40154元；日前归因18239元且日均误差多数正。采用85%负荷比率与55%日前残差的同日联合情景，原预测权重为1.5个历史日；保持限价报价。轻微偏差持续性仍待验证，不外推日趋势。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.85*r))
out[:,:,2] += .55*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[1.5,np.ones(n)])
''')

record(B,W,3,'负荷归因35207元，日前8711元；负荷日均先负后正，六日均偏差仅0.21MW，不能把最近三日认定为趋势。以去除同小时历史均值后的80%负荷扰动加25%全样本比率均值构造情景，日前残差取40%，原预测保留两日权重；解决离散风险而弱化不稳定位移。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
adjust = .8*(r-r.mean(axis=0))+.25*r.mean()
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+adjust))
out[:,:,2] += .40*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,4,'负荷归因29362元、日前12143元，负荷均偏差−0.32MW且日均反复换号，日前日均−7.78至13.91元。使用75%负荷和50%日前联合残差情景并加入两日原预测权重，避免只按小均偏差平移；六日不足以确认早间日前偏差长期存在。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.75*r))
out[:,:,2] += .50*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,5,'负荷比率标准差3.7%，归因28561元，日均残差四正两负；日前归因8702元且日均换号。用85%负荷相对残差覆盖离散，日前仅35%残差，原预测占两日权重；不将轻微低估当作永久增量，仍由共同成本模型确定数量。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.85*r))
out[:,:,2] += .35*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,6,'负荷归因35575元、超额成本32826元；日前残差前三日正后三日负，六日平均近零。负荷采用80%比率残差；日前采用45%去同小时均值扰动加20%全局均残差，减少追随样本次序，原预测权重两日。当前输入敏感性不等于部署收益。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.8*r))
e = ha[:,:,2]-hf[:,:,2]
out[:,:,2] += .45*(e-e.mean(axis=0))+.20*e.mean()
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,7,'负荷归因41245元、日前15807元；日前实际减预测六日中五日为负，负荷高估均值0.80MW但最近两日转正。保留80%负荷分散和55%日前残差联合情景，原预测权重两日；不按最近两日改变负荷均值方向，后续仍随已知历史滚动。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.80*r))
out[:,:,2] += .55*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,8,'负荷归因31948元，日前8032元；负荷日均多数接近1，单日比率1.0167不代表持续低估。用80%中心化负荷扰动加25%全局比率均值，日前保留40%误差，原预测权重两日；保留数量风险但抑制单日均值牵引。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.8*(r-r.mean(axis=0))+.25*r.mean()))
out[:,:,2] += .40*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,9,'负荷归因29090元、日前24210元，其中日前首日15674元，不能当作普遍可修复偏差；日前标准差34.03元而均偏差仅−2.19元。采用75%负荷与65%日前联合残差并保留三日原预测权重，分布覆盖优于单点大幅调价，仍只改内部数量评估。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.75*r))
out[:,:,2] += .65*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[3.,np.ones(n)])
''')

record(B,W,10,'六日负荷实际减预测均正0.51—2.63MW、归因23896元；日前归因17244元但日均波动正负都有，中长期仅101元。采用85%负荷比率校准及55%日前残差，保留两日原预测权重；中长期50%残差保留小幅价差交互，不据单次归因改两段价格。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.85*r))
out[:,:,1] += .50*(ha[:,:,1]-hf[:,:,1])
out[:,:,2] += .55*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,11,'负荷归因31654元、日前16928元，负荷均偏差0.26MW且日前均偏差仅−0.12元，主要证据是分散而非位移。以75%负荷和55%日前联合残差、两日原预测权重替代固定点预测；不将小时均值全额外推。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.75*r))
out[:,:,2] += .55*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,12,'负荷归因29581元、日前10829元；负荷平均偏差接近零、最近两日转负但样本不足以确定变化。使用75%负荷比率情景，日前45%残差，两日原预测权重；保留中长期原输入，量化离散而不追随最后一天。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.75*r))
out[:,:,2] += .45*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,13,'负荷归因38034元、日前13710元，日前标准差41.01元明显大于均偏差2.01元，中长期归因411元。保留85%负荷扰动和50%两类价格同日残差，三日原预测权重限制六样本尾部影响；不将单日中长期贡献解释为价格阈值证据。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.85*r))
out[:,:,1:] += .50*(ha[:,:,1:]-hf[:,:,1:])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[3.,np.ones(n)])
''')

record(B,W,14,'负荷归因34989元、日前12749元；日前整体均偏差近零但首6小时五日实际偏高、末6小时五日偏低，不能用全日平均抵消。负荷80%比率情景；日前使用50%六小时块均残差与40%块内偏离，同日配对、两日原预测权重。分时证据仅六日，保留收缩。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.80*r))
e = ha[:,:,2]-hf[:,:,2]
b = np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)
out[:,:,2] += .50*b+.40*(e-b)
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,15,'负荷归因29608元、日前16998元；日前第四日残差12.32元且贡献6289元，其他日方向混合。85%负荷相对残差与55%日前误差同日情景、三日原预测权重；既反映价格决策重要性又不把单日冲击变成永久偏置。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.85*r))
out[:,:,2] += .55*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[3.,np.ones(n)])
''')

record(B,W,16,'负荷归因29020元且均偏差0.03MW，日前归因10632元、六日五日实际低于预测，中长期424元。负荷采用75%中心化比率扰动加25%全局均值，日前55%残差、中长期40%，两日原预测权重；小样本下不全额追随最后一天−10.15元。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.75*(r-r.mean(axis=0))+.25*r.mean()))
out[:,:,1] += .40*(ha[:,:,1]-hf[:,:,1])
out[:,:,2] += .55*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,17,'日前六日日均残差均正、总归因11664元，负荷归因25446元且均偏差较小；下午块偏差10.84元但逐日并非同号。负荷75%比率情景，日前以60%全局均值加45%中心化扰动，原预测权重两日。全日偏置有重复证据，分时形状仍收缩。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.75*r))
e = ha[:,:,2]-hf[:,:,2]
out[:,:,2] += .60*e.mean()+.45*(e-e.mean())
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,18,'负荷归因40188元、日前22562元，日前首日16908元且日均从−14.41逐渐接近零，不能把全窗负偏差直接长期延伸。负荷85%比率扰动；日前50%去小时均值残差加20%全局均值，原预测三日权重，保留风险而弱化旧日偏置。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.85*r))
e = ha[:,:,2]-hf[:,:,2]
out[:,:,2] += .50*(e-e.mean(axis=0))+.20*e.mean()
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[3.,np.ones(n)])
''')

record(B,W,19,'负荷归因28340元、日前13588元；日前全日均值近零，而第7—12小时六日残差均正，末6小时五日负，块均9.87及−15.36元。负荷75%比率，日前60%块均加40%块内残差，两日原预测权重；只利用有重复迹象的分时结构，未假定可达反事实收益。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.75*r))
e = ha[:,:,2]-hf[:,:,2]
b = np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)
out[:,:,2] += .60*b+.40*(e-b)
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,20,'负荷比率标准差4.2%、归因32579元，最近两日实际偏高但此前换号；日前11030元，中长期631元。采用85%负荷相对残差及45%两类价格残差，三日原预测权重抑制有限样本的尾部和最近日偏置；不按单日中长期贡献增加报价自由度。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.85*r))
out[:,:,1:] += .45*(ha[:,:,1:]-hf[:,:,1:])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[3.,np.ones(n)])
''')

record(B,W,21,'负荷归因43319元、超额成本39520元，第四日贡献13498元但其他五日也均正；日前10969元、中长期190元。采用85%负荷比率和45%价格联合残差，原预测两日权重；优先处理重复的数量误差，轻微中长期贡献不支持新报价阈值。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.85*r))
out[:,:,1:] += .45*(ha[:,:,1:]-hf[:,:,1:])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,22,'负荷归因44445元、超额成本41904元，负荷日均五日低于预测；日前8290元，中长期贡献−495元并不能证明过度校准，当前仍为固定策略。采用90%负荷比率和40%日前残差，保留两日原预测权重、中长期不动；六日负荷偏差仍有变号风险。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.90*r))
out[:,:,2] += .40*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,23,'负荷归因34365元、日前13784元；负荷日均正负交替、日前末块均10.55元而全日波动明显。采用80%负荷和50%日前逐日同小时联合残差、两日原预测权重；尚无充分分时稳定证据，不额外扩大末块均值。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.80*r))
out[:,:,2] += .50*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,24,'负荷归因32552元且平均偏差0.03MW；日前归因13257元，残差六日四正两负，第四和第六日均约12元。负荷80%去小时均值扰动加20%全局均值，日前55%残差，两日原预测权重；避免两个高价误差日主导确定性平移。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.80*(r-r.mean(axis=0))+.20*r.mean()))
out[:,:,2] += .55*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,25,'日前归因33744元高于负荷27758元，日前六日均实际偏高0.37—11.81元，但首日贡献21454元使总额集中；中长期−561元是交互贡献。负荷75%比率、日前70%全局均值加55%去全局均值扰动，原预测三日权重；中长期不调整，不把单日货币贡献直接折算校准幅度。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.75*r))
e = ha[:,:,2]-hf[:,:,2]
out[:,:,2] += .70*e.mean()+.55*(e-e.mean())
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[3.,np.ones(n)])
''')

record(B,W,26,'负荷归因44139元、超额成本42437元且日均偏差几乎为零，日前15219元在末日贡献7601元。采用90%中心化负荷比率扰动加25%全局均值，日前50%残差，原预测两日权重；关注重复超额损失，不把第三日高负荷当作趋势。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.90*(r-r.mean(axis=0))+.25*r.mean()))
out[:,:,2] += .50*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,27,'负荷归因39330元、日前23375元，日前第二日贡献11301元且六日日均正负交替；中长期−492元不表示应反向预测。采用85%负荷及60%日前联合残差，三日原预测权重，中长期不动；分布处理较大日前不确定性，避免追逐第二日冲击。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.85*r))
out[:,:,2] += .60*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[3.,np.ones(n)])
''')

record(B,W,28,'负荷归因37726元、日前8280元；末日负荷残差−3.08MW和14个超额小时，其他日也多超额，整体高估0.81MW。采用85%负荷比率和40%日前残差、两日原预测权重；保留整个历史而不将末日单独加权。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.85*r))
out[:,:,2] += .40*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,29,'负荷归因44047元远高于日前5167元，负荷后五日残差均负，六日超额成本43186元。采用90%负荷比率情景和30%日前残差，原预测1.5日权重；优先降低数量对点预测依赖，保留原报价，中长期不校准。六日不能确定偏差长期持续。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.90*r))
out[:,:,2] += .30*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[1.5,np.ones(n)])
''')

record(B,W,30,'负荷归因26037元、日前9466元；负荷日均四正两负，日前整体均偏差−0.27元，均值方向弱。采用80%负荷和40%日前联合残差，两个原预测伪样本；既覆盖负荷3.3%的比率分散，也不预设分时块误差持续。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.80*r))
out[:,:,2] += .40*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,31,'负荷归因32490元，日前仅6293元；负荷多数日实际偏高但超额成本仍28525元，说明均值校准不能替代分散处理。采用80%负荷比率和30%日前残差、两日原预测权重，保持联合日配对；不按数量实际负荷总比率直接放大申报。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.80*r))
out[:,:,2] += .30*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,32,'负荷归因34571元、日前11844元；负荷均偏差仅0.05MW，日前贡献后两日增大而日均误差换号。采用80%中心化负荷扰动加25%全局均比率、50%日前残差，原预测两日权重；不凭两日货币贡献外推增长趋势。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.80*(r-r.mean(axis=0))+.25*r.mean()))
out[:,:,2] += .50*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,33,'负荷归因50151元、超额成本48541元，第二和第六日均有约1.4万元贡献；负荷比率标准差3.9%，日前归因14668元。采用90%负荷比率和45%日前残差、两日原预测权重；高损失跨多个日期，支持分布建模，但不把损失金额当作确定性负荷修正量。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.90*r))
out[:,:,2] += .45*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,34,'负荷日均比率六日均大于1、整体低估1.07MW、归因29544元；日前11712元且首日日均−16.88元随后混合。采用85%负荷比率、45%日前残差，原预测两日权重；保留负荷轻微正偏移，日前不独立设置长期负偏置。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.85*r))
out[:,:,2] += .45*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,35,'负荷归因30694元、日前7691元；负荷日均两端偏负中间偏正，日前−14.69与12.33元均有出现。采用80%负荷和35%日前残差、两日原预测权重；不因两个负荷负偏差日作全额均值平移，也不将极端日前日均外推。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.80*r))
out[:,:,2] += .35*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,36,'负荷归因27228元且均偏差约零，日前12501元、首日贡献6820元；负荷与日前日均都反复换号。采用80%中心化负荷扰动加20%全局均值，日前50%残差、三日原预测权重；避免单个较大日前事件决定整体策略位移。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.80*(r-r.mean(axis=0))+.20*r.mean()))
out[:,:,2] += .50*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[3.,np.ones(n)])
''')

record(B,W,37,'负荷归因30473元、日前10514元；日前六日日均全部负，末6小时也六日全部负，块均−10.97元，负荷均偏差约零。负荷75%比率情景，日前65%块均加40%块内残差，原预测两日权重；重复分时证据支持部分下调，仍不宣称长期持续。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.75*r))
e = ha[:,:,2]-hf[:,:,2]
b = np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)
out[:,:,2] += .65*b+.40*(e-b)
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,38,'负荷归因37380元、日前17241元、中长期1299元集中在末日；负荷日均有变号而日前误差首日偏大。采用85%负荷及55%日前、50%中长期同日残差，原预测两日权重；让价差交互进入内部情景，不用单日归因设计新报价阈值。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.85*r))
out[:,:,1] += .50*(ha[:,:,1]-hf[:,:,1])
out[:,:,2] += .55*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,39,'负荷归因28510元、日前12688元，日前六日五日均值正，末块五日正且均11.17元，负荷日均也多数正。负荷80%比率；日前60%块均和45%块内残差、两日原预测权重；保留有重复证据的形状但不直接照搬单日28元块偏差。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.80*r))
e = ha[:,:,2]-hf[:,:,2]
b = np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)
out[:,:,2] += .60*b+.45*(e-b)
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,40,'负荷比率标准差4.2%、归因41879元，超额成本38616元；日前10765元且六日五日日均负。采用90%负荷比率和50%日前联合残差，原预测两日权重；数量分散证据强于均偏差，仍不将第四日日前−14.39元永久应用。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.90*r))
out[:,:,2] += .50*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,41,'负荷归因27148元、日前26352元，日前第五日贡献16583元且日均残差−9.75元，其他日期并非同方向。采用75%负荷及65%日前联合残差，原预测三日权重；两类误差均重要，但集中事件不足以支持直接大幅均值下调。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.75*r))
out[:,:,2] += .65*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[3.,np.ones(n)])
''')

record(B,W,42,'负荷归因31049元、日前14858元、中长期101元；负荷日均近零且正负交替，日前第三日残差15.98元与贡献5624元。采用80%负荷、55%日前及35%中长期残差，同日配对并加入两日原预测权重；只部分吸收单日冲击，不改变报价上限。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.80*r))
out[:,:,1] += .35*(ha[:,:,1]-hf[:,:,1])
out[:,:,2] += .55*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,43,'负荷归因35418元、日前14167元；最后一日负荷残差4.90MW明显高于其他日，但其负荷贡献3124元并不最大。采用85%中心化负荷比率扰动加25%全局比率中位数，日前50%残差、三日原预测权重；防止将孤立末日负荷上跳外推为趋势。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.85*(r-r.mean(axis=0))+.25*np.median(r)))
out[:,:,2] += .50*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[3.,np.ones(n)])
''')

record(B,W,44,'负荷归因40859元、超额成本37139元，首日贡献15032元但其他五日也稳定为正；日前14006元、标准差35.14元。采用90%负荷比率和50%日前残差、原预测两日权重；处理负荷尾部，同时承认六日不足以稳定识别小时偏置。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.90*r))
out[:,:,2] += .50*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,45,'负荷归因37783元、日前6010元；日前最后一日残差−17.33元但归因仅920元，单凭较大日均误差不应主导修改。采用85%负荷和30%日前残差，原预测两日权重；优先处理负荷六日重复贡献和35570元超额成本，保持中长期与两段价格。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.85*r))
out[:,:,2] += .30*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,46,'负荷归因32160元、日前19141元，日前日均前三日正、后三日负，不能当作稳定单方向偏差。采用80%负荷比率，日前55%去小时均值扰动加20%全局均值，原预测两日权重；保留较高价格风险贡献，避免对近期变号作趋势预测。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.80*r))
e = ha[:,:,2]-hf[:,:,2]
out[:,:,2] += .55*(e-e.mean(axis=0))+.20*e.mean()
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,47,'负荷归因28543元，第一及第四日日均残差约3MW但后两日为负；日前12144元、中长期203元。负荷80%中心化扰动加30%全局均比率，日前50%及中长期35%残差，原预测三日权重；减弱孤立正偏差日驱动的负荷抬升，保留同日价差相关性。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.80*(r-r.mean(axis=0))+.30*r.mean()))
out[:,:,1] += .35*(ha[:,:,1]-hf[:,:,1])
out[:,:,2] += .50*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[3.,np.ones(n)])
''')

record(B,W,48,'负荷归因35540元、日前25354元，其中日前第二日15109元；虽然全日均偏差0.62元很小，首块六日残差均负、第三块六日均正（块均−9.79和14.23元）。负荷80%比率，日前70%块均加50%块内残差、两日原预测权重；重复块形状支持校准但单次冲击仍只部分吸收。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.80*r))
e = ha[:,:,2]-hf[:,:,2]
b = np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)
out[:,:,2] += .70*b+.50*(e-b)
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,49,'负荷归因35989元、日前12908元，中长期−1095元集中第二日，是带交互的反事实贡献而非过度校准证明。负荷日均先后多次换号，采用85%比率残差和50%日前残差，原预测两日权重；中长期保持原输入，不按负贡献反向改预测。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.85*r))
out[:,:,2] += .50*(ha[:,:,2]-hf[:,:,2])
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,50,'负荷归因31360元、日前12045元；负荷均偏差0.04MW且日均比率靠近1，日前末块六日五日负、块均−8.18元。采用80%负荷比率，日前55%块均和40%块内扰动、两日原预测权重；部分利用晚间重复偏差，避免全额拟合六日时段均值。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.80*r))
e = ha[:,:,2]-hf[:,:,2]
b = np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)
out[:,:,2] += .55*b+.40*(e-b)
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')
