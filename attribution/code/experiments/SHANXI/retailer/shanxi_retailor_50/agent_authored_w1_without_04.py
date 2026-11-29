from record_agent_proposals import record
B='without_attribution'
record(B,1,36,'负荷与日前不同方向变化的联合跟踪','负荷日比从0.9916至1.014，日前日偏差从15.95至-8.27。采用温和递增权重、不外推斜率，保留负荷价格日块联动。', '''
d=len(hf);w=np.arange(1,d+1,dtype=float);w/=w.sum();e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+(e.mean(1)*w[:,None]).sum(0)
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+(r.mean(1)*w).sum())
return expected_two_price(current,upper,np.maximum(x,0),w)
''')
record(B,1,37,'持续价格高估及末时段偏差校正','中长期三天均高估，日前最后一块高估11.9元。总体价格校准并保留少量块中心，负荷近无偏但保留其离散。', '''
d=len(hf);e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1))
bc=np.repeat(e[:,:,2].reshape(d,4,6).mean((0,2)),6)
x[:,:,2]+=.3*(bc-e[:,:,2].mean());x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,38,'负荷高估修正与日前稳健中心','负荷前两日高估、超额成本23004元，日前首日低估12.23而后两日近0。负荷总体比例中心、日前日中位中心，联合分布保留。', '''
e=ha-hf;r=ha[:,:,0]/hf[:,:,0];c=e.mean((0,1));c[2]=np.median(e[:,:,2].mean(1))
x=current[None]+e-e.mean(0)+c;x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,39,'持续负荷低估及后半日前偏差校正','负荷三天均低估，日前后半日块低估7至13元。用负荷总体比率、日前半日收缩中心；联合目标直接计算真实考核。', '''
d=len(hf);e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1))
bc=np.repeat(e[:,:,2].reshape(d,2,12).mean((0,2)),12)
x[:,:,2]+=.5*(bc-e[:,:,2].mean());x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,40,'近期负荷高估的温和更新','负荷日比从1.0091转为0.9937、0.9911，日前偏差无稳定方向。负荷近期加权中心，价格用总体中心，保留日块不重复加罚。', '''
d=len(hf);w=np.arange(1,d+1,dtype=float);w/=w.sum();e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1))
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+(r.mean(1)*w).sum())
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,41,'一致日前低估的联合中心校准','日前三天及所有时段块都低估，负荷比则接近1且下行。价格总体校准，负荷总体比例；利润和成本均由同一联合样本计算，不拆成两个价格世界。', '''
e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1));x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,42,'不将单日偏差当成趋势','负荷第二天比0.9886而其他日大于1，日前最后一天偏差15.98、标准差36.18。采用日均中位中心、保留联合扰动；不凭三天追踪斜率。', '''
e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+np.median(e.mean(1),axis=0)
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+np.median(r.mean(1)))
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,43,'日前块偏差抵消下的分时修正','日前总体偏差小，第二三块高估而末块低估12.7元。用六小时块中心的部分修正，负荷总体比例，联合风险通过真实成本体现。', '''
d=len(hf);e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1))
bc=np.repeat(e[:,:,2].reshape(d,4,6).mean((0,2)),6)
x[:,:,2]+=.4*(bc-e[:,:,2].mean());x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,44,'高离散负荷与日前误差联合处理','负荷及日前标准差7.67MW、39.34元，超额成本24181元。三天不足以可靠估计尾部，以联合日样本表达风险；负荷第三块高估只部分校正。', '''
d=len(hf);e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1))
rc=.3*np.repeat(r.reshape(d,4,6).mean((0,2)),6)+.7*r.mean()
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+rc)
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,45,'日前稳定小幅低估校准','日前三天均低估2.19至6.41元，负荷偏差变号。采用合并中心、负荷比例及联合样本，不额外制造风险罚项。', '''
e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1));x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,46,'持续低估但偏差减弱的近期校准','日前三天低估幅度13.34、8.14、1.07逐步减弱，负荷仍持续低估。用温和时间权重跟踪价格中心，避免用旧偏差过度修正。', '''
d=len(hf);w=np.arange(1,d+1,dtype=float);w/=w.sum();e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+(e.mean(1)*w[:,None]).sum(0)
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0),w)
''')
record(B,1,47,'负荷偏差回归零的近期更新','负荷日比1.0187、1.0043、0.9992下降明显，日前偏差较小。负荷近期中心避免沿用首日低估，价格整体校准并保留联合残差。', '''
d=len(hf);w=np.arange(1,d+1,dtype=float);w/=w.sum();e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1))
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+(r.mean(1)*w).sum())
return expected_two_price(current,upper,np.maximum(x,0),w)
''')
record(B,1,48,'均值近零的负荷仍保留分布','负荷三天日比几乎等于1，但比例标准差0.0361；日前第三块与其他块相反。保留负荷离散、日前块收缩校准，价格参与优化。', '''
d=len(hf);e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1))
bc=np.repeat(e[:,:,2].reshape(d,4,6).mean((0,2)),6)
x[:,:,2]+=.3*(bc-e[:,:,2].mean());x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,49,'负荷时段偏差与稳健日中心','负荷第一日比1.0184而随后接近1，第三时段块低估4.6MW。以中位日比定位中心并保留少量时段形状，价格整体校准，保留联合分布。', '''
d=len(hf);e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1))
rc=np.repeat(r.reshape(d,4,6).mean((0,2)),6)
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+np.median(r.mean(1))+.3*(rc-r.mean()))
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,50,'日前总体高估和负荷分时校正','日前首末块高估，负荷首末块高估而中间低估。对两变量保留部分分时中心，避免全日平均抵消，采用原成本联合求解。', '''
d=len(hf);e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
c=.3*np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)+.7*e.mean((0,1))
rc=.3*np.repeat(r.reshape(d,4,6).mean((0,2)),6)+.7*r.mean()
x=current[None]+e-e.mean(0)+c;x[:,:,0]=current[None,:,0]*(r-r.mean(0)+rc)
return expected_two_price(current,upper,np.maximum(x,0))
''')
