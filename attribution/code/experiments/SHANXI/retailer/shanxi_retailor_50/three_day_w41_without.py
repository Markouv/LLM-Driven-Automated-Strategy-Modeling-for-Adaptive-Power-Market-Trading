"""Kov: week 41 without-attribution, fifty explicitly authored proposals.

Only this week's permitted one-day packets and inherited code inform each edit.
The records below are literal case decisions, not a strategy-selection program.
"""
from record_three_day_proposals import record

BRANCH = 'without_attribution'
WEEK = 41

record(BRANCH, WEEK, 1,
       '001：日前预测全天高估44.76元/MWh；四个六小时实际减预测为-41.78/-56.03/-46.57/-34.66，负荷比0.9437。仅一天不能认定跨日延续；沿已部署策略将日前块系数由0.40/0.20/0.25/0.45改为0.45/0.40/0.40/0.45，补足中间两块的有限下调，保留原预测60%权重及负荷校准。',
       edits=[('np.array([0.40, 0.20, 0.25, 0.45])', 'np.array([0.45, 0.40, 0.40, 0.45])')])

record(BRANCH, WEEK, 2,
       '002：负荷实际高于预测13.41MW，四块残差均为正5.13/16.14/11.79/20.60，但MAE23.62MW、负荷比标准差0.2111显示小时噪声大；一天不足支持全面上调。保留70%原预测，将原有有符号负荷扰动和镜像扰动的权重从15%/15%改为20%/10%，有限倾向观测方向而保留反向不确定性。',
       edits=[('np.r_[0.70, np.full(len(hf), 0.15 / len(hf)), np.full(len(hf), 0.15 / len(hf))]',
               'np.r_[0.70, np.full(len(hf), 0.20 / len(hf)), np.full(len(hf), 0.10 / len(hf))]')])

record(BRANCH, WEEK, 3,
       '003：日前预测高估44.20元/MWh，四块实际减预测均约-42至-47；负荷MAE仅1.20MW。单日块间同号仅支持保守价格修正；将日前块残差系数由统一0.45提高至0.60，保持65%原预测权重及原有弱负荷校准，避免同时扩大负荷改动。',
       edits=[('np.array([0.45, 0.45, 0.45, 0.45])', 'np.array([0.60, 0.60, 0.60, 0.60])')])

record(BRANCH, WEEK, 4,
       '004：负荷四块实际减预测为-3.30/-3.05/-0.84/-3.68MW，日均比0.9867；超额成本19728元而不足成本424元，不能仅据成本判断因果。依据单日同号负荷误差，保留80%原预测，把已部署负荷正向残差分支与镜像分支权重10%/10%改成14%/6%，仅轻微偏向较低负荷。',
       edits=[('np.r_[0.80, np.full(len(hf), 0.10 / len(hf)), np.full(len(hf), 0.10 / len(hf))]',
               'np.r_[0.80, np.full(len(hf), 0.14 / len(hf)), np.full(len(hf), 0.06 / len(hf))]')])

record(BRANCH, WEEK, 5,
       '005：负荷预测平均高估15.93MW，四块残差+5.28/-42.99/-5.71/-20.30，MAE35.29MW且超额成本194197元；混合符号及单日限制不支持逐小时强校准。沿原截断六小时中位数结构，仅将负荷块系数0.25提高到0.40，保留小时偏差0.02和85%原预测权重，增强稳健块修正而不外推日前噪声。',
       edits=[('x[:, :, 0] += 0.25 * lb + 0.02 * (lr - lb)',
               'x[:, :, 0] += 0.40 * lb + 0.02 * (lr - lb)')])

record(BRANCH, WEEK, 6,
       '006：日前实际平均高于预测20.56元/MWh，但MAE98.38、四块残差+96.80/-61.29/-36.54/+83.26说明日均方向不能概括全天；负荷MAE0.93MW。由实际部署fixed改为仅日前价格的对称不确定情景：七天残差截断至±120后六小时均值取25%正反扰动，原预测80%、两侧各10%。单日不足确定价格修正方向，负荷保持预测。',
       body='''dr = np.clip((ha - hf)[:, :, 2], -120.0, 120.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
xp = np.broadcast_to(current, (len(hf), 24, 3)).copy()
xm = np.broadcast_to(current, (len(hf), 24, 3)).copy()
xp[:, :, 2] += 0.25 * db
xm[:, :, 2] -= 0.25 * db
outcomes = np.maximum(np.concatenate((current[None], xp, xm)), 0.0)
weights = np.r_[0.80, np.full(len(hf), 0.10 / len(hf)), np.full(len(hf), 0.10 / len(hf))]
return expected_cap(current, upper, outcomes, weights)''')

record(BRANCH, WEEK, 7,
       '007：负荷实际高于预测12.35MW，四块+12.18/+12.07/+11.98/+13.18，实际预测比1.0695且标准差0.0083；不足成本6446元。仅一天不推断跨日偏差；从部署fixed加入六小时负荷比例修正，比例限0.90至1.12、强度0.40，75%原预测加25%七天校准情景。价格维度保持原值以控制单日证据外推。',
       body='''ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.90, 1.12)
lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.40 * (lb - 1.0)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 8,
       '008：日前预测低估32.94元/MWh且四块实际减预测+33.95/+38.22/+29.92/+29.67，相比已部署两端0.60、中间0.25的校准形状，本日差异较小；仅有一天不能确定以后形状。将日前块系数调整为0.50/0.45/0.45/0.50，缩小块间响应差距，保留60%原预测权重和负荷比例处理。',
       edits=[('np.array([0.60, 0.25, 0.25, 0.60])', 'np.array([0.50, 0.45, 0.45, 0.50])')])

record(BRANCH, WEEK, 9,
       '009：日前实际高于预测10.93元/MWh，四块+11.24/+12.75/+4.84/+14.87；负荷均差仅-0.48MW且块间混号。单日只支持轻度价格修正；日前块系数0.15/0.20/0.10/0.20改为0.25/0.25/0.15/0.25，保持较弱午后处理及80%原预测权重，不增加负荷校准强度。',
       edits=[('np.array([0.15, 0.20, 0.10, 0.20])', 'np.array([0.25, 0.25, 0.15, 0.25])')])

record(BRANCH, WEEK, 10,
       '010：日前预测高估30.80元/MWh，四块实际减预测-41.99/-43.59/-9.48/-28.15，午后误差明显小；负荷四块均约-2至-3MW。仅一天不足推断固定时段模式；将已部署日前修正由0.65日均加0.30块均改为0.25日均加0.65块均，减少日均误差向小误差块的传播，总强度略降且65%原预测权重不变。',
       edits=[('x[:, :, 2] += 0.65 * dr.mean(axis=1, keepdims=True) + 0.30 * db',
               'x[:, :, 2] += 0.25 * dr.mean(axis=1, keepdims=True) + 0.65 * db')])

record(BRANCH, WEEK, 11,
       '011：负荷预测高估14.38MW，四块残差-5.40/-21.19/-29.11/-1.84；第三块误差最大而已部署该块校准系数仅0.15。小时MAE22.15MW和单日窗口限制强修正；只把第三块负荷系数提高到0.35，其他块、小时项0.02及70%原预测权重保持，有限补充午后负荷下调。',
       edits=[('np.array([0.55, 0.45, 0.15, 0.60])', 'np.array([0.55, 0.45, 0.35, 0.60])')])

record(BRANCH, WEEK, 12,
       '012：日前预测平均高估59.25元/MWh、MAE114.27，单小时实际减预测范围-458.32至217.52；四块中位数-69.71/-57.87/-54.02/-65.97，而第三块均值-113.19。一天不能辨识极端误差可重复性；把已部署日前截断残差的六小时均值改成中位数，保留原系数和80%原预测权重，减轻孤立大误差对块中心的影响。',
       edits=[('db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)',
               'db = np.repeat(np.median(dr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)')])

record(BRANCH, WEEK, 13,
       '013：日前预测高估81.85元/MWh，晚间块实际减预测均值-195.03、中位数-182.18；其余块混号且单小时存在-523.61极值。单日不支持全日强平移；沿已部署中位数中心加对称扰动结构，仅把晚间中心系数0.00改成0.20，保留85%原预测和对称波动分支，允许有限晚间中心校准。',
       edits=[('np.array([0.20, 0.10, 0.10, 0.00])', 'np.array([0.20, 0.10, 0.10, 0.20])')])

record(BRANCH, WEEK, 14,
       '014：实际中长期价格高于预测2.20元/MWh且四块均正，日前实际高于预测26.32、四块+26.14/+16.72/+27.27/+35.14；负荷块残差幅度差异大。仅一天证据支持小幅联合价格修正；从部署fixed加入七天六小时两类价格残差各30%校准，中长期截断±6、日前±80，原预测占80%，负荷保持输入。',
       body='''tr = np.clip((ha - hf)[:, :, 1], -6.0, 6.0)
tb = np.repeat(tr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip((ha - hf)[:, :, 2], -80.0, 80.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.30 * tb
x[:, :, 2] += 0.30 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 15,
       '015：负荷均差仅实际高0.12MW而MAE4.19；日前预测高估6.46元/MWh、MAE17.94，四块实际减预测-15.11/-4.31/-6.99/+0.56。方向证据较弱且只有一天；从部署fixed加入小幅日前块残差校准，截断±60、系数0.20，90%原预测保留，避免由近零负荷均差制造负荷方向。',
       body='''dr = np.clip((ha - hf)[:, :, 2], -60.0, 60.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 2] += 0.20 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.90, np.full(len(hf), 0.10 / len(hf))])''')

record(BRANCH, WEEK, 16,
       '016：日前实际高于预测25.03元/MWh，四块+48.30/+29.68/+1.85/+20.29；负荷MAE4.42MW而日均差仅1.17MW。单日不足建立永久时段模式；从部署fixed加入日前六小时残差校准，截断±90，块强度0.35/0.25/0.10/0.25，80%原预测保留，对本日接近准确的午后保守处理而不引入负荷平移。',
       body='''dr = np.clip((ha - hf)[:, :, 2], -90.0, 90.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 2] += np.repeat(np.array([0.35, 0.25, 0.10, 0.25]), 6)[None, :] * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 17,
       '017：负荷MAE仅0.72MW；实际中长期价格比预测高2.21元/MWh，日前比预测低20.75，四块日前残差均负-26.51/-15.80/-19.83/-20.87，预测中的两价差因此偏低。仅一天不作跨日归纳；从部署fixed加入中长期日均残差40%与日前块残差35%的联合修正，截断分别±6和±80，保留80%原预测，不扰动准确负荷。',
       body='''tr = np.clip((ha - hf)[:, :, 1], -6.0, 6.0)
dr = np.clip((ha - hf)[:, :, 2], -80.0, 80.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.40 * tr.mean(axis=1, keepdims=True)
x[:, :, 2] += 0.35 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 18,
       '018：负荷预测高估15.52MW、四块残差-10.48/-7.23/-42.16/-2.21，超额成本23906元；MAE33.16MW与比例标准差0.1875提示小时扰动大。单日仅支持有限块修正；在原比例截断和日均项不变下，将第三块负荷比例系数0.15提高到0.35，保留其他块和65%原预测权重，不扩大残差截断区间。',
       edits=[('np.array([0.45, 0.45, 0.15, 0.25])', 'np.array([0.45, 0.45, 0.35, 0.25])')])

record(BRANCH, WEEK, 19,
       '019：日前MAE121.89元/MWh远大于平均高估28.63，小时实际减预测-451.88至336.00；第一块均值-36.67但中位数+8.35，说明少量大误差能改变块方向。单日不足判断尾部复现；将日前截断残差的块中心由均值换为中位数，保留既有弱系数、负荷处理与70%原预测权重，降低对块内异常幅度的依赖。',
       edits=[('db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)',
               'db = np.repeat(np.median(dr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)')])

record(BRANCH, WEEK, 20,
       '020：中长期价格预测高估2.17元/MWh且MAE同为2.17，四块实际减预测-2.04/-2.34/-2.03/-2.26；负荷MAE16.50MW但均差仅-1.63，日前块残差混号。单日最清晰的同向证据在中长期价格；仅把截断中长期日均残差系数0.45提高至0.60，保持75%原预测权重与负荷、日前处理。',
       edits=[('x[:, :, 1] += 0.45 * np.clip(r[:, :, 1], -6.0, 6.0).mean(axis=1, keepdims=True)',
               'x[:, :, 1] += 0.60 * np.clip(r[:, :, 1], -6.0, 6.0).mean(axis=1, keepdims=True)')])

record(BRANCH, WEEK, 21,
       '021：日前预测平均高估仅4.70元/MWh而MAE104.76，四块实际减预测+12.29/-18.46/-33.60/+20.98；负荷均差也近零但块间相反。单日不能支持全日价格平移；将两个现有情景中的日前日均残差系数0.20降至0.05，保留0.10块项、负荷正反小时扰动和70%原预测，减少弱方向证据的全日传播。',
       edits=[('0.20 * dr.mean(axis=1, keepdims=True) + 0.10 * db',
               '0.05 * dr.mean(axis=1, keepdims=True) + 0.10 * db')])

record(BRANCH, WEEK, 22,
       '022：负荷日均实际高1.80MW但MAE20.89，小时残差-45.22至123.18；末块均值+5.50而中位数-14.43，比例标准差0.3175。单日大异常不足支持方向外推；把负荷截断残差的六小时均值改成中位数，保留35MW截断、原块系数和75%原预测，降低单个极端小时改变块中心的影响。',
       edits=[('np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)',
               'np.repeat(np.median(lr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)')])

record(BRANCH, WEEK, 23,
       '023：中长期预测高估3.00元/MWh且MAE同为3.00，四块实际减预测-3.44/-2.94/-2.67/-2.96；负荷MAE19.84、日前MAE95.93且块间混号。仅一天的可靠同向信号在中长期价格；从实际部署fixed加入截断±6的中长期日中位数50%修正，原预测75%、校准情景25%，保留负荷与日前原预测。',
       body='''tr = np.clip((ha - hf)[:, :, 1], -6.0, 6.0)
td = np.median(tr, axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.50 * td
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 24,
       '024：负荷实际高3.69MW且MAE相同，比例1.0197、标准差0.0059；日前实际比预测低24.98元/MWh，四块均负-24.74/-19.43/-14.56/-41.19。单日同号只支持有限联合校准；从部署fixed加入0.50倍负荷块比例与0.30倍日前块残差，比例限0.94至1.06、日前限±100，75%原预测保留。',
       body='''ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.94, 1.06)
lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip((ha - hf)[:, :, 2], -100.0, 100.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.50 * (lb - 1.0)
x[:, :, 2] += 0.30 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 25,
       '025：实际中长期价格高于预测1.83元/MWh且MAE同为1.83，四块+2.11/+1.98/+1.53/+1.70；负荷MAE19.44MW明显高于均差4.05，日前第二块与其他块反号。一天不支持扩大负荷或日前响应；仅将中长期截断日均残差系数0.35提高到0.50，保留75%原预测权重和其他维度。',
       edits=[('x[:, :, 1] += 0.35 * tr.mean(axis=1, keepdims=True)',
               'x[:, :, 1] += 0.50 * tr.mean(axis=1, keepdims=True)')])

record(BRANCH, WEEK, 26,
       '026：负荷预测高估11.42MW且MAE相同，四块实际减预测-10.75/-11.05/-11.78/-12.08，比例标准差0.0055；日前净误差仅实际高2.22且块间混号。单日负荷方向较明确但不推断长期持续；只将regular负荷块系数0.85提高到0.95，保留0.02小时项、原情景权重、价格处理及两段报价接口。',
       edits=[('regular[:, :, 0] = current[None, :, 0] + 0.85 * load_block + 0.02 * (r[:, :, 0] - load_block)',
               'regular[:, :, 0] = current[None, :, 0] + 0.95 * load_block + 0.02 * (r[:, :, 0] - load_block)')])

record(BRANCH, WEEK, 27,
       '027：日前预测高估54.50元/MWh、MAE95.94，块均值含-104.31而四块中位数均负-57.42/-55.72/-31.55/-61.14；中长期实际高2.41、负荷日均差仅0.11MW。仅一天不足追随大尾部；从部署fixed加入日前截断±180的块中位数35%修正和中长期截断±6日均35%修正，80%原预测保留，负荷不平移。',
       body='''dr = np.clip((ha - hf)[:, :, 2], -180.0, 180.0)
db = np.repeat(np.median(dr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)
tr = np.clip((ha - hf)[:, :, 1], -6.0, 6.0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.35 * tr.mean(axis=1, keepdims=True)
x[:, :, 2] += 0.35 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 28,
       '028：日前实际比预测高30.89元/MWh但四块残差-19.74/+1.76/+71.24/+70.30，MAE101.36；日均上调会把后半日误差传播到前半日。仅有一天不固定未来形状；把日前修正由0.30日均加0.10块均改为0.10日均加0.30块均，总系数不增，保留±90截断、75%原预测和负荷处理。',
       edits=[('x[:, :, 2] += 0.30 * dr.mean(axis=1, keepdims=True) + 0.10 * db',
               'x[:, :, 2] += 0.10 * dr.mean(axis=1, keepdims=True) + 0.30 * db')])

record(BRANCH, WEEK, 29,
       '029：日前四块实际减预测均值+19.20/-106.91/-35.23/+9.25，第二块中位数也为-134.85；负荷预测高估2.91MW且已采用强日中位数比例处理。一天不能证明每天晨间偏差，但均值和中位数都支持有限第二块价格修正；只将日前第二块系数0.20提高到0.35，保留跨七天稳健块中心、其他系数与40%原预测权重。',
       edits=[('np.array([0.35, 0.20, 0.30, 0.35])', 'np.array([0.35, 0.35, 0.30, 0.35])')])

record(BRANCH, WEEK, 30,
       '030：负荷均差仅实际低0.18MW而MAE12.89，块间混号；日前预测高估35.81元/MWh且四块残差均负-43.28/-47.67/-40.67/-11.63，中长期实际高1.52且四块同号。单日仅支持缩减后的联合价格修正；从部署fixed加入中长期截断±5日均30%与日前截断±100块均40%修正，75%原预测保留，不作负荷方向平移。',
       body='''tr = np.clip((ha - hf)[:, :, 1], -5.0, 5.0)
dr = np.clip((ha - hf)[:, :, 2], -100.0, 100.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.30 * tr.mean(axis=1, keepdims=True)
x[:, :, 2] += 0.40 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 31,
       '031：日前实际高于预测25.70元/MWh但MAE107.63，四块均值+89.21/+77.11/-45.12/-18.39；第二块中位数亦为+84.05，现有该块系数仅0.10。单日噪声大，保留中位数及80%原预测，只将第二块日前系数提高至0.25，避免扩大全日方向校准。',
       edits=[('np.array([0.25, 0.10, 0.30, 0.30])', 'np.array([0.25, 0.25, 0.30, 0.30])')])

record(BRANCH, WEEK, 32,
       '032：负荷实际高于预测3.98MW、MAE4.69，四块残差+3.26/+2.43/+5.08/+5.14；日前块残差正负交替。一天只能支持温和负荷修正；将负荷的截断块均系数0.45提高至0.60，保留日中位数0.25、小时项0.02、12MW截断及60%原预测权重，价格处理不变。',
       edits=[('x[:, :, 0] += 0.25 * lc + 0.45 * lb + 0.02 * (r[:, :, 0] - lc)',
               'x[:, :, 0] += 0.25 * lc + 0.60 * lb + 0.02 * (r[:, :, 0] - lc)')])

record(BRANCH, WEEK, 33,
       '033：日前实际高于预测33.07元/MWh、MAE33.56，四块残差+50.12/+12.66/+20.36/+49.12，晚间与首块误差相近；负荷净均差很小而块间相反。仅有一天不建立长期时段规律；将稳健日前晚间块系数0.25提高到0.45，保留首块0.65、其余块和原情景权重，不增加负荷响应。',
       edits=[('np.array([0.65, 0.55, 0.15, 0.25])', 'np.array([0.65, 0.55, 0.15, 0.45])')])

record(BRANCH, WEEK, 34,
       '034：中长期价格预测高估3.08元/MWh且MAE相同，四块实际减预测-3.57/-2.48/-2.98/-3.31；负荷MAE25.27MW、比例标准差0.2945，日前已用较强稳健中心。单日支持的小修改集中在中长期价：将20%原始小时残差改为45%的±6截断日均残差，提高同向校准并减少小时噪声，其他策略保持。',
       edits=[('x[:, :, 1] = current[None, :, 1] + 0.20 * r[:, :, 1]',
               'x[:, :, 1] = current[None, :, 1] + 0.45 * np.clip(r[:, :, 1], -6.0, 6.0).mean(axis=1, keepdims=True)')])

record(BRANCH, WEEK, 35,
       '035：负荷实际高于预测4.88MW，四块+7.47/+3.36/+6.56/+2.15，原负荷只用0.75日均残差；日前MAE121.79、净偏差56.93，暂不扩大价格响应。仅一天不固定未来形状；将负荷校准分为0.45日均加0.30六小时块均，总强度0.75不变，保留±10截断和75%原预测以部分反映块间幅度。',
       edits=[('lr = np.clip(r[:, :, 0], -10.0, 10.0)',
               'lr = np.clip(r[:, :, 0], -10.0, 10.0)\n    lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)'),
              ('x[:, :, 0] += 0.75 * lr.mean(axis=1, keepdims=True)',
               'x[:, :, 0] += 0.45 * lr.mean(axis=1, keepdims=True) + 0.30 * lb')])

record(BRANCH, WEEK, 36,
       '036：日前预测高估71.87元/MWh、MAE141.33，小时残差-372.94至182.49；末块均值-27.26而中位数+7.43，第三块中位数-155.47。一天不足把尾部当作固定偏差；把日前截断六小时中心由均值改为中位数，保留原弱块系数、±220截断及75%原预测，减少极值对块方向的牵引。',
       edits=[('db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)',
               'db = np.repeat(np.median(dr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)')])

record(BRANCH, WEEK, 37,
       '037：日前预测高估32.67元/MWh、MAE33.22，四块残差-30.31/-35.34/-35.87/-29.16；中长期预测亦高估2.26且四块同号，负荷MAE12.19但净差仅0.95。单日不证明未来偏差；从部署fixed加入中长期截断±6块均35%和日前截断±80块均40%的联合价格修正，80%原预测保留，不加入方向不明的负荷平移。',
       body='''tr = np.clip((ha - hf)[:, :, 1], -6.0, 6.0)
tb = np.repeat(tr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip((ha - hf)[:, :, 2], -80.0, 80.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.35 * tb
x[:, :, 2] += 0.40 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 38,
       '038：日前MAE173.51元/MWh而平均高估45.86，小时实际减预测-325.51至358.38；第一块均值-13.43而中位数-2.46，其余块中位数-22.33/-70.77/-40.66。单日宽幅正负尾部不支持强方向校准；仅将日前截断块均值换为块中位数，保留弱系数、80%原预测和原负荷、中长期处理。',
       edits=[('db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)',
               'db = np.repeat(np.median(dr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)')])

record(BRANCH, WEEK, 39,
       '039：日前预测高估13.06元/MWh、MAE31.51，四块实际减预测-12.53/-12.10/-27.29/-0.30，末块接近无偏；已部署日前0.85日均加0.05块均容易跨块传递偏差。仅一天不能确定长久形状；改为0.40日均加0.40块均，降低总强度并增加块内信息占比，保留75%原预测及其他维度。',
       edits=[('x[:, :, 2] += 0.85 * dr.mean(axis=1, keepdims=True) + 0.05 * db',
               'x[:, :, 2] += 0.40 * dr.mean(axis=1, keepdims=True) + 0.40 * db')])

record(BRANCH, WEEK, 40,
       '040：负荷实际高于预测7.17MW，四块残差-7.55/+12.49/+20.05/+3.70，第三块最大但中心系数仅0.10；MAE15.70MW、比例标准差0.1631说明小时不确定性仍大。单日只支持小幅块调整；将第三块负荷中心系数提高到0.30，保留正反0.15小时扰动、±35截断及75%原预测，价格不变。',
       edits=[('np.array([0.35, 0.45, 0.10, 0.45])', 'np.array([0.35, 0.45, 0.30, 0.45])')])

record(BRANCH, WEEK, 41,
       '041：实际中长期价格高于预测1.82元/MWh且MAE相同，四块+2.03/+1.95/+1.55/+1.74；日前MAE80.09且块残差前负后正，负荷均差仅0.28MW。仅一天的同向证据主要在中长期价；从部署fixed加入±5截断日均残差40%修正，80%原预测保留，避免把日前大幅混号误差解释为全日方向。',
       body='''tr = np.clip((ha - hf)[:, :, 1], -5.0, 5.0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.40 * tr.mean(axis=1, keepdims=True)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 42,
       '042：负荷预测高估4.51MW、MAE5.89，四块残差-5.23/-3.72/-6.99/-2.10；日前MAE127.44且块间混号，中长期净误差仅0.12。单日证据较明确的是负荷方向；仅把已部署负荷块系数0.35提高到0.50，保留0.03小时项、30MW截断和70%原预测，不放大价格误差校准。',
       edits=[('x[:, :, 0] += 0.35 * lb + 0.03 * (lr - lb)',
               'x[:, :, 0] += 0.50 * lb + 0.03 * (lr - lb)')])

record(BRANCH, WEEK, 43,
       '043：日前实际高于预测5.01元/MWh、MAE5.13，四块残差+4.92/+4.62/+4.90/+5.60，块间幅度接近；负荷均差仅-0.39MW。一天不足支持大修正；从部署fixed加入±15截断日前日均残差30%校准，85%原预测保留，用小幅日中心处理而不引入额外时段差异。',
       body='''dr = np.clip((ha - hf)[:, :, 2], -15.0, 15.0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 2] += 0.30 * dr.mean(axis=1, keepdims=True)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.85, np.full(len(hf), 0.15 / len(hf))])''')

record(BRANCH, WEEK, 44,
       '044：负荷预测高估3.87MW且四块均负-3.60/-3.54/-1.99/-6.38；中长期实际高2.03元/MWh且MAE相同，日前MAE136.38、四块有-180.62及+111.97。单日不足确定日前方向；从部署fixed加入±15截断负荷块均30%与±5中长期日均40%的联合校准，80%原预测保留，日前维持输入。',
       body='''lr = np.clip((ha - hf)[:, :, 0], -15.0, 15.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
tr = np.clip((ha - hf)[:, :, 1], -5.0, 5.0)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.30 * lb
x[:, :, 1] += 0.40 * tr.mean(axis=1, keepdims=True)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 45,
       '045：负荷预测高估12.41MW且MAE相同，四块残差-11.64/-11.94/-14.75/-11.33，实际预测比0.9392；日前MAE120.97且末块反号。单日负荷同号仅支持小幅增强；把负荷日中位数比例系数0.90提高到1.00，保留0.30块偏差、原比例截断和70%原预测权重，价格校准不变。',
       edits=[('x[:, :, 0] *= 1.0 + 0.90 * (load_day - 1.0) + 0.30 * (load_block - load_day)',
               'x[:, :, 0] *= 1.0 + 1.00 * (load_day - 1.0) + 0.30 * (load_block - load_day)')])

record(BRANCH, WEEK, 46,
       '046：日前预测高估21.66元/MWh，四块实际减预测-35.01/-17.30/-17.35/-16.99，后三块幅度接近；负荷MAE仅1.40MW。仅一天不能确定长期时段系数；将日前块系数0.35/0.05/0.15/0.25调整为0.35/0.20/0.20/0.25，补足中间两块的弱修正，保留70%原预测和原负荷处理。',
       edits=[('np.array([0.35, 0.05, 0.15, 0.25])', 'np.array([0.35, 0.20, 0.20, 0.25])')])

record(BRANCH, WEEK, 47,
       '047：负荷日均残差接近零但四块为+5.16/-27.57/+10.76/+11.34，第二块中位数亦为-19.63；单小时极值-80.83说明不能逐小时追随。仅一天支持有限块修正；将第二块负荷系数0.10提高到0.30，保留±40截断、0.02小时项、其他块及70%原预测，不作全日负荷平移。',
       edits=[('np.array([0.50, 0.10, 0.50, 0.10])', 'np.array([0.50, 0.30, 0.50, 0.10])')])

record(BRANCH, WEEK, 48,
       '048：负荷预测高估7.05MW、MAE8.58，四块残差-6.10/-4.37/-11.45/-6.27，超额成本37456元；成本不单独作为校准因果证据。依据单日各块同向误差，将两个已部署负荷情景的块中心系数0.20均提高到0.40，保留对称0.30小时扰动、±12截断及80%原预测，不外推多日持续。',
       edits=[('0.20 * lb', '0.40 * lb')])

record(BRANCH, WEEK, 49,
       '049：日前实际高于预测8.28元/MWh、MAE8.96，四块均正+6.52/+6.57/+12.74/+7.29；中长期预测高1.57且四块实际残差均负，负荷MAE22.64MW、第三块反号。单日只支持小幅联合价格校准；从部署fixed加入中长期±5日均40%与日前±25块均35%修正，80%原预测保留，不以超额成本直接推导负荷方向。',
       body='''tr = np.clip((ha - hf)[:, :, 1], -5.0, 5.0)
dr = np.clip((ha - hf)[:, :, 2], -25.0, 25.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.40 * tr.mean(axis=1, keepdims=True)
x[:, :, 2] += 0.35 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 50,
       '050：负荷MAE26.29MW但日均实际高仅1.86，小时残差-129.96至128.43；首末块均值-23.52/+29.60而中位数仅-2.20/+5.91，第三块均值+5.64而中位数-1.96。单日极值不能视为块方向规律；将负荷截断六小时中心由均值改为中位数，保留±50截断、既有块强度、小时项及70%原预测。',
       edits=[('lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)',
               'lb = np.repeat(np.median(lr.reshape(len(hf), 4, 6), axis=2), 6, axis=1)')])
