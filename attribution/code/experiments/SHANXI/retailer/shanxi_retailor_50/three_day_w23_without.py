"""Week 23: fifty explicit, case-specific proposals, using one observed day each."""
from record_three_day_proposals import record

BRANCH = 'without_attribution'
WEEK = 23

record(BRANCH, WEEK, 1,
    '日前价格四个六小时块均低估27.28至81.85，价差符号错6小时；负荷比1.017至1.082，超额成本13572.44。由固定策略增加温和负荷块校准及日前残差块情景，原预测占65%；只观察1天，不把同日块一致性解释为跨日规律。',
    body='''ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.85, 1.15)
lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip((ha - hf)[:, :, 2], -280.0, 280.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.25 * (lb - 1.0)
x[:, :, 2] += 0.45 * db + 0.05 * (dr - db)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.65, np.full(len(hf), 0.35 / len(hf))])''')

record(BRANCH, WEEK, 2,
    '负荷比四块1.0145、1.0365、1.0019、1.0155，缺额成本1287.09；日前MAE3.24且价差符号无误。由固定策略仅引入小幅日均与块负荷比校准，原预测占85%，不凭1天小价格误差扩展价格模型。',
    body='''ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.94, 1.06)
ld = ratio.mean(axis=1, keepdims=True)
lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.30 * (ld - 1.0) + 0.10 * (lb - ld)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.85, np.full(len(hf), 0.15 / len(hf))])''')

record(BRANCH, WEEK, 3,
    '负荷四块实际减预测为-17.30、-11.88、-9.39、-41.40，超额成本28926.03；日前残差块正负交替且MAE104.11。沿已部署策略提高晚间负荷块修正，其余块温和增加，并把日前块内扰动0.10降至0.06；仅单日证据，保留65%原预测。',
    edits=[('x[:, :, 0] += 0.45 * lb + 0.05 * (lr - lb)',
            'x[:, :, 0] += np.repeat(np.array([0.50, 0.50, 0.55, 0.65]), 6)[None, :] * lb + 0.05 * (lr - lb)'),
           ('x[:, :, 2] += 0.55 * db + 0.10 * (dr - db)',
            'x[:, :, 2] += 0.55 * db + 0.06 * (dr - db)')])

record(BRANCH, WEEK, 4,
    '负荷MAE1.43且块负荷比0.998至1.011；中长期价格各块低估1.58至2.11，日前块残差混合且MAE24.27。由固定策略增加半幅日均中长期校准与四分之一日前块残差，情景仅15%；1天不足以支持负荷改造。',
    body='''r = ha - hf
td = np.clip(r[:, :, 1], -6.0, 6.0).mean(axis=1, keepdims=True)
dr = np.clip(r[:, :, 2], -60.0, 60.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.50 * td
x[:, :, 2] += 0.25 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.85, np.full(len(hf), 0.15 / len(hf))])''')

record(BRANCH, WEEK, 5,
    '负荷MAE1.12，缺额110.31、超额139.20；中长期四块均低估0.90至1.63，日前后两块高估10.70和8.37。由固定策略仅加入收缩价格日均与块偏差情景，原预测占85%；单日证据不支持追随每小时噪声。',
    body='''r = ha - hf
td = np.clip(r[:, :, 1], -5.0, 5.0).mean(axis=1, keepdims=True)
dr = np.clip(r[:, :, 2], -45.0, 45.0)
dd = dr.mean(axis=1, keepdims=True)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.45 * td
x[:, :, 2] += 0.20 * dd + 0.15 * (db - dd)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.85, np.full(len(hf), 0.15 / len(hf))])''')

record(BRANCH, WEEK, 6,
    '负荷MAE0.99；中长期各块低估约1.15至1.46，日前中间两块高估59.14和81.49且价差错5小时。沿部署代码把日前块增益0.30调为0.40、中长期日均0.25调为0.40，保留0.04块内项及70%原预测；单日不能确证后续同向。',
    edits=[('x[:, :, 1] += 0.25 * td','x[:, :, 1] += 0.40 * td'),
           ('x[:, :, 2] += 0.30 * db + 0.04 * (dr - db)',
            'x[:, :, 2] += 0.40 * db + 0.04 * (dr - db)')])

record(BRANCH, WEEK, 7,
    '负荷比四块0.932至0.952，当前缺额为0、超额304.76；日前块残差-63.26、23.00、61.67、-63.66且MAE114.01。保留原负荷校准，把日前块增益0.25升至0.35、块内扰动0.14降至0.06，限制单日小时噪声影响；没有跨日确定性证据。',
    edits=[('x[:, :, 2] += 0.25 * day + 0.14 * (dr - day)',
            'x[:, :, 2] += 0.35 * day + 0.06 * (dr - day)')])

record(BRANCH, WEEK, 8,
    '四块负荷比0.907至0.933且超额成本19070.55，日前各块低估28.28至37.39；沿部署代码把负荷块修正0.50升至0.70，校准情景总权重0.30增至0.35，保留原日前日均结构。只是1天同向观察，不外推多日偏差。',
    edits=[('x[:, :, 0] *= 1.0 + 0.50 * (lb - 1.0) + 0.03 * (ratio - lb)',
            'x[:, :, 0] *= 1.0 + 0.70 * (lb - 1.0) + 0.03 * (ratio - lb)'),
           ('np.r_[0.70, np.full(len(hf), 0.30 / len(hf))]',
            'np.r_[0.65, np.full(len(hf), 0.35 / len(hf))]')])

record(BRANCH, WEEK, 9,
    '负荷块比0.991至0.998，小时比标准差0.024；日前MAE4.77且价差符号无误。单日负荷均值接近中性，部署代码日均负荷增益0.40收缩至0.30，校准权重0.25降至0.20；不据超额3343.41单独认定某种校准有害。',
    edits=[('x[:, :, 0] *= 1.0 + 0.40 * (ld - 1.0) + 0.15 * (lb - ld)',
            'x[:, :, 0] *= 1.0 + 0.30 * (ld - 1.0) + 0.15 * (lb - ld)'),
           ('np.r_[0.75, np.full(len(hf), 0.25 / len(hf))]',
            'np.r_[0.80, np.full(len(hf), 0.20 / len(hf))]')])

record(BRANCH, WEEK, 10,
    '负荷MAE0.99而日前MAE188.93，12小时价差符号错；日前第三块低估238.35，末块高估87.07。沿部署策略将日前块增益分时设为0.30、0.35、0.50、0.30，块内项0.08降至0.04，保留原预测75%；1天不支持全面放大价格残差。',
    edits=[('x[:, :, 2] += 0.35 * db + 0.08 * (dr - db)',
            'x[:, :, 2] += np.repeat(np.array([0.30, 0.35, 0.50, 0.30]), 6)[None, :] * db + 0.04 * (dr - db)')])

record(BRANCH, WEEK, 11,
    '日前四块实际减预测为36.29至44.96，而负荷块残差异号、小时负荷比标准差0.200；沿部署代码把日前改为0.60日均加0.15块偏离，负荷块内项0.10收缩至0.04，保留60%原预测。仅1天内价格偏差较一致，不据此宣称跨日持续。',
    edits=[('db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)',
            'db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    dd = dr.mean(axis=1, keepdims=True)'),
           ('x[:, :, 0] += 0.50 * lb + 0.10 * (lr - lb)',
            'x[:, :, 0] += 0.50 * lb + 0.04 * (lr - lb)'),
           ('x[:, :, 2] += 0.50 * db',
            'x[:, :, 2] += 0.60 * dd + 0.15 * (db - dd)')])

record(BRANCH, WEEK, 12,
    '四块负荷比1.074至1.086，缺额成本6404.41；日前四块均低估29.00至32.45且价差错7小时。由固定策略引入日均为主的负荷比和日前残差联合情景，校准权重45%；该同日一致性仅支持收缩修改，不足以确认未来方向。',
    body='''ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.85, 1.15)
ld = ratio.mean(axis=1, keepdims=True)
lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip((ha - hf)[:, :, 2], -80.0, 80.0)
dd = dr.mean(axis=1, keepdims=True)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.75 * (ld - 1.0) + 0.15 * (lb - ld)
x[:, :, 2] += 0.65 * dd + 0.10 * (db - dd)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.55, np.full(len(hf), 0.45 / len(hf))])''')

record(BRANCH, WEEK, 13,
    '负荷MAE1.13；日前块残差63.14、108.17、-2.88、95.11，小时MAE171.61且价差错10小时。沿部署代码将日前块增益改为0.45、0.55、0.30、0.50，同时块内项0.05降至0.03；保留65%原预测，承认1天不足以识别大幅小时误差的未来形状。',
    edits=[('x[:, :, 2] += 0.45 * db + 0.05 * (dr - db)',
            'x[:, :, 2] += np.repeat(np.array([0.45, 0.55, 0.30, 0.50]), 6)[None, :] * db + 0.03 * (dr - db)')])

record(BRANCH, WEEK, 14,
    '负荷四块比0.981至0.988且超额成本5228.64；中长期各块高估2.79至3.07，日前MAE116.69但块均值仅-15.57至18.11。由固定策略增加小幅负荷日均与中长期日均校准，日前仅保留0.20块项，原预测75%；1天不支持追逐大幅块内价格噪声。',
    body='''ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.95, 1.05)
ld = ratio.mean(axis=1, keepdims=True)
r = ha - hf
td = np.clip(r[:, :, 1], -7.0, 7.0).mean(axis=1, keepdims=True)
dr = np.clip(r[:, :, 2], -220.0, 220.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.45 * (ld - 1.0)
x[:, :, 1] += 0.65 * td
x[:, :, 2] += 0.20 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 15,
    '负荷首块实际高于预测4.84、其余块低于预测1.36至3.35，超额成本8441.98；日前MAE5.08，中长期块残差均为负。由固定策略增加收缩的分块负荷残差与中长期日均校准，校准情景25%；仅1天且负荷方向不同，不用单一全日负荷比例替代块差异。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -15.0, 15.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
td = np.clip(r[:, :, 1], -6.0, 6.0).mean(axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.40 * lb + 0.05 * (lr - lb)
x[:, :, 1] += 0.40 * td
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 16,
    '四块负荷比1.090至1.097，当前缺额17.55且超额为0；日前各块高估14.21至131.91并有5小时价差符号错。保留部署负荷校准，将日前块增益0.25升至0.40、块内项0.05降至0.03；单日只支持偏向块均值的价格修正，不证明负荷校准因果效果。',
    edits=[('x[:, :, 2] += 0.25 * db + 0.05 * (dr - db)',
            'x[:, :, 2] += 0.40 * db + 0.03 * (dr - db)')])

record(BRANCH, WEEK, 17,
    '负荷块残差-39.53、7.07、13.15、-11.74，小时负荷比标准差0.198，超额成本7286.77；沿部署代码将负荷块增益改为0.60、0.45、0.50、0.50，块内项0.10降至0.04。价格结构保留，1天内负荷异号与分散性不支持整日同向或完整小时复制。',
    edits=[('x[:, :, 0] += 0.45 * lb + 0.10 * (lr - lb)',
            'x[:, :, 0] += np.repeat(np.array([0.60, 0.45, 0.50, 0.50]), 6)[None, :] * lb + 0.04 * (lr - lb)')])

record(BRANCH, WEEK, 18,
    '负荷MAE1.03；日前块实际减预测为-54.12、-96.99、5.24、-148.60且价差错8小时。由固定策略引入日前分块残差，末块增益0.50、第三块0.25，另加轻微中长期日均校准；原预测占65%，仅1天观察不认定价差翻转会延续。',
    body='''r = ha - hf
dr = np.clip(r[:, :, 2], -300.0, 300.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
td = np.clip(r[:, :, 1], -6.0, 6.0).mean(axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.20 * td
x[:, :, 2] += np.repeat(np.array([0.35, 0.45, 0.25, 0.50]), 6)[None, :] * db + 0.05 * (dr - db)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.65, np.full(len(hf), 0.35 / len(hf))])''')

record(BRANCH, WEEK, 19,
    '负荷MAE26.28、小时比标准差0.163，块残差-4.75、-13.69、0.37、-8.26且超额成本54075.75；日前MAE4.08，中长期各块低估约2.23至2.48。由固定策略引入截幅负荷联合残差并保留少量块内差异，叠加中长期日均校准，原预测65%；1天不足以将超额成本归因于特定机制。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -60.0, 60.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
td = np.clip(r[:, :, 1], -6.0, 6.0).mean(axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.45 * lb + 0.15 * (lr - lb)
x[:, :, 1] += 0.60 * td
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.65, np.full(len(hf), 0.35 / len(hf))])''')

record(BRANCH, WEEK, 20,
    '负荷块残差-6.23、5.88、-20.82、-2.82且超额成本29697.45；日前MAE4.42且价差符号全对，中长期各块低估1.19至2.00。由固定策略加入分块负荷情景，第三块较大修正，并轻调中长期日均；校准占35%，单日混合负荷偏差不作跨日规律解释。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -40.0, 40.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
td = np.clip(r[:, :, 1], -6.0, 6.0).mean(axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += np.repeat(np.array([0.40, 0.35, 0.65, 0.35]), 6)[None, :] * lb + 0.08 * (lr - lb)
x[:, :, 1] += 0.40 * td
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.65, np.full(len(hf), 0.35 / len(hf))])''')

record(BRANCH, WEEK, 21,
    '前三块负荷实际减预测为-16.63、-16.56、-13.12，末块29.59，小时比标准差0.178；超额20285.82、负偏差6607.82。保留部署两段报价结构，将负荷块增益改为0.60、0.60、0.55、0.65，块内项0.25降至0.12；仅1天混合误差，不据成本断言报价成因。',
    edits=[('x[:, :, 0] = current[None, :, 0] + 0.45 * lb + 0.25 * (lr - lb)',
            'x[:, :, 0] = current[None, :, 0] + np.repeat(np.array([0.60, 0.60, 0.55, 0.65]), 6)[None, :] * lb + 0.12 * (lr - lb)')])

record(BRANCH, WEEK, 22,
    '负荷四块残差18.95、11.72、8.58、-3.55，小时比标准差0.173；日前四块高估35.88至37.77。保留日前日中位数与两段报价，将负荷样本块项0.50升至0.60、块内项0.15降至0.08，中心负荷块项0.35升至0.45；单日异号与小时分散性仅支持温和块校准。',
    edits=[('x[:, :, 0] = current[None, :, 0] + 0.50 * lb + 0.15 * (lr - lb)',
            'x[:, :, 0] = current[None, :, 0] + 0.60 * lb + 0.08 * (lr - lb)'),
           ('center[:, 0] = current[:, 0] + 0.35 * np.repeat(np.median(lr.reshape(len(hf), 4, 6), axis=(0, 2)), 6)',
            'center[:, 0] = current[:, 0] + 0.45 * np.repeat(np.median(lr.reshape(len(hf), 4, 6), axis=(0, 2)), 6)')])

record(BRANCH, WEEK, 23,
    '负荷块残差-15.27、9.80、-14.68、-1.58，超额成本34467.32；日前块残差异号且价差错4小时。沿部署两段策略只调整负荷，首、第三块增益0.75，第二块0.55、末块0.50，块内项0.12降至0.08；保留65%原预测，1天不能确定同类误差会重复。',
    edits=[('x[:, :, 0] += 0.60 * lb + 0.12 * (lr - lb)',
            'x[:, :, 0] += np.repeat(np.array([0.75, 0.55, 0.75, 0.50]), 6)[None, :] * lb + 0.08 * (lr - lb)')])

record(BRANCH, WEEK, 24,
    '负荷四块比1.015至1.030且缺额1042.26，中长期各块低估1.25至2.10；日前MAE82.54但价差符号仅错1小时。沿部署策略将负荷日中位数增益0.50升至0.65、中长期块增益0.40升至0.55，保留原日前项和70%原预测；单日证据不支持全面增强价格波动。',
    edits=[('x[:, :, 0] *= 1.0 + 0.50 * (lc - 1.0) + 0.10 * (lb - lc)',
            'x[:, :, 0] *= 1.0 + 0.65 * (lc - 1.0) + 0.10 * (lb - lc)'),
           ('x[:, :, 1] += 0.40 * tb','x[:, :, 1] += 0.55 * tb')])

record(BRANCH, WEEK, 25,
    '四块日前均低估4.59至21.39、中长期均高估0.81至2.29，价差修正方向同日一致；负荷块比1.013至1.025且缺额、超额均为0。沿部署代码将价差位置的日中位数池化权重0.10升至0.35、块权重降至0.65，情景偏离项0.15降至0.08；保留负荷与两段接口，不把1天一致性视为长期稳定。',
    edits=[('loc = 0.10 * day_location + 0.90 * block_location',
            'loc = 0.35 * day_location + 0.65 * block_location'),
           ('spread_adjust = 0.75 * loc[None] + 0.15 * (se - np.median(se, axis=0)[None])',
            'spread_adjust = 0.75 * loc[None] + 0.08 * (se - np.median(se, axis=0)[None])')])

record(BRANCH, WEEK, 26,
    '日前四块低估2.96至6.35、MAE5.80且价差符号无误，负荷MAE1.21；沿部署代码将常规日前情景改为0.65中心加0.35去中心扰动，保留小权重尾部情景及原两价端点网格。仅1天的小误差支持收缩，不据当日表现宣称原模型过度校准。',
    edits=[('regular[:, :, 2] -= 0.15 * center[None, :, 2]',
            'regular[:, :, 2] = current[None, :, 2] + 0.65 * center[None, :, 2] + 0.35 * (regular[:, :, 2] - current[None, :, 2] - center[None, :, 2])')])

record(BRANCH, WEEK, 27,
    '负荷首末块实际减预测-22.78和-51.22，中间块-4.50和-6.20；超额8685.21，价差符号24小时均正确。沿部署两段模型把负荷块增益设为0.90、0.75、0.75、1.00，并将块内项0.15降至0.10；1天支持区分块偏差，不能保证后续首末块仍偏高。',
    edits=[('x[:, :, 0] = current[None, :, 0] + 0.85 * smooth[:, :, 0] + 0.15 * (r[:, :, 0] - smooth[:, :, 0])',
            'x[:, :, 0] = current[None, :, 0] + np.repeat(np.array([0.90, 0.75, 0.75, 1.00]), 6)[None, :] * smooth[:, :, 0] + 0.10 * (r[:, :, 0] - smooth[:, :, 0])')])

record(BRANCH, WEEK, 28,
    '日前各块高估11.61至53.54，价差错2小时；负荷比1.019至1.028，小时比标准差0.0064。沿部署代码仅将日前块增益0.45升至0.55、块内项0.04降至0.02，保留负荷及中长期结构和65%原预测；1天同向价格偏差只支持小幅修改。',
    edits=[('x[:, :, 2] += 0.45 * db + 0.04 * (dr - db)',
            'x[:, :, 2] += 0.55 * db + 0.02 * (dr - db)')])

record(BRANCH, WEEK, 29,
    '负荷首末块低估17.18和21.88、中间块低估5.86和0.56，小时比标准差0.115；日前MAE3.85且价差符号无误。沿部署代码将负荷位置增益0.35升至0.50，逐情景比率偏离项0.20降至0.10；保留价格模型，单日超额8986.33与负偏差5298.34不能提供因果归因。',
    edits=[('location = 1.0 + 0.35 * (0.10 * np.median(ratio) + 0.90 * load_block - 1.0)',
            'location = 1.0 + 0.50 * (0.10 * np.median(ratio) + 0.90 * load_block - 1.0)'),
           ('x[:, :, 0] = current[None, :, 0] * (location + 0.20 * (ratio - np.median(ratio, axis=0)[None]))',
            'x[:, :, 0] = current[None, :, 0] * (location + 0.10 * (ratio - np.median(ratio, axis=0)[None]))')])

record(BRANCH, WEEK, 30,
    '负荷四块比1.017至1.041，缺额1687.58；中长期各块低估1.04至1.31，日前块残差混合且MAE20.17。由固定策略新增半幅以下负荷块修正、中长期日均及小幅日前块情景，原预测75%；1天证据不足以采用完整价格残差。',
    body='''r = ha - hf
ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.90, 1.10)
lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
td = np.clip(r[:, :, 1], -5.0, 5.0).mean(axis=1, keepdims=True)
dr = np.clip(r[:, :, 2], -60.0, 60.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.45 * (lb - 1.0) + 0.05 * (ratio - lb)
x[:, :, 1] += 0.50 * td
x[:, :, 2] += 0.20 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 31,
    '负荷各块低估9.04至15.31，块比1.051至1.094；日前块残差异号、价差仅错1小时。沿部署的对称情景模型，将负荷中心系数0.50升至0.70、对称负荷扰动0.35降至0.25，保留价格中心和端点报价；单日同向偏差支持中心修正，但不构成多日持续证据。',
    edits=[('center[:, 0] = 0.5 * current[:, 0] * (np.median(ratio, axis=0) - 1.0)',
            'center[:, 0] = 0.70 * current[:, 0] * (np.median(ratio, axis=0) - 1.0)'),
           ('d[:, :, 0] = 0.35 * current[None, :, 0] * (ratio - np.median(ratio, axis=0)[None])',
            'd[:, :, 0] = 0.25 * current[None, :, 0] * (ratio - np.median(ratio, axis=0)[None])')])

record(BRANCH, WEEK, 32,
    '日前四块均高估9.81至12.45，负荷块比0.999至1.018；沿部署代码将日前0.80块项改为0.65日中位数加0.15块项，块内扰动0.05降至0.02，保留中长期修正与65%原预测。1天块间差异小，只支持较多池化而非未来偏差确定性。',
    edits=[('db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)',
            'db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    dc = np.median(dr, axis=1, keepdims=True)'),
           ('x[:, :, 2] += 0.80 * db + 0.05 * (dr - db)',
            'x[:, :, 2] += 0.65 * dc + 0.15 * db + 0.02 * (dr - db)')])

record(BRANCH, WEEK, 33,
    '负荷四块实际减预测均为负，块比0.990至0.999、超额1807.29；日前各块低估8.12至13.04且价差符号无误。沿部署策略保留价格校准，将负荷块中心增益0.40升至0.55、情景比率偏离项0.10降至0.05；单日小幅负荷偏差只支持小幅调整。',
    edits=[('x[:, :, 0] *= 1.0 + 0.40 * (load_block[None] - 1.0) + 0.10 * (ratio - np.median(ratio, axis=0)[None])',
            'x[:, :, 0] *= 1.0 + 0.55 * (load_block[None] - 1.0) + 0.05 * (ratio - np.median(ratio, axis=0)[None])')])

record(BRANCH, WEEK, 34,
    '负荷块比0.994至1.016且MAE2.98，日前MAE3.98、中长期MAE0.78，价差符号全对；沿部署两段策略把负荷情景偏离项0.20降至0.08，原预测权重0.50升至0.60。只有1天接近原预测的证据，采用更保守扰动而不声称已证明校准有害。',
    edits=[('x[:, :, 0] = current[None, :, 0] * (1.0 + 0.30 * (load_center[None] - 1.0) + 0.20 * (ratio - median[None]))',
            'x[:, :, 0] = current[None, :, 0] * (1.0 + 0.30 * (load_center[None] - 1.0) + 0.08 * (ratio - median[None]))'),
           ('np.r_[0.50, np.full(len(hf), 0.50 / len(hf))]',
            'np.r_[0.60, np.full(len(hf), 0.40 / len(hf))]')])

record(BRANCH, WEEK, 35,
    '负荷四块高估18.84至22.66、超额成本34164.43，日前四块高估32.33至40.95；沿部署代码把两组负荷块中心增益0.65升至0.80，常规与尾部负荷扰动分别从0.20、0.30降至0.15、0.20。价格结构保持，1天内同向负荷误差不能保证下一日仍成立。',
    edits=[('regular[:, :, 0] = current[None, :, 0] + 0.65 * block_center[None, :, 0] + 0.20 * (r[:, :, 0] - center[None, :, 0])',
            'regular[:, :, 0] = current[None, :, 0] + 0.80 * block_center[None, :, 0] + 0.15 * (r[:, :, 0] - center[None, :, 0])'),
           ('full[:, :, 0] = current[None, :, 0] + 0.65 * block_center[None, :, 0] + 0.30 * (r[:, :, 0] - center[None, :, 0])',
            'full[:, :, 0] = current[None, :, 0] + 0.80 * block_center[None, :, 0] + 0.20 * (r[:, :, 0] - center[None, :, 0])')])

record(BRANCH, WEEK, 36,
    '中长期四块实际减预测均负，为-0.90、-0.37、-2.01、-0.77，小时MAE1.86；日前MAE2.63且价差符号全对。沿部署策略把中长期块与日均混合从各半改为0.30块加0.70日均，小时扰动0.05降至0.02；保留负荷及报价结构，单日只能支持有限池化。',
    edits=[('lt_block = 0.50 * np.repeat(r[:, :, 1].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1) + 0.50 * r[:, :, 1].mean(axis=1, keepdims=True)',
            'lt_block = 0.30 * np.repeat(r[:, :, 1].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1) + 0.70 * r[:, :, 1].mean(axis=1, keepdims=True)'),
           ('x[:, :, 1] = current[None, :, 1] + 0.60 * lt_block + 0.05 * (r[:, :, 1] - lt_block)',
            'x[:, :, 1] = current[None, :, 1] + 0.60 * lt_block + 0.02 * (r[:, :, 1] - lt_block)')])

record(BRANCH, WEEK, 37,
    '日前四块高估22.29至39.71，中长期各块低估1.56至2.85，负荷MAE1.44；沿部署代码保留收缩日中位数及块价格结构，将校准情景权重0.25升至0.35、原预测保留0.65。1天内价差修正方向一致仅支持温和增加校准权重。',
    edits=[('np.r_[0.75, np.full(len(hf), 0.25 / len(hf))]',
            'np.r_[0.65, np.full(len(hf), 0.35 / len(hf))]')])

record(BRANCH, WEEK, 38,
    '四块负荷比1.088至1.092且小时比标准差0.0064，缺额6142.84；日前残差三负一正，块残差方向混合且MAE123.73。沿部署代码将校准权重0.50升至0.60，同时日前块内扰动0.15降至0.06，保留0.35块项；单日负荷方向明确但价格小时形状不确定。',
    edits=[('x[:, :, 2] += 0.35 * db + 0.15 * (dr - db)',
            'x[:, :, 2] += 0.35 * db + 0.06 * (dr - db)'),
           ('np.r_[0.50, np.full(len(hf), 0.50 / len(hf))]',
            'np.r_[0.40, np.full(len(hf), 0.60 / len(hf))]')])

record(BRANCH, WEEK, 39,
    '负荷块残差-8.40、-13.08、11.25、0.55，超额20374.55；日前MAE112.37且块残差异号。沿部署策略将负荷块增益设为0.50、0.55、0.50、0.35并缩小块内项至0.05，日前块增益0.35且块内项0.03；保留75%原预测，1天不支持复制完整小时误差。',
    edits=[('x[:, :, 0] += 0.40 * lb + 0.10 * (lr - lb)',
            'x[:, :, 0] += np.repeat(np.array([0.50, 0.55, 0.50, 0.35]), 6)[None, :] * lb + 0.05 * (lr - lb)'),
           ('x[:, :, 2] += 0.30 * db + 0.08 * (dr - db)',
            'x[:, :, 2] += 0.35 * db + 0.03 * (dr - db)')])

record(BRANCH, WEEK, 40,
    '负荷块比0.979至0.990；日前第三块高估119.79、其余块均值仅低估1.13至6.93，小时MAE149.90且价差错6小时。沿部署策略将日前块增益改为0.30、0.25、0.65、0.30，块内项0.08降至0.03，保留负荷结构；单日集中块误差不能验证未来同一形状。',
    edits=[('x[:, :, 2] += 0.60 * db + 0.08 * (dr - db)',
            'x[:, :, 2] += np.repeat(np.array([0.30, 0.25, 0.65, 0.30]), 6)[None, :] * db + 0.03 * (dr - db)')])

record(BRANCH, WEEK, 41,
    '负荷比首块0.9485，其余块0.9233至0.9286，超额1676.71；日前MAE4.09且价差符号无误。沿部署代码保留完整日中位数负荷修正，将日内负荷块偏离增益0.05升至0.15，刻画首块与其余块差别；仅1天的局部差异，不认定这一形状跨日持续。',
    edits=[('x[:, :, 0] = current[None, :, 0] * (1.0 + 1.00 * (lc - 1.0) + 0.05 * (lb - lc))',
            'x[:, :, 0] = current[None, :, 0] * (1.0 + 1.00 * (lc - 1.0) + 0.15 * (lb - lc))')])

record(BRANCH, WEEK, 42,
    '日前四块高估24.62至29.72，中长期各块低估2.06至2.35，负荷块比1.011至1.017；沿部署代码只把日前日中位数增益0.60升至0.75，保留75%原预测及负荷、中长期项。1天块间较一致仅支持温和位置修正，不足以确定未来误差。',
    edits=[('x[:, :, 2] += 0.60 * dc','x[:, :, 2] += 0.75 * dc')])

record(BRANCH, WEEK, 43,
    '负荷MAE36.36、小时比标准差0.286，日前MAE122.61且价差错11小时；负荷和日前块残差均有正负，不能采用全日单向修正。沿部署端点两价模型，将负荷块项0.50升至0.55、块内项0.20降至0.08，日前块项0.35升至0.45、块内项0.15降至0.06；仅单日证据，原预测仍占75%。',
    edits=[('x[:, :, 0] += 0.50 * lb + 0.20 * (lr - lb)',
            'x[:, :, 0] += 0.55 * lb + 0.08 * (lr - lb)'),
           ('x[:, :, 2] += 0.35 * db + 0.15 * (dr - db)',
            'x[:, :, 2] += 0.45 * db + 0.06 * (dr - db)')])

record(BRANCH, WEEK, 44,
    '负荷小时比标准差0.169，第二块平均负荷残差仅0.80而平均比为1.057，末块残差20.59；日前MAE6.25且价差符号全对。沿部署代码把负荷比例校准替换为截幅50MW的加性残差，采用0.65块项加0.08块内项，避免将平均比直接等同平均负荷偏差；只观察1天，价格及情景权重保持。',
    edits=[('x[:, :, 0] *= 1.0 + 1.00 * (lb - 1.0) + 0.02 * (ratio - lb)',
            'lr = np.clip((ha - hf)[:, :, 0], -50.0, 50.0)\n    load_delta_block = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    x[:, :, 0] += 0.65 * load_delta_block + 0.08 * (lr - load_delta_block)')])

record(BRANCH, WEEK, 45,
    '日前四块残差-71.85、-36.06、40.84、14.40且价差错5小时，中长期四块均高估1.32至1.90；负荷块残差方向混合、超额9973.92。由固定策略新增收缩分块负荷与日前联合情景、中长期日均修正，原预测70%；1天不足以使用未经收缩的小时残差。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -15.0, 15.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
td = np.clip(r[:, :, 1], -5.0, 5.0).mean(axis=1, keepdims=True)
dr = np.clip(r[:, :, 2], -220.0, 220.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.35 * lb + 0.05 * (lr - lb)
x[:, :, 1] += 0.55 * td
x[:, :, 2] += 0.35 * db + 0.04 * (dr - db)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.70, np.full(len(hf), 0.30 / len(hf))])''')

record(BRANCH, WEEK, 46,
    '负荷四块残差-1.02、7.69、19.51、-7.78，小时比标准差0.196，超额18610.99；中长期MAE0.48且价差符号全对。沿部署策略将负荷截幅35MW改为40MW，块增益0.30、0.50、0.65、0.45，块内项0.15降至0.08；保留价格结构与70%原预测，1天只支持局部块修正。',
    edits=[('lr = np.clip(r[:, :, 0], -35.0, 35.0)',
            'lr = np.clip(r[:, :, 0], -40.0, 40.0)'),
           ('x[:, :, 0] += 0.40 * lb + 0.15 * (lr - lb)',
            'x[:, :, 0] += np.repeat(np.array([0.30, 0.50, 0.65, 0.45]), 6)[None, :] * lb + 0.08 * (lr - lb)')])

record(BRANCH, WEEK, 47,
    '日前四块残差118.64、-82.59、41.63、-95.98且价差错11小时；中长期各块低估1.76至4.84，负荷首块低估35.77。沿部署策略保留负荷，将中长期块增益0.40升至0.55，日前块增益0.35升至0.45、块内扰动0.10降至0.04；单日价格交替偏差不支持全日平移。',
    edits=[('x[:, :, 1] += 0.40 * tb','x[:, :, 1] += 0.55 * tb'),
           ('x[:, :, 2] += 0.35 * db + 0.10 * (dr - db)',
            'x[:, :, 2] += 0.45 * db + 0.04 * (dr - db)')])

record(BRANCH, WEEK, 48,
    '负荷块残差-3.22、16.78、1.67、26.32，小时比标准差0.132；日前四块低估8.41至15.76且MAE11.95。沿部署策略将负荷位置的小时中位数与块中位数权重由0.25/0.75改为0.10/0.90，情景比率偏离项0.15降至0.08；保留价格校准，1天混合负荷偏差不支持完整小时形状外推。',
    edits=[('load_location = 0.25 * hour_ratio + 0.75 * load_block',
            'load_location = 0.10 * hour_ratio + 0.90 * load_block'),
           ('x[:, :, 0] = current[None, :, 0] * (1.0 + 0.60 * (load_location[None] - 1.0) + 0.15 * (ratio - hour_ratio[None]))',
            'x[:, :, 0] = current[None, :, 0] * (1.0 + 0.60 * (load_location[None] - 1.0) + 0.08 * (ratio - hour_ratio[None]))')])

record(BRANCH, WEEK, 49,
    '负荷四块比0.930至0.934、小时比标准差0.0063，超额2609.00；日前MAE5.07且价差符号全对。沿部署代码把负荷日中位数项0.85升至0.95、块项0.10降至0.05、块内项0.02降至0.01，合计位置修正温和增加并更多池化；保留压力情景，1天一致性不等于跨日稳定。',
    edits=[('x[:, :, 0] = current[None, :, 0] * (1.0 + 0.85 * (np.median(ratio, axis=1, keepdims=True) - 1.0) + 0.10 * (load_sample_block - 1.0) + 0.02 * (ratio - load_sample_block))',
            'x[:, :, 0] = current[None, :, 0] * (1.0 + 0.95 * (np.median(ratio, axis=1, keepdims=True) - 1.0) + 0.05 * (load_sample_block - 1.0) + 0.01 * (ratio - load_sample_block))')])

record(BRANCH, WEEK, 50,
    '负荷MAE1.00且块比0.997至1.004；中长期各块低估1.88至3.06，日前块残差-4.59、10.54、13.07、-11.51且价差错4小时。沿部署代码将中长期日中位数增益0.65升至0.75，日前块增益0.15升至0.25、块内项0.05降至0.02；保留80%原预测，单日仅支持小幅分块价格修正。',
    edits=[('x[:, :, 1] += 0.65 * ltc','x[:, :, 1] += 0.75 * ltc'),
           ('x[:, :, 2] += 0.15 * db + 0.05 * (dr - db)',
            'x[:, :, 2] += 0.25 * db + 0.02 * (dr - db)')])
