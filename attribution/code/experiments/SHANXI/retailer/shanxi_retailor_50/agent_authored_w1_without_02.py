from record_agent_proposals import record
B='without_attribution'
record(B,1,11,'弱偏差下保留联合误差',
'日前偏差由负转正，负荷比近1；采用收缩均值与整日联合扰动。成本反馈不足以支持更强风险罚项，价格参与原成本优化。', '''
e=ha-hf;r=ha[:,:,0]/hf[:,:,0];d=len(hf)
x=current[None]+e-e.mean(0)+(.2*e.mean(0)+.8*e.mean((0,1)))
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,12,'负荷块偏差与稳定中长期偏差校正',
'负荷六小时块误差在-2.7与2.4MW之间，日均却近0；部分保留时段中心。中长期三天同向低估约0.2元，保留完整校准，日前合并中心。', '''
d=len(hf);e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1))
rc=np.repeat(r.reshape(d,4,6).mean((0,2)),6)
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+.4*rc+.6*r.mean())
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,13,'高波动日前预测采用联合样本目标',
'日前标准差49.52明显高于其均值，负荷第三时段块高估5.4MW。保留联合样本而不以三天尾部估计另加CVaR，负荷块中心只采用一半，优化两段价格。', '''
d=len(hf);e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1))
rc=np.repeat(r.reshape(d,4,6).mean((0,2)),6)
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+.5*rc+.5*r.mean())
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,14,'近期价格中心温和加权',
'日前日均误差4.16、-2.34、-9.46持续下降，但只有三天。用线性时间权重跟踪，不外推斜率；负荷保留总体比例中心和联合扰动。', '''
d=len(hf);w=np.arange(1,d+1,dtype=float);w/=w.sum();e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
ec=(e.mean(1)*w[:,None]).sum(0);rc=(r.mean(1)*w).sum()
x=current[None]+e-e.mean(0)+ec
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+rc)
return expected_two_price(current,upper,np.maximum(x,0),w)
''')
record(B,1,15,'日前稳定小偏差及负荷波动处理',
'日前三天均小幅高估，负荷日偏差变号。对价格采用合并中心，负荷只保留中位日比中心和联合离散，不将负荷最后一天变化外推。', '''
e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1))
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+np.median(r.mean(1)))
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,16,'中长期偏差修正与联合误差',
'中长期连续高估，日前偏差不稳定；负荷末时段块高估2.4MW。中长期整体修正，负荷小时中心向全日收缩，避免独立分位数拼成不一致价格情景。', '''
d=len(hf);e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1))
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+d/(d+7)*r.mean(0)+7/(d+7)*r.mean())
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,17,'持续负荷和日前低估的联合校准',
'负荷三天比率均超过1，日前后半日块误差约9元。负荷总体比校正，日前半天中心适度收缩；保留每日联动，放开内部顶价约束。', '''
d=len(hf);e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1))
c=np.repeat(e[:,:,2].reshape(d,2,12).mean((0,2)),12)
x[:,:,2]+=.5*(c-e[:,:,2].mean())
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,18,'持续日前高估的校正',
'日前三天分别高估14.41、11.12、7.18元，方向稳定且所有时段块为负。合并均值校正其中心，负荷第三日变化不足以外推，采用比例中位中心及联合扰动。', '''
e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1))
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+np.median(r.mean(1)))
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,19,'负荷近期偏差与日前时段校准',
'负荷由接近无偏转为低估，日前第二块低估10元、末块高估10元。负荷采用温和时间加权中心，日前块中心收缩一半，原成本决定报价。', '''
d=len(hf);w=np.arange(1,d+1,dtype=float);w/=w.sum();e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
c=.5*np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)+.5*e.mean((0,1))
x=current[None]+e-e.mean(0)+c
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+(r.mean(1)*w).sum())
return expected_two_price(current,upper,np.maximum(x,0),w)
''')
record(B,1,20,'负荷无稳定日趋势下保留联合波动',
'负荷日偏差变号，日前总体偏差小而末时段块低估8.1元。采用负荷比例全日中心、日前块中心温和收缩，不凭单日利润下降新增惩罚。', '''
d=len(hf);e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1))
bc=np.repeat(e[:,:,2].reshape(d,4,6).mean((0,2)),6)
x[:,:,2]+=.3*(bc-e[:,:,2].mean())
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0))
''')
