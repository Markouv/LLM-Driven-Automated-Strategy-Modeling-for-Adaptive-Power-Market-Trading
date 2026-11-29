"""Kov: explicit per-case week 31 proposals, authored from allowed six-day packets."""
from record_fourteen_day_proposals import record

BRANCH = 'with_attribution'
WEEK = 31

def submit(sid, evidence, edits=(), body=None):
    record(BRANCH, WEEK, sid, evidence, edits=edits, body=body)

submit(1, '负荷比前两日1.017/1.155、后四日0.943—0.945，日前残差六日均负；固定负荷/日前归因10.49万/13.10万元，当前8.17万/9.70万元。不能认定早期尖峰继续；将负荷中心改为日与块中位数并提高近期重复低负荷的代表性，日前块校准从0.45增至0.70；保留联合离散和原预测锚。', [('.15*r.mean()+.30*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)', '.20*np.median(r.mean(axis=1))+.60*np.repeat(np.median(r.reshape(n,4,6).mean(axis=2),axis=0),6)'), ('.45*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)', '.70*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])
submit(2, '负荷比六日1.082—1.101持续偏高，真实缺额成本4.46万元；当前负荷归因为负只代表固定校准背景的输入敏感性，不能据此取消校准。将块中心收缩分母0.75降至0.25、更充分利用重复偏差，并把中心外离散0.60降至0.45；日前归因仅2195元，保留其原设置。', [('n/(n+.75)', 'n/(n+.25)'), ('.60*(r-r.mean(axis=0))', '.45*(r-r.mean(axis=0))')])
submit(3, '日前残差六日五负一接近零，块均值约−35/−49/−52/+2；当前日前归因21.87万元仍显著，负荷归因11.35万元。保留已有负荷块与联合波动，把日前块系数0.15提高为0.50、全局0.15不变；晚间与白天差异不宜压成单个偏移，六日不足以断言延续。', [('.15*e.mean()+.15*block_price', '.15*e.mean()+.50*block_price')])
submit(4, '固定策略下负荷日比0.995—1.010没有明确方向，真实缺额2.60万元；负荷/日前归因2.35万/1.40万元，长协残差六日+1.48—1.92。新增中心化负荷与日前联合情景，弱块中位数日前中心、收缩长协正偏差；原预测权重3限制六日偶然变化，保留封顶报价。', body='''n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.90,1.10)-1
e = ha-hf
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.70*(r-r.mean(axis=0))))
out[:,:,1] += .70*n/(n+2.)*np.median(e[:,:,1].mean(axis=1))
center = np.repeat(np.median(e[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6)
out[:,:,2] += .50*(e[:,:,2]-e[:,:,2].mean(axis=0))+.25*n/(n+3.)*center
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[3.,np.ones(n)])''')
submit(5, '负荷比0.998—1.003接近无偏，日前六日非正且块均值−1/−9/−6/−6，长协稳定约+2。当前负荷/日前归因5920/3098元；保留负荷中心化离散和长协校准，仅把日前全局中位数改成六小时块中位数，维持原收缩强度，避免无依据加大总偏差。', [('np.median(e[:,:,2].mean(axis=1))', 'np.repeat(np.median(e[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6)')])
submit(6, '负荷近无偏，日前六日−33至−59、午间块−85，固定/当前日前归因39.81万/28.41万元；长协六日约+2.1且当前敏感性6167元。日前中心从0.10全局+0.35块改为0.15全局+0.60块，并加入收缩长协中位数校准；保留日前完整波动与原预测锚，不视六日为确定未来。', [('.10*e.mean()+.35*block', '.15*e.mean()+.60*block'), ('    return expected_cap', '    out[:,:,1] += .60*n/(n+2.)*np.median((ha[:,:,1]-hf[:,:,1]).mean(axis=1))\n    return expected_cap')])
submit(7, '负荷比六日0.924—0.940稳定偏低，日前均为−33至−122；当前日前归因41.52万元，负荷2.99万元。保留负荷设置，将日前中心提升为0.20全局+0.55块，并使锚使用0.55日中位数残差；保留联合离散以表达幅度差异，归因不作可达收益解释。', [('.10*e.mean()+.35*np.repeat', '.20*e.mean()+.55*np.repeat'), ('anchor[:,2] += .20*e.mean()', 'anchor[:,2] += .55*np.median(e.mean(axis=1))')])
submit(8, '负荷比六日0.919—0.930持续偏低，当前负荷归因2.11万元、真实缺额1.55万元；日前固定归因为零。仅把负荷块中心从逐小时比例均值改为块电量比的日中位数，保留0.50收缩和0.45离散；此举降低小时小分母影响，不凭弱日前敏感性改价格。', [('np.median(r.reshape(n,4,6).mean(axis=2),axis=0)', 'np.median(np.clip(safe_ratio(ha[:,:,0].reshape(n,4,6).sum(axis=2),hf[:,:,0].reshape(n,4,6).sum(axis=2)),.70,1.30)-1,axis=0)')])
submit(9, '负荷近无偏，日前五日负一天+12、块均值−18/−54/−55/+2；当前日前归因26.06万元且原策略没有日前校准。新增0.70中心化日前联合残差与0.50收缩块中位数偏移，保留原负荷和长协设置；有一次反向日，故不作全量确定偏移。', [('out[:,:,2] = current[None,:,2]', 'out[:,:,2] += .70*(e-e.mean(axis=0))+.50*n/(n+2.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])
submit(10, '日前日残差−33.42至−35.77、四块均约−34至−35，负荷日比0.978—0.996；当前日前归因4066元仍非零。将日前块偏移0.50提高至0.90以反映六日重复水平偏差，其余负荷/波动/近三日差项及原预测锚保持；短窗仍不能保证未来持续。', [('.50*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)', '.90*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)')])

submit(11, '固定负荷归因11.87万元、真实缺额15.48万元；负荷日均残差从+14降到−3.5且日比受小时分母影响，价格归因均零。使用加性负荷联合残差0.90及0.45收缩块中位数中心，原预测权重2；不外推下降趋势、不把负荷日比当作稳定尺度偏差。', body='''n = len(hf)
d = ha[:,:,0]-hf[:,:,0]
center = np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]+.90*(d-d.mean(axis=0))+.45*n/(n+2.)*center)
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])''')
submit(12, '负荷前四日正后两日负，保留原保守加性负荷中心；日前六日负且幅度−5至−24，当前日前归因1.55万元、原代码未校准价格。加入0.45中心化日前波动和0.55收缩块中位数偏移，长协也按0.60收缩日中位数校准；不外推日前单调变化。', [('    return expected_cap', '    e = ha[:,:,2]-hf[:,:,2]\n    out[:,:,2] += .45*(e-e.mean(axis=0))+.55*n/(n+2.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)\n    out[:,:,1] += .60*n/(n+2.)*np.median((ha[:,:,1]-hf[:,:,1]).mean(axis=1))\n    return expected_cap')])
submit(13, '负荷近无偏，日前五日负一天近零，前两块约−52而晚块−6；当前日前归因23.63万元，长协负敏感性不等于过校准。保留联合波动与长协，日前中心由0.45全局+0.20块改为0.25全局+0.50块，保留n/(n+2)收缩，避免把凌晨偏差等量搬到晚间。', [('.45*np.median(e.mean(axis=1))+.20*np.repeat', '.25*np.median(e.mean(axis=1))+.50*np.repeat')])
submit(14, '负荷日比0.978—0.986稳定偏低，日前六日负但首块−5、后两块−58/−57；当前日前归因22.51万元。将情景及锚的日前中心由0.35块+0.30全局中位数改为0.60块+0.20全局，保留负荷与价格离散；局部持续证据强于统一时段校准，但样本仅六日。', [('.35*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)+.30*np.median(e.mean(axis=1))', '.60*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)+.20*np.median(e.mean(axis=1))')])
submit(15, '负荷日比0.989—1.004、方向有切换且块残差仅−1.7至+0.7MW，真实缺额3.21万元、当前负荷归因2.47万元；价格敏感性近零。保留负荷完整中心化离散，中心由0.25全局+0.55块减至0.10全局+0.35块，降低短窗小偏差驱动的减量；不据此宣称负荷校准已过度。', [('.25*r.mean()+.55*b_load', '.10*r.mean()+.35*b_load')])
submit(16, '负荷日比1.092—1.099稳定偏高，当前负荷负敏感性不足以推翻重复正误差；日前五负一正、午间块−77但晚块+2，当前日前归因25.94万元。仅把日前块系数0.20增至0.50，保留日中位数中心、离散和负荷设置，以明确区分时段并保留反向日风险。', [('.20*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)', '.50*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)')])
submit(17, '负荷五日+3至+5MW、一日−11.6，当前负荷归因11.64万元、真实缺额16.48万元；日前归因仅3941元。将加性负荷块中位数中心0.30增至0.65并保留n/(n+2)收缩和原联合波动；中位数防止单个反向日主导，不据此剔除该日情景，价格维持。', [('.30*n/(n+2.)*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)', '.65*n/(n+2.)*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)')])
submit(18, '负荷六日均负但−4.5至−26.5波动大，真实缺额13.22万元并有过量/正偏差成本，当前负荷归因11.25万元。将0.85块均值负荷中心换为0.65块日中位数，保留0.85联合离散及价格设置；避免两个大负残差决定所有情景中心，并不假定低负荷结束。', [('.85*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)', '.65*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)')])
submit(19, '固定负荷/日前归因1.94万/1.88万元，真实缺额2.44万元；负荷小幅偏正，长协六日正、日前五负一正且晚间块反向。加入负荷0.80中心化离散与0.55收缩块中心、长协0.75收缩中心、日前0.55离散与0.50收缩块中位数；保留原预测锚，六日不支持全量修正。', body='''n = len(hf)
e = ha-hf
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.85,1.15)-1
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.80*(r-r.mean(axis=0))+.55*n/(n+2.)*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)))
out[:,:,1] += .75*n/(n+2.)*np.median(e[:,:,1].mean(axis=1))
out[:,:,2] += .55*(e[:,:,2]-e[:,:,2].mean(axis=0))+.50*n/(n+2.)*np.repeat(np.median(e[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6)
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])''')
submit(20, '负荷五日负一天+7，最新日比1.064，真实缺额12.84万元、当前负荷归因10.42万元；价格归因较小。给原0.25块均值+0.35块中位数负荷中心增加n/(n+3)样本收缩，联合残差0.95及价格校准保持；小样本方向混合不适合无收缩的减量中心。', [('.25*bd+.35*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)', 'n/(n+3.)*(.25*bd+.35*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6))')])

submit(21, '日前六日−36至−96、块均值−29至−73，当前日前/长协归因35.14万/2.87万元；长协六日均约+1，负荷有正负混合。保留负荷与联合波动，把日前中心0.45块+0.20中位数提升为0.60块+0.25中位数；长协从0.40均值改为0.75收缩均值，重复方向支持加强但仍保留原预测锚。', [('.45*b+.20*np.median', '.60*b+.25*np.median'), ('.40*(ha[:,:,1]-hf[:,:,1]).mean()', '.75*n/(n+2.)*(ha[:,:,1]-hf[:,:,1]).mean()')])
submit(22, '日前日偏差由−34.5逐渐到−12.9，当前日前归因为零；负荷正负交替且当前负荷归因7.45万元。保留负荷联合分布，不外推价格趋势；将日前中心的全窗中位数改为全窗与最近三日中位数各半，使原0.85收缩修正兼顾幅度变化与六日证据，锚与情景同步修改。', [('np.median(e.mean(axis=1))', '(.50*np.median(e.mean(axis=1))+.50*np.median(e[-min(n,3):].mean(axis=1)))')])
submit(23, '负荷六日约−3.2至−4.1MW、各块−3.2至−4.1，当前负荷归因2979元而固定2.90万元；日前略正，现有配置已经包含。仅将情景与锚负荷中心由0.55块+0.35全局改为0.40块+0.50全局，保持总强度0.90但增加跨时段汇总，减少六日块估计噪声；保留联合离散。', [('.55*block_load+.35*d.mean()', '.40*block_load+.50*d.mean()')])
submit(24, '负荷六日稳定+2.7至+3.5MW，负敏感性不证明过校准；日前六日−22.5至−36.2，当前日前归因2.89万元。情景和锚的日前块系数从0.45增至0.75，保留近三日差项、联合离散及负荷中心；多日一致方向支持加强，幅度仍存在变化。', [('.45*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)', '.75*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)')])
submit(25, '负荷六日+2.52至+2.93MW、日比1.015—1.017，真实缺额9945元；当前负荷负归因仅是输入反事实，日前归因99元。将情景和锚的加性负荷全局中心0.80提高至0.95，保留离散及现有价格处理；重复稳定正误差支持接近全量中心，不依赖未来延续假设。', [('.80*d.mean()', '.95*d.mean()')])
submit(26, '负荷六日稳定−0.47至−0.84MW，日前均约+1至+3；长协日偏差两正三负再正，缺乏稳定中心且固定/当前长协归因均零。保留负荷与日前处理，只取消长协中位数偏移，将价格校准循环限定日前；不从微小负日前归因推断过校准。', [('for j in (1,2):', 'for j in (2,):')])
submit(27, '负荷六日−12.8至−14.2MW，各块也接近，固定/当前负荷归因10.82万元/1750元，真实缺额4099元；价格贡献较小。将负荷情景的中心化离散从1.05减至0.85，保留0.85总中心、全部历史日及锚；稳定偏差支持减少放大的残差幅度，不把小归因解读为没有风险。', [('1.05*(d-d.mean(axis=0))', '.85*(d-d.mean(axis=0))')])
submit(28, '负荷六日+3.38至+4.71MW、日比1.020—1.028，日前六日负、现有校准下日前归因仅15元；负荷负敏感性不否定实际正残差。负荷情景与锚从纯0.95全局中心改为0.65全局+0.30块中心，总幅度不变；保留0.60离散和价格设置以利用有限时段差异。', [('.95*r.mean()', '.65*r.mean()+.30*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)')])
submit(29, '负荷日均残差−1.8至+6.7、块均值+4.8/+1.4/+5.6/−5.8；当前负荷归因10.87万元、真实缺额14.29万元，价格敏感性仅约30元。保持加性联合离散和样本收缩，将中心由0.20块+0.20全局改为0.45块+0.10全局，表达观测时段方向差异；全局正偏差不宜平均铺到晚间。', [('.20*b+.20*d.mean()', '.45*b+.10*d.mean()')])
submit(30, '日前前四日负后两日+6.8/+23.3，块均值−15/+5/−19/−69，当前日前归因15.10万元。保留日前0.80联合波动，中心从0.25全局中位数改为0.15全局加0.40块日中位数、共同使用n/(n+2)收缩；不外推反转，负荷设置维持。', [('.25*n/(n+2.)*np.median(e.mean(axis=1))', 'n/(n+2.)*(.15*np.median(e.mean(axis=1))+.40*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6))')])

submit(31, '负荷日残差从+6.54降至+0.11，后期诊断出现3—8过量小时；日前六日均负且有−103异常日，当前日前归因21.59万元。负荷中心改为全窗中位数40%和近三日中位数60%，不外推下降；增加0.75中心化日前联合残差，保留原收缩日前中位数中心和锚，以表达尾部而不让单日支配中心。', [('center = .85*np.median(d.mean(axis=1))', 'center = .85*(.40*np.median(d.mean(axis=1))+.60*np.median(d[-min(n,3):].mean(axis=1)))'), ('out[:,:,2] += shift_da', 'out[:,:,2] += shift_da+.75*((ha[:,:,2]-hf[:,:,2])-(ha[:,:,2]-hf[:,:,2]).mean(axis=0))')])
submit(32, '负荷六日均+2.4至+5.4MW，块残差从早间+2.3到晚间+5.1，真实缺额5.09万元、当前负荷归因3281元；价格敏感性很小。情景及锚的0.95全局负荷中心改为0.55全局+0.40块均值，总修正强度不变，保留联合离散；时段差异仅部分采用以限制六日估计误差。', [('.95*d.mean()', '.55*d.mean()+.40*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)')])
submit(33, '负荷日均正负切换且小，日前六日正、晚块+20.7显著大于午块+3.2，当前日前归因9872元。将日前0.65全局中心改为0.30全局+0.45块中心，并让锚采用同一中心；保留0.45联合波动和负荷设置，不将近期上升外推到未来。', [('.45*(e-e.mean(axis=0))+.65*e.mean()', '.45*(e-e.mean(axis=0))+.30*e.mean()+.45*b'), ('    return expected_cap', '    anchor[:,2] += .30*e.mean()+.45*b\n    return expected_cap')])
submit(34, '负荷日残差正负混合且日比与电量方向不完全一致，真实缺额15.50万元；日前六日负−14至−39，当前日前归因2.57万元。重写为加性负荷0.90联合离散及0.40收缩块中位数，加入0.75收缩日前中位数、0.65收缩长协中位数；保留原预测锚，不外推价格趋势或误用比例中心。', body='''n = len(hf)
e = ha-hf
d = e[:,:,0]
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]+.90*(d-d.mean(axis=0))+.40*n/(n+2.)*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6))
out[:,:,1] += .65*n/(n+2.)*np.median(e[:,:,1].mean(axis=1))
out[:,:,2] += .75*n/(n+1.)*np.median(e[:,:,2].mean(axis=1))
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])''')
submit(35, '日前六日约−35至−41，已有校准当前敏感性约13元；当前负荷归因8.63万元、真实缺额11.57万元，负荷块残差−6.5/+0.7/−6.1/−1.8。保留联合离散和价格，负荷中心由0.25均值+0.25日中位数+0.35块改为0.15+0.15+0.55，总强度0.85不变；局部正负差异不宜用统一中心覆盖。', [('.25*d.mean()+.25*np.median(d.mean(axis=1))+.35*bd', '.15*d.mean()+.15*np.median(d.mean(axis=1))+.55*bd')])
submit(36, '负荷近无偏，日前日残差混合且末日−19.7，块均值+2/−9/−14/+6；当前日前归因4.91万元，原策略没有价格情景。新增0.65中心化日前联合残差和0.30收缩块日中位数中心，保留负荷和原预测锚；较小中心避免把末日负偏差当成稳定过程。', [('    return expected_cap', '    e = ha[:,:,2]-hf[:,:,2]\n    out[:,:,2] += .65*(e-e.mean(axis=0))+.30*n/(n+3.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)\n    return expected_cap')])
submit(37, '负荷五日正一日负、某日日比2.103而日均残差14.9，支持沿用加性形式；真实缺额19.16万元、当前负荷归因9.47万元。块中位数负荷中心从0.25增至0.55并加入锚，保留n/(n+2)收缩和0.95联合离散；日前六日稳定负，保持已有修正，不推断尖峰继续。', [('.25*n/(n+2.)', '.55*n/(n+2.)'), ('anchor = current.copy()', 'anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]+center)')])
submit(38, '负荷六日比1.091—1.096稳定偏高，负输入敏感性不等于过校准；日前六日−5至−22、当前日前归因2008元。保留负荷设置，将日前中心0.30块+0.15日中位数改为0.40块+0.30日中位数，并给锚加入0.30日中位数修正；价格幅度不稳定，继续保留0.85离散。', [('.30*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)+.15*np.median', '.40*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)+.30*np.median'), ('    return expected_cap', '    anchor[:,2] += .30*np.median(e.mean(axis=1))\n    return expected_cap')])
submit(39, '负荷六日−2.95至−5.26MW且各块均负，固定/当前负荷归因3.78万/1.59万元；日前稳定约−11但当前贡献仅97元。将情景与锚负荷全局中心0.65提高至0.85，保留0.90联合离散及价格设置；重复偏差支持更充分中心，离散仍覆盖日间差异。', [('.65*d.mean()', '.85*d.mean()')])
submit(40, '固定负荷/日前归因2.35万/1.82万元，真实缺额6.16万元；负荷六日+1.84至+8.56，日前六日负但晚块正。新增0.70加性负荷联合离散、0.75收缩块中位数中心，并同步负荷锚；日前采用0.45中心化离散+0.35收缩块中位数，长协近无偏保持原值，不外推负荷增长。', body='''n = len(hf)
e = ha-hf
d = e[:,:,0]
center = .75*n/(n+2.)*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]+center+.70*(d-d.mean(axis=0)))
out[:,:,2] += .45*(e[:,:,2]-e[:,:,2].mean(axis=0))+.35*n/(n+2.)*np.repeat(np.median(e[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6)
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]+center)
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')

submit(41, '固定负荷归因2.22万元、真实缺额3.12万元，负荷五日正一日负且块均值+0.4至+2.1；价格贡献各47元。新增0.80加性中心化负荷情景与0.50收缩块日中位数中心，保留原预测锚和原价格；六日不支持确定增加负荷，弱中心配合完整历史日表达不确定性。', body='''n = len(hf)
d = ha[:,:,0]-hf[:,:,0]
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]+.80*(d-d.mean(axis=0))+.50*n/(n+2.)*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6))
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])''')
submit(42, '负荷六日+2.9至+5.1MW、真实缺额1.88万元，价格稳定且当前价格归因近零；当前负荷负敏感性不能证明过校准。将情景和锚的负荷全局系数0.50增至0.65，块0.30与离散0.45保留，使总中心从0.80至0.95；仍保留历史波动与锚权重。', [('.50*r.mean()+.30*np.repeat', '.65*r.mean()+.30*np.repeat')])
submit(43, '负荷近无偏，日前五日负一日近零、午块−64而其他块约−14至−20，当前日前归因18.76万元。情景及锚日前中心从0.10全局均值+0.40块均值改为0.15日中位数+0.55块日中位数，保留完整中心化波动；用稳健中心限制−76日影响，不把负偏差等幅外推。', [('.10*e.mean()+.40*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)', '.15*np.median(e.mean(axis=1))+.55*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])
submit(44, '固定负荷归因8209元、真实缺额7971元；负荷日比0.997—1.002无稳定方向，价格归因各49元。新增0.75中心化负荷比例残差情景、保留原预测权重3，不加入方向性负荷中心或价格偏移；只表达已观测波动，避免把微小日均偏差固化。', body='''n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.90,1.10)-1
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.75*(r-r.mean(axis=0))))
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[3.,np.ones(n)])''')
submit(45, '负荷稳定小幅正，日前前四日负后两日正、块均值+2/+1/−13/+7，当前日前归因3737元。保留负荷与联合波动，日前中心从0.55全局日中位数改为0.45块日中位数，沿用n/(n+2)收缩；空间差异比统一负偏移更符合六日证据，不预测反向日持续。', [('pc = .55*n/(n+2.)*np.median(e.mean(axis=1))', 'pc = .45*n/(n+2.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])
submit(46, '负荷日残差−9.9至+9.1，块均值−2.9/−0.3/+4.5/+2.8，当前负荷归因10.58万元、真实缺额17.32万元；日前现有修正下归因499元。让原预测锚采用情景已用的0.15全局+0.10块均值+0.35块中位数负荷中心，其余均保留；统一中心但仍保留联合离散，不假定波动单边。', [('anchor = current.copy()', 'anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]+.15*d.mean()+.10*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)+.35*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6))')])
submit(47, '日前六日负但−8至−119差异大、午块−94，当前日前归因28.66万元；负荷日均正负混合。日前中心改为0.45块日中位数+0.30日中位数并同步锚，保留原1.00联合波动、负荷与长协；加强重复负偏差同时用中位数限制大负日控制中心。', [('.30*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)+.20*np.median(e.mean(axis=1))', '.45*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)+.30*np.median(e.mean(axis=1))'), ('    return expected_cap', '    anchor[:,2] += .45*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)+.30*np.median(e.mean(axis=1))\n    return expected_cap')])
submit(48, '负荷日均近零且混合，日前六日−16至−178、四块均显著负，固定/当前日前归因58.29万/43.71万元。情景与锚日前中心从0.20日中位数+0.30块均值提高为0.45日中位数+0.35块均值，保留0.85联合残差；主要增加稳健中心，避免异常日−178支配全部修正。', [('.20*np.median(e.mean(axis=1))+.30*np.repeat', '.45*np.median(e.mean(axis=1))+.35*np.repeat')])
submit(49, '负荷六日比0.933—0.937稳定偏低，日前均−23至−56，当前日前归因15.76万元；长协负归因不等于偏差可忽略，实际长协六日约−2.1。保留负荷与长协校准，日前中心从0.15日中位数+0.25块增为0.30日中位数+0.45块；锚同步且保留0.85波动，短窗仍不保证延续。', [('price_center = .15*np.median(e.mean(axis=1))+.25*np.repeat', 'price_center = .30*np.median(e.mean(axis=1))+.45*np.repeat')])
submit(50, '负荷比0.999—1.001、长协稳定约+2.35；日前均误差小、MAE5.64而标准差12.46，日残差有反向，当前日前贡献−15元不能单独证明过校准。把日前中心化离散从0.85收缩至0.50，保留0.15块中心、长协重复偏差校准和负荷情景，以降低短窗价格尾部对决策的影响。', [('.85*(e-e.mean(axis=0))', '.50*(e-e.mean(axis=0))')])
