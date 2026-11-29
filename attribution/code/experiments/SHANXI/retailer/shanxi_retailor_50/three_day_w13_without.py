"""Kov: explicit case-by-case week 13 proposals, without attribution.

Only the permitted one-day packets and inherited source were inspected.
Every call below is a single authored proposal; this script runs no solver.
"""
from record_three_day_proposals import record

BRANCH = 'without_attribution'
WEEK = 13

record(BRANCH, WEEK, 1,
    '001：单日DA误差MAE119.25、价差方向错8小时；DA实际减预测六小时均值75.81/-37.06/-60.44/68.05，LT误差MAE仅0.92，负荷比0.9885。正偏差成本44760.15不能单独归因于DA；由固定策略增加有界联合历史情景，DA分块及块内扰动分别取0.35/0.45，负荷仅微调，原预测权重0.55。只有1天证据，不推断跨日延续；运行校准仍取此前7天。',
    body='''r = ha - hf
dr = np.clip(r[:, :, 2], -240.0, 240.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.15 * (np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.90, 1.10) - 1.0)
x[:, :, 2] += 0.35 * db + 0.45 * (dr - db)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.55, np.full(len(hf), 0.45 / len(hf))])''')

record(BRANCH, WEEK, 2,
    '002：单日负荷比1.0054、LT误差MAE0.65、DA误差MAE21.54；DA残差前三块为-15.42/-13.60/-18.02，末块15.36，价差方向仅错1小时。固定策略加入弱校准联合情景，DA以0.35分块加0.15块内修正，负荷0.20、LT0.10，原预测保留0.80权重，避免把日内反向残差压成统一偏差。单日不足证明稳定偏差，运行窗口保持此前7天。',
    body='''r = ha - hf
db = np.repeat(r[:, :, 2].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.20 * (safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0)
x[:, :, 1] += 0.10 * r[:, :, 1]
x[:, :, 2] += 0.35 * db + 0.15 * (r[:, :, 2] - db)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 3,
    '003：单日负荷预测高估10.58MW，误差MAE21.22，实际/预测比标准差0.1315；后3块负荷残差-15.29/-15.36/-11.25MW，超额成本9339.70。价格误差小且价差方向无错。继承已部署策略，将负荷分块系数0.60升至0.75、块内系数0.35降至0.20，以温和加强块均值修正并减少单小时噪声；成本仅作现象，不能由1天确定原因或延续性。',
    edits=[('1.0 + 0.60 * (lb - 1.0) + 0.35 * (ratio - lb)',
            '1.0 + 0.75 * (lb - 1.0) + 0.20 * (ratio - lb)')])

record(BRANCH, WEEK, 4,
    '004：单日DA预测高估101.82、MAE168.97，4块DA残差全负，末块-209.96；8小时价差方向不符，负荷误差MAE1.87。已部署两价策略中DA块均值仅取0.15而块内取0.40；改为0.40/0.25，增加有界块偏移表达、减弱噪声复制。保持两价接口和原预测0.70权重；亏损22095.15不是校准因果证据，单日不证明偏差持续。',
    edits=[('0.15 * db + 0.40 * (dr - db)', '0.40 * db + 0.25 * (dr - db)')])

record(BRANCH, WEEK, 5,
    '005：单日负荷实际高于预测13.84MW、比值1.1141，4块负荷残差均正，最后一块26.59MW；欠额成本8647.63。DA误差MAE160.52且方向错11小时，块残差正负相间。由固定策略加入负荷比截断后的分块/块内0.65/0.20校准，DA截断至±200并取0.20/0.30，历史联合情景权重0.40。证据仅1天，不把日内块差异当跨日规律，7天运行校准不变。',
    body='''r = ha - hf
ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.75, 1.40)
lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -200.0, 200.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.65 * (lb - 1.0) + 0.20 * (ratio - lb)
x[:, :, 1] += 0.10 * r[:, :, 1]
x[:, :, 2] += 0.20 * db + 0.30 * (dr - db)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.60, np.full(len(hf), 0.40 / len(hf))])''')

record(BRANCH, WEEK, 6,
    '006：单日负荷比1.0089，4个六小时负荷残差均小幅为正0.94/1.64/1.53/1.16MW；DA误差MAE5.06，价差方向无错。保留已部署价格处理，仅将负荷分块系数0.25增为0.35，维持0.75原预测权重和较小块内修正。以微调表达这1天的同向负荷误差，不声称跨日规律或收益改善。',
    edits=[('0.25 * (load_block - 1.0)', '0.35 * (load_block - 1.0)')])

record(BRANCH, WEEK, 7,
    '007：单日负荷误差bias与MAE均14.05MW，负荷比0.9274且标准差0.0260，四块均高估；超额成本1514.45。已部署负荷块系数0.85、块内0.15，修改为0.95/0.10，把有限修正更多放在块均值上，保留原预测0.60与原价格建模。仅依据1天同向误差，不把它当长期校准结论。',
    edits=[('1.0 + 0.85 * (load_block - 1.0) + 0.15 * (ratio - load_block)',
            '1.0 + 0.95 * (load_block - 1.0) + 0.10 * (ratio - load_block)')])

record(BRANCH, WEEK, 8,
    '008：单日DA误差MAE116.48、残差块均值-127.94/-39.02/-134.87/108.40，日内方向不一；负荷比0.9784且离散小，正偏差成本56399.75。继承现有联合分块校准，将原预测权重0.80调至0.70、历史情景总权重0.20调至0.30，使价格不确定性多占少量权重，不据成本断言原因。只有1天目标反馈，保留既有7天运行校准。',
    edits=[('np.r_[0.80, np.full(len(hf), 0.20 / len(hf))]',
            'np.r_[0.70, np.full(len(hf), 0.30 / len(hf))]')])

record(BRANCH, WEEK, 9,
    '009：单日DA均值误差0.40但MAE24.50、标准差29.67，价差方向错5小时；六小时DA残差均值大多接近零。继承策略把DA块系数0.20降为0.10、块内0.30增为0.45，侧重小时分散度而非日内共同偏移，保留0.80原预测权重。正偏差成本56895.12仅为观察，单日不能确定误差会重复。',
    edits=[('0.20 * db + 0.30 * (dr - db)', '0.10 * db + 0.45 * (dr - db)')])

record(BRANCH, WEEK, 10,
    '010：单日负荷残差分块-5.15/-1.58/8.07/4.84MW，日均实际只高1.55MW但MAE8.81；DA误差MAE17.95、价差方向错2小时。固定策略加入负荷分块/块内0.45/0.20修正，LT0.25/0.10、DA0.25/0.20，原预测权重0.75，以较弱联合情景表达日内相反负荷误差。1天不足支持跨日变化判断，运行校准取此前7天。',
    body='''r = ha - hf
ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.75, 1.30)
lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
ltb = np.repeat(r[:, :, 1].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
db = np.repeat(r[:, :, 2].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.45 * (lb - 1.0) + 0.20 * (ratio - lb)
x[:, :, 1] += 0.25 * ltb + 0.10 * (r[:, :, 1] - ltb)
x[:, :, 2] += 0.25 * db + 0.20 * (r[:, :, 2] - db)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 11,
    '011：单日负荷误差MAE20.28MW，分块残差-0.15/-2.77/9.76/26.39MW，欠额成本6170.97；DA误差MAE165.17且价差方向错10小时。继承联合情景及价格处理，只把加性负荷块系数0.25增为0.50、块内0.45降为0.30，以分块表达负荷差异而不过度复制单小时波动。证据只有1天，不据成本确定原因或推断跨日趋势。',
    edits=[('0.25 * lb + 0.45 * (r[:, :, 0] - lb)', '0.50 * lb + 0.30 * (r[:, :, 0] - lb)')])

record(BRANCH, WEEK, 12,
    '012：单日DA预测低估25.67且MAE同为25.67，四块残差19.38至30.47、价差方向错6小时；负荷MAE1.04、LT MAE0.92。由固定策略建立以历史日DA中位偏移为主的弱联合校准，系数为中位0.50、块均值0.20、块内0.10，原预测权重0.55。负荷及LT仅小幅修正；单日全同向不能证明未来偏差，运行仍用此前7天。',
    body='''r = ha - hf
dc = np.median(r[:, :, 2], axis=1, keepdims=True)
db = np.repeat(r[:, :, 2].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.25 * (safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0)
x[:, :, 1] += 0.10 * r[:, :, 1]
x[:, :, 2] += 0.50 * dc + 0.20 * db + 0.10 * (r[:, :, 2] - db)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.55, np.full(len(hf), 0.45 / len(hf))])''')

record(BRANCH, WEEK, 13,
    '013：单日DA日均残差0.10，MAE15.23，六小时残差-4.20/-2.19/2.29/4.50；负荷比0.9995，LT四块均高估。继承已有LT和负荷处理，将DA分块0.40降至0.15、块内0.25略升至0.30，避免用很弱的块均值证据作较大共同修正，同时保留小时不确定性。仅有1天且价差方向错2小时，不能推断长期无偏。',
    edits=[('0.40 * day + 0.25 * (r[:, :, 2] - day)', '0.15 * day + 0.30 * (r[:, :, 2] - day)')])

record(BRANCH, WEEK, 14,
    '014：单日DA误差MAE120.93，价差方向错12小时；LT四块预测均高估约2至3元，负荷比1.0229。继承当前联合情景与校准，唯一修改为调用expected_two_price，允许在相同情景内共同选择两段等量报价和总量，以表达成交价格条件。亏损34988.41不能直接判定报价原因；1天信息不足判断新机制收益，不自行求解或重提。',
    edits=[('return expected_cap(current, upper,', 'return expected_two_price(current, upper,')])

record(BRANCH, WEEK, 15,
    '015：单日DA误差MAE2.97、bias0.47，4块残差均值仅-1.03至0.15，价差方向无错；负荷MAE3.47。已部署策略保留负荷及LT修正，将DA分块/块内系数0.15/0.15收缩至0.05/0.10，降低对很小价格误差的响应。仍保留历史情景，只有1天不能断言预测长期准确。',
    edits=[('0.15 * block + 0.15 * (r[:, :, 2] - block)', '0.05 * block + 0.10 * (r[:, :, 2] - block)')])

record(BRANCH, WEEK, 16,
    '016：单日负荷预测低估15.36MW，MAE同值，四块残差14.72至16.35MW，实际/预测比标准差仅0.0080。继承策略的完整中位比例修正，把块内形状系数0.40/0.15分别收缩到0.20/0.05，减少在近似统一偏移之外附加的负荷形状扰动。保持历史权重0.70及价格处理；仅依据1天同向现象，不声称多日稳定。',
    edits=[('1.00 * (center - 1.0) + 0.40 * (lb - center) + 0.15 * (ratio - lb)',
            '1.00 * (center - 1.0) + 0.20 * (lb - center) + 0.05 * (ratio - lb)')])

record(BRANCH, WEEK, 17,
    '017：单日负荷MAE19.90且比值标准差0.1397，DA MAE120.83、价差方向错10小时；LT均低估2.76，四块残差均正。固定策略改为有界联合历史情景，负荷块/块内0.25/0.35，DA0.25/0.45，LT日中位0.65加小幅偏离，原预测权重0.60，并共同优化两段等量价格。超额成本8018.19不是单变量因果结论；只看到1天，运行仍校准此前7天。',
    body='''r = ha - hf
ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.70, 1.35)
lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -250.0, 250.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
ltc = np.median(r[:, :, 1], axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.25 * (lb - 1.0) + 0.35 * (ratio - lb)
x[:, :, 1] += 0.65 * ltc + 0.10 * (r[:, :, 1] - ltc)
x[:, :, 2] += 0.25 * db + 0.45 * (dr - db)
return expected_two_price(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.60, np.full(len(hf), 0.40 / len(hf))])''')

record(BRANCH, WEEK, 18,
    '018：单日负荷日均残差仅0.67MW但MAE19.66，六小时残差-12.33/19.09/5.84/-9.91MW，欠额成本4852.24；DA误差MAE16.74。沿用已部署联合情景，将负荷块系数0.20增至0.45、块内0.35减至0.25，更多表达相反的块偏移而非统一日均或单小时噪声。单日不足支持同一形状未来重复，保留0.70原预测权重。',
    edits=[('1.0 + 0.20 * (lb - 1.0) + 0.35 * (ratio - lb)',
            '1.0 + 0.45 * (lb - 1.0) + 0.25 * (ratio - lb)')])

record(BRANCH, WEEK, 19,
    '019：单日负荷实际高于预测2.96MW，四块残差2.35/2.53/4.61/2.36MW；欠额成本1792.92、超额136.76，价差方向无错。保留已部署价格和情景权重，仅把负荷块系数0.35增至0.50，以小步增强同向负荷修正。成本不能独立证明修正收益，证据仅1天，不推断跨日持续。',
    edits=[('0.35 * (lb - 1.0)', '0.50 * (lb - 1.0)')])

record(BRANCH, WEEK, 20,
    '020：单日负荷MAE20.54、日均残差仅1.28MW，前两块残差-11.32/+12.88MW，负荷比标准差0.1715；欠额/超额成本5429.63/2943.50。保留既有联合情景权重及残差幅度，把负荷中心由逐小时历史中位数改为六小时块均值的历史中位数，以平滑中心而保留情景偏离。1天不能识别可重复的每小时中心，运行统计仅用此前7天。',
    edits=[('load_center = np.median(ratio, axis=0)',
            'load_center = np.repeat(np.median(ratio.reshape(len(hf), 4, 6).mean(axis=2), axis=0), 6)')])

record(BRANCH, WEEK, 21,
    '021：单日LT实际高于预测1.11元，四块残差1.23/1.96/0.65/0.62；负偏差成本1669.69，不能据此认定成交不足原因。继承两价联合情景，将样本LT日中位系数0.75增为0.90、日中位之外系数0.20降为0.10，以偏向这1天同向的LT水平误差。保留负荷和DA处理；单日不足证明偏差持续。',
    edits=[('0.75 * lt_center + 0.20 * (r[:, :, 1] - lt_center)',
            '0.90 * lt_center + 0.10 * (r[:, :, 1] - lt_center)')])

record(BRANCH, WEEK, 22,
    '022：单日DA预测高估36.97元且MAE同值，标准差3.88，四块残差-36.84/-34.70/-38.37/-37.98；价差方向错4小时。继承已部署两价策略，将样本和中心情景DA块偏移系数均从0.85增为0.95，保留负荷不确定性和原情景权重。只对当天一致方向作有限响应，不把1天当多日稳定性证据。',
    edits=[('0.85 * da_block', '0.95 * da_block'),
           ('0.85 * np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)',
            '0.95 * np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)')])

record(BRANCH, WEEK, 23,
    '023：单日DA实际高于预测31.73元、MAE34.30，四块残差29.38/43.60/19.14/34.79；负荷MAE21.67、比值离散较大。继承两价联合情景，仅把DA块系数0.20增为0.55、块内0.45降为0.30，更多表达同向块偏移，保留原预测0.65及弱负荷修正。只有1天，不能据方向一致推断后续持续或收益。',
    edits=[('0.20 * db + 0.45 * (r[:, :, 2] - db)',
            '0.55 * db + 0.30 * (r[:, :, 2] - db)')])

record(BRANCH, WEEK, 24,
    '024：单日负荷预测高估12.49MW且MAE同值，标准差1.61，四块残差-12.10/-11.64/-11.86/-14.36；DA均值误差很小但MAE84.51。继承策略，将样本与中心情景的加性负荷修正幅度从0.75增到0.90，继续平滑中心并保留价格分散度。1天只支持本日近似统一负荷偏移，不能证明跨日恒定。',
    edits=[('x[:, :, 0] = current[None, :, 0] + 0.75 * r[:, :, 0]',
            'x[:, :, 0] = current[None, :, 0] + 0.90 * r[:, :, 0]'),
           ('center[:, 0] += 0.75 * (0.25 * hour_residual + 0.75 * block_residual)',
            'center[:, 0] += 0.90 * (0.25 * hour_residual + 0.75 * block_residual)')])

record(BRANCH, WEEK, 25,
    '025：单日DA低估10.09、LT高估1.30，两者MAE均等于偏差绝对值，四块价差修正均向下；负荷低估14.74MW已由现策略作完整块修正。保持负荷和两价结构，将价差位置项0.70增为0.85、中心化价差扰动0.50降为0.30，以有限增强共同方向并减少噪声。仅有1天，不能据此断言价差偏移长期稳定。',
    edits=[('0.7 * loc[None] + 0.50 * (se - np.median(se, axis=0)[None])',
            '0.85 * loc[None] + 0.30 * (se - np.median(se, axis=0)[None])')])

record(BRANCH, WEEK, 26,
    '026：单日DA预测高估18.40元、MAE23.03，四块残差-4.28/-23.65/-8.91/-36.76；负荷误差正负混合且超额成本6886.39，不将其归因于DA。继承有界常规及尾部联合情景，把常规DA中心扣减比例0.50降至0.25，即保留更多向下中心修正，尾部与负荷处理不变。只有1天目标反馈，运行中心仍取此前7天。',
    edits=[('regular[:, :, 2] -= 0.50 * center[None, :, 2]',
            'regular[:, :, 2] -= 0.25 * center[None, :, 2]')])

record(BRANCH, WEEK, 27,
    '027：单日负荷预测高估6.72MW但MAE22.84，后3块负荷残差-19.72/-5.00/-8.20，首块6.06；超额成本13634.33。继承两价联合策略，把样本负荷块修正0.45增至0.60、中心块修正0.40增至0.55，保持块内0.25以免把全部小时波动复制为偏移。成本不证明因果；1天不能确认同样块形状以后重现。',
    edits=[('0.45 * smooth[:, :, 0] + 0.25 * (r[:, :, 0] - smooth[:, :, 0])',
            '0.60 * smooth[:, :, 0] + 0.25 * (r[:, :, 0] - smooth[:, :, 0])'),
           ('neutral[:, 0] += 0.40 * np.median(smooth[:, :, 0], axis=0)',
            'neutral[:, 0] += 0.55 * np.median(smooth[:, :, 0], axis=0)')])

record(BRANCH, WEEK, 28,
    '028：单日LT预测低估1.89元且MAE同值，标准差0.42，四块残差1.75/1.87/2.07/1.88；DA日均误差近零但价差方向错4小时。保留已有DA不确定性处理，将LT中位系数0.70增至0.90、偏离中位项0.20降至0.10，表达近似共同的LT修正。只观察1天，不能声称未来同向偏差。',
    edits=[('0.70 * lt_center + 0.20 * (r[:, :, 1] - lt_center)',
            '0.90 * lt_center + 0.10 * (r[:, :, 1] - lt_center)')])

record(BRANCH, WEEK, 29,
    '029：单日负荷比约1.0000、标准差0.0284、MAE3.92MW；DA MAE3.24，价差方向无错，超额成本258.79。继承两价及六小时负荷中心，只把负荷相对历史小时中位数的情景扰动系数0.30降到0.20，温和收缩小量级波动。仍保留分块中心和情景差异；1天不能断言预测一直准确。',
    edits=[('0.30 * (ratio - np.median(ratio, axis=0)[None])',
            '0.20 * (ratio - np.median(ratio, axis=0)[None])')])

record(BRANCH, WEEK, 30,
    '030：单日负荷实际高于预测9.46MW，四块残差7.33/10.13/8.02/12.37，负荷比1.0583；DA MAE14.99且价差方向错3小时。继承既有两价和扰动处理，仅把负荷分块位置修正0.65增为0.80，较多表达本日同向负荷偏移。负偏差成本2260.04不单独说明原因；单日不足支持跨日趋势或改善承诺。',
    edits=[('0.65 * (location[None] - 1.0)', '0.80 * (location[None] - 1.0)')])

record(BRANCH, WEEK, 31,
    '031：单日负荷比0.9990、MAE3.56MW、比值标准差0.0274，四块负荷残差约-2至2.6MW；DA MAE23.33且块残差方向不同。保留现有对称价格情景，只把负荷对称扰动系数0.50降至0.35，使很小的负荷误差不被过强传播，保留原负荷中心。只有1天，不能断言负荷长期无偏或该收缩必然改善利润。',
    edits=[('d[:, :, 0] = 0.50 * current[None, :, 0] * (ratio - np.median(ratio, axis=0)[None])',
            'd[:, :, 0] = 0.35 * current[None, :, 0] * (ratio - np.median(ratio, axis=0)[None])')])

record(BRANCH, WEEK, 32,
    '032：单日DA预测高估56.34、MAE125.09、标准差170.26，块残差-70.57/-26.83/-142.65/14.68，价差方向错6小时。继承两价情景，先将DA残差截断到±240，块系数0.30增至0.45、块内0.40减至0.35，使强块偏移与小时极值区分处理。负荷处理保留；1天不足确定可重复性，亏损2481.09不构成校准因果证据。',
    edits=[('db = np.repeat(r[:, :, 2].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)',
            'dr = np.clip(r[:, :, 2], -240.0, 240.0)\n    db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)'),
           ('0.30 * db + 0.40 * (r[:, :, 2] - db)', '0.45 * db + 0.35 * (dr - db)')])

record(BRANCH, WEEK, 33,
    '033：单日负荷预测高估3.25MW，MAE4.70，四块残差-5.35/-2.35/-0.97/-4.34；超额成本1107.69，DA误差MAE17.29。继承两价策略，将负荷块位置系数0.65增到0.75、中心化小时扰动0.25降到0.20，做有限的块均值修正。成本仅作观察；1天同向误差不证明后续仍有同方向偏差。',
    edits=[('0.65 * (load_block[None] - 1.0) + 0.25 * (ratio - np.median(ratio, axis=0)[None])',
            '0.75 * (load_block[None] - 1.0) + 0.20 * (ratio - np.median(ratio, axis=0)[None])')])

record(BRANCH, WEEK, 34,
    '034：单日DA误差MAE2.96、均值0.28，块残差-0.35/-1.77/2.26/-1.27；负荷比1.0004，LT MAE0.87。继承已部署两价和负荷处理，把DA块位置系数0.45降至0.20、中心化扰动0.20降至0.15，对很小价格误差作较弱校准。价差方向仍有1小时不符，仅有1天，不能推断长期准确性。',
    edits=[('0.45 * da_block[None] + 0.20 * (r[:, :, 2] - da_hour[None])',
            '0.20 * da_block[None] + 0.15 * (r[:, :, 2] - da_hour[None])')])

record(BRANCH, WEEK, 35,
    '035：单日DA实际高于预测8.37，MAE25.71，六小时残差25.99/10.26/-13.86/11.09；负荷日均残差只有0.71MW。保留既有联合分解、尾部和价格扰动，常规/尾部DA块位置系数由0.35/0.30增至0.50/0.45，以分块表达价格误差而非施加统一日均偏移。仅1天，不能推断同一分块形状长期重现。',
    edits=[('0.35 * block_center[None, :, 2] + 0.40 * (r[:, :, 2] - center[None, :, 2])',
            '0.50 * block_center[None, :, 2] + 0.40 * (r[:, :, 2] - center[None, :, 2])'),
           ('0.30 * block_center[None, :, 2] + 0.55 * (r[:, :, 2] - center[None, :, 2])',
            '0.45 * block_center[None, :, 2] + 0.55 * (r[:, :, 2] - center[None, :, 2])')])

record(BRANCH, WEEK, 36,
    '036：单日LT预测高估1.56、MAE1.60，四块残差-2.07/-1.94/-0.76/-1.46；DA MAE3.16且价差方向无错。原样本LT使用完整残差而锚点不修正，改为样本0.75块均值加0.20块内、锚点0.75历史块中位数，平滑LT偏移并使两类情景都表达它。保留数量处理；1天不足证明该偏差会持续。',
    edits=[('x = current[None] + r',
            'x = current[None] + r\n    lt_block = np.repeat(r[:, :, 1].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    x[:, :, 1] = current[None, :, 1] + 0.75 * lt_block + 0.20 * (r[:, :, 1] - lt_block)'),
           ('anchor = current.copy()',
            'anchor = current.copy()\n    anchor[:, 1] += 0.75 * np.median(lt_block, axis=0)')])

record(BRANCH, WEEK, 37,
    '037：单日DA预测高估43.19、MAE113.06，4块残差均负，第一块-105.42、第三块-49.88；价差方向错6小时，负荷MAE仅3.22。继承两价情景，将DA块系数0.35增到0.50、块内0.40减到0.30，以有限增加共同块偏移、减弱小时噪声，保留原预测0.65。只有1天，不能将4块同向误差称为多日规律。',
    edits=[('0.35 * db + 0.40 * (r[:, :, 2] - db)', '0.50 * db + 0.30 * (r[:, :, 2] - db)')])

record(BRANCH, WEEK, 38,
    '038：单日负荷日均残差1.70MW，4块残差-3.10/-2.07/8.73/3.23，比值标准差0.0551；DA MAE21.98且价差方向错5小时。保留既有价格情景，将样本负荷原0.50逐小时比例修正拆成0.50六小时块修正和0.20块内偏离，保留块方向而收缩小时扰动；中心锚点不变。仅1天不能确认同样形状会重现。',
    edits=[('x[:, :, 0] = current[None, :, 0] * (1.0 + 0.5 * (ratio - 1.0))',
            'sample_load_block = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    x[:, :, 0] = current[None, :, 0] * (1.0 + 0.50 * (sample_load_block - 1.0) + 0.20 * (ratio - sample_load_block))')])

record(BRANCH, WEEK, 39,
    '039：单日DA预测高估4.94、MAE20.61，中间两块残差-12.74/-9.65，首末块2.01/0.61；负荷MAE0.99、LT MAE0.92。继承弱联合情景，将DA块/块内系数0.25/0.25改为0.40/0.20，稍加强块偏移表达，仍保留0.85原预测权重以限制单日证据影响。仅2小时价差方向错，不能承诺修正收益或持续性。',
    edits=[('0.25 * db + 0.25 * (r[:, :, 2] - db)', '0.40 * db + 0.20 * (r[:, :, 2] - db)')])

record(BRANCH, WEEK, 40,
    '040：单日负荷实际高于预测3.19MW，后两块残差6.75/5.99MW、前两块接近零；DA MAE4.01，价差方向错1小时。继承两价和价格处理，样本及锚点的负荷块位置系数均由0.55增至0.70，以温和表达负荷块差异，保留原中心化扰动。只有1天，不能据块差异断言跨日趋势或成本来源。',
    edits=[('0.55 * (sample_block[None] - 1.0)', '0.70 * (sample_block[None] - 1.0)'),
           ('0.55 * (np.repeat(load_block, 6) - 1.0)', '0.70 * (np.repeat(load_block, 6) - 1.0)')])

record(BRANCH, WEEK, 41,
    '041：单日负荷预测高估12.98MW且MAE同值，标准差1.14，四块残差-13.01/-12.09/-13.06/-13.76；超额成本73.43。继承已有收缩中心，只将负荷围绕历史小时均值的扰动系数0.50降至0.25，保留近似统一偏移的修正而收缩额外形状噪声。只有1天，不能把低离散度推断为长期稳定。',
    edits=[('0.5 * (r[:, :, 0] - mean[None, :, 0])',
            '0.25 * (r[:, :, 0] - mean[None, :, 0])')])

record(BRANCH, WEEK, 42,
    '042：单日负荷实际高于预测3.39MW，块残差4.04/3.73/-0.63/6.45；LT MAE0.48而DA MAE20.72，价格仍有不确定性。保留两价与价格情景，将负荷位置从0.50逐小时中位修正改为0.55乘以25%小时中位和75%六小时块中位混合，轻微增强并平滑负荷中心。仅1天不足识别长期小时规律，仍使用此前7天历史。',
    edits=[('load_location = 1.0 + 0.5 * (np.median(ratio, axis=0) - 1.0)',
            'load_block = np.repeat(np.median(ratio.reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    load_location = 1.0 + 0.55 * (0.25 * np.median(ratio, axis=0) + 0.75 * load_block - 1.0)')])

record(BRANCH, WEEK, 43,
    '043：单日DA预测低估29.78元且MAE同值，四块残差32.46/27.91/22.03/36.72，价差方向错6小时；负荷误差较小且同向。继承接近完整的DA位置修正幅度0.95，将其中小时/块中位占比55%/45%调为25%/75%，以更平滑的中心表达本日共同偏移，保留情景扰动与两价机制。仅1天不证明逐小时误差可重复。',
    edits=[('0.55 * da_hour[None] + 0.45 * da_block[None]',
            '0.25 * da_hour[None] + 0.75 * da_block[None]')])

record(BRANCH, WEEK, 44,
    '044：单日负荷预测高估14.78MW且MAE同值，四块残差-13.96/-17.45/-12.36/-15.37，超额成本2542.49；实际/预测比0.9238。继承局部平滑负荷位置，将位置系数0.90增至1.00、中心化扰动0.30降至0.20，增强共同修正同时减少小时噪声。价格处理保留；成本不证明因果，1天同向不能称作跨日稳定。',
    edits=[('0.90 * (local[None] - 1.0) + 0.30 * (ratio - hour[None])',
            '1.00 * (local[None] - 1.0) + 0.20 * (ratio - hour[None])')])

record(BRANCH, WEEK, 45,
    '045：单日DA均值误差仅-5.11但MAE105.43、标准差140.17，价差方向错10小时，四块残差-40.70/44.08/23.21/-6.16；负荷误差较小。保留两价和情景权重，把DA块/块内系数0.30/0.40调整为0.25/0.55，更多表达小时不确定性而不强化共同均值修正。亏损6773.37不单独证明成因；1天不足识别长期误差分布。',
    edits=[('0.30 * db + 0.40 * (r[:, :, 2] - db)', '0.25 * db + 0.55 * (r[:, :, 2] - db)')])

record(BRANCH, WEEK, 46,
    '046：单日DA预测高估29.77、MAE32.99，四块残差-27.14/-34.57/-36.24/-21.14；负荷MAE26.32但均值误差仅0.60，不能把超额成本9233.18归为单一原因。继承策略，优先把DA块/块内系数0.25/0.40改为0.60/0.25，表达相对明确的共同向下价格修正并收缩小时扰动。保留原预测0.70；单日不能确定偏差持续。',
    edits=[('0.25 * db + 0.40 * (dr - db)', '0.60 * db + 0.25 * (dr - db)')])

record(BRANCH, WEEK, 47,
    '047：单日负荷预测高估19.29MW，MAE24.58，四块残差-16.03/-16.28/-25.96/-18.87；超额成本6397.12，DA MAE8.15较小。继承常规与完整尾部联合情景，将常规负荷位置幅度0.85增到0.95、中心化扰动0.30降到0.20，以更多反映块级高估并减弱小时噪声，完整尾部保留。1天不能保证同向偏差未来继续。',
    edits=[('0.85 * load_location[None] + 0.30 * (r[:, :, 0] - center[None, :, 0])',
            '0.95 * load_location[None] + 0.20 * (r[:, :, 0] - center[None, :, 0])')])

record(BRANCH, WEEK, 48,
    '048：单日DA预测高估11.09、MAE21.48，四块残差-8.77/-1.66/-26.49/-7.44；负荷比0.9973，价差方向错3小时。继承两价情景，把样本DA块修正0.40增至0.60，中心情景净块系数也由0.40增至0.60，使两类情景一致地增加有限下修，保留未校准价格锚点和小时扰动。仅1天不足证明偏差持续或收益提升。',
    edits=[('0.40 * da_sample_block + 0.50 * (r[:, :, 2] - da_sample_block)',
            '0.60 * da_sample_block + 0.50 * (r[:, :, 2] - da_sample_block)'),
           ('center[:, 2] -= 0.10 * np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)',
            'center[:, 2] += 0.10 * np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)')])

record(BRANCH, WEEK, 49,
    '049：单日负荷预测高估9.93MW、MAE13.54，四块残差-9.06/-8.70/-13.22/-8.76，超额成本3531.41；DA MAE3.35且价差方向无错。继承现有价差压力情景与权重，将负荷样本块/块内系数0.50/0.25改为0.70/0.20，有限增强块级下修。1天不足确认未来同向偏差，不将成本直接归因于负荷预测。',
    edits=[('0.50 * (load_sample_block - 1.0) + 0.25 * (ratio - load_sample_block)',
            '0.70 * (load_sample_block - 1.0) + 0.20 * (ratio - load_sample_block)')])

record(BRANCH, WEEK, 50,
    '050：单日DA实际高于预测9.62、MAE19.02，四块残差14.62/14.97/6.86/2.05；LT MAE仅0.31，负荷残差前两块为正、后两块为负。由固定策略加入联合历史情景，DA块/块内0.50/0.20，负荷0.35/0.15，LT0.10，原预测权重0.70。以分块修正保留日内差异，只有1天不推断长期规律，运行仍校准此前7天。',
    body='''r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
db = np.repeat(r[:, :, 2].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.35 * (lb - 1.0) + 0.15 * (ratio - lb)
x[:, :, 1] += 0.10 * r[:, :, 1]
x[:, :, 2] += 0.50 * db + 0.20 * (r[:, :, 2] - db)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.70, np.full(len(hf), 0.30 / len(hf))])''')
