"""Week 26 without-attribution proposals, individually authored from one-day packets."""
from record_three_day_proposals import record

BRANCH = 'without_attribution'
WEEK = 26
LIMIT = '；仅观察目标历史1天，不能推断跨日延续；部署时校准仍仅取求解日前7天，本次不求解或回测。'

record(BRANCH, WEEK, 1,
    '001：日前价实际减预测四块为-24.51、-6.82、-25.91、-102.18，小时误差标准差175.89；保留既有分块修正，将块内小时残差系数0.05降至0.02，减少单小时噪声传入；负荷修正及65%原预测权重保留。' + LIMIT,
    edits=[('0.05 * (dr - db)', '0.02 * (dr - db)')])

record(BRANCH, WEEK, 2,
    '002：实际负荷较预测均值高18.84MW，四块均正且负荷比均值1.1521，小时比值标准差0.2356；原策略只修正日前价，新增截于0.80—1.30的负荷比，以0.25日均与0.15分块修正联合负荷情景，原预测仍占70%，避免将一天偏差全量外推。' + LIMIT,
    edits=[('    x[:, :, 2] += 0.50 * dd + 0.10 * (db - dd)',
            '    ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.80, 1.30)\n    ld = ratio.mean(axis=1, keepdims=True)\n    lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    x[:, :, 0] *= 1.0 + 0.25 * (ld - 1.0) + 0.15 * (lb - 1.0)\n    x[:, :, 2] += 0.50 * dd + 0.10 * (db - dd)')])

record(BRANCH, WEEK, 3,
    '003：实际减预测负荷四块为-4.69、-7.43、-10.70、-13.71MW，超量成本112730.73元，但小时负荷误差标准差24.43；将原分块差异系数替换为0.40日均加0.15分块负荷残差，保留0.02块内项，以同向日内证据平滑局部修正，不能由超量成本认定因果。' + LIMIT,
    edits=[('np.repeat(np.array([0.55, 0.25, 0.55, 0.50]), 6)[None, :] * lb + 0.02 * (lr - lb)',
            '0.40 * lr.mean(axis=1, keepdims=True) + 0.15 * lb + 0.02 * (lr - lb)')])

record(BRANCH, WEEK, 4,
    '004：实际负荷较预测均值高2.23MW，四块为2.28、1.35、4.78、0.52，负荷MAE仅4.04；从已部署固定策略增加小幅负荷情景：残差截于±10MW、0.25日均加0.15分块，80%原预测锚定；日前价四块异号，暂不外推价格块形状。' + LIMIT,
    body='''lr = np.clip((ha - hf)[:, :, 0], -10.0, 10.0)
ld = lr.mean(axis=1, keepdims=True)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.25 * ld + 0.15 * lb
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 5,
    '005：中长期价实际减预测均值2.08元/MWh，四块均正；负荷MAE0.65MW、日前价日均残差-0.28，缺乏全日负荷或日前价偏移依据；从固定策略新增±5元截尾的中长期价日均残差40%修正，情景仅占20%，保留原预测80%。' + LIMIT,
    body='''tr = np.clip((ha - hf)[:, :, 1], -5.0, 5.0)
td = tr.mean(axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.40 * td
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 6,
    '006：日前价实际减预测首块-109.00元/MWh，后三块23.22、10.74、16.59，小时误差标准差145.01；将既有统一0.50分块系数改为[0.50,0.25,0.25,0.25]，保留首块幅度并减弱其余块的小信号，原预测70%及中长期价日均修正不变。' + LIMIT,
    edits=[('    x[:, :, 2] += 0.50 * db',
            '    x[:, :, 2] += np.repeat(np.array([0.50, 0.25, 0.25, 0.25]), 6)[None, :] * db')])

record(BRANCH, WEEK, 7,
    '007：中长期价实际减预测均值0.059元/MWh而MAE1.82、四块异号；负荷四块同为负，负荷比0.9334；保留负荷与日前价机制，将0.15逐小时中长期残差改为0.10日均残差，降低缺乏日内方向证据的小时价格扰动。' + LIMIT,
    edits=[('    x[:, :, 1] += 0.15 * r[:, :, 1]',
            '    x[:, :, 1] += 0.10 * r[:, :, 1].mean(axis=1, keepdims=True)')])

record(BRANCH, WEEK, 8,
    '008：负荷实际减预测四块约-13.49、-16.39、-14.08、-14.45MW，负荷比0.9249且标准差0.0227；日前价四块均约+31至+36；将负荷0.70分块加0.03小时项改为0.60日均加0.10分块比值，保持总修正量级并平滑日内噪声，保留原日前价日均修正。' + LIMIT,
    edits=[('1.0 + 0.70 * (lb - 1.0) + 0.03 * (ratio - lb)',
            '1.0 + 0.60 * (ratio.mean(axis=1, keepdims=True) - 1.0) + 0.10 * (lb - 1.0)')])

record(BRANCH, WEEK, 9,
    '009：中长期价实际减预测均值2.76元/MWh，四块为3.54、2.25、2.19、3.04；负荷日均残差-0.29MW、日前价MAE4.79；保留原负荷机制，新增截于±6元的中长期价日均残差35%修正，仍仅给予历史情景20%权重。' + LIMIT,
    edits=[('    return expected_cap(current, upper,',
            '    tr = np.clip((ha - hf)[:, :, 1], -6.0, 6.0)\n    x[:, :, 1] += 0.35 * tr.mean(axis=1, keepdims=True)\n    return expected_cap(current, upper,')])

record(BRANCH, WEEK, 10,
    '010：日前价实际减预测四块均负（-60.52、-35.95、-96.59、-31.18），但小时MAE146.88、标准差176.22；保留分块修正，将0.04块内小时残差项移除，减少尖峰影响；负荷MAE仅1.31，继续原小幅负荷修正。' + LIMIT,
    edits=[(' + 0.04 * (dr - db)', '')])

record(BRANCH, WEEK, 11,
    '011：日前价实际减预测均值39.51元/MWh、MAE40.30，四块51.28、34.69、35.66、36.41同向；负荷日均仅0.72但MAE19.64，继续原分块负荷模型；将日前价截尾日均修正系数0.40升至0.55，原预测仍占75%，只作部分价格校准。' + LIMIT,
    edits=[('    x[:, :, 2] += 0.40 * dd', '    x[:, :, 2] += 0.55 * dd')])

record(BRANCH, WEEK, 12,
    '012：负荷实际减预测均值13.61MW且MAE同为13.61，四块10.91、16.33、15.01、12.20均正；日前价四块同正、误差标准差4.31；保留价格机制，将负荷截尾日均修正0.50升至0.65，历史情景仍仅30%，不将单日同向误差全量外推。' + LIMIT,
    edits=[('    x[:, :, 0] += 0.50 * ld', '    x[:, :, 0] += 0.65 * ld')])

record(BRANCH, WEEK, 13,
    '013：日前价实际减预测四块-14.71、22.98、-39.45、-88.06，小时标准差212.80；将分块修正[0.45,0.55,0.30,0.20]改为[0.25,0.20,0.35,0.45]，减弱前两块小均值、增强当日较明显的后两块负偏差，同时保留65%原预测锚；未认为该时段形状会跨日持续。' + LIMIT,
    edits=[('np.array([0.45, 0.55, 0.30, 0.20])', 'np.array([0.25, 0.20, 0.35, 0.45])')])

record(BRANCH, WEEK, 14,
    '014：负荷实际减预测均值-3.38MW且MAE3.38，四块均为约-3至-4MW，负荷比0.9814、标准差0.0059；中长期价也有同向偏差但日前价块间异号；保留价格模型，将负荷日均比例修正从0.55增至0.65，仍仅25%历史权重，进行有限量的负荷下调。' + LIMIT,
    edits=[('1.0 + 0.55 * (ld - 1.0)', '1.0 + 0.65 * (ld - 1.0)')])

record(BRANCH, WEEK, 15,
    '015：负荷日均实际减预测0.33MW、日前价-0.02元/MWh，未见明显整体偏移；中长期价四块-1.19、-0.05、-2.06、-1.05，但小时标准差1.72；从固定策略仅增加中长期价日均残差25%修正，先截于±4元、历史权重15%，避免把很小的单日价格信号强校准。' + LIMIT,
    body='''tr = np.clip((ha - hf)[:, :, 1], -4.0, 4.0)
td = tr.mean(axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.25 * td
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.85, np.full(len(hf), 0.15 / len(hf))])''')

record(BRANCH, WEEK, 16,
    '016：负荷实际比预测高15.50MW且小时标准差1.54，保留原日中位数比例校准；日前价四块-122.14、-133.55、0.41、-91.46，小时标准差212.14；将统一0.35分块系数改为[0.35,0.35,0.10,0.30]，减弱缺乏块均偏移的第三块并轻降晚块幅度，避免全时段同等强度。' + LIMIT,
    edits=[('    x[:, :, 2] += 0.35 * db + 0.01 * (dr - db)',
            '    x[:, :, 2] += np.repeat(np.array([0.35, 0.35, 0.10, 0.30]), 6)[None, :] * db + 0.01 * (dr - db)')])

record(BRANCH, WEEK, 17,
    '017：负荷实际减预测四块-0.76、-14.68、6.77、-34.20MW，小时标准差33.98；当日超量成本199936.34元只能作为风险量级参考；将负荷块系数[0.20,0.35,0.60,0.55]改为[0.15,0.40,0.25,0.60]，减弱首块及较小的午后正修正，适度增强晚块负修正，历史权重仍40%。' + LIMIT,
    edits=[('np.array([0.20, 0.35, 0.60, 0.55])', 'np.array([0.15, 0.40, 0.25, 0.60])')])

record(BRANCH, WEEK, 18,
    '018：日前价实际减预测四块45.39、68.13、40.84、-80.96，日均18.35会掩盖晚块反向，小时标准差211.34；中长期价四块均正、均值1.34，负荷MAE0.86；从固定策略增加联合价格情景：日前残差截±250后25%分块修正、中长期残差截±5后25%日均修正，原预测占80%。' + LIMIT,
    body='''r = ha - hf
dr = np.clip(r[:, :, 2], -250.0, 250.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
td = np.clip(r[:, :, 1], -5.0, 5.0).mean(axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.25 * td
x[:, :, 2] += 0.25 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 19,
    '019：负荷实际减预测四块-4.07、11.21、25.39、7.57MW，负荷比标准差0.2991；中长期价四块均正、日均2.42，日前价MAE仅3.64；从固定策略新增25%的加性负荷分块残差（截±40MW）及30%的中长期价截尾日均修正，避免波动较大的负荷比校准，原预测占80%。' + LIMIT,
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -40.0, 40.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
td = np.clip(r[:, :, 1], -6.0, 6.0).mean(axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.25 * lb
x[:, :, 1] += 0.30 * td
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 20,
    '020：中长期价实际减预测四块均正、日均1.33；日前价四块均负、日均-5.97但MAE19.45；负荷块间异号且MAE15.03；从固定策略增加小幅联合日均价格修正，中长期残差截±5后乘0.35、日前截±60后乘0.25，历史情景仅20%，本次不扩张负荷校准。' + LIMIT,
    body='''r = ha - hf
td = np.clip(r[:, :, 1], -5.0, 5.0).mean(axis=1, keepdims=True)
dd = np.clip(r[:, :, 2], -60.0, 60.0).mean(axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.35 * td
x[:, :, 2] += 0.25 * dd
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 21,
    '021：负荷实际减预测日均0.93MW、MAE22.70，四块-8.35、6.97、-0.92、6.03，块均方向不一；超量成本83229.89元不构成校准因果证据；将历史情景负荷块系数[0.60,0.60,0.55,0.65]减为[0.35,0.35,0.20,0.35]、中心负荷强度0.50降为0.35，保留两段报价与价格情景。' + LIMIT,
    edits=[('np.array([0.60, 0.60, 0.55, 0.65])', 'np.array([0.35, 0.35, 0.20, 0.35])'),
           ('0.50 * (0.05 * np.median(lr, axis=0) + 0.95 * load_block)',
            '0.35 * (0.05 * np.median(lr, axis=0) + 0.95 * load_block)')])

record(BRANCH, WEEK, 22,
    '022：日前价实际减预测四块约-32至-37元/MWh、标准差4.70，保留原日中位数价格修正；中长期价日均-0.92而MAE2.38、标准差2.86，块间差异较大；将中长期价逐小时0.35残差改为0.25日中位数，中心情景亦改为0.25整体中位数，减弱小均值对应的小时报价阈值扰动。' + LIMIT,
    edits=[('current[None, :, 1] + 0.35 * r[:, :, 1]',
            'current[None, :, 1] + 0.25 * np.median(r[:, :, 1], axis=1, keepdims=True)'),
           ('current[:, 1] + 0.35 * np.median(r[:, :, 1], axis=0)',
            'current[:, 1] + 0.25 * np.median(r[:, :, 1])')])

record(BRANCH, WEEK, 23,
    '023：日前价实际减预测四块32.80、37.99、21.82、27.56，同为正，小时标准差36.30；将0.85分块修正改为0.65日均加0.20分块，块内小时项0.05降至0.02，以日内共同偏移为主，保留原负荷、中长期价及两段报价机制。' + LIMIT,
    edits=[('0.85 * db + 0.05 * (r[:, :, 2] - db)',
            '0.65 * r[:, :, 2].mean(axis=1, keepdims=True) + 0.20 * db + 0.02 * (r[:, :, 2] - db)')])

record(BRANCH, WEEK, 24,
    '024：负荷实际减预测四块2.80、3.17、3.71、3.69MW，日均3.34、标准差1.15；中长期价四块正而日前价块间为5.25、147.89、-8.92、-95.84；从固定策略增加40%截尾负荷日均与30%截尾中长期价日均校准，历史情景25%，不从异号大幅日前价偏差推出全日位移。' + LIMIT,
    body='''r = ha - hf
ld = np.clip(r[:, :, 0], -10.0, 10.0).mean(axis=1, keepdims=True)
td = np.clip(r[:, :, 1], -5.0, 5.0).mean(axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.40 * ld
x[:, :, 1] += 0.30 * td
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 25,
    '025：中长期价实际减预测四块均负、日前价四块21.16、28.37、29.44、27.06均正，价差残差各块同向；负荷偏差2.82MW且标准差1.32；将价差位置由0.35日中位数加0.65块中位数改为0.65日加0.35块，在保留70%价差校准总强度下减少分块形状依赖，其他联合情景不变。' + LIMIT,
    edits=[('loc = 0.35 * day_location + 0.65 * block_location',
            'loc = 0.65 * day_location + 0.35 * block_location')])

record(BRANCH, WEEK, 26,
    '026：中长期价实际减预测均值3.02元/MWh、标准差2.82，四块均正；日前价均值3.43、四块亦正，价格整体位移相近；将常规情景中长期价块外逐小时残差系数0.10降至0.03，保留0.85截尾日均与尾部情景，减少小时价格噪声而保留整体价格偏移。' + LIMIT,
    edits=[('0.85 * td + 0.10 * (r[:, :, 1] - td)',
            '0.85 * td + 0.03 * (r[:, :, 1] - td)')])

record(BRANCH, WEEK, 27,
    '027：负荷实际减预测四块-3.40、-4.27、-21.88、-15.82MW，小时标准差29.06；将历史情景负荷块系数[0.50,0.65,0.80,0.40]改为[0.35,0.35,0.80,0.65]，减弱前两块小偏移、补足晚块的负偏移响应，保留20%原预测与20%中心情景，不把同日后半段误差解释为跨日规律。' + LIMIT,
    edits=[('np.array([0.50, 0.65, 0.80, 0.40])', 'np.array([0.35, 0.35, 0.80, 0.65])')])

record(BRANCH, WEEK, 28,
    '028：负荷实际减预测3.71MW且四块正，中长期价1.77且四块正，日前价四块-32.97、-18.50、-63.74、-37.61；从固定策略建立温和联合校准：负荷截±10后35%日均、中长期截±5后40%日均、日前截±120后35%日均加10%块偏离，75%原预测权重限制单日外推。' + LIMIT,
    body='''r = ha - hf
ld = np.clip(r[:, :, 0], -10.0, 10.0).mean(axis=1, keepdims=True)
td = np.clip(r[:, :, 1], -5.0, 5.0).mean(axis=1, keepdims=True)
dr = np.clip(r[:, :, 2], -120.0, 120.0)
dd = dr.mean(axis=1, keepdims=True)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.35 * ld
x[:, :, 1] += 0.40 * td
x[:, :, 2] += 0.35 * dd + 0.10 * (db - dd)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 29,
    '029：负荷MAE42.67MW、标准差53.80、比值标准差0.5313，四块实际减预测-7.53、15.21、30.72、-7.22；保留截尾加性负荷及两段报价，将位置系数[0.25,0.15,0.25,0.65]改为[0.20,0.30,0.40,0.25]，减少晚块小偏差的过大相对强度、有限增强当日中间两块；一天不足以确认块形状延续。' + LIMIT,
    edits=[('np.array([0.25, 0.15, 0.25, 0.65])', 'np.array([0.20, 0.30, 0.40, 0.25])')])

record(BRANCH, WEEK, 30,
    '030：负荷实际减预测四块1.65、4.38、6.49、5.77MW，日均4.57；中长期价均值1.27且MAE同为1.27、标准差0.41；从固定策略新增30%截尾负荷分块与45%截尾中长期价日均修正，原预测80%；日前价晚块反向，暂不增加价格全日位移。' + LIMIT,
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -16.0, 16.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
td = np.clip(r[:, :, 1], -4.0, 4.0).mean(axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.30 * lb
x[:, :, 1] += 0.45 * td
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 31,
    '031：负荷实际减预测均值11.55MW、四块10.06、11.29、14.46、10.37均正，负荷比1.0698、标准差0.0297；将负荷中心比例从80%整体中位数加20%逐小时中位数改为95%整体加5%逐小时，保留0.85强度及对称扰动，用较集中的日内方向替代较多小时形状。' + LIMIT,
    edits=[('0.80 * np.median(ratio) + 0.20 * np.median(ratio, axis=0)',
            '0.95 * np.median(ratio) + 0.05 * np.median(ratio, axis=0)')])

record(BRANCH, WEEK, 32,
    '032：中长期价实际减预测四块-5.60、-4.07、-3.23、-3.48，日均-4.10；日前价四块亦负且较集中，负荷日均约零；将中长期价0.55日中位数加0.30分块改为0.65日加0.20块，小时项0.05降至0.02，保持总体强度并平滑同向价格修正。' + LIMIT,
    edits=[('0.55 * ltc + 0.30 * ltb + 0.05 * (r[:, :, 1] - ltb)',
            '0.65 * ltc + 0.20 * ltb + 0.02 * (r[:, :, 1] - ltb)')])

record(BRANCH, WEEK, 33,
    '033：日前价实际减预测四块11.91、11.39、11.28、10.22，日均11.20、标准差3.09；负荷MAE0.99，维持负荷机制；将日前价0.80整体中位数加0.05块中位数合并为0.85整体中位数，保留微弱小时扰动，减少近似一致日内偏差上的分块估计。' + LIMIT,
    edits=[('0.80 * da_center + 0.05 * price_center[None, :, 1]', '0.85 * da_center')])

record(BRANCH, WEEK, 34,
    '034：负荷实际减预测四块-12.38、-14.35、-14.35、-16.23MW，日均-14.33且标准差1.75，负荷比0.9256；将已截尾的负荷中心校准0.55升至0.70，历史权重仍40%，温和增加一致负荷下调；中长期价日均很小、日前价噪声较大，保留价格机制。' + LIMIT,
    edits=[('0.55 * (load_center[None] - 1.0)', '0.70 * (load_center[None] - 1.0)')])

record(BRANCH, WEEK, 35,
    '035：日前价实际减预测四块-40.48、-34.47、-34.60、-41.93，日均-37.87、标准差8.31；负荷比标准差0.5312，继续截取既有加性负荷结构；将full情景日前价逐小时离差系数0.15降至0.05，保留0.80日中位数加0.10块中位数，降低相对一致价格偏移上的额外离散。' + LIMIT,
    edits=[('full[:, :, 2] = current[None, :, 2] + 0.80 * np.median(r[:, :, 2], axis=1, keepdims=True) + 0.10 * block_center[None, :, 2] + 0.15 * (r[:, :, 2] - center[None, :, 2])',
            'full[:, :, 2] = current[None, :, 2] + 0.80 * np.median(r[:, :, 2], axis=1, keepdims=True) + 0.10 * block_center[None, :, 2] + 0.05 * (r[:, :, 2] - center[None, :, 2])')])

record(BRANCH, WEEK, 36,
    '036：实际减预测日均负荷-0.02MW、中长期价-0.25、日前价-1.18元/MWh，负荷MAE1.40，中长期块间异号；单日整体校准信号较弱；将原预测/历史/中心情景权重由0.35/0.45/0.20改为0.55/0.30/0.15，保留现有联合扰动与两段报价，降低校准分布总影响。' + LIMIT,
    edits=[('np.r_[0.35, np.full(len(hf), 0.45 / len(hf)), 0.20]',
            'np.r_[0.55, np.full(len(hf), 0.30 / len(hf)), 0.15]')])

record(BRANCH, WEEK, 37,
    '037：中长期价实际减预测四块均正、均值1.73；日前价四块-16.81、-34.90、-37.30、-8.78均负；负荷块间异号且MAE17.96；从固定策略增加30%截尾中长期日均及40%截尾日前日均加15%块偏离的联合价格情景，原预测75%，保留原负荷，避免用混合负荷偏差强校准。' + LIMIT,
    body='''r = ha - hf
td = np.clip(r[:, :, 1], -5.0, 5.0).mean(axis=1, keepdims=True)
dr = np.clip(r[:, :, 2], -90.0, 90.0)
dd = dr.mean(axis=1, keepdims=True)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.30 * td
x[:, :, 2] += 0.40 * dd + 0.15 * (db - dd)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 38,
    '038：负荷实际减预测四块约15至16MW、标准差1.71，保留原比例校准；日前价四块-1.76、42.55、9.22、48.96而小时标准差126.10；将统一0.45日前块系数改为[0.15,0.45,0.20,0.45]，降低第一、第三块小均值对应的修正强度，保留原预测40%。' + LIMIT,
    edits=[('    x[:, :, 2] += 0.45 * db + 0.02 * (dr - db)',
            '    x[:, :, 2] += np.repeat(np.array([0.15, 0.45, 0.20, 0.45]), 6)[None, :] * db + 0.02 * (dr - db)')])

record(BRANCH, WEEK, 39,
    '039：日前价实际减预测四块-14.42、-12.76、-11.39、-9.39，MAE与偏差幅度均为11.99；将块系数[0.35,0.20,0.35,0.10]改为0.30日均加0.10分块，以同向全日偏移为主并保留少量形状，原预测75%限制外推；负荷及中长期修正继续原机制。' + LIMIT,
    edits=[('np.repeat(np.array([0.35, 0.20, 0.35, 0.10]), 6)[None, :] * db',
            '0.30 * dr.mean(axis=1, keepdims=True) + 0.10 * db')])

record(BRANCH, WEEK, 40,
    '040：日前价实际减预测四块-17.83、89.54、-148.44、-111.48，小时MAE115.44、标准差146.01；保留既有有符号分块校准和±220元截尾，将0.02块内小时项移除，减少尖峰重放；负荷日均-3.36MW、标准差1.78，保留原负荷日中位数机制。' + LIMIT,
    edits=[(' + 0.02 * (dr - db)', '')])

record(BRANCH, WEEK, 41,
    '041：负荷实际减预测均值-0.10MW，负荷比1.0003、标准差0.0321，四块均值较小且异号；中长期价四块正、日前价四块负，保留价格模型；将负荷日中位数比例强度1.00降至0.60，继续小幅块差异，在原80%历史情景内减弱缺乏总体方向的负荷修正。' + LIMIT,
    edits=[('1.0 + 1.00 * (lc - 1.0) + 0.05 * (lb - lc)',
            '1.0 + 0.60 * (lc - 1.0) + 0.05 * (lb - lc)')])

record(BRANCH, WEEK, 42,
    '042：负荷实际减预测四块3.07、2.43、4.14、3.01MW，负荷比1.0181、标准差0.0066；中长期及日前价各块也各自同向；把负荷0.55分块加0.05小时项改为0.45日均比加0.10分块比，保留总强度、剔除小时项，以较一致的日内偏差校准，价格模型不变。' + LIMIT,
    edits=[('1.0 + 0.55 * (lb - 1.0) + 0.05 * (ratio - lb)',
            '1.0 + 0.45 * (ratio.mean(axis=1, keepdims=True) - 1.0) + 0.10 * (lb - 1.0)')])

record(BRANCH, WEEK, 43,
    '043：日前价实际减预测四块-106.46、-27.89、-96.47、-105.21，小时标准差181.81；将块修正[0.10,0.45,0.30,0.30]改为[0.35,0.15,0.35,0.35]，减弱第二块相对小均值、有限加强其余负偏移块；原预测75%与±300元截尾保留，负荷日均0.36不足以另扩张负荷校准。' + LIMIT,
    edits=[('np.array([0.10, 0.45, 0.30, 0.30])', 'np.array([0.35, 0.15, 0.35, 0.35])')])

record(BRANCH, WEEK, 44,
    '044：负荷实际减预测四块均负，保留其局部分块机制；日前价四块1.83、2.73、2.57、5.53元/MWh均正且标准差4.07；将日前价0.50分块加0.08小时项改为0.40日均加0.10分块和0.02小时项，保持总体修正量级并减少小价差上的小时扰动。' + LIMIT,
    edits=[('0.50 * db + 0.08 * (dr - db)',
            '0.40 * dr.mean(axis=1, keepdims=True) + 0.10 * db + 0.02 * (dr - db)')])

record(BRANCH, WEEK, 45,
    '045：日前价实际减预测四块25.61、8.14、-5.71、-0.27，小时标准差32.88；将既有块系数[0.25,0.25,0.50,0.45]改为[0.35,0.20,0.15,0.10]，适度加强首块、收缩后两块弱偏移；保留均值与中位数混合位置及70%原预测权重，负荷偏差仅1.24MW继续原小幅机制。' + LIMIT,
    edits=[('np.array([0.25, 0.25, 0.50, 0.45])', 'np.array([0.35, 0.20, 0.15, 0.10])')])

record(BRANCH, WEEK, 46,
    '046：日前价实际减预测四块-13.77、-35.12、-46.94、8.07，日均-21.94会遮蔽晚块正向；负荷MAE23.12且块间交替方向；将日前价日均系数0.45降至0.20，保留0.50分块及0.03小时项，减少全日位移向晚块的传递，70%原预测及原负荷模型不变。' + LIMIT,
    edits=[('0.45 * dr.mean(axis=1, keepdims=True) + 0.50 * db',
            '0.20 * dr.mean(axis=1, keepdims=True) + 0.50 * db')])

record(BRANCH, WEEK, 47,
    '047：负荷实际减预测四块10.52、32.60、10.83、21.40MW均正，日均18.84；中长期价均值3.82且四块正；日前价标准差219.65且前后半日反向；从固定策略新增负荷截±45后的0.30日均加0.20分块修正，中长期截±8后的0.45日均修正，历史权重30%，不外推日前价日均偏移。' + LIMIT,
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -45.0, 45.0)
ld = lr.mean(axis=1, keepdims=True)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
td = np.clip(r[:, :, 1], -8.0, 8.0).mean(axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.30 * ld + 0.20 * lb
x[:, :, 1] += 0.45 * td
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.70, np.full(len(hf), 0.30 / len(hf))])''')

record(BRANCH, WEEK, 48,
    '048：中长期价实际减预测四块-0.75、-0.75、-0.86、-0.87，日均-0.81且标准差0.60，日内形状差异很小；将历史情景0.80块修正改为0.80日均、小时项0.15降为0.05，中心中长期价改为0.85整体中位数；保留日前价相反块形状及两段报价，减少不必要的中长期小时差异。' + LIMIT,
    edits=[('current[None, :, 1] + 0.80 * lt_sample_block + 0.15 * (r[:, :, 1] - lt_sample_block)',
            'current[None, :, 1] + 0.80 * r[:, :, 1].mean(axis=1, keepdims=True) + 0.05 * (r[:, :, 1] - r[:, :, 1].mean(axis=1, keepdims=True))'),
           ('    center[:, 1] += 0.35 * np.repeat(np.median(r[:, :, 1].reshape(len(hf), 4, 6), axis=(0, 2)), 6)',
            '    center[:, 1] = current[:, 1] + 0.85 * np.median(r[:, :, 1])')])

record(BRANCH, WEEK, 49,
    '049：负荷实际减预测四块-12.74、-12.41、-12.77、-12.72MW，日均-12.66、标准差1.44，负荷比0.9336且标准差0.0071；将0.95日中位数比加0.05分块比及0.01小时项合并为1.00日中位数比，保持总体校准强度并减少局部扰动，保留价差压力情景及原预测30%。' + LIMIT,
    edits=[('1.0 + 0.95 * (np.median(ratio, axis=1, keepdims=True) - 1.0) + 0.05 * (load_sample_block - 1.0) + 0.01 * (ratio - load_sample_block)',
            '1.0 + 1.00 * (np.median(ratio, axis=1, keepdims=True) - 1.0)')])

record(BRANCH, WEEK, 50,
    '050：中长期价实际减预测四块2.27、2.28、2.43、2.02元/MWh，日均2.25、标准差0.45；负荷MAE仅0.69，日前价日均3.74但MAE21.34且晚块反向；从固定策略只增加50%的中长期截尾日均修正（±5元），情景占20%，保留80%原预测及原负荷、日前价。' + LIMIT,
    body='''tr = np.clip((ha - hf)[:, :, 1], -5.0, 5.0)
td = tr.mean(axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.50 * td
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')
