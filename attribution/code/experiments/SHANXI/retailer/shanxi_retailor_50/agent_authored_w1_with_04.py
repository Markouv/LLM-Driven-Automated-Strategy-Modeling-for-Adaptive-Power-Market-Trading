from record_agent_proposals import record
B='with_attribution'
record(B,1,36,'负荷与日前双重变化的联合更新','负荷14604、日前9083元，双侧考核存在。保留当小时联合日块，以递增权重更新中心，不从三天走势外推；边界两价减少不稳定中长期阈值。', '''
d=len(hf);w=np.arange(1,d+1,dtype=float);w/=w.sum();e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+(e.mean(1)*w[:,None]).sum(0)
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+(r.mean(1)*w).sum())
return expected_two_price(current,upper,np.maximum(x,0),w,price_grid=[0.,2000.])
''')
record(B,1,37,'负荷超额及双侧触发的局部分布','负荷18499、日前6277元，缺额12小时、超额27小时。用联合邻时刻样本估计两侧风险，保留末时段日前高估，原罚系数不变。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0]
c=.3*np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)+.7*e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[:,0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,38,'负荷超额主导并保留日前方向不确定性','负荷23902、日前10554元。保留负荷联合局部尾部，日前首日偏差用日中心中位数约束，避免把异常日均值当成持续变化。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0];c=e.mean((0,1));c[2]=np.median(e[:,:,2].mean(1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,39,'不能把负荷低估等同于统一增量','负荷14832元，其中缺额2972、超额12974元；日前7765元。采用半日中心和局部联合残差，让真实成本平衡两侧损失，不设置单向量偏置。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0]
c=.4*np.repeat(e.reshape(d,2,12,3).mean((0,2)),12,axis=0)+.6*e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[:,0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,40,'近期负荷高估对应超额风险','负荷23246、日前4679元，负荷超额22638元。负荷近期中心结合局部联合样本，价格中心不跟随不稳定趋势，边界报价避免阈值拟合。', '''
d=len(hf);w=np.arange(1,d+1,dtype=float);w/=w.sum();e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0]
c=e.mean((0,1));c[0]=(e[:,:,0].mean(1)*w).sum()
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,41,'在统一联合市场中处理两类损失','负荷13822、日前5844元，超额12023元。整体中心加局部联合样本，收益及惩罚使用同一预测市场，不另造低收益价与高风险价。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0];c=e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,42,'波动负荷的双侧考核校准','负荷19334、日前9354元，缺额10小时、超额30小时。稳健日中心和邻时刻联合残差处理尾部，不让第二日负荷异常主导中心估计。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0];c=np.median(e.mean(1),axis=0)
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,43,'负荷超额贡献优先的联合校准','负荷22215、日前3836元，超额21782元。块中心校正负荷形状、局部联合借样改善考核分布，日前误差也保留但不据MAE额外惩罚。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0]
c=.3*np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)+.7*e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[:,0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,44,'高方差负荷的考核分布估计','负荷25533、日前6377元，超额24565元。保留负荷第三块高估、扩大局部联合样本，避免以价格标准差主导风险配置。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0]
c=.3*np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)+.7*e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[:,0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,45,'负荷均值小但考核损失大的处理','负荷19794、日前2316元，超额19031元。日均负荷误差相抵不能替代分布校准，使用合并中心和邻时刻联合样本，保持真实成本。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0];c=e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,46,'日前贡献接近负荷的近期中心跟踪','负荷13506、日前11526元，日前偏差日均逐渐减弱。保留当小时联合样本，近期权重跟踪价格中心，报价采用边界状态避免过拟合中长期噪声。', '''
d=len(hf);w=np.arange(1,d+1,dtype=float);w/=w.sum();e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+(e.mean(1)*w[:,None]).sum(0);x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0),w,price_grid=[0.,2000.])
''')
record(B,1,47,'负荷偏差回归下保留两侧考核','负荷14019、日前5486元，缺额2394、超额12060元。近期负荷中心跟踪并结合局部联合分布，不将负荷低估简单转成更高电量。', '''
d=len(hf);w=np.arange(1,d+1,dtype=float);w/=w.sum();e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0]
c=e.mean((0,1));c[0]=(e[:,:,0].mean(1)*w).sum()
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[0])
return expected_two_price(current,upper,np.maximum(x,0),np.tile(w/3,3),price_grid=[0.,2000.])
''')
record(B,1,48,'两类高贡献需要保留当小时联合关系','负荷22200、日前18284元，日前方向损失显著。保留当小时价差与负荷联动，日前块中心只部分校准，边界两价用于降低微小中长期阈值复杂度。', '''
d=len(hf);e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1));bc=np.repeat(e[:,:,2].reshape(d,4,6).mean((0,2)),6)
x[:,:,2]+=.3*(bc-e[:,:,2].mean());x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,49,'有符号贡献不能直接按误差逐项修正','负荷17714、日前4684、中长期-1095元；中长期误差在旧模型中偶然抵消损失，不能将负贡献理解为应保留错误。完整联合校准，负荷稳健中心加块形状，采用局部样本及边界报价。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0];c=.3*np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)+.7*e.mean((0,1))
c[:,0]+=np.median(e[:,:,0].mean(1))-e[:,:,0].mean()
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[:,0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,50,'负荷形状与超额损失联合修正','负荷14356、日前6098元，超额12005元且29小时触发。分时中心适度校准，局部联合残差增加尾部分布证据，不追加正曲线惩罚。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0]
c=.3*np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)+.7*e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[:,0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
