"""Week 33 WITH: fifty explicit, case-specific author decisions; no policy search."""
from record_three_day_proposals import record

B = 'with_attribution'
W = 33
LIMIT = '；作者仅见1天，不能确认跨日延续；运行残差仍取此前7天，系数为保守设计而非收益搜索；当前策略反事实是固定校准背景下的输入敏感性，不是可达后悔值。'

record(B, W, 1,
    '001：日前预测偏高30.31，四个6小时块实际减预测为-46.79/-51.79/-13.96/-8.71，价差错向3小时；当前日前敏感性3670元、偏正费用19586元；保持负荷机制，日前块中位校准由0.45增至0.65，保留去中心分散与原预测锚，有限加强同号校准' + LIMIT,
    edits=[('+.45*db[None]+1.20*(d-dm[None])', '+.65*db[None]+1.20*(d-dm[None])')])

record(B, W, 2,
    '002：负荷实际/预测1.086、缺额费5591元；日前预测偏低29.17且四块实际减预测均为正，价差错向4小时，当前日前敏感性2092元；前策略只有负荷校准，增入0.40日前块中位及0.55去中心联合残差；负荷负贡献不作为过度校准证明，原负荷规则不动' + LIMIT,
    edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.20,np.full(len(hf),.80/len(hf))])',
            '    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.40*db[None]+.55*(d-dm[None]),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.20,np.full(len(hf),.80/len(hf))])')])

record(B, W, 3,
    '003：日前MAE93.91而日偏差仅-4.87，四块误差方向交替，价差错向6小时，当前日前敏感性14805元；现有0.65块中心可能抹平小时差异，将日前中心从0.05逐时+0.65块中位调整为0.25逐时+0.45块中位，总中心强度及联合分散不变，以减少粗块混合' + LIMIT,
    edits=[('+.05*dm[None]+.65*db[None]+1.40*(d-dm[None])', '+.25*dm[None]+.45*db[None]+1.40*(d-dm[None])')])

record(B, W, 4,
    '004：日前实际减预测四块24.50/14.20/16.05/8.19，当前日前敏感性2797元，价差错向4小时；原策略只调负荷，增入0.45日前块中位与0.35去中心残差，同时保留70%原预测权重，避免凭一天完全替换预测' + LIMIT,
    edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.70,np.full(len(hf),.30/len(hf))])',
            '    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.45*db[None]+.35*(d-dm[None]),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.70,np.full(len(hf),.30/len(hf))])')])

record(B, W, 5,
    '005：负荷MAE18.78、比率标准差0.151，四块实际减预测6.71/-3.31/11.63/14.65；缺额费16779元与超额费3352元并存，当前负荷敏感性11749元，价差无错向；将负荷去中心残差系数0.55增至0.85以保留双向负荷分散，弱块中心和价格保持原样' + LIMIT,
    edits=[('+.55*(r-rm[None])', '+.85*(r-rm[None])')])

record(B, W, 6,
    '006：原部署固定预测，负荷MAE0.98、日前MAE78.40，日前偏差6.74远小于MAE且价差错向6小时；固定参考和当前日前敏感性均约38634元；新增只作用于日前的七日情景，以0.20逐时中位和0.85去中心残差呈现分散，原预测占35%，负荷与中长期价格不校准' + LIMIT,
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.20*dm[None]+.85*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(B, W, 7,
    '007：日前预测偏高61.99、MAE112.96，四块实际减预测-23.50/-13.66/-76.77/-134.03，错向10小时；当前日前敏感性61793元；保留原负荷与1.15联合残差分散，将日前块中心0.50增至0.70以适度体现块内负向误差，中长期负贡献不解释为校准过强' + LIMIT,
    edits=[('+.05*dm[None]+.50*db[None]', '+.05*dm[None]+.70*db[None]')])

record(B, W, 8,
    '008：日前预测偏低32.58，实际减预测四块45.02/27.84/20.30/37.18，错向5小时，当前日前敏感性2460元；前策略已用0.80块中心，仅小幅增至0.90，保持负荷和分散不变；负荷负贡献不足以判定其过度校准' + LIMIT,
    edits=[('+.80*db[None]+.30*(d-dm[None])', '+.90*db[None]+.30*(d-dm[None])')])

record(B, W, 9,
    '009：原固定策略下负荷MAE0.95而日前MAE125.62、预测偏高81.16，四块实际减预测皆负，价差错向6小时；当前日前敏感性54047元；新增日前七日块中位0.55与去中心残差0.80的情景，原预测保留30%，不以一天偏差直接平移未来价格' + LIMIT,
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.55*db[None]+.80*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')

record(B, W, 10,
    '010：负荷实际/预测0.978，块误差0.67/-4.07/-8.36/-6.63，当前负荷敏感性3364元高于日前1501元；已有块与小时混合负荷中心，中心强度0.50增至0.70，仍保留50%原预测及裁剪分散，日前规则不动，按块区别近零和负向误差' + LIMIT,
    edits=[('1.+.50*(.25*rm[None]+.75*rb[None]-1.)', '1.+.70*(.25*rm[None]+.75*rb[None]-1.)')])

record(B, W, 11,
    '011：负荷MAE29.21且分块误差异号，已有加性负荷分散；日前预测偏低32.44，四块实际减预测18.22/33.33/27.04/51.15，错向5小时、当前日前敏感性5994元；补入此前缺失的日前0.45块中位与0.45去中心残差，保持负荷中心避免把异号误差统一抬升' + LIMIT,
    edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])',
            '    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.45*db[None]+.45*(d-dm[None]),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])')])

record(B, W, 12,
    '012：两段低价报价涉及17小时，偏负费用11224元；日前MAE15.83、偏差1.83，错向3小时，当前日前敏感性2575元高于负荷823元；不把中长期负贡献视为策略错误，将日前去中心分散0.55增至0.80，保留原中心、负荷及0/2000两段价格集合，覆盖均值难以描述的双向误差' + LIMIT,
    edits=[('+.55*(e-np.median(e,axis=0)[None])', '+.80*(e-np.median(e,axis=0)[None])')])

record(B, W, 13,
    '013：负荷MAE0.93而日前MAE134.27、日偏差-5.14，四块误差-21.37/79.59/-88.25/50.61，价差错向9小时；当前日前敏感性37285元；日前中心由0.40块中位改为0.15逐时+0.25块中位，总强度0.40不变，保留1.05分散以减少六小时中心对相反小时误差的混合' + LIMIT,
    edits=[('+.40*db[None]+1.05*(d-dm[None])', '+.15*dm[None]+.25*db[None]+1.05*(d-dm[None])')])

record(B, W, 14,
    '014：固定策略下负荷实际/预测1.022、四块负荷误差均正，缺额18小时；日前预测偏低28.57且四块实际减预测24.40至31.94，错向5小时，当前负荷/日前敏感性1938/3254元；新增收缩负荷块中心0.50及裁剪分散0.50，配合日前0.65块中心与0.35分散，原预测保留35%' + LIMIT,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.50*(rb[None]-1.)+.50*np.clip(r-rm[None],-.10,.10),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.65*db[None]+.35*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(B, W, 15,
    '015：日前预测偏高14.85，四块实际减预测均负，错向2小时，当前日前敏感性3407元；原日前中心仅0.05、分散0.10，将两者改为0.35及0.35，保留负荷、报价集合与中长期规则，使两段报价内部情景纳入有限日前误差而不据此改变物理结算' + LIMIT,
    edits=[('+.05*(.25*dm+.75*db)[None]+.10*(d-dm[None])', '+.35*(.25*dm+.75*db)[None]+.35*(d-dm[None])')])

record(B, W, 16,
    '016：固定策略下负荷实际/预测1.095、比率标准差0.010，四块负荷实际减预测15.50至18.16，缺额费14973元；日前MAE76.33但偏差4.20、分块异号，当前日前敏感性15816元；新增0.75负荷块中心，日前只用0.15逐时中心与0.80去中心残差，原预测占25%，不将近零日前日均差当作无风险' + LIMIT,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.75*(rb[None]-1.)+.50*np.clip(r-rm[None],-.15,.15),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.15*dm[None]+.80*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])''')

record(B, W, 17,
    '017：负荷MAE0.91，日前MAE17.15，首块实际减预测-26.32、其余1.84/-6.65/-5.51；价差错向1小时、当前日前敏感性1652元；原策略只含负荷残差，增入0.35日前块中心和0.25去中心残差，以局部弱校准处理首块差异，保留40%原预测' + LIMIT,
    edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])',
            '    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.35*db[None]+.25*(d-dm[None]),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])')])

record(B, W, 18,
    '018：负荷MAE23.61、比率标准差0.257；22时预测101.93而实际212.00、比率2.080，13时误差-66.39，缺额费18858元、当前负荷敏感性10260元；将负荷乘性残差改为MW加性残差，保留0.80混合中心及0.85去中心分散，避免将较低历史预测分母形成的倍率直接放大未来负荷；日前规则保持' + LIMIT,
    edits=[('    r = safe_ratio(ha[:,:,0],hf[:,:,0])\n    rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,0] *= np.maximum(1.+.80*(.30*np.median(r,axis=0)[None]+.70*rb[None]-1.)+.85*(r-np.median(r,axis=0)[None]),0.)',
            '    le = ha[:,:,0]-hf[:,:,0]\n    lm = np.median(le,axis=0)\n    lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,0] = np.maximum(current[None,:,0]+.80*(.30*lm[None]+.70*lb[None])+.85*(le-lm[None]),0.)')])

record(B, W, 19,
    '019：负荷MAE4.33，日前MAE26.37但偏差-3.17，价差错向5小时；当前日前敏感性4223元高于负荷1915元，原策略仅含负荷；加入0.15逐时日前中心及0.70去中心残差，侧重分散而非统一价格平移，原负荷与30%预测锚保留' + LIMIT,
    edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])',
            '    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    x[:,:,2] = np.maximum(current[None,:,2]+.15*dm[None]+.70*(d-dm[None]),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])')])

record(B, W, 20,
    '020：负荷MAE22.63而日偏差-0.78，块误差-0.18/-8.28/-7.32/18.91，缺额费16652元、当前负荷敏感性8288元；日前敏感性1238元且仅2小时错向，先将负荷去中心分散0.85增至1.00，保留原块中心、±0.30裁剪与预测锚，增强分布表达而不据近零日均作统一抬量' + LIMIT,
    edits=[('+.85*np.clip(r-rm[None],-.30,.30)', '+1.00*np.clip(r-rm[None],-.30,.30)')])

record(B, W, 21,
    '021：负荷MAE1.76，日前预测偏高24.63、MAE25.89，四块实际减预测-27.47/-22.74/-24.76/-23.54；当前日前敏感性2075元，价差错向1小时；原策略无价格校准，新增0.55全七日中位日前中心及0.35去中心残差，保留65%原预测，利用同一天各块方向一致的有限证据' + LIMIT,
    edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.65,np.full(len(hf),.35/len(hf))])',
            '    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    x[:,:,2] = np.maximum(current[None,:,2]+.55*np.median(d)+.35*(d-dm[None]),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.65,np.full(len(hf),.35/len(hf))])')])

record(B, W, 22,
    '022：日前MAE102.72，四块实际减预测32.39/-35.13/17.16/114.90，错向6小时，当前日前敏感性11348元；原日前中心混合30%全局中位，将中心从0.20逐时+0.50块+0.30全局改成0.30逐时+0.70块，中心总强度与分散不变，减少对异号时段施加同一全局偏移' + LIMIT,
    edits=[('dc = .20*dm+.50*db+.30*np.median(d)', 'dc = .30*dm+.70*db')])

record(B, W, 23,
    '023：负荷比率0.982且当前负荷敏感性298元；日前MAE33.23、日偏差-14.82，四块含负向块-8.49，错向4小时、当前日前敏感性1318元；已有完整块中位校准，保持中心1.00而将日前去中心分散0.40增至0.65，以呈现相反误差而不再增大平均价格修正' + LIMIT,
    edits=[('+1.00*db[None]+.40*(d-dm[None])', '+1.00*db[None]+.65*(d-dm[None])')])

record(B, W, 24,
    '024：固定策略下日前预测偏高42.21、四块实际减预测-47.61/-40.80/-25.47/-54.96，错向3小时；当前日前敏感性8193元远高于负荷999元，偏正费用18463元；新增只针对日前的0.65块中位及0.40去中心残差情景，原预测保留30%，负荷和中长期价格维持输入' + LIMIT,
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.65*db[None]+.40*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')

record(B, W, 25,
    '025：固定策略下负荷预测偏低3.24且四块误差均正，缺额18小时；日前预测偏低18.54、四块实际减预测9.68至25.24，错向2小时，当前负荷/日前敏感性1177/1796元；新增负荷加性0.55块中心与0.40分散，日前0.45块中心与0.30分散，保留40%原预测；不因中长期负贡献单独调整该价格' + LIMIT,
    body='''le = ha[:,:,0]-hf[:,:,0]
lm = np.median(le,axis=0)
lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.55*lb[None]+.40*(le-lm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.45*db[None]+.30*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])''')

record(B, W, 26,
    '026：负荷MAE1.22、日前MAE3.79，当前负荷/日前敏感性仅105/30元；唯一错向17时预测价差3.51、实际-0.42，属近零边界；维持负荷与报价集合，只将等效日前价差去中心残差0.40微增至0.50，表示小幅边界不确定性，不以微小归因作大幅重构' + LIMIT,
    edits=[('+.10*db[None]+.40*(d-dm[None])', '+.10*db[None]+.50*(d-dm[None])')])

record(B, W, 27,
    '027：负荷预测偏高14.81且四块皆高估；当前负荷贡献-3810元本身不能证明过度校准；日前MAE16.53、当前日前敏感性1801元，首块2时与5时价差错向方向相反；将等效价差中心由0.35块中位改为0.20逐时+0.15块中位，保留总校准强度、分散与负荷，区分块内小时' + LIMIT,
    edits=[('+.35*db[None]+.85*(d-dm[None])', '+.20*dm[None]+.15*db[None]+.85*(d-dm[None])')])

record(B, W, 28,
    '028：负荷实际/预测1.036，四块实际减预测8.67/4.77/5.74/6.58，缺额费5571元且12小时缺额；当前负荷敏感性2094元，已有价格联合情景；将负荷块中心0.35增至0.55，保留0.50裁剪分散与55%原预测锚，作有限的同号负荷校准' + LIMIT,
    edits=[('1.+.35*(rb[None]-1.)', '1.+.55*(rb[None]-1.)')])

record(B, W, 29,
    '029：日前MAE74.04、日偏差-46.37，但块误差-10.38/63.34/-10.85/143.38异号，错向5小时；当前日前敏感性13354元，原策略只有负荷情景；加入日前0.35块中位和0.80去中心残差，保留负荷机制与45%预测锚，不将日均高估或低估直接外推到全部小时' + LIMIT,
    edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])',
            '    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.35*db[None]+.80*(d-dm[None]),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])')])

record(B, W, 30,
    '030：固定策略下日前MAE90.86，块误差32.14/57.96/-64.77/108.28，错向6小时；当前日前敏感性24531元高于负荷3150元；新增日前0.15逐时+0.35块中心及1.00去中心残差情景，原预测占35%，用分块和分散表示混合方向，负荷及中长期价格不另做判断' + LIMIT,
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.15*dm[None]+.35*db[None]+1.00*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(B, W, 31,
    '031：固定策略下负荷MAE1.00而日前MAE126.80，四块实际减预测8.73/-137.76/-38.39/27.51，错向6小时、当前日前敏感性72114元；新增0.30日前块中位和1.10去中心残差情景，原预测占35%，侧重广泛双向价格不确定性，避免以日偏差34.98作全小时平移' + LIMIT,
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.30*db[None]+1.10*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(B, W, 32,
    '032：固定策略下负荷预测偏低3.92，四块实际减预测3.96/1.59/9.21/0.92，缺额费3974元且13小时缺额；当前负荷敏感性2274元、价差无错向；只引入负荷加性0.55块中位与0.60去中心残差，35%原预测锚保留，不因日前微小负贡献改动价格' + LIMIT,
    body='''le = ha[:,:,0]-hf[:,:,0]
lm = np.median(le,axis=0)
lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.55*lb[None]+.60*(le-lm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(B, W, 33,
    '033：日前预测偏低21.70，四块实际减预测30.95/28.76/7.17/19.92，错向4小时、当前日前敏感性2906元；前策略日前中心偏重0.60全局中位，将0.10块+0.60全局改为0.50块+0.20全局，总中心0.70不变，以区分日内差异且保留原分散和负荷' + LIMIT,
    edits=[('+.10*db[None]+.60*np.median(d)', '+.50*db[None]+.20*np.median(d)')])

record(B, W, 34,
    '034：负荷MAE14.24而日偏差-1.90，四块实际减预测12.54/-1.41/6.43/-9.96，缺额费7027元、当前负荷敏感性6219元；日前当前敏感性487元；将负荷中心由0.45全局+0.55块改为0.20逐时+0.80块，保留中心总强度、分散及价格，减少异号时段共用全局位移' + LIMIT,
    edits=[('lc = .45*np.median(le)+.55*lb', 'lc = .20*lm+.80*lb')])

record(B, W, 35,
    '035：固定策略下日前MAE125.29，前两块实际减预测42.60/14.62、后两块-108.16/-114.86，错向7小时；当前日前敏感性103066元，负荷MAE仅3.29；新增日前0.20逐时+0.40块中位及0.85去中心残差，保留30%原预测，不据负荷负贡献推断校准问题' + LIMIT,
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.20*dm[None]+.40*db[None]+.85*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')

record(B, W, 36,
    '036：固定策略下负荷MAE15.90但偏差-0.06，日前MAE79.31且四块110.16/-10.06/-4.14/-68.22；当前负荷/日前敏感性8387/19485元，缺额与超额费8629/976元；新增同一历史日索引的联合情景，负荷0.25块中心+0.90加性分散，日前0.25块中心+0.95分散，原预测35%，避免用近零日均抹掉双向不确定性' + LIMIT,
    body='''le = ha[:,:,0]-hf[:,:,0]
lm = np.median(le,axis=0)
lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.25*lb[None]+.90*(le-lm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None]+.95*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(B, W, 37,
    '037：负荷MAE18.80，四块实际减预测-8.72/-2.93/-24.82/1.77，缺额费8958元与超额费420元并存；当前负荷敏感性5735元高于日前1467元；将负荷0.55纯块中心改为同强度的25%逐时+75%块混合，保留全部去中心分散，以局部形状处理差异而不一律减量' + LIMIT,
    edits=[('1.+.55*(rb[None]-1.)', '1.+.55*(.25*rm[None]+.75*rb[None]-1.)')])

record(B, W, 38,
    '038：固定策略下日前MAE129.22，四块实际减预测49.16/-26.63/-13.76/-144.10，错向7小时、当前日前敏感性104505元；负荷MAE3.21；采用七日每个小时原始日前残差的0.75收缩联合情景并保留35%原预测，直接保留时段形状，避免一个全局中心覆盖相反方向' + LIMIT,
    body='''d = ha[:,:,2]-hf[:,:,2]
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.75*d,0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(B, W, 39,
    '039：中长期预测偏低2.70、MAE2.82，四块实际减预测2.59/2.02/2.95/3.23，当前中长期敏感性692元；5时价差由预测-11.35变为实际15.00，已有负荷和日前情景；新增中长期全七日中位残差的0.50收缩校准，仅在原情景部分生效，保留预测锚与原日前机制' + LIMIT,
    edits=[('    anchor = current.copy()', '    lt_error = ha[:,:,1]-hf[:,:,1]\n    x[:,:,1] = np.maximum(current[None,:,1]+.50*np.median(lt_error),0.)\n    anchor = current.copy()')])

record(B, W, 40,
    '040：固定策略下负荷预测偏低4.48，四块实际减预测6.46/3.96/0.18/7.31，缺额费4995元且13小时缺额；当前负荷敏感性2268元高于日前978元，日前日偏差近零；新增负荷加性0.50块中心及0.65去中心残差，保留40%原预测，以分块弱校准处理同日负荷不足' + LIMIT,
    body='''le = ha[:,:,0]-hf[:,:,0]
lm = np.median(le,axis=0)
lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.50*lb[None]+.65*(le-lm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])''')

record(B, W, 41,
    '041：日前MAE74.74、预测偏高34.24，四块实际减预测均负且幅度5.71至54.19，错向5小时、当前日前敏感性35760元；已有两段报价情景，将日前混合中心0.30增至0.50、去中心分散0.60增至0.85，保留负荷和报价集合，同时表示方向与小时偏离' + LIMIT,
    edits=[('+.30*(.25*dm+.75*db)[None]+.60*(d-dm[None])', '+.50*(.25*dm+.75*db)[None]+.85*(d-dm[None])')])

record(B, W, 42,
    '042：负荷MAE16.04，四块实际减预测2.05/-14.00/-11.59/0.88，缺额费6837元与超额费3238元并存；当前负荷敏感性10569元高于日前1597元；将负荷块中心0.20增至0.40，保留0.90裁剪分散及原预测30%，让中间两个负向块与两端近零块分别校准' + LIMIT,
    edits=[('1.+.20*(rb[None]-1.)', '1.+.40*(rb[None]-1.)')])

record(B, W, 43,
    '043：固定策略下负荷MAE1.04而日前MAE125.21，四块实际减预测70.24/-60.46/-74.60/151.62，错向5小时、当前日前敏感性15952元；新增日前0.45块中位及0.90去中心残差情景，保留40%原预测，不用日偏差-21.70覆盖日内相反价格误差' + LIMIT,
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.45*db[None]+.90*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])''')

record(B, W, 44,
    '044：日前预测偏低5.58、中长期预测偏低1.87，二者残差之差四块约2.37/6.39/4.88/1.20均正；仅17时价差错向且实际-0.42接近零，当前日前敏感性112元；只把等效价差块中心0.30微增至0.40，保留小时中心、分散、负荷和两段报价，修改尺度与有限证据相称' + LIMIT,
    edits=[('+.20*dm[None]+.30*db[None]+1.00*(d-dm[None])', '+.20*dm[None]+.40*db[None]+1.00*(d-dm[None])')])

record(B, W, 45,
    '045：固定策略下负荷预测偏高11.47、四块误差均负，比率0.943，超额8小时；日前MAE128.14、四块-50.77/-145.80/-57.92/73.08，当前负荷/日前敏感性10314/23435元；新增同日索引联合情景，负荷0.75块中心和0.50裁剪分散，日前0.35块中心和0.90分散，原预测30%，同时处理负荷偏移与双向价格误差' + LIMIT,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.75*(rb[None]-1.)+.50*np.clip(r-rm[None],-.15,.15),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.35*db[None]+.90*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')

record(B, W, 46,
    '046：负荷MAE18.10，块实际减预测1.36/-4.81/-8.48/-14.64，当前负荷敏感性12388元而日前1665元；原负荷中心仅依赖块，将0.75块中心改为0.20逐时+0.55块中心，保留总强度0.75和1.10加性分散，以细化块内误差并保留末块负向信息，不据中长期负贡献改其规则' + LIMIT,
    edits=[('+.75*lb[None]+1.10*(le-lm[None])', '+.20*lm[None]+.55*lb[None]+1.10*(le-lm[None])')])

record(B, W, 47,
    '047：日前MAE102.53、日偏差3.46，错向7小时，当前日前敏感性24122元；负荷MAE14.96、缺额费8887元和负荷敏感性7844元也不小；保留已经联合建模的负荷与价格情景，将原预测锚45%降为30%、历史联合情景55%升为70%，有限增加不确定性分布的权重，不把中长期负贡献解释为过度校准' + LIMIT,
    edits=[('np.r_[.45,np.full(len(hf),.55/len(hf))]', 'np.r_[.30,np.full(len(hf),.70/len(hf))]')])

record(B, W, 48,
    '048：固定策略下日前MAE111.17、价差错向11小时，当前日前敏感性84315元；后三块平均误差6.87/-0.27/-1.53虽接近零仍含多次错向，负荷MAE3.83；新增日前0.25逐时中位与1.00去中心残差情景，原预测占30%，不用粗块均值消除小时间相反误差' + LIMIT,
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.25*dm[None]+1.00*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')

record(B, W, 49,
    '049：日前MAE106.88，四块实际减预测2.35/39.98/-126.48/8.24，错向6小时、当前日前敏感性71329元；已有历史情景与对称价格压力情景，但压力中心只取0.60块中位；将压力中心对齐主情景的0.75倍逐时25%/块75%混合中心，保留尾部幅度、权重、负荷及两段报价，使两类情景采用同一小时校准基准' + LIMIT,
    edits=[('stress_center = .60*np.repeat(np.median(e[:,:,2].reshape(len(hf),4,6),axis=(0,2)),6)', 'stress_center = .75*(.25*dm+.75*db)')])

record(B, W, 50,
    '050：负荷MAE0.86、比率标准差0.0056，块实际减预测-0.31/-0.26/0.48/-0.40，价差无错向；当前负荷敏感性78元，价格敏感性很小；仅将负荷中心中全局权重0.30降至0.20、块权重0.35升至0.45，中心总强度和中性项不变，以小幅局部化保留混合方向，价格机制不动' + LIMIT,
    edits=[('.35*block[None]+.30*np.median(r)+.35+', '.45*block[None]+.20*np.median(r)+.35+')])
