"""Kov: explicit week 10 with-attribution proposals; no strategy search."""
from record_fourteen_day_proposals import record

BRANCH = 'with_attribution'
WEEK = 10

record(BRANCH, WEEK, 1,
    '日前负残差四日、六小时块均为负；日前MAE166.61且当前输入敏感性174909元，负荷敏感性14586元；日均仍有正负变化，不假设偏差持续。将日前全局中心系数0.15提高至0.35，保留0.35块中心及联合残差，改善对六日整体高估的有限校准。归因不是可达收益。',
    edits=[('da_center = shrink * (0.15 *', 'da_center = shrink * (0.35 *')])

record(BRANCH, WEEK, 2,
    '负荷六日日均残差均正、实际预测比1.001至1.015；当前负荷输入敏感性21707元大于日前10273元，亏缺与过量成本均存在；最后一日偏差较小，保留样本收缩。负荷中心0.25提高至0.75，沿用全局和块均值各半与日残差，不把诊断金额视为收益保证。',
    edits=[('load_center = 0.25 * shrink', 'load_center = 0.75 * shrink')])

record(BRANCH, WEEK, 3,
    '负荷六日日均残差-1.70至3.80，末日3.80抬高均值，前五日正负混合；当前负荷敏感性14068元、日前6658元；不足以确立持续正偏。负荷中心由均值组合改用日均比率与每日块比率的中位数组合，仍用0.75收缩及原联合散布，使中心减少单日影响。',
    edits=[('0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6)', '0.5 * np.median(ratio.mean(axis=1)) + 0.5 * np.repeat(np.median(ratio.reshape(n, 4, 6).mean(axis=2), axis=0), 6)')])

record(BRANCH, WEEK, 4,
    '日前六小时残差块为-66.77/-28.45/10.11/52.73，日均-56.25至50.22且当前日前敏感性136979元；全局相抵不能表达时段差异，六日证据仍有限。将日前块中心系数0.20提高至0.40，保留0.15全局项、样本收缩和未缩减的残差离散。',
    edits=[('0.20 * np.repeat(residual[:, :, 2].reshape', '0.40 * np.repeat(residual[:, :, 2].reshape')])

record(BRANCH, WEEK, 5,
    '负荷每日实际预测比1.091至1.127，六日均低估，当前负荷敏感性82156元；日前敏感性164461元且日均残差混合，保留日前中位数和散布。负荷全局中心系数0.65提高至1.0，仍受样本收缩控制；此修改针对重复比例偏差而非把反事实贡献视为可达利润。',
    edits=[('load_center = 0.65 * shrink * ratio.mean()', 'load_center = 1.0 * shrink * ratio.mean()')])

record(BRANCH, WEEK, 6,
    '负荷前段日均残差-0.64/-3.30/-1.61，后段0.61/-0.13/-0.04；当前负荷敏感性29583元而日前1052元，不能由前段极值推出未来均值。负荷中心改用每日比率均值的中位数，保留0.5收缩及完整负荷残差，降低一次较大负偏对位置估计的影响。',
    edits=[('load_center = 0.5 * shrink * ratio.mean()', 'load_center = 0.5 * shrink * np.median(ratio.mean(axis=1))')])

record(BRANCH, WEEK, 7,
    '负荷六日实际预测比0.921至0.936，日均残差全部负；当前负荷敏感性109737元且已发生过量成本41131元，日前敏感性15447元。负荷中心0.5提高至1.0，保留全局/块各半及样本收缩，不假定负偏将永久持续。',
    edits=[('load_center = 0.5 * shrink', 'load_center = 1.0 * shrink')])

record(BRANCH, WEEK, 8,
    '负荷块残差-2.47/-1.20/0.62/0.71，全局偏差较小而当前负荷敏感性23913元；日前敏感性8392元，长期价偏差已在代码校准。将负荷纯全局0.25中心改为0.5收缩下30%全局和70%块均值，表达日内异号，保留散布以承认六日估计不稳。',
    edits=[('load_center = 0.25 * shrink * ratio.mean()', 'load_center = 0.5 * shrink * (0.3 * ratio.mean() + 0.7 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))')])

record(BRANCH, WEEK, 9,
    '负荷日均六日中五日为负且四块均负，偏差绝对值小于MAE4.03；当前负荷敏感性22421元、日前11343元，真实过量成本8424元。负荷全局中心0.25提高至0.65，同时保留收缩和离散，有限响应重复负偏；不根据负长期价贡献推断过度校准。',
    edits=[('load_center = 0.25 * shrink * ratio.mean()', 'load_center = 0.65 * shrink * ratio.mean()')])

record(BRANCH, WEEK, 10,
    '日前日均残差-5.25至7.03接近抵消，块残差7.71/-12.59/2.45/-0.97，当前日前敏感性9148元；负荷最近三日为负但全窗混合。日前纯全局0.65中心改为0.15全局加0.35块均值，保留残差、负荷和长期价代码，避免全局抵消吞掉时段信息；六日块规律仍仅有限证据。',
    edits=[('da_center = 0.65 * shrink * residual[:, :, 2].mean()', 'da_center = shrink * (0.15 * residual[:, :, 2].mean() + 0.35 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))')])

record(BRANCH, WEEK, 11,
    '六日日前日均残差五正一负、四块均正，MAE142.58且固定/当前日前敏感性198162元；负荷比1.020至1.025重复低估。由固定改为含20%原预测和80%历史联合残差的情景：负荷全局比率按n/(n+2)收缩，日前全局及块各半再按0.75*n/(n+4)收缩；保留正负尾部，不推断高误差会持续或将归因当作可达利润。',
    body='''
n = len(hf)
residual = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0
outcomes = np.repeat(current[None], n + 1, axis=0)
load_center = n / (n + 2.0) * ratio.mean()
da_center = 0.75 * n / (n + 4.0) * (0.5 * residual[:, :, 2].mean() + 0.5 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))
outcomes[1:, :, 0] = np.maximum(0.0, current[None, :, 0] * (1.0 + load_center + ratio - ratio.mean(axis=0)))
outcomes[1:, :, 2] = current[None, :, 2] + da_center + residual[:, :, 2] - residual[:, :, 2].mean(axis=0)
weights = np.r_[0.20, np.full(n, 0.80 / n)]
return expected_cap(current, upper, outcomes, weights=weights)
''')

record(BRANCH, WEEK, 12,
    '日前六日日均实际减预测28.29至31.28、负荷比1.003至1.006；固定日前贡献10463元而当前输入贡献-7762元，负贡献不能证明过度校准。保留有重复事实支持的正向中心，把单一校准点扩展为以该点为中心的等权联合负荷比率/日前残差情景，承认小时散布；不据负贡献撤销校准。',
    edits=[('return expected_cap(current, upper, adjusted[None])', 'outcomes = np.repeat(adjusted[None], n, axis=0)\n    outcomes[:, :, 0] = np.maximum(0.0, adjusted[None, :, 0] + current[None, :, 0] * (ratio - ratio.mean(axis=0)))\n    outcomes[:, :, 2] = adjusted[None, :, 2] + residual[:, :, 2] - residual[:, :, 2].mean(axis=0)\n    return expected_cap(current, upper, outcomes)')])

record(BRANCH, WEEK, 13,
    '负荷六日日均残差全部正，但块均值-0.11/2.73/2.14/-0.48分化；当前负荷敏感性16091元，日前11157元。将原0.65全局负荷中心改为同强度下40%全局与60%块中心，保留现有残差情景和日前校准，不把六日块差异当作确定趋势。',
    edits=[('load_center = 0.65 * shrink * ratio.mean()', 'load_center = 0.65 * shrink * (0.4 * ratio.mean() + 0.6 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))')])

record(BRANCH, WEEK, 14,
    '负荷后四日日均残差3.32至4.37，首两日0.63/-2.27，四块均正；当前负荷敏感性22406元、日前64266元。将负荷全局中心系数0.25提高至0.75以回应多数日低估，仍使用全窗收缩而不外推最后几日；日前高离散与原稳健中心保持。',
    edits=[('load_center = 0.25 * shrink * ratio.mean()', 'load_center = 0.75 * shrink * ratio.mean()')])

record(BRANCH, WEEK, 15,
    '负荷六日五日正偏，四块1.04/-0.73/1.03/2.27；当前负荷敏感性15919元与日前19873元均存在，长期价仅86元。负荷全局中心改成全局/块各半，保持原总收缩强度和三变量联合离散，有限表达块差异；不根据六日均值外推确定走势。',
    edits=[('load_center = shrink * ratio.mean()', 'load_center = shrink * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))')])

record(BRANCH, WEEK, 16,
    '负荷日均实际减预测14.70至18.25且实际预测比1.090至1.111，亏缺成本9058元、过量为零；当前负荷敏感性18507元。负荷校准收缩分母n+2改n+1，对重复同向偏差更充分校准，保留15%原预测和离散；不假设偏差永久不变。',
    edits=[('load_center = n / (n + 2.0)', 'load_center = n / (n + 1.0)')])

record(BRANCH, WEEK, 17,
    '长期价实际减预测六日日均2.76至3.22稳定为正，现策略未校准；当前长期价输入贡献-819元并不能证明该真实偏差应忽略。补入0.75收缩的全局长期价中心；保留负荷/日前宽离散以回应其93271/156633元输入敏感性，不因金额小而声称保证增益。',
    edits=[('weights = np.r_[0.25, np.full(n, 0.75 / n)]', 'outcomes[1:, :, 1] = current[None, :, 1] + 0.75 * shrink * residual[:, :, 1].mean()\n    weights = np.r_[0.25, np.full(n, 0.75 / n)]')])

record(BRANCH, WEEK, 18,
    '负荷六日日均残差全部负(-11.58至-3.49)，实际预测比接近1而绝对MAE19.30，当前负荷敏感性142255元和过量成本46399元；比例均值可能淡化绝对偏差。负荷情景改为加性残差，中心0.65收缩下全局/块各半，保留逐日联合波动与原日前处理；绝对误差的可迁移性仍不确定。',
    edits=[('load_center = 0.5 * shrink * (0.25 * ratio.mean() + 0.75 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))', 'load_center = 0.65 * shrink * (0.5 * residual[:, :, 0].mean() + 0.5 * np.repeat(residual[:, :, 0].reshape(n, 4, 6).mean(axis=(0, 2)), 6))'),
           ('current[None, :, 0] * (1.0 + load_center + ratio - load_hour_mean)', 'current[None, :, 0] + load_center + residual[:, :, 0] - residual[:, :, 0].mean(axis=0)')])

record(BRANCH, WEEK, 19,
    '负荷六日日均残差2.53至4.43、实际预测比1.015至1.026均正，亏缺成本5708元；当前负荷敏感性11176元，日前14975元但日前日均误差混合。负荷中心单独改用n/(n+2)收缩替代n/(n+4)，保留日前及散布，不外推负荷偏差递增。',
    edits=[('load_center = shrink * ratio.mean()', 'load_center = n / (n + 2.0) * ratio.mean()')])

record(BRANCH, WEEK, 20,
    '负荷日均残差五负一正且末日-16.24，四块-6.50/0.97/0.49/-15.63，比例均值有数日符号不同；当前负荷敏感性67382元、过量成本52268元。负荷改加性联合残差和0.65收缩的25%全局/75%块中心，表达晚段高估而不追逐末日；日前保留原校准。',
    edits=[('load_center = 0.25 * shrink * ratio.mean()', 'load_center = 0.65 * shrink * (0.25 * residual[:, :, 0].mean() + 0.75 * np.repeat(residual[:, :, 0].reshape(n, 4, 6).mean(axis=(0, 2)), 6))'),
           ('current[None, :, 0] * (1.0 + load_center + ratio - load_hour_mean)', 'current[None, :, 0] + load_center + residual[:, :, 0] - residual[:, :, 0].mean(axis=0)')])

record(BRANCH, WEEK, 21,
    '长期价六日日均实际减预测1.15至1.68，四块均正而现代码未校准；负荷/日前当前敏感性18593/18840元，长期价-140元不能证明过度校准。补入0.65收缩的长期价全局中心，保留现有负荷稳健中心及日前散布；此为重复偏差的有限修正，不是归因收益兑现。',
    edits=[('weights = np.r_[0.25, np.full(n, 0.75 / n)]', 'outcomes[1:, :, 1] = current[None, :, 1] + 0.65 * shrink * residual[:, :, 1].mean()\n    weights = np.r_[0.25, np.full(n, 0.75 / n)]')])

record(BRANCH, WEEK, 22,
    '日前六日日均残差-37.93至-35.09、四块-35.96至-37.22，高估高度一致；固定日前贡献41702元，当前19346元。将0.75弱收缩的块/全局日前中心改为n/(n+1)全局中心，优先估计一致位移；负荷MAE18.98且日均正负混合，保留其原有散布，不推断未来稳定。',
    edits=[('da_center = 0.75 * shrink * (0.5 * residual[:, :, 2].mean() + 0.5 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))', 'da_center = n / (n + 1.0) * residual[:, :, 2].mean()')])

record(BRANCH, WEEK, 23,
    '日前六日日均残差三正三负但正日较大，块残差42.28/-1.19/58.02/0.05；当前日前敏感性173641元远超负荷24368元。日前中心总强度仍0.5收缩，块/全局配比由各半改75%/25%，保留原每日残差尾部，以有限表达时段差异而非断言正偏持续。',
    edits=[('0.5 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6) + 0.5 * residual[:, :, 2].mean()', '0.75 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6) + 0.25 * residual[:, :, 2].mean()')])

record(BRANCH, WEEK, 24,
    '负荷六日日均残差-24.96至-11.02全部负且四块均负，当前负荷敏感性153402元，过量成本74017元；日前敏感性97573元但日均正负混合。负荷加性中位数中心系数0.6改1.0，保留收缩与联合尾部，避免让首日极值主导均值；不把反事实贡献看成可达收益。',
    edits=[('load_center = 0.6 * shrink', 'load_center = 1.0 * shrink')])

record(BRANCH, WEEK, 25,
    '负荷日均残差14.58至15.65、实际预测比1.090至1.095非常一致；固定负荷贡献24859元但当前-29266元不证明过度校准。负荷中心取消最近三日额外权重并改n/(n+1)全窗比率均值，使重复偏差获得更充分且稳定估计；保留长期/日前处理，不根据负贡献反向修正。',
    edits=[('load_center = n / (n + 2.0) * (0.5 * ratio.mean() + 0.5 * ratio[-min(n, 3):].mean())', 'load_center = n / (n + 1.0) * ratio.mean()')])

record(BRANCH, WEEK, 26,
    '负荷日均残差-7.46至11.48而六日平均比率都大于1，块绝对残差7.09/4.45/-5.78/-4.13；当前负荷敏感性67972元远高于日前5534元。负荷由乘性比率情景改加性残差情景，0.65收缩下全局/块各半，避免比率中心掩盖晚段负偏；保留散布和长期价校准，承认六日样本不稳。',
    edits=[('load_center = 0.65 * shrink * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))', 'load_center = 0.65 * shrink * (0.5 * residual[:, :, 0].mean() + 0.5 * np.repeat(residual[:, :, 0].reshape(n, 4, 6).mean(axis=(0, 2)), 6))'),
           ('current[None, :, 0] * (1.0 + load_center + ratio - load_hour_mean)', 'current[None, :, 0] + load_center + residual[:, :, 0] - residual[:, :, 0].mean(axis=0)')])

record(BRANCH, WEEK, 27,
    '负荷块残差-0.85/-1.20/-2.08/2.08相互抵消，当前负荷敏感性23997元远高于日前1603元；日均最近两日负偏但不外推趋势。负荷纯全局0.25中心改为0.5收缩下30%全局/70%块均值，保留三变量联合残差，有限响应日内异号。',
    edits=[('load_center = 0.25 * shrink * ratio.mean()', 'load_center = 0.5 * shrink * (0.3 * ratio.mean() + 0.7 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))')])

record(BRANCH, WEEK, 28,
    '日前六日五日日均为负，-5.17至0.23；当前日前敏感性20063元与负荷19305元接近，负荷日均混合。日前全局中心系数0.25提高至0.6，保留n/(n+4)收缩和离散，以有限响应重复小幅高估，不把六日弱偏差当作持续事实。',
    edits=[('da_center = 0.25 * shrink * residual[:, :, 2].mean()', 'da_center = 0.6 * shrink * residual[:, :, 2].mean()')])

record(BRANCH, WEEK, 29,
    '负荷六日日均残差-2.52/8.33/6.57/7.39/-1.71/-1.02，中间三日正偏而两端负；当前负荷敏感性13581元，日前仅918元。负荷位置中心系数0.5降0.25，保留90%历史情景及未缩减离散，使强正负日继续进入建模而少把混合历史当作固定正偏。',
    edits=[('load_center = 0.5 * shrink * ratio.mean()', 'load_center = 0.25 * shrink * ratio.mean()')])

record(BRANCH, WEEK, 30,
    '现代码为固定；负荷六日日均残差2.34至4.55全正、比率1.016至1.027，当前负荷敏感性15516元且亏缺/过量成本均出现；日前敏感性9975元、块残差-2.53至5.70。引入20%原预测与80%联合残差情景，负荷全局比率按n/(n+2)校准，日前仅0.25收缩块中心，承认六日离散并不代表未来分布。',
    body='''
n = len(hf)
residual = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0
outcomes = np.repeat(current[None], n + 1, axis=0)
load_center = n / (n + 2.0) * ratio.mean()
da_center = 0.25 * n / (n + 4.0) * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6)
outcomes[1:, :, 0] = np.maximum(0.0, current[None, :, 0] * (1.0 + load_center + ratio - ratio.mean(axis=0)))
outcomes[1:, :, 2] = current[None, :, 2] + da_center + residual[:, :, 2] - residual[:, :, 2].mean(axis=0)
weights = np.r_[0.20, np.full(n, 0.80 / n)]
return expected_cap(current, upper, outcomes, weights=weights)
''')

record(BRANCH, WEEK, 31,
    '长期价日均残差接近零但MAE1.79，当前输入敏感性2027元主要集中一日；负荷与日前敏感性20956/17328元。在已有联合情景中加入去小时均值的长期价残差，不添加长期价方向中心，以表达离散和同日关系；一次高贡献不足以支持持续偏差。',
    edits=[('weights = np.r_[0.25, np.full(n, 0.75 / n)]', 'outcomes[1:, :, 1] = current[None, :, 1] + residual[:, :, 1] - residual[:, :, 1].mean(axis=0)\n    weights = np.r_[0.25, np.full(n, 0.75 / n)]')])

record(BRANCH, WEEK, 32,
    '负荷六日日均残差-3.21至-2.52、比率0.983至0.986重复稳定，过量成本6093元；当前负荷敏感性16506元，日前171749元且日均-56.15至56.22反转。负荷中心由0.75*n/(n+3)及近三日混合改n/(n+1)全窗均值，优先校准已重复的负偏，保留日前稳健中心和宽离散。',
    edits=[('load_center = 0.75 * n / (n + 3.0) * (0.5 * ratio.mean() + 0.5 * ratio[-min(n, 3):].mean())', 'load_center = n / (n + 1.0) * ratio.mean()')])

record(BRANCH, WEEK, 33,
    '负荷六日日均残差全部负(-5.65至-2.30)，后段绝对偏差较小，四块仍负；当前负荷敏感性35763元、过量成本14883元。负荷稳健中心系数0.7提高至0.9，保留n/(n+4)收缩及中位数/块结构，不外推负偏扩大或消失。',
    edits=[('load_center = 0.7 * shrink', 'load_center = 0.9 * shrink')])

record(BRANCH, WEEK, 34,
    '负荷日均残差1.29/1.99/-1.62/1.45/0.19/-0.06存在反向日，当前负荷敏感性22456元而日前325元；全局已用中位数。将负荷块中心也改为每日块均值的中位数，保留0.5收缩与原离散，减少单日对局部位置的影响；不以六日小偏差推断持久性。',
    edits=[('np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6)', 'np.repeat(np.median(ratio.reshape(n, 4, 6).mean(axis=2), axis=0), 6)')])

record(BRANCH, WEEK, 35,
    '日前六日日均残差正负交替，块残差4.89/-0.12/-2.74/-9.52；当前日前敏感性16680元，负荷22943元。日前中心总强度仍0.75收缩，将全局/块配比各半改25%/75%，避免统一位移覆盖早晚异号，保留三变量联合残差以承认时段估计噪声。',
    edits=[('da_center = 0.75 * shrink * (0.5 * residual[:, :, 2].mean() + 0.5 * np.repeat', 'da_center = 0.75 * shrink * (0.25 * residual[:, :, 2].mean() + 0.75 * np.repeat')])

record(BRANCH, WEEK, 36,
    '负荷块残差0.85/-0.54/0.49/-2.11，日均混合而末块负偏较明显；当前负荷敏感性18935元远高于日前882元。负荷块/全局中心总系数0.5提高至0.75，仍保留n/(n+4)收缩和90%历史离散；这是对块形状的有限修正，不假定重复到未来。',
    edits=[('load_center = 0.5 * shrink', 'load_center = 0.75 * shrink')])

record(BRANCH, WEEK, 37,
    '日前日均残差-58.36至80.04，均值-3.22远小于MAE133.82，当前日前敏感性163813元；方向证据弱且负荷也近零均值。将日前中心强度0.65降0.35，原日内/跨日联合离散完整保留，使大幅不确定性优先于不稳定位置；并非由归因负值推断过校准。',
    edits=[('da_center = 0.65 * shrink', 'da_center = 0.35 * shrink')])

record(BRANCH, WEEK, 38,
    '负荷日均残差-0.57/0.38/-3.07/-0.67/1.17/0.14，第三日较负而整体接近零；当前负荷与日前敏感性18509/18035元。负荷0.25收缩中心改为每日比率均值的中位数，保留第三日残差在散布中，以减少单日对位置的支配；无证据断言负偏持续。',
    edits=[('load_center = 0.25 * shrink * ratio.mean()', 'load_center = 0.25 * shrink * np.median(ratio.mean(axis=1))')])

record(BRANCH, WEEK, 39,
    '日前首日日均残差6.10，随后五日-1.71至1.21，MAE22.17且当前日前敏感性9982元；负荷敏感性5221元。日前中心的全局均值部分改日均残差中位数，保留块均值、0.5总收缩和完整残差，降低首日对全局位移影响，不删掉该日风险情景。',
    edits=[('da_center = 0.5 * shrink * (0.5 * residual[:, :, 2].mean()', 'da_center = 0.5 * shrink * (0.5 * np.median(residual[:, :, 2].mean(axis=1))')])

record(BRANCH, WEEK, 40,
    '当前仅负荷情景，负荷输入敏感性14228元、日前1190元；日前MAE4.15、日均-1.02至1.69，块残差-1.01/0.30/1.11/1.42。补入同日日前去小时均值残差及0.25收缩块中心，保留负荷代码，使价差不确定性与负荷共同进入；弱偏差不作持续性假设。',
    edits=[('weights = np.r_[0.10, np.full(n, 0.90 / n)]', 'residual = ha - hf\n    da_center = 0.25 * shrink * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6)\n    outcomes[1:, :, 2] = current[None, :, 2] + da_center + residual[:, :, 2] - residual[:, :, 2].mean(axis=0)\n    weights = np.r_[0.10, np.full(n, 0.90 / n)]')])

record(BRANCH, WEEK, 41,
    '长期价六日日均实际减预测1.23至2.08、四块均正，现代码仍用原预测；当前长期价贡献-1788元不能证明存在过度校准，负荷/日前敏感性16833/19029元。加入0.75收缩的长期价全局中心，其他联合情景不改，以重复观测修正价格位置而不承诺兑现归因金额。',
    edits=[('weights = np.r_[0.25, np.full(n, 0.75 / n)]', 'outcomes[1:, :, 1] = current[None, :, 1] + 0.75 * shrink * residual[:, :, 1].mean()\n    weights = np.r_[0.25, np.full(n, 0.75 / n)]')])

record(BRANCH, WEEK, 42,
    '负荷日均残差第四日5.22突出，其他五日-2.41至1.53；当前负荷敏感性23623元、日前10360元。负荷全局及块中心改用每日均值的中位数，仍维持0.5收缩和85%历史残差，减少单日对中心的影响而保留其尾部情景；不推断高偏日会重复。',
    edits=[('load_center = 0.5 * shrink * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))', 'load_center = 0.5 * shrink * (0.5 * np.median(ratio.mean(axis=1)) + 0.5 * np.repeat(np.median(ratio.reshape(n, 4, 6).mean(axis=2), axis=0), 6))')])

record(BRANCH, WEEK, 43,
    '负荷日均残差2.95至3.45、日前33.04至34.93均正，长期价1.60至2.78也正；当前负荷/日前负贡献-17176/-8006元是带既有校准的输入敏感性，不是过度校准证据。保留三个正向中心，把单点扩为等权、逐日配对的三变量去小时均值残差情景，表达中心外不确定性，负荷按比率扰动且截断非负。',
    edits=[('return expected_cap(current, upper, adjusted[None])', 'outcomes = np.repeat(adjusted[None], n, axis=0)\n    outcomes[:, :, 0] = np.maximum(0.0, adjusted[None, :, 0] + current[None, :, 0] * (ratio - ratio.mean(axis=0)))\n    outcomes[:, :, 1:] = adjusted[None, :, 1:] + residual[:, :, 1:] - residual[:, :, 1:].mean(axis=0)\n    return expected_cap(current, upper, outcomes)')])

record(BRANCH, WEEK, 44,
    '负荷六日日均残差-15.92至-12.23全负、比率0.918至0.939；当前负荷敏感性128204元，过量成本64050元，而日前13373元。负荷中心从0.5*n/(n+4)改n/(n+2)全局比率估计，保留离散、原预测情景及长期价处理；后段偏差缩小不作未来外推。',
    edits=[('load_center = 0.5 * shrink * ratio.mean()', 'load_center = n / (n + 2.0) * ratio.mean()')])

record(BRANCH, WEEK, 45,
    '日前块残差-58.75/35.52/-44.48/40.82，日均-63.08至43.99且全局接近抵消；当前日前敏感性153570元远超负荷19784元。日前中心总系数0.5提高至0.75，保留25%全局/75%块结构与n/(n+4)收缩以及全散布；只有限响应时段差异，不认定其必然持续。',
    edits=[('da_center = 0.5 * shrink', 'da_center = 0.75 * shrink')])

record(BRANCH, WEEK, 46,
    '日前日均残差19.31/-21.98/-0.23/10.54/6.57/-51.31，末日较负影响全局均值；当前日前敏感性151621元而负荷19568元。日前中心的全局部分改每日残差均值的中位数，保留既有块中位数、0.5总收缩和每一天的完整尾部，避免将末日误差直接当作稳定位置。',
    edits=[('da_center = 0.5 * shrink * (0.5 * residual[:, :, 2].mean()', 'da_center = 0.5 * shrink * (0.5 * np.median(residual[:, :, 2].mean(axis=1))')])

record(BRANCH, WEEK, 47,
    '负荷仍是主要敏感项115823元且已有按块总量比率校准；日前日均实际减预测9.11至11.32重复为正，固定/当前日前贡献4436/4272元。将日前中心0.65*n/(n+4)改n/(n+2)全局均值，保留负荷宽离散和原约束；小贡献仍支持纠正稳定输入偏差，但不保证收益提高。',
    edits=[('da_center = 0.65 * shrink * residual[:, :, 2].mean()', 'da_center = n / (n + 2.0) * residual[:, :, 2].mean()')])

record(BRANCH, WEEK, 48,
    '负荷日均残差正负混合，四块0.20/-0.09/-1.88/0.11，当前负荷敏感性16836元、日前11230元；近三日并未同向。负荷中心的近三日均值项换成全窗六小时块均值，保持0.5总收缩和全局各半，响应日内位置而不额外偏重末段；长期价已有校准保留。',
    edits=[('load_center = 0.5 * shrink * (0.5 * ratio.mean() + 0.5 * ratio[-min(n, 3):].mean())', 'load_center = 0.5 * shrink * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))')])

record(BRANCH, WEEK, 49,
    '负荷前两日日均约零，后四日-2.64/-4.89/-6.61/-14.91，当前负荷敏感性60207元且过量成本44663元；可见近期负偏但不能证明继续恶化。负荷中心改0.75*n/(n+2)下全窗/最近至多三日比率均值各半，有限响应近况并保留全窗离散，不作线性趋势外推。',
    edits=[('load_center = 0.25 * shrink * ratio.mean()', 'load_center = 0.75 * n / (n + 2.0) * (0.5 * ratio.mean() + 0.5 * ratio[-min(n, 3):].mean())')])

record(BRANCH, WEEK, 50,
    '日前首日日均残差14.75，随后3.04/1.99/-2.39/-2.84/-3.06，当前日前敏感性25206元；负荷敏感性29262元集中第二日且原有稳健中心。日前全局中心改日均残差中位数，保留0.25收缩与全部残差，使首日正偏不支配位置，也不将末三日负偏外推。',
    edits=[('da_center = 0.25 * shrink * residual[:, :, 2].mean()', 'da_center = 0.25 * shrink * np.median(residual[:, :, 2].mean(axis=1))')])
