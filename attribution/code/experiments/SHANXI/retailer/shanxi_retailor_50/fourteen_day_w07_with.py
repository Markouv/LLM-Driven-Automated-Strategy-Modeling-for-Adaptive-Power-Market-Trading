"""Kov: explicit week-seven WITH proposals, one authored modification per case."""
from record_fourteen_day_proposals import record
B='with_attribution'
W=7

record(B,W,1,'Kov；日前MAE130.28、六日残差均值正负交替，当前日前输入归因206340元而负荷14546元；不据此推定未来方向。保留负荷经验分布，将日前0.40原残差改为0.60去逐时均值扰动加0.20全局均值，扩充不确定性并收缩位置。',edits=[('out[:,:,2] += .40*(ha[:,:,2]-hf[:,:,2])','e = ha[:,:,2]-hf[:,:,2]\n    out[:,:,2] += .60*(e-e.mean(axis=0))+.20*e.mean()')])
record(B,W,2,'Kov；日前实际减预测日均六日中五日为正，均值11.79，负荷MAE4.60且归因22058元；固定策略尚无误差分布。加入配对负荷及日前残差，负荷0.85、日前离散0.65和全局偏置0.50，原预测权重2；六日不足以外推逐时偏置。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.85*r))
e = ha[:,:,2]-hf[:,:,2]
out[:,:,2] += .65*(e-e.mean(axis=0))+.50*e.mean()
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')
record(B,W,3,'Kov；负荷MAE5.02、当前负荷归因22540元，六小时负荷残差由夜间+1.4至晚间−2.6，日均变化较小；将负荷中心由0.25全局均值改为0.45六小时块均值，保留0.95中心化扰动，避免直接学习24个少样本中心。',edits=[('adjust = .95*(r-r.mean(axis=0))+.25*r.mean()','block = np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)\n    adjust = .95*(r-r.mean(axis=0))+.45*block')])
record(B,W,4,'Kov；日前MAE162.84、归因283013元，日均残差−92至+72，负荷实际持续略高于预测而归因仅2499元；从固定加入日前0.65中心化扰动和0.20全局位置，负荷0.60 pooled比率及0.30扰动。短窗方向不稳，保留原预测权重2。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.30*(r-r.mean(axis=0))+.60*r.mean()))
e = ha[:,:,2]-hf[:,:,2]
out[:,:,2] += .65*(e-e.mean(axis=0))+.20*e.mean()
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')
record(B,W,5,'Kov；日前总偏差仅−0.44，但六小时实际减预测+9.2、−5.9、+5.4、−6.9，当前日前归因15570元主要集中两日；把0.25全局偏置改为0.25六小时块中心，保留0.60中心化波动，局部模式仅作收缩估计。',edits=[('out[:,:,2] += .60*(e-e.mean(axis=0))+.25*e.mean()','block = np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)\n    out[:,:,2] += .60*(e-e.mean(axis=0))+.25*block')])
record(B,W,6,'Kov；负荷MAE4.97而均值偏差0.25，当前负荷输入归因15697元高于日前12381元，六日日均比率跨0.988至1.012；负荷经验比率幅度0.80改为1.00以保留实际离散，其他校准不变，不能由归因保证收益。',edits=[('(1+.8*r)','(1+1.00*r)')])
record(B,W,7,'Kov；日前偏差仅−0.27、MAE24.77，当前日前归因18344元且逐日均为正；将0.55原始日前残差替换为0.65去逐时均值波动加0.25全局均值，保留价格风险而弱化六日逐时位置估计。',edits=[('out[:,:,2] += .55*(ha[:,:,2]-hf[:,:,2])','e = ha[:,:,2]-hf[:,:,2]\n    out[:,:,2] += .65*(e-e.mean(axis=0))+.25*e.mean()')])
record(B,W,8,'Kov；日前实际减预测在首六小时+15.9，其余块接近零，当前日前归因22936元；将0.20逐时中心换为0.35六小时块中心，保留0.75中心化扰动，用块内合并降低少量日样本噪声，首块偏差是否延续仍不确定。',edits=[('out[:,:,2] += .75*(e-e.mean(axis=0))+.20*e.mean(axis=0)','block = np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)\n    out[:,:,2] += .75*(e-e.mean(axis=0))+.35*block')])
record(B,W,9,'Kov；日前总体偏差1.10却夜间残差+6.4、晚间−9.3，当前日前归因33195元；将0.65原始日前残差改为0.65中心化波动加0.30六小时块均值，避免完整延用逐时偏置，保留负荷经验分布。',edits=[('out[:,:,2] += .65*(ha[:,:,2]-hf[:,:,2])','e = ha[:,:,2]-hf[:,:,2]\n    block = np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)\n    out[:,:,2] += .65*(e-e.mean(axis=0))+.30*block')])
record(B,W,10,'Kov；固定策略下负荷/日前归因20767/21625元，负荷MAE4.40、日前MAE20.87，日前日均正负交替；加入0.90负荷比率与0.55日前中心化残差加0.20全局均值，原预测权重2，不追逐单日13.1偏差。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.90*r))
e = ha[:,:,2]-hf[:,:,2]
out[:,:,2] += .55*(e-e.mean(axis=0))+.20*e.mean()
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,11,'Kov；日前实际减预测日均五日明显为正、另一日−0.2，均值40.76且各块均正，当前日前归因200981元；把日前全局位置系数0.30提高到0.60，保留0.70去逐时均值波动。六日不保证偏置持续，因此仍保留原预测锚。',edits=[('+.30*e.mean()','+.60*e.mean()')])
record(B,W,12,'Kov；六日日前实际减预测28.8至32.7，负荷比率1.005至1.009，固定日前归因17258元；从固定增加0.85全局日前中心和0.50中心化扰动、0.80负荷全局中心及0.50波动，以跨日一致偏置为主，原预测权重1.5保留不确定性。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.50*(r-r.mean(axis=0))+.80*r.mean()))
e = ha[:,:,2]-hf[:,:,2]
out[:,:,2] += .50*(e-e.mean(axis=0))+.85*e.mean()
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[1.5,np.ones(n)])
''')
record(B,W,13,'Kov；固定负荷/日前归因20054/25106元，负荷MAE4.83、日前MAE21.21，LT持续高估约1.19但货币贡献497元；加入0.90负荷比率、0.60中心化日前残差及0.20全局位置，LT仅0.50全局修正，原预测权重2。末日日前归因集中，不能断言重复。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.90*r))
out[:,:,1] += .50*(ha[:,:,1]-hf[:,:,1]).mean()
e = ha[:,:,2]-hf[:,:,2]
out[:,:,2] += .60*(e-e.mean(axis=0))+.20*e.mean()
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')
record(B,W,14,'Kov；日前MAE23.91而总体偏差0.13，块均值−3.4至4.0且日均交替，当前日前归因19154元；将原0.65块中心加0.40块残差改成0.30块中心加0.60去逐时均值扰动，弱化短窗位置、保留离散。LT负归因不构成过校准证据。',edits=[('out[:,:,2] += .65*b+.40*(e-b)','out[:,:,2] += .30*b+.60*(e-e.mean(axis=0))')])
record(B,W,15,'Kov；当前负荷归因17967元明显高于日前4985元，负荷均值偏差0.32、块残差午后−1.7晚间+1.1；将0.95原比率改成1.00中心化比率加0.45块均值，保留负荷散布并收缩逐时中心，六日形状仅作弱证据。',edits=[('out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.95*r))','b_load = np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)\n    out[:,:,0] = np.maximum(0,current[None,:,0]*(1+1.00*(r-r.mean(axis=0))+.45*b_load))')])
record(B,W,16,'Kov；六日负荷实际减预测11.2至18.4，日均比率1.068至1.106，实际缺额成本46657元、当前负荷归因23924元；负荷全局比率位置由0.25提高至0.90，保留0.75中心化扰动，重复正偏支持调整但不外推继续增大。',edits=[('+.25*r.mean()))','+.90*r.mean()))')])
record(B,W,17,'Kov；日前前两日均值0.2/7.5，后四日−10.6/−54.4/−20.7/−48.5，LT日均偏差亦增至约3，当前日前归因159117元；将等权配对日情景改为0.85逐日衰减并归一到总权重n，保留原预测2，不把近期表现外推为永久趋势。',edits=[('return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])','w = .85**np.arange(n-1,-1,-1)\n    w = n*w/w.sum()\n    return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,w])')])
record(B,W,18,'Kov；负荷MAE4.37、均值偏差0.27，当前负荷归因21253元远高于日前6858元，夜间残差+1.4而后两块为负；负荷0.95原比率改成1.00中心化扰动加0.30六小时中心，保留主要不确定性、收缩逐时中心，当前负归因不用于断言过校准。',edits=[('out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.95*r))','b_load = np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)\n    out[:,:,0] = np.maximum(0,current[None,:,0]*(1+1.00*(r-r.mean(axis=0))+.30*b_load))')])
record(B,W,19,'Kov；日前总体偏差−0.46，但06—11时实际减预测+8.3、18—23时−8.2，当前日前归因20386元；将等价0.60原残差改为0.50块中心加0.65中心化波动，避免完整逐时位置传递；负荷六日持续低估的校准保留。',edits=[('out[:,:,2] += .60*b+.60*(e-b)','out[:,:,2] += .50*b+.65*(e-e.mean(axis=0))')])
record(B,W,20,'Kov；当前负荷归因17130元，负荷总体偏差−0.15但中间两块残差−1.2、晚间+2.5；将负荷0.60全局中心改为0.45六小时块中心、保留0.95中心化扰动，空间合并避免24小时单独估计，六日不能保证块形状持续。',edits=[('out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.95*(r-r.mean(axis=0))+.60*r.mean()))','b_load = np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)\n    out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.95*(r-r.mean(axis=0))+.45*b_load))')])

record(B,W,21,'Kov；六日负荷实际减预测1.7至3.3、固定负荷归因18106元，日前归因23276元且总体偏差小、各块方向不一；从固定加入0.90负荷中心化扰动和0.80全局位置，日前0.65中心化扰动及0.30块中心，原预测权重2，块模式仅收缩使用。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.90*(r-r.mean(axis=0))+.80*r.mean()))
e = ha[:,:,2]-hf[:,:,2]
b = np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)
out[:,:,2] += .65*(e-e.mean(axis=0))+.30*b
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')
record(B,W,22,'Kov；日前偏差3.70、六小时实际减预测−3.8/−8.6/+0.8/−3.2，当前日前归因14431元；把0.20全局日前位置改为0.35六小时中心，0.50中心化波动及负荷模型保留，不能把单日大归因解释成持续偏置。',edits=[('out[:,:,2] += .50*(e-e.mean(axis=0))+.20*e.mean()','b = np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)\n    out[:,:,2] += .50*(e-e.mean(axis=0))+.35*b')])
record(B,W,23,'Kov；日前MAE94.76而总体偏差仅−1.03，当前日前归因113137元；六小时残差上午−39.4晚间+32.7。将日前0.65波动加0.30全局位置改为0.85中心化波动加0.30块中心，表达大幅不确定性和弱时段形状，不预测日均跳变继续。',edits=[('out[:,:,2] += .65*(e-e.mean(axis=0))+.30*e.mean()','b = np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)\n    out[:,:,2] += .85*(e-e.mean(axis=0))+.30*b')])
record(B,W,24,'Kov；负荷六日均为实际低于预测、比率0.970至0.998，当前负荷归因34690元且实际超额成本15152元；负荷全局位置系数0.45提高到0.85，保留0.95中心化扰动和日前模型，不将最后一天更负外推为趋势。',edits=[('+.45*r.mean()))','+.85*r.mean()))')])
record(B,W,25,'Kov；负荷前三日日均残差−0.9/−0.6/−0.2，后三日+2.7/+4.3/+3.6，当前负荷归因17931元；配对日情景从等权变为0.85逐日衰减并归一总量n，原预测权重3不变，温和强调近期且不断言结构永久变化。',edits=[('return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[3.,np.ones(n)])','w = .85**np.arange(n-1,-1,-1)\n    w = n*w/w.sum()\n    return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[3.,w])')])
record(B,W,26,'Kov；当前负荷归因17420元、LT仅84元，负荷块残差午后+1.6晚间−2.3而总体−0.62；将负荷0.45全局位置替换为0.45六小时中心，保留0.90中心化波动，优先刻画有限证据支持的负荷形状，LT偏置不因原始幅度单独放大。',edits=[('out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.90*(r-r.mean(axis=0))+.45*r.mean()))','b_load = np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)\n    out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.90*(r-r.mean(axis=0))+.45*b_load))')])
record(B,W,27,'Kov；负荷MAE4.75、当前负荷归因15512元，日前MAE仅4.10、归因2146元；负荷日均比率跨0.990至1.007，改0.95原始比率为1.05中心化波动加0.45全局位置，主要保留不确定性并收缩少日逐时中心。',edits=[('(1+.95*r)','(1+1.05*(r-r.mean(axis=0))+.45*r.mean())')])
record(B,W,28,'Kov；负荷六日日均五日为负、一天+1.6，整体偏差0.59且块均值均小负，当前负荷归因15280元；将0.95原比率改为0.95中心化比率加0.60全局中心，保留重复的轻微全局偏差、减少逐时位置噪声，日前模型保留。',edits=[('(1+.95*r)','(1+.95*(r-r.mean(axis=0))+.60*r.mean())')])
record(B,W,29,'Kov；日前MAE19.89、日均残差−15.1至+8.0，当前日前归因18027元而负荷16088元；将日前中心化扰动幅度0.50提高为0.65，保留0.30块中心与1.5原预测锚，扩大已观测离散而不增加定向校准。',edits=[('out[:,:,2] += .50*(e-e.mean(axis=0))+.30*b','out[:,:,2] += .65*(e-e.mean(axis=0))+.30*b')])
record(B,W,30,'Kov；六日负荷实际减预测3.2至5.8、各块皆正，固定负荷/日前归因13693/16477元；从固定加入0.90负荷中心化波动及0.85全局偏置，日前0.55中心化波动和0.20块中心，原预测权重2。日前日均反复，方向校准保持弱。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.90*(r-r.mean(axis=0))+.85*r.mean()))
e = ha[:,:,2]-hf[:,:,2]
b = np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)
out[:,:,2] += .55*(e-e.mean(axis=0))+.20*b
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,31,'Kov；日前六日日均五负一正、各六小时块均为负，总偏差4.76，当前日前归因22324元；将0.30块中心改为0.55全局中心，保留0.55中心化扰动，用跨时段共向证据估计有限共同偏置，保留原预测锚。',edits=[('out[:,:,2] += .55*(e-e.mean(axis=0))+.30*b','out[:,:,2] += .55*(e-e.mean(axis=0))+.55*e.mean()')])
record(B,W,32,'Kov；负荷MAE4.28、当前归因19807元高于日前15425元，日均比率0.989至1.005，均值偏差仅0.70；将负荷中心化波动0.80提升为1.00，保留0.60全局位置，避免把幅度主要来自离散的误差仅处理为方向偏差。',edits=[('(1+.80*(r-r.mean(axis=0))+.60*r.mean())','(1+1.00*(r-r.mean(axis=0))+.60*r.mean())')])
record(B,W,33,'Kov；日前实际减预测首块+15.7、其余块−3.8至4.1，当前日前归因18053元，日均有正负；将0.45原始日前残差改为0.60去逐时均值扰动及0.35六小时块中心，显式保留离散与弱时段信号。负荷模型继续使用已有稳健中心。',edits=[('out[:,:,2] += .45*(ha[:,:,2]-hf[:,:,2])','e = ha[:,:,2]-hf[:,:,2]\n    b = np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)\n    out[:,:,2] += .60*(e-e.mean(axis=0))+.35*b')])
record(B,W,34,'Kov；日前实际减预测四日为负、末两日−8.3/−7.7，四个块均为负，当前日前归因24819元；日前全局位置系数0.25改为0.50，保留0.70中心化波动，使用共同负偏差但不将末两日外推为持续恶化。',edits=[('+.25*e.mean()','+.50*e.mean()')])
record(B,W,35,'Kov；日前整体偏差0.66却上午块残差−9.9、午后+11.9，当前日前归因16759元；日前块位置系数0.30改为0.50、中心化波动0.50保留，有限增强相反时段方向，六日估计不视作已知固定形状。',edits=[('out[:,:,2] += .50*(e-e.mean(axis=0))+.30*b','out[:,:,2] += .50*(e-e.mean(axis=0))+.50*b')])
record(B,W,36,'Kov；日前前3日残差负、后3日正，总体偏差仅−0.52，当前日前归因37281元，LT−5239元为有交互的输入敏感性；把日前0.50原始残差改为0.65中心化波动加0.20全局位置，保留不确定性而降低单一方向依赖，负LT归因不直接证明过校准。',edits=[('out[:,:,2] += .50*(ha[:,:,2]-hf[:,:,2])','e = ha[:,:,2]-hf[:,:,2]\n    out[:,:,2] += .65*(e-e.mean(axis=0))+.20*e.mean()')])
record(B,W,37,'Kov；日前首块残差−8.8次块+9.8，总体偏差−1.26、MAE21.12，当前日前归因16424元；将0.65块中心加0.40块残差改为0.50块中心加0.60去逐时均值扰动，保留弱块形状同时提高中心化离散，六日形状延续不确定。',edits=[('out[:,:,2] += .65*b+.40*(e-b)','out[:,:,2] += .50*b+.60*(e-e.mean(axis=0))')])
record(B,W,38,'Kov；负荷MAE4.77、当前负荷归因21078元，前两块实际减预测约+0.4/+0.3而后两块−1.8/−1.6；负荷0.85原比率改为1.00中心化波动加0.50六小时块中心，保留风险离散及有限块偏差，日前和LT校准沿用。',edits=[('out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.85*r))','b_load = np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)\n    out[:,:,0] = np.maximum(0,current[None,:,0]*(1+1.00*(r-r.mean(axis=0))+.50*b_load))')])
record(B,W,39,'Kov；负荷MAE仅1.19，当前日前归因16471元远高于负荷4296元；日前总偏差0.44、块偏差小于2.1但末日日均−10.5。将0.60块中心加0.65块残差改为0.65去逐时均值扰动加0.20全局中心，弱化少样本位置而保留波动。',edits=[('out[:,:,2] += .60*b+.65*(e-b)','out[:,:,2] += .65*(e-e.mean(axis=0))+.20*e.mean()')])
record(B,W,40,'Kov；负荷MAE5.06、当前负荷归因21531元，日前MAE5.13且归因705元，负荷日均正负交替总体偏差−0.06；把0.95原比率改为1.05中心化波动加0.25全局位置，优先处理负荷散布，避免由近零总偏差拟合逐时确定中心。',edits=[('(1+.95*r)','(1+1.05*(r-r.mean(axis=0))+.25*r.mean())')])

record(B,W,41,'Kov；日前偏差0.77，除首六小时−4.6外其余块均在0.3至0.7，日均正负交替，当前日前归因19358元；把日前块位置权重0.80降为0.35、保留0.65中心化波动，依据弱位置证据收缩而非用归因正负判定过校准。',edits=[('+.80*b','+.35*b')])
record(B,W,42,'Kov；日前实际减预测各块非正、前三日及末日为负，总偏差3.89，当前日前归因18608元；块中心系数0.25提高到0.45，保留0.65中心化离散与2.5原预测锚，重复方向支持温和位置调整但不保证延续。',edits=[('out[:,:,2] += .65*(e-e.mean(axis=0))+.25*b','out[:,:,2] += .65*(e-e.mean(axis=0))+.45*b')])
record(B,W,43,'Kov；六日负荷实际减预测1.6至3.0、日前7.3至31.8均为正，当前负荷/日前归因5448/8678元；增强共同偏置校准：负荷0.25中位比率改0.75全局均值，日前0.35逐时中位数改0.65日均残差中位数，保留原扰动和权重3。末日增加不外推。',edits=[('+.25*np.median(r)','+.75*r.mean()'),('+.35*np.median(e,axis=0)','+.65*np.median(e.mean(axis=1))')])
record(B,W,44,'Kov；固定负荷/日前归因21778/16368元，负荷MAE4.02且近零偏差，日前上午块残差+15.1而其他块近零；从固定加入0.95中心化负荷扰动和0.30全局中心、日前0.60中心化扰动与0.35块中心，原预测权重2。LT偏差稳定但货币贡献174元，聚焦主要来源。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.95*(r-r.mean(axis=0))+.30*r.mean()))
e = ha[:,:,2]-hf[:,:,2]
b = np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)
out[:,:,2] += .60*(e-e.mean(axis=0))+.35*b
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')
record(B,W,45,'Kov；日前总体偏差−0.07，但午后实际减预测+6.9、晚间−10.4，当前日前归因15182元；将0.20全局日前位置替换为0.35六小时块中心，保留0.75中心化散布，避免全局抵消时段信号，六日块形状仅作收缩估计。',edits=[('out[:,:,2] += .75*(e-e.mean(axis=0))+.20*e.mean()','b = np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)\n    out[:,:,2] += .75*(e-e.mean(axis=0))+.35*b')])
record(B,W,46,'Kov；当前LT归因14213元几乎来自第2日14297元，LT当日最大误差7.65、六日MAE0.98，日前归因22802元；新增与既有负荷/日前同日配对的LT残差，0.50中心化扰动加0.25全局中心，以联合误差表达阈值敏感性，不把单日贡献解释为持续大偏置。',edits=[('e = ha[:,:,2]-hf[:,:,2]','z = ha[:,:,1]-hf[:,:,1]\n    out[:,:,1] += .50*(z-z.mean(axis=0))+.25*z.mean()\n    e = ha[:,:,2]-hf[:,:,2]')])
record(B,W,47,'Kov；负荷MAE24.99、当前归因74588元；六日总电量实际/预测均0.884至0.957，但末日日均小时比率1.030且最大2.974，比例均值受低分母影响。将截断比例模型的输出改为MW加性负荷残差：0.95去逐时均值波动加0.85六小时块中心，非负截断，保留日前/LT与申报上限。六日位置仍不确定。',edits=[('out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.95*(r-r.mean(axis=0))+1.00*r.mean()))','load_error = ha[:,:,0]-hf[:,:,0]\n    b_load = np.repeat(load_error.reshape(n,4,6).mean(axis=(0,2)),6)\n    out[:,:,0] = np.maximum(0,current[None,:,0]+.95*(load_error-load_error.mean(axis=0))+.85*b_load)')])
record(B,W,48,'Kov；固定负荷归因30531元高于日前13191元，负荷五日日均为负、首块−1.9且晚间+0.3，日前日均−20.4至+10.6；加入0.95中心化负荷波动与0.60块位置，日前0.55中心化波动与0.25块位置，原预测权重2，保留短窗不确定性。',body='''
n = len(hf)
out = np.repeat(current[None],n,axis=0)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
b_load = np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.95*(r-r.mean(axis=0))+.60*b_load))
e = ha[:,:,2]-hf[:,:,2]
b = np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)
out[:,:,2] += .55*(e-e.mean(axis=0))+.25*b
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])
''')
record(B,W,49,'Kov；当前日前归因21143元，实际减预测块均值前两块+0.8/+2.7、后两块−5.5/−7.0，总偏差2.24；日前0.25全局中心改为0.40六小时块中心，保留0.65中心化波动与负荷校准，单日大归因不作为稳定持续证据。',edits=[('out[:,:,2] += .65*(e-e.mean(axis=0))+.25*e.mean()','b = np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)\n    out[:,:,2] += .65*(e-e.mean(axis=0))+.40*b')])
record(B,W,50,'Kov；日前日均残差−15.1至+15.5、总体偏差0.04，当前日前归因11795元，首块−5.7但其余块仅约+2；将0.35块中心加0.70块残差改为0.70去逐时均值扰动加0.25块中心，保留波动并收缩少样本位置，不追逐交替日均。',edits=[('out[:,:,2] += .35*b+.70*(e-b)','out[:,:,2] += .70*(e-e.mean(axis=0))+.25*b')])
