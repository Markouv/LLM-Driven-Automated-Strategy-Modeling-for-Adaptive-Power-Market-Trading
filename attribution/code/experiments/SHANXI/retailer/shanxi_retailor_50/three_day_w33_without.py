"""Kov: explicit week-33 proposals, without attribution; no strategy search."""
from record_three_day_proposals import record

BRANCH = 'without_attribution'
WEEK = 33

record(BRANCH, WEEK, 1,
    '日前价格校准按当日分块强弱收缩；实际减预测的日前价四块均值为-46.79、-51.79、-13.96、-8.71元/MWh，负荷比0.9451；把原四块统一0.35改为0.40、0.40、0.20、0.15，保留原负荷与情景权重。仅1天证据，不推断跨日延续。',
    edits=[('np.array([0.35, 0.35, 0.35, 0.35])', 'np.array([0.40, 0.40, 0.20, 0.15])')])

record(BRANCH, WEEK, 2,
    '轻度加强同日一致的负荷不足校准；实际负荷24小时均高于预测，日均差15.00MW，四块负荷比1.0766、1.0664、1.1017、1.0983，观测缺额成本16342.34元；把日均比例系数0.50升至0.55、块均0.15升至0.20，保留65%原始情景与价格校准。仅1天不足以确认长期偏差或成本因果。',
    edits=[('0.50 * (ratio.mean(axis=1, keepdims=True) - 1.0) + 0.15 * (lb - 1.0)', '0.55 * (ratio.mean(axis=1, keepdims=True) - 1.0) + 0.20 * (lb - 1.0)')])

record(BRANCH, WEEK, 3,
    '收缩方向不一致的负荷块校准；负荷日均实际减预测仅-0.17MW但MAE22.14MW，四块均值-6.04、0.27、-3.43、8.50MW；将负荷块均系数0.60降至0.30，保留小幅日均与原价格情景。只有1天，避免将抵消后的噪声解释为固定时段规律。',
    edits=[('0.05 * lr.mean(axis=1, keepdims=True) + 0.60 * lb', '0.05 * lr.mean(axis=1, keepdims=True) + 0.30 * lb')])

record(BRANCH, WEEK, 4,
    '温和加强日前价块校准；日前价实际减预测日均15.74元/MWh，四块24.50、14.20、16.05、8.19均为正，负荷MAE仅4.73MW；将日前块系数0.25改为0.35，保留75%原始情景及原负荷处理。1天同向仅支持有限调整。',
    edits=[('x[:, :, 2] += 0.25 * db', 'x[:, :, 2] += 0.35 * db')])

record(BRANCH, WEEK, 5,
    '从实际部署固定策略加入低权重价格校准；负荷比标准差0.1507且块均差有正有负，暂不平移负荷；长期价24小时实际均高于预测、日均2.60元/MWh，日前价四块均低于预测、日均-8.23。新情景使用长期价日均残差0.35和日前块残差0.20，分别限幅8与60，原始情景80%。仅1天，不把成本或前提案状态当作策略优劣证据。',
    body='''r = ha - hf
tr = np.clip(r[:, :, 1], -8.0, 8.0)
dr = np.clip(r[:, :, 2], -60.0, 60.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.35 * tr.mean(axis=1, keepdims=True)
x[:, :, 2] += 0.20 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 6,
    '从固定策略仅增加小幅长期价校准；负荷MAE0.98MW，日前价MAE78.40而日均残差仅-6.73元/MWh、分块末段转正，方向证据薄弱；长期价24小时实际均较预测高，均差1.96、标准差0.69。新情景以限幅6元的长期价日均残差0.40校准，情景权重20%，不改负荷及日前价。1天不足以证明跨日稳定。',
    body='''tr = np.clip((ha - hf)[:, :, 1], -6.0, 6.0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.40 * tr.mean(axis=1, keepdims=True)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 7,
    '有限加强后半日的日前价格块残差；日前价实际减预测四块-23.50、-13.66、-76.77、-134.03元/MWh，MAE112.96显示波动大；将统一0.10块系数改为0.10、0.10、0.20、0.25，保留负荷、长期价与55%原始情景。只依据当日后两块偏差较大，不声称长期时段规律。',
    edits=[('x[:, :, 2] += 0.10 * day', 'x[:, :, 2] += np.repeat(np.array([0.10, 0.10, 0.20, 0.25]), 6)[None, :] * day')])

record(BRANCH, WEEK, 8,
    '将日前校准部分汇总到日均并略减总幅度；日前价22小时实际高于预测，四块均差45.02、27.84、20.30、37.18元/MWh，负荷比0.9274；把日前0.05日均加0.60块均改为0.20日均加0.40块均，保留负荷与权重。日内同向支持有限汇总，但1天无法验证后续持续性。',
    edits=[('0.05 * dd + 0.60 * db', '0.20 * dd + 0.40 * db')])

record(BRANCH, WEEK, 9,
    '温和增加稳健日前价修正；负荷MAE0.95MW，日前价四块实际减预测均为负、日均-81.16元/MWh，但小时MAE125.62且8小时为正；将已有截尾块中位数系数0.20升至0.25，保留80%原始情景及负荷、长期价处理。使用中位数保留抗极端值结构，仅1天不支持强修正。',
    edits=[('x[:, :, 2] += 0.20 * db', 'x[:, :, 2] += 0.25 * db')])

record(BRANCH, WEEK, 10,
    '以日均替代近乎一致的日前块项；日前价24小时实际低于预测，日均-35.95元/MWh、标准差4.26，四块在-37.10至-33.74之间；把0.60日均加0.05块均合并为0.65日均，保留负荷与情景权重。仅利用当日块间差异小进行平滑，不外推跨日规律。',
    edits=[('0.60 * dr.mean(axis=1, keepdims=True) + 0.05 * db', '0.65 * dr.mean(axis=1, keepdims=True)')])

record(BRANCH, WEEK, 11,
    '小幅加强同日同向的日前价校准；日前价21小时实际高于预测，四块均差18.22、33.33、27.04、51.15元/MWh；负荷MAE29.21MW且块方向不一，保持其已有截尾处理。将日前块系数0.25升至0.30并保留65%原始情景；只有1天，不证明下周仍同向。',
    edits=[('x[:, :, 2] += 0.25 * db', 'x[:, :, 2] += 0.30 * db')])

record(BRANCH, WEEK, 12,
    '收缩负荷块调整幅度；负荷日均实际减预测0.50MW而MAE15.89MW，四块-1.37、-5.23、-3.22、11.80MW相互抵消；将0.30负荷块系数降为0.20，保留70%原始情景和现有价格输入。缺额成本14010.98元不单独证明校准方向，1天不足以确认块形状可重复。',
    edits=[('x[:, :, 0] += 0.30 * lb', 'x[:, :, 0] += 0.20 * lb')])

record(BRANCH, WEEK, 13,
    '给现有低权重情景加入有限长期价校准；负荷MAE0.93MW，日前价正负各12小时、MAE134.27元/MWh，保持其原有小幅中位数处理；长期价实际减预测四块均为负、日均-1.61元/MWh。新增限幅6元的长期价日均残差0.30，保持85%原始情景。仅1天同向，不能称为持续偏差。',
    edits=[('x[:, :, 2] += 0.12 * db', 'x[:, :, 1] += 0.30 * np.clip((ha - hf)[:, :, 1], -6.0, 6.0).mean(axis=1, keepdims=True)\n    x[:, :, 2] += 0.12 * db')])

record(BRANCH, WEEK, 14,
    '以小幅日均替代日前价不对称块系数；日前价24小时实际均高于预测，日均28.57元/MWh、标准差4.76，四块24.40至31.94均同向；用0.30截尾日均残差替代0.30、0.30、0.15、0.10分块系数，保留75%原始情景及负荷、长期价处理。当天证据支持汇总，不证明长期恒定。',
    edits=[('np.repeat(np.array([0.30, 0.30, 0.15, 0.10]), 6)[None, :] * db', '0.30 * dr.mean(axis=1, keepdims=True)')])

record(BRANCH, WEEK, 15,
    '在原联合情景中补入有限日前价残差；日前价实际减预测四块-19.28、-15.64、-2.02、-22.48元/MWh，日均-14.85而MAE22.51；新增限幅80元的六小时块残差0.20，保留75%原始情景和已有负荷、长期价校准。负荷块方向混合，不追加全日负荷平移；只有1天证据。',
    edits=[('x[:, :, 1] += 0.30 * tb', 'x[:, :, 1] += 0.30 * tb\n    dr = np.clip((ha - hf)[:, :, 2], -80.0, 80.0)\n    db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    x[:, :, 2] += 0.20 * db')])

record(BRANCH, WEEK, 16,
    '保留负荷校准并进一步收缩噪声较大的日前价项；负荷比1.0954、标准差0.0101且24小时实际均高于预测；日前价日均差-4.20元/MWh但MAE76.33，四块-55.83、19.87、-33.97、53.12交替。将四块日前系数从0.08降至0.04，不降低已有负荷情景权重。只有1天，无法确认日前时段方向可重复。',
    edits=[('np.array([0.08, 0.08, 0.08, 0.08])', 'np.array([0.04, 0.04, 0.04, 0.04])')])

record(BRANCH, WEEK, 17,
    '收缩日前价弱证据块及小时细项；日前价实际减预测四块-26.32、1.84、-6.65、-5.51元/MWh，后面三块均值较小；将0.55块均加0.05小时偏差改为0.45、0.15、0.25、0.25块均，保留负荷和长期价校准、60%原始情景。负荷MAE0.91MW；仅1天不足以支持复制小时噪声。',
    edits=[('0.55 * db + 0.05 * (dr - db)', 'np.repeat(np.array([0.45, 0.15, 0.25, 0.25]), 6)[None, :] * db')])

record(BRANCH, WEEK, 18,
    '使负荷块统计更抗单小时异常；负荷日均差1.31MW、MAE23.61MW，末块有单小时110.07MW实际减预测，而该块其他小时介于-18.57与21.06MW；在原40MW限幅之后，把六小时纯均值替换为均值和中位数各半，保持校准幅度、价格处理和80%原始情景。只观察1天，不将异常当作下周趋势。',
    edits=[('lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)', 'lb = np.repeat(0.50 * lr.reshape(len(hf), 4, 6).mean(axis=2) + 0.50 * np.median(lr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)')])

record(BRANCH, WEEK, 19,
    '减少方向证据较弱的日前价校准；日前价日均实际减预测3.17元/MWh但MAE26.37、标准差35.98，只有11小时为正且第一块与其余相反；将日前块系数0.15降为0.08，保留已有负荷和长期价处理。长期价23小时为正、日均2.50元/MWh；各项均仅1天证据。',
    edits=[('x[:, :, 2] += 0.15 * db', 'x[:, :, 2] += 0.08 * db')])

record(BRANCH, WEEK, 20,
    '去除负荷逐小时残差复制；负荷正负各12小时，日均差0.78MW但MAE22.63MW，并出现-73.04MW单小时残差；将0.35块均加0.03小时偏差改为仅0.35块均，保留40MW限幅、原价格项和75%原始情景。1天不足以确认这些小时扰动会重现。',
    edits=[('0.35 * lb + 0.03 * (lr - lb)', '0.35 * lb')])

record(BRANCH, WEEK, 21,
    '缩窄近准确负荷的对称扰动；负荷日均差0.18MW、MAE1.76MW、标准差2.34，四块均值均在-1.50至1.42MW内；把两个对称情景的小时偏差系数由正负0.20改为正负0.08，保留块均、日前价校准及原70%权重。日前价23小时高估的证据不用于放大负荷不确定性；仅1天。',
    edits=[('0.30 * lb + 0.20 * (lr - lb)', '0.30 * lb + 0.08 * (lr - lb)'),
           ('0.30 * lb - 0.20 * (lr - lb)', '0.30 * lb - 0.08 * (lr - lb)')])

record(BRANCH, WEEK, 22,
    '从固定策略加入低权重负荷和长期价日均情景；负荷实际减预测四块均为负、日均-4.16MW，长期价24小时均为正、日均2.84元/MWh且标准差0.69；日前价MAE102.72、分块方向不一，保持原值。新增限幅12MW负荷日均0.40和限幅6元长期价日均0.40，原始情景75%。只观察1天，不外推持续性。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -12.0, 12.0)
tr = np.clip(r[:, :, 1], -6.0, 6.0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.40 * lr.mean(axis=1, keepdims=True)
x[:, :, 1] += 0.40 * tr.mean(axis=1, keepdims=True)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 23,
    '收缩日前价的块形状及小时细项；负荷和长期价实际减预测日均分别-3.49MW、-2.69元/MWh且大多数小时同向，保留其原处理；日前价MAE33.23、块均16.05、22.34、-8.49、29.38元/MWh。把0.15日均加0.60块均加0.02小时偏差改为0.15日均加0.35块均，保留两段报价和65%原始情景。1天不足以验证块方向可重复。',
    edits=[('0.15 * r[:, :, 2].mean(axis=1, keepdims=True) + 0.60 * db + 0.02 * (r[:, :, 2] - db)', '0.15 * r[:, :, 2].mean(axis=1, keepdims=True) + 0.35 * db')])

record(BRANCH, WEEK, 24,
    '由固定部署策略增加有限联合校准；负荷24小时实际高于预测、均差3.67MW，长期价均差1.74元/MWh，日前价四块均为负、日均-42.21元/MWh。新增负荷限幅10MW日均0.50、长期价限幅6元日均0.30，日前价限幅120元日均0.30加块均0.10；原始情景75%。仅1天同向证据，不把同期成本解释为可达收益。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -10.0, 10.0)
tr = np.clip(r[:, :, 1], -6.0, 6.0)
dr = np.clip(r[:, :, 2], -120.0, 120.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.50 * lr.mean(axis=1, keepdims=True)
x[:, :, 1] += 0.30 * tr.mean(axis=1, keepdims=True)
x[:, :, 2] += 0.30 * dr.mean(axis=1, keepdims=True) + 0.10 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 25,
    '从固定策略加入小幅同向联合情景；负荷比1.0172、标准差0.0072且24小时实际均高于预测，长期价日均差1.86元/MWh，日前价四块9.68至25.24均为正。新增限幅0.94至1.06的负荷日中位比0.60校准、限幅6元长期价日均0.35、限幅70元日前块均0.25，原始情景75%。1天不足以支持全额偏差复制。',
    body='''r = ha - hf
ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.94, 1.06)
tr = np.clip(r[:, :, 1], -6.0, 6.0)
dr = np.clip(r[:, :, 2], -70.0, 70.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.60 * (np.median(ratio, axis=1, keepdims=True) - 1.0)
x[:, :, 1] += 0.35 * tr.mean(axis=1, keepdims=True)
x[:, :, 2] += 0.25 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 26,
    '缩减近准确日前预测的内部校准幅度；日前价MAE3.79元/MWh、日均差1.59、标准差4.40，末块均差-0.87与其余块相反；将regular日前位置系数0.75降为0.50、剩余波动系数0.15降为0.05，保留负荷、长期价、尾部权重和报价网格。只观察1天，不能确认这些微小方向在后续有效。',
    edits=[('0.75 * center[None, :, 2] + 0.15 * (regular[:, :, 2] - current[None, :, 2] - center[None, :, 2])', '0.50 * center[None, :, 2] + 0.05 * (regular[:, :, 2] - current[None, :, 2] - center[None, :, 2])')])

record(BRANCH, WEEK, 27,
    '有限加强负荷比例位置校准；负荷实际减预测24小时均为负、日均-14.81MW，四块负荷比0.9302、0.9258、0.9273、0.9270，日内比值标准差0.0062；把历史情景和neutral情景的负荷中位比系数均从0.85升为0.90，保持20%原始情景、两段报价和价格处理。仅1天方向一致不代表长期稳定。',
    edits=[('0.85 * (load_day - 1.0)', '0.90 * (load_day - 1.0)'),
           ('0.85 * (np.median(load_ratio) - 1.0)', '0.90 * (np.median(load_ratio) - 1.0)')])

record(BRANCH, WEEK, 28,
    '由固定策略加入保守联合情景；负荷实际减预测四块4.77至8.67MW均为正，长期价24小时均为正、均差2.14且标准差0.49元/MWh，日前价四块均为负、日均-26.02。新增限幅20MW负荷块均0.30、限幅6元长期价日均0.50、限幅80元日前价日均0.35，原始情景75%。只据1天，采用日均平滑价格而不复制小时噪声。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -20.0, 20.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
tr = np.clip(r[:, :, 1], -6.0, 6.0)
dr = np.clip(r[:, :, 2], -80.0, 80.0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.30 * lb
x[:, :, 1] += 0.50 * tr.mean(axis=1, keepdims=True)
x[:, :, 2] += 0.35 * dr.mean(axis=1, keepdims=True)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 29,
    '把负荷加性块校准改为日中位比例校准；负荷实际减预测日均-12.04MW且24小时均为负，四块比值0.9437、0.9392、0.9390、0.9390，比例标准差0.0060；替换原0.40加性块位置与0.08小时残差为限幅0.85至1.15的日中位比0.50校准，保留原价格处理、两段报价及40%原始情景。仅1天支持有限比例平滑，不证明持续性。',
    edits=[('lr = np.clip(r[:, :, 0], -45.0, 45.0)\n    load_block = np.repeat(np.median(lr.reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    location = np.repeat(np.array([0.40, 0.40, 0.40, 0.40]), 6) * load_block\n    x[:, :, 0] = current[None, :, 0] + location[None] + 0.08 * (lr - np.median(lr, axis=0)[None])',
            'ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.85, 1.15)\n    load_day = np.median(ratio, axis=1, keepdims=True)\n    x[:, :, 0] = current[None, :, 0] * (1.0 + 0.50 * (load_day - 1.0))')])

record(BRANCH, WEEK, 30,
    '从固定策略仅引入低权重长期价日均校准；长期价22小时实际高于预测，四块均差0.88至1.06元/MWh，标准差0.74；负荷块有正有负且日前价MAE90.86、块方向反转，暂保留两者原预测。新增限幅4元长期价日均残差0.40、原始情景80%。1天不足以支持扩大价格或负荷形状调整。',
    body='''tr = np.clip((ha - hf)[:, :, 1], -4.0, 4.0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.40 * tr.mean(axis=1, keepdims=True)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 31,
    '温和加强长期价日均校准；长期价24小时实际低于预测、日均差-1.45元/MWh、标准差0.81，四块均为负；将限幅长期价日均系数0.35升至0.45。负荷MAE0.99MW且日前价MAE126.80、块方向混合，保留原处理和70%原始情景。只凭1天同向，不推断多日稳定。',
    edits=[('x[:, :, 1] += 0.35 * tr.mean(axis=1, keepdims=True)', 'x[:, :, 1] += 0.45 * tr.mean(axis=1, keepdims=True)')])

record(BRANCH, WEEK, 32,
    '收缩相对嘈杂的长期价项；日前价24小时实际低于预测、均差-9.14元/MWh且标准差3.28，保留原处理；长期价日均差-1.17、MAE2.15、标准差2.40，7小时为正且首块均差仅-0.06。把长期价0.65日中位数加0.20块均加0.02小时偏差改为0.40日中位数加0.10块均，保留负荷、报价与65%原始情景。1天不支持强复制长期价细项。',
    edits=[('0.65 * ltc + 0.20 * ltb + 0.02 * (r[:, :, 1] - ltb)', '0.40 * ltc + 0.10 * ltb')])

record(BRANCH, WEEK, 33,
    '减小近无偏长期价的校准；长期价实际减预测日均-0.006元/MWh、MAE0.516，四块正负交替且13小时为正；将长期价0.35块中位数加0.03小时偏差改为仅0.10块中位数。保留负荷、日前价、两段报价和权重；日前价四块均为正的证据不用于放大长期价调整，作者历史仅1天。',
    edits=[('0.35 * price_center[None, :, 0] + 0.03 * (r[:, :, 1] - np.median(r[:, :, 1], axis=0)[None])', '0.10 * price_center[None, :, 0]')])

record(BRANCH, WEEK, 34,
    '汇总当天近一致的日前价格残差；日前价24小时实际低于预测，四块均差-37.03、-38.26、-38.82、-36.00元/MWh，标准差4.88；用0.60整体中位残差替代0.45整体中位加0.15块中位加0.03小时偏差，保留原负荷、长期价与55%原始情景。只是1天日内平滑，不证明跨日固定偏差。',
    edits=[('0.45 * np.median(r[:, :, 2]) + 0.15 * da_block[None] + 0.03 * (r[:, :, 2] - da_hour[None])', '0.60 * np.median(r[:, :, 2])')])

record(BRANCH, WEEK, 35,
    '从固定部署策略新增有限负荷和长期价位置校准；负荷比1.0171、标准差0.0062且23小时实际高于预测；长期价日均差1.70元/MWh但块间有反转，日前价MAE125.29且前后半日方向相反。新增限幅0.95至1.05的负荷日中位比0.60、限幅6元长期价日中位残差0.25，原始情景80%，保留日前预测。只有1天，不将高成本当作强校准依据。',
    body='''r = ha - hf
ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.95, 1.05)
tr = np.clip(r[:, :, 1], -6.0, 6.0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.60 * (np.median(ratio, axis=1, keepdims=True) - 1.0)
x[:, :, 1] += 0.25 * np.median(tr, axis=1, keepdims=True)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 36,
    '从固定策略增加小幅长期价位置情景；负荷正负各12小时、均差0.06MW但MAE15.90，日前价MAE79.31且块均110.16至-68.22反转；长期价23小时实际低于预测，日均差-1.95元/MWh、标准差0.82，四块均负。新情景仅采用限幅6元长期价日中位数0.45，原始情景80%。1天证据不足以平移负荷或固定日前块方向。',
    body='''tr = np.clip((ha - hf)[:, :, 1], -6.0, 6.0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.45 * np.median(tr, axis=1, keepdims=True)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 37,
    '将日前价格校准更多汇总到日均；日前价24小时实际低于预测，四块均差-30.49、-28.42、-28.59、-23.30元/MWh，负荷则块方向不一；把日前0.25日均加0.30块均改为0.40日均加0.15块均，总校准幅度相同，保留负荷、长期价与70%原始情景。只有1天，减轻特定块位置依赖。',
    edits=[('0.25 * dr.mean(axis=1, keepdims=True) + 0.30 * db', '0.40 * dr.mean(axis=1, keepdims=True) + 0.15 * db')])

record(BRANCH, WEEK, 38,
    '降低近无偏负荷的块校准；负荷日均实际减预测-0.42MW而MAE3.21MW，四块-0.02、-1.44、1.18、-1.42MW且正负小时接近；把负荷块系数0.20降至0.10，保留长期价校准和80%原始情景。日前价MAE129.22的单日波动不用于改动负荷方向，只有1天可见。',
    edits=[('x[:, :, 0] += 0.20 * lb', 'x[:, :, 0] += 0.10 * lb')])

record(BRANCH, WEEK, 39,
    '平滑同日同向的日前价校准；日前价24小时实际低于预测，日均-10.26元/MWh，四块-10.88、-12.62、-6.87、-10.65；将0.45日均加0.20块均加0.01小时偏差改为0.55日均加0.10块均，保留负荷、长期价与75%原始情景。仅1天支持更多汇总，不说明跨日偏差固定。',
    edits=[('0.45 * dr.mean(axis=1, keepdims=True) + 0.20 * db + 0.01 * (dr - db)', '0.55 * dr.mean(axis=1, keepdims=True) + 0.10 * db')])

record(BRANCH, WEEK, 40,
    '收缩方向相互抵消的日前块校准；日前价日均实际减预测-0.24元/MWh而MAE22.25，四块9.26、-9.92、9.96、-10.25交替；把日前块系数0.20降至0.08。负荷四块均非负、日均4.48MW，保留现有负荷校准和70%原始情景。只观察1天，不把对称块波动假定为可重复规律。',
    edits=[('x[:, :, 2] += 0.20 * db', 'x[:, :, 2] += 0.08 * db')])

record(BRANCH, WEEK, 41,
    '从固定策略加入低权重价格情景；长期价22小时实际高于预测、四块均为正、日均1.25元/MWh；日前价四块均差为负但MAE74.74、标准差92.43，负荷末块与前三块反向。新情景使用限幅6元长期价日均0.35和限幅160元日前价块中位数0.15加日均0.05，原始情景80%，保留负荷预测。仅1天，采用截尾和收缩而不全额复制方向。',
    body='''r = ha - hf
tr = np.clip(r[:, :, 1], -6.0, 6.0)
dr = np.clip(r[:, :, 2], -160.0, 160.0)
db = np.repeat(np.median(dr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.35 * tr.mean(axis=1, keepdims=True)
x[:, :, 2] += 0.15 * db + 0.05 * dr.mean(axis=1, keepdims=True)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 42,
    '温和加强一致的日前价日均修正；日前价24小时实际低于预测，日均-27.62元/MWh、标准差4.99，四块-27.32、-29.40、-25.32、-28.43接近；把0.50日均系数升至0.60，保留70%原始情景和已有负荷、长期价处理。负荷块方向混合，价格的一日同向证据不外推至负荷或长期持续性。',
    edits=[('x[:, :, 2] += 0.50 * dd', 'x[:, :, 2] += 0.60 * dd')])

record(BRANCH, WEEK, 43,
    '从固定策略加入低权重双侧日前价不确定性；负荷MAE1.04MW、长期价日均差0.44元/MWh，日前价MAE125.21且四块70.24、-60.46、-74.60、151.62方向剧烈反转。将限幅200元的历史日前残差去除各日均值，再构造正负0.15扰动各占10%、原始情景80%，负荷与长期价不变，最后执行非负截断。仅1天不足以识别方向，双侧情景用于有限刻画不确定性。',
    body='''dr = np.clip((ha - hf)[:, :, 2], -200.0, 200.0)
deviation = dr - dr.mean(axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
y = x.copy()
x[:, :, 2] += 0.15 * deviation
y[:, :, 2] -= 0.15 * deviation
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x, y)), 0.0), np.r_[0.80, np.full(len(hf), 0.10 / len(hf)), np.full(len(hf), 0.10 / len(hf))])''')

record(BRANCH, WEEK, 44,
    '收缩近无偏负荷的块校准；负荷日均实际减预测-0.13MW，四块0.21、-0.97、-0.16、0.41MW，MAE1.75MW；将四块负荷系数0.25统一降至0.10，保留原小幅小时项、长期价及日前价处理。长期价23小时为正、日前价24小时为正的同日证据不构成负荷强校准依据；仅1天。',
    edits=[('np.array([0.25, 0.25, 0.25, 0.25])', 'np.array([0.10, 0.10, 0.10, 0.10])')])

record(BRANCH, WEEK, 45,
    '从固定部署策略加入负荷比例位置校准；负荷24小时实际低于预测，日均差-11.47MW，四块比值0.9488、0.9410、0.9401、0.9438；长期价均差仅-0.08元/MWh，日前价正负各12小时且MAE128.14。新增限幅0.85至1.15的负荷日中位比0.55校准，原始情景70%，保留两类价格预测。仅1天，不能将价格大幅波动解释为可靠偏差。',
    body='''ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.85, 1.15)
load_day = np.median(ratio, axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.55 * (load_day - 1.0)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.70, np.full(len(hf), 0.30 / len(hf))])''')

record(BRANCH, WEEK, 46,
    '从固定策略增加有限双价格日均情景；长期价24小时实际高于预测，均差1.40元/MWh、标准差0.43；日前价22小时实际较低，四块-37.70、-36.23、-36.98、-32.29元/MWh。新情景采用限幅5元长期价日均0.45和限幅120元日前价日均0.30，原始情景75%；负荷正负各12小时且MAE18.10MW，暂保留其预测。只有1天，不声称跨日规律。',
    body='''r = ha - hf
tr = np.clip(r[:, :, 1], -5.0, 5.0)
dr = np.clip(r[:, :, 2], -120.0, 120.0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.45 * tr.mean(axis=1, keepdims=True)
x[:, :, 2] += 0.30 * dr.mean(axis=1, keepdims=True)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 47,
    '降低负荷末块的校准幅度；负荷MAE14.96MW，四块实际减预测0.34、5.84、9.91、-1.91MW，末块方向与主要正偏差相反且均值较小；只把末块负荷系数0.40降至0.15，前三块0.15、0.25、0.25及所有价格处理、75%原始情景保留。仅1天不足以支持较强的末块负荷调整。',
    edits=[('np.array([0.15, 0.25, 0.25, 0.40])', 'np.array([0.15, 0.25, 0.25, 0.15])')])

record(BRANCH, WEEK, 48,
    '收缩高噪声日前价的时段幅度；日前价MAE111.17元/MWh、标准差145.45，四块实际减预测-80.76、6.87、-0.27、-1.53，后三块均差接近零；将既有稳健块统计系数0.30、0.30、0.20、0.10改为0.20、0.10、0.05、0.05，保留长期价和70%原始情景。只观察1天，首块较大偏差也不视为稳定规律。',
    edits=[('np.array([0.30, 0.30, 0.20, 0.10])', 'np.array([0.20, 0.10, 0.05, 0.05])')])

record(BRANCH, WEEK, 49,
    '减轻混合方向日前价块调整；负荷比0.9345、标准差0.0068且长期价24小时实际均低于预测，保留现有负荷及长期价位置；日前价MAE106.88元/MWh，四块2.35、39.98、-126.48、8.24，日均负差主要来自第三块。将日前稳健块系数0.20降至0.10，保留原情景权重与两段报价。仅1天不支持固定该块方向。',
    edits=[('x[:, :, 2] = current[None, :, 2] + 0.20 * da_block', 'x[:, :, 2] = current[None, :, 2] + 0.10 * da_block')])

record(BRANCH, WEEK, 50,
    '从固定部署策略加入有限长期价位置校准；负荷MAE0.86MW，日前价日均差0.79元/MWh、四块方向混合；长期价24小时实际高于预测，日均2.18元/MWh、标准差0.44，四块1.97至2.32接近。新情景采用限幅5元长期价日中位残差0.55，原始情景80%，保留负荷及日前预测。仅1天日内一致，不声称跨日持续。',
    body='''tr = np.clip((ha - hf)[:, :, 1], -5.0, 5.0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.55 * np.median(tr, axis=1, keepdims=True)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')
