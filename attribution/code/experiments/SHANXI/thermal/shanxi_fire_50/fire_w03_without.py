"""Kov: explicit week-03 proposals for the without-attribution branch.

Each record is authored from this case's permitted three design days and
inherited source. Shared setup only computes numerical residual primitives;
there is no candidate selector, optimizer, economic test or external access.
"""
from record_proposals import record

BRANCH = 'without_attribution'
WEEK = 3

SETUP = '''
e=ha-hf
n=len(e)
h=e.mean(axis=0)
g=h.mean(axis=0)
b=np.repeat(h.reshape(4,6,3).mean(axis=1),6,axis=0)
d=e.mean(axis=1)
center=current.copy()
'''

record(BRANCH,WEEK,1,
    '本案截至2024-07-23三天Q/DA/RT实际减预测均值为-0.191/-0.086/22.724；RT逐日15.707、19.379、33.086均为正，DA日间换号。已执行此前获接受的提案；实际三日利润50728.784、175028.639、263882.247仅作背景，不能从总利润断言校准效用。本次取消微小Q均值校准，DA改为0.10全局+0.10六小时块，RT改为0.65全局+0.20块，历史增益n/(n+2)。中心权重0.45，其余均分给同日联合中心化残差，Q/DA/RT幅度0.40/0.60/0.70，强调RT持续低估但保留波动。只有三天，正偏差未必持续，未验证下一期盈利或方法排名。',
    body=SETUP+'''
gain=n/(n+2.0)
center[:,1]+=gain*(0.10*g[1]+0.10*b[:,1])
center[:,2]+=gain*(0.65*g[2]+0.20*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.40,0.60,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.45,np.full(n,0.55/n)])
''')

record(BRANCH,WEEK,2,
    '本案三天Q均差1.018且每日0.637至1.252，DA均差-5.433且三日均负；RT均差-5.484但逐日-62.241、13.911、31.879，RMSE145.813，方向不稳。此前提案未接受，实际执行为固定点；本次由固定点新增Q的0.50全局与DA的0.60全局+0.15六小时块校准，RT只取0.10块，统一n/(n+4)收缩。联合残差先按20/100/300限幅并重新按小时中心化，再乘0.45/0.65/0.70，中心权重0.60。三日利润169015.734、136953.957、182612.688不能识别单个变量收益；三天不足支持RT趋势外推或可靠尾部分布。',
    body=SETUP+'''
gain=n/(n+4.0)
center[:,0]+=gain*0.50*g[0]
center[:,1]+=gain*(0.60*g[1]+0.15*b[:,1])
center[:,2]+=gain*0.10*b[:,2]
r=np.clip(e-h,-np.array([20.0,100.0,300.0]),np.array([20.0,100.0,300.0]))
r-=r.mean(axis=0)
outcomes=np.concatenate((center[None],center[None]+r*np.array([0.45,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
''')

record(BRANCH,WEEK,3,
    '本案Q均差0.360、DA-3.122，RT-8.394；RT日均-22.074、23.491、-26.600，凌晨六小时块-44.246而下午晚间为正。此前未接受、执行固定点。本次Q不作方向修正，DA用0.30全局+0.15块，RT用0.15逐日均差中位数+0.15块，均以n/(n+4)收缩；中心权重0.60并保留0.40/0.65/0.70倍同日联合中心化残差。实际利润169015.734、136953.957、263882.247为当前执行结果，不能作为本提案收益证据。三天不能判定凌晨模式持续，故不逐小时全量修正。',
    body=SETUP+'''
gain=n/(n+4.0)
center[:,1]+=gain*(0.30*g[1]+0.15*b[:,1])
center[:,2]+=gain*(0.15*np.median(d[:,2])+0.15*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.40,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
''')

record(BRANCH,WEEK,4,
    '本案DA逐日均差-9.344、-9.540、-9.138相当一致，晚间块-25.464；Q总均差0.052，RT日均46.418、1.957、-22.092反转。此前提案未接受，继承固定点。本次DA采用n/(n+2)乘0.65全局+0.20块；RT仅n/(n+4)乘0.10日均中位数+0.15块，Q中心不动。中心权重0.55，联合残差幅度0.40/0.65/0.65。三日利润41876.486、136953.957、263882.247及RT结算合计-2818660.929提示结算波动但不是DA校准因果证据；三天不足确定晚间或RT趋势。',
    body=SETUP+'''
center[:,1]+=n/(n+2.0)*(0.65*g[1]+0.20*b[:,1])
center[:,2]+=n/(n+4.0)*(0.10*np.median(d[:,2])+0.15*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.40,0.65,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
''')

record(BRANCH,WEEK,5,
    '本案Q均差-0.447很小；DA逐日5.069、-10.692、-8.829，RT均差-1.514但RMSE127.023高于MAE82.084，六小时块正负交替。此前提案未接受、实际固定点。本次n/(n+4)收缩Q的0.10全局、DA的0.40日均中位数+0.10块、RT的0.15块，不按接近零的RT均差作强平移。残差按20/100/300限幅重中心化、缩放0.45/0.70/0.65，中心权重0.60。已实现三日利润169015.734、175028.639、263882.247并不能证明任一方向的因果收益。三天尾部和块结构估计都有限。',
    body=SETUP+'''
gain=n/(n+4.0)
center[:,0]+=gain*0.10*g[0]
center[:,1]+=gain*(0.40*np.median(d[:,1])+0.10*b[:,1])
center[:,2]+=gain*0.15*b[:,2]
r=np.clip(e-h,-np.array([20.0,100.0,300.0]),np.array([20.0,100.0,300.0]))
r-=r.mean(axis=0)
outcomes=np.concatenate((center[None],center[None]+r*np.array([0.45,0.70,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
''')

record(BRANCH,WEEK,6,
    '本案执行此前获接受的稳健块校准；当前Q均差-0.311、DA-0.984，RT日均15.576、22.952、-17.844，RT六小时块-21.580、41.450、18.889、-11.180。本次把DA全局系数0.45降至0.15，RT改为0.10全局+0.25跨日块中位数，Q用0.10全局，历史增益改为n/(n+4)，中心权重由0.45增至0.55，联合残差缩放0.45/0.65/0.70。三日利润169015.734、136953.957、204955.039是已执行策略的观测，接受标记不证明当前窗口最优。仅三天，减小方向性修正以防把RT反转解释为持久偏差。',
    body=SETUP+'''
gain=n/(n+4.0)
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.10*g[0]
center[:,1]+=gain*(0.15*g[1]+0.20*b[:,1])
center[:,2]+=gain*(0.10*g[2]+0.25*rb[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.45,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
''')

record(BRANCH,WEEK,7,
    '本案Q均差0.129且逐日换号，DA日均-5.460、3.460、11.102，RT23.163、-1.434、-10.049；两类价格近三日趋势相反，但不足外推。此前未接受并执行固定点。本次保留Q中心，DA校准0.25全局+0.15块、RT0.10全局+0.20块，统一n/(n+4)；中心权重0.60、联合残差幅度0.50/0.70/0.60，保留日内不确定性而仅弱修正均值。实际利润50728.784、175028.639、263882.247不能分解为预测维度效用。三天不能识别趋势或稳定时段模式，不保证下一期收益。',
    body=SETUP+'''
gain=n/(n+4.0)
center[:,1]+=gain*(0.25*g[1]+0.15*b[:,1])
center[:,2]+=gain*(0.10*g[2]+0.20*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.70,0.60])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
''')

record(BRANCH,WEEK,8,
    '本案此前提案获接受并执行；当前Q均差0.010，DA-4.722且日均-7.338、3.552、-10.379，RT6.257、-40.000、26.387呈反转。旧源码RT采用0.55日均中位数+0.25块，本次改为0.15中位数+0.15块并将增益n/(n+2)改n/(n+4)，DA改为0.30全局+0.20块，取消Q中心校准。中心权重0.60、联合残差缩放0.45/0.65/0.65。已实现三日利润50728.784、175028.639、263882.247不足认定旧RT系数优劣，修改依据是当前误差不稳定。三天内的正中位数不代表持续低估。',
    body=SETUP+'''
gain=n/(n+4.0)
center[:,1]+=gain*(0.30*g[1]+0.20*b[:,1])
center[:,2]+=gain*(0.15*np.median(d[:,2])+0.15*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.45,0.65,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
''')

record(BRANCH,WEEK,9,
    '本案继承已接受源码；Q日均1.290、0.687、2.069均正，DA均差-1.347，RT均差-21.997、RMSE165.005，下午块-87.492而晚间67.384。本次Q全局系数从0.15增至0.40，DA保持弱0.10块，RT改为0.20日均中位数+0.25跨日块中位数，增益n/(n+3)。联合残差按20/100/350限幅重中心化后缩放0.45/0.75/0.70，中心权重0.65以限制少数大偏差影响。实际利润168120.193、175028.639、138139.166不能作为方向修正收益估计。三天只支持小幅Q及稳健RT校准，尾部和块符号可能变化。',
    body=SETUP+'''
gain=n/(n+3.0)
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.40*g[0]
center[:,1]+=gain*0.10*b[:,1]
center[:,2]+=gain*(0.20*np.median(d[:,2])+0.25*rb[:,2])
r=np.clip(e-h,-np.array([20.0,100.0,350.0]),np.array([20.0,100.0,350.0]))
r-=r.mean(axis=0)
outcomes=np.concatenate((center[None],center[None]+r*np.array([0.45,0.75,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.65,np.full(n,0.35/n)])
''')

record(BRANCH,WEEK,10,
    '本案此前提案未接受、执行固定点；Q均差1.041但末日-0.105，DA日均16.381、3.643、-7.843，RT29.350、23.415、-66.516；旧未执行提案的0.70 RT日均中位数会强依赖两日正值。本次从执行点新增Q0.15全局、DA0.20全局+0.10块、RT0.15全局+0.20块，统一n/(n+4)收缩；中心权重0.60，残差幅度0.45/0.60/0.70。实际三日利润169015.734、136953.957、215765.265只说明已有收益，不能评价新方案。三天不足外推逐日下降，也不能把RT中位数当可靠偏置。',
    body=SETUP+'''
gain=n/(n+4.0)
center[:,0]+=gain*0.15*g[0]
center[:,1]+=gain*(0.20*g[1]+0.10*b[:,1])
center[:,2]+=gain*(0.15*g[2]+0.20*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.45,0.60,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
''')

record(BRANCH,WEEK,11,
    '本案此前获接受并执行；DA均差-6.543且逐日-6.082、-18.744、5.196，RT4.360、-39.774、86.981，最后一天明显拉高RT总均差17.189。本次Q仅0.10全局，DA改为0.30日均中位数+0.15块，RT改为0.15日均中位数+0.20跨日块中位数，均以n/(n+4)收缩。中心权重0.60，联合残差按20/100/350限幅重中心化，再缩放0.45/0.70/0.70。三日利润169015.734、136953.957、263882.247未识别价格校准因果收益；仅三天，不把末日RT尖升外推成稳定趋势。',
    body=SETUP+'''
gain=n/(n+4.0)
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.10*g[0]
center[:,1]+=gain*(0.30*np.median(d[:,1])+0.15*b[:,1])
center[:,2]+=gain*(0.15*np.median(d[:,2])+0.20*rb[:,2])
r=np.clip(e-h,-np.array([20.0,100.0,350.0]),np.array([20.0,100.0,350.0]))
r-=r.mean(axis=0)
outcomes=np.concatenate((center[None],center[None]+r*np.array([0.45,0.70,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
''')

record(BRANCH,WEEK,12,
    '本案RT三日日均-23.427、-7.542、-21.868均负，晚间块-54.949；DA三日1.094、3.148、3.218均小幅正，Q均差0.134。此前提案未接受，执行固定点；本次不沿用未执行的时间衰减分布，采用等权三日估计，Q中心不动，DA0.35全局，RT0.55全局+0.25六小时块，以n/(n+2.5)收缩。中心权重0.50，残差缩放0.40/0.65/0.70，保留同日联合关系。实际利润169015.734、175028.639、263882.247不等于本校准潜在增益。三天同向只是局部证据，晚间块和总体负偏差未必持续。',
    body=SETUP+'''
gain=n/(n+2.5)
center[:,1]+=gain*0.35*g[1]
center[:,2]+=gain*(0.55*g[2]+0.25*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.40,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
''')

record(BRANCH,WEEK,13,
    '本案Q/DA均差-0.016/-0.735接近零；RT均差18.294但日均-10.022、50.099、14.804、RMSE152.153，凌晨块65.421。此前未接受、固定点执行。本次不修Q，DA仅0.15全局，RT使用0.30日均中位数+0.15跨日块中位数，n/(n+4)收缩，避免完全跟随单日和凌晨均值。联合残差按20/100/350限幅重中心化、缩放0.40/0.65/0.70，中心权重0.60。三日利润15531.690、136953.957、263882.247和负RT结算不能直接解释为某变量造成。三天不足评估尾部频率或证明凌晨偏差持久。',
    body=SETUP+'''
gain=n/(n+4.0)
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,1]+=gain*0.15*g[1]
center[:,2]+=gain*(0.30*np.median(d[:,2])+0.15*rb[:,2])
r=np.clip(e-h,-np.array([20.0,100.0,350.0]),np.array([20.0,100.0,350.0]))
r-=r.mean(axis=0)
outcomes=np.concatenate((center[None],center[None]+r*np.array([0.40,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
''')

record(BRANCH,WEEK,14,
    '本案执行此前带0.08风险权重、0.75分位参数的已接受提案。Q/DA均差-0.087/0.676很小；RT日均10.280、-17.548、-22.656且下午块-47.819。本次取消Q中心平移，DA用0.10块，RT用0.35全局+0.25跨日块中位数，以n/(n+3)收缩，弱化旧0.45日均中位数+0.35块校准。中心权重0.55、残差幅度0.40/0.60/0.70；将目标设为公共默认期望利润，三天无法稳定识别利润下尾分布，不据此估计风险惩罚。实际利润169015.734、175028.639、263882.247不证明风险项无用；本次修改不保证盈利或与其他分支排名。',
    body=SETUP+'''
gain=n/(n+3.0)
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,1]+=gain*0.10*b[:,1]
center[:,2]+=gain*(0.35*g[2]+0.25*rb[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.40,0.60,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
''')

record(BRANCH,WEEK,15,
    '本案此前获接受并执行；RT日均31.966、11.114、31.617一致为正，均差24.899，Q三日-2.949、-0.391、-0.742均负但首日较大，DA均差2.263且末日转负。本次Q用0.35日均中位数，DA0.15全局+0.10块，RT改为0.50全局+0.20块，增益n/(n+2.5)，加强有同向证据的RT中心但稳健处理Q。中心权重0.50，联合残差幅度0.50/0.65/0.70。三日利润50728.784、175028.639、263882.247仅为执行背景；三天同向不能保证持续，也不根据获接受标记保证新参数效果。',
    body=SETUP+'''
gain=n/(n+2.5)
center[:,0]+=gain*0.35*np.median(d[:,0])
center[:,1]+=gain*(0.15*g[1]+0.10*b[:,1])
center[:,2]+=gain*(0.50*g[2]+0.20*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
''')

record(BRANCH,WEEK,16,
    '本案DA均差-10.125、RMSE45.933，逐日1.914、-12.552、-19.737，全部六小时块均负；RT均差4.010而下午块74.176，Q均差1.092。此前提案未接受、固定点执行。本次Q0.25全局，DA0.45日均中位数+0.20块，RT仅0.05全局+0.15跨日块中位数，以n/(n+3)收缩。中心权重0.55，联合残差缩放0.45/0.80/0.70，给DA误差波动较充分表示。三日利润169015.734、136953.957、263882.247不提供变量因果贡献；三天不支持外推DA下行趋势或RT下午尖峰。',
    body=SETUP+'''
gain=n/(n+3.0)
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.25*g[0]
center[:,1]+=gain*(0.45*np.median(d[:,1])+0.20*b[:,1])
center[:,2]+=gain*(0.05*g[2]+0.15*rb[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.45,0.80,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
''')

record(BRANCH,WEEK,17,
    '本案已接受源码RT中心只有0.05日均中位数+0.30稳健块；当前RT日均-31.309、-13.282、-43.044全负、均差-29.212，下午块-71.582，Q日均-3.247、1.596、0.001不稳。改用RT0.50全局+0.20跨日块中位数，Q由0.40全局降0.10全局，DA0.20全局+0.15块，增益n/(n+2.5)。中心权重0.50，联合残差幅度0.50/0.70/0.70。已实现利润154552.487、174392.078、263882.247不能证明RT校准收益；三天仅给局部负偏差依据，保留晚间可能正误差的情景。',
    body=SETUP+'''
gain=n/(n+2.5)
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.10*g[0]
center[:,1]+=gain*(0.20*g[1]+0.15*b[:,1])
center[:,2]+=gain*(0.50*g[2]+0.20*rb[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.70,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
''')

record(BRANCH,WEEK,18,
    '本案执行此前获接受的Q比值中位数校准；当前Q日比值1.015、0.998、0.998，DA均差1.311，RT日均-10.256、-43.739、64.701而总均差仅3.569。将Q比值修正系数0.65降为0.20，增益由n/(n+2.5)改n/(n+4)，DA0.15全局+0.15块，RT0.10全局+0.10块，减少日均中位数方向偏移。中心权重0.65，联合残差幅度0.45/0.65/0.70。三日利润169015.734、173707.774、263882.247不识别校准因果收益；三天小比值偏离与RT反转不足支持强外推。',
    body=SETUP+'''
gain=n/(n+4.0)
ratio=np.median(safe_ratio(ha[:,:,0],hf[:,:,0]).mean(axis=1))
center[:,0]*=1.0+gain*0.20*(ratio-1.0)
center[:,1]+=gain*(0.15*g[1]+0.15*b[:,1])
center[:,2]+=gain*(0.10*g[2]+0.10*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.45,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.65,np.full(n,0.35/n)])
''')

record(BRANCH,WEEK,19,
    '本案执行已接受源码；Q均差-0.002，DA-4.941，RT-30.463但RMSE198.789，日均1.086、-63.994、-28.482，下午/晚间块-46.331/-65.177。本次取消Q中心修正，DA改0.30全局+0.10块，RT0.30日均中位数+0.20跨日块中位数，增益n/(n+4)。联合残差按20/100/400限幅重中心化、缩放0.40/0.65/0.60，中心权重0.65，防止单个巨大误差主导稀疏分布。三日利润169015.734、175028.639、263882.247不说明尾部或方向修正价值；三天无法稳定估计尾部发生率，本次不是收益保证。',
    body=SETUP+'''
gain=n/(n+4.0)
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,1]+=gain*(0.30*g[1]+0.10*b[:,1])
center[:,2]+=gain*(0.30*np.median(d[:,2])+0.20*rb[:,2])
r=np.clip(e-h,-np.array([20.0,100.0,400.0]),np.array([20.0,100.0,400.0]))
r-=r.mean(axis=0)
outcomes=np.concatenate((center[None],center[None]+r*np.array([0.40,0.65,0.60])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.65,np.full(n,0.35/n)])
''')

record(BRANCH,WEEK,20,
    '本案此前获接受并执行；Q均差-0.038，DA日均8.643、-5.721、6.554，RT17.486、35.152、-18.776，末日转负。旧源码RT0.55全局+0.10块，本次改为0.20日均中位数+0.20跨日块中位数，Q中心不动，DA0.20全局+0.15块，增益n/(n+4)。中心权重0.50、残差幅度0.40/0.65/0.75，保留价格跨日联合变动。已实现利润-7932.944、136953.957、263882.247含一日亏损，但不能断言由RT中心或某项误差导致；三天不够可靠估计亏损概率，保持期望利润目标并限制强偏置。',
    body=SETUP+'''
gain=n/(n+4.0)
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,1]+=gain*(0.20*g[1]+0.15*b[:,1])
center[:,2]+=gain*(0.20*np.median(d[:,2])+0.20*rb[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.40,0.65,0.75])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
''')

record(BRANCH,WEEK,21,
    '本案Q均差-0.001，DA-2.371、RT-2.608均小但RT的RMSE147.568，上午六小时块-60.605；DA日均-12.232、-4.593、9.713亦反转。此前未接受、固定点执行。本次Q中心不动，DA0.20全局+0.10块，RT仅0.15跨日块中位数，以n/(n+4)收缩。联合中心化残差混合75%小时形状与25%六小时均值，缩放0.40/0.65/0.70，中心权重0.60。已实现利润50728.784、175028.639、255755.291不是新策略收益依据。三天块结构可能偶然，只弱保留上午偏差并压低小时噪声。',
    body=SETUP+'''
gain=n/(n+4.0)
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,1]+=gain*(0.20*g[1]+0.10*b[:,1])
center[:,2]+=gain*0.15*rb[:,2]
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=0.75*r+0.25*br
outcomes=np.concatenate((center[None],center[None]+r*np.array([0.40,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
''')

record(BRANCH,WEEK,22,
    '本案RT日均20.138、31.266、18.710全正，DA日均-6.253、1.334、-1.407，对应RT减DA误差三日也全正；Q均差-0.048。此前耦合价格提案未接受，实际固定点。本次保留Q中心，用0.20 DA全局+0.10 DA块定义共同价格校准，再叠加0.50逐日RT减DA误差中位数+0.20块价差误差给RT，统一n/(n+2.5)。相比未执行旧提案减弱DA共水平、增强价差校准；中心权重0.50，联合残差0.40/0.60/0.70。利润50728.784、136953.957、263882.247及负RT结算不说明误差因果；三天价差一致不保证延续。',
    body=SETUP+'''
gain=n/(n+2.5)
level=0.20*g[1]+0.10*b[:,1]
spread=0.50*np.median(d[:,2]-d[:,1])+0.20*(b[:,2]-b[:,1])
center[:,1]+=gain*level
center[:,2]+=gain*(level+spread)
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.40,0.60,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
''')

record(BRANCH,WEEK,23,
    '本案执行已接受源码，Q/DA均差0.146/-2.016；RT日均3.618、53.345、-45.351且均差仅3.871，缺乏稳定方向。本次取消Q方向校准，DA用0.25日均中位数+0.10块，RT由0.25中位数+0.25块降为0.10全局+0.10块，增益改n/(n+5)。中心权重由0.55增至0.65，残差缩放0.40/0.60/0.70以保留日间RT差异。三日利润169015.734、136953.957、263882.247只能描述已执行结果，不能证明弱化或强化校准的收益；三天不外推末日反转。',
    body=SETUP+'''
gain=n/(n+5.0)
center[:,1]+=gain*(0.25*np.median(d[:,1])+0.10*b[:,1])
center[:,2]+=gain*(0.10*g[2]+0.10*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.40,0.60,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.65,np.full(n,0.35/n)])
''')

record(BRANCH,WEEK,24,
    '本案三天Q/DA/RT均差0.487/1.362/3.634较小，RT日均-0.479、16.088、-4.708；上午块-32.708而凌晨24.033。此前未接受、执行固定点。本次Q0.10全局、DA0.10全局+0.10块、RT0.15跨日块中位数，以n/(n+5)收缩，避免将总体小均差放大。联合残差混合80%小时与20%六小时均值后缩放0.40/0.65/0.65，中心权重0.65。实际利润163067.994、125161.876、263882.247不构成新策略效果证据；仅三天时段偏差不稳定，使用轻校准和收缩情景。',
    body=SETUP+'''
gain=n/(n+5.0)
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.10*g[0]
center[:,1]+=gain*(0.10*g[1]+0.10*b[:,1])
center[:,2]+=gain*0.15*rb[:,2]
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=0.80*r+0.20*br
outcomes=np.concatenate((center[None],center[None]+r*np.array([0.40,0.65,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.65,np.full(n,0.35/n)])
''')

record(BRANCH,WEEK,25,
    '本案继承已接受提案；Q均差0.112且末日转负，DA日均-0.104、7.198、0.803，RT-9.208、25.076、-38.026，下午块-25.209。本次取消Q中心修正，DA改为0.20全局+0.15块，RT由0.10日均中位数提高至0.25中位数并保留0.20块，仍用n/(n+4)。中心权重增至0.55，残差缩放0.45/0.65/0.70，以两日负RT证据作小幅负修正并保留正误差情景。三日利润169015.734、136086.892、263882.247不能推断修改增益；三天日间反转使方向证据有限。',
    body=SETUP+'''
gain=n/(n+4.0)
center[:,1]+=gain*(0.20*g[1]+0.15*b[:,1])
center[:,2]+=gain*(0.25*np.median(d[:,2])+0.20*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.45,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
''')

record(BRANCH,WEEK,26,
    '本案执行已接受的0.85日衰减方案；当前DA日均5.464、-8.823、-2.410，RT1.508、-35.518、-7.672，非单调，Q均差-0.493。将日衰减底数改0.95以降低三天内时序放大，Q0.10日均中位数，DA从0.60中位数改0.25中位数+0.15块，RT用0.25衰减加权全局+0.20跨日块中位数；增益n/(n+3.5)。残差与日权重使用同一加权小时均值中心化，缩放0.45/0.65/0.70，中心权重0.55。利润169015.734、175028.639、263882.247不能证明衰减有益；三天不足识别稳定时间趋势。',
    body=SETUP+'''
gain=n/(n+3.5)
w=0.95**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.10*np.median(d[:,0])
center[:,1]+=gain*(0.25*np.median(d[:,1])+0.15*b[:,1])
center[:,2]+=gain*(0.25*hw[:,2].mean()+0.20*rb[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-hw)*np.array([0.45,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,0.45*w])
''')

record(BRANCH,WEEK,27,
    '本案已接受源码采用70%小时+30%块残差。Q逐日0.602、-1.266、-2.870，DA均差-1.555且三日均负，RT-7.651、52.241、-7.946使均值12.215受中间一天支配。本次Q用0.35日均中位数+0.10块，DA0.25全局，RT0.10日均中位数+0.15跨日块中位数，以n/(n+4)收缩。残差改80%小时+20%块，缩放0.50/0.65/0.70，中心权重0.60。三日利润169015.734、136953.957、263882.247不识别中间RT偏差价值；三天不足外推Q下降或强正RT校准。',
    body=SETUP+'''
gain=n/(n+4.0)
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*(0.35*np.median(d[:,0])+0.10*b[:,0])
center[:,1]+=gain*0.25*g[1]
center[:,2]+=gain*(0.10*np.median(d[:,2])+0.15*rb[:,2])
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=0.80*r+0.20*br
outcomes=np.concatenate((center[None],center[None]+r*np.array([0.50,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
''')

record(BRANCH,WEEK,28,
    '本案RT日均79.129、12.364、12.691全正但首日更大，均差34.728，四个六小时块全正；DA-13.385、-6.202、3.224反转，Q均差-0.944。此前未接受、固定点执行。本次Q0.25日均中位数、DA0.30日均中位数+0.10块，RT0.20全局+0.40日均中位数+0.15跨日块中位数，以n/(n+3)收缩，对RT方向利用一致证据、幅度兼顾首日偏大。中心权重0.55，联合残差0.45/0.65/0.70。实际利润50728.784、136953.957、263882.247不证明该校准有效；三天不足判断持续性。',
    body=SETUP+'''
gain=n/(n+3.0)
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.25*np.median(d[:,0])
center[:,1]+=gain*(0.30*np.median(d[:,1])+0.10*b[:,1])
center[:,2]+=gain*(0.20*g[2]+0.40*np.median(d[:,2])+0.15*rb[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.45,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
''')

record(BRANCH,WEEK,29,
    '本案DA日均-12.716、-1.098、-4.566均负且全部块均负；RT均差38.127主要来自首日109.068，后两日7.867、-2.555，RMSE180.220，Q均差-0.219。此前未接受、固定点执行。本次DA采用n/(n+3)乘0.50日均中位数+0.20块，RT仅n/(n+5)乘0.25日均中位数+0.15跨日块中位数，Q不修正。残差按20/100/400限幅重中心化、缩放0.40/0.65/0.70，中心权重0.65。已实现利润50728.784、136953.957、263882.247不能评价新方案；三天不能把RT首日大正偏差当稳定均值。',
    body=SETUP+'''
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,1]+=n/(n+3.0)*(0.50*np.median(d[:,1])+0.20*b[:,1])
center[:,2]+=n/(n+5.0)*(0.25*np.median(d[:,2])+0.15*rb[:,2])
r=np.clip(e-h,-np.array([20.0,100.0,400.0]),np.array([20.0,100.0,400.0]))
r-=r.mean(axis=0)
outcomes=np.concatenate((center[None],center[None]+r*np.array([0.40,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.65,np.full(n,0.35/n)])
''')

record(BRANCH,WEEK,30,
    '本案Q日均3.012、1.384、2.170且比值1.018、1.008、1.013均正向；DA5.954、15.731、0.697与RT22.840、37.524、3.353也均正，但两类价格末日幅度较小。此前未接受、固定点执行。本次Q用0.55倍日均比值中位数偏离1作乘法修正，DA0.40全局+0.15块，RT0.35日均中位数+0.20跨日块中位数，统一n/(n+2.5)收缩。中心权重0.50、联合残差幅度0.55/0.75/0.70。已实现利润169015.734、136953.957、143173.945不说明修正收益；三天只支持部分校准，不保证正偏差未来保持。',
    body=SETUP+'''
gain=n/(n+2.5)
ratio=np.median(safe_ratio(ha[:,:,0],hf[:,:,0]).mean(axis=1))
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]*=1.0+gain*0.55*(ratio-1.0)
center[:,1]+=gain*(0.40*g[1]+0.15*b[:,1])
center[:,2]+=gain*(0.35*np.median(d[:,2])+0.20*rb[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.55,0.75,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
''')

record(BRANCH,WEEK,31,
    '本案Q均差0.167，DA日均11.720、-2.294、-0.456，RT-11.091、33.940、-14.208，价格均差2.990/2.880主要因日间抵消。此前未接受、实际固定点。本次Q不平移，DA用0.10日均中位数+0.10块，RT0.10全局+0.15跨日块中位数，以n/(n+5)收缩。联合残差按20/100/325限幅重中心化、缩放0.40/0.65/0.70，中心权重0.65，避免对仅三天的RT日均中位数赋予强方向。实际利润169015.734、136953.957、263882.247不能推导潜在增益；三天不识别稳定块结构或尾部频率。',
    body=SETUP+'''
gain=n/(n+5.0)
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,1]+=gain*(0.10*np.median(d[:,1])+0.10*b[:,1])
center[:,2]+=gain*(0.10*g[2]+0.15*rb[:,2])
r=np.clip(e-h,-np.array([20.0,100.0,325.0]),np.array([20.0,100.0,325.0]))
r-=r.mean(axis=0)
outcomes=np.concatenate((center[None],center[None]+r*np.array([0.40,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.65,np.full(n,0.35/n)])
''')

record(BRANCH,WEEK,32,
    '本案执行已接受提案；RT日均-27.967、15.825、14.618而均差0.825，旧RT0.35日均中位数+0.20块会偏向两日正值。Q均差0.290、DA1.585也小。本次Q改0.15全局+0.05块，DA0.15全局，RT降为0.10日均中位数+0.10块，增益n/(n+4)。中心权重增至0.65，残差缩放0.45/0.65/0.65。三日利润169015.734、136953.957、263882.247不能证明旧中位数校准过度或不足，修改仅依据当前符号抵消和小总体均差；三天样本不够确定未来偏差方向。',
    body=SETUP+'''
gain=n/(n+4.0)
center[:,0]+=gain*(0.15*g[0]+0.05*b[:,0])
center[:,1]+=gain*0.15*g[1]
center[:,2]+=gain*(0.10*np.median(d[:,2])+0.10*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.45,0.65,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.65,np.full(n,0.35/n)])
''')

record(BRANCH,WEEK,33,
    '本案Q日均-0.088、-1.430、-1.749及全部六小时块均负，均差-1.089；DA均差-2.147，RT-7.951、-49.749、45.464剧烈反转。此前未接受、执行固定点。本次Q用n/(n+2.5)乘0.50全局，DA用n/(n+4)乘0.20全局+0.10块，RT同增益乘0.10日均中位数+0.15块；有同向证据的Q修正强于RT。中心权重0.60，联合残差幅度0.45/0.65/0.70。实际利润169015.734、175028.639、263882.247不能识别Q修正收益；三天不足确认Q偏差持久或RT反转趋势。',
    body=SETUP+'''
center[:,0]+=n/(n+2.5)*0.50*g[0]
center[:,1]+=n/(n+4.0)*(0.20*g[1]+0.10*b[:,1])
center[:,2]+=n/(n+4.0)*(0.10*np.median(d[:,2])+0.15*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.45,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
''')

record(BRANCH,WEEK,34,
    '本案执行已接受源码；DA日均5.234、-11.549、11.540换号，RT日均-8.061、7.037、-8.270且均差-3.098，但凌晨块-55.873、晚间30.883。Q均差-0.216。取消Q中心校准，DA改0.15全局+0.15块以减少中位数方向偏移，RT改0.10日均中位数+0.20跨日块中位数，增益n/(n+4)。中心权重0.60，联合残差幅度0.45/0.65/0.70。三日利润169015.734、136953.957、138001.769不足定位校准得失；仅三天，保留块结构但弱化参数，不认定凌晨负偏差会重复。',
    body=SETUP+'''
gain=n/(n+4.0)
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,1]+=gain*(0.15*g[1]+0.15*b[:,1])
center[:,2]+=gain*(0.10*np.median(d[:,2])+0.20*rb[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.45,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
''')

record(BRANCH,WEEK,35,
    '本案此前获接受并执行；Q日均-0.754、-0.483、-0.663很一致，DA1.345、5.945、1.863全正，RT9.901、42.966、31.029及四个六小时块均正。旧RT仅0.25块、n/(n+4)，本次改为0.55全局+0.20块，Q0.35全局，DA0.35全局+0.10块，增益n/(n+2.5)。保留75%小时+25%块残差结构，缩放0.45/0.65/0.70，中心权重0.50。三日利润169015.734、136953.957、263882.247不证明加强校准必然增益；三天同向证据有限，仍只部分修正。',
    body=SETUP+'''
gain=n/(n+2.5)
center[:,0]+=gain*0.35*g[0]
center[:,1]+=gain*(0.35*g[1]+0.10*b[:,1])
center[:,2]+=gain*(0.55*g[2]+0.20*b[:,2])
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=0.75*r+0.25*br
outcomes=np.concatenate((center[None],center[None]+r*np.array([0.45,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
''')

record(BRANCH,WEEK,36,
    '本案DA日均4.505、2.185、2.216均正而RT37.731、-21.511、-23.379反转，Q0.487、-1.010、-3.201下降。此前衰减提案未接受、执行固定点，本次不据三日下降作趋势外推；DA用n/(n+2.5)乘0.55全局，Q用n/(n+4)乘0.30日均中位数，RT同增益乘0.25日均中位数+0.15跨日块中位数。中心权重0.55，等权联合残差幅度0.45/0.65/0.70。三日利润-7818.945、175028.639、215765.265含亏损但不能定位到某种误差；三天不足估计尾部或判断时间趋势。',
    body=SETUP+'''
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=n/(n+4.0)*0.30*np.median(d[:,0])
center[:,1]+=n/(n+2.5)*0.55*g[1]
center[:,2]+=n/(n+4.0)*(0.25*np.median(d[:,2])+0.15*rb[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.45,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
''')

record(BRANCH,WEEK,37,
    '本案RT日均-22.813、-12.129、-22.684一致负，前两个六小时块-50.315/-26.943，后两个-4.928/5.352；Q均差-0.026、DA-2.190。此前耦合价格提案未接受、执行固定点。本次Q中心不动，DA0.25全局+0.10六小时块，RT0.35全局+0.40十二小时块，以n/(n+2.5)收缩；对前后半天聚合以减少六小时噪声，避免把DA小偏差绑定为RT主校准。中心权重0.50，联合残差0.40/0.70/0.70。三日利润169015.734、175028.639、263882.247不是改进收益；只有三天，半天结构可能不稳定。',
    body=SETUP+'''
gain=n/(n+2.5)
b12=np.repeat(h.reshape(2,12,3).mean(axis=1),12,axis=0)
center[:,1]+=gain*(0.25*g[1]+0.10*b[:,1])
center[:,2]+=gain*(0.35*g[2]+0.40*b12[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.40,0.70,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
''')

record(BRANCH,WEEK,38,
    '本案DA日均2.552、7.055、2.067及全部六小时块均正，RT日均-7.715、7.578、22.922呈变化，Q均差0.794且末日-0.288。此前未接受、固定点执行。本次DA用n/(n+2.5)乘0.50全局+0.15块，Q用n/(n+4)乘0.20全局，RT同较强收缩乘0.20日均中位数+0.15跨日块中位数，避免沿三日RT上行趋势外推。中心权重0.60、残差幅度0.45/0.65/0.65。实际利润169015.734、175028.639、263882.247不能识别DA或RT修改收益；三天的同向和趋势证据都有限。',
    body=SETUP+'''
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=n/(n+4.0)*0.20*g[0]
center[:,1]+=n/(n+2.5)*(0.50*g[1]+0.15*b[:,1])
center[:,2]+=n/(n+4.0)*(0.20*np.median(d[:,2])+0.15*rb[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.45,0.65,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
''')

record(BRANCH,WEEK,39,
    '本案已接受源码用0.70 Q比值修正；当前Q的RMSE10.308显著高于MAE5.205，比值标准差0.075，DA的RMSE46.815亦较大，RT日均-26.736、28.811、0.306几乎抵消。本次Q改为0.20日均误差中位数的加法修正，DA0.20日均中位数+0.15跨日块中位数，RT0.10日均中位数+0.20跨日块中位数，增益n/(n+5)。联合残差按25/120/300限幅重中心化、缩放0.40/0.65/0.70，中心权重0.65。三日利润169015.734、136953.957、255477.921不证明比值方案无效；三天大误差使尾部和比例校准不确定，故减小幅度。',
    body=SETUP+'''
gain=n/(n+5.0)
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.20*np.median(d[:,0])
center[:,1]+=gain*(0.20*np.median(d[:,1])+0.15*rb[:,1])
center[:,2]+=gain*(0.10*np.median(d[:,2])+0.20*rb[:,2])
r=np.clip(e-h,-np.array([25.0,120.0,300.0]),np.array([25.0,120.0,300.0]))
r-=r.mean(axis=0)
outcomes=np.concatenate((center[None],center[None]+r*np.array([0.40,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.65,np.full(n,0.35/n)])
''')

record(BRANCH,WEEK,40,
    '本案DA日均2.406、0.330、13.781与全部六小时块均正，但末日偏大；Q均差-0.147，RT日均-20.800、-12.230、22.508反转。此前未接受、固定点执行。本次保留Q中心，DA用n/(n+3)乘0.30日均中位数+0.25全局+0.10块，RT用n/(n+4)乘0.15全局+0.10跨日块中位数，降低两日负RT中位数的方向主导。中心权重0.55、联合残差幅度0.50/0.75/0.65，给DA波动保留情景。实际利润169015.734、175028.639、259499.793不能确定校准增益；三天仍不足保证持续偏差。',
    body=SETUP+'''
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,1]+=n/(n+3.0)*(0.30*np.median(d[:,1])+0.25*g[1]+0.10*b[:,1])
center[:,2]+=n/(n+4.0)*(0.15*g[2]+0.10*rb[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.75,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
''')

record(BRANCH,WEEK,41,
    '本案Q日均2.762、1.602、0.169全正但幅度下降，总均差1.511；DA/RT总均差-0.320/-0.187，RT日均1.539、-19.415、17.316抵消。此前未接受、固定点执行。本次Q用0.35全局+0.10块，DA仅0.10块，RT0.15跨日块中位数，统一n/(n+3.5)收缩，不外推Q下降。中心权重0.60，联合残差幅度0.50/0.60/0.65，在保留出力误差形状的同时不对近零价格均差强平移。三日利润169015.734、175028.639、263882.247不是修正收益证据；三天不足确定时段模式或持续性。',
    body=SETUP+'''
gain=n/(n+3.5)
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*(0.35*g[0]+0.10*b[:,0])
center[:,1]+=gain*0.10*b[:,1]
center[:,2]+=gain*0.15*rb[:,2]
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.60,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
''')

record(BRANCH,WEEK,42,
    '本案DA日均-0.345、-4.046、-16.788全负但末日幅度大，下午块-18.942；RT日均-43.889、-9.378、20.074反转，Q均差-0.224。此前衰减提案未接受，实际固定点。本次Q中心不动，DA用n/(n+3)乘0.35全局+0.20日均中位数+0.15块，RT用n/(n+4)乘0.15全局+0.15跨日块中位数，采用等权历史避免三日趋势放大。中心权重0.60、联合残差0.40/0.75/0.65。利润169015.734、175028.639、263882.247不提供修正的因果效果；三天不足外推DA下降或RT上升。',
    body=SETUP+'''
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,1]+=n/(n+3.0)*(0.35*g[1]+0.20*np.median(d[:,1])+0.15*b[:,1])
center[:,2]+=n/(n+4.0)*(0.15*g[2]+0.15*rb[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.40,0.75,0.65])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
''')

record(BRANCH,WEEK,43,
    '本案已接受并执行；DA日均11.383、0.445、8.211与四块均正、均差6.680，RT9.065、-0.881、38.485受末日影响，Q均差0.272很小。Q由0.50日均中位数降0.15全局，DA改0.45全局+0.15块以利用同向证据，RT用0.25日均中位数+0.20跨日块中位数，增益n/(n+3)。中心权重0.55、联合残差幅度0.45/0.70/0.70。实际利润169015.734、175028.639、263882.247不能证明此前参数优劣；三天DA同向不足保证保持，RT末日也不用于趋势外推。',
    body=SETUP+'''
gain=n/(n+3.0)
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.15*g[0]
center[:,1]+=gain*(0.45*g[1]+0.15*b[:,1])
center[:,2]+=gain*(0.25*np.median(d[:,2])+0.20*rb[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.45,0.70,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
''')

record(BRANCH,WEEK,44,
    '本案Q日均0.644、0.237、1.258及全部块均正；RT日均28.532、34.871、5.100和四块亦全正，均差22.834；DA均差-0.281且日间换号。此前未接受、固定点执行。本次Q0.35全局、DA仅0.10块、RT0.50全局+0.15跨日块中位数，以n/(n+2.5)收缩，RT用全局避免高日均中位数忽略末日小幅偏差。中心权重0.50、联合残差幅度0.45/0.65/0.70。利润169015.734、136953.957、263882.247不是本方案增益；三天局部同向证据不能保证延续。',
    body=SETUP+'''
gain=n/(n+2.5)
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.35*g[0]
center[:,1]+=gain*0.10*b[:,1]
center[:,2]+=gain*(0.50*g[2]+0.15*rb[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.45,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
''')

record(BRANCH,WEEK,45,
    '本案DA日均-10.917、0.544、1.245，负总均差主要来自首日；RT-20.116、12.221、-30.494，总均差-12.796，前两块-17.660/-30.080而晚间4.818。此前未接受、固定点执行。本次Q中心不动，DA0.15全局+0.15六小时块，RT0.35全局+0.20十二小时块，增益n/(n+3.5)，相比未执行的强中位数块方案采用较宽时间聚合。残差85%小时+15%六小时均值后缩放0.40/0.60/0.70，中心权重0.55。实际利润162300.231、175028.639、194040.353不识别新方案收益；三天不保证早半天负偏差持续。',
    body=SETUP+'''
gain=n/(n+3.5)
b12=np.repeat(h.reshape(2,12,3).mean(axis=1),12,axis=0)
center[:,1]+=gain*(0.15*g[1]+0.15*b[:,1])
center[:,2]+=gain*(0.35*g[2]+0.20*b12[:,2])
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=0.85*r+0.15*br
outcomes=np.concatenate((center[None],center[None]+r*np.array([0.40,0.60,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
''')

record(BRANCH,WEEK,46,
    '本案DA日均-0.725、-2.131、-6.908均负，下午块-11.226；RT11.895、-4.509、-30.873方向变化且晚间块21.819，Q均差-0.173。此前未接受、固定点执行。本次取消微小Q中心校准，DA以n/(n+3)乘0.40全局+0.15块，RT以n/(n+4)乘0.15日均中位数+0.20跨日块中位数，降低旧未执行方案0.40 RT稳健块的幅度。中心权重0.55、联合残差0.40/0.70/0.70。实际利润93963.275、175028.639、263882.247不能识别RT偏差因果收益；三天不足确认日间下降趋势。',
    body=SETUP+'''
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,1]+=n/(n+3.0)*(0.40*g[1]+0.15*b[:,1])
center[:,2]+=n/(n+4.0)*(0.15*np.median(d[:,2])+0.20*rb[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.40,0.70,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
''')

record(BRANCH,WEEK,47,
    '本案Q日均0.946、0.717、4.668与四块均正，末日偏大；DA日均-1.219、-1.913、-1.597较稳定，RT8.841、16.567、6.743均正。此前未接受、固定点执行。本次Q用0.30日均中位数+0.20全局兼顾末日幅度，DA0.45全局，RT0.45全局+0.15块，统一n/(n+3)收缩。中心权重0.50，联合残差幅度0.50/0.65/0.70；避免只用Q均值或RT强块修正。实际利润167680.872、136953.957、263882.247不识别校准效果；三天同向仍不能证明后续稳定。',
    body=SETUP+'''
gain=n/(n+3.0)
center[:,0]+=gain*(0.30*np.median(d[:,0])+0.20*g[0])
center[:,1]+=gain*0.45*g[1]
center[:,2]+=gain*(0.45*g[2]+0.15*b[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.50,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,np.full(n,0.50/n)])
''')

record(BRANCH,WEEK,48,
    '本案执行已接受0.90日衰减策略；Q/DA/RT均差0.019/-0.975/1.715近零，RT日均-12.832、-20.591、38.567，DA-0.573、-11.888、9.535末日反转。改为等权历史及等权中心化残差，取消Q中心修正，DA0.15全局+0.10块、RT0.10全局+0.15跨日块中位数，增益n/(n+5)。中心权重提高至0.65，残差幅度0.40/0.65/0.70，减少少数日排序对方向的影响。三日利润169015.734、136953.957、263882.247不能判定衰减优劣；只有三天，不把末日反转外推为持久变化。',
    body=SETUP+'''
gain=n/(n+5.0)
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,1]+=gain*(0.15*g[1]+0.10*b[:,1])
center[:,2]+=gain*(0.10*g[2]+0.15*rb[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.40,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.65,np.full(n,0.35/n)])
''')

record(BRANCH,WEEK,49,
    '本案Q均差1.006且四个六小时块均正，日均-0.156、1.324、1.850；DA-4.032、-2.302、11.440反转，RT32.682、-17.141、19.255不稳定但总均差11.599，晚间块34.516。此前未接受、固定点执行。本次Q0.35全局，DA仅0.10全局+0.10块，RT0.25全局+0.20跨日块中位数，增益n/(n+3.5)。中心权重0.55、联合残差幅度0.45/0.65/0.70，不沿用未执行方案较强的RT中位数修正。利润50728.784、175028.639、255200.550不证明新方案收益；三天不足确定时段偏差持续性。',
    body=SETUP+'''
gain=n/(n+3.5)
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,0]+=gain*0.35*g[0]
center[:,1]+=gain*(0.10*g[1]+0.10*b[:,1])
center[:,2]+=gain*(0.25*g[2]+0.20*rb[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.45,0.65,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
''')

record(BRANCH,WEEK,50,
    '本案执行已接受提案；DA日均-2.009、-2.645、-3.313稳定为负，RT-61.624、-4.921、21.243使负总均差-15.100主要受首日影响，Q均差-0.117。本次Q中心不动，DA用n/(n+3)乘0.50全局+0.15块，RT用n/(n+5)乘0.15日均中位数+0.20跨日块中位数，减少旧0.25中位数+0.25均值块的RT方向性修正。中心权重由0.45提高0.60，联合残差幅度0.40/0.75/0.70。实际利润169015.734、174503.476、263882.247不识别修正增益；三天不能确定RT负均差持久或外推其日间回升。',
    body=SETUP+'''
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center[:,1]+=n/(n+3.0)*(0.50*g[1]+0.15*b[:,1])
center[:,2]+=n/(n+5.0)*(0.15*np.median(d[:,2])+0.20*rb[:,2])
outcomes=np.concatenate((center[None],center[None]+(e-h)*np.array([0.40,0.75,0.70])),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
''')
