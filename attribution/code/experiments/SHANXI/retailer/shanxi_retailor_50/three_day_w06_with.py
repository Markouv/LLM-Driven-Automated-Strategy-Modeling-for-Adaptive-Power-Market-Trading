"""Kov: explicitly authored week-six WITH proposals, one per scenario.

Only the permitted one-day feedback and inherited own code were inspected.
Attribution numbers below are controlled input sensitivities, not attainable
regret. Parameters are individual author judgments, without candidate scoring.
"""
from record_three_day_proposals import record

BRANCH = 'with_attribution'
WEEK = 6

record(BRANCH, WEEK, 1,
    '日前价小时结构与离散程度；当日日前价MAE125.74、价差方向错8小时，四块实际减预测为7.17/-40.67/7.40/104.03，当前日前价受控敏感性29603.17元而负荷1240.86元；将日前价中心由0.45块中位改为0.20小时加0.25块中位，中心化残差由0.65增至0.80，保留负荷和名义权重。仅一天不能判断持续偏差，此修改保留时段差异并略增联合情景离散度。',
    edits=[('+.45*db[None]+.65*(d-dm[None])', '+.20*dm[None]+.25*db[None]+.80*(d-dm[None])')])

record(BRANCH, WEEK, 2,
    '建立收缩的负荷与日前价联合情景；当日负荷MAE5.14、均值比1.0031，负荷归因3977.65元；日前价实际高于预测22.78且四块均为正，价差方向错5小时、日前归因2039.82元。由已部署固定策略重写，负荷中心收缩一半并保留0.65残差，日前价使用0.50块中心及0.65残差，35%名义锚点。一天不足确认长期偏差，归因仅用于确定本案建模重点。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.50*(.5*rm[None]+.5*rb[None]-1.)+.65*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.50*db[None]+.65*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(BRANCH, WEEK, 3,
    '避免当日均值掩盖分时误差；负荷日偏差仅实际高0.13，但第二/第四块实际减预测4.90/-5.05，负荷归因3583.46元；日前价MAE20.82、方向错5小时、归因5226.41元。由固定策略重写联合情景，负荷采用偏重块的收缩中心与0.75残差，日前价采用0.35混合中心与0.65残差，保留40%名义情景。单日正负块差异不足证明重复规律，中心均从运行七天估计。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.50*(.3*rm[None]+.7*rb[None]-1.)+.75*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.35*(.5*dm+.5*db)[None]+.65*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])''')

record(BRANCH, WEEK, 4,
    '以日前价分时不确定性为主要修改；当日日前价MAE137.17、四块实际减预测-77.17/120.81/147.76/-85.24、方向错8小时，归因24640.35元；负荷MAE仅1.13、归因364.01元。由固定策略重写，轻度20%负荷历史比例修正，日前价用0.35小时加0.25块中心及0.80残差，40%名义锚点。长期价虽预测偏高1.60但本日归因0，暂保留；一天不能确认该价格形状持续。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.80+.20*r,0.)
x[:,:,2] = np.maximum(current[None,:,2]+.35*dm[None]+.25*db[None]+.80*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])''')

record(BRANCH, WEEK, 5,
    '平滑负荷校准中心；当日负荷MAE2.94、5个短缺小时、短缺成本909.70元，当前负荷敏感性812.19元；价差方向无错，日前价参考归因0，当前-113.71不能证明过度校准。将原逐小时负荷中心改为35%小时加65%六小时块中位，保留0.55收缩和0.85离散度及价格部分，减少单个小时校准噪声。只有一天证据，不推断长期稳定性。',
    edits=[('x[:,:,0] *= np.maximum(1.+.55*(rm[None]-1.)+.85*(r-rm[None]),0.)',
            'rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,0] *= np.maximum(1.+.55*(.35*rm[None]+.65*rb[None]-1.)+.85*(r-rm[None]),0.)')])

record(BRANCH, WEEK, 6,
    '补入弱中心化日前价风险；当日日前价MAE22.88且日偏差接近0，四块实际减预测-11.22/-5.62/1.11/15.24，当前日前敏感性2105.57元；负荷短缺成本1117.88元仍由原负荷情景处理。新增0.45倍中心化日前残差并沿用与负荷相同的历史日，保留无价格均值平移和原权重。长期价负归因是交互敏感性，非过度校准证据；一天不足支持强中心修正。',
    edits=[('return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])',
            'd = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    x[:,:,2] = np.maximum(current[None,:,2]+.45*(d-dm[None]),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])')])

record(BRANCH, WEEK, 7,
    '负荷中心略向块级收缩；当日负荷第一/第四块实际减预测4.14/-9.48、MAE5.24，当前负荷敏感性3464.70元高于日前1995.40元；有9个短缺小时，但日均实际负荷比0.9972不能支持全日上调。只将负荷中心由半小时半块改为35%小时和65%块，保留0.60收缩、0.90残差和价格部分。单日分时反号仅支持更平滑的形状估计，不能声称跨日规律。',
    edits=[('center = .5*rm+.5*rb', 'center = .35*rm+.65*rb')])

record(BRANCH, WEEK, 8,
    '提高负荷情景的小时分辨与离散程度；当日负荷MAE3.41、实际/预测1.0061，短缺10小时且成本1711.57元，超额成本118.21元；当前负荷/日前敏感性762.24/608.71元。负荷中心小时权重从0.35改0.50，块权重从0.65改0.50，残差0.80改0.90，其余保留。并非由单日短缺推导固定抬量，仍由七天联合负荷情景求解，单日证据有限。',
    edits=[('.25+.75*(.35*rm+.65*rb)[None]+.80*(r-rm[None])', '.25+.75*(.50*rm+.50*rb)[None]+.90*(r-rm[None])')])

record(BRANCH, WEEK, 9,
    '给原负荷模型补入日前价联合误差；当日负荷MAE10.98、超额成本4180.70元，原负荷模型继续保留；日前价方向错4小时、MAE25.62，当前日前敏感性9874.60元且高于负荷6992.02元。新增0.30小时/块混合价格中心与0.70中心化残差，保持35%名义锚点，避免只按负荷修正忽略价差反号。一天不足识别持久偏差，参数为保守建模判断。',
    edits=[('return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])',
            'd = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.30*(.5*dm+.5*db)[None]+.70*(d-dm[None]),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])')])

record(BRANCH, WEEK, 10,
    '减少日前价平滑对端点与局部价差的改动；当日日前价MAE28.37、方向错4小时，第一/第四块实际减预测6.25/-23.20，当前日前敏感性3839.16元。原代码用循环相邻小时平滑，把23点与0点直接连接；改为端点复制的相邻中位，并把平滑权重25%降为15%，其余联合校准保留。单日归因不能证明平滑导致损失，此为保留时间局部信息的小幅修改。',
    edits=[('local = np.median(np.stack([np.roll(d,1),d,np.roll(d,-1)]),axis=0)',
            'padded = np.pad(d,(1,1),mode="edge")\n    local = np.median(np.stack([padded[:-2],d,padded[2:]]),axis=0)'),
           ('base[:,2] = .75*d+.25*local', 'base[:,2] = .85*d+.15*local')])

record(BRANCH, WEEK, 11,
    '为高日前价误差建立分时联合分布；当日日前价实际高于预测71.53、MAE126.86、方向错6小时，归因42524.52元；负荷实际高3.89且四块均正，短缺成本1924.59元。由固定策略重写，负荷半幅混合中心和0.65残差，日前价0.45混合中心及全幅中心化残差，30%名义锚点。仍用原封顶报价，单日不能确认大幅价格低估将延续。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.50*(.5*rm[None]+.5*rb[None]-1.)+.65*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.45*(.5*dm+.5*db)[None]+(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')

record(BRANCH, WEEK, 12,
    '对日前价块中心进行小幅全日合并；当日日前价实际减预测四块32.75/33.51/26.78/32.59，同日变化相近；参考日前归因1401.40元而当前敏感性-3250.23元，后者不是过度校准证明。只将原块中心与全局历史残差中位按75/25混合，保留0.65中心强度、0.85残差和两段端点报价，降低独立块估计噪声。一天不足证明同方向偏差持续。',
    edits=[('bias = np.repeat(np.median(block,axis=0),6)',
            'bias = .75*np.repeat(np.median(block,axis=0),6)+.25*np.median(e)')])

record(BRANCH, WEEK, 13,
    '扩展原加性负荷模型的日前价维度；当日日前价MAE23.65、第一块实际减预测15.20而后三块为负，方向错3小时，当前日前/负荷敏感性2737.24/2476.11元。沿用负荷情景，补入0.45倍小时与块价格中心及0.65中心化残差，保持25%名义锚点与同一历史日配对；长期价敏感性仅70.73元不额外修改。单日不支持全时段统一降价。',
    edits=[('return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])',
            'd = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.45*(.4*dm+.6*db)[None]+.65*(d-dm[None]),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])')])

record(BRANCH, WEEK, 14,
    '负荷从强中心估计略转向残差分散；当日负荷日偏差接近0、四块实际减预测均绝对值不足0.75，但MAE2.96，短缺/超额成本1274.45/963.45元，当前负荷敏感性2192.75元。负荷中心强度0.50降0.40，中心化残差0.80增0.95，其余价格与35%名义锚点保留。此为近零平均误差下对小时不确定性的保守表示，仅一天不能验证长期方差。',
    edits=[('.50+.50*(.5*rm+.5*rb)[None]+.80*(r-rm[None])',
            '.60+.40*(.5*rm+.5*rb)[None]+.95*(r-rm[None])')])

record(BRANCH, WEEK, 15,
    '给三小时负荷中心少量小时细节；当日负荷MAE5.08、第三/第四六小时块实际减预测-5.25/2.40，超额4小时且成本894.19元，当前负荷敏感性470.38元。原0.80三小时块中心拆为0.60块加0.20小时中位，保持总中心强度和0.90残差以及两段报价。当前日前负敏感性-118.56元不作过校准推论；单日不能推出统一压低负荷。',
    edits=[('.8*center[None]+.2+.9*(r-hour_med[None])',
            '.60*center[None]+.20*hour_med[None]+.20+.9*(r-hour_med[None])')])

record(BRANCH, WEEK, 16,
    '针对当日负荷一致低估加入收缩校准；负荷实际高于预测14.00、MAE14.06、均值比1.0855，四块实际减预测10.89/12.97/15.18/16.98，短缺成本7250.18元且无超额，负荷归因3705.51元。由固定策略重写负荷情景，采用0.80倍偏重块的比例中心、0.75残差和20%名义锚点；暂保留价格预测。一天不足证明持续低估，运行时用七天重估而不写死本日上调值。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.80*(.2*rm[None]+.8*rb[None]-1.)+.75*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.20,np.full(len(hf),.80/len(hf))])''')

record(BRANCH, WEEK, 17,
    '在既有联合情景上开放半量成交选择；当日日前价MAE143.49、价差方向错10小时，当前日前价敏感性52036.49元明显大于负荷5447.34元，正偏差成本39710.34元；原部署全部封顶报价。保留负荷与两种价格的联合情景及权重，仅改用两段等量的0/2000端点报价优化，使申报量与成交量能区分。受控敏感性不是实际后悔值，一天不足证明此机制改善，仍受共同申报边界约束。',
    edits=[('return expected_cap(current,upper,np.concatenate([x,current[None]]),np.r_[np.full(len(hf),.8/len(hf)),.2])',
            'return expected_two_price(current,upper,np.concatenate([x,current[None]]),np.r_[np.full(len(hf),.8/len(hf)),.2],price_grid=np.array([0.,2000.]))')])

record(BRANCH, WEEK, 18,
    '日前价中心略向块级合并；当日日前价MAE16.12，四块实际减预测-1.48/15.82/8.36/6.56，当前日前敏感性1318.58元而负荷890.68元；三个正块中的局部差异无需全额跟随。将价格中心小时/块权重40/60改25/75，保留0.60中心强度、0.65残差和原负荷模型。这里仅依一天证据作平滑修改，不声称连续日低估。',
    edits=[('.60*(.4*dm+.6*db)[None]', '.60*(.25*dm+.75*db)[None]')])

record(BRANCH, WEEK, 19,
    '同时保留负荷低估与日前价局部反号；当日负荷实际高3.55、MAE6.43，前三块实际减预测为正而第四块-0.94；日前价方向错2小时，参考日前/负荷归因3682.47/2871.25元。由固定策略重写，负荷0.70混合中心与0.80残差，日前0.35偏块中心与0.70残差，30%名义锚点。单日数据不支持直接搬用旧提案或持续抬量，采用七天运行校准。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.70*(.4*rm[None]+.6*rb[None]-1.)+.80*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.35*(.3*dm+.7*db)[None]+.70*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')

record(BRANCH, WEEK, 20,
    '保留价格模型并分散负荷校准；当日负荷MAE4.95、日均比1.0003，但中间两块实际减预测-3.34/-2.74、末块5.32；短缺/超额成本2685.76/1553.31元，当前负荷敏感性2031.98元而日前仅0.76元。只将负荷中心强度0.85降0.65、残差0.75增0.90，保留价格部分和20%锚点，减少接近零日均误差时对中心的依赖。一天不足判断跨日方差或偏差持续。',
    edits=[('.15+.85*center[None]+.75*(r-rm[None])',
            '.35+.65*center[None]+.90*(r-rm[None])')])

record(BRANCH, WEEK, 21,
    '从固定策略增加负荷风险分布；当日负荷实际高3.31、均值比1.0196，四个六小时块实际减预测均正，短缺11小时、成本2031.85元，负荷归因1962.31元高于日前703.63元。负荷以0.65倍小时/块混合中心和0.80残差构成七天联合情景，保留30%名义锚点及原价格。仅一天支持部分校准，不把当日低估值作为固定上调。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.65*(.35*rm[None]+.65*rb[None]-1.)+.80*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')

record(BRANCH, WEEK, 22,
    '缩小负荷中心的时间合并跨度；当日负荷第一块实际减预测-4.06而后三块3.83/2.57/1.56，MAE5.73、短缺8小时，当前负荷敏感性1418.14元而日前85.06元。只把负荷块中心从六小时改为三小时，保留小时/块40/60混合、0.75强度、全幅残差及价格部分，允许运行历史描述更细的负荷形状。单日块差异不能证明三小时结构持续。',
    edits=[('rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)',
            'rb = np.repeat(np.median(r.reshape(len(hf),8,3),axis=(0,2)),3)')])

record(BRANCH, WEEK, 23,
    '加强部分日前价中心并保留宽残差；当日日前价实际高42.87、MAE92.92、方向错7小时，四块实际减预测均为34至54，当前日前敏感性22460.47元而负荷463.05元。价格中心从0.40倍40/60小时块混合改为0.55倍25/75混合，残差0.70增0.85；保留负荷、20%锚点与两段端点报价。该单日同向偏差不证明长期低估，运行仍用七天估计。',
    edits=[('.40*(.4*dm+.6*db)[None]+.70*(d-dm[None])',
            '.55*(.25*dm+.75*db)[None]+.85*(d-dm[None])')])

record(BRANCH, WEEK, 24,
    '让日前价情景同时保留小时形状和离散度；当日日前价MAE40.42，第二块实际减预测52.54而其余三块为负，方向错4小时，当前日前敏感性17381.53元显著高于负荷4982.94元。将原0.30块价格中心改为0.35倍60/40小时块混合，残差0.65增0.80，负荷和30%锚点保留。日均预测偏高3.66掩盖块间反号，单日不能支持统一减价或持续形状判断。',
    edits=[('.30*db[None]+.65*(d-dm[None])',
            '.35*(.6*dm+.4*db)[None]+.80*(d-dm[None])')])

record(BRANCH, WEEK, 25,
    '给日前价校准增加少量小时中心；当日日前价实际高11.28、MAE20.29、方向错3小时，当前日前敏感性2087.69元高于负荷725.11元；申报无短缺超额，但负偏差成本3197.25元。价格中心由0.25块中位改为0.35倍小时/块各半，保留0.75残差、30%锚点及两段端点选择。一天不能将敏感性当可达收益，修改仅加强局部价差信息表达。',
    edits=[('.25*db[None]+.75*(d-dm[None])',
            '.35*(.5*dm+.5*db)[None]+.75*(d-dm[None])')])

record(BRANCH, WEEK, 26,
    '平滑负荷中心并略增负荷离散度；当日负荷MAE3.84、末块实际减预测-4.15，超额成本827.17元高于短缺368.83元；当前负荷敏感性2227.51元，长期价365.75、日前428.20元。负荷中心小时/块从50/50改35/65，残差0.75增0.85，其余包括0.85中心强度与35%锚点不变。单日不能确认统一负荷高估或用成本直接指定申报量。',
    edits=[('.15+.85*(.50*rm+.50*rb)[None]+.75*(r-rm[None])',
            '.15+.85*(.35*rm+.65*rb)[None]+.85*(r-rm[None])')])

record(BRANCH, WEEK, 27,
    '小幅提高负荷中心校准占比；当日负荷实际/预测0.9900、三块实际减预测为负且末块-5.72，MAE4.51，当前负荷敏感性2459.43元而日前仅75.71元，超额成本678.11元高于短缺163.25元。只将负荷中心强度0.60增0.70并相应中性项0.40降0.30，保留全幅残差、35%锚点和价格。一天不足证明长期高估，方向仍由运行七天中心决定。',
    edits=[('.40+.60*(.4*rm+.6*rb)[None]+(r-rm[None])',
            '.30+.70*(.4*rm+.6*rb)[None]+(r-rm[None])')])

record(BRANCH, WEEK, 28,
    '用轻度负荷校准替代单一预测；当日负荷MAE3.85、首块实际减预测-4.28，实际/预测0.9946，6个超额小时且成本1423.80元，负荷归因2309.13元高于日前809.36元。由固定策略重写，采用0.55倍偏块中心及0.80中心化比例残差，35%名义锚点，价格暂保留。单日多数小误差不支持强均值修正，保留中性情景限制校准依赖。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.55*(.35*rm[None]+.65*rb[None]-1.)+.80*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(BRANCH, WEEK, 29,
    '轻度增加价差中心的小时信息；当日日前价四块实际减预测-17.07/26.27/16.25/6.63、方向错3小时，当前日前敏感性5493.56元高于负荷1858.10元。原价差中心强度0.30增0.40、小时/块35/65改50/50，保留0.90残差、负荷及30%锚点，价差仍保留长期与日前误差的联合关系。仅一天不能证实较强校准有收益，不写死当日价差变化。',
    edits=[('.30*(.35*sm+.65*sb)[None]+.90*(se-sm[None])',
            '.40*(.50*sm+.50*sb)[None]+.90*(se-sm[None])')])

record(BRANCH, WEEK, 30,
    '增宽负荷联合残差；当日负荷实际高4.32、MAE6.07，虽然四块实际减预测均正，仍同时有9个短缺与4个超额小时，成本3392.29/875.14元，当前负荷敏感性2421.36元。保留原0.85负荷中心与价格模型，只把负荷中心化残差0.65增0.85，以表示双侧小时风险。长期价敏感性-711.82元不证明过校准；单日也不能识别长期波动大小。',
    edits=[('.15+.85*(.3*rm+.7*rb)[None]+.65*(r-rm[None])',
            '.15+.85*(.3*rm+.7*rb)[None]+.85*(r-rm[None])')])

record(BRANCH, WEEK, 31,
    '从固定策略增加弱中心与双侧联合残差；当日负荷日偏差仅实际高0.09、MAE3.38，超额5小时、成本3674.29元，负荷归因4355.02元高于日前1395.47元。负荷采用0.35混合中心及全幅中心化比例残差，日前价仅加入0.50中心化残差，35%名义锚点；保持同一历史日配对。一天不足支持均值持续变化，主要表达被日均抵消的小时风险。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.35*(.5*rm[None]+.5*rb[None]-1.)+(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.50*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(BRANCH, WEEK, 32,
    '用负荷为主的联合校准表示超额风险；当日负荷实际/预测0.9895，第一块实际减预测2.10而其余三块为负，超额9小时、成本8263.73元，负荷归因8982.04元；日前方向错4小时、归因2183.32元。由固定策略重写，负荷0.65混合中心与0.95残差，日前0.25块中心与0.50残差，25%名义锚点。单日不能推导全日统一减量，保留分时和双侧样本。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.65*(.4*rm[None]+.6*rb[None]-1.)+.95*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None]+.50*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])''')

record(BRANCH, WEEK, 33,
    '稍加强负荷比例中心；当日四块负荷实际减预测均为负，末块-4.11，均值比0.9910，超额成本1101.02元，当前负荷敏感性2254.79元高于日前1547.93元。只把负荷中心强度0.50增0.60，中性项0.50改0.40，保留0.95残差、价格模型和35%名义锚点。该改动让七天估计的中心略多参与，并非把单日高估当持续事实。',
    edits=[('.50+.50*(.5*rm+.5*rb)[None]+.95*(r-rm[None])',
            '.40+.60*(.5*rm+.5*rb)[None]+.95*(r-rm[None])')])

record(BRANCH, WEEK, 34,
    '保留日前价校准的小时定位；当日价差方向错4小时，23点预测价差-12.33而实际66.50，16点预测-8.15而实际15.33，当前日前敏感性13198.48元远高于负荷823.03元。价格中心小时/块由40/60改65/35，保留0.50中心强度、全幅残差、25%锚点与两段端点报价。单日错向集中在具体小时，不足证明新的小时估计能跨日延续。',
    edits=[('.50*(.4*dm+.6*db)[None]', '.50*(.65*dm+.35*db)[None]')])

record(BRANCH, WEEK, 35,
    '只建立负荷情景以处理双侧偏差成本；当日负荷实际高2.72、均值比1.0167，短缺10小时与超额5小时并存，成本1913.94/2419.66元；负荷归因3579.03元而日前仅50.80元。由固定策略重写负荷0.55混合中心、0.90中心化残差及35%名义锚点，保留价格预测。只有一天，不把全日低估误解成所有小时都应提高申报量。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.55*(.4*rm[None]+.6*rb[None]-1.)+.90*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(BRANCH, WEEK, 36,
    '减少日前价中心的过宽时间合并；当日日前价MAE27.58、方向错6小时，1/2点预测价差-13.80/-51.64而实际45.75/5.50，6点预测63.17而实际-11.62；当前日前敏感性4507.10元高于负荷1550.24元。将价格中心小时/块35/65改55/45，保留0.45收缩、全幅残差、15%锚点与两段报价。一天不能判定校准优劣，修改只提高局部时间分辨率。',
    edits=[('.45*(.35*price_center[:,1]+.65*db)[None]',
            '.45*(.55*price_center[:,1]+.45*db)[None]')])

record(BRANCH, WEEK, 37,
    '增加日前价中心化残差的幅度；当日日前价日偏差仅实际高0.45而MAE21.42，第一/第二/第三块实际减预测-18.42/12.99/10.89，当前日前敏感性2617.60元与负荷2317.83元相近。保留负荷和价格中心，只将日前价残差0.65增0.85，保持25%名义锚点与历史日配对。一天均值近零不能排除小时价差风险，也不能确认长期波动水平。',
    edits=[('.40*(.4*dm+.6*db)[None]+.65*(d-dm[None])',
            '.40*(.4*dm+.6*db)[None]+.85*(d-dm[None])')])

record(BRANCH, WEEK, 38,
    '减弱负荷中心并保留更完整的比例离散度；当日负荷均值比1.0017但14点实际/预测0.867、0点1.098，超额成本3412.20元，当前负荷敏感性3122.01元高于日前752.68元。保留对数比例结构，将中心强度0.65降0.50、小时/块65/35改40/60，残差0.75增0.95；价格与20%锚点不动。单日尾部不能证明原模型致损，仅支持避免过度依赖均值中心。',
    edits=[('.65*(.65*med+.35*block)[None]+.75*(lr-med[None])',
            '.50*(.40*med+.60*block)[None]+.95*(lr-med[None])')])

record(BRANCH, WEEK, 39,
    '对较小日前价校准进行轻度平滑；当日负荷MAE1.21、均值比1.0001，当前负荷敏感性147.19元；日前价MAE19.36、四块实际减预测8.09/12.23/-0.98/-10.10，当前日前敏感性609.09元。仅将价格中心小时/块50/50改35/65，保留0.45中心强度、0.80残差与原混合负荷模型。一天误差不足支持扩大均值修正或强策略重写。',
    edits=[('.45*(.5*dm+.5*db)[None]', '.45*(.35*dm+.65*db)[None]')])

record(BRANCH, WEEK, 40,
    '负荷建模略从中心转向小时残差；当日负荷均值比1.0072，但0点实际/预测0.851、20点1.125，负偏差成本3278.39元；当前负荷敏感性796.36元，日前方向无错且负敏感性-58.24不证明过校准。将负荷中性项0.10增0.25、小时中心0.55降0.40，块中心0.35保留，残差0.80增0.95；两段价格模型保留。一天无法确认尾部频率，仍用运行七天样本。',
    edits=[('.10+.55*rm[None]+.35*rb[None]+.80*(r-rm[None])',
            '.25+.40*rm[None]+.35*rb[None]+.95*(r-rm[None])')])

record(BRANCH, WEEK, 41,
    '保留更完整的日前价离散度；当日日前价MAE16.38、日均实际高1.17，四块实际减预测-17.15/10.03/0.15/11.65，当前日前敏感性2117.77元而负荷133.44元。仅将日前中心化残差0.85增1.00，保留0.35中心收缩、30%锚点及两段端点报价；这样避免小均值掩盖分时价差风险。一天不能确定长期离散度，不把敏感性当可达收益。',
    edits=[('.35*(.4*dm+.6*db)[None]+.85*(d-dm[None])',
            '.35*(.4*dm+.6*db)[None]+1.00*(d-dm[None])')])

record(BRANCH, WEEK, 42,
    '缩小日前价块中心的合并跨度；当日日前价前两块实际减预测14.32/13.37，后两块-2.94/-13.83，方向错3小时，当前日前敏感性6169.06元远高于负荷392.26元。只将价格块中位由六小时改为三小时，保留0.50混合中心、0.75残差、25%名义锚点和既有负荷两段模型。一天的正负时段转换只能支持尝试更细时间表达，不能确认重复模式。',
    edits=[('db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)',
            'db = np.repeat(np.median(d.reshape(len(hf),8,3),axis=(0,2)),3)')])

record(BRANCH, WEEK, 43,
    '适度增加平滑日前价中心；当日日前价实际高27.24且MAE同为27.24，四块实际减预测24.40至31.44，方向错4小时，当前日前/负荷敏感性876.50/566.50元。把价格中心强度0.55增0.65、小时/块35/65改25/75，保留全幅残差、20%锚点及两段报价。单日同向误差不代表未来一致低估，仍由运行七天估计方向。',
    edits=[('.55*(.35*dm+.65*db)[None]+1.00*(e-dm[None])',
            '.65*(.25*dm+.75*db)[None]+1.00*(e-dm[None])')])

record(BRANCH, WEEK, 44,
    '建立弱中心联合情景处理双侧量差；当日负荷均值比0.9994、MAE3.07，短缺与超额各6小时、成本1306.42/689.07元，负荷归因1706.41元；日前归因817.17元而长期价仅31.13元。由固定策略重写，负荷0.40混合中心与0.80残差，日前0.25块中心与0.65残差，40%名义锚点。一天近零负荷偏差支持保守中心而非统一调量，长期价暂保留。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.40*(.4*rm[None]+.6*rb[None]-1.)+.80*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None]+.65*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])''')

record(BRANCH, WEEK, 45,
    '平滑加性负荷中心并增加残差权重；当日负荷第一块实际减预测0.82、后三块均负，MAE3.20，短缺/超额成本1027.16/860.10元，当前负荷敏感性1475.88元高于日前890.56元。负荷中心小时/块65/35改45/55，负荷残差0.75增0.85，保留0.85中心强度、价格部分及20%锚点。一天不能识别稳态偏差，因此仍按历史联合样本表示双侧风险。',
    edits=[('center = .65*med+.35*block', 'center = .45*med+.55*block'),
           ('+.85*center[None]+.75*(e-med[None])', '+.85*center[None]+.85*(e-med[None])')])

record(BRANCH, WEEK, 46,
    '提高日前价中心的小时占比；当日日前价MAE23.61、方向错4小时，四块实际减预测-11.08/0.20/6.63/-4.57，当前日前敏感性1450.00元高于负荷974.18元。将价格中心小时/块30/70改50/50，保留0.45收缩、0.95残差、25%名义锚点和已有两段报价。单日小均值下分时反号提示保留时间形状，但不足证明较细中心一定改善。',
    edits=[('.45*(.30*price_med[:,1]+.70*db)[None]',
            '.45*(.50*price_med[:,1]+.50*db)[None]')])

record(BRANCH, WEEK, 47,
    '给负荷校准中心增加部分中性锚定；当日负荷MAE28.41、均值比0.9559，第三块实际减预测7.75而其余块为负；实际仍有8个短缺小时、成本6045.84元，当前负荷敏感性2855.35元。保留主情景0.95中心与0.90残差，仅把25%中心情景的负荷校准强度0.95降0.50，以表示中心估计不确定性。不能由单日短缺或参考归因38956.59元断言过校准，亦不整体反转原修正。',
    edits=[('center[:,0] = np.maximum(current[:,0]+.95*load_center,0.)',
            'center[:,0] = np.maximum(current[:,0]+.50*load_center,0.)')])

record(BRANCH, WEEK, 48,
    '略增日前价联合残差；当日日前价MAE28.05、实际均值高10.61，四块实际减预测-4.77/13.63/30.52/3.06，当前日前敏感性1003.34元高于负荷538.28元。只将日前价中心化残差0.75增0.90，保留0.50混合中心、负荷与长期价校准、20%锚点。长期价负敏感性-0.99元不足证明过度校准；单日不能确认价格误差方差持续。',
    edits=[('.50*(.35*dm+.65*db)[None]+.75*(d-dm[None])',
            '.50*(.35*dm+.65*db)[None]+.90*(d-dm[None])')])

record(BRANCH, WEEK, 49,
    '略提高联合历史情景相对边际压力情景的权重；当日负荷均值比1.0013、MAE4.40，日前价前三块实际减预测为正而末块-21.18，当前负荷/日前敏感性839.04/1382.33元。原上下价格压力情景合计40%且使用名义负荷，将其各降至15%，联合负荷价格历史情景由60%增70%，保持压力幅度与两段报价。单日不能估计尾部概率，此为减少边际压力对联合关系覆盖的小幅权重修改。',
    edits=[('weights = np.r_[np.full(len(hf),.60/len(hf)),.20,.20]',
            'weights = np.r_[np.full(len(hf),.70/len(hf)),.15,.15]')])

record(BRANCH, WEEK, 50,
    '稍加强偏块的日前价中心；当日日前价预测高于实际15.09、MAE33.39，四块实际减预测均负，方向错5小时，当前日前敏感性6508.28元远高于负荷403.33元。价格中心小时/块由50/50改35/65，中心强度0.50增0.60，保留0.80残差、20%名义锚点和三小时负荷中心及两段报价。一天不能证明统一高估持续，未来校准方向由七天运行数据决定。',
    edits=[('da_center = .5*np.median(e,axis=0)+.5*da_block',
            'da_center = .35*np.median(e,axis=0)+.65*da_block'),
           ('+.5*da_center[None]+.8*(e-np.median(e,axis=0)[None])',
            '+.60*da_center[None]+.8*(e-np.median(e,axis=0)[None])')])
