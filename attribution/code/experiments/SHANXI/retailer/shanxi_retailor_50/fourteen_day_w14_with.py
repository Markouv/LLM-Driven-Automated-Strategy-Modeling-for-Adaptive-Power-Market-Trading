"""Kov: explicit case decisions for with_attribution week 14; no policy search."""
from record_fourteen_day_proposals import record


def submit(sid, evidence, old, new):
    record('with_attribution', 14, sid,
           evidence + '；六日证据不能保证持续，归因是固定模型贡献及当前输入敏感性而非可达收益；保留样本联合扰动与原申报约束，不读取留后结果。',
           edits=[(old, new)], source_kind='previous_strategy.py')


submit(1,
       '日前日均残差由负转正且第二日为−98.4，固定模型日前贡献235552元、当前敏感性149844元；将日前中心的日均及分块均值改为跨日中位数，减弱单日大偏差对中心的支配，保留残差离散度',
       'dc = shrink * (0.25 * e[:, :, 2].mean() + 0.25 * np.repeat(e[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))',
       'dc = shrink * (0.25 * np.median(e[:, :, 2].mean(axis=1)) + 0.25 * np.repeat(np.median(e[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6))')
submit(2,
       '负荷六日日均实际均高于预测0.3至1.4，负荷当前敏感性13552元且缺额成本10204元；负荷中心的收缩分母由n+4改n+2，适度增加重复正偏差的校准，日前混合符号保持原处理',
       'load_center = 1.0 * shrink *', 'load_center = 1.0 * (n / (n + 2.0)) *')
submit(3,
       '负荷六日均高估6.4至18.8且午后误差更大，固定负荷贡献192355元、当前121188元；负荷稳健中心收缩分母改n+2，保留跨日中位数防止将最后两日的缓和当作确定趋势',
       'load_center = 1.0 * shrink *', 'load_center = 1.0 * (n / (n + 2.0)) *')
submit(4,
       '日前日均残差正负交替且分块也异号，固定日前贡献234930元、当前196812元；将完全分块的日前中心改为等权总体和分块中心，减少六天内局部均值的不稳定性，仍保留完整联合日前残差',
       'dc = 0.5 * shrink * np.repeat(e[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6)',
       'dc = 0.5 * shrink * (0.5 * e[:, :, 2].mean() + 0.5 * np.repeat(e[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))')
submit(5,
       '负荷六日实际预测比1.05至1.188且晚间残差23.1高于凌晨7.9，固定负荷贡献112889元、当前57832元；负荷中心由0.85倍总体中位数改为总体与分块中位数各半的一倍中心，反映日内偏差差异，日前扰动保留',
       'lc = 0.85 * shrink * np.median(r.mean(axis=1))',
       'lc = shrink * (0.5 * np.median(r.mean(axis=1)) + 0.5 * np.repeat(np.median(r.reshape(n, 4, 6).mean(axis=2), axis=0), 6))')
submit(6,
       '负荷总体偏差仅0.04而MAE3.82，固定负荷贡献27046元、当前16593元，日前MAE3.89且方向错仅2小时；将原预测情景权重0.25降0.15、经验情景升0.85，以负荷离散风险而非偏差外推为本案修改',
       'weights = np.r_[0.25, np.full(n, 0.75 / n)]', 'weights = np.r_[0.15, np.full(n, 0.85 / n)]')
submit(7,
       '负荷六日比值0.927至0.942且日均高估11.2至14.0，负荷当前敏感性46228元；负荷中心分母n+2改n+1，增强一致负偏差的校准，保留原日前小幅中心与离散度',
       'load_center = 1.0 * (n / (n + 2.0)) *', 'load_center = 1.0 * (n / (n + 1.0)) *')
submit(8,
       '负荷六日均高估3.2至4.1，实际预测比0.977至0.982，固定负荷贡献41747元、当前25278元；负荷中心幅度由0.5升1.0以利用稳定同号误差，日前仍以联合情景处理大波动，LT负归因不作为反向修正依据',
       'load_center = 0.5 * shrink *', 'load_center = 1.0 * shrink *')
submit(9,
       '负荷日均残差在−2.5至1.0间反复变号，当前负荷敏感性18919元、日前19550元；将负荷中心0.65降0.35，降低弱均值证据的影响而保留负荷离散风险和日前中位数中心',
       'load_center = 0.65 * shrink *', 'load_center = 0.35 * shrink *')
submit(10,
       'LT六日日均实际减预测为−0.8至−1.5，固定LT贡献720元、当前654元；将LT中心0.65升1.0但仍保留n/(n+4)收缩，校准重复的小偏差，负荷与日前结构不变',
       '+ 0.65 * shrink * residual[:, :, 1].mean()', '+ 1.0 * shrink * residual[:, :, 1].mean()')

submit(11,
       '负荷六日日均实际均高于预测2.4至16.4，晚间均差13.0而午后仅2.5，负荷当前敏感性90320元；将负荷中心由总体中位数改为总体与分块中位数各半，保留收缩与联合日前风险，避免用大幅正负交替的日前日均作强偏移',
       'load_center = n / (n + 2.0) * np.median(ratio.mean(axis=1))',
       'load_center = n / (n + 2.0) * (0.5 * np.median(ratio.mean(axis=1)) + 0.5 * np.repeat(np.median(ratio.reshape(n, 4, 6).mean(axis=2), axis=0), 6))')
submit(12,
       '日前六日均低估23.1至31.0，分块均差22.4至31.1，固定日前贡献22079元而当前敏感性−10303元；负敏感性不证明过校准，维持总收缩强度，仅将日前中心改为总体及六小时分块各半以表达日内偏差',
       '(0.5 * residual[:, :, 2].mean() + 0.5 * np.median(residual[:, :, 2].mean(axis=1)))',
       '(0.5 * residual[:, :, 2].mean() + 0.5 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))')
submit(13,
       '负荷第二日日均残差2.7而其余为−0.1至0.7，负荷当前敏感性10872元；负荷中心的总体和分块均值改为跨日中位数，避免单日抬升中心，保留完整负荷扰动与原价格处理',
       'load_center = 0.65 * shrink * (0.4 * ratio.mean() + 0.6 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))',
       'load_center = 0.65 * shrink * (0.4 * np.median(ratio.mean(axis=1)) + 0.6 * np.repeat(np.median(ratio.reshape(n, 4, 6).mean(axis=2), axis=0), 6))')
submit(14,
       '日前MAE97.28、日均残差−28.5至50.2，六日方向共错42小时，固定日前贡献198633元、当前146022元；原预测权重0.20降0.10，经验联合情景增至0.90，增强对已观察离散风险的反映而不强化混合符号均值',
       'weights=np.r_[0.20, np.full(n, 0.80 / n)]', 'weights=np.r_[0.10, np.full(n, 0.90 / n)]')
submit(15,
       '负荷日均残差五正一负，第二日为−1.3，分块凌晨−1.0与晚间1.4相反，负荷当前敏感性10821元远高于价格；负荷总体与分块中心改为跨日中位数，使中心更少受单日符号翻转影响，扰动仍全部保留',
       'load_center = shrink * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))',
       'load_center = shrink * (0.5 * np.median(ratio.mean(axis=1)) + 0.5 * np.repeat(np.median(ratio.reshape(n, 4, 6).mean(axis=2), axis=0), 6))')
submit(16,
       '负荷六日低估15.3至15.9、比值1.095至1.098，固定负荷贡献23303元而当前仍有2312元敏感性；负荷中心n+1改n+0.5，针对高度一致的偏差作小幅增强，保留日前不确定性和原预测情景',
       'load_center = n / (n + 1.0) *', 'load_center = n / (n + 0.5) *')
submit(17,
       '日前六日有五日日均高估32.7至80.0、四个分块均高估19.5至61.4，固定日前贡献234152元、当前142472元；日前中心总体系数0.20升0.40、分块0.45改0.40，适度增强重复负偏差同时增加跨时段汇集，负荷混合符号维持原弱校准',
       'da_center = shrink * (0.20 * residual[:, :, 2].mean() + 0.45 *',
       'da_center = shrink * (0.40 * residual[:, :, 2].mean() + 0.40 *')
submit(18,
       '负荷MAE20.80但总体偏差0.91，六日日均残差−7.9至6.4且多次变号，当前负荷敏感性85879元；负荷加性中心系数0.40降0.20，将证据重点留给完整联合离散情景，避免把弱中心当稳定方向',
       'load_center = 0.40 * shrink *', 'load_center = 0.20 * shrink *')
record('with_attribution', 14, 19,
       '负荷六日低估1.2至4.8、LT六日低估2.5至3.3；固定模型负荷与日前贡献分别14170和13799元，日前日均残差末日−15且之前多为正；从固定策略改为联合经验情景，负荷及LT作收缩正偏差校准，日前只用弱中位数中心，保留20%原预测情景；六日不能保证持续，归因不是可达收益，不读取留后结果。',
       body='''n = len(hf)
e = ha - hf
r = safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0
x = np.repeat(current[None], n + 1, axis=0)
lc = n / (n + 3.0) * r.mean()
dc = 0.25 * n / (n + 5.0) * np.median(e[:, :, 2].mean(axis=1))
x[1:, :, 0] = np.maximum(0.0, current[None, :, 0] * (1.0 + lc + r - r.mean(axis=0)))
x[1:, :, 1] = current[None, :, 1] + 0.6 * n / (n + 3.0) * e[:, :, 1].mean() + e[:, :, 1] - e[:, :, 1].mean(axis=0)
x[1:, :, 2] = current[None, :, 2] + dc + e[:, :, 2] - e[:, :, 2].mean(axis=0)
return expected_cap(current, upper, x, weights=np.r_[0.20, np.full(n, 0.80 / n)])''')
submit(20,
       '负荷总体偏差0.79但MAE18.98、日均残差−8.3至4.4，固定负荷贡献132360元、当前94304元；将负荷中心0.65倍且分块占75%改为0.35倍且总体分块各半，降低短窗分块偏差的外推，保留85%经验联合情景应对离散风险',
       'load_center = 0.65 * shrink * (0.25 * residual[:, :, 0].mean() + 0.75 *',
       'load_center = 0.35 * shrink * (0.50 * residual[:, :, 0].mean() + 0.50 *')

submit(21,
       'LT六日低估0.4至1.7，固定LT贡献3298元、当前1867元；LT中心幅度0.65升0.90，仍经n/(n+4)收缩，利用重复同号偏差；负荷原有较强正向校准与日前弱中心保留',
       '+ 0.65 * shrink * residual[:, :, 1].mean()', '+ 0.90 * shrink * residual[:, :, 1].mean()')
submit(22,
       '负荷五日日均低估4.7至12.6、一天高估3.0，固定负荷贡献81807元、当前55028元；负荷中心0.5倍均值改为0.8倍总体和分块跨日中位数，适度加强常见正偏差并避免12.6单日主导；日前稳定负偏差维持原式，负敏感性不视为过校准证明',
       'load_center = 0.5 * shrink * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))',
       'load_center = 0.8 * shrink * (0.5 * np.median(ratio.mean(axis=1)) + 0.5 * np.repeat(np.median(ratio.reshape(n, 4, 6).mean(axis=2), axis=0), 6))')
record('with_attribution', 14, 23,
       '负荷MAE22.09且日均残差正负混合，固定负荷贡献131799元；日前六日均低估26.0至35.2且贡献38072元；从固定策略改为加性负荷联合残差情景，负荷仅弱总体及分块中心，日前作较强收缩的总体与分块正偏差校准，LT作小幅负中心；保留15%原预测，六日不能保证持续，归因不是可达收益，不读取留后结果。',
       body='''n = len(hf)
e = ha - hf
x = np.repeat(current[None], n + 1, axis=0)
lc = 0.3 * n / (n + 4.0) * (0.5 * e[:, :, 0].mean() + 0.5 * np.repeat(e[:, :, 0].reshape(n, 4, 6).mean(axis=(0, 2)), 6))
dc = n / (n + 2.0) * (0.5 * e[:, :, 2].mean() + 0.5 * np.repeat(e[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))
x[1:, :, 0] = np.maximum(0.0, current[None, :, 0] + lc + e[:, :, 0] - e[:, :, 0].mean(axis=0))
x[1:, :, 1] = current[None, :, 1] + 0.5 * n / (n + 4.0) * np.median(e[:, :, 1].mean(axis=1))
x[1:, :, 2] = current[None, :, 2] + dc + e[:, :, 2] - e[:, :, 2].mean(axis=0)
return expected_cap(current, upper, x, weights=np.r_[0.15, np.full(n, 0.85 / n)])''')
submit(24,
       '负荷六日高估12.1至12.9、各分块高估11.7至13.5，固定负荷贡献132206元、当前51508元；加性负荷中心收缩分母n+2改n+1，增强稳定幅值偏差的修正，日前正负交替继续使用原稳健中心与联合扰动',
       'load_center = 1.0 * (n / (n + 2.0)) *', 'load_center = 1.0 * (n / (n + 1.0)) *')
submit(25,
       '负荷六日低估14.7至15.4而六小时分块低估13.9至16.6，支持近似加性误差；固定负荷贡献23339元、当前敏感性−31345元不证明过校准；将负荷的同比例乘法中心改为同强度的MW加性中心，避免随当日预测负荷水平放大校准',
       'load_center = n / (n + 1.0) * ratio.mean()\n    adjusted[:, 0] = np.maximum(0.0, current[:, 0] * (1.0 + load_center))',
       'load_center = n / (n + 1.0) * residual[:, :, 0].mean()\n    adjusted[:, 0] = np.maximum(0.0, current[:, 0] + load_center)')
submit(26,
       '负荷MAE18.17、日均残差−7.7至8.9，固定负荷贡献94914元、当前63331元，缺额和超额成本均超过2万元；原预测权重0.25降0.15、经验情景增0.85，以更多联合离散风险表达代替增强混合符号中心',
       'weights = np.r_[0.25, np.full(n, 0.75 / n)]', 'weights = np.r_[0.15, np.full(n, 0.85 / n)]')
record('with_attribution', 14, 27,
       '负荷六日日均实际减预测均负6.6至20.6，但逐小时比值日均第二日达1.124，比例平均存在量级不均；固定负荷贡献183202元、当前102608元；将弱乘法负荷中心和扰动统一改成MW加性表达，中心使用0.75倍收缩的总体及分块跨日中位数，保留原价格与权重；六日不保证持续，归因不是可达收益，不读取留后结果。',
       edits=[
           ('load_center = 0.25 * shrink * (0.3 * ratio.mean() + 0.7 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))',
            'load_center = 0.75 * n / (n + 3.0) * (0.5 * np.median(residual[:, :, 0].mean(axis=1)) + 0.5 * np.repeat(np.median(residual[:, :, 0].reshape(n, 4, 6).mean(axis=2), axis=0), 6))'),
           ('outcomes[1:, :, 0] = np.maximum(0.0, current[None, :, 0] * (1.0 + load_center + ratio - load_hour_mean))',
            'outcomes[1:, :, 0] = np.maximum(0.0, current[None, :, 0] + load_center + residual[:, :, 0] - residual[:, :, 0].mean(axis=0))')])
submit(28,
       '日前总体偏差仅0.72但MAE23.60，日均残差−11.0至12.4且正负反复，当前日前敏感性20941元；日前中心幅度0.60降0.25，保留完整联合价格扰动，避免把小且不稳定的均值当持续偏差',
       'da_center = 0.6 * shrink *', 'da_center = 0.25 * shrink *')
submit(29,
       '日前总体偏差0.09、MAE3.21且六日仅1小时价差方向错误，当前日前敏感性159元而负荷10493元；日前中心0.65降0.20，减少近零误差的校准噪声，保留负荷风险主导的90%经验情景',
       'da_center = 0.65 * shrink *', 'da_center = 0.20 * shrink *')
submit(30,
       '负荷六日均低估但前四日日均1.5至3.6、末两日9.5与11.9，当前负荷敏感性16251元；负荷中心由全均值改为均值与日中位数各半，保留正校准但减少将末两日高值外推为持续水平，日前与离散风险保留',
       'load_center = n / (n + 1.0) * ratio.mean()',
       'load_center = n / (n + 1.0) * (0.5 * ratio.mean() + 0.5 * np.median(ratio.mean(axis=1)))')

submit(31,
       '负荷总体偏差0.10、日均残差−2.7至1.1且多次变号，当前负荷敏感性10989元、日前25261元；负荷中心0.65降0.35以减少弱方向证据的外推，保留三变量联合残差表达价格及负荷离散风险',
       'load_center = 0.65 * shrink *', 'load_center = 0.35 * shrink *')
submit(32,
       '日前日均残差−56.3至27.2且六日方向共错37小时，固定日前贡献153071元、当前126651元；原预测权重0.25降0.15、经验情景增0.85，增加联合离散风险的占比；负荷六日一致高估已有强中心，保留该部分',
       'weights = np.r_[0.25, np.full(n, 0.75 / n)]', 'weights = np.r_[0.15, np.full(n, 0.85 / n)]')
submit(33,
       '负荷六日日均均高估0.3至4.3、四分块均高估2.2至3.9，固定负荷贡献47259元、当前24813元；负荷中心收缩分母n+2改n+1，适度加强重复负偏差，日前混合符号继续维持中位数及联合残差',
       'load_center = 0.9 * (n / (n + 2.0)) *', 'load_center = 0.9 * (n / (n + 1.0)) *')
submit(34,
       '日前总体偏差0.26、MAE4.23，日均残差−1.2至0.6交替，当前日前敏感性477元而负荷12656元；日前中心由0.5倍全样本与最近三日混合改为0.2倍日中位数，撤去无充分重复证据的近端倾斜，负荷策略保留',
       'da_center = 0.5 * shrink * (0.5 * residual[:, :, 2].mean() + 0.5 * residual[-min(n, 3):, :, 2].mean())',
       'da_center = 0.2 * shrink * np.median(residual[:, :, 2].mean(axis=1))')
submit(35,
       '负荷与日前总体偏差仅0.27和−0.26而MAE5.27和22.21，当前敏感性分别24556和31843元，两个日均残差均正负交替；原预测权重0.25降0.15，增加联合残差情景到0.85，处理离散性而不强化弱均值',
       'weights = np.r_[0.25, np.full(n, 0.75 / n)]', 'weights = np.r_[0.15, np.full(n, 0.85 / n)]')
submit(36,
       '日前日均残差前四日−2.7至−0.2、末两日0.5和1.4，固定日前贡献1689元、当前1713元；日前中位数中心幅度0.5降0.25，减弱对已出现符号翻转的中心外推，负荷为主的经验风险保留',
       'da_center = 0.5 * shrink * np.median', 'da_center = 0.25 * shrink * np.median')
submit(37,
       '日前六日日均高估9.6至43.2且四分块均高估，固定日前贡献306193元、当前214526元；稳健日前中心幅度0.35升0.70，利用重复负偏差但仍保留n/(n+4)收缩和完整扰动，不把六日视为确定持续过程',
       'da_center = 0.35 * shrink *', 'da_center = 0.70 * shrink *')
submit(38,
       '负荷日均残差正负混合且总体偏差仅−0.16，日前由早期正残差转为末两日负残差；当前负荷和日前敏感性18618及22106元；原预测权重0.25降0.15，增加联合离散情景权重而维持原弱稳健中心，不外推末日方向',
       'weights = np.r_[0.25, np.full(n, 0.75 / n)]', 'weights = np.r_[0.15, np.full(n, 0.85 / n)]')
submit(39,
       '日前六日五日日均高估1.0至8.2、一天低估6.2，固定日前贡献14206元、当前11783元；日前中心0.25升0.45，温和增加多数日负偏差的校准并保留总体中位数及分块结构，负荷近零偏差维持原弱中心',
       'da_center = 0.25 * shrink *', 'da_center = 0.45 * shrink *')
submit(40,
       '负荷六日五日日均低估0.8至3.2、一天高估0.7，午后及晚间分块残差3.1和3.4，当前负荷敏感性12917元且缺额成本11490元；负荷中心0.65升0.90，保留总体中位数和分块结构以兼顾凌晨负残差，价格处理不变',
       'center = 0.65 * shrink *', 'center = 0.90 * shrink *')

submit(41,
       '负荷六日高估12.7至13.7、比值0.929至0.933，固定负荷贡献137948元、当前97368元且超额成本62879元；负荷中心改为n/(n+1)的日均比值中位数，增强稳定负偏差校准并取消不必要的最近两日额外权重，保留联合残差',
       'load_center = 0.65 * shrink * (0.5 * ratio.mean() + 0.5 * ratio[-min(n, 2):].mean())',
       'load_center = n / (n + 1.0) * np.median(ratio.mean(axis=1))')
record('with_attribution', 14, 42,
       '负荷六日日均低估0.3至3.4，固定负荷及日前贡献22323和22168元；日前日均残差−8.5至2.2混合；从固定策略改成联合负荷与日前残差情景，负荷用收缩总体及分块正中心，日前只用弱稳健中心，20%保留原预测；六日不保证持续，归因不是可达收益，不读取留后结果。',
       body='''n = len(hf)
e = ha - hf
r = safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0
x = np.repeat(current[None], n + 1, axis=0)
lc = n / (n + 3.0) * (0.5 * r.mean() + 0.5 * np.repeat(r.reshape(n, 4, 6).mean(axis=(0, 2)), 6))
dc = 0.25 * n / (n + 4.0) * (0.5 * np.median(e[:, :, 2].mean(axis=1)) + 0.5 * np.repeat(e[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))
x[1:, :, 0] = np.maximum(0.0, current[None, :, 0] * (1.0 + lc + r - r.mean(axis=0)))
x[1:, :, 2] = current[None, :, 2] + dc + e[:, :, 2] - e[:, :, 2].mean(axis=0)
return expected_cap(current, upper, x, weights=np.r_[0.20, np.full(n, 0.80 / n)])''')
submit(43,
       'LT日均残差前两日3.1与1.6、之后约−0.3至0.1，固定LT贡献−1508元且当前−1460元；负敏感性不证明过校准，依据原始时序将LT中心从均值改为日中位数，减小早期两日对水平的支配，负荷与日前稳定正校准保留',
       'adjusted[:, 1] = current[:, 1] + n / (n + 2.0) * residual[:, :, 1].mean()',
       'adjusted[:, 1] = current[:, 1] + n / (n + 2.0) * np.median(residual[:, :, 1].mean(axis=1))')
submit(44,
       '负荷六日高估13.9至16.9、各分块均高估13.8至17.0，固定负荷贡献151354元、当前56890元；负荷中心分母n+2改n+1，所有情景同步增强重复负偏差修正，日前符号混合保持原稳健处理',
       'load_center = n / (n + 2.0) * ratio.mean()', 'load_center = n / (n + 1.0) * ratio.mean()')
submit(45,
       '日前日均残差前段37.5至18.8、后段3.2与5.1并转−19.8，固定日前贡献135032元、当前94247元；日前中心幅度0.75降0.45，减弱对短窗中心的外推但保留原近期和分块混合以及完整联合扰动，不把末日负值视作已确认新状态',
       'da_center = 0.75 * shrink *', 'da_center = 0.45 * shrink *')
record('with_attribution', 14, 46,
       '负荷平均实际减预测−2.02但日均比值多接近或高于1，MAE13.35且末段有−9.1和−4.6，当前负荷敏感性40717元；负荷中心和扰动由比值统一改为MW加性表达，维持0.25收缩中心避免比例均值量级差异，日前大波动仍用原联合情景；六日不保证持续，归因不是可达收益，不读取留后结果。',
       edits=[
           ('lc = 0.25 * shrink * r.mean()', 'lc = 0.25 * shrink * e[:, :, 0].mean()'),
           ('x[1:, :, 0] = np.maximum(0.0, current[None, :, 0] * (1.0 + lc + r - r.mean(axis=0)))',
            'x[1:, :, 0] = np.maximum(0.0, current[None, :, 0] + lc + e[:, :, 0] - e[:, :, 0].mean(axis=0))')])
submit(47,
       '负荷六日高估12.5至24.2且四分块均高估，固定负荷贡献228382元、当前100546元；将参考情景的负荷中心从0.5倍改为1倍，使其与经验情景采用同一收缩分块中心，保留完整负荷离散性和价格处理',
       'current[:, 0] * (1.0 + 0.5 * load_center)', 'current[:, 0] * (1.0 + load_center)')
record('with_attribution', 14, 48,
       '负荷日均残差前三日正、后三日负，整体偏差仅−0.20；日前日均残差−11.1至8.0、LT六日低估0.9至1.8；固定负荷及日前贡献19049和19180元；从固定策略改为联合经验情景，负荷用很弱总体中心、日前弱稳健与分块中心、LT收缩正校准，20%保留原预测；六日不保证持续，归因不是可达收益，不读取留后结果。',
       body='''n = len(hf)
e = ha - hf
r = safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0
x = np.repeat(current[None], n + 1, axis=0)
lc = 0.15 * n / (n + 4.0) * r.mean()
dc = 0.25 * n / (n + 4.0) * (0.5 * np.median(e[:, :, 2].mean(axis=1)) + 0.5 * np.repeat(e[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))
x[1:, :, 0] = np.maximum(0.0, current[None, :, 0] * (1.0 + lc + r - r.mean(axis=0)))
x[1:, :, 1] = current[None, :, 1] + 0.75 * n / (n + 3.0) * e[:, :, 1].mean()
x[1:, :, 2] = current[None, :, 2] + dc + e[:, :, 2] - e[:, :, 2].mean(axis=0)
return expected_cap(current, upper, x, weights=np.r_[0.20, np.full(n, 0.80 / n)])''')
submit(49,
       '负荷六日均高估8.2至20.7、分块高估10.3至15.9，固定负荷贡献177121元、当前75260元；负荷中心由总体及最近三日各半改为总体及六小时分块各半，避免单凭前后幅度变化外推趋势，并体现日内持续同号差异',
       'load_center = 1.0 * n / (n + 2.0) * (0.5 * ratio.mean() + 0.5 * ratio[-min(n, 3):].mean())',
       'load_center = 1.0 * n / (n + 2.0) * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))')
submit(50,
       '负荷总体偏差仅−0.25而MAE4.87，日均残差−2.0至1.8多次变号，当前负荷敏感性16601元、日前17520元；负荷中心0.5降0.25，减少弱方向均值的影响，保留85%联合离散情景与日前稳健中心',
       'load_center = 0.5 * shrink *', 'load_center = 0.25 * shrink *')
