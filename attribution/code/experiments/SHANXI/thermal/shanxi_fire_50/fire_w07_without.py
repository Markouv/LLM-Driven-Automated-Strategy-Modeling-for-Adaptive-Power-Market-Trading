"""Kov: individually authored week 07 without-attribution policies.

Only the 50 permitted three-day packets and inherited sources informed these
literal decisions. This script submits frozen policies, with no optimization.
"""
from record_proposals import record

BRANCH = 'without_attribution'
WEEK = 7

# Reusable numerical summaries only; no rule selects a policy or parameters.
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

LIMIT = (' 所有误差均为实际减预测；Q为在线交付代理，DA为日前价，RT为实时价。'
         '仅有本案2024-08-18至08-20三天证据，小时和日间结构可能不持续；'
         '本次系数与权重是作者判断，未通过收益试算选择，也不保证部署收益或方法排名。')
PROPOSALS = []

def add(sid, evidence, body):
    PROPOSALS.append((sid, evidence + LIMIT, PRELUDE + body))

add(1, '前案已接受且执行了无价格总量修正的联合情景。当前Q均差-0.849很小，DA日均差-0.361、4.730、-48.164变动较大；RT三日均负，均差-20.443。新增RT日中位数0.50加总均值0.20的水平修正，按n/(n+4)收缩；DA仅0.15总量及0.12六小时形状，RT形状0.10。联合扰动按小时/块0.65/0.35混合并乘[0.25,0.70,0.65]，中心权重0.64；Q中心保留预测，避免为小均差拟合趋势。', '''
center[:,1]+=n/(n+7.0)*(0.15*g[1]+0.12*(b[:,1]-g[1]))
center[:,2]+=n/(n+4.0)*(0.50*m[2]+0.20*g[2]+0.10*(b[:,2]-g[2]))
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.65*r+0.35*br)*np.array([0.25,0.70,0.65])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.64,np.full(n,0.36/n)])
''')

add(2, '前案未接受，实际代码为固定点；其RT总量校准不直接照搬。Q日均差1.758、2.778、-0.787，DA日均差4.207、-6.034、25.372，RT23.562、-2.396、-9.011，RT总均差仅4.052而MAE86.115。Q只修正0.15日中位数并按n/(n+5)收缩；DA只0.20日中位数加0.08块形状，RT仅0.12块形状。使用0.70中心和0.30原日联合残差，列缩放[0.30,0.55,0.75]，保留RT不确定性而不把第一日高误差当长期偏置。', '''
center[:,0]+=n/(n+5.0)*0.15*m[0]
center[:,1]+=n/(n+7.0)*(0.20*m[1]+0.08*(b[:,1]-g[1]))
center[:,2]+=n/(n+6.0)*0.12*(b[:,2]-g[2])
r=(e-h)*np.array([0.30,0.55,0.75])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.70,np.full(n,0.30/n)])
''')

add(3, '前案未接受，继承固定点。DA总均差-1.998、RMSE26.085，RT日均差1.342、39.617、-24.411不支持稳定方向；Q均差-0.946。仅给Q以0.20日中位数、n/(n+6)收缩，DA不作水平修正；RT只0.10日中位数加0.10块形状。相对此前提案提高中心权重至0.78，并将联合残差缩放至[0.30,0.55,0.65]，意在降低三天样本诱发的曲线移动。', '''
center[:,0]+=n/(n+6.0)*0.20*m[0]
center[:,2]+=n/(n+7.0)*(0.10*m[2]+0.10*(b[:,2]-g[2]))
r=(e-h)*np.array([0.30,0.55,0.65])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.78,np.full(n,0.22/n)])
''')

add(4, '前案已接受，含DA负日中位数校准。当前DA日均差-23.082、-53.745、72.170而总均差仅-1.552，不能继续把中位数作为强总量信号；RT三天均负，总均差-23.472，Q三天小幅正偏且RMSE1.662。DA改为0.15总均值加0.12块形状、n/(n+7)收缩；RT改为0.50日中位数加0.10稳健块形状、n/(n+5)收缩，Q为0.60日中位数、n/(n+3)。残差截幅[6,320,300]后重居中，小时/块0.60/0.40并缩放[0.25,0.65,0.70]，中心0.68。', '''
center[:,0]+=n/(n+3.0)*0.60*m[0]
center[:,1]+=n/(n+7.0)*(0.15*g[1]+0.12*(b[:,1]-g[1]))
center[:,2]+=n/(n+5.0)*(0.50*m[2]+0.10*(rb[:,2]-rb[:,2].mean()))
r=np.clip(e-h,-np.array([6.0,320.0,300.0]),np.array([6.0,320.0,300.0]))
r-=r.mean(axis=0)
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.60*r+0.40*br)*np.array([0.25,0.65,0.70])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.68,np.full(n,0.32/n)])
''')

add(5, '前案未接受，实际为固定点。RT日均正误差27.248、15.945、20.774，均差21.322；DA均差2.321且日间变号，Q均差-0.061。三天RT结算项为-882397.023元，仅作为实际现金流观察不作因果归因。RT中心采用0.55总均值加0.25日中位数及0.10块形状，按n/(n+3)收缩；DA仅0.10日中位数且n/(n+8)收缩；Q无平移。以0.68中心和0.32联合残差、缩放[0.25,0.50,0.65]表达仍较大的RT逐时波动。', '''
center[:,1]+=n/(n+8.0)*0.10*m[1]
center[:,2]+=n/(n+3.0)*(0.55*g[2]+0.25*m[2]+0.10*(b[:,2]-g[2]))
r=(e-h)*np.array([0.25,0.50,0.65])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.68,np.full(n,0.32/n)])
''')

add(6, '前案已接受，RT仅0.20中位数的弱水平校准。当前RT三日均差52.765、4.261、22.877均为正，均差26.635，DA均差-1.583且RMSE28.005；Q日间变号。将RT提升为0.55日中位数加0.15总均值、0.12块形状，按n/(n+3)收缩，避免完全追随52.765的单日。取消DA中心校准，Q只0.20日中位数且n/(n+5)收缩；中心权重0.70，联合扰动[0.35,0.60,0.75]并以20%块平均平滑。', '''
center[:,0]+=n/(n+5.0)*0.20*m[0]
center[:,2]+=n/(n+3.0)*(0.55*m[2]+0.15*g[2]+0.12*(b[:,2]-g[2]))
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.80*r+0.20*br)*np.array([0.35,0.60,0.75])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.70,np.full(n,0.30/n)])
''')

add(7, '前案未接受，实际固定点。Q日均差1.427、1.505、0.731均正；DA三日均负但总均差仅-3.130；RT从-3.552、17.630到42.280。采用0.85日龄权重但不外推增长：RT以0.35加权均值加0.15日中位数及0.12块形状、n/(n+4)收缩；Q为0.30日中位数、n/(n+5)，DA为0.35总均值、n/(n+4)。加权居中联合残差乘[0.35,0.55,0.70]，中心0.66、其余0.34按同一日龄权重，替换未执行的较强RT中位数方案。', '''
w=0.85**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
center[:,0]+=n/(n+5.0)*0.30*m[0]
center[:,1]+=n/(n+4.0)*0.35*g[1]
center[:,2]+=n/(n+4.0)*(0.35*hw[:,2].mean()+0.15*m[2]+0.12*(b[:,2]-g[2]))
r=(e-hw)*np.array([0.35,0.55,0.70])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.66,0.34*w])
''')

add(8, '前案未接受，固定点在用。RT总均差27.069由65.107、26.572、-10.471三天构成，正偏已减弱，不能对均差作全额上调；DA均差2.068、Q0.060。改用0.75日龄加权均值的0.25倍、n/(n+6)收缩RT水平，加0.16稳健块形状；DA只有0.08块形状、n/(n+8)。Q不平移，0.75质量留在中心；0.25分给经25%块平滑且缩放[0.30,0.55,0.70]的联合加权残差，以有限响应替换未执行的DA水平校准。', '''
w=0.75**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
center[:,1]+=n/(n+8.0)*0.08*(b[:,1]-g[1])
center[:,2]+=n/(n+6.0)*(0.25*hw[:,2].mean()+0.16*(rb[:,2]-rb[:,2].mean()))
r=e-hw
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.75*r+0.25*br)*np.array([0.30,0.55,0.70])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.75,0.25*w])
''')

add(9, '前案未接受，当前固定点。RT日均差-26.403、20.039、-20.437变号，RMSE130.933；DA总均差2.448、Q-0.205。仅对RT作0.20日中位数及0.10稳健块形状的n/(n+7)收缩，保留Q和DA中心。放弃未执行提案的0.80日龄加权，使用对称联合残差以弱化三个样本的偏斜：列缩放[0.30,0.50,0.70]，中心0.76，正负两侧各0.12，保留跨变量同日联动而不宣称已辨识尾部。', '''
center[:,2]+=n/(n+7.0)*(0.20*m[2]+0.10*(rb[:,2]-rb[:,2].mean()))
r=(e-h)*np.array([0.30,0.50,0.70])
return dict(outcomes=np.concatenate((center[None],center[None]+r,center[None]-r)),weights=np.r_[0.76,np.full(n,0.12/n),np.full(n,0.12/n)])
''')

add(10, '前案未接受，实际固定点。DA日均差-0.576、-5.256、-8.278，RT-7.377、-7.397、-12.891均负；Q1.864、0.310、-1.082方向不稳。改为单一收缩校准点，DA及RT各用0.60日中位数加0.15总均值并按n/(n+5)收缩，Q不改；不复制未执行提案的Q正校准和逐时残差。依据是价格日均方向一致但RT小时RMSE115.831仍大，选择估计水平而不从三天拟合小时情景；单点会遗漏波动影响，不能保证比联合情景获利。', '''
center[:,1]+=n/(n+5.0)*(0.60*m[1]+0.15*g[1])
center[:,2]+=n/(n+5.0)*(0.60*m[2]+0.15*g[2])
return dict(outcomes=center[None],weights=np.ones(1))
''')

add(11, '前案未接受，固定点仍在执行。Q三日均差4.276、4.583、4.159，标准差1.073，日均实际/预测比1.023、1.024、1.023，提供相对稳定的比例偏差证据；DA均差25.217但RMSE148.783，RT日均变号且总均差-2.598。Q改为日均比例中位数偏离1的0.80倍、n/(n+2)收缩；DA用0.25日中位数加0.10总均值、n/(n+6)，RT仅0.10块形状。中心0.66，残差截幅[8,350,280]并重居中、缩放[0.30,0.70,0.65]，不继承未执行提案的RT负水平平移。', '''
qr=np.median(safe_ratio(ha[:,:,0],hf[:,:,0]).mean(axis=1))
center[:,0]*=1.0+n/(n+2.0)*0.80*(qr-1.0)
center[:,1]+=n/(n+6.0)*(0.25*m[1]+0.10*g[1])
center[:,2]+=n/(n+7.0)*0.10*(b[:,2]-g[2])
r=np.clip(e-h,-np.array([8.0,350.0,280.0]),np.array([8.0,350.0,280.0]))
r-=r.mean(axis=0)
r*=np.array([0.30,0.70,0.65])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.66,np.full(n,0.34/n)])
''')

add(12, '前案未接受，仍执行固定点；此前提案未处理DA水平偏差。当前DA均差29.233且MAE同为29.233，日均29.860、28.835、29.002、标准差仅4.105，Q三日也约+1.1；RT总均差-0.907、日间变号。采用更明确的DA中心上调：0.80日中位数加0.15总均值并按n/(n+1)收缩；Q为0.60日中位数、n/(n+2)。RT中心不动，残差保留联合结构但缩放[0.20,0.40,0.60]、仅分配0.20质量，中心0.80；样本很短仍不把29元视为永久常数。', '''
center[:,0]+=n/(n+2.0)*0.60*m[0]
center[:,1]+=n/(n+1.0)*(0.80*m[1]+0.15*g[1])
r=(e-h)*np.array([0.20,0.40,0.60])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.80,np.full(n,0.20/n)])
''')

add(13, '前案未接受，实际固定点。RT三日日均差13.331、8.994、52.846均正，但均差25.057被第三日放大；Q均差-0.043、DA0.295。用0.60日中位数加0.15总均值、n/(n+3)收缩RT水平，另以0.20六小时偏差形状、n/(n+5)收缩表达06—11及18—23小时较大的块误差。Q和DA中心保持预测，0.72中心加0.28经25%块平滑的联合残差，列缩放[0.30,0.55,0.75]；替换未执行的日龄方案以降低第三日的控制力。', '''
center[:,2]+=n/(n+3.0)*(0.60*m[2]+0.15*g[2])
center[:,2]+=n/(n+5.0)*0.20*(b[:,2]-g[2])
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.75*r+0.25*br)*np.array([0.30,0.55,0.75])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.72,np.full(n,0.28/n)])
''')

add(14, '前案已接受并执行对称联合情景。当前Q均差0.446、DA1.834、RT-3.484均小于其逐时波动；RT日均-15.406、16.737、-11.782不稳定，18—23小时块均差-30.864。继续对称结构但提高中心质量到0.76，正负各0.12，残差加入25%块平滑且缩放[0.30,0.60,0.70]。DA仅0.10块形状、n/(n+6)收缩，RT以0.15总均值加0.18块形状、n/(n+7)收缩，Q不移动；这只是小样本降噪选择，不能由均差小断言价格决策价值低。', '''
center[:,1]+=n/(n+6.0)*0.10*(b[:,1]-g[1])
center[:,2]+=n/(n+7.0)*(0.15*g[2]+0.18*(b[:,2]-g[2]))
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.75*r+0.25*br)*np.array([0.30,0.60,0.70])
return dict(outcomes=np.concatenate((center[None],center[None]+r,center[None]-r)),weights=np.r_[0.76,np.full(n,0.12/n),np.full(n,0.12/n)])
''')

add(15, '前案未接受，固定点在用。RT日均差-52.474、9.916、63.466大幅变号，RMSE153.071；Q均差0.029，DA-2.967。未执行提案使用日龄权重，本次不外推RT上升：RT只0.20日中位数及0.12块形状、n/(n+7)收缩，DA用0.30日中位数、n/(n+5)，Q不平移。联合残差截幅[20,120,360]后重居中，经20%块平滑并缩放[0.30,0.60,0.80]，中心0.58、情景0.42；用较多分布质量表达波动，三天不足以估计尾部风险参数。', '''
center[:,1]+=n/(n+5.0)*0.30*m[1]
center[:,2]+=n/(n+7.0)*(0.20*m[2]+0.12*(b[:,2]-g[2]))
r=np.clip(e-h,-np.array([20.0,120.0,360.0]),np.array([20.0,120.0,360.0]))
r-=r.mean(axis=0)
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.80*r+0.20*br)*np.array([0.30,0.60,0.80])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.58,np.full(n,0.42/n)])
''')

add(16, '前案未接受，实际固定点。Q日均差16.977、18.387、15.545，日均比1.098、1.106、1.094，显著高于DA均差0.709、RT3.431的稳定程度；Q均差16.970几乎等于MAE16.973。Q改用比例中位数偏离1的0.75倍并按n/(n+2)收缩，比未执行的弱加法修正更响应一致比例偏差；DA不平移，RT仅0.10块形状、n/(n+7)。中心0.70，联合残差[0.50,0.55,0.65]权重0.30，保留Q的逐时剩余误差；物理投影由公共接口负责。', '''
qr=np.median(safe_ratio(ha[:,:,0],hf[:,:,0]).mean(axis=1))
center[:,0]*=1.0+n/(n+2.0)*0.75*(qr-1.0)
center[:,2]+=n/(n+7.0)*0.10*(b[:,2]-g[2])
r=(e-h)*np.array([0.50,0.55,0.65])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.70,np.full(n,0.30/n)])
''')

add(17, '前案未接受，实际固定点。RT日均差-34.031、-2.785、-6.672均负，均值-14.496被首日拉低；Q均差1.056但RMSE12.499，DA均差-0.964但RMSE66.782。RT中心用0.60日中位数加0.10总均值、n/(n+4)收缩，DA仅0.10块形状、n/(n+8)，Q不平移。残差截幅[25,180,250]后重居中，30%块平滑、缩放[0.50,0.65,0.70]，中心0.68和情景0.32；较前未执行方案减少RT均值依赖并不把Q噪声当正偏。', '''
center[:,1]+=n/(n+8.0)*0.10*(b[:,1]-g[1])
center[:,2]+=n/(n+4.0)*(0.60*m[2]+0.10*g[2])
r=np.clip(e-h,-np.array([25.0,180.0,250.0]),np.array([25.0,180.0,250.0]))
r-=r.mean(axis=0)
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.70*r+0.30*br)*np.array([0.50,0.65,0.70])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.68,np.full(n,0.32/n)])
''')

add(18, '前案未接受，继承固定点。Q均差-0.724，DA-1.474，RT-2.832；RT日均13.334、-6.114、-15.716与块均差24.066、-38.404、33.944、-30.933说明总量信号弱而时段波动大。仅给Q以0.10总均值、n/(n+6)收缩；DA中心不变，RT仅0.15块去均值形状、n/(n+6)，取消未执行方案的RT中位数水平修正。残差一半小时一半块，乘[0.30,0.50,0.70]，中心0.78且正负情景各0.11，抑制三天样本偏斜；块模式可重复性仍未知。', '''
center[:,0]+=n/(n+6.0)*0.10*g[0]
center[:,2]+=n/(n+6.0)*0.15*(b[:,2]-g[2])
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.50*r+0.50*br)*np.array([0.30,0.50,0.70])
return dict(outcomes=np.concatenate((center[None],center[None]+r,center[None]-r)),weights=np.r_[0.78,np.full(n,0.11/n),np.full(n,0.11/n)])
''')

add(19, '前案未接受，固定点执行。Q日均差3.053、3.530、0.842均正，RT34.326、17.945、-3.063已回落；DA总均差1.665。增加Q中位数0.50、n/(n+4)收缩的校准；RT以0.80日龄加权均值0.30及0.10块形状、n/(n+6)收缩响应回落，DA仅0.10总均值、n/(n+8)。相对未执行提案提高中心质量至0.72，余下0.28分给加权居中联合残差[0.40,0.55,0.70]；不将RT递减线性外推。', '''
w=0.80**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
center[:,0]+=n/(n+4.0)*0.50*m[0]
center[:,1]+=n/(n+8.0)*0.10*g[1]
center[:,2]+=n/(n+6.0)*(0.30*hw[:,2].mean()+0.10*(b[:,2]-g[2]))
r=(e-hw)*np.array([0.40,0.55,0.70])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.72,0.28*w])
''')

add(20, '前案已接受，执行了0.55RT日中位数和小幅Q、DA修正。当前Q均差-0.328、DA-0.720，RT日均5.610、-24.192、-34.215，四块RT均负且总均差-17.599。保留RT负校准但改为0.40日中位数加0.20按0.85日龄加权均值及0.15块形状、n/(n+4)收缩；移除Q、DA水平修正。将中心质量升到0.68，联合残差35%块平滑并乘[0.35,0.60,0.75]，其余0.32按日龄权重；首日正误差说明不能全额追随最近负偏。', '''
w=0.85**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
center[:,2]+=n/(n+4.0)*(0.40*m[2]+0.20*hw[:,2].mean()+0.15*(b[:,2]-g[2]))
r=e-hw
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.65*r+0.35*br)*np.array([0.35,0.60,0.75])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.68,0.32*w])
''')

add(21, '前案未接受，实际固定点。Q日均差1.721、3.279、2.214均正，DA1.980、1.329、0.633也同向但小；RT37.779、19.231、-23.102已转负。Q改为0.55日中位数、n/(n+4)收缩；DA为0.20日中位数、n/(n+6)。RT使用0.70日龄权重均值的0.25倍加0.10块形状、n/(n+7)收缩，降低未执行提案对正日中位数的依赖。残差按同一权重居中，截幅[25,140,320]后再居中，缩放[0.40,0.55,0.75]，中心0.72及情景0.28；三日不支持持续下行外推。', '''
w=0.70**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
center[:,0]+=n/(n+4.0)*0.55*m[0]
center[:,1]+=n/(n+6.0)*0.20*m[1]
center[:,2]+=n/(n+7.0)*(0.25*hw[:,2].mean()+0.10*(b[:,2]-g[2]))
r=np.clip(e-hw,-np.array([25.0,140.0,320.0]),np.array([25.0,140.0,320.0]))
r-=np.sum(r*w[:,None,None],axis=0)
r*=np.array([0.40,0.55,0.75])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.72,0.28*w])
''')

add(22, '前案未接受，固定点在用。Q均差-0.010、RT-1.227近零，RT日均-11.316、24.987、-17.353变号，前两六小时块均差74.962和-67.507互抵；DA均差-3.879且第二日-12.291。DA仅0.20日中位数、n/(n+7)收缩，RT不调水平而用0.10块形状、n/(n+8)，Q不调。构造0.72中心、0.18逐时联合残差、0.10六小时聚合联合残差，列缩放[0.30,0.55,0.75]；以两种时间分辨率分散对不稳定小时结构的依赖，替换此前未执行的RT中位数平移。', '''
center[:,1]+=n/(n+7.0)*0.20*m[1]
center[:,2]+=n/(n+8.0)*0.10*(b[:,2]-g[2])
r=(e-h)*np.array([0.30,0.55,0.75])
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
return dict(outcomes=np.concatenate((center[None],center[None]+r,center[None]+br)),weights=np.r_[0.72,np.full(n,0.18/n),np.full(n,0.10/n)])
''')

add(23, '前案未接受，固定点执行。DA日均差6.968、6.123、9.493较一致，虽然小时RMSE69.435仍大；RT-18.204、12.881、-32.599变号，Q2.567、-0.839、1.141也不稳定。DA中心改为0.60日中位数加0.15总均值、n/(n+3)收缩，RT改为0.25日中位数加0.15总均值、n/(n+5)，不继续未执行提案较强的RT修正；Q不平移。中心0.66，联合残差25%块平滑并乘[0.30,0.70,0.75]，其余0.34保持同日价格与出力联系；DA均值稳定不等于小时价已准确。', '''
center[:,1]+=n/(n+3.0)*(0.60*m[1]+0.15*g[1])
center[:,2]+=n/(n+5.0)*(0.25*m[2]+0.15*g[2])
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.75*r+0.25*br)*np.array([0.30,0.70,0.75])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.66,np.full(n,0.34/n)])
''')

add(24, '前案未接受，固定点在用。Q日均差-2.065、-0.725、-5.044均负；DA-7.116、-4.084、9.521抵消为-0.559；RT31.877、-4.630、21.291，末块-35.085与其他块正偏不同。取消未执行提案的DA负水平校准，Q用0.55日中位数加0.15总均值、n/(n+3)收缩，RT用0.35日中位数加0.15总均值及0.15块形状、n/(n+5)。中心0.70，联合残差30%块平滑、缩放[0.40,0.55,0.70]且质量0.30；Q负偏和RT正偏均只部分校正。', '''
center[:,0]+=n/(n+3.0)*(0.55*m[0]+0.15*g[0])
center[:,2]+=n/(n+5.0)*(0.35*m[2]+0.15*g[2]+0.15*(b[:,2]-g[2]))
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.70*r+0.30*br)*np.array([0.40,0.55,0.70])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.70,np.full(n,0.30/n)])
''')

add(25, '前案未接受，实际固定点。DA日均差9.870、5.489、4.234全正，RT-40.479、-18.659、-18.118全负，Q也小幅负；RT总均差-25.752且首日偏大。改用单一校准点：DA为0.65日中位数加0.10总均值、n/(n+3.5)收缩，RT为0.60日中位数加0.20总均值、n/(n+4)，另加0.08块形状、n/(n+8)，Q只0.20日中位数、n/(n+5)。此前未执行方案没有RT水平修正且含对称扰动；本次聚焦同向日均偏差，单点忽略RT大波动的影响是明确局限。', '''
center[:,0]+=n/(n+5.0)*0.20*m[0]
center[:,1]+=n/(n+3.5)*(0.65*m[1]+0.10*g[1])
center[:,2]+=n/(n+4.0)*(0.60*m[2]+0.20*g[2])
center[:,2]+=n/(n+8.0)*0.08*(b[:,2]-g[2])
return dict(outcomes=center[None],weights=np.ones(1))
''')

add(26, '前案未接受，固定点在用。RT均差-38.044、三日-66.583、-14.351、-33.198均负，12—17小时块-98.034尤大；Q均差-0.313、DA-0.531。增加RT负水平校准至0.55日中位数加0.20总均值、n/(n+3)收缩，并以0.20块去均值形状、n/(n+5)作有限时段调整；取消未执行方案的小幅Q、DA校准及日龄偏重。残差截幅[20,100,300]重居中，25%块平滑并缩放[0.30,0.55,0.75]，中心0.66、情景0.34；首日极负及三天长度均要求保留收缩。', '''
center[:,2]+=n/(n+3.0)*(0.55*m[2]+0.20*g[2])
center[:,2]+=n/(n+5.0)*0.20*(b[:,2]-g[2])
r=np.clip(e-h,-np.array([20.0,100.0,300.0]),np.array([20.0,100.0,300.0]))
r-=r.mean(axis=0)
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.75*r+0.25*br)*np.array([0.30,0.55,0.75])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.66,np.full(n,0.34/n)])
''')

add(27, '前案已接受，执行RT弱正校准及联合情景。当前RT三日均差22.243、15.243、31.084均正，DA三日小幅负且RMSE6.785，Q均差-1.225且三日均负。RT水平提升到0.60日中位数加0.20总均值、n/(n+3)，块形状0.15、n/(n+5)；Q和DA各0.40日中位数、n/(n+4)，删除DA块拟合。中心质量0.76，余下0.24为25%块平滑、缩放[0.35,0.50,0.65]的联合残差；更准确的DA仍进入所有情景，并未被当作无决策价值。', '''
center[:,0]+=n/(n+4.0)*0.40*m[0]
center[:,1]+=n/(n+4.0)*0.40*m[1]
center[:,2]+=n/(n+3.0)*(0.60*m[2]+0.20*g[2])
center[:,2]+=n/(n+5.0)*0.15*(b[:,2]-g[2])
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.75*r+0.25*br)*np.array([0.35,0.50,0.65])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.76,np.full(n,0.24/n)])
''')

add(28, '前案未接受，固定点在用。Q日均差-0.551、-2.092、-0.823均负，DA1.703、4.271、10.406均正；RT-5.619、-25.801、23.713变号而总均差-2.569。Q用0.40日中位数、n/(n+4)，DA用0.45日中位数加0.15总均值及0.12块形状、n/(n+4)；RT只0.08稳健块形状、n/(n+8)，删除未执行提案的RT水平调整。中心0.74、正负联合残差各0.13，列缩放[0.35,0.55,0.75]，由对称化降低三天RT方向偏斜；日均同向也未作全额校准。', '''
center[:,0]+=n/(n+4.0)*0.40*m[0]
center[:,1]+=n/(n+4.0)*(0.45*m[1]+0.15*g[1]+0.12*(b[:,1]-g[1]))
center[:,2]+=n/(n+8.0)*0.08*(rb[:,2]-rb[:,2].mean())
r=(e-h)*np.array([0.35,0.55,0.75])
return dict(outcomes=np.concatenate((center[None],center[None]+r,center[None]-r)),weights=np.r_[0.74,np.full(n,0.13/n),np.full(n,0.13/n)])
''')

add(29, '前案未接受，仍用固定点。DA日均差-15.145、5.274、-6.551，RT38.054、-31.979、-26.424，最近两天RT负偏但首日相反；Q均差-0.572较小。降低未执行提案的DA修正，改为0.35日中位数加0.15总均值、n/(n+5)；RT新增0.30按0.85日龄加权均值加0.15日中位数、n/(n+5)，块形状0.10、n/(n+7)。Q不平移，中心0.70和0.30加权联合残差，残差30%块平滑且缩放[0.30,0.55,0.75]；日龄权重是响应变化假设而非已证实趋势。', '''
w=0.85**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
center[:,1]+=n/(n+5.0)*(0.35*m[1]+0.15*g[1])
center[:,2]+=n/(n+5.0)*(0.30*hw[:,2].mean()+0.15*m[2])
center[:,2]+=n/(n+7.0)*0.10*(b[:,2]-g[2])
r=e-hw
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.70*r+0.30*br)*np.array([0.30,0.55,0.75])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.70,0.30*w])
''')

add(30, '前案未接受，实际固定点。Q日均差3.218、4.707、5.310均正，RT0.278、1.930、61.085的均值21.098主要来自第三日，DA均差1.221。Q用0.65日中位数加0.15总均值、n/(n+2)收缩；RT水平只0.25日中位数加0.05总均值、n/(n+6)，块形状取0.12稳健块偏差、n/(n+7)，DA不平移。残差截幅[20,100,300]重居中并缩放[0.45,0.55,0.65]，权重0.74中心、0.16小时、0.10块聚合；较未执行提案降低单日RT冲击的中心影响。', '''
center[:,0]+=n/(n+2.0)*(0.65*m[0]+0.15*g[0])
center[:,2]+=n/(n+6.0)*(0.25*m[2]+0.05*g[2])
center[:,2]+=n/(n+7.0)*0.12*(rb[:,2]-rb[:,2].mean())
r=np.clip(e-h,-np.array([20.0,100.0,300.0]),np.array([20.0,100.0,300.0]))
r-=r.mean(axis=0)
r*=np.array([0.45,0.55,0.65])
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
return dict(outcomes=np.concatenate((center[None],center[None]+r,center[None]+br)),weights=np.r_[0.74,np.full(n,0.16/n),np.full(n,0.10/n)])
''')

add(31, '前案已接受，执行DA水平加RT减DA价差校准。当前DA日均差-4.810、-6.378、-1.438均负，RT7.924、4.011、19.301均正；对应价差误差12.734、10.389、20.739均正，Q均差-0.205不稳定。保留价差参数化，DA水平为0.50日中位数加0.10总均值、n/(n+4)，价差为0.55日中位数加0.15总均值、n/(n+3)，块形状0.12、n/(n+5)。中心升至0.70，余0.30情景中Q残差0.30、DA残差0.60、价差残差0.70，RT重建为DA残差加价差残差，减弱短样本扰动。', '''
level=n/(n+4.0)*(0.50*m[1]+0.10*g[1])
spread_days=d[:,2]-d[:,1]
spread_blocks=b[:,2]-b[:,1]
spread=n/(n+3.0)*(0.55*np.median(spread_days)+0.15*spread_days.mean())
spread+=n/(n+5.0)*0.12*(spread_blocks-spread_blocks.mean())
center[:,1]+=level
center[:,2]+=level+spread
r=e-h
spread_r=r[:,:,2]-r[:,:,1]
r[:,:,0]*=0.30
r[:,:,1]*=0.60
r[:,:,2]=r[:,:,1]+0.70*spread_r
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.70,np.full(n,0.30/n)])
''')

add(32, '前案未接受，实际固定点。RT日均差14.794、10.191、33.168均正，总均差19.384；Q均差0.207、DA-0.199且日间变号，RT06—17小时块正偏较明显。增加RT水平校准至0.60日中位数加0.15总均值、n/(n+3)，块形状0.15、n/(n+5)，移除旧未执行提案的Q及DA微调。中心0.72，0.28用于25%块平滑、缩放[0.30,0.55,0.65]的同日联合残差；保留第三日较大偏差的不确定性而不按33.168全额上调。', '''
center[:,2]+=n/(n+3.0)*(0.60*m[2]+0.15*g[2])
center[:,2]+=n/(n+5.0)*0.15*(b[:,2]-g[2])
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.75*r+0.25*br)*np.array([0.30,0.55,0.65])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.72,np.full(n,0.28/n)])
''')

add(33, '前案未接受，固定点执行。DA日均差18.738、-0.023、3.388，均差7.368主要由首日抬高；RT-15.759、0.556、-6.728，Q-0.706也受第二日影响。改为DA0.30日中位数加0.05总均值、n/(n+4)，RT0.35日中位数加0.10总均值、n/(n+5)，另0.08稳健块形状、n/(n+7)，Q不动。放弃未执行提案日龄加权与较大情景质量，采用0.80中心、正负联合残差各0.10，列缩放[0.25,0.50,0.65]；中位数只减弱单日影响，三天并不能辨识长期偏置。', '''
center[:,1]+=n/(n+4.0)*(0.30*m[1]+0.05*g[1])
center[:,2]+=n/(n+5.0)*(0.35*m[2]+0.10*g[2])
center[:,2]+=n/(n+7.0)*0.08*(rb[:,2]-rb[:,2].mean())
r=(e-h)*np.array([0.25,0.50,0.65])
return dict(outcomes=np.concatenate((center[None],center[None]+r,center[None]-r)),weights=np.r_[0.80,np.full(n,0.10/n),np.full(n,0.10/n)])
''')

add(34, '前案未接受，固定点在用。RT日均差-21.338、47.419、8.290变化大，均差11.457不能代表稳定偏置；Q均差0.571、DA0.096。RT仅采用0.25日中位数、n/(n+6)，及0.10块形状、n/(n+6)的小幅修正，以有限响应00—05小时块34.982的观测。Q、DA中心不动，联合残差30%块平滑并缩放[0.30,0.60,0.70]，中心0.74、情景0.26；较未执行提案降低RT形状系数和波动放大，减少对单日47.419的依赖。', '''
center[:,2]+=n/(n+6.0)*(0.25*m[2]+0.10*(b[:,2]-g[2]))
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.70*r+0.30*br)*np.array([0.30,0.60,0.70])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.74,np.full(n,0.26/n)])
''')

add(35, '前案未接受，仍执行固定点。RT三日均差13.333、16.312、11.002较接近且均正，Q均差-0.371、DA-1.005日间不稳。采用单一RT校准点：0.70日中位数加0.20总均值、n/(n+2)收缩，辅以0.10块去均值形状、n/(n+6)，Q、DA保持原中心。相较未执行提案强化稳定RT水平并移除0.32联合残差质量及DA形状微调；RT小时RMSE94.560说明单点遗漏分布作用，这项权衡并未经收益试算验证。', '''
center[:,2]+=n/(n+2.0)*(0.70*m[2]+0.20*g[2])
center[:,2]+=n/(n+6.0)*0.10*(b[:,2]-g[2])
return dict(outcomes=center[None],weights=np.ones(1))
''')

add(36, '前案已接受，执行较弱价格校准与截幅残差。当前DA日均差-2.972、-10.035、-0.579全负，RT14.975、33.453、4.348全正但幅度不稳；Q均差0.324。DA增为0.40日中位数加0.10总均值、n/(n+4)，RT为0.45日中位数加0.10总均值及0.12块形状、n/(n+4)；Q无水平调整。残差截幅[20,100,280]再居中，并30%块平滑、缩放[0.30,0.60,0.70]，中心提升至0.72、情景0.28；减少极端逐时扰动同时保留价格偏差方向。', '''
center[:,1]+=n/(n+4.0)*(0.40*m[1]+0.10*g[1])
center[:,2]+=n/(n+4.0)*(0.45*m[2]+0.10*g[2]+0.12*(b[:,2]-g[2]))
r=np.clip(e-h,-np.array([20.0,100.0,280.0]),np.array([20.0,100.0,280.0]))
r-=r.mean(axis=0)
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.70*r+0.30*br)*np.array([0.30,0.60,0.70])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.72,np.full(n,0.28/n)])
''')

add(37, '前案已接受，执行0.80日龄加权的弱RT校准。RT日均差55.098、29.245、-1.293回落，DA6.639、1.172、0.652均正但最近很小，Q日间变号。日龄权重改为0.70，RT水平系数降到加权均值0.15、块去均值0.12，均按n/(n+7)收缩；DA改为0.20日中位数、n/(n+6)，Q不移动。联合残差40%块平滑、列缩放[0.30,0.55,0.70]，中心0.76、加权情景0.24，弱化过时高RT误差；先前接受标记不能保证这种延续能增加未来利润。', '''
w=0.70**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
bw=np.repeat(hw.reshape(4,6,3).mean(axis=1),6,axis=0)
center[:,1]+=n/(n+6.0)*0.20*m[1]
center[:,2]+=n/(n+7.0)*(0.15*hw[:,2].mean()+0.12*(bw[:,2]-hw[:,2].mean()))
r=e-hw
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.60*r+0.40*br)*np.array([0.30,0.55,0.70])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.76,0.24*w])
''')

add(38, '前案已接受，执行日龄加权的双价格校准。DA日均差15.360、0.763、0.853使均差5.658受首日主导，Q三日均负约-0.8；RT-21.003、54.727、26.217变号且18—23小时块75.428较大。Q新增0.40日中位数、n/(n+4)，DA改为0.40日中位数、n/(n+5)。采用0.85日龄权重，RT用0.35加权均值加0.10日中位数及0.12加权块形状、n/(n+5)。残差截幅[25,120,320]加权重居中，30%块平滑、缩放[0.40,0.60,0.75]，中心0.68；未将最大块误差全额外推。', '''
w=0.85**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
bw=np.repeat(hw.reshape(4,6,3).mean(axis=1),6,axis=0)
center[:,0]+=n/(n+4.0)*0.40*m[0]
center[:,1]+=n/(n+5.0)*0.40*m[1]
center[:,2]+=n/(n+5.0)*(0.35*hw[:,2].mean()+0.10*m[2]+0.12*(bw[:,2]-hw[:,2].mean()))
r=np.clip(e-hw,-np.array([25.0,120.0,320.0]),np.array([25.0,120.0,320.0]))
r-=np.sum(r*w[:,None,None],axis=0)
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.70*r+0.30*br)*np.array([0.40,0.60,0.75])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.68,0.32*w])
''')

add(39, '前案未接受，固定点执行。Q均差-0.396、RMSE1.919较小，DA均差1.509，RT日均-13.496、-10.244、-2.957负偏趋弱；前两块RT负而后两块正。采用0.75日龄权重，RT水平为0.35加权均值加0.10日中位数、n/(n+5)，块形状0.12、n/(n+7)，Q与DA中心不改。对称加权联合扰动经20%块平滑、缩放[0.20,0.55,0.70]，中心0.80及两侧各0.10；比未执行提案减弱旧负均差的控制力，仍保留DA噪声对离散出清的可能影响。', '''
w=0.75**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
center[:,2]+=n/(n+5.0)*(0.35*hw[:,2].mean()+0.10*m[2])
center[:,2]+=n/(n+7.0)*0.12*(b[:,2]-g[2])
r=e-hw
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.80*r+0.20*br)*np.array([0.20,0.55,0.70])
return dict(outcomes=np.concatenate((center[None],center[None]+r,center[None]-r)),weights=np.r_[0.80,0.10*w,0.10*w])
''')

add(40, '前案未接受，实际固定点。DA均差-0.426、RMSE6.643且日间变号；RT日均39.232、30.209、-17.357由正转负，Q-1.557、2.778、-3.341也变号。不沿用未执行提案的强RT日中位数上调，改为0.75日龄加权RT均值0.25、n/(n+6)，及0.12加权块形状、n/(n+7)。Q和DA中心保持预测，中心0.76、加权联合残差0.24，列缩放[0.40,0.35,0.70]；DA误差小只是缩小扰动幅度的依据，不表示DA对利润不重要。', '''
w=0.75**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
bw=np.repeat(hw.reshape(4,6,3).mean(axis=1),6,axis=0)
center[:,2]+=n/(n+6.0)*0.25*hw[:,2].mean()
center[:,2]+=n/(n+7.0)*0.12*(bw[:,2]-hw[:,2].mean())
r=(e-hw)*np.array([0.40,0.35,0.70])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.76,0.24*w])
''')

add(41, '前案未接受，当前固定点；未执行提案只有价格形状而无RT水平校准。RT日均差18.191、4.120、44.855全正，均差22.389，06—11小时块81.809；DA均差-2.864且日间变号，Q-0.013。RT增加0.50日中位数加0.15总均值、n/(n+3.5)收缩的水平，并以0.16稳健块形状、n/(n+5)有限调整；DA仅0.25日中位数、n/(n+5)。截幅[20,120,300]重居中的联合残差30%块平滑、缩放[0.30,0.60,0.70]，中心0.72、两侧各0.14；对称情景弱化三样本偏斜且保留RT偏差方向。', '''
center[:,1]+=n/(n+5.0)*0.25*m[1]
center[:,2]+=n/(n+3.5)*(0.50*m[2]+0.15*g[2])
center[:,2]+=n/(n+5.0)*0.16*(rb[:,2]-rb[:,2].mean())
r=np.clip(e-h,-np.array([20.0,120.0,300.0]),np.array([20.0,120.0,300.0]))
r-=r.mean(axis=0)
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.70*r+0.30*br)*np.array([0.30,0.60,0.70])
return dict(outcomes=np.concatenate((center[None],center[None]+r,center[None]-r)),weights=np.r_[0.72,np.full(n,0.14/n),np.full(n,0.14/n)])
''')

add(42, '前案未接受，固定点在用。DA日均差-5.725、-9.494、-3.636均负，Q-1.495、-1.093、-0.042负偏趋弱；RT-11.359、25.422、-66.904大幅变号，不能按总均差-17.613全额下调。DA提升为0.55日中位数加0.15总均值、n/(n+3)收缩；Q仅0.25日中位数、n/(n+6)，RT为0.25日中位数加0.05总均值、n/(n+6)，形状0.10稳健块、n/(n+7)。联合残差截幅[20,110,280]重居中，35%块平滑、缩放[0.35,0.60,0.75]，中心0.72；相较未执行提案更倚重稳定DA方向。', '''
center[:,0]+=n/(n+6.0)*0.25*m[0]
center[:,1]+=n/(n+3.0)*(0.55*m[1]+0.15*g[1])
center[:,2]+=n/(n+6.0)*(0.25*m[2]+0.05*g[2])
center[:,2]+=n/(n+7.0)*0.10*(rb[:,2]-rb[:,2].mean())
r=np.clip(e-h,-np.array([20.0,110.0,280.0]),np.array([20.0,110.0,280.0]))
r-=r.mean(axis=0)
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.65*r+0.35*br)*np.array([0.35,0.60,0.75])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.72,np.full(n,0.28/n)])
''')

add(43, '前案未接受，仍执行固定点。DA日均差7.256、21.015、21.605均正、四块14.035至22.312均正，Q1.563、2.875、1.850也均正；RT16.561、15.253、-12.394变号。DA改为0.55日中位数加0.25总均值、n/(n+2)收缩，Q为0.60日中位数加0.10总均值、n/(n+3)，RT删除未执行提案的加权水平修正，只留0.10块形状、n/(n+7)。中心0.78、联合残差0.22，列缩放[0.35,0.50,0.60]；DA方向有跨日跨块支持，仍只部分校准且不把短期抬升外推成趋势。', '''
center[:,0]+=n/(n+3.0)*(0.60*m[0]+0.10*g[0])
center[:,1]+=n/(n+2.0)*(0.55*m[1]+0.25*g[1])
center[:,2]+=n/(n+7.0)*0.10*(b[:,2]-g[2])
r=(e-h)*np.array([0.35,0.50,0.60])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.78,np.full(n,0.22/n)])
''')

add(44, '前案未接受，实际固定点。DA日均差5.847、-1.231、9.824为小正偏夹一次负值，RT-5.397、13.364、11.170，总均差6.379仍远小于RMSE119.079；Q均差-0.109。降低旧未执行提案DA水平强度，采用0.30日中位数加0.10总均值、n/(n+5)；RT增加0.25日中位数加0.15总均值及0.10块形状、n/(n+5)，Q保持预测。联合残差缩放[0.30,0.55,0.70]，质量分配0.76中心、0.16小时残差、0.08块残差，兼顾价格弱偏置与短样本时段不确定性。', '''
center[:,1]+=n/(n+5.0)*(0.30*m[1]+0.10*g[1])
center[:,2]+=n/(n+5.0)*(0.25*m[2]+0.15*g[2]+0.10*(b[:,2]-g[2]))
r=(e-h)*np.array([0.30,0.55,0.70])
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
return dict(outcomes=np.concatenate((center[None],center[None]+r,center[None]+br)),weights=np.r_[0.76,np.full(n,0.16/n),np.full(n,0.08/n)])
''')

add(45, '前案未接受，固定点执行。Q均差0.259、DA-0.110、RT3.409接近零；RT日均-17.296、3.334、24.190虽递增，但只有三点且RMSE113.692，DA也从负到正。取消旧未执行提案的DA块水平与较强RT块拟合，所有中心保持预测，仅加入联合不确定性：小时和六小时块残差各占50%，列缩放[0.30,0.60,0.70]，中心0.82、每日情景合计0.18。此案修改在分布算术而非均值上，意在让公共优化考虑小幅同日联动，不能把近零均差当作无交易误差。', '''
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.50*r+0.50*br)*np.array([0.30,0.60,0.70])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.82,np.full(n,0.18/n)])
''')

add(46, '前案未接受，实际固定点。RT日均差-9.671、-18.405、-61.854全负，四块均负但12—17小时-63.568最大；Q及DA第三日反号，总均差分别-0.755、-2.695。RT采用0.55日中位数加0.15总均值、n/(n+3)收缩，块形状0.15、n/(n+5)，比未执行提案增加负水平响应但不追随最近极负值；DA仅0.20总均值、n/(n+7)，Q不变。截幅[20,120,320]重居中的残差30%块平滑，缩放[0.35,0.60,0.70]，中心0.68、情景0.32。', '''
center[:,1]+=n/(n+7.0)*0.20*g[1]
center[:,2]+=n/(n+3.0)*(0.55*m[2]+0.15*g[2])
center[:,2]+=n/(n+5.0)*0.15*(b[:,2]-g[2])
r=np.clip(e-h,-np.array([20.0,120.0,320.0]),np.array([20.0,120.0,320.0]))
r-=r.mean(axis=0)
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.70*r+0.30*br)*np.array([0.35,0.60,0.70])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.68,np.full(n,0.32/n)])
''')

add(47, '前案未接受，固定点在用。Q日均差-16.051、-25.518、-21.646，日均比0.930、0.894、0.915但小时RMSE32.694；DA三日9.264、9.659、10.117正偏稳定、标准差5.804；RT-7.900、15.037、6.055不稳。Q改为0.45日中位数加0.35当前预测乘比例中位数偏离1，整体n/(n+2.5)收缩，并以0.10稳健块形状、n/(n+6)补充，降低未执行提案强加法幅度。DA为0.75日中位数加0.15总均值、n/(n+1.5)，RT不平移。残差截幅[60,40,120]重居中、40%块平滑，缩放[0.65,0.45,0.55]，中心0.70；Q的较大随机波动仍保留，公共容量投影不改。', '''
qr=np.median(safe_ratio(ha[:,:,0],hf[:,:,0]).mean(axis=1))
center[:,0]+=n/(n+2.5)*(0.45*m[0]+0.35*current[:,0]*(qr-1.0))
center[:,0]+=n/(n+6.0)*0.10*(rb[:,0]-rb[:,0].mean())
center[:,1]+=n/(n+1.5)*(0.75*m[1]+0.15*g[1])
r=np.clip(e-h,-np.array([60.0,40.0,120.0]),np.array([60.0,40.0,120.0]))
r-=r.mean(axis=0)
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.60*r+0.40*br)*np.array([0.65,0.45,0.55])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.70,np.full(n,0.30/n)])
''')

add(48, '前案已接受，执行DA微调与RT形状情景，Q未校准。当前Q日均差-0.822、-1.320、-2.396均负；RT29.950、14.987、-18.542转负，DA-2.914、6.203、3.633变号。Q新增0.45日中位数加0.10总均值、n/(n+4)收缩，DA简化为0.15总均值、n/(n+6)。RT采用0.80日龄权重均值0.20、n/(n+7)，及0.10加权块形状、n/(n+8)；联合残差40%块平滑、缩放[0.35,0.55,0.70]，中心提升到0.74、情景0.26。三天负Q方向可校准但RT下降不作线性外推。', '''
w=0.80**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
bw=np.repeat(hw.reshape(4,6,3).mean(axis=1),6,axis=0)
center[:,0]+=n/(n+4.0)*(0.45*m[0]+0.10*g[0])
center[:,1]+=n/(n+6.0)*0.15*g[1]
center[:,2]+=n/(n+7.0)*0.20*hw[:,2].mean()
center[:,2]+=n/(n+8.0)*0.10*(bw[:,2]-hw[:,2].mean())
r=e-hw
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.60*r+0.40*br)*np.array([0.35,0.55,0.70])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.74,0.26*w])
''')

add(49, '前案未接受，固定点执行。Q日均差0.565、0.667、0.176均正但RMSE7.428远大于偏差；DA-5.460、10.602、-7.568变号；RT-16.503、-44.237、18.690最近转正。相对未执行提案减弱RT历史负校准，改为0.70日龄加权均值0.20加0.10块形状、n/(n+7)；Q只0.15日中位数、n/(n+7)，DA中心不动。残差截幅[22,100,260]后按日龄重居中，25%块平滑、缩放[0.40,0.55,0.70]，中心0.78、加权情景0.22；最近反号不直接被当作未来正偏。', '''
w=0.70**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
center[:,0]+=n/(n+7.0)*0.15*m[0]
center[:,2]+=n/(n+7.0)*(0.20*hw[:,2].mean()+0.10*(b[:,2]-g[2]))
r=np.clip(e-hw,-np.array([22.0,100.0,260.0]),np.array([22.0,100.0,260.0]))
r-=np.sum(r*w[:,None,None],axis=0)
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.75*r+0.25*br)*np.array([0.40,0.55,0.70])
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.78,0.22*w])
''')

add(50, '前案未接受，仍执行固定点。DA日均差15.485、-4.048、-6.694，RT-1.679、4.889、-27.455均被单日影响；对应RT减DA价差误差-17.164、8.937、-20.761，Q均差-0.111。替换未执行的日龄独立价格方案为收缩价差表示：DA水平0.25日中位数、n/(n+5)，价差0.20日中位数加0.10总均值及0.10块形状、n/(n+7)；Q不动。联合残差Q乘0.30、DA乘0.55，RT重建为DA残差加0.65价差残差，再30%块平滑；中心0.74、情景0.26。价差方向也不稳定，因此强收缩且不认定这项参数化有保证收益。', '''
level=n/(n+5.0)*0.25*m[1]
spread_days=d[:,2]-d[:,1]
spread_blocks=b[:,2]-b[:,1]
spread=n/(n+7.0)*(0.20*np.median(spread_days)+0.10*spread_days.mean()+0.10*(spread_blocks-spread_blocks.mean()))
center[:,1]+=level
center[:,2]+=level+spread
r=e-h
spread_r=r[:,:,2]-r[:,:,1]
r[:,:,0]*=0.30
r[:,:,1]*=0.55
r[:,:,2]=r[:,:,1]+0.65*spread_r
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=0.70*r+0.30*br
return dict(outcomes=np.concatenate((center[None],center[None]+r)),weights=np.r_[0.74,np.full(n,0.26/n)])
''')

if __name__ == '__main__':
    assert [sid for sid, _, _ in PROPOSALS] == list(range(1, 51))
    for sid, evidence, body in PROPOSALS:
        record(BRANCH, WEEK, sid, evidence, body=body)
    print('Submitted 50 individual policies for without_attribution week 07.')
