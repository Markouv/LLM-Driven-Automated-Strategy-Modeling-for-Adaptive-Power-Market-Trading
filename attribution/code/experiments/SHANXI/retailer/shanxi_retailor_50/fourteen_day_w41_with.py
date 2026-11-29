"""Explicit week 41 proposals; authored from each permitted six-day packet."""
from record_fourteen_day_proposals import record

B = 'with_attribution'
W = 41

record(B,W,1,'负荷日比率0.9421—0.9445且小时比率标准差0.0044，固定负荷归因13.06万元；已有校准下仍有小额不足与超额成本，但负输入敏感性不能认作过校准。将负荷中心化情景幅度0.75降至0.55，保留稳定中心与DA校准；六天不保证以后同样稳定。',edits=[('1+.75*(r-r.mean(axis=0))','1+.55*(r-r.mean(axis=0))')])

record(B,W,2,'负荷误差标准差29.46MW、六日日均由13.64转至−6.18MW，固定与当前负荷归因分别14.21和12.32万元，实际不足3.89万及超额10.98万元；不能把短期反向视为持续趋势。将负荷中心化情景幅度0.30增至0.60以保留更多波动，保持原分块中心。',edits=[('center+.30*(r-r.mean(axis=0))','center+.60*(r-r.mean(axis=0))')])

record(B,W,3,'六日DA实际减预测均为负，日均−30.74至−44.78元，固定DA归因6.90万元；负荷比率0.9942—0.9970且LT日差约+2元。由固定改为DA全日/六小时稳健中心及0.60中心化联合残差，负荷温和比例校准、LT收缩校准；样本仅六日，保留校准中心锚点。',body='''
n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.8,1.2)-1
e = ha-hf
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+.85*np.median(r.mean(axis=1))))
anchor[:,1] += .70*n/(n+2.)*np.median(e[:,:,1].mean(axis=1))
anchor[:,2] += .55*np.median(e[:,:,2].mean(axis=1))+.35*np.repeat(np.median(e[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6)
out = np.repeat(anchor[None],n,axis=0)
out[:,:,2] += .60*(e[:,:,2]-e[:,:,2].mean(axis=0))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,4,'DA日差−14.56至+12.56元变号且标准差30.54，负荷大多日均接近零、末日+4.78MW；固定DA及负荷归因2.98万和1.98万元。由固定改为保留0.60DA与0.70负荷中心化联合波动，仅小幅收缩中心，不将末日变化外推；六日对尾部估计有限。',body='''
n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
e = ha[:,:,2]-hf[:,:,2]
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+.30*n/(n+3.)*np.median(r.mean(axis=1))))
anchor[:,2] += .25*n/(n+3.)*np.median(e.mean(axis=1))
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,anchor[None,:,0]+current[None,:,0]*.70*(r-r.mean(axis=0)))
out[:,:,2] += .60*(e-e.mean(axis=0))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,5,'负荷六小时块日差+8.23/−5.43/−1.44/−6.39MW，标准差21.61，原策略只保留零均值负荷扰动；当前负荷敏感性8.00万元且不足3.98万元。加入0.60且按历史量收缩的六小时负荷比率中心，与原联合残差共用；DA噪声121.20元很大，保持现有价格校准，六天块形状仍不确定。',edits=[('joint[:,:,0] = np.maximum(0,out[None,:,0]*(1+1.00*(r-r.mean(axis=0))))','center = .60*n/(n+2.)*np.repeat(np.median(r.reshape(n,4,6).mean(axis=2),axis=0),6)\n    out[:,0] = np.maximum(0,current[:,0]*(1+center))\n    joint[:,:,0] = np.maximum(0,current[None,:,0]*(1+center+1.00*(r-r.mean(axis=0))))')])

record(B,W,6,'六日DA实际减预测均负，日均−2.80至−50.84元，标准差108.74；固定/当前DA归因20.05万/15.44万元，负荷偏差仅0.16MW。将DA全局均值中心系数0.15增至0.30，保留分块中心、联合波动和锚点；较大的波动意味着均值校准未必每天有利。',edits=[('+.15*e.mean()+.45*block','+.30*e.mean()+.45*block')])

record(B,W,7,'六日负荷实际均高于预测11.43—13.63MW，固定负荷归因3.34万元及实际不足6.56万元；DA日差多数正但0.06—18.88元波动，LT负归因不能单独推断校准方向。由固定改为0.90稳健负荷比例中心与0.45负荷波动，DA收缩中心和0.65残差；六天不能证明偏差永久持续。',body='''
n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.70,1.35)-1
e = ha[:,:,2]-hf[:,:,2]
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+.90*np.median(r.mean(axis=1))))
anchor[:,2] += .60*n/(n+2.)*np.median(e.mean(axis=1))
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,anchor[None,:,0]+current[None,:,0]*.45*(r-r.mean(axis=0)))
out[:,:,2] += .65*(e-e.mean(axis=0))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,8,'负荷比率0.9213—0.9359，已保留分块/小时校准；DA六日日差+15.47至+43.48元且块差16.36—32.36元。固定DA归因0.62万元而当前为−0.82万元，该符号不是过校准证明。把DA中心0.75块中位数分为0.50块与0.25全日中位数，并加入0.40中心化DA波动，保持负荷处理；只六日不支持完全确定的块中心。',edits=[('out[:,:,2] += .75*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)','out[:,:,2] += .50*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)+.25*np.median(e.mean(axis=1))+.40*(e-e.mean(axis=0))'),('anchor[:,2] += .75*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)','anchor[:,2] += .50*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)+.25*np.median(e.mean(axis=1))')])

record(B,W,9,'负荷日差由+2.42逐步接近零末日−0.50MW，标准差6.27，当前负荷敏感性2.16万元；DA六日均正并已校准。将负荷全局中心0.65均值改为0.40全窗加0.25最近至多三日均值，以小幅跟随观测而不外推斜率，保留分块与波动；短期变化可能只是随机。',edits=[('+.65*r.mean()+.25*np.repeat','+.40*r.mean()+.25*r[-min(n,3):].mean()+.25*np.repeat')])

record(B,W,10,'负荷六日均高估3.52—5.72MW，DA均高估30.44—47.41元；固定负荷归因5.49万元、当前1.38万元且仍有不足与超额。把负荷中心由0.40块+0.40全局增为0.50块+0.50全局，锚点同步，保留既有DA校准；六日支持同向修正但并非未来保证。',edits=[('+.40*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)+.40*r.mean()','+.50*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)+.50*r.mean()')])

record(B,W,11,'负荷实际减预测六日均负，日均−28.57至−9.53MW，后三日绝对均差较前三日小但并非单调；负荷标准差33.66且当前敏感性12.76万元。将原六小时负荷中心改为0.75原块中心加0.25最近至多三日全局中心，保留原波动幅度；仅温和更新水平，不推断趋势延续。',edits=[('center = np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)','center = .75*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)+.25*np.median(d[-min(n,3):].mean(axis=1))')])

record(B,W,12,'DA标准差139.39元、日差+26.95至−87.35，六小时块均值亦变号，当前DA敏感性18.93万元；少数大误差不支持强确定性块修正。将DA残差幅度0.85增至1.00，分块中心0.75降至0.60，保留负荷与LT设置，反映宽而不确定的误差分布。',edits=[('out[:,:,2] += .85*(e-e.mean(axis=0))+.75*n/(n+2.)','out[:,:,2] += 1.00*(e-e.mean(axis=0))+.60*n/(n+2.)')])

record(B,W,13,'负荷六日日差−0.46至−1.30MW且比率0.9931—0.9978，原负荷中心只有0.15全局均值；固定/当前负荷归因1.28万/0.75万元。将中心改为0.85乘历史量收缩的均值，保留DA大波动建模；DA标准差156.10不支持由总均差决定性判断方向，负荷同向证据也仅限六日。',edits=[('+.15*r.mean()','+.85*n/(n+.5)*r.mean()')])

record(B,W,14,'负荷六日日差均正0.49—6.55MW，固定/当前负荷归因2.38万/1.40万元且实际不足1.39万元；DA稳定正偏已建模，当前负DA敏感性不是过校准证明。将负荷中心收缩分母n+1改为n+0.5以更充分响应重复偏差，保留块中位数与波动；低样本仍收缩。',edits=[('center = 1.00*n/(n+1.)','center = 1.00*n/(n+.5)')])

record(B,W,15,'DA六日日差−2.83至−13.19元同向，负荷偏差0.88MW小于标准差5.37且日差变号；固定DA/负荷归因1.31万/2.71万元，实际不足与超额并存。由固定改为收缩DA日中心及0.65DA联合残差，负荷弱中心与0.75扰动；LT负贡献不作为改价证据，六日不足以确定长期误差。',body='''
n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
e = ha[:,:,2]-hf[:,:,2]
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+.45*n/(n+2.)*np.median(r.mean(axis=1))))
anchor[:,2] += .70*n/(n+1.)*np.median(e.mean(axis=1))
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,anchor[None,:,0]+current[None,:,0]*.75*(r-r.mean(axis=0)))
out[:,:,2] += .65*(e-e.mean(axis=0))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,16,'DA实际减预测六日+17.60至+41.92元，标准差33.93，当前DA敏感性1.20万元；原价格只有0.45收缩全局中心且没有价格波动。将DA中心系数增至0.80并加入0.45中心化DA残差，与负荷样本按日配对；既承认重复偏差也保留幅度不确定性。',edits=[('anchor[:,2] += .45*n/(n+2.)','anchor[:,2] += .80*n/(n+2.)'),('out = np.repeat(anchor[None],n,axis=0)','out = np.repeat(anchor[None],n,axis=0)\n    out[:,:,2] += .45*(e-e.mean(axis=0))')])

record(B,W,17,'DA六日均高估7.32—18.74元，四块日差−12.99至−17.22元，当前DA敏感性2.15万元；负荷均差仅0.02MW。将DA块中心系数0.90及n+2收缩改为1.00及n+1，保持0.80残差与原LT处理；六日同向支持中心增强但不保证以后。',edits=[('+.90*n/(n+2.)*np.repeat(np.median(e[:,:,2]','+1.00*n/(n+1.)*np.repeat(np.median(e[:,:,2]')])

record(B,W,18,'负荷六日日差−4.24至−22.20MW但标准差27.15，当前负荷敏感性5.98万元，实际不足7.92万元；小时中位数只有六个观察易受扰动。将负荷中心0.60块+0.30小时改为0.70块+0.20全日中位数，锚点同步，保留联合波动；此为中心平滑而非由敏感性符号推断过校准。',edits=[('+.60*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)+.30*np.median(d,axis=0)','+.70*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)+.20*np.median(d.mean(axis=1))')])

record(B,W,19,'负荷日差−3.89至−4.44MW且比率0.9763—0.9801稳定，固定/当前负荷归因4.51万/1.33万元；DA标准差154.34及块差变号，保留原宽价格样本。将负荷中心0.80乘n/(n+1)改为1.00乘n/(n+0.25)，充分响应重复负荷高估；仍以历史更新而不固定未来数值。',edits=[('lc = .80*n/(n+1.)','lc = 1.00*n/(n+.25)')])

record(B,W,20,'负荷日差−16.17至+5.50MW变号且标准差27.94，块差−11.07至+3.75；当前负荷敏感性6.55万元、实际不足6.49万元。将负荷中心0.80块中位数改为0.50块中位数加0.30全日日均中位数，保留n/(n+3)与0.95联合扰动，减少稀疏块样本的局部影响；不推断正负偏差将持续。',edits=[('(.80*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6))','(.50*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)+.30*np.median(d.mean(axis=1)))')])

record(B,W,21,'负荷标准差30.47MW但日均仅+0.60MW，首日平均逐小时比率1.4774提示小预测分母影响；原比率限于0.9—1.1。DA标准差142.08且当前DA敏感性27.12万元，原价格仅移中心。改为0.85加性负荷残差及弱全日中心，并增加0.80DA中心化残差保持日配对；六日尾部与联合关系不确定。',edits=[('out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.85*(r-r.mean(axis=0))))','d = ha[:,:,0]-hf[:,:,0]\n    out[:,:,0] = np.maximum(0,current[None,:,0]+.85*(d-d.mean(axis=0))+.30*n/(n+3.)*np.median(d.mean(axis=1)))'),('out[:,:,2] += shift','e = ha[:,:,2]-hf[:,:,2]\n    out[:,:,2] += shift+.80*(e-e.mean(axis=0))')])

record(B,W,22,'负荷六日日差−17.76至+10.06MW交替，标准差32.40，当前负荷敏感性10.72万元且不足/超额均超过5万元；单纯分块均值容易受少数大误差影响。将负荷块中心换为均值与按日块中位数各半，锚点与情景自然共用，保留价格联合结构；中位数同样只据六日。',edits=[('b = np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)','b = np.repeat(.50*d.reshape(n,4,6).mean(axis=(0,2))+.50*np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)')])

record(B,W,23,'负荷均差−2.20MW远小于29.82标准差，日差−12.47至+9.60变号，当前负荷敏感性6.24万元且不足6.51万元；原负荷中心未经样本收缩。将0.40块+0.60全局中心整体乘n/(n+2)，锚点同步，保留0.85扰动与DA处理；不从不足成本单独推断应单边加量。',edits=[('+.40*block_load+.60*d.mean()','+n/(n+2.)*(.40*block_load+.60*d.mean())')])

record(B,W,24,'负荷六日实际高于预测3.31—4.03MW且比率1.0184—1.0215，实际不足6994.5元；当前负荷负敏感性不构成过校准证据。将负荷中心系数0.70提高到0.95并同步锚点，保留0.60波动与DA校准；该修改依据重复实际误差而非反事实收益可达性。',edits=[('+.70*r.mean()','+.95*r.mean()')])

record(B,W,25,'负荷日差−0.36至+19.47MW、标准差24.56，固定负荷归因9.63万元且不足/超额并存，部分日均逐小时比率偏大；DA日差六日均正3.18—16.06元。由固定改为加性负荷联合样本0.85扰动及收缩块/全日中心，DA温和中心和0.50扰动；不将六日均差当固定未来参数。',body='''
n = len(hf)
d = ha[:,:,0]-hf[:,:,0]
e = ha[:,:,2]-hf[:,:,2]
center = .60*n/(n+2.)*(.50*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)+.50*np.median(d.mean(axis=1)))
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]+center)
anchor[:,2] += .60*n/(n+2.)*np.median(e.mean(axis=1))
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,anchor[None,:,0]+.85*(d-d.mean(axis=0)))
out[:,:,2] += .50*(e-e.mean(axis=0))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,26,'负荷比率0.9425—0.9445稳定且已有完整中心校准；DA六日日差−6.57至+11.95元变号，四块均差仅+3.21至+6.59元而标准差29.41。将DA块形状修正0.45降至0.25，保留全日中心和0.90残差；当前DA敏感性1.28万元不证明某个块形状未来可重复。',edits=[('shape = .45*n/(n+2.)','shape = .25*n/(n+2.)')])

record(B,W,27,'DA日差+19.42至−51.92元且标准差154.29，固定/当前DA归因34.16万/29.09万元；负荷均差仅0.55MW。将DA中心化残差幅度0.90增至1.05，保留收缩块中心与锚点，允许更宽价格联合分布；六日样本无法可靠估计罕见尾部，改动不源于收益搜索。',edits=[('out[:,:,2] += .90*(e-e.mean(axis=0))+price_center','out[:,:,2] += 1.05*(e-e.mean(axis=0))+price_center')])

record(B,W,28,'负荷六日日差−4.11至−4.89MW稳定，固定负荷归因4.80万元及超额3.20万元；DA日差−9.72至+71.47元、标准差133.27且归因21.30万元。由固定改为0.95稳健负荷比例中心与0.40扰动，DA收缩块中心及0.85配对残差，LT温和校准；DA方向不按总均差完全确定。',body='''
n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
e = ha-hf
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+.95*np.median(r.mean(axis=1))))
anchor[:,1] += .60*n/(n+2.)*np.median(e[:,:,1].mean(axis=1))
anchor[:,2] += .55*n/(n+2.)*np.repeat(np.median(e[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6)
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,anchor[None,:,0]+current[None,:,0]*.40*(r-r.mean(axis=0)))
out[:,:,2] += .85*(e[:,:,2]-e[:,:,2].mean(axis=0))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,29,'DA六日日差均负−13.00至−57.12元，固定/当前DA归因26.07万/22.14万元；现有中心0.50收缩且锚点未校正价格。将DA块中心系数提高到0.75并同步加入锚点，保留0.85扰动与负荷处理；标准差108.32意味着中心校准不能消除逐时不确定性。',edits=[('+.50*n/(n+2.)*np.repeat(np.median(e.reshape','+.75*n/(n+2.)*np.repeat(np.median(e.reshape'),('anchor = current.copy()','anchor = current.copy()\n    anchor[:,2] += .75*n/(n+2.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])

record(B,W,30,'负荷日差先约+3至+4MW后−6.97/−2.17MW，标准差21.10，当前负荷敏感性9.73万元及超额8.22万元；日均逐小时比率与加性误差不完全对应。负荷中心改为每日总实际/总预测比率的中位数以减少小分母影响，并将扰动0.65增至0.85；保留DA校准，不把末两日外推。',edits=[('center = .65*n/(n+2.)*np.median(r.mean(axis=1))','center = .65*n/(n+2.)*np.median(safe_ratio(ha[:,:,0].sum(axis=1),hf[:,:,0].sum(axis=1))-1)'),('center+.65*(r-r.mean(axis=0))','center+.85*(r-r.mean(axis=0))')])

record(B,W,31,'负荷均差+1.01MW但标准差6.67，当前负荷敏感性2.52万元、实际不足与超额约0.93万/1.11万元，现有负荷扰动仅0.35；DA标准差192.40已经采用完整扰动。把负荷中心化扰动增至0.65以保留更多逐时不确定性，中心与价格结构保持；六日样本不可视为稳定尾部分布。',edits=[('center+.35*(d-d.mean(axis=0))','center+.65*(d-d.mean(axis=0))')])

record(B,W,32,'负荷日差+1.45至+4.42MW且标准差5.01，当前负荷敏感性1.63万元；实际不足和超额均约1.4万元，中心方向已有依据但逐时波动仍重要。将负荷残差幅度0.40提高到0.65，保留分块比例中心与DA全日校准；不从总成本推断单边仓位。',edits=[('lc+.40*(r-r.mean(axis=0))','lc+.65*(r-r.mean(axis=0))')])

record(B,W,33,'DA六日日差均正2.58—28.72元，四块+11.15至+23.59元，固定/当前DA归因3.26万/2.67万元；负荷偏差较小且已有扰动。将DA中心收缩n/(n+2)改为n/(n+1)，保留0.70残差及全日/分块混合；最小日差接近零，中心不能当必然结果。',edits=[('shift = n/(n+2.)','shift = n/(n+1.)')])

record(B,W,34,'负荷标准差37.58MW、日差−4.68至+16.16且后两日转正，当前负荷敏感性10.55万元；DA日差−36.06至−38.83元稳定并已有校准。将负荷中心中的0.20逐小时中位数改为0.20全日日均中位数，保留块中心与0.90波动，减少六样本逐小时中心噪声；不把后两日上升外推。',edits=[('+.20*np.median(d,axis=0)','+.20*np.median(d.mean(axis=1))')])

record(B,W,35,'DA六日日差−87.49/−46.16/−18.61/−3.07/−5.86/−24.68元，后半窗口绝对偏差较小但波动仍大，当前DA敏感性25.04万元。在既有分块混合中心上加入0.20乘最近至多三日日均中位数相对全窗中位数的位移，锚点同步使用b；仅小幅更新水平，不外推斜率或认定负荷负敏感性为过校准。',edits=[('out[:,:,2] += 1.00*(e-e.mean(axis=0))+.95*b','b = b+.20*n/(n+2.)*(np.median(e[-min(n,3):].mean(axis=1))-np.median(e.mean(axis=1)))\n    out[:,:,2] += 1.00*(e-e.mean(axis=0))+.95*b')])

record(B,W,36,'DA日差−86.00至+79.57元反向大幅波动、标准差163.51而均差−6.49，当前DA敏感性23.90万元；强块中心证据有限。将DA残差0.85增至1.00、收缩块中心0.65降至0.40，保留负荷结构及原预测锚点；少数极端日不足以确定未来方向。',edits=[('out[:,:,2] += .85*(e-e.mean(axis=0))+.65*n/(n+2.)','out[:,:,2] += 1.00*(e-e.mean(axis=0))+.40*n/(n+2.)')])

record(B,W,37,'DA六日日差−28.78至−36.10元同向且四块均负，当前DA敏感性1.63万元，现有中心仍收缩；负荷噪声22.47MW另由联合残差表达。将DA中心收缩分母n+1改为n+0.5以较充分响应重复偏差，保留0.70价格扰动与负荷设置；六日并不保证偏差一直不变。',edits=[('shift = n/(n+1.)','shift = n/(n+.5)')])

record(B,W,38,'DA全局均差−3.61元但四块−10.63/−29.25/−47.77/+73.21元，标准差163.52，当前DA敏感性28.23万元；原块中心仅用均值易受少数大值影响。将0.40块均值改为0.20块均值加0.20按日块中位数，情景与锚点同步，保留完整DA扰动；六日块差可重复性有限。',edits=[('.40*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)','.20*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)+.20*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])

record(B,W,39,'负荷日差多数接近零但单日−3.23MW，四块−0.03至−2.03，当前负荷敏感性1.63万元及不足1.33万元；DA日差−10.02至−14.97元已稳定校准。将负荷全局0.45均值改为0.45日均中位数，情景锚点同步，以降低单日影响；不依赖DA负敏感性判定校准过量。',edits=[('+.45*d.mean()+.40*np.repeat','+.45*np.median(d.mean(axis=1))+.40*np.repeat')])

record(B,W,40,'负荷日差−5.77至+9.81MW、标准差25.11，当前负荷敏感性8.38万元且不足/超额5.50万/3.73万元；逐小时比率可能受小预测分母影响。保留分块总量比率中心，将负荷扰动由0.60比例残差改为0.80加性MW残差，避免比率裁剪抹平量级，维持DA建模；六日不支持确定尾部方向。',edits=[('out[:,:,0] = np.maximum(0,current[None,:,0]*(1+center+.60*(r-r.mean(axis=0))))','d = ha[:,:,0]-hf[:,:,0]\n    out[:,:,0] = np.maximum(0,current[None,:,0]*(1+center)+.80*(d-d.mean(axis=0)))')])

record(B,W,41,'LT实际减预测六日+1.51至+1.72元且标准差0.76，固定/当前LT归因5951/7728元；原策略没有LT校准，DA虽主导但已用完整联合扰动。新增0.85乘n/(n+1)的稳健LT日中心，情景与锚点同步，保留其余结构；六日方向稳定不意味着永久不变。',edits=[('out = np.repeat(current[None],n,axis=0)','lt_shift = .85*n/(n+1.)*np.median((ha[:,:,1]-hf[:,:,1]).mean(axis=1))\n    out = np.repeat(current[None],n,axis=0)\n    out[:,:,1] += lt_shift'),('anchor = current.copy()','anchor = current.copy()\n    anchor[:,1] += lt_shift')])

record(B,W,42,'负荷六日日差−3.66至−5.20MW且四块均负，固定/当前负荷归因5.74万/2.45万元；原中心0.55乘n/(n+2)较弱。改为0.85乘n/(n+1)块中位数，保留0.90加性扰动、同步锚点；DA日偏差绝对值变化较大，保持既有价格不确定性。',edits=[('lc = .55*n/(n+2.)','lc = .85*n/(n+1.)')])

record(B,W,43,'DA六日日差均正+0.41至+4.12元、四块+1.38至+3.41元且标准差4.73，当前DA敏感性674元；负荷均差仅−0.06MW，保留零中心扰动。将DA稳健日中心系数0.75增至0.90、仍按n/(n+1)收缩，保留0.50扰动；修改幅度小且不假定收益必然增加。',edits=[('anchor[:,2] += .75*n/(n+1.)','anchor[:,2] += .90*n/(n+1.)')])

record(B,W,44,'DA六日日差−41.05至−62.20元均负，固定/当前DA归因40.09万/31.97万元；原全日中心仅0.60乘n/(n+2)，但小时标准差155.87仍大。在原中心上增加0.25乘n/(n+1)日均中位数，情景与锚点同步，保留0.90残差和LT校准；重复偏差支持中心增强而非确定性预测。',edits=[('e = ha[:,:,2]-hf[:,:,2]','e = ha[:,:,2]-hf[:,:,2]\n    extra = .25*n/(n+1.)*np.median(e.mean(axis=1))\n    out[:,:,2] += extra\n    anchor[:,2] += extra')])

record(B,W,45,'负荷六日日差−12.74至−14.91MW且比率0.9283—0.9371，固定/当前负荷归因16.54万/2.42万元；现有校准中心仍部分收缩。将负荷中心0.95乘n/(n+0.5)改为1.00乘n/(n+0.25)，保留0.60扰动及大幅DA联合误差处理；六日一致不保证未来同幅。',edits=[('lc = .95*n/(n+.5)*r.mean()','lc = 1.00*n/(n+.25)*r.mean()')])

record(B,W,46,'六日负荷实际均高于预测0.84—1.44MW且DA日差均负−6.03至−33.76元；固定DA归因2.83万元、实际不足6722元。由固定改为0.90稳健负荷比例中心及0.40扰动，DA收缩全日/块混合中心与0.65配对残差，LT温和校准；六日只支持有限中心证据。',body='''
n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.8,1.2)-1
e = ha-hf
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+.90*np.median(r.mean(axis=1))))
anchor[:,1] += .70*n/(n+2.)*np.median(e[:,:,1].mean(axis=1))
anchor[:,2] += n/(n+.5)*(.65*np.median(e[:,:,2].mean(axis=1))+.25*np.repeat(np.median(e[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6))
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,anchor[None,:,0]+current[None,:,0]*.40*(r-r.mean(axis=0)))
out[:,:,2] += .65*(e[:,:,2]-e[:,:,2].mean(axis=0))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])
''')

record(B,W,47,'负荷六日日差均负但−0.52至−5.82MW幅度变化，标准差20.90，四块−6.22至−0.05，当前负荷敏感性5.79万元及不足4.61万元；原块中心完全用均值。将b_load改为块均值与按日块中位数各半，情景锚点共用，保留0.95扰动及价格结构；不把总不足成本解读为单边加量依据。',edits=[('b_load = np.repeat(load_error.reshape(n,4,6).mean(axis=(0,2)),6)','b_load = np.repeat(.50*load_error.reshape(n,4,6).mean(axis=(0,2))+.50*np.median(load_error.reshape(n,4,6).mean(axis=2),axis=0),6)')])

record(B,W,48,'负荷四块日差−0.10/−0.36/+1.63/+1.73MW，全日均差+0.73且标准差5.42，当前负荷敏感性1.75万元和不足1.83万元；原块权重仅0.15。把中心0.35全局均值+0.30全日中位数+0.15块改为0.20+0.30+0.30，情景锚点同步，以保留观测日内形状；六日块结构仍可能变化。',edits=[('+.35*d.mean()+.30*np.median(d.mean(axis=1))+.15*b','+.20*d.mean()+.30*np.median(d.mean(axis=1))+.30*b')])

record(B,W,49,'负荷均差−0.18MW但标准差29.41，六日日差变号且固定/当前负荷归因19.26万/12.39万元，实际不足8.08万和超额3.18万元；价格误差小且已有校准。将加性负荷中心化扰动0.80提高至1.00，保留弱块中心与锚点；增加样本宽度而非押注误差方向，六日不能确定尾部概率。',edits=[('lc+.80*(d-d.mean(axis=0))','lc+1.00*(d-d.mean(axis=0))')])

record(B,W,50,'负荷日差−2.84至+8.53MW、标准差24.39，固定负荷归因10.81万元及不足/超额并存；DA日差−7.14至+20.19元变号，不能外推后段上升。由固定改为0.85加性负荷联合残差与弱收缩块/全日中心，DA0.50收缩日中心和0.70配对残差，保留校准锚点；所有中心滚动重估。',body='''
n = len(hf)
d = ha[:,:,0]-hf[:,:,0]
e = ha[:,:,2]-hf[:,:,2]
center = .50*n/(n+3.)*(.60*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)+.40*np.median(d.mean(axis=1)))
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]+center)
anchor[:,2] += .50*n/(n+2.)*np.median(e.mean(axis=1))
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,anchor[None,:,0]+.85*(d-d.mean(axis=0)))
out[:,:,2] += .70*(e-e.mean(axis=0))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])
''')
