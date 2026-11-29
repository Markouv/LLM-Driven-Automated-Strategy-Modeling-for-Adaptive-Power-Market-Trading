"""Explicit, individually authored week-32 proposals; no strategy search."""
from record_three_day_proposals import record

BRANCH = 'without_attribution'
WEEK = 32

record(BRANCH, WEEK, 1,
    '001：单日负荷实际/预测0.9429、小时比率标准差0.0046，四段实际减预测均为-10.25至-12.15 MW；超额成本38641元仅作当日背景。将负荷六小时块增益0.60改为0.70，适度加强同方向修正，保留价格和情景权重。仅1天不能证明跨日延续。',
    edits=[('np.array([0.60, 0.60, 0.60, 0.60])', 'np.array([0.70, 0.70, 0.70, 0.70])')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 2,
    '002：单日负荷低估16.55 MW、实际/预测1.1002，四段残差15.50至19.24 MW同向；日前价格残差较负荷更嘈杂。将负荷日均比率增益0.45提高至0.50，六小时块0.15和价格设置保持原值，使修正主要反映当日共同偏移。1天证据不足以支持更大增幅。',
    edits=[('0.45 * (ratio.mean(axis=1, keepdims=True) - 1.0)', '0.50 * (ratio.mean(axis=1, keepdims=True) - 1.0)')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 3,
    '003：单日负荷高估17.43 MW，四段实际减预测-9.44、-17.69、-18.45、-24.14 MW，小时标准差17.56 MW；超额成本78858元。将块负荷残差增益0.55提高至0.60，保留限幅与日均0.05，以小幅加强块尺度修正；日前残差有正负块，暂不增强。只有1天，不能外推日际规律。',
    edits=[('0.05 * lr.mean(axis=1, keepdims=True) + 0.55 * lb', '0.05 * lr.mean(axis=1, keepdims=True) + 0.60 * lb')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 4,
    '004：单日负荷低估2.24 MW但MAE4.02 MW，六小时负荷块含-0.27 MW；日前实际减预测四块4.75至22.68元/MWh同向。由固定策略改为25%权重的联合历史情景，负荷限幅12 MW后按块乘0.25，日前限幅75后按块乘0.25，75%保留原预测。温和处理不同量级误差，单日不足以确认延续。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -12.0, 12.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -75.0, 75.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.25 * lb
x[:, :, 2] += 0.25 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 5,
    '005：单日负荷MAE1.23 MW、实际/预测1.0035，日前实际减预测块为-43.41、-2.64、-14.65、1.47元/MWh；全天负偏移并不均匀。由固定策略增加20%历史情景，仅对限幅90后的日前六小时残差应用0.30增益，负荷保持预测。用块表示差别且收缩权重，1天不支持全额或恒定日均校正。',
    body='''dr = np.clip((ha - hf)[:, :, 2], -90.0, 90.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 2] += 0.30 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 6,
    '006：单日负荷MAE1.36 MW很小，日前MAE113.84、标准差142.42元/MWh，四段残差120.48、49.97、-2.12、-76.80，方向分块不同。由固定策略增加20%权重的价格情景，日前残差限幅200后取六小时均值并乘0.15；不追逐逐小时冲击、不调整负荷。只见1天，故保留80%原预测权重。',
    body='''dr = np.clip((ha - hf)[:, :, 2], -200.0, 200.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 2] += 0.15 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 7,
    '007：单日负荷四块残差均负，第三块-18.51 MW比其他块-10.78至-13.18更大；日前块残差跨正负且小时标准差186.36元/MWh。将负荷日均/块增益0.60/0.20改为0.50/0.30以保留总强度并多表达块差异，同时日前块增益0.15收缩至0.10。依据限于1天，非跨日形态判断。',
    edits=[('0.60 * (load_day - 1.0) + 0.20 * (load_block - 1.0)', '0.50 * (load_day - 1.0) + 0.30 * (load_block - 1.0)'), ('x[:, :, 2] += 0.15 * day', 'x[:, :, 2] += 0.10 * day')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 8,
    '008：单日负荷实际/预测0.9256，负荷四块残差-19.00、-15.00、-13.03、-11.96 MW，块幅度有差别；日前四块均为正残差。将负荷日均/块增益0.60/0.25改为0.50/0.35，总强度0.85不变，减少跨小时块平均化；价格保留。只按当日块差异调整，不声称多日稳定。',
    edits=[('0.60 * (ratio.mean(axis=1, keepdims=True) - 1.0) + 0.25 * (lb - 1.0)', '0.50 * (ratio.mean(axis=1, keepdims=True) - 1.0) + 0.35 * (lb - 1.0)')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 9,
    '009：单日负荷MAE0.68 MW，日前预测偏高101.57元/MWh，四块实际减预测均负（-52.39至-147.34），但小时MAE143.40表明噪声大。将既有日前限幅块中位数增益0.15小幅改为0.20，保留80%原预测权重及微弱负荷校正；不将同日方向一致当作跨日证据。',
    edits=[('x[:, :, 2] += 0.15 * db', 'x[:, :, 2] += 0.20 * db')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 10,
    '010：单日前价高估34.51元/MWh，误差标准差仅5.17，四块实际减预测-32.47至-37.99相近；负荷误差符号则不统一。日前日均/块增益由0.50/0.10改为0.60/0.05，适度加强共同偏移并减少块差异权重，负荷设置不动。仅观察1天，仍保留75%原预测情景。',
    edits=[('0.50 * dr.mean(axis=1, keepdims=True) + 0.10 * db', '0.60 * dr.mean(axis=1, keepdims=True) + 0.05 * db')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 11,
    '011：单日负荷MAE16.33 MW、标准差19.20 MW，四块残差-10.60、18.96、-1.39、5.00，均值低估2.99 MW不能概括小时误差；超额成本40564元。保留0.40块负荷增益，将块内逐小时项0.15减至0.05，降低向未来迁移单小时噪声的强度。日前块设置不动；1天不足以辨认重复小时结构。',
    edits=[('0.40 * lb + 0.15 * (lr - lb)', '0.40 * lb + 0.05 * (lr - lb)')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 12,
    '012：单日负荷高估4.99 MW、MAE13.04 MW，四块实际减预测-5.52、1.47、1.32、-17.24 MW；日前日均偏差2.67元/MWh小于MAE22.44。由固定策略增加30%历史负荷情景，残差限幅35 MW、按六小时块乘0.30，保留价格预测及70%原情景。用块避免把末段负偏差铺满全天，仅1天不足以认定日际结构。',
    body='''lr = np.clip((ha - hf)[:, :, 0], -35.0, 35.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.30 * lb
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.70, np.full(len(hf), 0.30 / len(hf))])''')

record(BRANCH, WEEK, 13,
    '013：单日负荷MAE0.72 MW，日前MAE145.52、标准差170.29元/MWh，四块实际减预测-100.35、89.46、-117.01、29.50交替。由固定策略加入15%历史价格情景，先限幅180再取六小时中位数，乘0.12形成很弱的块校准；负荷不动。避免用一天正负抵消后的日均作全日修正，未认定块形态会延续。',
    body='''dr = np.clip((ha - hf)[:, :, 2], -180.0, 180.0)
db = np.repeat(np.median(dr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 2] += 0.12 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.85, np.full(len(hf), 0.15 / len(hf))])''')

record(BRANCH, WEEK, 14,
    '014：单日负荷实际/预测0.9979接近1；日前四块实际减预测20.45、21.44、1.94、-3.27元/MWh，后半日偏移很小。将日前块增益0.25/0.25/0.25/0.20改为0.30/0.30/0.15/0.10，温和表达本日半日差异，保持75%原预测权重。仅一天的分块证据，不推断固定日内规律。',
    edits=[('np.array([0.25, 0.25, 0.25, 0.20])', 'np.array([0.30, 0.30, 0.15, 0.10])')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 15,
    '015：单日负荷MAE13.45 MW、标准差16.41 MW，第三块实际减预测17.76 MW，其他块5.35、3.06、-5.01。原每小时负荷残差限幅10 MW会压缩这类块幅度；仅将限幅扩至18 MW，保留现有收缩增益与75%原预测情景，不放大价格调整。仍限幅且只见1天，不主张逐小时误差可直接外推。',
    edits=[('np.clip((ha - hf)[:, :, 0], -10.0, 10.0)', 'np.clip((ha - hf)[:, :, 0], -18.0, 18.0)')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 16,
    '016：单日负荷实际/预测1.0947且小时比率标准差0.0084，负荷共同偏移较清晰；日前均值偏差10.28但MAE110.17元/MWh，块残差含-37.83和10.50。保留负荷中位数修正，将日前四块增益从均为0.15减至均为0.08，减弱高噪声价格残差的影响。单日证据不足以确认价格误差方向。',
    edits=[('np.array([0.15, 0.15, 0.15, 0.15])', 'np.array([0.08, 0.08, 0.08, 0.08])')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 17,
    '017：单日负荷均值高估0.69 MW但MAE17.57 MW，四块残差14.75、-16.64、-12.17、11.29，正负块量级接近。将负荷块增益0.50/0.20/0.25/0.50改为均0.35，减少原配置对首末正残差块的偏重，保留极弱小时项与价格机制。仅1天不能证明任一块方向稳定。',
    edits=[('np.array([0.50, 0.20, 0.25, 0.50])', 'np.array([0.35, 0.35, 0.35, 0.35])')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 18,
    '018：单日负荷MW均值为预测高估6.64，但平均实际/预测1.0087，小时比率标准差0.2223；四块MW残差-6.92、-8.17、12.78、-24.23。原比率校准改为限幅40 MW的加性残差，日均乘0.05、六小时块乘0.35，保留20%历史情景权重，减少分母波动下比率方向与MW偏差不一致的影响。只见1天，不能判定新校准必然获益。',
    edits=[('ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.80, 1.20)\n    lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    x[:, :, 0] *= 1.0 + 0.05 * (ratio.mean(axis=1, keepdims=True) - 1.0) + np.repeat(np.array([0.30, 0.65, 0.55, 0.65]), 6)[None, :] * (lb - 1.0)',
            'lr = np.clip(r[:, :, 0], -40.0, 40.0)\n    lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    x[:, :, 0] += 0.05 * lr.mean(axis=1, keepdims=True) + 0.35 * lb')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 19,
    '019：单日长协价实际减预测均值2.78元/MWh、标准差0.92，四块2.98、2.44、2.40、3.32同向；负荷均值低估0.41 MW相对MAE4.11较弱。只将长协日均残差增益0.50提高至0.60，保留负荷与日前机制及70%原预测权重。该调节来自1天一致偏移，不构成持续性结论。',
    edits=[('x[:, :, 1] += 0.50 * tr.mean(axis=1, keepdims=True)', 'x[:, :, 1] += 0.60 * tr.mean(axis=1, keepdims=True)')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 20,
    '020：单日负荷低估10.44 MW但MAE23.84、标准差29.05，四块残差-2.90、7.51、8.81、28.32。将负荷块/块内增益0.30/0.10改为0.35/0.03，使有限修正更多表达块偏移，减少逐小时噪声迁移；保留40 MW限幅和75%原预测权重。没有跨日证据支持更强校正。',
    edits=[('0.30 * lb + 0.10 * (lr - lb)', '0.35 * lb + 0.03 * (lr - lb)')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 21,
    '021：单日前价高估27.12元/MWh、标准差3.80，四块实际减预测-24.15至-28.72相近；负荷MAE仅1.04 MW。将两个既有对称负荷情景中的日前日均增益均从0.30提高到0.45，块增益0.10不变，突出共同价格偏移。保留70%原预测，1天不支持全额校准。',
    edits=[('0.30 * dr.mean(axis=1, keepdims=True) + 0.10 * db', '0.45 * dr.mean(axis=1, keepdims=True) + 0.10 * db')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 22,
    '022：单日前价MAE123.12、标准差145.72元/MWh，块残差21.49、39.08、-54.94、55.78，日均低估15.35并不足以刻画小时不确定性。将历史情景和中心情景的全天日前中位数增益均由1.00收缩到0.35，保留双段报价、负荷块修正和长协处理。该改动降低高噪声价格偏移影响，只有1天不能确认全日同向修正。',
    edits=[('1.00 * da_block', '0.35 * da_block'), ('1.00 * np.median(r[:, :, 2])', '0.35 * np.median(r[:, :, 2])')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 23,
    '023：单日前价实际减预测四块14.62、41.14、46.55、46.36元/MWh，首块明显较小；负荷与长协误差幅度较小。将日前日均增益0.25减为0.15，保留0.60块增益，使共同修正对首块的扩散变弱，同时保留既有双段报价和65%原预测。仅按单日块差异收缩，未认定其跨日固定。',
    edits=[('0.25 * r[:, :, 2].mean(axis=1, keepdims=True) + 0.60 * db', '0.15 * r[:, :, 2].mean(axis=1, keepdims=True) + 0.60 * db')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 24,
    '024：单日负荷低估3.78 MW且小时比率标准差0.0077；日前四块实际减预测-32.01、-50.49、-5.11、-38.05，第三块接近零。日前日均/块增益0.20/0.35改为0.10/0.45，总增益0.55不变，以减少把其他块偏差均摊到第三块；负荷保留。单日证据不证明该形态可重复。',
    edits=[('0.20 * dr.mean(axis=1, keepdims=True) + 0.35 * db', '0.10 * dr.mean(axis=1, keepdims=True) + 0.45 * db')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 25,
    '025：单日长协价实际减预测四块1.81、2.58、1.19、2.26元/MWh同向，均值1.96；负荷比率1.0165、标准差0.0062。将长协块残差共同价格项0.50提高至0.60，并同步修改日前中的同一共同项，因此保留既有价差校准。双段报价与情景权重不变；单日仅支持小幅修正。',
    edits=[('0.50 * ltb', '0.60 * ltb')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 26,
    '026：单日负荷高估0.94 MW，四块实际减预测-1.25、-1.09、-0.81、-0.62均负，超额成本5012元；日前误差MAE仅5.30元/MWh。仅将常规情景负荷块增益0.45调至0.55，保留0.02小时项、尾部情景与报价网格。修正绝对量仍小，1天不足以支持全量替换预测。',
    edits=[('0.45 * load_block + 0.02 * (r[:, :, 0] - load_block)', '0.55 * load_block + 0.02 * (r[:, :, 0] - load_block)')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 27,
    '027：单日负荷高估13.95 MW、误差标准差1.39 MW，四块-12.98至-14.89 MW，小时负荷比率标准差0.0059。将中心负荷情景比率增益0.75提高至0.85，与历史情景的0.85一致，保留20%原预测和全部价格机制。只针对当日共同负荷偏移作有限增强，不声称日际持续。',
    edits=[('neutral[:, 0] *= 1.0 + 0.75 * (np.median(load_ratio) - 1.0)', 'neutral[:, 0] *= 1.0 + 0.85 * (np.median(load_ratio) - 1.0)')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 28,
    '028：单日长协价低估1.76元/MWh、标准差0.43，四块实际减预测1.59至1.88相近；负荷均值低估0.33 MW但标准差11.14。只将长协日均残差增益0.45提高至0.60，保持负荷和日前校准，避免由弱负荷均值扩大调整。保留70%原预测，1天不能确认长期偏移。',
    edits=[('x[:, :, 1] += 0.45 * tr.mean(axis=1, keepdims=True)', 'x[:, :, 1] += 0.60 * tr.mean(axis=1, keepdims=True)')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 29,
    '029：单日负荷高估2.05 MW但MAE8.37 MW，四块残差1.99、-5.02、-8.12、2.96，整体均值掩盖正负块；超额成本22304元。保留0.40块位置修正，将历史负荷情景相对逐小时中位数的离中心项0.15收缩至0.08。仅1天无跨日重复证据，因此减少对小时离中心形态的迁移。',
    edits=[('0.15 * (lr - np.median(lr, axis=0)[None])', '0.08 * (lr - np.median(lr, axis=0)[None])')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 30,
    '030：单日负荷四块残差2.40、4.46、4.84、-5.45 MW，日前四块16.76至69.86元/MWh均正但小时MAE107.15、标准差135.26。由固定策略增加25%联合情景：负荷残差限幅15后按块乘0.25，日前限幅180后取块中位数乘0.20；保留75%原预测。此为单日信息下的弱块校准，不预测冲击延续。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -15.0, 15.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -180.0, 180.0)
db = np.repeat(np.median(dr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.25 * lb
x[:, :, 2] += 0.20 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 31,
    '031：单日负荷MAE1.23 MW，日前MAE150.37、标准差171.49元/MWh，四块实际减预测-51.40、-39.25、152.42、35.16跨正负。保留限幅块中位数结构，仅将日前增益0.25减为0.15，长协和权重不变。单日均值低估24.23不能代表这类冲击，收缩其向未来的迁移。',
    edits=[('x[:, :, 2] += 0.25 * db', 'x[:, :, 2] += 0.15 * db')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 32,
    '032：单日前价高估11.41元/MWh且MAE同为11.41，四块实际减预测-8.65、-10.96、-11.67、-14.35，方向一致但幅度不同。将日前0.90日中位数改为0.75日中位数加0.15块均值，总增益不变，加入温和块幅度信息；负荷、长协与报价网格保留。单日不代表后续每天的块结构。',
    edits=[('x[:, :, 2] += 0.90 * dc', 'x[:, :, 2] += 0.75 * dc + 0.15 * db')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 33,
    '033：单日前价实际减预测四块13.11、32.76、35.53、12.74元/MWh，中间两块偏移较大；长协误差MAE0.51很小。将日前全局/块中心增益0.20/0.60改为0.10/0.70，总强度0.80保持，减少跨块均摊并保留既有双段情景结构。只按当前1天证据调整，未认定多日形态。',
    edits=[('0.20 * da_center + 0.60 * price_center[None, :, 1]', '0.10 * da_center + 0.70 * price_center[None, :, 1]')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 34,
    '034：单日前价高估36.84元/MWh、标准差6.20，四块实际减预测-35.78至-37.79很接近；负荷MAE16.19 MW明显比负荷均值5.77大。只将日前全局中位数增益0.30提高到0.45，保留块0.15及负荷校准，以小幅加强较清晰的当日共同价格偏移。1天证据不支持全额跟随。',
    edits=[('0.30 * np.median(r[:, :, 2]) + 0.15 * da_block[None]', '0.45 * np.median(r[:, :, 2]) + 0.15 * da_block[None]')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 35,
    '035：单日前价MAE107.16、标准差151.42元/MWh，四块实际减预测-49.18、-5.46、58.33、-51.06；均值高估11.84不能概括方向。将常规和完整情景中的日前日中位数增益均由0.80收缩至0.40，保留块0.10与小时0.02，不改变负荷或情景权重。仅1天，不把日内正负冲击当作稳定校正。',
    edits=[('0.80 * np.median(r[:, :, 2], axis=1, keepdims=True)', '0.40 * np.median(r[:, :, 2], axis=1, keepdims=True)')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 36,
    '036：单日负荷四块实际减预测7.34、15.42、8.26、4.79 MW均正，末块反而较小，小时比率标准差0.1257；日前噪声大。将历史与中心负荷情景块增益0.15/0.15/0.15/0.40改为0.25/0.30/0.25/0.20，降低原末块偏重，保留比率限幅和65%原预测。单日仅支持温和再分配。',
    edits=[('np.array([0.15, 0.15, 0.15, 0.40])', 'np.array([0.25, 0.30, 0.25, 0.20])')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 37,
    '037：单日负荷高估11.31 MW但标准差33.36，四块实际减预测-3.13、-18.80、-12.70、-10.63，第二块幅度最大。将负荷块增益0.20/0.20/0.45/0.55改为0.20/0.40/0.40/0.40，总和不变并降低最大增益，保留限幅及价格机制。此为单日块证据下的均衡修正，非跨日判断。',
    edits=[('np.array([0.20, 0.20, 0.45, 0.55])', 'np.array([0.20, 0.40, 0.40, 0.40])')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 38,
    '038：单日负荷均值误差仅-0.01 MW但MAE4.05，块残差0.32、0.95、-2.52、1.28；长协四块实际减预测均负，均值-1.14。日前MAE158.14而均值误差-0.54，正负抵消严重。由固定策略加入20%联合情景，仅以限幅12 MW的负荷块残差乘0.20和限幅6的长协日均乘0.40作弱校正，日前保持预测。只见1天，不迁移日前冲击。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -12.0, 12.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
td = np.clip(r[:, :, 1], -6.0, 6.0).mean(axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.20 * lb
x[:, :, 1] += 0.40 * td
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 39,
    '039：单日前价高估11.70元/MWh，四块实际减预测-14.90、-11.79、-13.80、-6.30，末块偏移较弱；负荷四块均负。将日前日均/块增益0.55/0.10改为0.45/0.20，总强度0.65不变，以减少较弱末块受到全日偏移的影响；负荷保持。单日不足以确认这个块差异会重现。',
    edits=[('0.55 * dr.mean(axis=1, keepdims=True) + 0.10 * db', '0.45 * dr.mean(axis=1, keepdims=True) + 0.20 * db')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 40,
    '040：单日负荷四块实际减预测2.63、3.03、3.51、3.21 MW接近；日前四块35.97、10.55、1.79、27.99元/MWh差别较大，长协均值误差很小。由固定策略加入30%情景：负荷残差限幅15后日均乘0.35，日前限幅100后块均值乘0.20，保留70%原预测。区别共同负荷偏移与价格块差异，只有1天故保守收缩。',
    body='''r = ha - hf
ld = np.clip(r[:, :, 0], -15.0, 15.0).mean(axis=1, keepdims=True)
dr = np.clip(r[:, :, 2], -100.0, 100.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.35 * ld
x[:, :, 2] += 0.20 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.70, np.full(len(hf), 0.30 / len(hf))])''')

record(BRANCH, WEEK, 41,
    '041：单日前价MAE103.80、标准差127.92元/MWh，四块实际减预测-14.00、-101.94、23.65、41.66，日均高估12.66相对噪声较小。将日前位置中的收缩小时均值/块中位数增益0.10/0.40改为0.05/0.25，保留既有0.03离中心项与负荷、长协机制。仅1天不足以将某个价格块冲击大幅带入未来。',
    edits=[('location[:, 2] = 0.10 * shrink[:, 2] * mean[:, 2] + 0.40 * block_location[:, 2]', 'location[:, 2] = 0.05 * shrink[:, 2] * mean[:, 2] + 0.25 * block_location[:, 2]')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 42,
    '042：单日负荷均值高估0.53 MW但MAE13.92，四块残差-10.83、5.96、0.69、2.06；日前高估27.91、标准差4.04，长协低估2.33、标准差0.60。由固定策略加入30%联合情景：负荷限幅30后块乘0.25，长协限幅6后日均乘0.50，日前限幅80后日均乘0.50，70%保留原预测。区分块负荷与较一致价格偏移，1天不支持全额修正。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -30.0, 30.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
td = np.clip(r[:, :, 1], -6.0, 6.0).mean(axis=1, keepdims=True)
dd = np.clip(r[:, :, 2], -80.0, 80.0).mean(axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.25 * lb
x[:, :, 1] += 0.50 * td
x[:, :, 2] += 0.50 * dd
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.70, np.full(len(hf), 0.30 / len(hf))])''')

record(BRANCH, WEEK, 43,
    '043：单日前价MAE138.41、标准差189.65元/MWh，四块实际减预测-81.52、113.16、35.27、48.17；负荷MAE仅1.48 MW。保留限幅和均值/中位数混合块表示，将日前0.30块加0.02小时偏离改为仅0.20块，减弱噪声迁移。保留70%原预测，1天不能辨认稳定逐小时冲击。',
    edits=[('x[:, :, 2] += 0.30 * db + 0.02 * (dr - db)', 'x[:, :, 2] += 0.20 * db')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 44,
    '044：单日长协价低估1.97元/MWh、标准差0.61，四块实际减预测1.65、1.96、2.14、2.12一致；负荷MAE1.09、日前MAE4.30均较小。仅将长协中位数增益0.80提高至0.90，保留其他校准、40%历史情景权重和报价网格。按1天清晰偏移小幅调整，不认定跨日恒定。',
    edits=[('x[:, :, 1] += 0.80 * ltc', 'x[:, :, 1] += 0.90 * ltc')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 45,
    '045：单日负荷MAE1.21 MW，四块残差-0.19、0.51、1.30、1.27较小；日前块残差9.84、29.99、9.76、-4.09，长协均值误差0.25相对MAE1.72弱。由固定策略增加20%联合情景，负荷限幅8后块乘0.20、日前限幅90后块乘0.25，不校正长协。保留80%原预测，1天不能支持把第二块价格偏移铺满全天。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -8.0, 8.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -90.0, 90.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.20 * lb
x[:, :, 2] += 0.25 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 46,
    '046：单日负荷高估5.40 MW、标准差22.86，四块实际减预测-13.03、0.15、-4.52、-4.22，首块幅度最大而次块近零。将负荷块增益0.25/0.20/0.30/0.50改为0.40/0.15/0.30/0.30，降低末块偏重并稍减总强度，保留限幅和价格机制。仅1天，不作多日重复形态判断。',
    edits=[('np.array([0.25, 0.20, 0.30, 0.50])', 'np.array([0.40, 0.15, 0.30, 0.30])')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 47,
    '047：单日前价MAE123.13、标准差154.95元/MWh，日均高估21.19，四块实际减预测-15.43、21.31、-37.35、-53.27有抵消；负荷MAE16.09也远大于均值0.52。仅将日前小时残差限幅160收紧至120元/MWh，保持0.15块增益及原权重，削弱极端小时对块校准的影响。单日不足以确定尾部冲击方向。',
    edits=[('np.clip(r[:, :, 2], -160.0, 160.0)', 'np.clip(r[:, :, 2], -120.0, 120.0)')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 48,
    '048：单日前价MAE182.67、标准差239.90元/MWh，四块实际减预测7.46、-145.65、-139.65、-57.67，第一块与后三块不同。保留既有块增益，将限幅后的块均值/中位数混合0.50/0.50改为0.25/0.75，以减少大幅小时误差对块位置的牵动；70%原预测保留。只见1天，未认定负偏移必然延续。',
    edits=[('0.50 * b.mean(axis=2) + 0.50 * np.median(b, axis=2)', '0.25 * b.mean(axis=2) + 0.75 * np.median(b, axis=2)')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 49,
    '049：单日负荷高估11.82 MW、比率标准差0.0063，长协高估1.89、标准差0.59；日前四块实际减预测35.27、-4.06、131.11、45.47，第二块与大日均不同。保留负荷和长协中位数机制，去掉日前0.05日均项，仅保留0.20块项，减少把第三块冲击传播到其他块。单日证据不支持全日共同价格偏移。',
    edits=[('x[:, :, 2] = current[None, :, 2] + 0.05 * dd + 0.20 * da_block', 'x[:, :, 2] = current[None, :, 2] + 0.20 * da_block')], source_kind='previous_strategy.py')

record(BRANCH, WEEK, 50,
    '050：单日长协价低估2.50元/MWh且MAE同为2.50，标准差0.79，四块实际减预测2.35至2.83相近；负荷MAE1.04 MW、日前MAE4.81且块方向不全相同。由固定策略增加25%历史情景，仅将限幅6后的长协日均残差乘0.50，负荷和日前维持原预测。用75%原预测权重收缩单日有限证据。',
    body='''td = np.clip((ha - hf)[:, :, 1], -6.0, 6.0).mean(axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.50 * td
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')
