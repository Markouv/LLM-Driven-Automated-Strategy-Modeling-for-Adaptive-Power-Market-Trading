"""Explicit, individually reasoned with-attribution proposals for week 51."""
from record_three_day_proposals import record

BRANCH = 'with_attribution'
WEEK = 51
LIMIT = '；证据仅目标历史1日，不推断跨日持续；当前策略归因为保留前7日校准的输入反事实，不代表可实现收益。'

record(BRANCH, WEEK, 1,
    '001：负荷实际减预测均值1.45MW、MAE12.16MW，比例标准差0.097，六小时块含正负；负荷受控归因11054元、当前敏感性6764元，价格贡献为零，现有8个缺量小时与2个超量小时并存；保留负荷中心和价格，仅将负荷中心化残差幅度0.80调至0.95，增加双侧误差表达，避免按小均值作统一偏移' + LIMIT,
    edits=[('+.80*np.clip(r-rm[None],-.25,.25)', '+.95*np.clip(r-rm[None],-.25,.25)')])

record(BRANCH, WEEK, 2,
    '002：负荷均值误差-7.62MW但四块为-12.10、-22.23、4.77、-0.92MW，比例标准差0.146；超量成本13727元、缺量3509元，受控及当前负荷贡献18114元，价格贡献零；由固定策略改为负荷比例联合情景，中心按小时与六小时中位数25:75混合并收缩55%，保留85%中心化残差和45%原预测权重，不对全部时段统一减量' + LIMIT,
    body='''r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.65,1.40)
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.55*(.25*rm[None]+.75*rb[None]-1.)+.85*np.clip(r-rm[None],-.30,.30),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])''')

record(BRANCH, WEEK, 3,
    '003：日前价实际减预测-35.63元，四块均为负（-41.05、-23.87、-35.20、-42.41），价差方向错5小时；日前价受控贡献23861元、当前敏感性8606元，高于当前负荷1898元；保留负荷及情景权重，将日前价中心系数0.95调至1.00、小时/分块混合25:75调至15:85，较充分但平滑地表达已观测价格偏差' + LIMIT,
    edits=[('+.95*(.25*dm[None]+.75*db[None])', '+1.00*(.15*dm[None]+.85*db[None])')])

record(BRANCH, WEEK, 4,
    '004：日前价MAE116.36元、日均误差-18.06元，四块从-139.73转至39.31和37.25元，价差方向错6小时；当前负荷/日前价敏感性13871/13447元；已有分块中心不作单向强化，仅把日前价中心化残差幅度0.85调至1.00、截幅220调至260元，保持与负荷逐日配对，容纳双向价格扰动' + LIMIT,
    edits=[('+.85*np.clip(d-dm[None],-220.,220.)', '+1.00*np.clip(d-dm[None],-260.,260.)')])

record(BRANCH, WEEK, 5,
    '005：日前价MAE115.07元而日均误差仅-4.11元，前三块负、末块62.02元，价差方向错5小时；日前价当前敏感性15414元高于负荷4105元；保留联合残差及其400元截幅，单独将日前价中心校准0.65降至0.50，避免混合符号的一日证据支持过强中心移动，长期价负贡献不作为过校准结论' + LIMIT,
    edits=[('+.65*(.15*dm[None]+.85*db[None])', '+.50*(.15*dm[None]+.85*db[None])')])

record(BRANCH, WEEK, 6,
    '006：负荷误差均值与负MAE均为-10.81MW，比例0.9442且标准差0.033，四块均负；9个超量小时、无缺量，超量成本9691元；日前价MAE120.22元、块误差交替正负、错向7小时，受控贡献负荷14484元/日前价31352元；由固定策略改为负荷中心收缩80%、残差55%及价格分块中心30%、联合残差85%的情景，保留35%原预测，不将波动价格压成统一修正' + LIMIT,
    body='''r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.80*(.20*rm[None]+.80*rb[None]-1.)+.55*np.clip(r-rm[None],-.12,.12),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.30*db[None]+.85*np.clip(d-dm[None],-280.,280.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(BRANCH, WEEK, 7,
    '007：负荷比例均值1.0395但标准差0.140，第一块-18.37MW、末块22.08MW；缺量11小时、成本9210元，当前负荷敏感性8493元，价格贡献零；保留分块校准中心及50%原预测，将负荷残差幅度0.75调至0.95，使既有模型更重视双向偏离，不能将日均偏高直接应用全天' + LIMIT,
    edits=[('+.75*np.clip(r-rm[None],-.22,.22)', '+.95*np.clip(r-rm[None],-.22,.22)')])

record(BRANCH, WEEK, 8,
    '008：负荷比例0.9260、标准差0.0065且四块均负，现有负荷强校准保持；日前价四块误差16.11、39.74、9.26、21.68元，当前敏感性2262元；仅将日前价中心小时/分块权重20:80改10:90，平滑小时估计而保留正向分块调整；负荷当前贡献-1669元本身不能证明过校准，故不据此撤销负荷修正' + LIMIT,
    edits=[('+1.00*(.20*dm[None]+.80*db[None])', '+1.00*(.10*dm[None]+.90*db[None])')])

record(BRANCH, WEEK, 9,
    '009：负荷MAE1.17MW，日前价MAE21.41元、四块误差9.83、16.79、4.12、-5.14元；当前日前价敏感性2471元高于负荷380元，价差方向错1小时；保留负荷及长期价设置，日前价中心强度0.65降0.50、中心化残差0.75增0.85，增加局部反向价格情景而不强化单一日均方向' + LIMIT,
    edits=[('+.65*(.25*dm[None]+.75*db[None])+.75*np.clip(d-dm[None],-100.,100.)', '+.50*(.25*dm[None]+.75*db[None])+.85*np.clip(d-dm[None],-100.,100.)')])

record(BRANCH, WEEK, 10,
    '010：负荷比例1.0087、MAE5.17MW，末块实际高6.95MW；缺量12小时、成本2780元，当前负荷敏感性3037元大于日前价1481元；日前价四块均负且已有完整中心校准，保持其设置，仅将负荷分块混合中心系数0.75调至0.85，保留历史残差和40%原预测，作为对局部低估的有限响应' + LIMIT,
    edits=[('+.75*(.25*rm[None]+.75*rb[None]-1.)', '+.85*(.25*rm[None]+.75*rb[None]-1.)')])

record(BRANCH, WEEK, 11,
    '011：负荷MAE仅0.84MW、日均误差-0.17MW，六小时块误差在-0.85至0.33MW；虽有12个缺量小时但成本仅352元，当前负荷敏感性116元，价格贡献零；将原有负荷分块加性校准0.90降至0.80、截幅3MW收至2MW，保留其80%情景权重，避免用小时数量放大小误差修正' + LIMIT,
    edits=[('np.clip(.90*eb,-3.,3.)', 'np.clip(.80*eb,-2.,2.)')])

record(BRANCH, WEEK, 12,
    '012：日前价均值误差-48.68元、前两块-118.53/-102.14元，后两块-4.87/30.82元，价差错向10小时；日前价受控贡献47909元、当前29038元，超过负荷7503元；保留联合残差和分时结构，将日前价中心系数0.60增至0.75，以有限增强分块校准回应早段明显高估，同时允许末段反向' + LIMIT,
    edits=[('+.60*(.25*dm[None]+.75*db[None])', '+.75*(.25*dm[None]+.75*db[None])')])

record(BRANCH, WEEK, 13,
    '013：日前价四块实际减预测-37.50、-48.23、-18.77、-33.36元，错向7小时；当前日前价敏感性10496元、负荷3832元；原锚情景占50%但仅用40%分块价差校准，将锚情景日前价中心系数0.40增至0.60，保持随机情景及负荷不变；长期价负贡献不据以判定过校准' + LIMIT,
    edits=[('anchor[:,2] = np.maximum(current[:,2]+.40*db,0.)', 'anchor[:,2] = np.maximum(current[:,2]+.60*db,0.)')])

record(BRANCH, WEEK, 14,
    '014：负荷四块均低估1.47至4.16MW，比例1.0167、标准差0.0098，缺量15小时成本2245元；当前负荷敏感性978元而日前价14元，已有日前价校准保留；在现有情景中新增负荷比例六小时中位数65%收缩校准，比例限0.94至1.08，避免放大低离散负荷的随机噪声' + LIMIT,
    edits=[('x = np.repeat(current[None],len(hf),axis=0)\n', 'x = np.repeat(current[None],len(hf),axis=0)\n    r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.94,1.08)\n    rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,0] *= np.maximum(1.+.65*(rb[None]-1.),0.)\n')])

record(BRANCH, WEEK, 15,
    '015：负荷比例0.9226且标准差0.0043，已有平滑校准保持；日前价MAE114.47元、块误差39.37、-10.44、-97.52、-66.38元，错向9小时；当前日前价敏感性49801元远大于负荷1823元，已有10个小时价格低于上限；保留两段报价与中心，仅把联合日前价中心化残差幅度0.85提至1.00，保留450元截幅以表达混合方向的不确定性' + LIMIT,
    edits=[('+.85*np.clip(d-dm[None],-450.,450.)', '+1.00*np.clip(d-dm[None],-450.,450.)')])

record(BRANCH, WEEK, 16,
    '016：负荷MAE12.45MW、比例标准差0.0906，分块误差-1.00、7.27、11.89、-5.15MW；缺量10小时、成本2956元，当前负荷敏感性5464元，价格贡献零；保留已有平滑中心和双向残差，将负荷情景总权重45%增至55%、原预测55%降45%，提高该分时误差分布在数量决策中的作用' + LIMIT,
    edits=[('np.r_[.55,np.full(len(hf),.45/len(hf))]', 'np.r_[.45,np.full(len(hf),.55/len(hf))]')])

record(BRANCH, WEEK, 17,
    '017：负荷实际减预测2.52MW且四块均正，比例标准差0.0262，缺量11小时成本1957元；当前负荷敏感性1072元，日前价3913元且已建宽价格情景；保持价格设置，在历史情景加入负荷六小时比例中位数50%校准，比例限0.90至1.10，补充此前完全未建模的小幅负荷低估' + LIMIT,
    edits=[('x = np.repeat(current[None],len(hf),axis=0)\n', 'x = np.repeat(current[None],len(hf),axis=0)\n    r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.90,1.10)\n    rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,0] *= np.maximum(1.+.50*(rb[None]-1.),0.)\n')])

record(BRANCH, WEEK, 18,
    '018：负荷四块低估6.41至24.96MW，比例1.1285但标准差0.1953，缺量成本11529元并有负向曲线成本210元；日前价MAE108.44元而均值-3.52元，分块正负交替，受控贡献负荷7762/日前价27741元；由固定策略改为65%收缩的分时负荷中心加90%比例残差，价格用30%分块中心及完整中心化残差，联合情景65%、原预测35%，避免将价格噪声解释为确定方向' + LIMIT,
    body='''r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.60,1.60)
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.65*(.30*rm[None]+.70*rb[None]-1.)+.90*np.clip(r-rm[None],-.40,.40),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.30*db[None]+1.00*np.clip(d-dm[None],-350.,350.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(BRANCH, WEEK, 19,
    '019：日前价均值误差-122.53元，四块全部负、末块-297.86元，方向错14小时；当前日前价敏感性99574元显著大于负荷1226元，实际价差成本79083元；保留负荷与宽联合残差，将日前价中心系数0.60增至0.75，按既有小时/分块35:65结构增强校准，不由单日绝对误差额直接决定申报量' + LIMIT,
    edits=[('+.60*(.35*dm[None]+.65*db[None])', '+.75*(.35*dm[None]+.65*db[None])')])

record(BRANCH, WEEK, 20,
    '020：负荷比例1.1083但标准差0.206，四块误差2.95、29.14、-4.20、22.78MW，缺量成本13140元；当前负荷敏感性7852元高于日前价2048元；保持校准中心和价格，只将负荷中心化比例残差截幅0.35放宽至0.45，保留较宽双侧分布应对高离散，避免按日均进行全时段加量；长期价负贡献不解释为过校准' + LIMIT,
    edits=[('np.clip(r-rm[None],-.35,.35)', 'np.clip(r-rm[None],-.45,.45)')])

record(BRANCH, WEEK, 21,
    '021：日前价MAE94.15元而均值12.02元，块误差-21.76、20.41、59.15、-9.73元，错向7小时；当前日前价敏感性19614元高于负荷6490元；保留35%分块价格中心和负荷校准，将日前价中心化残差幅度0.75调至0.90，延续负荷价格配对，使混合符号误差更多体现在情景离散中' + LIMIT,
    edits=[('+.75*np.clip(d-dm[None],-350.,350.)', '+.90*np.clip(d-dm[None],-350.,350.)')])

record(BRANCH, WEEK, 22,
    '022：负荷MAE17.82MW、比例标准差0.176，缺量/超量成本5814/5695元并存，四块中午为负而其余正；当前负荷贡献10202元、日前价5560元，日前价四块均正且中间两块约21元；由固定策略改为负荷45%分时中心加90%残差、日前价60%分时中心加50%残差的联合情景，保留40%原预测，分别表达负荷双侧波动和温和价格低估' + LIMIT,
    body='''r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.60,1.50)
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.45*(.25*rm[None]+.75*rb[None]-1.)+.90*np.clip(r-rm[None],-.35,.35),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.60*(.20*dm[None]+.80*db[None])+.50*np.clip(d-dm[None],-100.,100.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])''')

record(BRANCH, WEEK, 23,
    '023：日前价MAE172.57元、均值误差-74.45元，前三块-129.48、-68.89、-118.83元而末块19.38元，价差错向8小时；当前日前价敏感性25775元超过负荷9505元，价差成本9688元；将日前价分块中心0.50增至0.65，保留宽450元残差、负荷加性结构和末段反向可能，不用日均覆盖分时差异' + LIMIT,
    edits=[('current[None,:,2]+.50*db[None]', 'current[None,:,2]+.65*db[None]')])

record(BRANCH, WEEK, 24,
    '024：日前价MAE132.76元、四块误差-81.04、45.47、-92.83、19.14元交替，方向错9小时；当前日前价敏感性36590元远大于负荷1129元；保留95%中心化价格残差及联合负荷，将日前价中心强度0.65收至0.50，降低混合符号证据下对历史中心的依赖，长期价小负贡献不用于推断过校准' + LIMIT,
    edits=[('+.65*(.20*dm[None]+.80*db[None])', '+.50*(.20*dm[None]+.80*db[None])')])

record(BRANCH, WEEK, 25,
    '025：负荷四块实际减预测均负（-1.26、-0.88、-0.37、-0.52MW），比例标准差仅0.0082；当前负荷敏感性660元，价格贡献零，超量成本519元；将负荷加性混合中心系数0.90增至1.00，保留小残差及45%原预测，有限强化低离散负荷的分块偏差修正，不扩大价格模型' + LIMIT,
    edits=[('+.90*(.30*lm[None]+.70*lb[None])', '+1.00*(.30*lm[None]+.70*lb[None])')])

record(BRANCH, WEEK, 26,
    '026：日前价日均误差-0.18元但MAE125.25元，四块-83.38、-19.49、94.72、7.45元，错向9小时；当前日前价敏感性59026元，实际价差成本16389元；现有两段模型使用价差误差，保持其中心和负荷，只将中心化价差残差截幅300放宽至400元，保留正反价格冲击而不增加统一偏移' + LIMIT,
    edits=[('np.clip(d-dm[None],-300.,300.)', 'np.clip(d-dm[None],-400.,400.)')])

record(BRANCH, WEEK, 27,
    '027：日前价四块误差18.87、-38.58、-14.58、-39.72元，均值-18.50元、错向9小时；当前日前价敏感性23366元大于负荷2876元，受控价格贡献45979元；将日前价中心系数0.65增至0.75，保留完整联合残差和分块正负方向，作有限的分时价格修正，负荷和长期价保持' + LIMIT,
    edits=[('+.65*(.20*dm[None]+.80*db[None])', '+.75*(.20*dm[None]+.80*db[None])')])

record(BRANCH, WEEK, 28,
    '028：负荷比例0.9238且标准差0.0063，既有95%平滑负荷校准保留；日前价前三块误差-75.71、-89.41、-57.91元，末块17.44元，错向8小时；当前日前价敏感性36420元显著超过负荷1731元；在原两段模型中将价差中心校准0.45增至0.65，保留完整残差与末块反向结构' + LIMIT,
    edits=[('+.45*(.20*dm[None]+.80*db[None])', '+.65*(.20*dm[None]+.80*db[None])')])

record(BRANCH, WEEK, 29,
    '029：负荷MAE26.28MW、比例标准差0.218，四块误差-4.60、-12.75、15.88、5.57MW；当前负荷敏感性6282元，负向曲线成本12688元，价格受控贡献零且当前日前价为-573元；不凭负贡献判定过校准，保持报价和价格，只将分块负荷加性中心0.60增至0.75，按前后段相反方向有限调整，保留双侧残差' + LIMIT,
    edits=[('current[None,:,0]+.60*lb[None]', 'current[None,:,0]+.75*lb[None]')])

record(BRANCH, WEEK, 30,
    '030：负荷四块均高估2.79至4.43MW，比例0.9810、标准差0.0084；超量与缺量各6小时但成本1443元对52元，当前负荷敏感性860元、价格零；保留完整负荷分块中心和小残差，将校准情景质量65%增至75%、原预测35%降25%，让低离散的一致方向证据适度影响数量' + LIMIT,
    edits=[('np.r_[.35,np.full(len(hf),.65/len(hf))]', 'np.r_[.25,np.full(len(hf),.75/len(hf))]')])

record(BRANCH, WEEK, 31,
    '031：日前价MAE118.68元而均值误差-1.30元，四块27.77、-90.88、25.85、32.04元，价差错向9小时；当前日前价敏感性32845元大于负荷5562元，实际价差成本15097元；原分块价格中心系数0.85收至0.65，保持95%宽残差及负荷情景，以分布表达相反方向冲击而降低中心外推强度' + LIMIT,
    edits=[('current[None,:,2]+.85*db[None]', 'current[None,:,2]+.65*db[None]')])

record(BRANCH, WEEK, 32,
    '032：日前价四块实际减预测-17.26、-7.10、-5.24、-32.92元，均值-15.63元，当前日前价敏感性2284元高于负荷853元；负荷各块低估且现有加性校准保留；仅将价差分块中心0.60增至0.75，保留70%残差和40%原预测，使价格校准适度响应同向四块证据' + LIMIT,
    edits=[('current[None,:,2]+.60*db[None]', 'current[None,:,2]+.75*db[None]')])

record(BRANCH, WEEK, 33,
    '033：日前价四块均低估（67.58、131.32、72.98、20.99元），日均73.22元、MAE128.55元，错向6小时；当前日前价敏感性26044元、负荷4712元，价差成本29882元；将日前价分块中心0.35增至0.60，仍保留完整400元截幅残差及40%原预测，兼顾正向中心与较大不确定性' + LIMIT,
    edits=[('current[None,:,2]+.35*db[None]', 'current[None,:,2]+.60*db[None]')])

record(BRANCH, WEEK, 34,
    '034：负荷日均误差-0.93MW、MAE1.17MW、比例标准差0.0064，后三块均负而第一块近零；当前负荷敏感性933元，超量成本870元高于缺量201元；日前价各块约-36至-43元已有95%中心校准，负贡献-1629元不证明过校准；保持价格，将负荷混合中心0.90增至1.00，作有限小误差修正' + LIMIT,
    edits=[('+.90*(.15*lm[None]+.85*lb[None])', '+1.00*(.15*lm[None]+.85*lb[None])')])

record(BRANCH, WEEK, 35,
    '035：负荷四块均低估0.93至5.51MW，日均2.72MW、MAE5.32MW；缺量13小时成本3016元、超量1136元，负荷受控及当前贡献3459元，价格贡献零且价差无错向；由固定策略改为负荷加性联合情景，小时/分块中心25:75混合后取70%，保留60%中心化残差（截幅18MW），原预测40%，针对数量误差而不加价格校准' + LIMIT,
    body='''e = ha[:,:,0]-hf[:,:,0]
em = np.median(e,axis=0)
eb = np.repeat(np.median(e.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.70*(.25*em[None]+.75*eb[None])+.60*np.clip(e-em[None],-18.,18.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])''')

record(BRANCH, WEEK, 36,
    '036：负荷四块均低估约15至17MW、比例标准差0.0237，保持既有负荷校准；日前价四块均负（-17.56、-0.50、-18.32、-12.83元），当前日前价敏感性4170元；仅把日前价分块中心0.50增至0.65、保留残差；当前负荷贡献-6416元是固定历史校准反事实，不能单据此撤销负荷修正' + LIMIT,
    edits=[('current[None,:,2]+.50*db[None]', 'current[None,:,2]+.65*db[None]')])

record(BRANCH, WEEK, 37,
    '037：负荷四块低估2.81至3.70MW，比例1.0186且标准差仅0.0061，超量成本为零；已有90%分块校准，保持中心和权重，将负荷中心化残差幅度0.20收至0.10以匹配较小离散；当前负荷贡献-760元不作为过校准证据，价格受控贡献零，现有价格设置保留' + LIMIT,
    edits=[('+.20*np.clip(r-rm[None],-.04,.04)', '+.10*np.clip(r-rm[None],-.04,.04)')])

record(BRANCH, WEEK, 38,
    '038：日前价MAE122.41元、日均5.01元，四块10.71、32.40、28.34、-51.39元，价差错向9小时；当前日前价贡献44899元、负荷1835元，负荷MAE仅1.63MW且四块非正；由固定策略改为35%价格分块中心加95%中心化联合残差（截幅400元），配60%负荷分块加性校准（限4MW），保留35%原预测，主要表达价格双向不确定性' + LIMIT,
    body='''e = ha[:,:,0]-hf[:,:,0]
eb = np.repeat(np.median(e.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+np.clip(.60*eb[None],-4.,4.),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.35*db[None]+.95*np.clip(d-dm[None],-400.,400.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(BRANCH, WEEK, 39,
    '039：负荷MAE3.30MW、均值-0.85MW、比例标准差0.0253，块误差-1.55、0.49、-1.14、-1.18MW；当前负荷敏感性1094元高于日前价681元；保留分时中心与锚情景，仅把负荷中心化残差系数0.65降0.55、截幅24MW收至16MW，减少小量级误差证据下的尾部放大，价格模型保持' + LIMIT,
    edits=[('+.65*np.clip(le-lm[None],-24.,24.)', '+.55*np.clip(le-lm[None],-16.,16.)')])

record(BRANCH, WEEK, 40,
    '040：负荷MAE16.40MW、比例标准差0.119，末块高估10.99MW，超量成本5153元高于缺量1143元；日前价四块均高估5.03至32.40元；受控及当前贡献负荷10751/日前价11109元；由固定策略改为50%分时负荷中心加80%残差、65%分时日前价中心加70%残差的联合情景，保留40%原预测，兼顾负荷两侧误差及负向价格偏差' + LIMIT,
    body='''r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.65,1.40)
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.50*(.25*rm[None]+.75*rb[None]-1.)+.80*np.clip(r-rm[None],-.25,.25),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.65*(.25*dm[None]+.75*db[None])+.70*np.clip(d-dm[None],-120.,120.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])''')

record(BRANCH, WEEK, 41,
    '041：负荷MAE1.38MW、比例标准差0.0065，四块均高估0.56至1.67MW；当前负荷敏感性803元高于日前价354元，超量成本394元；保持负荷中心和已充分表达的日前价正偏差，将负荷中心化残差系数0.45收至0.20、截幅0.08收至0.04，以较小离散的证据约束内部数量扰动' + LIMIT,
    edits=[('+.45*np.clip(r-rm[None],-.08,.08)', '+.20*np.clip(r-rm[None],-.04,.04)')])

record(BRANCH, WEEK, 42,
    '042：负荷四块实际减预测-4.59、-5.89、-1.05、-3.85MW，比例0.9802、MAE6.14MW；当前负荷敏感性930元，价格受控贡献零；保留两段报价与残差，将负荷混合中心系数0.65增至0.80，适度强化同向分块修正；当前日前价微负贡献不用于判定价格过校准' + LIMIT,
    edits=[('+.65*(.20*rm[None]+.80*rb[None]-1.)', '+.80*(.20*rm[None]+.80*rb[None]-1.)')])

record(BRANCH, WEEK, 43,
    '043：负荷四块低估2.50至3.80MW，日均及MAE均3.00MW、比例标准差0.0082；缺量16小时成本2020元、无超量，负荷受控及当前贡献898元、价格零；由固定策略增加80%六小时加性中心校准（限6MW）的单个平滑情景，校准情景75%、原预测25%，不凭小波动增加宽残差' + LIMIT,
    body='''e = ha[:,:,0]-hf[:,:,0]
eb = np.repeat(np.median(e.reshape(len(hf),4,6),axis=(0,2)),6)
x = current.copy()
x[:,0] = np.maximum(current[:,0]+np.clip(.80*eb,-6.,6.),0.)
return expected_cap(current,upper,np.stack([current,x]),np.array([.25,.75]))''')

record(BRANCH, WEEK, 44,
    '044：日前价MAE133.08元而日均3.59元，分块101.03、-1.49、-50.84、-34.35元，错向6小时；当前日前价敏感性29947元大于负荷1321元；保留两段报价和完整价差残差，将价差混合中心强度0.75收至0.55，以较弱中心配宽分布表示相反方向的大幅误差，不将接近日均零视为没有价格风险' + LIMIT,
    edits=[('+.75*(.25*dm[None]+.75*db[None])', '+.55*(.25*dm[None]+.75*db[None])')])

record(BRANCH, WEEK, 45,
    '045：日前价四块均高估13.16至149.25元，均值误差-89.38元、MAE144.28元，错向10小时；当前日前价敏感性87759元远高于负荷989元，实际价差成本43922元；将日前价混合中心0.45增至0.65，保留85%分块权重、宽残差及两段报价，不再扩大尾部，只增强已有分时方向校准' + LIMIT,
    edits=[('+.45*(.15*dm[None]+.85*db[None])', '+.65*(.15*dm[None]+.85*db[None])')])

record(BRANCH, WEEK, 46,
    '046：负荷四块高估14.98至21.41MW，比例0.9092、标准差0.0245，当前已有完整分时中心校准；超量成本1965元高于缺量209元，价格贡献零；保留中心强度，将负荷残差系数0.45降0.30、截幅0.08收至0.06，侧重较低离散而不扩大随机量；当前负荷贡献-275元不直接证明过校准' + LIMIT,
    edits=[('+.45*np.clip(r-rm[None],-.08,.08)', '+.30*np.clip(r-rm[None],-.06,.06)')])

record(BRANCH, WEEK, 47,
    '047：日前价MAE20.69元、四块误差23.25、17.35、-1.66、-4.77元，价差错向1小时；当前日前价敏感性5708元高于负荷4607元，而现有策略仅含负荷情景；保持负荷校准，在相同历史样本新增50%小时/分块25:75价格中心与60%中心化残差（截幅90元），保留前后段不同方向及原情景权重' + LIMIT,
    edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])', '    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.50*(.25*dm[None]+.75*db[None])+.60*np.clip(d-dm[None],-90.,90.),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])')])

record(BRANCH, WEEK, 48,
    '048：负荷MAE0.84MW、均值误差0.06MW、比例标准差0.0069，四块混合正负；当前负荷敏感性787元、日前价仅0.83元；保留小幅分块中心及价格，将负荷残差幅度0.70收至0.45、加性截幅5MW收至3MW，降低小误差情况下的情景尾部扩张，避免追随近零日均' + LIMIT,
    edits=[('+.70*np.clip(le-lm[None],-5.,5.)', '+.45*np.clip(le-lm[None],-3.,3.)')])

record(BRANCH, WEEK, 49,
    '049：负荷四块误差20.57、-5.77、-10.03、20.58MW，MAE21.63MW且比例标准差0.324；缺量11小时成本9971元，当前负荷敏感性6790元、价格贡献零；保持加性残差及价格，将六小时负荷中心0.35增至0.55，分别响应首末段低估与中间高估，避免以全日正均值统一加量' + LIMIT,
    edits=[('current[None,:,0]+.35*eb[None]', 'current[None,:,0]+.55*eb[None]')])

record(BRANCH, WEEK, 50,
    '050：负荷四块低估12.20至13.99MW、比例标准差0.0070，保留既有平滑负荷校准；日前价四块均高估4.39至51.81元，MAE85.20元、错向6小时，当前日前价敏感性19225元；仅将日前价分块中心0.40增至0.55、保留90%残差与权重；负荷当前贡献-2923元不被直接解释为过校准' + LIMIT,
    edits=[('current[None,:,2]+.40*db[None]', 'current[None,:,2]+.55*db[None]')])
