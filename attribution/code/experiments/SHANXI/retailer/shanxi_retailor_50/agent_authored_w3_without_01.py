from record_agent_proposals import amend,record
B='without_attribution'
amend(B,3,1,'减弱已经变化的时段中心','日前日均-11.08、12.97、-2.15互相抵消，块形状也不同于上周。中心块权重由0.3降至0.2，保持联合分布和边界报价，不把市场利润下降当策略损失。',[
('center=.3*np.repeat','center=.2*np.repeat'),('+.7*e.mean((0,1))','+.8*e.mean((0,1))')])
record(B,3,2,'大负荷离散下扩充局部联合样本','负荷日比稳定约1.0075但比例标准差0.0444，均值校准不能表达波动。沿用合并中心和边界报价，新增邻小时联合残差、当小时占一半，缓解每小时样本过少。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0];c=e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[0])
return expected_two_price(current,upper,np.maximum(x,0),np.repeat([.25,.5,.25],d)/d,price_grid=[0.,2000.])
''')
amend(B,3,3,'弱负荷小时偏差下加强总体收缩','负荷后两日比率近1，各块误差不足1MW；日前第二块高估8.6元。小时中心权重从0.3降到0.2，保持联合样本，不再增加结构复杂度。',[
('(.3*em+.7*em.mean(0))','(.2*em+.8*em.mean(0))'),('(.3*rm+.7*rm.mean())','(.2*rm+.8*rm.mean())')])
amend(B,3,4,'持续价格高估并跟踪负荷下移','日前三天均高估约9.3元，末块25.5元；负荷日比单向下降且超额6531元。保持价格块中心，负荷中心改温和近期均值，不改变真实罚项。',[
('r-r.mean(0)+r.mean()','r-r.mean(0)+np.average(r.mean(1),weights=np.arange(1,d+1))')])
amend(B,3,5,'中间异常负荷日的稳健中心','负荷日比1.0050、0.9891、1.0020，第二日异常，日前两日高估。负荷均值中心改日中位，完整残差仍保留异常日，防止删除风险样本。',[('rc=r.mean()','rc=np.median(r.mean(1))')])
amend(B,3,6,'负荷末时段高估需要局部中心','负荷日比均近1但末块高估3.7MW，日前末块低估12.2元。给负荷新增0.3块中心收缩，保留现有联合分布和边界报价。',[
('r-r.mean(0)+r.mean()','r-r.mean(0)+.3*np.repeat(r.reshape(d,4,6).mean((0,2)),6)+.7*r.mean()')])
amend(B,3,7,'负荷偏差近期下移的中心更新','负荷日比1.0123、1.0066、0.9891下降，日前块偏差较均匀。负荷中心增加近期权重但不外推斜率，保留小时形状和原目标。',[
('.25*r.mean(0)+.75*r.mean()','.25*r.mean(0)+.75*np.average(r.mean(1),weights=np.arange(1,d+1))')])
amend(B,3,8,'负荷时段抵消下增加部分块校准','负荷首三块正负交替、末块高估2.4MW，日均抵消；日前标准差35.19。只新增负荷块中心0.25权重，维持完整价格离散。',[
('r-r.mean(0)+r.mean()','r-r.mean(0)+.25*np.repeat(r.reshape(len(hf),4,6).mean((0,2)),6)+.75*r.mean()')])
amend(B,3,9,'持续低估负荷且存在时段形状','负荷三天低估，第二和末块约2.5至3MW，价格块方向反复。新增负荷块中心部分校准，不根据负曲线9658元单独提高罚系数。',[
('r-r.mean(0)+r.mean()','r-r.mean(0)+.3*np.repeat(r.reshape(d,4,6).mean((0,2)),6)+.7*r.mean()')])
amend(B,3,10,'负荷与日前中心共同近期更新','负荷日比1.0155降至1.0002，日前日均16.38降至-7.84。两者中心改温和近期均值而不外推斜率，保留日块和边界报价。',[
('c[2]*=1.','c[2]=np.average(e[:,:,2].mean(1),weights=np.arange(1,len(hf)+1))'),('np.median(r.mean(1))','np.average(r.mean(1),weights=np.arange(1,len(hf)+1))')])
amend(B,3,11,'取消旧负荷趋势并校准日前首末块','负荷日比均接近1且没有上周下降趋势；日前首末块高估约13元。负荷恢复等日均值，价格中心改块收缩，不将日利润变化解释成原因。',[
('np.average(r.mean(1),weights=np.arange(1,d+1))','r.mean()'),('(.2*e.mean(0)+.8*e.mean((0,1)))','(.3*np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)+.7*e.mean((0,1)))')])
amend(B,3,12,'日前首末块反向偏差新增分时校准','日前首块低估14.3、末块高估9.3元，整体中心会抵消。新增0.35日前块中心，负荷原有0.25块中心和联合误差保留。',[
('x[:,:,0]=current[None,:,0]','x[:,:,2]+=.35*(np.repeat(e[:,:,2].reshape(d,4,6).mean((0,2)),6)-e[:,:,2].mean())\n    x[:,:,0]=current[None,:,0]')])
amend(B,3,13,'负荷形状消失时简化估计','负荷四块偏差不超过0.3MW，原块中心不再有充分证据。改全日比例中心，保留联合分布应对日前标准差29.09。',[('.25*rc+.75*r.mean()','r.mean()')])
amend(B,3,14,'价格日趋势弱而时段误差更明显','日前日均仅2.37至-1.39元，第二末块却-10.8与16.3元。价格中心增加0.3六小时块成分，保留原近期日中心及联合样本。',[
('ec=(e.mean(1)*w[:,None]).sum(0)','ec=.3*np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)+.7*(e.mean(1)*w[:,None]).sum(0)')])
record(B,3,15,'持续负荷高估与较大离散共同处理','负荷三天均高估、比例标准差0.0403，实际超额虽仅563元也不能据此删去误差风险。保持总体校准，新增温和邻时刻联合借样，当小时权重一半，原成本不变。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0];c=e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[0])
return expected_two_price(current,upper,np.maximum(x,0),np.repeat([.25,.5,.25],d)/d,price_grid=[0.,2000.])
''')
