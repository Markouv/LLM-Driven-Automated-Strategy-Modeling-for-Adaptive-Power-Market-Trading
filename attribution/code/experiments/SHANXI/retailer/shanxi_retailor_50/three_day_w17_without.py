"""Explicit week-17 without-attribution proposals; one authored change per case."""
from record_three_day_proposals import record

BRANCH = 'without_attribution'
WEEK = 17

record(BRANCH, WEEK, 1,
    '日前小时噪声大而日均残差接近零；实际减预测日均-5.51、MAE201.35，首末六小时块为+87.05/-112.02；保留0.30分块校准，把块内日前系数0.20降至0.10，避免把这一天的小时波动充分外推。仅一天证据，不能断言跨日偏差。',
    edits=[('x[:, :, 2] += 0.30 * db + 0.20 * (dr - db)',
            'x[:, :, 2] += 0.30 * db + 0.10 * (dr - db)')])

record(BRANCH, WEEK, 2,
    '负荷均值偏差小且块间方向不同；实际减预测日均+1.61，四块-1.69/+5.28/+4.64/-1.77，负荷比标准差0.0448，日前MAE4.30；保留负荷分块系数0.35，把块内负荷比系数0.15降至0.08，减少小时比率噪声。仅一天证据，不认定这些块方向会持续。',
    edits=[('x[:, :, 0] *= 1.0 + 0.35 * (lb - 1.0) + 0.15 * (ratio - lb)',
            'x[:, :, 0] *= 1.0 + 0.35 * (lb - 1.0) + 0.08 * (ratio - lb)')])

record(BRANCH, WEEK, 3,
    '四个负荷块均为实际低于预测；实际减预测-21.14/-8.73/-20.50/-30.11，均值-20.12，负荷比0.9099，超额成本13844.7；把负荷分块校准0.85提高至0.95，保留0.20块内项和原混合权重，略加强负荷量级纠偏。仅一天证据，不把超额成本归因为单一因素。',
    edits=[('x[:, :, 0] *= 1.0 + 0.85 * (lb - 1.0) + 0.20 * (ratio - lb)',
            'x[:, :, 0] *= 1.0 + 0.95 * (lb - 1.0) + 0.20 * (ratio - lb)')])

record(BRANCH, WEEK, 4,
    '固定策略尚未表达日前不确定性；负荷MAE1.49而日前MAE151.42，日前实际减预测四块-44.25/+16.86/-85.21/+30.42；新增20%权重的七天日前联合历史情景，残差限幅250，分块系数0.35、块内0.10，80%仍为当前预测，负荷及长期价不校准。只有一天观察，不宣称块模式跨日稳定。',
    body='''r = ha - hf
dr = np.clip(r[:, :, 2], -250.0, 250.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 2] += 0.35 * db + 0.10 * (dr - db)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 5,
    '负荷四块均为实际高于预测；实际减预测+3.85/+3.17/+5.67/+7.18，日均+4.97，负荷比1.0290，缺额成本1889.1；把负荷加性分块系数0.50提高到0.65，保留块内0.20及价格建模，用有限幅度回应低估负荷。仅一天证据，不推断日间趋势。',
    edits=[('x[:, :, 0] += 0.50 * lb + 0.20 * (lr - lb)',
            'x[:, :, 0] += 0.65 * lb + 0.20 * (lr - lb)')])

record(BRANCH, WEEK, 6,
    '负荷小时误差远大于均值；实际减预测日均-0.44但MAE26.10，负荷比标准差0.2711，超额成本20900.7；保留负荷残差35限幅及0.45分块项，把块内系数0.15降至0.05，降低小时噪声迁移。日前四块均为负，原日前项保留；仅一天证据，成本不能证明某一校准过量。',
    edits=[('x[:, :, 0] += 0.45 * lb + 0.15 * (lr - lb)',
            'x[:, :, 0] += 0.45 * lb + 0.05 * (lr - lb)')])

record(BRANCH, WEEK, 7,
    '负荷高估方向较清楚但日前误差交替；负荷实际减预测四块均负、比率0.9266，日前四块+50.81/-95.41/+76.08/-102.74且MAE116.08；保留现有负荷修正及日前0.35分块项，把日前块内系数0.15降至0.08，减少小时残差外推。仅一天证据不推出持续性。',
    edits=[('x[:, :, 2] += 0.35 * day + 0.15 * (r[:, :, 2] - day)',
            'x[:, :, 2] += 0.35 * day + 0.08 * (r[:, :, 2] - day)')])

record(BRANCH, WEEK, 8,
    '日前四块均为实际低于预测；实际减预测-75.69/-129.11/-51.02/-41.33，日均-74.29且MAE125.04；把日前分块系数0.60提高到0.70，块内0.15及30%历史情景权重不变，以保守幅度补足方向性纠偏。负荷比0.9794、标准差0.0101，负荷项保留；仅一天证据。',
    edits=[('x[:, :, 2] += 0.60 * db + 0.15 * (r[:, :, 2] - db)',
            'x[:, :, 2] += 0.70 * db + 0.15 * (r[:, :, 2] - db)')])

record(BRANCH, WEEK, 9,
    '日前预测误差很小；日前MAE4.08、实际减预测均值-1.63，四块+0.55/-6.44/+0.14/-0.78；把日前分块/块内系数0.30/0.25改为0.15/0.10，减少在近准确价格预测上的历史扰动，负荷及长期价项保留。仅一天证据，不能断言以后仍准确。',
    edits=[('x[:, :, 2] += 0.30 * db + 0.25 * (dr - db)',
            'x[:, :, 2] += 0.15 * db + 0.10 * (dr - db)')])

record(BRANCH, WEEK, 10,
    '负荷块间抵消且小时误差大；实际减预测四块+1.15/+9.63/-8.94/+8.14，日均+2.50但MAE17.33，超额成本27456.0；负荷加性分块系数由0.70降至0.55，保留0.15块内项及价格设置，减弱这一天块偏差的迁移。仅一天观察，不由成本断定校准因果。',
    edits=[('x[:, :, 0] += 0.70 * lrb + 0.15 * (lr - lrb)',
            'x[:, :, 0] += 0.55 * lrb + 0.15 * (lr - lrb)')])

record(BRANCH, WEEK, 11,
    '固定策略未表示负荷和日前的小时误差；负荷实际减预测四块+15.32/+12.36/+2.77/-2.11、MAE18.16，日前首块+199.53而第二块-55.94、MAE116.83；新增20%历史联合情景，负荷残差限幅45并取0.50分块和0.10块内项，日前限幅200并取0.25分块和0.10块内项，80%保持当前预测。仅一天，不将日均误差当持续偏差。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -45.0, 45.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -200.0, 200.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.50 * lb + 0.10 * (lr - lb)
x[:, :, 2] += 0.25 * db + 0.10 * (dr - db)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 12,
    '负荷与日前同一天呈同方向量级偏差；负荷比1.0789且标准差0.0091，四块负荷残差+11.96至+14.24；日前实际减预测均值与MAE均30.16，四块+27.11至+33.29；从固定策略新增40%联合历史情景，负荷比使用0.85日中位项和0.10小时偏离项，日前使用0.60日中位残差和0.10偏离项，保留60%原预测。仅一天，日中位是在运行期每个历史日内计算，不推断跨日稳定。',
    body='''r = ha - hf
ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.80, 1.25)
lc = np.median(ratio, axis=1, keepdims=True)
dr = np.clip(r[:, :, 2], -120.0, 120.0)
dc = np.median(dr, axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.85 * (lc - 1.0) + 0.10 * (ratio - lc)
x[:, :, 2] += 0.60 * dc + 0.10 * (dr - dc)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.60, np.full(len(hf), 0.40 / len(hf))])''')

record(BRANCH, WEEK, 13,
    '长期价四块均为实际低于预测；实际减预测-0.88/-1.45/-1.73/-2.73，日均-1.70、MAE1.79，而负荷MAE仅0.78；将长期价分块系数0.60提高至0.75，保留0.05块内项和25%历史权重，有限度修正价差位置。仅一天证据，不能推出跨日偏差。',
    edits=[('x[:, :, 1] += 0.60 * ltb + 0.05 * (r[:, :, 1] - ltb)',
            'x[:, :, 1] += 0.75 * ltb + 0.05 * (r[:, :, 1] - ltb)')])

record(BRANCH, WEEK, 14,
    '固定策略面对日前块偏差相互抵消；日前实际减预测四块-189.54/+73.05/+66.27/+71.26，均值仅+5.26，负荷比1.0205且标准差0.0092，长期价四块均负；新增25%历史联合情景，负荷日中位比系数0.50、长期价分块系数0.50、日前限幅300后分块系数0.30，不复制块内价格噪声，75%保持原预测。仅一天，不能推断相同小时模式重复。',
    body='''r = ha - hf
ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.85, 1.20)
lc = np.median(ratio, axis=1, keepdims=True)
ltb = np.repeat(r[:, :, 1].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -300.0, 300.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.50 * (lc - 1.0)
x[:, :, 1] += 0.50 * ltb
x[:, :, 2] += 0.30 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 15,
    '负荷均值接近预测而小时误差仍有波动；负荷实际减预测+0.69、MAE2.64，比率1.0043、标准差0.0197，日前MAE4.23；负荷比块内系数0.25降至0.10，保留0.35分块项与价格设置，减少微小负荷信号中的小时扰动。仅一天证据，不将准确度外推到未来。',
    edits=[('x[:, :, 0] *= 1.0 + 0.35 * (load_block - 1.0) + 0.25 * (ratio - load_block)',
            'x[:, :, 0] *= 1.0 + 0.35 * (load_block - 1.0) + 0.10 * (ratio - load_block)')])

record(BRANCH, WEEK, 16,
    '负荷在一天内呈集中比例低估；实际负荷比1.0970、标准差0.0065，四块实际减预测+14.44至+17.61，缺额成本240.9且超额为零；保留现有单位日中位负荷修正，把历史联合情景权重0.70提高至0.75，当前预测权重0.30降至0.25，避免继续放大单情景比例。日前MAE20.42，仍保持原弱价格项；仅一天证据。',
    edits=[('np.r_[0.30, np.full(len(hf), 0.70 / len(hf))]',
            'np.r_[0.25, np.full(len(hf), 0.75 / len(hf))]')])

record(BRANCH, WEEK, 17,
    '负荷小时误差远大于日均且块间反向；实际减预测日均+0.96、MAE23.48，四块+1.44/-8.80/-7.52/+18.71，负荷比标准差0.2514，超额成本19104.8；把负荷残差限幅由70收至45，再使用原分块及块内系数，限制孤立历史小时对内部负荷的影响。长期价四块均正、日前四块均负，原价格项保留；仅一天证据。',
    edits=[('lr = np.clip(r[:, :, 0], -70.0, 70.0)',
            'lr = np.clip(r[:, :, 0], -45.0, 45.0)')])

record(BRANCH, WEEK, 18,
    '负荷小时误差较大并在第三块反向；实际减预测四块-8.72/-11.29/+7.45/-8.42，日均-5.24、MAE20.33，超额成本27816.1；将负荷块内系数0.20降为0.10，保留0.55分块项，减弱无法由单日确认的小时形状。仅一天证据，成本并不单独识别校准问题。',
    edits=[('x[:, :, 0] += 0.55 * lrb + 0.20 * (lr - lrb)',
            'x[:, :, 0] += 0.55 * lrb + 0.10 * (lr - lrb)')])

record(BRANCH, WEEK, 19,
    '长期价在各块同方向低估；实际减预测四块+2.54/+2.55/+3.27/+1.89，日均与MAE均2.56；把长期价分块系数0.55提高到0.70，块内0.10及30%历史权重保持，微调价差位置。负荷比1.0075、日前均值+4.43而MAE24.88，其余项保留；仅一天证据。',
    edits=[('x[:, :, 1] += 0.55 * ltb + 0.10 * (r[:, :, 1] - ltb)',
            'x[:, :, 1] += 0.70 * ltb + 0.10 * (r[:, :, 1] - ltb)')])

record(BRANCH, WEEK, 20,
    '负荷四个块均为实际低于预测；实际减预测-2.43/-6.95/-12.51/-16.98，均值-9.72，超额成本15939.4而缺额230.6；将加性负荷分块系数0.50提高至0.65，块内0.15和50%原预测权重保持，只加强有限幅度的量级修正。仅一天证据，不将小时排列解释为跨日趋势。',
    edits=[('x[:, :, 0] += 0.50 * lrb + 0.15 * (lr - lrb)',
            'x[:, :, 0] += 0.65 * lrb + 0.15 * (lr - lrb)')])

record(BRANCH, WEEK, 21,
    '平均负荷比与加性误差方向不一致；实际减预测日均-7.40，但平均负荷比1.0104且标准差0.2658，四块+21.51/-13.53/-33.83/-3.76，超额成本78764.3；将样本和中心情景的负荷比校准都改为限幅60的加性残差，样本取0.55分块和0.10块内项，中心取0.50倍的四分之一小时中位与四分之三分块中位组合，避免低预测分母放大。仅一天，不能把成本归因于该比例表示。',
    edits=[('ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])\n    lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    x[:, :, 0] = current[None, :, 0] * (1.0 + 0.55 * (lb - 1.0) + 0.15 * (ratio - lb))',
            'lr = np.clip(r[:, :, 0], -60.0, 60.0)\n    lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    x[:, :, 0] = current[None, :, 0] + 0.55 * lb + 0.10 * (lr - lb)'),
           ('load_block = np.repeat(np.median(ratio.reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    center[:, 0] = current[:, 0] * (1.0 + 0.50 * (0.5 * np.median(ratio, axis=0) + 0.5 * load_block - 1.0))',
            'load_block = np.repeat(np.median(lr.reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    center[:, 0] = current[:, 0] + 0.50 * (0.25 * np.median(lr, axis=0) + 0.75 * load_block)')])

record(BRANCH, WEEK, 22,
    '负荷比例分散但日前量级偏差同向；负荷比1.0770、标准差0.1737，负荷实际减预测四块+13.60/+2.98/+21.46/-0.94，日前四块均约-35至-40；把进入样本和中心的负荷比限制在0.75至1.25，保留原校准系数及接近日中位的日前项，抑制高噪声比例的远端影响。仅一天证据，不否定真实负荷尾部存在。',
    edits=[('ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])',
            'ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.75, 1.25)')])

record(BRANCH, WEEK, 23,
    '日前实际高于预测的块方向一致；实际减预测+16.51/+21.72/+20.65/+25.16，日均+21.01、MAE27.63；把日前分块系数0.65提高到0.75，块内0.20及35%历史权重保持，有限增强价格量级纠偏。负荷块间正负交替且MAE15.90，暂保留已有负荷限幅与缩减；仅一天证据。',
    edits=[('x[:, :, 2] += 0.65 * db + 0.20 * (r[:, :, 2] - db)',
            'x[:, :, 2] += 0.75 * db + 0.20 * (r[:, :, 2] - db)')])

record(BRANCH, WEEK, 24,
    '日前小时误差大于日均偏差；实际减预测日均-18.53、MAE102.68，四块+22.01/+5.20/-57.61/-43.74；样本日前块内系数0.25降至0.12，中心小时中位系数0.15降至0.08，原分块项保留，降低两种情景中的小时形状外推。负荷比0.9367且标准差0.0074，已有负荷修正保留；仅一天证据。',
    edits=[('x[:, :, 2] = current[None, :, 2] + 0.45 * sample_da_block + 0.25 * (r[:, :, 2] - sample_da_block)',
            'x[:, :, 2] = current[None, :, 2] + 0.45 * sample_da_block + 0.12 * (r[:, :, 2] - sample_da_block)'),
           ('center[:, 2] = current[:, 2] + 0.15 * np.median(r[:, :, 2], axis=0) + 0.40 * da_block',
            'center[:, 2] = current[:, 2] + 0.08 * np.median(r[:, :, 2], axis=0) + 0.40 * da_block')])

record(BRANCH, WEEK, 25,
    '负荷在一天内接近共同比例低估；实际负荷比1.0914、标准差0.0086，四块加性残差+14.07至+15.68；把负荷加性分块修正改为限幅0.80至1.25的比率校准，取0.95日中位偏差及0.10小时偏离，保留价格情景和权重，使内部量级随当前负荷变化。仅一天观察，比例结构是待验证设计而非跨日事实。',
    edits=[('x[:, :, 0] += 1.00 * load_block + 0.10 * (r[:, :, 0] - load_block)',
            'ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.80, 1.25)\n    lc = np.median(ratio, axis=1, keepdims=True)\n    x[:, :, 0] *= 1.0 + 0.95 * (lc - 1.0) + 0.10 * (ratio - lc)')])

record(BRANCH, WEEK, 26,
    '负荷预测接近实际；负荷实际减预测-0.62、MAE0.97，比率0.9965且标准差0.0059，长期价实际减预测+1.72、日前+3.63；将常规情景的负荷分块/块内系数0.65/0.15改为0.35/0.05，保留尾部情景及价格项，减少弱负荷信号上的常规扰动。仅一天证据，未据此取消未来不确定性。',
    edits=[('regular[:, :, 0] = current[None, :, 0] + 0.65 * load_block + 0.15 * (r[:, :, 0] - load_block)',
            'regular[:, :, 0] = current[None, :, 0] + 0.35 * load_block + 0.05 * (r[:, :, 0] - load_block)')])

record(BRANCH, WEEK, 27,
    '负荷块方向并不完全一致且小时误差大；实际减预测四块-11.51/-9.09/-4.92/+2.87，日均-5.66但MAE20.68，超额成本16076.7；样本负荷分块系数0.85降至0.65，中心分块中位系数0.75降至0.60，保持块内0.15与价格建模，降低单日块形状迁移的强度。仅一天，不认定成本来自过校准。',
    edits=[('x[:, :, 0] = current[None, :, 0] + 0.85 * smooth[:, :, 0] + 0.15 * (r[:, :, 0] - smooth[:, :, 0])',
            'x[:, :, 0] = current[None, :, 0] + 0.65 * smooth[:, :, 0] + 0.15 * (r[:, :, 0] - smooth[:, :, 0])'),
           ('neutral[:, 0] += 0.75 * np.median(smooth[:, :, 0], axis=0)',
            'neutral[:, 0] += 0.60 * np.median(smooth[:, :, 0], axis=0)')])

record(BRANCH, WEEK, 28,
    '固定策略可加入温和负荷与长期价校准；负荷实际减预测均值-1.55、MAE4.76，四块-1.71/+0.16/-1.69/-2.97；长期价四块均正且均值与MAE均1.89；新增25%历史联合情景，负荷限幅20后取0.40分块与0.10块内项，长期价取0.60分块项，75%保持原预测。日前块正负交替且日均+5.51，暂不校准；仅一天证据。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -20.0, 20.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
ltb = np.repeat(r[:, :, 1].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.40 * lb + 0.10 * (lr - lb)
x[:, :, 1] += 0.60 * ltb
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 29,
    '日前误差均值近零且量级小；实际减预测-0.07、MAE4.11，四块-1.73/+0.03/+0.62/+0.81；把日前分块和历史离差系数均由0.20降至0.10，减少对当前准确价格的扰动，保留四块均为正的长期价校准及原报价网格。仅一天证据，不推断未来仍近零。',
    edits=[('x[:, :, 2] = current[None, :, 2] + 0.20 * da_block[None] + 0.20 * (r[:, :, 2] - center[None, :, 2])',
            'x[:, :, 2] = current[None, :, 2] + 0.10 * da_block[None] + 0.10 * (r[:, :, 2] - center[None, :, 2])')])

record(BRANCH, WEEK, 30,
    '固定策略面对三个负荷块低估；负荷实际减预测四块+7.08/+3.19/-0.03/+4.32，日均+3.64、MAE5.72，缺额成本943.2；新增30%历史负荷情景，负荷残差限幅25后取0.55分块与0.10块内项，70%原预测并保留价格，温和表达量级偏差与小时不确定性。日前均值+1.31但MAE21.39，不作强定向校准；仅一天证据。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -25.0, 25.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.55 * lb + 0.10 * (lr - lb)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.70, np.full(len(hf), 0.30 / len(hf))])''')

record(BRANCH, WEEK, 31,
    '日前四块均为实际高于预测；实际减预测+21.85/+4.59/+9.55/+14.84，日均+12.71、MAE25.92；将共同中心的日前分块系数0.35提高至0.50，保留中心总缩减0.60、小时中位0.10及对称残差两侧，有限移动分布中心。负荷均值-0.88接近零，负荷项保持；仅一天，方向持续性未知。',
    edits=[('center[:, 2] = 0.35 * da_block + 0.10 * center[:, 2]',
            'center[:, 2] = 0.50 * da_block + 0.10 * center[:, 2]')])

record(BRANCH, WEEK, 32,
    '长期价同一天接近共同向下偏移；实际减预测四块-2.88/-2.90/-2.75/-2.57，日均-2.77、MAE2.77；把长期价0.10逐时残差改为0.50日中位残差加0.05小时偏离，较少依赖小时噪声地修正价差。负荷均值-0.29，日前均值-11.18且原已分块校准，均保持；仅一天证据。',
    edits=[('x[:, :, 1] += 0.10 * r[:, :, 1]',
            'ltc = np.median(r[:, :, 1], axis=1, keepdims=True)\n    x[:, :, 1] += 0.50 * ltc + 0.05 * (r[:, :, 1] - ltc)')])

record(BRANCH, WEEK, 33,
    '日前误差为同方向量级偏移；实际减预测日均与MAE均10.43，四块+10.64/+13.07/+9.34/+8.65，负荷MAE1.14且长期价MAE0.87；日前中心正项系数0.35提高到0.50，保留原减去0.05中心的项，净中心系数由0.30到0.45，离差项不变。仅一天，增强幅度保持有限。',
    edits=[('x[:, :, 2] += 0.35 * price_center[None, :, 1] + 0.25 * (r[:, :, 2] - np.median(r[:, :, 2], axis=0)[None])',
            'x[:, :, 2] += 0.50 * price_center[None, :, 1] + 0.25 * (r[:, :, 2] - np.median(r[:, :, 2], axis=0)[None])')])

record(BRANCH, WEEK, 34,
    '负荷比例均值偏差小于小时分散；负荷比1.0114、标准差0.0338，实际减预测均值+1.80、MAE4.88，四块含-0.14且其余为小正值；将历史负荷比离差系数0.20降至0.10，保留0.55位置项和原价格情景，避免放大弱信号周围的小时变化。仅一天，不以超额成本7243.4断言过校准。',
    edits=[('x[:, :, 0] = current[None, :, 0] * (1.0 + 0.55 * (load_center[None] - 1.0) + 0.20 * (ratio - median[None]))',
            'x[:, :, 0] = current[None, :, 0] * (1.0 + 0.55 * (load_center[None] - 1.0) + 0.10 * (ratio - median[None]))')])

record(BRANCH, WEEK, 35,
    '日前四块近似同幅高估；实际减预测-41.96/-36.93/-37.31/-38.88，日均-38.77且MAE38.77；常规日前中心/离差系数0.50/0.40改为0.70/0.20，完整残差组对应0.45/0.55改为0.65/0.30，使两组更偏向有限的共同位置修正。负荷四块均负但小时MAE19.87，负荷项保留；仅一天证据，不能推出跨日稳定。',
    edits=[('regular[:, :, 2] = current[None, :, 2] + 0.50 * block_center[None, :, 2] + 0.40 * (r[:, :, 2] - center[None, :, 2])',
            'regular[:, :, 2] = current[None, :, 2] + 0.70 * block_center[None, :, 2] + 0.20 * (r[:, :, 2] - center[None, :, 2])'),
           ('full[:, :, 2] = current[None, :, 2] + 0.45 * block_center[None, :, 2] + 0.55 * (r[:, :, 2] - center[None, :, 2])',
            'full[:, :, 2] = current[None, :, 2] + 0.65 * block_center[None, :, 2] + 0.30 * (r[:, :, 2] - center[None, :, 2])')])

record(BRANCH, WEEK, 36,
    '日前日均误差近零且小时误差小；实际减预测+0.18、MAE3.90，四块+0.82/+0.12/-1.81/+1.60；样本日前分块/块内系数0.25/0.15改为0.10/0.08，锚点日前系数0.20降至0.10，减少对近准确价格的历史扰动。负荷日均+0.08而MAE4.12，负荷原缩减保留；仅一天证据。',
    edits=[('x[:, :, 2] = current[None, :, 2] + 0.25 * da_block + 0.15 * (r[:, :, 2] - da_block)',
            'x[:, :, 2] = current[None, :, 2] + 0.10 * da_block + 0.08 * (r[:, :, 2] - da_block)'),
           ('anchor[:, 2] += 0.20 * np.median(da_block, axis=0)',
            'anchor[:, 2] += 0.10 * np.median(da_block, axis=0)')])

record(BRANCH, WEEK, 37,
    '固定策略面对两个价格通道的方向性偏差；长期价实际减预测均值与MAE均2.00，日前均值-36.55、MAE36.55且四块-37.58/-47.77/-26.07/-34.79，负荷MAE仅0.87；新增35%联合价格历史情景，长期价取0.60日中位及0.10偏离，日前限幅120后取0.65分块与0.10块内项，65%保持原预测且不改负荷。仅一天证据。',
    body='''r = ha - hf
ltc = np.median(r[:, :, 1], axis=1, keepdims=True)
dr = np.clip(r[:, :, 2], -120.0, 120.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.60 * ltc + 0.10 * (r[:, :, 1] - ltc)
x[:, :, 2] += 0.65 * db + 0.10 * (dr - db)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.65, np.full(len(hf), 0.35 / len(hf))])''')

record(BRANCH, WEEK, 38,
    '日前各块有大幅异向误差而负荷较准；日前实际减预测四块+14.43/-186.97/+14.48/+91.91，日均-16.54但MAE148.38，负荷MAE1.33；固定策略新增25%日前历史情景，残差限幅300后使用0.30分块和0.10块内项，75%仍为当前预测，负荷和长期价保持。仅一天，保留异向情景而不把负均值当作持续偏差。',
    body='''r = ha - hf
dr = np.clip(r[:, :, 2], -300.0, 300.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 2] += 0.30 * db + 0.10 * (dr - db)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 39,
    '负荷近准确而两个价格存在有限偏差；负荷实际减预测-0.03、MAE0.80；长期价四块+1.08/+1.37/+1.41/+0.87，日前四块-0.93/+12.25/+9.69/+1.07且MAE19.86；固定策略新增20%联合价格情景，长期价0.50分块、日前限幅80后0.25分块与0.10块内项，80%原预测并保持负荷。仅一天，不宣称价格偏差持续。',
    body='''r = ha - hf
ltb = np.repeat(r[:, :, 1].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -80.0, 80.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.50 * ltb
x[:, :, 2] += 0.25 * db + 0.10 * (dr - db)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 40,
    '日前三个块为实际低于预测但小时噪声较大；实际减预测四块+25.81/-129.80/-36.14/-42.92，日均-45.76、MAE142.42；样本日前分块系数0.20提高至0.30，锚点分块系数0.25提高至0.35，保留0.10块内项，有限增强时段位置纠偏而不放大小时噪声。负荷比0.9853、标准差0.0087，原负荷项保持；仅一天证据。',
    edits=[('x[:, :, 2] = current[None, :, 2] + 0.20 * db + 0.10 * (r[:, :, 2] - db)',
            'x[:, :, 2] = current[None, :, 2] + 0.30 * db + 0.10 * (r[:, :, 2] - db)'),
           ('anchor[:, 2] = current[:, 2] + 0.25 * np.repeat(block_center[:, 2], 6)',
            'anchor[:, 2] = current[:, 2] + 0.35 * np.repeat(block_center[:, 2], 6)')])

record(BRANCH, WEEK, 41,
    '日前误差较小而负荷具有明显偏移；日前实际减预测-1.99、MAE3.74，负荷比0.9342、标准差0.0062；日前位置中的收缩均值/分块系数0.25/0.45改为0.15/0.25，离差系数0.25降至0.15，保留负荷及长期价修正，减少准确价格上的历史扰动。仅一天证据，不断言小价格误差将持续。',
    edits=[('location[:, 2] = 0.25 * shrink[:, 2] * mean[:, 2] + 0.45 * block_location[:, 2]',
            'location[:, 2] = 0.15 * shrink[:, 2] * mean[:, 2] + 0.25 * block_location[:, 2]'),
           ('x[:, :, 2] = current[None, :, 2] + location[None, :, 2] + 0.25 * (r[:, :, 2] - mean[None, :, 2])',
            'x[:, :, 2] = current[None, :, 2] + location[None, :, 2] + 0.15 * (r[:, :, 2] - mean[None, :, 2])')])

record(BRANCH, WEEK, 42,
    '负荷平均偏差近零而小时比例仍分散；实际减预测+0.20、MAE2.91，负荷比1.0013、标准差0.0210，四块-1.32/+0.15/-0.29/+2.25；把负荷比离差系数0.35降至0.15，位置项不变，避免80%历史权重下放大小幅小时噪声。长期价四块均约+2.2至+2.5，原价格项保留；仅一天证据。',
    edits=[('x[:, :, 0] *= load_location[None] + 0.35 * (ratio - np.median(ratio, axis=0)[None])',
            'x[:, :, 0] *= load_location[None] + 0.15 * (ratio - np.median(ratio, axis=0)[None])')])

record(BRANCH, WEEK, 43,
    '固定策略面对负荷和日前同方向低估；负荷实际减预测四块+2.44/+2.85/+3.73/+3.98、负荷比1.0185且标准差0.0099；日前实际减预测均值与MAE均36.08，四块+29.96至+39.99；新增35%联合历史情景，负荷取0.50日中位比偏差，日前限幅120后取0.60分块与0.10块内项，65%原预测，长期价保持。仅一天证据。',
    body='''r = ha - hf
ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.85, 1.20)
lc = np.median(ratio, axis=1, keepdims=True)
dr = np.clip(r[:, :, 2], -120.0, 120.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.50 * (lc - 1.0)
x[:, :, 2] += 0.60 * db + 0.10 * (dr - db)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.65, np.full(len(hf), 0.35 / len(hf))])''')

record(BRANCH, WEEK, 44,
    '日前四块同向但小时噪声仍大；实际减预测-56.51/-27.69/-109.89/-112.25，日均-76.58、MAE156.73；把日前分块系数0.50提高至0.60、块内系数0.15降至0.10，在已有历史情景中略强化量级修正并减弱小时形状。负荷比0.9284、四块残差均负，原负荷项保持；仅一天证据，不能证明跨日偏差。',
    edits=[('x[:, :, 2] = current[None, :, 2] + 0.50 * da_block + 0.15 * (r[:, :, 2] - da_block)',
            'x[:, :, 2] = current[None, :, 2] + 0.60 * da_block + 0.10 * (r[:, :, 2] - da_block)')])

record(BRANCH, WEEK, 45,
    '固定策略未表示较大的日前误差；日前实际减预测四块+61.57/+58.48/-11.57/+23.04，日均+32.88但MAE166.91，负荷日均仅+0.83、MAE4.56；新增20%日前历史情景，残差限幅300后取0.30分块和0.08块内项，80%原预测，负荷与长期价保持。仅一天，不能将正均值外推为持续偏差。',
    body='''r = ha - hf
dr = np.clip(r[:, :, 2], -300.0, 300.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 2] += 0.30 * db + 0.08 * (dr - db)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 46,
    '负荷均值误差与平均比例方向不同；实际减预测-1.50、MAE21.63，但平均负荷比1.0184且标准差0.1537，四块+0.22/-1.23/+1.81/-6.78，超额成本45156.7；把负荷比修正改为限幅45的加性残差，取0.40分块与0.10块内项，减少分母效应与小时扰动，价格项及权重不变。仅一天，成本不能单独归因于比例校准。',
    edits=[('ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.75, 1.35)\n    lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    x[:, :, 0] *= 1.0 + 0.40 * (lb - 1.0) + 0.20 * (ratio - lb)',
            'lr = np.clip(r[:, :, 0], -45.0, 45.0)\n    lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    x[:, :, 0] += 0.40 * lb + 0.10 * (lr - lb)')])

record(BRANCH, WEEK, 47,
    '固定策略面对负荷低估及价格块偏差；负荷实际减预测均值与MAE均13.39、比率1.0812，缺额成本1741.4；长期价四块均正，日前四块-96.51/-83.05/-42.29/-14.65但MAE123.88；新增35%联合历史情景，负荷比限幅0.80至1.25后取0.75分块与0.10块内项，长期价0.40分块，日前限幅250后0.40分块与0.10块内项，65%原预测。仅一天证据。',
    body='''r = ha - hf
ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.80, 1.25)
lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
ltb = np.repeat(r[:, :, 1].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -250.0, 250.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.75 * (lb - 1.0) + 0.10 * (ratio - lb)
x[:, :, 1] += 0.40 * ltb
x[:, :, 2] += 0.40 * db + 0.10 * (dr - db)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.65, np.full(len(hf), 0.35 / len(hf))])''')

record(BRANCH, WEEK, 48,
    '日前误差块间抵消且小时波动明显；实际减预测四块-2.97/-10.46/-5.11/+28.70，日均+2.54但MAE27.91；将样本日前块内系数0.30降为0.15，保留0.35分块项、中心与锚点，减少这一天小时细节的迁移。负荷后两块+6.02/+6.07但前两块小负，原负荷缩减保持；仅一天证据。',
    edits=[('x[:, :, 2] = current[None, :, 2] + 0.35 * da_sample_block + 0.30 * (r[:, :, 2] - da_sample_block)',
            'x[:, :, 2] = current[None, :, 2] + 0.35 * da_sample_block + 0.15 * (r[:, :, 2] - da_sample_block)')])

record(BRANCH, WEEK, 49,
    '日前误差较小且块方向并不一致；实际减预测日均-1.23、MAE5.74，四块-0.54/-6.94/-2.69/+5.24；日前分块系数0.45降为0.25，块内0.10和原压力情景权重保持，减轻弱价格偏差的外推。负荷比0.9373且标准差0.0063、长期价均值与MAE均3.08，保留两者校准；仅一天证据。',
    edits=[('x[:, :, 2] = current[None, :, 2] + 0.45 * da_block + 0.10 * (r[:, :, 2] - da_block)',
            'x[:, :, 2] = current[None, :, 2] + 0.25 * da_block + 0.10 * (r[:, :, 2] - da_block)')])

record(BRANCH, WEEK, 50,
    '固定策略面对轻度负荷高估与日前块异向误差；负荷实际减预测四块-0.74/-2.41/+0.51/-3.32，日均-1.49、MAE3.91，超额成本6281.9；日前四块-2.07/+31.02/-1.13/-9.87，日均+4.49但MAE18.26；新增25%联合历史情景，负荷限幅20后取0.40分块与0.10块内项，日前限幅80后取0.25分块与0.10块内项，75%原预测且长期价保持。仅一天证据，不归因成本或推断跨日模式。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -20.0, 20.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -80.0, 80.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.40 * lb + 0.10 * (lr - lb)
x[:, :, 2] += 0.25 * db + 0.10 * (dr - db)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')
