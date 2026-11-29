"""Manually authored after reading scene-specific proposal packets, scenes 1–10."""
from record_agent_proposals import record
B='without_attribution'
record(B,1,1,'联合误差校准并优化两段报价',
'三天负荷比0.9990、0.9996、0.9981接近无偏，日前误差标准差23.41远大于均值，不宜只补一个均值。保留联合残差、将小时均值向全日收缩。原顶价是策略约束，可放开两段价格；对真实正曲线考核不重复加罚。', '''
d=len(hf);e=ha-hf;r=ha[:,:,0]/np.maximum(hf[:,:,0],1e-9)
e[:,:,0]=r
center=d/(d+7)*e.mean(0)+(7/(d+7))*e.mean((0,1))
z=e-e.mean(0)+center
x=current[None]+z
x[:,:,0]=current[None,:,0]*z[:,:,0]
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,2,'稳定偏差校准与联合分布决策',
'负荷三天均高估约1MW，日前连续低估3.18至9.94元；偏差方向较一致。先校正总体中心再保留每天的联合扰动，不用三天小时均值独立拟合。利润及成本未显示额外风险系数的必要，放开内部顶价约束。', '''
e=ha-hf;r=ha[:,:,0]/np.maximum(hf[:,:,0],1e-9)
x=np.broadcast_to(current,(len(hf),24,3)).copy()
x[:,:,0]*=r-r.mean(0)+r.mean()
x[:,:,1:]+=e[:,:,1:]-e[:,:,1:].mean(0)+e[:,:,1:].mean((0,1))
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,3,'随近期负荷偏差更新的联合决策',
'负荷实际/预测比从0.9954下降到0.9898，反映高估有所扩大；日前日均误差反复变号，价格不外推趋势。对最近日期温和加权，保留联合扰动，不增加考核。报价自由度与原外部边界一致。', '''
d=len(hf);w=np.arange(1,d+1,dtype=float);w/=w.sum()
r=ha[:,:,0]/np.maximum(hf[:,:,0],1e-9);e=ha-hf
rm=(r*w[:,None]).sum(0);em=(e*w[:,None,None]).sum(0)
x=current[None]+e-em[None]+(.3*em+.7*em.mean(0))[None]
x[:,:,0]=current[None,:,0]*(r-rm[None]+(.3*rm+.7*rm.mean())[None])
return expected_two_price(current,upper,np.maximum(x,0),w)
''')
record(B,1,4,'持续日前低估的收缩校准',
'日前三天均低估且各六小时块均为正偏差，负荷偏差小。日前采用全日中心，负荷按比例校准；联合日块继续表达风险，不把正曲线成本当成独立风险项。', '''
d=len(hf);e=ha-hf;r=ha[:,:,0]/np.maximum(hf[:,:,0],1e-9)
x=current[None]+e-e.mean(0)+e.mean((0,1))
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,5,'异常日影响受限的联合校准',
'负荷比前两天约1.012、第三天0.996，日均日前偏差亦不稳定。采用日均误差中位数定位中心，避免单日左右均值；保留所有日残差的离散程度，优化真实成本及两段价格。', '''
r=ha[:,:,0]/np.maximum(hf[:,:,0],1e-9);e=ha-hf
rc=np.median(r.mean(1));ec=np.median(e.mean(1),axis=0)
x=current[None]+e-e.mean(0)+ec
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+rc)
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,6,'尾部日前波动与时段中心分离',
'日前标准差32.49且末六小时平均低估19元，不能用全日5.7元掩盖时段差异。将六小时块中心与总体中心各取一半，保留联合残差，负荷总体比例校准。', '''
d=len(hf);e=ha-hf;r=ha[:,:,0]/np.maximum(hf[:,:,0],1e-9)
center=np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)
center=.5*center+.5*e.mean((0,1))
x=current[None]+e-e.mean(0)+center
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,7,'负荷总体高估与价格时段差异校准',
'负荷日比0.9859、1.0007、0.9905，上午日前误差为负、首末时段为正。量采用收缩比例中心，日前采用六小时分块的温和校准；不将三天均值下降解释为确定趋势。', '''
d=len(hf);r=ha[:,:,0]/np.maximum(hf[:,:,0],1e-9);e=ha-hf
x=current[None]+e-e.mean(0)+e.mean((0,1))
bc=np.repeat(e[:,:,2].reshape(d,4,6).mean((0,2)),6)
x[:,:,2]+=.4*(bc-e[:,:,2].mean())
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+.25*r.mean(0)+.75*r.mean())
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,8,'不把单日日前高估外推到全周',
'日前日偏差-11.21、-0.18、1.55变化大，负荷比稳定接近1。用日中心中位数降低首日异常影响，三天扰动仍保留；中长期误差不到1元，采用合并中心即可。', '''
e=ha-hf;r=ha[:,:,0]/np.maximum(hf[:,:,0],1e-9)
c=e.mean((0,1));c[2]=np.median(e[:,:,2].mean(1))
x=current[None]+e-e.mean(0)+c
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,9,'高方差日前误差的联合重放',
'日前标准差36.36远大于日均偏差且正负反复，点校准会漏掉大部分不确定性。负荷整体略低估但幅度小，合并中心加联合日扰动；不额外抬高风险权重。', '''
d=len(hf);e=ha-hf;r=ha[:,:,0]/np.maximum(hf[:,:,0],1e-9)
c=.2*e.mean(0)+.8*e.mean((0,1))
x=current[None]+e-e.mean(0)+c
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+r.mean())
return expected_two_price(current,upper,np.maximum(x,0))
''')
record(B,1,10,'稳健负荷校准和日前中心收缩',
'负荷持续低估而日前日均误差从-11.38到18.72，不宜外推日前日趋势。负荷校正取日比中位数；日前全日中心收缩一半，残差分布保持原幅度，放开两段价格以避免机械成交。', '''
e=ha-hf;r=ha[:,:,0]/np.maximum(hf[:,:,0],1e-9)
c=e.mean((0,1));c[2]*=.5
x=current[None]+e-e.mean(0)+c
x[:,:,0]=current[None,:,0]*(r-r.mean(0)+np.median(r.mean(1)))
return expected_two_price(current,upper,np.maximum(x,0))
''')
