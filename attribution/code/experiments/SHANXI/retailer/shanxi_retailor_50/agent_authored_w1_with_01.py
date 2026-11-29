from record_agent_proposals import record
B='with_attribution'
record(B,1,1,'负荷考核分布优先与报价结构简化','负荷贡献18531元，其中超额项17559元，日前仅3401元；不是继续降低所有申报量。借邻小时联合残差增强负荷考核分布估计。两段报价采用0或2000，避免用三天中长期微小误差拟合价格阈值；该简化需历史验收。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0];c=.25*e.mean(0)+.75*e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3)
z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[:,0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,2,'超额损失与日前方向误差共同处理','负荷贡献21411、日前9386元；负荷超额20813元，三天均高估。使用全日比例中心并扩充局部联合样本，日前稳定偏差完整校准。中长期固定模型归因为0不等于新报价下零影响，先用边界两价避免细阈值。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0];c=e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,3,'主导负荷超额损失的局部分布校准','负荷贡献21454、日前1639元，超额触发37小时。负荷高估随日扩大；先对近期中心加权，再用邻时段联合残差稳定考核分布，不把0.55曲线触发值变成硬上限。', '''
d=len(hf);w=np.arange(1,d+1,dtype=float);w/=w.sum();e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0]
c=.3*e.mean(0)+.7*e.mean((0,1));c[:,0]=(e[:,:,0].mean(1)*w).sum()
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[:,0])
return expected_two_price(current,upper,np.maximum(x,0),np.tile(w/3,3),price_grid=[0.,2000.])
''')
record(B,1,4,'双变量损失下保持完整联合分布','负荷12625元、日前6109元，两者都有实质贡献。负荷均值低估但仍有超额损失10510元，说明不能仅上调点预测。局部联合样本和完整日前中心共同进入真实成本。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0];c=e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,5,'负荷双侧考核分布而非统一压量','负荷贡献17325元，含缺额2467和超额14900元，日前2519元。两侧都有损失，不能只减少电量。用稳健日中心与局部联合残差估计，报价只比较清晰的边界成交状态。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0];c=np.median(e.mean(1),axis=0)
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,6,'负荷超额主导并兼顾末时段日前偏差','负荷18683元、日前6805元；负荷贡献几乎都来自超额考核。局部联合样本扩大负荷分布估计，日前末块19元偏差以半权重校准，原考核系数保持。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0]
c=.5*np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)+.5*e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[:,0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,7,'高估负荷的边界分布修正','负荷22778元、日前8103元，超额34小时且负荷高估。利用六小时块内邻时刻联合残差，不追踪精细中长期报价阈值；价格校正保留上午高估证据。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0]
c=.35*np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)+.65*e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[:,0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,8,'负荷尾部与日前偶发偏差分开估计','负荷16108元、日前6910元。负荷均值近0仍有14399元超额可改善额，保留分布很重要；日前首日异常不外推，取中位日中心。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0];c=e.mean((0,1));c[2]=np.median(e[:,:,2].mean(1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,9,'日前主导损失下保持价差方向分布','日前贡献18637元超过负荷14562元，不能照搬只关注负荷。保留当小时联合日误差与完整价格离散，小时中心向全日收缩；价格只取边界防止小样本中长期阈值过拟合。', '''
e=ha-hf;r=ha[:,:,0]/hf[:,:,0];c=.2*e.mean(0)+.8*e.mean((0,1))
x=current[None]+e-e.mean(0)+c;x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,10,'缺额与超额同时存在的联合校准','负荷12249元、日前8926元；缺额15小时，不能为降低超额统一减量。稳健负荷中心、日前弱均值收缩加完整联合误差，直接优化原结算。', '''
e=ha-hf;r=ha[:,:,0]/hf[:,:,0];c=e.mean((0,1));c[2]*=.5
x=current[None]+e-e.mean(0)+c;x[:,:,0]=current[None,:,0]*(r-r.mean(0)+np.median(r.mean(1)))
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,11,'超额贡献下增强局部分布而不增加罚系数','负荷17770元、日前8317元，超额贡献16308元。邻小时联合残差改善负荷考核分布，同时保留日前误差的成本作用。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0];c=.2*e.mean(0)+.8*e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[:,0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,12,'负荷形状误差主导的考核分布校准','负荷17455元、日前3063元，负荷超额15678元。负荷时段偏差正负相抵，保留块中心并借邻小时联合样本，报价采用边界状态。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0]
c=.4*np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)+.6*e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[:,0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,13,'负荷超额主导而非最大原始误差主导','日前标准差49.52但其货币贡献6013，负荷23992元且超额33小时。优先负荷块中心与局部联合分布，日前仍保留扰动，不把高误差直接转成额外CVaR。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0]
c=.5*np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)+.5*e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[:,0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,14,'负荷考核分布优先于日前趋势外推','负荷19614元、日前2485元，负荷超额18853元。优先局部联合样本平滑负荷分布；日前日均下降只做温和近期中心，不引入趋势预测。', '''
d=len(hf);w=np.arange(1,d+1,dtype=float);w/=w.sum();e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0]
c=e.mean((0,1));c[2]=(e[:,:,2].mean(1)*w).sum()
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,15,'负荷超额与日前方向损失联合处理','负荷18752元、日前7227元；负荷日均变号不宜确定性压量。用稳健日中心与局部联合残差，在原真实成本下决定量和成交段数。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0];c=e.mean((0,1));c[0]=np.median(e[:,:,0].mean(1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
