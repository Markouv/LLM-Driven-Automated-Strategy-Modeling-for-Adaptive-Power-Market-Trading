"""Kov: explicit with-attribution week-10 proposals; no candidate evaluation."""
from record_three_day_proposals import record

BRANCH = 'with_attribution'
WEEK = 10

record(BRANCH, WEEK, 1,
    '001：仅1天，DA误差MAE107.26、4小时价差方向错误，固定参照DA贡献27899.54、负荷7119.27元；负荷比均值1.0032而小时有正负偏差，DA六小时残差异号，不能推断日际延续。由实际部署固定策略加入7天同日联合负荷及DA情景：负荷中心收缩0.35、离散0.85，DA块中心0.20、离散0.85，原预测保留0.30权重，处理方向不确定性。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.35*(.5*rm[None]+.5*rb[None]-1.)+.85*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.20*db[None]+.85*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')

record(BRANCH, WEEK, 2,
    '002：1天负荷比1.0128、小时标准差0.0376，固定负荷贡献7345.63元、当前策略输入敏感性4187.31元，实际超额成本2626.40元且4个超额小时；DA固定贡献仅425.58元。小时负荷尾部双向且一天不足识别新均值，将既有负荷联合残差幅度0.70提高至0.90，保留均值收缩与价格代码。',
    edits=[('+.70*(r-rm[None])','+.90*(r-rm[None])')])

record(BRANCH, WEEK, 3,
    '003：1天实际负荷比0.9188，四块实际减预测负荷均为负，中间两块-35.92、-44.70；超额成本124346.91元、12个超额小时，固定与当前负荷贡献分别194328.01和109590.87元，价格固定贡献为0。只据当天提高运行7天负荷中心修正0.35至0.55，并把原预测权重0.45降至0.30，保留联合离散，不将一天当跨日趋势。',
    edits=[('1.+.35*(.4*rm[None]+.6*rb[None]-1.)','1.+.55*(.4*rm[None]+.6*rb[None]-1.)'),
           ('np.r_[.45,np.full(len(hf),.55/len(hf))]','np.r_[.30,np.full(len(hf),.70/len(hf))]')])

record(BRANCH, WEEK, 4,
    '004：仅1天DA MAE127.43、7小时价差方向错误，固定DA贡献49380.80元、当前输入敏感性54067.54元；负荷比1.0072较集中，DA中午六小时实际减预测170.97但首块-58.77。为保留时段差异，在既有DA模型增加0.15小时中位中心、块中心0.25至0.35，原预测权重0.40至0.30；仍保留残差和预测锚，不能由一天确认趋势。',
    edits=[('+.25*db[None]+.85*(d-dm[None])','+.15*dm[None]+.35*db[None]+.85*(d-dm[None])'),
           ('np.r_[.40,np.full(len(hf),.60/len(hf))]','np.r_[.30,np.full(len(hf),.70/len(hf))]')])

record(BRANCH, WEEK, 5,
    '005：仅1天负荷比均值1.1288、标准差0.1836，DA实际减预测均值61.51且四块为正，3小时价差方向错误；固定负荷与DA贡献13222.87和16507.52元，实际6个超额小时说明不能统一上调负荷。由部署固定策略加入7天同日联合情景，负荷采用0.60收缩中心和0.85残差，DA采用0.15小时加0.35块中心及0.80残差，原预测权重0.25；不外推单日偏差。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.60*(.4*rm[None]+.6*rb[None]-1.)+.85*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.15*dm[None]+.35*db[None]+.80*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])''')

record(BRANCH, WEEK, 6,
    '006：1天负荷比0.9971但小时标准差0.0428，六小时负荷残差正负交替；超额成本6055.18元、当前负荷输入敏感性6631.28元，固定价格贡献均0。该证据更支持负荷离散而非新系统偏差，因此只把既有负荷中心强度0.40收缩到0.25，保留完整残差及原价格模型；一天不能确认长期无偏。',
    edits=[('1.+.40*(.35*rm[None]+.65*rb[None]-1.)','1.+.25*(.35*rm[None]+.65*rb[None]-1.)')])

record(BRANCH, WEEK, 7,
    '007：仅1天24个负荷比均小于1、均值0.9322，四个六小时负荷残差均负；固定负荷贡献61361.32元、当前3579.37元，实际仍10个超额小时和8868.51元超额成本。保留既有联合情景，把负荷中心修正0.75增至0.90以使用运行7天中位数，价格及残差保持；当前反事实不是可达后悔值，一天不保证偏差延续。',
    edits=[('1.+.75*(center[None]-1.)','1.+.90*(center[None]-1.)')])

record(BRANCH, WEEK, 8,
    '008：1天负荷比0.9881、四块负荷实际减预测均负且午间-5.04，固定负荷贡献13044.70元、当前2863.74元，7个超额小时；DA固定贡献199.83元。以小幅负荷调整为主，将现有负荷中心0.55增至0.65，保留块池化、残差及价格权重；仅一天不足确定日际偏差。',
    edits=[('1.+.55*(.25*rm[None]+.75*rb[None]-1.)','1.+.65*(.25*rm[None]+.75*rb[None]-1.)')])

record(BRANCH, WEEK, 9,
    '009：1天负荷比0.9781，四块负荷残差均负、首两块-7.83和-5.27；11个超额小时、超额成本11341.98元，当前负荷敏感性9747.62元大于DA1855.16元。负荷中心修正0.60增至0.75，并把中心由小时/块各半改为0.35/0.65，采用保守块池化；价格负贡献不作过校准证明，单日证据不表明持续。',
    edits=[('1.+.60*(.5*rm[None]+.5*rb[None]-1.)','1.+.75*(.35*rm[None]+.65*rb[None]-1.)')])

record(BRANCH, WEEK, 10,
    '010：1天DA MAE15.67、价差方向全对，固定DA贡献0，负荷固定贡献10454.11元而既有策略仅2个超额小时；当前DA负贡献-129.63元是固定背景输入敏感性，不证明过校准。以当天较小价格误差为有限依据，仅把DA残差幅度0.75收缩至0.60，保留负荷及DA块中心；不据单日声称价格长期稳定。',
    edits=[('+.75*(d-dm[None])','+.60*(d-dm[None])')])

record(BRANCH, WEEK, 11,
    '011：1天DA MAE110.28、7小时价差方向错误，固定DA贡献35861.26元、负荷8326.49元；负荷比1.0292、六小时负荷残差均正，但DA块残差异号且小时大幅摆动。由实际部署固定策略加入运行7天联合情景，负荷中心0.45偏重块池化、离散0.80，DA块中心仅0.15并保留完整离散，预测锚0.25；单日不足确定新价格偏差。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.45*(.25*rm[None]+.75*rb[None]-1.)+.80*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.15*db[None]+1.00*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])''')

record(BRANCH, WEEK, 12,
    '012：1天24小时DA实际减预测均正，均值30.51、标准差3.67，各六小时块29.63至32.26；固定DA贡献1371.69元、当前572.52元。对这个当天一致方向的证据，只将既有池化DA偏移强度0.65增至0.85，保留负荷、离散和两段价格结构；LT负贡献不被解释为过校准，不能由一天断言长期偏差。',
    edits=[('+.65*bias[None]','+.85*bias[None]')])

record(BRANCH, WEEK, 13,
    '013：1天负荷比0.9982但小时标准差0.0363、午间块与其余块异号，12个超额小时、超额成本11449.34元；固定负荷贡献11500.82元、DA1770.45元并有2小时方向错误。由部署固定策略加入负荷弱中心0.25和完整离散，辅以DA块中心0.20及0.60离散，同日联合情景保留0.30原预测权重；一天不足支持全日负荷单向修正。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.25*(.4*rm[None]+.6*rb[None]-1.)+1.00*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.20*db[None]+.60*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')

record(BRANCH, WEEK, 14,
    '014：仅1天负荷比1.0207且小时标准差0.0069，DA MAE88.73、6小时方向错误，固定DA贡献18034.63元远高于负荷1519.44元；DA块残差有正负。由固定策略加入DA块中心0.30、离散0.95，以及负荷块中心0.60和0.50离散，保留0.30原预测锚；负荷全天同向只作当天证据，运行时仍由此前7天校准。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.60*(rb[None]-1.)+.50*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.30*db[None]+.95*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')

record(BRANCH, WEEK, 15,
    '015：1天负荷比0.9997、小时双向离散0.0367，六小时负荷残差交替，固定负荷贡献8404.65元、当前2408.36元；DA MAE4.16且方向全对。把既有负荷中心组合从0.60块+0.20小时+0.20中性锚改为0.40块+0.15小时+0.45中性锚，保留0.90负荷残差和两段报价；针对当天近中性的中心减少点估计依赖，单日不证明长期无偏或价格过校准。',
    edits=[('.60*center[None]+.20*hour_med[None]+.20+.9*(r-hour_med[None])','.40*center[None]+.15*hour_med[None]+.45+.9*(r-hour_med[None])')])

record(BRANCH, WEEK, 16,
    '016：1天24小时负荷比均大于1、均值1.1036，末块实际减预测负荷25.33；无超额小时，当前负荷输入敏感性6138.16元而DA115.09元。保留现有7天负荷中心及离散，仅把原预测权重0.20降至0.10以减弱未经校准的低负荷锚；修正方向由运行历史决定，不把当天正偏差声称为跨日规律。',
    edits=[('np.r_[.20,np.full(len(hf),.80/len(hf))]','np.r_[.10,np.full(len(hf),.90/len(hf))]')])

record(BRANCH, WEEK, 17,
    '017：1天负荷比0.9921但标准差0.1148，首块负荷残差+14.95、其余为负，超额成本42793.76元；DA MAE118.64、4小时方向错误，固定负荷和DA贡献42529.63及19487.36元。由固定策略加入联合残差，负荷中心0.40偏重六小时池化并保留完整离散，DA仅0.15块中心加0.90离散及0.30原预测锚，避免把单个DA极端小时当全日偏移；一天不足支持日际推断。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.40*(.25*rm[None]+.75*rb[None]-1.)+1.00*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.15*db[None]+.90*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')

record(BRANCH, WEEK, 18,
    '018：1天负荷实际减预测均值仅2.42MW，但平均负荷比1.0959、标准差0.4039且单小时比值2.75；午间块-34.00MW，超额成本29279.54元、当前负荷敏感性29038.18元。为减少低预测分母放大负荷情景，将既有乘性负荷改成MW加性联合残差，0.50收缩小时/块中心与完整残差；保留DA和情景权重，不根据比值均值统一抬升。仅一天不能确认误差尺度长期形式。',
    edits=[('r = safe_ratio(ha[:,:,0],hf[:,:,0])\n    rm = np.median(r,axis=0)\n    rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)',
            'le = ha[:,:,0]-hf[:,:,0]\n    lm = np.median(le,axis=0)\n    lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)'),
           ('x[:,:,0] *= np.maximum(1.+.75*(.35*rm[None]+.65*rb[None]-1.)+1.00*(r-rm[None]),0.)',
            'x[:,:,0] = np.maximum(current[None,:,0]+.50*(.35*lm[None]+.65*lb[None])+1.00*(le-lm[None]),0.)')])

record(BRANCH, WEEK, 19,
    '019：1天负荷比均值1.0318受单小时1.372影响，其余多数接近1；DA MAE30.59且1小时方向错误，固定DA和负荷贡献3947.33及3274.86元，5个超额小时。由固定策略加入MW负荷残差，0.35收缩池化中心、0.75离散，配DA块中心0.25和0.65离散，原预测权重0.40；保留同日误差联动，不由一天尾部确定长期偏差。',
    body='''le = ha[:,:,0]-hf[:,:,0]
lm = np.median(le,axis=0)
lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.35*(.4*lm[None]+.6*lb[None])+.75*(le-lm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None]+.65*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])''')

record(BRANCH, WEEK, 20,
    '020：1天负荷比标准差0.1757，前两六小时块负荷残差为负、末块+18.20；当前负荷敏感性10224.37元，DA5150.19元且3小时方向错误。把现有0.40负荷中心由纯小时改成0.40小时/0.60块池化，并在DA情景增加0.20块中心，保留双方残差和预测权重；仅一天支持保守时段平滑，不支持固定全日偏移。',
    edits=[('rm = np.median(r,axis=0)','rm = np.median(r,axis=0)\n    rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)'),
           ('dm = np.median(d,axis=0)','dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)'),
           ('1.+.40*(rm[None]-1.)','1.+.40*(.4*rm[None]+.6*rb[None]-1.)'),
           ('current[None,:,2]+.80*(d-dm[None])','current[None,:,2]+.20*db[None]+.80*(d-dm[None])')])

record(BRANCH, WEEK, 21,
    '021：1天负荷比1.0261，四个六小时负荷残差均正、午间+8.93；当前负荷敏感性2922.93元、2个不足小时，DA敏感性1897.34元。仅把现有负荷中心强度0.40增至0.60，保留0.90联合残差及价格模型，令运行7天的池化中心承担更多修正；当天同向证据不能证明日际持续，LT负敏感性不用于推断过校准。',
    edits=[('1.+.40*(.35*rm[None]+.65*rb[None]-1.)','1.+.60*(.35*rm[None]+.65*rb[None]-1.)')])

record(BRANCH, WEEK, 22,
    '022：1天DA实际减预测24小时均负、均值-38.18且标准差4.43，四块-33.86至-40.60；固定DA贡献3774.85元、当前2174.60元。保持已有负荷离散模型，只把DA中心0.45增至0.70，中心池化从0.25小时/0.75块改成0.10小时/0.90块，保留残差以免把当天一致偏差当确定未来；当前反事实只是固定背景敏感性。',
    edits=[('+.45*(.25*dm+.75*db)[None]','+.70*(.10*dm+.90*db)[None]')])

record(BRANCH, WEEK, 23,
    '023：1天DA MAE107.74、6小时方向错误，固定DA贡献31956.88元；负荷比均值0.9982但末六小时残差-5.65，10个超额小时、固定负荷贡献10710.55元。由固定策略加入同日联合情景，负荷0.35收缩块为主中心和0.80离散，DA0.15小时加0.20块中心与0.90离散，原预测权重0.30；各块异号，仅一天不能支持全日或跨日单向校准。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.35*(.25*rm[None]+.75*rb[None]-1.)+.80*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.15*dm[None]+.20*db[None]+.90*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')

record(BRANCH, WEEK, 24,
    '024：1天DA实际减预测均值-48.82，四块均负但有+235.1等正小时，4小时价差方向错误；当前DA输入敏感性20355.89元、负荷2023.01元。保留现有加性负荷和完整DA残差，只把DA池化中心强度0.35增至0.55，以运行7天中位中心温和调整方向；不把单日负偏差当持续趋势，当前敏感性不等于可实现后悔值。',
    edits=[('+.35*(.3*dm+.7*db)[None]','+.55*(.3*dm+.7*db)[None]')])

record(BRANCH, WEEK, 25,
    '025：1天负荷比24小时均大于1、均值1.0928且标准差0.0094，四块负荷残差15.43至18.18MW；当前负荷敏感性6149.42元、无超额小时，DA580.19元。已有负荷中心接近完整校准，因此仅把原预测情景权重0.30降至0.15，提高既有7天校准情景权重，保留两段报价；一天无法确认长期同向，未增加固定上调常数。',
    edits=[('np.r_[.30,np.full(len(hf),.70/len(hf))]','np.r_[.15,np.full(len(hf),.85/len(hf))]')])

record(BRANCH, WEEK, 26,
    '026：1天四块负荷实际减预测均负、末块-23.93MW，负荷比标准差0.1290，6个超额小时、超额成本19272.70元；固定负荷贡献53330.19元、当前17512.68元，固定价格贡献0。保持负荷中心和完整离散，仅将原预测权重0.35降至0.20，让既有7天负荷校准情景占更多权重；不据当前DA负敏感性判断过校准，单日不证明趋势。',
    edits=[('np.r_[.35,np.full(len(hf),.65/len(hf))]','np.r_[.20,np.full(len(hf),.80/len(hf))]')])

record(BRANCH, WEEK, 27,
    '027：1天负荷比1.0017、四块负荷残差交替，小时比有0.927和1.055，固定负荷贡献4447.15元、当前1454.12元；DA固定贡献204.62元。维持负荷0.90残差而将中心强度0.65收缩至0.45，针对当天近中性但有离散的结构减少中心依赖；保留价格输入，一天不证明长期无偏。',
    edits=[('1.+.65*(.25*rm[None]+.75*rb[None]-1.)','1.+.45*(.25*rm[None]+.75*rb[None]-1.)')])

record(BRANCH, WEEK, 28,
    '028：1天DA均值实际减预测-1.96、MAE20.95，六小时块-1.19、1.33、-5.09、-2.91且2小时方向错误；当前DA敏感性782.55元、负荷1491.44元。保留负荷模型与DA0.80离散，只将DA块中心0.50收缩到0.35，让较小块偏差以较保守力度进入情景；不将一天近中性解释为长期价格稳定。',
    edits=[('+.50*db[None]+.80*(d-dm[None])','+.35*db[None]+.80*(d-dm[None])')])

record(BRANCH, WEEK, 29,
    '029：1天负荷比均值0.9997，但午间六小时残差-6.01MW且小时比低至0.919；超额成本9540.92元、当前负荷输入敏感性8143.68元，DA仅227.95元。只把既有负荷残差幅度0.85增至1.05，保留池化中心和价差模型，以扩大对负荷尾部的情景覆盖；不据一天尾部认定长期分布或做全日偏移。',
    edits=[('+.85*(r-rm[None])','+1.05*(r-rm[None])')])

record(BRANCH, WEEK, 30,
    '030：1天DA MAE29.92、2小时方向错误，当前DA输入敏感性3406.68元高于负荷2165.44元；DA六小时残差正负交替且有-215.5极端小时，既有策略只模拟负荷。新增同日联合DA情景0.15块中心加0.70中心化残差，保留负荷和预测锚，避免单个尾部直接决定均值；一天不足确认价格日际延续。',
    edits=[('x = np.repeat(current[None],len(hf),axis=0)',
            'd = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x = np.repeat(current[None],len(hf),axis=0)'),
           ('return expected_cap(current,upper,',
            'x[:,:,2] = np.maximum(current[None,:,2]+.15*db[None]+.70*(d-dm[None]),0.)\n    return expected_cap(current,upper,')])

record(BRANCH, WEEK, 31,
    '031：1天DA MAE31.12、末小时实际减预测-99.4，1小时价差方向错误；当前DA敏感性3727.19元超过负荷2820.32元，首末六小时块DA残差方向相反。只将既有DA中心0.35块改为0.15小时加0.20块，保留完整残差和负荷结构，让运行7天小时中心保留有限时段差异；没有把单个小时当未来固定修正。',
    edits=[('+.35*db[None]+1.00*(d-dm[None])','+.15*dm[None]+.20*db[None]+1.00*(d-dm[None])')])

record(BRANCH, WEEK, 32,
    '032：1天24小时负荷比均小于1、均值0.9830且标准差0.0048，20个超额小时；DA MAE81.61、5小时价差方向错误，固定负荷10989.98、DA21031.08、LT-2912.06元贡献含交互。由固定策略加入负荷0.70池化中心及0.60离散，并直接模拟LT减DA价差的0.25块中心和0.90同日残差，原预测锚0.35；LT负贡献不证明过校准，单日不足推断跨日持续。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
se = (ha[:,:,1]-ha[:,:,2])-(hf[:,:,1]-hf[:,:,2])
sm = np.median(se,axis=0)
sb = np.repeat(np.median(se.reshape(len(hf),4,6),axis=(0,2)),6)
spread = current[None,:,1]-current[None,:,2]+.25*sb[None]+.90*(se-sm[None])
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.70*(.3*rm[None]+.7*rb[None]-1.)+.60*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,1]-spread,0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(BRANCH, WEEK, 33,
    '033：1天四块负荷残差均负，后两块约-6MW，负荷比0.9820；当前负荷敏感性2962.55元、DA2337.20元且2小时方向错误，DA四块实际减预测均正。负荷中心0.55增至0.70，并在DA0.30块中心上增加0.10小时中心，其余离散和权重保留；修正仍取运行7天中位数，一天不能证明两个偏差将延续。',
    edits=[('1.+.55*(.35*rm[None]+.65*rb[None]-1.)','1.+.70*(.35*rm[None]+.65*rb[None]-1.)'),
           ('+.30*db[None]+.75*(d-dm[None])','+.10*dm[None]+.30*db[None]+.75*(d-dm[None])')])

record(BRANCH, WEEK, 34,
    '034：1天负荷比0.9886，四块实际减预测负荷均负、末块-5.00；实际6个超额小时和6064.74元超额成本，当前负荷输入敏感性5163.23元；固定DA贡献0。只将负荷中心的中性锚0.25改0.15、块权重0.50改0.60，小时与残差不变，增加有限块校准；当前DA负贡献不作为过校准依据，单日不足确认长期偏差。',
    edits=[('.25+.25*rm[None]+.50*rb[None]','.15+.25*rm[None]+.60*rb[None]')])

record(BRANCH, WEEK, 35,
    '035：1天负荷比均值0.9976但小时比范围约0.932至1.117，末块负荷残差-3.70而中间两块小幅正；当前负荷敏感性1723.02元、DA190.97元，1个不足和4个超额小时。仅把负荷残差0.90小幅增至1.00，保留中心与价格模型以覆盖双向尾部；不据一天近中性均值作确定偏移。',
    edits=[('+.90*(r-rm[None])','+1.00*(r-rm[None])')])

record(BRANCH, WEEK, 36,
    '036：1天四块负荷实际减预测均负、负荷比0.9885，4个超额小时；固定负荷贡献12755.39元、当前1100.09元，固定价格贡献0。将负荷中心从0.30中性锚加0.70校准改成0.20加0.80，且中心小时/块权重0.55/0.45改0.35/0.65，保留离散与两段报价；使用保守块池化，单日不能确认趋势或从负价格贡献推断过校准。',
    edits=[('.30+.70*(.55*rm+.45*rb)[None]','.20+.80*(.35*rm+.65*rb)[None]')])

record(BRANCH, WEEK, 37,
    '037：1天DA MAE169.58、11小时价差方向错误，固定DA贡献72377.44元、负荷15680.49元；DA块残差异号且小时大幅摆动，负荷比接近1但存在尾部。由固定策略建立同日联合情景，DA0.10小时加0.20块中心及完整残差，负荷0.35中心和0.85离散，原预测锚0.20；允许两段0/2000价格使数值求解可选择半量清算，针对方向不确定性而非认定任何时段必涨跌，单日证据有限。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.35*(.4*rm[None]+.6*rb[None]-1.)+.85*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.10*dm[None]+.20*db[None]+1.00*(d-dm[None]),0.)
return expected_two_price(current,upper,np.concatenate([current[None],x]),np.r_[.20,np.full(len(hf),.80/len(hf))],price_grid=np.array([0.,2000.]))''')

record(BRANCH, WEEK, 38,
    '038：1天负荷比1.0140，午间六小时残差+6.71而首块-0.99；当前负荷敏感性2470.93元、DA796.33元，实际仅1个超额小时。保留既有对数负荷模型，把池化中心强度0.50增至0.65，价格联合残差与两段结构不变；LT负贡献包含交互并不证明过校准，一天无法确认正负荷偏差延续。',
    edits=[('np.exp(.50*(.20*med+.80*block)[None]','np.exp(.65*(.20*med+.80*block)[None]')])

record(BRANCH, WEEK, 39,
    '039：仅1天负荷MAE0.817MW、比值1.00335且标准差0.0048，固定负荷贡献702.09元、DA212.38元；超额成本394.89元，整体修改保持小幅。由固定策略只引入负荷0.30收缩池化中心和0.50残差，原预测权重0.60，暂不引入价格校准；这是一份有限负荷情景修改，不据一天小误差宣称长期准确。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.30*(.25*rm[None]+.75*rb[None]-1.)+.50*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.60,np.full(len(hf),.40/len(hf))])''')

record(BRANCH, WEEK, 40,
    '040：1天负荷比0.9918，末六小时均小于1、块实际减预测-6.43，其余块方向混合；固定负荷贡献11138.66元、当前795.64元，DA245.52元。仅把负荷中心中性锚0.40改0.30、块权重0.40改0.50，保留0.20小时权重及1.05离散，温和增加块校准；不硬编码末段降量，运行仍取此前7天且单日证据有限。',
    edits=[('.40+.20*rm[None]+.40*rb[None]','.30+.20*rm[None]+.50*rb[None]')])

record(BRANCH, WEEK, 41,
    '041：1天负荷比1.0019但标准差0.0385、小时比约0.891至1.099，六小时负荷残差异号；5个超额小时、超额成本3966.45元，当前负荷敏感性4168.22元而固定价格贡献均0。仅将负荷残差幅度1.00增至1.10，保留中心和两段价格，以覆盖当天双向尾部；DA负敏感性不证明过校准，不能由一天确认尾部频率。',
    edits=[('+1.00*(r-rm[None])','+1.10*(r-rm[None])')])

record(BRANCH, WEEK, 42,
    '042：1天负荷比0.9951，午间六小时实际减预测+2.71、末块-5.17，小时最低比约0.900；4个超额小时、当前负荷敏感性5788.83元，固定价格贡献0。将负荷中心从0.60小时加0.40全天改为0.40小时加0.60六小时块，保留总校准强度与残差，避免全天池化掩盖相反时段；负价格贡献不用于认定过校准，一天不证明时段结构持续。',
    edits=[('center = .6*med+.4*np.median(r)',
            'rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)\n    center = .4*med+.6*rb')])

record(BRANCH, WEEK, 43,
    '043：1天DA实际减预测24小时均正，均值33.07、标准差5.36，四块约31.43至34.51；固定DA贡献2320.60元、当前741.00元且3小时方向错误。只把已有以全天池化为主的DA中心强度0.65增至0.80，负荷、LT和离散不变；LT负贡献只是含交互敏感性，不证明过校准，单日一致方向不保证未来持续。',
    edits=[('+.65*(.10*dm+.30*db+.60*np.median(e))[None]','+.80*(.10*dm+.30*db+.60*np.median(e))[None]')])

record(BRANCH, WEEK, 44,
    '044：1天24个负荷比均低于1、均值0.9203且标准差0.0271，各块实际减预测负荷均负；固定负荷贡献67893.33元而当前贡献-4239.52元，后者不是部署后悔值也不证明过校准。保留0.90强度和0.65离散，只把负荷中心由0.25小时/0.75块改成0.20小时/0.55块/0.25全天中位，针对当天广泛同向作适度池化；单日不足确认长期偏差。',
    edits=[('(.25*rm[None]+.75*rb[None]-1.)','(.20*rm[None]+.55*rb[None]+.25*np.median(r)-1.)')])

record(BRANCH, WEEK, 45,
    '045：1天四个六小时负荷残差均负、比值0.9891，12个超额小时和18148.16元超额成本；DA MAE103.45、4小时方向错误，固定负荷与DA贡献17012.41和21050.09元。由固定策略加入联合负荷0.50池化中心/0.85离散，DA0.30块中心/0.85离散，原预测锚0.30；DA块残差异号，既不固定下调价格也不将一天负荷偏差认作日际趋势。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.50*(.3*rm[None]+.7*rb[None]-1.)+.85*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.30*db[None]+.85*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')

record(BRANCH, WEEK, 46,
    '046：1天DA MAE99.55、3小时方向错误，午间块实际减预测-104.69而末块+30.33；负荷比0.9981但10个超额小时，固定DA贡献14460.34元、负荷9822.87元。由固定策略建立联合情景，DA0.20小时加0.20块中心与0.90离散，负荷0.30收缩池化中心和0.85离散，原预测权重0.35；保留正负残差，不将单日偏移当确定下一日方向。',
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.30*(.35*rm[None]+.65*rb[None]-1.)+.85*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.20*dm[None]+.20*db[None]+.90*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(BRANCH, WEEK, 47,
    '047：1天负荷比0.9006且标准差0.1053，四块实际减预测负荷均负但有单小时比1.20；4个超额小时、超额成本15647.92元，当前负荷敏感性4285.62元大于DA412.80元。保留已有加性/乘性混合中心和校准锚，只将负荷残差0.90增至1.05，扩大对双向尾部的覆盖；不把固定参照148807.10元当当前可达收益，一天不能确认日际偏差。',
    edits=[('+.90*(load_error-load_med[None])','+1.05*(load_error-load_med[None])')])

record(BRANCH, WEEK, 48,
    '048：1天负荷比0.9984，首六小时残差-4.50、第二块+2.68，第二块内小时比含0.934和1.065；当前负荷敏感性2444.58元、DA210.76元。保持负荷中心0.30强度和0.95离散，将中心的六小时池化细化为三小时池化以保留有限块内差异；仍以7天历史合并估计，不硬编码当天小时方向，单日证据不足确认持续。',
    edits=[('rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)',
            'rb = np.repeat(np.median(r.reshape(len(hf),8,3),axis=(0,2)),3)')])

record(BRANCH, WEEK, 49,
    '049：1天负荷比0.9229、标准差0.1230，首末六小时负荷残差-31.09和-42.55，中间第二块+1.58；7个超额小时、超额成本16561.03元，当前负荷敏感性12319.62元。将0.70原始比例残差模型拆成0.70池化中心加0.95中心化残差，中心为0.35小时/0.65块，保留价格和压力情景；负LT贡献不证明过校准，单日不能确认分布延续。',
    edits=[('x[:,:,0] *= np.maximum(.7*r+.3,0.)',
            'rm = np.median(r,axis=0)\n    rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,0] *= np.maximum(.30+.70*(.35*rm+.65*rb)[None]+.95*(r-rm[None]),0.)')])

record(BRANCH, WEEK, 50,
    '050：1天负荷比1.0056、标准差0.0292，六小时负荷残差仅+1.77、+1.43、+0.85、-0.26；当前负荷敏感性1806.39元、DA261.75元且2个超额小时。只将三小时负荷中心强度0.90收缩到0.75、中性锚0.10提高到0.25，保留0.85离散和既有两段价格；针对当日较小中心偏差作温和调整，不能由一天判定长期无偏。',
    edits=[('.90*block[None]+.10+.85*(r-rm[None])','.75*block[None]+.25+.85*(r-rm[None])')])
