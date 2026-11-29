"""Explicit, individually authored week-18 WITH proposals; no strategy search."""
from record_three_day_proposals import record

BRANCH = 'with_attribution'
WEEK = 18

record(BRANCH, WEEK, 1,
    '001：固定策略当日DA方向错2小时，受控DA贡献12593元、负荷6367元；实际减预测DA四块为57、41、-42、-107，负荷均低估但日比仅1.026；仅1天不能认定持续。新增七天六小时块中位DA弱校准及同日联合残差，负荷用弱块校准和较窄残差，原预测保留65%权重，维持封顶报价。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.20*(rb[None]-1.)+.40*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.20*db[None]+.85*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.65,np.full(len(hf),.35/len(hf))])
''')

record(BRANCH, WEEK, 2,
    '002：当日负荷MAE4.44、日比1.010而比值标准差0.030，超额成本6072元；价格方向全对且两价格归因为0，现策略负荷输入贡献7348元。仅1天不足确定偏差方向的延续，将负荷中心校准0.30降至0.25、中心化残差0.65增至0.80，仍保留65%原预测；保持价格和报价。',
    edits=[('1.+.30*(.35*rm[None]+.65*rb[None]-1.)+.65*(r-rm[None])',
            '1.+.25*(.35*rm[None]+.65*rb[None]-1.)+.80*(r-rm[None])')])

record(BRANCH, WEEK, 3,
    '003：当日DA实际减预测前两块-32、-53，后两块77、70，方向错3小时；现策略DA输入贡献19577元、负荷2002元。负荷已有联合校准，仅1天不扩张其中心。将DA纯块中心0.20改为0.15小时中位与0.35块中位，保留残差幅度及30%原预测，回应时段差异；归因仅为固定校准背景下输入反事实。',
    edits=[('current[None,:,2]+.20*db[None]+1.00*(d-dm[None])',
            'current[None,:,2]+.15*dm[None]+.35*db[None]+1.00*(d-dm[None])')])

record(BRANCH, WEEK, 4,
    '004：当日负荷MAE1.23、日比1.0034，受控负荷贡献2781元；DA虽MAE136.59但方向无错且价格归因为0，不据大MAE扩大价格模型。仅1天采用轻量负荷校准：七天小时/块中位各半的25%偏差和30%残差，80%原预测权重，维持封顶报价。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.25*(.50*rm[None]+.50*rb[None]-1.)+.30*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.80,np.full(len(hf),.20/len(hf))])
''')

record(BRANCH, WEEK, 5,
    '005：当日负荷日比0.9995、MAE0.95，超额13小时，DA方向错1小时；受控DA贡献5456元、负荷3668元。DA实际减预测前两块-15、-23而下午+5，仅1天以弱分块中心处理。新增负荷30%中位偏差和30%残差，DA35%块中位与65%中心残差；联合情景25%、原预测75%，保持封顶报价。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.30*(.40*rm[None]+.60*rb[None]-1.)+.30*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.35*db[None]+.65*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.75,np.full(len(hf),.25/len(hf))])
''')

record(BRANCH, WEEK, 6,
    '006：当日负荷MAE18.17、比值标准差0.162，实际减预测四块9、-7、-4、0，平均误差掩盖波动；超额成本27298元，现策略负荷贡献24934元高于DA1764元。仅1天不增加统一中心，将负荷中心化残差0.80改为1.00，保留25%弱中心、55%原预测及原DA校准。',
    edits=[('+.80*(r-rm[None])','+1.00*(r-rm[None])')])

record(BRANCH, WEEK, 7,
    '007：当日负荷四块均高估约11至18、DA方向错4小时，现策略负荷贡献-174元而DA26620元；负贡献不证明过度校准，保留负荷。DA实际减预测后三块约-80、-56、-59，改DA中心为0.05小时中位加0.35块中位，原残差1.15与原预测20%不变。只有1天证据，不作跨日判断。',
    edits=[('+.10*dm[None]+.25*db[None]','+.05*dm[None]+.35*db[None]')])

record(BRANCH, WEEK, 8,
    '008：当日负荷四块均高估约3至4，现策略负荷贡献2378元；DA四块实际减预测-90、-22、62、-23、方向错2小时，现策略DA贡献8683元。仅1天提示时段异质而非统一移位，DA中心从0.15小时加0.55块改为0.20小时加0.45块，保留1.20残差、负荷及25%原预测。',
    edits=[('+.15*dm[None]+.55*db[None]','+.20*dm[None]+.45*db[None]')])

record(BRANCH, WEEK, 9,
    '009：当日负荷日比1.008、MAE4.11，主要低估集中第三块5.50，超额成本9587元；价格方向无错且归因0，现策略负荷贡献10264元。仅1天不扩大整体偏移，将负荷中心化残差0.80增至0.95，保留25%中心和50%原预测以及未校准价格。',
    edits=[('+.80*(r-rm[None])','+.95*(r-rm[None])')])

record(BRANCH, WEEK, 10,
    '010：当日负荷MAE25.73、比值标准差0.249，块残差-4、28、12、-2，超额成本38785元；现策略负荷贡献45736元，DA贡献-395元并不证明价格过校准。仅1天将负荷中心的小时份额0.30改为0.45、块份额0.70改为0.55，同时残差1.05改1.20，弱中心0.25与原预测50%不变，保留价格。',
    edits=[('.25*(.30*rm[None]+.70*rb[None]-1.)+1.05*(r-rm[None])',
            '.25*(.45*rm[None]+.55*rb[None]-1.)+1.20*(r-rm[None])')])

record(BRANCH, WEEK, 11,
    '011：当日负荷MAE19.61、日比0.982，第四块实际减预测-27.94而其余块接近0，超额成本113558元；受控负荷贡献108218元远大于DA4574元。仅1天不固定向下偏移，新增七天加性负荷情景，45%小时/块中位中心和90%中心化残差、原预测45%；价格不动，维持封顶报价。',
    body='''
le = ha[:,:,0]-hf[:,:,0]
lm = np.median(le,axis=0)
lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.45*(.30*lm[None]+.70*lb[None])+.90*(le-lm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])
''')

record(BRANCH, WEEK, 12,
    '012：当日负荷各块低估约13至16、日比1.080而比值标准差仅0.0055，现策略负荷输入贡献10243元，价格贡献0且无方向错；短缺和超额成本均0。仅1天采取小幅负荷池化修改：中心小时/全局份额0.20/0.80改为0.10/0.90，残差0.55降为0.40；保留中心强度、两价及DA模型，不据归因承诺可实现收益。',
    edits=[('rm = .20*np.median(r,axis=0)+.80*np.median(r)',
            'rm = .10*np.median(r,axis=0)+.90*np.median(r)'),
           ('rm[None]+.55*(r-np.median(r,axis=0)[None])',
            'rm[None]+.40*(r-np.median(r,axis=0)[None])')])

record(BRANCH, WEEK, 13,
    '013：当日负荷MAE1.10、日比1.001，超额成本3700元且超额10小时，受控负荷贡献3824元；价格方向全对且贡献0。仅1天不作强中心校准，新增20%小时/块中位偏差及50%中心化负荷残差，保留70%原预测，价格与封顶报价保持。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.20*(.50*rm[None]+.50*rb[None]-1.)+.50*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.70,np.full(len(hf),.30/len(hf))])
''')

record(BRANCH, WEEK, 14,
    '014：当日第5小时预测LT/DA为280.554/280.303、实际280.000/592.542；仅1个方向错，受控LT与DA各贡献8422元，体现临界价差交互而非LT误差大。负荷各块低估且贡献3276元。新增同日联合情景：负荷弱中心与残差、LT半幅小时校准和残差、DA四分之一块中心与0.85残差；原预测65%，封顶报价不变。仅1天不足确认下一日阈值。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
e = ha-hf
em = np.median(e,axis=0)
db = np.repeat(np.median(e[:,:,2].reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.30*(rb[None]-1.)+.50*(r-rm[None]),0.)
x[:,:,1] = np.maximum(current[None,:,1]+.50*em[None,:,1]+.50*(e[:,:,1]-em[None,:,1]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None]+.85*(e[:,:,2]-em[None,:,2]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.65,np.full(len(hf),.35/len(hf))])
''')

record(BRANCH, WEEK, 15,
    '015：当日负荷日比0.997、四块实际减预测2.68、-1.23、-0.96、-3.81，现策略负荷贡献仅733元，价格方向无错且贡献0。只有1天且已有两价联合情景，保持总体中心强度40%和残差0.90，仅将负荷中心由30%块加10%小时改成25%块加15%小时，允许同块内细节，价格及权重不动。',
    edits=[('.30*center[None]+.10*hour_med[None]+.60',
            '.25*center[None]+.15*hour_med[None]+.60')])

record(BRANCH, WEEK, 16,
    '016：当日负荷四块均低估15至19、日比1.097、比值标准差0.0084，现策略负荷输入贡献11353元，DA5039元；超额成本0。仅1天优先小幅增加已有负荷中心校准0.75至0.85，保留0.30残差、全局池化结构及25%原预测，不同时扩张价格模型。',
    edits=[('1.+.75*(center[None]-1.)','1.+.85*(center[None]-1.)')])

record(BRANCH, WEEK, 17,
    '017：当日负荷四块实际减预测12.74、-0.35、15.36、12.06，MAE20.32，现策略负荷贡献14115元高于DA1279元；超额仅1小时。仅1天保留加性残差以免比值在小预测时放大，将既有负荷块/小时中心强度0.35改为0.45，残差1.15、价格模型与30%原预测保持。',
    edits=[('current[None,:,0]+.35*(.25*lm[None]+.75*lb[None])',
            'current[None,:,0]+.45*(.25*lm[None]+.75*lb[None])')])

record(BRANCH, WEEK, 18,
    '018：当日负荷MAE20.37，块实际减预测9.09、-7.24、15.60、7.10，现策略负荷贡献9639元、DA3598元，缺额成本385元且超额0。仅1天不因日均低估统一上调；维持负荷0.35中心和1.15残差，将中心小时/块份额0.35/0.65改为0.50/0.50，保留原预测35%及原价格。',
    edits=[('.35*(.35*lm[None]+.65*lb[None])',
            '.35*(.50*lm[None]+.50*lb[None])')])

record(BRANCH, WEEK, 19,
    '019：当日负荷MAE6.36、后两块低估6.09和6.65但第二块近零，超额成本10644元；受控负荷贡献13522元、DA5288元且方向错1小时。仅1天新增弱负荷时段中心与0.80残差，DA0.25块中位与0.50残差，保持同日联合关系；60%原预测、40%情景并维持封顶报价。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.35*(.35*rm[None]+.65*rb[None]-1.)+.80*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None]+.50*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.60,np.full(len(hf),.40/len(hf))])
''')

record(BRANCH, WEEK, 20,
    '020：当日负荷日比1.004但MAE4.91，比值标准差0.033，超额成本15980元；受控负荷贡献17033元而两价格0、方向全对。仅1天提示离散误差重要，新增15%弱负荷时段中心与90%中心化残差，原预测和七天情景各半；价格不校准，保持封顶报价。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.15*(.40*rm[None]+.60*rb[None]-1.)+.90*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])
''')

record(BRANCH, WEEK, 21,
    '021：当日负荷块残差3.30、-6.82、0.87、13.89，MAE17.86；现策略负荷贡献18361元而DA690元，缺额2012元、超额19186元同时存在。仅1天不作整体增减，保持加性中心强度0.45和残差1.10，将中心小时/块份额0.20/0.80改为0.40/0.60，价格及35%原预测保持。',
    edits=[('.45*(.20*lm[None]+.80*lb[None])',
            '.45*(.40*lm[None]+.60*lb[None])')])

record(BRANCH, WEEK, 22,
    '022：当日DA四块均高估约34至39，方向错2小时；现策略DA贡献9148元，现有模型仅校准负荷。负荷贡献26718元但已有加性联合分布，不同时加码。仅1天新增DA65%池化中位中心及40%中心残差，中心含小时20%、块30%、全局50%，保持负荷和45%原预测；不直接写入当日误差常数。',
    body='''
le = ha[:,:,0]-hf[:,:,0]
lm = np.median(le,axis=0)
lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
dc = .20*dm+.30*db+.50*np.median(d)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.40*(.25*lm[None]+.75*lb[None])+(le-lm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.65*dc[None]+.40*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])
''')

record(BRANCH, WEEK, 23,
    '023：当日负荷平均低估2.69而MAE23.49，块残差-16、16、23、-13，超额成本20559元；现策略负荷贡献21507元，DA-149元不构成过校准证据。仅1天强调分散而非统一中心，负荷中心0.35降为0.25、残差1.10增至1.20，保留价格、30%原预测与同日联合结构。',
    edits=[('1.+.35*(.25*rm[None]+.75*rb[None]-1.)+1.10*(r-rm[None])',
            '1.+.25*(.25*rm[None]+.75*rb[None]-1.)+1.20*(r-rm[None])')])

record(BRANCH, WEEK, 24,
    '024：当日DA方向错2小时、受控贡献20255元，四块实际减预测12、65、17、-50；负荷各块低估3至4、日比1.019、贡献2523元。仅1天新增七天联合情景：负荷35%池化中位偏差与25%残差，DA15%小时中位加25%块中位与85%残差；保留55%原预测及封顶报价，不设统一正向价格常数。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rc = .20*rm+.80*np.median(r)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.35*(rc[None]-1.)+.25*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.15*dm[None]+.25*db[None]+.85*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.55,np.full(len(hf),.45/len(hf))])
''')

record(BRANCH, WEEK, 25,
    '025：当日负荷四块均低估14至19，日比1.094、比值标准差0.0085；现策略负荷贡献12022元，两价格贡献0，短缺与超额成本0。仅1天作有限池化修改，负荷中心小时/块/全局0.15/0.25/0.60改为0.10/0.20/0.70，保持全中心强度、0.40残差与15%原预测及两价；不据受控反事实假定可达收益。',
    edits=[('rc = .15*rm+.25*rb+.60*np.median(r)',
            'rc = .10*rm+.20*rb+.70*np.median(r)')])

record(BRANCH, WEEK, 26,
    '026：当日负荷四块均高估约0.4至0.7，日比0.9969、MAE0.92；现策略负荷贡献2902元，价格方向全对且贡献0，超额成本3301元。仅1天维持小量调整，将加性负荷中心0.20增至0.30，原0.65残差、45%原预测及价差模型和两价保持。',
    edits=[('current[None,:,0]+.20*(.25*lm[None]+.75*lb[None])',
            'current[None,:,0]+.30*(.25*lm[None]+.75*lb[None])')])

record(BRANCH, WEEK, 27,
    '027：当日负荷四块均高估、后两块达32和27，MAE24.41；现策略负荷贡献47557元，超额成本61182元，价格方向无错且贡献0。仅1天在已有加性情景上小幅加强负荷中心0.80至0.90，保持1.25残差以保留异质性、30%原预测和原价格，不把一天当持续规律。',
    edits=[('current[None,:,0]+.80*(.30*lm[None]+.70*lb[None])',
            'current[None,:,0]+.90*(.30*lm[None]+.70*lb[None])')])

record(BRANCH, WEEK, 28,
    '028：当日负荷平均高估0.83而MAE4.82，第三块高估4.37，其余块近零；现策略负荷贡献10111元，价格贡献各约700至800，超额成本10658元。仅1天优先负荷，将中心小时/块0.35/0.65改0.50/0.50，残差0.80改0.95；中心强度0.50、价差模型和35%原预测保持。',
    edits=[('.50*(.35*rm[None]+.65*rb[None]-1.)+.80*(r-rm[None])',
            '.50*(.50*rm[None]+.50*rb[None]-1.)+.95*(r-rm[None])')])

record(BRANCH, WEEK, 29,
    '029：当日负荷四块均高估0.80至2.31、日比0.992，超额成本12884元；现策略负荷贡献11427元而两价格0、方向全对。仅1天将负荷块中心强度0.25增至0.35，保留0.90残差与60%原预测及价格，调整幅度不直接等于当日偏差。',
    edits=[('1.+.25*(rb[None]-1.)','1.+.35*(rb[None]-1.)')])

record(BRANCH, WEEK, 30,
    '030：当日DA块实际减预测13、-7、-9、11，日均仅2.07且方向错1小时；现策略DA贡献4984元、负荷7663元。负荷已有弱中心与残差，只有1天采用单一价格细调，将DA块中位系数0.10增至0.20，保留小时0.10、残差0.90、50%原预测与原两价，保持块间不同符号。',
    edits=[('+.10*dm[None]+.10*db[None]','+.10*dm[None]+.20*db[None]')])

record(BRANCH, WEEK, 31,
    '031：当日负荷日比1.0003但MAE4.15，块残差0.46、-4.69、1.51、3.25，超额成本7860元；现策略负荷贡献7612元而价格0、方向无错。仅1天将已有负荷中心小时/块份额0.40/0.60改为0.55/0.45，保持0.40强度、0.85残差与50%原预测，价格情景保持。',
    edits=[('.40*(.4*rm[None]+.6*rb[None]-1.)',
            '.40*(.55*rm[None]+.45*rb[None]-1.)')])

record(BRANCH, WEEK, 32,
    '032：当日负荷平均高估0.90但MAE4.45、比值标准差0.032，超额成本9065元；现策略负荷贡献8758元，价格贡献约3和-8元且方向全对。负DA贡献不是过校准结论，保持价格；仅1天将负荷中心残差0.60增至0.75，保留25%块中心与40%原预测。',
    edits=[('+.60*(r-rm[None])','+.75*(r-rm[None])')])

record(BRANCH, WEEK, 33,
    '033：当日负荷MAE1.31、日比0.9976，第二块小幅低估而其他块高估，现策略负荷贡献2550元，价格方向无错且贡献0。仅1天采用较弱且更细的负荷中心，将0.70强度下20%小时/80%块改为0.60强度下35%小时/65%块；保留0.50残差、35%原预测和价格，不声称原校准过度。',
    edits=[('.70*(.20*rm[None]+.80*rb[None]-1.)',
            '.60*(.35*rm[None]+.65*rb[None]-1.)')])

record(BRANCH, WEEK, 34,
    '034：当日负荷MAE4.01、日比1.010，块实际减预测-0.14、0.68、2.28、4.98，超额成本10680元；受控负荷贡献11755元，价格0且方向无错。仅1天新增负荷30%小时/块中位偏差和80%中心化残差，原预测55%、情景45%，保留时段差异并保持价格和封顶报价。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.30*(.40*rm[None]+.60*rb[None]-1.)+.80*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.55,np.full(len(hf),.45/len(hf))])
''')

record(BRANCH, WEEK, 35,
    '035：当日DA四块均高估35至42、方向错2小时，现策略DA贡献10439元；负荷贡献24644元且已配置0.75中心与0.75残差。仅1天不同时扩大负荷，DA中心由0.20块中位改为0.45倍的25%小时/75%块中位，保留0.85价格残差、55%原预测与两价；校准仍取运行期七天。',
    edits=[('+.20*db[None]+.85*(d-dm[None])',
            '+.45*(.25*dm+.75*db)[None]+.85*(d-dm[None])')])

record(BRANCH, WEEK, 36,
    '036：当日负荷MAE4.23、日比1.007，第三块低估3.80而第四块高估2.20，现策略负荷贡献3527元，价格贡献0且方向全对。仅1天在既有两价策略中将负荷中心小时/块0.40/0.60改为0.55/0.45，保持45%中心强度、0.90残差、30%原预测及所有价格设置。',
    edits=[('.45*(.40*rm+.60*rb)[None]',
            '.45*(.55*rm+.45*rb)[None]')])

record(BRANCH, WEEK, 37,
    '037：当日负荷四块低估0.39至1.56、日比1.0063，受控负荷贡献2618元；DA虽均高估且MAE28.79，但方向全对、价格贡献0。只有1天，新增负荷35%池化中位偏差及35%中心残差，保留80%原预测，不校准价格并继续封顶报价。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rc = .25*rm+.75*np.median(r)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.35*(rc[None]-1.)+.35*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.80,np.full(len(hf),.20/len(hf))])
''')

record(BRANCH, WEEK, 38,
    '038：当日负荷四块低估15至18、日比1.094、比值标准差0.0043，受控贡献12140元；DA块残差-82、-2、61、-39，方向错4小时、贡献25566元。仅1天新增负荷65%池化中心与30%残差，DA15%小时加25%块中心与完整中心残差，同日联合情景55%、原预测45%，不向全日套固定误差，保持封顶报价。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rc = .20*rm+.80*np.median(r)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.65*(rc[None]-1.)+.30*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.15*dm[None]+.25*db[None]+1.00*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])
''')

record(BRANCH, WEEK, 39,
    '039：当日负荷日比1.0009、MAE0.91，四块残差正负交替且幅度小，现策略负荷贡献2435元；价格贡献0且无方向错。仅1天小幅弱化负荷中心从0.30至0.20，保留0.65残差与60%原预测及价格，以保留离散性而不过分外推日均中心；此选择不将归因解释为校准过度证明。',
    edits=[('1.+.30*(.25*rm[None]+.75*rb[None]-1.)',
            '1.+.20*(.25*rm[None]+.75*rb[None]-1.)')])

record(BRANCH, WEEK, 40,
    '040：当日负荷四块均高估2.77至5.67、日比0.9803，超额20小时及成本29835元，受控负荷贡献28135元；DA末块实际减预测145、方向错1小时、贡献12756元。仅1天新增负荷65%小时/块中心和40%残差，DA20%小时加25%块中心和90%残差，原预测与联合情景各半，维持封顶报价。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.65*(.25*rm[None]+.75*rb[None]-1.)+.40*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.20*dm[None]+.25*db[None]+.90*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])
''')

record(BRANCH, WEEK, 41,
    '041：当日负荷各块高估12至16而负荷比值0.9330、标准差仅0.0032，价格方向全对、价格贡献0；现策略负荷输入贡献-6570元不证明校准过度。仅1天据近比例误差形态，将加性负荷校准改为比值校准，保留0.95池化中心强度并用0.70中心化比值残差；保持DA、30%原预测与两价，不根据负贡献反向调参。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.95*(.10*rm[None]+.40*rb[None]+.50*np.median(r)-1.)+.70*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.20*(.25*dm+.75*db)[None]+.50*(d-dm[None]),0.)
return expected_two_price(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))],price_grid=np.array([0.,2000.]))
''')

record(BRANCH, WEEK, 42,
    '042：当日负荷MAE5.07、比值标准差0.035但日比仅1.0075，第四块低估4.81而首块高估0.91；超额成本18754元，受控负荷贡献19391元，价格0且无方向错。仅1天新增20%弱负荷小时/块中心和90%中心残差，原预测及情景各半，保持价格及封顶报价。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.20*(.40*rm[None]+.60*rb[None]-1.)+.90*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])
''')

record(BRANCH, WEEK, 43,
    '043：当日负荷MAE23.87、比值标准差0.207，DA MAE160.37且方向错6小时，DA第三/四块残差81/-91；现策略负荷与DA贡献分别34095和35518元。仅1天不固定均值方向，将同日联合情景的负荷残差0.35增至0.65、价差残差0.45增至0.85，维持中心、50%原预测和封顶报价，使内部情景体现双方分散。',
    edits=[('+.35*(r-rm[None])','+.65*(r-rm[None])'),
           ('+.45*(d-dm[None])','+.85*(d-dm[None])')])

record(BRANCH, WEEK, 44,
    '044：当日DA块实际减预测-101、-23、42、-30、方向错4小时，现策略DA贡献25186元；负荷贡献-6108元及LT-54元仅为固定校准背景反事实，不证明过度校准，保持负荷。仅1天将价差中心小时/块系数0.10/0.55改为0.20/0.45，保留1.10残差、20%原预测及两价，以较细中心处理块内不确定性。',
    edits=[('+.10*dm[None]+.55*db[None]','+.20*dm[None]+.45*db[None]')])

record(BRANCH, WEEK, 45,
    '045：当日DA MAE121.49、方向错4小时，块实际减预测25、34、21、6，受控贡献30207元；负荷日比1.010、贡献9906元且超额成本7762元。仅1天新增联合情景：负荷25%块中心与60%残差，DA30%块中心与完整中心化残差，保留55%原预测和封顶报价；均由运行期七天估计，不直接外推当日常数。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.25*(rb[None]-1.)+.60*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.30*db[None]+1.00*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.55,np.full(len(hf),.45/len(hf))])
''')

record(BRANCH, WEEK, 46,
    '046：当日负荷均值低估0.77而MAE15.51，块残差7.68、-1.09、-5.69、2.19；现策略负荷贡献11061元，DA-12元不证明过校准。仅1天保持既有加性1.30残差和0.35中心强度，将中心小时/块份额0.35/0.65改为0.50/0.50，价格与35%原预测不变。',
    edits=[('.35*(.35*lm[None]+.65*lb[None])',
            '.35*(.50*lm[None]+.50*lb[None])')])

record(BRANCH, WEEK, 47,
    '047：当日负荷各块低估6至15、日比1.075但比值标准差0.091，超额成本34611元；受控负荷贡献39792元、DA38678元，DA MAE129.22且方向错3小时。仅1天新增负荷55%小时/块中心与85%残差、DA30%块中心与完整残差，保留同日关联及45%原预测，维持封顶报价，避免只做统一上调。',
    body='''
r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.55*(.35*rm[None]+.65*rb[None]-1.)+.85*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.30*db[None]+1.00*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])
''')

record(BRANCH, WEEK, 48,
    '048：当日负荷块残差0.91、-3.12、1.05、-3.98，日比0.9942、MAE4.03，超额成本7338元；现策略负荷贡献7501元、DA61元。仅1天对正负交替形态减弱宽块外推，将负荷中心由0.60倍35%小时/65%块改为0.50倍各半，保留0.75残差、40%原预测与价格。',
    edits=[('.60*(.35*rm[None]+.65*rb[None]-1.)',
            '.50*(.50*rm[None]+.50*rb[None]-1.)')])

record(BRANCH, WEEK, 49,
    '049：当日负荷四块均高估12至16、日比0.9335、比值标准差0.0050，超额成本5572元；现策略负荷贡献-3571元不等于过校准证据，价格方向全对、贡献0。仅1天据比值较集中，将既有负荷中心小时/块/全局份额0.10/0.40/0.50改为0.10/0.25/0.65，保持0.90中心强度、残差、压力情景权重及两价，避免反向追逐负贡献。',
    edits=[('(.10*rm+.40*rb+.50*np.median(r))[None]',
            '(.10*rm+.25*rb+.65*np.median(r))[None]')])

record(BRANCH, WEEK, 50,
    '050：当日负荷MAE0.71、现策略负荷贡献-38元，超额成本仅4元；DA方向错1小时、现策略贡献4921元，块实际减预测2、14、-13、-8。仅1天保留负荷，不将微小负贡献当过校准证明；DA中心小时/块份额0.20/0.80改为0.35/0.65，保持0.45强度、1.10残差、20%原预测及两价。',
    edits=[('da_center = .20*np.median(e,axis=0)+.80*da_block',
            'da_center = .35*np.median(e,axis=0)+.65*da_block')])
