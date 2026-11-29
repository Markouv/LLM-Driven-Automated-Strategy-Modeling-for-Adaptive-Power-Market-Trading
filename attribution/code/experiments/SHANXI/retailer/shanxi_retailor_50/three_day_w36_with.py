"""Kov: explicit week-36 WITH proposals, authored from each allowed one-day packet."""
from record_three_day_proposals import record

BRANCH = 'with_attribution'
WEEK = 36

record(BRANCH,WEEK,1,
    '当日DA预测高估32.28，四块实际减预测均为负；固定参考DA货币贡献13444.60，原策略DA输入敏感性1743.71；仅1天不能判断跨日延续，将DA块中心系数.80改为.90，保留55%原预测锚及原负荷模型；负荷负贡献不解释为过度校准',
    edits=[('+.80*db[None]','+.90*db[None]')])

record(BRANCH,WEEK,2,
    '当日实际负荷/预测1.0939且四块均低估13.32至17.41，实际不足成本5589.59、20个不足小时；固定参考负荷贡献5411.34，策略负贡献不是校准过量证据；把负荷块中心采用率.95改为1.00，保留20%原预测锚，只有1天证据不外推趋势',
    edits=[('1.+.95*(rb[None]-1.)','1.+1.00*(rb[None]-1.)')])

record(BRANCH,WEEK,3,
    '当日负荷MAE18.48且四块残差异号，DA MAE71.63、价差方向错7小时；固定参考DA/负荷贡献26586.84/12269.43；由固定策略加入轻负荷块中心和联合负荷/DA中心残差情景，55%仍为原预测；仅1天不足以识别持续偏差，运行用此前7天而非将当日误差硬编码',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.25*(rb[None]-1.)+.60*np.clip(r-rm[None],-.25,.25),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.35*db[None]+.80*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.55,np.full(len(hf),.45/len(hf))])''')

record(BRANCH,WEEK,4,
    '当日负荷块残差为1.97/-1.07/-1.60/6.91，实际不足成本3497.87；固定参考负荷贡献3308.15、策略负荷敏感性3304.60，负荷中心纯分块会忽略块内小时差别；保持.25校准幅度，把其中心改为35%小时中位数加65%块中位数；只观察1天，不认定该形状持续',
    edits=[('.25*(rb[None]-1.)','.25*(.35*rm[None]+.65*rb[None]-1.)')])

record(BRANCH,WEEK,5,
    '当日平均负荷比接近1但比值标准差.1357、负荷MAE19.95，不足成本14784.48；固定参考/策略负荷货币量10910.59/10802.32；保留微弱负荷中心与40%原预测锚，将中心化负荷情景幅度1.00增至1.10以容纳小时散布；不从1天推断永久风险增加',
    edits=[('+1.00*np.clip(r-rm[None],-.30,.30)','+1.10*np.clip(r-rm[None],-.30,.30)')])

record(BRANCH,WEEK,6,
    '当日负荷MAE仅.83而DA MAE104.27，DA块残差-11.99/-7.58/-103.16/23.02，固定参考DA贡献26921.27；原固定策略加入仅DA联合历史情景，弱化中心并限幅中心化尾部，保留55%原预测；1天不支持把下午误差复制到所有小时，运行中心来自7天小时/块中位数',
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.40*(.25*dm[None]+.75*db[None])+.70*np.clip(d-dm[None],-180.,180.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.55,np.full(len(hf),.45/len(hf))])''')

record(BRANCH,WEEK,7,
    '当日四块负荷实际均高于预测26.33至32.02，负荷比1.2217，不足成本28640.07且不足20小时；固定参考/策略负荷贡献9903.40/9860.92；负荷块中心系数.60增为.80，保留原情景散布及35%原预测锚；单日证据仅支持有限调整',
    edits=[('1.+.60*(rb[None]-1.)','1.+.80*(rb[None]-1.)')])

record(BRANCH,WEEK,8,
    '当日负荷四块均高估12.00至16.12，负荷比.9284且比值标准差.0247；固定参考负荷贡献10055.80但策略负荷贡献-1619.04，仅代表受控输入交互；保留现有负荷中心，将中心化负荷扰动幅度.60改为.45，以减少围绕同向块中心的散布；未据负贡献断言过校准，也不外推1天规律',
    edits=[('+.60*(r-rm[None])','+.45*(r-rm[None])')])

record(BRANCH,WEEK,9,
    '当日负荷比.9994且MAE.66，DA高估30.61、四块残差均负且价差方向错6小时；固定参考DA贡献12838.31远大于其余输入；固定策略加入50%权重的DA历史情景，块中心和中心残差均作部分采用并限幅；负荷不作额外校准，1天不足以确认DA偏差持续',
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.55*db[None]+.55*np.clip(d-dm[None],-140.,140.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])''')

record(BRANCH,WEEK,10,
    '当日DA高估34.00且MAE相同，四块实际减预测-31.75至-35.32；固定参考DA贡献6736.33、原策略DA输入敏感性1874.24；将DA块中心采用率.70改为.85，维持50%原预测锚和负荷建模；仅1天同向误差，不声称多日延续',
    edits=[('+.70*db[None]','+.85*db[None]')])

record(BRANCH,WEEK,11,
    '当日负荷均值比1.0039但比值标准差.1441，块残差含-17.28与12.21，不足成本9201.19；固定参考/策略负荷贡献11368.92/11050.04；保留弱块中心，将中心化负荷扰动.85增至.95，避免用日均接近零抹掉小时风险；1天不能确定散布以后保持',
    edits=[('+.85*np.clip(r-rm[None],-.35,.35)','+.95*np.clip(r-rm[None],-.35,.35)')])

record(BRANCH,WEEK,12,
    '当日DA块残差34.42/-73.65/-22.02/42.70，负荷MAE18.18，清算不足成本6137.96；固定参考负荷/DA贡献11657.99/12401.76，策略两项敏感性4579.75/2463.14；1天不足以确认联合残差分布，将原预测锚10%提高至20%、历史情景90%降至80%，保留两段报价结构',
    edits=[('np.r_[.10,np.full(len(hf),.90/len(hf))]','np.r_[.20,np.full(len(hf),.80/len(hf))]')])

record(BRANCH,WEEK,13,
    '当日DA MAE146.41、价差方向错9小时，块残差33.38/-53.86/-84.67/-19.38；固定参考DA贡献76556.63、策略DA敏感性86057.57，不能将其当可达利润；把DA中心从.25块中位数改为.40倍的25%小时/75%块混合中位数，保留原预测35%及尾部限幅；仅作1天支持的部分校准',
    edits=[('+.25*db[None]','+.40*(.25*dm[None]+.75*db[None])')])

record(BRANCH,WEEK,14,
    '当日实际负荷比1.0296、四块中三块为正残差，不足18小时且成本6768.43；固定参考/策略负荷贡献3203.38/3152.29；负荷块中心采用率.50改为.65，保持散布、原预测锚和DA模型；策略DA负贡献不用于推断过校准，1天不足以确认长期低估',
    edits=[('1.+.50*(rb[None]-1.)','1.+.65*(rb[None]-1.)')])

record(BRANCH,WEEK,15,
    '当日负荷比1.0020但标准差.1504，清算不足成本16790.18，块负荷残差异号；固定参考负荷贡献6955.50、策略负荷敏感性2930.04；保留50%中性负荷中心，将块/小时中位数权重45%/5%改为30%/20%，增加小时分辨率而不作统一抬升；1天未证明报价拒绝本身不合理',
    edits=[('.45*center[None]+.05*hour_med[None]+.50','.30*center[None]+.20*hour_med[None]+.50')])

record(BRANCH,WEEK,16,
    '当日负荷块残差1.98/-2.02/-.63/1.63、均值比1.0014，不足13小时；固定参考负荷贡献1388.32，DA仅26.94，策略DA负值并非过校准证明；保持.30负荷校准幅度，把纯块中心改为40%小时/60%块中位数，关注小时错配；只有1天不改变整体负荷水平假设',
    edits=[('.30*(rb[None]-1.)','.30*(.40*rm[None]+.60*rb[None]-1.)')])

record(BRANCH,WEEK,17,
    '当日负荷MAE.92而DA高估19.29，四块DA残差均负、价差方向错5小时；固定参考DA贡献6364.91，明显高于负荷458.02；固定策略加入40%权重的DA情景，以.55混合小时/块中心和.35限幅中心残差进行部分校准；60%原预测锚保留，1天不推断偏差长期持续',
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.55*(.25*dm[None]+.75*db[None])+.35*np.clip(d-dm[None],-100.,100.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.60,np.full(len(hf),.40/len(hf))])''')

record(BRANCH,WEEK,18,
    '当日负荷四块均高估但幅度5.34至27.17不同，仍有不足成本5598.47；固定参考负荷贡献14416.62、策略负荷敏感性5662.21；保持加性负荷中心总系数.90，将小时/块份额30%/70%改为45%/55%以保留时段差别；不把平均高估解释成所有小时都应减量，1天证据有限',
    edits=[('.90*(.30*lm[None]+.70*lb[None])','.90*(.45*lm[None]+.55*lb[None])')])

record(BRANCH,WEEK,19,
    '当日负荷实际比预测高1.15，三块残差为正、一块-1.87，不足15小时、成本1951.93；固定参考负荷/DA贡献1665.94/553.55，策略负荷敏感性1663.45；将加性负荷块中心.35小幅增至.45，保持中心化散布及70%历史权重；1天不支持完整偏差外推',
    edits=[('+.35*lb[None]','+.45*lb[None]')])

record(BRANCH,WEEK,20,
    '当日负荷比标准差.1168、均值比1.0224，不足14小时且成本7343.70；固定参考/策略负荷贡献8142.92/7930.46；原负荷扰动上限.30小于下侧幅度.45，把上侧限幅放宽至.40以允许更多高负荷情景，保留块中心与40%原预测锚；单日并不能识别永久尾部分布',
    edits=[('np.clip(r-rm[None],-.45,.30)','np.clip(r-rm[None],-.45,.40)')])

record(BRANCH,WEEK,21,
    '当日DA高估27.86且MAE相同，四块残差-26.86至-29.74，负荷MAE仅.90；固定参考DA贡献1885.15、策略DA敏感性1877.87；在现有负荷情景中加入.40倍DA块中心及.25倍限幅中心残差，保持65%原预测锚；仅1天同向误差，不作全额修正',
    edits=[('    return expected_cap(current,upper',
            '    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.40*db[None]+.25*np.clip(d-dm[None],-90.,90.),0.)\n    return expected_cap(current,upper')])

record(BRANCH,WEEK,22,
    '当日DA MAE116.25、块残差9.03/-99.30/-29.14/85.99，负荷亦有26.40 MAE；固定参考DA贡献29662.27、策略DA敏感性20267.08；保持联合残差幅度和.80价格中心增益，将DA小时/块中心份额30%/70%改为45%/55%，减轻六小时同值近似；1天不能确认时段形状延续',
    edits=[('dc = .30*dm+.70*db','dc = .45*dm+.55*db')])

record(BRANCH,WEEK,23,
    '当日DA MAE113.10、均值高估38.39，价差方向错8小时；固定参考/策略DA货币量40422.82/38083.67，LT负贡献含交互而非方向指令；维持现有净价差中心，把其中心化联合残差系数.65提高至.85，给离散价格风险更多表达；保留40%原预测锚，1天不证明更宽分布必然获利',
    edits=[('+.65*(d-dm[None])','+.85*(d-dm[None])')])

record(BRANCH,WEEK,24,
    '当日LT低估2.19、DA高估27.33，价差方向错7小时；固定参考LT/DA贡献3231.61/8337.08，原策略LT敏感性813.00，说明小LT误差也可能处于决策边界；在原联合情景加入.45小时LT中位数及.35中心化LT残差，保留负荷与DA项及45%原预测锚；只有1天，采用部分修正',
    edits=[('    x[:,:,2] = np.maximum(current[None,:,2]+.50*db[None]+.35*(d-dm[None]),0.)',
            '    lt = ha[:,:,1]-hf[:,:,1]\n    ltm = np.median(lt,axis=0)\n    x[:,:,1] = np.maximum(current[None,:,1]+.45*ltm[None]+.35*(lt-ltm[None]),0.)\n    x[:,:,2] = np.maximum(current[None,:,2]+.50*db[None]+.35*(d-dm[None]),0.)')])

record(BRANCH,WEEK,25,
    '当日负荷低估2.84且MAE相同，负荷比1.0160、比值标准差.0069，不足22小时；固定参考只有负荷贡献1062.95，LT和DA贡献均为0；由固定策略增加一个按7天负荷块中位比部分修正的情景，中心增益.65，原预测与修正情景各半；1天不足以采用全额负荷偏差',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = current.copy()
x[:,0] *= np.maximum(1.+.65*(rb-1.),0.)
return expected_cap(current,upper,np.stack([current,x]),np.array([.50,.50]))''')

record(BRANCH,WEEK,26,
    '当日DA均值低估3.95但MAE23.82、块残差异号，负荷MAE仅1.51；固定参考DA贡献6451.43、策略DA敏感性3090.38；保持净价差弱中心.10及两段报价，把中心化净价差扰动.85增至.95，表达均值掩盖的价格散布；1天不足以加大单向价格平移',
    edits=[('+.85*(d-dm[None])','+.95*(d-dm[None])')])

record(BRANCH,WEEK,27,
    '当日负荷比.9281且比值标准差.0068，四块均高估12.44至16.16；固定参考负荷贡献9894.08，策略负荷贡献-4190.51只表示固定校准背景下输入交互；保留完整负荷中位中心，将中心化扰动.35改为.20，适度减小围绕中心的散布；不是据负贡献撤销校准，也不外推单日规律',
    edits=[('+.35*(r-rm[None])','+.20*(r-rm[None])')])

record(BRANCH,WEEK,28,
    '当日四块负荷实际均高于预测.53至9.01，负荷比1.0335，不足成本5560.11；固定参考负荷贡献2165.24、策略负荷敏感性2200.91，高于策略DA敏感性523.13；将负荷块中心.35增至.50，保留价格处理与45%原预测锚；仅凭1天作有限采用率调整',
    edits=[('1.+.35*(rb[None]-1.)','1.+.50*(rb[None]-1.)')])

record(BRANCH,WEEK,29,
    '当日DA高估70.21、MAE129.07，后两块实际减预测-139.23/-113.53、方向错9小时；固定参考DA贡献82424.56、策略DA敏感性66992.50，LT负贡献不能作反向纠正理由；把DA块中心.35增至.55，保留1.05残差散布和45%原预测锚；单日冲击仍可能不延续',
    edits=[('+.35*db[None]','+.55*db[None]')])

record(BRANCH,WEEK,30,
    '当日DA MAE90.06、价差方向错7小时，块残差-26.88/-43.16/-31.43/8.28；固定参考DA贡献65169.60而负荷仅108.67；固定策略加入DA情景，以.45倍小时/块混合中心和.75倍限幅中心残差处理，50%原预测保留；1天不支持全额价格中心外推，暂不另调负荷',
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.45*(.20*dm[None]+.80*db[None])+.75*np.clip(d-dm[None],-250.,250.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])''')

record(BRANCH,WEEK,31,
    '当日DA MAE86.89、均值高估16.16，四块残差-49.41/9.10/-43.45/19.11；固定参考DA贡献28356.46、负荷2627.58；原固定策略加入DA情景，用.35倍小时/块混合中心和.85倍限幅中心残差，保留50%原预测；价格误差异号且仅1天，不用日均作所有小时的统一平移',
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.35*(.35*dm[None]+.65*db[None])+.85*np.clip(d-dm[None],-200.,200.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])''')

record(BRANCH,WEEK,32,
    '当日负荷比1.0166、MAE4.91，不足13小时且成本3102.32；固定参考负荷贡献2257.16，高于DA255.17；由固定策略加入40%负荷历史情景，中心增益.60并混合小时/块中位比，残差.50且限幅.12，保留60%原预测；1天三块低估但一块反向，不作完整校准',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.60*(.40*rm[None]+.60*rb[None]-1.)+.50*np.clip(r-rm[None],-.12,.12),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.60,np.full(len(hf),.40/len(hf))])''')

record(BRANCH,WEEK,33,
    '当日负荷均值比1.0012但MAE3.33、块残差.16/1.25/.61/-1.58，不足成本2059.19；固定参考/策略负荷贡献1614.38/1415.74；保留负荷中心幅度.80，将小时/块中位数份额15%/85%改为35%/65%以处理局部错配；DA负敏感性不作为撤销其校准的证据，只有1天反馈',
    edits=[('.15*rm[None]+.85*rb[None]','.35*rm[None]+.65*rb[None]')])

record(BRANCH,WEEK,34,
    '当日负荷MAE22.51、比值标准差.3971，块残差27.74/14.66/-21.51/-.54，不足成本10051.43；固定参考/策略负荷贡献11433.21/9255.78；保留加性模型及1.10中心残差，将.35倍纯块中心改为同幅度40%小时/60%块中位数，增加小时分辨率；1天不支持固定比例整体上调',
    edits=[('+.35*lb[None]','+.35*(.40*lm[None]+.60*lb[None])')])

record(BRANCH,WEEK,35,
    '当日DA高估51.89、MAE129.08，四块残差均负、价差方向错10小时；固定参考DA贡献76006.03，负荷负贡献仅含交互；由固定策略加入55% DA历史情景，以.55块中心和.85限幅中心残差作部分修正，保留45%原预测；仅1天，负荷负贡献不用于反向修改负荷',
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.55*db[None]+.85*np.clip(d-dm[None],-300.,300.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])''')

record(BRANCH,WEEK,36,
    '当日DA高估42.08、MAE108.62，四块实际减预测均负；固定参考DA贡献16165.64、策略DA敏感性13274.14，清算不足成本6264.22不能单独判定两段报价失当；保持原两段报价与残差结构，把DA块中心.25增为.40；1天同向信息仅支持有限采用率调整',
    edits=[('+.25*db[None]','+.40*db[None]')])

record(BRANCH,WEEK,37,
    '当日负荷MAE22.38、比值标准差.1970，首块实际高于预测21.05而其余三块为负，不足成本13857.04；固定参考/策略负荷贡献13462.45/13010.68；保留.65中心增益与1.20扰动，将负荷小时/块中心25%/75%改为40%/60%，减少块内统一中心；1天不足以设定持续全日偏差',
    edits=[('.25*rm[None]+.75*rb[None]','.40*rm[None]+.60*rb[None]')])

record(BRANCH,WEEK,38,
    '当日DA均值高估仅1.63但MAE102.50，块残差73.91/-27.90/-21.72/-30.82；固定参考DA贡献34929.06、策略DA敏感性20070.98；把直接.75倍DA原残差拆为.40倍混合小时/块中心加.75倍中心化残差，弱化中心外推而保留波动；保留35%原预测锚，1天不足以确认价格中心',
    edits=[('    x[:,:,2] = np.maximum(current[None,:,2]+.75*d,0.)',
            '    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.40*(.25*dm[None]+.75*db[None])+.75*(d-dm[None]),0.)')])

record(BRANCH,WEEK,39,
    '当日负荷块残差2.96/-1.78/-1.56/-5.72，MAE3.69；固定参考负荷贡献2744.46、策略负荷敏感性2280.34，高于策略DA731.20；保持锚情景负荷增益.70，将其纯块中心改为35%小时/65%块中位数，给高权重锚保留小时差别；1天不支持按平均高估统一减量',
    edits=[('current[:,0]+.70*lb','current[:,0]+.70*(.35*lm+.65*lb)')])

record(BRANCH,WEEK,40,
    '当日DA MAE29.53、均值高估5.06却有8个价差方向错时，块残差.42/-22.14/-2.11/3.58；固定参考DA贡献20600.70、负荷897.39；原固定策略加入40% DA情景，采用.30混合中心及.65限幅中心残差，60%原预测保留；仅1天，避免从较小平均误差忽略价格边界风险',
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.30*(.40*dm[None]+.60*db[None])+.65*np.clip(d-dm[None],-120.,120.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.60,np.full(len(hf),.40/len(hf))])''')

record(BRANCH,WEEK,41,
    '当日DA均值低估2.06但MAE89.57，块残差-1.28/-64.20/-2.75/76.46，负荷四块均低估且不足成本5088.93；固定参考DA/负荷贡献8031.19/2189.55；固定策略加入45%联合情景，以弱负荷块中心和弱DA块中心配合中心化残差，55%原预测保留；1天不足以固定价格偏差方向',
    body='''le = ha[:,:,0]-hf[:,:,0]
lm = np.median(le,axis=0)
lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.35*lb[None]+.45*(le-lm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None]+.75*np.clip(d-dm[None],-200.,200.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.55,np.full(len(hf),.45/len(hf))])''')

record(BRANCH,WEEK,42,
    '当日DA高估92.62、MAE161.82，四块残差均负且末块-238.47，价差方向错9小时；固定参考DA贡献107140.90、策略DA敏感性96973.20；在原负荷联合情景加入DA的.40混合中心和.80限幅中心残差，保留30%原预测锚；此金额不是可达收益，单日极端块不作全额校准',
    edits=[('    return expected_cap(current,upper',
            '    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.40*(.20*dm[None]+.80*db[None])+.80*np.clip(d-dm[None],-400.,400.),0.)\n    return expected_cap(current,upper')])

record(BRANCH,WEEK,43,
    '当日负荷均值比1.0004、MAE.99且块残差-.88/.13/.95/-.10；固定参考负荷贡献396.94、策略394.59，价格两项金额很小且有符号交互；现有加性负荷块中心.25轻降至.15，保留残差散布和60%原预测锚，避免在方向证据弱时强化中心；并未证明原模型过校准，反馈仅1天',
    edits=[('+.25*lb[None]','+.15*lb[None]')])

record(BRANCH,WEEK,44,
    '当日DA MAE93.62，块残差115.65/-12.56/-96.15/118.57，存在显著时段反向；固定参考DA贡献30958.23、策略DA敏感性32331.68；保留净价差中心总系数.60，将小时/块两项.20/.40改为.30/.30，增加小时分辨率，保持两段报价和80%历史权重；1天不确认反向时段长期存在',
    edits=[('+.20*dm[None]+.40*db[None]','+.30*dm[None]+.30*db[None]')])

record(BRANCH,WEEK,45,
    '当日DA MAE124.03、均值高估16.45，块残差26.76/-6.67/-116.68/30.79，价差方向错9小时；固定参考DA贡献100777.76、策略DA敏感性31902.34；保持DA中心增益.35和1.15残差散布，把纯块中心改为40%小时/60%块中位数，细化时段表示；只有1天，不把下午误差外推至全日',
    edits=[('+.35*db[None]','+.35*(.40*dm[None]+.60*db[None])')])

record(BRANCH,WEEK,46,
    '当日负荷均值低估仅.18但MAE17.54，不足成本11280.40；固定参考/策略负荷贡献9856.38/9301.23；原情景对负向负荷残差额外放大.20，将该额外项降为.05，保留正向幅度、中心及DA模型，使扰动更接近对称；不据1天将平均负荷统一抬升，也不声称该非对称项已被证明致损',
    edits=[('+.20*np.minimum(le-lm[None],0.)','+.05*np.minimum(le-lm[None],0.)')])

record(BRANCH,WEEK,47,
    '当日负荷MAE14.54、块残差.10/-15.33/-8.65/-11.26，仍有不足成本4048.30；固定参考/策略负荷贡献9913.11/9196.14，价格敏感性相对较小；保持负荷中心总幅度.50，把纯块中位数改为30%小时/70%块混合，避免按平均高估一概减量；仅1天不能确认局部形状持续',
    edits=[('+.50*lb[None]','+.50*(.30*lm[None]+.70*lb[None])')])

record(BRANCH,WEEK,48,
    '当日负荷MAE2.60、均值比.9949，块残差-2.06/-.60/-1.34/.13，不足9小时；固定参考负荷贡献1921.94，LT/DA各12.85，策略负荷敏感性1867.23；保留.20负荷中心幅度，将纯块中心换为等权小时/块中位比，保留原散布与40%原预测锚；1天不足以大幅加减整体申报',
    edits=[('.20*(rb[None]-1.)','.20*(.50*rm[None]+.50*rb[None]-1.)')])

record(BRANCH,WEEK,49,
    '当日DA高估46.31、MAE101.67，块残差-55.32/-124.84/23.31/-28.37，方向错6小时；固定参考DA贡献61216.41、负荷284.28，LT负贡献不直接指示纠偏方向；固定策略加入50% DA历史情景，用.45混合中心及.85限幅中心残差，50%原预测保留；仅1天，不将三块同向当长期偏差',
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.45*(.30*dm[None]+.70*db[None])+.85*np.clip(d-dm[None],-260.,260.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])''')

record(BRANCH,WEEK,50,
    '当日负荷均值比1.0403、MAE17.34、块残差8.28/1.41/-.97/10.98；清算不足成本17087.65不能当可消除损失，固定参考负荷贡献8145.83而策略负荷敏感性仅444.84；保留两段报价，只把负荷中心中的10%全局中位比替换为小时中位比，提高局部表示而不扩大总校准幅度；仅1天证据',
    edits=[('+.10*np.median(r)+.35','+.10*rm[None]+.35')])
