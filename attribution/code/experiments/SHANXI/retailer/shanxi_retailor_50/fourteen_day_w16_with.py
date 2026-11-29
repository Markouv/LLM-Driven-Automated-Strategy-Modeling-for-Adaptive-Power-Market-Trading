"""Kov: explicit case-by-case week 16 WITH author decisions; no policy search."""
from record_fourteen_day_proposals import record

BRANCH = 'with_attribution'
WEEK = 16

def edit(sid, evidence, before, after):
    record(BRANCH, WEEK, sid, evidence, edits=[(before, after)], source_kind='previous_strategy.py')

edit(1, '日前误差按时段部分校准；六日日前实际减预测为-50.09、-0.64、-53.52、19.24、-20.54、-7.04，6小时块均值为16.79、-43.60、-66.01、17.77；固定模型日前归因333208元、当前输入敏感性221991元，说明日前输入重要而非可达收益；保留日间联合残差，只把日前块中位中心系数0.25增到0.40，日整体项仍0.25；六日不能证明该结构会持续。',
     '0.25 * np.repeat(np.median(e[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6)',
     '0.40 * np.repeat(np.median(e[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6)')
edit(2, '小幅负荷低估重复出现；六日负荷实际减预测均为正0.20至2.72，固定/当前负荷归因13680/11965元，日前平均偏差接近零；负荷中心历史收缩分母从n+2改n+1，其余联合波动不变；小样本仍保留原预测权重。', 'load_center = 1.0 * (n / (n + 2.0))', 'load_center = 1.0 * (n / (n + 1.0))')
edit(3, '负荷高估主导；负荷实际减预测六日均负-6.32至-26.19，MAE26.36，固定/当前负荷归因192145/146019元，日前归因仅135元；保留中位数中心和全幅负荷残差，把原预测权重0.25降到0.15以更充分计入已观测负偏差；不把输入反事实当作可实现收益。', 'weights = np.r_[0.25, np.full(n, 0.75 / n)]', 'weights = np.r_[0.15, np.full(n, 0.85 / n)]')
record(BRANCH, WEEK, 4, '固定策略缺少日前不确定性；日前MAE127.53且六日日均残差正负各三天，价差方向每天错5至11小时，固定日前归因424708元，负荷归因仅977元；重写为原预测加同日联合历史负荷/日前残差情景，日前中心采用收缩的6小时块中位数，避免把单一总偏差当成稳定方向；保持上限报价及原申报边界。', body='''n = len(hf)
shrink = n / (n + 4.0)
r = safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0
e = ha - hf
x = np.repeat(current[None], n + 1, axis=0)
lc = 0.35 * shrink * np.median(r.mean(axis=1))
dc = 0.40 * shrink * np.repeat(np.median(e[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6)
x[1:, :, 0] = np.maximum(0.0, current[None, :, 0] * (1.0 + lc + r - r.mean(axis=0)))
x[1:, :, 2] = current[None, :, 2] + dc + e[:, :, 2] - e[:, :, 2].mean(axis=0)
return expected_cap(current, upper, x, weights=np.r_[0.25, np.full(n, 0.75 / n)])''')
edit(5, '负荷六日持续低估；每日实际减预测5.14至17.64，缺额成本合计73567元，负荷当前输入敏感性57880元，日前也存在较大贡献；仅将负荷中位中心收缩n/(n+3)改成n/(n+1.5)，日前及联合残差保持已有设定；不外推偏差永久存在。', 'lc = shrink * (0.5 * np.median', 'lc = (n / (n + 1.5)) * (0.5 * np.median')
edit(6, '日前中心证据弱而负荷波动重要；日前每日均残差-1.38至1.58且正负交替，MAE4.11，负荷固定归因21203元远高于日前2039元；将日前6小时块均值中心系数0.25降到0.10，保留全幅联合残差及轻负荷中心；六日块均值不等于稳定偏差。', '0.25 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6)', '0.10 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6)')
edit(7, '稳定负荷高估继续进入情景；六日负荷实际减预测-10.47至-16.09，MAE13.90接近偏差13.65，当前负荷敏感性60568元；已有中心收缩较小，故将原预测质量0.25改0.15并等分0.85给历史联合情景，不再加大偏差幅度；保留对短历史的收缩。', 'weights = np.r_[0.25, np.full(n, 0.75 / n)]', 'weights = np.r_[0.15, np.full(n, 0.85 / n)]')
edit(8, '负荷高估六日一致；日负荷残差-3.20至-3.83、MAE等于偏差3.65，当前负荷敏感性17091元；负荷中心由n/(n+4)改n/(n+2)，日前和长期价中心维持原策略；日前归因很大但日偏差翻转，长期价负归因不能解释成过校准。', 'load_center = 1.0 * shrink *', 'load_center = 1.0 * (n / (n + 2.0)) *')
edit(9, '小幅负荷高估重复；负荷实际减预测六日均负-0.55至-2.36，当前负荷敏感性18460元，日前日均残差有正有负；将负荷中心幅度0.35增至0.70，其余收缩和全幅残差维持；不把六日同号视作永续规律。', 'load_center = 0.35 * shrink *', 'load_center = 0.70 * shrink *')
edit(10, '负荷离散大于方向证据；负荷MAE19.93而偏差-3.19，日残差从9.88变到-3.87并再翻转，当前负荷敏感性64260元；把负荷中心系数0.50降到0.35，同时保留全部负荷残差处理缺额和过量风险；长期价负敏感性并非降低校准的依据。', 'load_center = 0.5 * shrink *', 'load_center = 0.35 * shrink *')

edit(11, '日前单日偏差影响明显；日前日均实际减预测81.51而其余-15.24至19.22，固定日前归因255212元、当前185384元；将日前全局与6小时块中心的跨日均值改中位数，保留联合残差中的大波动；这一处理依据偏差集中而非反事实收益大小。',
 'da_center = 0.75 * n / (n + 4.0) * (0.5 * residual[:, :, 2].mean() + 0.5 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))',
 'da_center = 0.75 * n / (n + 4.0) * (0.5 * np.median(residual[:, :, 2].mean(axis=1)) + 0.5 * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6))')
edit(12, '负荷绝对低估平稳；六日负荷残差13.82至14.56，各6小时块13.39至15.35，固定负荷归因30474元而当前为负，不据此判断过校准；将负荷全局中心由比例改为MW残差均值，保持n/(n+2)及原残差情景，减少小时负荷水平对恒定误差的放大；持续性仍未知。',
 'current[:, 0] * (1.0 + n / (n + 2.0) * ratio.mean())', 'current[:, 0] + n / (n + 2.0) * residual[:, :, 0].mean()')
edit(13, '日前中心采用稳健估计；负荷前两日残差-6.54和-7.37而后四日接近零，原负荷中位校准适合保留；日前日残差-19.20至6.31，当前日前敏感性25443元；把日前均值全局/块中心改跨日中位数，残差波动维持，避免六日末端单日直接牵动方向。',
 'da_center = 0.75 * shrink * (0.3 * residual[:, :, 2].mean() + 0.7 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))',
 'da_center = 0.75 * shrink * (0.3 * np.median(residual[:, :, 2].mean(axis=1)) + 0.7 * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6))')
edit(14, '日前六日一致高估；实际减预测每日-15.15至-41.72，后三个6小时块均值约-44至-48，固定日前归因376710元、当前252661元；把日前中心全局/块系数0.2/0.3提高至0.3/0.5，保留n/(n+5)收缩和联合尾部；负荷负敏感性不作为改负荷依据。',
 '(0.2 * e[:, :, 2].mean() + 0.3 * np.repeat(e[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))', '(0.3 * e[:, :, 2].mean() + 0.5 * np.repeat(e[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))')
edit(15, '负荷中心方向不确定；负荷日残差-1.75、0.74、0.59、0.16、0.59、-1.66，偏差仅0.22但MAE3.97，固定负荷归因24173元；负荷中心额外乘0.35，完整保留负荷波动与联合价格情景；日前负归因不自动解释为过度校准。', 'load_center = shrink *', 'load_center = 0.35 * shrink *')
record(BRANCH, WEEK, 16, '稳定绝对负荷低估采用加性模型；六日负荷残差15.49至16.72，各块15.06至17.49，固定负荷归因32771元、当前负敏感性不能证明过校准；将负荷比例中心和比例扰动都改为同日MW残差，保持n/(n+0.5)、块混合权重及日前部分；避免同一绝对偏差随当日预测负荷被机械缩放。', edits=[
 ('load_center = n / (n + 0.5) * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))', 'load_center = n / (n + 0.5) * (0.5 * residual[:, :, 0].mean() + 0.5 * np.repeat(residual[:, :, 0].reshape(n, 4, 6).mean(axis=(0, 2)), 6))'),
 ('current[None, :, 0] * (1.0 + load_center + ratio - ratio.mean(axis=0))', 'current[None, :, 0] + load_center + residual[:, :, 0] - residual[:, :, 0].mean(axis=0)')])
edit(17, '日前同号偏差含一次大值；六日日前均残差均负，其中-91.76，其余-4.82至-41.67，当前日前敏感性147282元；日前全局及6小时块中心改成跨日中位数，保留负荷加性情景与完整日前残差；大偏差仍作为不确定性而非全部中心。',
 'da_center = shrink * (0.40 * residual[:, :, 2].mean() + 0.40 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))',
 'da_center = shrink * (0.40 * np.median(residual[:, :, 2].mean(axis=1)) + 0.40 * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6))')
edit(18, '负荷均值受到单日反向波动影响；负荷日残差五日负且一日9.95，MAE20.17，当前负荷敏感性109408元、真实缺额/过量成本57957/38738元；维持轻量0.20校准，把加性负荷中心的全局及块均值改跨日中位数，完整保留正负扰动，不假设单日反向永久变化。',
 'load_center = 0.20 * shrink * (0.5 * residual[:, :, 0].mean() + 0.5 * np.repeat(residual[:, :, 0].reshape(n, 4, 6).mean(axis=(0, 2)), 6))',
 'load_center = 0.20 * shrink * (0.5 * np.median(residual[:, :, 0].mean(axis=1)) + 0.5 * np.repeat(np.median(residual[:, :, 0].reshape(n, 4, 6).mean(axis=2), axis=0), 6))')
record(BRANCH, WEEK, 19, '固定策略下负荷持续小幅低估；负荷日残差0.82至4.26均正，长期价2.49至2.98均正，日前日残差有正有负且MAE18.93；固定负荷/日前归因18408/22237元；加入收缩负荷及长期价中心和成对负荷/日前残差，日前只作轻全局中心，保留20%原预测质量，不把六日归因当未来收益。', body='''n = len(hf)
e = ha - hf
x = np.repeat(current[None], n + 1, axis=0)
s = n / (n + 3.0)
lc = s * (0.5 * e[:, :, 0].mean() + 0.5 * np.repeat(e[:, :, 0].reshape(n, 4, 6).mean(axis=(0, 2)), 6))
x[1:, :, 0] = np.maximum(0.0, current[None, :, 0] + lc + e[:, :, 0] - e[:, :, 0].mean(axis=0))
x[1:, :, 1] = current[None, :, 1] + s * e[:, :, 1].mean()
x[1:, :, 2] = current[None, :, 2] + 0.25 * s * e[:, :, 2].mean() + e[:, :, 2] - e[:, :, 2].mean(axis=0)
return expected_cap(current, upper, x, weights=np.r_[0.20, np.full(n, 0.80 / n)])''')
edit(20, '负荷主要表现为离散而非整体偏差；负荷MAE22.01、偏差0.21，六日日均残差正负各三天，当前负荷敏感性124903元；负荷加性中心0.35降到0.15，保留全幅负荷扰动、联合日前误差和85%历史质量，以免全局近零时过解读四块均值；六日块形状仍不确定。', 'load_center = 0.35 * shrink *', 'load_center = 0.15 * shrink *')

edit(21, '负荷偏差以正为主但有大日波动；六日实际减预测五日正且末日15.28，负荷MAE21.57、当前敏感性94532元；原负荷全局中心已取中位数，将6小时块中心也改跨日中位数，保留n/(n+2)及完整扰动，避免末日大偏差支配块方向；不假设末日趋势持续。',
 '0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6)', '0.5 * np.repeat(np.median(ratio.reshape(n, 4, 6).mean(axis=2), axis=0), 6)')
edit(22, '日前近恒定高估；六日日均实际减预测-35.53至-37.74，四块-35.78至-36.82，固定日前归因69062元、当前10300元；日前共同中心收缩分母n+1改n+0.5，仍保持负荷情景和残差，不依据归因缩小幅度认定可达收益；短历史继续保留收缩。', 'da_center = n / (n + 1.0)', 'da_center = n / (n + 0.5)')
edit(23, '日前持续低估且负荷方向混合；日前每日残差13.81至37.48均正，负荷日残差正负各三天，当前日前敏感性11782元；只把日前中心收缩n/(n+2)改n/(n+1)，负荷弱中心与全幅残差保留；幅度波动仍由历史情景表达。', 'dc = n / (n + 2.0)', 'dc = n / (n + 1.0)')
edit(24, '日前高估以日间和晚间为主；六日五负一小正，6小时块残差8.19、-37.04、-39.75、-59.03，固定/当前日前归因362292/224876元；原负荷已用稳定加性中心，维持该设定，把日前中位中心幅度0.5提高到0.7，保留n/(n+4)收缩和尾部；不预测负偏差永久持续。', 'da_center = 0.5 * shrink *', 'da_center = 0.7 * shrink *')
edit(25, '负荷低估高度一致；六日日负荷残差15.13至16.44，MAE等于偏差15.71，固定负荷归因33755元；当前负贡献不证明中心过强，按稳定加性证据把负荷中心分母n+1改n+0.5，日前和长期价保持原设定；有限历史仍收缩。', 'load_center = n / (n + 1.0)', 'load_center = n / (n + 0.5)')
edit(26, '负荷块均值不足以证明方向；六日日负荷均残差正负各三天、总体偏差0.47而MAE23.31，块均值-7.66和7.68相抵，当前负荷敏感性121473元；负荷加性中心幅度0.65降至0.25，保留全幅成对误差处理离散风险；不删去大残差情景。', 'load_center = 0.65 * shrink *', 'load_center = 0.25 * shrink *')
edit(27, '负荷高估持续且成本贡献突出；六日实际减预测均负-4.12至-22.75，固定/当前负荷归因240940/198583元，四块也均负；负荷稳健加性中心系数0.75增到1.0，保留n/(n+3)及全幅残差，不根据长期价负归因撤销校准。', 'load_center = 0.75 * n / (n + 3.0)', 'load_center = 1.0 * n / (n + 3.0)')
edit(28, '长期价偏差稳定但负荷日前方向混合；六日长期价实际减预测1.68至1.99，MAE等于偏差1.84，当前长期价敏感性264元；去掉长期价最近三日加权，改为全部历史均值并将0.65系数改1.0，保持n/(n+4)收缩；该轻量修改依据恒定偏差而非宣称大幅收益。',
 '0.65 * shrink * (0.5 * residual[:, :, 1].mean() + 0.5 * residual[-min(n, 3):, :, 1].mean())', '1.0 * shrink * residual[:, :, 1].mean()')
edit(29, '为长期价加入轻量一致偏差；六日长期价实际减预测均正1.02至1.69，负荷正负交替且日前偏差仅0.49，固定长期价归因136元；保留已有负荷/日前情景，在长期价增加0.75乘历史收缩的全局中心，不加入未获支持的额外长期价波动；贡献虽小仍对应重复误差。',
 '    weights = np.r_[0.10, np.full(n, 0.90 / n)]', '    outcomes[1:, :, 1] = current[None, :, 1] + 0.75 * shrink * residual[:, :, 1].mean()\n    weights = np.r_[0.10, np.full(n, 0.90 / n)]')
record(BRANCH, WEEK, 30, '固定策略下负荷与长期价均持续低估；六日负荷残差1.41至5.02、长期价1.04至1.34均正，日前残差正负各三天而MAE23.02；固定归因负荷16656、长期价3234、日前19767元；新增加性负荷中心和长期价全局中心，日前用轻量6小时块中心及完整成对负荷/日前残差，保留25%原预测质量；不预设六日块结构延续。', body='''n = len(hf)
e = ha - hf
s = n / (n + 3.0)
x = np.repeat(current[None], n + 1, axis=0)
lc = s * (0.5 * e[:, :, 0].mean() + 0.5 * np.repeat(e[:, :, 0].reshape(n, 4, 6).mean(axis=(0, 2)), 6))
dc = 0.35 * s * np.repeat(np.median(e[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6)
x[1:, :, 0] = np.maximum(0.0, current[None, :, 0] + lc + e[:, :, 0] - e[:, :, 0].mean(axis=0))
x[1:, :, 1] = current[None, :, 1] + s * e[:, :, 1].mean()
x[1:, :, 2] = current[None, :, 2] + dc + e[:, :, 2] - e[:, :, 2].mean(axis=0)
return expected_cap(current, upper, x, weights=np.r_[0.25, np.full(n, 0.75 / n)])''')

edit(31, '小幅负荷高估每日重复；六日负荷实际减预测-0.05至-2.91均负、固定负荷归因28201元和当前20188元，日前日均方向混合；负荷中心系数0.35增到0.65，保留n/(n+4)收缩、原预测质量及全幅联合残差；不把负偏差当作永远存在。', 'load_center = 0.35 * shrink *', 'load_center = 0.65 * shrink *')
edit(32, '日前块方向比全局方向更有区分；日前日均正负混合，四块残差29.87、-9.75、-12.70、10.11，当前日前敏感性127335元；保持总幅度0.5及稳健估计，把日前中心全局/块比重从0.5/0.5改0.25/0.75，保留情景波动和稳定负荷中心；六日块规律尚不保证延续。',
 'da_center = 0.5 * shrink * (0.5 * np.median(residual[:, :, 2].mean(axis=1)) + 0.5 * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6))',
 'da_center = 0.5 * shrink * (0.25 * np.median(residual[:, :, 2].mean(axis=1)) + 0.75 * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6))')
edit(33, '负荷重复高估进入更多质量；负荷每日残差-0.34至-4.74均负，固定/当前负荷归因36687/26629元，日前五日均残差负而首日反向13.69；保留已有稳健中心及完整同日残差，原预测权重0.25降至0.15、历史质量增至0.85；不进一步放大中心以适应仅六日证据。', 'weights = np.r_[0.25, np.full(n, 0.75 / n)]', 'weights = np.r_[0.15, np.full(n, 0.85 / n)]')
edit(34, '负荷偏差弱于波动；负荷平均实际减预测0.14而MAE3.94，含一日-2.71与其余接近零到1.13，当前负荷敏感性15020元；负荷稳健中心系数0.5降到0.25，保留85%历史情景和所有负荷残差；不把正中位数直接当强持续偏差。', 'load_center = 0.5 * shrink *', 'load_center = 0.25 * shrink *')
record(BRANCH, WEEK, 35, '末日负荷和日前同时出现大误差；前五日负荷均残差-0.73至0.26，末日-19.89，日前末日-39.24而前五日-10.35至7.69；固定负荷/日前归因45347/48123元；加入稳健日中位中心与同日联合加性残差情景，保留末日大冲击在经验分布内但不把它等同持续水平，原预测保留30%质量。', body='''n = len(hf)
e = ha - hf
s = n / (n + 4.0)
x = np.repeat(current[None], n + 1, axis=0)
lc = 0.40 * s * np.median(e[:, :, 0].mean(axis=1))
dc = 0.40 * s * np.median(e[:, :, 2].mean(axis=1))
x[1:, :, 0] = np.maximum(0.0, current[None, :, 0] + lc + e[:, :, 0] - e[:, :, 0].mean(axis=0))
x[1:, :, 2] = current[None, :, 2] + dc + e[:, :, 2] - e[:, :, 2].mean(axis=0)
return expected_cap(current, upper, x, weights=np.r_[0.30, np.full(n, 0.70 / n)])''')
edit(36, '长期价小偏差六日同号；长期价实际减预测-0.47至-1.35均负，负荷偏差仅-0.16、日前偏差0.60，固定长期价归因53元；在现有情景中补0.8乘收缩的长期价全局校准，其余负荷日前结构不变；这是小幅输入修正而非根据低归因推断巨大收益。',
 '    weights = np.r_[0.10, np.full(n, 0.90 / n)]', '    outcomes[1:, :, 1] = current[None, :, 1] + 0.8 * shrink * residual[:, :, 1].mean()\n    weights = np.r_[0.10, np.full(n, 0.90 / n)]')
record(BRANCH, WEEK, 37, '固定策略面对稳定日前高估；日前六日日均实际减预测-20.42至-36.45，MAE33.88接近偏差31.78，固定日前归因81530元，负荷和长期价均小幅低估；构造所有情景共享的收缩日前中位中心，加同日负荷/日前残差及轻量负荷和长期价中心，不让原预测情景维持已重复出现的大日前偏差；仍保留历史收缩和20%中心情景。', body='''n = len(hf)
e = ha - hf
center = current.copy()
center[:, 0] = np.maximum(0.0, current[:, 0] + 0.5 * n / (n + 3.0) * e[:, :, 0].mean())
center[:, 1] = current[:, 1] + 0.75 * n / (n + 3.0) * e[:, :, 1].mean()
center[:, 2] = current[:, 2] + n / (n + 1.0) * np.median(e[:, :, 2].mean(axis=1))
x = np.repeat(center[None], n + 1, axis=0)
x[1:, :, 0] = np.maximum(0.0, center[None, :, 0] + e[:, :, 0] - e[:, :, 0].mean(axis=0))
x[1:, :, 2] = center[None, :, 2] + e[:, :, 2] - e[:, :, 2].mean(axis=0)
return expected_cap(current, upper, x, weights=np.r_[0.20, np.full(n, 0.80 / n)])''')
edit(38, '日前全局偏差掩盖时段差异；六日日均残差末两天转正，块均值36.12、-52.80、-85.15、5.91，固定/当前日前归因302519/232493元；日前中心由单全局混合改0.5乘收缩的25%日中位与75%块中位，保留全幅残差，不假设末两日翻转会持续。',
 'da_center = 0.25 * shrink * (0.5 * np.median(residual[:, :, 2].mean(axis=1)) + 0.5 * residual[:, :, 2].mean())',
 'da_center = 0.5 * shrink * (0.25 * np.median(residual[:, :, 2].mean(axis=1)) + 0.75 * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6))')
record(BRANCH, WEEK, 39, '固定策略缺少日前离散信息；日前MAE19.47而偏差0.72，日均实际减预测-12.28至5.65正负混合，负荷偏差近零且MAE1.03；固定日前归因12592元高于负荷5981元；新增中心化同日负荷/日前残差，不设强方向中心，仅长期价六日均正0.93至1.85采用轻量收缩校准，保留35%原预测；短样本尾部仍不确定。', body='''n = len(hf)
e = ha - hf
x = np.repeat(current[None], n + 1, axis=0)
x[1:, :, 0] = np.maximum(0.0, current[None, :, 0] + e[:, :, 0] - e[:, :, 0].mean(axis=0))
x[1:, :, 1] = current[None, :, 1] + 0.5 * n / (n + 4.0) * e[:, :, 1].mean()
x[1:, :, 2] = current[None, :, 2] + e[:, :, 2] - e[:, :, 2].mean(axis=0)
return expected_cap(current, upper, x, weights=np.r_[0.35, np.full(n, 0.65 / n)])''')
edit(40, '负荷反向单日影响块均值；负荷日均残差五日-0.54至-1.39而一天3.23，MAE5.18且当前负荷敏感性23504元；把负荷块中心由跨日均值改中位数，与已有全局中位保持一致，中心幅度与全部残差不变；不将单日反向冲击当新水平。',
 '0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6)', '0.5 * np.repeat(np.median(ratio.reshape(n, 4, 6).mean(axis=2), axis=0), 6)')

edit(41, '稳定负荷高估减少原预测质量；负荷日均实际减预测-12.87至-14.40，MAE等于偏差13.61，固定/当前负荷归因117509/50397元；维持已有中位中心强度和联合残差，把未校准原预测质量0.25降至0.10，历史质量0.90；小样本的中心收缩继续保留。', 'weights = np.r_[0.25, np.full(n, 0.75 / n)]', 'weights = np.r_[0.10, np.full(n, 0.90 / n)]')
edit(42, '日前负偏差在多数日重复；六日实际减预测五负一正，四块7.56、-10.28、-5.59、-4.68，当前日前敏感性23424元；日前中心系数0.25提高至0.50，保留n/(n+4)、日中位和块结构，负荷与残差不变；不推断长期价负归因意味着过校准。', 'dc = 0.25 * n / (n + 4.0)', 'dc = 0.50 * n / (n + 4.0)')
edit(43, '负荷低估按绝对量更平稳；日均负荷残差2.62至4.32，四块3.02至3.18几乎一致；固定负荷归因6776元而当前负敏感性不证明过校准；负荷中心由比例改为MW残差均值并保留n/(n+2)，当前日前稳定正偏差及联合扰动维持；小时绝对偏差仍有不确定性。',
 'current[:, 0] * (1.0 + n / (n + 2.0) * ratio.mean())', 'current[:, 0] + n / (n + 2.0) * residual[:, :, 0].mean()')
record(BRANCH, WEEK, 44, '稳定负荷绝对高估采用加性结构；六日负荷残差-13.44至-17.30，四块-14.54至-15.88，MAE15.24接近偏差15.18，当前负荷敏感性77493元；把负荷中心及负荷扰动从比例改MW加性，原中心情景同步改加性，保持n/(n+1)和日前稳健情景，避免高峰机械放大绝对误差；日前末两日大负偏差仍作为不确定性。', edits=[
 ('load_center = n / (n + 1.0) * ratio.mean()', 'load_center = n / (n + 1.0) * residual[:, :, 0].mean()'),
 ('current[None, :, 0] * (1.0 + load_center + ratio - load_hour_mean)', 'current[None, :, 0] + load_center + residual[:, :, 0] - residual[:, :, 0].mean(axis=0)'),
 ('current[:, 0] * (1.0 + load_center)', 'current[:, 0] + load_center')])
edit(45, '日前单日反向值影响中心；日前五日日均残差为负，一日40.02，MAE102.28，固定/当前日前归因256416/196250元；将原全历史/最近三日/块均值中心改一半日中位一半块中位，保持总0.45幅度和联合全残差，避免仅三日窗口权重暗示持续性。',
 'da_center = 0.45 * shrink * (0.25 * residual[:, :, 2].mean() + 0.25 * residual[-min(n, 3):, :, 2].mean() + 0.50 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))',
 'da_center = 0.45 * shrink * (0.5 * np.median(residual[:, :, 2].mean(axis=1)) + 0.5 * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6))')
edit(46, '日前高估六日一致；实际减预测-20.86至-37.70，MAE36.17接近偏差30.82，固定/当前日前归因94824/63775元；负荷方向混合故维持轻加性中心，只把日前中心系数0.50改0.85，保持n/(n+4)收缩、块信息和联合尾部，不外推单调趋势。', 'dc = 0.5 * shrink *', 'dc = 0.85 * shrink *')
edit(47, '日前中心不能由末两日大负值独占；六日日均残差前三正负交错、整体正负各三天，末两日-59.14和-28.73，四块1.74、-24.99、-34.98、20.18，当前日前敏感性209391元；将全局均值中心改为0.5乘n/(n+4)的一半日中位一半块中位，保留全幅波动和稳定负荷中心；当前负荷负贡献不作过校准证据。',
 'da_center = n / (n + 2.0) * residual[:, :, 2].mean()',
 'da_center = 0.5 * n / (n + 4.0) * (0.5 * np.median(residual[:, :, 2].mean(axis=1)) + 0.5 * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6))')
edit(48, '日前块中心采用跨日稳健估计；六日日前日均残差-6.24至9.81正负混合，四块10.01、5.90、-6.59、-4.34，当前日前敏感性9069元；把日前块均值改跨日块中位数，保留0.25弱中心及完整同日残差和长期价校准；不会因长期价负敏感性自动削弱重复偏差。',
 '0.5 * np.repeat(e[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6)', '0.5 * np.repeat(np.median(e[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6)')
edit(49, '负荷六日高度一致高估；日实际减预测-12.05至-13.20，MAE等于偏差12.45，固定/当前负荷归因104083/54972元；负荷中心收缩分母n+2改n+1，原预测质量、残差及日前设定维持；加强的是重复偏差中心，并不假设反事实贡献可以全部实现。', 'load_center = 1.0 * n / (n + 2.0)', 'load_center = 1.0 * n / (n + 1.0)')
edit(50, '日前全局中心补充时段差异；日均日前残差-8.49至11.48混合，四块0.68、2.07、1.98、-8.30，当前日前敏感性20143元；把原日前全局日中位中心改为一半日中位一半块中位，保持0.5幅度和收缩及全幅联合残差，以区分晚间偏差而不过度采用六日块均值。',
 'da_center = 0.5 * shrink * np.median(residual[:, :, 2].mean(axis=1))',
 'da_center = 0.5 * shrink * (0.5 * np.median(residual[:, :, 2].mean(axis=1)) + 0.5 * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6))')
