"""Kov: explicit week-eight proposals, without attribution, one per case."""
from record_three_day_proposals import record

BRANCH = 'without_attribution'
WEEK = 8

record(BRANCH, WEEK, 1,
    '001：当日负荷实际减预测仅0.184MW、LT仅-0.049，DA均差46.028而MAE123.064且5小时价差符号不同；仅一天不足确认偏差延续。从固定策略加入联合历史情景：负荷比率缩减至15%、LT残差10%，DA六小时均差20%与块内残差45%，原预测保留60%权重，表达DA不确定性而不照搬当天均差。',
    body='''r = ha - hf
block = np.repeat(r[:, :, 2].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.15 * (safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0)
x[:, :, 1] += 0.10 * r[:, :, 1]
x[:, :, 2] += 0.20 * block + 0.45 * (r[:, :, 2] - block)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.60, np.full(len(hf), 0.40 / len(hf))])''')

record(BRANCH, WEEK, 2,
    '002：当日DA均差2.585、MAE20.951，六小时残差12.26、-8.38、-9.51、15.97交替；负荷比率0.9937。仅一天未支持较强分块方向校准，将已部署DA块均差系数0.50降至0.35，保留0.35块内残差与现有联合情景权重。',
    edits=[('x[:, :, 2] += 0.50 * block + 0.35 * (r[:, :, 2] - block)',
            'x[:, :, 2] += 0.35 * block + 0.35 * (r[:, :, 2] - block)')])

record(BRANCH, WEEK, 3,
    '003：当日负荷均差0.092MW、MAE2.210，DA均差20.744、前三块24.44/40.53/26.24而末块-8.24，3小时价差符号不同；单日块形状不能外推。从固定策略引入缩减联合情景，DA块均差25%及块内残差35%，负荷15%、LT10%，原预测占65%，温和反映分时价格误差。',
    body='''r = ha - hf
block = np.repeat(r[:, :, 2].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.15 * (safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0)
x[:, :, 1] += 0.10 * r[:, :, 1]
x[:, :, 2] += 0.25 * block + 0.35 * (r[:, :, 2] - block)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.65, np.full(len(hf), 0.35 / len(hf))])''')

record(BRANCH, WEEK, 4,
    '004：当日DA MAE168.271远大于均差32.914，12小时价差方向不同，块残差-6.63/-8.84/40.66/106.47；负荷MAE仅1.375。一天不足断定晚间偏差持续，保留现有块中心和65%原预测权重，仅把DA块内残差幅度0.50增至0.65，让内部情景更充分保留小时不确定性。',
    edits=[('x[:, :, 2] += 0.25 * block + 0.50 * (r[:, :, 2] - block)',
            'x[:, :, 2] += 0.25 * block + 0.65 * (r[:, :, 2] - block)')])

record(BRANCH, WEEK, 5,
    '005：当日负荷均差11.755MW、比率1.1021且比率标准差0.2191，四块负荷残差均正；DA均差-2.982而MAE153.604并有8小时价差方向不同。单日不足支持全量修正，从固定策略加入联合情景：负荷比率限0.70至1.35后块偏差35%、块内20%，DA块均差20%及块内45%，保留55%原预测，避免以近零DA均差忽略波动。',
    body='''r = ha - hf
ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.70, 1.35)
load_block = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
block = np.repeat(r[:, :, 2].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.35 * (load_block - 1.0) + 0.20 * (ratio - load_block)
x[:, :, 1] += 0.10 * r[:, :, 1]
x[:, :, 2] += 0.20 * block + 0.45 * (r[:, :, 2] - block)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.55, np.full(len(hf), 0.45 / len(hf))])''')

record(BRANCH, WEEK, 11,
    '011：当日负荷残差均为正、均值3.565MW，比率1.0216且标准差0.0057；DA均差65.170但MAE201.499，12小时价差方向不同。单日不足确认价格方向，从固定策略加入联合情景：负荷日中位比率偏差45%加小时差10%，DA块均差15%及块内60%，LT15%，原预测占55%，重点保留价格不确定性。',
    body='''r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
load_center = np.median(ratio, axis=1, keepdims=True)
block = np.repeat(r[:, :, 2].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.45 * (load_center - 1.0) + 0.10 * (ratio - load_center)
x[:, :, 1] += 0.15 * r[:, :, 1]
x[:, :, 2] += 0.15 * block + 0.60 * (r[:, :, 2] - block)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.55, np.full(len(hf), 0.45 / len(hf))])''')

record(BRANCH, WEEK, 12,
    '012：当日DA实际减预测31.137且MAE同为31.137，四块残差28.58至32.84；负荷MAE仅0.964。一天同向误差不等于跨日持续，从固定策略加入DA日中位残差50%与围绕该中心的残差20%，负荷20%、LT10%，原预测及历史联合情景各50%，仅部分修正同向DA误差。',
    body='''r = ha - hf
center = np.median(r[:, :, 2], axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.20 * (safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0)
x[:, :, 1] += 0.10 * r[:, :, 1]
x[:, :, 2] += 0.50 * center + 0.20 * (r[:, :, 2] - center)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.50, np.full(len(hf), 0.50 / len(hf))])''')

record(BRANCH, WEEK, 13,
    '013：当日LT均差-1.444、MAE1.471，四块均负；DA均差-7.863、四块也均负，但MAE21.298且4小时价差方向不同。单日不能外推偏差持续，从固定策略加入LT残差50%、DA日均差35%与日内残差35%、负荷20%的联合情景，原预测保留60%，温和反映价格偏高及残余波动。',
    body='''r = ha - hf
day = r[:, :, 2].mean(axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.20 * (safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0)
x[:, :, 1] += 0.50 * r[:, :, 1]
x[:, :, 2] += 0.35 * day + 0.35 * (r[:, :, 2] - day)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.60, np.full(len(hf), 0.40 / len(hf))])''')

record(BRANCH, WEEK, 14,
    '014：当日负荷比率0.9997，DA均差-0.413而MAE18.876，前两块DA残差15.00和-14.80、6小时价差符号不同；超额成本6678.1。一天未显示明确日均方向，从固定策略加入DA日均差10%及日内残差45%、负荷20%、LT10%的联合情景，原预测占65%，重点表达分时误差而非日均平移。',
    body='''r = ha - hf
day = r[:, :, 2].mean(axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.20 * (safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0)
x[:, :, 1] += 0.10 * r[:, :, 1]
x[:, :, 2] += 0.10 * day + 0.45 * (r[:, :, 2] - day)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.65, np.full(len(hf), 0.35 / len(hf))])''')

record(BRANCH, WEEK, 15,
    '015：当日负荷均差1.469MW、块残差-2.00/4.00/0.58/3.30，DA均差-4.065且第三块-20.19、其余块有正有负，价差符号差2小时。仅一天不足确立时段模式，从固定策略加入负荷块比率偏差35%与块内15%，DA块均差20%与块内25%、LT10%，原预测占65%，限制稀疏证据影响。',
    body='''r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
load_block = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
block = np.repeat(r[:, :, 2].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.35 * (load_block - 1.0) + 0.15 * (ratio - load_block)
x[:, :, 1] += 0.10 * r[:, :, 1]
x[:, :, 2] += 0.20 * block + 0.25 * (r[:, :, 2] - block)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.65, np.full(len(hf), 0.35 / len(hf))])''')

record(BRANCH, WEEK, 16,
    '016：当日负荷均差与MAE均15.943MW，比率1.1053、四块残差13.93至17.68均正，缺额成本245.6而超额成本0；单日不能证明长期低估。保留已部署日中位比率结构及30%原预测权重，仅把中心偏差系数0.70增至0.80，仍以部分校准响应一致的负荷低估证据。',
    edits=[('x[:, :, 0] *= 1.0 + 0.70 * (center - 1.0) + 0.20 * (ratio - center)',
            'x[:, :, 0] *= 1.0 + 0.80 * (center - 1.0) + 0.20 * (ratio - center)')])

record(BRANCH, WEEK, 17,
    '017：当日负荷MAE20.032、比率标准差0.3044，DA MAE121.583且块均差反向；LT均差与MAE均3.170、四块均为正2.67至3.80。一日证据不足改变高波动负荷与DA结构，仅将同期LT残差系数0.50增至0.65，维持当前联合情景和40%原预测权重。',
    edits=[('x[:, :, 1] += 0.5 * r[:, :, 1]', 'x[:, :, 1] += 0.65 * r[:, :, 1]')])

record(BRANCH, WEEK, 18,
    '018：当日负荷均差-13.522MW、MAE22.435，四块负荷残差均负且中间两块-18.58/-23.86，超额成本42459.0；DA均差5.445、MAE25.024。一天无法确定成本归因，从固定策略加入负荷六小时绝对残差50%及块内25%、DA块均差25%及块内30%、LT10%的联合情景，原预测占45%，部分响应负荷高估并保留价格不确定性。',
    body='''r = ha - hf
load_block = np.repeat(r[:, :, 0].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
block = np.repeat(r[:, :, 2].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.50 * load_block + 0.25 * (r[:, :, 0] - load_block)
x[:, :, 1] += 0.10 * r[:, :, 1]
x[:, :, 2] += 0.25 * block + 0.30 * (r[:, :, 2] - block)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.45, np.full(len(hf), 0.55 / len(hf))])''')

record(BRANCH, WEEK, 19,
    '019：当日负荷均差2.448MW、四块均正1.08至4.97，比率1.0152；DA四块均差虽为正但日均差3.701小于MAE19.889。仅一天不能确认同向误差延续，从固定策略加入负荷日均比率偏差35%及日内15%、DA日均差15%及日内30%、LT10%的联合情景，原预测保留65%。',
    body='''r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
load_center = ratio.mean(axis=1, keepdims=True)
day = r[:, :, 2].mean(axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.35 * (load_center - 1.0) + 0.15 * (ratio - load_center)
x[:, :, 1] += 0.10 * r[:, :, 1]
x[:, :, 2] += 0.15 * day + 0.30 * (r[:, :, 2] - day)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.65, np.full(len(hf), 0.35 / len(hf))])''')

record(BRANCH, WEEK, 20,
    '020：当日负荷均差-0.068MW、DA均差2.068，DA块残差12.38/-18.95/15.87/-1.04反向且6小时价差符号不同。单日不足支持强块方向，保留现有负荷结构、65%DA块内残差及50%原预测权重，仅把DA块均差系数0.45降至0.30，减弱块中心传递。',
    edits=[('x[:, :, 2] += 0.45 * block + 0.65 * (r[:, :, 2] - block)',
            'x[:, :, 2] += 0.30 * block + 0.65 * (r[:, :, 2] - block)')])

record(BRANCH, WEEK, 6,
    '006：当日DA MAE2.984、均差0.471较小；负荷均差0.406MW但MAE3.778、比率标准差0.0362，超额成本3996.9。只有一天不能定位成本因果，保留价格机制，把35%逐小时负荷残差改为25%六小时块均比率加15%块内差，减少小时噪声直接传入数量。',
    edits=[('x[:, :, 0] *= 1.0 + 0.35 * (safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0)',
            'ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])\n    load_block = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    x[:, :, 0] *= 1.0 + 0.25 * (load_block - 1.0) + 0.15 * (ratio - load_block)')])

record(BRANCH, WEEK, 7,
    '007：当日DA均差2.369、MAE22.214，块均差-9.68/13.51/17.59/-11.94反向交替，6小时价差符号不同；负荷比率接近1。一天证据不足保持较强块方向，将DA块系数0.30降至0.20、块内残差0.40增至0.45，保留其他联合情景和60%原预测权重。',
    edits=[('x[:, :, 2] += 0.30 * day + 0.40 * (r[:, :, 2] - day)',
            'x[:, :, 2] += 0.20 * day + 0.45 * (r[:, :, 2] - day)')])

record(BRANCH, WEEK, 8,
    '008：当日LT实际减预测-2.252且MAE同为2.252，四块LT残差-2.29/-1.24/-2.45/-3.03同向；DA块误差则正负混合。仅一天不能证明持续，仅将已部署LT残差系数0.50温和增至0.65，保留DA与负荷校准、40%历史情景权重。',
    edits=[('x[:, :, 1] += 0.50 * r[:, :, 1]', 'x[:, :, 1] += 0.65 * r[:, :, 1]')])

record(BRANCH, WEEK, 9,
    '009：当日负荷比率1.0098接近1，而DA MAE27.907、块残差21.50/-2.63/-26.49/-10.52，6小时价差符号不同；当前策略只模拟负荷。一日不足确认价格方向，保留负荷结构并加入同期LT残差10%、DA块均差20%与块内30%，以联合情景表达价格误差，原预测权重仍60%。',
    edits=[('x[:, :, 0] *= 1.0 + 0.35 * (block - 1.0) + 0.15 * (ratio - block)',
            'x[:, :, 0] *= 1.0 + 0.35 * (block - 1.0) + 0.15 * (ratio - block)\n    r = ha - hf\n    da_block = np.repeat(r[:, :, 2].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    x[:, :, 1] += 0.10 * r[:, :, 1]\n    x[:, :, 2] += 0.20 * da_block + 0.30 * (r[:, :, 2] - da_block)')])

record(BRANCH, WEEK, 10,
    '010：当日负荷均差-1.077MW、末块-5.51且超额成本8333.0；DA均差-1.520但MAE21.761并有6小时价差方向不同。单日成本不证明归因，从固定策略加入缩减联合情景：负荷块比率偏差35%与块内15%，DA块均差20%与块内35%、LT10%，原预测保留55%，兼顾数量与价格不确定性。',
    body='''r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
load_block = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
block = np.repeat(r[:, :, 2].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.35 * (load_block - 1.0) + 0.15 * (ratio - load_block)
x[:, :, 1] += 0.10 * r[:, :, 1]
x[:, :, 2] += 0.20 * block + 0.35 * (r[:, :, 2] - block)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.55, np.full(len(hf), 0.45 / len(hf))])''')

record(BRANCH, WEEK, 21,
    '021：当日负荷均差5.282MW、四块均正，比率1.0328；DA均差仅2.794但MAE23.276且6小时价差符号不同。已部署情景全部经校准，单日证据不足给它们全部概率质量；新增20%原预测情景，将校准中心权重25%改20%、历史情景75%改60%，保留现有负荷与DA结构及两段价格求解。',
    edits=[('outcomes = np.maximum(np.concatenate((center[None], x)), 0.0)',
            'outcomes = np.maximum(np.concatenate((current[None], center[None], x)), 0.0)'),
           ('return expected_two_price(current, upper, outcomes, np.r_[0.25, np.full(len(hf), 0.75 / len(hf))])',
            'return expected_two_price(current, upper, outcomes, np.r_[0.20, 0.20, np.full(len(hf), 0.60 / len(hf))])')])

record(BRANCH, WEEK, 22,
    '022：当日DA均差11.661，四块18.81/14.76/-7.91/20.98，MAE27.079且6小时价差方向不同；只有一天，仍需保留较强残差分散。把已部署DA块均差系数0.35增至0.45、中心块系数0.40增至0.45，保留0.80块内残差与原情景权重，温和纳入三个块同向低估的证据。',
    edits=[('x[:, :, 2] = current[None, :, 2] + 0.35 * da_block + 0.80 * (r[:, :, 2] - da_block)',
            'x[:, :, 2] = current[None, :, 2] + 0.45 * da_block + 0.80 * (r[:, :, 2] - da_block)'),
           ('center[:, 2] = current[:, 2] + 0.4 * np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)',
            'center[:, 2] = current[:, 2] + 0.45 * np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)')])

record(BRANCH, WEEK, 23,
    '023：当日DA均差-64.526、四块-27.58/-101.22/-31.32/-97.98均负，但MAE158.946，不能把一天偏差视为长期规律。保留40%原预测、50%DA块内残差与端点报价集合，仅将DA块均差系数0.30增至0.40，部分回应一致方向而保留显著不确定性。',
    edits=[('x[:, :, 2] = current[None, :, 2] + 0.30 * day[:, :, 2] + 0.50 * (r[:, :, 2] - day[:, :, 2])',
            'x[:, :, 2] = current[None, :, 2] + 0.40 * day[:, :, 2] + 0.50 * (r[:, :, 2] - day[:, :, 2])')])

record(BRANCH, WEEK, 24,
    '024：当日DA均差7.349、MAE94.161，四块39.94/-42.04/-30.52/62.02且9小时价差符号不同；负荷块也混合。单日不足确定中心的分时方向，将DA中心从25%小时中位加75%块中位改为15%与40%，保留历史联合残差情景及20%原预测权重，减弱中心情景的确定性平移。',
    edits=[('center[:, 2] = current[:, 2] + 0.25 * np.median(r[:, :, 2], axis=0) + 0.75 * da_block',
            'center[:, 2] = current[:, 2] + 0.15 * np.median(r[:, :, 2], axis=0) + 0.40 * da_block')])

record(BRANCH, WEEK, 25,
    '025：当日负荷均差与MAE均14.603MW、比率标准差0.0098，LT均差与MAE绝对值均1.155且四块均负；DA均差10.414接近MAE10.464。只有一天，不修改既有价差分解；将联合情景中同时加到LT及DA的LT残差系数0.25增至0.50，使价格水平部分贴合LT同向误差，同时保持spread_adjust定义与两价格之差不变。',
    edits=[('0.25 * r[:, :, 1]', '0.50 * r[:, :, 1]')])

record(BRANCH, WEEK, 26,
    '026：当日负荷均差仅0.139MW而MAE10.231，比率均值1.0163、标准差0.1405且四块正负交替；LT同向残差1.813。单日无法支持负荷整体放大，保留40%负荷残差强度与原价格机制，将regular和tail共用的负荷参照从当前负荷乘历史比率改为当前负荷加历史绝对误差，避免比率尺度主导近零绝对均差。',
    edits=[('load = current[None, :, 0] * safe_ratio(ha[:, :, 0], hf[:, :, 0])',
            'load = current[None, :, 0] + r[:, :, 0]')])

record(BRANCH, WEEK, 27,
    '027：当日负荷均差-0.147MW而MAE5.418，块残差-4.25/0.91/-3.27/6.03，超额成本3993.2；DA MAE6.744且价差符号差2小时。一天不足确认负荷块方向，把历史情景负荷块系数0.65降至0.50、中心块系数0.55降至0.40，保留块内25%及既有价格机制。',
    edits=[('x[:, :, 0] = current[None, :, 0] + 0.65 * smooth[:, :, 0] + 0.25 * (r[:, :, 0] - smooth[:, :, 0])',
            'x[:, :, 0] = current[None, :, 0] + 0.50 * smooth[:, :, 0] + 0.25 * (r[:, :, 0] - smooth[:, :, 0])'),
           ('neutral[:, 0] += 0.55 * np.median(smooth[:, :, 0], axis=0)',
            'neutral[:, 0] += 0.40 * np.median(smooth[:, :, 0], axis=0)')])

record(BRANCH, WEEK, 28,
    '028：当日DA均差-13.189、四块-15.39/-8.65/-11.29/-17.43同向，MAE24.185；负荷比率1.0100、LT MAE0.400较小。仅一天不能推断偏差持续，将已部署DA块系数0.50温和增至0.60，保留65%块内残差、30%原预测及现有负荷结构。',
    edits=[('x[:, :, 2] = current[None, :, 2] + 0.50 * da_block + 0.65 * (r[:, :, 2] - da_block)',
            'x[:, :, 2] = current[None, :, 2] + 0.60 * da_block + 0.65 * (r[:, :, 2] - da_block)')])

record(BRANCH, WEEK, 29,
    '029：当日DA均差1.011、MAE3.874且价差符号无差异，四块DA残差仅0.54至1.85；负荷均差-1.618MW、超额成本5399.1。一天不能证明原校准有害，仅依据本次较小价格误差，将DA块中心0.60降至0.35、中心外残差0.55降至0.35，保留负荷及40%原预测结构以收缩价格调整幅度。',
    edits=[('x[:, :, 2] = current[None, :, 2] + 0.60 * da_block[None] + 0.55 * (r[:, :, 2] - center[None, :, 2])',
            'x[:, :, 2] = current[None, :, 2] + 0.35 * da_block[None] + 0.35 * (r[:, :, 2] - center[None, :, 2])')])

record(BRANCH, WEEK, 30,
    '030：当日负荷均差2.297MW、比率1.0147，DA均差-3.590而MAE25.296并有5小时价差方向不同；负荷首块-0.11而其余块为正。只有一天不足给校准情景85%权重，保留分块负荷与价格残差形状，将原预测权重15%增至25%、历史情景85%降至75%，增加未经校准输入的锚定。',
    edits=[('np.r_[0.15, np.full(len(hf), 0.85 / len(hf))]',
            'np.r_[0.25, np.full(len(hf), 0.75 / len(hf))]')])

record(BRANCH, WEEK, 31,
    '031：当日负荷均差0.414MW、MAE2.475，比率标准差0.0197；DA均差近零而MAE19.093。当前前向/反向情景完整传递负荷比率偏离，单日负荷证据较弱，将d中的负荷偏离缩减为50%，保留对称构造、中心校准、60/40方向权重及价格模型。',
    edits=[('d[:, :, 0] = current[None, :, 0] * (ratio - np.median(ratio, axis=0)[None])',
            'd[:, :, 0] = 0.50 * current[None, :, 0] * (ratio - np.median(ratio, axis=0)[None])')])

record(BRANCH, WEEK, 32,
    '032：当日负荷均差-2.370MW、比率标准差0.0061；DA均差56.587、四块33.32/67.33/88.91/36.79均正，但MAE103.926且12小时价差方向不同。仅一天不足全量平移，将DA中心块系数0.35增至0.45、样本块系数0.30增至0.40，保留65%块内残差及现有联合情景权重。',
    edits=[('anchor[:, 2] = current[:, 2] + 0.35 * np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)',
            'anchor[:, 2] = current[:, 2] + 0.45 * np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)'),
           ('x[:, :, 2] = current[None, :, 2] + 0.30 * da_sample_block + 0.65 * (r[:, :, 2] - da_sample_block)',
            'x[:, :, 2] = current[None, :, 2] + 0.40 * da_sample_block + 0.65 * (r[:, :, 2] - da_sample_block)')])

record(BRANCH, WEEK, 33,
    '033：当日DA均差-9.862、六小时残差5.37/-9.22/-17.31/-18.29，MAE21.805；负荷均差-1.629MW但块间混合。只有一天，不改变联合偏离结构；将DA中心扣减0.15改为0.05，使DA块中心净系数由0.35增至0.45，保留75%中心外残差及25%原预测。',
    edits=[('x[:, :, 2] -= 0.15 * price_center[None, :, 1]',
            'x[:, :, 2] -= 0.05 * price_center[None, :, 1]')])

record(BRANCH, WEEK, 34,
    '034：当日负荷均差-0.140MW、比率1.0002，块残差0.97/1.84/-2.91/-0.47且MAE4.403；DA MAE4.864较小。单日不足支持明显负荷位置调整，将负荷中心系数0.55降至0.40、中心外比率偏离0.50降至0.35，保留已有DA收缩与两段报价结构。',
    edits=[('x[:, :, 0] = current[None, :, 0] * (1.0 + 0.55 * (load_center[None] - 1.0) + 0.5 * (ratio - median[None]))',
            'x[:, :, 0] = current[None, :, 0] * (1.0 + 0.40 * (load_center[None] - 1.0) + 0.35 * (ratio - median[None]))')])

record(BRANCH, WEEK, 35,
    '035：当日负荷均差0.040MW、MAE3.266、比率标准差0.0255；DA MAE23.863且7小时价差符号不同。单日无法验证强负荷校准，保持价格低秩联合结构，将regular负荷块中心0.55降至0.35、偏离0.70降至0.40；full负荷从完整残差改为35%块中心及50%中心外残差，收缩两类情景的负荷扰动。',
    edits=[('regular[:, :, 0] = current[None, :, 0] + 0.55 * block_center[None, :, 0] + 0.7 * (r[:, :, 0] - center[None, :, 0])',
            'regular[:, :, 0] = current[None, :, 0] + 0.35 * block_center[None, :, 0] + 0.40 * (r[:, :, 0] - center[None, :, 0])'),
           ('full = current[None] + r',
            'full = current[None] + r\n    full[:, :, 0] = current[None, :, 0] + 0.35 * block_center[None, :, 0] + 0.50 * (r[:, :, 0] - center[None, :, 0])')])

record(BRANCH, WEEK, 36,
    '036：当日DA均差-0.570、MAE3.321，四块残差0.87/-1.14/-2.66/0.65，价差符号差仅1小时；负荷MAE3.389。只有一天不能判断过去校准优劣，将样本DA块均差0.40降至0.25、块内残差0.50降至0.30，适度收缩本次误差较小的价格维度，保留负荷和30%锚定情景。',
    edits=[('x[:, :, 2] = current[None, :, 2] + 0.40 * da_block + 0.50 * (r[:, :, 2] - da_block)',
            'x[:, :, 2] = current[None, :, 2] + 0.25 * da_block + 0.30 * (r[:, :, 2] - da_block)')])

record(BRANCH, WEEK, 37,
    '037：当日DA均差-60.711、MAE141.433，前三块-137.54/-102.29/-60.46而末块57.44，7小时价差方向不同；负荷比率0.9993。单日反向时段不足支持统一价格平移，保留现有DA位置与25%原预测，仅把DA围绕小时历史均值的偏离系数0.60增至0.75，以表达较大的分散误差。',
    edits=[('x[:, :, 2] = current[None, :, 2] + location[None, :, 2] + 0.60 * (r[:, :, 2] - mean[None, :, 2])',
            'x[:, :, 2] = current[None, :, 2] + location[None, :, 2] + 0.75 * (r[:, :, 2] - mean[None, :, 2])')])

record(BRANCH, WEEK, 38,
    '038：当日LT均差-0.516、MAE2.267，块残差2.22/-1.76/-2.05/-0.47，方向不一致；DA均差1.683、第三块21.45而其他块较小或负。一日不足采用完整LT小时残差，给样本情景显式设置50%LT残差，保留锚定情景35%LT中位校准及DA/负荷结构，减弱LT噪声对成交门槛的传递。',
    edits=[('x = current[None] + r',
            'x = current[None] + r\n    x[:, :, 1] = current[None, :, 1] + 0.50 * r[:, :, 1]')])

record(BRANCH, WEEK, 39,
    '039：当日负荷MAE1.129、比率标准差0.0091较小，DA均差-2.185而MAE26.963，块残差2.57/-2.11/10.12/-19.31交替且4小时价差符号不同。单日不足确定块中心，保留80%DA中心外残差及30%原预测，仅把DA块中心系数0.45降至0.30，弱化方向性平移。',
    edits=[('x[:, :, 2] = current[None, :, 2] + 0.45 * da_block[None] + 0.80 * (r[:, :, 2] - np.median(r[:, :, 2], axis=0)[None])',
            'x[:, :, 2] = current[None, :, 2] + 0.30 * da_block[None] + 0.80 * (r[:, :, 2] - np.median(r[:, :, 2], axis=0)[None])')])

record(BRANCH, WEEK, 40,
    '040：当日负荷均差-1.776MW、MAE7.335、比率标准差0.0551，块残差-5.05/-0.81/3.94/-5.18；DA MAE3.492且价差符号差1小时。一天不足强化负荷方向中心，保持40%块中心与价格机制，仅把样本负荷围绕小时中位比率的偏离系数0.25增至0.35，增加数量不确定性表达。',
    edits=[('x[:, :, 0] = current[None, :, 0] * (1.0 + 0.40 * (sample_block[None] - 1.0) + 0.25 * (ratio - np.median(ratio, axis=0)[None]))',
            'x[:, :, 0] = current[None, :, 0] * (1.0 + 0.40 * (sample_block[None] - 1.0) + 0.35 * (ratio - np.median(ratio, axis=0)[None]))')])

record(BRANCH, WEEK, 41,
    '041：当日LT均差1.442、MAE1.551，四块1.33/1.18/1.78/1.47均正；DA均差仅0.281但MAE19.731。仅一天不证明LT偏差持续，在现有收缩位置上额外加15%LT块中位残差，保留原LT中心外扰动、负荷与DA结构及20%原预测，温和回应LT低估证据。',
    edits=[('location[:, 0] += 0.20 * block_location[:, 0]',
            'location[:, 0] += 0.20 * block_location[:, 0]\n    location[:, 1] += 0.15 * block_location[:, 1]')])

record(BRANCH, WEEK, 42,
    '042：当日DA均差-5.373、MAE20.096，四块-3.03/15.46/-1.71/-32.21且6小时价差符号不同；LT均差0.001、MAE0.578。单日不足确认DA块方向，把价格块位置向量的DA系数0.60降至0.40，保留LT20%、跨日块偏离35%及块内80%残差和原权重。',
    edits=[('loc[None] * np.array([0.20, 0.60])',
            'loc[None] * np.array([0.20, 0.40])')])

record(BRANCH, WEEK, 43,
    '043：当日负荷均差与MAE均3.121MW，DA均差与MAE均31.993且四块28.22至34.48同向，LT块也均正。只有一天，仍保留25%原预测；把DA小时/块混合位置系数0.75增至0.85，保持其等权构成与35%中心外残差，部分加强一致的价格低估校准。',
    edits=[('x[:, :, 2] = current[None, :, 2] + 0.75 * (0.5 * da_hour[None] + 0.5 * da_block[None]) + 0.35 * (r[:, :, 2] - da_hour[None])',
            'x[:, :, 2] = current[None, :, 2] + 0.85 * (0.5 * da_hour[None] + 0.5 * da_block[None]) + 0.35 * (r[:, :, 2] - da_hour[None])')])

record(BRANCH, WEEK, 44,
    '044：当日负荷均差-14.035MW且MAE14.035，比率0.9239、标准差0.0202，四块-12.69/-12.38/-14.58/-16.50均负，超额成本15049.6。单日成本不构成归因，保留价格模型及45%负荷离散项，仅将局部平滑负荷比率的位置系数0.45增至0.60，对同向负荷高估作部分调整。',
    edits=[('x[:, :, 0] *= 1.0 + 0.45 * (local[None] - 1.0) + 0.45 * (ratio - hour[None])',
            'x[:, :, 0] *= 1.0 + 0.60 * (local[None] - 1.0) + 0.45 * (ratio - hour[None])')])

record(BRANCH, WEEK, 45,
    '045：当日负荷比率0.9998，DA均差仅0.015而MAE23.816，四块0.18/-19.61/11.28/8.21、价差符号差5小时。一天不足确认块中心的方向，把DA块位置系数0.35降至0.20，保留85%中心外残差、20%原预测及负荷结构，减少方向校准而保留情景分散。',
    edits=[('x[:, :, 2] = current[None, :, 2] + 0.35 * da_block[None] + 0.85 * (r[:, :, 2] - da_hour[None])',
            'x[:, :, 2] = current[None, :, 2] + 0.20 * da_block[None] + 0.85 * (r[:, :, 2] - da_hour[None])')])

record(BRANCH, WEEK, 46,
    '046：当日DA均差-64.537、四块-42.29/-31.90/-119.62/-64.33均负，但MAE135.419；LT均差近零、负荷比率1.0032。仅一天不能全量采用方向误差，在regular情景额外加入10%三小时平滑DA位置，使其DA位置净系数0.65增至0.75，保留LT系数、原预测20%与raw情景30%。',
    edits=[('regular[:, :, 1:] = current[None, :, 1:] + 0.65 * np.repeat(price_smooth, 3, axis=0)[None] + 0.5 * (r[:, :, 1:] - np.median(r[:, :, 1:], axis=0)[None])',
            'regular[:, :, 1:] = current[None, :, 1:] + 0.65 * np.repeat(price_smooth, 3, axis=0)[None] + 0.5 * (r[:, :, 1:] - np.median(r[:, :, 1:], axis=0)[None])\n    regular[:, :, 2] += 0.10 * np.repeat(price_smooth[:, 1], 3)[None]')])

record(BRANCH, WEEK, 47,
    '047：当日负荷均差-18.386MW、MAE25.244且比率标准差0.1577，已有较强负荷位置校准；DA均差9.709接近MAE10.748，四块8.78/8.23/12.01/9.82均正。单日不足验证负荷模型，不改该结构，仅将regular的DA全局中位系数0.60增至0.70，保留20%DA块位置、联合残差与25%full情景。',
    edits=[('regular[:, :, 2] = current[None, :, 2] + 0.6 * np.median(r[:, :, 2]) + 0.2 * da_block[None] + (z * joint_shrink * scale)[:, :, 2]',
            'regular[:, :, 2] = current[None, :, 2] + 0.70 * np.median(r[:, :, 2]) + 0.2 * da_block[None] + (z * joint_shrink * scale)[:, :, 2]')])

record(BRANCH, WEEK, 48,
    '048：当日负荷均差0.038MW、比率1.0004、标准差0.0275，四块0.90/0.26/-2.19/1.18混合；LT四块同向为正，保留其现有校准。一天缺乏强负荷位置证据，把样本和中心的负荷系数由60%降至40%，锚定负荷由50%降至40%，三类情景统一收缩负荷，价格机制和权重保持原样。',
    edits=[('x[:, :, 0] = current[None, :, 0] * (1.0 + 0.6 * (hour_ratio[None] - 1.0) + 0.6 * (ratio - hour_ratio[None]))',
            'x[:, :, 0] = current[None, :, 0] * (1.0 + 0.40 * (hour_ratio[None] - 1.0) + 0.40 * (ratio - hour_ratio[None]))'),
           ('center[:, 0] *= 1.0 + 0.6 * (hour_ratio - 1.0)',
            'center[:, 0] *= 1.0 + 0.40 * (hour_ratio - 1.0)'),
           ('anchor[:, 0] *= 0.5 + 0.5 * hour_ratio',
            'anchor[:, 0] *= 1.0 + 0.40 * (hour_ratio - 1.0)')])

record(BRANCH, WEEK, 49,
    '049：当日负荷均差0.010MW、LT均差-0.053，DA均差-0.327而MAE15.144，块残差9.79/3.65/-7.63/-7.11且5小时价差方向不同。单日不支持明显方向性位置，保留上下价差压力情景及30%原预测，只将样本DA块均差0.45降至0.30、块内50%不变，弱化块方向而保留双侧误差。',
    edits=[('x[:, :, 2] = current[None, :, 2] + 0.45 * da_block + 0.50 * (r[:, :, 2] - da_block)',
            'x[:, :, 2] = current[None, :, 2] + 0.30 * da_block + 0.50 * (r[:, :, 2] - da_block)')])

record(BRANCH, WEEK, 50,
    '050：当日负荷均差0.743MW、LT MAE0.413，DA均差2.639而MAE20.638，块残差7.33/-2.67/1.52/4.38，6小时价差符号不同。只有一天，较小日均和块均误差不足支持65%DA位置传递，将DA位置系数0.65降至0.45，保留85%小时中心外残差、原预测20%与现有负荷/LT结构。',
    edits=[('x[:, :, 2] += 0.65 * da_location[None] + 0.85 * (r[:, :, 2] - da_hour[None])',
            'x[:, :, 2] += 0.45 * da_location[None] + 0.85 * (r[:, :, 2] - da_hour[None])')])
