"""Week 1 WITH: fifty individually authored, single-shot proposals.

Each record call below is an explicit decision written after reading only that
case's 2024-07-18 author packet. No metrics select a policy or candidate here.
The policy calibrates using the seven historical days provided at runtime.
Attribution is controlled input sensitivity, not a deployment regret estimate.
"""
from record_three_day_proposals import record

record('with_attribution',1,1,
'001：负荷边界为主并保留日前尾部；当日负荷实际比预测平均高1.76%，负荷货币归因3162元，高于日前1428元，缺额1485元与超额2073元同时存在，不能只上调一个确定值。LT误差0.80元且归因零。将7天负荷倍率与同日日前残差成对保留，倍率向跨日中位数收缩，日前保留半幅尾部，并给原预测四分之一权重；仍用封顶报价，避免将低货币影响的LT噪声转成价格门槛。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
center = np.median(r,axis=0)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.55*r+.30*center[None]+.15,0.)
x[:,:,2] = np.maximum(current[None,:,2]+.50*(ha[:,:,2]-hf[:,:,2]),0.)
outcomes = np.concatenate([current[None],x])
weights = np.r_[.25,np.full(len(hf),.75/len(hf))]
return expected_cap(current,upper,outcomes,weights)
''')

record('with_attribution',1,2,
'002：约束折点上的负荷分散与价差不确定性；负荷均值误差仅-0.34MW，超额成本却4566元，负荷归因4828元，日前归因2345元，预测价差在0、7、23时错误换向。不能以均值接近零抹掉负荷风险。负荷保留日内倍率离散但将每小时中心向全日中位收缩，日前采用配对残差及温和中心校准；LT15元归因不支持独立报价改造。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
base = .5*np.median(r,axis=0)+.5*np.median(r)
load_factor = base[None]+.65*(r-np.median(r,axis=0)[None])
e = ha[:,:,2]-hf[:,:,2]
price_center = .5*np.median(e,axis=0)+.5*np.median(e)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(load_factor,0.)
x[:,:,2] = np.maximum(current[None,:,2]+.5*price_center[None]+e-np.mean(e,axis=0)[None],0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.20,np.full(len(hf),.80/len(hf))])
''')

record('with_attribution',1,3,
'003：优先处理负荷过报折点；负荷归因5453元中超额项5531元，12小时超额，而日前27.38元MAE仅对应1425元归因且LT零。负荷按7天倍率形成经验分布，中心取中位数而非把一天偏高外推；日前只作相邻3小时共享的低强度稳健中心修正，不放大单小时-83元残差。原预测保持三成概率。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
med = np.median(r,axis=0)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.4*med[None]+.6*r,0.)
d = np.median(ha[:,:,2]-hf[:,:,2],axis=0)
smooth = np.mean(np.stack([np.roll(d,-1),d,np.roll(d,1)]),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.30*smooth[None],0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])
''')

record('with_attribution',1,4,
'004：一致负荷低估与分时价格偏移分开表达；四个6小时负荷实际减预测均为正，均值3.76MW，负荷归因2454元，日前仅515元。将负荷校准向全日偏差收缩且保留历史波动；日前残差的凌晨-22.6与上午+15.8方向相反，采用6小时块中位修正，不用全日均值互相抵消。LT小且归因15元，维持封顶价格。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
e = ha-hf
lm = np.median(e[:,:,0],axis=0)
load_center = .5*lm+.5*np.median(e[:,:,0])
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.7*load_center[None]+.55*(e[:,:,0]-lm[None]),0.)
block_da = np.median(e[:,:,2].reshape(len(hf),4,6),axis=(0,2))
x[:,:,2] = np.maximum(current[None,:,2]+.35*np.repeat(block_da,6)[None],0.)
return expected_cap(current,upper,x)
''')

record('with_attribution',1,5,
'005：负荷过报与日前方向错误共同影响；负荷归因5240元、日前4667元，12小时超额，午后负荷倍率持续低于1；日前虽然全日偏差近零，3、4、6、23时价差换向。采用同日负荷倍率及日前残差联合情景并保留完整日前散布，负荷中心按4小时块稳定估计，额外给未校准预测二成权重。LT归因仅15元，暂不引入细微LT价格截止。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
block = np.median(r.reshape(len(hf),6,4),axis=(0,2))
load_center = np.repeat(block,4)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.45*load_center[None]+.55*r,0.)
x[:,:,2] = np.maximum(current[None,:,2]+ha[:,:,2]-hf[:,:,2],0.)
return expected_cap(current,upper,np.concatenate([x,current[None]]),np.r_[np.full(len(hf),.8/len(hf)),.2])
''')

record('with_attribution',1,6,
'006：只对负荷分布作小范围结构改造；日前MAE21.97元但货币归因仅103元，负荷归因1752元，说明价差多数小时已有正确方向，不能按MAE强推价格修正。负荷出现0.918与1.110的局部倍率尾部且缺额和超额均有，使用7天倍率的五个分位情景并向1收缩；保留原LT与日前预测及封顶报价。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
levels = np.quantile(r,[.1,.3,.5,.7,.9],axis=0)
x = np.repeat(current[None],5,axis=0)
x[:,:,0] *= np.maximum(.25+.75*levels,0.)
return expected_cap(current,upper,x,[.15,.20,.30,.20,.15])
''')

record('with_attribution',1,7,
'007：负荷的时段偏移不等于全日偏差；当日负荷平均偏差0.20MW但早半日实际高于预测、午后和晚间低于预测，负荷归因4604元且超额4587元。日前归因2402元，晚间22时价差方向反转。保留联合负荷和日前残差，在负荷上使用6小时块偏差并留一半原逐小时扰动；日前中心适度收缩，散布保留，不按负荷总偏差接近零取消校准。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
e = ha-hf
block = np.mean(e[:,:,0].reshape(len(hf),4,6),axis=2)
center = np.repeat(np.median(block,axis=0),6)
mu = np.mean(e[:,:,0],axis=0)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.7*center[None]+.5*(e[:,:,0]-mu[None]),0.)
d = e[:,:,2]
x[:,:,2] = np.maximum(current[None,:,2]+d-.5*np.mean(d,axis=0)[None],0.)
return expected_cap(current,upper,x)
''')

record('with_attribution',1,8,
'008：避免平均价格残差掩盖方向尾部；日前归因5100元略高于负荷4521元，1时与22时分别出现+71.7与+84.7元实际减预测并造成价差误判，各6小时均值却很小。用7天完整联合残差形状围绕收缩的稳健中心生成情景，保持价格尾部；负荷有少量大倍率但典型误差小，用半幅离散避免单个1.111倍率成为确定校准。LT归因为零，保持封顶。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
e = ha[:,:,2]-hf[:,:,2]
rm = np.median(r,axis=0)
dm = np.median(e,axis=0)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.2+.8*rm[None]+.5*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.35*dm[None]+(e-dm[None]),0.)
anchor = current.copy()
anchor[:,0] *= np.maximum(.2+.8*rm,0.)
return expected_cap(current,upper,np.concatenate([x,anchor[None]]),np.r_[np.full(len(hf),.85/len(hf)),.15])
''')

record('with_attribution',1,9,
'009：晚段负荷偏高应局部校准；负荷归因4316元而日前777元，18—23时负荷实际减预测均值-11.32MW，倍率最低0.868，其余块接近零。按运行期7天的相邻小时中位倍率形成中心，再加对称四分位带，避免把晚段偏差灌到整天；日前仅小幅中位残差修正。价格误差32元标准差不单独触发高强度价格设计。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
med = np.median(r,axis=0)
local = np.median(np.stack([np.roll(med,1),med,np.roll(med,-1)]),axis=0)
center = .65*med+.35*local
q25,q75 = np.quantile(r,[.25,.75],axis=0)
factors = np.stack([center+.6*(q25-med),center,center+.6*(q75-med)])
x = np.repeat(current[None],3,axis=0)
x[:,:,0] *= np.maximum(factors,0.)
x[:,:,2] = np.maximum(current[None,:,2]+.25*np.median(ha[:,:,2]-hf[:,:,2],axis=0)[None],0.)
return expected_cap(current,upper,x,[.25,.5,.25])
''')

record('with_attribution',1,10,
'010：日前单点尾部主导受控货币差异；12时实际减预测+215.8元把预测正价差变为实际负价差，日前归因10139元远超负荷2381元，而全日价格偏差近零。给当日日前曲线加入少量邻时中位平滑，同时叠加7天联合残差以表达尾部可能性；负荷使用收缩倍率。此处不是将该单点错误固定加到未来12时。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
d = current[:,2]
local = np.median(np.stack([np.roll(d,1),d,np.roll(d,-1)]),axis=0)
base = current.copy()
base[:,2] = .75*d+.25*local
x = np.repeat(base[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.35+.65*r,0.)
x[:,:,2] = np.maximum(base[None,:,2]+.8*(ha[:,:,2]-hf[:,:,2]),0.)
return expected_cap(current,upper,np.concatenate([base[None],x]),np.r_[.2,np.full(len(hf),.8/len(hf))])
''')

record('with_attribution',1,11,
'011：分段负荷偏差与有限价差尾部；负荷六小时偏差依次-4.85、+4.72、-0.92、+4.51MW，负荷归因3766元，缺额1158元与超额2996元均需照顾。采用7天同小时倍率的相邻时段平滑中心并留经验离散；日前归因1579元，使用半幅配对残差，保留两成预测锚点。LT归因零，无证据支持主动设置新的成交门槛。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
m = np.median(r,axis=0)
center = .6*m+.2*np.roll(m,1)+.2*np.roll(m,-1)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(center[None]+.5*(r-m[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.5*(ha[:,:,2]-hf[:,:,2]),0.)
return expected_cap(current,upper,np.concatenate([x,current[None]]),np.r_[np.full(len(hf),.8/len(hf)),.2])
''')

record('with_attribution',1,12,
'012：负荷小时散布和日前分块偏差联合建模；11个超额小时与3937元超额成本使负荷归因4317元，不能由平均低估1.14MW直接统一加量。日前凌晨、上午残差为正而午后为负，归因2195元。负荷倍率按历史小时和全日中位数折中，保留原日残差配对；日前将6小时块偏差作为中心，块内离散保留六成，仍不修改共同上限。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
e = ha[:,:,2]-hf[:,:,2]
rm = .65*np.median(r,axis=0)+.35*np.median(r)
block = np.mean(e.reshape(len(hf),4,6),axis=2)
bias = np.repeat(np.median(block,axis=0),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(rm[None]+.55*(r-np.median(r,axis=0)[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.6*bias[None]+.6*(e-np.mean(e,axis=0)[None]),0.)
return expected_cap(current,upper,x)
''')

record('with_attribution',1,13,
'013：两侧负荷风险并存且极端倍率不能确定外推；19时倍率1.337，缺额3158元，另外8小时超额6641元，负荷归因7337元高于日前2178元。将倍率转换为对数后以稳健中心收缩，保留经验负荷尾部；日前135.7元单点未同等转化为归因，价格只用削弱的联合残差和预测锚点。上限仍是原当日预测所给的upper，不能借校准扩大。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = np.maximum(safe_ratio(ha[:,:,0],hf[:,:,0]),1e-6)
logr = np.log(r)
med = np.median(logr,axis=0)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.exp(.7*med[None]+.55*(logr-med[None]))
x[:,:,2] = np.maximum(current[None,:,2]+.4*(ha[:,:,2]-hf[:,:,2]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])
''')

record('with_attribution',1,14,
'014：低MAE仍有负荷折点代价；负荷标准化MAE仅1.92%，但负荷归因3973元和超额3766元，午后负荷实际减预测-4.84MW，日前归因754元。使用7天负荷倍率的四分位、中心及尾部离散表达超额风险，中心跨相邻时段收缩；日前只取全日稳健偏差的四分之一，避免把18.45元MAE直接当优化优先级。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
q = np.quantile(r,[.15,.35,.5,.65,.85],axis=0)
med = q[2]
center = .5*med+.25*np.roll(med,1)+.25*np.roll(med,-1)
factors = center[None]+.7*(q-med[None])
x = np.repeat(current[None],5,axis=0)
x[:,:,0] *= np.maximum(factors,0.)
x[:,:,2] = np.maximum(current[None,:,2]+.25*np.median(ha[:,:,2]-hf[:,:,2]),0.)
return expected_cap(current,upper,x,[.15,.2,.3,.2,.15])
''')

record('with_attribution',1,15,
'015：持续负荷过报是主要可建模误差；6—17时负荷倍率大多低于1，13个超额小时产生11326元成本，负荷归因10859元；日前归因1986元，较大价格残差多数未改变强价差方向。负荷用3小时块的7天倍率中位数形成较强中心校准，保持六成日间离散；日前只保留一半同日残差，联合求原成本，不以固定减仓常数替代负荷校准。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
blocks = r.reshape(len(hf),8,3)
center = np.repeat(np.median(blocks,axis=(0,2)),3)
hour_med = np.median(r,axis=0)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.8*center[None]+.2+.6*(r-hour_med[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.5*(ha[:,:,2]-hf[:,:,2]),0.)
return expected_cap(current,upper,x)
''')

record('with_attribution',1,16,
'016：保留低价差小时的双向不确定性；0、5、17时预测价差靠近零，日前归因1969元，负荷归因2814元，22时孤立倍率1.196不能决定整天负荷偏置。对负荷用加性稳健中心和六成残差，日前保留成对完整散布但收缩均值，并让未校准预测占四分之一。这样由货币目标平衡分支，不用一天异常确定性抬升。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
e = ha-hf
m = np.median(e[:,:,0],axis=0)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.5*m[None]+.6*(e[:,:,0]-m[None]),0.)
da = e[:,:,2]
x[:,:,2] = np.maximum(current[None,:,2]+da-.6*np.mean(da,axis=0)[None],0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])
''')

record('with_attribution',1,17,
'017：负荷主项及价格交互必须区分；负荷归因5924元、超额5725元，LT归因-764元与日前+877元并存；该负LT贡献是固定背景下输入交互，不是过度校准或部署遗憾证据。负荷用收缩倍率分布；LT与日前残差保持同日配对、同幅缩小，允许低价差边界联合变动，保留预测锚点；不因负归因反向故意改坏LT。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
center = np.median(r,axis=0)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.25+.75*center[None]+.6*(r-center[None]),0.)
x[:,:,1:] = np.maximum(current[None,:,1:]+.5*(ha[:,:,1:]-hf[:,:,1:]),0.)
return expected_cap(current,upper,np.concatenate([x,current[None]]),np.r_[np.full(len(hf),.8/len(hf)),.2])
''')

record('with_attribution',1,18,
'018：价格误差大但当前经济敏感度很低；日前22.66元MAE只产生84元归因，LT为零，负荷归因4415元。凌晨与午后低估、上午高估的负荷形状支持分时校准，且3941元超额成本说明不能全面加量。以7天同小时加性残差构建负荷分布，将中心按6小时块和同小时各占一半；价格输入保持原预测，用原物理成本平衡缺额与超额。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
e = ha[:,:,0]-hf[:,:,0]
hour = np.median(e,axis=0)
block = np.repeat(np.median(e.reshape(len(hf),4,6),axis=(0,2)),6)
center = .5*hour+.5*block
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.7*center[None]+.6*(e-hour[None]),0.)
return expected_cap(current,upper,x)
''')

record('with_attribution',1,19,
'019：日前的方向性偏差需要分时并保留联合信息；日前实际减预测平均+10.14元，其中上午+27.84、晚间+19.53元，6、7、22时发生价差误判，日前归因3060元；负荷归因4208元且午后负荷高估。用7天块均值中心和日残差联合校准负荷与日前，七天同权，避免把一天的早高峰残差固定写入未来。LT归因零并保留原价格。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
e = ha-hf
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
block_da = np.repeat(np.mean(e[:,:,2].reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.7*rm[None]+.3+.55*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.65*block_da[None]+.75*(e[:,:,2]-np.mean(e[:,:,2],axis=0)[None]),0.)
return expected_cap(current,upper,x)
''')

record('with_attribution',1,20,
'020：小LT误差在近零价差处也存在交互；LT MAE0.80元却有253元归因，日前2568元、负荷4356元，3时日前+62.8元和6时的近零价差均相关。保留LT与日前成对残差，不独立修正二者；负荷使用7天经验倍率并向全日中位数收缩。报价仍封顶，当前证据支持联合价差分布而不足以支持靠微小LT噪声主动筛选成交。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.6*r+.4*np.median(r),0.)
price_error = ha[:,:,1:]-hf[:,:,1:]
price_center = np.median(price_error,axis=0)
x[:,:,1:] = np.maximum(current[None,:,1:]+.45*price_center[None]+.65*(price_error-price_center[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.2,np.full(len(hf),.8/len(hf))])
''')

record('with_attribution',1,21,
'021：集中处理负荷折点而非午后价格MAE；负荷归因2540元，缺额941元与超额1818元，日前尽管午后残差均值+22.28元却仅109元归因，LT零。使用7天同小时负荷加性残差的中位数及20/80分位，三个情景均保留原价格；中心适度收缩，既不把价格绝对误差当改模理由，也不由全日负荷偏差-0.55MW得出无需建模。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
e = ha[:,:,0]-hf[:,:,0]
lo,mid,hi = np.quantile(e,[.2,.5,.8],axis=0)
center = .65*mid+.35*np.median(e)
load_errors = np.stack([center+.7*(lo-mid),center,center+.7*(hi-mid)])
x = np.repeat(current[None],3,axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+load_errors,0.)
return expected_cap(current,upper,x,[.3,.4,.3])
''')

record('with_attribution',1,22,
'022：同时保留负荷与日前尾部配对；负荷归因3750元、日前1610元，20时倍率1.107同时日前残差-82元，10时日前+84元且负荷倍率1.083，统一独立修正容易丢掉二者关系。以7天逐日联合残差为基本情景，负荷按同小时中位中心收缩，日前保留四分之三幅度，并保留原预测三成权重；不把当天的尾部小时锁定到下周。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
e = ha-hf
x = np.repeat(current[None],len(hf),axis=0)
load_med = np.median(e[:,:,0],axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.6*load_med[None]+.7*(e[:,:,0]-load_med[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.75*e[:,:,2],0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])
''')

record('with_attribution',1,23,
'023：负荷散布比全日均值更有解释力；负荷偏差仅-0.23MW但货币归因4058元，超额3475元，负荷倍率跨0.956—1.049；日前归因520元而LT零。将负荷的加性残差和相对倍率校准各取一半，减弱负荷水平变化造成的尺度假设，保留同日经验散布；价格保持当前预测，集中检验负荷分布这一项修改。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
additive = current[None,:,0]+ha[:,:,0]-hf[:,:,0]
multiplicative = current[None,:,0]*safe_ratio(ha[:,:,0],hf[:,:,0])
load = .5*additive+.5*multiplicative
center = np.median(load,axis=0)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(.5*load+.35*center[None]+.15*current[None,:,0],0.)
return expected_cap(current,upper,x)
''')

record('with_attribution',1,24,
'024：高离散负荷与晚段价格误差不能由全天平均概括；负荷MAE8.30MW、均值偏差-0.28MW，倍率从0.863到1.150，负荷归因6758元；日前3191元，晚段实际减预测均值42.16元。使用7天完整联合负荷及价格残差，负荷采用相对/加性混合防止尺度假设过强，价格中心按块收缩而保留日内尾部；共同数量上限仍原样使用。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
e = ha-hf
r = safe_ratio(ha[:,:,0],hf[:,:,0])
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(.6*current[None,:,0]*r+.4*(current[None,:,0]+e[:,:,0]),0.)
price_center = np.repeat(np.median(e[:,:,1:].reshape(len(hf),4,6,2),axis=(0,2)),6,axis=0)
price_mean = np.mean(e[:,:,1:],axis=0)
x[:,:,1:] = np.maximum(current[None,:,1:]+.6*price_center[None]+.8*(e[:,:,1:]-price_mean[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.2,np.full(len(hf),.8/len(hf))])
''')

record('with_attribution',1,25,
'025：孤立负荷点与早间日前反向误判分开稳健处理；14时负荷倍率1.117而各块负荷均值很小，负荷归因2976元；5和7时日前实际高68.3与44.8元，日前归因1902元。负荷使用邻时中位平滑的倍率中心和半幅经验扰动，日前使用同日残差分布并将中心压缩；三成中性情景使单日异常不成为固定未来修正。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
med = np.median(r,axis=0)
center = np.median(np.stack([med,np.roll(med,-1),np.roll(med,1)]),axis=0)
e = ha[:,:,2]-hf[:,:,2]
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.8*center[None]+.2+.5*(r-med[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+e-.5*np.median(e,axis=0)[None],0.)
return expected_cap(current,upper,np.concatenate([x,current[None]]),np.r_[np.full(len(hf),.7/len(hf)),.3])
''')

record('with_attribution',1,26,
'026：大日前误差未对应同等货币影响；12时日前残差-115.4元但强负价差方向未变，日前归因1525元，负荷5522元与超额4700元才是主项。保留负荷七日倍率分布，使用全日和逐时中位数混合中心；日前只用每3小时共享的稳健中心修正而不将单个-115元尾部推广为分布宽度。LT15元归因不支持独立成交截断。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
med = np.median(r,axis=0)
center = .6*med+.4*np.median(r)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(center[None]+.65*(r-med[None]),0.)
e = ha[:,:,2]-hf[:,:,2]
block = np.repeat(np.median(e.reshape(len(hf),8,3),axis=(0,2)),3)
x[:,:,2] = np.maximum(current[None,:,2]+.35*block[None],0.)
return expected_cap(current,upper,x)
''')

record('with_attribution',1,27,
'027：联合价差误差比两个独立价格偏差更合适；LT归因-732元、日前+3285元和负荷2439元，负LT只是输入交互，不能解释成过度校准。报价仍封顶且LT离2000元很远，运行期直接从同日LT与日前残差构造价差扰动，映射到日前情景以保留联合价差方向；负荷幅度小而有尾部，采用收缩倍率并保留预测锚点。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
spread_error = (ha[:,:,1]-ha[:,:,2])-(hf[:,:,1]-hf[:,:,2])
center = np.median(spread_error,axis=0)
spread = current[None,:,1]-current[None,:,2]+.5*center[None]+.7*(spread_error-center[None])
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.35+.65*r,0.)
x[:,:,2] = np.maximum(current[None,:,1]-spread,0.)
return expected_cap(current,upper,np.concatenate([x,current[None]]),np.r_[np.full(len(hf),.8/len(hf)),.2])
''')

record('with_attribution',1,28,
'028：一致负荷高估叠加少数价差错向；四个负荷块实际减预测均为负，午后-5.53MW，13小时超额6927元，负荷归因6724元，日前2399元。使用七天全日比例偏差与逐时中位倍率的混合确定中心，另外保持较窄的负荷残差；日前继续保留同日经验散布以覆盖0、17、23时错向，不用单日全日均价抵消这些时段。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
daily = np.sum(ha[:,:,0],axis=1)/np.maximum(np.sum(hf[:,:,0],axis=1),1e-9)
med = np.median(r,axis=0)
center = .55*med+.45*np.median(daily)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(center[None]+.45*(r-med[None]),0.)
e = ha[:,:,2]-hf[:,:,2]
x[:,:,2] = np.maximum(current[None,:,2]+.7*e,0.)
return expected_cap(current,upper,x)
''')

record('with_attribution',1,29,
'029：价格两项合计很小，修改聚焦负荷；LT和日前归因各14.39元，负荷2962元，超额2372元、缺额759元。价格虽有14.47元日前MAE，却不支持扩大价格策略空间。将运行期7天负荷倍率作为同权情景，四分之一概率保留未校准负荷，直接在原物理成本下选数量；不因误差均值接近零省略分布。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(r,0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])
''')

record('with_attribution',1,30,
'030：夜间负荷过报而缺额成本很低；凌晨实际减预测-8.96MW，1、2时倍率约0.905，晚段-4.54MW，负荷归因6036元、超额5151元、缺额仅14元；日前仅581元。运行期按4小时块和同小时各占一半估计对数倍率，再保留六成历史对数残差，允许局部下调并避免硬编码固定减量；价格暂保留原预测。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
lr = np.log(np.maximum(safe_ratio(ha[:,:,0],hf[:,:,0]),1e-6))
med = np.median(lr,axis=0)
block = np.repeat(np.median(lr.reshape(len(hf),6,4),axis=(0,2)),4)
center = .5*med+.5*block
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.exp(.85*center[None]+.6*(lr-med[None]))
return expected_cap(current,upper,x)
''')

record('with_attribution',1,31,
'031：负荷宽分布与多处近零价差共同建模；当日负荷MAE8.06MW，倍率有0.875和1.083等偏离，负荷归因4365元；日前归因3004元，0、2、6、22、23时价差接近或跨过零。单日不足以确定校准幅度，将完整七日配对残差和半幅版本同时作为一个情景分布，另保留预测锚点；这是一份联合模型，不按回测从两种版本中择优。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
e = ha-hf
r = safe_ratio(ha[:,:,0],hf[:,:,0])
full = np.repeat(current[None],len(hf),axis=0)
full[:,:,0] = np.maximum(.5*current[None,:,0]*r+.5*(current[None,:,0]+e[:,:,0]),0.)
full[:,:,2] = np.maximum(current[None,:,2]+e[:,:,2],0.)
half = .5*full+.5*current[None]
outcomes = np.concatenate([current[None],half,full])
weights = np.r_[.2,np.full(len(hf),.4/len(hf)),np.full(len(hf),.4/len(hf))]
return expected_cap(current,upper,outcomes,weights)
''')

record('with_attribution',1,32,
'032：单日同方向偏差只支持收缩后的校准；四个负荷块实际均高于预测，日前四块也均高于预测，负荷归因4166元、日前2916元，缺额1115元与超额3453元共存。用7天总负荷倍率稳健中心及同小时扰动，日前的中心混合全日与块内中位数，再保留经验创新；不把当日+8.95元日前偏差直接永久加到预测上。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
daily_ratio = np.sum(ha[:,:,0],axis=1)/np.maximum(np.sum(hf[:,:,0],axis=1),1e-9)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.3+.7*np.median(daily_ratio)+.65*(r-np.median(r,axis=0)[None]),0.)
e = ha[:,:,2]-hf[:,:,2]
block = np.repeat(np.median(e.reshape(len(hf),4,6),axis=(0,2)),6)
center = .5*block+.5*np.median(e)
x[:,:,2] = np.maximum(current[None,:,2]+.65*center[None]+.7*(e-np.median(e,axis=0)[None]),0.)
return expected_cap(current,upper,x)
''')

record('with_attribution',1,33,
'033：日前分时偏差优先于较小负荷波动；日前归因3648元高于负荷2056元，凌晨残差+22.96、晚段-25.13元互相抵消，4时与16时出现价差反向。用运行期7天的4小时价格残差中心及同日离散构造日前情景，负荷倍率半向中位数收缩；LT15元归因不单独改价。单日分时形状仅用于提出模型结构，具体偏差每日重估。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
e = ha[:,:,2]-hf[:,:,2]
block = np.repeat(np.median(e.reshape(len(hf),6,4),axis=(0,2)),4)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.5*r+.35*np.median(r,axis=0)[None]+.15,0.)
x[:,:,2] = np.maximum(current[None,:,2]+.7*block[None]+.65*(e-np.mean(e,axis=0)[None]),0.)
return expected_cap(current,upper,np.concatenate([x,current[None]]),np.r_[np.full(len(hf),.85/len(hf)),.15])
''')

record('with_attribution',1,34,
'034：联合输入交互与申报/成交量分开优化；负荷归因7017元、日前5436元、LT-1861元，3时与17时预测价差约0.6和-0.2元，超额6793元。负LT贡献不是过度校准证据，保留成对价格残差及负荷分布。提出仅0/2000端点的等量两段报价，让模型在零、半量、全量成交间权衡声明数量与成交数量的不同成本折点，避免用1元级LT噪声拟合细密价格阈值；单日归因不证明新报价必然获益。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
e = ha[:,:,1:]-hf[:,:,1:]
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.65*r+.25*np.median(r,axis=0)[None]+.10,0.)
x[:,:,1:] = np.maximum(current[None,:,1:]+.7*e,0.)
outcomes = np.concatenate([current[None],x])
weights = np.r_[.25,np.full(len(hf),.75/len(hf))]
return expected_two_price(current,upper,outcomes,weights,price_grid=np.array([0.,2000.]))
''')

record('with_attribution',1,35,
'035：负荷与日前影响接近，避免只改一个变量；负荷归因2742元、日前2270元，缺额861元与超额2227元；凌晨日前正误差、午后负误差并存且有单点+65.6元。用七日相同日索引配对负荷倍率与日前残差，负荷中心向6小时块收缩，日前一半中心、一半完整日扰动；保留封顶报价，单日不足以确定更细的成交门槛。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
b = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
e = ha[:,:,2]-hf[:,:,2]
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.5*r+.4*b[None]+.1,0.)
x[:,:,2] = np.maximum(current[None,:,2]+.5*e+.3*np.median(e,axis=0)[None],0.)
return expected_cap(current,upper,np.concatenate([x,current[None]]),np.r_[np.full(len(hf),.8/len(hf)),.2])
''')

record('with_attribution',1,36,
'036：多处价差换向应由联合分布控制成交强度；日前归因7380元高于负荷3366元，0、4、6、16、22、23时预测方向有误，负荷缺额1264元与超额2933元共存。保留七日联合负荷和日前残差、中心有限收缩，并允许等量两段0/2000端点报价来区分申报量与实际成交量；不从这些小时的实际价格直接写入未来报价，也不引入细密LT阈值。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
e = ha-hf
r = safe_ratio(ha[:,:,0],hf[:,:,0])
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.7*r+.3,0.)
price_center = np.median(e[:,:,1:],axis=0)
x[:,:,1:] = np.maximum(current[None,:,1:]+.5*price_center[None]+.85*(e[:,:,1:]-price_center[None]),0.)
return expected_two_price(current,upper,np.concatenate([x,current[None]]),np.r_[np.full(len(hf),.85/len(hf)),.15],price_grid=np.array([0.,2000.]))
''')

record('with_attribution',1,37,
'037：日前早段正尾部与负荷误差共同保留；日前归因5187元、负荷4100元，2时残差+122.2元、11时+87.1元，前两个6小时块均约+31元但后半日转负。对当日日前曲线只做小幅邻时中位平滑，七日日前误差中心按6小时块重估并保留残差尾部；负荷用收缩倍率。单日不足以认定早段偏差在未来重复，因此保留两成原预测。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
d = current[:,2]
local = np.median(np.stack([np.roll(d,1),d,np.roll(d,-1)]),axis=0)
base = current.copy()
base[:,2] = .8*d+.2*local
r = safe_ratio(ha[:,:,0],hf[:,:,0])
e = ha[:,:,2]-hf[:,:,2]
block = np.repeat(np.median(e.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(base[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.75*r+.25,0.)
x[:,:,2] = np.maximum(base[None,:,2]+.5*block[None]+.8*(e-np.mean(e,axis=0)[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.2,np.full(len(hf),.8/len(hf))])
''')

record('with_attribution',1,38,
'038：负荷下尾与价格交互同日出现；5时负荷倍率0.817、22时0.905，负荷归因7309元、超额7382元；LT-283元、日前2411元不能分别解释成一项有害一项有益。采用对数倍率保持负荷正值并收缩异常中心，价格采用配对残差而不反向修坏LT。保持封顶报价，单日宽尾足以支持分布表达但不足以确定新的LT成交价格。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
lr = np.log(np.maximum(safe_ratio(ha[:,:,0],hf[:,:,0]),1e-6))
med = np.median(lr,axis=0)
price_error = ha[:,:,1:]-hf[:,:,1:]
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.exp(.65*med[None]+.75*(lr-med[None]))
x[:,:,1:] = np.maximum(current[None,:,1:]+.65*price_error,0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.2,np.full(len(hf),.8/len(hf))])
''')

record('with_attribution',1,39,
'039：负荷下尾对超额折点有明确货币影响；15时倍率0.900，超额5836元、缺额仅82元，负荷归因5887元，日前481元。负荷用7天倍率的10/30/50/70/90分位构建分布，中心混合同小时和全日中位数以减少单点外推；价格维持原预测。单日不支持固定削减比例，具体负荷分布由每个求解日之前7天更新。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
q = np.quantile(r,[.1,.3,.5,.7,.9],axis=0)
center = .7*q[2]+.3*np.median(r)
factors = center[None]+.85*(q-q[2][None])
x = np.repeat(current[None],5,axis=0)
x[:,:,0] *= np.maximum(factors,0.)
return expected_cap(current,upper,x,[.2,.2,.2,.2,.2])
''')

record('with_attribution',1,40,
'040：大日前残差与负荷偏差同现，避免拆散情景；1时日前+110.4元而负荷倍率0.925，8时日前+102.2元而负荷倍率1.198，日前归因5857元、负荷3388元。保留七日成对负荷倍率与两个价格残差，并给预测锚点四分之一权重。等量两段只允许0/2000端点，以联合成本选择全量或半量成交；这是假设性结构修改，不把单日反事实当新策略可达收益。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.65*r+.35*np.median(r,axis=0)[None],0.)
e = ha[:,:,1:]-hf[:,:,1:]
x[:,:,1:] = np.maximum(current[None,:,1:]+.75*e,0.)
return expected_two_price(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))],price_grid=np.array([0.,2000.]))
''')

record('with_attribution',1,41,
'041：小幅负荷误差仍需反映日内形状；负荷MAE3.26MW但归因2442元、超额2082元，凌晨实际减预测+4.58MW而后三块为负，缺额仅27元。采用7天3小时块中心与同小时残差的负荷分布；日前归因841元，只用温和全日中位修正，单点75.9元残差未导致等量经济影响，不能据此放大所有价格情景。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
e = ha[:,:,0]-hf[:,:,0]
hour = np.median(e,axis=0)
block = np.repeat(np.median(e.reshape(len(hf),8,3),axis=(0,2)),3)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.55*block[None]+.25*hour[None]+.55*(e-hour[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.25*np.median(ha[:,:,2]-hf[:,:,2]),0.)
return expected_cap(current,upper,x)
''')

record('with_attribution',1,42,
'042：负荷高估主导且尾部不可忽略；四个负荷块实际均低于预测，均值-4.26MW，12时倍率0.871，12个超额小时成本9094元且没有缺额成本，负荷归因9761元。保留七日下尾但用中位中心替代一天的确定减量，日前归因2846元则保留半幅同日残差；申报上限不随修正改变。负荷校准力度来自结构假设，未由验收收益拟合。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
med = np.median(r,axis=0)
center = .6*med+.4*np.median(r)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.9*center[None]+.1+.75*(r-med[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.5*(ha[:,:,2]-hf[:,:,2]),0.)
return expected_cap(current,upper,x)
''')

record('with_attribution',1,43,
'043：日前方向误判远比负荷平均误差重要；日前归因8328元高于负荷1933元，2、16、17、22、23时预测价差换向，多处靠近零。以7天日前残差分布代替单点定向判断，负荷温和倍率校准并保持配对；两段0/2000端点允许声明数量与成交数量分别影响成本折点。单日反事实只说明当前模型敏感，不保证该扩展能通过留后验收。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
e = ha[:,:,2]-hf[:,:,2]
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.4+.6*r,0.)
x[:,:,2] = np.maximum(current[None,:,2]+e-.4*np.mean(e,axis=0)[None],0.)
return expected_two_price(current,upper,np.concatenate([current[None],x]),np.r_[.2,np.full(len(hf),.8/len(hf))],price_grid=np.array([0.,2000.]))
''')

record('with_attribution',1,44,
'044：邻时负荷异号不应过度平滑；15、16时倍率0.930与1.078相邻，全天12小时超额5823元，负荷归因6505元；日前2336元，3时残差+55.6元改变价差方向。负荷保留7天逐时倍率信息，仅向全日中心轻度收缩，日前使用同日残差及收缩中心，保持配对；不把邻时误差强行平均成统一修正。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
e = ha[:,:,2]-hf[:,:,2]
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.65*r+.2*np.median(r,axis=0)[None]+.15*np.median(r),0.)
dm = np.median(e,axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.5*dm[None]+.65*(e-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([x,current[None]]),np.r_[np.full(len(hf),.8/len(hf)),.2])
''')

record('with_attribution',1,45,
'045：价格大残差并非主要货币问题；日前MAE19.82元但归因71元、LT14元，负荷归因6278元，超额5484元，午后和晚段负荷实际减预测为-2.65与-4.23MW。仅修改负荷，用6小时块与逐时中位数混合中心以及历史残差表达两侧风险；不因23时日前-66.5元尾部扩展价格策略。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
e = ha[:,:,0]-hf[:,:,0]
med = np.median(e,axis=0)
block = np.repeat(np.median(e.reshape(len(hf),4,6),axis=(0,2)),6)
center = .65*med+.35*block
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.85*center[None]+.75*(e-med[None]),0.)
return expected_cap(current,upper,x)
''')

record('with_attribution',1,46,
'046：全日零偏差掩盖负荷时段变化及价格交互；负荷平均误差0.013MW，午后实际减预测+4.62MW、晚间-5.09MW，负荷归因4247元；LT-378元和日前2289元是联合输入敏感性，不代表过度校准。以6小时负荷中心加逐日残差、成对价格误差建模；等量端点两段报价允许在价差不确定时选择半量成交，仍遵守原共同上限。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
e = ha-hf
center = np.repeat(np.median(e[:,:,0].reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.65*center[None]+.6*(e[:,:,0]-np.median(e[:,:,0],axis=0)[None]),0.)
price_med = np.median(e[:,:,1:],axis=0)
x[:,:,1:] = np.maximum(current[None,:,1:]+.45*price_med[None]+.7*(e[:,:,1:]-price_med[None]),0.)
return expected_two_price(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))],price_grid=np.array([0.,2000.]))
''')

record('with_attribution',1,47,
'047：负荷边界比巨大日前单点更值得修改；6时日前残差-114.4元仍未改变负价差方向，日前归因仅113元，负荷4463元，超额4251元、缺额1010元且20时倍率1.124。保持原价格，负荷七日倍率分布占四分之三，稳健中位负荷中心占四分之一，避免孤立尾部决定全部校准。没有依据从一天数据认定该20时异常会重现。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.8*r+.2,0.)
center = current.copy()
center[:,0] *= np.maximum(.8*np.median(r,axis=0)+.2,0.)
return expected_cap(current,upper,np.concatenate([x,center[None]]),np.r_[np.full(len(hf),.75/len(hf)),.25])
''')

record('with_attribution',1,48,
'048：负荷与价格都包含少数大误差，尺度模型保持折中；负荷6时倍率0.887，负荷归因3227元；日前归因2267元，4和12时残差+58.0与+87.8元但大部分小时较小。对负荷与日前同时采用加性和相对残差各半的联合情景，降低单日不足以判断尺度规律的影响，再给原预测二成权重；LT归因零，保留封顶。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
x = np.repeat(current[None],len(hf),axis=0)
load_add = current[None,:,0]+ha[:,:,0]-hf[:,:,0]
load_mult = current[None,:,0]*safe_ratio(ha[:,:,0],hf[:,:,0])
x[:,:,0] = np.maximum(.4*load_add+.4*load_mult+.2*current[None,:,0],0.)
da_add = current[None,:,2]+ha[:,:,2]-hf[:,:,2]
da_mult = current[None,:,2]*safe_ratio(ha[:,:,2],hf[:,:,2])
x[:,:,2] = np.maximum(.5*da_add+.5*da_mult,0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.2,np.full(len(hf),.8/len(hf))])
''')

record('with_attribution',1,49,
'049：近零预测价差上的方向风险具有很大货币影响；20时预测价差约-0.1元、日前实际减预测-89.8元，日前归因15833元远超其18.83元MAE所暗示的重要性，负荷归因4547元。联合七日经验情景之外加入围绕原预测的对称价差扰动，尺度由七日联合价差误差的稳健绝对偏差确定；使用0/2000两段端点让成本模型选择成交强度，不以该天20时实际价格给未来定向。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
e = ha-hf
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.7*r+.3,0.)
x[:,:,1:] = np.maximum(current[None,:,1:]+.7*e[:,:,1:],0.)
se = e[:,:,1]-e[:,:,2]
scale = 1.4826*np.median(np.abs(se-np.median(se,axis=0)[None]),axis=0)
low = current.copy()
high = current.copy()
low[:,2] = np.maximum(current[:,2]-scale,0.)
high[:,2] = np.maximum(current[:,2]+scale,0.)
outcomes = np.concatenate([x,low[None],high[None]])
weights = np.r_[np.full(len(hf),.7/len(hf)),.15,.15]
return expected_two_price(current,upper,outcomes,weights,price_grid=np.array([0.,2000.]))
''')

record('with_attribution',1,50,
'050：一致LT偏差也不自动取得最高修改优先级；当日LT实际均高于预测，平均3.94元，但固定模型LT归因为零；负荷归因8473元、超额7978元，日前归因5027元。优先构建负荷与日前的联合分布：负荷倍率以3小时块中位中心加原日离散，日前保留残差并把中心向全日中位数收缩；维持封顶报价和原LT输入。零归因仅是当前模型下的观察，不声称LT永远无关。仅据目标历史1天提出结构假设，参数未通过收益搜索确定。',body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
block = np.repeat(np.median(r.reshape(len(hf),8,3),axis=(0,2)),3)
e = ha[:,:,2]-hf[:,:,2]
da_center = .5*np.median(e,axis=0)+.5*np.median(e)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.75*block[None]+.25+.7*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.5*da_center[None]+.8*(e-np.median(e,axis=0)[None]),0.)
return expected_cap(current,upper,np.concatenate([x,current[None]]),np.r_[np.full(len(hf),.8/len(hf)),.2])
''')
