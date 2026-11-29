"""Kov: explicit case-by-case week 8 with-attribution decisions. No scoring."""
from record_fourteen_day_proposals import record
BRANCH='with_attribution'
WEEK=8

def edit(sid,evidence,*pairs):
    record(BRANCH,WEEK,sid,evidence,edits=list(pairs),source_kind='previous_strategy.py')

edit(1,'001：日前价格MAE131.48，日均实际减预测在−31.54至45.55间变号；固定日前归因204702元、当前输入敏感性155619元仍最大。六日不支持块均值全额延续；保留联合扰动，将日前中心由纯块均值改为0.15全局加0.35块均值并按样本量收缩。诊断只是受控输入敏感性。',
 ('da_center = 0.5 * shrink * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6)','da_center = shrink * (0.15 * residual[:, :, 2].mean() + 0.35 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))'))
edit(2,'002：负荷MAE4.09且日负荷比0.985—1.008，日前日均误差变号；当前负荷和日前敏感性13272及12011元，缺额5—13小时。均值证据弱，保留已收缩中心，将未扰动点权重0.25降至0.15、联合历史扰动增至0.85，以保留两侧数量风险而不假设偏差持续。',
 ('weights = np.r_[0.25, np.full(n, 0.75 / n)]','weights = np.r_[0.15, np.full(n, 0.85 / n)]'))
edit(3,'003：六日日负荷比四日大于1、两日约1，实际负荷平均高0.76；当前缺额5—13小时，负荷敏感性9470元。负荷中心由0.5全局均值改为0.75倍全局/六小时块各半的收缩均值，表达0/12时块偏高而末块偏低；仍保留联合残差，六日形状不作确定预测。',
 ('load_center = 0.5 * shrink * ratio.mean()','load_center = 0.75 * shrink * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))'))
record(BRANCH,WEEK,4,'004：原策略为固定，日前MAE140.37且六日日均误差−82.14至74.38变号，固定日前归因372146元远大于负荷3308元。负荷六日均低估0.34—1.44，长协六日高估1.60—1.97。重写为含20%原预测和80%联合历史扰动的封顶模型；负荷与长协采用半强度收缩中心，日前仅0.15全局加0.20块中心。六日不支持极端方向外推；不把归因当可达收益。',body='''n = len(hf)
shrink = n / (n + 4.0)
residual = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0
outcomes = np.repeat(current[None], n + 1, axis=0)
load_center = 0.5 * shrink * ratio.mean()
da_center = shrink * (0.15 * residual[:, :, 2].mean() + 0.20 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))
outcomes[1:, :, 0] = np.maximum(0.0, current[None, :, 0] * (1.0 + load_center + ratio - ratio.mean(axis=0)))
outcomes[1:, :, 1] = current[None, :, 1] + 0.5 * shrink * residual[:, :, 1].mean()
outcomes[1:, :, 2] = current[None, :, 2] + da_center + residual[:, :, 2] - residual[:, :, 2].mean(axis=0)
weights = np.r_[0.20, np.full(n, 0.80 / n)]
return expected_cap(current, upper, outcomes, weights=weights)''')
edit(5,'005：日负荷比五日高于1，实际负荷平均高1.42，当前缺额6—13小时且负荷敏感性17494元。将负荷全局校准0.25增至0.65倍样本收缩均值，保留原日前块中位数与联合残差；单日略低于1提示不作全额修正。长协负归因不直接解释为过度校准。',
 ('load_center = 0.25 * shrink * ratio.mean()','load_center = 0.65 * shrink * ratio.mean()'))
edit(6,'006：日前日均误差−5.48至14.06反复变号、四块均值−3.11至6.93，当前日前敏感性34439元。将日前中心0.15全局加0.35块改为0.25全局加0.25块，降低六日块估计的相对权重；保留误差离散度与既有长协处理，不由短期末端变化推断趋势。',
 ('da_center = shrink * (0.15 * residual[:, :, 2].mean() + 0.35 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))','da_center = shrink * (0.25 * residual[:, :, 2].mean() + 0.25 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))'))
edit(7,'007：日前平均实际减预测1.18但逐日−9.01至10.97，块均值仅−1.20至5.04，当前日前敏感性13453元。保留残差情景，将0.35纯块中心改为0.15全局加0.20块中心，使短样本形状部分回归整体；不把最后一天负误差当方向转折。',
 ('da_center = 0.35 * shrink * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6)','da_center = shrink * (0.15 * residual[:, :, 2].mean() + 0.20 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))'))
edit(8,'008：长协六日日均实际减预测均为−1.81至−2.50，具有同向证据；负荷和日前仍为主要敏感项。保留联合负荷/日前模型，为历史情景增加0.6倍样本收缩长协全局残差中心，避免逐小时小样本拟合。长协固定−3111和当前−2440元是交互敏感性，不能单独证明该校准方向优劣。',
 ('weights = np.r_[0.25, np.full(n, 0.75 / n)]','outcomes[1:, :, 1] = current[None, :, 1] + 0.6 * shrink * residual[:, :, 1].mean()\n    weights = np.r_[0.25, np.full(n, 0.75 / n)]'))
edit(9,'009：负荷平均误差仅−0.06但日负荷比0.986—1.013且正负交替，当前负荷敏感性17372元，缺额6—15小时。将负荷全局中心0.65降至0.25，保留完整中心化负荷离散和日前块中位数；均值证据弱，不据诊断正贡献直接增加有向修正。',
 ('load_center = 0.65 * shrink * ratio.mean()','load_center = 0.25 * shrink * ratio.mean()'))
edit(10,'010：负荷全局实际减预测−0.84，但六小时块为−2.30、0.30、0.46、−1.82，当前负荷敏感性17025元。将负荷0.5纯全局中心改为0.5倍全局/块各半收缩中心，避免把首末块高估平移到所有小时；六日仍不足以保留完整小时偏差，其他价格处理不变。',
 ('load_center = 0.5 * shrink * ratio.mean()','load_center = 0.5 * shrink * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))'))
record(BRANCH,WEEK,11,'011：六日负荷比1.019—1.023稳定高于1，缺额12—15小时；日前MAE148.09、五日日均为负但一天为正，固定日前归因345495元。固定模型改为20%原预测及80%联合负荷/日前扰动；负荷0.8收缩全局中心，日前0.25全局加0.15块中心以表示方向证据与较大离散并存。六日并不保证偏差延续。',body='''n = len(hf)
shrink = n / (n + 4.0)
residual = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0
outcomes = np.repeat(current[None], n + 1, axis=0)
load_center = 0.8 * shrink * ratio.mean()
da_center = shrink * (0.25 * residual[:, :, 2].mean() + 0.15 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))
outcomes[1:, :, 0] = np.maximum(0.0, current[None, :, 0] * (1.0 + load_center + ratio - ratio.mean(axis=0)))
outcomes[1:, :, 2] = current[None, :, 2] + da_center + residual[:, :, 2] - residual[:, :, 2].mean(axis=0)
weights = np.r_[0.20, np.full(n, 0.80 / n)]
return expected_cap(current, upper, outcomes, weights=weights)''')
record(BRANCH,WEEK,12,'012：六日日前实际减预测29.15—31.30，四块29.51—31.16，负荷六日也一致略低估。固定日前归因8268元、负荷3262元；缺额12—18小时。采用简单全局点校准：日前以n/(n+1)乘历史全局残差，负荷以n/(n+2)乘历史平均比率偏差；不对微小长协误差拟合。均值一致支持低维校准，但仍用样本收缩表达不确定性。',body='''n = len(hf)
residual = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0
adjusted = current.copy()
adjusted[:, 0] = np.maximum(0.0, current[:, 0] * (1.0 + n / (n + 2.0) * ratio.mean()))
adjusted[:, 2] = current[:, 2] + n / (n + 1.0) * residual[:, :, 2].mean()
return expected_cap(current, upper, adjusted[None])''')
edit(13,'013：负荷六日日均实际减预测均为正0.11—2.13，当前缺额6—11小时，负荷敏感性13816元。将负荷全局中心0.25增至0.65倍样本收缩；保留日前分块与残差分布。长协六日负偏差虽同向，但本次只修改负荷，不将长协负归因解释为过度校准证据。',
 ('load_center = 0.25 * shrink * ratio.mean()','load_center = 0.65 * shrink * ratio.mean()'))
edit(14,'014：日前六日五天负残差，四块均值全部为负，当前日前敏感性12110元；最后一天转正限制强度。日前中心由0.6倍全局/块中位数各半改为0.75倍全局0.7和块中位数0.3，略增强重复全局方向、降低局部估计比例，其余联合分布保持。',
 ('da_center = 0.6 * shrink * (0.5 * residual[:, :, 2].mean() + 0.5 * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6))','da_center = 0.75 * shrink * (0.7 * residual[:, :, 2].mean() + 0.3 * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6))'))
edit(15,'015：日前日均残差−12.81至9.46变号，MAE20.31而全局偏差仅−3.11；当前日前敏感性14781元。将日前均值中心强度0.75降至0.5，保留块结构与中心化联合扰动。小样本未支持方向全额延续，长协负敏感性不单独作为减校准依据。',
 ('da_center = 0.75 * shrink * (0.5 * residual[:, :, 2].mean() + 0.5 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))','da_center = 0.5 * shrink * (0.5 * residual[:, :, 2].mean() + 0.5 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))'))
record(BRANCH,WEEK,16,'016：负荷六日实际均高13.86—17.85，日负荷比1.081—1.105，固定负荷归因31243元，缺额13—16小时且无超额。原固定改为负荷全局比率收缩校准及联合负荷/日前残差模型；负荷用n/(n+2)中心，日前仅0.25*n/(n+4)全局中心，原预测权重0.15。负荷同向证据较强但末两日较低，不线性外推趋势。',body='''n = len(hf)
residual = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0
outcomes = np.repeat(current[None], n + 1, axis=0)
load_center = n / (n + 2.0) * ratio.mean()
da_center = 0.25 * n / (n + 4.0) * residual[:, :, 2].mean()
outcomes[1:, :, 0] = np.maximum(0.0, current[None, :, 0] * (1.0 + load_center + ratio - ratio.mean(axis=0)))
outcomes[1:, :, 2] = current[None, :, 2] + da_center + residual[:, :, 2] - residual[:, :, 2].mean(axis=0)
weights = np.r_[0.15, np.full(n, 0.85 / n)]
return expected_cap(current, upper, outcomes, weights=weights)''')
edit(17,'017：负荷MAE23.31、实际减预测均值仅0.86，但所有日均比率1.016—1.089，说明比率中心与绝对负荷均值不能互换；固定负荷归因97706元、当前80486元。将负荷乘法建模改成加法残差，中心为0.5倍收缩的全局/六小时块各半，保留同日负荷/日前联合扰动。日前仍是最大敏感项，但本次集中消除分母对负荷中心的影响，六日不支持固定正向比例。',
 ('load_center = 0.75 * shrink * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))','load_center = 0.5 * shrink * (0.5 * residual[:, :, 0].mean() + 0.5 * np.repeat(residual[:, :, 0].reshape(n, 4, 6).mean(axis=(0, 2)), 6))'),
 ('outcomes[1:, :, 0] = np.maximum(0.0, current[None, :, 0] * (1.0 + load_center + ratio - load_hour_mean))','outcomes[1:, :, 0] = np.maximum(0.0, current[None, :, 0] + load_center + residual[:, :, 0] - residual[:, :, 0].mean(axis=0))'))
edit(18,'018：负荷MAE5.34而均值−0.65，日前MAE24.06而均值−0.36；当前两项敏感性21738和18896元，缺额7—11及超额0—6小时并存。中心已有分块收缩，将原预测点权重0.25降至0.15，联合残差权重升为0.85；突出双侧离散而不加大有向修正，六日尾部仍不确定。',
 ('weights = np.r_[0.25, np.full(n, 0.75 / n)]','weights = np.r_[0.15, np.full(n, 0.85 / n)]'))
edit(19,'019：日负荷比六日均1.015—1.033，末日与首日接近，无持续上升证据；当前负荷敏感性12020元、缺额7—14小时。将0.75倍全局/最近三日混合中心改为全局均值的样本收缩中心，增强反复出现的正偏差同时去除近三日额外权重；仍保留原残差分布。',
 ('load_center = 0.75 * shrink * (0.5 * ratio.mean() + 0.5 * ratio[-min(n, 3):].mean())','load_center = shrink * ratio.mean()'))
edit(20,'020：负荷全局实际减预测约−0.01，第四日−2.45与其余日小幅正值并存，当前负荷敏感性14350元。将0.75倍全局/近三日均值中心改为0.25全局收缩均值，避免单个负误差经近期权重形成有向校准；保留离散情景，均值接近零不等于没有数量风险。',
 ('load_center = 0.75 * shrink * (0.5 * ratio.mean() + 0.5 * ratio[-min(n, 3):].mean())','load_center = 0.25 * shrink * ratio.mean()'))
edit(21,'021：六日日负荷比1.012—1.035，负荷实际平均高4.23，当前缺额9—15小时、负荷敏感性15065元。保持全局中位数/块均值混合及0.85幅度，将负荷中心收缩从n/(n+4)改为n/(n+2)，对重复同向偏差更快校准；不改变日前近零中心或外推末两日升幅。',
 ('load_center = 0.85 * shrink * (0.5 * np.median(ratio.mean(axis=1)) + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))','load_center = 0.85 * n / (n + 2.0) * (0.5 * np.median(ratio.mean(axis=1)) + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))'))
edit(22,'022：负荷全局实际减预测0.16却首末六小时块为2.28与−1.92，当前负荷敏感性14095元；当前日前敏感性25743元更大但已有分块处理。负荷0.5纯全局中心改为0.5倍全局/块各半收缩中心，表示相反时段偏差而不扩大总体强度。六日块形状仍需收缩。',
 ('load_center = 0.5 * shrink * ratio.mean()','load_center = 0.5 * shrink * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))'))
edit(23,'023：日前MAE132.50、日均残差在−55.16至35.43间反复变号，当前日前敏感性212308元。原中心含近三日均值，改用全窗口均值与六小时块各半，维持0.5样本收缩强度和联合残差；不将短窗末端单次负价误差当持久状态。',
 ('da_center = 0.5 * shrink * (0.5 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6) + 0.5 * residual[-min(n, 3):, :, 2].mean())','da_center = 0.5 * shrink * (0.5 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6) + 0.5 * residual[:, :, 2].mean())'))
edit(24,'024：六日日均实际负荷全部低于预测2.27—23.81，但第四日日均比率3.670、其他两日也大于1，乘法平均无法代表绝对偏差。当前负荷敏感性96373元且缺额和超额并存。将负荷改为加法残差，中心为0.6倍收缩日均残差中位数，保持与日前同日配对及全部中心化离散；减轻比率分母影响并避免单日−23.81支配中心，未来方向仍不保证。',
 ('load_center = 0.5 * shrink * ratio.mean()','load_center = 0.6 * shrink * np.median(residual[:, :, 0].mean(axis=1))'),
 ('outcomes[1:, :, 0] = np.maximum(0.0, current[None, :, 0] * (1.0 + load_center + ratio - load_hour_mean))','outcomes[1:, :, 0] = np.maximum(0.0, current[None, :, 0] + load_center + residual[:, :, 0] - residual[:, :, 0].mean(axis=0))'))
record(BRANCH,WEEK,25,'025：负荷六日比率1.054逐渐至约1.09，末三日接近；日前六日日均实际减预测4.84—12.33均正，长协均负。固定负荷归因25516元、缺额16—20小时。采用点校准：负荷n/(n+2)乘全窗与最近三日平均比率各半，日前n/(n+3)全局残差，长协0.5*n/(n+4)全局残差；体现近期水平但不外推线性增长，样本收缩保留不确定性。',body='''n = len(hf)
residual = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0
adjusted = current.copy()
load_center = n / (n + 2.0) * (0.5 * ratio.mean() + 0.5 * ratio[-min(n, 3):].mean())
adjusted[:, 0] = np.maximum(0.0, current[:, 0] * (1.0 + load_center))
adjusted[:, 1] = current[:, 1] + 0.5 * n / (n + 4.0) * residual[:, :, 1].mean()
adjusted[:, 2] = current[:, 2] + n / (n + 3.0) * residual[:, :, 2].mean()
return expected_cap(current, upper, adjusted[None])''')
edit(26,'026：长协六日日均实际减预测1.18—2.42、四块1.56—1.81均正，现模型未校准长协。固定长协归因1269元而当前−21元，不据此判定校准优劣；重复同向误差支持增加0.65倍样本收缩全局长协中心，保留负荷/日前联合扰动且不新增小时形状估计。',
 ('weights = np.r_[0.25, np.full(n, 0.75 / n)]','outcomes[1:, :, 1] = current[None, :, 1] + 0.65 * shrink * residual[:, :, 1].mean()\n    weights = np.r_[0.25, np.full(n, 0.75 / n)]'))
edit(27,'027：负荷MAE5.50、前四日日均正而末两日负，全局均值0.53不能代表稳定方向；当前负荷敏感性15743元远高日前1498元。负荷中心0.5降至0.25倍全局收缩，保留全部联合扰动与长协情景。末两日不单独证明新状态，改动只弱化均值外推。',
 ('load_center = 0.5 * shrink * ratio.mean()','load_center = 0.25 * shrink * ratio.mean()'))
edit(28,'028：日前六日日均误差13.30至−18.85而全局−0.29、块均值−2.25至2.01，当前日前敏感性12502元；更支持离散而非稳定块中心。日前0.5全局/块中心改为0.25收缩全局中心，保持完整中心化残差；不由末日单次较大负误差推断趋势。',
 ('da_center = 0.5 * shrink * (0.5 * residual[:, :, 2].mean() + 0.5 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))','da_center = 0.25 * shrink * residual[:, :, 2].mean()'))
edit(29,'029：日前六日日均实际减预测五日非负、整体4.00，块0.26、7.17、−1.16、9.73；当前日前敏感性21829元大于负荷13163元。日前0.5纯块中心改为0.65倍全局/块各半收缩中心，增加重复整体方向同时削弱块间差异；保留10%原预测权重与联合离散，一日负值限制确定性判断。',
 ('da_center = 0.5 * shrink * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6)','da_center = 0.65 * shrink * (0.5 * residual[:, :, 2].mean() + 0.5 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))'))
edit(30,'030：负荷六日日均实际减预测1.59—6.60均正，六小时块2.16、3.73、4.49、5.46逐块升高；当前负荷敏感性14080元、缺额6—15小时。将负荷全局中心改为0.75全局加0.25块收缩中心，总强度不变，以有限形状替代全日同幅比例；六日不足以支持全小时拟合或末日高值持续。',
 ('load_center = 1.0 * shrink * ratio.mean()','load_center = shrink * (0.75 * ratio.mean() + 0.25 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))'))
edit(31,'031：日前日均残差−16.21至3.64，末六小时块−14.76而首两块为正，当前日前敏感性11845元。将0.5倍全局/最近三日中心改为0.5倍全局/六小时块中心，取消单个近期大负误差的重复加权并有限表达时段差异；六日不支持全小时校准。',
 ('da_center = 0.5 * shrink * (0.5 * residual[:, :, 2].mean() + 0.5 * residual[-min(n, 3):, :, 2].mean())','da_center = 0.5 * shrink * (0.5 * residual[:, :, 2].mean() + 0.5 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))'))
edit(32,'032：日负荷比后四日稳定0.983—0.985，首日1.004；当前超额1—5小时且负荷敏感性12340元。负荷中心改为0.75*n/(n+3)乘全窗/最近三日比率均值各半，有限表达重复近期低值而不线性外推；保留日前块中位数和联合扰动，六日变化也可能偶然。',
 ('load_center = 0.6 * shrink * ratio.mean()','load_center = 0.75 * n / (n + 3.0) * (0.5 * ratio.mean() + 0.5 * ratio[-min(n, 3):].mean())'))
edit(33,'033：负荷六日五日日均实际减预测为正0.40—2.81，当前负荷敏感性14913元、缺额5—12小时。负荷混合中位数/块中心强度由0.5增至0.7，仍用n/(n+4)收缩和原联合扰动；首日负误差及末日幅度较小使全额校准缺乏证据。',
 ('load_center = 0.5 * shrink * (0.5 * np.median(ratio.mean(axis=1)) + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))','load_center = 0.7 * shrink * (0.5 * np.median(ratio.mean(axis=1)) + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))'))
edit(34,'034：负荷MAE3.57而全局实际减预测−0.32、日前MAE13.05而均值−0.70；当前负荷敏感性12423元大于日前7799元，缺额6—11和超额1—8小时均有。将原预测权重0.25减至0.15，历史联合离散权重增至0.85，保留弱中心；关注双侧分布而不由接近零均值推断无风险。',
 ('weights = np.r_[0.25, np.full(n, 0.75 / n)]','weights = np.r_[0.15, np.full(n, 0.85 / n)]'))
edit(35,'035：日前六日日均实际减预测全部为负−2.26至−9.15，但末六小时块均值3.08，当前日前敏感性28593元为最大项。将0.5纯块中心改为0.75倍全局/块各半收缩中心，加强重复全局偏差同时降低块间差异；保留联合残差，不假设每个小时都偏负。',
 ('da_center = 0.5 * shrink * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6)','da_center = 0.75 * shrink * (0.5 * residual[:, :, 2].mean() + 0.5 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))'))
edit(36,'036：日前MAE25.94但日均残差仅−6.57至6.93，当前日前敏感性37437元高于负荷14931元。已有中位数中心可保留，将原预测点权重0.25降至0.10、同日负荷/日前残差权重增至0.90，表示中心外不确定性；六日分布估计有限，不把敏感性视为可回收收益。',
 ('weights = np.r_[0.25, np.full(n, 0.75 / n)]','weights = np.r_[0.10, np.full(n, 0.90 / n)]'))
edit(37,'037：日前六日五日日均残差为正1.08—7.55，四块仍正负交替；当前日前敏感性17050元。将0.5纯块中位数中心改为0.65倍全局均值/块中位数各半收缩中心，有限增强反复全局方向并保留时段区别；首日负误差提示不全额修正。',
 ('da_center = 0.5 * shrink * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6)','da_center = 0.65 * shrink * (0.5 * residual[:, :, 2].mean() + 0.5 * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6))'))
edit(38,'038：日前前五日日均残差−3.01至4.52、末日−13.71，六日总体−0.69，当前日前敏感性14513元。将原中心的最近三日均值替换为全窗口均值，继续与日均中位数各半及0.5收缩，保留末日作为联合扰动情景；单日异常不支持近期中心平移。',
 ('da_center = 0.5 * shrink * (0.5 * np.median(residual[:, :, 2].mean(axis=1)) + 0.5 * residual[-min(n, 3):, :, 2].mean())','da_center = 0.5 * shrink * (0.5 * np.median(residual[:, :, 2].mean(axis=1)) + 0.5 * residual[:, :, 2].mean())'))
record(BRANCH,WEEK,39,'039：固定模型日前归因51938元大于负荷4066元；日前MAE22.02且六日日均实际减预测−10.59至7.60变号，负荷MAE仅0.99。引入20%原预测与80%联合历史扰动，负荷0.25全局收缩中心、日前0.5倍全局/块各半收缩中心；长协近零均值不作方向拟合，负归因仅为交互敏感性。六日不足以确定未来价差方向。',body='''n = len(hf)
shrink = n / (n + 4.0)
residual = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0
outcomes = np.repeat(current[None], n + 1, axis=0)
load_center = 0.25 * shrink * ratio.mean()
da_center = 0.5 * shrink * (0.5 * residual[:, :, 2].mean() + 0.5 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))
outcomes[1:, :, 0] = np.maximum(0.0, current[None, :, 0] * (1.0 + load_center + ratio - ratio.mean(axis=0)))
outcomes[1:, :, 2] = current[None, :, 2] + da_center + residual[:, :, 2] - residual[:, :, 2].mean(axis=0)
weights = np.r_[0.20, np.full(n, 0.80 / n)]
return expected_cap(current, upper, outcomes, weights=weights)''')
edit(40,'040：负荷MAE4.72而全局实际减预测−0.10，当前负荷敏感性19803元远大于日前691元；缺额6—14和超额0—5小时并存。保留仅负荷随机情景，将原预测点权重0.20改为0.10、历史负荷扰动权重0.90，避免均值接近零时忽略数量两侧损失；不对小幅价格误差新增拟合。',
 ('weights = np.r_[0.20, np.full(n, 0.80 / n)]','weights = np.r_[0.10, np.full(n, 0.90 / n)]'))
edit(41,'041：日前六日五日日均实际减预测为负，四块均值全为负−8.24至−2.55，当前日前敏感性11613元。将0.65纯块中位数中心改为0.75倍全局均值/块中位数各半收缩中心，增强反复全局方向同时降低单块依赖；一天正误差限制修正幅度。',
 ('da_center = 0.65 * shrink * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6)','da_center = 0.75 * shrink * (0.5 * residual[:, :, 2].mean() + 0.5 * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6))'))
edit(42,'042：日前MAE24.57、全局实际减预测−0.81而日均−8.17至9.74，当前日前敏感性29079元大于负荷14601元。保留已有0.4弱中心，将原预测点权重0.25降至0.15、联合历史扰动增至0.85；对离散风险加权而不强化不稳定方向，六日无法确定未来误差分布。',
 ('weights = np.r_[0.25, np.full(n, 0.75 / n)]','weights = np.r_[0.15, np.full(n, 0.85 / n)]'))
record(BRANCH,WEEK,43,'043：日前六日日均实际减预测32.26—33.46稳定为正，负荷3.01—3.77均正，长协1.91—3.53均正；固定日前归因8118元、负荷5952元，缺额15—21小时。固定改为低维点校准：日前n/(n+1)全局残差，负荷n/(n+2)平均比率偏差，长协n/(n+3)全局残差。六日同向支持中心修正，保留不同收缩强度而不刻画未证实时段或趋势。',body='''n = len(hf)
residual = ha - hf
ratio = safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0
adjusted = current.copy()
adjusted[:, 0] = np.maximum(0.0, current[:, 0] * (1.0 + n / (n + 2.0) * ratio.mean()))
adjusted[:, 1] = current[:, 1] + n / (n + 3.0) * residual[:, :, 1].mean()
adjusted[:, 2] = current[:, 2] + n / (n + 1.0) * residual[:, :, 2].mean()
return expected_cap(current, upper, adjusted[None])''')
edit(44,'044：长协六日日均实际减预测−1.25至−1.68、四块−1.32至−1.79，原代码没有长协校准。增加0.65倍样本收缩长协全局残差中心，保留负荷/日前联合分布；固定长协−3481元和当前−20元是受控交互敏感性，不等同于过校准或收益预报，重复误差方向才是此次依据。',
 ('weights = np.r_[0.25, np.full(n, 0.75 / n)]','outcomes[1:, :, 1] = current[None, :, 1] + 0.65 * shrink * residual[:, :, 1].mean()\n    weights = np.r_[0.25, np.full(n, 0.75 / n)]'))
edit(45,'045：负荷全局实际减预测0.01，日均−1.49至1.71变号，首块1.65与第二块−1.20相反；当前负荷敏感性18688元。将负荷0.5纯块中心改为0.5倍全局/块各半收缩中心，减少六日块形状的确定性而保留全部残差；日前为最大敏感项且已有分块模型，本次不扩大其方向校准。',
 ('load_center = 0.5 * shrink * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6)','load_center = 0.5 * shrink * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))'))
edit(46,'046：负荷六日日均−2.21至1.47反复变号、四块0.56、−1.79、0.53、−0.91，当前负荷敏感性17503元。将负荷中心的最近三日均值改为六小时块均值，与全局各半、0.5收缩强度不变；以有限时段结构取代缺少连续证据的近期加权，保留双侧残差。',
 ('load_center = 0.5 * shrink * (0.5 * ratio.mean() + 0.5 * ratio[-min(n, 3):].mean())','load_center = 0.5 * shrink * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))'))
edit(47,'047：负荷固定归因151316元、当前77554元仍主导，既有总量比率分块中心及负荷分布保留。日前六日日均实际减预测7.05—9.90、四块7.59—9.57一致为正，原中心为0；将其改为0.65倍样本收缩全局残差，补充反复出现的小幅价差偏移。当前日前敏感性1950元不代表可实现收益，也不据其较小而忽略稳定方向。',
 ('da_center = 0.0','da_center = 0.65 * shrink * residual[:, :, 2].mean()'))
edit(48,'048：长协六日日均实际减预测0.71—1.70均正，当前长协输入敏感性597元；日前34434元为主且已有联合误差模型。增加0.65倍样本收缩长协全局中心，避免逐小时拟合并保留其他代码；固定长协负归因不构成放弃同向误差证据的理由，未来偏差仍有不确定性。',
 ('weights = np.r_[0.25, np.full(n, 0.75 / n)]','outcomes[1:, :, 1] = current[None, :, 1] + 0.65 * shrink * residual[:, :, 1].mean()\n    weights = np.r_[0.25, np.full(n, 0.75 / n)]'))
edit(49,'049：负荷全局实际减预测−0.08，首日−2.60与末日1.63相抵、其余接近零；当前负荷敏感性14347元，缺额3—12和超额1—6小时并存。将负荷中心由全强度降至0.25倍样本收缩全局均值，保留负荷分布而避免噪声形成有向修正；均值近零不是风险近零。',
 ('load_center = shrink * ratio.mean()','load_center = 0.25 * shrink * ratio.mean()'))
edit(50,'050：日前前四日日均残差为负、后两日8.46及4.62为正，当前日前敏感性24393元高于负荷14564元。保留0.25弱全局日前中心，将原预测点权重0.25改为0.15、历史联合扰动权重0.85，让两侧价差和数量误差参与决策；六日不证明转折会延续。',
 ('weights = np.r_[0.25, np.full(n, 0.75 / n)]','weights = np.r_[0.15, np.full(n, 0.85 / n)]'))
