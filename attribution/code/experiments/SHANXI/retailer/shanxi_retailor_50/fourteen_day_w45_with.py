"""Kov: week 45 with-attribution, explicit case-specific author edits only."""
from record_fourteen_day_proposals import record

BRANCH = 'with_attribution'
WEEK = 45

def submit(sid, evidence, edits):
    record(BRANCH, WEEK, sid, evidence, edits=edits, source_kind='previous_strategy.py')

submit(1, '负荷六日日均比0.9423—0.9432且小时比标准差0.0048；固定负荷归因165926元，现策略负贡献不视为过度校准证据；保留完整负荷中心和日前价格修正，将负荷中心化扰动从0.55降至0.35，减少稳定比例估计中的小时噪声；六天不能确定后续偏差不变。', [('.55*(r-r.mean(axis=0))','.35*(r-r.mean(axis=0))')])
submit(2, '负荷比日均0.9694—1.0718、小时标准差0.1603，方向不稳定；固定/现策略负荷贡献148030/89626元，实际仍反复发生缺额成本；保留分块中心，将联合负荷残差幅度0.90恢复为1.00以保留已见离散性，不根据日均上偏强加更高中心；六日尾部不一定重复。', [('.90*(r-r.mean(axis=0))','1.00*(r-r.mean(axis=0))')])
submit(3, '日前实际减预测六日均为负35—45元，负荷比例接近1；固定日前归因109532元，现策略15896元且主要来自无历史首日；保留日前中心，将其中心化残差系数0.60改0.45，降低短窗噪声对稳定偏移的干扰；归因不是可达部署收益。', [('.60*(e[:,:,2]-e[:,:,2].mean(axis=0))','.45*(e[:,:,2]-e[:,:,2].mean(axis=0))')])
submit(4, '负荷六日日均比均低于1，0.9795—0.9938；固定负荷贡献51111元，现策略22772元，日前日均则有正负变化；仅将负荷中心0.70*n/(n+2)改0.90*n/(n+1)，较充分利用重复的负荷下偏，保留价格及扰动；偏差幅度仍不确定。', [('.70*n/(n+2.)*np.median(r.mean(axis=1))','.90*n/(n+1.)*np.median(r.mean(axis=1))')])
submit(5, '日前四块实际减预测为10.68/-66.12/-38.23/-5.71元，六日有五日均为负；固定/现策略日前贡献232400/192276元，仍为主要输入敏感性；将日前分块中心0.45改0.70，保留n/(n+2)收缩及全幅联合残差，避免仅用日均掩盖块差；六日波动很大，不假定每块偏差持久。', [('.45*n/(n+2.)*np.repeat(np.median(e[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6)','.70*n/(n+2.)*np.repeat(np.median(e[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6)')])
submit(6, '六日负荷比0.9353—0.9412而日前日均残差-60.34至65.70元，价格方向混合；固定负荷贡献176448元，现策略8599.7元；把原始锚点的负荷也设为已校准情景的平均负荷，去除负荷锚点与稳定校准中心的不一致，价格锚点仍保持原始值；不把价格负贡献等同过校准。', [('return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])','anchor = current.copy()\n    anchor[:,0] = out[:,:,0].mean(axis=0)\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])')])
submit(7, '六日负荷比稳定1.0646—1.0687且标准差0.0093；现策略负荷归因为负不能证明上调有错，实际仍有少量缺额成本；保留完整负荷中心，将负荷中心化扰动0.45降0.30，减小稳定比例周内的偶然小时噪声；日前正负变化保留原估计。', [('.45*(r-r.mean(axis=0))','.30*(r-r.mean(axis=0))')])
submit(8, '六日日前均为正7.59—30.76元，四块均为正15.80—31.26元；固定/现策略日前贡献41596/31069元但现策略总额主要来自无历史首日；仅将日前全日中心权重0.25增至0.35，保留0.50分块项及原负荷修正，作为温和偏差补偿；不能凭归因数额预测收益。', [('.25*np.median(e.mean(axis=1))','.35*np.median(e.mean(axis=1))')])
submit(9, '六日负荷比五日高于1，范围0.9989—1.0199，四块负荷误差都为正；固定/现策略负荷贡献23185/18437元，实际六日均有缺额成本；将分块负荷中心0.35改0.55，仍保留n/(n+3)收缩和残差分布，温和修正重复低估；幅度并不稳定。', [('.35*n/(n+3.)*np.repeat(np.median(r.reshape(n,4,6).mean(axis=2),axis=0),6)','.55*n/(n+3.)*np.repeat(np.median(r.reshape(n,4,6).mean(axis=2),axis=0),6)')])
submit(10, '负荷六日均下偏，但末日-6.02MW明显大于其余-1.62至-3.28MW；固定/现策略负荷贡献52010/13520元；将全日及分块负荷中心的算术均值改成逐日中位数，保留全幅中心化残差来表达不确定性，避免单日大误差拉动中心；日前持续负偏修正保持。', [('np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)','np.repeat(np.median(r.reshape(n,4,6).mean(axis=2),axis=0),6)'),('.50*r.mean()','.50*np.median(r.mean(axis=1))')])

submit(11, '六日负荷实际减预测均负9.33—16.91MW，但小时比例标准差0.1784；固定/现策略负荷贡献388680/181774元；把原始锚点负荷改为与情景相同的收缩加性中心，消除锚点持续零校准的抵消，同时保留全幅负荷扰动；日间幅度仍有变化。', [('return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])','anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]+.90*n/(n+1.)*center)\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])')])
submit(12, '负荷前三日日均约+3.5MW，后三日为-1.79/-6.93/-5.01MW，不能认定转向会持续；固定/现策略负荷贡献196420/48142元；分块负荷中心改为全历史中位数与最近至多三日中位数各半，保留0.55收缩强度及联合残差，兼顾旧证据和新变化；日前高波动模型保持。', [('b = np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)','b = np.repeat(.50*np.median(d.reshape(n,4,6).mean(axis=2),axis=0)+.50*np.median(d[-min(n,3):].reshape(min(n,3),4,6).mean(axis=2),axis=0),6)')])
record(BRANCH,WEEK,13,'从已知固定策略修改；日前六日均偏高28.56—32.50元，负荷日均正负混合且小时比例标准差0.0265；固定负荷/日前贡献25666/10566元；引入收缩日前全日中位偏移和零均值负荷联合残差，不强加有方向的负荷中心；保留原报价上限，六日不足以支持永久偏移。',body='''n = len(hf)
e = ha-hf
anchor = current.copy()
anchor[:,2] += .80*n/(n+2.)*np.median(e[:,:,2].mean(axis=1))
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]+.70*(e[:,:,0]-e[:,:,0].mean(axis=0)))
out[:,:,2] += .35*(e[:,:,2]-e[:,:,2].mean(axis=0))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')
record(BRANCH,WEEK,14,'从已知固定策略修改；六日负荷比1.0123—1.0262、日前日均误差18.43—29.09元均同向；固定负荷/日前贡献19509/6125元且六日均有缺额成本；采用0.90*n/(n+1)负荷比例中位中心与0.60*n/(n+2)日前中位中心，加入0.60负荷和0.40价格联合残差；样本较短仍收缩，未据负的中长期贡献反向校准。',body='''n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
e = ha[:,:,2]-hf[:,:,2]
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+.90*n/(n+1.)*np.median(r.mean(axis=1))))
anchor[:,2] += .60*n/(n+2.)*np.median(e.mean(axis=1))
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,anchor[None,:,0]+.60*current[None,:,0]*(r-r.mean(axis=0)))
out[:,:,2] += .40*(e-e.mean(axis=0))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')
submit(15, '六日日前日均均负5.01—25.45元，四块均值接近-10至-12元；固定/现策略日前贡献31969/23550元；将日前全日中位中心0.70增至0.90，保留n/(n+1)及中位数以避免末日极端值主导；价格方向一致但幅度不确定，其他校准保持。', [('.70*n/(n+1.)*np.median(e.mean(axis=1))','.90*n/(n+1.)*np.median(e.mean(axis=1))')])
submit(16, '日前六日均正12.24—32.36元，四块为24.44/13.92/18.07/32.58元；现策略日前贡献26093元且首日占较大部分；将单一0.65全日中心改为0.35全日加0.35分块中心并保留n/(n+2)，让块差进入估计而不过度提升总体幅度；六日块差未必持续。', [('.65*n/(n+2.)*np.median(e.mean(axis=1))','n/(n+2.)*(.35*np.median(e.mean(axis=1))+.35*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6))')])
submit(17, '负荷日均-0.91至3.92MW且标准差0.0392，现策略仍把负荷设为确定预测；固定/现策略负荷贡献约61588/61596元，其中第4日占主要部分；为现有联合情景加入0.75倍中心化加性负荷残差，保留无偏负荷锚点，不因单日归因强设负荷趋势；日前校准保留。', [('out = np.repeat(current[None],n,axis=0)','out = np.repeat(current[None],n,axis=0)\n    out[:,:,0] = np.maximum(0,current[None,:,0]+.75*(e[:,:,0]-e[:,:,0].mean(axis=0)))')])
submit(18, '日前前三日日均为正7.39—16.57元、后三日负25.08—36.08元，块均值首块+19.96而其余-13.65至-20.96元；现策略日前贡献134437元；价格中心由0.35全日+0.25分块改0.20全日+0.40分块，同总权重表达异号块差，保持残差与负荷估计；不外推三日转向。', [('.35*np.median(e.mean(axis=1))+.25*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)','.20*np.median(e.mean(axis=1))+.40*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)')])
submit(19, '负荷比稳定0.9770—0.9802，日前五日日均负而一日+73.36元；固定/现策略日前贡献262698/227186元显示价格重要但不能证明偏差可稳定修正；将分块日前中心0.50降为0.35，保留完整价格残差以表达方向不确定性，负荷重复下偏修正不变。', [('pc = .50*n/(n+2.)','pc = .35*n/(n+2.)')])
submit(20, '六日负荷实际减预测均正1.27—10.52MW且小时比例标准差0.1716，实际持续有缺额成本；固定/现策略负荷贡献91284/57241元；锚点负荷采用与情景相同的收缩加性中心，保留0.95负荷联合残差和原价格锚点，避免原始锚点抵消重复低估证据；不假定增长持续。', [('return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[1.5,np.ones(n)])','anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]+n/(n+1.)*(.50*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)+.30*np.median(d.mean(axis=1))))\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[1.5,np.ones(n)])')])

submit(21, '日前六日日均均负19.07—33.23元，但四块均值-51.34/-0.30/-25.24/-34.19元；固定/现策略日前贡献261696/168661元；将0.95全日中心分成0.55全日加0.40分块中位中心，保留n/(n+0.5)与完整联合价格残差，识别不同块的偏移而不增加总强度；负荷末日正偏不作趋势外推。', [('shift = .95*n/(n+.5)*np.median((ha[:,:,2]-hf[:,:,2]).mean(axis=1))','price_error = ha[:,:,2]-hf[:,:,2]\n    shift = n/(n+.5)*(.55*np.median(price_error.mean(axis=1))+.40*np.repeat(np.median(price_error.reshape(n,4,6).mean(axis=2),axis=0),6))')])
submit(22, '负荷日均-14.75至4.07MW、小时比例标准差0.1776，末两日均有较大负偏；固定/现策略负荷贡献209567/97035元；将负荷中心化残差0.95改1.00，保留稳健分块中心和收缩，不因末两日径直加大负中心；价格分块修正保持，短窗尾部不确定。', [('.95*(d-d.mean(axis=0))','1.00*(d-d.mean(axis=0))')])
submit(23, '日前日均从-129.67、-83.45收窄至末日+4.45元，六日不能证明持续收窄；现策略日前贡献287184元；分块价格中心改为0.50全历史均值、0.25全历史中位数、0.25最近至多三日中位数，兼顾长期窗口和新变化，原总系数及全幅残差不变；不根据中长期负归因反向调整。', [('.50*e.reshape(n,4,6).mean(axis=(0,2))+.50*np.median(e.reshape(n,4,6).mean(axis=2),axis=0)','.50*e.reshape(n,4,6).mean(axis=(0,2))+.25*np.median(e.reshape(n,4,6).mean(axis=2),axis=0)+.25*np.median(e[-min(n,3):].reshape(min(n,3),4,6).mean(axis=2),axis=0)')])
submit(24, '日前日均五日为负而一日+3.41元，负偏幅度22.73—51.42元；固定/现策略日前贡献183744/88291元；将分块价格中心的逐日均值改为逐日中位数，保留全日中位中心和0.90残差，减少单日幅度异常对块中心的影响；不把六日归因当部署收益。', [('np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)','np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])
record(BRANCH,WEEK,25,'从已知固定策略修改；负荷日均-3.81至6.04MW且小时比例标准差0.1274，固定负荷贡献157727元且第4日贡献突出；日前六日均正7.23—15.96元；引入0.90中心化加性负荷情景和0.50*n/(n+2)分块中位中心，日前采用0.65*n/(n+2)全日中位中心与0.35残差；保留原始价格上限，不把单日高成本视为长期规律。',body='''n = len(hf)
d = ha[:,:,0]-hf[:,:,0]
e = ha[:,:,2]-hf[:,:,2]
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]+.50*n/(n+2.)*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6))
anchor[:,2] += .65*n/(n+2.)*np.median(e.mean(axis=1))
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,anchor[None,:,0]+.90*(d-d.mean(axis=0)))
out[:,:,2] += .35*(e-e.mean(axis=0))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')
submit(26, '负荷六日日均比0.9407—0.9445且小时标准差0.0060，实际缺额成本每日至多约699元；固定负荷贡献163187元而现策略负值不能据此取消重复下偏校准；保留负荷中心，将其中心化残差0.50降0.30，减少稳定比例中的偶然小时噪声；价格混合方向处理不变。', [('.50*(r-r.mean(axis=0))','.30*(r-r.mean(axis=0))')])
submit(27, '日前日均-103.21至29.31元，首块均值+34.87而其余均为负；固定/现策略日前贡献324722/275792元说明价格重要但方向不稳定；将价格中心化残差1.05降为1.00，保留完整实测离散性而不再放大，并保留分块中位中心与小权重锚点；不依据一日极值增加偏移。', [('1.05*(e-e.mean(axis=0))','1.00*(e-e.mean(axis=0))')])
submit(28, '负荷比0.9750—0.9781稳定，日前日均有正负、块均值24.25/-9.88/3.45/40.04元；固定/现策略日前贡献227210/166737元；将日前分块中位中心0.55增至0.70，仍用n/(n+2)收缩及全幅价格残差，温和利用块差而不加全日同向偏移；六日块差可能变化。', [('.55*n/(n+2.)*np.repeat(np.median(e[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6)','.70*n/(n+2.)*np.repeat(np.median(e[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6)')])
submit(29, '日前六日均负5.60—40.08元，四块均值均负且中间两块更大；固定/现策略日前贡献227346/175528元；将分块日前中心0.75增至0.90，保留n/(n+2)收缩和0.85残差以承认幅度不稳；负荷末日比例异动与加性均值不一致，保持既有加性负荷模型。', [('.75*n/(n+2.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)','.90*n/(n+2.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])
submit(30, '日前六日日均负偏由-48.56逐步收窄到-16.24元；现策略日前贡献41575元主要来自无历史首日，不能当作持续过校准证据；分块价格中心使用全历史与最近至多三日中位数各半，保留原强度与联合残差，有限吸收较新变化而不外推趋势；负荷噪声模型保持。', [('price_center = 1.00*n/(n+.5)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)','price_center = 1.00*n/(n+.5)*np.repeat(.50*np.median(e.reshape(n,4,6).mean(axis=2),axis=0)+.50*np.median(e[-min(n,3):].reshape(min(n,3),4,6).mean(axis=2),axis=0),6)')])

submit(31, '日前六日日均残差-28.01至-30.22元且四块接近-28至-30元，偏移重复而稳定；固定/现策略日前贡献44184/10821元，现策略后续日贡献有正负；保留价格偏移，将中心化日前残差1.00降至0.60，减少短窗小时噪声；不把负贡献解释为应反向修正。', [('1.00*((ha[:,:,2]-hf[:,:,2])-(ha[:,:,2]-hf[:,:,2]).mean(axis=0))','.60*((ha[:,:,2]-hf[:,:,2])-(ha[:,:,2]-hf[:,:,2]).mean(axis=0))')])
submit(32, '日前六日日均均负10.17—26.66元，第三块-23.05元而第二和末块约-13元；现策略日前贡献35001元仍多日为正；日前中心由0.65全日+0.25分块改0.45全日+0.45分块，保持0.90总强度和n/(n+1)收缩以表达块差；负荷稳定上偏修正保留，块差仅由六日支持。', [('.65*np.median(e.mean(axis=1))+.25*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)','.45*np.median(e.mean(axis=1))+.45*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])
submit(33, '负荷前四日日均-7.90至-11.89MW而末两日+2.90/+8.66MW；固定/现策略负荷贡献157875/74961元，末日实际缺额成本43038元；分块负荷中心改为全历史和最近至多三日中位数各半，保持0.55*n/(n+2)与全幅残差，有限响应新证据而不认定转向持续。', [('np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)','np.repeat(.50*np.median(d.reshape(n,4,6).mean(axis=2),axis=0)+.50*np.median(d[-min(n,3):].reshape(min(n,3),4,6).mean(axis=2),axis=0),6)')])
submit(34, '六日负荷日均-0.71至-1.18MW，比例标准差0.0069，日前日均稳定负36—40元；现策略负荷贡献8851元、实际缺额成本较小；保持稳健负荷和价格中心，将负荷中心化扰动0.90降0.55，降低稳定小误差中噪声的影响；不据中长期负归因撤销其同向校准。', [('.90*(d-d.mean(axis=0))','.55*(d-d.mean(axis=0))')])
submit(35, '日前六日日均-94.06至40.28元，最近三日含明显负极值而日间方向混合；现策略日前贡献289498元，金额不能证明近期中心可靠；将价格中心中最近三日相对全历史的增量权重0.20降0.10，保留主体分块中位数/均值混合和完整残差；负荷六日上偏校准保持。', [('b = b+.20*n/(n+2.)','b = b+.10*n/(n+2.)')])
submit(36, '负荷首日日均+1.09MW，其余五日连续+14.55至17.36MW，实际六日均有缺额成本且末日31769元；固定/现策略负荷贡献45184/42355元；将收缩分块负荷中心0.35提升为0.80，保留n/(n+2)、0.85残差和原始锚点，不直接全量追随新幅度；六天不证明偏差永久存在。', [('center = .35*n/(n+2.)','center = .80*n/(n+2.)')])
submit(37, '日前六日均负24.51—36.62元，四块均值-25.26至-32.00元差异小于负偏本身；固定/现策略日前贡献73931/30859元；中心由0.35全日+0.60分块改0.55全日+0.40分块，保持0.95总强度而增加跨块汇总，减少六日块估计噪声；保留价格残差和负荷分布。', [('.35*np.median(e.mean(axis=1))+.60*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)','.55*np.median(e.mean(axis=1))+.40*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])
submit(38, '日前前四日日均为负、后两日+22.36/+14.91元，首块均值+19.91而其他块约-20至-26元；现策略日前贡献161787元；将全日中位中心权重0.30减至0.15、分块中位中心0.20增至0.35，保持总幅度及均值块项，避免统一负移掩盖块差；不外推最近两日。', [('.30*n/(n+2.)*np.median(e.mean(axis=1))','.15*n/(n+2.)*np.median(e.mean(axis=1))'),('.20*n/(n+2.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)','.35*n/(n+2.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])
submit(39, '日前六日均负1.06—19.99元，四块均值-15.91/-13.14/-9.30/-1.94元；固定/现策略日前贡献39295/22054元；中心由0.55全日+0.30分块改0.35全日+0.50分块，保持总强度以减少末块被全日偏差拉低，保留价格残差及负荷模型；六日块差不保证延续。', [('.55*np.median(e.mean(axis=1))+.30*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)','.35*np.median(e.mean(axis=1))+.50*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])
submit(40, '日前日均正负混合但第三块-12.44、末块+8.66元，现策略日前贡献49102元且并非全来自无历史首日；将情景日前分块中心0.25改0.45，保留n/(n+2)收缩、0.90残差和原始价格锚点，有限利用块差；负荷高离散模型保持，不把块差当确定事实。', [('.25*n/(n+2.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)','.45*n/(n+2.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])

submit(41, '日前日均-33.98至19.71元、六日方向混合，块均值仅-9.44至9.33元；现策略日前贡献95145元，但不能据此推定0.90分块偏移稳定可得；将分块中心0.90降0.65，保留n/(n+2)与全幅价格残差，使大幅波动更多进入情景而非中心；负荷与中长期估计保持。', [('pc = .90*n/(n+2.)','pc = .65*n/(n+2.)')])
submit(42, '日前六日日均+2.35至4.30元且四块均值2.49—4.10元，固定/现策略日前贡献仅367/434元；保持总校准0.85，将日前中心从0.25全日+0.60分块改0.60全日+0.25分块以汇总相近块信息；负荷反复负偏及其较大经济贡献对应的原模型保持，未宣称小价格误差完全无影响。', [('.25*np.median(e[:,:,2].mean(axis=1))+.60*np.repeat(np.median(e[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6)','.60*np.median(e[:,:,2].mean(axis=1))+.25*np.repeat(np.median(e[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6)')])
record(BRANCH,WEEK,43,'从已知固定策略修改；六日负荷比1.0162—1.0210且标准差0.0076，实际六日均有缺额成本，固定负荷贡献9908元；采用0.95*n/(n+0.5)全日比例中位中心与0.35中心化负荷残差；日前小而重复的正偏用0.45*n/(n+2)全日中位修正，其他价格保持；不把六日稳定等同永久规律。',body='''n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.80,1.20)-1
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+.95*n/(n+.5)*np.median(r.mean(axis=1))))
anchor[:,2] += .45*n/(n+2.)*np.median((ha[:,:,2]-hf[:,:,2]).mean(axis=1))
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,anchor[None,:,0]+.35*current[None,:,0]*(r-r.mean(axis=0)))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')
submit(44, '日前日均正负变化，首块+32.69而其余-52.99/-18.00/-15.32元；固定/现策略日前贡献308900/195688元；日前全日中心系数0.60降0.35、分块增量0.25增0.50，保持原有各自历史收缩及残差，降低统一偏移对首块的掩盖；中长期同向偏差与负荷修正保持，不外推块差。', [('shift = .60*n/(n+2.)*np.median((ha[:,:,j]-hf[:,:,j]).mean(axis=1))','shift = (.60 if j == 1 else .35)*n/(n+2.)*np.median((ha[:,:,j]-hf[:,:,j]).mean(axis=1))'),('extra = .25*n/(n+1.)','extra = .50*n/(n+1.)')])
submit(45, '日前六日日均均负24.00—72.59元，但首块+13.76、中间两块-77.06/-106.22元；固定/现策略日前贡献404014/300468元；将日前分块中位中心0.90*n/(n+2)改1.00*n/(n+1)，更充分保留重复块偏差，并保留全幅价格残差避免当作确定修正；负荷估计不改，未来幅度未知。', [('pc = .90*n/(n+2.)','pc = 1.00*n/(n+1.)')])
record(BRANCH,WEEK,46,'从已知固定策略修改；日前六日均负16.99—35.60元，四块负偏且中间两块约-34元，固定日前贡献88154元远大于负荷5358元；采用n/(n+1)下0.60全日加0.40分块日前中位中心、0.60价格残差；负荷六日小幅低估用0.80*n/(n+1)比例中心修正；短窗仅支持收缩估计。',body='''n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.80,1.20)-1
e = ha[:,:,2]-hf[:,:,2]
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+.80*n/(n+1.)*np.median(r.mean(axis=1))))
anchor[:,2] += n/(n+1.)*(.60*np.median(e.mean(axis=1))+.40*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6))
out = np.repeat(anchor[None],n,axis=0)
out[:,:,2] += .60*(e-e.mean(axis=0))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')
submit(47, '负荷日均在+3.85至-6.23MW之间变化，末两日转负，小时比例标准差0.1119；固定/现策略负荷贡献112158/73463元；把分块负荷中心0.65降0.45，保留n/(n+2)和完整加性残差，减轻无稳定方向的中心判断，同时保留离散性；不因两日负偏直接预测持续下降。', [('.65*n/(n+2.)*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)','.45*n/(n+2.)*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)')])
submit(48, '负荷日均-3.30至2.79MW且块均值异号，现策略负荷贡献21838元；将分块负荷中心从纯均值改为逐日均值与逐日中位数各半，保留原中心幅度与完整残差，对单日波动作有限稳健化；日前小幅正偏重复且贡献较低，其原模型保持。', [('b = np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)','b = np.repeat(.50*d.reshape(n,4,6).mean(axis=(0,2))+.50*np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)')])
submit(49, '负荷日均-7.55至6.28MW且小时比例标准差0.1476，固定/现策略负荷贡献198394/116830元，实际同时出现缺额与超额成本；将中心锚点权重2改1，使保留的完整联合历史扰动占更多权重，中心估计及价格小幅校准不变；六日尾部不是保证重复的事件。', [('np.r_[2.,np.ones(n)]','np.r_[1.,np.ones(n)]')])
record(BRANCH,WEEK,50,'从已知固定策略修改；负荷日均-3.75至4.12MW、小时比例标准差0.1337，固定负荷贡献235639元且第4日超额成本突出；构造0.95中心化加性负荷情景与0.60*n/(n+2)分块中位中心，以权重1的锚点保留不确定性；日前六日正偏3.74—12.84元采用0.40*n/(n+3)分块中位中心和0.40残差；不据单日极值强设方向。',body='''n = len(hf)
d = ha[:,:,0]-hf[:,:,0]
e = ha[:,:,2]-hf[:,:,2]
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]+.60*n/(n+2.)*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6))
anchor[:,2] += .40*n/(n+3.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,anchor[None,:,0]+.95*(d-d.mean(axis=0)))
out[:,:,2] += .40*(e-e.mean(axis=0))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[1.,np.ones(n)])''')
