from record_agent_proposals import amend,record
B='with_attribution'
amend(B,3,21,'负荷剩余贡献主导时提高原小时证据权重','固定参考负荷15421、日前8828，短前缀负荷9457而日前2112元。继续局部分布，但当小时样本占一半，减少邻时段平稳假设，不跟随日价格均值反转。',[('np.maximum(x,0),price_grid','np.maximum(x,0),np.repeat([.25,.5,.25],d)/d,price_grid')])
amend(B,3,22,'两类剩余贡献接近时简化弱中心','固定参考负荷11023、日前6436，短前缀两者约9000。负荷和价格块均值不强，块中心0.25减到0.15，保留原小时联合分布。',[
('c=.25*np.repeat','c=.15*np.repeat'),('+.75*e.mean((0,1))','+.85*e.mean((0,1))')])
amend(B,3,23,'负荷占优但旧半日中心证据减弱','固定参考负荷10433、日前3722，短前缀负荷6205元。保持局部联合分布和原小时一半权重，半日中心从0.4减至0.25，减少旧形状影响。',[
('c=.4*np.repeat','c=.25*np.repeat'),('+.6*e.mean((0,1))','+.75*e.mean((0,1))')])
amend(B,3,24,'负荷贡献及实际超额损失支持分布改进','固定参考负荷16845、日前5460，短前缀负荷12226元，实际超额6708元。恢复局部借样、当小时一半，并对负荷下降日比用温和近期中心。',[
('z=e-e.mean(0)','z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])'),('u=(e-e.mean(0)).reshape','c[:,0]=np.average(e[:,:,0].mean(1),weights=np.arange(1,d+1))\n    u=(e-e.mean(0)).reshape'),('np.maximum(x,0),price_grid','np.maximum(x,0),np.repeat([.25,.5,.25],d)/d,price_grid')])
amend(B,3,25,'日前剩余贡献较高时保留原小时关系','固定参考负荷12661、日前10747，但短前缀日前11988大于负荷6684元。撤销跨小时混合，负荷日比下降用近期中心，原价格块收缩及边界报价保持。',[
('z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])','z=e-e.mean(0)'),('np.repeat([.25,.5,.25],d)/d','np.ones(d)/d'),('np.median(e[:,:,0].mean(1))','np.average(e[:,:,0].mean(1),weights=np.arange(1,d+1))')])
amend(B,3,26,'负荷主导时防止单日异常移动中心','固定参考负荷16351、日前6838，短前缀负荷10848。负荷只有中间日大幅高估，近期中心改日中位；全部局部残差仍保留，不删除极端风险。',[
('c[0]=np.average(e[:,:,0].mean(1),weights=np.arange(1,d+1))','c[0]=np.median(e[:,:,0].mean(1))')])
record(B,3,27,'负荷主导与持续高估的分布修正','固定参考负荷19734、日前2386，短前缀负荷12778元，实际超额6384元。保留边界报价，新增温和局部联合借样及近期负荷中心，不靠追加罚项限制量。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0];c=.25*e.mean(0)+.75*e.mean((0,1));c[:,0]=np.average(e[:,:,0].mean(1),weights=np.arange(1,d+1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[:,0])
return expected_two_price(current,upper,np.maximum(x,0),np.repeat([.25,.5,.25],d)/d,price_grid=[0.,2000.])
''')
amend(B,3,28,'负荷贡献主导时跟踪新的偏差下降','固定参考负荷13763、日前3643，短前缀负荷6643元。负荷三日日比下降，恢复温和日时间权重，同时当小时残差一半以减少跨时段平滑。',[
('w=np.ones(d,dtype=float)','w=np.arange(1,d+1,dtype=float)'),('np.tile(w/3,3)','np.concatenate([.25*w,.5*w,.25*w])')])
amend(B,3,29,'负荷重新主导后恢复温和借样','固定参考负荷14376、日前1859，短前缀负荷9308、日前701元。恢复邻时刻联合分布、当小时一半；价格块全为高估，块中心从0.4降至0.25。',[
('z=e-e.mean(0)','z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])'),('c=.4*np.repeat','c=.25*np.repeat'),('+.6*e.mean((0,1))','+.75*e.mean((0,1))'),('np.maximum(x,0),price_grid','np.maximum(x,0),np.repeat([.25,.5,.25],d)/d,price_grid')])
amend(B,3,30,'日前剩余贡献更高时取消平移样本','固定参考两类贡献约1万元，短前缀日前10161而负荷4322元。取消跨小时平移、保留原小时联合日样本；不因负曲线10228元直接加罚。',[
('z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])','z=e-e.mean(0)'),('np.repeat([.25,.5,.25],d)/d','np.ones(d)/d')])
amend(B,3,31,'负荷贡献稳定时减少额外借样','固定参考负荷14554、日前1437，短前缀负荷9025元。保留联合局部分布但当小时权重从0.5增至0.6，降低跨时段平稳假设，不追逐货币贡献较小的价格块变化。',[('np.repeat([.25,.5,.25],d)/d','np.repeat([.2,.6,.2],d)/d')])
amend(B,3,32,'负荷中心持续上移的校准','固定参考负荷12133、日前7188，短前缀负荷8921元。负荷日比0.9933至1.0101持续上升，中心温和近期跟踪，保留原小时联合关系。',[
('c=e.mean((0,1))','c=e.mean((0,1));c[0]=np.average(e[:,:,0].mean(1),weights=np.arange(1,d+1))')])
amend(B,3,33,'负荷高估扩大时更新校准中心','固定参考负荷17332、日前3605，短前缀负荷9692元，超额3220元。负荷日比逐渐下降，中心由均值改温和近期均值，局部分布权重不变。',[
('c[0]=e[:,:,0].mean()','c[0]=np.average(e[:,:,0].mean(1),weights=np.arange(1,d+1))')])
amend(B,3,34,'负荷贡献主导时恢复有限局部样本','固定参考负荷12448、日前2798，短前缀负荷9443元。恢复邻时刻联合借样、当小时一半；日前日均反复变号，定位中心改均值而非偏正中位数。',[
('z=e-e.mean(0)','z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])'),('c[2]=np.median(e[:,:,2].mean(1))','c[2]=e[:,:,2].mean()'),('np.maximum(x,0),price_grid','np.maximum(x,0),np.repeat([.25,.5,.25],d)/d,price_grid')])
amend(B,3,35,'高负荷贡献下修正有限样本残差尺度','固定参考负荷18854、日前2237，短前缀负荷14127元。小时残差减样本均值后离散会偏小；在日误差近似稳定假设下按样本数修正尺度，保留联合方向与现有权重，不另加风险罚项。',[
('u=(e-e.mean(0)).reshape','u=((e-e.mean(0))*np.sqrt(d/max(d-1,1))).reshape')])
