"""Kov: explicit week-05 without-attribution proposals, authored case by case."""
from record_three_day_proposals import record

BRANCH = 'without_attribution'
WEEK = 5

record(BRANCH, WEEK, 1,
    '001：当日DA预测高估70.95元/MWh，四个六小时实际减预测均为负（-46.91至-108.69），但MAE达114.25；将继承策略的DA分块中心系数由0.35提高至0.50，保留原预测45%权重及中心化波动，有限度纠正同日各时段共同方向；仅1天证据，不认定跨日延续。',
    edits=[('0.35 * block[None] + 0.65', '0.50 * block[None] + 0.65')])

record(BRANCH, WEEK, 2,
    '002：当日DA日均偏差仅0.87元/MWh，但午后实际减预测32.19、晚间-25.02；负荷比0.9915，午后负荷残差-7.69MW且超额成本6274.51元；从固定策略新增保留60%原预测的联合情景，负荷比缩放30%、LT残差10%，DA分块中心20%及块内残差60%，容纳时段差异而不照搬单日方向；仅1天，运行期仍取此前7天。',
    body='''r = ha - hf
block = np.repeat(r[:, :, 2].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.30 * (safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0)
x[:, :, 1] += 0.10 * r[:, :, 1]
x[:, :, 2] += 0.20 * block + 0.60 * (r[:, :, 2] - block)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.60, np.full(len(hf), 0.40 / len(hf))])''')

record(BRANCH, WEEK, 3,
    '003：当日DA实际减预测的四块均值为11.54、-5.48、25.37、-11.87，日均4.89掩盖相反方向，价差符号4小时不符；把继承代码的逐日均值中心改为各日六小时块均值，沿用30%中心及85%块内波动强度，按时段表达误差；仅一天，不把块间差异外推为多日规律。',
    edits=[('day = r.mean(axis=1, keepdims=True)', 'day = np.repeat(r.reshape(len(hf), 4, 6, 3).mean(axis=2), 6, axis=1)')])

record(BRANCH, WEEK, 4,
    '004：当日LT预测高估1.62元/MWh且MAE同为1.62，四块实际减预测均在-1.40至-1.85；DA误差MAE117.63且块间异号，不能给出统一DA平移依据；仅把继承策略LT残差系数从0.25提高至0.55，有限度纳入该日一致的LT方向；证据仅1天，不认定持续偏差。',
    edits=[('x[:, :, 1] += 0.25 * r[:, :, 1]', 'x[:, :, 1] += 0.55 * r[:, :, 1]')])

record(BRANCH, WEEK, 5,
    '005：当日DA预测减实际仅-1.26元/MWh而MAE22.06，四块实际减预测2.04、6.85、9.20、-13.06；继承的平滑与原始情景都全量搬移每日DA中心，本次在两组DA情景各扣除65%的逐日均值，保留35%中心及原有小时波动，减少近零净偏差下的整体漂移；只有1天，不能确定以后中心仍接近零。',
    edits=[('y = current[None] + r', 'y = current[None] + r\n    da_day = r[:, :, 2].mean(axis=1, keepdims=True)\n    x[:, :, 2] -= 0.65 * da_day\n    y[:, :, 2] -= 0.65 * da_day')])

record(BRANCH, WEEK, 6,
    '006：当日负荷比1.0007、LT误差MAE0.77，DA午后实际减预测-27.41而其余块-1.14、4.17、0.66，超额成本2868.36元；从固定策略建立55%原预测加45%联合误差情景，负荷比20%、LT残差10%，DA用六小时中位中心25%及小时中心化残差65%，保留局部不确定性且不作全日强校正；仅1天观察。',
    body='''r = ha - hf
block = np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)
deviation = r[:, :, 2] - np.median(r[:, :, 2], axis=0)[None]
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.20 * (safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0)
x[:, :, 1] += 0.10 * r[:, :, 1]
x[:, :, 2] += 0.25 * block[None] + 0.65 * deviation
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.55, np.full(len(hf), 0.45 / len(hf))])''')

record(BRANCH, WEEK, 7,
    '007：当日DA实际减预测四块为-1.18、5.98、-22.54、-7.55，日均-6.32；继承策略分块中心权重0.25较弱，将其升至0.40，保留块内残差0.80及原预测45%，使午后与晚间的观测方向得到适量表达；仅1天，不能据此声称时段偏差持续。',
    edits=[('0.25 * block + 0.80', '0.40 * block + 0.80')])

record(BRANCH, WEEK, 8,
    '008：当日DA日均实际减预测0.13、MAE19.89，六小时块从11.35转至-16.54；负荷比1.0021但标准差0.0280，超额成本5500.92元；从固定策略新增40%经验情景并留60%原预测，负荷比收缩35%、LT残差10%，DA每日中心只取15%而中心化波动取65%，重点表示小时不确定性；仅1天，无法判断长期净偏差。',
    body='''r = ha - hf
day = r[:, :, 2].mean(axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.35 * (safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0)
x[:, :, 1] += 0.10 * r[:, :, 1]
x[:, :, 2] += 0.15 * day + 0.65 * (r[:, :, 2] - day)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.60, np.full(len(hf), 0.40 / len(hf))])''')

record(BRANCH, WEEK, 9,
    '009：当日实际负荷比1.0092，早间六小时负荷残差4.63MW，缺额成本952.18元高于超额395.37元；DA价差符号仅1小时不符，因此只把继承策略负荷比系数从0.30提高到0.45，保留价格与情景权重，适量纳入负荷上偏；一天样本不能证明持续上偏。',
    edits=[('x[:, :, 0] *= 1.0 + 0.3 *', 'x[:, :, 0] *= 1.0 + 0.45 *')])

record(BRANCH, WEEK, 10,
    '010：当日负荷预测高估0.47MW但MAE4.75、负荷比标准差0.0303，超额成本5158.85元、缺额1319.43元；价差符号仅1小时不符，从固定策略只新增30%权重的负荷情景、按实际/预测比的35%校准，70%权重保留原预测，价格仍用当日预测；这是单日负荷不确定性的有限表达，不推断多日方向。',
    body='''ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.35 * (ratio - 1.0)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.70, np.full(len(hf), 0.30 / len(hf))])''')

record(BRANCH, WEEK, 11,
    '011：当日负荷实际高于预测3.91MW、四块残差均为2.95至4.78MW，负荷比1.0206且标准差0.00825；DA误差MAE189.80且午后与其他块异号，单日不足以支持统一价格校正；从固定策略增加按历史负荷比60%收缩的负荷情景，原预测保留40%权重，价格输入保持预测值，先针对方向较清楚的负荷误差作有限修改；不把一天同向误差说成多日趋势。',
    body='''ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.60 * (ratio - 1.0)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.40, np.full(len(hf), 0.60 / len(hf))])''')

record(BRANCH, WEEK, 12,
    '012：当日DA实际高于预测28.97元/MWh且MAE相同，四块残差26.88至31.09全部同号；继承策略已直接建模价差误差，将跨历史日中位价差位移的系数从0.45提高至0.70，保留逐日去中心波动及三分之一锚点，使观测到的共同价格方向得到较充分但非全量表达；仅1天，不能认定持久偏差。',
    edits=[('spread_error - day_shift + 0.45 * np.median(day_shift)', 'spread_error - day_shift + 0.70 * np.median(day_shift)')])

record(BRANCH, WEEK, 13,
    '013：当日晚间负荷实际减预测-7.00MW、超额成本3068.67元，DA价差符号仅1小时不符且日均残差3.40远小于MAE18.40；选用前次未部署提案的分块负荷结构以表达局部负荷偏差，把DA中心/波动系数0.35/0.65降至0.20/0.45，并将原预测权重0.40升至0.55，降低价格移动强度；采用该源码因其分块负荷表达匹配当前事实，不基于验收结果，证据只有1天。',
    source_kind='previous_proposal.py',
    edits=[('0.35 * da_hour[None] + 0.65', '0.20 * da_hour[None] + 0.45'),
           ('np.r_[0.40, np.full(len(hf), 0.60 / len(hf))]', 'np.r_[0.55, np.full(len(hf), 0.45 / len(hf))]')])

record(BRANCH, WEEK, 14,
    '014：当日DA实际减预测日均4.27元/MWh、MAE22.12，四块11.50、9.06、4.48、-7.97，价差仅2小时异号；继承的截尾分块价格中心整体乘0.75，本次降到0.50，保留0.75的中心化波动及负荷模型，缩小有限样本对价格位置的平移；只凭1天无法判定其长期中心。',
    edits=[('x[:, :, 1:] += 0.75 * location[None]', 'x[:, :, 1:] += 0.50 * location[None]')])

record(BRANCH, WEEK, 15,
    '015：当日负荷比0.9912，四块实际减预测均为负（-0.11至-4.53MW），超额成本9456.38元而缺额802.89元；使用前次未部署提案的分块负荷中心和联合误差结构，把负荷块中心系数由0.30提高至0.55，同时原预测权重由0.35增至0.50，以强化观测方向并保留更大未校准锚点；源码选择基于其分块结构，未依据验收或未来收益，只有1天证据。',
    source_kind='previous_proposal.py',
    edits=[('1.0 + 0.3 * (load_block[None] - 1.0)', '1.0 + 0.55 * (load_block[None] - 1.0)'),
           ('np.r_[0.35, np.full(len(hf), 0.65 / len(hf))]', 'np.r_[0.50, np.full(len(hf), 0.50 / len(hf))]')])

record(BRANCH, WEEK, 16,
    '016：当日负荷凌晨实际减预测8.68MW、午后-5.26MW，负荷比标准差0.0466而日均比1.0046，超额成本10982.51元；选用前次未部署提案的局部负荷中位中心和有界偏离表达，因其可保留块间反向的负荷误差，但新增50%原预测锚点，原规则化及尾部情景权重分别改为35%和15%，防止单日大振幅被全权重搬移；不使用验收成绩解释源码选择，只有1天观察。',
    source_kind='previous_proposal.py',
    edits=[('np.concatenate((regular, tail))', 'np.concatenate((current[None], regular, tail))'),
           ('np.r_[np.full(len(hf), 0.7 / len(hf)), np.full(len(hf), 0.3 / len(hf))]', 'np.r_[0.50, np.full(len(hf), 0.35 / len(hf)), np.full(len(hf), 0.15 / len(hf))]')])

record(BRANCH, WEEK, 17,
    '017：当日DA前三块实际减预测为-0.04、1.97、-1.13，晚间为-16.03元/MWh，日均-3.81主要来自晚间；将继承策略六小时DA中心系数由0.35增至0.50，保留块内波动0.70及40%原预测锚点，表达局部而非全日偏移；只有一天，晚间方向是否重复未知。',
    edits=[('0.35 * day_da + 0.7', '0.50 * day_da + 0.7')])

record(BRANCH, WEEK, 18,
    '018：当日DA预测高估8.59元/MWh，四块实际减预测均为负（-4.25至-11.48）；负荷上午3.72MW、午后-4.55MW和晚间-4.03MW，超额成本3421.52元；从固定策略新增50%联合情景，按40%逐时负荷比、15%LT残差、50%DA稳健分块中心及50%中心化DA波动校准，保留另50%原预测；只有1天，同向DA块证据不等于跨日规律。',
    body='''r = ha - hf
block = np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)
da_hour = np.median(r[:, :, 2], axis=0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.40 * (safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0)
x[:, :, 1] += 0.15 * r[:, :, 1]
x[:, :, 2] += 0.50 * block[None] + 0.50 * (r[:, :, 2] - da_hour[None])
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.50, np.full(len(hf), 0.50 / len(hf))])''')

record(BRANCH, WEEK, 19,
    '019：当日实际负荷比1.0198、实际负荷比预测高3.43MW，四块残差1.13至5.15MW均为正；继承策略仅取25%的逐时负荷比修正，本次提高至45%，保留价格模型及50%原预测权重，有限加强对负荷上偏的反映；只有1天，不能断言后续持续上偏。',
    edits=[('x[:, :, 0] *= 1.0 + 0.25 *', 'x[:, :, 0] *= 1.0 + 0.45 *')])

record(BRANCH, WEEK, 20,
    '020：当日DA四块实际减预测-18.06、22.25、16.73、14.66元/MWh，价差6小时符号不符；前次未部署提案已有分块DA中心和块内残差，适合表达凌晨与其余时段的反向误差，采用该结构并把中心/波动系数0.30/0.60改为0.45/0.65，维持50%原预测权重；选择源码仅因当前时段证据与结构匹配，不依据验收，只有1天历史。',
    source_kind='previous_proposal.py',
    edits=[('0.30 * block + 0.60', '0.45 * block + 0.65')])

record(BRANCH, WEEK, 21,
    '021：当日实际负荷高于预测4.05MW、负荷比1.0222，四块负荷残差0.60至6.88MW均为正；继承两段报价模型的经验情景仅取50%负荷比修正，本次提高至65%，保留现有中心场景及价格模型，适度增强对同日上偏负荷的表达；只有1天，不能确认跨日持续。',
    edits=[('x[:, :, 0] = current[None, :, 0] * (1.0 + 0.5 * (ratio - 1.0))', 'x[:, :, 0] = current[None, :, 0] * (1.0 + 0.65 * (ratio - 1.0))')])

record(BRANCH, WEEK, 22,
    '022：当日DA实际减预测日均6.44元/MWh，四块-1.06、12.10、4.88、9.85，价差5小时符号不符；继承经验情景原来全量搬移DA残差，本次分为六小时中心50%与块内波动80%，保留原中心场景和两段定价，降低对单日价格残差的全量依赖而保持局部误差；只有1天，方向是否延续未知。',
    edits=[('x = current[None] + r', 'x = current[None] + r\n    da_block = np.repeat(r[:, :, 2].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    x[:, :, 2] = current[None, :, 2] + 0.50 * da_block + 0.80 * (r[:, :, 2] - da_block)')])

record(BRANCH, WEEK, 23,
    '023：当日负荷比1.0003，DA净偏差2.08元/MWh远小于MAE16.78，价差仅2小时符号不符；继承结构给予75%误差情景权重，本次原预测权重由25%增至40%、经验情景降至60%，沿用分块去中心和0/2000两段价格范围，减少近零净偏差下的校准支配；仅1天证据，不说明原策略过度校准已被证明。',
    edits=[('np.r_[0.25, np.full(len(hf), 0.75 / len(hf))]', 'np.r_[0.40, np.full(len(hf), 0.60 / len(hf))]')])

record(BRANCH, WEEK, 24,
    '024：当日DA预测高估18.25元/MWh，但四块实际减预测-15.33、-22.41、-42.20、6.92，晚间反向且价差3小时不符；继承模型的中心和经验情景都校准DA，本次新增20%原预测锚点，中心/经验权重改为30%/50%，仍保留分块价格修正，同时表达仅1天方向不充分的可能；不据此推断长期校准成败。',
    edits=[('np.concatenate((center[None], x))', 'np.concatenate((current[None], center[None], x))'),
           ('np.r_[0.35, np.full(len(hf), 0.65 / len(hf))]', 'np.r_[0.20, 0.30, np.full(len(hf), 0.50 / len(hf))]')])

record(BRANCH, WEEK, 25,
    '025：当日LT净偏差0.09元/MWh、MAE0.89，DA分块实际减预测-10.72、3.94、-10.10、3.60；继承策略全量移动LT共同价格水平，本次把LT残差系数改为0.25，并在DA重构中同步改为0.25以维持原价差情景，收缩微小LT误差对清算阈值的扰动；价格价差建模及负荷结构沿用，只有1天不能判断长期LT偏差。',
    edits=[('x[:, :, 1] += r[:, :, 1]', 'x[:, :, 1] += 0.25 * r[:, :, 1]'),
           ('x[:, :, 2] += r[:, :, 1] - spread_adjust', 'x[:, :, 2] += 0.25 * r[:, :, 1] - spread_adjust')])

record(BRANCH, WEEK, 26,
    '026：当日负荷实际比预测高1.64MW，四块残差0.33、1.52、0.87、3.82MW均为正，负荷比1.0085；将继承规则化和尾部情景的负荷混合从50%预测/50%实际比修正改为35%/65%，保留稳健价格处理和0/2000两段报价，有限增加观测负荷方向的表达；只有1天，不认定跨日上偏。',
    edits=[('0.5 * current[None, :, 0] + 0.5 * load', '0.35 * current[None, :, 0] + 0.65 * load')])

record(BRANCH, WEEK, 27,
    '027：当日负荷预测高估1.39MW，四块实际减预测1.40、-3.28、-2.91、-0.77MW，超额成本5902.66元；继承模型已分离块中心和小时噪声，将经验负荷块中心系数0.50升至0.65、中性场景块中心0.30升至0.40，保留块内负荷波动0.25及价格模型；增强局部下偏表达但不把一天当作长期趋势。',
    edits=[('0.50 * smooth[:, :, 0] + 0.25', '0.65 * smooth[:, :, 0] + 0.25'),
           ('neutral[:, 0] += 0.30 *', 'neutral[:, 0] += 0.40 *')])

record(BRANCH, WEEK, 28,
    '028：当日负荷四块实际减预测-1.54、-3.80、4.28、6.90MW，负荷MAE5.93但日均仅1.46；继承负荷位置估计75%分块/25%逐时中位数，本次改为90%/10%，保留总中心强度0.50及中心化波动0.40，以块级池化表达前后半日相反方向，减少孤立小时中心影响；只观察1天，不保证这种时段形态重复。',
    edits=[('location = 0.75 * block + 0.25 * np.median(ratio, axis=0)', 'location = 0.90 * block + 0.10 * np.median(ratio, axis=0)')])

record(BRANCH, WEEK, 29,
    '029：当日DA四块实际减预测-3.70、18.50、-22.05、20.18元/MWh，日均3.23不足以概括相反时段且价差5小时异号；将继承DA分块中心系数0.45提高至0.60，沿用0.85中心化波动、25%原预测及0/2000两段报价，强化局部位置表达；仅1天，不能称为稳定分时偏差。',
    edits=[('0.45 * da_block[None] + 0.85', '0.60 * da_block[None] + 0.85')])

record(BRANCH, WEEK, 30,
    '030：当日实际负荷比1.0235，四块负荷实际减预测3.98、5.19、3.21、4.63MW均为正；继承策略负荷分块位置系数0.45，本次提高至0.60，保留各时段既有波动和DA分块处理，有限吸收该日共同负荷上偏；作者只见1天，不推断跨日持续，运行校准仍用求解日前7天。',
    edits=[('1.0 + 0.45 * (location[None] - 1.0)', '1.0 + 0.60 * (location[None] - 1.0)')])

record(BRANCH, WEEK, 31,
    '031：当日DA实际减预测四块为20.00、-4.31、8.71、12.67元/MWh，MAE24.27且日均9.27，块级方向比统一平移更有辨识度；继承DA位置由70%分块/30%逐时中位数组成，本次改为85%/15%，保留外层0.60强度及正反残差情景，增加分块池化、降低孤立小时中心影响；作者仅见1天，不认定形态重复。',
    edits=[('center[:, 2] = 0.70 * da_block + 0.30 * center[:, 2]', 'center[:, 2] = 0.85 * da_block + 0.15 * center[:, 2]')])

record(BRANCH, WEEK, 32,
    '032：当日LT预测减实际-0.17元/MWh、MAE0.63，四块LT残差仅-0.16至0.39；DA块残差在-15.24与6.89之间且价差仅2小时不符；继承经验情景原来全量搬移LT，本次单独缩为30%LT残差，保留DA、负荷和中心场景，减少准确LT预测附近的清算阈值扰动；仅1天，不能认定以后LT同样准确。',
    edits=[('x = current[None] + r', 'x = current[None] + r\n    x[:, :, 1] = current[None, :, 1] + 0.30 * r[:, :, 1]')])

record(BRANCH, WEEK, 33,
    '033：当日负荷比0.9991接近1，但早间实际减预测3.55MW、午后-6.13MW，负荷MAE6.02且超额成本9357.64元；继承模型的全时段最小二乘负荷比例掩盖局部反向误差，本次改为35%六小时负荷比中位中心加40%逐时中心化偏离，价格及情景权重沿用；只凭一天不推断长期分时结构。',
    edits=[('    scale = float(np.sum(fload * ha[:, :, 0]) / max(np.sum(fload * fload), 1e-9))\n', ''),
           ('x[:, :, 0] *= 0.75 + 0.25 * scale + 0.5 * (ratio - np.median(ratio, axis=0)[None])', 'load_block = np.repeat(np.median(ratio.reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    x[:, :, 0] *= 1.0 + 0.35 * (load_block[None] - 1.0) + 0.40 * (ratio - np.median(ratio, axis=0)[None])')])

record(BRANCH, WEEK, 34,
    '034：当日DA实际减预测前两块5.64、3.58，后两块-11.98、-8.62元/MWh，价差5小时符号不符；继承DA中心只取30%逐时中位数，本次改为40%六小时稳健中心，中心化波动从85%收至75%，保留20%原预测及负荷结构，以较粗时段表达相反方向；只有1天，分块模式是否延续未知。',
    edits=[('x[:, :, 2] = current[None, :, 2] + 0.30 * da_hour[None] + 0.85 * (r[:, :, 2] - da_hour[None])', 'da_block = np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    x[:, :, 2] = current[None, :, 2] + 0.40 * da_block[None] + 0.75 * (r[:, :, 2] - da_hour[None])')])

record(BRANCH, WEEK, 35,
    '035：当日DA实际减预测日均4.85元/MWh而MAE26.39，四块-3.97、10.77、14.53、-1.92；继承低秩规则化之外的30%原始情景全量带入DA位置，本次仅把该分支DA改为45%分块中心与85%逐时中心化残差，保留其负荷/LT与规则化分支，使两类情景都避免全量单日中心搬移；只有1天，不据此断定低秩或原始分支优劣。',
    edits=[('full = current[None] + r', 'full = current[None] + r\n    full[:, :, 2] = current[None, :, 2] + 0.45 * block_center[None, :, 2] + 0.85 * (r[:, :, 2] - center[None, :, 2])')])

record(BRANCH, WEEK, 36,
    '036：当日负荷比0.9972、前三块负荷实际减预测0.93、-0.79、0.70MW而晚间-4.11MW，超额成本2863.38元；把继承锚点的30%逐时负荷中位数修正改为45%六小时负荷比中位数修正，保留经验情景40%逐时负荷校准及价格模型，用块池化表达局部下偏；仅一天，不能认定晚间下偏持续。',
    edits=[('anchor[:, 0] *= 1.0 + 0.3 * (np.median(ratio, axis=0) - 1.0)', 'load_block = np.repeat(np.median(ratio.reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    anchor[:, 0] *= 1.0 + 0.45 * (load_block - 1.0)')])

record(BRANCH, WEEK, 37,
    '037：当日负荷预测高估1.72MW，凌晨/午后负荷残差-2.85/-6.14MW，另外两块0.80/1.30MW，超额成本3688.96元；继承负荷块中心/中心化偏离系数均为0.50，本次改为0.65/0.40，强化局部位置同时收缩逐时噪声，保留25%原预测及两段报价；只有1天，不把各块方向当作持续趋势。',
    edits=[('1.0 + 0.5 * (load_block[None] - 1.0) + 0.5 * (ratio - load_hour[None])', '1.0 + 0.65 * (load_block[None] - 1.0) + 0.40 * (ratio - load_hour[None])')])

record(BRANCH, WEEK, 38,
    '038：当日DA实际高于预测12.50元/MWh、MAE17.82，四块-2.64、21.46、8.31、22.87；继承锚点DA分块中心系数0.55，本次提高至0.75，维持40%锚点/60%联合情景及其他校准，使大部分时段的共同上偏得到适量表达；仅1天，凌晨反向和未来未知均不能忽略。',
    edits=[('anchor[:, 2] += 0.55 *', 'anchor[:, 2] += 0.75 *')])

record(BRANCH, WEEK, 39,
    '039：当日DA实际减预测四块为1.03、-1.90、-20.44、-7.55元/MWh，日均-7.21主要集中在后半日；继承模型去除全局价格均值后只加回30%DA全局均值，本次DA改为45%六小时稳健中心加80%逐时中心化偏离，保留LT去均值、负荷结构及30%原预测，避免用单一日均值概括局部误差；仅1天观察。',
    edits=[('x[:, :, 2] += 0.3 * np.mean(r[:, :, 2])', 'da_block = np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    x[:, :, 2] = current[None, :, 2] + 0.45 * da_block[None] + 0.80 * (r[:, :, 2] - np.median(r[:, :, 2], axis=0)[None])')])

record(BRANCH, WEEK, 40,
    '040：当日DA误差MAE仅4.02元/MWh且价差24小时符号全一致；负荷实际高于预测3.08MW、比值1.0162，四块残差0.26至5.24MW均为正；只将经验和锚点两组的负荷分块中心系数0.40提高至0.60，价格处理及波动保持，有限加强负荷上偏表达；仅1天，不能外推持续性。',
    edits=[('1.0 + 0.40 * (sample_block[None] - 1.0)', '1.0 + 0.60 * (sample_block[None] - 1.0)'),
           ('1.0 + 0.40 * (np.repeat(load_block, 6) - 1.0)', '1.0 + 0.60 * (np.repeat(load_block, 6) - 1.0)')])

record(BRANCH, WEEK, 41,
    '041：当日负荷日均实际减预测-0.53MW，但早间-4.16MW、午后2.41MW，超额成本3218.82元；继承负荷位置由逐时收缩均值和分块位置构成，本次额外分块项由0.10提高至0.20，使总分块系数由0.35增至0.45，保留逐时收缩、波动及价格模型，有限加强块间反向误差表达；只有1天，未推断长期方向。',
    edits=[('location[:, 0] += 0.1 * block_location[:, 0]', 'location[:, 0] += 0.20 * block_location[:, 0]')])

record(BRANCH, WEEK, 42,
    '042：当日DA实际高于预测18.62元/MWh，四块残差52.62、-6.68、12.14、16.38，凌晨偏差突出；把继承价格分块位置的DA系数0.45提高至0.60，LT系数0.40、块间/块内波动及20%原预测权重均保留，有限增强该日较明显的DA分块偏移；只见1天，上午反向也说明不能统一全日外推。',
    edits=[('np.array([0.40, 0.45])', 'np.array([0.40, 0.60])')])

record(BRANCH, WEEK, 43,
    '043：当日DA实际减预测日均1.33元/MWh、MAE19.55，四块2.79、11.03、-19.64、11.12；继承策略仅有经校准情景且DA中心化波动全量加入，本次新增25%原预测情景、原经验情景均分75%，保留加法/比例负荷混合及分块DA位置，表达一天净偏差较小但时段反向的不确定性；不声称已证实过度校准。',
    edits=[('return expected_two_price(current, upper, np.maximum(x, 0.0))', 'return expected_two_price(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.25, np.full(len(hf), 0.75 / len(hf))])')])

record(BRANCH, WEEK, 44,
    '044：当日负荷预测高估2.98MW、实际/预测比0.9864，凌晨和晚间负荷残差-4.70/-5.90MW，午后-1.67MW而早间0.35MW；将继承负荷局部中位中心系数从0.50提高至0.65，保留0.45中心化偏离和已存在的LT/DA模型，适量增加局部下偏修正；只有1天，不能认定持续高估。',
    edits=[('1.0 + 0.5 * (local[None] - 1.0)', '1.0 + 0.65 * (local[None] - 1.0)')])

record(BRANCH, WEEK, 45,
    '045：当日DA日均实际减预测2.96元/MWh远小于MAE24.98，四块8.86、-12.06、5.90、9.15且价差3小时异号；将继承DA分块中心系数0.65降至0.50，保留0.85中心化波动、20%原预测及负荷结构，收缩单日不足以确认的价格位置移动；只看到1天，未据成本反推校准效果。',
    edits=[('0.65 * da_block[None] + 0.85', '0.50 * da_block[None] + 0.85')])

record(BRANCH, WEEK, 46,
    '046：当日DA六小时实际减预测-10.56、23.10、-6.10、4.02元/MWh交替反向；继承规则化价格先计算三小时中心再给予相邻块合计50%权重，本次当前块/前块/后块权重由0.50/0.25/0.25改为0.70/0.15/0.15，保留其外层0.65强度与原始情景，以减少跨块平滑对反向局部误差的抵消；只有1天，形态持续性未知。',
    edits=[('price_smooth = 0.5 * price_block + 0.25 * np.roll(price_block, 1, axis=0) + 0.25 * np.roll(price_block, -1, axis=0)', 'price_smooth = 0.70 * price_block + 0.15 * np.roll(price_block, 1, axis=0) + 0.15 * np.roll(price_block, -1, axis=0)')])

record(BRANCH, WEEK, 47,
    '047：当日负荷预测高估22.07MW、实际/预测比0.9189、MAE27.73，四块实际减预测-19.04、2.80、-32.93、-39.10MW，超额成本11996.60元；继承负荷位置半数来自全局中位数，本次改成80%分块/20%全局，保留外层0.80修正强度及尾部情景，让早间近中性与后半日显著下偏分开表达；仅1天，不能将大误差认作持久模式。',
    edits=[('load_location = 0.5 * load_block + 0.5 * np.median(r[:, :, 0])', 'load_location = 0.80 * load_block + 0.20 * np.median(r[:, :, 0])')])

record(BRANCH, WEEK, 48,
    '048：当日LT实际高于预测1.52元/MWh、MAE1.63，四块LT残差1.39、1.06、1.56、2.06均为正；把继承中心场景的LT分块修正从50%补至75%，通过额外25%LT分块中位数实现，保留DA与负荷校准及20%原预测锚点，使该日一致LT方向得到有限增强；只有1天，不认定跨日稳定。',
    edits=[('center[:, 2] += 0.15 * np.repeat', 'center[:, 1] += 0.25 * np.repeat(np.median(r[:, :, 1].reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    center[:, 2] += 0.15 * np.repeat')])

record(BRANCH, WEEK, 49,
    '049：当日DA净偏差5.03元/MWh但MAE33.19，价差7小时符号不符，四块均值仅-0.88至-11.60；继承策略已包含上下四分位价差联合情景，本次各压力情景权重由5%升至10%，普通经验权重70%降至60%，原预测仍20%，对正反价差不确定性对称增加代表性；仅1天，不作单边价格方向或未来收益判断。',
    edits=[('np.r_[np.full(len(hf), 0.7 / len(hf)), 0.05, 0.05, 0.2]', 'np.r_[np.full(len(hf), 0.60 / len(hf)), 0.10, 0.10, 0.20]')])

record(BRANCH, WEEK, 50,
    '050：当日DA实际减预测凌晨-17.85元/MWh，其余三块-1.36、0.23、0.39，日均-4.65掩盖局部偏差；继承DA位置为逐时与六小时中位各50%，本次改为20%逐时/80%分块，保持总中心强度0.50、波动0.85与负荷模型，以块池化表达集中在凌晨的误差；仅一天，不能断言后续重复。',
    edits=[('da_location = 0.5 * da_hour + 0.5 * da_block', 'da_location = 0.20 * da_hour + 0.80 * da_block')])
