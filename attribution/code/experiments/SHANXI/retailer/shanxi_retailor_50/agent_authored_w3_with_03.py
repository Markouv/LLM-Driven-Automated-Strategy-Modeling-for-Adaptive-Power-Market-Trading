from record_agent_proposals import amend,record
B='with_attribution'
record(B,3,36,'负荷贡献占优且新偏差连续下移','固定参考负荷15350、日前6979，短前缀负荷9525元。负荷日比1.0047至0.9832下降，温和近期中心配合局部联合借样，当小时一半，边界报价不变。', '''
d=len(hf);w=np.arange(1,d+1,dtype=float);w/=w.sum();e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0];c=(e.mean(1)*w[:,None]).sum(0)
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[0])
return expected_two_price(current,upper,np.maximum(x,0),np.concatenate([.25*w,.5*w,.25*w]),price_grid=[0.,2000.])
''')
amend(B,3,37,'负荷贡献持续而旧价格强形状减弱','固定参考负荷16458、日前4449，短前缀负荷10972元。保留局部分布，但块中心由0.4降至0.25，避免继续追踪上周首末高估形状。',[
('c=.4*np.repeat','c=.25*np.repeat'),('+.6*e.mean((0,1))','+.75*e.mean((0,1))')])
amend(B,3,38,'两类剩余贡献接近时稳定中心与借样','固定参考负荷15969、日前9206，短前缀两者约9400。负荷不再连续下降，中心改日中位；局部样本当小时一半，兼顾价格结构。',[
('c[0]=np.average(e[:,:,0].mean(1),weights=np.arange(1,d+1))','c[0]=np.median(e[:,:,0].mean(1))'),('np.maximum(x,0),price_grid','np.maximum(x,0),np.repeat([.25,.5,.25],d)/d,price_grid')])
amend(B,3,39,'厚尾数据中日前损失主导的结构选择','固定参考日前22037高于负荷17081，短前缀日前19542元。撤销跨小时价格混合，改六小时块中心；负荷极端日仍保留在残差中、中心用日中位，不按波动最大变量盲目增加风险。',[
('c=.4*np.repeat(e.reshape(d,2,12,3).mean((0,2)),12,axis=0)+.6*e.mean((0,1))','c=.3*np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)+.7*e.mean((0,1))'),
('c[:,0]=np.average(e[:,:,0].mean(1),weights=np.arange(1,d+1))','c[:,0]=np.median(e[:,:,0].mean(1))'),('z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])','z=e-e.mean(0)')])
amend(B,3,40,'日前剩余贡献较大时保留原小时关系','固定参考负荷16013、日前14253，短前缀日前15975元。保持原小时联合关系，负荷新的持续下移仅以温和递增权重更新中心，不重新混合价差时段。',[('w=np.ones(d,dtype=float)','w=np.arange(1,d+1,dtype=float)')])
amend(B,3,41,'负荷中心回落而价格贡献较低','固定参考负荷11736、日前2312，短前缀负荷4070元。负荷日比逐渐接近1，中心改温和近期均值；价格块较弱，块权重0.3减到0.15，局部分布保留。',[
('c=.3*np.repeat','c=.15*np.repeat'),('+.7*e.mean((0,1))','+.85*e.mean((0,1))'),('u=(e-e.mean(0)).reshape','c[:,0]=np.average(e[:,:,0].mean(1),weights=np.arange(1,d+1))\n    u=(e-e.mean(0)).reshape')])
amend(B,3,42,'日前中心下降与双重剩余贡献处理','固定参考负荷13199、日前7730，短前缀两类接近。价格日偏差持续下降，以近期均值更新；局部借样当小时一半，保留负荷分布同时减少价差平滑。',[
('c=e.mean((0,1))','c=e.mean((0,1));c[2]=np.average(e[:,:,2].mean(1),weights=np.arange(1,d+1))'),('np.maximum(x,0),price_grid','np.maximum(x,0),np.repeat([.25,.5,.25],d)/d,price_grid')])
amend(B,3,43,'主导负荷贡献下修正样本离散缩小','固定参考负荷16845、日前4879，短前缀负荷9721元。负荷日均近稳定但离散较大，小时残差去均值后采用有限样本尺度修正，联合方向和真实罚项保持。',[
('u=(e-e.mean(0)).reshape','u=((e-e.mean(0))*np.sqrt(d/max(d-1,1))).reshape')])
amend(B,3,44,'负荷贡献占优时恢复有限联合借样','固定参考负荷14394、日前6357，短前缀负荷10830元。恢复局部联合样本、当小时一半；日前块相反偏差明显，块中心0.2增至0.3，边界报价保持。',[
('z=e-e.mean(0)','z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])'),('c=.2*np.repeat','c=.3*np.repeat'),('+.8*e.mean((0,1))','+.7*e.mean((0,1))'),('np.maximum(x,0),price_grid','np.maximum(x,0),np.repeat([.25,.5,.25],d)/d,price_grid')])
amend(B,3,45,'两类贡献接近时只稳健处理日前中心','固定参考负荷11821、日前6416，短前缀两者较接近。日前只有首日高估10.92元，中心改日中位，完整联合残差仍保留异常日，不再扩展结构。',[
('c=e.mean((0,1))','c=e.mean((0,1));c[2]=np.median(e[:,:,2].mean(1))')])
amend(B,3,46,'两类剩余贡献接近时修正日前块偏差','短前缀负荷6868、日前6582元，不能只看固定参考负荷较大。日前第三块高估11.2元，新增0.3块中心，保留原小时联合关系。',[
('x[:,:,0]=current[None,:,0]','x[:,:,2]+=.3*(np.repeat(e[:,:,2].reshape(d,4,6).mean((0,2)),6)-e[:,:,2].mean())\n    x[:,:,0]=current[None,:,0]')])
amend(B,3,47,'负荷贡献主导但单日跳变不全额外推','固定参考负荷10659、日前2647，短前缀负荷7514元。第三日负荷比跳至1.0278，中心改日中位但保留全部局部残差，避免把有符号贡献当确定方向。',[
('c[0]=(e[:,:,0].mean(1)*w).sum()','c[0]=np.median(e[:,:,0].mean(1))')])
amend(B,3,48,'两类剩余贡献相近时简化失效形状','短前缀负荷9007、日前9199元，原小时联合关系继续保留。负荷四块偏差均小，删除已失效半日中心，价格已有块校准保持。',[
('.3*np.repeat(r.reshape(d,2,12).mean((0,2)),12)+.7*r.mean()','r.mean()')])
amend(B,3,49,'负荷贡献主导时恢复温和局部分布','固定参考负荷11598、日前3533，短前缀负荷9293元。恢复邻时刻联合借样、当小时一半，现有近期负荷中心继续跟踪新上升日比，块形状权重降低。',[
('z=e-e.mean(0)','z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])'),('c=.3*np.repeat','c=.15*np.repeat'),('+.7*e.mean((0,1))','+.85*e.mean((0,1))'),('np.maximum(x,0),price_grid','np.maximum(x,0),np.repeat([.25,.5,.25],d)/d,price_grid')])
amend(B,3,50,'日前贡献较高但均值稳定时简化中心','固定参考日前13565与负荷13156接近，短前缀日前14173元更高。保持原小时联合日样本，稳定小幅高估用合并中心为主，块权重0.3降至0.15。',[
('c=.3*np.repeat','c=.15*np.repeat'),('+.7*e.mean((0,1))','+.85*e.mean((0,1))')])
