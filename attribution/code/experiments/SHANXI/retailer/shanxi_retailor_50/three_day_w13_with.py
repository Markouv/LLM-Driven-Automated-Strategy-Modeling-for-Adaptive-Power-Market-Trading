"""Kov: explicit with-attribution week 13 proposals, authored case by case."""
from record_three_day_proposals import record

BRANCH = 'with_attribution'
WEEK = 13

record(BRANCH, WEEK, 1,
    '日前价格的不确定性仍是本案主要问题；目标一天日前MAE119.25、标准差158.01，实际减预测的四块均值为75.81/-37.06/-60.44/68.05，当前策略日前输入反事实贡献16628.94元。均值不能概括日内双向误差；将小时位置系数0.15降至0.10、中心化残差系数0.95升至1.10，保留块位置和负荷处理。一天不足以证明跨日延续，反事实不是可达收益。',
    edits=[('+.15*dm[None]+.45*db[None]+.95*(d-dm[None])',
            '+.10*dm[None]+.45*db[None]+1.10*(d-dm[None])')])

record(BRANCH, WEEK, 2,
    '固定策略加入温和的日前联合情景；一天日前预测偏高7.92、MAE21.54，前三块实际减预测为负而末块15.36，当前日前反事实贡献12500.10元，负荷比1.0054。以0.20小时及0.30块位置、0.85中心化日前残差建模；负荷仅保留0.65中心化波动，原预测权重0.45。保留误差同日配对，一天不能支持确定性向下平移或跨日趋势。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.65*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.20*dm[None]+.30*db[None]+.85*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])''')

record(BRANCH, WEEK, 3,
    '负荷位置校准进一步向块内共享收缩；一天负荷预测偏高10.58、MAE21.22，负荷比0.9600，四块实际减预测为-0.41/-15.29/-15.36/-11.25。当前负荷反事实贡献947.36元、短缺7小时，日前贡献为0。将现有负荷中心小时/块混合0.30/0.70改为0.20/0.80，保留0.70位置强度及1.05残差幅度。单日小时噪声较大，不能从参考归因推断可实现收益。',
    edits=[('.3*rm[None]+.7*rb[None]', '.2*rm[None]+.8*rb[None]')])

record(BRANCH, WEEK, 4,
    '固定策略加入日前误差块位置与分散情景；一天日前预测偏高101.82、MAE168.98，四块实际减预测均负且末块-209.96，参考及当前日前反事实贡献57646.67元，方向错8小时。负荷比1.0037且MAE1.87，暂不校准负荷；采用日前0.15小时加0.50块位置及0.85中心化残差，保留0.30原预测权重。仅一天不支持完整复制偏差或断言未来获益。',
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.15*dm[None]+.50*db[None]+.85*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')

record(BRANCH, WEEK, 5,
    '固定策略同时表示偏低负荷与双向日前误差；一天负荷比1.1141、四块负荷实际减预测均正且末块26.59，短缺成本8647.63元。日前MAE160.52、方向错11小时，日前/负荷反事实贡献33177.76/7610.94元。用0.60负荷位置和0.90残差，日前只用0.15小时加0.25块位置但保留1.05残差；同日联合情景权重0.75，原预测0.25。一日不确定性大，不把方向错作为可精确修正的标签。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.60*(.35*rm[None]+.65*rb[None]-1.)+.90*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.15*dm[None]+.25*db[None]+1.05*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])''')

record(BRANCH, WEEK, 6,
    '在原中心化负荷波动上补充小幅块位置；一天负荷实际减预测四块均正0.94/1.64/1.53/1.16，负荷比1.0089，当前负荷反事实贡献1515.34元、日前贡献0。增加0.25倍块负荷比偏离1的校准，保留现有残差、日前处理及0.65原预测权重。偏差较小且只有一天，采用轻量位置项而不假定长期偏低。',
    edits=[('rm = np.median(r,axis=0)', 'rm = np.median(r,axis=0)\n    rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)'),
           ('1.+.80*(r-rm[None])', '1.+.25*(rb[None]-1.)+.80*(r-rm[None])')])

record(BRANCH, WEEK, 7,
    '日前位置项小幅增加六小时共享；一天日前MAE18.95、方向错3小时，四块实际减预测-11.86/-8.64/5.65/-7.55，当前日前反事实贡献2146.88元。负荷比0.9274且所有块偏低，当前负荷贡献-472.18元本身不证明过校准；保持负荷模型。将日前小时/块系数0.15/0.35改为0.10/0.40，位置总强度和波动不变，避免从单日小时噪声推断跨日形状。',
    edits=[('+.15*dm[None]+.35*db[None]', '+.10*dm[None]+.40*db[None]')])

record(BRANCH, WEEK, 8,
    '日前校准保留分块反向而降低小时位置依赖；一天日前预测偏高48.36、MAE116.49，前三块实际减预测为负而末块108.40，当前日前反事实贡献16736.90元。负荷比0.9784、当前负荷贡献686.44元；保持负荷。将日前小时/块位置0.20/0.50改为0.10/0.60，残差和情景权重不变。此为单日证据下的池化，不把当天末块当成未来已知价格。',
    edits=[('+.20*dm[None]+.50*db[None]', '+.10*dm[None]+.60*db[None]')])

record(BRANCH, WEEK, 9,
    '日前误差接近零均值但方向风险仍需表示；一天日前预测偏差0.40而MAE24.50，方向错5小时，当前日前反事实贡献7458.04元。四块均值较小且异号，保持0.30块位置和原预测0.50权重，仅把中心化日前残差0.80增至1.00；负荷保持既有处理。一天不足以确定尾部概率，此修改表达双向不确定性而不外推平均偏差。',
    edits=[('+.30*db[None]+.80*(d-dm[None])', '+.30*db[None]+1.00*(d-dm[None])')])

record(BRANCH, WEEK, 10,
    '固定策略引入以负荷为主的联合误差情景；一天负荷比1.0135，块误差由-5.15/-1.58转为8.07/4.84，短缺及超额成本2125.09/1904.63元，负荷/日前反事实贡献3447.18/1389.95元。负荷采用0.45倍小时/块0.30/0.70位置及0.85残差，日前仅用0.60中心化残差，原预测与联合情景各0.50。单日均值小而块形状不同，不作全日固定抬高。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.45*(.30*rm[None]+.70*rb[None]-1.)+.85*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.60*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])''')

record(BRANCH, WEEK, 11,
    '日前位置向分块汇总倾斜；一天日前MAE165.17、标准差209.82，四块实际减预测-133.09/6.78/-72.29/27.07，当前日前反事实贡献35146.64元，明显大于负荷2072.82元。将日前小时系数0.15降为0.10、块系数0.20升为0.35，保留1.15残差及负荷联合情景。单日块间异号不支持统一下调全日价格，也不证明以后相同。',
    edits=[('+.15*dm[None]+.20*db[None]', '+.10*dm[None]+.35*db[None]')])

record(BRANCH, WEEK, 12,
    '日前位置在同号块之间进一步池化；一天日前预测偏低25.67且MAE同为25.67，四块实际减预测19.38至30.47，负荷比1.0058。当前日前反事实贡献-1454.33元、参考模型6081.82元，不能据此认定原校准过强；保留0.85校准及两价申报，仅把bias中块/全体中位数权重0.35/0.65改为0.20/0.80。一天不足以支持精细块差异，负贡献不是反向校准依据。',
    edits=[('bias = .35*np.repeat(np.median(block,axis=0),6)+.65*np.median(e)',
            'bias = .20*np.repeat(np.median(block,axis=0),6)+.80*np.median(e)')])

record(BRANCH, WEEK, 13,
    '在现有负荷情景上补充日前不确定性；一天负荷比0.9995、MAE1.01，而日前MAE15.23、偏差-0.10、方向错2小时，当前日前/负荷反事实贡献1550.95/179.24元。加入0.15块位置与0.70中心化日前残差，同历史日与负荷配对，保持0.55原预测权重。均值近零不能抹去双向风险，也不从一天推断稳定偏差。',
    edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.55,np.full(len(hf),.45/len(hf))])',
            '    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.15*db[None]+.70*(d-dm[None]),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.55,np.full(len(hf),.45/len(hf))])')])

record(BRANCH, WEEK, 14,
    '增强日前块形状与双向波动的表示；一天日前MAE120.93、标准差151.05、方向错12小时，块实际减预测53.24/12.30/-67.06/-61.94，当前日前反事实贡献46289.00元。将块位置0.35升至0.45、中心化残差0.90升至1.00，保留负荷与情景权重。负荷及中长期归因含交互，负贡献不作为反向修正依据；一天信息仍不足以确认块形状延续。',
    edits=[('+.35*db[None]+.90*(d-dm[None])', '+.45*db[None]+1.00*(d-dm[None])')])

record(BRANCH, WEEK, 15,
    '负荷位置在原三小时分组内进一步共享；一天负荷MAE3.47而均值实际减预测0.69，四块小幅异号，当前负荷反事实贡献35.54元，短缺及超额成本均0。只将负荷中心的三小时/小时权重0.40/0.15改为0.45/0.10，总位置强度及残差不变，保留两价结构。单日敏感性较低，采用有限池化调整，不把小幅负价格贡献解释为校准错误。',
    edits=[('.40*center[None]+.15*hour_med[None]+.45', '.45*center[None]+.10*hour_med[None]+.45')])

record(BRANCH, WEEK, 16,
    '将负荷位置从比例误差改为MW加性误差；一天负荷实际减预测四块为14.72/15.40/14.99/16.35，标准差仅1.37，负荷比1.0953，短缺11小时。该日较接近等额偏差；保持位置总强度1.00、小时/块0.20/0.80及残差0.75，改用MW差值加到当前负荷。当前负荷反事实贡献-2748.99元不能证明过校准，本改动依据误差量纲形态；一天不证明跨日固定增量。',
    edits=[('r = safe_ratio(ha[:,:,0],hf[:,:,0])', 'le = ha[:,:,0]-hf[:,:,0]'),
           ('rm = np.median(r,axis=0)', 'lm = np.median(le,axis=0)'),
           ('rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)', 'lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)'),
           ('x[:,:,0] *= np.maximum(1.+1.00*(.2*rm[None]+.8*rb[None]-1.)+.75*(r-rm[None]),0.)',
            'x[:,:,0] = np.maximum(current[None,:,0]+1.00*(.2*lm[None]+.8*lb[None])+.75*(le-lm[None]),0.)')])

record(BRANCH, WEEK, 17,
    '在原加性负荷联合模型中扩大日前残差表示；一天日前偏差-8.47远小于MAE120.83，标准差155.80、方向错10小时，当前日前/负荷反事实贡献12549.18/6977.09元。仅将日前中心化残差0.90增至1.10，保留既有位置、负荷残差同日配对及0.30原预测权重。块误差异号且只有一天，因此不提高确定性均值修正，也不把归因当作部署收益。',
    edits=[('+.15*dm[None]+.30*db[None]+.90*(d-dm[None])',
            '+.15*dm[None]+.30*db[None]+1.10*(d-dm[None])')])

record(BRANCH, WEEK, 18,
    '负荷情景改用加性MW误差以表达日内抵消；一天负荷实际减预测均值0.67、MAE19.66，四块-12.33/19.09/5.84/-9.91，而平均负荷比1.0319。当前负荷反事实贡献4845.42元、短缺成本4852.24元。把比例误差换为MW差值，沿用0.35位置强度、小时/块0.35/0.65及0.90残差，原预测权重不变。仅一天，不能将比值均值直接解释为全日稳定上偏。',
    edits=[('r = safe_ratio(ha[:,:,0],hf[:,:,0])', 'le = ha[:,:,0]-hf[:,:,0]'),
           ('rm = np.median(r,axis=0)', 'lm = np.median(le,axis=0)'),
           ('rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)', 'lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)'),
           ('x[:,:,0] *= np.maximum(1.+.35*(.35*rm[None]+.65*rb[None]-1.)+.90*(r-rm[None]),0.)',
            'x[:,:,0] = np.maximum(current[None,:,0]+.35*(.35*lm[None]+.65*lb[None])+.90*(le-lm[None]),0.)')])

record(BRANCH, WEEK, 19,
    '小幅增强已有加性负荷位置项；一天负荷实际减预测四块均正2.35/2.53/4.61/2.36，负荷比1.0176，短缺9小时、成本1792.92元，当前负荷反事实贡献888.77元。将负荷位置系数0.70增至0.80，保留块共享、残差和价格模型。中长期反事实负贡献不证明其预测错误有益；单日小偏差只支持有限调整，不保证未来效果。',
    edits=[('+.70*(.4*lm[None]+.6*lb[None])', '+.80*(.4*lm[None]+.6*lb[None])')])

record(BRANCH, WEEK, 20,
    '日前位置加强块内共享而不追逐小时噪声；一天日前预测偏高9.16、MAE26.97，四块实际减预测-23.63/-11.41/-1.48/-0.11，当前日前反事实贡献4845.18元。负荷MAE20.54且块间异号，保留已有负荷分散；将日前小时/块位置0.15/0.25改为0.10/0.40，残差仍0.80。一天同号价格块证据支持温和位置处理，不等同于跨日偏高判断。',
    edits=[('+.15*dm[None]+.25*db[None]', '+.10*dm[None]+.40*db[None]')])

record(BRANCH, WEEK, 21,
    '固定策略加入负荷与日前同日联合情景；一天负荷比1.0234、四块实际减预测均正，短缺10小时，日前实际减预测各块7.11至12.99、MAE28.67。当前日前/负荷反事实贡献6192.55/2595.60元。采用负荷0.50位置和0.75残差，日前0.15小时加0.45块位置及0.80残差，原预测权重0.35；保持两种误差配对。一日同号证据只支持收缩校准，不代表以后必然偏低。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.50*(.30*rm[None]+.70*rb[None]-1.)+.75*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.15*dm[None]+.45*db[None]+.80*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(BRANCH, WEEK, 22,
    '日前位置引入全体中位数共享；一天日前预测偏高36.97、标准差3.88，四块实际减预测-36.84/-34.70/-38.37/-37.98，当前日前反事实贡献1968.05元。保留0.70位置强度，将内部小时/块权重0.10/0.90改成小时/块/全体0.10/0.40/0.50；负荷模型及残差不动。块间差异相对小，仅据一天减少位置自由度，不把当日36.97直接写入未来价格。',
    edits=[('+.70*(.10*dm+.90*db)[None]', '+.70*(.10*dm+.40*db+.50*np.median(d))[None]')])

record(BRANCH, WEEK, 23,
    '增加负荷中心化残差以覆盖双向偏差；一天负荷MAE21.67、标准差27.31，而实际减预测均值4.24，当前负荷反事实贡献7468.00元，高于日前3260.35元；短缺/超额成本5743.39/2189.15元。将负荷残差0.80升至1.00，保留0.50位置与价格联合配对。四块均值多数为正但不能覆盖小时双向误差，一天不足以确定尾部概率或持续偏低。',
    edits=[('+.50*(.25*rm[None]+.75*rb[None]-1.)+.80*(r-rm[None])',
            '+.50*(.25*rm[None]+.75*rb[None]-1.)+1.00*(r-rm[None])')])

record(BRANCH, WEEK, 24,
    '两价模型中增强日前残差分散；一天日前偏差-0.58而MAE84.51，四块实际减预测44.42/-62.06/-26.24/46.21，当前日前反事实贡献7864.08元，高于负荷1005.32元。负荷加性模型保持；日前中心化残差1.00增至1.15，保留位置强度、原预测0.30权重及0/2000两价集合。一天全日均值近零不能代表小时可预测，也不证明扩大情景必然改善收益。',
    edits=[('+.70*(.15*dm+.85*db)[None]+1.00*(d-dm[None])',
            '+.70*(.15*dm+.85*db)[None]+1.15*(d-dm[None])')])

record(BRANCH, WEEK, 25,
    '将高度共享的负荷比例位置改成加性MW位置；一天负荷实际减预测四块14.55/14.29/13.76/16.36，标准差1.62、负荷比1.0909，当前负荷反事实贡献1247.81元。沿用0.95位置强度及小时/块/全体0.10/0.25/0.65结构，改用负荷差值，残差0.85与两价结构不变。该日偏差更接近等额增量，但不从一天声称长期机制或额外确定收益。',
    edits=[('r = safe_ratio(ha[:,:,0],hf[:,:,0])', 'le = ha[:,:,0]-hf[:,:,0]'),
           ('rm = np.median(r,axis=0)', 'lm = np.median(le,axis=0)'),
           ('rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)', 'lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)'),
           ('x[:,:,0] *= np.maximum(.05+.95*(.10*rm+.25*rb+.65*np.median(r))[None]+.85*(r-rm[None]),0.)',
            'x[:,:,0] = np.maximum(current[None,:,0]+.95*(.10*lm+.25*lb+.65*np.median(le))[None]+.85*(le-lm[None]),0.)')])

record(BRANCH, WEEK, 26,
    '负荷内部误差改为加性MW并保留价差配对；一天负荷MAE17.99、标准差21.55，四块实际减预测8.22/1.01/-10.28/17.57，当前负荷反事实贡献4477.21元、短缺成本6648.32元。将原比例位置和波动改为加性误差，保留0.80位置、小时/块0.35/0.65、1.10残差及情景权重。块间异号不支持统一比例外推；只有一天，保留现有价差处理而不利用负归因反向校准。',
    edits=[('r = safe_ratio(ha[:,:,0],hf[:,:,0])', 'le = ha[:,:,0]-hf[:,:,0]'),
           ('rm = np.median(r,axis=0)', 'lm = np.median(le,axis=0)'),
           ('rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)', 'lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)'),
           ('x[:,:,0] *= np.maximum(.20+.80*(.35*rm+.65*rb)[None]+1.10*(r-rm[None]),0.)',
            'x[:,:,0] = np.maximum(current[None,:,0]+.80*(.35*lm+.65*lb)[None]+1.10*(le-lm[None]),0.)')])

record(BRANCH, WEEK, 27,
    '负荷改用加性MW情景表达超额风险；一天负荷实际减预测四块6.06/-19.72/-5.00/-8.20，MAE22.85，当前负荷反事实贡献10347.78元，超额成本7919.32元集中于1小时。平均比值0.9878不能充分概括MW偏差；沿用0.65位置、小时/块0.25/0.75及1.05残差强度，改用加性负荷差值。仅一日，不能据超额结果断言未来应统一削减申报量。',
    edits=[('r = safe_ratio(ha[:,:,0],hf[:,:,0])', 'le = ha[:,:,0]-hf[:,:,0]'),
           ('rm = np.median(r,axis=0)', 'lm = np.median(le,axis=0)'),
           ('rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)', 'lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)'),
           ('x[:,:,0] *= np.maximum(1.+.65*(.25*rm[None]+.75*rb[None]-1.)+1.05*(r-rm[None]),0.)',
            'x[:,:,0] = np.maximum(current[None,:,0]+.65*(.25*lm[None]+.75*lb[None])+1.05*(le-lm[None]),0.)')])

record(BRANCH, WEEK, 28,
    '增强已有价差误差的中心化波动；一天日前偏差-0.10而MAE16.02、标准差22.84，方向错4小时，当前日前反事实贡献5031.43元；中长期实际减预测各块约1.75至2.07。保留价差误差定义及0.35块位置，把中心化残差0.95升至1.10，负荷不动。一天价格均值近零仍含方向风险，但不能推断后续相同波动或可得收益。',
    edits=[('+.35*db[None]+.95*(d-dm[None])', '+.35*db[None]+1.10*(d-dm[None])')])

record(BRANCH, WEEK, 29,
    '固定策略加入有限的负荷情景；一天负荷比1.0000、MAE3.92，四块实际减预测3.75/-0.57/-2.22/-1.70，短缺3小时、超额5小时。负荷反事实贡献1874.77元，两个价格贡献均0且方向无错。只加0.20块位置及0.90中心化负荷残差，原预测权重0.60，价格沿用当前预测。单日近零均值不支持全面位置平移，保留较大原预测权重。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.20*(rb[None]-1.)+.90*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.60,np.full(len(hf),.40/len(hf))])''')

record(BRANCH, WEEK, 30,
    '固定策略加入负荷位置及日前联合波动；一天负荷实际减预测四块7.33/10.13/8.02/12.37，负荷比1.0583、短缺9小时，日前MAE14.99且末块实际减预测18.08。当前日前/负荷反事实贡献5080.15/2036.78元。设负荷0.65位置及0.75残差，日前0.15小时加0.30块位置及0.80残差，原预测权重0.35。中长期负贡献不作为反向校准依据，单日证据不足以确认未来偏差。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.65*(.25*rm[None]+.75*rb[None]-1.)+.75*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.15*dm[None]+.30*db[None]+.80*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(BRANCH, WEEK, 31,
    '联合价格情景区分日前与中长期残差幅度；一天日前MAE23.33、标准差29.39，中长期MAE2.37，当前日前/中长期反事实贡献1493.82/5.69元。保持原价格块位置与中长期残差0.75，仅将日前中心化残差升至1.00，仍使用相同历史日配对。负荷比0.9990且日内异号，负荷模型保持；一日不能确定精确波动参数或未来收益。',
    edits=[('+.25*eb[None]+.75*(e-em[None])',
            '+.25*eb[None]+np.array([.75,1.00])[None,None,:]*(e-em[None])')])

record(BRANCH, WEEK, 32,
    '固定策略加入以日前为主的联合情景；一天日前预测偏高56.34、MAE125.09、方向错6小时，当前日前反事实贡献39974.48元。负荷四块实际减预测均约-3至-4、比值0.9812，超额11小时。设负荷0.50位置及0.60残差，日前0.10小时加0.45块位置及1.00残差，原预测权重0.30。日前末块实际减预测为正，保留分块双向性，不把单日均值完整平移到未来。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.50*(.25*rm[None]+.75*rb[None]-1.)+.60*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.10*dm[None]+.45*db[None]+1.00*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')

record(BRANCH, WEEK, 33,
    '小幅加强日前块位置项；一天日前预测偏高4.88、MAE17.29，四块实际减预测-12.27/1.66/-10.20/1.28，当前日前反事实贡献4302.20元，高于负荷744.85元。将日前块系数0.30升至0.40，小时0.10、残差0.90和负荷处理不变。块间异号保留在情景中；一天证据不足以判断持续偏高或把归因当作可收回利润。',
    edits=[('+.10*dm[None]+.30*db[None]+.90*(d-dm[None])',
            '+.10*dm[None]+.40*db[None]+.90*(d-dm[None])')])

record(BRANCH, WEEK, 34,
    '负荷位置温和向当前预测收缩；一天负荷偏差0.03、MAE3.14，四块实际减预测均在-0.77至0.52，负荷比1.0004，当前负荷反事实贡献64.82元。把中性/小时/块系数0.15/0.15/0.70改为0.30/0.10/0.60，保留0.95负荷残差和两价价格模型。一日缺少强位置证据，仅限制位置强度，不把低反事实贡献解释为原模型收益结论。',
    edits=[('.15+.15*rm[None]+.70*rb[None]', '.30+.10*rm[None]+.60*rb[None]')])

record(BRANCH, WEEK, 35,
    '为现有负荷情景补充日前联合误差；一天日前实际减预测四块25.99/10.26/-13.86/11.09，MAE25.71、方向错3小时，当前日前反事实贡献2668.62元，负荷1943.64元。加入日前0.15小时与0.30块位置、0.90中心化残差，沿用负荷及原预测0.30权重。同日配对保留关联，只有一天不能将三个正向块外推为确定上涨。',
    edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])',
            '    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.15*dm[None]+.30*db[None]+.90*(d-dm[None]),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])')])

record(BRANCH, WEEK, 36,
    '负荷位置减少小时独立性而保留块差异；一天负荷实际减预测四块-2.22/-3.32/3.68/3.30，MAE5.43、负荷比1.0035，当前负荷反事实贡献617.82元。将负荷中心小时/块0.35/0.65改为0.20/0.80，总位置0.75及残差0.90不变，价格与两价结构保持。日前负贡献-117.65元不证明过校准；单日形状仅支持有限块内共享。',
    edits=[('.75*(.35*rm+.65*rb)[None]', '.75*(.20*rm+.80*rb)[None]')])

record(BRANCH, WEEK, 37,
    '两价策略中小幅增强日前块位置；一天日前预测偏高43.19、MAE113.06，四块实际减预测均负-105.42/-12.67/-49.88/-4.81，当前日前反事实贡献7141.07元。把块系数0.35升至0.45，保留小时0.10、残差1.00、负荷及0.25原预测权重。块间量级差异大，位置仍收缩且保留残差；一天不能证明后续同样偏高。',
    edits=[('+.10*dm[None]+.35*db[None]+1.00*(d-dm[None])',
            '+.10*dm[None]+.45*db[None]+1.00*(d-dm[None])')])

record(BRANCH, WEEK, 38,
    '日前中心化波动小幅扩大，保留现有对数负荷模型；一天日前偏差2.77、MAE21.98、标准差33.35，四块实际减预测20.80/-4.00/-5.53/-22.34，当前日前反事实贡献10481.19元而负荷25.26元。日前残差1.05升至1.15，位置、两价集合及原预测0.20权重保持。一日均值小且块间异号，不增加确定性价格方向假设；反事实不是可达部署收益。',
    edits=[('+.60*(.15*dm+.85*db)[None]+1.05*(d-dm[None])',
            '+.60*(.15*dm+.85*db)[None]+1.15*(d-dm[None])')])

record(BRANCH, WEEK, 39,
    '增强日前误差情景同时保持较大原预测锚；一天负荷MAE0.99、比值0.9992，而日前MAE20.61、标准差27.42，当前日前/负荷反事实贡献2750.56/409.91元。将日前中心化残差0.55升至0.75，保留0.20块位置及0.60原预测权重。单日价格块误差有正有负，采用分散调整而不完整复制当天偏差。',
    edits=[('+.20*db[None]+.55*(d-dm[None])', '+.20*db[None]+.75*(d-dm[None])')])

record(BRANCH, WEEK, 40,
    '日前小幅位置校准向块内池化；一天日前MAE4.01、标准差4.89，四块实际减预测1.79/3.25/-0.93/1.74，当前日前反事实贡献920.65元，参考模型仅167.98元。两种反事实参考不同，不据此宣称策略后悔；将既有0.30位置项的小时/块0.50/0.50改为0.25/0.75，保留残差0.90和两价模型。仅一天，避免增加小时位置自由度。',
    edits=[('+.30*(.5*dm+.5*db)[None]', '+.30*(.25*dm+.75*db)[None]')])

record(BRANCH, WEEK, 41,
    '负荷由比例校准改为加性MW校准；一天负荷实际减预测四块-13.01/-12.09/-13.06/-13.76，标准差1.14、比值0.9316，超额10小时。保持0.85位置、小时/块0.20/0.80及1.10残差强度，改用MW误差直接加到当前负荷；两价与日前模型保持。当前负荷反事实贡献-214.69元不是过校准证据，本改动依据该日近等额误差形态，不假定多日持续。',
    edits=[('r = safe_ratio(ha[:,:,0],hf[:,:,0])', 'le = ha[:,:,0]-hf[:,:,0]'),
           ('rm = np.median(r,axis=0)', 'lm = np.median(le,axis=0)'),
           ('rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)', 'lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)'),
           ('x[:,:,0] *= np.maximum(.15+.85*(.20*rm+.80*rb)[None]+1.10*(r-rm[None]),0.)',
            'x[:,:,0] = np.maximum(current[None,:,0]+.85*(.20*lm+.80*lb)[None]+1.10*(le-lm[None]),0.)')])

record(BRANCH, WEEK, 42,
    '日前位置进一步向六小时块共享；一天日前预测偏差1.29而MAE20.72，四块实际减预测14.40/-11.91/1.87/-9.51，当前日前反事实贡献4449.91元。将0.50日前位置项的小时/块权重0.20/0.80改为0.10/0.90，残差1.15、负荷及两价结构保持。只有一天，均值近零与块间异号支持减少小时位置自由度，不支持统一价格修正。',
    edits=[('+.50*(.2*dm+.8*db)[None]', '+.50*(.10*dm+.90*db)[None]')])

record(BRANCH, WEEK, 43,
    '日前位置加强全体共享而保留正向校准；一天日前预测偏低29.78且MAE同为29.78，四块实际减预测22.03至36.72。当前日前反事实贡献-1013.83元、参考模型6107.40元，不能由负贡献认定过校准。将0.80位置项的小时/块/全体权重0.10/0.50/0.40改为0.05/0.40/0.55，残差和两价结构不变。依据一天同号块减少位置自由度，不声称长期偏低。',
    edits=[('+.80*(.10*dm+.50*db+.40*np.median(e))[None]',
            '+.80*(.05*dm+.40*db+.55*np.median(e))[None]')])

record(BRANCH, WEEK, 44,
    '负荷位置增加全体共享但保持校准强度；一天负荷预测偏高14.78、比值0.9238，四块实际减预测-13.96/-17.45/-12.36/-15.37，当前负荷反事实贡献-752.88元。负贡献不能证明应撤回校准；将负荷小时/块/全体权重0.20/0.55/0.25改为0.10/0.45/0.45，0.90位置及0.65残差不变。一天各块同号但缺少跨日证据，保持价差模型。',
    edits=[('.20*rm[None]+.55*rb[None]+.25*np.median(r)',
            '.10*rm[None]+.45*rb[None]+.45*np.median(r)')])

record(BRANCH, WEEK, 45,
    '日前模型减少小时位置并增强双向残差；一天日前偏差-5.11远小于MAE105.43、标准差140.17，方向错10小时，当前日前反事实贡献33254.39元。将小时位置0.15降至0.05、残差1.00升至1.15，块位置0.40及其他输入保留。中长期贡献-3251.99元含交互，不能据此逆向修正；一天不足以固定未来价格方向，保留两价结构及原预测权重。',
    edits=[('+.15*dm[None]+.40*db[None]+1.00*(d-dm[None])',
            '+.05*dm[None]+.40*db[None]+1.15*(d-dm[None])')])

record(BRANCH, WEEK, 46,
    '负荷情景改用加性MW以表达强双向误差；一天负荷偏差0.60而MAE26.32、标准差34.58，四块实际减预测5.85/-9.34/5.50/-4.40，平均比值1.0353。当前负荷反事实贡献9458.93元、日前仅81.42元。保持0.30位置、小时/块0.35/0.65及0.85残差，改用MW差值，价格不动。一天均值与比值均值不同，不将其解释为稳定比例偏低。',
    edits=[('r = safe_ratio(ha[:,:,0],hf[:,:,0])', 'le = ha[:,:,0]-hf[:,:,0]'),
           ('rm = np.median(r,axis=0)', 'lm = np.median(le,axis=0)'),
           ('rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)', 'lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)'),
           ('x[:,:,0] *= np.maximum(1.+.30*(.35*rm[None]+.65*rb[None]-1.)+.85*(r-rm[None]),0.)',
            'x[:,:,0] = np.maximum(current[None,:,0]+.30*(.35*lm[None]+.65*lb[None])+.85*(le-lm[None]),0.)')])

record(BRANCH, WEEK, 47,
    '混合负荷误差进一步偏向加性MW分量；一天负荷预测偏高19.29、MAE24.58，四块实际减预测-16.03/-16.28/-25.96/-18.87，当前负荷反事实贡献3582.15元，超额成本3320.89元。将加性/按当前负荷缩放的比例分量0.70/0.30改为0.85/0.15，保留原位置、分散、中心情景及价格处理。一天块形状支持减少比例外推依赖，不能确定跨日误差机制。',
    edits=[('load_error = .70*(ha[:,:,0]-hf[:,:,0])+.30*current[None,:,0]*(r-1.)',
            'load_error = .85*(ha[:,:,0]-hf[:,:,0])+.15*current[None,:,0]*(r-1.)')])

record(BRANCH, WEEK, 48,
    '日前位置小幅加强块共享；一天日前预测偏高11.09、MAE21.48，四块实际减预测-8.77/-1.66/-26.49/-7.44，当前日前反事实贡献1769.39元。将小时位置0.15降为0.10、块位置0.40升为0.50，残差0.85及负荷模型保持。负荷比0.9973、日内误差较小；仅一天价格块证据不支持固定未来减价或声称可收回归因金额。',
    edits=[('+.15*dm[None]+.40*db[None]+.85*(d-dm[None])',
            '+.10*dm[None]+.50*db[None]+.85*(d-dm[None])')])

record(BRANCH, WEEK, 49,
    '在已有压力情景中减少负荷小时位置自由度；一天负荷预测偏高9.93、MAE13.54，四块实际减预测-9.06/-8.70/-13.22/-8.76，负荷比0.9497。当前负荷反事实贡献-641.70元不能说明过度校准；仅将0.70负荷位置内小时/块0.35/0.65改为0.20/0.80，保留残差0.95、压力情景与两价权重。一天各块同号支持池化，不推断跨日持续或削弱修正方向。',
    edits=[('.70*(.35*rm+.65*rb)[None]', '.70*(.20*rm+.80*rb)[None]')])

record(BRANCH, WEEK, 50,
    '日前位置更重视块内汇总；一天日前预测偏低9.62、MAE19.02，四块实际减预测14.62/14.97/6.86/2.05，当前日前反事实贡献4061.48元，高于负荷1219.05元。将da_center小时/块权重0.35/0.65改为0.20/0.80，保留0.65位置总强度、1.10残差、负荷及两价模型。一天块间量级差异不支持全日同额上调，池化仍由运行日前七天计算。',
    edits=[('da_center = .35*np.median(e,axis=0)+.65*da_block',
            'da_center = .20*np.median(e,axis=0)+.80*da_block')])
