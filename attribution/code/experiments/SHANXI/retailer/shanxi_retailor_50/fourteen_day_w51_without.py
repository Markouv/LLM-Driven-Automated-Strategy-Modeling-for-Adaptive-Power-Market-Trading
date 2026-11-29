"""Kov: week 51 without-attribution, explicitly reasoned one proposal per case."""
from record_fourteen_day_proposals import record

BRANCH = 'without_attribution'
WEEK = 51

record(BRANCH,WEEK,1,
    '负荷实际减预测六日均值为-4.77至9.34 MW且总体-0.44 MW，日比率却多数大于1，不能据此断定整体低估；继承已知w49策略，将比例负荷中心改为75%全日中位残差与25%六小时块中位残差的加性中心，历史收缩分母加2，保留价格及联合噪声。六日不足以认定块形态延续。',
    edits=[('base[:,0] = current[:,0]*(1.+(ratio-1.)*len(hf)/(len(hf)+0.25))',
            'block_load = np.repeat(np.median(r[:,:,0].reshape(len(hf),4,6).mean(axis=2),axis=0),6)\n    base[:,0] = current[:,0]+(0.75*np.median(r[:,:,0].mean(axis=1))+0.25*block_load)*len(hf)/(len(hf)+2.)')])

record(BRANCH,WEEK,2,
    '六日负荷均值正负交错且总体-0.24 MW，MAE 21.05 MW；晚间块残差+11.39 MW而前三块约-4 MW，LT与DA误差均值很小；从固定策略引入小幅块负荷校准及40%配对残差情景权重，不追随末两日负荷下降，不作统一价格偏移。六日样本不能确定块偏差长期持续。',
    body='''r = ha-hf
block = np.repeat(np.median(r[:,:,0].reshape(len(hf),4,6).mean(axis=2),axis=0),6)
base = current.copy()
base[:,0] += 0.30*block*len(hf)/(len(hf)+3.)
noise = (r-r.mean(axis=0))*np.array([0.85,0.50,0.60])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.60,np.full(len(hf),0.40/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,3,
    'DA六日实际减预测均值全部为负，范围-42.98至-33.80元，四块同向；负荷均值小且变号。继承w49策略，将DA中心的历史收缩分母0.5改为0.25，使重复价格偏差更充分进入校准，保留块占比、负荷和尾部情景。六日不保证未来偏差不变。',
    edits=[('(0.80*np.median(r[:,:,2].mean(axis=1))+0.20*block_da)*len(hf)/(len(hf)+0.5)', '(0.80*np.median(r[:,:,2].mean(axis=1))+0.20*block_da)*len(hf)/(len(hf)+0.25)')])

record(BRANCH,WEEK,4,
    'DA日均误差-69.06至18.45元变号，标准差142.21元，均值无法代表小时不确定性；负荷MAE 24.60 MW。继承小幅中心校准，把联合残差情景总权重从25%提升至45%，中心权重降为55%，保持日内配对和固定报价方式。六日仅支撑较分散的内部情景，不能推断波动必然持续。',
    edits=[('weights = np.r_[0.75,np.full(len(hf),0.25/len(hf))]','weights = np.r_[0.55,np.full(len(hf),0.45/len(hf))]')])

record(BRANCH,WEEK,5,
    'DA六日日均实际减预测为-64.64、8.85、-13.25、-3.29、-39.30、28.07元，方向不稳而MAE105.99元；LT六日均为正。保留LT校准和50%配对残差情景，把DA均值系数0.20降至0.10，减少不稳的整体价格位移。未由实际交易成本推断因果或未来趋势。',
    edits=[('np.array([0.25,1.00,0.20])','np.array([0.25,1.00,0.10])')])

record(BRANCH,WEEK,6,
    '负荷六日日均实际减预测均为-11.21至-13.84 MW，四个时段块约-12 MW，绝对偏差稳定；继承价格和残差结构，将比例负荷修正换成全日中位加性偏差，收缩分母0.5，避免比例校准随当日预测负荷放大。DA波动很大，保留其较弱中心，六日证据不保证偏差延续。',
    edits=[('base[:,0] = current[:,0]*(1.+(ratio-1.)*len(hf)/(len(hf)+0.25))','base[:,0] = current[:,0]+np.median(r[:,:,0].mean(axis=1))*len(hf)/(len(hf)+0.5)')])

record(BRANCH,WEEK,7,
    'LT六日残差均约-1.7元，DA均为-1.29至-4.35元；负荷日均正负交错。继承负荷与联合情景，价格中心系数均从0.80增至1.00，价格历史收缩分母从1降为0.5，增强重复出现的小幅价格偏差修正。幅度仍由历史估计，六日不能证明持续。',
    edits=[('np.array([0.45,0.80,0.80])*len(hf)/(len(hf)+np.array([2.,1.,1.]))','np.array([0.45,1.00,1.00])*len(hf)/(len(hf)+np.array([2.,0.5,0.5]))')])

record(BRANCH,WEEK,8,
    '负荷六日残差-13.72至-15.95 MW，四块-14.10至-15.99 MW，稳定的加性偏差更直接受支持；DA六日均为正27.37至38.17元。保留现有DA修正，把比例负荷校准替换为全日中位加性残差并用0.25历史收缩，保留联合噪声和报价。不能据六日认定永久偏移。',
    edits=[('base[:,0] = current[:,0]*(1.+(ratio-1.)*len(hf)/(len(hf)+0.25))','base[:,0] = current[:,0]+np.median(r[:,:,0].mean(axis=1))*len(hf)/(len(hf)+0.25)')])

record(BRANCH,WEEK,9,
    'DA实际减预测六日日均全部为正4.74至10.62元，小时标准差28.42元；负荷及LT偏差亦同向但很小。继承其他维度，把DA中心系数0.70提高至0.90，历史收缩分母2改为1，保留残差离散度以反映小时噪声。六日同向不构成未来保证。',
    edits=[('np.array([0.80,1.00,0.70])*len(hf)/(len(hf)+np.array([1.,1.,2.]))','np.array([0.80,1.00,0.90])*len(hf)/(len(hf)+np.array([1.,1.,1.]))')])

record(BRANCH,WEEK,10,
    'DA六日残差均为负-41.58至-27.65元，四块均为负；末三日较负但不足以认定趋势。继承其他设置，将DA中心的20%最近三日成分替换为15%六小时块与85%全日中位成分，使用全历史同时温和保留时段差异，收缩不变。',
    edits=[('(0.80*np.median(r[:,:,2].mean(axis=1))+0.20*np.median(r[-min(3,len(hf)):,:,2].mean(axis=1)))','(0.85*np.median(r[:,:,2].mean(axis=1))+0.15*np.repeat(np.median(r[:,:,2].reshape(len(hf),4,6).mean(axis=2),axis=0),6))')])

record(BRANCH,WEEK,11,
    '负荷六日实际减预测均为-0.39至-0.88 MW，四块亦为负，MAE仅0.93 MW；DA日均变号。继承价格及情景，将负荷中心单独改成全日中位加性偏差、系数1和分母0.5，替代较弱的混合时段收缩，避免把很小的块差异解释为结构。六日不足以确定持续。',
    edits=[('noise = (r-r.mean(axis=0))*np.array([1.,0.5,0.7])','base[:,0] = current[:,0]+np.median(r[:,:,0].mean(axis=1))*len(hf)/(len(hf)+0.5)\n    noise = (r-r.mean(axis=0))*np.array([1.,0.5,0.7])')])

record(BRANCH,WEEK,12,
    '负荷总体残差-0.06 MW而日均变号；DA标准差138.95元、MAE108.51元，LT约-2.13元六日一致。继承中心校准，将联合残差情景总权重由50%增至60%，中心权重降至40%，不加强不稳定负荷偏移。六日的小时离散度提示情景覆盖需要，但不能保证收益。',
    edits=[('weights = np.r_[0.50,np.full(len(hf),0.50/len(hf))]','weights = np.r_[0.40,np.full(len(hf),0.60/len(hf))]')])

record(BRANCH,WEEK,13,
    '负荷六日日均残差全负，其中五日-17.05至-23.14 MW，四块亦全负；DA及LT日均方向稳定。继承价格和情景，将负荷校准系数0.55提高到0.85、历史收缩分母2降至1，以响应重复的负荷高估，保留中位数抗首日较小偏差。小时负荷仍有噪声且未来未定。',
    edits=[('np.array([0.55,0.85,1.00])*len(hf)/(len(hf)+np.array([2.,1.,0.25]))','np.array([0.85,0.85,1.00])*len(hf)/(len(hf)+np.array([1.,1.,0.25]))')])

record(BRANCH,WEEK,14,
    'DA实际减预测六日日均26.95至36.78元且四块同向，当前DA中心仅0.80倍并统一分母1；继承负荷比率、LT和噪声，把DA中心系数增至1.00并单独用0.5收缩，保留其31.45元小时标准差的情景表达。六日同向并不证明未来不变。',
    edits=[('np.array([0.,0.90,0.80])*len(hf)/(len(hf)+1.)','np.array([0.,0.90,1.00])*len(hf)/(len(hf)+np.array([1.,1.,0.5]))')])

record(BRANCH,WEEK,15,
    '负荷六日均为-14.43至-16.47 MW，保留已有负荷校准；DA日均从-47.01到29.08元，小时标准差186.10元。继承弱DA中心，将配对残差情景总权重30%增至50%，使内部情景更重视已观察波动；不将最后一次正残差视作方向变化。',
    edits=[('weights = np.r_[0.70,np.full(len(hf),0.30/len(hf))]','weights = np.r_[0.50,np.full(len(hf),0.50/len(hf))]')])

record(BRANCH,WEEK,16,
    '负荷实际减预测六日均正2.94至12.16 MW，DA均正9.38至14.09元且四块一致，LT亦小幅同向；从固定策略改为全日中位加性中心，负荷系数0.65、LT1.00、DA0.95，分别用2、1、0.5历史收缩，附35%配对残差情景。负荷小时噪声大，故其中心弱于稳定DA，不假定偏差继续。',
    body='''r = ha-hf
center = np.median(r.mean(axis=1),axis=0)
base = current+center*np.array([0.65,1.00,0.95])*len(hf)/(len(hf)+np.array([2.,1.,0.5]))
noise = (r-r.mean(axis=0))*np.array([1.00,0.60,0.70])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.65,np.full(len(hf),0.35/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,17,
    'LT六日实际减预测均为-1.56至-2.03元，四块也同向；DA日均变号且小时标准差166.46元。继承负荷、弱DA中心及残差分布，单独将LT系数0.75增至1.00、收缩分母2改为0.5。只利用重复的小价格偏差，未由成本总额推出其贡献。',
    edits=[('np.array([0.40,0.75,0.25])*(len(hf)/(len(hf)+np.array([1.5,2.,1.25])))','np.array([0.40,1.00,0.25])*(len(hf)/(len(hf)+np.array([1.5,0.5,1.25])))')])

record(BRANCH,WEEK,18,
    '负荷六日日均全部为正17.32至25.97 MW，四块由13.54至27.36 MW；末日偏高不足以支持50%最近三日加权。继承价格、收缩和联合噪声，将负荷中心改为75%全日中位与25%六小时块中位，使用全部历史并保留小幅时段差异，避免外推最近上升。',
    edits=[('load_center = 0.5*np.median(r[:,:,0].mean(axis=1))+0.5*np.median(r[-min(3,len(hf)):,:,0].mean(axis=1))','load_center = 0.75*np.median(r[:,:,0].mean(axis=1))+0.25*np.repeat(np.median(r[:,:,0].reshape(len(hf),4,6).mean(axis=2),axis=0),6)')])

record(BRANCH,WEEK,19,
    '负荷六日日均残差-3.60至-4.40 MW且四块约-4 MW，稳定加性偏差明确；DA三正三负且标准差178.44元，不加强其均值。继承价格与情景，将负荷比例校准换为全日中位加性残差，保留0.5历史收缩，避免随预测负荷成比例放大。六日不保证持续。',
    edits=[('base[:,0] = current[:,0]*(1.+1.00*(ratio-1.)*len(hf)/(len(hf)+0.5))','base[:,0] = current[:,0]+np.median(r[:,:,0].mean(axis=1))*len(hf)/(len(hf)+0.5)')])

record(BRANCH,WEEK,20,
    'DA六日残差前三日负、后三日正，总体-1.61元而MAE18.89元；无法从六日区分短期噪声与变化。继承LT稳定负偏差和负荷情景，将DA整体中心系数0.25置0，仅保留DA中心化联合残差，避免统一偏移掩盖变号。',
    edits=[('np.array([0.35,0.95,0.25])','np.array([0.35,0.95,0.00])')])

record(BRANCH,WEEK,21,
    'DA六日日均实际减预测-69.21至24.03元，四块含正21.22与负48.55元，标准差147.74元；负荷总体接近零。继承负荷、稳定LT和联合残差，将DA中心总系数0.65降至0.25，保持块占比和收缩，避免把不稳定均值过多平移至全部小时。六日不足以识别持续方向。',
    edits=[('base[:,2] = current[:,2]+0.65*','base[:,2] = current[:,2]+0.25*')])

record(BRANCH,WEEK,22,
    '负荷六日日均全部为负-2.92至-13.20 MW，但小时标准差33.21 MW；DA全部为正5.90至17.63元，LT全部小幅为负。由固定策略加入加性中位中心，负荷0.65、LT1.00、DA0.80及分别2、0.75、1.5历史收缩，40%配对残差情景保留不确定性。不外推末日较大DA残差。',
    body='''r = ha-hf
base = current+np.median(r.mean(axis=1),axis=0)*np.array([0.65,1.00,0.80])*len(hf)/(len(hf)+np.array([2.,0.75,1.5]))
noise = (r-r.mean(axis=0))*np.array([0.85,0.60,0.85])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.60,np.full(len(hf),0.40/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,23,
    'DA六日日均从-95.04至33.32元跨越零，MAE129.84元；LT六日稳定为负，负荷变号。继承LT和负荷，将DA中心系数0.40降至0.15并把联合残差总权重35%增至50%，降低不稳均值、保留离散情景；不把六日变化外推为趋势。',
    edits=[('np.array([0.30,0.9,0.40])','np.array([0.30,0.9,0.15])'),('weights = np.r_[0.65,np.full(len(hf),0.35/len(hf))]','weights = np.r_[0.50,np.full(len(hf),0.50/len(hf))]')])

record(BRANCH,WEEK,24,
    'DA六日三正三负，日均-59.48至27.11元，标准差138.67元；负荷总体+0.13 MW也接近零。继承LT校准和配对残差，把DA统一中心系数0.35降至0.10，避免日中位与均值受少数日影响时整体偏移。六日不足以确定新的价格偏差。',
    edits=[('np.array([0.25,1.00,0.35])','np.array([0.25,1.00,0.10])')])

record(BRANCH,WEEK,25,
    '负荷六日残差均为负-0.58至-1.35 MW，LT均正1.61至2.03元，DA均正2.30至4.46元；各维度小偏差重复。继承DA和情景，把负荷及LT中心系数从0.80升至1.00、两者收缩分母1降至0.5；仍用中位数和历史长度收缩，不假定偏差永久。',
    edits=[('np.array([0.80,0.8,1.00])*len(hf)/(len(hf)+np.array([1.,1.,0.75]))','np.array([1.00,1.00,1.00])*len(hf)/(len(hf)+np.array([0.5,0.5,0.75]))')])

record(BRANCH,WEEK,26,
    'DA六日五日日均为负，四块也均负，但标准差207.04元，末两日-92.69与-46.27元不能代表持续幅度；既有策略未校准DA中心。保留负荷、LT与噪声，加入0.20倍全日中位DA残差并用分母3收缩，只作弱方向修正，不增加最近日权重。',
    edits=[('outcomes = np.concatenate([base[None],base[None]+np.array([0.50,0.50,0.90])*(r-r.mean(axis=0))],axis=0)','base[:,2] += 0.20*np.median(r[:,:,2].mean(axis=1))*len(hf)/(len(hf)+3.)\n    outcomes = np.concatenate([base[None],base[None]+np.array([0.50,0.50,0.90])*(r-r.mean(axis=0))],axis=0)')])

record(BRANCH,WEEK,27,
    'DA六日日均三正三负，整体-3.82元相对MAE128.75元很小，块残差也变号；LT六日约+2.5元一致。保留负荷、LT和55%配对残差，把DA中位中心系数0.25置0，避免把无稳定方向的微小样本均值解释为校准信号。',
    edits=[('base[:,2] = current[:,2]+0.25*np.median(r[:,:,2].mean(axis=1))*len(hf)/(len(hf)+3.)','base[:,2] = current[:,2].copy()')])

record(BRANCH,WEEK,28,
    'DA六日五日日均为正，四块均正8.39至65.51元，但首日-21.75元且标准差126.90元；负荷六日稳定约-15 MW。继承负荷、LT和离散情景，在未校准的DA中心加入0.35倍全日中位残差并用分母3收缩；不跟随末日91.73元，也不保证方向延续。',
    edits=[('noise = (r-r.mean(axis=0))*np.array([0.7,0.6,0.8])','base[:,2] += 0.35*np.median(r[:,:,2].mean(axis=1))*len(hf)/(len(hf)+3.)\n    noise = (r-r.mean(axis=0))*np.array([0.7,0.6,0.8])')])

record(BRANCH,WEEK,29,
    '负荷总体实际减预测+0.82 MW，日均四负两正且末日+13.58 MW，MAE19.89 MW，均值与日中位方向未一致；DA六日稳定约-11元。继承DA校准，取消负荷统一中心偏移，联合残差总权重25%增至40%，表达负荷不确定性而不追随某一均值符号。',
    edits=[('base[:,0] += 0.45*np.median(r[:,:,0].mean(axis=1))*len(hf)/(len(hf)+2.)','base[:,0] = current[:,0].copy()'),('weights = np.r_[0.75,np.full(len(hf),0.25/len(hf))]','weights = np.r_[0.60,np.full(len(hf),0.40/len(hf))]')])

record(BRANCH,WEEK,30,
    '负荷六日日均均负-2.09至-3.48 MW且LT均正，保留其修正；DA日均-1.21至2.35元变号、整体仅+0.39元。将DA含最近三日和块项的混合中心改为0.15倍全日中位并加3天收缩，降低很小价格残差的时段与最近日拟合，保留DA联合噪声。',
    edits=[('base[:,2] = current[:,2]+0.25*(0.50*np.median(r[:,:,2].mean(axis=1))+0.30*np.median(r[-min(3,len(hf)):,:,2].mean(axis=1))+0.20*block_da)*(len(hf)/(len(hf)+1.5))','base[:,2] = current[:,2]+0.15*np.median(r[:,:,2].mean(axis=1))*len(hf)/(len(hf)+3.)')])

record(BRANCH,WEEK,31,
    'DA六日日均三正三负，范围-75.32至43.65元，标准差134.41元；当前DA中心系数0.95和0.5收缩相对证据过强。保留负荷、LT及离散情景，将DA中心系数降为0.20、收缩分母增至3，不把均值接近零的变号残差当作稳定偏差。',
    edits=[('np.array([0.,0.90,0.95])*(len(hf)/(len(hf)+np.array([1.5,0.5,0.5])))','np.array([0.,0.90,0.20])*(len(hf)/(len(hf)+np.array([1.5,0.5,3.])))')])

record(BRANCH,WEEK,32,
    '负荷实际减预测六日日均3.08至3.78 MW，四块2.96至4.13 MW，稳定绝对偏差明确；DA六日均负但小时噪声较大。继承价格及情景，把比例负荷修正换成全日中位加性偏差并将收缩分母0.75改为0.5，避免随当前预测负荷缩放此小偏差。',
    edits=[('base[:,0] = current[:,0]*(1.+(ratio-1.)*len(hf)/(len(hf)+0.75))','base[:,0] = current[:,0]+np.median(r[:,:,0].mean(axis=1))*len(hf)/(len(hf)+0.5)')])

record(BRANCH,WEEK,33,
    'DA六日五日日均为正，但有-14.02元且四块正负交错，小时标准差165.57元；LT接近无偏，负荷均值相对MAE较小。继承零负荷与LT中心，给DA加入0.20倍全日中位残差并用3天收缩，保留40%配对情景。只作弱重复方向修正，不外推49.45元等大值。',
    edits=[('base = current.copy()','base = current.copy()\n    base[:,2] += 0.20*np.median(r[:,:,2].mean(axis=1))*len(hf)/(len(hf)+3.)')])

record(BRANCH,WEEK,34,
    '负荷六日实际减预测均为-0.78至-1.07 MW，四块也同向，小时MAE1.16 MW；DA六日约-38元已有强校准。保留价格和残差结构，将负荷系数0.85增至1.00、历史收缩分母1改0.5，更充分响应小且稳定的负荷高估；未来偏差仍不确定。',
    edits=[('np.array([0.85,0.95,1.00])*(len(hf)/(len(hf)+np.array([1.,1.,0.25])))','np.array([1.00,0.95,1.00])*(len(hf)/(len(hf)+np.array([0.5,1.,0.25])))')])

record(BRANCH,WEEK,35,
    '负荷六日残差均正1.61至4.47 MW，LT均负-2.45至-0.57元，DA均负-5.12至-2.45元且四块一致；由固定策略加入0.85、0.80、0.95倍的全日中位加性中心，收缩分母分别1、1.5、0.75，35%配对残差情景。LT较噪故更强收缩，六日同向不构成持续性保证。',
    body='''r = ha-hf
base = current+np.median(r.mean(axis=1),axis=0)*np.array([0.85,0.80,0.95])*len(hf)/(len(hf)+np.array([1.,1.5,0.75]))
noise = (r-r.mean(axis=0))*np.array([0.85,0.60,0.70])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.65,np.full(len(hf),0.35/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,36,
    'DA六日实际减预测均负-6.37至-14.59元，四块也负，小时标准差29.05元；保留已有稳定负荷和LT校准，将DA中心系数0.65提高至0.85、收缩分母2改为1，同时保留50%联合残差权重表达小时波动。不据六日推断永久价格低移。',
    edits=[('base[:,2] += 0.65*np.median(r[:,:,2].mean(axis=1))*(len(hf)/(len(hf)+2.))','base[:,2] += 0.85*np.median(r[:,:,2].mean(axis=1))*(len(hf)/(len(hf)+1.))')])

record(BRANCH,WEEK,37,
    '负荷六日日均残差3.06至3.85 MW，四块2.97至3.85 MW；DA均值+0.02元且日均变号，保留其零中心。将负荷比例修正改为全日中位加性偏差，系数1、分母0.5，保留LT及噪声；不将六日缓慢增加外推为负荷趋势。',
    edits=[('base[:,0] *= 1.+0.95*(ratio-1.)*len(hf)/(len(hf)+0.25)','base[:,0] = current[:,0]+np.median(r[:,:,0].mean(axis=1))*len(hf)/(len(hf)+0.5)')])

record(BRANCH,WEEK,38,
    '负荷六日实际减预测均为-0.84至-1.63 MW，四块也均负；LT稳定为正，DA日均变号且标准差200.45元。继承零DA中心及70%配对残差权重，仅将负荷加性中心系数0.90提高至1.00，保留0.5收缩。六日支持小幅重复修正，不支持追随DA极值。',
    edits=[('base[:,0] = current[:,0]+0.90*np.median(r[:,:,0].mean(axis=1))*len(hf)/(len(hf)+0.5)','base[:,0] = current[:,0]+1.00*np.median(r[:,:,0].mean(axis=1))*len(hf)/(len(hf)+0.5)')])

record(BRANCH,WEEK,39,
    'DA六日五日日均为负-18.80至-4.41元，另一天仅+0.25元，四块全负；小时标准差36.80元仍不可忽略。继承负荷、LT与情景，把DA中心系数0.55增至0.80、收缩分母1.5改为1，更充分但不完全修正重复偏差。六日证据不等同未来收益。',
    edits=[('shift[2] = 0.55*np.median(r[:,:,2].mean(axis=1))*(len(hf)/(len(hf)+1.5))','shift[2] = 0.80*np.median(r[:,:,2].mean(axis=1))*(len(hf)/(len(hf)+1.))')])

record(BRANCH,WEEK,40,
    '负荷六日日均两次约+10 MW，其余-0.66至2.13 MW，四块均正但MAE16.29 MW；弱全局中位会忽略已观察的时段差异。继承价格与情景，把负荷中心改为0.50倍的70%全日中位和30%六小时块中位，分母2收缩，保留噪声且不外推两日尖峰。',
    edits=[('base[:,2] += 0.20*np.median(r[:,:,2].mean(axis=1))*len(hf)/(len(hf)+3.)','base[:,0] = current[:,0]+0.50*(0.70*np.median(r[:,:,0].mean(axis=1))+0.30*np.repeat(np.median(r[:,:,0].reshape(len(hf),4,6).mean(axis=2),axis=0),6))*len(hf)/(len(hf)+2.)\n    base[:,2] += 0.20*np.median(r[:,:,2].mean(axis=1))*len(hf)/(len(hf)+3.)')])

record(BRANCH,WEEK,41,
    '负荷六日日均实际减预测-0.68至-0.78 MW，四块全负，偏差小且稳定；DA六日27.97至31.99元已有强修正。继承价格与噪声，把负荷中心系数0.55提高至0.95、收缩分母2改为0.5，响应重复的加性小偏差，仍保留短历史收缩。',
    edits=[('np.array([0.55,0.90,1.00])*(len(hf)/(len(hf)+np.array([2.,0.75,0.25])))','np.array([0.95,0.90,1.00])*(len(hf)/(len(hf)+np.array([0.5,0.75,0.25])))')])

record(BRANCH,WEEK,42,
    'DA六日日均实际减预测全部为正1.90至4.71元，四块同向；LT总体近零而负荷有一个正向异常日。继承负荷和零LT中心，将DA中心系数0.95增至1.00、历史收缩分母1降到0.5，保留小时噪声。不从六日误差推断未来延续。',
    edits=[('base[:,2] = current[:,2]+0.95*np.median(r[:,:,2].mean(axis=1))*(len(hf)/(len(hf)+1.))','base[:,2] = current[:,2]+1.00*np.median(r[:,:,2].mean(axis=1))*(len(hf)/(len(hf)+0.5))')])

record(BRANCH,WEEK,43,
    '负荷六日残差3.21至4.36 MW，四块3.53至3.95 MW，稳定加性偏差较明确；LT正负交错，DA六日同为正。继承价格和配对噪声，将负荷比例修正替换为全日中位加性修正、分母0.5，避免在不同预测负荷小时放大或缩小近似固定偏差。',
    edits=[('base[:,0] = current[:,0]*(1.+(ratio-1.)*len(hf)/(len(hf)+1.))','base[:,0] = current[:,0]+np.median(r[:,:,0].mean(axis=1))*len(hf)/(len(hf)+0.5)')])

record(BRANCH,WEEK,44,
    'DA日均残差-61.94至62.84元大幅变号，标准差177.73元，而负荷和LT日均方向稳定；保留当前弱DA中心与其他校准，将联合残差情景总权重30%提升至50%，中心权重降至50%。六日仅提示不可由单个中心代表的离散度，不认定大波动继续。',
    edits=[('weights = np.r_[0.70,np.full(len(hf),0.30/len(hf))]','weights = np.r_[0.50,np.full(len(hf),0.50/len(hf))]')])

record(BRANCH,WEEK,45,
    '负荷六日日均实际减预测-3.72至-4.31 MW，四块约-4 MW，最近三日没有独立变化证据；DA波动大而已有弱修正。保留价格及情景，将带50%最近三日权重的比例负荷校准改为全历史日中位的加性偏差，保留0.5收缩，不外推短期变化。',
    edits=[('base[:,0] *= 1.+(ratio-1.)*(len(hf)/(len(hf)+0.5))','base[:,0] = current[:,0]+np.median(r[:,:,0].mean(axis=1))*len(hf)/(len(hf)+0.5)')])

record(BRANCH,WEEK,46,
    '负荷六日日均实际减预测-13.63至-18.26 MW，四块全负且午后块-17.88 MW；比例修正不足以单独反映此时段结构。保留价格与噪声，将负荷中心换为80%全日中位加20%六小时块中位的加性偏差，用0.5历史收缩。块占比有限，避免把六日形态当作确定规律。',
    edits=[('base[:,0] *= 1.+(ratio-1.)*len(hf)/(len(hf)+0.25)','block_load = np.repeat(np.median(r[:,:,0].reshape(len(hf),4,6).mean(axis=2),axis=0),6)\n    base[:,0] = current[:,0]+(0.80*np.median(r[:,:,0].mean(axis=1))+0.20*block_load)*len(hf)/(len(hf)+0.5)')])

record(BRANCH,WEEK,47,
    'DA六日日均实际减预测均正1.98至17.12元，四块4.52至8.90元，现有DA中心为零；负荷日均变号。继承负荷、LT及60%配对噪声，加入0.75倍日中位DA中心、1.5历史收缩，利用重复偏差而不过度响应17.12元单日值，不保证未来方向。',
    edits=[('base = current+shift','shift[2] = 0.75*np.median(r[:,:,2].mean(axis=1))*len(hf)/(len(hf)+1.5)\n    base = current+shift')])

record(BRANCH,WEEK,48,
    '负荷总体实际减预测+0.02 MW，日均-0.44至0.43 MW交替，四块也变号；价格日均则各自同向。继承LT与DA校准和噪声，将负荷统一中心系数0.30置0，避免对近零小残差施加方向性偏移。六日不支持额外负荷中心修正。',
    edits=[('np.array([0.30,1.,1.00])','np.array([0.00,1.,1.00])')])

record(BRANCH,WEEK,49,
    '负荷六日五日日均为正3.64至14.21 MW，另日-6.93 MW，四块前三块为正、末块近零，MAE21.68 MW；当前负荷中心为零。保留稳定的LT与DA校准，加入0.55倍全日中位负荷残差、2天收缩，不用比例均值或最大日误差，保留40%联合噪声应对不确定性。',
    edits=[('np.array([0.,0.95,0.95])*len(hf)/(len(hf)+np.array([3.,1.,0.5]))','np.array([0.55,0.95,0.95])*len(hf)/(len(hf)+np.array([2.,1.,0.5]))')])

record(BRANCH,WEEK,50,
    '负荷六日实际减预测12.78至13.57 MW，四块12.28至14.37 MW且标准差仅1.78 MW；LT日均变号近零，DA五负一接近零但标准差159.16元。由固定策略加入全日中位加性负荷中心、0.5收缩，DA仅0.20倍中心并用3天收缩，LT中心保持零，45%配对残差情景表达价格波动。六日不能证明偏差永久。',
    body='''r = ha-hf
base = current.copy()
base[:,0] += np.median(r[:,:,0].mean(axis=1))*len(hf)/(len(hf)+0.5)
base[:,2] += 0.20*np.median(r[:,:,2].mean(axis=1))*len(hf)/(len(hf)+3.)
noise = (r-r.mean(axis=0))*np.array([0.80,0.50,1.00])
outcomes = np.concatenate([base[None],base[None]+noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.55,np.full(len(hf),0.45/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
