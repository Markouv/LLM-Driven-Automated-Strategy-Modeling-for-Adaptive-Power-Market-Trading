"""Kov week 04 without-attribution: 50 individually authored proposals.

Only the present one-day author packets and own deployed source are used.
No solver, backtest, candidate search, or economic re-submission is run here.
"""
from record_three_day_proposals import record

BRANCH = 'without_attribution'
WEEK = 4

record(BRANCH, WEEK, 1,
    '001：当日负荷实际/预测1.0165、DA误差MAE16.50且六小时残差为3.05/-8.45/9.20/3.32；负荷小幅低报而DA分块异号，单日不足以认定持续偏差；从已部署固定策略增加35%负荷比例校准、15%LT残差及35%DA块中心和65%小时离差联合情景，保留45%原预测权重，继续封顶价。',
    body='''r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
block = np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.35 * (ratio - 1.0)
x[:, :, 1] += 0.15 * r[:, :, 1]
x[:, :, 2] += 0.35 * block[None] + 0.65 * (r[:, :, 2] - np.median(r[:, :, 2], axis=0)[None])
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.45, np.full(len(hf), 0.55 / len(hf))])''')

record(BRANCH, WEEK, 2,
    '002：当日负荷比例0.9973、LT MAE0.99，DA MAE23.50且后18小时块残差7.30/12.21/12.37、首块-4.73；仅一天不能外推方向；从固定策略引入DA块校准45%和小时离差75%，负荷只取20%比例残差、LT取10%，留40%原预测质量以限制整体平移。',
    body='''r = ha - hf
block = np.repeat(r[:, :, 2].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.20 * (safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0)
x[:, :, 1] += 0.10 * r[:, :, 1]
x[:, :, 2] += 0.45 * block + 0.75 * (r[:, :, 2] - block)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.40, np.full(len(hf), 0.60 / len(hf))])''')

record(BRANCH, WEEK, 3,
    '003：当日DA实际减预测均值-4.38、MAE21.94，末六小时-18.50而首六小时10.06；负荷比例1.0065；仅一天不能认定下调持续。修改已部署联合情景，将DA日均系数0.10升至0.30、日内离差1.0降至0.85，负荷比例系数0.5降至0.35，使小幅中心校准与分时波动共同进入而不全量追随。',
    edits=[('1.0 + 0.5 * (safe_ratio', '1.0 + 0.35 * (safe_ratio'),
           ('0.10 * day[:, :, 2] + 1.0 * (r[:, :, 2] - day[:, :, 2])', '0.30 * day[:, :, 2] + 0.85 * (r[:, :, 2] - day[:, :, 2])')])

record(BRANCH, WEEK, 4,
    '004：当日负荷MAE1.53、LT MAE0.95，DA MAE83.42且12—17时块残差-94.40，其余块5.38/8.90/-7.58；只有单日，不能把下午偏差永久写入；从固定策略加入按运行历史估计的40%DA块中位数与75%小时中心离差，离差截于±150，负荷仅20%校准，原预测占35%。',
    body='''r = ha - hf
block = np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)
deviation = r[:, :, 2] - np.median(r[:, :, 2], axis=0)[None]
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.20 * (safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0)
x[:, :, 1] += 0.25 * r[:, :, 1]
x[:, :, 2] += 0.40 * block[None] + 0.75 * np.clip(deviation, -150.0, 150.0)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.35, np.full(len(hf), 0.65 / len(hf))])''')

record(BRANCH, WEEK, 5,
    '005：当日负荷比例0.9993、DA MAE21.51但均值仅-2.29，06—11时块-11.21；已部署策略完全由平滑/原始历史情景组成。单日不支持增加全日偏移，新增25%原预测权重，并把负荷总体系数0.65收至0.35，保留历史联合分时情景75%。',
    edits=[('base = 1.0 + 0.65 *', 'base = 1.0 + 0.35 *'),
           ('return expected_cap(current, upper, np.maximum(np.concatenate((x, y)), 0.0))',
            'return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x, y)), 0.0), np.r_[0.25, np.full(len(hf), 0.375 / len(hf)), np.full(len(hf), 0.375 / len(hf))])')])

record(BRANCH, WEEK, 6,
    '006：当日负荷比例均值1.0036但标准差0.0491，DA块残差-19.22/15.77/-15.79/-12.26；负荷日均接近中性却小时误差明显，单日不足以全量比例校准；将已部署负荷中心和样本比例都收缩到50%，DA样本由全残差改为35%日均加85%日内离差，保留原中心/样本权重。',
    edits=[('current[:, 0] * np.median(safe_ratio(ha[:, :, 0], hf[:, :, 0]), axis=0)',
            'current[:, 0] * (1.0 + 0.50 * (np.median(safe_ratio(ha[:, :, 0], hf[:, :, 0]), axis=0) - 1.0))'),
           ('x = current[None] + r',
            'x = current[None] + r\n    daily_da = r[:, :, 2].mean(axis=1, keepdims=True)\n    x[:, :, 2] = current[None, :, 2] + 0.35 * daily_da + 0.85 * (r[:, :, 2] - daily_da)'),
           ('current[None, :, 0] * safe_ratio(ha[:, :, 0], hf[:, :, 0])',
            'current[None, :, 0] * (1.0 + 0.50 * (safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0))')])

record(BRANCH, WEEK, 7,
    '007：当日DA MAE23.21而实际减预测均值-0.85，四块-10.07/-1.30/7.30/0.69；负荷比例1.0055、超额成本7397.43。成本本身不能证明校准方向；从固定策略增加低权重中性的联合残差情景，DA只取25%块均值和80%块内离差、负荷取30%比例偏差，原预测占45%，以表达小时不确定性。',
    body='''r = ha - hf
block = np.repeat(r[:, :, 2].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.30 * (safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0)
x[:, :, 1] += 0.20 * r[:, :, 1]
x[:, :, 2] += 0.25 * block + 0.80 * (r[:, :, 2] - block)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.45, np.full(len(hf), 0.55 / len(hf))])''')

record(BRANCH, WEEK, 8,
    '008：当日DA均值-0.69、MAE17.68，06—11时12.37而12—17时-21.70；负荷同两块5.02/0.69，末块-2.47。仅一天需保留分时方向而避免日均抵消；从固定策略加入50%六小时联合块残差与45%块内离差，负荷使用30%比例校准、LT15%，原预测占40%。',
    body='''r = ha - hf
blocks = np.repeat(r.reshape(len(hf), 4, 6, 3).mean(axis=2), 6, axis=1)
x = current[None] + 0.50 * blocks + 0.45 * (r - blocks)
x[:, :, 0] = current[None, :, 0] * (1.0 + 0.30 * (safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0))
x[:, :, 1] = current[None, :, 1] + 0.15 * r[:, :, 1]
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.40, np.full(len(hf), 0.60 / len(hf))])''')

record(BRANCH, WEEK, 9,
    '009：当日DA实际减预测3.24、MAE20.58，首块19.37、末块-12.65；负荷比例0.9984。已部署以日均与日内残差混合，单日不能确定长期偏移；将日均中心改为六小时块均值，取35%块中心与75%块内离差，避免首末相反信息被日均抹平，其他参数保留。',
    edits=[('daily_da = r[:, :, 2].mean(axis=1, keepdims=True)',
            'daily_da = np.repeat(r[:, :, 2].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)'),
           ('0.2 * daily_da + 0.8 * (r[:, :, 2] - daily_da)',
            '0.35 * daily_da + 0.75 * (r[:, :, 2] - daily_da)')])

record(BRANCH, WEEK, 10,
    '010：当日DA实际减预测7.91、MAE15.97，前两块11.54/27.19、后两块-1.23/-5.84；负荷比例0.9963。已有中心/尾部联合情景，单日不足以增强整体校准；将DA中心的额外0.1小时中位数替换为0.2六小时块中位数，负荷中心比例0.7降至0.5，保留尾部权重以覆盖分时反向残差。',
    edits=[('regular[:, :, 2] += 0.1 * center[None, :, 2]',
            'da_block = np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    regular[:, :, 2] += 0.2 * da_block[None]'),
           ('1.0 + 0.7 * (ratio[None] - 1.0)', '1.0 + 0.5 * (ratio[None] - 1.0)')])

record(BRANCH, WEEK, 11,
    '011：当日DA MAE27.23而日均-0.84，四块2.08/-6.25/7.52/-6.70均交替；负荷比例1.0089。仅一天更支持保留不确定性而非强块平移；在已部署谐波负荷/残差模型中将DA块中心0.6收至0.35，原预测权重由20%升至35%，保留小时残差形态和负荷结构。',
    edits=[('0.6 * block_da[None]', '0.35 * block_da[None]'),
           ('np.r_[0.2, np.full(len(hf), 0.8 / len(hf))]', 'np.r_[0.35, np.full(len(hf), 0.65 / len(hf))]')])

record(BRANCH, WEEK, 12,
    '012：当日DA实际减预测15.20、MAE31.52，四块18.04/-0.84/25.48/18.12；负荷比例0.9989、标准差0.0387。当前策略删除大部分日价差位移，单日不能确认持续但三个块同向值得部分保留；将价差日中心系数0.2升至0.45，负荷样本及锚点比例校准0.5降至0.3。',
    edits=[('spread_error - day_shift + 0.2 * np.median(day_shift)',
            'spread_error - day_shift + 0.45 * np.median(day_shift)'),
           ('1.0 + 0.5 * (safe_ratio', '1.0 + 0.3 * (safe_ratio'),
           ('1.0 + 0.5 * (load_block - 1.0)', '1.0 + 0.3 * (load_block - 1.0)')])

record(BRANCH, WEEK, 13,
    '013：当日负荷实际减预测1.75、比例1.0111，12—17时反为-2.19；DA MAE17.66、日均-2.45，首块-13.47末块6.55。只有一天；从固定策略建立部分块负荷中心与比例离差、35%DA小时中心和65%离差的联合样本，保留40%原预测，不把全天统一升量。',
    body='''r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
ratio_hour = np.median(ratio, axis=0)
ratio_block = np.repeat(np.median(ratio.reshape(len(hf), 4, 6), axis=(0, 2)), 6)
da_hour = np.median(r[:, :, 2], axis=0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.50 * (ratio_block[None] - 1.0) + 0.35 * (ratio - ratio_hour[None])
x[:, :, 1] += 0.25 * r[:, :, 1]
x[:, :, 2] += 0.35 * da_hour[None] + 0.65 * (r[:, :, 2] - da_hour[None])
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.40, np.full(len(hf), 0.60 / len(hf))])''')

record(BRANCH, WEEK, 14,
    '014：当日DA块残差-29.23/1.12/26.86/-2.06，日均-0.83会抵消块方向；负荷比例0.9907但标准差0.0492。单日证据有限；把已部署截尾价格位置中的块/全日混合从各50%改为75%/25%，负荷小时中心系数0.65降至0.45，并新增25%原预测权重，保留样本离差。',
    edits=[('location = 0.5 * np.repeat(ordered[:, trim:-trim].mean(axis=1), 6, axis=0) + 0.5 * np.median(r[:, :, 1:], axis=(0, 1))[None]',
            'location = 0.75 * np.repeat(ordered[:, trim:-trim].mean(axis=1), 6, axis=0) + 0.25 * np.median(r[:, :, 1:], axis=(0, 1))[None]'),
           ('0.65 * (median[None] - 1.0)', '0.45 * (median[None] - 1.0)'),
           ('return expected_cap(current, upper, np.maximum(x, 0.0))',
            'return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.25, np.full(len(hf), 0.75 / len(hf))])')])

record(BRANCH, WEEK, 15,
    '015：当日DA块残差8.03/-5.76/17.19/2.96、MAE18.92，负荷比例1.0081；已部署DA中心直接用每小时中位数。单日无法证明小时形状可重复；将50%DA中心由小时中位数改为六小时块中位数，保留围绕小时中位数的75%离差与35%原预测权重，降低中心的时间分辨率。',
    edits=[('da_hour = np.median(r[:, :, 2], axis=0)',
            'da_hour = np.median(r[:, :, 2], axis=0)\n    da_block = np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)'),
           ('0.5 * da_hour[None] + 0.75 *', '0.5 * da_block[None] + 0.75 *')])

record(BRANCH, WEEK, 16,
    '016：当日LT MAE0.51、均值0.17，DA MAE28.97且块残差4.99/-15.47/-8.99/6.30；负荷日均接近零。仅一天不能据此全局下调DA；把已部署regular情景的DA全局去均值改成35%块中心加80%块内残差，LT regular改为20%残差，30%原始尾部情景仍保留。',
    edits=[('regular[:, :, 1] -= r[:, :, 1].mean()',
            'regular[:, :, 1] = current[None, :, 1] + 0.20 * r[:, :, 1]'),
           ('regular[:, :, 2] -= 0.5 * r[:, :, 2].mean()',
            'da_block = np.repeat(r[:, :, 2].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    regular[:, :, 2] = current[None, :, 2] + 0.35 * da_block + 0.80 * (r[:, :, 2] - da_block)')])

record(BRANCH, WEEK, 17,
    '017：当日DA实际减预测-3.60、MAE19.93，第三块-9.33而第二块1.28；负荷比例1.0015。单日不足以扩大整体负荷修正；在已部署模型中把DA日均换为六小时块均值、中心系数0.2改0.35、离差0.8改0.7，保留40%原预测及原负荷参数。',
    edits=[('day_da = r[:, :, 2].mean(axis=1, keepdims=True)',
            'day_da = np.repeat(r[:, :, 2].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)'),
           ('0.2 * day_da + 0.8 * (r[:, :, 2] - day_da)',
            '0.35 * day_da + 0.7 * (r[:, :, 2] - day_da)')])

record(BRANCH, WEEK, 18,
    '018：当日DA前两块-6.46/-6.72、后两块12.10/8.46，负荷末块-4.56但全天比例0.9971；不能从单日认定时段偏差持续。已部署价格全残差减全局均值，改为45%块均值加75%块内离差，LT仅25%残差；原锚点权重20%升30%，使前后半日相反信息以收缩方式保留。',
    edits=[('x[:, :, 1:] += r[:, :, 1:] - 0.5 * np.mean(r[:, :, 1:], axis=(0, 1), keepdims=True)',
            'da_block = np.repeat(r[:, :, 2].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    x[:, :, 1] += 0.25 * r[:, :, 1]\n    x[:, :, 2] += 0.45 * da_block + 0.75 * (r[:, :, 2] - da_block)'),
           ('np.r_[0.2, np.full(len(hf), 0.8 / len(hf))]', 'np.r_[0.3, np.full(len(hf), 0.7 / len(hf))]')])

record(BRANCH, WEEK, 19,
    '019：当日DA均值1.35、MAE23.75，四块-15.53/21.61/-5.45/4.75；负荷比例0.9964。单日全日偏差很小且块间反向；在已部署模型中把DA中心改为六小时块均值并收缩到30%，块内离差维持75%，原预测50%权重维持，保留联合分时信息。',
    edits=[('day_da = r[:, :, 2].mean(axis=1, keepdims=True)',
            'day_da = np.repeat(r[:, :, 2].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)'),
           ('0.4 * day_da + 0.75 *', '0.30 * day_da + 0.75 *')])

record(BRANCH, WEEK, 20,
    '020：当日负荷四块实际减预测均为负、全天-1.03且比例0.9947，DA首块13.40而其余-3.33/0.85/-1.06；只有一天，不能直接持续降量或提价。由固定策略加入35%负荷比例残差、30%DA块均值与60%块内离差，LT20%，原预测保留50%。',
    body='''r = ha - hf
block = np.repeat(r[:, :, 2].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.35 * (safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0)
x[:, :, 1] += 0.20 * r[:, :, 1]
x[:, :, 2] += 0.30 * block + 0.60 * (r[:, :, 2] - block)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.50, np.full(len(hf), 0.50 / len(hf))])''')

record(BRANCH, WEEK, 21,
    '021：当日负荷四块实际减预测1.17/3.14/6.01/5.11、比例1.0241但标准差0.0507；DA四块1.39/-9.43/19.34/1.43。只有一天，保留两段报价的联合样本；把中心负荷改为小时/六小时中位比例各半并取60%校准，DA块中心0.65收至0.45，减少对单一小时和单块价格的全量依赖。',
    edits=[('center[:, 0] = current[:, 0] * (1.0 + 0.5 * (np.median(ratio, axis=0) - 1.0))',
            'load_block = np.repeat(np.median(ratio.reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    center[:, 0] = current[:, 0] * (1.0 + 0.6 * (0.5 * np.median(ratio, axis=0) + 0.5 * load_block - 1.0))'),
           ('0.65 * np.repeat(np.median(r[:, :, 2]', '0.45 * np.repeat(np.median(r[:, :, 2]')])

record(BRANCH, WEEK, 22,
    '022：当日DA实际减预测12.91，四块11.61/17.85/15.49/6.67均同向，负荷比例0.9960；单日不能推出后续普遍上移。已部署原始残差情景占80%，改为65%，平滑中心占35%，DA块中心系数0.6升至0.7，以部分保留广泛偏移同时降低单小时全残差的权重，沿用两段报价。',
    edits=[('0.6 * np.repeat(np.median(r[:, :, 2]', '0.7 * np.repeat(np.median(r[:, :, 2]'),
           ('np.r_[np.full(len(hf), 0.8 / len(hf)), 0.2]', 'np.r_[np.full(len(hf), 0.65 / len(hf)), 0.35]')])

record(BRANCH, WEEK, 23,
    '023：当日DA块残差9.22/-2.85/-24.53/3.66、MAE22.61，负荷比例0.9952；DA负偏集中第三块而不是全天。仅一天，将已部署的日均去中心改为六小时去中心，仍保留一半块均值和全部块内离差；再给原预测25%权重，维持0/2000报价网格与负荷半校准。',
    edits=[('day = r.mean(axis=1, keepdims=True)',
            'day = np.repeat(r.reshape(len(hf), 4, 6, 3).mean(axis=2), 6, axis=1)'),
           ('return expected_two_price(current, upper, np.maximum(x, 0.0), price_grid=np.array([0.0, 2000.0]))',
            'return expected_two_price(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.25, np.full(len(hf), 0.75 / len(hf))], price_grid=np.array([0.0, 2000.0]))')])

record(BRANCH, WEEK, 24,
    '024：当日负荷比例1.0029但标准差0.0429、第三块-6.38而其余块为正，DA均值-0.72；已部署对负荷样本与对数中位中心作完整比例校准。只有一天不足以认定这种幅度可迁移；将样本及小时/块混合中心均收缩至50%比例偏差，保留价格联合残差、两段报价及原权重。',
    edits=[('x[:, :, 0] = current[None, :, 0] * ratio',
            'x[:, :, 0] = current[None, :, 0] * (1.0 + 0.5 * (ratio - 1.0))'),
           ('center[:, 0] *= 0.5 * hour_ratio + 0.5 * block_ratio',
            'center[:, 0] *= 1.0 + 0.5 * (0.5 * hour_ratio + 0.5 * block_ratio - 1.0)')])

record(BRANCH, WEEK, 25,
    '025：当日DA首块-14.57、其余12.17/9.73/14.49，LT MAE0.80；现价差中心谐波与块各半。单日不支持让周期平滑强行连接首末块；将价差中心改为25%谐波、75%块位置，并加入25%原预测权重，保留75%联合样本与两段报价，限制一次块形状的影响。',
    edits=[('loc = 0.5 * harmonic + 0.5 * block_location', 'loc = 0.25 * harmonic + 0.75 * block_location'),
           ('return expected_two_price(current, upper, np.maximum(x, 0.0))',
            'return expected_two_price(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.25, np.full(len(hf), 0.75 / len(hf))])')])

record(BRANCH, WEEK, 26,
    '026：当日LT四块残差1.08/0.24/2.06/1.35均正，DA前三块2.27/-0.87/-1.19而末块-19.90，负荷比例0.9976。仅一天不确认持续；在已部署稳健情景中心中保留LT原汇总方式，仅把DA中心改为25%全日、75%块中位数，并将尾部负荷全比例校准降为50%，报价网格与情景权重保留。',
    edits=[('center = 0.5 * pooled[None] + 0.5 * block_center',
            'center = 0.5 * pooled[None] + 0.5 * block_center\n    center[:, 2] = 0.25 * pooled[2] + 0.75 * block_center[:, 2]'),
           ('tail[:, :, 0] = load', 'tail[:, :, 0] = 0.5 * current[None, :, 0] + 0.5 * load')])

record(BRANCH, WEEK, 27,
    '027：当日负荷四块实际减预测-3.95/-0.02/-5.64/-0.61，比例0.9871；DA块14.39/-13.61/3.88/-16.61交替。单日不能据此持续降量；在已部署两段联合模型中把负荷改为50%块均值加25%块内离差，并给原中性锚点加入30%块负荷中心，使低频负荷信息进入而减少单小时噪声。',
    edits=[('x[:, :, 0] = current[None, :, 0] + 0.4 * r[:, :, 0]',
            'x[:, :, 0] = current[None, :, 0] + 0.50 * smooth[:, :, 0] + 0.25 * (r[:, :, 0] - smooth[:, :, 0])'),
           ('neutral = current.copy()',
            'neutral = current.copy()\n    neutral[:, 0] += 0.30 * np.median(smooth[:, :, 0], axis=0)')])

record(BRANCH, WEEK, 28,
    '028：当日负荷比例均值0.9966、标准差0.0519，首块+4.98随后-4.42/-1.18/-3.87；DA均值-4.08、MAE18.02。已部署负荷已有块收缩，但价格使用全残差且无原预测锚点；仅一天，增加30%原预测、70%原联合样本，DA样本改为40%块均值加80%块内离差，保留原负荷与两段价格自由度。',
    edits=[('x = current[None] + r',
            'x = current[None] + r\n    da_block = np.repeat(r[:, :, 2].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    x[:, :, 2] = current[None, :, 2] + 0.40 * da_block + 0.80 * (r[:, :, 2] - da_block)'),
           ('return expected_two_price(current, upper, np.maximum(x, 0.0))',
            'return expected_two_price(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.30, np.full(len(hf), 0.70 / len(hf))])')])

record(BRANCH, WEEK, 29,
    '029：当日DA首/末块23.31/-32.69、中间-6.65/8.71，均值仅-1.83；负荷比例0.9959。单日大幅首末反向不宜全日平移；在已部署小时中心半校准中，将DA改成45%块中位中心加85%小时中心离差，并留25%原预测权重，保留原负荷结构和0/2000两段网格。',
    edits=[('x = current[None] + r - 0.5 * center[None]',
            'x = current[None] + r - 0.5 * center[None]\n    da_block = np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    x[:, :, 2] = current[None, :, 2] + 0.45 * da_block[None] + 0.85 * (r[:, :, 2] - center[None, :, 2])'),
           ('return expected_two_price(current, upper, np.maximum(x, 0.0), price_grid=np.array([0.0, 2000.0]))',
            'return expected_two_price(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.25, np.full(len(hf), 0.75 / len(hf))], price_grid=np.array([0.0, 2000.0]))')])

record(BRANCH, WEEK, 30,
    '030：当日负荷前两块3.30/3.03而第三块-3.80、末块0.12，DA第三块16.32末块-7.10、前两块约0.92；仅一天无法支持统一日均修正。将已部署DA减半日均改为40%块均值加80%块内离差；负荷块中心0.6收至0.45，维持原分时离差系数及0/2000报价网格。',
    edits=[('x[:, :, 2] -= 0.5 * r[:, :, 2].mean(axis=1, keepdims=True)',
            'da_block = np.repeat(r[:, :, 2].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    x[:, :, 2] = current[None, :, 2] + 0.40 * da_block + 0.80 * (r[:, :, 2] - da_block)'),
           ('0.6 * (location[None] - 1.0)', '0.45 * (location[None] - 1.0)')])

record(BRANCH, WEEK, 31,
    '031：当日DA四块实际减预测-23.98/1.58/-22.74/15.52，MAE19.50；负荷比例1.0097。只有一天不能确认逐小时形状或把负价差方向外推；在已部署正反离差模型中，将DA中心由小时中位数改为70%六小时块中位数与30%小时中位数，保留原60%校准强度、样本权重和两端价格网格。',
    edits=[('center = np.median(r, axis=0)',
            'center = np.median(r, axis=0)\n    da_block = np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    center[:, 2] = 0.70 * da_block + 0.30 * center[:, 2]')])

record(BRANCH, WEEK, 32,
    '032：当日DA块残差12.79/7.86/3.98/0.76均正，负荷首块6.02、次块-2.02且比例标准差0.0435。仅一天，DA广泛同向只作部分中心保留；将已部署DA锚点块校准0.5升0.65，负荷锚点与样本比例系数0.65降0.45，保持70%联合残差样本与两段报价。',
    edits=[('anchor[:, 2] = current[:, 2] + 0.5 * np.repeat', 'anchor[:, 2] = current[:, 2] + 0.65 * np.repeat'),
           ('0.65 * (np.median(ratio, axis=0) - 1.0)', '0.45 * (np.median(ratio, axis=0) - 1.0)'),
           ('0.65 * (ratio - 1.0)', '0.45 * (ratio - 1.0)')])

record(BRANCH, WEEK, 33,
    '033：当日负荷比例1.00016、LT偏差近零，DA四块16.63/7.29/-14.54/27.83且MAE26.35；已有DA块中心可表达反向第三块。单日不能验证全局负荷回归系数；将负荷回归中心的50%缩为25%，保留比例离差，并加入25%原预测权重，原联合价格情景占75%。',
    edits=[('0.5 + 0.5 * scale + 0.5 *', '0.75 + 0.25 * scale + 0.5 *'),
           ('return expected_two_price(current, upper, np.maximum(x, 0.0))',
            'return expected_two_price(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.25, np.full(len(hf), 0.75 / len(hf))])')])

record(BRANCH, WEEK, 34,
    '034：当日负荷比例1.0105但第三块+5.66、第二块-1.80，DA MAE25.62而四块均值仅7.94/-0.06/2.08/2.68；单日均值不能代表高频误差。将已部署完整负荷混合中心收至55%，DA改为30%小时中位中心加85%离差，保留20%原预测及两段报价，让情景主要表达分时不确定性。',
    edits=[('x = current[None] + r',
            'x = current[None] + r\n    da_hour = np.median(r[:, :, 2], axis=0)\n    x[:, :, 2] = current[None, :, 2] + 0.30 * da_hour[None] + 0.85 * (r[:, :, 2] - da_hour[None])'),
           ('load_center[None] + 0.5 * (ratio - median[None])',
            '1.0 + 0.55 * (load_center[None] - 1.0) + 0.5 * (ratio - median[None])')])

record(BRANCH, WEEK, 35,
    '035：当日DA四块-17.23/4.29/-16.60/15.23、MAE27.53，负荷首块-5.15但后两块小正；只一天不能确认低秩方向。保留已部署SVD联合离差，DA中心由50%小时中位数改为35%块中位数；regular负荷中心由50%小时改为40%块中位数，30%完整尾部仍保留。',
    edits=[('regular[:, :, 0] = current[None, :, 0] + 0.5 * center[None, :, 0] + 0.7 * (r[:, :, 0] - center[None, :, 0])',
            'block_center = np.repeat(np.median(r.reshape(len(hf), 4, 6, 3), axis=(0, 2)), 6, axis=0)\n    regular[:, :, 2] += 0.35 * block_center[None, :, 2] - 0.5 * center[None, :, 2]\n    regular[:, :, 0] = current[None, :, 0] + 0.4 * block_center[None, :, 0] + 0.7 * (r[:, :, 0] - center[None, :, 0])')])

record(BRANCH, WEEK, 36,
    '036：当日DA均值0.009几乎抵消，但前两块19.78/5.12、后两块-8.96/-15.91；负荷比例0.99995。单日不足以保留完整小时修正；已部署DA日均去除改为45%六小时块均值加75%块内离差，负荷样本比例0.6降0.4，原锚点权重15%升30%，保留两段报价。',
    edits=[('x[:, :, 2] -= 0.5 * r[:, :, 2].mean(axis=1, keepdims=True)',
            'da_block = np.repeat(r[:, :, 2].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    x[:, :, 2] = current[None, :, 2] + 0.45 * da_block + 0.75 * (r[:, :, 2] - da_block)'),
           ('0.6 * (ratio - 1.0)', '0.4 * (ratio - 1.0)'),
           ('np.r_[np.full(len(hf), 0.85 / len(hf)), 0.15]', 'np.r_[np.full(len(hf), 0.70 / len(hf)), 0.30]')])

record(BRANCH, WEEK, 37,
    '037：当日DA第三块-14.29、第四块8.85，日均-1.92、MAE22.75；负荷比例0.9966。已部署DA位置是小时均值/中位数各35%，单日不能证明小时中心稳定；改为40%六小时块中位数加20%小时中位数，新增25%原预测，保留小时残差与0/2000两段网格。',
    edits=[('location[:, 2] = 0.35 * median[:, 2] + 0.35 * mean[:, 2]',
            'da_block = np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    location[:, 2] = 0.40 * da_block + 0.20 * median[:, 2]'),
           ('return expected_two_price(current, upper, np.maximum(x, 0.0), price_grid=np.array([0.0, 2000.0]))',
            'return expected_two_price(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.25, np.full(len(hf), 0.75 / len(hf))], price_grid=np.array([0.0, 2000.0]))')])

record(BRANCH, WEEK, 38,
    '038：当日DA第二块-27.35、末块-6.38，其余0.17/0.81，均值-8.19；LT MAE1.00，负荷比例1.0070。仅一天不宜把小时全中位偏差固化；把已部署价格锚点中DA改为55%六小时块中位数、LT改为35%小时中位数，锚点权重30%升40%，保留60%完整联合残差与原负荷校准。',
    edits=[('anchor[:, 1:] += np.median(r[:, :, 1:], axis=0)',
            'anchor[:, 1] += 0.35 * np.median(r[:, :, 1], axis=0)\n    anchor[:, 2] += 0.55 * np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)'),
           ('np.r_[0.3, np.full(len(hf), 0.7 / len(hf))]', 'np.r_[0.4, np.full(len(hf), 0.6 / len(hf))]')])

record(BRANCH, WEEK, 39,
    '039：当日负荷比例1.0026、DA均值0.37且块均值-3.66/-0.43/5.09/0.46，LT第二块1.98末块-1.02；小日均不代表没有小时误差。仅一天，保留已部署价格去均值情景，把负荷比例离差从100%降60%，并加入30%原预测权重；继续使用内部LT阈值两段报价。',
    edits=[('0.5 * (median[None] - 1.0) + ratio - median[None]',
            '0.5 * (median[None] - 1.0) + 0.60 * (ratio - median[None])'),
           ('return expected_two_price(current, upper, np.maximum(x, 0.0))',
            'return expected_two_price(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.30, np.full(len(hf), 0.70 / len(hf))])')])

record(BRANCH, WEEK, 40,
    '040：当日DA MAE3.92、均值-0.68，LT MAE0.76；负荷比例0.9991但标准差0.0358。单日价格精度高不能保证未来，保留价格样本而收缩其幅度；把DA样本残差降至40%、锚点块残差由50%降25%，负荷样本及锚点完整块比例均改为40%校准，保留50%比例离差和原两段报价。',
    edits=[('x = current[None] + r',
            'x = current[None] + r\n    x[:, :, 2] = current[None, :, 2] + 0.40 * r[:, :, 2]'),
           ('sample_block[None] + 0.5 * (ratio - np.median(ratio, axis=0)[None])',
            '1.0 + 0.40 * (sample_block[None] - 1.0) + 0.5 * (ratio - np.median(ratio, axis=0)[None])'),
           ('anchor[:, 2] = current[:, 2] + 0.5 * np.repeat', 'anchor[:, 2] = current[:, 2] + 0.25 * np.repeat'),
           ('anchor[:, 0] = current[:, 0] * np.repeat(load_block, 6)',
            'anchor[:, 0] = current[:, 0] * (1.0 + 0.40 * (np.repeat(load_block, 6) - 1.0))')])

record(BRANCH, WEEK, 41,
    '041：当日DA两中间块15.82/13.15，首末块1.26/-0.95，负荷比例1.0080但标准差0.0427；仅一天不能认定逐小时中心。保留已部署基于运行历史的均值收缩，DA位置改为25%收缩小时均值加50%块中位数，并加入20%原预测权重，保留80%联合离差及0/2000报价。',
    edits=[('location[:, 0] += 0.1 * block_location[:, 0]',
            'location[:, 0] += 0.1 * block_location[:, 0]\n    location[:, 2] = 0.25 * shrink[:, 2] * mean[:, 2] + 0.50 * block_location[:, 2]'),
           ('return expected_two_price(current, upper, np.maximum(x, 0.0), price_grid=np.array([0.0, 2000.0]))',
            'return expected_two_price(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.20, np.full(len(hf), 0.80 / len(hf))], price_grid=np.array([0.0, 2000.0]))')])

record(BRANCH, WEEK, 42,
    '042：当日DA均值0.24、MAE18.90，首块9.51第三块-8.51；负荷比例1.0024、LT均值-0.08。已部署价格块位置全量进入，只有一天不足以支持完整平移；将LT/DA块中心系数分别收至40%/45%，保留日间块离差35%和块内残差80%，新增20%原预测权重。',
    edits=[('x[:, :, 1:] += loc[None] + 0.35 *',
            'x[:, :, 1:] += loc[None] * np.array([0.40, 0.45]) + 0.35 *'),
           ('return expected_two_price(current, upper, np.maximum(x, 0.0))',
            'return expected_two_price(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.20, np.full(len(hf), 0.80 / len(hf))])')])

record(BRANCH, WEEK, 43,
    '043：当日负荷前两块1.52/0.31，后两块-4.34/-3.28，比例0.9939；DA块也有正负反向。单日不宜用负荷全日中位数替代各时段；将已部署加法负荷中心改为50%块中位数加25%全日中位数，乘法分支改成50%比例偏差，保留两分支等权和价格模型。',
    edits=[('load_add = current[None, :, 0] + np.median(r[:, :, 0]) + 0.5 * (r[:, :, 0] - np.median(r[:, :, 0], axis=0)[None])',
            'load_block = np.repeat(np.median(r[:, :, 0].reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    load_add = current[None, :, 0] + 0.50 * load_block[None] + 0.25 * np.median(r[:, :, 0]) + 0.5 * (r[:, :, 0] - np.median(r[:, :, 0], axis=0)[None])'),
           ('load_mul = current[None, :, 0] * ratio',
            'load_mul = current[None, :, 0] * (1.0 + 0.50 * (ratio - 1.0))')])

record(BRANCH, WEEK, 44,
    '044：当日LT四块实际减预测-1.61/-1.08/-1.41/-1.10、MAE1.36，DA四块3.47/1.43/1.39/-0.88且MAE17.03；只有单日，LT块内同向不能视为跨日规律。保留LT中心结构，DA中心仅取原price_location的40%，仍保留75%日内离差；负荷比例离差0.65收至0.45，以免日均0.9923引导全量小时调整。',
    edits=[('0.65 * (ratio - hour[None])', '0.45 * (ratio - hour[None])'),
           ('x[:, :, 1:] += price_location + 0.75 * (r[:, :, 1:] - day_center)',
            'x[:, :, 1:] += price_location * np.array([1.0, 0.40]) + 0.75 * (r[:, :, 1:] - day_center)')])

record(BRANCH, WEEK, 45,
    '045：当日负荷比例1.0057，第二块-3.28而后两块4.48/2.58；DA中间两块-14.90/-23.12、首末近零。已部署DA已有块位置，单日不支持负荷75%小时中心；把负荷位置改成50%校准的小时/块中位数各半，另加20%原预测权重，保留DA联合形态与原价格网格。',
    edits=[('location = 1.0 + 0.75 * (median - 1.0)',
            'load_block = np.repeat(np.median(ratio.reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    location = 1.0 + 0.50 * (0.5 * median + 0.5 * load_block - 1.0)'),
           ('return expected_two_price(current, upper, np.maximum(x, 0.0), price_grid=np.array([0.0, 2000.0]))',
            'return expected_two_price(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.20, np.full(len(hf), 0.80 / len(hf))], price_grid=np.array([0.0, 2000.0]))')])

record(BRANCH, WEEK, 46,
    '046：当日负荷比例1.0199、标准差0.0604，块残差-2.86/2.08/4.16/9.21；DA首块22.79随后7.89/-5.43/-0.27。仅一天不宜全量复制负荷变化；已部署raw负荷从完整比例降70%，regular块中心降65%，regular/raw权重从40/60改60/40，保留价格平滑与联合原始尾部。',
    edits=[('raw[:, :, 0] = current[None, :, 0] * ratio',
            'raw[:, :, 0] = current[None, :, 0] * (1.0 + 0.70 * (ratio - 1.0))'),
           ('load_block[None] + 0.5 * (ratio - np.median(ratio, axis=0)[None])',
            '1.0 + 0.65 * (load_block[None] - 1.0) + 0.5 * (ratio - np.median(ratio, axis=0)[None])'),
           ('np.r_[np.full(len(hf), 0.4 / len(hf)), np.full(len(hf), 0.6 / len(hf))]',
            'np.r_[np.full(len(hf), 0.6 / len(hf)), np.full(len(hf), 0.4 / len(hf))]')])

record(BRANCH, WEEK, 47,
    '047：当日负荷实际减预测-22.45、比例0.8992，四块-20.20/-35.36/-12.87/-21.37；LT各块负、DA各块正且均值11.52。仅一天不能认定持续，但全日负荷过报明确；将已部署regular负荷中心由小时/全日各半改为块/全日各半，中心系数0.6升0.8、小时离差0.75降0.6，DA中心由80%全日改为60%全日加20%块中位数，保留25%完整联合尾部。',
    edits=[('load_location = 0.5 * center[:, 0] + 0.5 * np.median(r[:, :, 0])',
            'load_block = np.repeat(np.median(r[:, :, 0].reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    load_location = 0.5 * load_block + 0.5 * np.median(r[:, :, 0])'),
           ('0.6 * load_location[None] + 0.75 * (r[:, :, 0] - center[None, :, 0])',
            '0.8 * load_location[None] + 0.60 * (r[:, :, 0] - center[None, :, 0])'),
           ('regular[:, :, 2] = current[None, :, 2] + 0.8 * np.median(r[:, :, 2]) + (z * joint_shrink * scale)[:, :, 2]',
            'da_block = np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    regular[:, :, 2] = current[None, :, 2] + 0.6 * np.median(r[:, :, 2]) + 0.2 * da_block[None] + (z * joint_shrink * scale)[:, :, 2]')])

record(BRANCH, WEEK, 48,
    '048：当日DA四块实际减预测6.34/2.60/8.81/21.44均正，负荷比例0.9946、MAE3.41；仅一天不能确定后续增价。保留已部署原预测锚点20%，把平滑中心权重20%升30%、完整样本60%降50%，DA中心额外加入15%块中位数使其总系数65%，LT中心仍50%。',
    edits=[('anchor = current.copy()',
            'center[:, 2] += 0.15 * np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    anchor = current.copy()'),
           ('np.r_[0.2, 0.2, np.full(len(hf), 0.6 / len(hf))]',
            'np.r_[0.2, 0.3, np.full(len(hf), 0.5 / len(hf))]')])

record(BRANCH, WEEK, 49,
    '049：当日负荷比例1.0017、LT MAE0.68，DA前两块16.15/15.43、第三块2.28末块-11.91；单日均值不足以解释反向末块。保留已部署按价差的双侧压力情景，但负荷完整比例改50%；基础DA改为45%块均值加80%块内离差，压力样本从该联合情景中取，原预测权重10%升20%、基础权重80%降70%。',
    edits=[('x[:, :, 0] = current[None, :, 0] * ratio',
            'x[:, :, 0] = current[None, :, 0] * (1.0 + 0.50 * (ratio - 1.0))\n    da_block = np.repeat(r[:, :, 2].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    x[:, :, 2] = current[None, :, 2] + 0.45 * da_block + 0.80 * (r[:, :, 2] - da_block)'),
           ('np.r_[np.full(len(hf), 0.8 / len(hf)), 0.05, 0.05, 0.1]',
            'np.r_[np.full(len(hf), 0.7 / len(hf)), 0.05, 0.05, 0.2]')])

record(BRANCH, WEEK, 50,
    '050：当日负荷四块实际减预测0.45/2.24/5.24/0.43、比例1.0126，DA MAE23.90但均值-2.27，首块-11.95而其他块较小。单日全块低报仅支持部分校准；将已部署完整块负荷比例收为65%，比例离差0.65收为0.5，并新增20%原预测权重，保留DA小时/块混合中心及两段报价。',
    edits=[('load_center[None] + 0.65 * (ratio - np.median(ratio, axis=0)[None])',
            '1.0 + 0.65 * (load_center[None] - 1.0) + 0.50 * (ratio - np.median(ratio, axis=0)[None])'),
           ('return expected_two_price(current, upper, np.maximum(x, 0.0))',
            'return expected_two_price(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.20, np.full(len(hf), 0.80 / len(hf))])')])
