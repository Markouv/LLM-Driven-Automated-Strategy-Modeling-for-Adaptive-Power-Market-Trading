"""Kov: week 19 with-attribution, explicitly authored single proposals."""
from record_fourteen_day_proposals import record
B='with_attribution'
W=19

record(B,W,1,'六日日前MAE152.83、固定日前归因165899元，12—17时实际减预测均值−71.09而日均符号混合；保留联合离差结构，将日前六小时块中心系数0.25增至0.40，谨慎使用时段信息而不假定每天同向。当前策略日前输入敏感性144591元仅作定位。',edits=[('.25*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)','.40*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)')])
record(B,W,2,'六日负荷比1.001—1.014，负荷MAE4.93且固定负荷归因39672元，日前仅374元；日均负荷误差较小，保留0.10中心，仅把负荷中心化情景幅度0.70增至0.85以覆盖小时波动，不据六天推断长期偏移。',edits=[('.70*(r-r.mean(axis=0))','.85*(r-r.mean(axis=0))')])
record(B,W,3,'六日实际负荷日均均低于预测6.58—18.79，固定负荷归因381398元；日前均值正负交替，六小时块为12.46/−43.13/−14.30/9.56且日前归因161180元。保留负荷模型，把日前0.75全日中心改为0.40全日加0.35块中心，分辨时段而不过度依赖单日。',edits=[('.75*e.mean()','.40*e.mean()+.35*block_price')])
record(B,W,4,'六日日前MAE141.17、方向误判0—11小时，固定日前归因242285元；LT实际减预测每天1.45—1.91，负荷比仅1.002—1.009。由固定策略加入同日日前中心化残差0.85及块中心0.35、LT均值0.75和负荷均值0.50修正；原预测权重2保留，六天不能证明偏差持续。',body='''n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.85,1.15)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.50*r.mean()))
e = ha[:,:,2]-hf[:,:,2]
block = np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)
out[:,:,2] += .85*(e-e.mean(axis=0))+.35*block
out[:,:,1] += .75*(ha[:,:,1]-hf[:,:,1]).mean()
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])''')
record(B,W,5,'六日日前实际减预测均负0.86—9.45，LT均正1.19—2.05，负荷日均接近零但实际超额成本8919元；固定日前/负荷归因17344/10023元。由固定策略加入同日负荷离差0.70、日前离差0.55及均值0.60、LT均值0.70，保留权重2原预测，避免把小负荷偏差当成持续水平。',body='''n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.90,1.10)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.70*(r-r.mean(axis=0))))
e = ha[:,:,2]-hf[:,:,2]
out[:,:,2] += .55*(e-e.mean(axis=0))+.60*e.mean()
out[:,:,1] += .70*(ha[:,:,1]-hf[:,:,1]).mean()
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])''')
record(B,W,6,'六日日前实际减预测均为−30.46至−44.93，各块均为负，固定日前归因26567元；负荷误差逐日变化更大，保留其离差建模。将已有日前全窗/近三日混合中心系数0.50提高至0.80，仍保留离差与原预测锚，六日一致性不等于未来必然持续。',edits=[('.50*center','.80*center')])
record(B,W,7,'六日负荷日均均低预测12.43—15.70，固定负荷归因279850元；晚块−17.74较其余块约−12至−13更低，当前负荷输入敏感性28984元。保留总量负偏修正，把负荷全日中心1.00改为0.60全日加0.40块均值，使时段差异部分进入情景；六天块证据仍需收缩。',edits=[('1.00*r.mean()','.60*r.mean()+.40*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)')])
record(B,W,8,'六日负荷比稳定0.979—0.982，固定负荷归因78674元，原预测锚仍未校准；日前误差另有较大波动。仅将权重2的锚负荷按既有0.95块均值修正，避免锚持续携带约2%负荷高估，保留日前情景与报价；六日稳定不保证后续稳定。',edits=[('return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])','anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]*(1+.95*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)))\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])')])
record(B,W,9,'六日负荷实际减预测五日为负，块均值−0.68/−1.59/−0.13/−1.47，固定负荷归因52584元远高于价格各589元；将负荷0.65全日中心改为0.35全日加0.30块中心，保留0.90离差，有限引入块差异而不放大短窗总偏差。',edits=[('.65*r.mean()','.35*r.mean()+.30*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)')])
record(B,W,10,'六日负荷MAE21.81、固定负荷归因233149元，日均符号混合且块均值−3.77/8.79/3.18/0.87；当前负荷输入敏感性143825元。将0.45负荷块中心改为0.25块加0.20全日中心，保持总校准强度并收缩时段噪声；同日联合离差不变，不能由归因数值保证部署增益。',edits=[('.45*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)','.25*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)+.20*r.mean()')])

record(B,W,11,'六日日前实际减预测有末日123.74，其他日−7.53至33.06，固定日前归因128338元；不凭末日假定趋势。把日前块中心由纯均值改为等权均值与逐日块中位数，保留0.90情景离差及0.25中心系数，减小单日对中心的影响；负LT归因不作为过度校准证据。',edits=[('b = np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)','b = np.repeat(.5*e.reshape(n,4,6).mean(axis=(0,2))+.5*np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])
record(B,W,12,'六日负荷比1.080—1.086，实际减预测13.40—14.60，固定负荷归因33095元、当前敏感性17681元；原权重0.75锚仍为未校准负荷。仅将锚负荷按历史平均比例校准，与情景中心一致，日前模型保留；六日稳定偏移仍可能变化。',edits=[('return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[.75,np.ones(n)])','anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]*(1+r.mean()))\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[.75,np.ones(n)])')])
record(B,W,13,'六日前两块日前实际减预测−10.68/−10.94，后两块0.32/7.22，日均符号混合，固定日前归因10590元；将0.40全日中心改为0.20全日加0.20块中心，保持收缩强度并区分时段。LT日均持续负且负归因包含交互，保留原LT校准。',edits=[('.40*e.mean()','.20*e.mean()+.20*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)')])
record(B,W,14,'六日日前MAE107.72而平均偏差仅0.42，方向误判1—8小时，固定日前归因158883元；负荷比1.020—1.024、LT实际减预测均负。由固定策略加入日前0.85中心化离差和0.25块中心、负荷0.85均值、LT0.75均值校准，保留原预测权重2；首块61.07不视为未来必现。',body='''n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.80,1.20)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.85*r.mean()))
out[:,:,1] += .75*(ha[:,:,1]-hf[:,:,1]).mean()
e = ha[:,:,2]-hf[:,:,2]
out[:,:,2] += .85*(e-e.mean(axis=0))+.25*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])''')
record(B,W,15,'六日固定负荷归因37160元、两价格归因均零，负荷前三块实际减预测1.45/1.77/0.91而末块−0.98，日均由正转近零；将负荷0.15全日中心改为0.10全日加0.30块中心，保留原离差与价格修正，有限捕捉时段偏差而不外推日均趋势。',edits=[('.15*r.mean()','.10*r.mean()+.30*b_load')])
record(B,W,16,'六日负荷比1.094—1.097，各日实际高于预测15.28—16.85且实际超额成本为零，固定负荷归因36668元；将权重1的原预测锚负荷按已有平均比例校准，情景与日前结构不变，消除锚对稳定正偏修正的稀释；六天证据不保证未来偏差。',edits=[('return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[1.,np.ones(n)])','anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]*(1+r.mean()))\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[1.,np.ones(n)])')])
record(B,W,17,'六日负荷MAE21.24、日均正负交替，固定负荷归因156253元高于日前12964元，实际不足与超额成本21749/25069元；把负荷中心化加性离差幅度0.85改为1.00，按观测幅度保留联合不确定性，中心0.45块不变，避免用近零均值掩盖波动。',edits=[('.85*(d-d.mean(axis=0))','1.00*(d-d.mean(axis=0))')])
record(B,W,18,'六日负荷MAE26.27且某日负荷比1.386，固定负荷归因221449元；加性残差模型可避免异常比值放大。块均值−6.04/−9.34/16.51/−0.12，改0.30块均值中心为0.20块均值加0.20逐日块中位数，保留全部离差，不把单日比例峰值当成持续增长。',edits=[('.30*bd','.20*bd+.20*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)')])
record(B,W,19,'六日负荷日均前五日3.13—4.32、末日−3.73，固定负荷归因50725元，实际超额成本37870元；由固定策略加入0.90负荷加性中心化离差和0.25均值，不将早期正偏全额外推。日前归因14886元，加入0.55离差与0.25块中心，并以0.80 LT均值反映连续正误差；负LT归因不直接决定方向。',body='''n = len(hf)
out = np.repeat(current[None],n,axis=0)
d = ha[:,:,0]-hf[:,:,0]
out[:,:,0] = np.maximum(0,current[None,:,0]+.90*(d-d.mean(axis=0))+.25*d.mean())
e = ha[:,:,2]-hf[:,:,2]
out[:,:,2] += .55*(e-e.mean(axis=0))+.25*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)
out[:,:,1] += .80*(ha[:,:,1]-hf[:,:,1]).mean()
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])''')
record(B,W,20,'六日日前实际减预测末三日−4.34/−10.39/−33.00，前期符号混合，固定日前归因25752元、当前敏感性23229元；将0.55块中心改为0.35块加0.20最近至多三日均值，温和增加近期信息，保留0.65离差和负荷模型，不断言趋势持续。',edits=[('.55*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)','.35*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)+.20*e[-min(n,3):].mean()')])

record(B,W,21,'六日负荷MAE22.59、日均由负到末日10.01且总体近零，固定负荷归因274148元、当前敏感性163000元，实际超额成本84210元；将负荷加性中心化离差0.80提高至1.00，保留0.40块中心，增加对已见双向波动的表示，不据末日推断持续增长。',edits=[('.80*(d-d.mean(axis=0))','1.00*(d-d.mean(axis=0))')])
record(B,W,22,'六日负荷实际减预测−0.39至9.62、块均值6.92/7.19/0.39/3.60，固定负荷归因152541元；将0.50负荷块中心改为0.25块加0.25全日均值，收缩短窗块差异。日前各日−34.12至−37.23稳定，保留已有校准，当前日前负敏感性不解释为过度校准。',edits=[('.50*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)','.25*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)+.25*d.mean()')])
record(B,W,23,'六日负荷五日日均为负、总体−5.80而MAE21.69，固定负荷归因294839元；乘性比值会受预测分母影响。将负荷改为0.95中心化加性残差加0.65块中心，保留负荷与日前同日对应，价格代码不变；负偏不保证延续，保留权重2原预测。',edits=[('out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.95*(r-r.mean(axis=0))+.20*r.mean()))','d = ha[:,:,0]-hf[:,:,0]\n    block_load = np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)\n    out[:,:,0] = np.maximum(0,current[None,:,0]+.95*(d-d.mean(axis=0))+.65*block_load)')])
record(B,W,24,'六日日前日均四日0.05至13.43、两日−81.37/−96.74，固定日前归因166267元、当前敏感性134937元；把0.45全日均值中心改为0.25均值加0.20逐日日均中位数，保留0.90离差以仍表示负尾，防止少数极端日决定全部中心，未断言未来回归。',edits=[('.45*e.mean()','.25*e.mean()+.20*np.median(e.mean(axis=1))')])
record(B,W,25,'六日负荷比1.091—1.096、实际减预测14.78—16.65且超额成本零，固定负荷归因37152元、当前敏感性30670元；把权重1.5锚的负荷按历史平均比例校准，与情景中心一致，保留价格结构与物理上限，短窗稳定仍不代表后续必然持续。',edits=[('return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[1.5,np.ones(n)])','anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]*(1+r.mean()))\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[1.5,np.ones(n)])')])
record(B,W,26,'六日负荷实际减预测均负0.47—1.17，负荷比0.993—0.997，固定负荷归因17481元、价格归因零，实际超额成本17349元；由固定策略改为负荷0.75中心化比例残差加0.85均值，锚同幅校准，价格保持原预测。小误差有经济影响但不保证该偏差延续。',body='''n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.90,1.10)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.75*(r-r.mean(axis=0))+.85*r.mean()))
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+.85*r.mean()))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')
record(B,W,27,'六日负荷日均均负7.02—18.17，四块亦均负，固定负荷归因413243元、实际超额成本61675元；将权重1锚负荷按已有0.90块比例中心校准，保留1.05离差及价格结构，避免锚持续带入高估；日间负偏幅度变化保留为不确定性。',edits=[('return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[1.,np.ones(n)])','anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]*(1+.90*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)))\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[1.,np.ones(n)])')])
record(B,W,28,'六日负荷日均正负混合，首块实际减预测−2.21而其他块0.46/0.25/−0.13，固定负荷归因61740元高于日前8467元；将负荷块中心系数0.40提高到0.60，保留0.95离差与原预测锚，适度使用首块高估信息，不把块均值当成已证实长期规律。',edits=[('.40*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)','.60*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)')])
record(B,W,29,'六日负荷日均三正三负、总体实际减预测−0.27，固定负荷归因57932元而两价格为零；将负荷全日中心系数0.65降至0.25，保留0.90离差，避免把近零且符号交替的中心噪声强化。LT原校准保留，归因负值不直接解释为校准过度。',edits=[('.65*r.mean()','.25*r.mean()')])
record(B,W,30,'六日负荷实际减预测均正2.44—5.33，首末块5.10/6.22高于中间2.86/2.82，固定负荷归因30774元；把负荷1.00全日中心改为0.65全日加0.35块中心，保持总体强度而部分区分时段，保留0.90离差与价格模型，六天时段差异仍有噪声。',edits=[('1.00*r.mean()','.65*r.mean()+.35*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)')])

record(B,W,31,'六日日前日均五负一正、块均值−7.46/−13.08/4.47/−1.26，固定日前归因7638元；将0.25全日中心改为0.15全日加0.20块中心，仍明显收缩，保留负荷离差以应对主导的负荷归因54137元；六天块均值未证明持续。',edits=[('.25*e.mean()','.15*e.mean()+.20*b')])
record(B,W,32,'六日负荷MAE4.36、平均实际减预测−0.81且有正日，固定负荷归因52256元远高于价格，实际超额成本19458元；把负荷加性中心化离差0.40提高到0.80，保留0.95均值校准，表示小时不确定性。价格负归因不作为撤销校准依据。',edits=[('.40*(d-d.mean(axis=0))','.80*(d-d.mean(axis=0))')])
record(B,W,33,'六日负荷日均五负一近零、末块−1.11低于其余块约−0.26至−0.46，固定负荷归因20890元、当前敏感性9015元；将权重2锚负荷按情景已有0.50块加0.50全日比例中心校准，价格不改，避免锚保留负荷高估；偏差幅度小仍需保留离差。',edits=[('return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])','anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]*(1+.50*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)+.50*r.mean()))\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])')])
record(B,W,34,'六日负荷MAE4.50、日均多数正但有−1.39，固定负荷归因37404元、日前仅389元；由固定策略加入0.95中心化负荷比例残差加0.25均值，保留权重2原预测。实际超额成本32019元说明仅小幅正中心不足以描述双向小时误差，价格暂按原预测，六日不能推断偏差持续。',body='''n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.80,1.20)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.95*(r-r.mean(axis=0))+.25*r.mean()))
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])''')
record(B,W,35,'六日日前实际减预测均−34.77至−39.77、四块约−37，固定日前归因39708元、当前敏感性18268元；把日前块中心系数0.55提高至0.80，保留原预测权重2和0.75离差，使用一致负偏证据但不完全外推。负荷主导风险仍由原情景描述。',edits=[('.55*b','.80*b')])
record(B,W,36,'六日负荷MAE4.19、日均正负交替且整体仅0.42，固定负荷归因55250元；首末块实际减预测0.96/0.64，中间−0.11/0.18。保留0.10全日中心并加0.20块中心，有限表示日内形状，0.95离差不变，避免小均值掩盖小时风险，不假定时段规律延续。',edits=[('.10*r.mean()','.10*r.mean()+.20*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)')])
record(B,W,37,'六日日前实际减预测全部负17.13—33.46，固定日前归因23388元；LT全部正约1.84—2.06、负荷比1.002—1.008。由固定策略加入日前0.65中心化离差加0.80均值，负荷0.60均值和LT0.80均值，锚日前按0.60均值校准；保留锚与波动，不把六日一致误差当作未来真值。',body='''n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.85,1.15)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.60*r.mean()))
out[:,:,1] += .80*(ha[:,:,1]-hf[:,:,1]).mean()
e = ha[:,:,2]-hf[:,:,2]
out[:,:,2] += .65*(e-e.mean(axis=0))+.80*e.mean()
anchor = current.copy()
anchor[:,2] += .60*e.mean()
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')
record(B,W,38,'六日负荷比前三日约0.996—0.999、后三日均1.094，日前实际减预测六日均负且MAE127.92、固定日前归因184630元；由固定策略加入负荷全窗/最近至多三日0.35/0.65混合中心并收缩0.85、0.50离差，锚同步负荷校准；日前用0.85离差及0.50块中心、LT0.80均值。三日重复变化值得有限近期权重，不能断言永久转变。',body='''n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
center = .35*r.mean()+.65*r[-min(n,3):].mean()
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.50*(r-r.mean(axis=0))+.85*center))
out[:,:,1] += .80*(ha[:,:,1]-hf[:,:,1]).mean()
e = ha[:,:,2]-hf[:,:,2]
out[:,:,2] += .85*(e-e.mean(axis=0))+.50*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+.85*center))
anchor[:,2] += .30*e.mean()
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')
record(B,W,39,'六日日前日均五日为−1.07至−8.28、一天14.01，固定日前归因5633元、当前敏感性5850元；把0.10全日均值中心改为0.30逐日日均中位数，保留0.50离差使正向异常仍有表达，负荷与LT不变；中位数只减少单日影响，不证明负偏未来持续。',edits=[('.10*e.mean()','.30*np.median(e.mean(axis=1))')])
record(B,W,40,'六日日前MAE114.96、方向误判1—8小时，固定日前归因276655元、当前敏感性235346元；把日前中心化离差0.40提高至0.80，保持0.20中心和权重3原预测锚，避免在大幅双向误差下仅依赖点预测。负荷日均稳定负偏由既有模型保留，未预设价格过程。',edits=[('.40*(e-e.mean(axis=0))','.80*(e-e.mean(axis=0))')])

record(B,W,41,'六日负荷比稳定0.931—0.933、日均负偏12.99—14.39，固定负荷归因287805元、当前敏感性30812元，价格归因零；把情景和锚负荷均值系数0.95同时改为1.00，完整采用已见比例中心，保留0.65离差与既定边界，六日一致性不保证未来仍如此。',edits=[('.95*r.mean()','1.00*r.mean()')])
record(B,W,42,'六日负荷日均接近零但12—17时实际减预测2.09、首块−0.64，固定负荷归因41873元；将0.55全日比例中心改为0.25全日加0.30块中心，保持总强度并部分表示时段差异。价格误差日均交替，保留原模型，不把块均值解释为长期模式。',edits=[('.55*r.mean()','.25*r.mean()+.30*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)')])
record(B,W,43,'六日负荷MAE23.85、固定负荷归因287701元、实际超额成本135773元，日均正负均有；将负荷改为0.90中心化加性残差加0.50全日均值以表示绝对波动。日前日均有78.81及−78.08、整体近零且归因135589元，将情景与锚0.95均值系数降至0.35，保留离差，不假定两极端日可重复。',edits=[('out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.40*(r-r.mean(axis=0))+1.00*r.mean()))','d = ha[:,:,0]-hf[:,:,0]\n    out[:,:,0] = np.maximum(0,current[None,:,0]+.90*(d-d.mean(axis=0))+.50*d.mean())'),('.95*e.mean()','.35*e.mean()')])
record(B,W,44,'六日日前MAE151.07、固定日前归因128615元且当前输入敏感性155105元；首块实际减预测−108.71，其他块−31.77/3.68/−5.84。把日前0.30全日中心改为0.15全日加0.30块中心，保留0.85离差，有限加入时段信息；末日−109.64不作为持续趋势依据。',edits=[('.30*e.mean()','.15*e.mean()+.30*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)')])
record(B,W,45,'六日日前五日日均为负3.83—21.10、一日21.62，MAE125.57且固定日前归因185646元；保留0.90离差，把逐日日均中位数中心系数0.20提高至0.35，使用多数日负偏但不让单日正值决定中心，负荷与LT不变，短窗负偏可能变化。',edits=[('.20*np.median(e.mean(axis=1))','.35*np.median(e.mean(axis=1))')])
record(B,W,46,'六日负荷MAE19.63、日均正负混合，固定负荷归因210793元；负荷块均值−2.90/−3.24/1.98/−4.43。把0.25全日中心改为0.15全日加0.25块中心，保留0.95加性离差，有限区分午后与其余时段；日前全部负偏仍按已有校准，不外推负荷日均方向。',edits=[('.25*d.mean()','.15*d.mean()+.25*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)')])
record(B,W,47,'六日LT实际减预测均正1.82—3.51，固定LT归因11403元；原LT仅0.35逐日误差校准，在保留该联合离差基础上加0.45 LT全日均值，使总中心达0.80。日前主导归因265009元且日均交替，保持原情景；当前敏感性63元不等于部署后悔值。',edits=[('.35*(ha[:,:,1]-hf[:,:,1])','.35*(ha[:,:,1]-hf[:,:,1])+.45*(ha[:,:,1]-hf[:,:,1]).mean()')])
record(B,W,48,'六日负荷五日日均为正、一日−1.29，首与第三块实际减预测2.73/3.26、末块−0.78，固定负荷归因34506元；将负荷块中心系数0.35增至0.60，保留0.95联合离差和原预测锚，使用有符号的时段信息而非全日统一上调，六日块规律仍不确定。',edits=[('.35*b_load','.60*b_load')])
record(B,W,49,'六日负荷日均均负11.99—13.54且负荷比0.933—0.936，固定负荷归因275468元、当前敏感性24973元；将权重2锚的负荷按情景既有0.65块加0.35全日加性中心校准，保留离差与价格，不让锚保留重复高估。六日负偏不能证明永久存在。',edits=[('return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])','anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]+.65*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)+.35*d.mean())\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])')])
record(B,W,50,'六日日前MAE20.73、块均值−8.44/6.16/−5.42/1.20，固定日前归因20170元、当前敏感性14999元；将0.15全日中心改为0.10全日加0.25块中心，保留0.90离差，有限表达相反时段偏差。LT负归因有交互且误差很小，不据此修改LT或宣称过度校准。',edits=[('.15*e.mean()','.10*e.mean()+.25*b')])
