"""Kov: week 18, explicitly authored changes from six-day permitted packets."""
from record_fourteen_day_proposals import record

B = 'with_attribution'
W = 18

record(B,W,1,'日前日均实际减预测五天为负，六日均值−17.65但MAE145.45；固定归因日前29.30万元、当前输入敏感性24.01万元，说明应保留价格不确定性而非视为可得收益；将已有日前稳健日均中心系数0.25增至0.40，保留分时项及联合残差，六日不足以假设偏差持续。',edits=[('0.25 * np.median(e[:, :, 2].mean(axis=1))','0.40 * np.median(e[:, :, 2].mean(axis=1))')])
record(B,W,2,'六日负荷比例均大于1且均值约1.008；四时块残差0.37/2.97/1.39/−0.30MW，固定货币归因仅负荷2.41万元、价差方向无误；负荷中心全局/时块权重由各半改为0.25/0.75以表示时段差异，保留收缩及残差，六日时块差异仍可能偶然。',edits=[('0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6)','0.25 * ratio.mean() + 0.75 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6)')])
record(B,W,3,'负荷六日比例0.904—0.930，均为高估；固定负荷归因27.37万元、当前负荷输入敏感性9.53万元，日前误差仍大且方向不稳；仅将负荷中心样本收缩n/(n+2)改为n/(n+1)，加强有重复证据的负荷下调，保留日前不确定性，不把归因差额作可达收益。',edits=[('1.0 * (n / (n + 2.0))','1.0 * (n / (n + 1.0))')])
record(B,W,4,'负荷MAE1.21MW，日前MAE136.79且五日日均为负；固定日前归因28.91万元，价差误向3—10小时/日；从固定策略改为原预测30%与70%同日配对负荷/日前残差情景，日前中心采用收缩全局及六小时块均值，负荷仅轻度中心修正；不把最后一天反向或六日均值当作稳定趋势。',body='''
n = len(hf)
e = ha - hf
r = safe_ratio(ha[:, :, 0], hf[:, :, 0]) - 1.0
shrink = n / (n + 4.0)
x = np.repeat(current[None], n + 1, axis=0)
lc = 0.25 * shrink * r.mean()
dc = shrink * (0.30 * e[:, :, 2].mean() + 0.30 * np.repeat(e[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))
x[1:, :, 0] = np.maximum(0.0, current[None, :, 0] * (1.0 + lc + r - r.mean(axis=0)))
x[1:, :, 2] = current[None, :, 2] + dc + e[:, :, 2] - e[:, :, 2].mean(axis=0)
return expected_cap(current, upper, x, weights=np.r_[0.30, np.full(n, 0.70 / n)])
''')
record(B,W,5,'负荷六日实际/预测1.075逐步降至1.026，缺额成本1.81万元且负荷归因2.13万元；日前归因12.10万元但日均正负混合；保留联合情景，仅把负荷中心改为全窗与最近三日稳健中心各半，兼顾持续低估及幅度减小，不能据六日外推持续下降。',edits=[('lc = (n / (n + 1.5)) * (0.5 * np.median(r.mean(axis=1)) + 0.5 * np.repeat(np.median(r.reshape(n, 4, 6).mean(axis=2), axis=0), 6))','lc = (n / (n + 1.5)) * (0.25 * np.median(r.mean(axis=1)) + 0.25 * np.repeat(np.median(r.reshape(n, 4, 6).mean(axis=2), axis=0), 6) + 0.25 * np.median(r[-3:].mean(axis=1)) + 0.25 * np.repeat(np.median(r[-3:].reshape(min(n, 3), 4, 6).mean(axis=2), axis=0), 6))')])
record(B,W,6,'日前实际减预测连续六日−29至−43，四时块亦全负，固定日前归因4.81万元；负荷偏差波动且负荷归因18.74万元，仍需原负荷分布；仅将日前中心全局/时块系数0.25/0.10增至0.70/0.15，保持样本收缩，六日不能保证之后偏差恒定。',edits=[('0.25 * residual[:, :, 2].mean() + 0.10 * np.repeat','0.70 * residual[:, :, 2].mean() + 0.15 * np.repeat')])
record(B,W,7,'负荷比例六日0.923—0.941，保留已有强负荷修正；日前六日均值近零但末两日误向各7小时、日前归因主要落在末两日，不能证明新趋势；将日前中心从均值改为逐日及逐块中位数，保留完整残差离散度以减轻少数大误差支配中心。',edits=[('0.15 * residual[:, :, 2].mean() + 0.20 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6)','0.15 * np.median(residual[:, :, 2].mean(axis=1)) + 0.20 * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6)')])
record(B,W,8,'日前日均实际减预测六日均负（−13.65至−74.29），固定日前归因16.93万元、当前敏感性15.08万元；负荷比例约0.98且已有校准；只把日前中心系数0.5增至0.8，保留小样本收缩和残差，避免把负敏感性或可见收益作策略选择依据。',edits=[('da_center = 0.5 * shrink','da_center = 0.8 * shrink')])
record(B,W,9,'负荷五日实际减预测为负，负荷归因4.57万元而日前仅872元；已有负荷中心较轻，实际超量成本1.10万元；将负荷中心系数0.70增至0.90以温和增强下调，仍保留收缩和波动，当前六日不能确认稳定小时形状。',edits=[('load_center = 0.70 * shrink','load_center = 0.90 * shrink')])
record(B,W,10,'负荷平均实际减预测仅+0.32MW但比例日均多为正，负荷MAE22.43且固定负荷归因19.04万元；预测负荷范围100.90—292.93，比例变换会改变异质负荷时段误差权重；改用MW加性负荷中心及按小时去均值残差，保留既有价格情景，六日不足以确认误差随负荷等比例。',edits=[('load_center = 0.35 * shrink * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))','load_center = 0.35 * shrink * (0.5 * residual[:, :, 0].mean() + 0.5 * np.repeat(residual[:, :, 0].reshape(n, 4, 6).mean(axis=(0, 2)), 6))'),('current[None, :, 0] * (1.0 + load_center + ratio - load_hour_mean)','current[None, :, 0] + load_center + residual[:, :, 0] - residual[:, :, 0].mean(axis=0)')])

record(B,W,11,'日前四时块实际减预测+71/−47/−26/+104，整体+25.69掩盖相反时段；日前固定归因15.63万元与负荷14.79万元接近；保持联合残差和负荷代码，将日前稳健中心的全局/时块权重0.5/0.5改为0.25/0.75，保留原收缩，六日时段关系仍不确定。',edits=[('0.5 * np.median(residual[:, :, 2].mean(axis=1)) + 0.5 * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6)','0.25 * np.median(residual[:, :, 2].mean(axis=1)) + 0.75 * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6)')])
record(B,W,12,'负荷实际减预测六日13.05—13.85MW，标准差1.70，日前亦六日约+30；固定负荷归因2.58万元而当前输入敏感性负值不代表过度校准；基于重复负荷证据将加性负荷中心n/(n+2)改为n/(n+1)，保留价格和分布，未来偏差幅度仍可能变化。',edits=[('current[:, 0] + n / (n + 2.0) * residual[:, :, 0].mean()','current[:, 0] + n / (n + 1.0) * residual[:, :, 0].mean()')])
record(B,W,13,'负荷MAE0.80MW，日前日均正负交错但MAE20.55；固定日前归因1.84万元高于负荷0.91万元，LT实际减预测六日约−1.2；从固定改为25%原预测及75%配对加性负荷/日前残差，使用轻量中心并收缩LT均值，有限样本不能把误向少量小时视为稳定方向。',body='''
n = len(hf)
e = ha - hf
s = n / (n + 4.0)
x = np.repeat(current[None], n + 1, axis=0)
x[1:, :, 0] = np.maximum(0.0, current[None, :, 0] + 0.35 * s * e[:, :, 0].mean() + e[:, :, 0] - e[:, :, 0].mean(axis=0))
x[1:, :, 1] = current[None, :, 1] + 0.75 * s * e[:, :, 1].mean()
x[1:, :, 2] = current[None, :, 2] + 0.20 * s * e[:, :, 2].mean() + e[:, :, 2] - e[:, :, 2].mean(axis=0)
return expected_cap(current, upper, x, weights=np.r_[0.25, np.full(n, 0.75 / n)])
''')
record(B,W,14,'负荷连续低估3.52—4.37MW、LT连续高估2.22—2.92；日前日均前负后正，固定日前归因22.50万元且每日误向4—9小时；从固定改为带原预测25%权重的配对残差情景，对负荷/LT采用收缩均值、日前仅弱六时块中心，不外推日前符号变化。',body='''
n = len(hf)
e = ha - hf
s = n / (n + 4.0)
x = np.repeat(current[None], n + 1, axis=0)
lc = n / (n + 1.0) * e[:, :, 0].mean()
dc = 0.25 * s * np.repeat(e[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6)
x[1:, :, 0] = np.maximum(0.0, current[None, :, 0] + lc + e[:, :, 0] - e[:, :, 0].mean(axis=0))
x[1:, :, 1] = current[None, :, 1] + 0.75 * s * e[:, :, 1].mean()
x[1:, :, 2] = current[None, :, 2] + dc + e[:, :, 2] - e[:, :, 2].mean(axis=0)
return expected_cap(current, upper, x, weights=np.r_[0.25, np.full(n, 0.75 / n)])
''')
record(B,W,15,'负荷四日日均低估、另两日接近零，六日均值+0.64MW且四块均正；固定负荷归因2.09万元占主导，缺额成本5243元高于超量1682元；将已有稳健负荷中心0.35温和增至0.50，价格原样且保留收缩，不因小幅均差假设强趋势。',edits=[('load_center = 0.35 * shrink','load_center = 0.50 * shrink')])
record(B,W,16,'负荷六日均低估14.54—15.90MW、标准差1.87，固定负荷归因2.86万元且已有加性修正；日前日均正负混合；把原预测情景权重15%降至5%、校准情景升至95%，减少对反复低估的原负荷锚定，保留残差并承认偏差可能消退。',edits=[('weights = np.r_[0.15, np.full(n, 0.85 / n)]','weights = np.r_[0.05, np.full(n, 0.95 / n)]')])
record(B,W,17,'负荷波动大且末日比例均值12.95，已有加性表示应保留；LT实际减预测连续2.70—3.00，日前也六日负均差，固定LT负归因−1200元含交互不代表应反向校准；仅将LT中心系数0.75增至1.0并保留样本收缩，六日不能确定长期幅度。',edits=[('0.75 * shrink * residual[:, :, 1].mean()','1.0 * shrink * residual[:, :, 1].mean()')])
record(B,W,18,'负荷平均−0.49MW但MAE19.15，固定负荷归因13.92万元；日前均值−1.66但末两日约+8.4，与前几日相反，四块也异号；仅把日前中心0.5降至0.25并保留完整残差，减轻短窗中心的不确定性，当前敏感性2.80万元不当作可达收益。',edits=[('da_center = 0.5 * shrink','da_center = 0.25 * shrink')])
record(B,W,19,'负荷五日日均低估而第三日高估，固定负荷归因6.23万元中4.97万元集中第三日，实际超量成本5.99万元；不能把单日贡献等同稳定负荷偏差；从固定改为配对加性残差并用稳健负荷中心、轻量日前中心及收缩LT均值，保留25%原预测作为有限历史锚。',body='''
n = len(hf)
e = ha - hf
s = n / (n + 4.0)
x = np.repeat(current[None], n + 1, axis=0)
lc = 0.60 * s * np.median(e[:, :, 0].mean(axis=1))
dc = 0.25 * s * e[:, :, 2].mean()
x[1:, :, 0] = np.maximum(0.0, current[None, :, 0] + lc + e[:, :, 0] - e[:, :, 0].mean(axis=0))
x[1:, :, 1] = current[None, :, 1] + 0.75 * s * e[:, :, 1].mean()
x[1:, :, 2] = current[None, :, 2] + dc + e[:, :, 2] - e[:, :, 2].mean(axis=0)
return expected_cap(current, upper, x, weights=np.r_[0.25, np.full(n, 0.75 / n)])
''')
record(B,W,20,'负荷实际减预测六日皆负（−14.06至−0.30MW），超量成本4.36万元且固定负荷归因17.35万元；比例均值交错但加性负荷中心仅0.15；将其提升至0.60，保留收缩和原加性残差以表达高波动，不把六日均差当确定负荷下降趋势。',edits=[('load_center = 0.15 * shrink','load_center = 0.60 * shrink')])

record(B,W,21,'负荷日均由+14.13变为+2.91且第五日−7.40，比例六日均大于1，二者信号不同；固定负荷归因17.26万元且第五日7.81万元，MAE23.08；将负荷中心及情景改为加性MW的稳健全局/时块估计，避免比例分母放大低预测小时，保留原收缩和价格，不假定偏差单调。',edits=[('load_center = 1.0 * n / (n + 2.0) * (0.5 * np.median(ratio.mean(axis=1)) + 0.5 * np.repeat(np.median(ratio.reshape(n, 4, 6).mean(axis=2), axis=0), 6))','load_center = 1.0 * n / (n + 2.0) * (0.5 * np.median(residual[:, :, 0].mean(axis=1)) + 0.5 * np.repeat(np.median(residual[:, :, 0].reshape(n, 4, 6).mean(axis=2), axis=0), 6))'),('current[None, :, 0] * (1.0 + load_center + ratio - load_hour_mean)','current[None, :, 0] + load_center + residual[:, :, 0] - residual[:, :, 0].mean(axis=0)')])
record(B,W,22,'日前连续六日实际减预测−35.55至−37.36且已有强均值修正；负荷日均正负交错、MAE16.09，固定负荷归因10.01万元仍最大；将负荷比例中心和残差替换为加性MW稳健中心与去小时均值残差，保留日前已重复的均值修正，六日无法确认负荷误差按比例缩放。',edits=[('load_center = 0.8 * shrink * (0.5 * np.median(ratio.mean(axis=1)) + 0.5 * np.repeat(np.median(ratio.reshape(n, 4, 6).mean(axis=2), axis=0), 6))','load_center = 0.8 * shrink * (0.5 * np.median(residual[:, :, 0].mean(axis=1)) + 0.5 * np.repeat(np.median(residual[:, :, 0].reshape(n, 4, 6).mean(axis=2), axis=0), 6))'),('current[None, :, 0] * (1.0 + load_center + ratio - load_hour_mean)','current[None, :, 0] + load_center + residual[:, :, 0] - residual[:, :, 0].mean(axis=0)')])
record(B,W,23,'负荷五日日均为负，四时块全负、六日均差−4.96MW；固定负荷归因17.07万元，超量成本3.35万元；日前连续正偏已有较强修正；仅将加性负荷中心0.3增至0.7，保留收缩与残差，不用当前输入敏感性代替部署损失。',edits=[('lc = 0.3 * n / (n + 4.0)','lc = 0.7 * n / (n + 4.0)')])
record(B,W,24,'负荷六日均高估11.76—12.71MW，标准差1.74且负荷固定归因17.80万元；日前MAE105.21不宜同等确定；把原预测情景的负荷也加上既有稳健负荷中心，保留该情景原日前价格及总权重，避免25%样本仍使用重复高估负荷；收缩中心仍允许短窗不确定性。',edits=[('weights = np.r_[0.25, np.full(n, 0.75 / n)]','outcomes[0, :, 0] = np.maximum(0.0, current[:, 0] + load_center)\n    weights = np.r_[0.25, np.full(n, 0.75 / n)]')])
record(B,W,25,'负荷约+14.80MW且此前已强加性修正；日前六日实际减预测+10.15至+12.77，MAE11.54且归因2551元；仅将日前均值收缩n/(n+3)改为n/(n+1)，依重复符号调整，当前负荷负敏感性不作为过校准证据，之后偏差仍可能变动。',edits=[('current[:, 2] + n / (n + 3.0) * residual[:, :, 2].mean()','current[:, 2] + n / (n + 1.0) * residual[:, :, 2].mean()')])
record(B,W,26,'负荷首日均差+6.40随后五日−1.11至−0.36，六日均值被首日拉正，固定负荷归因2.36万元；将加性负荷中心全局及块均值改为跨日中位数，保留完整残差表达首日大误差，不能认定首日不会再现；日前和LT原校准保留。',edits=[('0.5 * residual[:, :, 0].mean() + 0.5 * np.repeat(residual[:, :, 0].reshape(n, 4, 6).mean(axis=(0, 2)), 6)','0.5 * np.median(residual[:, :, 0].mean(axis=1)) + 0.5 * np.repeat(np.median(residual[:, :, 0].reshape(n, 4, 6).mean(axis=2), axis=0), 6)')])
record(B,W,27,'负荷六日日均实际减预测全负（−28.51至−5.66），四时块亦负；固定负荷归因26.63万元而日前0.89万元，超量成本3.35万元；将稳健负荷中心n/(n+3)改为n/(n+1.5)，增强重复方向校准且保留分布，六日不足以固定偏差幅度。',edits=[('load_center = 1.0 * n / (n + 3.0)','load_center = 1.0 * n / (n + 1.5)')])
record(B,W,28,'负荷日均三正三负、整体−0.09MW，时块差异仅−1.77至+1.22，固定负荷归因2.88万元体现波动；将负荷时块中心系数0.5降至0.25，保留未压缩残差及已重复的LT正偏修正，避免把有限时块样本当强偏置。',edits=[('load_center = 0.5 * shrink','load_center = 0.25 * shrink')])
record(B,W,29,'负荷五日日均实际减预测为正、总体+0.70，固定负荷归因2.82万元，价格归因各304元且仅一日误向；将负荷中心系数0.25增至0.50，保留残差及原较小价格校准，温和回应重复低估而不外推六日强趋势。',edits=[('load_center = 0.25 * shrink','load_center = 0.50 * shrink')])
record(B,W,30,'负荷六日均差+2.62至+5.62、各时块均正，缺额成本9025元超过超量1523元，固定负荷归因2.01万元；仅将负荷中心收缩由n/(n+3)改为n/(n+1)，保留价格使用原s及全部残差，避免把日前混合均差与稳定负荷证据同等处理。',edits=[('lc = s * (0.5 * e[:, :, 0].mean()','lc = n / (n + 1.0) * (0.5 * e[:, :, 0].mean()')])

record(B,W,31,'LT实际减预测六日均负（−2.43至−0.47），原策略只保留LT零中心残差；负荷固定归因3.63万元和日前1.64万元仍主导，但不支持忽略重复LT偏差；在LT情景中加入0.75倍样本收缩均值，保留全部原负荷/日前及LT残差，货币归因42.69元不等于校准收益。',edits=[('outcomes[1:, :, 1] = current[None, :, 1] + residual[:, :, 1] - residual[:, :, 1].mean(axis=0)','outcomes[1:, :, 1] = current[None, :, 1] + 0.75 * shrink * residual[:, :, 1].mean() + residual[:, :, 1] - residual[:, :, 1].mean(axis=0)')])
record(B,W,32,'日前实际减预测六日−8.45至−14.29且四块均约−11，MAE接近偏差；负荷归因5.92万元为主并已有均值校准；把日前稳健中心0.5增至0.9，保留小样本收缩和负荷分布，日前归因581元限制经济结论，不能预言改善幅度。',edits=[('da_center = 0.5 * shrink','da_center = 0.9 * shrink')])
record(B,W,33,'负荷前两日日均约−4.9/−4.3，随后四日仅−0.64至−0.95，固定负荷归因2.66万元；原负荷全局使用中位数但时块仍用均值；将时块也改为跨日中位数，降低两日较大偏差支配中心，保留全部残差以允许再现，不假设后四日状态持续。',edits=[('0.5 * np.median(ratio.mean(axis=1)) + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6)','0.5 * np.median(ratio.mean(axis=1)) + 0.5 * np.repeat(np.median(ratio.reshape(n, 4, 6).mean(axis=2), axis=0), 6)')])
record(B,W,34,'负荷MAE4.35MW、均差+0.98且日均四正两负；固定负荷归因3.40万元，价格各仅24元，实际超量成本2.88万元；从固定改为20%原预测与80%加性负荷残差情景、中心轻量收缩，保留原价格，不把小正均值取代负荷尾部不确定性。',body='''
n = len(hf)
e = ha - hf
x = np.repeat(current[None], n + 1, axis=0)
lc = 0.35 * n / (n + 4.0) * e[:, :, 0].mean()
x[1:, :, 0] = np.maximum(0.0, current[None, :, 0] + lc + e[:, :, 0] - e[:, :, 0].mean(axis=0))
return expected_cap(current, upper, x, weights=np.r_[0.20, np.full(n, 0.80 / n)])
''')
record(B,W,35,'日前六日实际减预测−36.77至−38.95、各块约−38，标准差6.46，固定日前归因3.90万元；现有中心仅0.40*n/(n+4)；改为n/(n+1)倍日前日均中位数，保留负荷与情景残差，依据重复误差而非当前归因差额认定可得收益。',edits=[('dc = 0.40 * s * np.median(e[:, :, 2].mean(axis=1))','dc = n / (n + 1.0) * np.median(e[:, :, 2].mean(axis=1))')])
record(B,W,36,'负荷和日前平均偏差近零，固定负荷归因3.01万元主导，维持其分布；LT实际减预测连续−0.68至−1.31；仅将LT收缩n/(n+4)改为n/(n+1)、保持0.8强度，回应重复方向，LT归因69元不支持夸大经济影响。',edits=[('0.8 * shrink * residual[:, :, 1].mean()','0.8 * n / (n + 1.0) * residual[:, :, 1].mean()')])
record(B,W,37,'日前连续约−31且已有强修正；负荷六日日均实际减预测+0.39至+1.11、MAE1.17，固定负荷归因4020元；把负荷中心强度0.5增至0.8，保留其n/(n+3)收缩和原价格/联合残差，不把小偏差视为无限持续。',edits=[('current[:, 0] + 0.5 * n / (n + 3.0)','current[:, 0] + 0.8 * n / (n + 3.0)')])
record(B,W,38,'负荷六日实际减预测均负（−1.03至−0.10），固定负荷归因1.53万元，已有中心仅0.25；日前波动巨大且仍保留其稳健块中心与残差；将负荷稳健中心增至0.75倍收缩，针对重复小偏差，不能据日前归因14.68万元推断某种中心必然获利。',edits=[('load_center = 0.25 * shrink','load_center = 0.75 * shrink')])
record(B,W,39,'日前四日日均负且四时块全负，六日均差−5.14、固定日前归因1.79万元；现有日前情景仅零中心波动；加入0.50*n/(n+4)倍日均中位数中心，保持原35%预测锚和配对残差，对两日反向仍保留不确定性。',edits=[('x[1:, :, 2] = current[None, :, 2] + e[:, :, 2] - e[:, :, 2].mean(axis=0)','x[1:, :, 2] = current[None, :, 2] + 0.50 * n / (n + 4.0) * np.median(e[:, :, 2].mean(axis=1)) + e[:, :, 2] - e[:, :, 2].mean(axis=0)')])
record(B,W,40,'日前前四日日均接近零，末两日−45.76/−53.14，固定日前归因3.56万元中3.32万元落在第五日；六日不够确定变化持续；将日前六时块中心由均值改为跨日中位数，保留完整末两日残差和已有负荷代码，避免将集中事件直接外推为稳定中心。',edits=[('da_center = 0.25 * shrink * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6)','da_center = 0.25 * shrink * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6)')])

record(B,W,41,'负荷实际减预测六日−12.50至−13.11，比例0.931—0.934，固定负荷归因18.70万元主导；超量成本9272元大于缺额233元；将负荷稳健中心n/(n+1)改为n/(n+0.5)，保留原分布与价格，重复六日支持较少收缩但不保证长期偏差。',edits=[('load_center = n / (n + 1.0)','load_center = n / (n + 0.5)')])
record(B,W,42,'LT实际减预测连续2.24—2.53且标准差0.67，现有情景未校准LT；负荷和日前固定归因2.34/1.97万元均保留其原模型；新增0.75*n/(n+3)倍LT全局均值平移，不据LT负归因−456元认定反向校准有益，也不假设偏差永久持续。',edits=[('x[1:, :, 2] = current[None, :, 2] + dc + e[:, :, 2] - e[:, :, 2].mean(axis=0)','x[1:, :, 1] = current[None, :, 1] + 0.75 * n / (n + 3.0) * e[:, :, 1].mean()\n    x[1:, :, 2] = current[None, :, 2] + dc + e[:, :, 2] - e[:, :, 2].mean(axis=0)')])
record(B,W,43,'日前日均连续+31.83至+42.20，但四时块+10.95/+28.01/+40.70/+59.40，固定日前归因2.00万元；把原全局日前中心改为全局和六小时块各半，保持n/(n+1)收缩、配对残差与负荷代码，六日时段形状仍需保留不确定性。',edits=[('adjusted[:, 2] = current[:, 2] + n / (n + 1.0) * residual[:, :, 2].mean()','adjusted[:, 2] = current[:, 2] + n / (n + 1.0) * (0.5 * residual[:, :, 2].mean() + 0.5 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))')])
record(B,W,44,'负荷六日高估13.64—17.66MW，四块高估12.40—17.57，固定负荷归因21.63万元；日前归因29.43万元但日均方向变化大，保留其稳健分布；负荷中心由纯全局改为全局/六小时块各半，并继续同时用于原预测锚，谨慎表达时段差异而不拟合逐小时均值。',edits=[('load_center = n / (n + 1.0) * residual[:, :, 0].mean()','load_center = n / (n + 1.0) * (0.5 * residual[:, :, 0].mean() + 0.5 * np.repeat(residual[:, :, 0].reshape(n, 4, 6).mean(axis=(0, 2)), 6))')])
record(B,W,45,'日前日均三正三负、MAE129.13远高于均差10.15，固定日前归因27.22万元且每日误向4—10小时；将稳健日前中心系数0.45降至0.25，继续使用全部配对残差及原预测锚，以减少不稳定中心推移；高归因说明重要性而不能决定校准方向。',edits=[('da_center = 0.45 * shrink','da_center = 0.25 * shrink')])
record(B,W,46,'日前实际减预测六日全负（−40.47至−20.01），四时块约−24至−31，固定日前归因5.53万元；负荷日均含一次+14.53且其余为负，保留其高波动加性分布；仅将日前中心收缩n/(n+4)改为n/(n+2)并保留0.85强度，六日不足以证明长期稳定。',edits=[('dc = 0.85 * shrink','dc = 0.85 * n / (n + 2.0)')])
record(B,W,47,'日前日均五负一正（第三日+50.82），固定日前归因32.11万元且各日误向4—13小时，四时块均负；负荷低估六日稳定且已有修正；把日前稳健中心系数0.5增至0.75，保留全幅残差和样本收缩，第三日反向事件仍可能再现，负负荷敏感性不视为过校准。',edits=[('da_center = 0.5 * n / (n + 4.0)','da_center = 0.75 * n / (n + 4.0)')])
record(B,W,48,'负荷五日日均低估、均值+1.21，四块均正，固定负荷归因2.46万元且缺额8480元高于超量4158元；已有负荷中心0.15很轻；将其提高至0.60并保持n/(n+4)收缩和完整残差，价格原样，有限六日不支持完全消除不确定性。',edits=[('lc = 0.15 * n / (n + 4.0)','lc = 0.60 * n / (n + 4.0)')])
record(B,W,49,'负荷六日高估11.30—12.49MW，比例0.935—0.938且标准差1.54，固定负荷归因17.01万元远高于价格；将25%原预测情景的负荷也乘以既有负荷中心，保留其原价格和其余残差，减少稳定高估对预测锚的影响；不把当前敏感性差额当实际部署收益。',edits=[('weights = np.r_[0.25, np.full(n, 0.75 / n)]','outcomes[0, :, 0] = np.maximum(0.0, current[:, 0] * (1.0 + load_center))\n    weights = np.r_[0.25, np.full(n, 0.75 / n)]')])
record(B,W,50,'负荷四日日均实际减预测负、四时块均负，固定负荷归因3.45万元且超量7241元略高于缺额6483元；日前五日日均正但已有稳健中心；仅把负荷中心0.25增至0.50，保留收缩和两个反向日残差，避免对小均差作确定趋势解释。',edits=[('load_center = 0.25 * shrink','load_center = 0.50 * shrink')])
