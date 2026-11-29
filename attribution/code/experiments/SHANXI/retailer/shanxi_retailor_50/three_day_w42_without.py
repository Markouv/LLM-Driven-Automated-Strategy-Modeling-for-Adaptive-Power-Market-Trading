"""Kov: explicit week 42 without-attribution proposals, one per case.

Only the permitted one-day author packet and deployed source were inspected.
This file records authored edits; it never evaluates or selects strategies.
"""
from record_three_day_proposals import record

BRANCH = 'without_attribution'
WEEK = 42

record(BRANCH, WEEK, 1,
    '001：单日负荷预测高9.95MW、实际/预测0.9448，日前价预测高22.50元/MWh；日前价实际减预测的四块均值为-7.90/-21.50/-28.90/-31.69，亏损147696元中缺额318元；保留负荷校准，日前价块系数由0.45/0.40/0.40/0.45改为0.25/0.45/0.50/0.55，弱化凌晨小偏差并有限加强后段同向修正，保留60%原预测；只有一天，不能断言后续同向。',
    edits=[('np.array([0.45, 0.40, 0.40, 0.45])', 'np.array([0.25, 0.45, 0.50, 0.55])')])

record(BRANCH, WEEK, 2,
    '002：单日负荷日均偏差仅-1.45MW但MAE28.24MW，实际/预测标准差0.3445；实际减预测四块为15.95/16.56/-17.23/-9.49MW，价格MAE仅2.13和3.21元/MWh，缺额18131元、负偏离1527元；从固定策略增加有界加性负荷情景，以0.35块残差和0.10块内残差表达时段差异，不用易受小预测值影响的日均比率，70%原预测；单日块形状仅为谨慎假设。',
    body='''lr = np.clip((ha - hf)[:, :, 0], -45.0, 45.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.35 * lb + 0.10 * (lr - lb)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.70, np.full(len(hf), 0.30 / len(hf))])''')

record(BRANCH, WEEK, 3,
    '003：单日负荷MAE1.09MW，日前价预测高41.18元/MWh且MAE相同，实际减预测四块-42.70/-47.14/-33.36/-41.52；缺额131元、价差成本143811元；把日前价0.60纯块修正改为0.15日均加0.50块均值，适度共享全天同向信息并减小块间差异，保留65%原预测及原负荷处理；一天不能证明长期偏差。',
    edits=[('np.repeat(np.array([0.60, 0.60, 0.60, 0.60]), 6)[None, :] * db', '0.15 * dr.mean(axis=1, keepdims=True) + 0.50 * db')])

record(BRANCH, WEEK, 4,
    '004：单日负荷预测高3.01MW、MAE3.40MW，实际减预测四块-4.12/-2.94/-3.18/-1.78；日前价块残差-9.66/-13.91/-0.66/24.43相互抵消，缺额133元；保留80%原预测及镜像负荷情景，将顺残差权重14%增至16%、反向6%降至4%，仅小幅倾向本日四块共同方向，暂不增加价格方向；一天不足以判断跨日延续。',
    edits=[('np.full(len(hf), 0.14 / len(hf)), np.full(len(hf), 0.06 / len(hf))', 'np.full(len(hf), 0.16 / len(hf)), np.full(len(hf), 0.04 / len(hf))')])

record(BRANCH, WEEK, 5,
    '005：单日负荷MAE14.86MW且块残差9.31/-0.38/-16.59/-20.78，日前价预测高69.94元/MWh、MAE95.43，日前块残差-28.69/-32.20/-143.33/-75.55；缺额3095元、价差成本284049元；日前价中位块系数由0.10/0.10/0.35/0.40改为0.20/0.20/0.40/0.35，对四块同向偏差作有限响应并保留150元截断和85%原预测，负荷不追加下降；单日波动大，不能把均值当未来确定值。',
    edits=[('np.array([0.10, 0.10, 0.35, 0.40])', 'np.array([0.20, 0.20, 0.40, 0.35])')])

record(BRANCH, WEEK, 6,
    '006：单日负荷预测高10.75MW、实际/预测0.9405且小时比率标准差0.0048，四块负荷残差均为负；日前价均值偏差-0.68元/MWh但MAE72.43且各块换号，五项成本仅价差170077元非零；从固定策略增加负荷比率情景，0.40日均加0.35块比率、比率截断0.85至1.15，原预测权重75%，不对价格噪声作单向校准；只有一天支持负荷方向，运行仍使用此前7天。',
    body='''ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.85, 1.15)
lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.40 * (ratio.mean(axis=1, keepdims=True) - 1.0) + 0.35 * (lb - 1.0)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 7,
    '007：单日负荷预测低11.04MW、实际/预测1.0697且小时比率标准差0.0105，负荷块残差11.10/9.65/10.82/12.57，缺额13360元；日前价块残差13.20/27.87/-1.46/-18.04换号；从固定策略加入0.15日均加0.65块比率的负荷校准情景，保留60%原预测和0.85至1.15比率界限，价格仍用原预测；方向由本日需求低估支持，但不声称跨日持续。',
    body='''ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.85, 1.15)
lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.15 * (ratio.mean(axis=1, keepdims=True) - 1.0) + 0.65 * (lb - 1.0)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.60, np.full(len(hf), 0.40 / len(hf))])''')

record(BRANCH, WEEK, 8,
    '008：单日实际/预测负荷0.9378，日前价预测低25.55元/MWh、MAE26.15，日前价实际减预测块均值40.58/7.30/13.09/41.24；缺额1716元；负荷修正保持，日前价块系数0.50/0.45/0.45/0.50改为0.60/0.30/0.35/0.60，把有限校准集中于本日偏差较明显的首尾块，维持60%原预测和70元截断；一天不确认首尾效应将延续。',
    edits=[('np.array([0.50, 0.45, 0.45, 0.50])', 'np.array([0.60, 0.30, 0.35, 0.60])')])

record(BRANCH, WEEK, 9,
    '009：单日负荷MAE4.00MW、日均预测高1.12MW，日前价实际减预测块均值15.70/-10.33/-0.65/15.72，均值5.11元/MWh远小于MAE12.56；缺额1601元；保留负荷和长期价处理，将日前价中位块系数0.25/0.25/0.15/0.25改为0.30/0.20/0.10/0.30，轻度保留首尾正残差并进一步收缩接近零的午间块，80%原预测不变；单日不足以证明固定时段规律。',
    edits=[('np.array([0.25, 0.25, 0.15, 0.25])', 'np.array([0.30, 0.20, 0.10, 0.30])')])

record(BRANCH, WEEK, 10,
    '010：单日负荷预测高3.29MW、MAE4.95，日前价预测高35.10元/MWh、MAE38.87，实际减预测四块-28.76/-15.44/-39.29/-56.92，缺额1306元；将日前价0.25日均加0.65块均值改为0.40日均加0.50块均值，总系数不变但增强全天同向信息的汇集，避免仅一天的块幅度差异被过分保留；原预测65%及负荷处理不变，一天不证明跨日偏差。',
    edits=[('0.25 * dr.mean(axis=1, keepdims=True) + 0.65 * db', '0.40 * dr.mean(axis=1, keepdims=True) + 0.50 * db')])

record(BRANCH, WEEK, 11,
    '011：单日负荷预测高6.44MW但MAE22.82MW，实际减预测四块-5.92/0.77/4.24/-24.85，缺额11010元；日前价四块均为正残差，原代码已作价格校准；负荷块系数0.55/0.45/0.35/0.60改为0.35/0.25/0.25/0.60，仅收缩前三块较弱且换号的方向信息，保留晚段负残差表达和70%原预测；小时噪声较大，一天不能确定时段结构。',
    edits=[('np.array([0.55, 0.45, 0.35, 0.60])', 'np.array([0.35, 0.25, 0.25, 0.60])')])

record(BRANCH, WEEK, 12,
    '012：单日负荷MAE15.46MW而均值仅低0.97MW，日前价MAE93.86元/MWh、小时残差-269.29至241.24且块中位数-87.47/0/-37.87/19.73；长期价预测高2.11元/MWh，四块残差-1.87/-1.91/-2.35/-2.30，缺额4358元；保持原有温和负荷和日前价中位情景，新增0.30倍有界长期价日均残差校准，利用本日较一致的价格维度，仍保留80%原预测；一天不足以确认长期偏差。',
    edits=[('    x[:, :, 0] += 0.25 * lb + 0.05 * (lr - lb)\n', '    x[:, :, 0] += 0.25 * lb + 0.05 * (lr - lb)\n    tr = np.clip((ha - hf)[:, :, 1], -8.0, 8.0)\n    x[:, :, 1] += 0.30 * tr.mean(axis=1, keepdims=True)\n')])

record(BRANCH, WEEK, 13,
    '013：单日负荷MAE1.31MW、缺额171元，日前价预测高111.23元/MWh且MAE136.19，小时残差最低-577.96；日前价四块中位残差-84.63/0/-141.07/-105.04，第二块均值-133.21但中位数为零；将价格中心块系数0.20/0.10/0.10/0.20改为0.25/0.10/0.25/0.25，仅适度加强有负中位证据的块，保留85%原预测及对称离散情景；单日极端值不作确定未来偏差。',
    edits=[('np.array([0.20, 0.10, 0.10, 0.20])', 'np.array([0.25, 0.10, 0.25, 0.25])')])

record(BRANCH, WEEK, 14,
    '014：单日负荷预测低3.07MW、MAE4.58MW，四块负荷残差2.66/2.39/5.25/1.98；长期价低2.17、日前价低22.35元/MWh，日前价四块残差28.17/17.16/12.68/31.41，缺额4997元；从固定策略加入联合情景：负荷0.40块均值、长期价0.25日均、日前价0.35块均值，分别截断15MW/8元/90元，70%原预测；这些同日同向证据支持小幅校准，但不能推断跨日稳定性。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -15.0, 15.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
tr = np.clip(r[:, :, 1], -8.0, 8.0)
dr = np.clip(r[:, :, 2], -90.0, 90.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.40 * lb
x[:, :, 1] += 0.25 * tr.mean(axis=1, keepdims=True)
x[:, :, 2] += 0.35 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.70, np.full(len(hf), 0.30 / len(hf))])''')

record(BRANCH, WEEK, 15,
    '015：单日负荷日均低0.34MW、MAE3.39，但24小时中17小时实际高于预测，负荷块中位残差2.48/0.92/1.68/0.74；长期价预测高1.69元/MWh且四块均为负残差，日前价块残差换号，缺额2636元；从固定策略增加小权重情景：截断8MW的负荷0.35块中位加0.05块内残差、长期价0.30有界日均残差，保留80%原预测，不加日前价方向；仅为一天中位信息的保守使用。',
    body='''lr = np.clip((ha - hf)[:, :, 0], -8.0, 8.0)
lb = np.repeat(np.median(lr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)
tr = np.clip((ha - hf)[:, :, 1], -6.0, 6.0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.35 * lb + 0.05 * (lr - lb)
x[:, :, 1] += 0.30 * tr.mean(axis=1, keepdims=True)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 16,
    '016：单日负荷预测低2.04MW，四块实际减预测0.47/4.16/0.53/3.01，缺额3903元；日前价预测低21.51元/MWh、MAE22.27，四块残差18.11/12.26/11.85/43.83，长期价均值偏差较小；从固定策略加入负荷0.40块残差及日前价0.20日均加0.25块均值的联合情景，负荷截断12MW、日前价90元，原预测70%；汇集全天同向日前价证据同时收缩晚块幅度，一天不能确认持续。',
    body='''lr = np.clip((ha - hf)[:, :, 0], -12.0, 12.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip((ha - hf)[:, :, 2], -90.0, 90.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.40 * lb
x[:, :, 2] += 0.20 * dr.mean(axis=1, keepdims=True) + 0.25 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.70, np.full(len(hf), 0.30 / len(hf))])''')

record(BRANCH, WEEK, 17,
    '017：单日负荷预测低2.46MW、缺额2910元，日前价预测高149.25元/MWh、MAE192.08，残差最低-1155.61；日前块中位残差-17.77/-128.97/-131.89/-84.29，长期价20小时实际高于预测；从固定策略增加20%联合情景，用15MW截断负荷的0.35块中位、10元截断长期价的0.25日均、240元截断日前价的0.30块中位；避免让极端单小时直接决定整体修正，80%原预测保留，一天不支持未来尖峰判断。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -15.0, 15.0)
lb = np.repeat(np.median(lr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)
tr = np.clip(r[:, :, 1], -10.0, 10.0)
dr = np.clip(r[:, :, 2], -240.0, 240.0)
db = np.repeat(np.median(dr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.35 * lb
x[:, :, 1] += 0.25 * tr.mean(axis=1, keepdims=True)
x[:, :, 2] += 0.30 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 18,
    '018：单日负荷预测高13.71MW但MAE23.53，负荷比率标准差0.1346，缺额3948元；长期价预测高2.69元/MWh且MAE相同，实际减预测四块-2.67/-3.61/-2.28/-2.18，日前价块残差换号；保留负荷情景，长期价有界日均残差系数0.35增至0.50，在65%原预测下有限加强本日较一致的价格校准；不由缺额断言负荷过度校准，也不外推长期价跨日方向。',
    edits=[('0.35 * np.clip((ha - hf)[:, :, 1], -8.0, 8.0).mean(axis=1, keepdims=True)', '0.50 * np.clip((ha - hf)[:, :, 1], -8.0, 8.0).mean(axis=1, keepdims=True)')])

record(BRANCH, WEEK, 19,
    '019：单日负荷预测高3.58MW且24小时均高估，实际/预测0.9793、比率标准差0.0043，缺额及偏离成本为零；长期价日均低0.90元/MWh而MAE1.92，块残差1.92/-0.32/2.69/-0.70换号，日前价MAE90.83亦波动较大；保留负荷处理，将长期价日均校准系数0.80降至0.40，降低对小净均值的依赖，原预测70%不变；仅依据一天信号混合作收缩，不声称已识别过度校准。',
    edits=[('0.80 * tr.mean(axis=1, keepdims=True)', '0.40 * tr.mean(axis=1, keepdims=True)')])

record(BRANCH, WEEK, 20,
    '020：单日负荷预测高4.99MW但MAE16.37，缺额5366元；长期价预测高1.95元/MWh且MAE相同，日前价预测高9.91元/MWh、实际减预测四块-10.71/-2.41/-15.53/-10.99；负荷与长期价不变，日前价块系数0.30/0.10/0.10/0.05改为0.30/0.10/0.30/0.25，适度补充后两块同向偏差并保留75%原预测及80元截断；仅一天支持此时段调整。',
    edits=[('np.array([0.30, 0.10, 0.10, 0.05])', 'np.array([0.30, 0.10, 0.30, 0.25])')])

record(BRANCH, WEEK, 21,
    '021：单日负荷日均预测高2.90MW但MAE21.37，四块残差均值-7.88/-2.79/-5.52/4.60，中位数-10.28/5.39/7.12/-13.28，多块均值与中位数换号，缺额8156元；将负荷块中心从纯均值改为均值与中位数各半，保留原有正反块内扰动、70%原预测和价格校准，降低单日少数大残差对方向中心的支配；这只是对一天分布不确定性的收缩，未认定哪一种统计量代表未来。',
    edits=[('lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)', 'lb = np.repeat(0.50 * lr.reshape(len(hf), 4, 6).mean(axis=2) + 0.50 * np.median(lr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)')])

record(BRANCH, WEEK, 22,
    '022：单日负荷预测低3.11MW、MAE13.65，四块残差均值-0.00/-6.13/13.86/4.71，中位数-2.82/-4.19/11.32/8.61，缺额7926元；长期价24小时均被高估，原代码已有校准；负荷中位块系数0.60/0.20/0.15/0.45改为0.25/0.20/0.45/0.45，减少首块弱均值方向、加强第三块均值和中位数共同支持的正修正，75%原预测不变；只有一天，不能确认后续午间负荷结构。',
    edits=[('np.array([0.60, 0.20, 0.15, 0.45])', 'np.array([0.25, 0.20, 0.45, 0.45])')])

record(BRANCH, WEEK, 23,
    '023：单日负荷日均预测高3.20MW、MAE17.36且块中位残差-1.00/0.94/-7.12/-4.31，缺额7893元；长期价预测高2.94元/MWh且24小时均高估，日前价MAE124.24，首末块中位数193.37和-238.48方向相反；从固定策略加入20%校准情景，负荷采用35MW截断后的0.25块中位、长期价采用6元截断后的0.50日均残差，日前价不引入单向中心；一天无法判断巨大价格正负误差的未来分布。',
    body='''lr = np.clip((ha - hf)[:, :, 0], -35.0, 35.0)
lb = np.repeat(np.median(lr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)
tr = np.clip((ha - hf)[:, :, 1], -6.0, 6.0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.25 * lb
x[:, :, 1] += 0.50 * tr.mean(axis=1, keepdims=True)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 24,
    '024：单日24小时负荷均被低估，均值3.21MW，四块残差2.95/3.08/3.14/3.68，缺额3869元；日前价预测高35.38元/MWh、MAE38.06，四块实际减预测-45.64/-22.34/-28.64/-44.92；从固定策略加入35%联合情景，负荷0.50有界日均加0.25块均值、日前价0.40有界块均值，分别截断10MW和120元，65%原预测；相似负荷块幅度支持汇集，但仅一天不能证明稳定偏差。',
    body='''lr = np.clip((ha - hf)[:, :, 0], -10.0, 10.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip((ha - hf)[:, :, 2], -120.0, 120.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.50 * lr.mean(axis=1, keepdims=True) + 0.25 * lb
x[:, :, 2] += 0.40 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.65, np.full(len(hf), 0.35 / len(hf))])''')

record(BRANCH, WEEK, 25,
    '025：单日负荷日均预测高0.72MW但MAE15.11，四块残差-6.69/1.80/2.42/-0.38，缺额8124元；长期价20小时实际高于预测，块均值0.93/0.53/2.62/1.91，日前价块残差18.79/-19.17/6.71/27.15换号；从固定策略构造两组负荷情景，40MW截断后0.25块中心加减0.15块内扰动，两组均加0.35有界长期价日均，权重70%原预测及各15%情景；对称扰动是分散假设，不代表观测了另一天。',
    body='''lr = np.clip((ha - hf)[:, :, 0], -40.0, 40.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
tr = np.clip((ha - hf)[:, :, 1], -6.0, 6.0)
xp = np.broadcast_to(current, (len(hf), 24, 3)).copy()
xm = xp.copy()
xp[:, :, 0] += 0.25 * lb + 0.15 * (lr - lb)
xm[:, :, 0] += 0.25 * lb - 0.15 * (lr - lb)
xp[:, :, 1] += 0.35 * tr.mean(axis=1, keepdims=True)
xm[:, :, 1] += 0.35 * tr.mean(axis=1, keepdims=True)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], xp, xm)), 0.0), np.r_[0.70, np.full(len(hf), 0.15 / len(hf)), np.full(len(hf), 0.15 / len(hf))])''')

record(BRANCH, WEEK, 26,
    '026：单日负荷预测高10.36MW且小时比率标准差0.0046，原负荷块校准已有较强表达；日前价净偏差仅0.44元/MWh而MAE23.60，块中位残差10.98/-0.05/-2.10/7.51，负偏离成本779元、缺额为零；保留两段价格网格和负荷情景，将常规日前价中心块系数0.25/0.10/0.40/0.20收缩为0.20/0.10/0.15/0.15，尤其降低中位残差接近零的第三块，尾部权重不变；单日数据不足以归因负偏离或预测下一日价差。',
    edits=[('np.array([0.25, 0.10, 0.40, 0.20])', 'np.array([0.20, 0.10, 0.15, 0.15])')])

record(BRANCH, WEEK, 27,
    '027：单日负荷预测低2.11MW、MAE4.03，缺额3581元；长期价22小时实际高于预测、均值2.33元/MWh；日前价均值残差2.95但MAE101.99，首块均值-64.54而中位51.91，末块均值131.68；从固定策略加入两组各10%情景，负荷0.35有界块中心、长期价0.40有界日均；日前价仅使用180元截断后去日均残差的正反0.15扰动，保持其方向中心为原预测，80%原预测；正反情景表达单日无法识别价格方向的假设。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -12.0, 12.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
tr = np.clip(r[:, :, 1], -8.0, 8.0)
dr = np.clip(r[:, :, 2], -180.0, 180.0)
dc = dr - dr.mean(axis=1, keepdims=True)
xp = np.broadcast_to(current, (len(hf), 24, 3)).copy()
xm = xp.copy()
xp[:, :, 0] += 0.35 * lb
xm[:, :, 0] += 0.35 * lb
xp[:, :, 1] += 0.40 * tr.mean(axis=1, keepdims=True)
xm[:, :, 1] += 0.40 * tr.mean(axis=1, keepdims=True)
xp[:, :, 2] += 0.15 * dc
xm[:, :, 2] -= 0.15 * dc
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], xp, xm)), 0.0), np.r_[0.80, np.full(len(hf), 0.10 / len(hf)), np.full(len(hf), 0.10 / len(hf))])''')

record(BRANCH, WEEK, 28,
    '028：单日负荷24小时均被高估、均值3.49MW，长期价预测高1.84元/MWh且MAE1.87，缺额与偏离成本为零；日前价MAE76.70，末块均值残差-82.65但中位2.97，首块均值-31.49但中位3.80；将日前价块统计由截断后均值改为中位数，仍保留0.10日均项及75%原预测，减少少数极端小时对块中心的影响，负荷与长期价不变；一天的均值与中位数冲突不支持确定的跨日价格方向。',
    edits=[('db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)', 'db = np.repeat(np.median(dr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)')])

record(BRANCH, WEEK, 29,
    '029：单日负荷预测高2.65MW且24小时均高估，长期价MAE仅0.78元/MWh；日前价预测高44.79元/MWh，块中位残差-51.68/0/-9.02/-61.47，负偏离251元；保持原两段报价与负荷比率情景，日前价块系数0.35/0.35/0.30/0.35改为0.45/0.15/0.20/0.45，有限聚焦首末块有较明显中位负残差的时段，中间块收缩；不把本日偏离成本归因于任何单一校准，也不声称块形状持续。',
    edits=[('np.array([0.35, 0.35, 0.30, 0.35])', 'np.array([0.45, 0.15, 0.20, 0.45])')])

record(BRANCH, WEEK, 30,
    '030：单日负荷预测低11.98MW、MAE18.16，实际/预测标准差0.2294，块中位残差0.30/4.09/20.89/23.39；缺额17581元、负偏离1138元，原代码仅校准价格；新增截断40MW的加性负荷块中位修正，系数0.15/0.45/0.55/0.55，首块近零故轻处理、后两块有限加强，避免直接采用波动很大的比率，价格处理及75%原预测保持；只有一天支持该时段区分。',
    edits=[('    x = np.broadcast_to(current, (len(hf), 24, 3)).copy()\n', '    x = np.broadcast_to(current, (len(hf), 24, 3)).copy()\n    lr = np.clip((ha - hf)[:, :, 0], -40.0, 40.0)\n    lb = np.repeat(np.median(lr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)\n    x[:, :, 0] += np.repeat(np.array([0.15, 0.45, 0.55, 0.55]), 6)[None, :] * lb\n')])

record(BRANCH, WEEK, 31,
    '031：单日负荷块残差-3.58/-6.04/1.33/4.09换号，缺额2658元；长期价与日前价均24小时被高估，日前价四块残差-31.44/-26.42/-28.72/-31.77幅度相近；保留负荷和长期价，将日前价0.25/0.25/0.30/0.30纯块修正改为0.20日均加0.20块中位，适度加强共同方向并减少仅一天的块差异，80%原预测保留；没有跨日持续性证据。',
    edits=[('np.repeat(np.array([0.25, 0.25, 0.30, 0.30]), 6)[None, :] * db', '0.20 * dr.mean(axis=1, keepdims=True) + 0.20 * db')])

record(BRANCH, WEEK, 32,
    '032：单日负荷预测低4.74MW、21小时实际高于预测，原策略已处理负荷；缺额为零、负偏离3046元；日前价块残差均值-52.38/-4.26/-27.13/-4.92，中位数-49.05/0/-21.16/-1.73；保持两段0与2000价格网格，日前价块系数0.35/0.10/0.15/0.25改为0.40/0.10/0.30/0.10，集中于均值和中位数共同支持的首、第三块，保留60%原预测；不能据单日偏离成本直接判定报价原因。',
    edits=[('np.array([0.35, 0.10, 0.15, 0.25])', 'np.array([0.40, 0.10, 0.30, 0.10])')])

record(BRANCH, WEEK, 33,
    '033：单日负荷日均预测低2.61MW、MAE13.92，比率均值1.0305但标准差0.1309、范围0.8784至1.3206，其中3小时高于1.25；日前价块中位数29.70/0/0/-3.30，负偏离4386元；在原有比率块中位和小幅小时扰动前，将比率截断至0.75至1.25，降低少数大比率对内部负荷情景的影响，保留原两段报价与价格处理；不是据单日成本认定过度校准，也不把一天误差范围视为未来界限。',
    edits=[('ratio = safe_ratio(ha[:, :, 0], fload)', 'ratio = np.clip(safe_ratio(ha[:, :, 0], fload), 0.75, 1.25)')])

record(BRANCH, WEEK, 34,
    '034：单日负荷MAE1.05MW，长期价预测高2.96元/MWh且24小时均高估，四块残差-3.10/-2.91/-2.41/-3.41；日前价也全天高估39.82元/MWh，原代码已有较强日前价中心，负偏离71元、缺额为零；只把长期价有界日均修正系数0.45提高至0.60，保留55%原预测、两段报价及其他情景，以有限幅度响应本日一致方向；一天不能证明长期价偏差跨日稳定。',
    edits=[('0.45 * np.clip(r[:, :, 1], -6.0, 6.0).mean(axis=1, keepdims=True)', '0.60 * np.clip(r[:, :, 1], -6.0, 6.0).mean(axis=1, keepdims=True)')])

record(BRANCH, WEEK, 35,
    '035：单日负荷预测低2.08MW、MAE3.90，负荷块中位残差1.76/3.61/4.35/0.05，长期价21小时实际高于预测，缺额2992元；日前价MAE87.32，块中位残差15.11/-20.09/0/-89.98，方向不适合全日均移；从固定策略加入20%联合情景：12MW截断负荷0.40块中位、8元截断长期价0.40日均、180元截断日前价0.20块中位，80%原预测；块方向只作为一天的有限信息。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -12.0, 12.0)
lb = np.repeat(np.median(lr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)
tr = np.clip(r[:, :, 1], -8.0, 8.0)
dr = np.clip(r[:, :, 2], -180.0, 180.0)
db = np.repeat(np.median(dr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.40 * lb
x[:, :, 1] += 0.40 * tr.mean(axis=1, keepdims=True)
x[:, :, 2] += 0.20 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 36,
    '036：单日负荷MAE16.28MW，块残差均值-10.02/10.30/-3.86/-7.29而中位数-0.66/12.83/0.69/-7.90；缺额8355元；长期价全天高估，日前价块中位残差52.16/0/-142.49/20.85有明显换号；保留价格处理，把负荷块系数0.40/0.30/0.30/0.10改为0.15/0.45/0.15/0.25，收缩均值中位数不一致的首、第三块，有限加强一致的第二、末块，75%原预测不变；一天不足以固定此形状。',
    edits=[('np.array([0.40, 0.30, 0.30, 0.10])', 'np.array([0.15, 0.45, 0.15, 0.25])')])

record(BRANCH, WEEK, 37,
    '037：单日负荷预测高7.58MW、MAE13.95，四块负荷残差均负但6小时实际高于预测，缺额5676元；长期价高2.10元/MWh，日前价高30.21元/MWh且仅1小时为正残差，日前块均值-23.58/-23.32/-32.97/-40.97；从固定策略增加30%联合情景，负荷仅0.30有界块均值，长期价0.40有界日均，日前价0.25日均加0.25块均值，保留70%原预测；负荷有小时离散且只有一天，不使用全量纠偏。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -35.0, 35.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
tr = np.clip(r[:, :, 1], -6.0, 6.0)
dr = np.clip(r[:, :, 2], -100.0, 100.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.30 * lb
x[:, :, 1] += 0.40 * tr.mean(axis=1, keepdims=True)
x[:, :, 2] += 0.25 * dr.mean(axis=1, keepdims=True) + 0.25 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.70, np.full(len(hf), 0.30 / len(hf))])''')

record(BRANCH, WEEK, 38,
    '038：单日负荷预测高0.93MW、MAE1.35，四块负荷残差-0.94/-1.25/-1.26/-0.28，长期价23小时被高估；日前价MAE90.92且方向混合，缺额210元；维持有界价格中位情景，把负荷块系数0.25/0.35/0.15/0.05改为0.25/0.30/0.30/0.05，令本日幅度接近的第二、第三块获得相同的小修正，末块近零仍轻处理，80%原预测保持；不推断该微小偏差会持续。',
    edits=[('np.array([0.25, 0.35, 0.15, 0.05])', 'np.array([0.25, 0.30, 0.30, 0.05])')])

record(BRANCH, WEEK, 39,
    '039：单日负荷预测高3.69MW、MAE4.13，缺额228元；长期价低2.41元/MWh且22小时实际较高；日前价预测高10.26元/MWh但MAE21.37，块均值-10.34/-19.09/-5.42/-6.19，中位数-8.24/-16.78/-17.99/-9.40；日前价块中心改为中位数，修正由0.40日均加0.40块改为0.25日均加0.45块，减弱净均值并保留多数小时方向，75%原预测和其他校准不变；只有一天，不能确认极端小时频率。',
    edits=[('db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)', 'db = np.repeat(np.median(dr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)'),
           ('0.40 * dr.mean(axis=1, keepdims=True) + 0.40 * db', '0.25 * dr.mean(axis=1, keepdims=True) + 0.45 * db')])

record(BRANCH, WEEK, 40,
    '040：单日负荷预测低12.51MW、19小时实际较高，MAE16.23，比率标准差0.5324；负荷块均值-0.34/6.05/26.98/17.32、中位数2.76/5.24/6.27/18.64，缺额26093元、负偏离5120元，长期价MAE仅0.73；从固定策略加入负荷加性情景，45MW截断后0.30块均值加0.35块中位，避免第三块大均值和波动比率单独主导；原预测权重30%、幅度收缩后的历史情景70%，价格保持原预测；一天只能支持本次有限需求修正，不能推断下日缺额或收益。',
    body='''lr = np.clip((ha - hf)[:, :, 0], -45.0, 45.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
lm = np.repeat(np.median(lr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.30 * lb + 0.35 * lm
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.30, np.full(len(hf), 0.70 / len(hf))])''')

record(BRANCH, WEEK, 41,
    '041：单日负荷日均低0.67MW、MAE4.22，长期价23小时实际高于预测、均值1.64元/MWh；日前价MAE89.35，块中位残差-27.74/-16.16/-17.10/53.77换号；价差成本198958元、缺额2593元；从固定策略加入30%温和联合情景（负荷0.25块均值、长期价0.50日均、日前价0.15块中位），并允许两段分别从0与2000报价，使申报与成交可部分分离，在共同成本和限额内优化；70%原预测保留，单日成本不保证该报价结构未来改进。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -12.0, 12.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
tr = np.clip(r[:, :, 1], -6.0, 6.0)
dr = np.clip(r[:, :, 2], -160.0, 160.0)
db = np.repeat(np.median(dr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.25 * lb
x[:, :, 1] += 0.50 * tr.mean(axis=1, keepdims=True)
x[:, :, 2] += 0.15 * db
return expected_two_price(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.70, np.full(len(hf), 0.30 / len(hf))], price_grid=np.array([0.0, 2000.0]))''')

record(BRANCH, WEEK, 42,
    '042：单日负荷预测高2.60MW、MAE5.39，缺额251元；长期价净偏差0.53元/MWh而MAE2.26，日前价MAE116.23，块中位残差142.31/0/-85.40/6.42，块均值97.55/-29.01/-131.50/-31.33；保留80元截断，将日前价块系数0.35/0.30/0.10/0.30改为0.35/0.10/0.30/0.10，加强均值和中位数共同负向的第三块、收缩第二末块，70%原预测不变；一天大波动不代表未来固定价格形状。',
    edits=[('np.array([0.35, 0.30, 0.10, 0.30])', 'np.array([0.35, 0.10, 0.30, 0.10])')])

record(BRANCH, WEEK, 43,
    '043：单日负荷MAE1.37MW、均值预测高0.21MW，长期价MAE1.87元/MWh且净偏差接近零，日前价MAE2.35元/MWh；价差成本141185元、缺额899元；不由这些小误差建立强方向校准，采用原预测作为内部情景，将固定全成交上限报价改为两段可分别取0与2000的报价优化，允许在相同两段各半和总量上限下以部分成交平衡价差与缺额/偏离成本；仅为报价结构假设，未用一天数据声称未来收益。',
    body='''return expected_two_price(current, upper, current[None], price_grid=np.array([0.0, 2000.0]))''')

record(BRANCH, WEEK, 44,
    '044：单日负荷预测高4.66MW、MAE5.46，长期价24小时被低估1.68元/MWh，原代码已有两者校准，缺额454元；日前价MAE70.77，第二块均值与中位残差-56.76/-60.42，其余块均值与中位方向或幅度不一致；在原情景新增120元截断的日前价块中位修正，系数0.05/0.25/0.05/0.05，有限集中于第二块而保留80%原预测；单日不能证明第二块偏差延续。',
    edits=[('    x[:, :, 1] += 0.40 * tr.mean(axis=1, keepdims=True)\n', '    x[:, :, 1] += 0.40 * tr.mean(axis=1, keepdims=True)\n    dr = np.clip((ha - hf)[:, :, 2], -120.0, 120.0)\n    db = np.repeat(np.median(dr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)\n    x[:, :, 2] += np.repeat(np.array([0.05, 0.25, 0.05, 0.05]), 6)[None, :] * db\n')])

record(BRANCH, WEEK, 45,
    '045：单日负荷预测高4.58MW、MAE6.01，缺额339元；日前价预测高62.49元/MWh但MAE160.52，块中位残差-21.41/-17.60/-1.75/-42.57，第三块均值-107.04而中位近零，末块均值8.35而中位为负；日前价中位块系数0.30/0.25/0.30/0.10改为0.25/0.25/0.10/0.25，收缩第三块、有限保留末块多数方向，160元截断、70%原预测及负荷不变；仅一天无法识别极端价格频率。',
    edits=[('np.array([0.30, 0.25, 0.30, 0.10])', 'np.array([0.25, 0.25, 0.10, 0.25])')])

record(BRANCH, WEEK, 46,
    '046：单日负荷预测低0.98MW、21小时实际较高，长期价全天低估1.36元/MWh，原策略已有校准；日前价预测高36.19元/MWh、MAE37.10，四块残差-48.07/-27.97/-26.34/-42.38，缺额1562元；日前价0.35/0.20/0.20/0.25纯块修正改为0.20日均加0.25块均值，增加共同同向信息并有限保留首尾差异，80元截断和70%原预测保留；一天不足以确认未来偏差。',
    edits=[('np.repeat(np.array([0.35, 0.20, 0.20, 0.25]), 6)[None, :] * db', '0.20 * dr.mean(axis=1, keepdims=True) + 0.25 * db')])

record(BRANCH, WEEK, 47,
    '047：单日负荷净低估1.10MW但MAE18.67，缺额15852元；负荷四块残差均值-2.11/11.74/9.05/-14.30、中位数-9.61/15.04/21.15/-7.59，中间两块同向较强；将负荷块系数0.50/0.30/0.50/0.10改为0.25/0.50/0.50/0.25，弱化首块并平衡中间正修正及末块负修正，40MW截断、价格处理和70%原预测保留；一天只能支持谨慎的块区分，不能以缺额直接证明修正不足。',
    edits=[('np.array([0.50, 0.30, 0.50, 0.10])', 'np.array([0.25, 0.50, 0.50, 0.25])')])

record(BRANCH, WEEK, 48,
    '048：单日负荷净预测高0.41MW、MAE3.52且块残差换号，缺额2328元，原代码已有对称负荷扰动；长期价24小时均高估，日均1.16元/MWh，四块实际减预测-1.06/-1.11/-1.22/-1.26；日前价MAE仅2.41元/MWh；在两组原负荷情景上均增加0.50倍6元截断长期价日均残差，保持80%原预测及负荷权重，不把小净负荷误差作整体方向校准；一天不能证明长期价偏差持续。',
    edits=[('    outcomes = np.maximum(np.concatenate((current[None], xp, xm)), 0.0)\n', '    td = np.clip((ha - hf)[:, :, 1], -6.0, 6.0).mean(axis=1, keepdims=True)\n    xp[:, :, 1] += 0.50 * td\n    xm[:, :, 1] += 0.50 * td\n    outcomes = np.maximum(np.concatenate((current[None], xp, xm)), 0.0)\n')])

record(BRANCH, WEEK, 49,
    '049：单日负荷预测高5.12MW但MAE22.33，块均值与中位数差异明显，缺额11081元、价差成本144356元；长期价24小时被低估1.58元/MWh，日前价MAE5.46且首末块正残差6.69/10.31较明显；从固定策略构造两组各20%的有界联合情景：负荷0.20块中心加减0.15块内扰动，长期价0.40日均、日前价0.25块均值，保留60%原预测；两段允许0与2000报价以在同一成本模型内表达部分成交，正反负荷是建模假设，一天不保证该组合收益。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -50.0, 50.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
tr = np.clip(r[:, :, 1], -6.0, 6.0)
dr = np.clip(r[:, :, 2], -30.0, 30.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
xp = np.broadcast_to(current, (len(hf), 24, 3)).copy()
xm = xp.copy()
xp[:, :, 0] += 0.20 * lb + 0.15 * (lr - lb)
xm[:, :, 0] += 0.20 * lb - 0.15 * (lr - lb)
xp[:, :, 1] += 0.40 * tr.mean(axis=1, keepdims=True)
xm[:, :, 1] += 0.40 * tr.mean(axis=1, keepdims=True)
xp[:, :, 2] += 0.25 * db
xm[:, :, 2] += 0.25 * db
return expected_two_price(current, upper, np.maximum(np.concatenate((current[None], xp, xm)), 0.0), np.r_[0.60, np.full(len(hf), 0.20 / len(hf)), np.full(len(hf), 0.20 / len(hf))], price_grid=np.array([0.0, 2000.0]))''')

record(BRANCH, WEEK, 50,
    '050：单日负荷预测高3.24MW但MAE20.71，块均值与中位数差异较大，缺额9415元；日前价实际减预测四块均值33.10/-9.58/-2.14/6.51，中位数30.07/-2.53/-4.32/10.51，首块共同正向较明显；保留负荷中位情景，将日前价块系数0.05/0.30/0.30/0.05改为0.30/0.20/0.10/0.15，增加首尾有限响应、收缩中间小幅度信号，原日均项与70%原预测不变；单日结构不能当作未来规律。',
    edits=[('np.array([0.05, 0.30, 0.30, 0.05])', 'np.array([0.30, 0.20, 0.10, 0.15])')])
