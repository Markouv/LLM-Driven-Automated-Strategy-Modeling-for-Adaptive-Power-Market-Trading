"""Kov: explicit week-20 case decisions; no policy search or replay."""
from record_fourteen_day_proposals import record
B='with_attribution'
W=20

record(B,W,1,'日前归因240968元大于负荷55508元，六日日前均差正负交替，块均差77、11、-73、-87；负荷日比率接近1，不能把噪声解释为持续偏移；从固定策略加入按块收缩的日前校准及同日联合残差，负荷不作方向偏置，保留30%原预测权重。',body='''
n = len(hf)
r = ha - hf
ratio = safe_ratio(ha[:,:,0],hf[:,:,0]) - 1.0
x = np.repeat(current[None], n+1, axis=0)
da = 0.6 * n/(n+4.0) * np.repeat(r[:,:,2].reshape(n,4,6).mean(axis=(0,2)),6)
x[1:,:,0] = np.maximum(0.0,current[None,:,0]*(1.0+0.8*(ratio-ratio.mean(axis=0))))
x[1:,:,2] = current[None,:,2]+da+r[:,:,2]-r[:,:,2].mean(axis=0)
return expected_cap(current,upper,x,weights=np.r_[0.30,np.full(n,0.70/n)])
''')
record(B,W,2,'六日五日负荷均差为正，负荷归因41635元且当前敏感性29999元；价差方向无错，价格不是优先修改项；保留已知部署策略情景，把负荷中心改为全局25%、块50%、小时25%，以n/(n+2)收缩局部均值，避免六天小时估计过强。',edits=[('1.0 * (n / (n + 1.0)) * (0.25 * ratio.mean() + 0.75 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))','(n / (n + 2.0)) * (0.25 * ratio.mean() + 0.50 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6) + 0.25 * ratio.mean(axis=0))')])
record(B,W,3,'六日负荷均差均负约-8至-23MW，但日比率0.906至1.002波动；负荷归因352754元，当前149656元，日前当前仍126291元；将负荷由乘法中心改为全局和块的加法日中位数及加法残差，保留日前建模，避免低预测小时放大比率。',edits=[('load_center = 1.0 * (n / (n + 1.0)) * (0.5 * np.median(ratio.mean(axis=1)) + 0.5 * np.repeat(np.median(ratio.reshape(n, 4, 6).mean(axis=2), axis=0), 6))','load_center = (n / (n + 2.0)) * (0.5 * np.median(residual[:,:,0].mean(axis=1)) + 0.5 * np.repeat(np.median(residual[:,:,0].reshape(n,4,6).mean(axis=2),axis=0),6))'),('current[None, :, 0] * (1.0 + load_center + ratio - ratio.mean(axis=0))','current[None, :, 0] + load_center + residual[:,:,0] - residual[:,:,0].mean(axis=0)')])
record(B,W,4,'负荷均差六日均正0.3至1.2MW，长期价格均差稳定1.6至2.0，日前均差仅-1至10但MAE25；三项归因10639、4917、11659元，价格贡献有集中性；加入小幅负荷和长期均值校准及日前残差情景，中心强收缩且40%保留原预测。',body='''
n = len(hf)
r = ha-hf
x = np.repeat(current[None],n+1,axis=0)
x[1:,:,0] = np.maximum(0.0,current[None,:,0]+n/(n+2.0)*r[:,:,0].mean()+r[:,:,0]-r[:,:,0].mean(axis=0))
x[1:,:,1] = current[None,:,1]+n/(n+2.0)*r[:,:,1].mean()
x[1:,:,2] = current[None,:,2]+0.3*n/(n+4.0)*r[:,:,2].mean()+r[:,:,2]-r[:,:,2].mean(axis=0)
return expected_cap(current,upper,x,weights=np.r_[0.4,np.full(n,0.6/n)])
''')
record(B,W,5,'负荷日均差-0.23至0.27MW接近零但归因9295元，日前2482元，长期-555元属交互不能解释为过校准；从固定策略仅引入去小时均值的负荷误差情景，不从有限的价格贡献建立新价格偏移，保留一半原预测权重。',body='''
n = len(hf)
r = ha[:,:,0]-hf[:,:,0]
x = np.repeat(current[None],n+1,axis=0)
x[1:,:,0] = np.maximum(0.0,current[None,:,0]+r-r.mean(axis=0))
return expected_cap(current,upper,x,weights=np.r_[0.5,np.full(n,0.5/n)])
''')
record(B,W,6,'日前实际减预测六日均为负30至47，负荷日均差双向而负荷归因330745元；当前日前敏感性12471元仍在，稳定的价格均差支持提升中心估计；把日前中心改为n/(n+1.5)乘80%全局和20%块均值，保留既有负荷联合离散度，未来偏差仍不保证持续。',edits=[('shrink * (0.70 * residual[:, :, 2].mean() + 0.15 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))','(n / (n + 1.5)) * (0.80 * residual[:, :, 2].mean() + 0.20 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))')])
record(B,W,7,'六日负荷比率稳定0.926至0.938，固定负荷归因278487元、当前83668元；日前日均差-36至83反复，不能由末日上升外推；只把稳定负荷中心收缩分母n+1改n+0.5，保留原日前分布及样本权重。',edits=[('load_center = 1.0 * (n / (n + 1.0))','load_center = 1.0 * (n / (n + 0.5))')])
record(B,W,8,'负荷日均差从-3.79变为5.36、日前从-50变为34、长期从-2趋近0；全期平均抵消变化，当前日前敏感性23227元且负荷30109元；将三个中心改用最后至多3日均值并保留原收缩及历史残差，不线性外推。',edits=[('ratio.mean() + 0.7 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6)','ratio[-3:].mean() + 0.7 * np.repeat(ratio[-3:].reshape(min(n,3), 4, 6).mean(axis=(0, 2)), 6)'),('residual[:, :, 2].mean() + 0.5 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6)','residual[-3:, :, 2].mean() + 0.5 * np.repeat(residual[-3:, :, 2].reshape(min(n,3), 4, 6).mean(axis=(0, 2)), 6)'),('0.8 * shrink * residual[:, :, 1].mean()','0.8 * shrink * residual[-3:, :, 1].mean()')])
record(B,W,9,'六日负荷日均差均负，后两块约-2MW，负荷归因65325元而价格归因0；当前仍29619元负荷敏感性；把负荷中心由0.9*n/(n+4)提升为n/(n+2)并将块比重提高到75%，价格处理不扩张，六日估计仍收缩。',edits=[('0.90 * shrink * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))','(n / (n + 2.0)) * (0.25 * ratio.mean() + 0.75 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))')])
record(B,W,10,'负荷前三日均差-11至-9、后三日4至11，负荷归因216550元远高于日前7556元；当前加法误差表达可保留，但全窗中心掩盖反向；将负荷中心换为最近3日均值且系数0.5，保留所有历史残差，不假设趋势继续。',edits=[('0.35 * shrink * (0.5 * residual[:, :, 0].mean() + 0.5 * np.repeat(residual[:, :, 0].reshape(n, 4, 6).mean(axis=(0, 2)), 6))','0.50 * shrink * (0.5 * residual[-3:, :, 0].mean() + 0.5 * np.repeat(residual[-3:, :, 0].reshape(min(n,3), 4, 6).mean(axis=(0, 2)), 6))')])

record(B,W,11,'六日负荷均差均正但MAE20MW，日前均差双向且MAE135，日前归因243938元高于负荷116085元；从固定策略加入正向负荷中位中心和联合加法残差，日前中心仅轻微按块收缩，保留25%原预测，不能把四个负日前均差当成恒定偏差。',body='''
n = len(hf)
r = ha-hf
x = np.repeat(current[None],n+1,axis=0)
lc = n/(n+3.0)*(0.5*np.median(r[:,:,0].mean(axis=1))+0.5*np.repeat(np.median(r[:,:,0].reshape(n,4,6).mean(axis=2),axis=0),6))
dc = 0.3*n/(n+4.0)*np.repeat(r[:,:,2].reshape(n,4,6).mean(axis=(0,2)),6)
x[1:,:,0] = np.maximum(0.0,current[None,:,0]+lc+r[:,:,0]-r[:,:,0].mean(axis=0))
x[1:,:,2] = current[None,:,2]+dc+r[:,:,2]-r[:,:,2].mean(axis=0)
return expected_cap(current,upper,x,weights=np.r_[0.25,np.full(n,0.75/n)])
''')
record(B,W,12,'负荷均差13.7至15.2MW、日前28.7至30.9高度稳定；当前负贡献不证明校准过量，原策略已经合理识别均值；保留两项均值修正，把负荷离散度由比例残差改为原单位加法残差，以匹配近恒定MW误差而避免随当前负荷放大。',edits=[('current[None, :, 0] * (ratio - ratio.mean(axis=0))','residual[:, :, 0] - residual[:, :, 0].mean(axis=0)')])
record(B,W,13,'日前归因144265元全部出现在后三日，均差-19、-26、-54而前三日接近零；当前日前敏感性100065元；把日前中心由全窗0.2系数改为最近3日中位均差的0.7系数，历史离散度保留，变化能否持续未知。',edits=[('0.20 * s * e[:, :, 2].mean()','0.70 * s * np.median(e[-3:, :, 2].mean(axis=1))')])
record(B,W,14,'负荷稳定低估3.4至4.7MW，长期均差稳定-2.7，日前MAE90且日均差双向；日前归因195344元明显主导；从固定策略建立联合残差情景，负荷及长期中心较充分收缩校准，日前不设方向中心，保留25%原预测应对六日样本局限。',body='''
n = len(hf)
r = ha-hf
x = np.repeat(current[None],n+1,axis=0)
x[1:,:,0] = np.maximum(0.0,current[None,:,0]+n/(n+1.0)*r[:,:,0].mean()+r[:,:,0]-r[:,:,0].mean(axis=0))
x[1:,:,1] = current[None,:,1]+n/(n+2.0)*r[:,:,1].mean()
x[1:,:,2] = current[None,:,2]+r[:,:,2]-r[:,:,2].mean(axis=0)
return expected_cap(current,upper,x,weights=np.r_[0.25,np.full(n,0.75/n)])
''')
record(B,W,15,'负荷日均差双向且接近零，但负荷归因72307元、当前50473元，价格归因合计不足500元；实际超额成本22115元说明负荷分散仍需表达；仅将经验联合情景总权重75%改85%，不扩大无稳定方向的均值校准，保留15%原预测。',edits=[('weights = np.r_[0.25, np.full(n, 0.75 / n)]','weights = np.r_[0.15, np.full(n, 0.85 / n)]')])
record(B,W,16,'负荷日比率稳定1.094至1.097，日前日均差-126至61且晚间块均差-64；日前归因269361元、当前231539元，当前负荷负贡献不能证明过校准；只把日前全局中心改为25%日中位和25%块中位的收缩组合，表达时段结构并降低极端日均值影响。',edits=[('da_center = 0.25 * n / (n + 4.0) * residual[:, :, 2].mean()','da_center = n / (n + 4.0) * (0.25 * np.median(residual[:,:,2].mean(axis=1)) + 0.25 * np.repeat(np.median(residual[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6))')])
record(B,W,17,'负荷均差双向，最后两日约-9MW，当前负荷敏感性219085元远高于日前33906元；原加法残差适用但全窗均值近零；负荷中心改为最近3日全局和块均值并用0.6系数收缩，保留全部误差情景以免把两日变化认定为长期状态。',edits=[('0.5 * shrink * (0.5 * residual[:, :, 0].mean() + 0.5 * np.repeat(residual[:, :, 0].reshape(n, 4, 6).mean(axis=(0, 2)), 6))','0.6 * shrink * (0.5 * residual[-3:, :, 0].mean() + 0.5 * np.repeat(residual[-3:, :, 0].reshape(min(n,3), 4, 6).mean(axis=(0, 2)), 6))')])
record(B,W,18,'六日负荷均差全部负2至12MW，后两块约-10和-8MW；负荷归因302956元、当前178890元，日前均差正负交替；把负荷中位中心系数0.2*n/(n+4)改为0.8*n/(n+2)，保留价格及联合误差分布，不从单个大残差推断趋势。',edits=[('load_center = 0.20 * shrink','load_center = 0.80 * (n / (n + 2.0))')])
record(B,W,19,'负荷MAE25.69MW且日均差-6至21，固定负荷归因303389元，实际超额成本295268元；比例日均值1.199显示单日影响明显；从固定改为加法残差情景与收缩的日中位负荷中心，保留轻量价格离散度，避免由一个高比率日确定统一比例增量。',body='''
n = len(hf)
r = ha-hf
x = np.repeat(current[None],n+1,axis=0)
lc = 0.5*n/(n+3.0)*np.median(r[:,:,0].mean(axis=1))
x[1:,:,0] = np.maximum(0.0,current[None,:,0]+lc+r[:,:,0]-r[:,:,0].mean(axis=0))
x[1:,:,2] = current[None,:,2]+0.5*(r[:,:,2]-r[:,:,2].mean(axis=0))
return expected_cap(current,upper,x,weights=np.r_[0.20,np.full(n,0.80/n)])
''')
record(B,W,20,'日前六日五日均差负12至52，首日正49，归因287146元压倒负荷3517元；负荷低估约1MW稳定；加入日前日均残差中位数收缩中心与完整去小时均值残差，负荷小幅均值校准，25%原预测权重表达方向持久性不确定。',body='''
n = len(hf)
r = ha-hf
x = np.repeat(current[None],n+1,axis=0)
x[1:,:,0] = np.maximum(0.0,current[None,:,0]+n/(n+2.0)*r[:,:,0].mean())
dc = 0.75*n/(n+3.0)*np.median(r[:,:,2].mean(axis=1))
x[1:,:,2] = current[None,:,2]+dc+r[:,:,2]-r[:,:,2].mean(axis=0)
return expected_cap(current,upper,x,weights=np.r_[0.25,np.full(n,0.75/n)])
''')

record(B,W,21,'负荷前三至四日均差正5至13，最后两日转负3和6，负荷当前敏感性168779元主导；全窗中位数仍偏向早期；负荷中心改为0.65几何衰减加权的全局与块均值并沿用n/(n+2)收缩，保留全部联合误差，不向未来延伸趋势。',edits=[('load_center = 1.0 * n / (n + 2.0) * (0.5 * np.median(residual[:, :, 0].mean(axis=1)) + 0.5 * np.repeat(np.median(residual[:, :, 0].reshape(n, 4, 6).mean(axis=2), axis=0), 6))','recent_weights = 0.65 ** np.arange(n - 1, -1, -1)\n    recent_load = np.average(residual[:,:,0],axis=0,weights=recent_weights)\n    load_center = n / (n + 2.0) * (0.5 * recent_load.mean() + 0.5 * np.repeat(recent_load.reshape(4,6).mean(axis=1),6))')])
record(B,W,22,'负荷日均差双向、MAE22.16，归因252520元且当前210209元；日前均差六日稳定约-35.5，当前负贡献不足以推翻该校准；仅把负荷联合经验情景权重从75%增加85%，维持已经一致校准的日前中心及15%中心情景。',edits=[('weights = np.r_[0.25, np.full(n, 0.75 / n)]','weights = np.r_[0.15, np.full(n, 0.85 / n)]')])
record(B,W,23,'负荷六日五日均差为负，块均差-2.6、-6.9、2.9、-1.4；当前负荷敏感性93538元，日前正偏16至30已由策略表达；把负荷中心改为0.9*n/(n+2)乘全局和块的日中位数，增强重复负偏并限制首日反向影响，分散不变。',edits=[('lc = 0.7 * n / (n + 4.0) * (0.5 * e[:, :, 0].mean() + 0.5 * np.repeat(e[:, :, 0].reshape(n, 4, 6).mean(axis=(0, 2)), 6))','lc = 0.9 * n / (n + 2.0) * (0.5 * np.median(e[:,:,0].mean(axis=1)) + 0.5 * np.repeat(np.median(e[:,:,0].reshape(n,4,6).mean(axis=2),axis=0),6))')])
record(B,W,24,'负荷日均差3.1至4.0MW稳定，日前均差双向且MAE113、第三块均差-48；日前归因188390元而负荷8600元，长期归因0；从固定策略增加日前残差分布和弱块中心，并校准稳定负荷均值，25%原预测权重限制六日样本依赖。',body='''
n = len(hf)
r = ha-hf
x = np.repeat(current[None],n+1,axis=0)
x[1:,:,0] = np.maximum(0.0,current[None,:,0]+n/(n+1.5)*r[:,:,0].mean()+r[:,:,0]-r[:,:,0].mean(axis=0))
dc = 0.3*n/(n+4.0)*np.repeat(r[:,:,2].reshape(n,4,6).mean(axis=(0,2)),6)
x[1:,:,2] = current[None,:,2]+dc+r[:,:,2]-r[:,:,2].mean(axis=0)
return expected_cap(current,upper,x,weights=np.r_[0.25,np.full(n,0.75/n)])
''')
record(B,W,25,'负荷比率稳定1.092至1.095，已部署加法均值修正保持；日前MAE19.51而均差多数9至11，当前日前敏感性12041元表明点预测仍忽略离散度；在原调整中心上新增去小时均值的日前残差情景，保留35%中心情景，不能用负荷负贡献认定过校准。',edits=[('return expected_cap(current, upper, adjusted[None])','outcomes = np.repeat(adjusted[None], n + 1, axis=0)\n    outcomes[1:,:,2] = adjusted[None,:,2] + residual[:,:,2] - residual[:,:,2].mean(axis=0)\n    return expected_cap(current, upper, outcomes, weights=np.r_[0.35,np.full(n,0.65/n)])')])
record(B,W,26,'负荷六日均差全部负0.42至1.07MW，固定归因17877元、当前9470元；日前和长期贡献较小且已有中心校准；仅将负荷中位数中心由0.25*n/(n+4)提升为n/(n+1.5)，保留同日联合残差，不由小样本改动报价机制。',edits=[('load_center = 0.25 * shrink','load_center = n / (n + 1.5)')])
record(B,W,27,'负荷均差全负，第三日-36.9但末两日-6.6和-7.3，当前负荷敏感性262945元；保留加法残差表达尾部，中心改为最近3日全局和块中位数以减弱早期大负偏的持续假设，仍沿用n/(n+1.5)收缩。',edits=[('np.median(residual[:, :, 0].mean(axis=1)) + 0.5 * np.repeat(np.median(residual[:, :, 0].reshape(n, 4, 6).mean(axis=2), axis=0), 6)','np.median(residual[-3:, :, 0].mean(axis=1)) + 0.5 * np.repeat(np.median(residual[-3:, :, 0].reshape(min(n,3), 4, 6).mean(axis=2), axis=0), 6)')])
record(B,W,28,'负荷比率六日稳定1.022至1.025而当前中心很弱；日前块均差-15、-51、-56、23，当前日前敏感性152496元主导；增强负荷中心到n/(n+2)，日前中心由弱全局改0.4收缩块均值，保留联合离散度，块差是否持续仍未知。',edits=[('load_center = 0.25 * shrink','load_center = n / (n + 2.0)'),('da_center = 0.25 * shrink * residual[:, :, 2].mean()','da_center = 0.40 * shrink * np.repeat(residual[:,:,2].reshape(n,4,6).mean(axis=(0,2)),6)')])
record(B,W,29,'负荷日均差多接近零、两个负日约-2MW，负荷归因58440元而价格合计216元；当前仍37019元负荷敏感性；将乘法中心和扰动改为同强度的MW加法中心和去小时均值残差，维持90%经验情景，不把偶发日比率当作稳定倍率。',edits=[('load_center = 0.50 * shrink * (0.5 * ratio.mean() + 0.5 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))','load_center = 0.50 * shrink * (0.5 * residual[:,:,0].mean() + 0.5 * np.repeat(residual[:,:,0].reshape(n,4,6).mean(axis=(0,2)),6))'),('current[None, :, 0] * (1.0 + load_center + ratio - load_hour_mean)','current[None, :, 0] + load_center + residual[:,:,0] - residual[:,:,0].mean(axis=0)')])
record(B,W,30,'负荷六日均差2.96至5.62MW稳定正偏，当前负荷敏感性20615元且实际缺额成本9952元；原策略四分之一中心情景仍用未经校准负荷；将该中心情景负荷也加既有lc，其他中心和离散度不变，避免稀释有重复证据的负荷修正。',edits=[('return expected_cap(current, upper, x, weights=np.r_[0.25, np.full(n, 0.75 / n)])','x[0,:,0] = np.maximum(0.0,current[:,0]+lc)\n    return expected_cap(current, upper, x, weights=np.r_[0.25, np.full(n, 0.75 / n)])')])

record(B,W,31,'日前六日五日均差负5至13，首日正8，当前敏感性26619元；负荷当前32920元但已有负向中心；只将日前中心改为0.8收缩的全局及块日中位数，降低首日反向值影响，保留负荷和联合残差，短窗仍不足确定长期偏差。',edits=[('da_center = 0.5 * shrink * (0.5 * residual[:, :, 2].mean() + 0.5 * np.repeat(residual[:, :, 2].reshape(n, 4, 6).mean(axis=(0, 2)), 6))','da_center = 0.8 * shrink * (0.5 * np.median(residual[:,:,2].mean(axis=1)) + 0.5 * np.repeat(np.median(residual[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6))')])
record(B,W,32,'负荷前三块均差-1.1至-1.5MW而最后块+0.73，当前负荷敏感性33326元主导；日前稳定负偏已经校准，长期负贡献不意味着过校准；将纯全局负荷中心改为25%全局与75%块均比率，并以n/(n+2)收缩时段估计。',edits=[('load_center = n / (n + 1.0) * ratio.mean()','load_center = n / (n + 2.0) * (0.25 * ratio.mean() + 0.75 * np.repeat(ratio.reshape(n,4,6).mean(axis=(0,2)),6))')])
record(B,W,33,'负荷六日日均差稳定-0.7至-1.0MW，固定负荷归因20852元、当前7985元；日前稳定约+11但货币贡献1107元较小；把负荷乘法中心及残差改为n/(n+1)的加法全局块均值和MW残差，匹配稳定绝对误差，价格保持。',edits=[('load_center = 0.9 * (n / (n + 1.0)) * (0.5 * np.median(ratio.mean(axis=1)) + 0.5 * np.repeat(np.median(ratio.reshape(n, 4, 6).mean(axis=2), axis=0), 6))','load_center = n / (n + 1.0) * (0.5 * residual[:,:,0].mean() + 0.5 * np.repeat(residual[:,:,0].reshape(n,4,6).mean(axis=(0,2)),6))'),('current[None, :, 0] * (1.0 + load_center + ratio - load_hour_mean)','current[None, :, 0] + load_center + residual[:,:,0] - residual[:,:,0].mean(axis=0)')])
record(B,W,34,'负荷块均差-1.93、0.76、3.02、0.28，全局会抵消相反时段；负荷归因58634元及当前26702元主导，价格仅少数小时交互；把单一负荷中心改为0.6*n/(n+3)乘全局与块各半均值，保留负荷残差和80%经验权重，不扩张价格模型。',edits=[('lc = 0.35 * n / (n + 4.0) * e[:, :, 0].mean()','lc = 0.60 * n / (n + 3.0) * (0.5 * e[:,:,0].mean() + 0.5 * np.repeat(e[:,:,0].reshape(n,4,6).mean(axis=(0,2)),6))')])
record(B,W,35,'六日负荷均差全部负3.5至17.3MW，当前负荷敏感性192474元；日前均差稳定-36至-41且已有较充分中心；负荷中心由0.4*n/(n+4)增强为0.8*n/(n+2)并混合全局和块中位数，保留误差情景应对末日负偏减轻。',edits=[('lc = 0.40 * s * np.median(e[:, :, 0].mean(axis=1))','lc = 0.80 * n / (n + 2.0) * (0.5 * np.median(e[:,:,0].mean(axis=1)) + 0.5 * np.repeat(np.median(e[:,:,0].reshape(n,4,6).mean(axis=2),axis=0),6))')])
record(B,W,36,'负荷日均差双向、晚间块-1.61MW而其余近零，负荷归因52693元和当前28497元占主导；将现有比例负荷中心与噪声改为同0.4收缩强度的加法块均值及MW残差，保留90%联合经验权重，避免弱平均比率随负荷规模放大。',edits=[('load_center = 0.40 * shrink * (0.25 * ratio.mean() + 0.75 * np.repeat(ratio.reshape(n, 4, 6).mean(axis=(0, 2)), 6))','load_center = 0.40 * shrink * (0.25 * residual[:,:,0].mean() + 0.75 * np.repeat(residual[:,:,0].reshape(n,4,6).mean(axis=(0,2)),6))'),('current[None, :, 0] * (1.0 + load_center + ratio - load_hour_mean)','current[None, :, 0] + load_center + residual[:,:,0] - residual[:,:,0].mean(axis=0)')])
record(B,W,37,'日前均差六日稳定-26至-34，归因20257元；负荷均差均正但小于1.1MW，归因7260元；从固定改为共同校准负荷与日前中心的残差情景，日前用n/(n+1)、负荷n/(n+3)，保留30%校准中心而非重复添加原预测偏差。',body='''
n = len(hf)
r = ha-hf
center = current.copy()
center[:,0] = np.maximum(0.0,current[:,0]+n/(n+3.0)*r[:,:,0].mean())
center[:,2] = current[:,2]+n/(n+1.0)*r[:,:,2].mean()
x = np.repeat(center[None],n+1,axis=0)
x[1:,:,0] = np.maximum(0.0,center[None,:,0]+r[:,:,0]-r[:,:,0].mean(axis=0))
x[1:,:,2] = center[None,:,2]+r[:,:,2]-r[:,:,2].mean(axis=0)
return expected_cap(current,upper,x,weights=np.r_[0.3,np.full(n,0.7/n)])
''')
record(B,W,38,'六日负荷低估15.5至16.6MW稳定，日前六日均差均负11至76且MAE129；日前归因253575元远高于负荷30462元；从固定加入负荷充分收缩中心与日前全局块混合弱收缩中心，并保留联合残差和15%原预测，不把负长期交互贡献当成校准证据。',body='''
n = len(hf)
r = ha-hf
x = np.repeat(current[None],n+1,axis=0)
lc = n/(n+1.0)*r[:,:,0].mean()
dc = 0.7*n/(n+3.0)*(0.5*np.median(r[:,:,2].mean(axis=1))+0.5*np.repeat(np.median(r[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6))
x[1:,:,0] = np.maximum(0.0,current[None,:,0]+lc+r[:,:,0]-r[:,:,0].mean(axis=0))
x[1:,:,2] = current[None,:,2]+dc+r[:,:,2]-r[:,:,2].mean(axis=0)
return expected_cap(current,upper,x,weights=np.r_[0.15,np.full(n,0.85/n)])
''')
record(B,W,39,'负荷日均差-0.64至0.43接近零，日前日均差反复而MAE23；负荷和日前归因12285、11997元，后者集中少数日期；从固定加入无方向中心的同日负荷与日前残差情景，保留35%原预测，避免用集中贡献外推持续偏差。',body='''
n = len(hf)
r = ha-hf
x = np.repeat(current[None],n+1,axis=0)
x[1:,:,0] = np.maximum(0.0,current[None,:,0]+r[:,:,0]-r[:,:,0].mean(axis=0))
x[1:,:,2] = current[None,:,2]+r[:,:,2]-r[:,:,2].mean(axis=0)
return expected_cap(current,upper,x,weights=np.r_[0.35,np.full(n,0.65/n)])
''')
record(B,W,40,'日前六日五日均差负4至79，块均差均负33至50，当前日前敏感性228341元；负荷比率稳定0.983至0.985且已有中心；把日前中心由0.25块中位改为0.65收缩的全局与块中位各半，保留分散度和负荷建模，六日内反向一天仍限制校准强度。',edits=[('da_center = 0.25 * shrink * np.repeat(np.median(residual[:, :, 2].reshape(n, 4, 6).mean(axis=2), axis=0), 6)','da_center = 0.65 * shrink * (0.5 * np.median(residual[:,:,2].mean(axis=1)) + 0.5 * np.repeat(np.median(residual[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6))')])

record(B,W,41,'负荷比率稳定0.929至0.932且归因303799元，当前仍77249元；既有90%情景已做负荷中心但10%原预测未校准；将中心情景负荷也乘既有校准因子，保持收缩、离散度和价格建模，重复误差证据支持此局部修改。',edits=[('weights = np.r_[0.10, np.full(n, 0.90 / n)]','outcomes[0,:,0] = np.maximum(0.0,current[:,0]*(1.0+load_center))\n    weights = np.r_[0.10, np.full(n, 0.90 / n)]')])
record(B,W,42,'负荷均差双向且MAE4.94，固定负荷归因46519元、日前22984元，实际超额成本40438元；长期均差稳定约2.25但归因仅106元；加入联合负荷和日前残差、弱负荷中位中心及轻量长期均值校准，保留25%原预测，不外推日前均差方向。',body='''
n = len(hf)
r = ha-hf
x = np.repeat(current[None],n+1,axis=0)
lc = 0.4*n/(n+4.0)*np.median(r[:,:,0].mean(axis=1))
x[1:,:,0] = np.maximum(0.0,current[None,:,0]+lc+r[:,:,0]-r[:,:,0].mean(axis=0))
x[1:,:,1] = current[None,:,1]+0.5*n/(n+3.0)*r[:,:,1].mean()
x[1:,:,2] = current[None,:,2]+r[:,:,2]-r[:,:,2].mean(axis=0)
return expected_cap(current,upper,x,weights=np.r_[0.25,np.full(n,0.75/n)])
''')
record(B,W,43,'负荷日比率1.011至1.276与MW均差-4至21并不同步，当前负荷敏感性93767元、日前65440元；原中心为加法但离散度为乘法；仅将负荷情景扰动改成MW残差，与中心单位一致，保留价格联合性及均值，不凭极端比率放大当前负荷扰动。',edits=[('current[None, :, 0] * (ratio - ratio.mean(axis=0))','residual[:,:,0] - residual[:,:,0].mean(axis=0)')])
record(B,W,44,'负荷均差稳定负13至17MW且中心情景已校准，日前日均差-86至53、MAE139而当前敏感性182037元；仅把经验联合情景权重75%提高85%，保留15%校准负荷的中心情景，保持弱日前中心以免把短期正负交替外推。',edits=[('weights = np.r_[0.25, np.full(n, 0.75 / n)]','weights = np.r_[0.15, np.full(n, 0.85 / n)]')])
record(B,W,45,'日前MAE136、日均差多数正但末日-75，归因242903元；长期归因13118元与稳定负均差约-1.4并存，负荷均差近零而归因46265元；从固定改为联合残差情景，长期中心作收缩修正，日前仅0.2日中位数中心，保留25%原预测避免末日或多数日支配均值。',body='''
n = len(hf)
r = ha-hf
x = np.repeat(current[None],n+1,axis=0)
x[1:,:,0] = np.maximum(0.0,current[None,:,0]+r[:,:,0]-r[:,:,0].mean(axis=0))
x[1:,:,1] = current[None,:,1]+n/(n+2.0)*r[:,:,1].mean()+r[:,:,1]-r[:,:,1].mean(axis=0)
x[1:,:,2] = current[None,:,2]+0.2*n/(n+4.0)*np.median(r[:,:,2].mean(axis=1))+r[:,:,2]-r[:,:,2].mean(axis=0)
return expected_cap(current,upper,x,weights=np.r_[0.25,np.full(n,0.75/n)])
''')
record(B,W,46,'负荷日均差双向、块均差-8.1、-1.8、8.3、-2.8，当前负荷敏感性188415元占主导；全局弱均值抵消时段差异，日前稳定负偏已有模型；把负荷中心改为0.6收缩、全局25%块75%加法均值，保持历史联合扰动以承认块结构样本有限。',edits=[('lc = 0.25 * shrink * e[:, :, 0].mean()','lc = 0.60 * shrink * (0.25 * e[:,:,0].mean() + 0.75 * np.repeat(e[:,:,0].reshape(n,4,6).mean(axis=(0,2)),6))')])
record(B,W,47,'六日负荷均差全正6至23MW，日前日均差多数-12至-15但有-85和+33，归因分别111497及170277元；从固定改为负荷全局块中位收缩中心和联合MW残差，日前仅弱中位中心，保留20%原预测，不把两个异常日解释为趋势。',body='''
n = len(hf)
r = ha-hf
x = np.repeat(current[None],n+1,axis=0)
lc = n/(n+2.0)*(0.5*np.median(r[:,:,0].mean(axis=1))+0.5*np.repeat(np.median(r[:,:,0].reshape(n,4,6).mean(axis=2),axis=0),6))
dc = 0.3*n/(n+4.0)*np.median(r[:,:,2].mean(axis=1))
x[1:,:,0] = np.maximum(0.0,current[None,:,0]+lc+r[:,:,0]-r[:,:,0].mean(axis=0))
x[1:,:,2] = current[None,:,2]+dc+r[:,:,2]-r[:,:,2].mean(axis=0)
return expected_cap(current,upper,x,weights=np.r_[0.2,np.full(n,0.8/n)])
''')
record(B,W,48,'负荷前半均差非正、后三日0.8至2.3MW正偏，负荷归因48494元远高于日前5107元且实际超额成本44061元；从固定增加负荷残差情景和最近3日弱中心，同时保留日前去均值扰动，30%原预测权重限制对短期转向的依赖。',body='''
n = len(hf)
r = ha-hf
x = np.repeat(current[None],n+1,axis=0)
lc = 0.5*n/(n+4.0)*r[-3:,:,0].mean()
x[1:,:,0] = np.maximum(0.0,current[None,:,0]+lc+r[:,:,0]-r[:,:,0].mean(axis=0))
x[1:,:,2] = current[None,:,2]+0.7*(r[:,:,2]-r[:,:,2].mean(axis=0))
return expected_cap(current,upper,x,weights=np.r_[0.3,np.full(n,0.7/n)])
''')
record(B,W,49,'负荷六日比率极稳定0.935至0.937，固定归因278593元、当前89778元，价格合计仅224元；只把负荷中心收缩分母n+1改n+0.5，中心情景同步沿用该中心，残差和价格保持，仍保留有限历史收缩。',edits=[('load_center = 1.0 * n / (n + 1.0)','load_center = 1.0 * n / (n + 0.5)')])
record(B,W,50,'负荷日均差近零、MAE0.87但归因12216元，日前五日负均差而归因5037元集中后三日；从固定加入负荷和日前联合残差，负荷不作偏移，日前用0.4收缩日中位中心，保留40%原预测以反映贡献集中和短窗不确定性。',body='''
n = len(hf)
r = ha-hf
x = np.repeat(current[None],n+1,axis=0)
x[1:,:,0] = np.maximum(0.0,current[None,:,0]+r[:,:,0]-r[:,:,0].mean(axis=0))
x[1:,:,2] = current[None,:,2]+0.4*n/(n+4.0)*np.median(r[:,:,2].mean(axis=1))+r[:,:,2]-r[:,:,2].mean(axis=0)
return expected_cap(current,upper,x,weights=np.r_[0.4,np.full(n,0.6/n)])
''')
