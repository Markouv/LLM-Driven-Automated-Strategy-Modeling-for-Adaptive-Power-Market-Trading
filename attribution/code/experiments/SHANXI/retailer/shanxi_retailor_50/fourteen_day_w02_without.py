"""Kov: explicit week-02 without-attribution proposals; no policy search."""
from record_fourteen_day_proposals import record


record('without_attribution', 2, 41,
    '041：日前六天五天实际高于预测，总均值4.92、标准差27.76，下午块14.25但上午块−4.74；负荷均值−0.26很小。仅作半幅全日日前校准，避免直接固定小时块偏差；三分之二去全局均值的联合残差加三分之一校准中心，保留封顶价。',
    body='''
r = ha-hf
mu = r.mean(axis=(0,1))
center = current.copy()
center[:,2] += 0.5*mu[2]
x = center[None]+r-mu[None,None,:]
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([center[None], x]), np.r_[1/3, np.full(len(hf), 2/(3*len(hf)))])
''')

record('without_attribution', 2, 42,
    '042：负荷总体均值−0.69包含单日−4.26，其余日正负混合；日前均值0.25远小于标准差31.62，18/144小时价差翻号，超额成本29541。不能将单日低负荷推为趋势；联合残差只保留四分之一全局均值，原预测占三分之一，在原封顶报价内反映分布。',
    body='''
r = ha-hf
x = current[None]+r-0.75*r.mean(axis=(0,1), keepdims=True)
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([current[None], x]), np.r_[1/3, np.full(len(hf), 2/(3*len(hf)))])
''')

record('without_attribution', 2, 43,
    '043：负荷日均前3天负后3天正，整体0.33；日前均值−0.05近零、标准差28.17，14/144小时价差翻号。长协小幅低估不足以支持大改报价；使用0.8倍去全局均值联合残差和半权重预测锚，让量考虑不确定性而不延长三日方向。',
    body='''
r = ha-hf
x = current[None]+0.8*(r-r.mean(axis=(0,1), keepdims=True))
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([current[None], x]), np.r_[0.5, np.full(len(hf), 0.5/len(hf))])
''')

record('without_attribution', 2, 44,
    '044：日前五日日均为正、四时块均值2.47—6.19，整体实际减预测4.29、标准差26.60；负荷偏差0.22近零，18/144小时价差翻号。采用三分之二日前全局均值校准但不认定持续，半权重中心加半权重去均值联合残差保留价格及负荷波动。',
    body='''
r = ha-hf
mu = r.mean(axis=(0,1))
center = current.copy()
center[:,2] += (2.0/3.0)*mu[2]
x = center[None]+r-mu[None,None,:]
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([center[None], x]), np.r_[0.5, np.full(len(hf), 0.5/len(hf))])
''')

record('without_attribution', 2, 45,
    '045：价差翻号7/144、日前均值−0.73、标准差23.95，负荷比率标准差0.0282且日均正负混合；超额成本27438。侧重数量的负荷误差，保留完整去均值负荷比率情景，价格去均值后半幅加入，同日配对不变，三分之一权重放在原预测。',
    body='''
lr = safe_ratio(ha[:,:,0], hf[:,:,0])-1.0
pr = ha[:,:,1:]-hf[:,:,1:]
x = np.repeat(current[None], len(hf), axis=0)
x[:,:,0] = np.maximum(current[None,:,0]*(1.0+lr-lr.mean()), 0.0)
x[:,:,1:] += 0.5*(pr-pr.mean(axis=(0,1), keepdims=True))
return expected_cap(current, upper, np.concatenate([current[None], x]), np.r_[1/3, np.full(len(hf), 2/(3*len(hf)))])
''')

record('without_attribution', 2, 46,
    '046：日前五日日均为负但另有+7.47，总均值−1.02而标准差29.26；负荷均值−0.04接近零，18/144小时价差翻号。保留四分之一全局均值的联合残差缩至0.9并混入三分之一原预测，避免用日均符号次数替代校准幅度证据。',
    body='''
r = ha-hf
x = current[None]+0.9*(r-0.75*r.mean(axis=(0,1), keepdims=True))
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([current[None], x]), np.r_[1/3, np.full(len(hf), 2/(3*len(hf)))])
''')

record('without_attribution', 2, 47,
    '047：日前均值0.14、长协均值0.12均很小，负荷日均正负交替；日前标准差28.23、负荷6.35，超额成本20507。去除全局均值后保留0.85倍联合日残差，与三分之一原预测混合；六日时块正负差异不当成确定性持续修正。',
    body='''
r = ha-hf
x = current[None]+0.85*(r-r.mean(axis=(0,1), keepdims=True))
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([current[None], x]), np.r_[1/3, np.full(len(hf), 2/(3*len(hf)))])
''')

record('without_attribution', 2, 48,
    '048：负荷四日日均为负且三时块负，整体−0.84、标准差6.28；日前均值2.49但日均正负交替、标准差31.16。超额成本28810。中心仅作半幅负荷和四分之一日前全局修正，去均值联合残差占三分之二，避免把−2.94单日低负荷直接外推。',
    body='''
r = ha-hf
mu = r.mean(axis=(0,1))
center = current+mu[None,:]*np.array([0.5, 0.0, 0.25])
center[:,0] = np.maximum(center[:,0], 0.0)
x = center[None]+r-mu[None,None,:]
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([center[None], x]), np.r_[1/3, np.full(len(hf), 2/(3*len(hf)))])
''')

record('without_attribution', 2, 49,
    '049：负荷首日日均1.83而后五天均为负，日比率后五天0.9916—0.9982，整体−0.59；超额成本24617、不足1749。日前均值−0.92、标准差25.44，缺少稳定价格方向；负荷中心取三分之二全局均值，价格不校准，联合残差占三分之二以保留六日不确定性。',
    body='''
r = ha-hf
mu = r.mean(axis=(0,1))
center = current.copy()
center[:,0] = np.maximum(center[:,0]+(2.0/3.0)*mu[0], 0.0)
x = center[None]+r-mu[None,None,:]
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([center[None], x]), np.r_[1/3, np.full(len(hf), 2/(3*len(hf)))])
''')

record('without_attribution', 2, 50,
    '050：长协最近三日日均实际减预测3.33、3.94、3.90，高于前三天，总均值1.97且四时块均正；日前均值−1.91包含单日−17.88，价差翻号22/144。六日不足以确定长协变化延续；中心用0.75倍长协全局均值及0.25倍日前均值，三分之二联合残差加三分之一中心，不直接延长最近三日值。',
    body='''
r = ha-hf
mu = r.mean(axis=(0,1))
center = current+mu[None,:]*np.array([0.0, 0.75, 0.25])
x = center[None]+r-mu[None,None,:]
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([center[None], x]), np.r_[1/3, np.full(len(hf), 2/(3*len(hf)))])
''')


record('without_attribution', 2, 31,
    '031：日前首日−11.17而随后五日日均均为正，整体均值2.79、标准差27.30；负荷均值−0.34且正负交替，超额成本25715。仅采用半幅日前全局均值校准而不延长最近升幅，去全局均值的联合残差占三分之二、校准中心占三分之一，保持原封顶报价。',
    body='''
r = ha-hf
mu = r.mean(axis=(0,1))
center = current.copy()
center[:,2] += 0.5*mu[2]
x = center[None]+r-mu[None,None,:]
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([center[None], x]), np.r_[1/3, np.full(len(hf), 2/(3*len(hf)))])
''')

record('without_attribution', 2, 32,
    '032：负荷日均误差约−1.79至2.01，日前约−7.63至8.95，整体价格偏差很小；20/144小时价差翻号，超额成本22990。方向不稳定，采用去全局均值的同日联合残差，预测锚占四分之一。数量对两价格及负荷的不确定性共同响应，不推定均值持续。',
    body='''
r = ha-hf
x = current[None]+r-r.mean(axis=(0,1), keepdims=True)
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([current[None], x]), np.r_[0.25, np.full(len(hf), 0.75/len(hf))])
''')

record('without_attribution', 2, 33,
    '033：负荷后两天日比率1.0135、1.0129，但前四天接近1；日前日均正负皆有、标准差28.33，19/144小时价差翻号。仅保留四分之一全局偏差的比率/价格联合日情景，三分之一原预测锚；不以最后两天建立增长趋势，维持原报价价格。',
    body='''
lr = safe_ratio(ha[:,:,0], hf[:,:,0])-1.0
pr = ha[:,:,1:]-hf[:,:,1:]
x = np.repeat(current[None], len(hf), axis=0)
x[:,:,0] = np.maximum(current[None,:,0]*(1.0+lr-0.75*lr.mean()), 0.0)
x[:,:,1:] += pr-0.75*pr.mean(axis=(0,1), keepdims=True)
return expected_cap(current, upper, np.concatenate([current[None], x]), np.r_[1/3, np.full(len(hf), 2/(3*len(hf)))])
''')

record('without_attribution', 2, 34,
    '034：日前前两日日均实际减预测为负而后四天为正，整体5.23、四时块均正，但标准差31.34远大于均值；负荷均值−0.33。采用半幅日前全局校准并用去均值联合残差表示不确定性，中心与残差各半权重，避免把末日14.94直接外推。',
    body='''
r = ha-hf
mu = r.mean(axis=(0,1))
center = current.copy()
center[:,2] += 0.5*mu[2]
x = center[None]+r-mu[None,None,:]
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([center[None], x]), np.r_[0.5, np.full(len(hf), 0.5/len(hf))])
''')

record('without_attribution', 2, 35,
    '035：日前日均有−10.47、−5.62与三个小正值，总均值−2.27、标准差31.28；负荷均值−0.18近零，19/144小时价差翻号。不将少数负误差确认为漂移，用去全局均值后0.9倍联合残差并加三分之一预测锚；超额成本23466支持让数量考虑波动。',
    body='''
r = ha-hf
x = current[None]+0.9*(r-r.mean(axis=(0,1), keepdims=True))
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([current[None], x]), np.r_[1/3, np.full(len(hf), 2/(3*len(hf)))])
''')

record('without_attribution', 2, 36,
    '036：负荷四时块均值均略正，总体0.71而标准差5.53；日前均值−2.50、标准差28.38且有正误差日，17/144小时价差翻号。对负荷取半幅全局均值、日前取四分之一均值、长协不作均值修正，三分之二联合残差加三分之一中心，不外推六日均值。',
    body='''
r = ha-hf
mu = r.mean(axis=(0,1))
center = current+mu[None,:]*np.array([0.5, 0.0, 0.25])
center[:,0] = np.maximum(center[:,0], 0.0)
x = center[None]+r-mu[None,None,:]
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([center[None], x]), np.r_[1/3, np.full(len(hf), 2/(3*len(hf)))])
''')

record('without_attribution', 2, 37,
    '037：日前标准差38.90，日均−12.11至12.18、各时块符号不同；负荷均值−0.74、标准差6.83，超额成本21597。弱均值不能替代分布，使用完整逐日联合残差且均值收缩一半，预测锚占四分之一，以保持相同时段误差共现而不固定时段偏差。',
    body='''
r = ha-hf
x = current[None]+r-0.5*r.mean(axis=(0,1), keepdims=True)
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([current[None], x]), np.r_[0.25, np.full(len(hf), 0.75/len(hf))])
''')

record('without_attribution', 2, 38,
    '038：负荷偏差−0.08很小，日前前四日日均为负后两日为正、均值−1.10、标准差25.53；19/144小时价差翻号，超额成本26545。方向反转不足以确定延续；逐日联合残差保留四分之一全局均值并加三分之一预测锚，在原封顶规则内调整量。',
    body='''
r = ha-hf
x = current[None]+r-0.75*r.mean(axis=(0,1), keepdims=True)
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([current[None], x]), np.r_[1/3, np.full(len(hf), 2/(3*len(hf)))])
''')

record('without_attribution', 2, 39,
    '039：六天负荷日均实际均低于预测，日比率0.9866—0.9964且四时块均负，总均值−1.58；超额成本42943远高于不足2308。比单日偏差更一致但仍只有六天；负荷中心采用0.75倍全局比率修正、价格中心不校准，同日去均值联合残差占三分之二以保留不确定性。',
    body='''
lr = safe_ratio(ha[:,:,0], hf[:,:,0])-1.0
pr = ha[:,:,1:]-hf[:,:,1:]
center = current.copy()
center[:,0] = np.maximum(current[:,0]*(1.0+0.75*lr.mean()), 0.0)
x = np.repeat(center[None], len(hf), axis=0)
x[:,:,0] = np.maximum(center[None,:,0]+current[None,:,0]*(lr-lr.mean()), 0.0)
x[:,:,1:] += pr-pr.mean(axis=(0,1), keepdims=True)
return expected_cap(current, upper, np.concatenate([center[None], x]), np.r_[1/3, np.full(len(hf), 2/(3*len(hf)))])
''')

record('without_attribution', 2, 40,
    '040：负荷六天中四天实际高于预测，总均值0.82、标准差6.28；日前末两日日均13.94、−11.00，不能延长单日方向，15/144小时价差翻号。负荷中心仅半幅全局均值校准，价格不定向调整，去全局均值的联合日残差与中心按2:1混合。',
    body='''
r = ha-hf
mu = r.mean(axis=(0,1))
center = current.copy()
center[:,0] = np.maximum(center[:,0]+0.5*mu[0], 0.0)
x = center[None]+r-mu[None,None,:]
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([center[None], x]), np.r_[1/3, np.full(len(hf), 2/(3*len(hf)))])
''')


record('without_attribution', 2, 21,
    '021：负荷四时块均值实际减预测均正但仅0.13—2.16，日前均值1.87、标准差22.53，14/144小时价差翻号；超额成本16977。负荷采用半幅全局均值，价格仅四分之一全局均值，保持同日联合残差；半权重原预测抑制对六日小样本的依赖。',
    body='''
r = ha-hf
mu = r.mean(axis=(0,1), keepdims=True)
x = current[None]+r-mu*np.array([0.5, 0.75, 0.75])
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([current[None], x]), np.r_[0.5, np.full(len(hf), 0.5/len(hf))])
''')

record('without_attribution', 2, 22,
    '022：日前日均实际减预测从前三天13.01、8.02、7.62变为−3.52、1.25、−10.25，无法由六日确认延续；20/144小时价差翻号且标准差29.41。负荷均值0.47较小；取消定向均值校准，用去全局均值的联合日残差占四分之三和预测锚占四分之一重定申报量。',
    body='''
r = ha-hf
x = current[None]+r-r.mean(axis=(0,1), keepdims=True)
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([current[None], x]), np.r_[0.25, np.full(len(hf), 0.75/len(hf))])
''')

record('without_attribution', 2, 23,
    '023：负荷均值−0.58包含单日−3.31，四天日均略正，日前均值0.10接近零而标准差29.53；17/144小时价差翻号，超额成本25891。均值方向不充分，联合残差去全局均值后缩至0.9，与三分之一原预测混合，保持两价格和负荷的日内配对。',
    body='''
r = ha-hf
x = current[None]+0.9*(r-r.mean(axis=(0,1), keepdims=True))
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([current[None], x]), np.r_[1/3, np.full(len(hf), 2/(3*len(hf)))])
''')

record('without_attribution', 2, 24,
    '024：负荷日比率约0.9993—1.0054、总均值0.36，日前日均−12.15至12.90、标准差32.61，18/144小时价差翻号；超额成本19250。微小日均偏差不支撑强校准；保留四分之一全局均值的联合残差与三分之一预测锚，封顶报价不变。',
    body='''
r = ha-hf
x = current[None]+r-0.75*r.mean(axis=(0,1), keepdims=True)
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([current[None], x]), np.r_[1/3, np.full(len(hf), 2/(3*len(hf)))])
''')

record('without_attribution', 2, 25,
    '025：负荷偏差−0.28但标准差8.09、比率标准差0.0387，日前偏差−1.27、标准差31.28，价差翻号10/144；超额成本18774。不把正负交替日均误差当趋势，保留全幅去均值负荷比率波动，价格去均值后缩至0.75，并设置三分之一预测锚。',
    body='''
lr = safe_ratio(ha[:,:,0], hf[:,:,0])-1.0
pr = ha[:,:,1:]-hf[:,:,1:]
x = np.repeat(current[None], len(hf), axis=0)
x[:,:,0] = np.maximum(current[None,:,0]*(1.0+lr-lr.mean()), 0.0)
x[:,:,1:] += 0.75*(pr-pr.mean(axis=(0,1), keepdims=True))
return expected_cap(current, upper, np.concatenate([current[None], x]), np.r_[1/3, np.full(len(hf), 2/(3*len(hf)))])
''')

record('without_attribution', 2, 26,
    '026：日前六天五天实际低于预测，日均多数约−3至−4，另有−10.59与+5.40；总均值−3.40、标准差31.98，负荷偏差很小。以每日均值中位数的一半校准日前中心，负荷及长协中心保持预测；去小时均值的联合波动占三分之二，避免外推单日极值。',
    body='''
r = ha-hf
center = current.copy()
center[:,2] += 0.5*np.median(r[:,:,2].mean(axis=1))
x = center[None]+r-r.mean(axis=0, keepdims=True)
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([center[None], x]), np.r_[1/3, np.full(len(hf), 2/(3*len(hf)))])
''')

record('without_attribution', 2, 27,
    '027：负荷日比率0.9942—1.0192、标准差0.0395，日前均值−1.33而标准差30.34，20/144小时价差翻号；超额成本19526。无稳定全日方向证据，使用联合日残差并收缩四分之三全局均值，预测锚占四分之一，让申报量体现价差与负荷同时变化。',
    body='''
r = ha-hf
x = current[None]+r-0.75*r.mean(axis=(0,1), keepdims=True)
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([current[None], x]), np.r_[0.25, np.full(len(hf), 0.75/len(hf))])
''')

record('without_attribution', 2, 28,
    '028：负荷和两价格偏差分别0.14、0.03、−0.25，均小于各自标准差，日前单日−13.08并非连续证据；15/144小时价差翻号，超额成本30728。以零全局偏差为中心使用完整同日联合残差，原预测占三分之一，保持两段封顶价以集中修改数量的不确定性建模。',
    body='''
r = ha-hf
x = current[None]+r-r.mean(axis=(0,1), keepdims=True)
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([current[None], x]), np.r_[1/3, np.full(len(hf), 2/(3*len(hf)))])
''')

record('without_attribution', 2, 29,
    '029：负荷偏差0.03接近零、标准差5.48，日前偏差−1.17与标准差30.84相比很小，日均有10.21及−6.98；15/144小时价差翻号。采用0.8倍联合日残差并去除四分之三全局均值，半权重原预测限制样本噪声影响，不把时块正负均值外推为固定规律。',
    body='''
r = ha-hf
x = current[None]+0.8*(r-0.75*r.mean(axis=(0,1), keepdims=True))
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([current[None], x]), np.r_[0.5, np.full(len(hf), 0.5/len(hf))])
''')

record('without_attribution', 2, 30,
    '030：日前四个时块均值均负、总体−3.24，六日日均仍有正值及单日−12.01；标准差32.42，负荷均值−0.38、标准差7.26。弱向下校准仅取日前全局均值的一半，残差去全局均值与中心按2:1混合，超额成本20440提示数量也需体现联合波动。',
    body='''
r = ha-hf
mu = r.mean(axis=(0,1))
center = current.copy()
center[:,2] += 0.5*mu[2]
x = center[None]+r-mu[None,None,:]
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([center[None], x]), np.r_[1/3, np.full(len(hf), 2/(3*len(hf)))])
''')


record('without_attribution', 2, 11,
    '011：负荷均值实际减预测−0.42、标准差6.04，日前均值1.11、标准差27.40；超额成本33189且15/144小时价差翻号。最后一天误差不同于前几天，不能推断趋势；使用去半幅全局均值的逐日联合残差与三分之一预测锚，以不确定性决定数量，保留封顶价。',
    body='''
r = ha - hf
x = current[None] + r - 0.5*r.mean(axis=(0,1), keepdims=True)
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([current[None], x]), np.r_[1/3, np.full(len(hf), 2/(3*len(hf)))])
''')

record('without_attribution', 2, 12,
    '012：六天中五天负荷日均实际高于预测，日比率最高1.0100但总偏差仅0.96；日前均值0.08近零、标准差29.81，17/144小时价差翻号。弱负荷校准与价格波动应分开：保留半幅负荷比率均值、价格去全局均值，联合日情景占三分之二，其余预测锚。',
    body='''
lr = safe_ratio(ha[:,:,0], hf[:,:,0])-1.0
pr = ha[:,:,1:]-hf[:,:,1:]
x = np.repeat(current[None], len(hf), axis=0)
x[:,:,0] = np.maximum(current[None,:,0]*(1.0+lr-0.5*lr.mean()), 0.0)
x[:,:,1:] += pr-pr.mean(axis=(0,1), keepdims=True)
return expected_cap(current, upper, np.concatenate([current[None], x]), np.r_[1/3, np.full(len(hf), 2/(3*len(hf)))])
''')

record('without_attribution', 2, 13,
    '013：负荷标准差7.90、比率标准差0.0433，日前标准差36.62，均值1.93远小于波动；日前前3天负后3天正，6天不足以确定变化持续。超额成本24773。采用保留四分之一全局均值的负荷比率和价格联合日情景，并混入四分之一原预测，防止点预测忽略负荷尾部。',
    body='''
lr = safe_ratio(ha[:,:,0], hf[:,:,0])-1.0
pr = ha[:,:,1:]-hf[:,:,1:]
x = np.repeat(current[None], len(hf), axis=0)
x[:,:,0] = np.maximum(current[None,:,0]*(1.0+lr-0.75*lr.mean()), 0.0)
x[:,:,1:] += pr-0.75*pr.mean(axis=(0,1), keepdims=True)
return expected_cap(current, upper, np.concatenate([current[None], x]), np.r_[0.25, np.full(len(hf), 0.75/len(hf))])
''')

record('without_attribution', 2, 14,
    '014：日前六天中五天实际低于预测，四个6小时块均值也均负，总均值−4.19、标准差25.37；负荷偏差0.11近零，超额成本27575。存在弱向下价格校准证据但不外推末日−10.66；日前保留三分之二全局均值，负荷和长协去均值，半权重联合残差与半权重同一校准中心合并。',
    body='''
r = ha-hf
mu = r.mean(axis=(0,1))
center = current.copy()
center[:,2] += (2.0/3.0)*mu[2]
x = center[None]+r-mu[None,None,:]
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([center[None], x]), np.r_[0.5, np.full(len(hf), 0.5/len(hf))])
''')

record('without_attribution', 2, 15,
    '015：四个时块负荷均值误差均负但仅−0.33至−0.76，日前日均误差反复、标准差31.24，16/144小时价差翻号；超额成本27503大于不足3745。负荷仅作半幅全局均值调整，价格不保留全局均值，并以三分之二同日残差和三分之一校准中心表示不确定性。',
    body='''
r = ha-hf
mu = r.mean(axis=(0,1))
center = current.copy()
center[:,0] = np.maximum(center[:,0]+0.5*mu[0], 0.0)
x = center[None]+r-mu[None,None,:]
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([center[None], x]), np.r_[1/3, np.full(len(hf), 2/(3*len(hf)))])
''')

record('without_attribution', 2, 16,
    '016：日前总均值−2.62主要含单日−13.61与晚间块−15.44，其余日接近0；负荷五天均值为正但幅度小，18/144小时价差翻号。采用每日均值的中位数做半幅中心校准以减轻单日影响，逐日联合残差相对各小时样本均值展开，原中心保留半权重；不把异常日当持续偏差。',
    body='''
r = ha-hf
location = np.median(r.mean(axis=1), axis=0)
center = current+0.5*location[None,:]
center[:,0] = np.maximum(center[:,0], 0.0)
x = center[None]+r-r.mean(axis=0, keepdims=True)
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([center[None], x]), np.r_[0.5, np.full(len(hf), 0.5/len(hf))])
''')

record('without_attribution', 2, 17,
    '017：日前标准差39.54、均值实际减预测−3.52，22/144小时价差翻号，负荷比率标准差0.0393；超额成本25796。价格方向错误频繁而均值不稳定；采用完整联合日误差去四分之三全局均值，原预测占四分之一。保留原报价规则，先让量对误差分布响应。',
    body='''
r = ha-hf
x = current[None]+r-0.75*r.mean(axis=(0,1), keepdims=True)
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([current[None], x]), np.r_[0.25, np.full(len(hf), 0.75/len(hf))])
''')

record('without_attribution', 2, 18,
    '018：负荷日比率0.9877—1.0219、标准差0.0407，日前均值−0.83而标准差29.25，超额成本36267；17/144小时价差翻号。日均方向来回变化，采用全局均值收缩一半的负荷比率/价格联合情景，四分之一预测锚，避免固定点数量对负荷误差无响应。',
    body='''
lr = safe_ratio(ha[:,:,0], hf[:,:,0])-1.0
pr = ha[:,:,1:]-hf[:,:,1:]
x = np.repeat(current[None], len(hf), axis=0)
x[:,:,0] = np.maximum(current[None,:,0]*(1.0+lr-0.5*lr.mean()), 0.0)
x[:,:,1:] += pr-0.5*pr.mean(axis=(0,1), keepdims=True)
return expected_cap(current, upper, np.concatenate([current[None], x]), np.r_[0.25, np.full(len(hf), 0.75/len(hf))])
''')

record('without_attribution', 2, 19,
    '019：日前后五天日均实际高于预测，四个时块均值均正，整体3.44但标准差30.94；负荷均值−0.26很小，19/144小时价差翻号。只采用半幅日前全局校准，不假设+10.14的单日延续；残差去全局均值后与校准中心按2:1混合，保持同日联合关系。',
    body='''
r = ha-hf
mu = r.mean(axis=(0,1))
center = current.copy()
center[:,2] += 0.5*mu[2]
x = center[None]+r-mu[None,None,:]
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([center[None], x]), np.r_[1/3, np.full(len(hf), 2/(3*len(hf)))])
''')

record('without_attribution', 2, 20,
    '020：日前日均误差−13.29至5.80且总均值−2.39，负荷日比率0.9929—1.0093，15/144小时价差翻号；超额成本21250。没有足够连续证据作强偏差校准；全部残差保留四分之一全局均值并缩至0.9，加入三分之一原预测，改善固定点对波动的忽略。',
    body='''
r = ha-hf
x = current[None]+0.9*(r-0.75*r.mean(axis=(0,1), keepdims=True))
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
return expected_cap(current, upper, np.concatenate([current[None], x]), np.r_[1/3, np.full(len(hf), 2/(3*len(hf)))])
''')


record('without_attribution', 2, 1,
    '001：日前误差均值实际减预测−1.99，标准差27.45，15/144小时价差符号错误；负荷日比率0.9994—1.0192且不足成本3107、超额成本10148。六日不足以证明全日偏差持续；将固定点输入改为半权重原预测与半权重逐日联合残差，负荷/长协残差保留、日前残差缩至0.8，保留封顶报价。',
    body='''
r = ha - hf
x = current[None] + r * np.array([1.0, 1.0, 0.8])
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
outcomes = np.concatenate([current[None], x])
weights = np.r_[0.5, np.full(len(hf), 0.5 / len(hf))]
return expected_cap(current, upper, outcomes, weights)
''')

record('without_attribution', 2, 2,
    '002：负荷偏差−0.28远小于6.65标准差，日前偏差−2.37而标准差32.44，17/144小时价差方向不一致，超额成本17281。日误差方向来回变化；不追逐均值，以原预测为中心保留同日负荷及两价格的去全局均值残差，并给原预测三分之一权重。',
    body='''
r = ha - hf
r = r - r.mean(axis=(0,1), keepdims=True)
x = current[None] + r
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
outcomes = np.concatenate([current[None], x])
weights = np.r_[1.0/3.0, np.full(len(hf), 2.0/(3.0*len(hf)))]
return expected_cap(current, upper, outcomes, weights)
''')

record('without_attribution', 2, 3,
    '003：日前误差标准差35.54、均值实际减预测−1.83，19/144小时价差翻号；负荷均值−0.41、日均正负交替，超额成本27326。固定点缺少不确定性；用同日联合残差情景并仅保留四分之一的全局均值校准，预测锚占四分之一，避免将六日小时均值当成已确定规律。',
    body='''
r = ha - hf
mu = r.mean(axis=(0,1), keepdims=True)
x = current[None] + r - 0.75 * mu
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
outcomes = np.concatenate([current[None], x])
weights = np.r_[0.25, np.full(len(hf), 0.75/len(hf))]
return expected_cap(current, upper, outcomes, weights)
''')

record('without_attribution', 2, 4,
    '004：负荷六日日比率多在1附近，单日1.0211不足以外推；日前日均误差−5.84至11.99、标准差25.30，16/144小时价差翻号，超额成本17624。采用负荷比率与同日价格残差的联合情景，全部误差收缩至0.75并加半权重原预测，保持原封顶价格。',
    body='''
ratio = safe_ratio(ha[:,:,0], hf[:,:,0])
x = np.repeat(current[None], len(hf), axis=0)
x[:,:,0] = np.maximum(current[None,:,0] * (1.0 + 0.75*(ratio-1.0)), 0.0)
x[:,:,1:] += 0.75 * (ha[:,:,1:] - hf[:,:,1:])
outcomes = np.concatenate([current[None], x])
weights = np.r_[0.5, np.full(len(hf), 0.5/len(hf))]
return expected_cap(current, upper, outcomes, weights)
''')

record('without_attribution', 2, 5,
    '005：负荷最后三日日比率0.9943、0.9883、0.9832，日前末日低估15.54但前五日不稳定，长协六日均略高估；负荷标准差8.84、日前36.25，超额成本18819。避免直接延长末日变化，全部已有日等权构造比率/价格联合残差情景，保留半幅全局均值并混入四分之一预测锚。',
    body='''
ratio = safe_ratio(ha[:,:,0], hf[:,:,0]) - 1.0
pr = ha[:,:,1:] - hf[:,:,1:]
x = np.repeat(current[None], len(hf), axis=0)
x[:,:,0] = np.maximum(current[None,:,0]*(1.0 + ratio - 0.5*ratio.mean()), 0.0)
x[:,:,1:] += pr - 0.5*pr.mean(axis=(0,1), keepdims=True)
outcomes = np.concatenate([current[None], x])
weights = np.r_[0.25, np.full(len(hf), 0.75/len(hf))]
return expected_cap(current, upper, outcomes, weights)
''')

record('without_attribution', 2, 6,
    '006：负荷均值实际减预测0.56而标准差7.11，日前均值−1.63、标准差29.77，价差翻号14/144；超额成本23934高于不足成本7831。没有一致价格方向证据；将逐日联合误差减去半幅全局均值，再缩至0.85作为三分之二权重情景，其余为原预测。',
    body='''
r = ha - hf
x = current[None] + 0.85 * (r - 0.5*r.mean(axis=(0,1), keepdims=True))
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
outcomes = np.concatenate([current[None], x])
weights = np.r_[1.0/3.0, np.full(len(hf), 2.0/(3.0*len(hf)))]
return expected_cap(current, upper, outcomes, weights)
''')

record('without_attribution', 2, 7,
    '007：日前偏差0.18接近零而标准差30.51，负荷偏差−0.42、标准差6.67，17/144小时价差翻号；超额成本19996。主要证据是噪声而非定向偏差；对各小时联合残差去全日全局均值，以四分之一原预测和四分之三残差情景重新决定申报量，维持封顶价。',
    body='''
r = ha - hf
x = current[None] + r - r.mean(axis=(0,1), keepdims=True)
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
outcomes = np.concatenate([current[None], x])
weights = np.r_[0.25, np.full(len(hf), 0.75/len(hf))]
return expected_cap(current, upper, outcomes, weights)
''')

record('without_attribution', 2, 8,
    '008：日前日均误差−8.89至5.59，整体均值0.47、标准差29.00；负荷比率标准差0.0345且均值接近1，18/144小时价差翻号，超额成本24325。保留负荷相对误差和同日价格误差的相关性，去掉四分之三全局均值校准，并给原预测三分之一权重；不外推短期方向。',
    body='''
lr = safe_ratio(ha[:,:,0], hf[:,:,0]) - 1.0
pr = ha[:,:,1:] - hf[:,:,1:]
x = np.repeat(current[None], len(hf), axis=0)
x[:,:,0] = np.maximum(current[None,:,0]*(1.0 + lr - 0.75*lr.mean()), 0.0)
x[:,:,1:] += pr - 0.75*pr.mean(axis=(0,1), keepdims=True)
outcomes = np.concatenate([current[None], x])
weights = np.r_[1.0/3.0, np.full(len(hf), 2.0/(3.0*len(hf)))]
return expected_cap(current, upper, outcomes, weights)
''')

record('without_attribution', 2, 9,
    '009：日前最后四日日均实际减预测为−11.80、−5.94、−4.23、−4.23，前两日约+6，不能认定持续变化；总偏差2.39远低于29.75标准差。负荷偏差0.17很小，14/144小时价差翻号。采用全历史等权残差，保留半幅价格均值、去除负荷全局均值，预测锚占三分之一。',
    body='''
r = ha - hf
mu = r.mean(axis=(0,1), keepdims=True)
x = current[None] + r - mu*np.array([1.0, 0.5, 0.5])
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
outcomes = np.concatenate([current[None], x])
weights = np.r_[1.0/3.0, np.full(len(hf), 2.0/(3.0*len(hf)))]
return expected_cap(current, upper, outcomes, weights)
''')

record('without_attribution', 2, 10,
    '010：长协六日日均误差均略负但幅度仅0.04—0.45；日前误差正负交替、标准差35.49，18/144小时价差翻号。负荷日比率0.9974—1.0157，超额成本15680。使用同日联合残差且仅保留四分之一全局偏差，负荷和长协全幅、日前0.9幅，原预测占三分之一以限制六日采样影响。',
    body='''
r = ha - hf
x = current[None] + (r - 0.75*r.mean(axis=(0,1), keepdims=True))*np.array([1.0, 1.0, 0.9])
x[:,:,0] = np.maximum(x[:,:,0], 0.0)
outcomes = np.concatenate([current[None], x])
weights = np.r_[1.0/3.0, np.full(len(hf), 2.0/(3.0*len(hf)))]
return expected_cap(current, upper, outcomes, weights)
''')
