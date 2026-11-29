from record_agent_proposals import record
B='with_attribution'
record(B,1,26,'大负荷离散对应的考核风险建模','负荷22835元、日前6108元，超额21319元。负荷比例离散0.0423，稳健日中心配合邻小时联合残差；不是统一向下修正均值。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0];c=e.mean((0,1));c[0]=np.median(e[:,:,0].mean(1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,27,'两类显著损失的联合校准','负荷24811、日前15837元。保留原小时的联合关系以处理日前方向错误，中心收缩以减少三天估计噪声；改变报价成交结构，避免机械顶价。', '''
e=ha-hf;r=ha[:,:,0]/hf[:,:,0];c=.25*e.mean(0)+.75*e.mean((0,1))
x=current[None]+e-e.mean(0)+c;x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,28,'逐步高估负荷与超额损失修正','负荷19274、日前6004元，超额18019元且32小时触发。近期中心跟踪加邻小时联合分布，避免用日前误差规模替代经济优先级。', '''
d=len(hf);w=np.arange(1,d+1,dtype=float);w/=w.sum();e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0];c=(e.mean(1)*w[:,None]).sum(0)
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[0])
return expected_two_price(current,upper,np.maximum(x,0),np.tile(w/3,3),price_grid=[0.,2000.])
''')
record(B,1,29,'高超额贡献下保留负荷局部分布','负荷28680、日前3232元，超额28462元。第三时段负荷高估与分布尾部同时处理，三天不足以增加独立尾部风险惩罚。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0]
c=.4*np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)+.6*e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[:,0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,30,'恢复真实套利边际的联合决策','负荷13188、日前4925元，超额10886元。真实正曲线系数0.9仍允许套利，保持不变；以局部联合误差优化量与边界报价，不硬限于0.55负荷。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0];c=d/(d+7)*e.mean(0)+7/(d+7)*e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[:,0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,31,'负荷均值和尾部的经济作用分开处理','负荷15559、日前2038元；负荷修正套利增益10567与正曲线变化-9062互相抵消，超额12619才是主要净改善。保留联合分布，不追求单项成本最小。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0];c=e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,32,'负荷尾部主导的少参数校准','负荷21373、日前仅866元；负荷均值近0却有19921元超额损失。全日中心和邻小时联合样本处理尾部，不把日前大MAE当主导变量。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0];c=e.mean((0,1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,33,'异常负荷日保留在经济风险分布','负荷24577、日前8489元；超额23885与缺额2367都存在。用中位日比中心但不删除异常日残差，邻时刻联合借样，原罚项不变。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0];c=e.mean((0,1));c[0]=np.median(e[:,:,0].mean(1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,34,'负荷低估仍需处理超额尾部','负荷14152、日前2844元，超额11272元。负荷整体低估不等于所有小时都应增量，局部联合样本保留尾部；日前不稳定中心取日中位。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0];c=e.mean((0,1));c[2]=np.median(e[:,:,2].mean(1))
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
record(B,1,35,'负荷超额贡献决定分布估计重点','负荷16930、日前3608元，超额15985元且30小时触发。负荷局部联合样本优先，日前单日均值只半量校准，避免把突发均值全额外推。', '''
d=len(hf);e=ha-hf;e[:,:,0]=ha[:,:,0]/hf[:,:,0];c=e.mean((0,1));c[2]*=.5
u=(e-e.mean(0)).reshape(d,4,6,3);z=np.concatenate([np.roll(u,k,2).reshape(d,24,3) for k in (-1,0,1)])
x=current[None]+z+c;x[:,:,0]=current[None,:,0]*(z[:,:,0]+c[0])
return expected_two_price(current,upper,np.maximum(x,0),price_grid=[0.,2000.])
''')
