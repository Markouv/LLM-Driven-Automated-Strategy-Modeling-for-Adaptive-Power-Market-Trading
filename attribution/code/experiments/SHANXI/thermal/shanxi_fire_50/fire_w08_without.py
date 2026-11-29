'Kov: 50 explicitly authored week-08 proposals, without attribution.\n\nOnly record() performs repeated-history interface checks. No optimizer,\neconomic trial, candidate selector, network, or future code/data/market_data access is used.\n'
from record_proposals import record

BRANCH = 'without_attribution'
WEEK = 8

# Shared numerical primitives; every case's policy and constants are explicit.
PRELUDE = '''
e=ha-hf
n=len(e)
h=e.mean(axis=0)
g=h.mean(axis=0)
d=e.mean(axis=1)
m=np.median(d,axis=0)
b=np.repeat(h.reshape(4,6,3).mean(axis=1),6,axis=0)
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center=current.copy()
'''

LIMIT = (' 仅使用本案2024-08-25至2024-08-27三天观测及继承源码；误差为实际减预测。'
         '三天不足以识别持久偏差、尾部分布或利润因果关系，参数为本案判断，不保证未来利润或方法排名。'
         '零历史保持原预测，1至7天历史同一算法递进，投影及报价、物理和结算规则由公共接口保持。')

def submit(sid, evidence, body):
    record(BRANCH, WEEK, sid, evidence + LIMIT, body=PRELUDE + body)

submit(1, '上一提案未接受，继承执行为固定点。Q均差-0.045且MAE3.871，不移中心；DA日均差-5.913/45.546/43.824、MAE128.251，上午六小时偏差94.243，提示较弱的整体低估和很大的不确定性；RT日均正负交替。新增DA日中位数与均值的收缩及轻微分块项，RT仅弱均值校准。中心权重0.65，其余0.35保留同日联合残差，经小时/六小时0.70/0.30混合，Q/DA/RT幅度0.25/0.70/0.65；不把历史总利润解读为归因。', '''
center[:,1]+=n/(n+6.0)*(0.45*m[1]+0.15*g[1]+0.12*(b[:,1]-g[1]))
center[:,2]+=n/(n+8.0)*0.25*g[2]
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.70*r+0.30*br)*np.array([0.25,0.70,0.65])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.65,np.full(n,0.35/n)])
''')

submit(2, '上一提案未接受，执行固定点。DA日均误差17.182/6.165/-2.209呈衰减，不全额加回7.046的均差；RT日均15.300/-8.846/-53.098而MAE83.771，采用0.70日衰减的温和近期中心，避免复制末日。Q最近两天偏低，日中位数轻校准。DA采用长收缩，RT融合近期均差、日中位数和六小时形状。中心0.70，联合残差0.30，按相同近期权重去中心，以免情景重复加入均差。', '''
w=0.70**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
center[:,0]+=n/(n+6.0)*0.25*m[0]
center[:,1]+=n/(n+8.0)*(0.25*g[1]+0.08*(b[:,1]-g[1]))
center[:,2]+=n/(n+5.0)*(0.45*hw[:,2].mean()+0.20*m[2]+0.12*(b[:,2]-g[2]))
r=(e-hw)*np.array([0.30,0.50,0.75])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.70,0.30*w])
''')

submit(3, '上一提案未接受，执行固定点。DA均差1.220相对MAE22.055很小；RT日均0.815/-33.412/3.632，负均值主要来自中间日，凌晨分块偏差-25.896。Q均差0.757也不稳定。本次保持Q与DA中心，RT以均值和日中位数各0.20、分块0.12并经n/(n+7)收缩，只作小量早段修正。中心0.82，剩余0.18保留联合小时残差，幅度0.20/0.45/0.55，避免把单日负差当持久趋势。', '''
center[:,2]+=n/(n+7.0)*(0.20*g[2]+0.20*m[2]+0.12*(b[:,2]-g[2]))
r=(e-h)*np.array([0.20,0.45,0.55])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.82,np.full(n,0.18/n)])
''')

submit(4, '上一提案未接受，执行固定点；可见利润前两天为-104292.160和-172050.131，但不能由此确定损失来源。Q三日日均误差均正且MAE1.496；RT三日日均-68.873/-41.546/-60.865且所有六小时块均负，支持明显而收缩的向下校准；DA日均-33.359/-64.143/74.377，方向不稳定。Q用日中位数，RT以0.65中位数+0.20均值及0.15稳健分块项，DA只弱修正。中心0.55；残差逐维截幅6/320/320后重新去均值，再混合小时/分块0.65/0.35并缩放0.25/0.75/0.80，保留宽联合价格分布。', '''
center[:,0]+=n/(n+2.5)*0.65*m[0]
center[:,1]+=n/(n+9.0)*(0.12*g[1]+0.10*(b[:,1]-g[1]))
center[:,2]+=n/(n+3.0)*(0.65*m[2]+0.20*g[2]+0.15*(rb[:,2]-rb[:,2].mean()))
r=np.clip(e-h,-np.array([6.0,320.0,320.0]),np.array([6.0,320.0,320.0]))
r-=r.mean(axis=0)
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.65*r+0.35*br)*np.array([0.25,0.75,0.80])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.55,np.full(n,0.45/n)])
''')

submit(5, '上一提案已执行，原RT中心为n/(n+3)乘0.55均值+0.25日中位数及分块，分布中心权重0.68。当前RT日均-0.883/9.418/-36.856，均差-9.440而MAE94.779，不支持沿用较强全日纠偏；DA最近两日11.855/13.513但首日-3.397。将RT中心改为更长n/(n+6)收缩、0.20均值+0.25中位数及0.16分块，DA稍增至0.30中位数并轻加分块；Q保持。中心权重提高0.74，联合残差RT幅度0.70，兼顾方向不稳与较大波动。', '''
center[:,1]+=n/(n+6.0)*(0.30*m[1]+0.08*(b[:,1]-g[1]))
center[:,2]+=n/(n+6.0)*(0.20*g[2]+0.25*m[2]+0.16*(b[:,2]-g[2]))
r=(e-h)*np.array([0.25,0.50,0.70])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.74,np.full(n,0.26/n)])
''')

submit(6, '上一提案未接受，执行固定点。RT日均3.510/-27.816/-25.325且四块均差均负，MAE96.322和RMSE131.925表明负方向仍伴高噪声；DA均差2.832，Q均差0.705。新增RT日中位数0.45+均值0.20、分块0.12的n/(n+4)校准；Q用很弱0.20中位数，DA中心不动。中心0.66，残差0.34，以0.80小时+0.20分块保留Q/DA/RT联合形态，幅度0.30/0.50/0.80。', '''
center[:,0]+=n/(n+7.0)*0.20*m[0]
center[:,2]+=n/(n+4.0)*(0.45*m[2]+0.20*g[2]+0.12*(b[:,2]-g[2]))
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.80*r+0.20*br)*np.array([0.30,0.50,0.80])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.66,np.full(n,0.34/n)])
''')

submit(7, '上一提案未接受，执行固定点。Q三日日均均非正，幅度仅-0.977/-0.024/-1.103；DA均差0.700不作整体调整。RT日均-16.876/26.515/19.398，最近两日低估但样本不足；采用0.85日衰减及较长n/(n+6)收缩的近期均值和中位数，小量保留分块形状。中心0.72，其余0.28按同一近期权重联合采样，避免从均差推断收益归因。', '''
w=0.85**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
center[:,0]+=n/(n+5.0)*0.35*m[0]
center[:,2]+=n/(n+6.0)*(0.40*hw[:,2].mean()+0.20*m[2]+0.10*(b[:,2]-g[2]))
r=(e-hw)*np.array([0.30,0.50,0.70])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.72,0.28*w])
''')

submit(8, '上一提案未接受，执行固定点。Q日均-3.189/0.448/1.748与RT51.547/33.469/-60.904均有明显反转，不能将最近一日或日中位数视为持久中心；DA均差-1.507较小。本次不移动Q、DA中心，RT只以n/(n+9)乘0.10均差及0.12分块偏离。中心0.65，0.35联合历史残差经0.70小时+0.30分块和0.25/0.50/0.80缩放，保留双向不确定性而不复制最后一天。', '''
center[:,2]+=n/(n+9.0)*(0.10*g[2]+0.12*(b[:,2]-g[2]))
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.70*r+0.30*br)*np.array([0.25,0.50,0.80])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.65,np.full(n,0.35/n)])
''')

submit(9, '上一提案未接受，执行固定点。RT日均-23.295/-64.247/9.917，四块均差均负且晚块-62.819，整体均差-25.875和MAE101.415支持温和负校准但非全额。Q与DA总体均差仅-0.502/-1.136，保持中心。RT融合0.40中位数+0.20均值与0.20稳健块偏离，n/(n+5)收缩；不延用旧提案镜像情景，以0.32权重直接保留同日联合残差，RT幅度0.80，中心0.68。', '''
center[:,2]+=n/(n+5.0)*(0.40*m[2]+0.20*g[2]+0.20*(rb[:,2]-rb[:,2].mean()))
r=(e-h)*np.array([0.25,0.50,0.80])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.68,np.full(n,0.32/n)])
''')

submit(10, '上一提案未接受，执行固定点；旧提案仅作DA/RT单点均差校准。当前Q三日日均均负，RT三日日均1.284/16.470/36.973均正且晚块61.522，DA三日日均亦正但均差仅4.006。新增Q日中位数的弱负校准，RT中位数0.50+均值0.25及分块0.18经n/(n+4)收缩，DA仅0.30中位数长收缩。中心0.72并新增0.28联合情景，减少单点对价格不确定性的忽略。', '''
center[:,0]+=n/(n+4.0)*0.40*m[0]
center[:,1]+=n/(n+7.0)*0.30*m[1]
center[:,2]+=n/(n+4.0)*(0.50*m[2]+0.25*g[2]+0.18*(b[:,2]-g[2]))
r=(e-h)*np.array([0.30,0.50,0.70])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.72,np.full(n,0.28/n)])
''')

submit(11, '上一提案已执行，其Q用日比例中位数校准、DA弱负校准。Q日比例1.022/1.021/1.023、均差4.090且标准差1.339支持比例项，故将强度由0.80和n/(n+2)调整为0.85和n/(n+1.5)。DA标准差239.412、日均-39.147/-44.885/13.521，保持弱负中心并加入小量稳健分块，不把两日负利润直接解释成DA损失。RT均差-1.115保持近零。DA残差截幅扩至420、幅度0.80，中心权重降为0.60，覆盖更宽联合误差。', '''
qr=np.median(safe_ratio(ha[:,:,0],hf[:,:,0]).mean(axis=1))
center[:,0]*=1.0+n/(n+1.5)*0.85*(qr-1.0)
center[:,1]+=n/(n+7.0)*(0.25*m[1]+0.10*g[1]+0.12*(rb[:,1]-rb[:,1].mean()))
center[:,2]+=n/(n+8.0)*0.10*(b[:,2]-g[2])
r=np.clip(e-h,-np.array([8.0,420.0,280.0]),np.array([8.0,420.0,280.0]))
r-=r.mean(axis=0)
r*=np.array([0.25,0.80,0.65])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.60,np.full(n,0.40/n)])
''')

submit(12, '上一提案已执行，DA强校准、RT中心未调。当前DA均差和MAE同为30.768，标准差仅3.977，三日日均29.835至31.300，支持将DA校准改为n/(n+0.75)乘0.85中位数+0.15均值。Q日均0.921至1.029，保留原温和正校准。RT三日日均37.041/32.594/7.540均正但MAE80.241，新增较弱RT正中心和0.16六小时形状，避免将下午-31.319的块也同幅上调。中心0.76，联合残差0.24，RT幅度0.65。', '''
center[:,0]+=n/(n+2.0)*0.60*m[0]
center[:,1]+=n/(n+0.75)*(0.85*m[1]+0.15*g[1])
center[:,2]+=n/(n+5.0)*(0.35*m[2]+0.15*g[2]+0.16*(b[:,2]-g[2]))
r=(e-h)*np.array([0.20,0.35,0.65])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.76,np.full(n,0.24/n)])
''')

submit(13, '上一提案已执行，原RT用0.60日中位数和0.15均值加六小时形状。当前RT日均36.484/5.612/9.479均正，上午块47.030而下午-8.323；改为0.50中位数+0.30均值、n/(n+4)收缩，分块权重0.18。Q三日日均2.131/0.112/0.746均正，新增0.25中位数的弱校准；DA均差2.228不加中心。联合情景由0.75小时+0.25块改为0.65/0.35，中心权重0.70，在稀疏样本中减少小时细节依赖。', '''
center[:,0]+=n/(n+5.0)*0.25*m[0]
center[:,2]+=n/(n+4.0)*(0.50*m[2]+0.30*g[2]+0.18*(b[:,2]-g[2]))
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.65*r+0.35*br)*np.array([0.30,0.50,0.75])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.70,np.full(n,0.30/n)])
''')

submit(14, '上一提案已执行，DA仅分块、RT弱均值且有镜像情景。DA三日日均-6.768/-4.517/-4.001均负，新增n/(n+4)乘0.50中位数+0.15均值的整体校准。RT日均-4.173/16.421/28.491上行且后两块偏正，改为n/(n+5)的0.40中位数+0.20均值和0.15块形状，Q日均正负不稳保持。中心0.72、历史联合残差0.28，取消镜像复制以保留所见同日结构，仍不以三天趋势外推增长。', '''
center[:,1]+=n/(n+4.0)*(0.50*m[1]+0.15*g[1]+0.08*(b[:,1]-g[1]))
center[:,2]+=n/(n+5.0)*(0.40*m[2]+0.20*g[2]+0.15*(b[:,2]-g[2]))
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.75*r+0.25*br)*np.array([0.25,0.55,0.70])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.72,np.full(n,0.28/n)])
''')

submit(15, '上一提案已执行，RT原中心仅0.20中位数经n/(n+7)收缩。当前RT日均-21.739/-81.966/-82.083均负，所有六小时块也负，支持增加负中心至n/(n+5)乘0.50中位数+0.20均值及0.12稳健块；RT标准差235.056和RMSE241.494要求保留宽分布，不全额消除偏差。Q均差0.204不调，DA从0.30中位数减为0.20并延长收缩。RT截幅由360增至420后去均值，情景权重0.40、中心0.60，保持同日联合扰动。', '''
center[:,1]+=n/(n+7.0)*0.20*m[1]
center[:,2]+=n/(n+5.0)*(0.50*m[2]+0.20*g[2]+0.12*(rb[:,2]-rb[:,2].mean()))
r=np.clip(e-h,-np.array([20.0,120.0,420.0]),np.array([20.0,120.0,420.0]))
r-=r.mean(axis=0)
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.80*r+0.20*br)*np.array([0.30,0.55,0.85])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.60,np.full(n,0.40/n)])
''')

submit(16, '上一提案已执行，Q使用0.75比例校准并经n/(n+2)收缩。当前Q日均误差17.846/16.930/16.822、日比例1.105/1.099/1.099且四块均为16至19，支持增强并融合加法与比例修正：0.55日中位差+0.35当前预测乘比例偏差，n/(n+1.5)收缩。DA均差0.685不调。RT两日约-20、一日4.688且块正负交替，新增小量0.30中位数+0.10均值和0.12块校准。联合残差0.28，Q幅度0.55，保持负载不确定性。', '''
qr=np.median(safe_ratio(ha[:,:,0],hf[:,:,0]).mean(axis=1))
center[:,0]+=n/(n+1.5)*(0.55*m[0]+0.35*current[:,0]*(qr-1.0))
center[:,2]+=n/(n+6.0)*(0.30*m[2]+0.10*g[2]+0.12*(b[:,2]-g[2]))
r=(e-h)*np.array([0.55,0.50,0.70])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.72,np.full(n,0.28/n)])
''')

submit(17, '上一提案已执行，原残差Q/DA截幅25/180。当前Q均差-0.491但标准差33.321，DA均差-9.933但标准差191.031，主证据是分散而非稳定中心；日比例略高不能单独证明Q需上调。Q保持中心，DA仅0.10均值和0.12稳健分块长收缩；RT均差1.974且日正负相间，将原较强日中位数中心改为弱块形状。Q/DA/RT残差截幅改50/350/140，幅度0.65/0.80/0.55，中心降至0.55，扩大Q和DA联合不确定性表示。', '''
center[:,1]+=n/(n+9.0)*(0.10*g[1]+0.12*(rb[:,1]-rb[:,1].mean()))
center[:,2]+=n/(n+8.0)*0.10*(b[:,2]-g[2])
r=np.clip(e-h,-np.array([50.0,350.0,140.0]),np.array([50.0,350.0,140.0]))
r-=r.mean(axis=0)
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.75*r+0.25*br)*np.array([0.65,0.80,0.55])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.55,np.full(n,0.45/n)])
''')

submit(18, '上一提案未接受，执行固定点。Q日均-1.906/-0.312/-0.092趋近零，故只作0.20中位数弱校准。RT日均-19.373/-33.681/0.555和晚块-51.572支持温和负中心与晚段分块修正，使用n/(n+7)乘0.25中位数+0.15均值+0.20块偏离；DA均差1.829保持。中心0.70，其余0.30由0.65小时+0.35分块联合残差形成，幅度0.30/0.50/0.75，替代旧提案对称复制。', '''
center[:,0]+=n/(n+7.0)*0.20*m[0]
center[:,2]+=n/(n+7.0)*(0.25*m[2]+0.15*g[2]+0.20*(b[:,2]-g[2]))
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.65*r+0.35*br)*np.array([0.30,0.50,0.75])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.70,np.full(n,0.30/n)])
''')

submit(19, '上一提案未接受，执行固定点。Q日均2.574/4.241/3.023且四块均正，相较MAE4.897有重复方向，新增n/(n+3)乘0.65日中位数。DA均差-1.677不调。RT日均13.142/-38.100/-0.336，负均差主要由中间日形成，故不用旧提案近期均值；只保留0.10均值和0.15块形状经n/(n+7)收缩。中心0.75，联合残差0.25，Q/DA/RT幅度0.35/0.50/0.70。', '''
center[:,0]+=n/(n+3.0)*0.65*m[0]
center[:,2]+=n/(n+7.0)*(0.10*g[2]+0.15*(b[:,2]-g[2]))
r=(e-h)*np.array([0.35,0.50,0.70])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.75,np.full(n,0.25/n)])
''')

submit(20, '上一提案已执行，RT用0.85日衰减及0.40中位数+0.20近期均值。当前RT日均-33.408/39.213/27.044，下午块66.040而晚块-23.548，整体正方向不应掩盖块差异。将日衰减放慢为0.90，中位数降0.25、收缩改n/(n+6)、块偏离增0.25。DA四块均负但整体仅-3.693，新增n/(n+7)乘0.30均值；Q中心保持。中心0.70，联合残差0.30，小时/块0.70/0.30，RT幅度0.80。', '''
w=0.90**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
center[:,1]+=n/(n+7.0)*0.30*g[1]
center[:,2]+=n/(n+6.0)*(0.25*m[2]+0.20*hw[:,2].mean()+0.25*(b[:,2]-g[2]))
r=e-hw
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.70*r+0.30*br)*np.array([0.25,0.50,0.80])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.70,0.30*w])
''')

submit(21, '上一提案已执行，Q弱中位数校准、RT仅0.25近期均值。Q三日日均3.054/6.445/2.703且四块正，改为n/(n+3)乘0.60中位数+0.10均值；DA均差-1.105且日符号混合，去掉原DA中位数项。RT日均-12.044/-31.391/-29.764且下午和晚块-33.032/-60.772，增至0.50中位数+0.15近期均值+0.20块偏离，经n/(n+4.5)收缩。日衰减放慢0.85，中心0.70，保留加权去中心后的联合残差0.30。', '''
w=0.85**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
center[:,0]+=n/(n+3.0)*(0.60*m[0]+0.10*g[0])
center[:,2]+=n/(n+4.5)*(0.50*m[2]+0.15*hw[:,2].mean()+0.20*(b[:,2]-g[2]))
r=np.clip(e-hw,-np.array([25.0,140.0,320.0]),np.array([25.0,140.0,320.0]))
r-=np.sum(r*w[:,None,None],axis=0)
r*=np.array([0.40,0.50,0.75])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.70,0.30*w])
''')

submit(22, '上一提案未接受，执行固定点。Q/DA均差-0.094/-0.249几乎为零，RT日均-15.172/24.306/2.947亦不支持稳定全日平移；RT六小时块由前半日-18.614/-10.218到后半日34.207/10.733。仅新增n/(n+7)乘0.18的RT块偏离。中心0.74，小时联合残差0.16、同日六小时残差0.10，幅度0.25/0.50/0.75，表示小时和较平滑结构两种分辨率，不用弱DA均差决定全日中心。', '''
center[:,2]+=n/(n+7.0)*0.18*(b[:,2]-g[2])
r=(e-h)*np.array([0.25,0.50,0.75])
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
return dict(outcomes=np.concatenate((center[None],center[None]+r,center[None]+br)),weights=np.r_[0.74,np.full(n,0.16/n),np.full(n,0.10/n)])
''')

submit(23, '上一提案已执行，DA原0.60中位数+0.15均值经n/(n+3)校准。当前DA日均-6.686/35.431/-53.703、标准差159.929，减弱DA中心为n/(n+8)乘0.15均值及0.10稳健块。RT日均25.556/-11.717/-53.503，新增0.80日衰减的0.35近期均值+0.15中位数和0.10块项，仍用n/(n+6)强收缩。Q两日约1.5至1.9、另一日近零，只加0.25中位数。联合残差截幅20/320/300后按近期权重去中心，中心0.60，DA幅度0.80，承认方向不确定。', '''
w=0.80**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
center[:,0]+=n/(n+6.0)*0.25*m[0]
center[:,1]+=n/(n+8.0)*(0.15*g[1]+0.10*(rb[:,1]-rb[:,1].mean()))
center[:,2]+=n/(n+6.0)*(0.35*hw[:,2].mean()+0.15*m[2]+0.10*(b[:,2]-g[2]))
r=np.clip(e-hw,-np.array([20.0,320.0,300.0]),np.array([20.0,320.0,300.0]))
r-=np.sum(r*w[:,None,None],axis=0)
r*=np.array([0.30,0.80,0.75])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.60,0.40*w])
''')

submit(24, '上一提案未接受，执行固定点。Q日均-4.793/-22.863/-3.396都负，但标准差25.636且中间日异常大；采用n/(n+4)乘0.50中位数+0.10均值，避免按-10.351全额或按日比例上调。DA均差-1.912相对MAE94.751很小，不调中心。RT日均-21.786/-8.879/1.733且早块-48.547，作0.20中位数和0.15块的长收缩。中心0.58，联合残差0.42，截幅60/280/320并缩放0.60/0.70/0.75，表示Q和两价格同时较大的不确定性。', '''
center[:,0]+=n/(n+4.0)*(0.50*m[0]+0.10*g[0])
center[:,2]+=n/(n+7.0)*(0.20*m[2]+0.15*(b[:,2]-g[2]))
r=np.clip(e-h,-np.array([60.0,280.0,320.0]),np.array([60.0,280.0,320.0]))
r-=r.mean(axis=0)
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.75*r+0.25*br)*np.array([0.60,0.70,0.75])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.58,np.full(n,0.42/n)])
''')

submit(25, '上一提案未接受，执行固定点；旧提案Q校准很弱且只返回单点。Q均差和MAE同为11.540，标准差2.582，日均9.690/11.968/12.961稳定偏正；采用0.85日衰减下的0.70日中位数+0.15近期均值，n/(n+1)收缩。DA日均4.843/6.507/11.296均正且MAE9.698，新增0.65中位数+0.15均值经n/(n+3)校准。RT两负一正，用更弱的0.35中位数+0.15均值与块项。中心0.80，联合残差0.20使RT噪声进入优化样本。', '''
w=0.85**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
center[:,0]+=n/(n+1.0)*(0.70*m[0]+0.15*hw[:,0].mean())
center[:,1]+=n/(n+3.0)*(0.65*m[1]+0.15*g[1])
center[:,2]+=n/(n+6.0)*(0.35*m[2]+0.15*g[2]+0.15*(b[:,2]-g[2]))
r=(e-hw)*np.array([0.30,0.45,0.60])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.80,0.20*w])
''')

submit(26, '上一提案未接受，执行固定点。RT日均-17.051/-15.693/-27.655均负，但上午块20.588、早晚块-43.187/-45.396；整体采用0.55中位数+0.25均值经n/(n+3.5)收缩，另加0.25块形状经n/(n+6)收缩以保留时段差异。Q日均0.837/1.362/0.908均正，加入0.30中位数弱校准；DA均差0.130不调。中心0.70，0.30联合残差按0.70小时+0.30分块平滑，幅度0.30/0.50/0.70。', '''
center[:,0]+=n/(n+5.0)*0.30*m[0]
center[:,2]+=n/(n+3.5)*(0.55*m[2]+0.25*g[2])
center[:,2]+=n/(n+6.0)*0.25*(b[:,2]-g[2])
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.70*r+0.30*br)*np.array([0.30,0.50,0.70])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.70,np.full(n,0.30/n)])
''')

submit(27, '上一提案未接受，执行固定点。DA日均-2.790/-1.844/-0.710且MAE3.950，支持小量负校准0.55中位数+0.10均值；Q日均均正但标准差7.520，只以0.40中位数长收缩。RT日均47.441/10.117/-3.328快速减弱，不能全额平移18.077总体均差；用0.80日衰减后的0.25近期均值+0.10中位数和0.15分块，经n/(n+7)收缩。中心0.76，联合残差0.24，DA幅度0.40、RT0.70。', '''
w=0.80**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
center[:,0]+=n/(n+5.0)*0.40*m[0]
center[:,1]+=n/(n+3.0)*(0.55*m[1]+0.10*g[1])
center[:,2]+=n/(n+7.0)*(0.25*hw[:,2].mean()+0.10*m[2]+0.15*(b[:,2]-g[2]))
r=(e-hw)*np.array([0.35,0.40,0.70])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.76,0.24*w])
''')

submit(28, '上一提案未接受，执行固定点。Q均差0.024保持；DA三日日均6.673/13.304/2.039且四块均正，新增n/(n+4)乘0.50中位数+0.15均值和0.10块形状。RT日均25.195/-17.244/-14.158，总体-2.069相对MAE98.459很小，不作全日偏移，仅以0.12稳健块偏离长收缩。中心0.70，小时联合残差0.20、同日分块残差0.10；不采用旧提案的镜像复制，Q/DA/RT幅度0.30/0.55/0.80。', '''
center[:,1]+=n/(n+4.0)*(0.50*m[1]+0.15*g[1]+0.10*(b[:,1]-g[1]))
center[:,2]+=n/(n+7.0)*0.12*(rb[:,2]-rb[:,2].mean())
r=(e-h)*np.array([0.30,0.55,0.80])
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
return dict(outcomes=np.concatenate((center[None],center[None]+r,center[None]+br)),weights=np.r_[0.70,np.full(n,0.20/n),np.full(n,0.10/n)])
''')

submit(29, '上一提案未接受，执行固定点。Q日均0.885/0.854/0.239均正但幅度小，用n/(n+6)乘0.25中位数。DA日均近零/6.995/-1.747无稳定方向，RT日均8.358/7.210/-21.098同样反转，且RT MAE93.859；不沿用旧提案对两价格的全日平移。RT仅0.10六小时块偏离经n/(n+8)收缩。中心0.72，残差0.28，小时与块0.65/0.35混合，保留联合波动同时弱化偶然小时峰值。', '''
center[:,0]+=n/(n+6.0)*0.25*m[0]
center[:,2]+=n/(n+8.0)*0.10*(b[:,2]-g[2])
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.65*r+0.35*br)*np.array([0.25,0.50,0.75])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.72,np.full(n,0.28/n)])
''')

submit(30, '上一提案未接受，执行固定点。Q日均3.198/1.587/4.782均正，新增0.55中位数+0.15均值经n/(n+3)收缩；DA均差-0.387保持。RT日均-24.914/-14.598/-30.524均负，上午块-59.970而早块22.324，采用0.50中位数+0.20均值经n/(n+4)校准，另以0.20块形状经n/(n+6)区分时段。RT截幅320，中心0.68、小时联合残差0.22、块残差0.10，较旧提案增强负RT中心但保留宽波动。', '''
center[:,0]+=n/(n+3.0)*(0.55*m[0]+0.15*g[0])
center[:,2]+=n/(n+4.0)*(0.50*m[2]+0.20*g[2])
center[:,2]+=n/(n+6.0)*0.20*(b[:,2]-g[2])
r=np.clip(e-h,-np.array([20.0,100.0,320.0]),np.array([20.0,100.0,320.0]))
r-=r.mean(axis=0)
r*=np.array([0.40,0.50,0.75])
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
return dict(outcomes=np.concatenate((center[None],center[None]+r,center[None]+br)),weights=np.r_[0.68,np.full(n,0.22/n),np.full(n,0.10/n)])
''')

submit(31, '上一提案未接受，执行固定点；旧提案采用DA水平和RT相对DA价差结构。当前DA均差-0.409近零，RT三日日均-36.277/-2.995/-26.022均负；RT减DA的日误差约-29.088/-5.318/-29.662也均负，保留价差思路但DA水平仅0.15均值长收缩，价差以0.45日中位数+0.20日均值经n/(n+4)校准，并加0.18块形状。Q日均均负，新增0.30中位数弱修正。中心0.68，0.32联合情景把DA残差缩至0.50、价差残差缩至0.75后重建RT，保留价格共同项与价差变化。', '''
center[:,0]+=n/(n+6.0)*0.30*m[0]
level=n/(n+8.0)*0.15*g[1]
sd=d[:,2]-d[:,1]
sb=b[:,2]-b[:,1]
spread=n/(n+4.0)*(0.45*np.median(sd)+0.20*sd.mean())
spread+=n/(n+6.0)*0.18*(sb-sb.mean())
center[:,1]+=level
center[:,2]+=level+spread
r=e-h
sr=r[:,:,2]-r[:,:,1]
r[:,:,0]*=0.30
r[:,:,1]*=0.50
r[:,:,2]=r[:,:,1]+0.75*sr
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.68,np.full(n,0.32/n)])
''')

submit(32, '上一提案未接受，执行固定点。Q日均0.674/-1.004/-3.277方向变化，仅以0.25中位数长收缩。DA均差-0.659而MAE54.632、RMSE92.201，重点是宽且可能含尖峰的误差，不作全日校准，仅0.10稳健块形状。RT日均-35.474/-14.160/18.947反转，弱化旧提案强负中心为0.15均值+0.18稳健块经n/(n+8)收缩，下午块-71.547与晚块47.913分开处理。中心0.64，残差截幅15/240/300后重新去均值，联合波动权重0.36。', '''
center[:,0]+=n/(n+7.0)*0.25*m[0]
center[:,1]+=n/(n+8.0)*0.10*(rb[:,1]-rb[:,1].mean())
center[:,2]+=n/(n+8.0)*(0.15*g[2]+0.18*(rb[:,2]-rb[:,2].mean()))
r=np.clip(e-h,-np.array([15.0,240.0,300.0]),np.array([15.0,240.0,300.0]))
r-=r.mean(axis=0)
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.70*r+0.30*br)*np.array([0.25,0.75,0.80])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.64,np.full(n,0.36/n)])
''')

submit(33, '上一提案已执行，中心0.80并复制镜像残差。RT日均19.547/-2.479/60.938、四个六小时块均正，较弱正中心有依据但不能把末日-55553.077利润归因为某变量。RT改为n/(n+5)乘0.45中位数+0.20均值和0.12块形状；DA四块负且两日负，采用0.35中位数+0.10均值同样收缩；Q仅0.20中位数长收缩。中心权重降为0.65，剩余0.35直接使用同日联合残差，RT幅度0.80，保留当前正负不对称结构。', '''
center[:,0]+=n/(n+7.0)*0.20*m[0]
center[:,1]+=n/(n+5.0)*(0.35*m[1]+0.10*g[1])
center[:,2]+=n/(n+5.0)*(0.45*m[2]+0.20*g[2]+0.12*(b[:,2]-g[2]))
r=(e-h)*np.array([0.30,0.50,0.80])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.65,np.full(n,0.35/n)])
''')

submit(34, '上一提案未接受，执行固定点。Q日均-0.492/-1.145/-0.174均负但很小，新增0.30中位数经n/(n+6)校准；DA均差-1.859不调。RT日均-1.608/28.326/-13.229没有稳定全日方向，而六小时块30.231/-14.772/-37.581/40.107差异明显；只用0.22稳健块偏离经n/(n+6)校准。中心0.76，小时联合残差与块残差各0.12，幅度0.25/0.50/0.70，避免把三天小时细节当确定规律。', '''
center[:,0]+=n/(n+6.0)*0.30*m[0]
center[:,2]+=n/(n+6.0)*0.22*(rb[:,2]-rb[:,2].mean())
r=(e-h)*np.array([0.25,0.50,0.70])
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
return dict(outcomes=np.concatenate((center[None],center[None]+r,center[None]+br)),weights=np.r_[0.76,np.full(n,0.12/n),np.full(n,0.12/n)])
''')

submit(35, '上一提案已执行，原RT强中位数校准且单点输出。RT日均-39.424/17.904/2.187，总体-6.444与日中位数异号，减弱全日项为0.15中位数+0.10均值经n/(n+7)，增加0.20六小时块经n/(n+6)，反映上午32.229和下午-33.651差别。DA三日日均-2.257/-9.151/-6.252均负，新增0.45中位数+0.15均值经n/(n+4)校准。Q方向不稳保持。把单点改为中心0.70和联合残差0.30，RT幅度0.70，以体现当前103.256的误差标准差。', '''
center[:,1]+=n/(n+4.0)*(0.45*m[1]+0.15*g[1])
center[:,2]+=n/(n+7.0)*(0.15*m[2]+0.10*g[2])
center[:,2]+=n/(n+6.0)*0.20*(b[:,2]-g[2])
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.70*r+0.30*br)*np.array([0.25,0.55,0.70])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.70,np.full(n,0.30/n)])
''')

submit(36, '上一提案已执行，DA全日0.40中位数+0.10均值项。当前DA均差0.023且日正负混合，移除整体项，仅留0.08块偏离长收缩。RT日均-29.819/7.997/-21.457，晚块-45.781而下午10.213，中心改为0.40中位数+0.20均值及0.20块项经n/(n+5)收缩。Q最近两日约1.3至1.7、首日-1.219，只作0.20中位数轻校准。残差截幅20/110/300、幅度0.30/0.55/0.75，中心0.70，联合误差权重0.30。', '''
center[:,0]+=n/(n+7.0)*0.20*m[0]
center[:,1]+=n/(n+9.0)*0.08*(b[:,1]-g[1])
center[:,2]+=n/(n+5.0)*(0.40*m[2]+0.20*g[2]+0.20*(b[:,2]-g[2]))
r=np.clip(e-h,-np.array([20.0,110.0,300.0]),np.array([20.0,110.0,300.0]))
r-=r.mean(axis=0)
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.70*r+0.30*br)*np.array([0.30,0.55,0.75])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.70,np.full(n,0.30/n)])
''')

submit(37, '上一提案已执行，RT仅0.15近期均值经n/(n+7)校准。当前RT日均48.979/49.245/-2.176、四块均正但末日方向改变，改为0.80日衰减下0.25日中位数+0.25近期均值和0.12块形状，经n/(n+6)收缩；保留正方向同时避免完整复制前两日。DA均差2.041和日符号不稳，把中位数项改0.15均值长收缩；Q不调。中心0.70，联合残差0.30，小时/块0.65/0.35，RT幅度0.75。', '''
w=0.80**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
center[:,1]+=n/(n+8.0)*0.15*g[1]
center[:,2]+=n/(n+6.0)*(0.25*m[2]+0.25*hw[:,2].mean()+0.12*(b[:,2]-g[2]))
r=e-hw
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.65*r+0.35*br)*np.array([0.30,0.50,0.75])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.70,0.30*w])
''')

submit(38, '上一提案未接受，执行固定点。Q/DA均差0.141/0.281且日符号混合，不采用旧提案两者0.40中位数校准。RT日均-15.127/-39.282/3.541，早块-36.950、下午-31.135，作0.35中位数+0.15均值+0.20稳健块偏离经n/(n+6)收缩，不认定最新正差形成趋势。RT标准差128.979，中心0.66、联合残差0.34；截幅20/120/320后重新去均值，幅度0.25/0.50/0.80。', '''
center[:,2]+=n/(n+6.0)*(0.35*m[2]+0.15*g[2]+0.20*(rb[:,2]-rb[:,2].mean()))
r=np.clip(e-h,-np.array([20.0,120.0,320.0]),np.array([20.0,120.0,320.0]))
r-=r.mean(axis=0)
r*=np.array([0.25,0.50,0.80])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.66,np.full(n,0.34/n)])
''')

submit(39, '上一提案已执行，RT用0.75日衰减和镜像残差，中心0.80。Q MAE1.015、均差0.118保持中心，残差幅度降0.15；DA日均-3.672/0.082/-3.769，仅新增0.25中位数长收缩。RT日均32.377/-16.486/-15.123导致整体均差0.256但近期偏负，日衰减放慢0.85，整体只0.20近期均值+0.10中位数经n/(n+8)修正，块形状0.20经n/(n+6)，保留正负交替时段。取消镜像、中心0.72、直接联合残差0.28，不把近期两负作为确定偏差。', '''
w=0.85**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
center[:,1]+=n/(n+7.0)*0.25*m[1]
center[:,2]+=n/(n+8.0)*(0.20*hw[:,2].mean()+0.10*m[2])
center[:,2]+=n/(n+6.0)*0.20*(b[:,2]-g[2])
r=e-hw
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.70*r+0.30*br)*np.array([0.15,0.50,0.75])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.72,0.28*w])
''')

submit(40, '上一提案未接受，执行固定点。DA日均-0.503/-0.964/-0.902很小但一致，新增0.40中位数经n/(n+5)的轻微负校准；Q均差0.639且符号混合不调。RT日均-10.176/39.899/23.684、所有六小时块均正，使用0.85日衰减下0.35中位数+0.25近期均值及0.10块形状经n/(n+5)校准，比旧提案更重视重复的正方向但不全额修正17.802。中心0.72，联合残差0.28，DA幅度0.35而RT0.75，对应不同误差规模。', '''
w=0.85**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
center[:,1]+=n/(n+5.0)*0.40*m[1]
center[:,2]+=n/(n+5.0)*(0.35*m[2]+0.25*hw[:,2].mean()+0.10*(b[:,2]-g[2]))
r=(e-hw)*np.array([0.30,0.35,0.75])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.72,0.28*w])
''')

submit(41, '上一提案未接受，执行固定点。Q日均1.390/-1.145/-3.432且各块均负，采用0.30中位数+0.10均值的n/(n+6)轻校准；DA日均-10.452/3.751/-7.165、四块均负，新增0.35中位数+0.15均值同样收缩。RT日均-22.230/45.646/-9.833，日中位数与总体均值异号，不采用旧提案较强负中心，只作0.18块偏离校准，保留前半日负、后半日正的形状。中心0.70，小时联合残差0.20、块残差0.10，避免镜像与单向中心造成重复假设。', '''
center[:,0]+=n/(n+6.0)*(0.30*m[0]+0.10*g[0])
center[:,1]+=n/(n+6.0)*(0.35*m[1]+0.15*g[1])
center[:,2]+=n/(n+6.0)*0.18*(b[:,2]-g[2])
r=(e-h)*np.array([0.30,0.50,0.75])
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
return dict(outcomes=np.concatenate((center[None],center[None]+r,center[None]+br)),weights=np.r_[0.70,np.full(n,0.20/n),np.full(n,0.10/n)])
''')

submit(42, '上一提案已执行，DA原0.55中位数+0.15均值校准。当前DA均差-0.157、日符号混合，删除整体项，仅留0.05块形状长收缩。Q日均1.953/1.305/0.164逐渐趋零，保留0.25中位数的弱校准。RT日均-16.548/3.018/46.831，采用0.85日衰减后0.25近期均值+0.10中位数+0.15块项经n/(n+7)收缩，不全额追末日。RT标准差126.896，截幅280增320、幅度0.80，中心权重0.64而联合情景0.36；可见末日亏损不提供变量因果结论。', '''
w=0.85**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
center[:,0]+=n/(n+6.0)*0.25*m[0]
center[:,1]+=n/(n+9.0)*0.05*(b[:,1]-g[1])
center[:,2]+=n/(n+7.0)*(0.25*hw[:,2].mean()+0.10*m[2]+0.15*(b[:,2]-g[2]))
r=np.clip(e-hw,-np.array([20.0,120.0,320.0]),np.array([20.0,120.0,320.0]))
r-=np.sum(r*w[:,None,None],axis=0)
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.75*r+0.25*br)*np.array([0.30,0.55,0.80])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.64,0.36*w])
''')

submit(43, '上一提案未接受，执行固定点。Q均差3.350、MAE3.355、标准差1.269，三日日均3.065至3.773稳定偏正，采用n/(n+1.5)乘0.75中位数+0.10均值。DA均差和MAE同为32.855、标准差4.629、日均32.258至33.464，采用n/(n+1)乘0.80中位数+0.15均值，比旧提案更重视重复且低离散的偏差。RT均差-1.076且日符号交替，仅弱块校准。中心0.84、联合残差0.16，幅度0.20/0.35/0.55；不把较准预测等同于没有决策价值。', '''
center[:,0]+=n/(n+1.5)*(0.75*m[0]+0.10*g[0])
center[:,1]+=n/(n+1.0)*(0.80*m[1]+0.15*g[1])
center[:,2]+=n/(n+8.0)*0.12*(b[:,2]-g[2])
r=(e-h)*np.array([0.20,0.35,0.55])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.84,np.full(n,0.16/n)])
''')

submit(44, '上一提案已执行，RT含0.25日中位数与0.15均值。当前RT日均-14.677/-12.412/33.823，整体2.245和中位数异号，不支持稳定全日负修正；改为n/(n+8)乘0.10均值+0.15块形状。DA日均-4.473/6.979/6.970，维持小量正校准但减为0.25中位数+0.10均值经n/(n+6)；Q均差0.143不调。中心从0.76改0.72，小时残差0.18、块残差0.10，RT幅度增0.75，以容纳日间反转。', '''
center[:,1]+=n/(n+6.0)*(0.25*m[1]+0.10*g[1])
center[:,2]+=n/(n+8.0)*(0.10*g[2]+0.15*(b[:,2]-g[2]))
r=(e-h)*np.array([0.25,0.50,0.75])
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
return dict(outcomes=np.concatenate((center[None],center[None]+r,center[None]+br)),weights=np.r_[0.72,np.full(n,0.18/n),np.full(n,0.10/n)])
''')

submit(45, '上一提案未接受，执行固定点；旧提案只有中心0.82和较小残差分布。Q均差0.300保持。DA日均13.872/-8.285/5.964且RMSE43.577明显超过MAE24.056，中心仅0.15中位数+0.08稳健块经n/(n+8)收缩。RT日均42.713/-9.589/-11.042有反转，上午块60.845、晚块-39.597，避免整体正平移，仅0.16稳健块经n/(n+7)修正。联合残差截幅20/160/320后重去均值，中心0.68、小时情景0.22、块情景0.10，RT幅度0.80。', '''
center[:,1]+=n/(n+8.0)*(0.15*m[1]+0.08*(rb[:,1]-rb[:,1].mean()))
center[:,2]+=n/(n+7.0)*0.16*(rb[:,2]-rb[:,2].mean())
r=np.clip(e-h,-np.array([20.0,160.0,320.0]),np.array([20.0,160.0,320.0]))
r-=r.mean(axis=0)
r*=np.array([0.25,0.60,0.80])
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
return dict(outcomes=np.concatenate((center[None],center[None]+r,center[None]+br)),weights=np.r_[0.68,np.full(n,0.22/n),np.full(n,0.10/n)])
''')

submit(46, '上一提案未接受，执行固定点。RT日均-19.035/-21.558/-15.028一致偏负，但早晚块-49.039/-51.825而下午42.141；整体以0.60中位数+0.20均值经n/(n+3.5)校准，分块0.22经n/(n+5)调节，不统一削减全部时段。Q和DA均差-0.497/1.767很小且日符号不稳，保持中心。RT标准差137.585，需要较宽联合情景；截幅20/120/340、幅度0.30/0.55/0.80、中心0.62及残差0.38，比旧提案扩大RT分散表示。', '''
center[:,2]+=n/(n+3.5)*(0.60*m[2]+0.20*g[2])
center[:,2]+=n/(n+5.0)*0.22*(b[:,2]-g[2])
r=np.clip(e-h,-np.array([20.0,120.0,340.0]),np.array([20.0,120.0,340.0]))
r-=r.mean(axis=0)
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.75*r+0.25*br)*np.array([0.30,0.55,0.80])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.62,np.full(n,0.38/n)])
''')

submit(47, '上一提案未接受，执行固定点。Q日均-11.363/-6.597/-17.627均负但标准差27.624，改用加法0.60中位数+0.15均值经n/(n+3)收缩及0.12稳健块，避免把高离散比例直接套到所有小时。DA日均9.610/7.797/7.051、标准差6.304且四块都正，采用0.80中位数+0.15均值经n/(n+1.5)校准。RT均差4.845而MAE36.044，仅0.15中位数长收缩。联合残差截幅60/35/120，Q幅度0.75，中心0.65，使Q不确定性比原提案保留更多。', '''
center[:,0]+=n/(n+3.0)*(0.60*m[0]+0.15*g[0])
center[:,0]+=n/(n+6.0)*0.12*(rb[:,0]-rb[:,0].mean())
center[:,1]+=n/(n+1.5)*(0.80*m[1]+0.15*g[1])
center[:,2]+=n/(n+8.0)*0.15*m[2]
r=np.clip(e-h,-np.array([60.0,35.0,120.0]),np.array([60.0,35.0,120.0]))
r-=r.mean(axis=0)
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.70*r+0.30*br)*np.array([0.75,0.40,0.55])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.65,np.full(n,0.35/n)])
''')

submit(48, '上一提案未接受，执行固定点。Q日均0.975/1.813/0.613均正，采用0.40中位数+0.10均值经n/(n+4)轻校准；DA均差-1.440及日符号混合不调。RT日均35.266/21.369/-5.763递减但四块均正，用0.85日衰减下0.25近期均值+0.15中位数和0.12近期块偏离经n/(n+7)收缩，避免对一次末日转负全额反应。中心0.72、加权联合残差0.28，小时/块0.65/0.35，RT幅度0.75。', '''
w=0.85**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
bw=np.repeat(hw.reshape(4,6,3).mean(axis=1),6,axis=0)
center[:,0]+=n/(n+4.0)*(0.40*m[0]+0.10*g[0])
center[:,2]+=n/(n+7.0)*(0.25*hw[:,2].mean()+0.15*m[2]+0.12*(bw[:,2]-hw[:,2].mean()))
r=e-hw
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.65*r+0.35*br)*np.array([0.30,0.50,0.75])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.72,0.28*w])
''')

submit(49, '上一提案未接受，执行固定点。Q/DA均差-0.516/-1.134较小且方向不一致，均不移动中心。RT日均-0.648/-8.245/-21.942均负并逐渐扩大，新增0.80日衰减的0.35近期均值+0.20中位数+0.12块形状经n/(n+5)校准；因RT标准差115.485，不外推下行趋势。残差截幅20/120/300并按近期权重重新去中心，幅度0.30/0.55/0.75，中心0.70、联合情景0.30，较旧提案保留更多RT波动。', '''
w=0.80**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
center[:,2]+=n/(n+5.0)*(0.35*hw[:,2].mean()+0.20*m[2]+0.12*(b[:,2]-g[2]))
r=np.clip(e-hw,-np.array([20.0,120.0,300.0]),np.array([20.0,120.0,300.0]))
r-=np.sum(r*w[:,None,None],axis=0)
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.75*r+0.25*br)*np.array([0.30,0.55,0.75])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.70,0.30*w])
''')

submit(50, '上一提案未接受，执行固定点；旧提案以DA水平与RT相对DA价差校准。DA三日日均-6.037/-11.729/-7.335均负，水平项增强为0.50中位数+0.15均值经n/(n+4)。RT三日日均-20.542/-38.598/-0.833均负，但RT减DA的日误差约-14.505/-26.869/6.502方向不完全稳定，价差仅0.30中位数+0.15均值经n/(n+6)及0.15块形状经n/(n+7)，不全额加回。Q日均均正，新增0.35中位数弱校准。中心0.70，联合残差将DA缩0.50、价差缩0.75后重建RT，保留二者联动。', '''
center[:,0]+=n/(n+5.0)*0.35*m[0]
level=n/(n+4.0)*(0.50*m[1]+0.15*g[1])
sd=d[:,2]-d[:,1]
sb=b[:,2]-b[:,1]
spread=n/(n+6.0)*(0.30*np.median(sd)+0.15*sd.mean())
spread+=n/(n+7.0)*0.15*(sb-sb.mean())
center[:,1]+=level
center[:,2]+=level+spread
r=e-h
sr=r[:,:,2]-r[:,:,1]
r[:,:,0]*=0.30
r[:,:,1]*=0.50
r[:,:,2]=r[:,:,1]+0.75*sr
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=0.70*r+0.30*br
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.70,np.full(n,0.30/n)])
''')

if __name__ == '__main__':
    print('Submitted 50 without_attribution week-08 proposals; interface checks only.')
