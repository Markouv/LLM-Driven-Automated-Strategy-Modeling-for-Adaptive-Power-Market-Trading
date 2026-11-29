"""Kov: week 47 with-attribution, fifty manually specified one-proposal cases.
Only static recording; no policy execution or economic candidate selection.
"""
from record_fourteen_day_proposals import record

BRANCH = 'with_attribution'
WEEK = 47

def edit(sid, evidence, old, new):
    record(BRANCH, WEEK, sid, evidence + '；仅六日证据，不假定延续；归因是固定模型贡献及受控输入敏感性，非部署后悔值，未据负贡献判定过校准。', edits=[(old,new)], source_kind='previous_strategy.py')

edit(1, '001负荷比六日0.9428—0.9441且误差标准差1.43，固定负荷贡献164302元，日前贡献94315元；保留负荷及日前中心校准，把负荷中心化扰动0.35降至0.20，减少稳定比例周的逐时样本抖动', '.35*(r-r.mean(axis=0))', '.20*(r-r.mean(axis=0))')
edit(2, '002负荷误差标准差33.79且逐日均差跨零，固定负荷贡献349645元、当前敏感性271230元；实际缺额和超额成本约96687及110635元；把确定性锚点权重2降至1，提升已有联合负荷样本相对权重，不把微弱价格偏差当主因', 'np.r_[2.,np.ones(n)]', 'np.r_[1.,np.ones(n)]')
edit(3, '003负荷误差标准差6.87，当前负荷敏感性43819元，前版只使用负荷中心而日前已有扰动；在联合情景补入0.60倍中心化负荷比例残差，保留负荷与日前同日配对和已重复的日前下修', '    out = np.repeat(anchor[None],n,axis=0)\n', '    out = np.repeat(anchor[None],n,axis=0)\n    out[:,:,0] = np.maximum(0,anchor[None,:,0]+current[None,:,0]*.60*(r-r.mean(axis=0)))\n')
edit(4, '004日前误差标准差83.75、六日均差正负交替，固定日前贡献201724元、当前167829元；不据末两日外推方向，把已有中心化日前扰动0.60提高至0.85以保留更多不确定性，弱中心不变', '.60*(e-e.mean(axis=0))', '.85*(e-e.mean(axis=0))')
edit(5, '005日前标准差129.91，日均实际减预测从23、42、32、14、24到-37，分块均差也跨零；当前日前敏感性130251元不能识别持续均偏；把日前分块中心系数0.70降至0.45，完整保留已配对的日前和负荷残差', '.70*n/(n+2.)*np.repeat(np.median(e[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6)', '.45*n/(n+2.)*np.repeat(np.median(e[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6)')
edit(6, '006负荷比六日0.9380—0.9419，误差标准差1.74，固定负荷贡献177630元；前版只修正比例中心90%，现增至100%以对应重复六日的约6%高估，保留高波动日前联合建模', '.90*np.median(r.mean(axis=1))', '1.00*np.median(r.mean(axis=1))')
edit(7, '007负荷实际减预测由前3日10—12降至后3日0.6—6.2，比例仍多数高于1；固定负荷贡献40467元，当前负敏感性不证明过校准；负荷中心改为全窗日中位数与最近最多3日日均值各半，降低旧偏差滞后但不外推趋势', '1.00*np.median(r.mean(axis=1))', '(.50*np.median(r.mean(axis=1))+.50*r[-min(n,3):].mean())')
edit(8, '008负荷六日均差-14.68至-15.94、标准差1.76，固定负荷贡献207909元；已校准中心保留，把中心化负荷扰动0.45缩为0.25以抑制窄比例误差的采样抖动；当前日前负敏感性不单独用于改价格', '.45*(r-r.mean(axis=0))', '.25*(r-r.mean(axis=0))')
record(BRANCH,WEEK,9,'009前版固定；负荷六日实际减预测0.43—0.91，日前六日均差均正1.60—14.50；固定负荷与日前贡献8112及4303元。采用0.80倍负荷日中位比例中心、0.65倍日前日中位中心及0.50倍同日中心化日前残差，锚点权重2；短窗不确认偏差持续，未调用优化或验收。',body='''n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.8,1.2)-1
e = ha[:,:,2]-hf[:,:,2]
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+.80*np.median(r.mean(axis=1))))
anchor[:,2] += .65*n/(n+1.)*np.median(e.mean(axis=1))
out = np.repeat(anchor[None],n,axis=0)
out[:,:,2] += .50*(e-e.mean(axis=0))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')
edit(10, '010日前日均差六日均负-21.76至-48.59，四块均差-34.26至-39.07，固定日前贡献51461元；分块中心差异较弱，把日前中心0.70块加0.30总均改为0.40块加0.60总均，保留总校准强度和残差、负荷模型', '.70*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)+.30*e.mean()', '.40*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)+.60*e.mean()')

edit(11, '011负荷六日均差均负-0.53至-1.04、四块-0.59至-0.91，固定负荷贡献14583元且价格贡献各不足166元；把加性负荷中心从0.75块加0.25日中位改为0.25块加0.75日中位，增强同向小偏差的跨时段汇聚，残差保留', '.75*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)+.25*np.median(d.mean(axis=1))', '.25*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)+.75*np.median(d.mean(axis=1))')
edit(12, '012日前标准差124.75、日均偏差正负交替且四块含-30及+21，固定日前贡献221612元、当前177535元；将日前块中心系数0.60降至0.35，保持完整中心化日前扰动，避免短窗块均差形成过强确定性方向', '.60*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)', '.35*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')
edit(13, '013日前实际减预测六日日均32.74—34.80、标准差4.76，固定日前贡献9212元；前版0.80乘n/(n+2)衰减较大，将日前中心改为1.00乘n/(n+0.50)，仍保留短历史收缩及价格扰动、零负荷中心', '.80*n/(n+2.)*np.median(e[:,:,2].mean(axis=1))', '1.00*n/(n+.50)*np.median(e[:,:,2].mean(axis=1))')
record(BRANCH,WEEK,14,'014前版固定；负荷六日实际减预测2.94—3.74且比例1.0160—1.0197，日前日均均正17.01—30.17；固定贡献负荷9555元、日前11596元。新策略负荷比例中心0.90、日前日中位中心0.70并保留0.60中心化残差，使用锚点与同日情景；六日尚不能确认延续或增长趋势，不外推。',body='''n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.8,1.2)-1
e = ha[:,:,2]-hf[:,:,2]
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+.90*np.median(r.mean(axis=1))))
anchor[:,2] += .70*n/(n+1.)*np.median(e.mean(axis=1))
out = np.repeat(anchor[None],n,axis=0)
out[:,:,2] += .60*(e-e.mean(axis=0))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')
edit(15, '015负荷比六日0.9200—0.9266、负荷标准差2.20，固定负荷贡献236899元、当前166883元，实际超额成本32748元；将负荷中心系数0.80乘n/(n+2)改为1.00乘n/(n+0.25)，对应重复的约8%高估；波动很大的日前模型不作方向外推', '.80*n/(n+2.)*np.median(r.mean(axis=1))', '1.00*n/(n+.25)*np.median(r.mean(axis=1))')
edit(16, '016日前六日日均实际减预测15.33—36.98且四块均正，当前日前敏感性11399元；把日前总日中心和块中心系数各0.35提高至0.45，维持n/(n+2)收缩和0.50扰动，适度吸收重复低估而不追随单日峰值', '(.35*np.median(e.mean(axis=1))+.35*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6))', '(.45*np.median(e.mean(axis=1))+.45*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6))')
edit(17, '017日前标准差178.37，日均误差有+42、-136、+14，固定日前贡献470066元、当前355137元；提高已有中心化日前残差系数0.80至1.00，保留极端日及同日负荷配对，稳健中心不变，不把单个负峰外推', '.80*(e[:,:,2]-e[:,:,2].mean(axis=0))', '1.00*(e[:,:,2]-e[:,:,2].mean(axis=0))')
edit(18, '018负荷日均误差前两日-22.58和-19.87，后3日-10.61、0.93、-13.15，标准差25.98；固定负荷贡献382980元；将负荷全日中心0.30中位拆为0.15中位与0.15最近最多3日均差，保留0.70块中心与完整残差，温和适应近期幅度变化', '.30*np.median(d.mean(axis=1))', '(.15*np.median(d.mean(axis=1))+.15*d[-min(n,3):].mean())')
edit(19, '019日前六日日均误差全负-31.84至-61.11，虽标准差184.93仍有重复方向，固定日前贡献398134元、当前296580元；把日前块中心系数0.35增至0.65，保留n/(n+2)收缩及全幅残差，不以敏感性当可获利润', '.35*n/(n+2.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)', '.65*n/(n+2.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')
edit(20, '020负荷标准差31.96、六日日均跨零且最后一天-15.15，固定负荷贡献162508元、当前154852元，实际缺额68659元及超额31434元；将确定性锚点权重1.5降为1以增加既有联合残差权重，不把末日单点当长期负中心', 'np.r_[1.5,np.ones(n)]', 'np.r_[1.,np.ones(n)]')

edit(21, '021日前六日5日均差为负，四块均差-33.67至-43.15，固定日前贡献318628元、当前179601元；把日前中心0.55日中位加0.40块中位改为0.75日中位加0.20块中位，总幅度不变，以跨块汇聚减少小样本分块波动', '(.55*np.median(price_error.mean(axis=1))+.40*np.repeat(np.median(price_error.reshape(n,4,6).mean(axis=2),axis=0),6))', '(.75*np.median(price_error.mean(axis=1))+.20*np.repeat(np.median(price_error.reshape(n,4,6).mean(axis=2),axis=0),6))')
edit(22, '022日前标准差124.99，日均均差含+5.78与-62.58，固定日前贡献354834元、当前195900元；将日前中心化残差0.75增至1.00，保留同日联合负荷和日前误差及已有负偏中心，不用均差替代分布', '.75*(e-e.mean(axis=0))', '1.00*(e-e.mean(axis=0))')
edit(23, '023负荷标准差27.78且日均均差-2.25至14.09，当前负荷敏感性143064元；实际缺额49443元及超额43262元；将加性中心化负荷扰动0.85增至1.00，保留当前中心和日前同日残差配对，兼顾双向偏差', '.85*(d-d.mean(axis=0))', '1.00*(d-d.mean(axis=0))')
edit(24, '024日前均误差实际减预测仅4.06而标准差127.11，六日日均正负交替，固定日前贡献233312元；在日前块与全日中心的现有等权组合外加入n/(n+3)收缩，锚点和情景一起改，保留0.90中心化波动，避免短窗不稳定均值过度决定方向', '.50*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)+.50*np.median(e.mean(axis=1))', 'n/(n+3.)*(.50*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)+.50*np.median(e.mean(axis=1)))')
record(BRANCH,WEEK,25,'025前版固定；负荷六日日均误差-0.83至-1.28，固定负荷贡献15536元，日前贡献仅92元；新加性负荷中心采用0.75日中位和0.25块中位，乘n/(n+0.5)，并加入0.50中心化负荷残差；价格维持输入。实际超额11852元支持处理负荷高估，但六日不保证延续。',body='''n = len(hf)
d = ha[:,:,0]-hf[:,:,0]
c = n/(n+.5)*(.75*np.median(d.mean(axis=1))+.25*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6))
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]+c)
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,anchor[None,:,0]+.50*(d-d.mean(axis=0)))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')
edit(26, '026负荷比六日0.9423—0.9452、误差标准差1.55，固定负荷贡献162082元；已有完整比例中心保留，把中心化负荷扰动0.30降至0.15，减少稳定偏差下的残差采样抖动；日前均差弱且较分散，不追加方向性校准', '.30*(r-r.mean(axis=0))', '.15*(r-r.mean(axis=0))')
edit(27, '027日前标准差192.87，六日日均跨零且块均差+13.45至-72.75；固定日前贡献369708元、当前217200元；日前中心由0.05全日加0.55块改为0.25全日加0.35块，总校准幅度与全幅残差保留，减少极短块样本的独立中心影响', '(.05*np.median(e.mean(axis=1))+.55*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6))', '(.25*np.median(e.mean(axis=1))+.35*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6))')
edit(28, '028负荷前3日均差约-4.5，后3日均差均在-15.52至-15.06，比例从约0.977降至0.925；固定负荷贡献98347元、当前50812元；将负荷日中心改为0.25全窗日中位加0.75最近最多3日日中位，再乘原0.95，响应已重复三日变化而不外推斜率', '.95*np.median(r.mean(axis=1))', '.95*(.25*np.median(r.mean(axis=1))+.75*np.median(r[-min(n,3):].mean(axis=1)))')
edit(29, '029负荷标准差32.39、四块均差-12.28至+6.50，固定负荷贡献326991元远大于日前3327元，实际缺额72026元及超额100950元；保持既有加性块中心，锚点权重2降至1，让完整负荷联合残差更充分参与数值决策', 'np.r_[2.,np.ones(n)]', 'np.r_[1.,np.ones(n)]')
edit(30, '030负荷六日日均误差-2.94至-3.60，比例0.9813—0.9849，固定负荷贡献43392元、当前31576元，实际超额6514元；将负荷中心0.65乘n/(n+2)改为1.00乘n/(n+0.5)，吸收重复高估并保持短样本收缩，价格模型保留', '.65*n/(n+2.)*np.median(safe_ratio(ha[:,:,0].sum(axis=1),hf[:,:,0].sum(axis=1))-1)', '1.00*n/(n+.5)*np.median(safe_ratio(ha[:,:,0].sum(axis=1),hf[:,:,0].sum(axis=1))-1)')

edit(31, '031负荷日均误差跨零、标准差6.46，固定负荷贡献67898元、当前57743元，实际超额40288元与缺额15781元同时存在；负荷中心化残差从0.65增至0.85，保留原有近期中心混合及稳定的日前下修，扩展双向负荷样本', '.65*(d-d.mean(axis=0))', '.85*(d-d.mean(axis=0))')
edit(32, '032负荷六日日均实际减预测2.97—3.81，比例1.0163—1.0201，实际缺额6454元；当前负荷负敏感性不等于过校准；基于重复低估，将负荷中心0.90乘n/(n+1)改为1.00乘n/(n+0.5)，仍保留短窗收缩和扰动', '.90*n/(n+1.)*np.median(r.mean(axis=1))', '1.00*n/(n+.5)*np.median(r.mean(axis=1))')
edit(33, '033日前六日日均实际减预测9.87—29.24，四块均正20.85—25.07，固定日前贡献9605元、当前8063元；日前中心由0.65乘n/(n+2)增为0.85乘n/(n+1)，保留0.50残差和既有负荷近期中心，对重复同向误差适度校准', '.65*n/(n+2.)*np.median(e.mean(axis=1))', '.85*n/(n+1.)*np.median(e.mean(axis=1))')
edit(34, '034日前六日均差-36.77至-39.74且标准差5.66，固定日前贡献34140元、当前10042元；日前中心0.95乘n/(n+0.5)改为1.00乘n/(n+0.25)，减少反复稳定偏差的残留；长期价格末日反向不足确认新持续过程，不由其负归因推断过校准', '.95*n/(n+.5)*np.median(e[:,:,2].mean(axis=1))', '1.00*n/(n+.25)*np.median(e[:,:,2].mean(axis=1))')
record(BRANCH,WEEK,35,'035前版固定；负荷六日日均实际减预测2.43—4.12，标准差4.65，固定负荷贡献21967元，实际缺额21943元；日前六日日均均负但贡献1879元。采用0.90倍加性负荷日中位中心及0.65中心化负荷残差，日前使用0.65乘n/(n+2)日中位中心；保留锚点及同日情景，不推断未来延续。',body='''n = len(hf)
e = ha-hf
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]+.90*n/(n+.5)*np.median(e[:,:,0].mean(axis=1)))
anchor[:,2] += .65*n/(n+2.)*np.median(e[:,:,2].mean(axis=1))
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,anchor[None,:,0]+.65*(e[:,:,0]-e[:,:,0].mean(axis=0)))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')
edit(36, '036负荷六日日均实际减预测16.53—19.06，四块均正16.67—18.51，固定负荷贡献48070元，实际缺额55822元；将加性块中心0.80乘n/(n+2)改为1.00乘n/(n+0.5)，加强重复低估校准，申报上限仍由共同接口限制', '.80*n/(n+2.)*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)', '1.00*n/(n+.5)*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)')
record(BRANCH,WEEK,37,'037前版固定；负荷六日日均实际减预测3.18—3.90、标准差1.51，固定负荷贡献10057元，实际缺额20890元，而两价格归因均小；采用0.95倍负荷加性日中位中心并以n/(n+0.5)收缩，加入0.50倍中心化负荷残差，价格沿用输入；六日一致性仅为当前证据，不保证持续。',body='''n = len(hf)
d = ha[:,:,0]-hf[:,:,0]
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]+.95*n/(n+.5)*np.median(d.mean(axis=1)))
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,anchor[None,:,0]+.50*(d-d.mean(axis=0)))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')
edit(38, '038日前标准差157.48、日均均差+57.70后出现-37.05及-13.87，固定日前贡献363207元、当前281372元；将日前块算术均值中心权重0.20降为0.10，保留0.35块中位及完整残差，降低单次幅度对中心的影响而不删除大扰动情景', '.20*n/(n+2.)*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)', '.10*n/(n+2.)*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)')
edit(39, '039负荷六日日均误差-0.91至+0.38，均偏-0.19远小于标准差4.95，固定负荷贡献32179元、当前28343元；对锚点和情景的既有负荷中心统一增加n/(n+2)收缩，完整负荷残差不变，避免短窗近零均差被过早当作确定性修正', '.45*np.median(d.mean(axis=1))+.40*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)', 'n/(n+2.)*(.45*np.median(d.mean(axis=1))+.40*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6))')
edit(40, '040负荷标准差20.64、逐日均差跨零、分块-6.74至+4.46，固定负荷贡献176933元、当前150359元；实际缺额65899元与超额28048元；将锚点权重2降至1以增加既有完整加性残差的相对贡献，保留块中心及日前模型', 'np.r_[2.,np.ones(n)]', 'np.r_[1.,np.ones(n)]')

record(BRANCH,WEEK,41,'041前版固定；日前六日日均实际减预测28.96—34.95、四块约30—31，负荷5日小幅高估且标准差1.61；固定负荷及日前贡献12395元和7553元。新策略采用0.95乘n/(n+0.5)日前日中位中心、0.35价格残差，同时0.70乘n/(n+1)负荷加性日中位与0.50负荷残差；同日配对，短窗不保证持续。',body='''n = len(hf)
e = ha-hf
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]+.70*n/(n+1.)*np.median(e[:,:,0].mean(axis=1)))
anchor[:,2] += .95*n/(n+.5)*np.median(e[:,:,2].mean(axis=1))
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,anchor[None,:,0]+.50*(e[:,:,0]-e[:,:,0].mean(axis=0)))
out[:,:,2] += .35*(e[:,:,2]-e[:,:,2].mean(axis=0))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')
edit(42, '042负荷六日均差-3.97至-5.45，四块均差-4.28至-5.14，固定负荷贡献89243元、当前69144元；将原纯块负荷中心改为0.30块中位加0.70全日日中位，保留0.85乘n/(n+1)幅度与0.90残差，汇聚相近时段偏差而不放大价格弱均偏', '.85*n/(n+1.)*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)', '.85*n/(n+1.)*(.30*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)+.70*np.median(d.mean(axis=1)))')
edit(43, '043负荷六日日均实际减预测2.73—3.82、标准差1.78且比例约1.015—1.020，固定负荷贡献9550元；保留原比例中心，负荷中心化扰动0.35缩至0.20，降低窄比例误差的样本抖动；当前负贡献不能单独说明过校准', '.35*current[None,:,0]*(r-r.mean(axis=0))', '.20*current[None,:,0]*(r-r.mean(axis=0))')
edit(44, '044日前标准差148.41，六日日均误差+21、+2、-31、+21、-74、+13，固定日前贡献367657元、当前254517元；把确定性锚点权重3降至1.5，增强已有联合残差的相对参与，保留弱中心且不外推孤立-74日', 'np.r_[3.,np.ones(n)]', 'np.r_[1.5,np.ones(n)]')
edit(45, '045日前实际减预测总均值-2.08而标准差162.68，六日日均正负交替、四块跨零，固定日前贡献291351元、当前219282元；日前纯块中心由1.00乘n/(n+1)改为0.65乘n/(n+2)，保留全幅日前残差和重复负荷高估校准，缩弱不稳定价格中心', '1.00*n/(n+1.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)', '.65*n/(n+2.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')
record(BRANCH,WEEK,46,'046前版固定；负荷六日均差-14.83至-18.80、比例0.9105—0.9280，固定负荷贡献235934元而两价格贡献各174元，实际超额182143元。采用负荷比例中心0.60日中位加0.40块中位并乘0.95，加入0.70中心化比例残差；价格沿用输入，锚点加同日情景保留波动，短窗不保证延续。',body='''n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.65,1.35)-1
center = .95*(.60*np.median(r.mean(axis=1))+.40*np.repeat(np.median(r.reshape(n,4,6).mean(axis=2),axis=0),6))
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+center))
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+center+.70*(r-r.mean(axis=0))))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')
edit(47, '047负荷标准差22.16、日均均差跨零，固定负荷贡献103627元、当前86123元，实际缺额59078元；将锚点权重2降为1，让已有完整加性负荷残差及配对日前误差获得更大相对权重，保留弱块中心不追逐首日高值', 'np.r_[2.,np.ones(n)]', 'np.r_[1.,np.ones(n)]')
record(BRANCH,WEEK,48,'048前版固定；负荷总均差-0.70、标准差5.69且六日均差有正有负，固定负荷贡献43780元远大于价格贡献，实际缺额9277元和超额31998元。采用0.60乘n/(n+2)负荷日中位中心和0.85中心化加性负荷残差，价格保留、锚点权重1；不因小均偏推出稳定过程。',body='''n = len(hf)
d = ha[:,:,0]-hf[:,:,0]
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]+.60*n/(n+2.)*np.median(d.mean(axis=1)))
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,anchor[None,:,0]+.85*(d-d.mean(axis=0)))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[1.,np.ones(n)])''')
edit(49, '049日前六日日均实际减预测7.00—9.79、四块8.05—9.45，标准差5.13，固定日前贡献847元；负荷是主要归因且已用完整残差。日前中心由0.45乘n/(n+2)块中位改为0.80乘n/(n+1)全日日中位，吸收重复小偏差并增强汇聚，负荷结构保留', '.45*n/(n+2.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)', '.80*n/(n+1.)*np.median(e.mean(axis=1))')
edit(50, '050负荷六日5日日均实际减预测为正，块均差-1.15、11.23、11.40、4.22，固定负荷贡献124587元、当前108715元，实际缺额117574元；块中心系数0.60增至0.80并保持n/(n+2)收缩及0.95残差，适度处理已见低估，不把高波动日外推成趋势', '.60*n/(n+2.)*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)', '.80*n/(n+2.)*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)')
