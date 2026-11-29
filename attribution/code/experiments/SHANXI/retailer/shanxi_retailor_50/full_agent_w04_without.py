"""Explicit week-4 edits after reviewing all 50 ordinary feedback packets."""
from record_full_agent_proposals import record
B='without_attribution';W=4
cases=[
(1,'负荷均值近零且日前变号；把六小时中心权重由0.2降至0.1，保留原联合扰动。',[('.2*np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)+.8*e.mean((0,1))','.1*np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)+.9*e.mean((0,1))')]),
(2,'负荷比逐日回落至1；中心温和向近期更新，保留局部残差而不直接压低报量。',[('c=e.mean((0,1))','c=e.mean((0,1));c[0]=np.average(e[:,:,0].mean(1),weights=np.arange(1,d+1))')]),
(3,'负荷比方向稳定但幅度很小；小时中心收缩由0.2降到0.1，减少短历史拟合。',[('(.2*em+.8*em.mean(0))','(.1*em+.9*em.mean(0))'),('(.2*rm+.8*rm.mean())','(.1*rm+.9*rm.mean())')]),
(4,'中长期首日误差异常而随后接近零；中长期中心改为日均中位数，保持日前分块。',[('bc=np.repeat(e[:,:,2]','x[:,:,1]+=np.median(e[:,:,1].mean(1))-e[:,:,1].mean()\n    bc=np.repeat(e[:,:,2]')]),
(5,'负荷与日前日均均反复变号；稳健日中心再与总体中心各半，避免三日中位数过度跳动。',[('rc=np.median(r.mean(1));ec=np.median(e.mean(1),axis=0)','rc=.5*np.median(r.mean(1))+.5*r.mean();ec=.5*np.median(e.mean(1),axis=0)+.5*e.mean((0,1))')]),
(6,'日前连续高估且负荷离散较大；增加日前近期中心的半权重修正，其他价格不外推。',[('x[:,:,0]=current','x[:,:,2]+=.5*(np.average(e[:,:,2].mean(1),weights=np.arange(1,d+1))-e[:,:,2].mean())\n    x[:,:,0]=current')]),
(7,'日前从高估转为低估而负荷比下降；保留近期负荷中心，减少日前分块权重到0.15。',[('x[:,:,2]+=.25*','x[:,:,2]+=.15*')]),
(8,'日前日均逐渐转负；将日前中心改为近期日加权均值，负荷仍按原块校准。',[('c[2]=e[:,:,2].mean()','c[2]=np.average(e[:,:,2].mean(1),weights=np.arange(1,len(hf)+1))')]),
(9,'负荷与日前均值小且方向不稳；价格块中心权重0.3降至0.2，保留负荷块信息。',[('c=.3*np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)+.7*e.mean((0,1))','c=.2*np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)+.8*e.mean((0,1))')]),
(10,'日前后两日持续低估但负荷末日变号；保留价格近期中心，负荷改为均值与日中位数各半。',[('np.average(r.mean(1),weights=np.arange(1,len(hf)+1))','.5*r.mean()+.5*np.median(r.mean(1))')]),
(11,'日前连续高估且末两日接近；日前中心增加近期权重，维持联合风险分布。',[('x[:,:,0]=current','x[:,:,2]+=.5*(np.average(e[:,:,2].mean(1),weights=np.arange(1,d+1))-e[:,:,2].mean())\n    x[:,:,0]=current')]),
(12,'日前首日高估随后变号；将日前分块权重0.35降到0.2，负荷比例中心保持。',[('x[:,:,2]+=.35*','x[:,:,2]+=.2*')]),
(13,'日前三天持续高估且末日加深；采用温和近期价格中心而不更改成本系数。',[('x[:,:,0]=current','x[:,:,2]+=.5*(np.average(e[:,:,2].mean(1),weights=np.arange(1,d+1))-e[:,:,2].mean())\n    x[:,:,0]=current')]),
(14,'日前日均变号且负荷近无偏；近期权重改为平方根日序，降低末日影响。',[('w=np.arange(1,d+1,dtype=float)','w=np.sqrt(np.arange(1,d+1,dtype=float))')]),
(15,'日前由高估转为持续低估；保持局部联合扰动，日前中心按日序加权。',[('c=e.mean((0,1))','c=e.mean((0,1));c[2]=np.average(e[:,:,2].mean(1),weights=np.arange(1,d+1))')]),
(16,'日前日均正负抵消；将原0.5分块修正降至0.25，以免把三天噪声当作时段结构。',[('x[:,:,2]+=.5*','x[:,:,2]+=.25*')]),
(17,'日前均值正负反复且负荷离散较小；半日价格修正权重降至0.15。',[('x[:,:,2]+=.25*','x[:,:,2]+=.15*')]),
(18,'负荷比三天跨越1且无持续方向；稳健中心与总体均值混合，保留价格联合残差。',[('np.median(r.mean(1))','.5*np.median(r.mean(1))+.5*r.mean()')]),
(19,'日前波动46元明显大于均值；价格块中心权重降到0.15，完整残差不缩减。',[('c=.25*np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)+.75*e.mean((0,1))','c=.15*np.repeat(e.reshape(d,4,6,3).mean((0,2)),6,axis=0)+.85*e.mean((0,1))')]),
(20,'负荷三天均低估但最新比值回落；负荷中心使用近期日加权，避免旧偏差持续影响。',[('(r-r.mean(0)+r.mean())','(r-r.mean(0)+np.average(r.mean(1),weights=np.arange(1,d+1)))')]),
(21,'负荷低估幅度逐日收敛；负荷中心改为温和近期加权，日前负偏差保留。',[('(r-r.mean(0)+r.mean())','(r-r.mean(0)+np.average(r.mean(1),weights=np.sqrt(np.arange(1,d+1))))')]),
(22,'日前波动40元且末日高估；日前中心采用日均中位数，减少单日尾部影响。',[('rc=np.repeat','x[:,:,2]+=np.median(e[:,:,2].mean(1))-e[:,:,2].mean()\n    rc=np.repeat')]),
(23,'日前日均由正转负且跨度较大；缩小半日中心权重到0.15，保留负荷校准。',[('x[:,:,2]+=.25*','x[:,:,2]+=.15*')]),
(24,'负荷三天持续高估且末日加深；负荷日序权重温和加大为1.5次方。',[('weights=np.arange(1,d+1)','weights=np.arange(1,d+1)**1.5')]),
(25,'负荷日比反复变号；负荷中心取消近期偏重，改为全日均值，避免末日左右报量。',[('np.average(r.mean(1),weights=np.arange(1,d+1))','r.mean()')]),
(26,'日前均值近零且负荷低估逐渐收敛；负荷中位数改为均值与近期中心各半。',[('np.median(r.mean(1))','.5*r.mean()+.5*np.average(r.mean(1),weights=np.arange(1,d+1))')]),
(27,'日前连续高估且末日明显加深；价格中心改为近期加权并保持小时收缩。',[('(.25*e.mean(0)+.75*e.mean((0,1)))','(.25*e.mean(0)+.75*np.average(e.mean(1),axis=0,weights=np.arange(1,d+1)))')]),
(28,'日前仅中间日显著高估；降低联合情景近期权重，采用平方根日序。',[('w=np.arange(1,d+1,dtype=float)','w=np.sqrt(np.arange(1,d+1,dtype=float))')]),
(29,'负荷比逐日下降而日前变号；负荷块中心中的总体项转为温和近期日均。',[('+.8*r.mean()','+.8*np.average(r.mean(1),weights=np.sqrt(np.arange(1,d+1)))')]),
(30,'负荷离散0.043较大但日均变号；块中心权重0.4降至0.25，保留全部离散样本。',[('.4*np.repeat(r.reshape(d,4,6).mean((0,2)),6)+.6*r.mean()','.25*np.repeat(r.reshape(d,4,6).mean((0,2)),6)+.75*r.mean()')]),
(31,'日前首日大幅高估且随后变化；价格均值向日中位数折中，块修正保留。',[('x[:,:,2]+=.3*','x[:,:,2]+=.5*(np.median(e[:,:,2].mean(1))-e[:,:,2].mean())\n    x[:,:,2]+=.3*')]),
(32,'日前后两日持续低估；新增半权重近期日前中心修正，负荷近期校准保持。',[('x[:,:,0]=current','x[:,:,2]+=.5*(np.average(e[:,:,2].mean(1),weights=np.arange(1,len(hf)+1))-e[:,:,2].mean())\n    x[:,:,0]=current')]),
(33,'日前首日偏差较大但随后接近零；日前用日均中位数降低孤立偏差影响。',[('x[:,:,0]=current','x[:,:,2]+=np.median(e[:,:,2].mean(1))-e[:,:,2].mean()\n    x[:,:,0]=current')]),
(34,'日前由低估转高估而负荷比反复；只让日前中心温和偏向近期。',[('c[2]=e[:,:,2].mean()','c[2]=.5*e[:,:,2].mean()+.5*np.average(e[:,:,2].mean(1),weights=np.arange(1,len(hf)+1))')]),
(35,'日前均值很小且波动34.6元；将日前均值校正缩至0.7，风险残差保持原幅度。',[('c[2]*=1.','c[2]*=.7')]),
(36,'负荷和日前日均均变号；将联合情景近期权重降为平方根日序。',[('w=np.arange(1,d+1,dtype=float)','w=np.sqrt(np.arange(1,d+1,dtype=float))')]),
(37,'日前末日变号且负荷均值不稳定；价格块校正0.25降至0.15。',[('x[:,:,2]+=.25*','x[:,:,2]+=.15*')]),
(38,'日前日均跨度大于27元且波动较高；价格中心由均值改为日中位数，保留完整联合残差。',[('c[2]=e[:,:,2].mean()','c[2]=np.median(e[:,:,2].mean(1))')]),
(39,'日前后两日连续低估；保持局部联合样本，给日前中心增加近期修正。',[('u=(e-e.mean(0))','c[:,2]+=.5*(np.average(e[:,:,2].mean(1),weights=np.arange(1,d+1))-e[:,:,2].mean())\n    u=(e-e.mean(0))')]),
(40,'负荷离散0.045而日比方向不稳；负荷近期中心改为总体与日中位数各半。',[('(r.mean(1)*w).sum()','.5*r.mean()+.5*np.median(r.mean(1))')]),
(41,'日前三天均低估；日前中心增加温和近期加权，继续使用原价格边界。',[('x[:,:,0]=current','x[:,:,2]+=.3*(np.average(e[:,:,2].mean(1),weights=np.arange(1,len(hf)+1))-e[:,:,2].mean())\n    x[:,:,0]=current')]),
(42,'日前中间日高估而其余接近零；价格中心由近期均值改为日中位数以抑制单日影响。',[('np.average(e.mean(1),axis=0,weights=np.arange(1,len(hf)+1))','np.median(e.mean(1),axis=0)')]),
(43,'日前高估逐日缓解；局部联合扰动不变，日前中心偏向近期日均。',[('c=e.mean((0,1))','c=e.mean((0,1));c[2]=np.average(e[:,:,2].mean(1),weights=np.arange(1,d+1))')]),
(44,'日前前两日低估而末日高估；把价格块权重0.3降至0.15，避免短期方向外推。',[('x[:,:,2]+=.3*','x[:,:,2]+=.15*')]),
(45,'日前正偏差持续但逐渐消退；稳健中心与近期中心各半，避免继续沿用中位数幅度。',[('np.median(e[:,:,2].mean(1))-e[:,:,2].mean()','.5*np.median(e[:,:,2].mean(1))+.5*np.average(e[:,:,2].mean(1),weights=np.arange(1,len(hf)+1))-e[:,:,2].mean()')]),
(46,'负荷持续小幅高估且日前小幅低估；负荷中心采用均值和日中位数各半以保持稳定校正。',[('(r-r.mean(0)+r.mean())','(r-r.mean(0)+.5*r.mean()+.5*np.median(r.mean(1)))')]),
(48,'负荷低估幅度逐日回落；负荷中心向近期温和移动，日前分块保持。',[('(r-r.mean(0)+r.mean())','(r-r.mean(0)+np.average(r.mean(1),weights=np.sqrt(np.arange(1,d+1))))')]),
(49,'日前连续低估但幅度回落；日前均值引入半权重近期修正，负荷结构不变。',[('rc=np.repeat','x[:,:,2]+=.5*(np.average(e[:,:,2].mean(1),weights=np.arange(1,d+1))-e[:,:,2].mean())\n    rc=np.repeat')]),
(50,'日前正偏差从6.6降至0.7；价格中心由总体均值向近期均值折中。',[('rc=r.mean()','c[:,2]+=.5*(np.average(e[:,:,2].mean(1),weights=np.arange(1,d+1))-e[:,:,2].mean())\n    rc=r.mean()')])]
for sid,reason,edits in cases:record(B,W,sid,reason,edits)
record(B,W,47,'负荷比0.986降至0.925且超额成本明显增加；采用加重近期的联合校准，避免继续沿用早期负荷水平。',body='''
d=len(hf);w=np.arange(1,d+1,dtype=float)**1.5;w/=w.sum()
e=ha-hf;r=safe_ratio(ha[:,:,0],hf[:,:,0]);em=np.average(e,axis=0,weights=w);rm=np.average(r,axis=0,weights=w)
c=.15*em+.85*em.mean(0);rc=.15*rm+.85*rm.mean()
x=current[None]+e-em+c
x[:,:,0]=current[None,:,0]*(r-rm+rc)
return expected_two_price(current,upper,np.maximum(x,0),w,price_grid=[0.,2000.])
''')
