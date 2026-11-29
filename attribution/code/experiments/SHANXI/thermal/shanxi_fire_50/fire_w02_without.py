"""Kov: fifty individually authored week-02 proposals, without attribution.

Every case body and numerical choice below was specified after reading that
case's authorized three-day packet and inherited sources.  The common prefix
only computes numerical summaries; it does not select a policy or a candidate.
Executing this script invokes only record's historical interface checks.
"""
from record_proposals import record

BRANCH = 'without_attribution'
WEEK = 2

STATS = '''
e=ha-hf
n=len(e)
h=e.mean(axis=0)
g=h.mean(axis=0)
b=np.repeat(h.reshape(4,6,3).mean(axis=1),6,axis=0)
d=e.mean(axis=1)
gain=n/(n+3.0)
center=current.copy()
'''

LIMIT = (' 证据边界：仅使用本案2024-07-14至2024-07-16三天允许历史及继承源码；'
         '误差均为实际减预测，Q单位MW，DA/RT单位元/MWh。Q仅是在线交付代理。'
         '三天不足以确认偏差、尾部概率或相关结构的持续性，参数是本案判断，未按经济表现搜索；'
         '不把收入成本或接受标记解释为因果归因，不保证下一期增益或分支排名。'
         '无历史返回原预测；有历史按样本量收缩；容量和非负价格投影由公共接口处理。')

PROPOSALS = []

PROPOSALS.append((1,
'''上一提案已执行，RT原校准为全日均值0.25、六小时块0.30。新窗RT日均误差-41.769/-18.269/-55.837，三天同负，整体-38.625；末块却+19.861，因此不整日全额下调。将RT改为0.55全日均值加0.25分块，历史收缩分母为天数加2；Q仅0.30全日均值，DA为0.20全日加0.10分块。保留联合日残差，Q/DA/RT尺度0.45/0.65/0.65，中心权重0.50，其余等权；比旧RT尺度0.55略增以承认115.320的标准差。''',
STATS+'''
gain=n/(n+2.0)
center[:,0]+=gain*0.30*g[0]
center[:,1]+=gain*(0.20*g[1]+0.10*b[:,1])
center[:,2]+=gain*(0.55*g[2]+0.25*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.45,0.65,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
'''))

PROPOSALS.append((2,
'''上一执行代码是比例Q和较强DA偏差的单点修正。现Q均误差0.052、DA1.735，RT均值0.778但标准差185.136；RT日均-8.910/+44.251/-33.007，末块日均+35.324/+103.190/-162.303，单点难表达不稳定性。取消Q比例放大，改Q均值0.10、DA全日0.20加分块0.10、RT日均中位数0.10，均按天数加4收缩。联合残差先逐通道截在正负20/100/300，再逐小时重心归零，尺度0.50/0.65/0.65；中心权重0.55、历史合计0.45。截尾仅作用内部预测情景，不修改观测。''',
STATS+'''
gain=n/(n+4.0)
center[:,0]+=gain*0.10*g[0]
center[:,1]+=gain*(0.20*g[1]+0.10*b[:,1])
center[:,2]+=gain*0.10*np.median(d[:,2])
r=np.clip(e-h,-np.array([20.0,100.0,300.0]),np.array([20.0,100.0,300.0]))
r-=r.mean(axis=0)
outcomes=np.concatenate((center[None],center[None]+r*np.array([0.50,0.65,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
'''))

PROPOSALS.append((3,
'''上一提案未执行，当前继承为固定点；不恢复旧0.80的Q校准。Q均误差-0.304且RT-0.747，RT三天-26.014/-5.290/+29.064相互抵消；DA均值-2.971，首个六小时块-19.548。新设Q均值0.10，DA全日0.15加各块0.20，RT全日0.05加分块0.15，按天数加4收缩，以轻度时间结构代替强均值校准。联合去小时均值残差尺度0.50/0.70/0.65，中心权重0.60、历史0.40；不给三天中最后RT正偏差趋势外推。''',
STATS+'''
gain=n/(n+4.0)
center[:,0]+=gain*0.10*g[0]
center[:,1]+=gain*(0.15*g[1]+0.20*b[:,1])
center[:,2]+=gain*(0.05*g[2]+0.15*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.70,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''))

PROPOSALS.append((4,
'''上一提案未执行，当前是原预测点。Q均误差0.294，DA2.292，RT-7.444但日均-11.550/-25.338/+14.556；RT首块-49.520而其他块-2.467至12.700。新Q均值0.10，DA全日0.15加块0.15；RT采用日均中位数0.20加六小时块0.30，不沿用旧较强DA全日0.55和块0.35。按天数加3收缩，联合残差0.45/0.60/0.65，中心权重0.60、历史0.40，让首块校准仍保留反向样本。''',
STATS+'''
center[:,0]+=gain*0.10*g[0]
center[:,1]+=gain*(0.15*g[1]+0.15*b[:,1])
center[:,2]+=gain*(0.20*np.median(d[:,2])+0.30*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.45,0.60,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''))

PROPOSALS.append((5,
'''上一提案未执行，当前为固定点。RT全日仅+4.650，但六小时块+54.784/-36.843/-45.809/+46.470呈相反方向；DA块也有+14.017/-13.951。采用弱整体与收缩块结构：Q全日0.20，DA全日0.10加块0.20，RT日均中位数0.10加块0.35，天数加3收缩。联合残差尺度0.50/0.65/0.60，中心0.55、历史0.45。旧提案RT块0.20且全日均值0.15，本次重心放在块间差异，但不认为三天已证实固定日内形态。''',
STATS+'''
center[:,0]+=gain*0.20*g[0]
center[:,1]+=gain*(0.10*g[1]+0.20*b[:,1])
center[:,2]+=gain*(0.10*np.median(d[:,2])+0.35*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.65,0.60])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
'''))

PROPOSALS.append((6,
'''上一提案未执行。当前固定点的三日利润159698.256/19903.480/191792.579有较大波动，但不能据此判定损失属于哪一变量。DA四块误差均负，整体-4.703；RT全日-0.569而第三块三日分别-28.021/-70.341/-31.035。新Q均值0.15，DA全日0.45加块0.20；RT日均中位数0.05加各日六小时块中位数0.35，天数加3收缩。联合残差尺度0.50/0.75/0.65，中心0.45、历史0.55；相较旧RT仅块0.15加强重复出现的下午负偏差，不使用利润反推补偿量。''',
STATS+'''
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.15*g[0]
center[:,1]+=gain*(0.45*g[1]+0.20*b[:,1])
center[:,2]+=gain*(0.05*np.median(d[:,2])+0.35*rb[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.75,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.45,np.full(n,0.55/n)])
'''))

PROPOSALS.append((7,
'''上一提案未执行，继承固定点。Q均误差0.291不支持旧0.65的全日校准；DA日均+2.279/-3.123/-9.939、RT+11.909/-23.585/-6.391，方向未完全一致，RT首块均值-35.227。新Q全日0.15，DA全日0.30加块0.15，RT日均中位数0.25加块0.20，天数加3收缩。历史联合残差0.55/0.70/0.60，中心0.55、历史0.45，降低旧RT块中位数0.55带来的三天局部估计依赖。''',
STATS+'''
center[:,0]+=gain*0.15*g[0]
center[:,1]+=gain*(0.30*g[1]+0.15*b[:,1])
center[:,2]+=gain*(0.25*np.median(d[:,2])+0.20*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.55,0.70,0.60])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
'''))

PROPOSALS.append((8,
'''上一提案未执行，当前固定点。Q-0.230和DA0.109均值接近零，RT三天均负-47.503/-22.229/-10.179；RT首两块-88.410/-39.940而第三块+50.529，不能把整体下降全量推广到下午。新Q全日0.10，DA全日0.10；RT日均中位数0.55加六小时块0.25，天数加2收缩。原被拒提案是RT全日均值0.60及不等块权重，本次使用稳健水平且各块统一权重。联合残差0.50/0.65/0.70、中心0.50、历史0.50，保留137.716的RT波动。''',
STATS+'''
gain=n/(n+2.0)
center[:,0]+=gain*0.10*g[0]
center[:,1]+=gain*0.10*g[1]
center[:,2]+=gain*(0.55*np.median(d[:,2])+0.25*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
'''))

PROPOSALS.append((9,
'''上一提案已执行，其RT块系数0.35。当前RT日均+10.642/+48.425/-36.993而各块均值仅+0.929至+15.721，持续性不足；DA全日0.015也不支持整体平移。改Q均值0.15，DA块0.10，RT日均中位数0.15加块0.15，收缩改天数加4。联合残差Q/DA/RT尺度0.50/0.75/0.70，中心从0.40升至0.60、历史0.40；增加RT相对尺度同时减小中心修正，保留反向日而不把单一正日当趋势。''',
STATS+'''
gain=n/(n+4.0)
center[:,0]+=gain*0.15*g[0]
center[:,1]+=gain*0.10*b[:,1]
center[:,2]+=gain*(0.15*np.median(d[:,2])+0.15*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.75,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''))

PROPOSALS.append((10,
'''上一单点提案未执行。Q均值0.243很小，DA后两日+6.643/+6.926，RT三天-34.958/-25.571/-25.074较一致；RT块中第二块+13.081，故分块调整仍需克制。新Q均值0.10，DA全日0.30加块0.10，RT日均中位数0.70加块0.20，天数加2收缩。相较旧RT全日0.35加块0.20单点，本次加强重复水平并增加联合情景：残差尺度0.45/0.60/0.60，中心0.65、历史0.35。''',
STATS+'''
gain=n/(n+2.0)
center[:,0]+=gain*0.10*g[0]
center[:,1]+=gain*(0.30*g[1]+0.10*b[:,1])
center[:,2]+=gain*(0.70*np.median(d[:,2])+0.20*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.45,0.60,0.60])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.65,np.full(n,0.35/n)])
'''))

PROPOSALS.append((11,
'''上一提案未执行，当前固定点。Q均误差-0.119、DA-1.326较小；RT均值+12.045，四块均正但前两日正、末日-10.723，小时误差95分位260.672。已实现利润中第二天19903.480，仅说明结果波动。新Q全日0.10、DA全日0.15加块0.10，RT日均中位数0.25加块0.15；天数加3收缩。保留未截尾的日内联合残差0.50/0.75/0.70、中心0.45、历史0.55，区别旧0.60的RT尺度与0.50中心权重，不据结果指定某通道为损失原因。''',
STATS+'''
center[:,0]+=gain*0.10*g[0]
center[:,1]+=gain*(0.15*g[1]+0.10*b[:,1])
center[:,2]+=gain*(0.25*np.median(d[:,2])+0.15*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.75,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.45,np.full(n,0.55/n)])
'''))

PROPOSALS.append((12,
'''上一提案未执行，固定点继续作为源码基准。RT日均+26.557/-31.184/-22.306，后三块均值-3.060/+2.774/-20.936；DA均值-0.343接近零。新Q均值0.20、DA块0.10，RT用近日日权重0.85递减估计全日水平0.25，再加块0.20；天数加4收缩。按同一权重对残差去均值，Q/DA/RT尺度0.50/0.70/0.65，中心0.55、历史0.45。比旧只用RT块0.20增加轻度近期水平，但不外推正负变化趋势。''',
STATS+'''
gain=n/(n+4.0)
w=0.85**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
center[:,0]+=gain*0.20*g[0]
center[:,1]+=gain*0.10*b[:,1]
center[:,2]+=gain*(0.25*hw[:,2].mean()+0.20*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-hw)*np.array([0.50,0.70,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,0.45*w])
'''))

PROPOSALS.append((13,
'''上一提案已执行；其DA首块中位数系数0.60且RT只用日均中位数0.20。DA三日-4.153/-2.538/-2.599一致，RT却-62.598/-3.417/+45.866且标准差149.747；首两块RT负、后两块正，日别块方向也不稳定。改Q全日0.10、DA全日0.50加块0.15，RT日均中位数0.15加块0.15；天数加3收缩。RT联合残差尺度升到0.75，Q/DA为0.50/0.70，中心0.50、历史0.50。实际末日110319.014不被用来挑候选或推断RT单独造成损失。''',
STATS+'''
center[:,0]+=gain*0.10*g[0]
center[:,1]+=gain*(0.50*g[1]+0.15*b[:,1])
center[:,2]+=gain*(0.15*np.median(d[:,2])+0.15*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.70,0.75])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
'''))

PROPOSALS.append((14,
'''上一提案未执行。RT三日均偏正+56.368/+12.491/+13.235，晚间块逐日+47.514/+64.593/+53.252，比首块+82.608/-86.023/+4.687更一致；DA均值-2.098。三日实际利润28096.383/-12898.615/191792.579显示下行结果，但无因果分解。新Q全日0.15、DA全日0.30，RT日均中位数0.45加各日块中位数0.35；天数加2收缩。联合残差0.50/0.65/0.75，中心0.40、历史0.60，支持的风险权重0.08、尾部参数0.75。该轻度下尾目标是样本有限下的选择，并非已估计可靠尾部概率或证明收益改善。''',
STATS+'''
gain=n/(n+2.0)
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.15*g[0]
center[:,1]+=gain*0.30*g[1]
center[:,2]+=gain*(0.45*np.median(d[:,2])+0.35*rb[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.65,0.75])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.40,np.full(n,0.60/n)],risk_aversion=0.08,risk_alpha=0.75)
'''))

PROPOSALS.append((15,
'''上一单点提案已执行，DA全日系数0.65；新窗DA日均-0.760/+11.517/-2.711，均值+2.682主要受一日影响。Q全日-0.089，RT全日-3.278而块+12.940/-40.625/+26.595/-12.020。保留Q全日0.10，DA改日均中位数0.30加块0.10，RT日均中位数0.10加块0.20，按天数加3收缩。由单点改中心0.65、历史0.35的联合样本，残差0.55/0.65/0.60，使报价能面对有正有负的误差而不追随DA单日高值。''',
STATS+'''
center[:,0]+=gain*0.10*g[0]
center[:,1]+=gain*(0.30*np.median(d[:,1])+0.10*b[:,1])
center[:,2]+=gain*(0.10*np.median(d[:,2])+0.20*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.55,0.65,0.60])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.65,np.full(n,0.35/n)])
'''))

PROPOSALS.append((16,
'''上一提案未执行。DA三日日均-1.749/-1.582/-13.610，整体-5.647，晚间块-24.850；RT三日-8.167/-6.960/-25.830且四块全负。新Q全日0.20，DA日均中位数0.35加块0.25，RT日均中位数0.45加块0.25，天数加2.5收缩。相较旧DA仅全日0.15增加收缩时间结构；不用末日较大负值全量校正。联合残差0.50/0.65/0.60、中心0.55、历史0.45。''',
STATS+'''
gain=n/(n+2.5)
center[:,0]+=gain*0.20*g[0]
center[:,1]+=gain*(0.35*np.median(d[:,1])+0.25*b[:,1])
center[:,2]+=gain*(0.45*np.median(d[:,2])+0.25*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.65,0.60])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
'''))

PROPOSALS.append((17,
'''上一提案已执行，其RT首块系数0.55、其余0.15。现RT首块逐日+64.309/+39.394/+9.932，第二块-59.864/-18.318/-110.047持续为负；全日仅+2.010。Q均误差+1.180且两日偏正，DA均值-4.182但RMSE48.711。Q校准减为0.40全日，DA0.25日均中位数加0.15分块，RT块中位数0.30加日均中位数0.05，天数加3收缩。联合残差0.65/0.80/0.70、中心0.50、历史0.50，以块稳健统计对称处理正负结构，减少旧方案对首块单向强调。''',
STATS+'''
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.40*g[0]
center[:,1]+=gain*(0.25*np.median(d[:,1])+0.15*b[:,1])
center[:,2]+=gain*(0.05*np.median(d[:,2])+0.30*rb[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.65,0.80,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
'''))

PROPOSALS.append((18,
'''上一提案未执行且旧代码未校准Q。现Q日均+1.344/+1.519/+3.581，日均实际/预测比1.007/1.009/1.022，四块误差均正；DA均值-0.987，RT-7.357且日均方向相反。新Q用日均比例中位数0.65收缩乘性校准，DA均值0.15，RT日均中位数0.20加块0.15，天数加2.5收缩。联合残差0.60/0.65/0.70、中心0.50、历史0.50，优先处理本案重复的交付水平偏差，减少旧0.70 DA和0.50 RT全日修正而不把Q偏差当成货币贡献。''',
STATS+'''
gain=n/(n+2.5)
ratio=np.median(safe_ratio(ha[:,:,0],hf[:,:,0]).mean(axis=1))
center[:,0]*=1.0+gain*0.65*(ratio-1.0)
center[:,1]+=gain*0.15*g[1]
center[:,2]+=gain*(0.20*np.median(d[:,2])+0.15*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.60,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
'''))

PROPOSALS.append((19,
'''上一单点提案未执行，其RT全日系数0.90。新窗Q均值-0.634而首块-3.048，DA均值+1.912；RT日均-12.990/+4.023/-18.730，块+27.443/-46.226/-32.886/+14.738。新Q全日0.20加块0.15，DA全日0.15，RT日均中位数0.25加块0.30，天数加3收缩。由旧较强RT整体下调改为收缩分块和联合样本：尺度0.50/0.65/0.60、中心0.60、历史0.40，保留两端正偏差可能性。''',
STATS+'''
center[:,0]+=gain*(0.20*g[0]+0.15*b[:,0])
center[:,1]+=gain*0.15*g[1]
center[:,2]+=gain*(0.25*np.median(d[:,2])+0.30*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.65,0.60])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''))

PROPOSALS.append((20,
'''上一提案未执行。Q三日+0.970/+0.930/+1.192较一致，RT三日-24.134/-31.580/-2.959且四块-16.426至-23.263接近，适宜收缩全日水平；DA日均-0.813/-13.289/+5.796不稳定。新Q日均中位数0.60，DA日均中位数0.20加块0.10，RT全日均值0.55加块0.10，天数加2.5收缩。替代旧RT不同块0.60/0.35/0.15/0.35的偏重，联合残差0.60/0.70/0.70、中心0.55、历史0.45；末日RT接近零提示不能全量纠偏。''',
STATS+'''
gain=n/(n+2.5)
center[:,0]+=gain*0.60*np.median(d[:,0])
center[:,1]+=gain*(0.20*np.median(d[:,1])+0.10*b[:,1])
center[:,2]+=gain*(0.55*g[2]+0.10*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.60,0.70,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
'''))

PROPOSALS.append((21,
'''上一提案已执行，DA全日校准0.60。新DA均值-0.342，日均+1.433/-1.472/-0.988，Q日均-0.457/+3.337/-0.072，均不支持较强持续平移；RT全日+4.937但第三块+51.160、第四块-23.398。Q改日均中位数0.20，DA全日0.10加块0.15，RT日均中位数0.10加块0.30；天数加3收缩。联合残差0.50/0.65/0.60，中心0.60、历史0.40。保留RT块间形态而缩减整体方向性，并降低Q单日高值的影响。''',
STATS+'''
center[:,0]+=gain*0.20*np.median(d[:,0])
center[:,1]+=gain*(0.10*g[1]+0.15*b[:,1])
center[:,2]+=gain*(0.10*np.median(d[:,2])+0.30*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.65,0.60])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''))

PROPOSALS.append((22,
'''上一提案未执行，其DA仅全日0.15而RT全日0.70。新DA三日+13.006/+8.023/+7.620、四块均正，RT日均+30.512/-2.704/+24.223更分散；Q均值+0.783。新Q全日0.25；以DA日均误差中位数为公共价格水平、RT减DA的日均误差中位数为价差。DA校准水平0.65加DA块0.10，RT校准同一水平0.65、价差0.25及RT减DA块差0.20，天数加2收缩。联合残差0.50/0.65/0.70，中心0.50、历史0.50，使用本案稳定的DA正偏差支撑价格水平而不把RT全部正偏差视为持久。''',
STATS+'''
gain=n/(n+2.0)
level=np.median(d[:,1])
spread=np.median(d[:,2]-d[:,1])
center[:,0]+=gain*0.25*g[0]
center[:,1]+=gain*(0.65*level+0.10*b[:,1])
center[:,2]+=gain*(0.65*level+0.25*spread+0.20*(b[:,2]-b[:,1]))
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
'''))

PROPOSALS.append((23,
'''上一提案未执行。Q三日+0.079/-3.311/+0.242，负均值-0.997集中一日，不采用全日强降Q；DA均值+1.202且首末块-12.902/+12.978，RT全日+7.950但第三块-36.750。新Q日均中位数0.20，DA块0.20，RT日均中位数0.25加块0.25；天数加4收缩，比旧RT日均中位数0.40进一步克制。联合残差0.55/0.70/0.70、中心0.55、历史0.45；保留同日Q价格组合，已实现末日110319.014仅用于认识结果不稳定。''',
STATS+'''
gain=n/(n+4.0)
center[:,0]+=gain*0.20*np.median(d[:,0])
center[:,1]+=gain*0.20*b[:,1]
center[:,2]+=gain*(0.25*np.median(d[:,2])+0.25*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.55,0.70,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
'''))

PROPOSALS.append((24,
'''上一提案已执行，DA与RT采用不等块中位数系数，RT首块0.55而末块0.10。新DA日均+0.059/-12.151/+0.132，负均值受一天影响；RT日均-22.665/+1.981/-14.498，末块-35.369较首块-6.854更负。改Q全日0.20、DA日均中位数0.20加块0.20、RT日均中位数0.35加各块中位数0.25，按天数加3收缩。去除旧块权重侧重，联合残差0.50/0.70/0.65、中心0.55、历史0.45，使新窗结构能进入中心但不据三日细分强行放大。''',
STATS+'''
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.20*g[0]
center[:,1]+=gain*(0.20*np.median(d[:,1])+0.20*b[:,1])
center[:,2]+=gain*(0.35*np.median(d[:,2])+0.25*rb[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.70,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
'''))

PROPOSALS.append((25,
'''上一提案未执行。DA均值+2.246且日均+4.835/-2.764/+4.668，并非稳定强正偏差；RT日均+24.545/+8.702/-14.531，整体+6.238已向下变化。新Q均值0.10，DA日均中位数0.25加块0.15，RT日均中位数0.10加块0.20，天数加4收缩，减弱旧DA全日0.60加块0.30。联合残差0.55/0.75/0.70、中心0.50、历史0.50。当前三日补偿收入合计569966.903只是观测结算，不把该项当作可单独调节的策略参数。''',
STATS+'''
gain=n/(n+4.0)
center[:,0]+=gain*0.10*g[0]
center[:,1]+=gain*(0.25*np.median(d[:,1])+0.15*b[:,1])
center[:,2]+=gain*(0.10*np.median(d[:,2])+0.20*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.55,0.75,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
'''))

PROPOSALS.append((26,
'''上一提案未执行，当前原预测点。DA日均-4.520/-3.499/-3.368相当一致，RT+26.616/-47.016/-32.266有近期转负，四块均负且第三块-35.842。新Q日均中位数0.15，DA日均中位数0.60加块0.10，RT近日日权0.85的全日均值0.40加各块0.20，天数加2.5收缩。联合残差按同一日权去均值，尺度0.50/0.70/0.65、中心0.50、历史0.50。较旧分块不等系数侧重早间，改为稳定DA水平和轻度近期RT水平，不把两日变化外推为趋势。''',
STATS+'''
gain=n/(n+2.5)
w=0.85**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
center[:,0]+=gain*0.15*np.median(d[:,0])
center[:,1]+=gain*(0.60*np.median(d[:,1])+0.10*b[:,1])
center[:,2]+=gain*(0.40*hw[:,2].mean()+0.20*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-hw)*np.array([0.50,0.70,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,0.50*w])
'''))

PROPOSALS.append((27,
'''上一提案未执行，其RT全日0.80偏重水平。新RT均误差-3.759但标准差137.685，第三和第四块-45.965/+42.508相消；DA均值-0.203，Q日均+2.996/-1.131/+0.210不稳定。新Q日均中位数0.15、DA块0.10，RT日均中位数0.10加块0.25，天数加4收缩。联合日残差由0.70小时残差与0.30同日六小时平均残差组合，再乘Q/DA/RT尺度0.65/0.70/0.75，中心0.55、历史0.45，减少孤立小时噪声但保留同日价量共变。''',
STATS+'''
gain=n/(n+4.0)
center[:,0]+=gain*0.15*np.median(d[:,0])
center[:,1]+=gain*0.10*b[:,1]
center[:,2]+=gain*(0.10*np.median(d[:,2])+0.25*b[:,2])
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=0.70*r+0.30*br
outcomes=np.concatenate((center[None],center[None]+r*np.array([0.65,0.70,0.75])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
'''))

PROPOSALS.append((28,
'''上一提案已执行，收缩分母天数加1且Q0.50，RT全日0.45及较强第三四块。新Q均误差0.115、RT0.044，RT日均+0.867/+19.810/-20.545；DA日均+2.468/+6.889/+7.329连续正。改为天数加2.5收缩，Q仅0.10全日，DA日均中位数0.55加块0.15，RT只用块中位数0.25，取消RT整体移动。联合残差0.60/0.70/0.65，中心0.55、历史0.45；保留DA水平改善空间，同时承认RT块+47.177/-40.673/-21.408/+15.081不等于稳定全日偏差。''',
STATS+'''
gain=n/(n+2.5)
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.10*g[0]
center[:,1]+=gain*(0.55*np.median(d[:,1])+0.15*b[:,1])
center[:,2]+=gain*0.25*rb[:,2]
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.60,0.70,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
'''))

PROPOSALS.append((29,
'''上一提案未执行；其RT全日0.15较弱。新RT三日日均+5.460/+22.833/+53.427均正但增长幅度不应外推，首块+88.295而末块-23.413；DA日均+0.890/+10.210/+0.369以一日偏高为主，Q均值0.173。新Q全日0.10，DA日均中位数0.25加块0.20，RT日均中位数0.55加块0.25，天数加2.5收缩。联合残差0.50/0.65/0.70、中心0.50、历史0.50，使用等日权不继续加重末日，适度上修RT且留出晚间下修。''',
STATS+'''
gain=n/(n+2.5)
center[:,0]+=gain*0.10*g[0]
center[:,1]+=gain*(0.25*np.median(d[:,1])+0.20*b[:,1])
center[:,2]+=gain*(0.55*np.median(d[:,2])+0.25*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
'''))

PROPOSALS.append((30,
'''上一提案已执行且Q未校准，RT日均中位数0.60加块0.30。新Q日均+0.561/+0.046/+0.273都略正，DA后两日-4.890/-5.282；RT三日-37.378/-8.168/-32.470、各块全负，第二块-58.590突出。新Q均值0.20，DA日均中位数0.30加块0.15，RT日均中位数0.50加块0.30；收缩用天数加2.5。残差0.50/0.70/0.65，中心0.55、历史0.45；适度降低RT整体系数、保留重复负向结构并增加DA整体校准，不根据末日利润184076.528反推报价。''',
STATS+'''
gain=n/(n+2.5)
center[:,0]+=gain*0.20*g[0]
center[:,1]+=gain*(0.30*np.median(d[:,1])+0.15*b[:,1])
center[:,2]+=gain*(0.50*np.median(d[:,2])+0.30*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.70,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
'''))

PROPOSALS.append((31,
'''上一单点提案未执行，其RT全日系数0.75。新RT均值-11.043，日均+5.312/-16.656/-21.784，块+49.543/-41.892/-3.214/-48.608有明显异号；DA全日-0.632而日均反复。新Q全日0.20，DA全日0.10加块0.15，RT日均中位数0.25加块0.30，天数加3收缩。由旧强RT水平单点改成中心0.60、历史0.40的联合情景，尺度0.45/0.65/0.65，使凌晨正误差仍被表达而非全日机械下修。''',
STATS+'''
center[:,0]+=gain*0.20*g[0]
center[:,1]+=gain*(0.10*g[1]+0.15*b[:,1])
center[:,2]+=gain*(0.25*np.median(d[:,2])+0.30*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.45,0.65,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''))

PROPOSALS.append((32,
'''上一提案未执行。Q日均+2.009/-0.737/+1.668且早间第二块+3.719，DA全日-0.865；RT三日-0.468/-38.458/-3.153，负均值-14.026主要由一日拉低。新Q全日0.30加块0.10，DA全日0.10，RT日均中位数0.35加块0.20，天数加3收缩。相较旧RT全日均值0.10加块0.15，改用稳健水平；中心从旧0.35提高至0.60，历史0.40，联合尺度0.55/0.70/0.70，避免用三天噪声情景占绝大多数。''',
STATS+'''
center[:,0]+=gain*(0.30*g[0]+0.10*b[:,0])
center[:,1]+=gain*0.10*g[1]
center[:,2]+=gain*(0.35*np.median(d[:,2])+0.20*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.55,0.70,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''))

PROPOSALS.append((33,
'''上一提案未执行，其RT全日和块系数均0.25。新RT三天-4.099/-63.189/-43.964，整体-37.084，三个块约-45至-55而第三块+6.237；Q均值0.073，DA三日+4.227/-0.092/+4.686。新Q全日0.05、DA日均中位数0.35加块0.10，RT全日均值0.50加块0.25，天数加2收缩；不全量采用受第二天影响的RT中位数。联合残差0.45/0.65/0.70、中心0.50、历史0.50，用一定情景质量承认RT标准差113.926。''',
STATS+'''
gain=n/(n+2.0)
center[:,0]+=gain*0.05*g[0]
center[:,1]+=gain*(0.35*np.median(d[:,1])+0.10*b[:,1])
center[:,2]+=gain*(0.50*g[2]+0.25*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.45,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
'''))

PROPOSALS.append((34,
'''上一提案已执行，Q用比例系数0.80、RT第二块中位数系数0.70。现Q均误差-0.034且日均异号，DA-1.700较小；RT三日-18.416/-64.236/+20.802，前3块负、末块+15.188。取消Q比例强校正，改Q日均中位数0.10，DA日均中位数0.20加块0.10，RT日均中位数0.30加各块中位数0.25，天数加3收缩。联合残差0.55/0.70/0.75、中心0.60、历史0.40，用较宽RT样本保留末日反向可能，减少旧不等块系数对有限历史的依赖。''',
STATS+'''
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.10*np.median(d[:,0])
center[:,1]+=gain*(0.20*np.median(d[:,1])+0.10*b[:,1])
center[:,2]+=gain*(0.30*np.median(d[:,2])+0.25*rb[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.55,0.70,0.75])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''))

PROPOSALS.append((35,
'''上一提案未执行。RT全日0.309且三日日均+0.761/+13.556/-13.391，无一致方向；第二块+48.250、首块-27.118，旧提案却首块系数0.65。新Q日均中位数0.15，DA全日0.10加块0.15，RT只用六小时块0.25，天数加4收缩。联合残差由0.75小时残差与0.25同日块残差混合，再乘0.50/0.65/0.70，中心0.60、历史0.40，温和使用块结构并减轻单小时噪声，不引入全日RT方向。''',
STATS+'''
gain=n/(n+4.0)
center[:,0]+=gain*0.15*np.median(d[:,0])
center[:,1]+=gain*(0.10*g[1]+0.15*b[:,1])
center[:,2]+=gain*0.25*b[:,2]
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=0.75*r+0.25*br
outcomes=np.concatenate((center[None],center[None]+r*np.array([0.50,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''))

PROPOSALS.append((36,
'''上一提案已执行，近日日权0.85且RT末块系数0.40。新RT日均+1.102/-29.520/-44.423，首块-65.768、第三块-48.963而第二块+30.452；DA全日-3.241，Q0.380。采用更温和近日日权0.90重新算小时、全日、六小时均值；Q全日0.20、DA全日0.25加块0.15、RT全日0.40加各块0.25，天数加3收缩。按同一权重联合去中心，尺度0.55/0.70/0.65，中心0.50、历史0.50，不再特别加重晚间，并不对两次下降作线性外推。''',
STATS+'''
w=0.90**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
gw=hw.mean(axis=0)
bw=np.repeat(hw.reshape(4,6,3).mean(axis=1),6,axis=0)
center[:,0]+=gain*0.20*gw[0]
center[:,1]+=gain*(0.25*gw[1]+0.15*bw[:,1])
center[:,2]+=gain*(0.40*gw[2]+0.25*bw[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-hw)*np.array([0.55,0.70,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,0.50*w])
'''))

PROPOSALS.append((37,
'''上一单点提案未执行。DA/RT全日误差-6.404/-6.431十分接近，首末块也同负；两类价格各日日均仍异号。新设公共水平为DA全日误差、价差为RT减DA全日误差；Q仅日均中位数0.10，DA公共水平0.35加DA块0.20，RT同一公共水平0.35及DA块0.20，再加价差0.15及RT减DA块差0.20，天数加3收缩。由单点改联合残差0.50/0.70/0.60、中心0.55、历史0.45，用共同水平保持本案近零的全日价差误差；原提案DA0.55及仅晚块修正不沿用。''',
STATS+'''
center[:,0]+=gain*0.10*np.median(d[:,0])
center[:,1]+=gain*(0.35*g[1]+0.20*b[:,1])
center[:,2]+=gain*(0.35*g[1]+0.20*b[:,1]+0.15*(g[2]-g[1])+0.20*(b[:,2]-b[:,1]))
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.70,0.60])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
'''))

PROPOSALS.append((38,
'''上一提案未执行，曾用天数加1收缩且Q全日0.55。新Q均值0.197很小，DA三日-5.487/-2.008/-6.901，RT-14.683/-34.863/-24.247均负；RT第二块-92.577、末块+33.936。新Q全日0.10，DA日均中位数0.50加块0.15，RT日均中位数0.50加各日块中位数0.30，天数加2.5收缩；统一块系数避免旧末块0.40的特殊强调。联合尺度0.45/0.65/0.65，中心0.55、历史0.45，适度加强稳定DA负偏差，RT仍为部分校准。''',
STATS+'''
gain=n/(n+2.5)
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.10*g[0]
center[:,1]+=gain*(0.50*np.median(d[:,1])+0.15*b[:,1])
center[:,2]+=gain*(0.50*np.median(d[:,2])+0.30*rb[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.45,0.65,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
'''))

PROPOSALS.append((39,
'''上一提案已执行，Q采用全日加法0.60。新Q日均-1.356/-0.896/-2.357，日均比例0.995/0.995/0.989，四块均负；DA均值+1.815且异号，RT+17.541/-17.580/+17.635亦反复。改Q按日均比例中位数0.70乘性校正，DA全日0.15加块0.10、RT日均中位数0.15加块0.20，天数加2收缩。联合残差0.55/0.65/0.65，中心0.60、历史0.40，侧重重复Q相对偏差并减弱旧RT全日0.35；Q小误差不被等同于小决策价值。''',
STATS+'''
gain=n/(n+2.0)
ratio=np.median(safe_ratio(ha[:,:,0],hf[:,:,0]).mean(axis=1))
center[:,0]*=1.0+gain*0.70*(ratio-1.0)
center[:,1]+=gain*(0.15*g[1]+0.10*b[:,1])
center[:,2]+=gain*(0.15*np.median(d[:,2])+0.20*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.55,0.65,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''))

PROPOSALS.append((40,
'''上一提案未执行，其RT晚间块系数0.65。RT三日日均-13.659/-1.483/-7.198均负但幅度有限，四块+11.158/-14.130/-6.206/-20.609；Q均值0.129，DA-1.122。新Q全日0.10、DA日均中位数0.20加块0.10、RT日均中位数0.40加块0.20，天数加3收缩。比旧RT全日0.15提高小幅重复水平，减小晚间特殊修正；联合残差0.45/0.65/0.70、中心0.60、历史0.40，仍容纳117.345的RT标准差而不因三日同号视为无风险。''',
STATS+'''
center[:,0]+=gain*0.10*g[0]
center[:,1]+=gain*(0.20*np.median(d[:,1])+0.10*b[:,1])
center[:,2]+=gain*(0.40*np.median(d[:,2])+0.20*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.45,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''))

PROPOSALS.append((41,
'''上一提案未执行，当前固定点。Q均值-0.064几乎零；DA均值+1.829但日均+2.394/-3.153/+6.246反复，RT-21.641/-40.301/+28.291末日反向。新Q中心保持当前预测，DA日均中位数0.15加块0.20，RT日均中位数0.20加块0.15，天数加4收缩。削弱旧DA全日0.60及RT整体纠偏置信；联合残差Q/DA/RT尺度0.50/0.65/0.70，中心0.60、历史0.40，比旧RT0.40尺度更充分保留反向日。四个RT块均值皆负也不当作日别全负。''',
STATS+'''
gain=n/(n+4.0)
center[:,1]+=gain*(0.15*np.median(d[:,1])+0.20*b[:,1])
center[:,2]+=gain*(0.20*np.median(d[:,2])+0.15*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''))

PROPOSALS.append((42,
'''上一提案未执行，旧RT日均中位数0.60加块中位数0.30。新RT日均-18.342/-11.043/-0.276逐渐接近零，首块+26.407与第二块-38.611相反；DA日均-8.251/-4.284/+4.506亦反向。新Q均值0.10、DA均值0.20加块0.15，RT近日日权0.90全日均值0.35加块0.20，天数加3收缩。情景按相同日权去中心，尺度0.50/0.70/0.65，中心0.55、历史0.45；降低旧强负向RT校准，近期加权不作趋势外推。''',
STATS+'''
w=0.90**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
center[:,0]+=gain*0.10*g[0]
center[:,1]+=gain*(0.20*g[1]+0.15*b[:,1])
center[:,2]+=gain*(0.35*hw[:,2].mean()+0.20*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-hw)*np.array([0.50,0.70,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,0.45*w])
'''))

PROPOSALS.append((43,
'''上一提案未执行，旧源码没有Q校准。新Q三日-0.987/-0.632/-0.431一致偏负；DA日均+8.609/-2.191/-1.412，全日+1.669由第一天拉高。RT+0.838/-47.362/-14.151，四块均负。新Q日均中位数0.50，DA日均中位数0.20加块0.10，RT日均中位数0.40加块0.25，天数加2.5收缩。联合残差0.50/0.60/0.65、中心0.55、历史0.45，相较旧RT仅块0.20增加稳健水平，同时避免跟随DA正均值。''',
STATS+'''
gain=n/(n+2.5)
center[:,0]+=gain*0.50*np.median(d[:,0])
center[:,1]+=gain*(0.20*np.median(d[:,1])+0.10*b[:,1])
center[:,2]+=gain*(0.40*np.median(d[:,2])+0.25*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.60,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
'''))

PROPOSALS.append((44,
'''上一提案已执行，历史情景合计0.65、Q/DA尺度0.80/0.90。现Q均误差0.276、DA1.793、RT2.677皆小且各日异号，RT四块正负交替-15.086/+15.784/-13.333/+23.342。新Q日均中位数0.10，DA日均中位数0.15加块0.10，RT日均中位数0.10加块0.20；天数加4收缩。把中心权重提高至0.65、历史0.35，联合残差0.50/0.70/0.70，以较弱方向修正和保留RT相对波动处理短样本不确定性，而非照搬上一执行参数。''',
STATS+'''
gain=n/(n+4.0)
center[:,0]+=gain*0.10*np.median(d[:,0])
center[:,1]+=gain*(0.15*np.median(d[:,1])+0.10*b[:,1])
center[:,2]+=gain*(0.10*np.median(d[:,2])+0.20*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.70,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.65,np.full(n,0.35/n)])
'''))

PROPOSALS.append((45,
'''上一单点提案已执行且DA全日0.70。现DA均误差0.604很小，RT日均-66.329/-10.116/-9.385，标准差164.600；第二块逐日-101.637/-48.924/-47.952，第四块-179.593/-5.985/-25.064持续负但强度不稳。新Q全日0.15、DA全日0.10加块0.10，RT日均中位数0.40加各日块中位数0.30，天数加3收缩。由单点改联合样本，残差0.80小时加0.20同日块平滑，再乘0.45/0.60/0.75，中心0.50、历史0.50；保留大幅RT不确定性，稳健中心避免首日极端晚间值主导。''',
STATS+'''
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.15*g[0]
center[:,1]+=gain*(0.10*g[1]+0.10*b[:,1])
center[:,2]+=gain*(0.40*np.median(d[:,2])+0.30*rb[:,2])
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=0.80*r+0.20*br
outcomes=np.concatenate((center[None],center[None]+r*np.array([0.45,0.60,0.75])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
'''))

PROPOSALS.append((46,
'''上一提案已执行，RT中位块只对第二块用0.50、首块0.10。新RT首块三日-81.773/-146.991/-89.662一致负，第二块+108.134/-13.290/-85.209反复；DA三日-2.622/-5.940/-2.222同负，Q均值-0.411。新Q日均中位数0.20、DA日均中位数0.55加块0.10、RT日均中位数0.20加各日块中位数0.40，天数加2.5收缩。使用等日权联合残差0.50/0.70/0.70、中心0.50、历史0.50，替代旧近期0.90及第二块特别加重，借稳健块统计表达重复凌晨负偏差。''',
STATS+'''
gain=n/(n+2.5)
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.20*np.median(d[:,0])
center[:,1]+=gain*(0.55*np.median(d[:,1])+0.10*b[:,1])
center[:,2]+=gain*(0.20*np.median(d[:,2])+0.40*rb[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.70,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
'''))

PROPOSALS.append((47,
'''上一提案未执行，其DA全日0.65偏强。新DA日均-1.057/+3.827/+4.018、整体2.263；RT全日13.172但日均+31.226/+11.157/-2.868下降，首块三日-27.260/-66.409/-128.392，末块+92.443/+125.996/-4.930。新Q日均中位数0.35，DA日均中位数0.25加块0.15，RT日均中位数0.15加各日块中位数0.35，天数加3收缩。联合残差0.50/0.65/0.75、中心0.50、历史0.50，用温和局部校准承认首末块异号，不把全日正均值推广到凌晨。''',
STATS+'''
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.35*np.median(d[:,0])
center[:,1]+=gain*(0.25*np.median(d[:,1])+0.15*b[:,1])
center[:,2]+=gain*(0.15*np.median(d[:,2])+0.35*rb[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.65,0.75])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
'''))

PROPOSALS.append((48,
'''上一提案已执行，DA和RT采用不同块系数，RT首块0.60、第二块0.20。新Q均值-0.792，第三块-2.598；DA均值0.559但三日-2.337/+6.264/-2.250，RT+22.249/-14.316/-30.612，第二块-43.356而后两块正。新Q全日0.30加块0.10、DA日均中位数0.15加块0.15、RT近日日权0.90全日均值0.25加各块0.25，天数加3收缩。按相同日权联合去中心，尺度0.55/0.70/0.65，中心0.55、历史0.45，减少旧首块侧重并轻度反映近期负水平。''',
STATS+'''
w=0.90**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
center[:,0]+=gain*(0.30*g[0]+0.10*b[:,0])
center[:,1]+=gain*(0.15*np.median(d[:,1])+0.15*b[:,1])
center[:,2]+=gain*(0.25*hw[:,2].mean()+0.25*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-hw)*np.array([0.55,0.70,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,0.45*w])
'''))

PROPOSALS.append((49,
'''上一提案已执行，Q和DA联合尺度0.80/0.85、中心0.40。新RT三日-23.610/-24.025/-6.364都负，第二块-51.487；Q+1.828/-1.461/-1.789反向，DA均值-0.421近零。新Q全日均值0.20替代中位数0.30，DA全日0.10加块0.15，RT日均中位数0.40加块0.25，天数加3收缩。联合残差0.55/0.70/0.65，中心0.55、历史0.45，适度增加重复RT负水平的权重，同时减轻Q单一符号判断及DA抽样波动。''',
STATS+'''
center[:,0]+=gain*0.20*g[0]
center[:,1]+=gain*(0.10*g[1]+0.15*b[:,1])
center[:,2]+=gain*(0.40*np.median(d[:,2])+0.25*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.55,0.70,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
'''))

PROPOSALS.append((50,
'''上一提案未执行，当前固定点。Q日均-0.201/-0.051/-0.028很小；DA-0.115/-17.879/+5.260，均值-4.245受第二天主导；RT-13.587/+18.502/+18.284，块-6.598/-29.346/+36.046/+30.830。新Q全日0.10，DA日均中位数0.20加块0.20，RT日均中位数0.25加块0.25，天数加3.5收缩。联合尺度0.50/0.75/0.70、中心0.45、历史0.55，替代旧DA末块0.65等不等权结构。第二天实现利润19903.480仅提示结果离散，保留同日价量组合而不据该利润判定DA或RT因果责任。''',
STATS+'''
gain=n/(n+3.5)
center[:,0]+=gain*0.10*g[0]
center[:,1]+=gain*(0.20*np.median(d[:,1])+0.20*b[:,1])
center[:,2]+=gain*(0.25*np.median(d[:,2])+0.25*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.75,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.45,np.full(n,0.55/n)])
'''))


if __name__ == '__main__':
    assert [sid for sid, _, _ in PROPOSALS] == list(range(1, 51))
    for sid, evidence, body in PROPOSALS:
        record(BRANCH, WEEK, sid, evidence + LIMIT, body=body,
               source_kind='previous_strategy.py')
    print('Kov: submitted 50 proposals; interface history lengths 0 through 7 checked.')
