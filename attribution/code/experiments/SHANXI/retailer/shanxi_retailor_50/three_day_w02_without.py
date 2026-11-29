"""Kov: fifty individually authored week-02 proposals, without attribution.

Only the current case's one-day packet and deployed source informed each entry.
The entries below are explicit author decisions, not a policy selector.
Running this file records source code; it does not solve or score any strategy.
"""

from record_three_day_proposals import record


BRANCH = 'without_attribution'
WEEK = 2


record(BRANCH, WEEK, 1,
    '001：以轻度分块DA校准替代单点固定预测；7月25日DA预测高估10.04元/MWh，四块实际减预测为-19.49、-0.77、-9.16、-10.75；负荷比0.9952且LT MAE仅0.96。由已部署固定策略增加60%联合残差情景和40%原预测锚点，DA取半强度六小时中位偏差及75%去小时均值残差，负荷比收缩至40%、LT残差25%。只有一天，不能认为负偏差会跨日延续；系数为保守设计，运行校准仍取此前七天。',
    body='''
r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
block = np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.4 * (ratio - 1.0)
x[:, :, 1] += 0.25 * r[:, :, 1]
x[:, :, 2] += 0.5 * block[None] + 0.75 * (r[:, :, 2] - r[:, :, 2].mean(axis=0)[None])
outcomes = np.maximum(np.concatenate((current[None], x)), 0.0)
return expected_cap(current, upper, outcomes, np.r_[0.4, np.full(len(hf), 0.6 / len(hf))])
''')

record(BRANCH, WEEK, 2,
    '002：降低近中性负荷和LT的残差强度；当日负荷比0.9993、负荷MAE4.01，LT MAE0.96；DA实际减预测均值+4.48，六小时块有正有负。继承当前分块DA策略，把已去全局均值的负荷残差系数1降至0.65、LT残差0.5降至0.3，保留DA校准及联合样本权重。一天不足以识别细粒度负荷校准，修改不声称能改善未来利润。',
    edits=[
        ('x[:, :, 0] += r[:, :, 0] - r[:, :, 0].mean()',
         'x[:, :, 0] += 0.65 * (r[:, :, 0] - r[:, :, 0].mean())'),
        ('x[:, :, 1] += 0.5 * r[:, :, 1]',
         'x[:, :, 1] += 0.3 * r[:, :, 1]'),
    ])

record(BRANCH, WEEK, 3,
    '003：保留DA时段差异并加入原预测锚点；当日DA MAE29.09而日均实际减预测仅+5.61，四块为-8.68、+4.36、+46.24、-19.47，不能用统一正平移描述。已部署为固定策略，改用35%原预测与65%联合情景；DA每日均值只保留25%、日内残差保留85%，负荷比半强度、LT残差30%。一天不足以确认午后异常可重复，故不把该天+46.24直接固化成未来常数。',
    body='''
r = ha - hf
day = r.mean(axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.5 * (safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0)
x[:, :, 1] += 0.3 * r[:, :, 1]
x[:, :, 2] += 0.25 * day[:, :, 2] + 0.85 * (r[:, :, 2] - day[:, :, 2])
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.35, np.full(len(hf), 0.65 / len(hf))])
''')

record(BRANCH, WEEK, 4,
    '004：负荷中心收缩并保留部分DA日均误差；当日负荷四块实际减预测-3.43、+5.42、-4.59、+6.28且负荷比1.0059，DA四块均为正、日均+14.56。继承部署策略，将负荷混合位置向1收缩一半；原价格残差全部去均值改为LT仍去均值、DA只去50%均值，让DA系统偏差有有限表达。只有一天，不足以确认各块符号或DA方向跨日持续。',
    edits=[
        ('location = 0.5 * ratio.mean() + 0.5 * np.repeat(blocks, 6)',
         'location = 1.0 + 0.5 * (0.5 * ratio.mean() + 0.5 * np.repeat(blocks, 6) - 1.0)'),
        ('x[:, :, 1:] += r[:, :, 1:] - r[:, :, 1:].mean(axis=(0, 1), keepdims=True)',
         'x[:, :, 1] += r[:, :, 1] - r[:, :, 1].mean()\n    x[:, :, 2] += r[:, :, 2] - 0.5 * r[:, :, 2].mean()'),
    ])

record(BRANCH, WEEK, 5,
    '005：收缩负荷中心和小幅LT扰动；当日负荷比0.9982，LT MAE1.05，DA MAE31.02且块均值+28.40、+19.56、-5.16、+25.24。继承平滑与原始联合情景，将负荷全局中位倍率向1收缩一半，两个情景组的LT都改为35%原始配对残差，保留DA平滑及未平滑形状。一天不足以证明DA方向长期存在，故不增加其中心校准强度。',
    edits=[
        ('base = np.median(ratio)', 'base = 1.0 + 0.5 * (np.median(ratio) - 1.0)'),
        ('y[:, :, 0] = load',
         'y[:, :, 0] = load\n    x[:, :, 1] = current[None, :, 1] + 0.35 * r[:, :, 1]\n    y[:, :, 1] = current[None, :, 1] + 0.35 * r[:, :, 1]'),
    ])

record(BRANCH, WEEK, 6,
    '006：降低DA确定性小时中心的权重；当日负荷四块均低于预测、负荷比0.9935，但DA块均值+27.16、-9.39、-14.93、+29.75而MAE30.69。继承现有联合样本，将中心情景DA换为半强度六小时中位残差，中心权重40%降至25%、原始联合样本升至75%；负荷中心保持原倍率定义。一天不能支持把逐小时DA中位值视为确定形状。',
    edits=[
        ('center[:, 0] = current[:, 0] * np.median(safe_ratio(ha[:, :, 0], hf[:, :, 0]), axis=0)',
         'center[:, 0] = current[:, 0] * np.median(safe_ratio(ha[:, :, 0], hf[:, :, 0]), axis=0)\n    center[:, 2] = current[:, 2] + 0.5 * np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)'),
        ('np.r_[0.4, np.full(len(hf), 0.6 / len(hf))]',
         'np.r_[0.25, np.full(len(hf), 0.75 / len(hf))]'),
    ])

record(BRANCH, WEEK, 7,
    '007：合并负荷位置估计并取消未经支持的递增日权重；当日负荷比0.9891，四块残差均为负(-2.27、-2.32、-3.77、-0.59)，DA日均+2.90但MAE19.21。继承三时段负荷结构，将每段位置与全局中位倍率各混合一半，历史情景由2至n+1递增权重改等权，保留各样本的配对残差。所见只有一天，不能据此判断逐日趋势或最近一天应有更大权重。',
    edits=[
        ('load_location[18:] = np.median(ratio[:, 18:])',
         'load_location[18:] = np.median(ratio[:, 18:])\n    load_location = 0.5 * load_location + 0.5 * np.median(ratio)'),
        ('w = np.arange(2, len(hf) + 2, dtype=float)', 'w = np.ones(len(hf), dtype=float)'),
    ])

record(BRANCH, WEEK, 8,
    '008：分别收缩负荷中心和负荷离散度；当日负荷比0.9935但比值标准差0.0473，六小时负荷残差-3.33、+1.12、-0.96、-3.20，均值无法代表全部小时。继承日内价格残差模型，将原0.65倍全部负荷比误差拆为0.35倍小时中位位置和0.50倍围绕该位置的配对残差，锚点及价格权重保留。一天不足以确认每小时偏差，中心比散布更强收缩。',
    edits=[
        ('x[:, :, 0] = current[None, :, 0] * (1.0 + 0.65 * (ratio - 1.0))',
         'load_hour = np.median(ratio, axis=0)\n    x[:, :, 0] = current[None, :, 0] * (1.0 + 0.35 * (load_hour[None] - 1.0) + 0.5 * (ratio - load_hour[None]))'),
    ])

record(BRANCH, WEEK, 9,
    '009：以收缩联合误差覆盖单点预测不确定性；当日DA实际减预测-7.06，四块为-9.42、+3.72、-17.07、-5.45，负荷比0.9952；超量成本4443元与不足成本635元仅提示应保留负荷误差范围，不是因果归因。由固定策略增加65%配对情景和35%原预测，负荷比收缩40%、LT30%、DA日均偏移50%与日内残差80%。仅一天，不能断言未来DA仍偏低。',
    body='''
r = ha - hf
daily_da = r[:, :, 2].mean(axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.4 * (safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0)
x[:, :, 1] += 0.3 * r[:, :, 1]
x[:, :, 2] += 0.5 * daily_da + 0.8 * (r[:, :, 2] - daily_da)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.35, np.full(len(hf), 0.65 / len(hf))])
''')

record(BRANCH, WEEK, 10,
    '010：对负荷位置做分块合并并保留更多原始尾部；当日负荷日均误差仅-0.37但MAE6.21、比值标准差0.0544，块残差从-4.29到+6.49；不足成本4002元、超量1994元不能单独归因于校准。继承稳健与原始情景，将小时负荷中位倍率和六小时中位倍率等权合并，原始情景权重20%升至30%。一天不足以确定尾部概率，故仅小幅增加原始配对信息，不统一抬高负荷。',
    edits=[
        ('ratio = np.median(safe_ratio(ha[:, :, 0], hf[:, :, 0]), axis=0)',
         'load_ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])\n    ratio = 0.5 * np.median(load_ratio, axis=0) + 0.5 * np.repeat(np.median(load_ratio.reshape(len(hf), 4, 6), axis=(0, 2)), 6)'),
        ('np.r_[np.full(len(hf), 0.8 / len(hf)), np.full(len(hf), 0.2 / len(hf))]',
         'np.r_[np.full(len(hf), 0.7 / len(hf)), np.full(len(hf), 0.3 / len(hf))]'),
    ])

record(BRANCH, WEEK, 11,
    '011：收缩谐波负荷中心并给原预测留权重；当日负荷比1.0007、偏差0.095，四块负荷残差有正有负；DA块残差-18.74、+31.93、-25.01、+17.13，日均仅+1.33。继承谐波与联合残差结构，把负荷曲线中心幅度减半，并配置20%原预测、80%原联合样本。一天不能支持确定的日内谐波或DA方向，保持残差形状但降低位置确信。',
    edits=[
        ('x[:, :, 0] = current[None, :, 0] + load_curve[None] + 0.65 * (r[:, :, 0] - center[None, :, 0])',
         'x[:, :, 0] = current[None, :, 0] + 0.5 * load_curve[None] + 0.65 * (r[:, :, 0] - center[None, :, 0])'),
        ('return expected_cap(current, upper, np.maximum(x, 0.0))',
         'return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.2, np.full(len(hf), 0.8 / len(hf))])'),
    ])

record(BRANCH, WEEK, 12,
    '012：让锚点包含有限的六小时负荷校准；当日负荷实际比预测高3.89，负荷比1.0254，首块残差+10.52而其余为-0.37、+4.19、+1.22，比值标准差0.0697。继承价差及75%负荷比情景，把原三分之一权重锚点的负荷改成50%六小时中位倍率校准，锚点价格不改。只有一天，不能把首块误差视为未来固定加量，使用运行七天分块估计并保留原情景散布。',
    edits=[
        ('return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[1.0 / 3.0, np.full(len(hf), 2.0 / (3.0 * len(hf)))])',
         'load_ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])\n    load_block = np.repeat(np.median(load_ratio.reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    anchor = current.copy()\n    anchor[:, 0] *= 1.0 + 0.5 * (load_block - 1.0)\n    return expected_cap(current, upper, np.maximum(np.concatenate((anchor[None], x)), 0.0), np.r_[1.0 / 3.0, np.full(len(hf), 2.0 / (3.0 * len(hf)))])'),
    ])

record(BRANCH, WEEK, 13,
    '013：以收缩小时中心和配对残差扩展固定策略；当日DA实际减预测+13.85，六小时块+26.56、-1.88、+15.59、+15.16，LT MAE0.65，负荷比1.0097。由固定策略配置30%原预测和70%联合样本，负荷比半强度、LT残差35%，DA位置60%和去位置残差75%。只有一天，正偏移不是跨日规律；保留未校准锚点，所有位置取求解日前七天而非把当日数值固化。',
    body='''
r = ha - hf
hour_da = np.median(r[:, :, 2], axis=0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.5 * (safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0)
x[:, :, 1] += 0.35 * r[:, :, 1]
x[:, :, 2] += 0.6 * hour_da[None] + 0.75 * (r[:, :, 2] - hour_da[None])
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.3, np.full(len(hf), 0.7 / len(hf))])
''')

record(BRANCH, WEEK, 14,
    '014：将分块价格位置向全局稳健位置合并；当日DA四块实际减预测+6.97、+8.10、+5.61、+8.62，负荷比0.9980且超量成本3488元。继承截尾价格情景，将截尾块位置与全局价格中位位置各半合并，并把负荷小时中位倍率向1收缩一半，残差散布及原价格系数保留。一天中近似同向不等于跨日稳定，合并位置是减少自由度而非认定成本由某输入导致。',
    edits=[
        ('location = np.repeat(ordered[:, trim:-trim].mean(axis=1), 6, axis=0)',
         'location = 0.5 * np.repeat(ordered[:, trim:-trim].mean(axis=1), 6, axis=0) + 0.5 * np.median(r[:, :, 1:], axis=(0, 1))[None]'),
        ('x[:, :, 0] *= median[None] + 0.5 * (ratio - median[None])',
         'x[:, :, 0] *= 1.0 + 0.5 * (median[None] - 1.0) + 0.5 * (ratio - median[None])'),
    ])

record(BRANCH, WEEK, 15,
    '015：负荷采用分块位置而DA保留有限小时校准；当日DA实际减预测+9.47且四块均正，负荷残差从首块-3.59变为末块+5.68，日均负荷比仅1.0042。由固定策略加入65%联合情景，负荷六小时倍率位置50%、中心化比值残差60%，DA小时位置50%、残差75%，LT残差25%，其余35%为原预测。一天不能证明这些分块方向可重复，避免全日统一抬升负荷。',
    body='''
r = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])
hour_load = np.median(ratio, axis=0)
load_block = np.repeat(np.median(ratio.reshape(len(hf), 4, 6), axis=(0, 2)), 6)
da_hour = np.median(r[:, :, 2], axis=0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.5 * (load_block[None] - 1.0) + 0.6 * (ratio - hour_load[None])
x[:, :, 1] += 0.25 * r[:, :, 1]
x[:, :, 2] += 0.5 * da_hour[None] + 0.75 * (r[:, :, 2] - da_hour[None])
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.35, np.full(len(hf), 0.65 / len(hf))])
''')

record(BRANCH, WEEK, 16,
    '016：允许稳健情景表达部分DA日均偏差；当日DA预测高估10.35，四块实际减预测-16.26、-3.52、-11.83、-9.80，LT MAE1.01；当前70%稳健样本把价格残差全局均值完全移除。仅将稳健DA改为去50%均值，LT仍完全去均值，负荷稳健化与30%原始尾部保留。所见只有一天，不能证明均值应全部恢复，故保留一半收缩。',
    edits=[
        ('regular[:, :, 1:] -= np.mean(r[:, :, 1:], axis=(0, 1), keepdims=True)',
         'regular[:, :, 1] -= r[:, :, 1].mean()\n    regular[:, :, 2] -= 0.5 * r[:, :, 2].mean()'),
    ])

record(BRANCH, WEEK, 17,
    '017：价差中心由全局主导改为收缩分块位置；当日DA日均实际减预测-1.62而MAE26.74，四块+8.28、-15.47、-8.17、+8.89，LT MAE0.92。继承价差联合模型，将原65%全局中位加35%小时中位位置改为20%全局中位加50%六小时中位，原70%价差残差和负荷样本保留。一天只支持日内差异存在，无法确定未来方向，位置总强度从100%降至70%。',
    edits=[
        ('shift = 0.65 * np.median(se) + 0.35 * hour',
         'spread_block = np.repeat(np.median(se.reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    shift = 0.2 * np.median(se) + 0.5 * spread_block'),
    ])

record(BRANCH, WEEK, 18,
    '018：收缩负荷的确定性混合中心；当日负荷比0.9989、MAE4.00，四块负荷残差+1.39、-1.79、-1.65、+0.77，不能用一个有把握的日偏移描述。继承40%每日及60%小时倍率的组合，把组合偏离1的幅度减半，并同步调整锚点；围绕小时倍率的40%残差、价格模型和情景权重保留。只有一天，中心收缩用于表达位置不确定性而非否定运行七天信息。',
    edits=[
        ('x[:, :, 0] *= 0.4 * day + 0.6 * hour[None] + 0.4 * (ratio - hour[None])',
         'x[:, :, 0] *= 1.0 + 0.5 * (0.4 * day + 0.6 * hour[None] - 1.0) + 0.4 * (ratio - hour[None])'),
        ('anchor[:, 0] *= 0.4 * np.median(day) + 0.6 * hour',
         'anchor[:, 0] *= 1.0 + 0.5 * (0.4 * np.median(day) + 0.6 * hour - 1.0)'),
    ])

record(BRANCH, WEEK, 19,
    '019：加入等权原预测与联合不确定性；当日负荷比0.9978、DA日均实际减预测-1.65而MAE18.88，DA块残差-8.52、+8.80、+5.82、-12.71；超量成本5261元仅提示单点负荷有误差风险。由固定策略改为50%原预测与50%配对情景，负荷比半强度、LT30%、DA每日位移25%和日内残差75%。一天无法支持全日价格方向，因而锚点占一半并保留分时正负。',
    body='''
r = ha - hf
day_da = r[:, :, 2].mean(axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.5 * (safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0)
x[:, :, 1] += 0.3 * r[:, :, 1]
x[:, :, 2] += 0.25 * day_da + 0.75 * (r[:, :, 2] - day_da)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.5, np.full(len(hf), 0.5 / len(hf))])
''')

record(BRANCH, WEEK, 20,
    '020：只收缩价格的共同日位置；当日DA实际减预测均值+2.31、MAE16.51，四块+5.01、-7.01、+4.87、+6.36，LT MAE0.99，负荷比0.9970。继承平滑负荷与价格日内分解，将所有样本共用的价格位置系数1降至0.5，保留每日偏离和日内残差。一天不能确认共同日偏移，局部修改不抹掉价格分时不确定性。',
    edits=[
        ('x[:, :, 1:] += price_location + 0.5 * (day_center - price_location) + (r[:, :, 1:] - day_center)',
         'x[:, :, 1:] += 0.5 * price_location + 0.5 * (day_center - price_location) + (r[:, :, 1:] - day_center)'),
    ])

record(BRANCH, WEEK, 21,
    '021：让两段报价的中心情景与分块证据相容；当日DA实际减预测+11.26，四块+15.75、+25.60、+9.80、-6.13，负荷比1.0072但第二块负荷残差-4.90。继承两价格联合样本，仅将中心情景负荷改为半强度小时中位倍率以匹配样本的乘法口径，中心DA改为半强度六小时中位残差；其25%权重及原始样本不变。一天不能证明小时偏移精确可重复，采用较粗的位置。',
    edits=[
        ('center = current + 0.5 * np.median(r, axis=0)',
         'center = current + 0.5 * np.median(r, axis=0)\n    center[:, 0] = current[:, 0] * (1.0 + 0.5 * (np.median(ratio, axis=0) - 1.0))\n    center[:, 2] = current[:, 2] + 0.5 * np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)'),
    ])

record(BRANCH, WEEK, 22,
    '022：对中心情景DA进行六小时合并和收缩；当日DA实际减预测块均值+6.39、+2.87、-15.71、-19.58，日均-6.51，负荷比1.0073。继承80%原始联合样本及20%中心的两价格策略，只将中心DA从全强度小时中位数改为60%六小时中位数，负荷和LT保持现有定义。只有一天，后半日负残差不应变成未来固定下调量，位置由每日可用七天重估。',
    edits=[
        ('center[:, 0] = current[:, 0] * np.median(ratio, axis=0)',
         'center[:, 0] = current[:, 0] * np.median(ratio, axis=0)\n    center[:, 2] = current[:, 2] + 0.6 * np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)'),
    ])

record(BRANCH, WEEK, 23,
    '023：保留更多DA日级位置但仍收缩；当日DA预测高估17.12，四块实际减预测-26.02、-14.40、-19.20、-8.86，负荷比0.9965、LT MAE0.93。继承端点两价格情景，把DA每日均值扣除比例50%降至25%，即保留75%日位移；LT仍扣一半，负荷及原配对样本不改。一天的同向误差不能证明跨日持续，所以不全量恢复日位移，也不固化负号。',
    edits=[
        ('x = current[None] + r - 0.5 * day',
         'x = current[None] + r - day * np.array([0.5, 0.5, 0.25])'),
    ])

record(BRANCH, WEEK, 24,
    '024：将中心负荷和DA的小时位置向六小时位置合并；当日DA实际减预测+26.00、四块+18.71至+30.72，负荷比0.9918且末块负荷残差-5.75，前三块接近零。继承35%中心和65%原始样本，将中心负荷的几何小时中位倍率与几何块中位倍率等权合并，中心DA也等权合并小时与块中位残差。只有一天，不能判定偏差持续，合并位置以减少对单小时估计的依赖，样本尾部保留。',
    edits=[
        ('center[:, 0] *= np.exp(np.median(np.log(np.maximum(ratio, 0.05)), axis=0))',
         'log_ratio = np.log(np.maximum(ratio, 0.05))\n    hour_ratio = np.exp(np.median(log_ratio, axis=0))\n    block_ratio = np.repeat(np.exp(np.median(log_ratio.reshape(len(hf), 4, 6), axis=(0, 2))), 6)\n    center[:, 0] *= 0.5 * hour_ratio + 0.5 * block_ratio'),
        ('center[:, 1:] += np.median(r[:, :, 1:], axis=0)',
         'center[:, 1:] += np.median(r[:, :, 1:], axis=0)\n    da_block = np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    center[:, 2] = current[:, 2] + 0.5 * np.median(r[:, :, 2], axis=0) + 0.5 * da_block'),
    ])

record(BRANCH, WEEK, 25,
    '025：允许价差位置表达非正弦的分块变化；当日DA块残差-4.10、-6.67、-8.14、+25.61，日均仅+1.68，负荷比1.0009。当前价差位置仅用单周期谐波；改为50%原谐波加50%六小时价差残差中位位置，保留80%价差散布、联合LT与负荷样本以及两价格自由度。一天不足以认定晚间变化会再现，但它说明不能只用一个光滑谐波描述所见日内差异。',
    edits=[
        ('loc = b @ np.linalg.lstsq(b, np.median(se, axis=0), rcond=None)[0]',
         'harmonic = b @ np.linalg.lstsq(b, np.median(se, axis=0), rcond=None)[0]\n    block_location = np.repeat(np.median(se.reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    loc = 0.5 * harmonic + 0.5 * block_location'),
    ])

record(BRANCH, WEEK, 26,
    '026：稳健价格残差围绕合并分块位置压缩；当日DA实际减预测四块-16.45、+6.48、+10.02、-36.44，日均-9.10，负荷比0.9981。继承三分之二稳健和三分之一原始情景，将原全日位置替换为50%原稳健全日位置与50%六小时中位位置，并围绕这个位置计算tanh离差；原始尾部、负荷倍率及端点报价不变。只有一天，不能证明晚间方向持续，但全日同一中心会掩盖可见块差异。',
    edits=[
        ('center = np.median(np.median(r, axis=1), axis=0)\n    deviation = r - center[None, None]',
         'pooled = np.median(np.median(r, axis=1), axis=0)\n    block_center = np.repeat(np.median(r.reshape(len(hf), 4, 6, 3), axis=(0, 2)), 6, axis=0)\n    center = 0.5 * pooled[None] + 0.5 * block_center\n    deviation = r - center[None]'),
        ('regular = current[None] + center[None, None] + 3.0 * scale * np.tanh(deviation / (3.0 * scale))',
         'regular = current[None] + center[None] + 3.0 * scale * np.tanh(deviation / (3.0 * scale))'),
    ])

record(BRANCH, WEEK, 27,
    '027：降低平滑价格结构的时间分辨率；当日DA六小时残差-11.11、-12.50、+22.62、-6.66而日均-1.91，负荷比0.9988。继承平滑与原始残差各半的两价格策略，将八个三小时平滑块改为四个六小时块，同步用于中性中心；50%原始残差、负荷0.4系数及20%中心权重保持。只有一天且摘要支持六小时尺度，减少块数量以避免对更细位置作过强判断。',
    edits=[
        ('block = r.reshape(len(hf), 8, 3, 3).mean(axis=2)',
         'block = r.reshape(len(hf), 4, 6, 3).mean(axis=2)'),
        ('smooth = np.repeat(block, 3, axis=1)', 'smooth = np.repeat(block, 6, axis=1)'),
    ])

record(BRANCH, WEEK, 28,
    '028：取消负荷位置中的下四分位倾斜；当日负荷比1.0035，末块实际负荷高于预测4.03，负偏差清算成本1423元而超量成本727元；这些成本不单独证明倾斜有害。继承两价格联合情景，将50%块中位加50%小时下四分位改成75%块中位加25%小时中位，保留60%比值散布与全部配对价格误差。一天没有证据支持固定向低负荷一侧偏置，改为中性位置合并。',
    edits=[
        ('location = 0.5 * block + 0.5 * np.quantile(ratio, 0.25, axis=0)',
         'location = 0.75 * block + 0.25 * np.median(ratio, axis=0)'),
    ])

record(BRANCH, WEEK, 29,
    '029：在保守负荷中心中加入六小时结构；当日负荷实际减预测均值+1.79，四块-0.80、+2.21、+5.30、+0.47，负荷比1.0101。继承全局40%收缩和50%比值残差的端点报价策略，将负荷中心的全局中位倍率改为全局与六小时中位倍率各半后仍只保留40%偏移。一天不足以支持全强度时段校准，保留原收缩强度而允许午后与其他时段不同。',
    edits=[
        ('location = 1.0 + 0.4 * (np.median(ratio) - 1.0)',
         'load_block = np.repeat(np.median(ratio.reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    location = 1.0 + 0.4 * (0.5 * np.median(ratio) + 0.5 * load_block - 1.0)'),
    ])

record(BRANCH, WEEK, 30,
    '030：减弱DA共同日平移并保留日内反差；当日DA日均实际减预测仅+0.24、MAE23.14，四块+10.15、-24.87、+4.62、+11.06；负荷首尾块偏低且既有负荷三时段结构已表达此类差异。继承现有策略，仅从DA样本残差中扣除其每日均值的50%，负荷、LT、情景权重和端点价格保持。一天不足以判断未来共同方向，因此保留原始日内变化同时收缩日位移。',
    edits=[
        ('x = current[None] + r',
         'x = current[None] + r\n    x[:, :, 2] -= 0.5 * r[:, :, 2].mean(axis=1, keepdims=True)'),
    ])

record(BRANCH, WEEK, 31,
    '031：降低镜像残差假设的权重；当日DA日均实际减预测+3.05但MAE25.73，六小时残差+3.86、-6.52、+10.83、+4.01，负荷块也正负混合。继承原正向与镜像联合情景及60%中心，把原两组等权改为75%正向历史残差和25%镜像残差，端点两价格保持。只见一天，无法验证残差分布关于中心对称；仍保留镜像作有限模型不确定性而以实际配对形状为主。',
    edits=[
        ('return expected_two_price(current, upper, np.maximum(np.concatenate((forward, reverse)), 0.0), price_grid=np.array([0.0, 2000.0]))',
         'return expected_two_price(current, upper, np.maximum(np.concatenate((forward, reverse)), 0.0), np.r_[np.full(len(hf), 0.75 / len(hf)), np.full(len(hf), 0.25 / len(hf))], price_grid=np.array([0.0, 2000.0]))'),
    ])

record(BRANCH, WEEK, 32,
    '032：收缩中心锚点的价格校准；当日负荷比1.0022、DA日均实际减预测-2.47而MAE20.32，DA块均值+1.21、+3.90、-13.35、-1.64，LT偏差仅+0.18。继承70%原始样本与30%锚点，将锚点价格由小时和全局中位各50%改为各25%，负荷覆盖赋值及样本散布不变。一天无法给确定位置充分把握，减少锚点位移而保留联合价格尾部。',
    edits=[
        ('anchor = current + 0.5 * hour + 0.5 * pooled[None]',
         'anchor = current + 0.25 * hour + 0.25 * pooled[None]'),
    ])

record(BRANCH, WEEK, 33,
    '033：把半日价格位置改成收缩六小时位置；当日负荷MAE3.64、负荷比1.0014，DA块实际减预测-2.89、-3.25、+5.53、-15.07，后一半天内部方向相反。继承负荷最小二乘倍率及75%价格残差，把两个十二小时位置替换为四个六小时中位位置，位置强度从1降至0.5以补偿较细分块的不确定性。只有一天，不将夜间负残差解释为可重复趋势。',
    edits=[
        ('price_center = np.empty((24, 2))\n    price_center[:12] = np.median(r[:, :12, 1:], axis=(0, 1))\n    price_center[12:] = np.median(r[:, 12:, 1:], axis=(0, 1))',
         'price_center = np.repeat(np.median(r[:, :, 1:].reshape(len(hf), 4, 6, 2), axis=(0, 2)), 6, axis=0)'),
        ('x[:, :, 1:] += price_center[None] + 0.75 * (r[:, :, 1:] - np.median(r[:, :, 1:], axis=0)[None])',
         'x[:, :, 1:] += 0.5 * price_center[None] + 0.75 * (r[:, :, 1:] - np.median(r[:, :, 1:], axis=0)[None])'),
    ])

record(BRANCH, WEEK, 34,
    '034：用分块中位替换额外的下四分位负荷偏置；当日负荷比0.9892、MAE6.44，午后块实际减预测-7.05而末块+1.17，负偏差清算成本3034元与超量成本2126元并存。继承20%原预测锚点、80%联合情景，把负荷中心中25%的小时下四分位改为六小时中位，75%小时中位和75%残差幅度不变。一天支持负荷不确定性，不能证明额外单边偏置有利，成本也不构成归因。',
    edits=[
        ('load_center = 0.75 * median + 0.25 * np.quantile(ratio, 0.25, axis=0)',
         'load_block = np.repeat(np.median(ratio.reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    load_center = 0.75 * median + 0.25 * load_block'),
    ])

record(BRANCH, WEEK, 35,
    '035：负荷残差不再只依赖两阶联合重构；当日负荷比1.0108、比值标准差0.0516、MAE5.73，负荷块实际减预测+3.61、+3.42、+0.92、-1.67，DA MAE20.61。继承价格两阶分解及30%完整样本，在70%常规样本中负荷单独采用50%小时中位位置和70%原始中心化负荷残差；价格仍按原低秩模型。一天不足以验证两个联合模态能表达负荷尾部，保留配对负荷变化而不提高所有变量的秩。',
    edits=[
        ('regular = current[None] + 0.5 * center[None] + low',
         'regular = current[None] + 0.5 * center[None] + low\n    regular[:, :, 0] = current[None, :, 0] + 0.5 * center[None, :, 0] + 0.7 * (r[:, :, 0] - center[None, :, 0])'),
    ])

record(BRANCH, WEEK, 36,
    '036：减弱近中性负荷的倍率调整；当日负荷MAE2.64、负荷比1.0013、比值标准差0.0160，DA MAE19.04且后两块实际减预测-7.98、-9.74。继承85%价格联合样本及15%锚点，将样本负荷比误差系数1降至0.6，锚点中位负荷比系数0.5同比降至0.3；全部价格情景保持。只有一天，低误差不证明未来无误差，因此收缩而不删除负荷散布。',
    edits=[
        ('x[:, :, 0] = current[None, :, 0] * ratio',
         'x[:, :, 0] = current[None, :, 0] * (1.0 + 0.6 * (ratio - 1.0))'),
        ('anchor[:, 0] *= 1.0 + 0.5 * (np.median(ratio, axis=0) - 1.0)',
         'anchor[:, 0] *= 1.0 + 0.3 * (np.median(ratio, axis=0) - 1.0)'),
    ])

record(BRANCH, WEEK, 37,
    '037：将负荷位置从小时样本中分离并合并至六小时；当日负荷MAE6.81、负荷比1.0140，四块实际减预测+2.88、+4.14、+6.19、-5.05，末块方向不同。继承混合价格位置与端点报价，将原半强度全比值调整拆成半强度六小时中位位置及半强度围绕小时中位的配对残差。只有一天，不足以认定逐小时位置，应保留块差异与误差散布而降低位置自由度。',
    edits=[
        ('x[:, :, 0] = current[None, :, 0] * (1.0 + 0.5 * (ratio - 1.0))',
         'load_block = np.repeat(np.median(ratio.reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    load_hour = np.median(ratio, axis=0)\n    x[:, :, 0] = current[None, :, 0] * (1.0 + 0.5 * (load_block[None] - 1.0) + 0.5 * (ratio - load_hour[None]))'),
    ])

record(BRANCH, WEEK, 38,
    '038：移除中心锚点的强低分位负荷倾斜；当日负荷比0.9996、MAE2.99，比值标准差0.0205，负偏差清算成本1369元、超量成本29元。继承70%完整配对样本，仅将30%锚点的60%下四分位加40%中位倍率改为向1收缩一半的小时中位倍率，价格锚点不变。一天不能证明低分位选择造成清算不足，但近中性负荷证据不足以支持强单边位置，保留完整样本处理散布。',
    edits=[
        ('anchor[:, 0] *= 0.6 * np.quantile(ratio, 0.25, axis=0) + 0.4 * np.median(ratio, axis=0)',
         'anchor[:, 0] *= 1.0 + 0.5 * (np.median(ratio, axis=0) - 1.0)'),
    ])

record(BRANCH, WEEK, 39,
    '039：开放内部LT阈值上的两段报价；当日LT MAE0.84、负荷比1.0059，总量不足成本0而负偏差清算成本6069.60元，超量成本52.72元。这些数值提示应检查清算结构，但不能证明端点价格造成损失。继承所有校准及联合情景，仅移除0与2000的内部价格网格限制，让数值求解器在每小时情景LT阈值及边界上选择两段价格；两段等量、总量上限和价格0至2000不变。只有一天，新增灵活性未被未来收益验证。',
    edits=[
        ('return expected_two_price(current, upper, np.maximum(x, 0.0), price_grid=np.array([0.0, 2000.0]))',
         'return expected_two_price(current, upper, np.maximum(x, 0.0))'),
    ])

record(BRANCH, WEEK, 40,
    '040：负荷情景围绕块中位保持较小散布；当日负荷比0.9886、MAE3.65、比值标准差0.0197，四块实际减预测均负(-1.88、-3.84、-0.68、-2.25)。继承25%块中心及75%完整价格样本，将样本负荷由原始倍率改为六小时中位倍率加50%中心化比值残差，锚点保持原块中位。一天不足以确立跨日负偏差，所以位置仍由运行七天重估，不硬编码减量。',
    edits=[
        ('x[:, :, 0] = current[None, :, 0] * ratio',
         'sample_block = np.repeat(np.median(ratio.reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    x[:, :, 0] = current[None, :, 0] * (sample_block[None] + 0.5 * (ratio - np.median(ratio, axis=0)[None]))'),
    ])

record(BRANCH, WEEK, 41,
    '041：将按小时估计的位置与收缩块位置合并；当日DA实际减预测四块+5.36、-9.46、+11.06、+35.57，负荷第三块-5.91，负荷比0.9928。继承原均值方差信号收缩及联合残差，将位置改为50%原收缩位置加25%六小时中位残差，价格残差与半强度负荷残差保持。一天不能验证逐小时信号强度的可靠性，合并位置并降低总位置幅度以表达不确定性，不用单日利润评价原收缩器。',
    edits=[
        ('location = shrink * mean',
         'block_location = np.repeat(np.median(r.reshape(len(hf), 4, 6, 3), axis=(0, 2)), 6, axis=0)\n    location = 0.5 * shrink * mean + 0.25 * block_location'),
    ])

record(BRANCH, WEEK, 42,
    '042：负荷中心回到收缩中位位置；当日负荷比0.9981、比值标准差0.0389，四块实际减预测+2.52、-2.42、-2.99、+0.52，DA日均实际减预测-0.40而MAE20.55。继承价格块模型与60%负荷残差，将小时35%分位位置替换为向1收缩50%的小时中位倍率，保留配对散布及全部两段报价能力。一天的正负混合误差不足以支持固定向低负荷偏置，修改不宣称能降低清算成本。',
    edits=[
        ('load_location = np.quantile(ratio, 0.35, axis=0)',
         'load_location = 1.0 + 0.5 * (np.median(ratio, axis=0) - 1.0)'),
    ])

record(BRANCH, WEEK, 43,
    '043：在保持DA位置强度的同时合并小时与块估计；当日DA预测高估15.31，四块实际减预测-18.22、-3.34、-10.15、-29.52，负荷比0.9980。继承加法乘法混合负荷及LT校准，将DA原70%小时中位位置改为70%强度的小时与六小时中位位置等权组合，保留围绕小时中位的原始配对残差。一天只能说明当日各块同向且幅度不同，不能证明跨日延续，位置取运行七天重估。',
    edits=[
        ('x = current[None] + r - 0.3 * np.median(r, axis=0)[None]',
         'x = current[None] + r - 0.3 * np.median(r, axis=0)[None]\n    da_hour = np.median(r[:, :, 2], axis=0)\n    da_block = np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    x[:, :, 2] = current[None, :, 2] + 0.7 * (0.5 * da_hour[None] + 0.5 * da_block[None]) + (r[:, :, 2] - da_hour[None])'),
    ])

record(BRANCH, WEEK, 44,
    '044：价格位置加入六小时结构并改用稳健日中心；当日DA实际减预测首块-52.92，其余-5.53、+1.54、+9.08，日均-11.95，负荷比1.0033。继承75%日内价格残差和原负荷模型，把单一平均每日价格中位位置改为50%每日中位位置的中位数加50%六小时中位位置。一天不足以判断首块异常会重现，避免把其方向扩散为全日唯一位置，同时保留该类配对样本。',
    edits=[
        ('price_location = day_center.mean(axis=0, keepdims=True)',
         'block_location = np.repeat(np.median(r[:, :, 1:].reshape(len(hf), 4, 6, 2), axis=(0, 2)), 6, axis=0)\n    price_location = 0.5 * np.median(day_center, axis=0, keepdims=True) + 0.5 * block_location[None]'),
    ])

record(BRANCH, WEEK, 45,
    '045：去掉负荷MAD的单边下移；当日负荷比1.0065、平均实际负荷比预测高1.08，四块+2.71、+1.89、-0.69、+0.41；负偏差清算1714元与超量87元不能单独归因于负荷中心。继承70%比值残差、完整价格情景及端点报价，将中位倍率减0.2倍MAD改为向1收缩25%的中位倍率。只有一天且观察到轻度欠预测，没有充分依据额外向低负荷一侧移动中心。',
    edits=[
        ('mad = np.median(np.abs(ratio - median[None]), axis=0)\n    location = median - 0.2 * mad',
         'location = 1.0 + 0.75 * (median - 1.0)'),
    ])

record(BRANCH, WEEK, 46,
    '046：略增加原始联合样本的质量；当日负荷实际减预测四块+0.19、-0.61、+0.14、+8.48，负荷比1.0106，DA MAE16.64；唯一可见日的误差集中于晚块。继承块平滑和原始两组样本，仅把默认各50%权重改为40%平滑、60%原始，负荷位置、价格平滑及两段报价不变。一天无法估计尾部频率，故只是有限增加未经平滑的联合形状，不把晚间误差直接写为确定加量。',
    edits=[
        ('return expected_two_price(current, upper, np.maximum(np.concatenate((regular, raw)), 0.0))',
         'return expected_two_price(current, upper, np.maximum(np.concatenate((regular, raw)), 0.0), np.r_[np.full(len(hf), 0.4 / len(hf)), np.full(len(hf), 0.6 / len(hf))])'),
    ])

record(BRANCH, WEEK, 47,
    '047：负荷散布不再由联合价格冲击共同截缩；当日DA MAE27.32、六小时实际减预测+3.48、-27.34、-11.26、-1.71，负荷MAE4.70、比值1.0062。原联合范数截缩可让价格偏离同时缩小负荷残差；继承该价格处理和25%完整尾部，仅把75%常规组负荷改为50%小时中位位置加75%中心化负荷残差。一天不能证明联合范数造成交易损失，此改动是对不同变量不确定性作分开表达。',
    edits=[
        ('regular = current[None] + 0.5 * center[None] + z * joint_shrink * scale',
         'regular = current[None] + 0.5 * center[None] + z * joint_shrink * scale\n    regular[:, :, 0] = current[None, :, 0] + 0.5 * center[None, :, 0] + 0.75 * (r[:, :, 0] - center[None, :, 0])'),
    ])

record(BRANCH, WEEK, 48,
    '048：收缩确定性价格中心并采用六小时位置；当日DA日均实际减预测+0.46，块残差-17.91、+8.06、+17.44、-5.74，负荷比1.0020。继承20%价格原预测锚点、20%校准中心及60%联合样本，仅将校准中心的价格全强度小时中位残差改为半强度六小时中位残差；负荷倍率及样本价格不变。一天不足以确认逐小时校准位置，保留正负变化主要由联合样本表达。',
    edits=[
        ('center[:, 1:] += np.median(r[:, :, 1:], axis=0)',
         'center[:, 1:] += 0.5 * np.repeat(np.median(r[:, :, 1:].reshape(len(hf), 4, 6, 2), axis=(0, 2)), 6, axis=0)'),
    ])

record(BRANCH, WEEK, 49,
    '049：将部分单向价差压力权重转为原预测锚点；当日DA实际减预测四块-8.03、+5.41、+14.95、+0.75，日均+3.27而MAE23.57，负荷比0.9972。继承80%完整联合样本及已有75%价差分位联合压力情景，将压力权重20%减至10%，释放的10%给当前原预测；压力样本的负荷和两价格仍成对保留。只有一天，无法支持单向压力具有20%概率，因此降低额外倾斜而不删除尾部表达。',
    edits=[
        ('return expected_two_price(current, upper, np.maximum(np.concatenate((x, stress[None])), 0.0), np.r_[np.full(len(hf), 0.8 / len(hf)), 0.2])',
         'return expected_two_price(current, upper, np.maximum(np.concatenate((x, stress[None], current[None])), 0.0), np.r_[np.full(len(hf), 0.8 / len(hf)), 0.1, 0.1])'),
    ])

record(BRANCH, WEEK, 50,
    '050：对DA位置做小时与六小时等权合并；当日DA MAE25.57、日均实际减预测+3.17，六小时块-3.51、+4.91、+22.62、-11.36，负荷比1.0087。继承LT池化、六小时负荷倍率和85%DA残差，把DA原75%小时中位位置替换为同强度的小时与六小时中位位置等权组合，全部联合样本及两价格能力保持。一天不能证明午后与晚间方向会延续，合并估计以减少对单个小时位置的依赖。',
    edits=[
        ('da_hour = np.median(r[:, :, 2], axis=0)',
         'da_hour = np.median(r[:, :, 2], axis=0)\n    da_block = np.repeat(np.median(r[:, :, 2].reshape(len(hf), 4, 6), axis=(0, 2)), 6)\n    da_location = 0.5 * da_hour + 0.5 * da_block'),
        ('x[:, :, 2] += 0.75 * da_hour[None] + 0.85 * (r[:, :, 2] - da_hour[None])',
         'x[:, :, 2] += 0.75 * da_location[None] + 0.85 * (r[:, :, 2] - da_hour[None])'),
    ])


print('Kov: recorded all 50 without_attribution week-02 proposals; no strategy was solved here.')
