"""Week 12 with-attribution: fifty individually reasoned, frozen proposals."""
from record_fourteen_day_proposals import record

BRANCH = 'with_attribution'
WEEK = 12

record(BRANCH,WEEK,1,
    '日前离散误差主导；日前NMAE0.419、六日日均残差正负交替，固定归因336337元而负荷17704元；不能把单日方向外推。由固定重写为日前与负荷同日中心化残差情景，日前采用四分之一整体加四分之一分块收缩中心，负荷仅轻度中心，保留20%原预测权重。',body='''
n = len(hf)
shrink = n / (n + 4.0)
r = safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0
e = ha - hf
x = np.repeat(current[None], n + 1, axis=0)
lc = 0.25 * shrink * r.mean()
dc = shrink * (0.25 * e[:, :, 2].mean() + 0.25 * np.repeat(e[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))
x[1:, :, 0] = np.maximum(0.0, current[None, :, 0] * (1.0 + lc + r - r.mean(axis=0)))
x[1:, :, 2] = current[None, :, 2] + dc + e[:, :, 2] - e[:, :, 2].mean(axis=0)
return expected_cap(current, upper, x, weights=np.r_[0.20, np.full(n, 0.80 / n)])
''')

record(BRANCH,WEEK,2,
    '负荷六日均低估但幅度小；实际预测比1.003至1.019，负荷固定归因21517元、当前敏感性15631元，缺额成本15479元；六日不能保证延续。保留联合残差和日前校准，将负荷中心系数0.75提高到1.0，仍保留样本收缩及原预测权重。',
    edits=[('load_center = 0.75 * shrink', 'load_center = 1.0 * shrink')])

record(BRANCH,WEEK,3,
    '负荷持续高估且为主要贡献；六日实际预测比0.876至0.975，负荷固定归因180993元、当前敏感性114933元，日前仅1307元；日间幅度变化不证明稳定比例。保留中位数中心与残差，负荷中心系数由0.75提高至1.0以减少重复高估，其他校准不动。',
    edits=[('load_center = 0.75 * shrink', 'load_center = 1.0 * shrink')])

record(BRANCH,WEEK,4,
    '日前方向错误集中；日前NMAE0.482、六日错误小时4至11，固定归因405853元，负荷仅1273元；日均日前残差14.67、83.64、-16.69、-34.68、-5.13、-66.80不支持单向外推。由固定改为日前中心化日残差情景、温和分块中心，保留20%原预测；长期价格只弱收缩中位数修正，负荷保持输入。',body='''
n = len(hf)
shrink = n / (n + 5.0)
e = ha - hf
x = np.repeat(current[None], n + 1, axis=0)
dc = 0.5 * shrink * np.repeat(e[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6)
x[1:, :, 2] = current[None, :, 2] + dc + e[:, :, 2] - e[:, :, 2].mean(axis=0)
x[1:, :, 1] = current[None, :, 1] + 0.3 * shrink * np.median(e[:, :, 1].mean(axis=1))
return expected_cap(current, upper, x, weights=np.r_[0.20, np.full(n, 0.80 / n)])
''')

record(BRANCH,WEEK,5,
    '负荷低估叠加日前波动；六日负荷比均大于1且最高1.168，缺额成本90684元；日前NMAE0.449、固定归因184977元，负荷归因75664元。重写固定策略为同日联合负荷比和日前残差情景，负荷采用0.85倍收缩日中位数中心，日前采用半强度整体分块中心；保留20%预测锚点，六日不足以追逐末日增幅。',body='''
n = len(hf)
shrink = n / (n + 3.0)
r = safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0
e = ha - hf
x = np.repeat(current[None], n + 1, axis=0)
lc = 0.85 * shrink * np.median(r.mean(axis=1))
dc = 0.5 * shrink * (0.5 * e[:, :, 2].mean() + 0.5 * np.repeat(e[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))
x[1:, :, 0] = np.maximum(0.0, current[None, :, 0] * (1.0 + lc + r - r.mean(axis=0)))
x[1:, :, 2] = current[None, :, 2] + dc + e[:, :, 2] - e[:, :, 2].mean(axis=0)
return expected_cap(current, upper, x, weights=np.r_[0.20, np.full(n, 0.80 / n)])
''')

record(BRANCH,WEEK,6,
    '负荷偏差方向不稳定；六日实际预测比0.995至1.007，前三日与末两日方向相反，负荷当前敏感性18000元但价格贡献很小；这支持保留负荷离散情景而不加大偏置。将负荷中心强度0.5减为0.25，保留原有联合情景与权重，避免从近零净误差推断持续偏置。',
    edits=[('load_center = 0.5 * shrink', 'load_center = 0.25 * shrink')])

record(BRANCH,WEEK,7,
    '负荷高估连续且集中；六日实际预测比0.927至0.938，固定负荷归因107740元、当前57573元，远高于日前；负荷偏差重复并非单日异常。将负荷中心单独使用n/(n+2)取代n/(n+4)，保留日前收缩与同日波动，短历史仍向原预测收缩。',
    edits=[('load_center = 1.0 * shrink *', 'load_center = 1.0 * (n / (n + 2.0)) *')])

record(BRANCH,WEEK,8,
    '长期价格持续小幅高估；六日实际减预测为-2.32至-1.59，日前日均多正但末日负，当前长期敏感性-1314元不是过度校准证明。基于普通误差的六日同向证据，将长期价格中心由0.6提高至0.8倍收缩均值；负荷及日前联合离散部分保持。',
    edits=[('0.6 * shrink * residual[:, :, 1].mean()', '0.8 * shrink * residual[:, :, 1].mean()')])

record(BRANCH,WEEK,9,
    '负荷总体轻度高估但日内差异明显；四分块负荷残差-2.47、-1.80、-0.01、0.89，六日负荷比含正负，固定负荷贡献27361元、当前20380元。将全日负荷中心改为整体与六小时分块各半池化，保留0.65收缩强度；分块仅作部分修正，不把六日轮廓视为已确认规律。',
    edits=[('load_center = 0.65 * shrink * ratio.mean()', 'load_center = 0.65 * shrink * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))')])

record(BRANCH,WEEK,10,
    '日前多数日高估；六日日均实际减预测2.78、-25.69、-22.02、-18.27、-11.40、-0.02，四分块皆负，固定归因35119元、当前25054元；末日近零使持续幅度仍不确定。日前中心由0.15整体加0.35分块改为0.30整体加0.35分块，保留残差波动和原预测权重。',
    edits=[('0.15 * residual[:, :, 2].mean() + 0.35', '0.30 * residual[:, :, 2].mean() + 0.35')])

record(BRANCH,WEEK,11,
    '负荷低估重复但首日比例偏大；六日负荷比1.167、1.100、1.051、1.066、1.041、1.059，当前负荷敏感性50153元；日前当前131750元仍由原联合情景处理。负荷中心由全部均值改为日均比中位数，保持n/(n+2)收缩，避免六日中首日高比率决定中心；不据此假定未来下降。',
    edits=[('load_center = n / (n + 2.0) * ratio.mean()', 'load_center = n / (n + 2.0) * np.median(ratio.mean(axis=1))')])

record(BRANCH,WEEK,12,
    '日前低估六日同向；日均实际减预测29.68、30.08、29.81、29.69、28.23、19.59，固定日前归因13537元，当前输入敏感性-14293元不代表可达收益或校准过强。仅将日前中心改为日均残差均值与中位数各半，降低末日单点影响并保留其一半信息；维持原收缩和离散程度。',
    edits=[('n / (n + 1.0) * residual[:, :, 2].mean()', 'n / (n + 1.0) * (0.5 * residual[:, :, 2].mean() + 0.5 * np.median(residual[:, :, 2].mean(axis=1)))')])

record(BRANCH,WEEK,13,
    '长期价格六日小幅高估；实际减预测-1.32至-1.71，固定长期归因33元、当前敏感性-424元，金额小且负贡献不是过校准证据。原代码没有长期中心，增添0.75倍样本收缩长期残差均值；保持负荷与日前已有情景，有限样本不采用完整补偿。',
    edits=[('    weights = np.r_[0.25, np.full(n, 0.75 / n)]', '    outcomes[1:, :, 1] = current[None, :, 1] + 0.75 * shrink * residual[:, :, 1].mean()\n    weights = np.r_[0.25, np.full(n, 0.75 / n)]')])

record(BRANCH,WEEK,14,
    '日前误差主导但负荷有小幅重复低估；六日负荷比1.020至1.024，日前方向错3至10小时，固定日前归因211577元、负荷5764元。由固定改为同日联合残差情景，负荷全日中心用n/(n+2)收缩，日前采用轻度整体分块校准及完整中心化日波动；保留20%原预测，不将日前日均正负混合当成持续趋势。',body='''
n = len(hf)
e = ha - hf
r = safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0
x = np.repeat(current[None], n + 1, axis=0)
lc = n / (n + 2.0) * r.mean()
dc = n / (n + 5.0) * (0.2 * e[:, :, 2].mean() + 0.3 * np.repeat(e[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))
x[1:, :, 0] = np.maximum(0.0, current[None, :, 0] * (1.0 + lc + r - r.mean(axis=0)))
x[1:, :, 2] = current[None, :, 2] + dc + e[:, :, 2] - e[:, :, 2].mean(axis=0)
return expected_cap(current, upper, x, weights=np.r_[0.20, np.full(n, 0.80 / n)])
''')

record(BRANCH,WEEK,15,
    '日前偏差微小且换向；日均残差-1.53至2.16，固定日前贡献182元、当前20元，负荷贡献25287元。保留主要负荷及长期价格离散建模，仅将日前中心系数0.5减为0.25，以弱化六日小净偏差；仍保留日前历史波动，不能据小贡献断言价格永远无关。',
    edits=[('da_center = 0.5 * shrink', 'da_center = 0.25 * shrink')])

record(BRANCH,WEEK,16,
    '负荷低估稳定且晚间绝对偏差稍大；六日负荷比1.092至1.106，四分块残差15.22、15.94、16.24、18.17；当前负荷敏感性-15175元不是反向校准依据。将负荷中心由全日均值改为整体与分块各半，保留n/(n+1)收缩和原情景权重；有限窗口只做部分时段区分。',
    edits=[('load_center = n / (n + 1.0) * ratio.mean()', 'load_center = n / (n + 1.0) * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))')])

record(BRANCH,WEEK,17,
    '日前多日高估并有分块差异；六日仅一天日均为正，四分块23.79、-9.62、-78.00、-50.94，固定日前归因348231元、当前204949元。日前中心由0.5倍纯分块改为0.20整体加0.45分块收缩，适度增强重复负偏差并池化；负荷加性残差、长期中心均保留，幅度仍不确定。',
    edits=[('da_center = 0.5 * shrink * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6)', 'da_center = shrink * (0.20 * residual[:, :, 2].mean() + 0.45 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))')])

record(BRANCH,WEEK,18,
    '负荷离散大而加性日均偏差换向；六日-4.38、4.90、8.34、-1.54、-3.81、-0.09，负荷固定贡献84942元、当前67631元；不能把乘性比偏正直接当成稳定低估。保留加性负荷残差形状，将负荷中心强度0.65降至0.40，降低小窗口分块均值影响，日前处理不变。',
    edits=[('load_center = 0.65 * shrink', 'load_center = 0.40 * shrink')])

record(BRANCH,WEEK,19,
    '负荷连续低估并以晚间更大；六日负荷比1.019至1.028，四分块残差3.71、3.71、3.19、6.36，缺额成本20939元、负荷当前敏感性10108元。将负荷全日中心改为整体与六小时分块各半池化，保留样本收缩；日前仍按原小中心与联合波动处理，六日不能验证细小时形状。',
    edits=[('load_center = n / (n + 2.0) * ratio.mean()', 'load_center = n / (n + 2.0) * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))')])

record(BRANCH,WEEK,20,
    '负荷不确定性为主要问题；负荷NMAE0.116、日均正负交替，固定贡献122013元、当前103141元，缺额56751元与超额9703元同时出现；并无单向中心依据。保留原加性中心和同日联合残差，将原预测锚点25%降至15%、历史情景75%增至85%，增强对观测离散度的表示，六日分布仍有抽样不确定性。',
    edits=[('weights = np.r_[0.25, np.full(n, 0.75 / n)]', 'weights = np.r_[0.15, np.full(n, 0.85 / n)]')])

record(BRANCH,WEEK,21,
    '负荷六日均低估；实际预测比1.012至1.038，缺额20219元、超额122元，负荷当前敏感性13527元。将已有稳健池化负荷中心系数0.85增至1.0，保持n/(n+2)收缩、原预测权重和日前长期处理；六日只能支持有限加强，不能认定未来比例不变。',
    edits=[('load_center = 0.85 * n / (n + 2.0)', 'load_center = 1.0 * n / (n + 2.0)')])

record(BRANCH,WEEK,22,
    '日前高估幅度六日接近；日均残差-34.42至-36.41、四分块约-35至-36，固定日前贡献61174元、当前17158元；负荷偏差较波动。保留已有日前收缩中心，但将25%锚点的日前价格也作同一中心修正，避免持续方向证据被未校准锚点稀释；负荷锚点与残差权重不动，仍不采用全额校正。',
    edits=[('    weights = np.r_[0.25, np.full(n, 0.75 / n)]', '    outcomes[0, :, 2] = current[:, 2] + da_center\n    weights = np.r_[0.25, np.full(n, 0.75 / n)]')])

record(BRANCH,WEEK,23,
    '负荷末日负偏差突出；前五日日均-2.58至1.24，末日-11.42，固定负荷贡献42017元而日前170233元；没有证据认定末日会持续。负荷中心将全日和分块均值改成日层中位数池化，仍保留末日残差作为情景；日前主导不确定性的原建模不变。',
    edits=[('load_center = 0.5 * shrink * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))', 'load_center = 0.5 * shrink * (0.5 * np.median(ratio.mean(axis=1)) + 0.5 * np.repeat(np.median(ratio.reshape(n, 4, 6).mean(axis=2), axis=0), 6))')])

record(BRANCH,WEEK,24,
    '负荷六日稳定高估；日均实际减预测-11.10至-13.51，负荷固定贡献91683元、当前49558元。负荷稳健加性中心单独改用n/(n+2)收缩替代n/(n+4)，加强重复偏差处理；日前日均虽全负但波动较大，保留其原保守校准，不将归因金额解读为收益保证。',
    edits=[('load_center = 1.0 * shrink *', 'load_center = 1.0 * (n / (n + 2.0)) *')])

record(BRANCH,WEEK,25,
    '长期价格六日稳定高估且幅度小；残差-1.10至-1.48，负荷比1.090至1.096、日前日均8.27至12.11已由前版中心处理。当前三项负敏感性不证明应逆向纠偏；仅将长期中心系数0.5提高至0.75以响应独立的同向误差证据，其余点预测校准不动，短历史保留收缩。',
    edits=[('0.5 * n / (n + 4.0) * residual[:, :, 1].mean()', '0.75 * n / (n + 4.0) * residual[:, :, 1].mean()')])

record(BRANCH,WEEK,26,
    '日前日均正负混合且整体偏置弱；六日0.42、6.98、4.60、-0.62、-3.50、5.50，负荷固定贡献80660元、日前14567元，当前仍以负荷为主。日前中心由全强度shrink降至0.5倍shrink，保留其波动及负荷加性情景；减少弱偏置的影响而非依据负贡献作反向调整。',
    edits=[('da_center = shrink * residual[:, :, 2].mean()', 'da_center = 0.5 * shrink * residual[:, :, 2].mean()')])

record(BRANCH,WEEK,27,
    '负荷日均偏差前后三日换向；前三日约1MW，后三日-0.52、-1.11、-0.10，负荷固定归因19086元、当前13519元而日前小于千元。负荷中心强度0.5降为0.25，保留分块池化与全幅中心化残差；六日不足以外推方向反转，但支持减弱单一中心。',
    edits=[('load_center = 0.5 * shrink', 'load_center = 0.25 * shrink')])

record(BRANCH,WEEK,28,
    '长期价格近四日重复低估；前两日残差-0.03、0.11，后四日1.85、1.80、1.93、1.78，固定长期贡献219元、当前32元，经济影响有限。原版无长期校准，加入0.65倍收缩的全样本与最近至多三日均值各半中心，适度响应近期重复信息，仍不假定变化永久。',
    edits=[('    weights = np.r_[0.25, np.full(n, 0.75 / n)]', '    outcomes[1:, :, 1] = current[None, :, 1] + 0.65 * shrink * (0.5 * residual[:, :, 1].mean() + 0.5 * residual[-min(n, 3):, :, 1].mean())\n    weights = np.r_[0.25, np.full(n, 0.75 / n)]')])

record(BRANCH,WEEK,29,
    '负荷全日偏差小但早晚分块不同；分块残差-0.49、-0.47、0.77、1.80，负荷固定贡献15111元、当前11824元，价格贡献小。把0.25强度负荷全日中心改为整体与分块各半，保持轻度收缩及90%历史离散权重；有限样本只引入部分时段差别。',
    edits=[('load_center = 0.25 * shrink * ratio.mean()', 'load_center = 0.25 * shrink * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))')])

record(BRANCH,WEEK,30,
    '负荷低估六日重复；实际预测比1.017至1.032，缺额17317元、超额80元，负荷当前敏感性11127元。将负荷中心n/(n+2)改为n/(n+1)，保留20%原预测锚点及日前残差；日均日前换向，不随同增强其校准，六日负荷证据仍需收缩。',
    edits=[('load_center = n / (n + 2.0) * ratio.mean()', 'load_center = n / (n + 1.0) * ratio.mean()')])

record(BRANCH,WEEK,31,
    '负荷多数日轻度高估；六日比0.995、0.999、1.002、0.998、0.993、0.982，负荷固定贡献18749元、当前14335元。将负荷中心强度0.5增为0.65，保持整体分块池化及样本收缩，不照末日幅度外推；长期负敏感性不作为反向修正依据。',
    edits=[('load_center = 0.5 * shrink', 'load_center = 0.65 * shrink')])

record(BRANCH,WEEK,32,
    '日前中心不稳定而日内差异较大；日均32.85、0.74、11.34、-18.46、-9.51、-27.52，分块-0.21、53.80、-27.53、-33.09，当前日前敏感性138601元。将纯分块中位数中心改为日层整体中位数与分块中位数各半，保留0.5收缩及全幅残差，减少六日分块估计的不确定性；稳定负荷高估处理保持。',
    edits=[('da_center = 0.5 * shrink * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6)', 'da_center = 0.5 * shrink * (0.5 * np.median(residual[:, :, 2].mean(axis=1)) + 0.5 * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6))')])

record(BRANCH,WEEK,33,
    '负荷高估六日重复；实际预测比0.980至0.992，固定负荷贡献28472元、当前19533元。负荷稳健池化中心单独改用n/(n+2)收缩替代n/(n+4)，保持0.9系数及25%原预测锚点；日前仅五日负向且幅度较小，保留其原处理。',
    edits=[('load_center = 0.9 * shrink', 'load_center = 0.9 * (n / (n + 2.0))')])

record(BRANCH,WEEK,34,
    '日前近三日同向低估；日均前半-0.60、0.34、-0.95，后半19.58、19.23、14.37，当前日前敏感性1887元，远小于负荷14715元。日前中心加入最近至多三日均值与全样本均值各半，保留0.5收缩强度及原残差；只做有限响应，不将三日变化判作永久趋势。',
    edits=[('da_center = 0.5 * shrink * residual[:, :, 2].mean()', 'da_center = 0.5 * shrink * (0.5 * residual[:, :, 2].mean() + 0.5 * residual[-min(n, 3):, :, 2].mean())')])

record(BRANCH,WEEK,35,
    '日前净偏差不稳定；日均4.44、-6.97、2.76、1.43、5.22、-4.57，分块约-4、6、-4、3，固定日前贡献4829元而负荷20315元。将日前中心系数0.75降至0.40，保留原联合日残差及负荷处理；六日支持价格分散而不支持强化某个中心方向。',
    edits=[('da_center = 0.75 * shrink', 'da_center = 0.40 * shrink')])

record(BRANCH,WEEK,36,
    '负荷中心受相反单日波动影响；六日日均0.04、-0.38、0.51、-2.65、3.29、-0.08，负荷NMAE0.025、当前敏感性20171元。保留90%权重的负荷残差分布，但将中心强度0.75降至0.40，减弱小样本分块均值，价格处理不动；不把低净偏差等同于低风险。',
    edits=[('load_center = 0.75 * shrink', 'load_center = 0.40 * shrink')])

record(BRANCH,WEEK,37,
    '日前首日极端负均值突出；日均-117.73，其余-22.83至19.80，固定日前贡献331037元、当前194041元。将日前中心中全局均值部分改为日均残差中位数，保留分块中位数和全部中心化日残差；极端日仍保留在波动情景中，避免直接假定首日偏差持续。',
    edits=[('da_center = 0.35 * shrink * (0.5 * residual[:, :, 2].mean()', 'da_center = 0.35 * shrink * (0.5 * np.median(residual[:, :, 2].mean(axis=1))')])

record(BRANCH,WEEK,38,
    '日前方向多变且末日反向；六日均值-4.10、0.03、8.41、5.89、9.86、-10.96，固定日前贡献24900元、当前21606元。保留同日残差分布，将日前稳健中心系数0.5降至0.25，减少六日弱中心推断；负荷小偏差处理不变，价格方差仍有经济意义。',
    edits=[('da_center = 0.5 * shrink', 'da_center = 0.25 * shrink')])

record(BRANCH,WEEK,39,
    '日前波动大于净偏差；六日均值-8.59、5.88、2.70、1.39、-3.98、-2.95，四分块均在约±3以内，固定日前贡献12820元、负荷4087元。将日前中心强度0.5减为0.25，保留80%历史残差及轻负荷校准；有限窗口没有可靠单向价格漂移证据。',
    edits=[('da_center = 0.5 * shrink', 'da_center = 0.25 * shrink')])

record(BRANCH,WEEK,40,
    '负荷偏差总体偏正但有单日高值；六日均值0.77、3.16、0.18、0.40、-1.21、0.85，负荷固定归因21372元、当前13617元，价格贡献较小。将负荷中心改为日层中位数与分块均值各半并用0.65收缩强度，响应多数日低估且减少3.16单日影响；保留原90%残差权重，不把六日形状当成确定过程。',
    edits=[('center = 0.5 * shrink * (0.25 * ratio.mean() + 0.75 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))', 'center = 0.65 * shrink * (0.5 * np.median(ratio.mean(axis=1)) + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))')])

record(BRANCH,WEEK,41,
    '负荷末两日出现重复高估；前四日日均1.42、3.64、0.05、-0.79，末两日-14.26、-14.00，固定负荷贡献47326元、当前35970元。负荷中心改为全历史与最近至多两日均值各半，保留0.65样本收缩、原锚点和全部日残差；两日证据只支持部分近期响应，不断言新水平持续。',
    edits=[('load_center = 0.65 * shrink * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))', 'load_center = 0.65 * shrink * (0.5 * ratio.mean() + 0.5 * ratio[-min(n, 2):].mean())')])

record(BRANCH,WEEK,42,
    '负荷总体轻度低估且日均比近乎全非负；六日比约1.000至1.012，缺额14671元、超额1015元，当前负荷敏感性12702元。将稳健池化负荷中心强度0.5增到0.65，保持原残差及85%历史权重；价格偏差正负混合，不作同步加强。',
    edits=[('load_center = 0.5 * shrink', 'load_center = 0.65 * shrink')])

record(BRANCH,WEEK,43,
    '长期价格六日均低估；日均残差1.20至3.25，当前长期输入敏感性2603元；日前当前负敏感性-11864元不能说明过度校准，且日前六日仍全正。只将长期中心收缩n/(n+3)改为n/(n+2)，保留完整联合残差与负荷日前校准，有限样本仍不全额调整。',
    edits=[('n / (n + 3.0) * residual[:, :, 1].mean()', 'n / (n + 2.0) * residual[:, :, 1].mean()')])

record(BRANCH,WEEK,44,
    '负荷高估稳定且贡献主导；六日比0.908至0.922，固定归因123272元、当前49939元。保留n/(n+2)负荷中心及历史波动，把25%锚点的负荷也应用同一中心修正，减少重复高估仍残留在锚点中的影响；价格和申报上限不变，未来比例仍不确定。',
    edits=[('    weights = np.r_[0.25, np.full(n, 0.75 / n)]', '    outcomes[0, :, 0] = np.maximum(0.0, current[:, 0] * (1.0 + load_center))\n    weights = np.r_[0.25, np.full(n, 0.75 / n)]')])

record(BRANCH,WEEK,45,
    '日前近三日高估幅度扩大但变化未确认持续；前半日均-0.57、9.36、3.88，后半-73.00、-59.51、-15.14，当前日前敏感性324521元。将日前中心池化从0.25整体加0.75分块，改为0.25整体加0.25最近至多三日加0.50分块，保留0.75收缩和残差情景；仅部分吸收近期信息。',
    edits=[('da_center = 0.75 * shrink * (0.25 * residual[:, :, 2].mean() + 0.75 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))', 'da_center = 0.75 * shrink * (0.25 * residual[:, :, 2].mean() + 0.25 * residual[-min(n, 3):, :, 2].mean() + 0.50 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))')])

record(BRANCH,WEEK,46,
    '日前不确定性主导固定策略；日前NMAE0.384、方向错3至11小时，固定贡献357614元，负荷13845元；日前日均有67.52正值且四日为负。由固定重写为同日负荷和日前中心化残差情景，日前采用整体日中位数与分块均值各半轻收缩中心、负荷弱中心，保留20%原预测锚点；不把最后两日负偏差外推。',body='''
n = len(hf)
shrink = n / (n + 4.0)
r = safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0
e = ha - hf
x = np.repeat(current[None], n + 1, axis=0)
lc = 0.25 * shrink * r.mean()
dc = 0.5 * shrink * (0.5 * np.median(e[:, :, 2].mean(axis=1)) + 0.5 * np.repeat(e[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))
x[1:, :, 0] = np.maximum(0.0, current[None, :, 0] * (1.0 + lc + r - r.mean(axis=0)))
x[1:, :, 2] = current[None, :, 2] + dc + e[:, :, 2] - e[:, :, 2].mean(axis=0)
return expected_cap(current, upper, x, weights=np.r_[0.20, np.full(n, 0.80 / n)])
''')

record(BRANCH,WEEK,47,
    '负荷六日均高估但离散较大；比0.924至0.975、NMAE0.157，固定负荷归因201288元、当前110125元，价格贡献约千元。保留按分块总量比估计的中心，将25%原预测锚点负荷改为半幅中心校正；完整中心仍用于历史情景，半幅锚点兼顾重复偏差与六日幅度不确定性。',
    edits=[('    weights = np.r_[0.25, np.full(n, 0.75 / n)]', '    outcomes[0, :, 0] = np.maximum(0.0, current[:, 0] * (1.0 + 0.5 * load_center))\n    weights = np.r_[0.25, np.full(n, 0.75 / n)]')])

record(BRANCH,WEEK,48,
    '长期价格六日小幅低估；日均残差1.15至1.94，四分块均正，固定贡献37元、当前56元，影响小而方向重复。将长期中心0.65增至0.85倍样本收缩均值，其他负荷及日前情景保持；不以低归因断言无需校准，也不因六日同向完全消除收缩。',
    edits=[('0.65 * shrink * residual[:, :, 1].mean()', '0.85 * shrink * residual[:, :, 1].mean()')])

record(BRANCH,WEEK,49,
    '负荷六日持续高估但幅度有变；实际预测比0.883至0.992，固定负荷归因160212元、当前104419元；末日仍0.933，不能仅外推中间几日收敛。负荷中心系数0.75增至1.0，保留全样本与近三日各半及n/(n+2)收缩，价格小贡献处理不变。',
    edits=[('load_center = 0.75 * n / (n + 2.0)', 'load_center = 1.0 * n / (n + 2.0)')])

record(BRANCH,WEEK,50,
    '日前六日日均均非负而末日接近零；9.17、7.77、10.90、14.98、3.42、0.01，固定日前归因26326元、当前26086元。将日前日层中位数中心系数0.25提高至0.5，保留样本收缩和15%原预测锚点；不按最高日偏差全额补偿，负荷换向偏差的稳健处理保持。',
    edits=[('da_center = 0.25 * shrink', 'da_center = 0.5 * shrink')])
