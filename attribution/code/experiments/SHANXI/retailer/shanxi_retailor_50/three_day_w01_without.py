"""Fifty explicit first-week WITHOUT proposals, authored case by case.

Author evidence: each case's 2024-07-18 packet only.  Runtime calibration:
the seven strictly earlier days supplied through params.  This script contains
no proposal search, metric-to-policy selector, or validation feedback reader.
"""
from record_three_day_proposals import record


record('without_attribution', 1, 1,
    '001：轻度负荷低估并伴随不稳定的日前价格误差；7月18日负荷实际比预测平均高3.30 MW、比值1.0176，长期价格MAE仅0.80，日前价格MAE21.95且15时残差114.75；利润120205.98、超额成本2072.87。仅一天不足以延续单个小时冲击，采用七天负荷比值的半幅小时校准，价格保留同日联合残差，并给未经校准的预测保留四分之一权重；继续上限价格报价。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
load_center = 1.0 + 0.5 * (np.mean(ratio, axis=0) - 1.0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= load_center[None, :] + 0.5 * (ratio - np.mean(ratio, axis=0))
x[:, :, 1:] += r[:, :, 1:]
x = np.maximum(x, 0.0)
outcomes = np.concatenate((current[None], x), axis=0)
return expected_cap(current, upper, outcomes, np.r_[0.25, np.full(len(hf), 0.75 / len(hf))])
''')

record('without_attribution', 1, 2,
    '002：日前价格低估造成多处价差符号错判；7月18日负荷实际减预测均差仅0.34 MW，日前实际均值高8.02、0/7/23时预测为正价差而实际为负，长期价格MAE0.64；超额成本4566.4。以七天六小时块的日前残差中位数做温和位置校准，同一天内的去均值价格残差保持联合关系；负荷只带入分布波动，加入预测锚点避免把一天的低估视为固定常数。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
block = np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2))
center = np.repeat(block, 6)
daily = r[:, :, 2].mean(axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += r[:, :, 0] - r[:, :, 0].mean()
x[:, :, 1] += 0.5 * r[:, :, 1]
x[:, :, 2] += 0.6 * center[None, :] + (r[:, :, 2] - daily)
anchor = current.copy()
anchor[:, 2] += 0.6 * center
return expected_cap(current, upper, np.maximum(np.concatenate((anchor[None], x)), 0.0), np.r_[0.3, np.full(len(hf), 0.7 / len(hf))])
''')

record('without_attribution', 1, 3,
    '003：均价校正需抵抗方向相反的大误差；7月18日日前预测均值高6.79、MAE27.38，0时和21时实际低62.6/83.4而13时高58.8，负荷比值0.9954；超额成本5530.8。用七天同小时残差中位数作为半幅中心，保留三列联合偏离，并将负荷分布向逐日比值中位数收缩；不用该日的日前均差硬编码方向。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
center = np.median(r, axis=0)
x = current[None] + 0.5 * center[None] + 0.75 * (r - center[None])
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
daily_ratio = np.median(ratio, axis=1, keepdims=True)
x[:, :, 0] = current[None, :, 0] * (0.5 * ratio + 0.5 * daily_ratio)
return expected_cap(current, upper, np.maximum(x, 0.0))
''')

record('without_attribution', 1, 4,
    '004：负荷存在较普遍低估而价格误差均值接近零；7月18日实际负荷平均高3.76 MW、比值1.0211，日前实际减预测均差-0.39且6/7时价差错号；超额成本1834.9、短缺成本600.0。七天负荷比值以整体和六小时块各占一半修正量级，单小时负荷偏离保留半幅；日前价差采用去除整体均值的联合历史波动，上限价格报价。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
blocks = ratio.reshape(len(hf), 4, 6).mean(axis=(0, 2))
location = 0.5 * ratio.mean() + 0.5 * np.repeat(blocks, 6)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= location[None, :] + 0.5 * (ratio - ratio.mean(axis=0))
r = ha - hf
x[:, :, 1:] += r[:, :, 1:] - r[:, :, 1:].mean(axis=(0, 1), keepdims=True)
return expected_cap(current, upper, np.maximum(x, 0.0))
''')

record('without_attribution', 1, 5,
    '005：负荷偏高与清晨价差错号同时存在；7月18日负荷预测高2.53 MW、实际比值0.9883，3/4/6时预测正价差而实际为负；超额成本4833.1，短缺仅71.2。量校准采用七天负荷比值的整体中位数并保留同小时离散度，价格不采用接近零的全日均差，而用相邻三小时平滑联合残差；保留原始残差情景的一半概率以免抹去局部反转。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
smooth = (np.roll(r, 1, axis=1) + 2.0 * r + np.roll(r, -1, axis=1)) / 4.0
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
base = np.median(ratio)
x = current[None] + smooth
y = current[None] + r
load = current[None, :, 0] * (base + 0.6 * (ratio - np.median(ratio, axis=0)))
x[:, :, 0] = load
y[:, :, 0] = load
return expected_cap(current, upper, np.maximum(np.concatenate((x, y)), 0.0))
''')

record('without_attribution', 1, 6,
    '006：价格尾部相邻小时方向翻转；7月18日19/20时日前实际减预测分别为-70.3/+82.0，负荷整体比值1.0049但6/11时偏离较大，短缺150.2、超额960.7。采用七天完整联合误差，另加入由同小时中位数构成的中心情景；给中心较高权重并让各历史日权重相同，不根据单个尾部小时外推永久均值。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
center = current + np.median(r, axis=0)
center[:, 0] = current[:, 0] * np.median(safe_ratio(ha[:, :, 0], hf[:, :, 0]), axis=0)
x = current[None] + r
x[:, :, 0] = current[None, :, 0] * safe_ratio(ha[:, :, 0], hf[:, :, 0])
return expected_cap(current, upper, np.maximum(np.concatenate((center[None], x)), 0.0), np.r_[0.4, np.full(len(hf), 0.6 / len(hf))])
''')

record('without_attribution', 1, 7,
    '007：负荷全日均差掩盖午后负误差；7月18日整体比值0.9998但12至16时负荷均低于预测，22时日前实际高49.5并把正价差翻为负，超额成本4586.7。七天负荷校准分为夜间、工作时段和晚间三个明确时段，价格保留日内联合残差并以近期日的平缓衰减权重估计，避免全日负荷均值抵消局部偏差。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
load_location = np.empty(24)
load_location[:8] = np.median(ratio[:, :8])
load_location[8:18] = np.median(ratio[:, 8:18])
load_location[18:] = np.median(ratio[:, 18:])
x = current[None] + r
x[:, :, 0] = current[None, :, 0] * (load_location[None] + 0.5 * (ratio - np.mean(ratio, axis=0)))
w = np.arange(2, len(hf) + 2, dtype=float)
return expected_cap(current, upper, np.maximum(x, 0.0), w)
''')

record('without_attribution', 1, 8,
    '008：少数日前价格突变而负荷中心稳定；7月18日1/22时日前实际高71.7/84.7，13时低53.5，负荷MAE3.70、比值1.0050；超额成本4166.2。用七天按日共同价格误差与按小时偏离分开收缩的联合分布，不把两个正尾部当作全天偏移；负荷只保留实际比值的局部散布并向无偏中心收缩。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
day = r.mean(axis=1, keepdims=True)
x = current[None] + 0.4 * day + 0.85 * (r - day)
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
x[:, :, 0] = current[None, :, 0] * (1.0 + 0.65 * (ratio - 1.0))
anchor = current.copy()
anchor[:, 1:] += 0.4 * np.median(day[:, 0, 1:], axis=0)
return expected_cap(current, upper, np.maximum(np.concatenate((anchor[None], x)), 0.0), np.r_[0.2, np.full(len(hf), 0.8 / len(hf))])
''')

record('without_attribution', 1, 9,
    '009：晚间负荷高估集中而非全日等比例偏差；7月18日20/21/23时实际负荷低14.6/17.0/31.2 MW，负荷标准差9.58，日前误差有双侧大幅波动；超额成本3219.8。七天按四小时块估计负荷比值中心，同时保留原日联合残差的一半形状；用价差误差直接生成日前情景，长期价格只作小幅中位修正，避免小LT误差扩充无根据的报价阈值。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
local = np.repeat(np.median(ratio.reshape(len(hf), 6, 4), axis=(0, 2)), 4)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= local[None] + 0.5 * (ratio - np.median(ratio, axis=0))
lt_shift = 0.5 * np.median(r[:, :, 1], axis=0)
spread_error = r[:, :, 1] - r[:, :, 2]
x[:, :, 1] += lt_shift
x[:, :, 2] += lt_shift[None] - spread_error
return expected_cap(current, upper, np.maximum(x, 0.0))
''')

record('without_attribution', 1, 10,
    '010：单个极端日前低估使均差失真；7月18日12时日前残差+215.8而多时段为负，日前MAE31.79、标准差53.55，负荷比值1.0157，短缺1394.00。七天用同小时中位数校准中心，将原始联合残差作为低概率尾部，另以跨小时MAD尺度约束常规情景的偏离；极端样本仍保留，避免仅删去高误差。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
center = np.median(r, axis=0)
deviation = r - center[None]
scale = np.median(np.abs(deviation), axis=(0, 1)) + np.array([1.0, 0.2, 2.0])
regular = current[None] + 0.6 * center[None] + np.clip(deviation, -2.5 * scale, 2.5 * scale)
tail = current[None] + r
ratio = np.median(safe_ratio(ha[:, :, 0], hf[:, :, 0]), axis=0)
regular[:, :, 0] = current[None, :, 0] * (1.0 + 0.7 * (ratio[None] - 1.0)) + 0.5 * deviation[:, :, 0]
outcomes = np.maximum(np.concatenate((regular, tail)), 0.0)
return expected_cap(current, upper, outcomes, np.r_[np.full(len(hf), 0.8 / len(hf)), np.full(len(hf), 0.2 / len(hf))])
''')
record('without_attribution', 1, 11,
    '011：负荷误差存在跨时段转向；7月18日1至5时实际负荷连续偏低、6至14时多为偏高，日前14/15时出现+61.2/+46.5残差，短缺1157.8、超额2995.6。用七天负荷残差拟合低阶日周期以获得平滑中心，保留每个历史日剩余联合偏离；价格中心只作半幅中位数校准，避免把单日午后跳变固化。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
h = np.arange(24, dtype=float)
basis = np.column_stack((np.ones(24), np.sin(2 * np.pi * h / 24), np.cos(2 * np.pi * h / 24)))
coef = np.linalg.lstsq(basis, np.median(r[:, :, 0], axis=0), rcond=None)[0]
load_curve = basis @ coef
center = np.median(r, axis=0)
x = current[None] + 0.5 * center[None] + (r - center[None])
x[:, :, 0] = current[None, :, 0] + load_curve[None] + 0.65 * (r[:, :, 0] - center[None, :, 0])
return expected_cap(current, upper, np.maximum(x, 0.0))
''')

record('without_attribution', 1, 12,
    '012：接近零价差处出现方向错误，全天均差不足以辨别；7月18日0/16/23时价差预测与实际异号，日前实际减预测均差仅-0.05，负荷比值1.0058，超额成本3937.1。构造七天去除逐日均价漂移的价差残差分布，并用各日均价漂移的中位数作温和中心；负荷保留相对误差，以预测锚点占三分之一防止零均差下过度校准。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
spread_error = r[:, :, 1] - r[:, :, 2]
day_shift = np.median(spread_error, axis=1, keepdims=True)
spread_adjust = spread_error - day_shift + 0.5 * np.median(day_shift)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.75 * (safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0)
x[:, :, 1] += 0.5 * r[:, :, 1]
x[:, :, 2] += 0.5 * r[:, :, 1] - spread_adjust
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[1.0 / 3.0, np.full(len(hf), 2.0 / (3.0 * len(hf)))])
''')

record('without_attribution', 1, 13,
    '013：孤立负荷与日前价格大偏离需要同时保留尾部和稳健中心；7月18日19时负荷残差+56.0 MW，16时日前残差+135.7，负荷比值标准差0.0741，短缺3158.1、超额6641.2。以七天负荷对数比值中位数和三列残差中位数构造中心，常规情景使用有界影响变换，原始联合残差另保留四分之一概率，不把一个负荷脉冲推广到每天。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
center = np.median(r, axis=0)
d = r - center[None]
scale = np.median(np.abs(d), axis=(0, 1)) + np.array([2.0, 0.5, 5.0])
regular = current[None] + center[None] + d / (1.0 + np.abs(d) / (3.0 * scale))
log_ratio = np.log(np.maximum(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.05))
regular[:, :, 0] = current[None, :, 0] * np.exp(0.75 * np.median(log_ratio, axis=0)[None]) + 0.5 * (regular[:, :, 0] - current[None, :, 0] - center[None, :, 0])
tail = current[None] + r
return expected_cap(current, upper, np.maximum(np.concatenate((regular, tail)), 0.0), np.r_[np.full(len(hf), 0.75 / len(hf)), np.full(len(hf), 0.25 / len(hf))])
''')

record('without_attribution', 1, 14,
    '014：日前价格多小时高估，负荷整体近无偏；7月18日日前预测均值高7.67，1至9时多数实际低于预测，负荷比值0.9986且16时有-15.7 MW局部误差，超额成本3765.7。七天价格按六小时块取截尾均值作为中心，再保留同日中心化联合扰动；负荷不随全日价格偏差移动，单独使用七天同小时比值中位数与半幅散布。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
price_blocks = r[:, :, 1:].reshape(len(hf), 4, 6, 2).transpose(1, 0, 2, 3).reshape(4, -1, 2)
ordered = np.sort(price_blocks, axis=1)
trim = max(1, ordered.shape[1] // 8)
location = np.repeat(ordered[:, trim:-trim].mean(axis=1), 6, axis=0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1:] += 0.75 * location[None] + 0.75 * (r[:, :, 1:] - np.median(r[:, :, 1:], axis=0)[None])
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
median = np.median(ratio, axis=0)
x[:, :, 0] *= median[None] + 0.5 * (ratio - median[None])
return expected_cap(current, upper, np.maximum(x, 0.0))
''')

record('without_attribution', 1, 15,
    '015：午间负荷高估伴随较大超额成本；7月18日7至15时实际负荷全部低于预测，超额成本11325.5而短缺791.4，日前13/21时残差为-94.2/+91.7。保持七天联合分布，加入七天负荷比值下四分位的低负荷情景作为显式谨慎目标；价格沿七天中位数校准，低负荷情景只占四分之一，防止用当天结果直接选最小申报。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
x = current[None] + r
x[:, :, 0] = current[None, :, 0] * ratio
lower_load = current.copy()
lower_load[:, 0] *= np.quantile(ratio, 0.25, axis=0)
lower_load[:, 1:] += np.median(r[:, :, 1:], axis=0)
outcomes = np.maximum(np.concatenate((lower_load[None], x)), 0.0)
return expected_cap(current, upper, outcomes, np.r_[0.25, np.full(len(hf), 0.75 / len(hf))])
''')

record('without_attribution', 1, 16,
    '016：负荷均值受单点低估抬升；7月18日22时负荷残差+35.2 MW，其余多数很小，日前实际减预测均差-0.19且MAE17.90，超额成本2336.1。负荷中心采用跨七天及相邻小时的中位数，日内异常不被写成永久增加量；将完整联合残差与去中位数、压缩负荷尾部的常规情景各保留一定权重，价格误差不作单向修正。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
hour_center = np.median(r[:, :, 0], axis=0)
local_center = np.median(np.stack((np.roll(hour_center, 1), hour_center, np.roll(hour_center, -1))), axis=0)
regular = current[None] + r
load_deviation = r[:, :, 0] - hour_center[None]
load_scale = np.median(np.abs(load_deviation)) + 2.0
regular[:, :, 0] = current[None, :, 0] + local_center[None] + 2.0 * load_scale * np.tanh(load_deviation / (2.0 * load_scale))
regular[:, :, 1:] -= np.mean(r[:, :, 1:], axis=(0, 1), keepdims=True)
tail = current[None] + r
return expected_cap(current, upper, np.maximum(np.concatenate((regular, tail)), 0.0), np.r_[np.full(len(hf), 0.7 / len(hf)), np.full(len(hf), 0.3 / len(hf))])
''')

record('without_attribution', 1, 17,
    '017：日前多数高估但中午存在相反尾部；7月18日日前预测均值高8.94，12/13时残差+61.8/-62.1，长期价格实际平均高0.70，超额成本5724.9。以七天全体价差残差中位数校正方向，将同小时偏离与跨小时去趋势扰动混合；负荷用比值形式保留与价格同日的联动，上限报价以避免仅凭很小的LT误差制造不成交。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
se = r[:, :, 1] - r[:, :, 2]
hour = np.median(se, axis=0)
shift = 0.65 * np.median(se) + 0.35 * hour
adjust = shift[None] + 0.7 * (se - hour[None])
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= safe_ratio(ha[:, :, 0], hf[:, :, 0])
x[:, :, 1] += np.median(r[:, :, 1])
x[:, :, 2] += np.median(r[:, :, 1]) - adjust
return expected_cap(current, upper, np.maximum(x, 0.0))
''')

record('without_attribution', 1, 18,
    '018：负荷低估较广泛但8至12时反向；7月18日实际负荷平均高2.80 MW、比值1.0152，4/15时残差+15.3/+13.0，日前实际减预测均差-0.99且双侧尾部明显。负荷采用七天逐日比值中心与同小时中心的混合，使全日低估与局部反向都可表达；价格保留中心化的同日残差，加入无价格漂移的负荷校准情景。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
day = np.median(ratio, axis=1, keepdims=True)
hour = np.median(ratio, axis=0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 0.4 * day + 0.6 * hour[None] + 0.4 * (ratio - hour[None])
r = ha - hf
x[:, :, 1:] += r[:, :, 1:] - 0.5 * np.mean(r[:, :, 1:], axis=(0, 1), keepdims=True)
anchor = current.copy()
anchor[:, 0] *= 0.4 * np.median(day) + 0.6 * hour
return expected_cap(current, upper, np.maximum(np.concatenate((anchor[None], x)), 0.0), np.r_[0.2, np.full(len(hf), 0.8 / len(hf))])
''')

record('without_attribution', 1, 19,
    '019：清晨连续日前低估导致价差反转；7月18日6/7时日前残差+63.4/+66.2，22时+46.4，日前实际均值高10.14，负荷比值1.0056，超额成本3903.8。七天分别估计六小时块的日前偏差，并保留块内联合误差；负荷以同一历史日的相对误差随行，块位置校正收缩到全日中位数，减少把两小时异常泛化到全天。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
rb = r.reshape(len(hf), 4, 6, 3)
per_day_block = rb.mean(axis=2)
block_center = np.median(per_day_block, axis=0)
global_center = np.median(r, axis=(0, 1))
location = np.repeat(0.65 * block_center + 0.35 * global_center[None], 6, axis=0)
innovation = r - np.repeat(per_day_block, 6, axis=1)
x = current[None] + location[None] + innovation
x[:, :, 0] = current[None, :, 0] * (1.0 + 0.8 * (safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0))
return expected_cap(current, upper, np.maximum(x, 0.0))
''')

record('without_attribution', 1, 20,
    '020：全天日前高估中夹有孤立反向误差；7月18日日前预测均值高6.92但3时实际高62.8，负荷整体比值0.9987而早间偏高、午间偏低，超额成本4001.0。以七天逐日价格残差中位数表示共同漂移、半幅保留该漂移的不确定性，同时保留完整小时偏离；负荷以平滑小时比值校准后保留半幅原日散布，不据全日近零负荷均差放弃局部修正。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
day_center = np.median(r[:, :, 1:], axis=1, keepdims=True)
price_location = np.median(day_center, axis=0, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1:] += price_location + 0.5 * (day_center - price_location) + (r[:, :, 1:] - day_center)
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
hour = np.median(ratio, axis=0)
smooth = (np.roll(hour, 1) + hour + np.roll(hour, -1)) / 3.0
x[:, :, 0] *= smooth[None] + 0.5 * (ratio - hour[None])
return expected_cap(current, upper, np.maximum(x, 0.0))
''')
record('without_attribution', 1, 21,
    '021：在较小预测误差下联合调整申报量与成交比例；7月18日负荷比值1.0038、日前MAE16.62，短缺941.5、正偏差成本119072.2伴随价差收益243978.9。保留七天联合残差且负荷误差半幅收缩，把两段价格纳入同一总成本优化，使正价差时可通过部分成交同时处理申报量短缺和成交偏差；不是单独压低正偏差成本。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
x = current[None] + r
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
x[:, :, 0] = current[None, :, 0] * (1.0 + 0.5 * (ratio - 1.0))
center = current + 0.5 * np.median(r, axis=0)
outcomes = np.maximum(np.concatenate((center[None], x)), 0.0)
return expected_two_price(current, upper, outcomes, np.r_[0.25, np.full(len(hf), 0.75 / len(hf))])
''')

record('without_attribution', 1, 22,
    '022：相反方向的负荷误差与日前价格尾部同时出现；7月18日18/20时负荷残差-20.7/+21.5，10/20时日前残差+84.0/-82.0，短缺970.1、超额2173.2。保持整日负荷与两种价格误差绑定，增加按小时联合中位数组成的中心情景；开放两段报价，直接优化价差与全部惩罚之和，不拆开重组极端价格和负荷。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
x = current[None] + r
x[:, :, 0] = current[None, :, 0] * ratio
center = current + np.median(r, axis=0)
center[:, 0] = current[:, 0] * np.median(ratio, axis=0)
outcomes = np.maximum(np.concatenate((x, center[None])), 0.0)
weights = np.r_[np.full(len(hf), 0.8 / len(hf)), 0.2]
return expected_two_price(current, upper, outcomes, weights)
''')

record('without_attribution', 1, 23,
    '023：价格误差小时间摆动但负荷近无偏；7月18日5/6时日前残差-55.6/+49.7，负荷比值1.0019、长期价格MAE0.82，超额3474.6。七天残差拆为逐日共同水平与小时偏离，价格共同水平收缩而小时扰动保留；负荷围绕无偏与历史比值各占一半，有限两段价格只用0和2000实现有条件的半量成交，避免精确追逐约1元的LT噪声。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
day = r.mean(axis=1, keepdims=True)
x = current[None] + r - 0.5 * day
x[:, :, 0] = current[None, :, 0] * (0.5 + 0.5 * safe_ratio(ha[:, :, 0], hf[:, :, 0]))
return expected_two_price(current, upper, np.maximum(x, 0.0), price_grid=np.array([0.0, 2000.0]))
''')

record('without_attribution', 1, 24,
    '024：高负荷误差与晚峰价格低估需保留联合状态；7月18日18/19时负荷残差-34.9/+28.5、日前残差+118.1/+79.1、LT残差+7.6/+3.2，负荷标准差12.50，短缺1864.2、超额4522.3。以七天原始联合相对负荷和加性价格残差为主要分布，另设稳健中位中心；开放两段价格在相同联合场景下清算，不独立排列三类误差。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
x = current[None] + r
x[:, :, 0] = current[None, :, 0] * ratio
center = current.copy()
center[:, 0] *= np.exp(np.median(np.log(np.maximum(ratio, 0.05)), axis=0))
center[:, 1:] += np.median(r[:, :, 1:], axis=0)
return expected_two_price(current, upper, np.maximum(np.concatenate((center[None], x)), 0.0), np.r_[0.35, np.full(len(hf), 0.65 / len(hf))])
''')

record('without_attribution', 1, 25,
    '025：清晨与晚间日前误差反向；7月18日5/7时残差+68.3/+44.8，20/21时-32.6/-49.1，负荷比值1.0057，超额2371.6。七天价差误差通过一个日周期平滑中心与原日创新共同表示，负荷大点仅半幅进入情景；两段报价自由优化，以总成本判定部分成交是否合适，不用全天日前均差替代时间结构。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
se = r[:, :, 1] - r[:, :, 2]
h = np.arange(24, dtype=float)
b = np.column_stack((np.ones(24), np.cos(2 * np.pi * h / 24), np.sin(2 * np.pi * h / 24)))
loc = b @ np.linalg.lstsq(b, np.median(se, axis=0), rcond=None)[0]
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.5 * r[:, :, 0]
x[:, :, 1] += r[:, :, 1]
spread_adjust = loc[None] + 0.8 * (se - np.median(se, axis=0)[None])
x[:, :, 2] += r[:, :, 1] - spread_adjust
return expected_two_price(current, upper, np.maximum(x, 0.0))
''')

record('without_attribution', 1, 26,
    '026：单个负尾部加强了全天日前高估；7月18日12时日前残差-115.4、全日实际均值低10.59，但7时+38.5；负荷比值0.9989，超额4699.9。七天价格中心按逐日中位数汇总，普通情景使用小时残差的双曲正切压缩而保留三分之一原始尾部；负荷完整相对误差随同，报价仅用端点实现部分成交，避免将LT小扰动当作可靠切点。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
center = np.median(np.median(r, axis=1), axis=0)
deviation = r - center[None, None]
scale = np.median(np.abs(deviation), axis=(0, 1)) + np.array([1.0, 0.3, 3.0])
regular = current[None] + center[None, None] + 3.0 * scale * np.tanh(deviation / (3.0 * scale))
tail = current[None] + r
load = current[None, :, 0] * safe_ratio(ha[:, :, 0], hf[:, :, 0])
regular[:, :, 0] = load
tail[:, :, 0] = load
return expected_two_price(current, upper, np.maximum(np.concatenate((regular, tail)), 0.0), np.r_[np.full(len(hf), 2.0 / (3 * len(hf))), np.full(len(hf), 1.0 / (3 * len(hf)))], price_grid=np.array([0.0, 2000.0]))
''')

record('without_attribution', 1, 27,
    '027：价格误差随日内时段变号，负荷总体精度较高；7月18日9至11时日前残差均负而12至15时均正，负荷MAE3.43、比值1.0027，短缺695.0、超额1751.6。七天价差按三小时块做有限平滑，同日未平滑残差保留一半幅度；负荷校准也收缩到当前预测，开放两段报价处理近零价差时的成交不确定性。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
block = r.reshape(len(hf), 8, 3, 3).mean(axis=2)
smooth = np.repeat(block, 3, axis=1)
x = current[None] + 0.5 * smooth + 0.5 * r
x[:, :, 0] = current[None, :, 0] + 0.4 * r[:, :, 0]
neutral = current.copy()
neutral[:, 1:] += 0.5 * np.median(smooth[:, :, 1:], axis=0)
return expected_two_price(current, upper, np.maximum(np.concatenate((neutral[None], x)), 0.0), np.r_[0.2, np.full(len(hf), 0.8 / len(hf))])
''')

record('without_attribution', 1, 28,
    '028：负荷广泛高估并伴有价差误判；7月18日负荷实际比值0.9884，14/23时低15.2/11.4 MW，0/17/23时价差预测正而实际负，超额6926.8、短缺577.8。量校准使用七天按六小时块比值中位数与同小时下四分位各一半的谨慎中心，保留同日偏离，价格完整联合残差进入两段报价优化；谨慎程度是本案一次明确设计而非按验收选择。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
block = np.repeat(np.median(ratio.reshape(len(hf), 4, 6), axis=(0, 2)), 6)
location = 0.5 * block + 0.5 * np.quantile(ratio, 0.25, axis=0)
x = current[None] + r
x[:, :, 0] = current[None, :, 0] * (location[None] + 0.6 * (ratio - np.median(ratio, axis=0)[None]))
return expected_two_price(current, upper, np.maximum(x, 0.0))
''')

record('without_attribution', 1, 29,
    '029：总体误差不大但零价差附近仍存在不确定性；7月18日负荷比值1.0021、日前MAE14.47，23时预测价差+19.3实际-0.5，短缺758.8、超额2372.3。仅对负荷采用轻度整体比值修正，对价格用七天去同小时中心的联合扰动并保留半幅中心；两段报价允许0/2000端点部分成交，避免在高精度LT上学习细碎阈值。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
center = np.median(r, axis=0)
x = current[None] + r - 0.5 * center[None]
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
location = 1.0 + 0.4 * (np.median(ratio) - 1.0)
x[:, :, 0] = current[None, :, 0] * (location + 0.5 * (ratio - np.median(ratio, axis=0)[None]))
return expected_two_price(current, upper, np.maximum(x, 0.0), price_grid=np.array([0.0, 2000.0]))
''')

record('without_attribution', 1, 30,
    '030：夜间负荷高估明显，过量成本远大于短缺；7月18日1/2时负荷残差-20.6/-20.2 MW，实际比值0.9875，超额5150.8而短缺13.8，日前2/5时残差-93.3/-60.7。七天夜间和其余时段分别估计负荷中心，保留相对误差三成至一半幅度；价格分布保留原始联合尾部，端点两段价格一起优化申报总量与实际成交量。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
location = np.empty(24)
location[:6] = np.median(ratio[:, :6])
location[6:18] = np.median(ratio[:, 6:18])
location[18:] = np.median(ratio[:, 18:])
spread = np.full(24, 0.5)
spread[:6] = 0.3
x = current[None] + r
x[:, :, 0] = current[None, :, 0] * (location[None] + spread[None] * (ratio - np.median(ratio, axis=0)[None]))
return expected_two_price(current, upper, np.maximum(x, 0.0), price_grid=np.array([0.0, 2000.0]))
''')
record('without_attribution', 1, 31,
    '031：负荷双侧离散较大而长期价格很准；7月18日4/6时负荷残差-22.1/-26.2，19时+17.0，负荷MAE8.06，长期价格MAE0.59；短缺1380.1、超额2963.3。七天联合残差围绕稳健中心作原向及镜像扰动，表示未能从一天确认的尾部方向；负荷保持相对尺度，报价只取端点来调整两段成交比例，不对LT小噪声拟合阈值。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
center = np.median(r, axis=0)
center[:, 0] = current[:, 0] * (np.median(ratio, axis=0) - 1.0)
d = r - np.median(r, axis=0)[None]
d[:, :, 0] = current[None, :, 0] * (ratio - np.median(ratio, axis=0)[None])
forward = current[None] + 0.6 * center[None] + d
reverse = current[None] + 0.6 * center[None] - d
return expected_two_price(current, upper, np.maximum(np.concatenate((forward, reverse)), 0.0), price_grid=np.array([0.0, 2000.0]))
''')

record('without_attribution', 1, 32,
    '032：日前偏低但部分小时反向，负荷略有低估；7月18日日前实际均值高8.95，0/5/10/13时残差较大且10时达91.8，负荷比值1.0092，短缺1114.9、超额3452.6。使用七天按小时中位数校准价格位置，同时增加一个跨小时汇总的价格偏差中心以弱化单点影响；原始联合残差仍占大部分概率，两段报价自由优化。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
hour = np.median(r, axis=0)
pooled = np.median(r, axis=(0, 1))
anchor = current + 0.5 * hour + 0.5 * pooled[None]
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
anchor[:, 0] = current[:, 0] * (1.0 + 0.65 * (np.median(ratio, axis=0) - 1.0))
x = current[None] + r
x[:, :, 0] = current[None, :, 0] * (1.0 + 0.65 * (ratio - 1.0))
return expected_two_price(current, upper, np.maximum(np.concatenate((anchor[None], x)), 0.0), np.r_[0.3, np.full(len(hf), 0.7 / len(hf))])
''')

record('without_attribution', 1, 33,
    '033：负荷低估相对一致而价格误差早晚反向；7月18日实际负荷平均高2.44 MW、标准差3.91、比值1.0135，日前0至5时均为正残差、21至23时均负，超额1338.4。负荷用七天汇总最小二乘比例校准并保留半幅比值散布，价格按前后半天的稳健中心区分方向；采用两段报价同时处理残差分布和成交比例。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
fload = hf[:, :, 0]
scale = float(np.sum(fload * ha[:, :, 0]) / max(np.sum(fload * fload), 1e-9))
ratio = safe_ratio(ha[:, :, 0], fload)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 0.5 + 0.5 * scale + 0.5 * (ratio - np.median(ratio, axis=0)[None])
price_center = np.empty((24, 2))
price_center[:12] = np.median(r[:, :12, 1:], axis=(0, 1))
price_center[12:] = np.median(r[:, 12:, 1:], axis=(0, 1))
x[:, :, 1:] += price_center[None] + 0.75 * (r[:, :, 1:] - np.median(r[:, :, 1:], axis=0)[None])
return expected_two_price(current, upper, np.maximum(x, 0.0))
''')

record('without_attribution', 1, 34,
    '034：负荷偏高与午后日前低估共同影响报价；7月18日实际负荷比值0.9941，15时低13.1 MW但19时高16.2，13/20时日前残差+51.5/+52.2，超额6793.3、短缺1038.1。七天负荷采用下侧与中央分位数的温和混合而非最低样本，价格误差按同日保留；额外预测锚点避免一天的偏向被全部延续，两段价格在这些情景下一并求解。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
median = np.median(ratio, axis=0)
load_center = 0.75 * median + 0.25 * np.quantile(ratio, 0.25, axis=0)
x = current[None] + r
x[:, :, 0] = current[None, :, 0] * (load_center[None] + 0.75 * (ratio - median[None]))
return expected_two_price(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.2, np.full(len(hf), 0.8 / len(hf))])
''')

record('without_attribution', 1, 35,
    '035：价格残差有多处局部正负反转而全日均差很小；7月18日13/14时日前残差-40.2/-38.2、15/21时+65.6/+62.7，负荷比值1.0074，超额2227.1。将七天标准化联合残差的前两个共同方向作为降噪情景，同时保留原始日情景三成概率；负荷中心仅半幅校准，两段价格采用端点，明确把低维结构当待验证假设。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
center = np.median(r, axis=0)
scale = np.median(np.abs(r - center[None]), axis=(0, 1)) + np.array([1.0, 0.3, 2.0])
z = ((r - center[None]) / scale).reshape(len(hf), -1)
u, s, v = np.linalg.svd(z, full_matrices=False)
low = ((u[:, :2] * s[:2]) @ v[:2]).reshape(len(hf), 24, 3) * scale
regular = current[None] + 0.5 * center[None] + low
full = current[None] + r
return expected_two_price(current, upper, np.maximum(np.concatenate((regular, full)), 0.0), np.r_[np.full(len(hf), 0.7 / len(hf)), np.full(len(hf), 0.3 / len(hf))], price_grid=np.array([0.0, 2000.0]))
''')

record('without_attribution', 1, 36,
    '036：日前误差范围广，不能用均差概括；7月18日日前MAE30.10而实际减预测均差仅+2.35，0/4/6/22/23时价差错号，负荷比值1.0083，短缺1263.7、超额2933.1。直接采用七天联合误差作为主要分布，并加入只有负荷中位校准、价格保持预测的中心情景；两段自由报价使每种价格误差都以同一申报清算，不先按预测价差硬分策略。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
x = current[None] + r
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
x[:, :, 0] = current[None, :, 0] * ratio
anchor = current.copy()
anchor[:, 0] *= 1.0 + 0.5 * (np.median(ratio, axis=0) - 1.0)
return expected_two_price(current, upper, np.maximum(np.concatenate((x, anchor[None])), 0.0), np.r_[np.full(len(hf), 0.85 / len(hf)), 0.15])
''')

record('without_attribution', 1, 37,
    '037：日前低估有明显正尾部但负荷均值稳定；7月18日2/11时日前残差+122.2/+87.1，全日实际均值高12.18，负荷比值1.0041，超额3437.8。七天日前残差位置用中位数和均值各半，保留中心化原始尾部而不将正偏差直接压平；负荷仅半幅相对校准，端点两段报价联合优化总成本。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
median = np.median(r, axis=0)
mean = r.mean(axis=0)
location = median.copy()
location[:, 2] = 0.5 * median[:, 2] + 0.5 * mean[:, 2]
x = current[None] + location[None] + (r - mean[None])
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
x[:, :, 0] = current[None, :, 0] * (1.0 + 0.5 * (ratio - 1.0))
return expected_two_price(current, upper, np.maximum(x, 0.0), price_grid=np.array([0.0, 2000.0]))
''')

record('without_attribution', 1, 38,
    '038：负荷负尾部与长期价格误差在相邻小时同时出现；7月18日5时负荷残差-41.0 MW、LT残差+8.8，22时负荷低22.4 MW，超额7381.9、短缺298.8。七天原始联合相对负荷和价格误差保留，另加入按负荷比值下四分位构成的谨慎量中心；中心价格取中位数，原始联合尾部占七成，允许自由两段价格以利用误差的联动。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
x = current[None] + r
x[:, :, 0] = current[None, :, 0] * ratio
anchor = current.copy()
anchor[:, 0] *= 0.6 * np.quantile(ratio, 0.25, axis=0) + 0.4 * np.median(ratio, axis=0)
anchor[:, 1:] += np.median(r[:, :, 1:], axis=0)
return expected_two_price(current, upper, np.maximum(np.concatenate((anchor[None], x)), 0.0), np.r_[0.3, np.full(len(hf), 0.7 / len(hf))])
''')

record('without_attribution', 1, 39,
    '039：单个低负荷点与高日前价格共同出现；7月18日15时负荷残差-20.8 MW、日前残差+53.6，超额5835.7而短缺82.2，全日日前均差近零。保留七天两类误差的同日配对，负荷比值仅对中位数中心作半幅收缩，不消除下尾；价格去除全日平均漂移以减少近零均值下的无据校正，端点两段报价联合处理成交及量惩罚。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
median = np.median(ratio, axis=0)
x = current[None] + r
x[:, :, 0] = current[None, :, 0] * (1.0 + 0.5 * (median[None] - 1.0) + ratio - median[None])
x[:, :, 1:] -= np.mean(r[:, :, 1:], axis=(0, 1), keepdims=True)
return expected_two_price(current, upper, np.maximum(x, 0.0), price_grid=np.array([0.0, 2000.0]))
''')

record('without_attribution', 1, 40,
    '040：日前价格正尾部对应不同方向的负荷误差；7月18日1/8时日前残差+110.4/+102.2，负荷残差-16.0/+27.4，实际负荷比值1.0157，短缺815.9、超额1857.5。七天完整联合误差为主要分布，另加入六小时块中位校准的平滑中心，避免把两个价格尾部独立匹配到同一负荷方向；开放两段价格且保留各日等权。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
x = current[None] + r
x[:, :, 0] = current[None, :, 0] * ratio
block_center = np.median(r.reshape(len(hf), 4, 6, 3), axis=(0, 2))
anchor = current + np.repeat(block_center, 6, axis=0)
load_block = np.median(ratio.reshape(len(hf), 4, 6), axis=(0, 2))
anchor[:, 0] = current[:, 0] * np.repeat(load_block, 6)
return expected_two_price(current, upper, np.maximum(np.concatenate((anchor[None], x)), 0.0), np.r_[0.25, np.full(len(hf), 0.75 / len(hf))])
''')
record('without_attribution', 1, 41,
    '041：负荷基本无偏且精度较高，价格仍有局部跳变；7月18日负荷MAE3.26、比值1.0002，21时日前残差+75.9，短缺26.8、超额2081.6。七天逐小时残差中心按其均值相对估计噪声的强弱作连续收缩，负荷保留半幅离散，价格保留完整联合创新；端点两段报价避免围绕约1元的LT误差设计细阈值。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
mean = r.mean(axis=0)
noise = r.var(axis=0) / len(hf)
shrink = mean * mean / (mean * mean + noise + np.array([1.0, 0.1, 4.0]))
location = shrink * mean
x = current[None] + location[None] + (r - mean[None])
x[:, :, 0] = current[None, :, 0] + location[None, :, 0] + 0.5 * (r[:, :, 0] - mean[None, :, 0])
return expected_two_price(current, upper, np.maximum(x, 0.0), price_grid=np.array([0.0, 2000.0]))
''')

record('without_attribution', 1, 42,
    '042：负荷高估较广泛且当日没有短缺成本；7月18日负荷预测均值高4.26 MW、实际比值0.9801，12/21/22时残差-26.9/-17.5/-13.6，超额9094.0。以七天负荷比值的35分位数作谨慎量中心，保留同日比值离散；日前价格按六小时块校准后仍保留原日创新，避免因12至14时价格低估而进一步夸大负荷采购，两段报价一起求解。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
load_location = np.quantile(ratio, 0.35, axis=0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= load_location[None] + 0.6 * (ratio - np.median(ratio, axis=0)[None])
day_block = r[:, :, 1:].reshape(len(hf), 4, 6, 2).mean(axis=2)
loc = np.repeat(np.median(day_block, axis=0), 6, axis=0)
x[:, :, 1:] += loc[None] + 0.8 * (r[:, :, 1:] - np.repeat(day_block, 6, axis=1))
return expected_two_price(current, upper, np.maximum(x, 0.0))
''')

record('without_attribution', 1, 43,
    '043：负荷低估分布较广，价格错误集中在价差转向附近；7月18日实际负荷平均高2.67 MW、比值1.0148，2/16/17/22/23时价差错号，超额1436.8。负荷用七天稳健整体加性校准和同小时相对校准各半，避免凭一天决定只采用一种尺度；价格保持联合残差并收缩同小时中心，两段价格自由优化不按单一预测符号切换策略。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
load_add = current[None, :, 0] + np.median(r[:, :, 0]) + 0.5 * (r[:, :, 0] - np.median(r[:, :, 0], axis=0)[None])
load_mul = current[None, :, 0] * ratio
x = current[None] + r - 0.3 * np.median(r, axis=0)[None]
x[:, :, 0] = 0.5 * load_add + 0.5 * load_mul
return expected_two_price(current, upper, np.maximum(x, 0.0))
''')

record('without_attribution', 1, 44,
    '044：负荷局部反转明显，不能统一减少每小时数量；7月18日15/16时负荷残差-14.2/+14.5，18/19时-15.9/-9.9，实际比值0.9924，超额5823.0、短缺197.1。七天负荷中心取三小时局部中位数，同时保留完整逐日小时偏离，价格位置取逐日中位数的均值而非一个全日样本；开放两段报价共同平衡量和成交惩罚。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
hour = np.median(ratio, axis=0)
local = np.median(np.stack((np.roll(hour, 1), hour, np.roll(hour, -1))), axis=0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= local[None] + (ratio - hour[None])
day_center = np.median(r[:, :, 1:], axis=1, keepdims=True)
price_location = day_center.mean(axis=0, keepdims=True)
x[:, :, 1:] += price_location + 0.75 * (r[:, :, 1:] - day_center)
return expected_two_price(current, upper, np.maximum(x, 0.0))
''')

record('without_attribution', 1, 45,
    '045：负荷负尾部与日前双侧误差并存；7月18日12/18时负荷残差-15.3/-16.0，实际比值0.9929，21/23时日前残差+52.4/-66.5，超额5483.6。七天负荷中位比值减去少量中位绝对偏离形成谨慎中心，原日散布保留；价格采用原始联合误差，端点两段报价减少对仅0.67 MAE长期价格的细阈值拟合。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
median = np.median(ratio, axis=0)
mad = np.median(np.abs(ratio - median[None]), axis=0)
location = median - 0.2 * mad
x = current[None] + r
x[:, :, 0] = current[None, :, 0] * (location[None] + 0.7 * (ratio - median[None]))
return expected_two_price(current, upper, np.maximum(x, 0.0), price_grid=np.array([0.0, 2000.0]))
''')

record('without_attribution', 1, 46,
    '046：全日无偏掩盖晚间负荷高估与午后价格低估；7月18日负荷实际减预测均差仅-0.01 MW，18/19/22时实际低9.4/9.2/9.0，14/15时日前残差+67.3/+61.2，超额3284.2、短缺1.9。七天负荷按六小时块建立中心并保留块内偏离，价格用本块与相邻三小时块中心加权平滑，另保留完整联合残差情景的一半概率，使用两段报价。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
load_block = np.repeat(np.median(ratio.reshape(len(hf), 4, 6), axis=(0, 2)), 6)
raw = current[None] + r
raw[:, :, 0] = current[None, :, 0] * ratio
regular = raw.copy()
regular[:, :, 0] = current[None, :, 0] * (load_block[None] + 0.5 * (ratio - np.median(ratio, axis=0)[None]))
price_block = np.median(r[:, :, 1:].reshape(len(hf), 8, 3, 2), axis=(0, 2))
price_smooth = 0.5 * price_block + 0.25 * np.roll(price_block, 1, axis=0) + 0.25 * np.roll(price_block, -1, axis=0)
regular[:, :, 1:] = current[None, :, 1:] + np.repeat(price_smooth, 3, axis=0)[None] + 0.5 * (r[:, :, 1:] - np.median(r[:, :, 1:], axis=0)[None])
return expected_two_price(current, upper, np.maximum(np.concatenate((regular, raw)), 0.0))
''')

record('without_attribution', 1, 47,
    '047：均价误差接近零但极端小时不对称；7月18日6时日前残差-114.4、23时+57.8，20时负荷残差+24.5，短缺1010.1、超额4251.3。七天用逐小时中位数作为小幅中心，并将残差标准化后以整组三维共同长度压缩极端观测，使负荷与价格方向不被分别截断；保留四分之一未经压缩联合情景，端点两段报价求解。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
center = np.median(r, axis=0)
scale = np.median(np.abs(r - center[None]), axis=(0, 1)) + np.array([1.0, 0.3, 3.0])
z = (r - center[None]) / scale
length = np.sqrt(np.sum(z * z, axis=2, keepdims=True))
joint_shrink = np.minimum(1.0, 3.0 / np.maximum(length, 1e-9))
regular = current[None] + 0.5 * center[None] + z * joint_shrink * scale
full = current[None] + r
return expected_two_price(current, upper, np.maximum(np.concatenate((regular, full)), 0.0), np.r_[np.full(len(hf), 0.75 / len(hf)), np.full(len(hf), 0.25 / len(hf))], price_grid=np.array([0.0, 2000.0]))
''')

record('without_attribution', 1, 48,
    '048：少数正价格尾部贡献了全日日前低估；7月18日4/12时日前残差+58.0/+87.8，日前MAE14.37而实际均值高7.12，6时负荷残差-23.2，超额2696.3。七天价格中心使用跨日中位数，以原始残差情景保留正尾部，再加入未经价格校准的预测锚点；负荷采用同小时中位比值和原日离散，开放两段报价但不将两个价格跳点当作恒定漂移。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
hour_ratio = np.median(ratio, axis=0)
x = current[None] + r
x[:, :, 0] = current[None, :, 0] * (hour_ratio[None] + 0.6 * (ratio - hour_ratio[None]))
center = current.copy()
center[:, 0] *= hour_ratio
center[:, 1:] += np.median(r[:, :, 1:], axis=0)
anchor = current.copy()
anchor[:, 0] *= 0.5 + 0.5 * hour_ratio
return expected_two_price(current, upper, np.maximum(np.concatenate((anchor[None], center[None], x)), 0.0), np.r_[0.2, 0.2, np.full(len(hf), 0.6 / len(hf))])
''')

record('without_attribution', 1, 49,
    '049：单个价差反向错误有较大量风险；7月18日20时预测价差-0.1而实际+87.4，对应日前残差-89.8，负荷整体比值0.9961，超额3700.3。七天联合残差之外，增加每小时价差误差达到上四分位的整组负荷/LT/日前残差，作为两成概率的正价差谨慎情景；保持该小时三列配对，不按利润挑选历史日或重提，两段自由报价求解。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
x = current[None] + r
x[:, :, 0] = current[None, :, 0] * ratio
spread_error = r[:, :, 1] - r[:, :, 2]
rank = np.argsort(spread_error, axis=0)
chosen = rank[int(np.ceil(0.75 * (len(hf) - 1))), np.arange(24)]
stress = x[chosen, np.arange(24)].copy()
return expected_two_price(current, upper, np.maximum(np.concatenate((x, stress[None])), 0.0), np.r_[np.full(len(hf), 0.8 / len(hf)), 0.2])
''')

record('without_attribution', 1, 50,
    '050：长期价格在目标日所有小时均被低估；7月18日LT实际平均高3.94、24个残差均正，日前实际平均低6.67，负荷比值0.9975，超额7978.0。七天LT采用全日稳健偏差与同小时偏差各半作为位置，并保留原日创新；日前价格另估计中心与离散，负荷以六小时比值中心修正，使用自由两段价格并在校准后的LT情景上清算，防止仍按偏低的原预测定切点。文中残差为实际减预测；仅据这一天提出设计假设，不推断多日持续性。',
    body='''
r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
lt_hour = np.median(r[:, :, 1], axis=0)
lt_location = 0.5 * np.median(r[:, :, 1]) + 0.5 * lt_hour
da_hour = np.median(r[:, :, 2], axis=0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += lt_location[None] + (r[:, :, 1] - lt_hour[None])
x[:, :, 2] += 0.75 * da_hour[None] + 0.85 * (r[:, :, 2] - da_hour[None])
load_center = np.repeat(np.median(ratio.reshape(len(hf), 4, 6), axis=(0, 2)), 6)
x[:, :, 0] *= load_center[None] + 0.65 * (ratio - np.median(ratio, axis=0)[None])
return expected_two_price(current, upper, np.maximum(x, 0.0))
''')
