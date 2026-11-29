from record_agent_proposals import record
B='with_attribution'
record(B,1,16,'三类误差均保留的结构改进','负荷14702、日前8622、中长期424元；中长期也有非零贡献，不能剔除。校准全变量并保留联合样本，报价简化为边界两价，避免精细阈值对中长期小误差过敏。', '''
d=len(hf);e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1))
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+d/(d+7)*r.mean(0)+7/(d+7)*r.mean())
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,17,'两类接近的经济贡献共同建模','负荷9827与日前9415元接近，不能单变量优先替代联合决策。负荷总体比例和日前半日偏差共同校准，保留当小时日块，报价采用边界而非微小中长期阈值。', '''
d=len(hf);e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1));c=np.repeat(e[:,:,2].reshape(d,2,12).mean((0,2)),12)
x[:,:,2]+=.5*(c-e[:,:,2].mean());x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,18,'持续日前高估对应较大决策损失','负荷19855、日前17745元，日前方向错误有明显套利损失。完整校正其持续高估并保留联合价差分布，负荷中位中心防单日过度上调，不只对负荷风险下手。', '''
e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1));x[:,:,0]=current[None,:,0]*(r-r.mean(0)+np.median(r.mean(1)))
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,19,'负荷超额贡献下的局部联合分布','负荷15304、日前5962元，超额贡献14182元。扩充局部联合样本稳定负荷分布，日前分块中心适度校准，不通过额外罚系数压量。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0]
c=.4*np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)+.6*e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[:,0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,20,'均值近零但负荷超额仍显著','负荷18768、日前5876元，超额可改善额16818元。联合邻时段借样反映负荷下尾风险，块中心收缩；不因均值接近0而忽略分布。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0]
c=.3*np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)+.7*e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[:,0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,21,'负荷贡献主导的局部尾部估计','负荷16027、日前2153元，负荷超额30小时。局部联合借样增强考核边界估计，价格中心保留温和分时修正；报价边界化降低微小中长期误差影响。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0];c=.25*e.mean(0)+.75*e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[:,0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,22,'超额贡献接近全部损失的分布校正','负荷29156、日前2869元；负荷超额28030元且触发33小时。保留负荷后半日偏差，扩大局部联合样本，不提高超额罚系数或硬设低报量上限。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0]
c=.5*np.repeat(e.reshape(d,2,12,3).mean((0,2)),12,axis=0)+.5*e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[:,0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,23,'负荷考核与日前形状共同校准','负荷21729、日前7176元，前者主要通过20715元超额项。负荷分布借邻时刻，日前前后半日相反偏差保留收缩中心。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0]
c=.4*np.repeat(e.reshape(d,2,12,3).mean((0,2)),12,axis=0)+.6*e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[:,0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,24,'超额边界和价格偏差共同修正','负荷19920、日前6239元，超额18538元。采用局部联合样本与半日中心，保留中长期偏差校正；固定模型中长期归因为0只用于限制结构复杂度。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0]
c=.4*np.repeat(e.reshape(d,2,12,3).mean((0,2)),12,axis=0)+.6*e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[:,0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,25,'日前贡献占优的分时校准','日前24639元显著高于负荷13567元，来自套利方向损失而非最大罚项本身。优先保留日前日中偏差和当小时价差离散，负荷稳健中心；先不跨小时混合价差样本。', '''
d=len(hf);e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1));c=np.repeat(e[:,:,2].reshape(d,4,6).mean((0,2)),6)
x[:,:,2]+=.5*(c-e[:,:,2].mean());x[:,:,0]=current[None,:,0]*(r-r.mean(0)+np.median(r.mean(1)))
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
