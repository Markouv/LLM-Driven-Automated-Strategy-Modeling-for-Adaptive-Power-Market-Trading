from record_agent_proposals import amend,record
B='with_attribution'
amend(B,3,1,'负荷贡献再次占优时恢复温和联合借样','固定参考负荷15416、日前5802，短前缀负荷10868元。恢复邻时刻联合借样、当小时一半，块中心从0.4降到0.25，防止旧形状主导，报价边界保持。',[
('z=e-e.mean(0)','z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])'),('c=.4*np.repeat','c=.25*np.repeat'),('+.6*e.mean((0,1))','+.75*e.mean((0,1))'),('np.maximum(x,0),price_grid','np.maximum(x,0),np.repeat([.25,.5,.25],d)/d,price_grid')])
amend(B,3,2,'负荷大离散及双重贡献采用温和借样','固定参考负荷14194、日前7716，短前缀两类约9500元。负荷日比稳定而离散0.0444，恢复局部联合样本、当小时一半，中心与真实成本不变。',[
('z=e-e.mean(0)','z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])'),('np.maximum(x,0),price_grid','np.maximum(x,0),np.repeat([.25,.5,.25],d)/d,price_grid')])
amend(B,3,3,'负荷剩余损失占优时恢复有限借样','固定参考负荷9306、日前3308，短前缀负荷5065元。保留等日权重与块中心，邻时刻各四分之一、原小时一半以稳定负荷考核分布。',[
('z=e-e.mean(0)','z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])'),('np.maximum(x,0),w,price_grid','np.maximum(x,0),np.concatenate([.25*w,.5*w,.25*w]),price_grid')])
amend(B,3,4,'持续负荷高估对应较大经济贡献','固定参考负荷20280、日前4927，短前缀负荷12897元，实际超额5367元。保持局部分布，负荷中心温和近期跟踪下降日比，不提高罚系数。',[
('u=(e-e.mean(0)).reshape','c[:,0]=np.average(e[:,:,0].mean(1),weights=np.arange(1,d+1))\n    u=(e-e.mean(0)).reshape')])
amend(B,3,5,'负荷贡献主导下稳健中心与借样','固定参考负荷17218、日前6304、中长期734元；保留三变量联合扰动。负荷中间日异常只影响分布不全额移动中心，恢复局部借样、当小时一半。',[
('z=e-e.mean(0)','z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])'),('u=(e-e.mean(0)).reshape','c[:,0]=np.median(e[:,:,0].mean(1))\n    u=(e-e.mean(0)).reshape'),('np.maximum(x,0),price_grid','np.maximum(x,0),np.repeat([.25,.5,.25],d)/d,price_grid')])
amend(B,3,6,'日前贡献显著时撤销跨时段混合','固定参考日前14425超过负荷12101，短前缀日前19241元。保留当小时联合日块以避免价差时段平滑，原块中心、边界报价和真实罚项保持。',[('z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])','z=e-e.mean(0)')])
amend(B,3,7,'负荷贡献主导与新偏差下移共同处理','固定参考负荷12840、日前2270，短前缀负荷5391元。恢复局部联合借样并以近期负荷中心处理比率下降，当小时样本一半。',[
('z=e-e.mean(0)','z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])'),('u=(e-e.mean(0)).reshape','c[:,0]=np.average(e[:,:,0].mean(1),weights=np.arange(1,d+1))\n    u=(e-e.mean(0)).reshape'),('np.maximum(x,0),price_grid','np.maximum(x,0),np.repeat([.25,.5,.25],d)/d,price_grid')])
amend(B,3,8,'两类贡献接近时减少借样权重','固定参考负荷15040、日前14861，短前缀两者接近。局部样本继续保留，但当小时权重提高到一半，避免只按负荷贡献忽略日前结构。',[('np.maximum(x,0),price_grid','np.maximum(x,0),np.repeat([.25,.5,.25],d)/d,price_grid')])
record(B,3,9,'负荷贡献占优且存在分时低估','固定参考负荷11772、日前6058，短前缀负荷8891元。保留已有块中心和边界报价，新增温和局部联合样本稳定负荷考核；中长期负贡献不用于删除误差。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0]
c=.3*np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)+.7*e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[:,0])
return expected_two_price(current,upper,np.maximum(x,0),np.repeat([.25,.5,.25],d)/d,price_grid=[0.,2000.])
''')
record(B,3,10,'负荷为主但不利用负日前贡献保留错误','固定参考负荷10647、日前2190，短前缀日前-1544是有符号交互抵消。负荷与价格日中心均持续下移，温和近期校准，局部联合样本当小时一半，不把负贡献当成未来利润保证。', '''
d=len(hf);w=np.arange(1,d+1,dtype=float);w/=w.sum();e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0];c=(e.mean(1)*w[:,None]).sum(0)
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[0])
return expected_two_price(current,upper,np.maximum(x,0),np.concatenate([.25*w,.5*w,.25*w]),price_grid=[0.,2000.])
''')
amend(B,3,11,'日前主导且首末块高估的中心校准','固定参考日前19477高于负荷12995，短前缀日前16288元。价格中心改六小时块收缩，负荷原下降趋势消失恢复总体中心，原小时联合关系保持。',[
('c=.2*e.mean(0)+.8*e.mean((0,1))','c=.3*np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)+.7*e.mean((0,1))'),('c[:,0]=np.average(e[:,:,0].mean(1),weights=np.arange(1,d+1))','c[:,0]=e[:,:,0].mean()')])
amend(B,3,12,'负荷重新主导时恢复有限借样','固定参考负荷13367、日前4558，短前缀负荷10100元。恢复邻时刻联合样本、当小时一半，保留上周减弱后的块中心和边界报价。',[
('z=e-e.mean(0)','z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])'),('np.maximum(x,0),price_grid','np.maximum(x,0),np.repeat([.25,.5,.25],d)/d,price_grid')])
amend(B,3,13,'负荷形状弱但分布损失仍重要','固定参考负荷15746、日前6169，短前缀负荷10455元；负荷块均值近零不代表无风险。负荷中心合并、局部样本当小时一半，价格中心保持。',[
('u=(e-e.mean(0)).reshape','c[:,0]=e[:,:,0].mean()\n    u=(e-e.mean(0)).reshape'),('np.maximum(x,0),price_grid','np.maximum(x,0),np.repeat([.25,.5,.25],d)/d,price_grid')])
amend(B,3,14,'负荷贡献主导时校准新的中心下移','固定参考负荷14041、日前2458，短前缀负荷9163元且双侧触发。负荷首日比偏高、随后回落，中心改温和近期均值，保留已有局部分布权重。',[
('c=e.mean((0,1));c[2]','c=e.mean((0,1));c[0]=np.average(e[:,:,0].mean(1),weights=np.arange(1,d+1));c[2]')])
amend(B,3,15,'负荷与日前剩余贡献均保留','固定参考负荷17062、日前6432，短前缀两者更接近。继续局部分布但当小时占一半，减少借样对价格结构的影响，不因超额实际成本320元就删掉负荷风险。',[('np.maximum(x,0),price_grid','np.maximum(x,0),np.repeat([.25,.5,.25],d)/d,price_grid')])
amend(B,3,16,'日前经济贡献较高且偏差持续下移','固定参考日前19851、负荷13526，短前缀日前19173元。价格全日中心采用近期均值，保留原块修正与当小时联合日样本，不外推趋势。',[
('e.mean((0,1))','np.average(e.mean(1),axis=0,weights=np.arange(1,d+1))')])
record(B,3,17,'负荷考核贡献显著时改进局部分布','固定参考负荷22236、日前3349，短前缀负荷14772元且超额5360元。沿用边界报价，新增负荷及价格块收缩中心、温和局部联合借样，当小时占一半。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0]
c=.3*np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)+.7*e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[:,0])
return expected_two_price(current,upper,np.maximum(x,0),np.repeat([.25,.5,.25],d)/d,price_grid=[0.,2000.])
''')
amend(B,3,18,'两类剩余贡献接近时仅修正不稳定中心','固定参考负荷13321、日前7255，短前缀两者约8000元。负荷第一日高估校正幅度异常，近期中心改日中位，完整残差及原小时联合分布保持。',[
('np.average(r.mean(1),weights=np.arange(1,len(hf)+1))','np.median(r.mean(1))')])
amend(B,3,19,'日前主导损失保留时段形状','固定参考日前18245显著高于负荷9402，短前缀日前14940元。首块高估12.4元，块中心由0.25增至0.35，原小时联合关系及真实成本不变。',[
('c=.25*np.repeat','c=.35*np.repeat'),('+.75*e.mean((0,1))','+.65*e.mean((0,1))')])
amend(B,3,20,'负荷主导下兼顾新增日前末块偏差','固定参考负荷18046、日前2883，短前缀日前仍有7091元。保留局部考核分布及原小时一半权重，只对末块低估明显的价格增加0.15块中心修正。',[
('u=(e-e.mean(0)).reshape','c[:,2]+=.15*(np.repeat(e[:,:,2].reshape(d,4,6).mean((0,2)),6)-e[:,:,2].mean())\n    u=(e-e.mean(0)).reshape')])
