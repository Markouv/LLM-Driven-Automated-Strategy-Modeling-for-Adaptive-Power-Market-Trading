"""Kov: week 6 WITH; explicit per-case edits, no strategy search or replay."""
from record_fourteen_day_proposals import record

CASES = [
(1, '001：日前误差MAE96.57、固定归因145562元，37小时价差方向错误，当前输入敏感性122849元；日均残差正负交替且末两日偏负，不能把六日均值当持续偏差；将原始预测锚权重0.25降为0.15、联合残差情景权重升至0.85，保留原有收缩均值和联合波动。', [('np.r_[0.25, np.full(n, 0.75 / n)]','np.r_[0.15, np.full(n, 0.85 / n)]')]),
(2, '002：负荷总体偏差仅0.261MW，但午后实际/预测偏离均值约−0.85%，其余三个时段为正；固定负荷归因18987元、当前敏感性11345元；六日不足以确认逐时模式，将原0.25收缩全局负荷中心改为全局与六小时块各半，保留残差分散。', [('load_center = 0.25 * shrink * ratio.mean()', 'load_center = 0.25 * shrink * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))')]),
(3, '003：日前凌晨块五日为正、午后块五日为负，块均值7.35与−11.43；固定日前归因19081元、当前敏感性15440元；强化已有六小时块中心系数0.25至0.5，仍按历史量收缩且保留逐日波动，不认定该格局持续。', [('da_center = 0.25 * shrink', 'da_center = 0.5 * shrink')]),
(4, '004：负荷六日日均残差均为正0.46至1.45MW、四块亦同号，当前诊断每日仍有7至12个缺额小时；日前MAE143.41且敏感性206435元表明其不确定性仍大；仅将负荷中心系数0.5提高至0.85，保留已有稳健日中位数与块混合和日前分布。', [('load_center = 0.5 * shrink', 'load_center = 0.85 * shrink')]),
(5, '005：日前晚间块六日均负，范围−26.7至−7.7，其他块符号混合；固定日前归因44833元、当前敏感性40387元；将日前块均值中心改为逐日块中位数并用0.65收缩系数，降低单日−26.7影响，联合中心化残差保留，短窗不能证明未来晚间偏差必然重复。', [('da_center = 0.5 * shrink * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6)', 'da_center = 0.65 * shrink * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6)')]),
(6, '006：日前午后块五日偏负、上午块五日偏正，块均值−8.58与4.83；当前日前敏感性9763元，负荷13542元；原日前只做全局校准，增加0.35收缩块偏移并将原0.25全局项减至0.15，保持负荷及LT模型，避免用单小时六点拟合。', [('da_center = 0.25 * shrink * residual[:, :, 2].mean()', 'da_center = shrink * (0.15 * residual[:, :, 2].mean() + 0.35 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))')]),
(7, '007：负荷块比例偏差约0.41%、−0.24%、0.75%、−0.19%，全日均值相互抵消；固定负荷归因23828元、当前敏感性14382元，缺额成本12385元；将0.5收缩全局负荷中心改为全局与块各半，其余情景不变，块差异尚只见六日。', [('load_center = 0.5 * shrink * ratio.mean()', 'load_center = 0.5 * shrink * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))')]),
(8, '008：日前凌晨块五日正且一日近零，均值8.71，晚间均值−1.84；固定日前归因19243元、当前敏感性17253元；原统一日前中心会抹去时段差异，改为同强度0.5收缩下全局与六小时块各半，保留分散与预测锚，短窗不作趋势外推。', [('da_center = 0.5 * shrink * residual[:, :, 2].mean()', 'da_center = 0.5 * shrink * (0.5 * residual[:, :, 2].mean() + 0.5 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))')]),
(9, '009：日前日均前五日−1.97至3.31、末日−19.53；午后前五日全正而末日−28.3；固定日前归因18685元、当前敏感性15316元；将均值全局日前中心替换为0.4收缩逐日块中位数，抵抗单日均值牵引同时保留该日残差情景；LT负贡献不解释为过度校准。', [('da_center = 0.5 * shrink * residual[:, :, 2].mean()', 'da_center = 0.4 * shrink * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6)')]),
(10, '010：LT实际减预测六日均为正0.13至0.34，固定归因1856元、当前敏感性1744元；负荷和日前已有校准；增加LT全局均值0.65收缩校准，不放大逐时噪声，偏差虽一致仍仅六日证据。', [('weights = np.r_[0.25, np.full(n, 0.75 / n)]', 'outcomes[1:, :, 1] = current[None, :, 1] + 0.65 * shrink * residual[:, :, 1].mean()\n    weights = np.r_[0.25, np.full(n, 0.75 / n)]')]),
]

CASES += [
(11, '011：负荷六日日均残差3.75至4.54MW、比例1.021至1.026，当前诊断8至22个缺额小时；日前归因虽占主导且波动极大，负荷重复同号证据更清楚；将负荷块中心从0.5*n/(n+4)加强为n/(n+2)，保持日前联合波动，仍不作长期持续假设。', [('load_center = 0.5 * shrink *', 'load_center = (n / (n + 2.0)) *')]),
(12, '012：日前末两日残差28.97、30.69且所有六小时块接近30，前四日符号不一；当前日前敏感性16671元；从零中心改为0.5收缩下全历史均值与最近两日均值各半，吸收新近共同偏移但保留预测锚和分散，不把两日当稳定新过程。', [('da_center = 0.0', 'da_center = 0.5 * shrink * (0.5 * residual[:, :, 2].mean() + 0.5 * residual[-min(n, 2):, :, 2].mean())')]),
(13, '013：日前总体均差近零，午后块五日正、晚间块五日负，均值7.87与−7.85；日前固定归因15432元、当前敏感性14732元；维持0.75收缩总强度，把日前中心全局/块比例0.7/0.3改为0.3/0.7，避免时段正负抵消，仍保留短样本收缩。', [('0.7 * residual[:, :, 2].mean() + 0.3 * np.repeat', '0.3 * residual[:, :, 2].mean() + 0.7 * np.repeat')]),
(14, '014：日前上午块均值−9.06但包含单日−54.1，其余五日−13.7至9.1；当前日前敏感性27660元；只将中心中的块均值改为逐日块中位数，保留0.6收缩强度、全局半权和极端日的残差情景，避免中心被一日主导，不排除尾部再次发生。', [('np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6)', 'np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6)')]),
(15, '015：LT日均误差符号反复、MAE1.236，固定LT归因4245元、当前敏感性1459元；现有模型仅对负荷和日前保留随机残差；加入同日LT中心化残差及0.25收缩全局中心，维持三变量成组关系，避免把反复符号当确定偏移。', [('weights = np.r_[0.25, np.full(n, 0.75 / n)]', 'outcomes[1:, :, 1] = current[None, :, 1] + 0.25 * shrink * residual[:, :, 1].mean() + residual[:, :, 1] - residual[:, :, 1].mean(axis=0)\n    weights = np.r_[0.25, np.full(n, 0.75 / n)]')]),
(16, '016：负荷六日日均残差均正0.43至2.37、四块均正，固定负荷归因27207元、当前敏感性16775元；将现有全局/块混合负荷中心系数0.5增至0.8，保留随机残差、日前块校准及历史收缩，短窗不足以假定未来全部同号。', [('load_center = 0.5 * shrink', 'load_center = 0.8 * shrink')]),
(17, '017：负荷全日均差0.503MW，但四块实际减预测−2.27、1.09、−1.64、0.81；固定负荷归因28258元、当前敏感性16540元；将原0.75收缩全局中心改为全局和六小时块各半，保留日前已存在的块模型，区分时段差异与末日整体转正的不确定性。', [('load_center = 0.75 * shrink * ratio.mean()', 'load_center = 0.75 * shrink * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))')]),
(18, '018：负荷凌晨残差2.70MW明显高于其他块0.45、−0.43、0.02，固定负荷归因20610元、当前敏感性12207元；把0.5收缩全局负荷中心改为全局25%和六小时块75%，不使用六点逐小时拟合；日前与LT符号混合，保持其原有处理。', [('load_center = 0.5 * shrink * ratio.mean()', 'load_center = 0.5 * shrink * (0.25 * ratio.mean() + 0.75 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))')]),
(19, '019：负荷前两日残差负，后四日2.18至4.61MW且比例1.014至1.028；当前负荷敏感性15310元，诊断后四日仍5至7缺额小时；将全局0.5中心改为0.75收缩下全历史与最近三日各半，适度吸收重复近期偏移，保留旧日残差且不预设变点永久。', [('load_center = 0.5 * shrink * ratio.mean()', 'load_center = 0.75 * shrink * (0.5 * ratio.mean() + 0.5 * ratio[-min(n, 3):].mean())')]),
(20, '020：负荷日均比例六日均高于1，四块实际减预测均非负，当前负荷敏感性13263元，缺额成本11218元；保留全窗/最近三日混合结构，将负荷中心0.5增至0.75收缩强度；日前正负变化大，维持其分散，不把负荷证据推广到价格。', [('load_center = 0.5 * shrink', 'load_center = 0.75 * shrink')]),
]

CASES += [
(21, '021：负荷六日均正，后五日比例1.020至1.025，午后/晚间残差4.54/4.45高于凌晨1.41；当前负荷敏感性13685元、缺额成本14709元；将0.85收缩日比例中位数中心改为该中心与六小时块均值各半，保留稳健全局水平并表达时段差异，不取消短窗收缩。', [('load_center = 0.85 * shrink * np.median(ratio.mean(axis=1))', 'load_center = 0.85 * shrink * (0.5 * np.median(ratio.mean(axis=1)) + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))')]),
(22, '022：日前六日五日为正、后四日均4.86至7.11，凌晨/上午块均值9.70/5.78；当前日前敏感性11797元；将既有全局和块各半中心系数0.5提高至0.75，保留预测锚与联合残差，六日仍不足以证明价格误差持续。', [('da_center = 0.5 * shrink', 'da_center = 0.75 * shrink')]),
(23, '023：负荷整体偏差仅0.213，但凌晨实际减预测−2.58，其余块均正；固定负荷归因23949元、当前敏感性13787元；把0.5收缩全局负荷中心改为全局与块各半，保持日前近期混合和随机情景，局部模式只做部分校准。', [('load_center = 0.5 * shrink * ratio.mean()', 'load_center = 0.5 * shrink * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))')]),
(24, '024：日前前五日日均负而末日13.32转正，含单日午后−42.2及凌晨28.8；当前日前敏感性16278元；将日前全局与块中心中的均值改为日均和日块的中位数，维持0.5收缩与各半比例，同时保留全部极端日中心化残差；不能断言末日反转或负偏差将持续。', [('da_center = 0.5 * shrink * (0.5 * residual[:, :, 2].mean() + 0.5 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))', 'da_center = 0.5 * shrink * (0.5 * np.median(residual[:, :, 2].mean(axis=1)) + 0.5 * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6))')]),
(25, '025：日前块均值−7.94、−8.26、6.64、6.39与近零全局相抵消，凌晨五日负且一日近零；固定日前归因24818元、当前敏感性21209元；将0.25收缩全局日前中心改为0.5收缩下25%全局与75%块中心，保留85%联合情景权重，不把时段均值当确定价格。', [('da_center = 0.25 * shrink * residual[:, :, 2].mean()', 'da_center = 0.5 * shrink * (0.25 * residual[:, :, 2].mean() + 0.75 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))')]),
(26, '026：负荷前两块残差−1.25/−1.27，后两块1.08/2.38；固定负荷归因29878元、当前敏感性20212元，超额成本8031元；把0.65收缩全局负荷中心改为全局与块各半，保留日前模型；LT虽同号偏差但其归因小，本案先处理负荷局部结构，仍保留短样本不确定性。', [('load_center = 0.65 * shrink * ratio.mean()', 'load_center = 0.65 * shrink * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))')]),
(27, '027：日前整体偏差近零而晚间块四日负、最近三日均负，块均值−7.27；当前日前敏感性21610元；将0.25全局日中位数中心改为0.4收缩下日中位数与日块中位数各半，保留已建LT联合残差；晚间信号只获部分权重，不外推趋势。', [('da_center = 0.25 * shrink * np.median(residual[:, :, 2].mean(axis=1))', 'da_center = 0.4 * shrink * (0.5 * np.median(residual[:, :, 2].mean(axis=1)) + 0.5 * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6))')]),
(28, '028：负荷四块残差0.35、−1.14、2.00、2.47，当前负荷敏感性11287元且缺额成本12212元；将0.5收缩全局负荷中心改为全局25%、块75%，避免全日抬升上午预测；其余价格和波动不变，块信号仍需历史量收缩。', [('load_center = 0.5 * shrink * ratio.mean()', 'load_center = 0.5 * shrink * (0.25 * ratio.mean() + 0.75 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))')]),
(29, '029：负荷MAE5.03但均差0.236、各日日均符号不稳，固定负荷归因34710元、当前敏感性22535元；超额成本10244元与缺额12141元并存；将点预测锚0.25降为0.10、联合情景升至0.90，让已有分散更多参与数量决策，保留弱中心，不把近零均差理解为没有风险。', [('np.r_[0.25, np.full(n, 0.75 / n)]', 'np.r_[0.10, np.full(n, 0.90 / n)]')]),
(30, '030：负荷六日日均残差3.41至5.41且比例1.022至1.031，四块均正；当前负荷敏感性13276元、缺额成本23883元；将负荷全局中心系数0.6增为1.0，仍乘n/(n+4)并保留联合残差和预测锚，不将六日一致当成永久偏差。', [('load_center = 0.6 * shrink', 'load_center = 1.0 * shrink')]),
]

CASES += [
(31, '031：负荷块残差−1.40、1.44、−1.34、0.09而整体均差0.302，固定负荷归因22928元、当前敏感性15377元；将0.5收缩全局负荷中心改为全局和六小时块各半，保留日前近期混合结构；不把一次末两日日前转正外推为新趋势。', [('load_center = 0.5 * shrink * ratio.mean()', 'load_center = 0.5 * shrink * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))')]),
(32, '032：日前午后块六日均正3.0至24.8，均值8.21，其余块符号混杂；当前日前敏感性10069元；将零日前中心改为0.5收缩逐日块中位数，利用重复午后方向并降低24.8单日牵引，保留每日日前中心化残差，不假定所有小时同偏差。', [('da_center = 0.0', 'da_center = 0.5 * shrink * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6)')]),
(33, '033：日前晚间五日正、均值14.03，午后均值−2.68含一天−30.1而五日接近或高于零；当前日前敏感性12726元；全局日前均值中心替换成0.65收缩逐日块中位数，区分重复晚间偏差和单日午后尾部，尾部继续保留在情景中。', [('da_center = 0.5 * shrink * residual[:, :, 2].mean()', 'da_center = 0.65 * shrink * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6)')]),
(34, '034：负荷五日日均正，晚间残差1.82高于凌晨−0.18，当前负荷敏感性13788元、缺额成本10803元；将0.5收缩日中位数负荷中心改为该值和块均值各半，保持全局稳健性并作部分时段校准；六日块差异不作为确定性未来负荷。', [('load_center = 0.5 * shrink * np.median(ratio.mean(axis=1))', 'load_center = 0.5 * shrink * (0.5 * np.median(ratio.mean(axis=1)) + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))')]),
(35, '035：负荷凌晨残差2.56、晚间−1.72而全日0.425，固定负荷归因26217元、当前敏感性14343元；将0.25收缩全局负荷中心改为0.5收缩下全局25%和块75%，保留已建三变量联合残差；局部正负只做收缩校准。', [('load_center = 0.25 * shrink * ratio.mean()', 'load_center = 0.5 * shrink * (0.25 * ratio.mean() + 0.75 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))')]),
(36, '036：负荷晚间实际减预测−2.26，前两块0.69/0.79，整体偏差相互抵消；固定负荷归因26716元、当前敏感性14656元；保持0.5总收缩强度，将负荷中心改为全局25%和块75%，日前仍用稳健日中心及完整分散，避免把负荷全局小偏差等同于局部准确。', [('load_center = 0.5 * shrink * ratio.mean()', 'load_center = 0.5 * shrink * (0.25 * ratio.mean() + 0.75 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))')]),
(37, '037：日前午后含30.7与−29.5，晚间四日负且两个正日推高均值；固定日前归因32901元、当前敏感性25287元；将0.5收缩块均值改为逐日块中位数，减少相反单日尖峰对中心的影响，所有尖峰仍保留在联合残差情景，不据此认定尾部消失。', [('np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6)', 'np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6)')]),
(38, '038：日前前两日日均负、后四日非负，最后两日12.50/7.17且全部块为正；当前日前敏感性19207元；保留0.5收缩，把全窗日中位数中心改为该中位数与最近三日均值各半，有限吸收近期变化，同时保留早期负残差；不能断言过程永久改变。', [('da_center = 0.5 * shrink * np.median(residual[:, :, 2].mean(axis=1))', 'da_center = 0.5 * shrink * (0.5 * np.median(residual[:, :, 2].mean(axis=1)) + 0.5 * residual[-min(n, 3):, :, 2].mean())')]),
(39, '039：日前上午块五日负、均值−6.30但包含单日−24.4，其他块正负混杂；当前日前敏感性13731元；将0.65收缩全局日前中心改为全局均值与逐日块中位数各半，吸收重复上午偏差同时减少单日极端权重，保持残差和物理申报上限。', [('da_center = 0.65 * shrink * residual[:, :, 2].mean()', 'da_center = 0.65 * shrink * (0.5 * residual[:, :, 2].mean() + 0.5 * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6))')]),
]

BODY_CASES = [(40, '040：固定策略下负荷归因24250元，日前仅316元且MAE3.43；负荷四块0.82、−1.01、−1.99、0.93，超额成本16543元和缺额6905元并存；从固定策略增加负荷联合日情景、0.5收缩下全局25%和块75%中心，原始预测锚20%；价格沿用当前预测，不假定末两日负荷正负摆动会持续。', """
n = len(hf)
shrink = n / (n + 4.0)
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0
center = 0.5 * shrink * (0.25 * ratio.mean() + 0.75 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))
outcomes = np.repeat(current[None], n + 1, axis=0)
outcomes[1:, :, 0] = np.maximum(0.0, current[None, :, 0] * (1.0 + center + ratio - ratio.mean(axis=0)))
weights = np.r_[0.20, np.full(n, 0.80 / n)]
return expected_cap(current, upper, outcomes, weights=weights)
""")]

CASES += [
(43, '043：日前六日日均残差全正1.33至11.16，凌晨与上午块也六日全正；固定日前归因27262元、当前敏感性24568元；将已有日前块中心系数0.4增至0.75，保留历史量收缩、预测锚和LT联合残差；重复方向支持加强校准但不证明未来必然同号。', [('da_center = 0.4 * shrink', 'da_center = 0.75 * shrink')]),
(44, '044：日前午后块六日均正3.3至33.0、均值14.87，其余块方向混杂；当前日前敏感性13777元，LT虽存在同号均差但货币贡献较小；将0.25全局/近期日前中心改为0.6收缩日块中位数，捕捉重复午后偏差并抑制单日33.0的中心牵引；全部残差保留。', [('da_center = 0.25 * shrink * (0.5 * residual[:, :, 2].mean() + 0.5 * residual[-min(n, 3):, :, 2].mean())', 'da_center = 0.6 * shrink * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6)')]),
(45, '045：日前上午块五日为正、晚间五日负，均值6.90和−5.20，午后均值−9.73；当前日前敏感性22368元；将0.5收缩全局日前中心改为全局25%和块75%，保留已有负荷块校准和情景分散，块模式仅六日不能取消收缩。', [('da_center = 0.5 * shrink * residual[:, :, 2].mean()', 'da_center = 0.5 * shrink * (0.25 * residual[:, :, 2].mean() + 0.75 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))')]),
(46, '046：日前午后块四日负、晚间四日正，上午−28.4至23.1波动大；当前日前敏感性11365元；把全局0.5收缩日前中心改为全局与逐日块中位数各半，保留极端日残差和负荷模型，避免以极端上午均值决定所有时段偏移。', [('da_center = 0.5 * shrink * residual[:, :, 2].mean()', 'da_center = 0.5 * shrink * (0.5 * residual[:, :, 2].mean() + 0.5 * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6))')]),
(47, '047：负荷六日日均残差均负−13.29至−29.79，晚间块−37.47，固定负荷归因223489元、当前敏感性96773元；将负荷按块总量比校准强度0.75*n/(n+4)提高为n/(n+1)，保持比例分散与预测锚，既有证据支持更充分下修但不假定未来偏差幅度固定。', [('load_center = 0.75 * shrink *', 'load_center = (n / (n + 1.0)) *')]),
(48, '048：日前五日日均负、末三日−6.51、−7.65、−13.42，午后块五日负；当前日前敏感性10467元；将0.25收缩全局日前中心改为0.65收缩下全局与六小时块各半，保留完整残差和原负荷模型，不把新近LT两日偏移一并外推。', [('da_center = 0.25 * shrink * residual[:, :, 2].mean()', 'da_center = 0.65 * shrink * (0.5 * residual[:, :, 2].mean() + 0.5 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))')]),
(49, '049：日前上午块后四日均负−4.1至−24.1，午后后三区间也负，当前日前敏感性32345元；保持0.75收缩总强度，将中心全局/块权重0.75/0.25改为0.25/0.75，减少全日正负抵消；早期正误差仍保留在联合情景，不认为近期方向必定延续。', [('0.75 * residual[:, :, 2].mean() + 0.25 * np.repeat', '0.25 * residual[:, :, 2].mean() + 0.75 * np.repeat')]),
(50, '050：负荷五日日均残差为负但幅度不一，午后块−2.02而晚间0.41；固定负荷归因27988元、当前敏感性15002元；将0.5收缩全局日中位数负荷中心改为该值与六小时块均值各半，保留稳健全局锚并补充局部校准，日前末两日转负不作趋势推断。', [('load_center = 0.5 * shrink * np.median(ratio.mean(axis=1))', 'load_center = 0.5 * shrink * (0.5 * np.median(ratio.mean(axis=1)) + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))')]),
]

BODY_CASES += [
(41, '041：固定策略下负荷/日前归因23140/25059元；负荷四块均负、晚间−2.14，日前午后五日正且晚间五日负；超额成本11652元；从固定策略增加同日负荷和日前残差联合情景，负荷用0.65收缩全局/块各半、日前用0.65收缩日块中位数，预测锚25%，保留短窗不确定性和全部尾部样本。', """
n = len(hf)
shrink = n / (n + 4.0)
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0
residual = ha - hf
load_center = 0.65 * shrink * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))
da_center = 0.65 * shrink * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6)
outcomes = np.repeat(current[None], n + 1, axis=0)
outcomes[1:, :, 0] = np.maximum(0.0, current[None, :, 0] * (1.0 + load_center + ratio - ratio.mean(axis=0)))
outcomes[1:, :, 2] = current[None, :, 2] + da_center + residual[:, :, 2] - residual[:, :, 2].mean(axis=0)
weights = np.r_[0.25, np.full(n, 0.75 / n)]
return expected_cap(current, upper, outcomes, weights=weights)
"""),
(42, '042：固定策略下负荷/日前归因25086/20440元，超额成本17610元；负荷均差小但MAE4.32，日前凌晨五日正且含52.6极端块；从固定策略增加负荷与日前联合日残差，负荷用0.5收缩全局/块各半，日前用0.4收缩全局均值/日块中位数各半，预测锚25%；极端日保留在分散中，不解释为持久跳变。', """
n = len(hf)
shrink = n / (n + 4.0)
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0
residual = ha - hf
load_center = 0.5 * shrink * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))
da_center = 0.4 * shrink * (0.5 * residual[:, :, 2].mean() + 0.5 * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6))
outcomes = np.repeat(current[None], n + 1, axis=0)
outcomes[1:, :, 0] = np.maximum(0.0, current[None, :, 0] * (1.0 + load_center + ratio - ratio.mean(axis=0)))
outcomes[1:, :, 2] = current[None, :, 2] + da_center + residual[:, :, 2] - residual[:, :, 2].mean(axis=0)
weights = np.r_[0.25, np.full(n, 0.75 / n)]
return expected_cap(current, upper, outcomes, weights=weights)
"""),
]

def submit():
    for sid, evidence, edits in CASES:
        record('with_attribution', 6, sid, evidence, edits=edits, source_kind='previous_strategy.py')
    for sid, evidence, body in BODY_CASES:
        record('with_attribution', 6, sid, evidence, body=body, source_kind='previous_strategy.py')

if __name__ == '__main__':
    submit()
