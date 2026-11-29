"""Kov: explicit, manually reasoned with-attribution proposals for week 3.

Only the assigned one-day packets and their deployed predecessor sources were
read. Entries below are authored decisions, not a candidate or score selector.
"""
from record_three_day_proposals import record


BOUNDARY = '；只观察目标历史1天，不能认定跨日持续；运行校准仍使用求解日前7天。归因仅作受控固定模型贡献和前策略输入敏感性解释，不视为可达收益或校准过度证明。'
PROPOSALS = [
    (1, '日前价格不确定性补充；当日负荷比0.995、日前实际减预测均值4.31但MAE25.00，3小时价差方向错误；前策略输入敏感性日前2329元、负荷507元，原代码仅用日前六小时中心；保留负荷和中心校准，新增0.50倍逐小时去中位数的日前残差情景，和负荷保持同日配对', dict(edits=[
        ('    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)', '    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)'),
        ('current[None,:,2]+.25*db[None]', 'current[None,:,2]+.25*db[None]+.50*(d-dm[None])'),
    ])),
    (2, '日前中心按时段收缩；当日日前实际减预测六小时均值3.97/-6.69/-33.56/11.38，4小时价差方向错误，前策略日前敏感性3602元显著于负荷626元；用六小时中位数替代全日中位数参与日前中心，并把逐小时残差改为0.85倍去中位数形式，保留负荷和报价上限', dict(edits=[
        ('    price_center = .5*np.median(e,axis=0)+.5*np.median(e)', '    price_block = np.repeat(np.median(e.reshape(len(hf),4,6),axis=(0,2)),6)\n    price_center = .5*np.median(e,axis=0)+.5*price_block'),
        ('.5*price_center[None]+e-np.mean(e,axis=0)[None]', '.5*price_center[None]+.85*(e-np.median(e,axis=0)[None])'),
    ])),
    (3, '补充联合日前残差；当日日前MAE29.43而均值误差仅-0.44，6小时价差方向错误，前策略日前敏感性5717元、负荷1122元；前版只有负荷情景，新增0.35倍日前六小时中位数及0.65倍去逐小时中位数残差，保留原负荷场景和25%原预测锚点', dict(edits=[
        ('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])', '    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.35*db[None]+.65*(d-dm[None]),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])'),
    ])),
    (4, '固定策略补充温和联合校准；当日负荷比0.995、超额成本1935元且超额7小时，日前5小时价差方向错误；受控贡献负荷2354元、日前5014元。将固定点预测改为负荷小时/六小时中位中心的0.65倍校准及0.60倍离差，日前0.35倍六小时中心及0.60倍离差，保留30%原预测权重', dict(body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
center = .55*rm+.45*rb
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.65*(center[None]-1.)+.60*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.35*db[None]+.60*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])
''')),
    (5, '增强日前时点差异表达；当日日前实际减预测均值1.48、MAE21.54，3小时价差方向错误，前策略日前敏感性5386元、负荷765元；保留负荷校准，把日前中心改为小时/六小时中位数各半且仍只取0.35倍，离差由0.60增至0.75，避免仅靠全时段平移解释方向错误', dict(edits=[
        ('.35*db[None]+.60*(d-dm[None])', '.35*(.5*dm+.5*db)[None]+.75*(d-dm[None])'),
    ])),
    (6, '日前中心增加有限小时分辨率；当日日前实际减预测六小时均值0.23/14.25/-2.14/20.90，2小时价差错误；前策略日前敏感性932元、负荷267元，中长期虽预测高3.41但受控贡献为0，不据此重设报价；保留负荷分位场景，日前中心由0.35倍六小时中位数改为0.20倍六小时加0.25倍小时中位数', dict(edits=[
        ('current[None,:,2]+.35*db[None]', 'current[None,:,2]+.20*db[None]+.25*np.median(d,axis=0)[None]'),
    ])),
    (7, '优先表示负荷双侧误差；当日负荷比均值1.012但标准差0.051，短缺6小时、超额5小时，超额成本4380元；受控负荷贡献4803元高于日前760元。固定策略改为小时/六小时中位数各半的0.70倍负荷中心及0.75倍同小时离差场景，留20%原预测；价格沿用输入', dict(body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
center = .5*rm+.5*rb
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.70*(center[None]-1.)+.75*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.20,np.full(len(hf),.80/len(hf))])
''')),
    (8, '日前时段中心适度加强；当日日前实际减预测四块均为负且为-9.70/-12.75/-1.55/-10.44，3小时价差方向错误；前策略日前敏感性4262元、负荷1629元。日前中心系数0.40改0.50，小时/块中位数权重由各半改0.35/0.65，保持0.75离差和负荷场景；单日同向不外推为趋势', dict(edits=[
        ('.40*(.5*dm+.5*db)[None]', '.50*(.35*dm+.65*db)[None]'),
    ])),
    (9, '负荷中心加入六小时池化；当日负荷比1.001但四块0.996/1.009/1.008/0.989，短缺成本743元、超额924元；前策略负荷敏感性1336元大于日前739元。保留双侧分位幅度，把负荷中心的小时/邻时权重0.65/0.35改为小时0.50、邻时0.25、六小时0.25，以有限样本共享时段信息', dict(edits=[
        ('    center = .65*med+.35*local', '    block = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)\n    center = .50*med+.25*local+.25*block'),
    ])),
    (10, '日前中心与离差分别收缩；当日日前预测低5.36、MAE15.95且2小时价差方向错误，前策略日前输入敏感性3329元、负荷720元；保留原当前预测平滑和负荷处理，原0.80倍逐日完整价格残差改为0.50倍小时/六小时中位中心加0.65倍去小时中位数离差，以减轻少量校准样本对中心的影响', dict(edits=[
        ('    x = np.repeat(base[None],len(hf),axis=0)', '    e = ha[:,:,2]-hf[:,:,2]\n    em = np.median(e,axis=0)\n    eb = np.repeat(np.median(e.reshape(len(hf),4,6),axis=(0,2)),6)\n    x = np.repeat(base[None],len(hf),axis=0)'),
        ('base[None,:,2]+.8*(ha[:,:,2]-hf[:,:,2])', 'base[None,:,2]+.50*(.5*em+.5*eb)[None]+.65*(e-em[None])'),
    ])),
    (11, '日前校准中心适度向时段信息倾斜；当日日前实际减预测均值11.59，六小时均值1.59/30.85/18.59/-4.67，2小时价差方向错误；前策略日前敏感性3005元高于负荷985元。日前中心系数由0.50改0.55，小时/六小时比重由0.50/0.50改0.35/0.65，保留0.75离差与20%原预测锚点', dict(edits=[
        ('.50*(.5*dm+.5*db)[None]', '.55*(.35*dm+.65*db)[None]'),
    ])),
    (12, '日前离差与中心分离；当日日前四块实际减预测均值0.42/-1.28/-2.21/1.26接近零，但标准差26.17且6小时价差方向错误；前策略日前敏感性7752元、负荷844元。保留两段0/2000报价，将日前块中心0.60收缩为0.30，离差从0.60倍去均值改0.85倍去中位数，以更充分表示双侧价格不确定性；不从690元负偏差成本单独推断两段报价不当', dict(edits=[
        ('.6*bias[None]+.6*(e-np.mean(e,axis=0)[None])', '.30*bias[None]+.85*(e-np.median(e,axis=0)[None])'),
    ])),
    (13, '增强日前情景分散而限制中心偏移；当日日前均值误差-0.14但MAE24.36，4小时价差方向错误；前策略日前敏感性4374元，负荷3056元。保留对数负荷处理，将0.40倍完整日前残差改为0.35倍小时/六小时中位中心加0.65倍去小时中位数离差，保留25%原预测', dict(edits=[
        ('    x[:,:,2] = np.maximum(current[None,:,2]+.4*(ha[:,:,2]-hf[:,:,2]),0.)', '    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.35*(.5*dm+.5*db)[None]+.65*(d-dm[None]),0.)'),
    ])),
    (14, '日前中心从全日常数改为有限时段形状；当日日前实际减预测六小时均值-0.91/-9.12/0.56/-4.56，3小时价差方向错误；前策略日前敏感性3623元高于负荷1511元。保留五个负荷分位场景，把0.25倍全日价格残差中位数改为0.40倍小时/六小时中位数各半，使价格中心可以反映局部误差而不强设共同日偏移', dict(edits=[
        ('    x[:,:,2] = np.maximum(current[None,:,2]+.25*np.median(ha[:,:,2]-hf[:,:,2]),0.)', '    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.40*(.5*dm+.5*db)[None],0.)'),
    ])),
    (15, '两段策略扩大日前残差表达；当日日前MAE24.67、实际减预测均值1.80，六小时残差正负混合且4小时价差方向错误；前策略日前敏感性6896元、负荷1087元。保留三小时负荷池化和0/2000两段价格，0.50倍完整日前残差改成0.35倍小时/六小时中位中心加0.75倍去小时中位数离差，不将负偏差成本488元单独作为改报价的理由', dict(edits=[
        ('    x[:,:,2] = np.maximum(current[None,:,2]+.5*(ha[:,:,2]-hf[:,:,2]),0.)', '    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.35*(.5*dm+.5*db)[None]+.75*(d-dm[None]),0.)'),
    ])),
    (16, '负荷中心加强六小时池化；当日负荷实际减预测四块2.12/-0.60/-1.58/-2.36，均值-0.60但MAE3.75，前策略负荷敏感性981元；日前敏感性-180元仅为带相互作用的输入反事实，不证明价格校准过度，故保留价格。负荷中心小时/六小时权重0.60/0.40改为0.40/0.60，保留总体校准强度与离差', dict(edits=[
        ('.65*(.6*m+.4*mb)[None]', '.65*(.4*m+.6*mb)[None]'),
    ])),
    (17, '负荷时段池化保留双侧离差；当日负荷比1.004但标准差0.033，短缺7小时、超额4小时，超额成本1989元；前策略负荷敏感性2275元，日前2750元。价格已有中心与离差处理，先将纯逐小时负荷中心改为小时0.55加六小时0.45，离差仍去原逐小时中位数，避免改变离差中心含义；不把中长期负贡献解释为校准过度', dict(edits=[
        ('    center = np.median(r,axis=0)', '    hour = np.median(r,axis=0)\n    block = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)\n    center = .55*hour+.45*block'),
        ('.6*(r-center[None])', '.6*(r-hour[None])'),
    ])),
    (18, '数量中心和日前时段形状小幅调整；当日负荷比1.018，后三个六小时块约1.02以上，短缺成本1587元而超额431元；前策略负荷敏感性1488元、日前2396元，日前3小时方向错误。负荷中心校准0.70改0.80且不扩大离差；日前0.35倍块中心改为0.40倍小时0.40/块0.60中位中心，保持原联合残差和20%预测锚点', dict(edits=[
        ('+.7*center[None]+.6*(e-hour[None])', '+.80*center[None]+.6*(e-hour[None])'),
        ('.35*db[None]+.65*(d-dm[None])', '.40*(.4*dm+.6*db)[None]+.65*(d-dm[None])'),
    ])),
    (19, '日前中心改用稳健小时与块统计；当日日前实际减预测均值5.38，四块5.38/7.14/9.90/-0.92，2小时价差方向错误；前策略日前敏感性3709元高于负荷584元。将全样本块均值改中位数，中心从0.65倍纯块均值改0.50倍小时/块中位数各半，离差保持0.75倍但改去小时中位数；负中长期贡献不作过校准判断', dict(edits=[
        ('    block_da = np.repeat(np.mean(e[:,:,2].reshape(len(hf),4,6),axis=(0,2)),6)', '    hour_da = np.median(e[:,:,2],axis=0)\n    block_da = np.repeat(np.median(e[:,:,2].reshape(len(hf),4,6),axis=(0,2)),6)'),
        ('.65*block_da[None]+.75*(e[:,:,2]-np.mean(e[:,:,2],axis=0)[None])', '.50*(.5*hour_da+.5*block_da)[None]+.75*(e[:,:,2]-hour_da[None])'),
    ])),
    (20, '负荷中心按时段而非全日池化；当日负荷比0.992、四块0.986/0.989/0.999/0.996，超额8小时且成本3009元；前策略负荷敏感性3030元高于日前1008元。将0.60倍逐日比率加0.40全日中位数改为小时/六小时中位数各半并取0.85中心校准、0.75离差，保留15%中心中性成分与原价格处理', dict(edits=[
        ('    x[:,:,0] *= np.maximum(.6*r+.4*np.median(r),0.)', '    rm = np.median(r,axis=0)\n    rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)\n    center = .5*rm+.5*rb\n    x[:,:,0] *= np.maximum(.15+.85*center[None]+.75*(r-rm[None]),0.)'),
    ])),
    (21, '负荷双侧情景适度扩展；当日负荷比均值1.010、标准差0.041，末六小时1.039而前两块近1，短缺成本1619元和超额3107元同时存在；前策略负荷敏感性3146元、日前2776元。保留价格中心，负荷三个分位由0.20/0.50/0.80扩至0.15/0.50/0.85，尾部离差系数0.70改0.85，避免把均值偏低预测直接变成全小时加量', dict(edits=[
        ('np.quantile(e,[.2,.5,.8],axis=0)', 'np.quantile(e,[.15,.5,.85],axis=0)'),
        ('np.stack([center+.7*(lo-mid),center,center+.7*(hi-mid)])', 'np.stack([center+.85*(lo-mid),center,center+.85*(hi-mid)])'),
    ])),
    (22, '日前联合残差适度增强；当日日前预测低9.10、MAE27.02，实际减预测四块3.48/1.12/28.42/3.37，3小时方向错误；前策略日前敏感性5620元，负荷仅303元。日前中心从0.30倍纯块中位数改0.45倍小时/块中位数各半，离差0.50改0.70，保留25%原预测；中长期负敏感性不解释为其校准过度', dict(edits=[
        ('.30*db[None]+.50*(d-dm[None])', '.45*(.5*dm+.5*db)[None]+.70*(d-dm[None])'),
    ])),
    (23, '日前残差扩散与时段中心并用；当日日前标准差33.21、MAE25.09，实际减预测四块-5.99/-19.25/4.43/0.18且4小时方向错误；前策略日前敏感性4448元高于负荷1617元。保留加法/乘法混合负荷，日前0.35倍块中心改0.40倍小时0.40/块0.60中位中心，离差0.45改0.70；中长期负贡献不作为定向反校准依据', dict(edits=[
        ('.35*db[None]+.45*(d-dm[None])', '.40*(.4*dm+.6*db)[None]+.70*(d-dm[None])'),
    ])),
    (24, '仅对负荷中心作有限池化；当日负荷MAE4.18、比率均值1.004，短缺6小时成本660元、超额成本178元；前策略负荷敏感性412元，价格两项分别55和29元，故不大改价格。把混合加法/乘法负荷中心从纯小时中位数改为小时0.65加六小时0.35，保留0.75倍同日离差与20%原预测', dict(edits=[
        ('    x[:,:,0] = np.maximum(.75*load_joint+.25*np.median(load_joint,axis=0)[None],0.)', '    load_error = load_joint-current[None,:,0]\n    load_med = np.median(load_error,axis=0)\n    load_block = np.repeat(np.median(load_error.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,0] = np.maximum(current[None,:,0]+.65*load_med[None]+.35*load_block[None]+.75*(load_error-load_med[None]),0.)'),
    ])),
    (25, '日前中心池化而保留完整残差离差；当日日前实际减预测均值1.94、标准差24.87，5小时价差方向错误；前策略日前敏感性4522元、负荷1212元。将原0.50倍小时中位中心改为0.40倍小时0.40/六小时0.60中位中心，保留1.0倍去小时中位数离差及30%原预测，不因中长期负敏感性而反向校准中长期价格', dict(edits=[
        ('    x[:,:,2] = np.maximum(current[None,:,2]+e-.5*np.median(e,axis=0)[None],0.)', '    em = np.median(e,axis=0)\n    eb = np.repeat(np.median(e.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.40*(.4*em+.6*eb)[None]+e-em[None],0.)'),
    ])),
    (26, '固定策略补充双侧负荷和日前情景；当日负荷比1.003但标准差0.043，短缺7小时/超额8小时，成本934/2254元；受控贡献负荷3011元、日前2898元，日前3小时方向错误。采用0.75倍小时/六小时负荷中位中心与0.70离差，日前0.30倍小时/块中位中心与0.65离差，同日配对且保留25%原预测', dict(body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.25+.75*(.5*rm+.5*rb)[None]+.70*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.30*(.5*dm+.5*db)[None]+.65*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])
''')),
    (27, '价差校准中心池化并扩大离差；当日日前均值误差1.06而MAE24.36，3小时方向错误，前策略日前敏感性4417元、负荷1456元。保留直接联合价差残差表示，中心从0.50倍纯小时中位改0.40倍小时/六小时中位数各半，离差0.70改0.85；负荷场景与20%原预测保持', dict(edits=[
        ('    center = np.median(spread_error,axis=0)', '    center = np.median(spread_error,axis=0)\n    spread_block = np.repeat(np.median(spread_error.reshape(len(hf),4,6),axis=(0,2)),6)'),
        ('+.5*center[None]+.7*(spread_error-center[None])', '+.40*(.5*center+.5*spread_block)[None]+.85*(spread_error-center[None])'),
    ])),
    (28, '价差中心共享时段信息；当日日前实际减预测四块10.14/-9.04/14.44/2.89且2小时方向错误，一小时将正价差误报负、另一小时相反；前策略日前敏感性1732元高于负荷854元。价差中心0.45倍强度不变但改小时0.60/块0.40中位数，离差0.60增至0.75，保留30%原预测', dict(edits=[
        ('    sm = np.median(se,axis=0)', '    sm = np.median(se,axis=0)\n    sb = np.repeat(np.median(se.reshape(len(hf),4,6),axis=(0,2)),6)'),
        ('+.45*sm[None]+.60*(se-sm[None])', '+.45*(.6*sm+.4*sb)[None]+.75*(se-sm[None])'),
    ])),
    (29, '在现有负荷场景上增加日前误差；当日负荷比1.009、短缺6小时但无超额，保留已有高负荷代表情景；日前MAE23.69、2小时价差方向错误，前策略日前敏感性1551元大于负荷464元。仅在占65%权重的同日历史负荷场景加0.25倍日前块中位中心和0.55倍去小时中位数离差，原预测及高负荷代表价格仍用输入', dict(edits=[
        ('    x[:,:,0] *= np.maximum(r,0.)', '    x[:,:,0] *= np.maximum(r,0.)\n    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None]+.55*(d-dm[None]),0.)'),
    ])),
    (30, '日前离差幅度适度扩大；当日日前均值误差-0.44但MAE21.58、标准差28.76，5小时价差方向错误；前策略日前敏感性6049元高于负荷877元。保留对数负荷、0.25倍日前块中心及20%原预测锚点，仅将去小时中位数日前残差系数0.60提高到0.85，以表示均值接近零时仍存在的方向风险', dict(edits=[
        ('.25*db[None]+.60*(d-dm[None])', '.25*db[None]+.85*(d-dm[None])'),
    ])),
    (31, '联合完整残差场景略增权；当日负荷比1.002但标准差0.047、四块0.986/0.975/1.010/1.038，短缺成本1540元及超额2716元并存；前策略负荷敏感性2997元、日前1720元且日前标准差31.97。保留原完整/半幅联合场景内容，权重由原预测0.20/半幅0.40/完整0.40改为0.20/0.30/0.50，强化已存在双侧情景而不施加全日偏置', dict(edits=[
        ('weights = np.r_[.2,np.full(len(hf),.4/len(hf)),np.full(len(hf),.4/len(hf))]', 'weights = np.r_[.2,np.full(len(hf),.3/len(hf)),np.full(len(hf),.5/len(hf))]'),
    ])),
    (32, '为联合校准保留预测锚点；当日日前均值误差0.92、标准差24.74，四块残差正负混合且4小时价差方向错误，负荷比四块1.005/0.984/0.984/1.004；前策略日前敏感性1631元、负荷878元。原代码全部权重在历史校准情景，改为20%原预测加80%原联合情景，在单日反馈无法确认中心可延续时保留两类信息，不再改变原中心或离差', dict(edits=[
        ('    return expected_cap(current,upper,x)', '    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.20,np.full(len(hf),.80/len(hf))])'),
    ])),
    (33, '日前中心增加小时信息；当日日前预测高6.10，实际减预测六小时均值3.62/-6.48/-17.94/-3.59，3小时都把实际正价差报为负；前策略日前敏感性1380元高于负荷570元。保留四小时池化结构及总中心系数0.70，把纯块中心改0.50倍块加0.20倍小时中位数，离差和15%原预测不变', dict(edits=[
        ('current[None,:,2]+.7*block[None]+.65*(e-np.mean(e,axis=0)[None])', 'current[None,:,2]+.50*block[None]+.20*np.median(e,axis=0)[None]+.65*(e-np.mean(e,axis=0)[None])'),
    ])),
    (34, '两段报价内补充日前小时中心；当日日前实际减预测四块-5.56/-11.99/18.08/-12.45，2小时价差方向错误；前策略日前敏感性2742元、负荷1145元。保留0/2000两段报价、负荷和0.85日前离差，仅把0.50倍纯六小时中心改为0.50倍小时0.40/块0.60中位中心，避免相反时段误差被块平均完全覆盖', dict(edits=[
        ('.50*db[None]+.85*(e[:,:,1]-dm[None])', '.50*(.4*dm+.6*db)[None]+.85*(e[:,:,1]-dm[None])'),
    ])),
    (35, '负荷离差扩展且中心不变；当日负荷比1.012、标准差0.045，四块1.015/1.022/0.983/1.025，短缺7小时、超额6小时且两项成本1202/1681元；前策略负荷敏感性2672元，日前5254元已有0.80离差处理。负荷保留原0.50小时中位数加0.40块中位数加0.10中性中心，只把去小时中位数离差由0.50改0.75；不按中长期负值反校准', dict(edits=[
        ('    x[:,:,0] *= np.maximum(.5*r+.4*b[None]+.1,0.)', '    rm = np.median(r,axis=0)\n    x[:,:,0] *= np.maximum(.50*rm[None]+.40*b[None]+.10+.75*(r-rm[None]),0.)'),
    ])),
    (36, '两段策略负荷中心增加块池化；当日负荷比四块1.018/0.971/1.034/1.015，标准差0.035，2小时超额成本1672元；前策略负荷敏感性1865元，日前2666元已用0.85离差。保留价格处理、0.30中性负荷成分及0.70离差，负荷中心由纯小时中位数改为小时0.55/六小时0.45，使少量历史样本的水平估计平滑', dict(edits=[
        ('    x[:,:,0] *= np.maximum(.7*r+.3,0.)', '    rm = np.median(r,axis=0)\n    rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,0] *= np.maximum(.30+.70*(.55*rm+.45*rb)[None]+.70*(r-rm[None]),0.)'),
    ])),
    (37, '固定策略增加负荷双侧残差；当日负荷比1.002、标准差0.031，超额8小时成本1543元，短缺4小时335元；受控负荷贡献2314元大于日前852元。采用加法负荷误差的小时/六小时中位中心各半且仅取0.60倍，叠加0.75倍去小时中位数离差，保留25%原预测，价格暂沿输入', dict(body='''
e = ha[:,:,0]-hf[:,:,0]
em = np.median(e,axis=0)
eb = np.repeat(np.median(e.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.60*(.5*em+.5*eb)[None]+.75*(e-em[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])
''')),
    (38, '仅小幅池化对数负荷中心；当日价差方向24小时均正确，日前输入敏感性-669元不证明校准过度，保留价格与两段报价；负荷比1.000、标准差0.018且前策略负荷敏感性339元。原0.65倍纯小时对数中位中心改为0.65倍小时0.65/六小时0.35中位中心，离差0.75及20%原预测保持，限制修改范围', dict(edits=[
        ('    med = np.median(lr,axis=0)', '    med = np.median(lr,axis=0)\n    block = np.repeat(np.median(lr.reshape(len(hf),4,6),axis=(0,2)),6)'),
        ('np.exp(.65*med[None]+.75*(lr-med[None]))', 'np.exp(.65*(.65*med+.35*block)[None]+.75*(lr-med[None]))'),
    ])),
    (39, '在混合负荷情景中增加日前残差；当日日前预测低7.69、MAE27.40，六小时实际减预测5.56/18.23/16.25/-9.29，3小时价差方向错误；前策略日前敏感性2582元高于负荷1626元而前版未处理价格。保留混合负荷，在同日联合场景新增0.35倍小时/块中位中心及0.65倍去小时中位数日前残差，原预测25%权重不变', dict(edits=[
        ('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])', '    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.35*(.5*dm+.5*db)[None]+.65*(d-dm[None]),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])'),
    ])),
    (40, '日前尾部离差适度扩大；当日日前MAE28.13、标准差39.25，虽然仅1小时方向错误，但该小时预测价差49.57而实际-44.38；前策略日前敏感性3293元高于负荷530元。保留两段报价、0.45倍小时/块中位中心和25%原预测，仅将日前去小时中位数离差0.75提高到0.90，用较完整残差反映尾部而不按这一个小时固定偏置', dict(edits=[
        ('.45*(.5*dm+.5*db)[None]+.75*(e[:,:,1]-dm[None])', '.45*(.5*dm+.5*db)[None]+.90*(e[:,:,1]-dm[None])'),
    ])),
    (41, '由全日价格常数改为日前联合情景；当日日前MAE17.64且仅1小时方向错误，但该小时预测价差-3.28、实际70.70；前策略日前敏感性10768元远高于负荷1020元。前版所有情景仅加同一全日价格中位数，现保留负荷，改为0.40倍小时/六小时日前中位中心与0.80倍去小时中位数离差，不将该小时错误固定外推到未来同小时', dict(edits=[
        ('    x[:,:,2] = np.maximum(current[None,:,2]+.25*np.median(ha[:,:,2]-hf[:,:,2]),0.)', '    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.40*(.5*dm+.5*db)[None]+.80*(d-dm[None]),0.)'),
    ])),
    (42, '两段策略的日前中心与离差分离；当日日前实际减预测均值0.74而标准差33.72，四块-12.15/-8.32/5.72/17.71且2小时价差方向错误；前策略日前敏感性1386元，负荷204元。保留负荷及0/2000报价，0.50倍完整日前残差改为0.35倍小时0.40/块0.60中位中心加0.75倍去小时中位数离差', dict(edits=[
        ('    x[:,:,2] = np.maximum(current[None,:,2]+.5*(ha[:,:,2]-hf[:,:,2]),0.)', '    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.35*(.4*dm+.6*db)[None]+.75*(d-dm[None]),0.)'),
    ])),
    (43, '日前使用完整中心化尾部离差；当日日前MAE32.78、标准差49.16，3小时价差方向错误，其中一小时预测-103.10而实际60.03；前策略日前敏感性10566元，负荷900元。保留两段报价、0.55倍价格中位中心及20%原预测，仅把日前离差0.85提高到1.00，以保留历史联合残差的尾部幅度，不设单向整体平移', dict(edits=[
        ('.55*(.6*dm+.4*db)[None]+.85*(e-dm[None])', '.55*(.6*dm+.4*db)[None]+1.00*(e-dm[None])'),
    ])),
    (44, '日前双侧离差小幅增强；当日日前均值误差0.80但标准差25.98，1小时预测价差4.79而实际-42.83；前策略日前敏感性2490元高于负荷1358元。保留现有0.50倍小时/块价格中心、负荷及20%原预测，仅将日前去小时中位数离差0.65改0.80，避免用近零全日均值掩盖局部错误', dict(edits=[
        ('.5*(.6*dm+.4*db)[None]+.65*(e-dm[None])', '.5*(.6*dm+.4*db)[None]+.80*(e-dm[None])'),
    ])),
    (45, '日前中心保留块信息并增加小时部分；当日日前实际减预测四块4.33/-9.81/-8.68/-3.08，2小时价差方向错误，其中一小时接近零；前策略日前敏感性2439元高于负荷764元。保留0.40中心总强度，纯六小时中心改为小时0.40/块0.60中位数，0.65离差与负荷不变；中长期负贡献不证明需要反向校准', dict(edits=[
        ('.40*db[None]+.65*(d-dm[None])', '.40*(.4*dm+.6*db)[None]+.65*(d-dm[None])'),
    ])),
    (46, '负荷中心小幅增加小时分辨率；当日价差方向全对，价格负敏感性不作为缩减校准证据；负荷实际减预测四块-0.47/1.62/-1.00/5.54，MAE4.29，前策略负荷敏感性233元。保留两段价格和0.80负荷离差，将0.65倍纯块负荷中心改为0.65倍块0.70/小时0.30中位数，只对数量水平作有限修改', dict(edits=[
        ('+.65*center[None]+.80*(e[:,:,0]-np.median(e[:,:,0],axis=0)[None])', '+.65*(.70*center+.30*np.median(e[:,:,0],axis=0))[None]+.80*(e[:,:,0]-np.median(e[:,:,0],axis=0)[None])'),
    ])),
    (47, '负荷改为绝对与比例误差混合；当日负荷MAE27.36MW、比率标准差0.225，小时比率约0.703至1.683；全日比率均值0.998却各六小时实际减预测均为负，单一比率中心会丢失负荷量级差异。前策略负荷敏感性11976元，短缺/超额成本4143/9789元。保留价格，负荷用加法与乘法误差各半、小时0.60/块0.40中心取0.80倍、离差0.90倍，25%中心场景同步使用该中心', dict(edits=[
        ('    x[:,:,0] *= np.maximum(.8*r+.2,0.)', '    load_error = .5*(ha[:,:,0]-hf[:,:,0])+.5*current[None,:,0]*(r-1.)\n    load_med = np.median(load_error,axis=0)\n    load_block = np.repeat(np.median(load_error.reshape(len(hf),4,6),axis=(0,2)),6)\n    load_center = .60*load_med+.40*load_block\n    x[:,:,0] = np.maximum(current[None,:,0]+.80*load_center[None]+.90*(load_error-load_med[None]),0.)'),
        ('    center[:,0] *= np.maximum(.8*np.median(r,axis=0)+.2,0.)', '    center[:,0] = np.maximum(current[:,0]+.80*load_center,0.)'),
    ])),
    (48, '固定策略引入负荷与日前联合不确定性；当日负荷比1.004、标准差0.034，超额9小时成本3748元；受控负荷贡献3942元，日前6349元且6小时价差方向错误。负荷采用0.70倍小时0.60/块0.40中位中心及0.75离差，日前0.35倍小时/块中位中心及0.75离差，同日配对并保留20%原预测，沿用封顶报价', dict(body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.30+.70*(.6*rm+.4*rb)[None]+.75*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.35*(.5*dm+.5*db)[None]+.75*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.20,np.full(len(hf),.80/len(hf))])
''')),
    (49, '历史日前场景与压力场景分开保留；当日日前实际减预测均值1.83、标准差28.16，3小时价差方向错误，前策略日前敏感性7927元高于负荷2393元。保留对称压力场景、其权重及两段报价；仅将占70%权重的历史场景日前0.70倍完整误差，改为0.45倍小时/块中位中心加0.85倍中心化离差，减少中心与尾部强度被同一系数绑定', dict(edits=[
        ('    se = e[:,:,1]-e[:,:,2]', '    dm = np.median(e[:,:,2],axis=0)\n    db = np.repeat(np.median(e[:,:,2].reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.45*(.5*dm+.5*db)[None]+.85*(e[:,:,2]-dm[None]),0.)\n    se = e[:,:,1]-e[:,:,2]'),
    ])),
    (50, '负荷离差适度扩大；当日负荷比0.996但标准差0.035、MAE4.38，5小时超额成本2218元；前策略负荷敏感性2049元高于日前1015元。保留三小时负荷块中心及0.75中心强度、两段报价与全部价格情景，只把去小时中位数的负荷离差系数0.70改0.85，以覆盖数量阈值附近双侧偏差，不做固定减量', dict(edits=[
        ('.75*block[None]+.25+.7*(r-rm[None])', '.75*block[None]+.25+.85*(r-rm[None])'),
    ])),
]


def main():
    for sid, evidence, explicit_modification in PROPOSALS:
        record('with_attribution', 3, sid, evidence+BOUNDARY,
               source_kind='previous_strategy.py', **explicit_modification)
    print(f'Kov: submitted {len(PROPOSALS)} explicit proposals for with_attribution week 03.')


if __name__ == '__main__':
    main()
