"""Kov: explicit week 25 case decisions; no candidate search or evaluation."""
from record_fourteen_day_proposals import record

BRANCH = 'without_attribution'
WEEK = 25

record(BRANCH,WEEK,1,
    '001：负荷日均误差正负混合，日前日均误差−126至59且MAE144.39；实际正偏差费用742302元不能单独定位原因。保留温和负荷中心，将联合中心化残差权重从0.30提高到0.40，表达价差不确定性；不推断负向偏差持续。',
    edits=[('weights = np.r_[0.70,np.full(len(hf),0.30/len(hf))]', 'weights = np.r_[0.60,np.full(len(hf),0.40/len(hf))]')])
record(BRANCH,WEEK,2,
    '002：六日负荷实际减预测从−0.36到23.39，后五日均为正；日前后五日也为正，MAE26.37。原策略只保留零中心噪声，新增收缩后的负荷与日前日均中位数校准，系数0.85和0.45；不线性外推增长。',
    edits=[('outcomes = np.concatenate([current[None], current[None]+noise],axis=0)', 'base = current+np.median(r.mean(axis=1),axis=0)*np.array([0.85,0.,0.45])*(len(hf)/(len(hf)+4.))\n    outcomes = np.concatenate([base[None], base[None]+noise],axis=0)')])
record(BRANCH,WEEK,3,
    '003：负荷六日日均残差全负，范围−18.25至−5.29；日前日均正负交替且总体偏差仅−1.26。保留负荷修正但系数1.60降至1.25，避免较长历史放大均值；日前中心系数0.15改为0，保留其联合离散情景。',
    edits=[('np.array([1.60,0.,0.15])', 'np.array([1.25,0.,0.])')])
record(BRANCH,WEEK,4,
    '004：固定前版；负荷六日日均残差0.55至1.26，长协1.58至1.82，日前方向混合。加入收缩的负荷与长协中位数平移，日前仅以半幅中心化联合残差表达不确定性，残差总权重0.20；六日不足支持日前趋势。',
    body='''r = ha-hf
base = current+np.median(r.mean(axis=1),axis=0)*np.array([0.8,0.9,0.])*(len(hf)/(len(hf)+3.))
noise = (r-r.mean(axis=0))*np.array([0.7,0.5,0.5])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.80,np.full(len(hf),0.20/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH,WEEK,5,
    '005：固定前版；日前六日日均残差均负（−10.82至−2.34），长协均正，负荷偏差近零。采用日前0.65、长协0.80的收缩日均中位数校准，负荷不平移；20%联合中心化残差保留有限误差风险，不能保证六日偏差延续。',
    body='''r = ha-hf
base = current+np.median(r.mean(axis=1),axis=0)*np.array([0.,0.80,0.65])*(len(hf)/(len(hf)+3.))
noise = (r-r.mean(axis=0))*np.array([0.6,0.5,0.6])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.80,np.full(len(hf),0.20/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH,WEEK,6,
    '006：固定前版；长协六日日均残差1.00至1.56，负荷总体偏差0.016，日前MAE96.85且日均方向交替。只平移长协中心并收缩，加入30%中心化联合残差，日前幅度0.8；不以总体小偏差忽略日前离散度。',
    body='''r = ha-hf
base = current+np.median(r.mean(axis=1),axis=0)*np.array([0.,0.85,0.])*(len(hf)/(len(hf)+3.))
noise = (r-r.mean(axis=0))*np.array([0.7,0.6,0.8])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.70,np.full(len(hf),0.30/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH,WEEK,7,
    '007：负荷日均残差稳定负向（−15.54至−11.40），支持保留现有中心；日前MAE125.84而均值偏差7.97，噪声比方向证据更突出。仅将日前中心化残差幅度0.85增至0.95，负荷及长协幅度不变；不据实际费用宣称因果改善。',
    edits=[('base[None]+0.85*(r-r.mean(axis=0))', 'base[None]+np.array([0.85,0.85,0.95])*(r-r.mean(axis=0))')])
record(BRANCH,WEEK,8,
    '008：六日负荷残差−16.54至−12.66、日前27.44至34.13，两个方向重复且离散度较小。将中心系数1.15/1.20均改为1、收缩分母增量3改为1，提高短窗口修正而不让长窗口校准超过观测中位数；保留残差情景承认样本有限。',
    edits=[('np.array([1.15,0.,1.20])*(len(hf)/(len(hf)+3.))', 'np.array([1.,0.,1.])*(len(hf)/(len(hf)+1.))')])
record(BRANCH,WEEK,9,
    '009：负荷六日日均残差全负（−3.10至−0.77），日前总体偏差0.032且方向混合。原中心系数全零，新增0.75倍收缩负荷均值修正；保持价格中心和已有联合残差，避免把微小价格均值当作信号。',
    edits=[('np.array([0.,0.,0.])', 'np.array([0.75,0.,0.])')])
record(BRANCH,WEEK,10,
    '010：负荷六日日均误差−1.33至−0.52，长协也全负；日前MAE132.22且方向不稳。原策略不修正负荷，加入0.85倍收缩负荷日均中位数校准，保留长协及日前现有处理；六日小幅稳定负荷偏差仅支持有限修正。',
    edits=[('np.array([0.,1.15,0.25])', 'np.array([0.85,1.15,0.25])')])
record(BRANCH,WEEK,11,
    '011：固定前版；日前六日日均残差22.16至39.71均为正，长协全负，负荷日均正负混合且MAE20.95。新增收缩的长协和日前中位数校准（0.8和0.85），负荷仅保留联合残差，残差总权重0.35；不将六日价格偏差视作长期定值。',
    body='''r = ha-hf
base = current+np.median(r.mean(axis=1),axis=0)*np.array([0.,0.8,0.85])*(len(hf)/(len(hf)+3.))
noise = (r-r.mean(axis=0))*np.array([0.9,0.5,0.7])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.65,np.full(len(hf),0.35/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH,WEEK,12,
    '012：负荷六日日均残差12.86至14.74、日前25.69至30.51，稳定支持正向校准。现有1.10和1.12系数在较长历史可超出经验中心，均改为1.0保留同一收缩和残差结构；不把重复方向当作应过量校准的证据。',
    edits=[('np.array([0.75,0.,1.12])', 'np.array([0.75,0.,1.0])'),('shift[0] = 1.10*', 'shift[0] = 1.0*')])
record(BRANCH,WEEK,13,
    '013：日前六日日均残差均负，−136.47的单日偏差较其余日显著；负荷偏差近零，长协稳定负向。保留中位数防止该单日主导，把日前中心系数0.35增至0.65并维持四日收缩；现有噪声继续表达MAE153.69的不确定性。',
    edits=[('base[:,2] += 0.35*', 'base[:,2] += 0.65*')])
record(BRANCH,WEEK,14,
    '014：固定前版；负荷日均残差−3.92至−2.46、长协−2.76至−2.46均负，日前方向混合且单日79.64推高均值。加入负荷及长协0.9倍收缩中位数校准，日前不平移而以0.8幅度联合残差入模，残差权重0.25。',
    body='''r = ha-hf
base = current+np.median(r.mean(axis=1),axis=0)*np.array([0.9,0.9,0.])*(len(hf)/(len(hf)+2.))
noise = (r-r.mean(axis=0))*np.array([0.7,0.5,0.8])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.75,np.full(len(hf),0.25/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH,WEEK,15,
    '015：负荷日均残差五负一正、均值−1.524，四个时段块也全负；日前误差小且方向混合。原策略只改长协，补入0.60倍收缩负荷中位数校准，保留价格和离散结构；正向一天限制了修正强度。',
    edits=[('np.array([0.,1.10,0.])', 'np.array([0.60,1.10,0.])')])
record(BRANCH,WEEK,16,
    '016：负荷日均残差15.70至16.45稳定，保留原负荷修正；日前日均−36.03至69.39并交替，总体偏差相对MAE106.64较小。删除0.35倍日前中位数中心平移，仍保留日前联合残差；六日不支持有把握的方向预测。',
    edits=[('shift[2] = 0.35*np.median(r[:,:,2].mean(axis=1))*(len(hf)/(len(hf)+3.))', 'shift[2] = 0.')])
record(BRANCH,WEEK,17,
    '017：长协日均残差2.73至3.19高度一致，日前五负一正，负荷幅度大且方向混合。把长协中心系数1.20改1.0并将收缩增量3改1，短窗略加强而长窗不过量；日前系数0.90改0.65，维持较保守方向校准。',
    edits=[('np.array([0.,1.20,0.90])*(len(hf)/(len(hf)+3.))', 'np.array([0.,1.0,0.65])*(len(hf)/(len(hf)+1.))')])
record(BRANCH,WEEK,18,
    '018：固定前版；负荷日均0.82至1.41、长协1.17至1.77均正，日前六日非正但从−63.38到−0.04变化明显。采用收缩中位数校准（负荷0.8、长协0.8、日前0.55）及35%联合残差；日前不按−27.985的总体残差全额外推。',
    body='''r = ha-hf
base = current+np.median(r.mean(axis=1),axis=0)*np.array([0.8,0.8,0.55])*(len(hf)/(len(hf)+3.))
noise = (r-r.mean(axis=0))*np.array([0.6,0.5,0.85])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.65,np.full(len(hf),0.35/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH,WEEK,19,
    '019：负荷日均残差−9.67至13.19且三正三负，总体均值0.533远小于MAE25.33；长协日均全正。去掉原0.35倍负荷中心平移，保留负荷联合残差及既有长协校准；不从比例均值偏高推定总负荷持续低估。',
    edits=[('np.array([0.35,1.30,0.])', 'np.array([0.,1.30,0.])')])
record(BRANCH,WEEK,20,
    '020：长协六日日均残差0.66至2.01全正，日前总体偏差0.006，负荷日均方向混合。保持负荷及日前无平移，将只作用于长协的收缩增量5降至2，增大有限校准；保留联合噪声不假设未来仍保持同一偏差。',
    edits=[('np.array([0.,1.00,0.])*(len(hf)/(len(hf)+5.))', 'np.array([0.,1.00,0.])*(len(hf)/(len(hf)+2.))')])
record(BRANCH,WEEK,21,
    '021：负荷日均残差五正一负，均值6.123但MAE26.59；长协均正，日前方向混合且离散较大。仅在原中心新增0.60倍收缩负荷中位数，保留现有价格与情景处理；不采用偏高比例均值作全额乘法修正。',
    edits=[('np.array([0.,1.20,0.45])', 'np.array([0.60,1.20,0.45])')])
record(BRANCH,WEEK,22,
    '022：日前六日日均残差−37.83至−35.32稳定，保持已有日前校准；负荷六日也全负但MAE19.45，方向证据强于幅度精度。将负荷中心系数0改0.65并保留四日收缩，长协仍不平移。',
    edits=[('np.array([0.,0.,1.0])', 'np.array([0.65,0.,1.0])')])
record(BRANCH,WEEK,23,
    '023：负荷日均残差四负两正，均值−5.63，前两个时段块约−12但末块为正；日前六日全正、长协全负。原策略没有负荷中心，加入0.45倍收缩日均中位数负荷校准，不将时段差异逐小时拟合，保留联合残差。',
    edits=[('np.array([0.,1.15,1.05])', 'np.array([0.45,1.15,1.05])')])
record(BRANCH,WEEK,24,
    '024：固定前版；负荷日均3.06至3.76、长协1.52至1.98均正，日前六日均负且MAE104.81。新增收缩中位数校准（0.9、0.85、0.7），日前仍使用0.85幅度联合残差和35%残差权重；不以−98.14的单日决定中心。',
    body='''r = ha-hf
base = current+np.median(r.mean(axis=1),axis=0)*np.array([0.9,0.85,0.7])*(len(hf)/(len(hf)+2.))
noise = (r-r.mean(axis=0))*np.array([0.7,0.5,0.85])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.65,np.full(len(hf),0.35/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH,WEEK,25,
    '025：固定前版；负荷六日日均2.23至3.46、长协−1.61至−0.65方向稳定，日前五正一负且MAE20.07。新增负荷0.9、长协0.85、日前0.5倍收缩中位数校准，辅以25%联合残差；日前强度低于两项更稳定的输入。',
    body='''r = ha-hf
base = current+np.median(r.mean(axis=1),axis=0)*np.array([0.9,0.85,0.5])*(len(hf)/(len(hf)+3.))
noise = (r-r.mean(axis=0))*np.array([0.7,0.6,0.7])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.75,np.full(len(hf),0.25/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH,WEEK,26,
    '026：负荷六日均负、长协和日前均正；日前日均1.67至4.94，标准差4.65高于均值残差3.44。保留三个校准方向，仅将日前中心系数1.10降至0.90，减弱小样本幅度确信；残差和负荷、长协处理沿用。',
    edits=[('np.array([0.95,1.10,1.10])', 'np.array([0.95,1.10,0.90])')])
record(BRANCH,WEEK,27,
    '027：负荷六日日均全负但−20.10至−1.89幅度变化大，长协六日全正；日前三正三负。把负荷/长协中心系数1.45/1.40改1/1，收缩增量4改1，使六日修正相近而较长历史不放大经验均值；继续无日前中心。',
    edits=[('np.array([1.45,1.40,0.])*(len(hf)/(len(hf)+4.))', 'np.array([1.,1.,0.])*(len(hf)/(len(hf)+1.))')])
record(BRANCH,WEEK,28,
    '028：负荷六日日均3.96至4.79、长协1.69至1.98，日前−36.91至−22.40，各自方向重复。中心系数改为1/1/0.85，收缩增量4降2，增加六日有限修正且限制负荷和长协超过经验中心；保留日前噪声表达幅度变化。',
    edits=[('np.array([1.10,1.20,0.85])*(len(hf)/(len(hf)+4.))', 'np.array([1.,1.,0.85])*(len(hf)/(len(hf)+2.))')])
record(BRANCH,WEEK,29,
    '029：负荷总体残差0.63但MAE21.31、日均正负混合；实际缺额费用55197、超额52243提示两侧均发生费用，不构成校准因果证据。保持无负荷平移及已有长协校准，将联合残差总权重0.40改0.50，以体现双侧不确定性。',
    edits=[('weights = np.r_[0.60,np.full(len(hf),0.40/len(hf))]', 'weights = np.r_[0.50,np.full(len(hf),0.50/len(hf))]')])
record(BRANCH,WEEK,30,
    '030：固定前版；负荷日均残差1.86至5.89、长协1.02至1.27均正，日前方向混合且MAE18.80。新增负荷0.8、长协0.9倍收缩中位数校准，日前中心不移动；25%联合残差保留负荷及价格离散性，不外推最后一日价格负差。',
    body='''r = ha-hf
base = current+np.median(r.mean(axis=1),axis=0)*np.array([0.8,0.9,0.])*(len(hf)/(len(hf)+3.))
noise = (r-r.mean(axis=0))*np.array([0.8,0.5,0.7])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.75,np.full(len(hf),0.25/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH,WEEK,31,
    '031：固定前版；负荷六日日均9.38至12.63均正，长协均负但波动较大，日前整体偏差0.033且方向混合。加入负荷0.95、长协0.70倍收缩中位数校准，日前无平移；25%联合残差保留短窗口不确定性。',
    body='''r = ha-hf
base = current+np.median(r.mean(axis=1),axis=0)*np.array([0.95,0.70,0.])*(len(hf)/(len(hf)+1.))
noise = (r-r.mean(axis=0))*np.array([0.7,0.6,0.7])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.75,np.full(len(hf),0.25/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
record(BRANCH,WEEK,32,
    '032：负荷日均五负一正，四时段均负但总体幅度仅1.164；长协和日前六日稳定负向。将负荷中心的末两日混合改为全历史日均中位数、系数0.25改0.55，以重复方向作有限修正而不赋予末两日额外权重；价格处理保留。',
    edits=[('(0.65*np.median(r.mean(axis=1),axis=0)+0.35*r[-2:].mean(axis=(0,1)))*np.array([0.25,0.,0.])', 'np.median(r.mean(axis=1),axis=0)*np.array([0.55,0.,0.])')])
record(BRANCH,WEEK,33,
    '033：日前六日日均残差8.96至10.84一致，负荷六日均负，长协方向混合。日前中心系数1.10改1.0且收缩增量2改1，使六日修正略增加、长历史不超出中位数；保留负荷和联合残差，六日不足消除波动风险。',
    edits=[('shift[2] = 1.10*np.median(r[:,:,2].mean(axis=1))*(len(hf)/(len(hf)+2.))', 'shift[2] = np.median(r[:,:,2].mean(axis=1))*(len(hf)/(len(hf)+1.))')])
record(BRANCH,WEEK,34,
    '034：负荷六日日均残差0.64至2.93全正，价格误差均值小且日前日均正负混合。负荷中心系数0.40提高0.80，日前0.40改0；保留四日收缩及现有噪声，不把最后两日较大负荷误差当作增长趋势。',
    edits=[('np.array([0.40,0.,0.40])', 'np.array([0.80,0.,0.])')])
record(BRANCH,WEEK,35,
    '035：日前六日日均残差−39.83至−36.33稳定，保留其强校准；负荷日均四负两正且MAE19.04远高于平均偏差2.68。负荷全局中心系数1.30降0.50，保留已有时段收缩和联合残差；不把小样本负荷中位数放大。',
    edits=[('np.array([1.30,0.,0.])', 'np.array([0.50,0.,0.])')])
record(BRANCH,WEEK,36,
    '036：负荷总体残差0.056、日前−0.23且日均方向混合，长协六日全负，保留长协校准。六日负荷和日前MAE均约4.25，单个经验日形状有限，将联合残差总权重0.55降0.40以收缩经验分布，仍不新增方向校准。',
    edits=[('weights = np.r_[0.45,np.full(len(hf),0.55/len(hf))]', 'weights = np.r_[0.60,np.full(len(hf),0.40/len(hf))]')])
record(BRANCH,WEEK,37,
    '037：负荷六日日均0.76至1.37、长协1.71至2.22、日前−34.55至−22.87，方向全部重复。中心系数改0.90/1/1并将收缩增量3改1，提高六日修正且限制价格校准不超经验中位数；维持噪声承认日前幅度仍变。',
    edits=[('np.array([0.90,1.15,1.15])*(len(hf)/(len(hf)+3.))', 'np.array([0.90,1.,1.])*(len(hf)/(len(hf)+1.))')])
record(BRANCH,WEEK,38,
    '038：负荷日均15.67至16.30稳定正向，长协五负一正；日前四正两负、−68.73单日使总体均值转负，MAE94.92。将日前中心系数0.25归零，保留日前完整中心化联合残差及既有负荷/长协校准，不假设其任一方向持续。',
    edits=[('np.array([1.25,1.10,0.25])', 'np.array([1.25,1.10,0.])')])
record(BRANCH,WEEK,39,
    '039：负荷日均五正一负但均值1.596相对MAE21.72很小，长协六日全正，日前混合且尾部大。只新增0.40倍收缩负荷中位数中心，价格及噪声沿用；不使用负荷比例均值作大幅校准。',
    edits=[('np.array([0.,1.40,0.65])', 'np.array([0.40,1.40,0.65])')])
record(BRANCH,WEEK,40,
    '040：负荷与长协日均六日全负，日前五负一正但标准差140.77、MAE104.89，均值不足概括尾部。保持现有中心，仅将日前中心化残差幅度0.8提高到1.0，负荷和长协仍0.8；不据五日同向而缩窄价格分布。',
    edits=[('base[None]+0.8*(r-r.mean(axis=0))', 'base[None]+np.array([0.8,0.8,1.0])*(r-r.mean(axis=0))')])
record(BRANCH,WEEK,41,
    '041：负荷日均稳定负向，长协六日正向，日前六日负向但−4.73单日较其余更大。价格中心由所有小时均值改为日均残差中位数，保留原系数、收缩和负荷单独处理，减少单日对两项价格中心的影响；方向重复不等于幅度恒定。',
    edits=[('r.mean(axis=(0,1))*np.array([0.,1.10,1.00])', 'np.median(r.mean(axis=1),axis=0)*np.array([0.,1.10,1.00])')])
record(BRANCH,WEEK,42,
    '042：负荷六日日均3.07至3.74、长协2.27至2.64、日前−28.30至−26.38均稳定。中心系数1.20/1.50/1.40改为全1，收缩增量4改0.75，改善短窗负荷和日前修正同时限制长窗过量校准；继续保留经验残差。',
    edits=[('np.array([1.20,1.50,1.40])*(len(hf)/(len(hf)+4.))', 'np.array([1.,1.,1.])*(len(hf)/(len(hf)+0.75))')])
record(BRANCH,WEEK,43,
    '043：负荷四日日均明显负向、两日仅0.29和0.81，四时段均负；日前五负一正但MAE112.20。原全局中心为零，新增负荷0.65、日前0.35倍收缩日均中位数校准，长协仍不移动；保留既有时段修正与联合残差，不据实际超额费用作因果断言。',
    edits=[('r.mean(axis=(0,1))*np.array([0.,0.,0.])*(len(hf)/(len(hf)+0.5))', 'np.median(r.mean(axis=1),axis=0)*np.array([0.65,0.,0.35])*(len(hf)/(len(hf)+3.))')])
record(BRANCH,WEEK,44,
    '044：负荷日均四正两负、总体残差0.906相对MAE18.67很小；长协六日约2，日前1.55至5.32也均正。负荷中心系数1.10降0.40，日前由0增0.65；保留收缩和情景，把校准强度转向方向更一致的价格证据。',
    edits=[('np.array([1.10,1.00,0.])', 'np.array([0.40,1.00,0.65])')])
record(BRANCH,WEEK,45,
    '045：长协六日日均−1.81至−1.28稳定；负荷偏差近零，日前四负两正且MAE121.62、标准差178.23。保留中心及零负荷平移，将联合残差权重0.35增至0.45，增加对日前广泛离散性的表达，不外推负向日均为固定价格趋势。',
    edits=[('weights = np.r_[0.65,np.full(len(hf),0.35/len(hf))]', 'weights = np.r_[0.55,np.full(len(hf),0.45/len(hf))]')])
record(BRANCH,WEEK,46,
    '046：日前六日日均−31.77至−12.53全负，负荷三正三负，长协偏差近零。日前系数1.25改1，收缩增量2改0.5，保持六日接近原修正但限制长历史超过经验中位数；不增加缺乏方向证据的负荷/长协中心。',
    edits=[('np.array([0.,0.,1.25])*(len(hf)/(len(hf)+2.))', 'np.array([0.,0.,1.])*(len(hf)/(len(hf)+0.5))')])
record(BRANCH,WEEK,47,
    '047：负荷和长协日均六日均正，保留校准；日前日均−71.46至44.06且MAE128.95，时段也正负混合。仅将日前中心化残差幅度0.85增1.0，保留零日前中心和其他幅度，避免对宽分布低估而不假设尾部持续。',
    edits=[('np.array([1.05,0.85,0.85])', 'np.array([1.05,0.85,1.0])')])
record(BRANCH,WEEK,48,
    '048：负荷六日正向但最后一日仅2.49，长协全负；日前前五日8.10至10.72，末日−60.56，方向存在新冲突。日前中心系数1.15降0.60、残差幅度0.50增0.85，保留中位数和已有负荷校准，不将单日反转判定为永久改变。',
    edits=[('np.array([0.85,1.00,1.15])', 'np.array([0.85,1.00,0.60])'),('np.array([1.00,0.50,0.50])', 'np.array([1.00,0.50,0.85])')])
record(BRANCH,WEEK,49,
    '049：负荷六日日均−13.32至−12.42、标准差2.01，原中心已近完整校准；两项价格也日均全负但仍有小时波动。仅将负荷中心化残差幅度0.90降0.70，价格残差仍0.90，有限收缩六个经验日的负荷形状而保留价格不确定性。',
    edits=[('base[None]+0.9*(r-r.mean(axis=0))', 'base[None]+np.array([0.7,0.9,0.9])*(r-r.mean(axis=0))')])
record(BRANCH,WEEK,50,
    '050：固定前版；长协六日日均2.18至2.45稳定正向，负荷总体残差0.023且日均混合，日前方向混合、MAE19.18。新增长协0.90倍收缩中位数校准，负荷/日前中心不动；20%联合残差保留有限价格波动，不以两天正日前偏差推断趋势。',
    body='''r = ha-hf
base = current+np.median(r.mean(axis=1),axis=0)*np.array([0.,0.90,0.])*(len(hf)/(len(hf)+2.))
noise = (r-r.mean(axis=0))*np.array([0.6,0.5,0.65])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.80,np.full(len(hf),0.20/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
