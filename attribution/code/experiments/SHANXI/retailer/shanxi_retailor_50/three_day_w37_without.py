"""Kov: week 37, fifty explicit one-day-evidence proposals; no local solves."""
from record_three_day_proposals import record

BRANCH = 'without_attribution'
WEEK = 37

record(BRANCH, WEEK, 1,
    '001：当日负荷预测高估11.15MW，四块实际减预测均为负（-10.58、-9.54、-10.84、-13.63MW），比值标准差0.0056；仅一天不足以推断跨日持续；在已部署策略中把负荷块校准系数0.80改为0.90，保留价格及情景权重。',
    edits=[('np.array([0.80, 0.80, 0.80, 0.80])', 'np.array([0.90, 0.90, 0.90, 0.90])')])

record(BRANCH, WEEK, 2,
    '002：当日负荷低估16.74MW、实际/预测均值1.0981，四块负荷残差均正，缺额成本23090.91元；日前价格低估27.38元/MWh；仅一天不能证明偏差持续；从固定策略增加温和的日均及六小时负荷比值校准、较弱日前块残差，原预测保留0.65权重。',
    body='''ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.80, 1.22)
lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip((ha - hf)[:, :, 2], -90.0, 90.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.40 * (ratio.mean(axis=1, keepdims=True) - 1.0) + 0.25 * (lb - 1.0)
x[:, :, 2] += 0.20 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.65, np.full(len(hf), 0.35 / len(hf))])''')

record(BRANCH, WEEK, 3,
    '003：当日日前误差MAE97.83元/MWh，实际减预测四块为21.01、-65.32、-63.44、-49.90，日均无法代表首块；负荷误差也有正负，不能从一天推断持续；保留前版负荷及低权重情景，仅把日前块缩放改为0.10、0.30、0.25、0.20，以更弱首块和温和后三块表达已见的块差异。',
    edits=[('np.array([0.20, 0.25, 0.15, 0.10])', 'np.array([0.10, 0.30, 0.25, 0.20])')])

record(BRANCH, WEEK, 4,
    '004：当日负荷MAE4.39MW、均残差1.21MW，日前四块残差符号混合；中长期实际价格四块均高于预测0.65至2.14元/MWh；只有一天；从固定策略加入小幅负荷块残差和中长期日均/块残差，原预测权重0.80，暂不以混合的日前误差作方向校准。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -12.0, 12.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
tr = np.clip(r[:, :, 1], -6.0, 6.0)
tb = np.repeat(tr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.20 * lb + 0.03 * (lr - lb)
x[:, :, 1] += 0.40 * tr.mean(axis=1, keepdims=True) + 0.10 * tb
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 5,
    '005：当日负荷MAE32.77MW但均残差-6.22MW，日前MAE105.62、标准差203.71元/MWh，末块均残差-128.04；极端小时可能影响均值且只有一天；从固定策略加入限幅后的负荷块中位数及日前块中位数校准，末块较强但整体历史权重仅0.20，避免直接照搬当日均值。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -40.0, 40.0)
lb = np.repeat(np.median(lr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -150.0, 150.0)
db = np.repeat(np.median(dr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.15 * lb + 0.05 * (lr - lb)
x[:, :, 2] += np.repeat(np.array([0.10, 0.10, 0.10, 0.25]), 6)[None, :] * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 6,
    '006：当日负荷MAE仅0.86MW，日前MAE106.67元/MWh且四块实际减预测12.05、-49.71、-16.20、-0.34；一天高噪声不足以支持完整校准；从固定策略仅增加限幅日前日均与分块缩放，第二块权重稍大，负荷不动，原预测情景权重0.80。',
    body='''dr = np.clip((ha - hf)[:, :, 2], -150.0, 150.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 2] += 0.10 * dr.mean(axis=1, keepdims=True) + np.repeat(np.array([0.05, 0.20, 0.10, 0.05]), 6)[None, :] * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 7,
    '007：当日负荷四块实际减预测22.89、17.15、4.73、15.20MW，缺额成本21109.08元；日前低估13.50、中长期高估3.13元/MWh；仅一天不判断持续；从固定策略增加限幅负荷日均和差异化块校准、温和价格校准，第三块负荷收缩更强，原预测权重0.65。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -50.0, 50.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -70.0, 70.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.35 * lr.mean(axis=1, keepdims=True) + np.repeat(np.array([0.35, 0.30, 0.15, 0.30]), 6)[None, :] * lb
x[:, :, 1] += 0.25 * np.clip(r[:, :, 1], -8.0, 8.0).mean(axis=1, keepdims=True)
x[:, :, 2] += 0.20 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.65, np.full(len(hf), 0.35 / len(hf))])''')

record(BRANCH, WEEK, 8,
    '008：当日负荷四块均高估，日前实际减预测四块48.81、31.13、-6.75、36.08元/MWh，第三块与日均方向相反；仅一天；保留负荷和情景权重，移除前版日前0.30日均项，改用0.55、0.45、0.10、0.50的纯块缩放，减少其他时段对第三块的方向污染。',
    edits=[('x[:, :, 2] += 0.30 * dd + np.repeat(np.array([0.35, 0.35, 0.15, 0.40]), 6)[None, :] * db', 'x[:, :, 2] += np.repeat(np.array([0.55, 0.45, 0.10, 0.50]), 6)[None, :] * db')])

record(BRANCH, WEEK, 9,
    '009：当日负荷MAE0.96MW，日前MAE80.14元/MWh；日前四块实际减预测-55.75、5.47、-38.34、-21.85，第二块近零且反向；一天不能证实持续；保留已有中位数、限幅及0.80原预测权重，把日前首两块缩放由0.20、0.10改为0.25、0.05，后三块不变。',
    edits=[('np.array([0.20, 0.10, 0.20, 0.15])', 'np.array([0.25, 0.05, 0.20, 0.15])')])

record(BRANCH, WEEK, 10,
    '010：当日日前高估33.64元/MWh且标准差5.03，前版已有0.95日均修正；中长期实际减预测首块4.50、其他块约1.12至1.45元/MWh；只见一天；保留日前及负荷校准，增加限幅中长期残差0.30日均加0.15块均值，温和表达时段差异。',
    edits=[('    dr = np.clip((ha - hf)[:, :, 2], -180.0, 180.0)', '    tr = np.clip((ha - hf)[:, :, 1], -8.0, 8.0)\n    tb = np.repeat(tr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    x[:, :, 1] += 0.30 * tr.mean(axis=1, keepdims=True) + 0.15 * tb\n    dr = np.clip((ha - hf)[:, :, 2], -180.0, 180.0)')])

record(BRANCH, WEEK, 11,
    '011：当日负荷实际减预测四块-15.95、-10.63、3.10、-42.33MW，日前四块均低估20.02至48.41元/MWh；负荷日均会掩盖第三块反向，只有一天；从固定策略加入限幅负荷块校准和少量小时残差，以及日前日均/块均校准，原预测权重0.70。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -60.0, 60.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -90.0, 90.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.45 * lb + 0.10 * (lr - lb)
x[:, :, 1] += 0.35 * np.clip(r[:, :, 1], -5.0, 5.0).mean(axis=1, keepdims=True)
x[:, :, 2] += 0.40 * dr.mean(axis=1, keepdims=True) + 0.20 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.70, np.full(len(hf), 0.30 / len(hf))])''')

record(BRANCH, WEEK, 12,
    '012：当日日前MAE111.09元/MWh，四块实际减预测3.00、72.19、-71.02、41.78，日均11.49掩盖第二和第三块相反方向；仅一天且小时误差很大；保留前版负荷、限幅和0.80原预测权重，将日前块缩放改为0.05、0.25、0.25、0.15，保持低幅度分时校准。',
    edits=[('np.array([0.10, 0.20, 0.15, 0.10])', 'np.array([0.05, 0.25, 0.25, 0.15])')])

record(BRANCH, WEEK, 13,
    '013：当日负荷四块实际减预测约-1.04至-1.24MW，负荷比值标准差0.0046；日前MAE157.56、标准差218.29元/MWh，块方向反复；只见一天；保留前版对称价格扰动及0.85原预测权重，在两侧历史情景中共同加入0.50倍限幅负荷日均残差，避免给高噪声价格强加单向均值。',
    edits=[('    xp[:, :, 2] += 0.20 * dc', '    ld = np.clip((ha - hf)[:, :, 0], -6.0, 6.0).mean(axis=1, keepdims=True)\n    xp[:, :, 0] += 0.50 * ld\n    xm[:, :, 0] += 0.50 * ld\n    xp[:, :, 2] += 0.20 * dc')])

record(BRANCH, WEEK, 14,
    '014：当日负荷四块低估3.17至8.62MW，日前低估28.23元/MWh且标准差5.92，中长期低估2.03；三个变量均有当日方向证据但不能推断多日；从固定策略加入负荷日均/块校准、以日均为主的日前校准和小幅中长期校准，原预测保留0.65权重。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -18.0, 18.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -70.0, 70.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.35 * lr.mean(axis=1, keepdims=True) + 0.25 * lb
x[:, :, 1] += 0.45 * np.clip(r[:, :, 1], -6.0, 6.0).mean(axis=1, keepdims=True)
x[:, :, 2] += 0.60 * dr.mean(axis=1, keepdims=True) + 0.15 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.65, np.full(len(hf), 0.35 / len(hf))])''')

record(BRANCH, WEEK, 15,
    '015：当日负荷MAE23.32MW，四块实际减预测4.12、-9.07、24.54、-0.38，缺额18156.88元与过量3770.08元并存；日前四块均高估8.98至23.90元/MWh；仅一天；从固定策略用负荷块均值加少量小时残差保留分时差别，日前以收缩日均加块均值修正，历史情景只占0.25。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -50.0, 50.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -80.0, 80.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.30 * lb + 0.10 * (lr - lb)
x[:, :, 2] += 0.45 * dr.mean(axis=1, keepdims=True) + 0.20 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 16,
    '016：当日负荷四块低估1.38至3.48MW，中长期低估1.39元/MWh且标准差0.49；日前低估21.47，第二块残差42.62明显较大但小时正负混合；只有一天；从固定策略加入温和负荷校准、中长期日均校准及第二块较强的日前块校准，原预测权重0.70。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -12.0, 12.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -90.0, 90.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.35 * lr.mean(axis=1, keepdims=True) + 0.20 * lb
x[:, :, 1] += 0.60 * np.clip(r[:, :, 1], -5.0, 5.0).mean(axis=1, keepdims=True)
x[:, :, 2] += np.repeat(np.array([0.15, 0.40, 0.25, 0.20]), 6)[None, :] * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.70, np.full(len(hf), 0.30 / len(hf))])''')

record(BRANCH, WEEK, 17,
    '017：当日负荷均残差0.08MW、MAE1.07；日前四块实际减预测1.69、-36.43、-22.01、-21.33元/MWh，中长期四块均低估2.36至3.47；只有一天；从固定策略仅校准价格，日前首块更强收缩、后三块部分修正，中长期用半幅日均，原预测权重0.75。',
    body='''r = ha - hf
dr = np.clip(r[:, :, 2], -80.0, 80.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.50 * np.clip(r[:, :, 1], -8.0, 8.0).mean(axis=1, keepdims=True)
x[:, :, 2] += np.repeat(np.array([0.05, 0.40, 0.30, 0.30]), 6)[None, :] * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 18,
    '018：当日负荷高估24.05MW，四块实际减预测-17.39、-37.04、-7.85、-33.90，过量成本7891.42元且正偏差成本16087.37元；日前均残差仅3.30、MAE15.73元/MWh；仅一天，成本不单独证明原因；从固定策略增加有限负荷比值校准，第二和第四块稍强，小幅校准中长期，原预测权重0.65。',
    body='''ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.75, 1.25)
lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.25 * (ratio.mean(axis=1, keepdims=True) - 1.0) + np.repeat(np.array([0.30, 0.45, 0.15, 0.45]), 6)[None, :] * (lb - 1.0)
x[:, :, 1] += 0.35 * np.clip((ha - hf)[:, :, 1], -8.0, 8.0).mean(axis=1, keepdims=True)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.65, np.full(len(hf), 0.35 / len(hf))])''')

record(BRANCH, WEEK, 19,
    '019：当日日前实际减预测四块-7.60、-15.87、1.36、-2.94元/MWh，前版第二块系数仅0.05；负荷低估2.33MW，中长期低估2.72且前版已有校准；仅一天；保留负荷、中长期与情景权重，只把日前块系数改为0.15、0.25、0.05、0.05，集中有限校准于第二块。',
    edits=[('np.array([0.20, 0.05, 0.10, 0.08])', 'np.array([0.15, 0.25, 0.05, 0.05])')])

record(BRANCH, WEEK, 20,
    '020：当日负荷均残差-0.26MW但四块-4.84、13.75、-10.25、0.29，缺额成本11604.98元；日前四块实际减预测-10.19、-3.25、-23.76、1.43；只有一天；从固定策略引入分块负荷校准和少量小时残差、第三块较强的日前校准及中长期日均校准，历史权重0.25。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -40.0, 40.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -80.0, 80.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += np.repeat(np.array([0.20, 0.35, 0.30, 0.05]), 6)[None, :] * lb + 0.05 * (lr - lb)
x[:, :, 1] += 0.45 * np.clip(r[:, :, 1], -6.0, 6.0).mean(axis=1, keepdims=True)
x[:, :, 2] += np.repeat(np.array([0.20, 0.10, 0.35, 0.05]), 6)[None, :] * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 21,
    '021：当日日前高估28.91元/MWh且四块同向，前版已有日均校准；中长期实际减预测四块2.23、2.45、1.76、0.61，负荷误差较小；只有一天；保留已有对称负荷与日前校准，在两组历史情景共同加入中长期0.40日均加0.20块均校准。',
    edits=[('    x[:, :, 2] += 0.75 * dr.mean(axis=1, keepdims=True) + 0.05 * db', '    tr = np.clip(r[:, :, 1], -6.0, 6.0)\n    tb = np.repeat(tr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    x[:, :, 1] += 0.40 * tr.mean(axis=1, keepdims=True) + 0.20 * tb\n    y[:, :, 1] += 0.40 * tr.mean(axis=1, keepdims=True) + 0.20 * tb\n    x[:, :, 2] += 0.75 * dr.mean(axis=1, keepdims=True) + 0.05 * db')])

record(BRANCH, WEEK, 22,
    '022：当日负荷MAE24.66MW，四块实际减预测14.62、-4.83、17.56、0.67，误差5%和95%分位约-43.82、43.28MW；前版负荷限幅12MW且第三块系数0.10；仅一天、日前MAE115.21也不支持强方向外推；负荷限幅放宽至35MW并把块系数改为0.35、0.20、0.35、0.10，保留0.75原预测权重及价格处理。',
    edits=[('lr = np.clip(r[:, :, 0], -12.0, 12.0)', 'lr = np.clip(r[:, :, 0], -35.0, 35.0)'),
           ('np.array([0.40, 0.30, 0.10, 0.35])', 'np.array([0.35, 0.20, 0.35, 0.10])')])

record(BRANCH, WEEK, 23,
    '023：当日负荷日均残差2.64MW但第二块23.998、第三块-15.45MW，负荷比值标准差0.3206；日前四块均高估且前版已有较强价格校准；一天不足以推断持续；保留两段价格与情景权重，将负荷以0.75日均为主的结构改为0.30日均加0.35块均及0.05块内残差，避免全日均值抹平负荷反向时段。',
    edits=[('x[:, :, 0] += 0.75 * ld + 0.10 * (lb - ld) + 0.02 * (lr - lb)', 'x[:, :, 0] += 0.30 * ld + 0.35 * lb + 0.05 * (lr - lb)')])

record(BRANCH, WEEK, 24,
    '024：当日负荷所有小时低估，均值3.20MW、比值标准差0.0079；日前四块实际减预测-32.19、-25.56、-2.38、-55.25元/MWh，第三块接近零；只见一天；从固定策略加入收缩负荷比值校准和分块日前校准，第三块0.05、末块0.45，原预测权重0.70。',
    body='''ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.94, 1.06)
lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip((ha - hf)[:, :, 2], -100.0, 100.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.65 * (ratio.mean(axis=1, keepdims=True) - 1.0) + 0.10 * (lb - 1.0)
x[:, :, 2] += np.repeat(np.array([0.30, 0.25, 0.05, 0.45]), 6)[None, :] * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.70, np.full(len(hf), 0.30 / len(hf))])''')

record(BRANCH, WEEK, 25,
    '025：当日负荷四块低估2.04至4.73MW，日前实际减预测18.97、12.95、10.35、-11.76元/MWh，末块与日均反向；中长期第二块低估2.33较明显；只有一天；从固定策略增加日均与块均负荷校准，日前使用纯分块缩放、中长期小幅块校准，原预测权重0.70。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -10.0, 10.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
tr = np.clip(r[:, :, 1], -6.0, 6.0)
tb = np.repeat(tr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -70.0, 70.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.40 * lr.mean(axis=1, keepdims=True) + 0.25 * lb
x[:, :, 1] += 0.35 * tb
x[:, :, 2] += np.repeat(np.array([0.30, 0.25, 0.20, 0.20]), 6)[None, :] * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.70, np.full(len(hf), 0.30 / len(hf))])''')

record(BRANCH, WEEK, 26,
    '026：当日日前均残差-0.31元/MWh但首块19.88、第三块-22.15，标准差37.60；负荷MAE1.16MW，不能从一天判断跨日结构；保留前版两段报价、权重和尾部情景，将常规日前中心系数0.20改为0.25、中心外残差系数0.05改为0.025，使有限价格校准更偏重块中心而收缩小时噪声。',
    edits=[('regular[:, :, 2] = current[None, :, 2] + 0.20 * center[None, :, 2] + 0.05 * (regular[:, :, 2] - current[None, :, 2] - center[None, :, 2])', 'regular[:, :, 2] = current[None, :, 2] + 0.25 * center[None, :, 2] + 0.025 * (regular[:, :, 2] - current[None, :, 2] - center[None, :, 2])')])

record(BRANCH, WEEK, 27,
    '027：当日负荷均残差0.40MW、MAE3.83MW，四块正负交替且幅度不大；前版对历史日负荷中位比值作全幅校准，日前误差MAE119.14且块方向相反；仅一天不足以认定负荷均值持续；把逐日及汇总负荷中位比值系数1.00均降为0.50，保留价格情景、两段报价与权重。',
    edits=[('1.0 + 1.00 * (load_day - 1.0)', '1.0 + 0.50 * (load_day - 1.0)'),
           ('1.0 + 1.00 * (np.median(load_ratio) - 1.0)', '1.0 + 0.50 * (np.median(load_ratio) - 1.0)')])

record(BRANCH, WEEK, 28,
    '028：当日负荷四块实际减预测8.28、1.71、5.92、5.31MW，缺额成本8805.92元；前版末块负荷系数仅0.10；日前四块同向高估且已有均值校准；仅一天不能推断持续；保留价格与0.75原预测权重，把负荷块系数改为0.45、0.15、0.35、0.30，增加首末块而减弱较小第二块。',
    edits=[('np.array([0.35, 0.30, 0.25, 0.10])', 'np.array([0.45, 0.15, 0.35, 0.30])')])

record(BRANCH, WEEK, 29,
    '029：当日负荷所有小时高估，均值11.17MW、比值均值0.9445及标准差0.0083；日前均残差0.53但MAE113.19元/MWh且块方向混合；只见一天；保留已有谨慎价格校准及两段报价，仅把日负荷中位比值系数0.80提高到0.90，仍不完整照搬历史比值。',
    edits=[('1.0 + 0.80 * (load_day - 1.0)', '1.0 + 0.90 * (load_day - 1.0)')])

record(BRANCH, WEEK, 30,
    '030：当日负荷低估3.75MW且前版已有比值校准；日前实际减预测四块20.95、98.00、-53.87、96.56元/MWh，MAE96.75，日均不能覆盖第三块反向；仅一天；保留负荷、中长期与0.80原预测权重，新增限幅日前块中位数校准，缩放0.15、0.25、0.15、0.25，避免追随极端小时。',
    edits=[('    return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])', '    dr = np.clip((ha - hf)[:, :, 2], -180.0, 180.0)\n    db = np.repeat(np.median(dr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)\n    x[:, :, 2] += np.repeat(np.array([0.15, 0.25, 0.15, 0.25]), 6)[None, :] * db\n    return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])')])

record(BRANCH, WEEK, 31,
    '031：当日负荷均残差3.23MW，四块5.38、-0.54、4.86、3.20；日前MAE103.79元/MWh且四块81.45、-120.05、-69.45、62.85，中长期各块均高估；只有一天；从固定策略加入小幅负荷块残差、中长期半幅日均和限幅日前分块校准，保持0.80原预测权重以收缩高噪声修正。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -18.0, 18.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -180.0, 180.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.30 * lb + 0.03 * (lr - lb)
x[:, :, 1] += 0.50 * np.clip(r[:, :, 1], -6.0, 6.0).mean(axis=1, keepdims=True)
x[:, :, 2] += np.repeat(np.array([0.20, 0.30, 0.25, 0.20]), 6)[None, :] * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 32,
    '032：当日负荷四块实际减预测8.21、7.02、3.77、1.77MW，前两块偏差较大；日前所有小时高估10.53元/MWh且前版已有主要日中心校准；只有一天；保留价格和两段报价，将负荷0.40日中位数加0.30块均值改为0.25日中位数加0.45块均值，维持总体收缩幅度并增加分时表达。',
    edits=[('x[:, :, 0] += 0.40 * lc + 0.30 * lb + 0.02 * (r[:, :, 0] - lc)', 'x[:, :, 0] += 0.25 * lc + 0.45 * lb + 0.02 * (r[:, :, 0] - lc)')])

record(BRANCH, WEEK, 33,
    '033：当日日前实际减预测四块36.09、23.52、2.99、21.67元/MWh，第三块偏差远小于全日21.07；负荷日均接近零且已有块校准；一天不能证明持续；保留稳健价格中心与两段报价，将日前全日中心权重0.20降至0.10、块中心0.50升至0.60，使日中心较少扩散到第三块。',
    edits=[('x[:, :, 2] += 0.20 * da_center + 0.50 * price_center[None, :, 1] + 0.01 * (r[:, :, 2] - np.median(r[:, :, 2], axis=0)[None])', 'x[:, :, 2] += 0.10 * da_center + 0.60 * price_center[None, :, 1] + 0.01 * (r[:, :, 2] - np.median(r[:, :, 2], axis=0)[None])')])

record(BRANCH, WEEK, 34,
    '034：当日日前所有小时高估，均值39.74元/MWh、标准差5.62，四块高估36.34、36.64、40.85、45.13；负荷误差重尾且前版使用中位数处理；只见一天；保留负荷及原有日前0.90全局中位数，额外加0.15倍日前块中位数与全局中位数的差，有限表达晚间偏差略大。',
    edits=[('x[:, :, 2] = current[None, :, 2] + 0.90 * np.median(r[:, :, 2])', 'x[:, :, 2] = current[None, :, 2] + 0.90 * np.median(r[:, :, 2]) + 0.15 * (da_block[None] - np.median(r[:, :, 2]))')])

record(BRANCH, WEEK, 35,
    '035：当日负荷所有小时低估3.35MW，标准差1.00；日前MAE123.93元/MWh，四块实际减预测-161.38、65.93、-29.96、-46.32；一天内价格方向混合，不能直接套用日均；从固定策略增加负荷日中位数校准、中长期小幅日均和收缩后的日前块中位数，原预测权重0.80。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -10.0, 10.0)
dr = np.clip(r[:, :, 2], -200.0, 200.0)
db = np.repeat(np.median(dr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.65 * np.median(lr, axis=1, keepdims=True)
x[:, :, 1] += 0.30 * np.clip(r[:, :, 1], -6.0, 6.0).mean(axis=1, keepdims=True)
x[:, :, 2] += np.repeat(np.array([0.25, 0.15, 0.10, 0.15]), 6)[None, :] * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 36,
    '036：当日负荷四块实际减预测-15.26、-1.65、7.00、5.23MW，缺额10514.92元与过量2170.11元并存；前版第二块负荷系数0.45，日前MAE93.56且符号混合；仅一天不判定持续；保留价格和0.75原预测权重，将负荷块系数改为0.35、0.10、0.30、0.25，减少近零第二块的校准并保留反向块差异。',
    edits=[('np.array([0.25, 0.45, 0.15, 0.25])', 'np.array([0.35, 0.10, 0.30, 0.25])')])

record(BRANCH, WEEK, 37,
    '037：当日负荷实际减预测四块-1.17、-13.51、2.61、-6.37MW；缺额7105.08元与过量6799.02元并存，不能仅由总成本推出单向负荷问题；日前四块均高估且前版已校准；只有一天；负荷块系数由0.35、0.15、0.25、0.25改为0.10、0.35、0.15、0.25，聚焦第二块，保留其余机制。',
    edits=[('np.array([0.35, 0.15, 0.25, 0.25])', 'np.array([0.10, 0.35, 0.15, 0.25])')])

record(BRANCH, WEEK, 38,
    '038：当日日前实际减预测四块122.09、140.93、-82.97、57.02元/MWh，MAE136.69且日均不能代表第三块；负荷MAE3.13MW；只有一天；保留原预测0.80权重与前版负荷、中长期处理，把日前统一0.10块缩放改为0.20、0.20、0.15、0.10，有限增大前三块校准且保持其方向独立。',
    edits=[('x[:, :, 2] += 0.10 * db', 'x[:, :, 2] += np.repeat(np.array([0.20, 0.20, 0.15, 0.10]), 6)[None, :] * db')])

record(BRANCH, WEEK, 39,
    '039：当日中长期所有小时低估，均值2.69元/MWh、四块2.36至3.03；日前所有小时高估10.90且前版已有0.75日均加0.05块校准；仅一天不能判断多日持续；保留负荷、日前和0.75原预测权重，把中长期日均系数0.35提高到0.50，块系数仍为0.20。',
    edits=[('x[:, :, 1] += 0.35 * tr.mean(axis=1, keepdims=True) + 0.20 * tb', 'x[:, :, 1] += 0.50 * tr.mean(axis=1, keepdims=True) + 0.20 * tb')])

record(BRANCH, WEEK, 40,
    '040：当日负荷四块低估3.16、2.25、7.04、1.24MW，缺额成本5868.01元；日前实际减预测12.84、28.50、-2.99、6.05元/MWh，中长期均残差仅0.11；只有一天；从固定策略增加日均及第三块较强的负荷校准、第二块较强的日前块校准，历史权重0.25。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -18.0, 18.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -90.0, 90.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.20 * lr.mean(axis=1, keepdims=True) + np.repeat(np.array([0.25, 0.20, 0.40, 0.10]), 6)[None, :] * lb
x[:, :, 2] += np.repeat(np.array([0.20, 0.30, 0.05, 0.10]), 6)[None, :] * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 41,
    '041：当日日前MAE129.04、标准差212.17元/MWh，四块实际减预测66.05、-42.13、-6.28、-236.53；负荷均残差0.51MW、中长期各块低估；仅一天且末块均值可能受大误差影响；从固定策略增加低幅负荷、中长期修正，日前使用180元/MWh限幅后的块中位数并收缩，原预测权重0.80。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -15.0, 15.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -180.0, 180.0)
db = np.repeat(np.median(dr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.15 * lb
x[:, :, 1] += 0.50 * np.clip(r[:, :, 1], -5.0, 5.0).mean(axis=1, keepdims=True)
x[:, :, 2] += np.repeat(np.array([0.20, 0.15, 0.05, 0.25]), 6)[None, :] * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 42,
    '042：当日日前实际减预测四块-170.08、7.77、-78.90、136.81元/MWh，日均-26.10但两块反向，MAE143.60；只有一天，不能可靠外推日均方向；保留负荷、限幅80元/MWh和0.70原预测权重，把日前0.35日均加0.15块均改为0.10日均加0.30块均，减少跨时段共享偏移。',
    edits=[('x[:, :, 2] += 0.35 * dd + 0.15 * db', 'x[:, :, 2] += 0.10 * dd + 0.30 * db')])

record(BRANCH, WEEK, 43,
    '043：当日负荷MAE1.39MW、均残差-0.72；日前MAE4.45元/MWh且四块实际减预测0.90至5.48，中长期日均接近零但有块差异；只见一天且整体误差小；从固定策略仅加入很小的负荷日均和日前日均/块修正，原预测权重0.85，避免对有限证据作大调整。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -6.0, 6.0)
dr = np.clip(r[:, :, 2], -15.0, 15.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.25 * lr.mean(axis=1, keepdims=True)
x[:, :, 2] += 0.30 * dr.mean(axis=1, keepdims=True) + 0.15 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.85, np.full(len(hf), 0.15 / len(hf))])''')

record(BRANCH, WEEK, 44,
    '044：当日负荷实际减预测四块-5.98、-5.05、-3.98、-6.89MW，日均-5.47，前版块负荷系数均为0.10；中长期及日前已有校准且日前噪声较大；仅一天不能确认持续；只将四块负荷系数均提高至0.30，保留小时残差、两段报价和情景权重。',
    edits=[('np.array([0.10, 0.10, 0.10, 0.10])', 'np.array([0.30, 0.30, 0.30, 0.30])')])

record(BRANCH, WEEK, 45,
    '045：当日负荷所有小时高估，四块实际减预测-20.58、-12.72、-11.54、-16.49MW，首末块幅度较大；日前MAE108.32但日均残差仅8.52元/MWh；只有一天；保留前版负荷日中位比值0.85及情景权重，将块相对日中位比值差的系数0.15改为0.30，以有限分时调整表达负荷形状。',
    edits=[('0.85 * (load_day - 1.0) + 0.15 * (load_block - load_day)', '0.85 * (load_day - 1.0) + 0.30 * (load_block - load_day)')])

record(BRANCH, WEEK, 46,
    '046：当日负荷四块实际减预测2.38、-1.40、-15.71、-7.87MW，缺额8326.43与过量5434.62元并存；日前四块高估22.89、28.10、31.87、4.79元/MWh，中长期低估1.38；只有一天；从固定策略加入负荷块均值和小幅小时残差、分块日前及中长期日均修正，原预测权重0.70。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -45.0, 45.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -80.0, 80.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.30 * lb + 0.05 * (lr - lb)
x[:, :, 1] += 0.50 * np.clip(r[:, :, 1], -5.0, 5.0).mean(axis=1, keepdims=True)
x[:, :, 2] += np.repeat(np.array([0.30, 0.35, 0.40, 0.10]), 6)[None, :] * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.70, np.full(len(hf), 0.30 / len(hf))])''')

record(BRANCH, WEEK, 47,
    '047：当日负荷四块实际减预测0.90、5.86、-4.08、16.06MW，缺额成本15330.24元；中长期四块低估1.80、2.66、3.66、5.01元/MWh，日前块方向混合；只见一天；从固定策略增加末块较强的负荷校准、中长期日均/块校准和温和日前分块修正，原预测权重0.70。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -40.0, 40.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
tr = np.clip(r[:, :, 1], -10.0, 10.0)
tb = np.repeat(tr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -70.0, 70.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += np.repeat(np.array([0.10, 0.25, 0.20, 0.40]), 6)[None, :] * lb + 0.05 * (lr - lb)
x[:, :, 1] += 0.35 * tr.mean(axis=1, keepdims=True) + 0.35 * tb
x[:, :, 2] += np.repeat(np.array([0.20, 0.20, 0.20, 0.05]), 6)[None, :] * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.70, np.full(len(hf), 0.30 / len(hf))])''')

record(BRANCH, WEEK, 48,
    '048：当日负荷前三块实际减预测约-1.29至-1.67MW、末块1.84；中长期各块高估1.05至1.55元/MWh，日前MAE仅3.57且块方向混合；只有一天；从固定策略加入小幅负荷块校准、中长期半幅日均和0.15倍日前块校准，原预测权重0.80，保留有限误差下的温和调整。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -8.0, 8.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -15.0, 15.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.20 * lb
x[:, :, 1] += 0.50 * np.clip(r[:, :, 1], -4.0, 4.0).mean(axis=1, keepdims=True)
x[:, :, 2] += 0.15 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 49,
    '049：当日负荷四块低估0.48至2.35MW，中长期四块高估1.86至2.28元/MWh；日前MAE131.74、标准差192.48，块实际减预测29.68、-40.50、-66.86、-193.81；只有一天且重尾价格不能完整外推；从固定策略增加温和负荷及中长期中心校准，日前采用限幅块中位数并差异化收缩，原预测权重0.80。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -8.0, 8.0)
tr = np.clip(r[:, :, 1], -6.0, 6.0)
dr = np.clip(r[:, :, 2], -200.0, 200.0)
db = np.repeat(np.median(dr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.40 * lr.mean(axis=1, keepdims=True)
x[:, :, 1] += 0.55 * np.median(tr, axis=1, keepdims=True)
x[:, :, 2] += np.repeat(np.array([0.10, 0.15, 0.20, 0.25]), 6)[None, :] * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 50,
    '050：当日负荷MAE20.65MW，四块实际减预测10.92、-18.20、18.57、-0.29，缺额14602.23元与过量1012.51元并存；日前四块低估5.22至18.45元/MWh，中长期日均接近零；只见一天；从固定策略加入分时负荷校准并收缩近零末块、日前日均加块均校准，原预测权重0.70。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -50.0, 50.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -90.0, 90.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += np.repeat(np.array([0.25, 0.35, 0.35, 0.05]), 6)[None, :] * lb + 0.05 * (lr - lb)
x[:, :, 2] += 0.25 * dr.mean(axis=1, keepdims=True) + 0.15 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.70, np.full(len(hf), 0.30 / len(hf))])''')
