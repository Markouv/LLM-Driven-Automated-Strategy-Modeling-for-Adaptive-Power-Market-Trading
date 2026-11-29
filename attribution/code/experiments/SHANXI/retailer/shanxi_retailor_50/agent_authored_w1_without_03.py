from record_agent_proposals import record
B='without_attribution'
record(B,1,21,'日前时段偏差保留与负荷比例校准','日前标准差36.12、第三块高估10.6，负荷日比由0.9931回到1附近。联合样本中心按块温和收缩，不外推三天走势。', '''
d=len(hf);e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
c=.3*np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)+.7*e.mean((0,1))
x=current[None]+e-e.mean(0)+c;x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,22,'负荷高估与离散程度共同校准','负荷比前两天约0.992、比例标准差0.0398，超额成本27944元。保留负荷联合离散及后半日高估，价格日偏差不稳定，采用合并中心。', '''
d=len(hf);e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1))
rc=np.repeat(r.reshape(d,2,12).mean((0,2)),12)
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+.5*rc+.5*r.mean())
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,23,'日前前后半日相反误差校正','日前前两块高估约9元、末块低估14.5元，全日接近无偏会掩盖形状误差。半日中心收缩校准，负荷总体比例中心和联合扰动。', '''
d=len(hf);e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1))
c=np.repeat(e[:,:,2].reshape(d,2,12).mean((0,2)),12)
x[:,:,2]+=.5*(c-e[:,:,2].mean());x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,24,'稳定中长期偏差和日前半日形状校准','中长期连续高估0.29至0.62元；日前前半日低估后半日高估。保留半日误差中心与日块依赖，两段价格可优化。', '''
d=len(hf);e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
c=.4*np.repeat(e.reshape(d,2,12,3).mean((0,2)),12,axis=0)+.6*e.mean((0,1))
x=current[None]+e-e.mean(0)+c;x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,25,'日前日中偏差校正而不追加风险罚项','日前连续低估、日中两块约15元，末块为负；负荷偏差反复。采用块与总体各半的日前中心，负荷中位日比，联合成本求解。', '''
d=len(hf);e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1))
c=np.repeat(e[:,:,2].reshape(d,4,6).mean((0,2)),6)
x[:,:,2]+=.5*(c-e[:,:,2].mean());x[:,:,0]=current[None,:,0]*(r-r.mean(0)+np.median(r.mean(1)))
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,26,'不稳定负荷日偏差的稳健校准','负荷日比0.9939至1.0205、比例标准差0.0423，三天不支持趋势。中位日比定位中心，保留联合扰动；日前第三块低估18.2元只部分校准。', '''
d=len(hf);e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1))
c=np.repeat(e[:,:,2].reshape(d,4,6).mean((0,2)),6)
x[:,:,2]+=.3*(c-e[:,:,2].mean());x[:,:,0]=current[None,:,0]*(r-r.mean(0)+np.median(r.mean(1)))
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,27,'负荷整体误差分布与日前弱中心','第二日利润166530元但不能据此认定原因。负荷方向变动，日前日均误差近0而标准差33.65。采用全日收缩中心及联合样本，不人为加罚。', '''
e=ha-hf;r=ha[:,:,0]/hf[:,:,0];d=len(hf)
x=current[None]+e-e.mean(0)+(.25*e.mean(0)+.75*e.mean((0,1)))
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,28,'缓慢变化的偏差以近期权重跟踪','负荷高估逐日扩大，日前低估从1.47到8.14元。使用递增历史权重更新中心但不外推，所有真实成本仍在同一联合情景结算。', '''
d=len(hf);w=np.arange(1,d+1,dtype=float);w/=w.sum();e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+(e.mean(1)*w[:,None]).sum(0)
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+(r.mean(1)*w).sum())
return expected_two_price(current,upper,np.maximum(x,0),w)
''')
record(B,1,29,'负荷和日前分时中心的收缩','超额成本28429元，负荷第三块高估3.3MW；日前首块低估16.5但其他块偏负。用六小时块收缩校正共同误差，保留联合噪声而非单独风险惩罚。', '''
d=len(hf);e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
c=.4*np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)+.6*e.mean((0,1))
rc=.4*np.repeat(r.reshape(d,4,6).mean((0,2)),6)+.6*r.mean()
x=current[None]+e-e.mean(0)+c;x[:,:,0]=current[None,:,0]*(r-r.mean(0)+rc)
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,30,'日均无偏下仍考虑误差离散','日前日均误差均小于5元但标准差30.21，负荷比也围绕1。对小时中心收缩，利用联合样本优化报价和量，不把曲线罚项提高到套利边际收益以上。', '''
d=len(hf);e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
c=d/(d+7)*e.mean(0)+7/(d+7)*e.mean((0,1))
x=current[None]+e-e.mean(0)+c;x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,31,'日前全日高估及负荷轻微低估校准','日前四个时段块均高估，负荷前两天低估而第三天近无偏。使用总体中心和联合日扰动，不按日利润变化确定新的风险惩罚。', '''
e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1))
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,32,'小偏差下的收缩联合模型','负荷比0.9922、1.0040、0.9990，日前偏差变号。采用少参数的合并校准，保留联合误差，而不是用每小时三点估计单独分位数。', '''
e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1))
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,33,'异常负荷日的稳健中心','负荷第二日比0.9844而另两日超过1，超额成本23642元。保留异常日作为风险样本，但以中位日比定位中心；价格总体校准，允许两段价格优化。', '''
e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
x=current[None]+e-e.mean(0)+e.mean((0,1))
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+np.median(r.mean(1)))
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,34,'持续负荷低估与不稳定日前偏差分开处理','负荷比三天均大于1，日前误差却从-16.88到8.37。负荷总体比例校正，日前中心用日均中位数抑制单日影响，保留联合离散。', '''
e=ha-hf;r=ha[:,:,0]/hf[:,:,0]
c=e.mean((0,1));c[2]=np.median(e[:,:,2].mean(1))
x=current[None]+e-e.mean(0)+c;x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,35,'日前单日变化的收缩处理','负荷日偏差变号，日前最后一天低估12.33元而前两天轻微高估。对日前均值只采用一半，保留联合残差，不外推跳变。', '''
e=ha-hf;r=ha[:,:,0]/hf[:,:,0];c=e.mean((0,1));c[2]*=.5
x=current[None]+e-e.mean(0)+c;x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0))
''')
