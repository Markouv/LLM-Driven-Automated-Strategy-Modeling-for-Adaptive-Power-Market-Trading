"""Kov: week 19 without-attribution, explicit per-case proposals."""
from record_fourteen_day_proposals import record

BRANCH = 'without_attribution'
WEEK = 19

record(BRANCH,WEEK,1,'DA日均实际减预测为5.68、−22.69、−46.79、13.45、−12.69、−36.38，MAE152.83远大于均偏16.57；方向混合而幅度大，不能认定持续全日偏移；将继承代码DA中心校准系数0.25降至0.10，保留联合残差分布。',edits=[('np.array([0.60,0.,0.25])','np.array([0.60,0.,0.10])')])
record(BRANCH,WEEK,2,'负荷六日日均实际减预测为1.89、1.60、−0.12、2.61、1.64、0.01，MAE4.93；存在小幅同向偏低但证据有限；在既有中心化情景上增加日均负荷误差中位数的0.5倍、再按n/(n+4)收缩，仅平移负荷中心。',edits=[('outcomes = np.concatenate([current[None],current[None]+noise],axis=0)','base = current.copy()\n    base[:,0] += 0.50*np.median(r[:,:,0].mean(axis=1))*(len(hf)/(len(hf)+4.))\n    outcomes = np.concatenate([base[None],base[None]+noise],axis=0)')])
record(BRANCH,WEEK,3,'负荷六日日均误差均为负，范围−18.79至−6.58，均偏实际减预测−12.21；已有负荷校准但仍收缩较多，DA误差正负交替；将负荷中心系数1.10提高至1.30，保留n/(n+4)收缩和原情景，不推断负荷下降继续扩大。',edits=[('np.array([1.10,0.,0.30])','np.array([1.30,0.,0.30])')])
record(BRANCH,WEEK,4,'负荷六日日均低估0.43—1.69，LT均低估1.45—1.91；DA日均误差混合且MAE141.17，不能用其均值推断持续方向；从固定策略改为负荷与LT小幅收缩校准，原预测附近联合残差占35%，保留DA不确定性但不移动其中心。',body='''r = ha-hf
base = current + r.mean(axis=(0,1))*np.array([0.50,0.80,0.])*(len(hf)/(len(hf)+2.))
noise = (r-r.mean(axis=0))*np.array([0.50,0.50,0.80])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.65,np.full(len(hf),0.35/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH,WEEK,5,'LT六日日均实际减预测1.19—2.05，DA六日均为负−0.86至−9.45，负荷接近无偏；六日不足以确认长期偏差；由固定改为LT与DA日均误差中位数的0.8和0.45倍并按n/(n+3)收缩，中心占80%，其余20%为缩幅联合残差。',body='''r = ha-hf
base = current + np.median(r.mean(axis=1),axis=0)*np.array([0.,0.80,0.45])*(len(hf)/(len(hf)+3.))
noise = (r-r.mean(axis=0))*np.array([0.50,0.50,0.65])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.80,np.full(len(hf),0.20/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH,WEEK,6,'DA六日日均实际减预测均负−30.46至−44.93，MAE37.66接近偏差36.90；负荷前两日负误差随后接近零，不扩大负荷漂移；将DA中位数校准系数0.70提高至1.00，继续用n/(n+3)限制短历史强度。',edits=[('0.70*np.median(r[:,:,2].mean(axis=1))','1.00*np.median(r[:,:,2].mean(axis=1))')])
record(BRANCH,WEEK,7,'负荷六日日均实际减预测−12.43至−15.70，MAE14.06与偏差14.01相近，方向稳定；DA日均符号混合；只将负荷中心样本收缩n/(n+1)改为n/(n+0.5)，保留原联合残差，不据六天外推更大负荷下降。',edits=[('(len(hf)/(len(hf)+1.))','(len(hf)/(len(hf)+0.5))')])
record(BRANCH,WEEK,8,'负荷六日日均误差−3.44至−4.13、LT−1.87至−2.43均稳定；DA六日亦负但MAE91.48大于偏差40.73；将负荷/LT/DA中心系数1.25/1.25/0.65提高至1.40/1.40/0.75，仍保留n/(n+4)收缩与残差分散，不视六日偏差为确定未来。',edits=[('np.array([1.25,1.25,0.65])','np.array([1.40,1.40,0.75])')])
record(BRANCH,WEEK,9,'负荷六日日均实际减预测五日为负、一日1.35，整体−0.97且MAE4.09；价格偏差很小；只将既有负荷中心系数0.35提高到0.55，保持n/(n+4)及残差，以小幅响应偏高负荷预测，不作强方向假设。',edits=[('np.array([0.35,0.,0.])','np.array([0.55,0.,0.])')])
record(BRANCH,WEEK,10,'DA六日日均实际减预测1.17—11.73均正，LT六日均负−0.98至−1.61；负荷日均有正有负且MAE21.81；保留LT与负荷处理，仅将DA中心系数0.15提高为0.50，n/(n+3)收缩限制对六天重复偏差的响应。',edits=[('np.array([0.,0.90,0.15])','np.array([0.,0.90,0.50])')])

record(BRANCH,WEEK,11,'LT六日日均实际减预测均负−0.71至−1.49，而原策略未校准LT；负荷误差混合，DA最后一天123.74不能当作持续趋势；只增加LT日均误差中位数0.8倍乘n/(n+3)的中心校准，维持其他结构。',edits=[('base = current+shift','shift[1] = 0.80*np.median(r[:,:,1].mean(axis=1))*(len(hf)/(len(hf)+3.))\n    base = current+shift')])
record(BRANCH,WEEK,12,'DA六日日均实际减预测29.77—31.14且MAE等于偏差30.38，负荷比也稳定1.080—1.086；只把现有DA全日中心系数1.00改为1.12，继续n/(n+1)收缩和原分时残差，不因六天稳定就完全消除不确定性。',edits=[('np.array([0.75,0.,1.0])','np.array([0.75,0.,1.12])')])
record(BRANCH,WEEK,13,'LT六日日均实际减预测−1.27至−1.79重复同向，负荷近无偏、DA符号混合；仅把LT校准n/(n+1.5)改为n/(n+1)，加强这个较一致的小偏差，保留DA弱校准及残差。',edits=[('(len(hf)/(len(hf)+1.5))','(len(hf)/(len(hf)+1.))')])
record(BRANCH,WEEK,14,'负荷六日日均实际减预测3.56—4.27，LT−3.08至−2.41，DA均偏0.42而MAE107.72且日均正负混合；从固定策略加入负荷及LT的收缩均值校准，DA仅保留中心化噪声，中心占75%；六日不能确认这些小偏差长期持续。',body='''r = ha-hf
base = current + r.mean(axis=(0,1))*np.array([0.90,0.85,0.])*(len(hf)/(len(hf)+2.))
noise = (r-r.mean(axis=0))*np.array([0.70,0.50,0.80])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.75,np.full(len(hf),0.25/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH,WEEK,15,'LT六日日均误差均负−0.65至−1.83，DA也均负−0.13至−1.45，但负荷末两日接近零或略负；在既有中心化情景上仅增加LT/DA的0.8/0.35倍日均中位数校准，并按n/(n+3)收缩，不外推负荷前期偏差。',edits=[('outcomes = np.concatenate([current[None],current[None]+noise],axis=0)','base = current + np.median(r.mean(axis=1),axis=0)*np.array([0.,0.80,0.35])*(len(hf)/(len(hf)+3.))\n    outcomes = np.concatenate([base[None],base[None]+noise],axis=0)')])
record(BRANCH,WEEK,16,'负荷六日实际/预测均值1.094—1.097，MAE15.94与低估偏差相同；DA日均误差混合；把继承的负荷比率校准n/(n+1)改为n/(n+0.5)，让稳定比例误差更充分进入中心，保留原比例界限和联合残差以反映样本有限。',edits=[('(len(hf)/(len(hf)+1.))','(len(hf)/(len(hf)+0.5))')])
record(BRANCH,WEEK,17,'负荷六日日均误差−8.75、3.00、8.80、−6.35、9.95、−2.84，均偏小于MAE21.24很多；LT六日稳定低估且DA六日非正；去掉原0.20负荷方向校准，继续保留联合负荷噪声和已有价格校准，避免把混合方向中位数当成持续偏差。',edits=[('np.array([0.20,1.20,0.70])','np.array([0.,1.20,0.70])')])
record(BRANCH,WEEK,18,'DA六日日均实际减预测3.51、13.46、10.49、1.81、−8.08、7.09，五日为正但存在反向；负荷MAE26.27而均偏仅−0.25；仅将DA中心系数0.10提高至0.35，保留n/(n+5)强收缩及联合残差，不据单日负荷比1.386扩大校准。',edits=[('np.array([0.30,0.,0.10])','np.array([0.30,0.,0.35])')])
record(BRANCH,WEEK,19,'LT六日实际减预测2.51—3.19均正；负荷前五日3.13—4.32但末日−3.73，DA符号混合；从固定改为较强收缩LT校准和较弱负荷中位数校准，65%中心与35%联合残差，不把负荷前五日模式视为确定延续。',body='''r = ha-hf
base = current + np.median(r.mean(axis=1),axis=0)*np.array([0.35,0.90,0.])*(len(hf)/(len(hf)+3.))
noise = (r-r.mean(axis=0))*np.array([0.90,0.60,0.80])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.65,np.full(len(hf),0.35/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH,WEEK,20,'LT日均实际减预测0.08、0.20、−0.15、0.56、0.76、1.32，五日正但不足以推断持续上升；DA末日−33与此前混合方向不同；仅增加LT中位数0.5倍的校准并沿用n/(n+5)收缩，其余中心和分布保持。',edits=[('np.array([0.55,0.,0.])','np.array([0.55,0.50,0.])')])

record(BRANCH,WEEK,21,'负荷日均误差由前四日负转为2.81和10.01，六日均偏仅0.23但MAE22.59；LT每日均低估0.93—1.68；删除负荷中位数的0.35方向校准，保留已有LT校准及负荷联合残差，六日不能识别可靠负荷偏移方向。',edits=[('np.array([0.35,1.20,0.])','np.array([0.,1.20,0.])')])
record(BRANCH,WEEK,22,'DA六日日均实际减预测−34.12至−37.23，MAE35.93接近偏差35.86，块均值也相近；负荷误差更分散；仅将单独DA校准的n/(n+1)改为n/(n+0.5)，提高稳定偏差响应但仍保留小样本收缩。',edits=[('shift[2] = np.median(r[:,:,2].mean(axis=1))*(len(hf)/(len(hf)+1.))','shift[2] = np.median(r[:,:,2].mean(axis=1))*(len(hf)/(len(hf)+0.5))')])
record(BRANCH,WEEK,23,'负荷六日日均实际减预测−15.64、−4.95、−6.94、−3.02、2.69、−6.97，五日负但MAE21.69较大；原策略没有负荷中心校准；增加0.55倍日均中位数并沿用n/(n+2)，保留原价格处理和残差，不把首日大负差完整延续。',edits=[('np.array([0.,0.90,1.05])','np.array([0.55,0.90,1.05])')])
record(BRANCH,WEEK,24,'DA日均误差0.05、−81.37、10.79、13.43、11.02、−96.74，中位数与整体均值方向相反；负荷与LT偏差同向重复；取消DA中位数0.35方向平移，保留现有联合残差对波动的表示和负荷/LT校准，六天不支持确定DA中心方向。',edits=[('np.array([1.0,1.20,0.35])','np.array([1.0,1.20,0.])')])
record(BRANCH,WEEK,25,'负荷比1.091—1.096稳定且价格日均偏差方向重复；DA的MAE18.02高于偏差11.20，日均误差5.60—18.65仍有分散；保持中心校准，只把中心化DA残差幅度0.65提高为0.90，负荷和LT维持0.65，不把校准中心视为精确结果。',edits=[('base[None]+0.65*(r-r.mean(axis=0))','base[None]+np.array([0.65,0.65,0.90])*(r-r.mean(axis=0))')])
record(BRANCH,WEEK,26,'六日日均负荷误差−0.47至−1.17，LT1.05—1.88，DA2.35—3.99，三者方向重复且幅度小；由固定改为按n/(n+2)收缩的三变量中位数校准，系数0.7/0.8/0.8，中心85%、缩幅残差15%，保留短历史的不确定性。',body='''r = ha-hf
base = current + np.median(r.mean(axis=1),axis=0)*np.array([0.70,0.80,0.80])*(len(hf)/(len(hf)+2.))
outcomes = np.concatenate([base[None],base[None]+0.70*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.85,np.full(len(hf),0.15/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH,WEEK,27,'负荷六日日均误差−7.02至−18.17均负，LT六日亦负；DA正负混合且均偏很小；将负荷/LT中心系数1.25/0.90提高至1.45/1.10，仍按n/(n+4)收缩，保留残差和原DA处理，不假设末日较小负差代表趋势。',edits=[('np.array([1.25,0.90,0.50])','np.array([1.45,1.10,0.50])')])
record(BRANCH,WEEK,28,'LT六日日均实际减预测1.66—2.08且MAE等于偏差1.83，负荷和DA没有稳定方向；仅将LT中位数校准收缩n/(n+0.5)改为n/(n+0.25)，继续原联合残差，依然不把六天稳定视为无误差。',edits=[('(len(hf)/(len(hf)+0.5))','(len(hf)/(len(hf)+0.25))')])
record(BRANCH,WEEK,29,'负荷六日日均误差正负各三天，均偏0.27而MAE4.23；DA均偏−0.02且日均也正负混合，LT则六日均低估；删除负荷与DA原本很弱的全局平移，保留单独LT校准及联合残差，避免将近零样本均值当成偏差。',edits=[('np.array([0.40,0.,0.50])','np.array([0.,0.,0.])')])
record(BRANCH,WEEK,30,'负荷六日日均实际减预测2.44—5.33，实际/预测1.015—1.031；LT六日均低估0.94—1.90；DA均偏约零且方向混合；由固定改为收缩负荷比率与LT日均中位数校准，中心70%和联合残差30%，避免给DA设置确定方向。',body='''r = ha-hf
shrink = len(hf)/(len(hf)+3.)
base = current.copy()
ratio = np.median(safe_ratio(ha[:,:,0],hf[:,:,0]).mean(axis=1))
base[:,0] *= 1. + 0.85*shrink*(np.clip(ratio,0.6,1.5)-1.)
base[:,1] += 0.80*shrink*np.median(r[:,:,1].mean(axis=1))
noise = (r-r.mean(axis=0))*np.array([0.80,0.60,0.80])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.70,np.full(len(hf),0.30/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,31,'LT六日日均误差均负−0.19至−2.13，DA五日负且中位数约−6.71但有8.44反向日；负荷均偏很小；将LT/DA中心系数0.75/0.15调到1.00/0.45，继续n/(n+4)收缩和原残差，避免把价格方向当作确定性。',edits=[('np.array([0.,0.75,0.15])','np.array([0.,1.00,0.45])')])
record(BRANCH,WEEK,32,'LT六日日均实际减预测−2.69至−2.86、DA−10.52至−12.54，MAE均等于偏差；负荷只有小幅不稳定误差；补充LT中位数0.9倍校准，并将DA系数0.35与n/(n+5)改为0.85与n/(n+2)，保留价格残差，不据六天稳定取消收缩。',edits=[('base[:,2] += 0.35*np.median(r[:,:,2].mean(axis=1))*(len(hf)/(len(hf)+5.))','base[:,1] += 0.90*np.median(r[:,:,1].mean(axis=1))*(len(hf)/(len(hf)+2.))\n    base[:,2] += 0.85*np.median(r[:,:,2].mean(axis=1))*(len(hf)/(len(hf)+2.))')])
record(BRANCH,WEEK,33,'DA六日日均实际减预测9.59—11.27，MAE10.56接近低估偏差10.33，原策略DA中心为零；仅加入0.90倍DA日均中位数乘n/(n+2)的平移，保留既有负荷校准及联合残差，以收缩处理六日样本局限。',edits=[('base = current+shift','shift[2] = 0.90*np.median(r[:,:,2].mean(axis=1))*(len(hf)/(len(hf)+2.))\n    base = current+shift')])
record(BRANCH,WEEK,34,'负荷六日均差五正一负，平均低估1.06而MAE4.50；LT和DA近无偏且方向混合；从固定改为弱负荷中位数校准和20%缩幅联合残差，负荷中心按n/(n+5)强收缩，避免把末几日正差外推为上升趋势。',body='''r = ha-hf
base = current.copy()
base[:,0] += 0.50*np.median(r[:,:,0].mean(axis=1))*(len(hf)/(len(hf)+5.))
noise = (r-r.mean(axis=0))*np.array([0.70,0.50,0.60])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.80,np.full(len(hf),0.20/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH,WEEK,35,'负荷六日日均误差−9.07至−19.59均负，DA−34.77至−39.77且MAE等于偏差37.26，LT接近无偏；将负荷/DA中心系数1.10/1.25提高至1.30/1.50，保持n/(n+4)收缩及联合残差，响应重复偏差但不推断其进一步扩大。',edits=[('np.array([1.10,0.,1.25])','np.array([1.30,0.,1.50])')])
record(BRANCH,WEEK,36,'LT六日日均实际减预测−1.44、−0.04、−1.86、−0.62、−0.97、−0.82均非正；负荷和DA正负交替、均偏小；只将LT校准n/(n+1.5)改为n/(n+1)，保留原全幅残差，承认LT误差MAE2.23仍大于偏差0.96。',edits=[('(len(hf)/(len(hf)+1.5))','(len(hf)/(len(hf)+1.))')])
record(BRANCH,WEEK,37,'负荷六日低估0.42—1.38、LT低估1.84—2.06，DA日均实际减预测−17.13至−33.46均负且MAE29.57接近偏差26.21；由固定改为三变量收缩中位数校准，系数0.55/0.90/0.80，70%中心与30%联合残差，不假设偏差会持续扩大。',body='''r = ha-hf
base = current + np.median(r.mean(axis=1),axis=0)*np.array([0.55,0.90,0.80])*(len(hf)/(len(hf)+2.))
noise = (r-r.mean(axis=0))*np.array([0.60,0.60,0.85])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.70,np.full(len(hf),0.30/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH,WEEK,38,'负荷前三日日均误差约−0.81至−0.10，后三日15.55—16.60，六天不能确定高负荷状态会延续；LT六日负，DA六日负但MAE127.92很大；由固定改为40%原预测加60%逐日联合误差情景，误差按0.65/0.90/0.60及n/(n+3)收缩，同时保留两类负荷观察而不只跟随末三日。',body='''r = ha-hf
shrink = len(hf)/(len(hf)+3.)
scenarios = current[None] + shrink*r*np.array([0.65,0.90,0.60])
outcomes = np.concatenate([current[None],scenarios],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.40,np.full(len(hf),0.60/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH,WEEK,39,'LT六日日均实际减预测1.32—1.82，MAE1.67接近低估偏差1.55；负荷误差很小，DA有14.01的反向日；仅将LT中心系数1.10改为1.40，仍按n/(n+4)收缩并保留完整联合残差，不外推价格单日变化。',edits=[('np.array([0.,1.10,0.])','np.array([0.,1.40,0.])')])
record(BRANCH,WEEK,40,'负荷六日日均实际减预测−2.88至−3.85，MAE3.46与偏差3.43接近，原策略未校准负荷；DA虽然五日负但波动MAE114.96很大；仅增加负荷中位数0.90倍校准并沿用n/(n+1)，保留现有LT与噪声，避免假定DA未来方向。',edits=[('np.array([0.,1.00,0.])','np.array([0.90,1.00,0.])')])

record(BRANCH,WEEK,41,'负荷比0.931—0.933稳定且已有比率校准；LT六日低估1.36—1.87，DA六日高估2.23—4.12；仅将LT/DA中心系数1.00/0.60提高至1.10/0.85，保持n/(n+2)收缩和负荷比率处理，不因重复小偏差取消残差。',edits=[('np.array([0.,1.0,0.60])','np.array([0.,1.10,0.85])')])
record(BRANCH,WEEK,42,'LT六日日均实际减预测1.87—2.62且MAE等于偏差2.28；负荷均偏0.40很小、DA日均有正有负；仅把LT中心系数1.25提高至1.50，继续n/(n+4)收缩以及原残差，避免对无稳定方向的DA增加校准。',edits=[('np.array([0.25,1.25,0.])','np.array([0.25,1.50,0.])')])
record(BRANCH,WEEK,43,'DA日均误差−19.27、78.81、30.14、−78.08、−6.25、−8.26大幅换向，均偏0.48远小于MAE135.85；六日块均值未必是持久分时偏差；将既有DA块偏移系数0.35降为0.15，保留全局校准和联合残差，不据块均值外推持续结构。',edits=[('base[:,2] += 0.35*(len(hf)/(len(hf)+3.))','base[:,2] += 0.15*(len(hf)/(len(hf)+3.))')])
record(BRANCH,WEEK,44,'负荷六日日均实际减预测−13.42至−17.54，MAE15.53与偏差15.50相近；LT也同向，而DA有31.07反向日并且MAE151.07；只将负荷中心系数1.00改为1.10，沿用n/(n+1)与原价格情景，不假设DA大负差会延续。',edits=[('np.array([1.00,1.00,0.])','np.array([1.10,1.00,0.])')])
record(BRANCH,WEEK,45,'LT六日日均实际减预测−1.19至−1.77，MAE1.61接近偏差1.45；DA均偏4.62但MAE125.57，负荷均偏亦小；只将LT中位数中心系数1.25提高到1.45，保留n/(n+4)及原DA弱校准与残差，六日不足以识别DA持续偏差。',edits=[('np.array([0.,1.25,0.10])','np.array([0.,1.45,0.10])')])
record(BRANCH,WEEK,46,'DA六日日均实际减预测−16.01至−35.98均负，MAE34.16与偏差28.38较接近；负荷与LT方向混合；仅把DA中心系数1.15提高至1.25，仍用n/(n+2)收缩和原联合噪声，不追随任一单日负差。',edits=[('np.array([0.,0.,1.15])','np.array([0.,0.,1.25])')])
record(BRANCH,WEEK,47,'LT六日日均低估1.82—3.51，负荷六日也低估9.35—14.20；DA日均正负各三天且MAE133.73远大于偏差2.88；保留既有负荷校准，把LT中心系数1.00提高为1.25并去除DA0.15全局漂移，继续联合情景表示DA不确定性。',edits=[('np.array([0.,1.00,0.15])','np.array([0.,1.25,0.])')])
record(BRANCH,WEEK,48,'负荷六日日均实际减预测1.03、0.34、2.67、3.35、−1.29、2.40，五日正但存在反向且MAE4.65；LT已有一致方向校准；仅加入负荷日均中位数0.50倍乘n/(n+4)的中心平移，保留已有分布和价格处理，限制短历史偏差的影响。',edits=[('base = current+shift','shift[:,0] = 0.50*np.median(r[:,:,0].mean(axis=1))*(len(hf)/(len(hf)+4.))\n    base = current+shift')])
record(BRANCH,WEEK,49,'负荷六日日均实际减预测−11.99至−13.54且MAE等于偏差12.79，实际/预测0.933—0.936；LT和DA也有重复偏差但已校准；仅将负荷中心系数0.90提高到1.05，保留n/(n+0.5)收缩和原残差，不依据六日稳定宣称未来完全相同。',edits=[('np.array([0.90,1.0,0.90])','np.array([1.05,1.0,0.90])')])
record(BRANCH,WEEK,50,'负荷与LT近无偏，DA六日日均实际减预测0.22、−2.88、−0.49、−0.06、−1.18、−5.36，五日负但均偏仅1.62、MAE20.73；仅加入DA中位数0.35倍并沿用n/(n+6)强收缩，保持联合残差，避免把小偏移视为主导误差。',edits=[('np.array([0.,0.,0.])','np.array([0.,0.,0.35])')])
