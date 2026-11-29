"""Kov: explicitly authored week 18 proposals; no candidate search or replay."""
from record_three_day_proposals import record

BRANCH = 'without_attribution'
WEEK = 18

record(BRANCH, WEEK, 1,
    'Kov：001单日负荷实际/预测为1.0263，四块实际减预测均为正；日前价MAE153.07且六小时残差由+56.87变到-106.95，中长期价MAE仅1.06。仅一天不能推出跨日方向；从固定策略新建逐日联合情景，负荷只用25%截断块比率，日前价用35%截断块残差和5%块内残差，原预测保留70%权重。',
    body='''ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.85, 1.15)
lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip((ha - hf)[:, :, 2], -280.0, 280.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.25 * (lb - 1.0)
x[:, :, 2] += 0.35 * db + 0.05 * (dr - db)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.70, np.full(len(hf), 0.30 / len(hf))])''')

record(BRANCH, WEEK, 2,
    'Kov：002单日负荷MAE4.44、比率1.0096，块残差-0.82/+4.00/+0.98/+2.40；两类价格误差很小且价差符号无错判。一天无法辨认小时误差复现性；沿部署策略保留块负荷校准，将块内负荷比率残差系数从0.08降至0.04，减少局部噪声转移。',
    edits=[('0.35 * (lb - 1.0) + 0.08 * (ratio - lb)', '0.35 * (lb - 1.0) + 0.04 * (ratio - lb)')])

record(BRANCH, WEEK, 3,
    'Kov：003单日负荷预测偏高7.34、MAE16.61，四块负荷实际减预测均为负，小时比率标准差0.0921；日前残差前两块负而后两块正。一天不足以确认误差幅度可迁移；部署策略的负荷比率界从0.65—1.40收至0.80—1.25，块/块内系数从0.95/0.20降至0.75/0.10，价格结构保留。',
    edits=[('0.65, 1.40)', '0.80, 1.25)'),
           ('0.95 * (lb - 1.0) + 0.20 * (ratio - lb)', '0.75 * (lb - 1.0) + 0.10 * (ratio - lb)')])

record(BRANCH, WEEK, 4,
    'Kov：004单日负荷MAE1.23，中长期价MAE1.77；日前价预测偏高70.59，四块实际减预测-52.45/-28.63/-148.28/-52.99。只见一天，不能断言日际持续；从固定策略仅加入日前价校准：逐历史日残差截断±240，再取45%六小时块和10%块内残差，情景总权重30%。',
    body='''dr = np.clip((ha - hf)[:, :, 2], -240.0, 240.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 2] += 0.45 * db + 0.10 * (dr - db)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.70, np.full(len(hf), 0.30 / len(hf))])''')

record(BRANCH, WEEK, 5,
    'Kov：005单日负荷比率0.9995、MAE0.95；日前价MAE20.33，四块残差-15.14/-22.68/+4.66/-4.65，第24小时价差方向不同。仅一天不支持负荷大幅调整；从固定策略增加20%权重的价格联合情景，中长期价20%块校准，日前价30%块和10%块内截断残差。',
    body='''r = ha - hf
ltb = np.repeat(np.clip(r[:, :, 1], -15.0, 15.0).reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -90.0, 90.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.20 * ltb
x[:, :, 2] += 0.30 * db + 0.10 * (dr - db)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 6,
    'Kov：006单日负荷偏差仅+0.49但MAE18.17、比率标准差0.1622，负荷块残差正负混合；日前价四块残差均负，预测偏高38.37。一天无法证实小时负荷冲击复现；部署策略去掉5%块内负荷残差，将日前块校准0.55小幅增至0.65，仍保留75%原预测。',
    edits=[('0.45 * lb + 0.05 * (lr - lb)', '0.45 * lb'),
           ('0.55 * db + 0.10 * (dr - db)', '0.65 * db + 0.10 * (dr - db)')])

record(BRANCH, WEEK, 7,
    'Kov：007单日负荷预测偏高14.33且MAE同为14.33，四块实际减预测为-13.60/-10.82/-15.04/-17.88；日前价MAE146.26，小时方向证据弱。保留负荷块校准方向，但一天不足以支持无界小时比率外推；将部署策略比率截于0.80—1.20，并把块内负荷系数0.10减为0.05。',
    edits=[('ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])', 'ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.80, 1.20)'),
           ('1.00 * (load_block - 1.0) + 0.10 * (ratio - load_block)', '1.00 * (load_block - 1.0) + 0.05 * (ratio - load_block)')])

record(BRANCH, WEEK, 8,
    'Kov：008单日负荷预测高3.44、比率0.9822且标准差0.0067，中长期价预测高1.95；日前价MAE92.45而块残差-89.58/-22.17/+61.65/-22.80，正负相抵。一天不能确认日前误差迁移强度；保留部署负荷和中长期校准，日前块/块内系数由0.70/0.15收为0.40/0.05。',
    edits=[('0.70 * db + 0.15 * (r[:, :, 2] - db)', '0.40 * db + 0.05 * (r[:, :, 2] - db)')])

record(BRANCH, WEEK, 9,
    'Kov：009单日两类价格MAE0.88和4.56，价差方向全对；负荷块实际减预测-0.43/+0.13/+5.50/+0.19，主要偏差集中第三块。仅一天不推断跨日时段规律；部署策略负荷校准由10%小时比率改为25%块比率加5%块内残差，比率截于0.85—1.15，保留80%原预测。',
    edits=[('x[:, :, 0] *= 1.0 + 0.10 * (safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0)',
            'ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.85, 1.15)\n    lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    x[:, :, 0] *= 1.0 + 0.25 * (lb - 1.0) + 0.05 * (ratio - lb)')])

record(BRANCH, WEEK, 10,
    'Kov：010单日负荷MAE25.73，比率标准差0.2490，块残差-3.94/+27.80/+12.31/-1.78；价格价差方向无错判，超额成本74905.5。不能由成本认定应整体缩量，也不能从一天确认小时冲击；部署策略保留55%块负荷修正，将15%块内负荷残差减为5%，缓和局部误差迁移。',
    edits=[('0.55 * lrb + 0.15 * (lr - lrb)', '0.55 * lrb + 0.05 * (lr - lrb)')])

record(BRANCH, WEEK, 11,
    'Kov：011单日负荷MAE19.61，末六小时实际减预测-27.94而前三块接近零；超额成本113557.5。日前价残差+106.80/-20.94/-57.95/+9.95，不能用日均掩盖正负块。仅一天，暂作收缩校准而非重复规律；从固定策略新增25%权重联合情景，负荷±45截断后60%块及5%块内修正，日前±180截断后25%块及5%块内修正。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -45.0, 45.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -180.0, 180.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.60 * lb + 0.05 * (lr - lb)
x[:, :, 2] += 0.25 * db + 0.05 * (dr - db)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 12,
    'Kov：012单日负荷实际/预测1.0797且小时标准差0.0055，四块均低估负荷12.81—15.93；日前价四块均低估28.76—31.85。日内方向一致但仅有一天，仍保留60%原预测；沿部署策略将负荷日中位校准系数0.85增至0.95，日前日中位系数0.60增至0.70，保持小幅小时修正及既有截断。',
    edits=[('0.85 * (lc - 1.0)', '0.95 * (lc - 1.0)'),
           ('0.60 * dc + 0.10 * (dr - dc)', '0.70 * dc + 0.10 * (dr - dc)')])

record(BRANCH, WEEK, 13,
    'Kov：013单日负荷MAE1.10、比率1.0010；中长期价四块残差均负，日前价MAE23.14、末块残差+9.91与前三块反向，价差符号均正确。一日材料不支持强修正；从固定策略保留负荷，只用15%权重价格联合情景，分别35%中长期块修正和25%日前块加5%块内修正。',
    body='''r = ha - hf
ltb = np.repeat(np.clip(r[:, :, 1], -12.0, 12.0).reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -80.0, 80.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.35 * ltb
x[:, :, 2] += 0.25 * db + 0.05 * (dr - db)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.85, np.full(len(hf), 0.15 / len(hf))])''')

record(BRANCH, WEEK, 14,
    'Kov：014单日负荷四块实际减预测+3.06/+3.10/+4.56/+6.34，比率1.0228；日前残差+80.77/-80.54/-19.81/+3.76，日均接近零。不能外推日际稳定性；保留部署的日中位负荷与价格收缩，仅在50%负荷日中位修正之上增加15%块偏离，表示当日观察到的幅度差异。',
    edits=[('x[:, :, 0] *= 1.0 + 0.50 * (lc - 1.0)',
            'lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    x[:, :, 0] *= 1.0 + 0.50 * (lc - 1.0) + 0.15 * (lb - lc)')])

record(BRANCH, WEEK, 15,
    'Kov：015单日负荷MAE3.12、比率0.9969，块残差+2.68/-1.23/-0.96/-3.81；日前价MAE3.53，价差符号均正确。一天中小时负荷扰动不宜无界迁移；沿部署策略将比率截于0.90—1.10，块内负荷系数0.10收至0.05，保留块校准和价格结构。',
    edits=[('ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])', 'ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.90, 1.10)'),
           ('0.35 * (load_block - 1.0) + 0.10 * (ratio - load_block)', '0.35 * (load_block - 1.0) + 0.05 * (ratio - load_block)')])

record(BRANCH, WEEK, 16,
    'Kov：016单日负荷均低估，实际/预测1.0969、比率标准差仅0.0084，四块残差+16.38/+15.34/+15.86/+19.16；日前价MAE22.41。保留既有日中位负荷校准，一天不支持细小时差异复现；将20%块偏离与5%小时偏离改为仅10%块偏离，集中表达本日近似共同比例的证据。',
    edits=[('1.00 * (center - 1.0) + 0.20 * (lb - center) + 0.05 * (ratio - lb)',
            '1.00 * (center - 1.0) + 0.10 * (lb - center)')])

record(BRANCH, WEEK, 17,
    'Kov：017单日负荷MAE20.32、比率标准差0.1872，块残差+12.74/-0.35/+15.36/+12.06；中长期价各块低估，日前价各块高估。价格块方向明确于本日但不能认作跨日持续；保留部署块级联合修正，仅将负荷块内系数0.15减至0.05，以限制高离散小时误差的迁移。',
    edits=[('0.65 * lb + 0.15 * (lr - lb)', '0.65 * lb + 0.05 * (lr - lb)')])

record(BRANCH, WEEK, 18,
    'Kov：018单日负荷MAE20.37、比率标准差0.1783，四块实际减预测+9.09/-7.24/+15.60/+7.10；超额成本36403.2，不能据此推出整体应少报。一日细时误差可迁移性不足；部署策略将负荷残差界±75收为±45，块内系数0.10降至0.05，保留55%块修正和价格结构。',
    edits=[('lr = np.clip(r[:, :, 0], -75.0, 75.0)', 'lr = np.clip(r[:, :, 0], -45.0, 45.0)'),
           ('0.55 * lrb + 0.10 * (lr - lrb)', '0.55 * lrb + 0.05 * (lr - lrb)')])

record(BRANCH, WEEK, 19,
    'Kov：019单日负荷比率1.0209，后两块实际减预测+6.09/+6.65而第二块-0.29；中长期价四块均低估，均值3.11，日前价MAE17.09。一天不支持强校准；从固定策略加入25%权重联合情景，负荷用35%块比率和5%块内比率，长协价用60%日中位残差，日前用25%截断块残差。',
    body='''r = ha - hf
ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.85, 1.15)
lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
ltc = np.median(np.clip(r[:, :, 1], -15.0, 15.0), axis=1, keepdims=True)
dr = np.clip(r[:, :, 2], -80.0, 80.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.35 * (lb - 1.0) + 0.05 * (ratio - lb)
x[:, :, 1] += 0.60 * ltc
x[:, :, 2] += 0.25 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 20,
    'Kov：020单日负荷比率1.0036、MAE4.91，四块残差绝对值不超过2.62；日前价MAE45.91，第三块残差-45.11而其余块较小。仅一天不建立固定时段偏差；部署负荷块/块内系数0.65/0.15收至0.40/0.05，日前校准从20%块加20%块内改为30%块加5%块内，偏重块证据并收缩小时扰动。',
    edits=[('0.65 * lrb + 0.15 * (lr - lrb)', '0.40 * lrb + 0.05 * (lr - lrb)'),
           ('0.20 * block + 0.20 * (r[:, :, 2] - block)', '0.30 * block + 0.05 * (r[:, :, 2] - block)')])

record(BRANCH, WEEK, 21,
    'Kov：021单日负荷MAE17.86、比率标准差0.1493，块残差+3.30/-6.82/+0.87/+13.89；价格价差符号全对，超额成本49169.3。一天不能证明小时冲击会复现；沿部署两段报价模型，将逐日负荷块内系数0.10减至0.05，中心情景负荷小时/块混合从25%/75%改为10%/90%，保留块方向和联合情景权重。',
    edits=[('0.55 * lb + 0.10 * (lr - lb)', '0.55 * lb + 0.05 * (lr - lb)'),
           ('0.25 * np.median(lr, axis=0) + 0.75 * load_block', '0.10 * np.median(lr, axis=0) + 0.90 * load_block')])

record(BRANCH, WEEK, 22,
    'Kov：022单日日前价预测偏高36.24且MAE相同，四块残差-37.33/-33.83/-35.19/-38.60；负荷MAE16.67、块残差+8.61/-2.30/+7.41/+15.20。仅一天，不推断跨日规律；保留日前日中位修正，将逐日负荷块内系数0.15收至0.05，中心情景负荷比率由逐小时中位改为六小时块中位，减弱噪声转移。',
    edits=[('0.50 * (lb - 1.0) + 0.15 * (ratio - lb)', '0.50 * (lb - 1.0) + 0.05 * (ratio - lb)'),
           ('0.4 * (np.median(ratio, axis=0) - 1.0)', '0.4 * (np.repeat(np.median(ratio.reshape(len(hf), 4, 6), axis=(0, 2)), 6) - 1.0)')])

record(BRANCH, WEEK, 23,
    'Kov：023单日负荷实际减预测均值2.69但MAE23.49，块残差-15.93/+16.49/+22.95/-12.76，平均比率1.0435受幅度与分母影响；日前价各块低估。一天不支持整体按比率上调；部署策略负荷改为±45MW截断的加性残差，取55%六小时块及5%块内偏离，保留价格及两段报价求解。',
    edits=[('ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.80, 1.30)\n    lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    x[:, :, 0] *= 1.0 + 0.55 * (lb - 1.0) + 0.15 * (ratio - lb)',
            'lr = np.clip(r[:, :, 0], -45.0, 45.0)\n    lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    x[:, :, 0] += 0.55 * lb + 0.05 * (lr - lb)')])

record(BRANCH, WEEK, 24,
    'Kov：024单日负荷四块低估3.22/3.60/3.25/3.94，比率1.0189且标准差0.0054；日前价MAE91.92、末块-50.27与前三块反向。一天不支持强迁移；从固定策略加入25%权重联合情景，负荷用50%日中位比率、中长期价40%块修正、日前价±180截断后25%块和5%块内修正。',
    body='''r = ha - hf
ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.90, 1.15)
lc = np.median(ratio, axis=1, keepdims=True)
ltb = np.repeat(np.clip(r[:, :, 1], -15.0, 15.0).reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -180.0, 180.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.50 * (lc - 1.0)
x[:, :, 1] += 0.40 * ltb
x[:, :, 2] += 0.25 * db + 0.05 * (dr - db)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 25,
    'Kov：025单日负荷比率1.0937且标准差0.0085，四块低估13.74—18.72；日前价MAE18.26、中长期价MAE1.77，价差符号全对。保留部署策略负荷日中位及价差块位置校准；一天不足确认价差离散冲击，价差偏离项系数从0.20降至0.10，位置项0.95和联合关系保留。',
    edits=[('0.95 * loc[None] + 0.20 * (se - np.median(se, axis=0)[None])',
            '0.95 * loc[None] + 0.10 * (se - np.median(se, axis=0)[None])')])

record(BRANCH, WEEK, 26,
    'Kov：026单日负荷MAE0.91、中长期价MAE1.62、日前价MAE3.47，价差符号均正确；部署模型含60%常规情景和20%完整尾部残差。仅一天无法辨认尾部必要权重；保留既有情景构造与两价格网格，将原预测/常规/尾部总权重由20%/60%/20%改为35%/55%/10%，提高对准确原预测的权重。',
    edits=[('np.r_[0.20, np.full(len(hf), 0.60 / len(hf)), np.full(len(hf), 0.20 / len(hf))]',
            'np.r_[0.35, np.full(len(hf), 0.55 / len(hf)), np.full(len(hf), 0.10 / len(hf))]')])

record(BRANCH, WEEK, 27,
    'Kov：027单日负荷预测高17.97、MAE24.41，四块实际减预测-8.35/-3.96/-32.22/-27.35，超额成本113389.8；价格价差符号全对。仅一天，不把晚间误差当固定规律；部署逐日负荷块/块内系数由0.65/0.15改为0.75/0.05，中心负荷块系数0.60改为0.70，强调本日块方向并收缩小时噪声。',
    edits=[('0.65 * smooth[:, :, 0] + 0.15 * (r[:, :, 0] - smooth[:, :, 0])',
            '0.75 * smooth[:, :, 0] + 0.05 * (r[:, :, 0] - smooth[:, :, 0])'),
           ('neutral[:, 0] += 0.60 * np.median(smooth[:, :, 0], axis=0)',
            'neutral[:, 0] += 0.70 * np.median(smooth[:, :, 0], axis=0)')])

record(BRANCH, WEEK, 28,
    'Kov：028单日中长期价四块实际减预测+2.07/+1.61/+2.06/+1.95，方向和幅度较一致；负荷比率0.9969，日前价残差正负混合且价差符号全对。仅一天不能证实跨日恒定；沿部署策略将中长期块校准输入改为等权块均值和该历史日日中位残差，以较少小时结构表达共同偏差。',
    edits=[('ltb = np.repeat(r[:, :, 1].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)',
            'ltb = 0.50 * np.repeat(r[:, :, 1].reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1) + 0.50 * np.median(r[:, :, 1], axis=1, keepdims=True)')])

record(BRANCH, WEEK, 29,
    'Kov：029单日负荷预测高1.69、MAE3.44，四块残差均小幅为负，比率0.9916；日前价MAE2.86且价差符号均正确。仅一天不支持大幅离散尾部；保留部署负荷位置校准，将比率截于0.90—1.10，并将日间小时比率偏离系数0.20减至0.10，价格网格与校准保留。',
    edits=[('ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])', 'ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.90, 1.10)'),
           ('location + 0.20 * (ratio - np.median(ratio, axis=0)[None])', 'location + 0.10 * (ratio - np.median(ratio, axis=0)[None])')])

record(BRANCH, WEEK, 30,
    'Kov：030单日中长期价四块实际减预测+1.29/+1.66/+2.52/+2.13，负荷块残差有正有负，日前价块残差也交替。仅一天不足支持复杂价格形状；沿部署负荷模型增加40%日中位中长期价残差，截于±12，仍按30%情景总权重参与，日前价保持原预测。',
    edits=[('x[:, :, 0] += 0.55 * lb + 0.10 * (lr - lb)',
            'x[:, :, 0] += 0.55 * lb + 0.10 * (lr - lb)\n    ltc = np.median(np.clip(r[:, :, 1], -12.0, 12.0), axis=1, keepdims=True)\n    x[:, :, 1] += 0.40 * ltc')])

record(BRANCH, WEEK, 31,
    'Kov：031单日负荷比率1.0003、MAE4.15，日前价MAE22.24且第二块残差-28.89为主要块偏差，价差方向全对。部署模型只有校准中心周围对称情景而无原预测锚点；一天不足确认所有校准偏移，加入25%原预测权重，将正反情景各由50%减为37.5%，保留原联合扰动与价格网格。',
    edits=[('np.maximum(np.concatenate((forward, reverse)), 0.0), np.r_[np.full(len(hf), 0.50 / len(hf)), np.full(len(hf), 0.50 / len(hf))]',
            'np.maximum(np.concatenate((current[None], forward, reverse)), 0.0), np.r_[0.25, np.full(len(hf), 0.375 / len(hf)), np.full(len(hf), 0.375 / len(hf))]')])

record(BRANCH, WEEK, 32,
    'Kov：032单日负荷预测偏差0.90、MAE4.45，块残差-2.64/-0.91/+0.83/-0.87；中长期价和日前价四块都高估，分别均值2.83和11.61。一天不支持强负荷平移；保留部署价格校准，将负荷日中位/小时偏离系数0.80/0.15减至0.35/0.05，降低接近无偏负荷上的迁移幅度。',
    edits=[('0.80 * lc + 0.15 * (r[:, :, 0] - lc)', '0.35 * lc + 0.05 * (r[:, :, 0] - lc)')])

record(BRANCH, WEEK, 33,
    'Kov：033单日负荷MAE1.31、比率0.9976且标准差0.0080；日前价四块实际减预测均正9.74—12.20。保留日前价方向性校准，但仅一天不能断言微小负荷差的可迁移性；部署负荷块位置/离散系数从0.90/0.20减至0.40/0.10，仍使用同一联合情景与两段报价。',
    edits=[('0.90 * (load_block[None] - 1.0) + 0.20 * (ratio - np.median(ratio, axis=0)[None])',
            '0.40 * (load_block[None] - 1.0) + 0.10 * (ratio - np.median(ratio, axis=0)[None])')])

record(BRANCH, WEEK, 34,
    'Kov：034单日负荷块残差-0.14/+0.68/+2.28/+4.98，均比率1.0104；日前价MAE4.56且价差方向全对。一天只支持温和块级负荷表达；沿部署策略将比率限制0.90—1.10，负荷中心的小时/块混合由20%/80%改为10%/90%，保留总校准幅度和价格结构。',
    edits=[('ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])', 'ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.90, 1.10)'),
           ('load_center = 0.20 * median + 0.80 * load_block', 'load_center = 0.10 * median + 0.90 * load_block')])

record(BRANCH, WEEK, 35,
    'Kov：035单日负荷预测高9.07、MAE18.81，四块残差-1.66/-6.08/-9.74/-18.82；日前价四块均高估35.33—41.84。仅一天不足确认日间小时偏离幅度；保留价格结构，部署常规和扩展情景负荷块系数均0.45增至0.55，离散系数分别0.40降至0.20、0.50降至0.30，增加块表达并缩小噪声。',
    edits=[('0.45 * block_center[None, :, 0] + 0.40 * (r[:, :, 0] - center[None, :, 0])',
            '0.55 * block_center[None, :, 0] + 0.20 * (r[:, :, 0] - center[None, :, 0])'),
           ('0.45 * block_center[None, :, 0] + 0.50 * (r[:, :, 0] - center[None, :, 0])',
            '0.55 * block_center[None, :, 0] + 0.30 * (r[:, :, 0] - center[None, :, 0])')])

record(BRANCH, WEEK, 36,
    'Kov：036单日负荷MAE4.23、比率1.0066，四块残差-0.16/+1.88/+3.80/-2.20；两类价格MAE2.40和5.10且价差符号全对。一日噪声不支持较强小时负荷复现；部署比率截于0.85—1.15，并将样本负荷块内系数0.20减至0.05，保留40%块校准及锚情景。',
    edits=[('ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0])', 'ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.85, 1.15)'),
           ('0.40 * (sample_load_block - 1.0) + 0.20 * (ratio - sample_load_block)',
            '0.40 * (sample_load_block - 1.0) + 0.05 * (ratio - sample_load_block)')])

record(BRANCH, WEEK, 37,
    'Kov：037单日负荷MAE1.34；中长期价四块低估1.56—2.08，日前价四块高估18.41—38.25。只有一天，保留75%原预测；从固定策略新增价格联合情景，中长期价用50%日中位，日前价±100截断后35%日中位加15%块均值，负荷保持原输入。',
    body='''r = ha - hf
ltc = np.median(np.clip(r[:, :, 1], -12.0, 12.0), axis=1, keepdims=True)
dr = np.clip(r[:, :, 2], -100.0, 100.0)
dc = np.median(dr, axis=1, keepdims=True)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.50 * ltc
x[:, :, 2] += 0.35 * dc + 0.15 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 38,
    'Kov：038单日负荷实际/预测1.0939、标准差0.0043，四块均低估14.88—18.35；日前价MAE104.14且块残差-81.87/-1.74/+61.01/-38.86混合。一天不能证明跨日稳定；从固定策略用35%权重联合情景，负荷采用85%截断日中位比率，日前价只取25%截断六小时块残差，避免把日均方向强加每小时。',
    body='''ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.80, 1.25)
lc = np.median(ratio, axis=1, keepdims=True)
dr = np.clip((ha - hf)[:, :, 2], -220.0, 220.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.85 * (lc - 1.0)
x[:, :, 2] += 0.25 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.65, np.full(len(hf), 0.35 / len(hf))])''')

record(BRANCH, WEEK, 39,
    'Kov：039单日负荷MAE0.91、比率1.0009；中长期价四块低估，日前价块残差-13.54/-7.03/+0.49/-13.06，价差方向全对。一日小偏差仅作弱校准；从固定策略增加15%权重价格联合情景，中长期价取30%块残差、日前价取25%截断块残差，负荷不改。',
    body='''r = ha - hf
ltb = np.repeat(np.clip(r[:, :, 1], -12.0, 12.0).reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -70.0, 70.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 1] += 0.30 * ltb
x[:, :, 2] += 0.25 * db
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.85, np.full(len(hf), 0.15 / len(hf))])''')

record(BRANCH, WEEK, 40,
    'Kov：040单日负荷预测高3.85且MAE同值，比率0.9803；日前价末块实际减预测+144.69，而第一块-40.74，第21小时价差方向不同。只有一天，不固定外推末块冲击；从固定策略新增25%权重联合情景，负荷取50%日中位比率，日前价截断±220后取30%块与5%块内残差，保留75%原预测。',
    body='''ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.85, 1.15)
lc = np.median(ratio, axis=1, keepdims=True)
dr = np.clip((ha - hf)[:, :, 2], -220.0, 220.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.50 * (lc - 1.0)
x[:, :, 2] += 0.30 * db + 0.05 * (dr - db)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))])''')

record(BRANCH, WEEK, 41,
    'Kov：041单日负荷预测高13.59且MAE同值，实际/预测0.9330、标准差0.0032，四块均高估；日前价MAE3.83。仅一天不认作长期偏差，但日内近共同比例比任意小时加性偏移更简洁；部署策略负荷改为95%截断日中位比率加5%块比率偏离，保留原价格情景和权重。',
    edits=[('x[:, :, 0] = current[None, :, 0] + location[None, :, 0] + 0.05 * (r[:, :, 0] - mean[None, :, 0])',
            'ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.80, 1.20)\n    lc = np.median(ratio, axis=1, keepdims=True)\n    lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)\n    x[:, :, 0] = current[None, :, 0] * (1.0 + 0.95 * (lc - 1.0) + 0.05 * (lb - lc))')])

record(BRANCH, WEEK, 42,
    'Kov：042单日负荷比率1.0075、MAE5.07，末块实际减预测+4.81，其余块接近零；中长期价四块低估2.23—2.53，日前价残差正负混合。一天只支持弱修正；从固定策略增加20%权重联合情景，负荷取25%截断块比率，中长期价取55%截断日中位残差，日前价保持预测。',
    body='''r = ha - hf
ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.85, 1.15)
lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
ltc = np.median(np.clip(r[:, :, 1], -15.0, 15.0), axis=1, keepdims=True)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.25 * (lb - 1.0)
x[:, :, 1] += 0.55 * ltc
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.80, np.full(len(hf), 0.20 / len(hf))])''')

record(BRANCH, WEEK, 43,
    'Kov：043单日负荷MAE23.87、比率标准差0.2070，日前价MAE160.37且6个小时价差符号不同，块日前残差-20.05/+5.52/+80.56/-91.02。一日不支持强方向性校准；从固定策略引入25%权重逐日联合情景，负荷±45截断后35%块加5%块内、日前±300截断后35%块加10%块内修正；允许两等量段在0/2000网格内共同决定申报和成交比例。',
    body='''r = ha - hf
lr = np.clip(r[:, :, 0], -45.0, 45.0)
lb = np.repeat(lr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip(r[:, :, 2], -300.0, 300.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] += 0.35 * lb + 0.05 * (lr - lb)
x[:, :, 2] += 0.35 * db + 0.10 * (dr - db)
return expected_two_price(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.75, np.full(len(hf), 0.25 / len(hf))], price_grid=np.array([0.0, 2000.0]))''')

record(BRANCH, WEEK, 44,
    'Kov：044单日负荷预测高14.23、MAE14.37，四块残差-14.73/-18.12/-13.06/-11.00，比率0.9294；日前价MAE143.38，块方向混合。超额成本117989.7不能独自证明整体最优报量；仅一天，采用收缩联合校准：从固定策略新增40%权重情景，负荷取85%块比率加5%块内，日前截断±260后取30%块加5%块内。',
    body='''ratio = np.clip(safe_ratio(ha[:, :, 0], hf[:, :, 0]), 0.80, 1.20)
lb = np.repeat(ratio.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
dr = np.clip((ha - hf)[:, :, 2], -260.0, 260.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 0] *= 1.0 + 0.85 * (lb - 1.0) + 0.05 * (ratio - lb)
x[:, :, 2] += 0.30 * db + 0.05 * (dr - db)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.60, np.full(len(hf), 0.40 / len(hf))])''')

record(BRANCH, WEEK, 45,
    'Kov：045单日负荷MAE4.04、中长期价MAE1.33；日前价MAE121.49但四块实际减预测均正24.85/34.34/21.19/6.12，存在4个小时价差方向不同。一日不足确认高幅度小时误差复现；从固定策略仅对日前价加入30%权重情景，残差截断±260后取35%块均值与8%块内偏离，保留70%原预测。',
    body='''dr = np.clip((ha - hf)[:, :, 2], -260.0, 260.0)
db = np.repeat(dr.reshape(len(hf), 4, 6).mean(axis=2), 6, axis=1)
x = np.broadcast_to(current, (len(hf), 24, 3)).copy()
x[:, :, 2] += 0.35 * db + 0.08 * (dr - db)
return expected_cap(current, upper, np.maximum(np.concatenate((current[None], x)), 0.0), np.r_[0.70, np.full(len(hf), 0.30 / len(hf))])''')

record(BRANCH, WEEK, 46,
    'Kov：046单日负荷偏差-0.77、MAE15.51，比率标准差0.1342，块残差+7.68/-1.09/-5.69/+2.19；日前价四块均高估。一日负荷净偏差小而离散大，不能据此确认逐时扰动；沿部署策略把负荷残差截断从±45收为±35，块内系数0.10降至0.05，保留40%块修正及价格模型。',
    edits=[('lr = np.clip(r[:, :, 0], -45.0, 45.0)', 'lr = np.clip(r[:, :, 0], -35.0, 35.0)'),
           ('0.40 * lb + 0.10 * (lr - lb)', '0.40 * lb + 0.05 * (lr - lb)')])

record(BRANCH, WEEK, 47,
    'Kov：047单日中长期价四块实际减预测+4.31/+3.59/+3.39/+2.76，负荷四块也低估；日前价MAE129.22远大于均偏差37.01。仅一天不确认跨日稳定；部署中长期块系数0.40增至0.60，日前块内系数0.10减至0.05，保留负荷与日前块修正，分别响应本日共同偏差与小时不确定性。',
    edits=[('x[:, :, 1] += 0.40 * ltb', 'x[:, :, 1] += 0.60 * ltb'),
           ('0.40 * db + 0.10 * (dr - db)', '0.40 * db + 0.05 * (dr - db)')])

record(BRANCH, WEEK, 48,
    'Kov：048单日负荷预测偏高1.29、MAE4.03，块残差+0.91/-3.12/+1.05/-3.98、比率0.9942；价差符号全对。现有全部情景都调整负荷，连20%锚情景亦然；一天不足认定这些小误差的共同迁移，恢复该锚情景负荷为原预测，使20%质量保留原负荷，其他校准不变。',
    edits=[('anchor[:, 0] *= 1.0 + 0.40 * (load_location - 1.0)', 'anchor[:, 0] = current[:, 0]')])

record(BRANCH, WEEK, 49,
    'Kov：049单日负荷比率0.9335、标准差0.0050，四块均高估；中长期价四块低估2.70—3.30，日前价MAE5.31且价差符号全对。保留部署块级校准，单日材料不足支持额外强化逐小时价差分位情景；将上下分位权重各7.5%降为2.5%，逐日联合样本总权重55%增至65%，原预测30%保留。',
    edits=[('np.r_[np.full(len(hf), 0.55 / len(hf)), 0.075, 0.075, 0.30]',
            'np.r_[np.full(len(hf), 0.65 / len(hf)), 0.025, 0.025, 0.30]')])

record(BRANCH, WEEK, 50,
    'Kov：050单日负荷MAE0.71、比率0.9997，中长期价MAE0.42；日前价MAE24.66，块残差+2.44/+13.75/-12.78/-8.14。一天不支持对准确负荷作强修正；沿部署策略将负荷40%块加10%块内校准改为仅15%块修正，保留日前分块与原预测75%权重。',
    edits=[('0.40 * lb + 0.10 * (lr - lb)', '0.15 * lb')])
