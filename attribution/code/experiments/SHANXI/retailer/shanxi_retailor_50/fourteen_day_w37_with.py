"""Kov: explicit week-37 with-attribution proposals; no economic evaluation."""
from record_fourteen_day_proposals import record

BRANCH = 'with_attribution'
WEEK = 37

def edit(sid, evidence, changes):
    record(BRANCH, WEEK, sid, evidence, edits=changes)

edit(1, '负荷比六日0.942—0.946、DA实际减预测六日−28至−37；固定归因负荷59113、DA72403元，当前DA敏感性17509元，负负荷敏感性不是过校准证明；将原始锚点替换为与情景中心一致的负荷及DA校准锚点，保留残差分散。六日不能确定偏差长期持续。', [
    ('    return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])', '    anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]*(1+.30*np.median(r.mean(axis=1))+.70*np.repeat(np.median(r.reshape(n,4,6).mean(axis=2),axis=0),6)))\n    anchor[:,2] += .85*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])')])

edit(2, '负荷比六日1.074—1.094，DA六日正误差15—29且四时段均值35、21、12、31；固定DA贡献14260元、当前8373元，仍有时段差异；将锚点及情景的单一DA日均中位校准改为六小时时段中位校准，沿用样本长度收缩。负荷负敏感性不用于撤销校准，小时模式仍有不确定性。', [
    ('.85*n/(n+2.)*np.median(e.mean(axis=1))', '.85*n/(n+2.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])

edit(3, '负荷误差标准差31.69、DA121.17，DA日均误差正负交替，固定贡献负荷82672及DA242213元、当前DA161742元；把确定锚点权重2降至1，使现有联合残差相对增加，不加大混合符号的偏差校准。大波动并不保证未来重现。', [
    ('np.r_[2.,np.ones(n)]', 'np.r_[1.,np.ones(n)]')])

edit(4, '负荷比0.994—1.019，DA日均误差−6至8而小时标准差29.95；当前DA贡献18938元，实际正偏差成本20123元；将DA居中残差幅度0.55提高至0.85，保留弱时段中心与负荷处理，避免将接近零的平均误差等同低不确定性。六日尾部估计有限。', [
    ('.55*(e-e.mean(axis=0))', '.85*(e-e.mean(axis=0))')])

edit(5, '负荷日均误差−5至0.7、标准差23.17，固定负荷贡献75186元、当前70386元，实际缺额成本73153元；将负荷居中残差幅度0.80恢复至1.00，不把小均值当作无风险，也不强推不稳定负荷方向。保留价格校准，六日分散仅为样本证据。', [
    ('1+.80*(r-r.mean(axis=0))', '1+1.00*(r-r.mean(axis=0))')])

edit(6, '负荷比接近1，DA标准差143.81且已保留较宽情景，LT实际减预测六日1.5—2.7；固定LT贡献6284元、当前2669元；仅把LT中位偏差校准系数0.60提高至0.85，维持长度收缩及原DA分散，避免在不稳定DA日均上增加方向性。LT幅度外推仍有限。', [
    ('out[:,:,1] += .60*n/(n+2.)', 'out[:,:,1] += .85*n/(n+2.)')])

record(BRANCH, WEEK, 7, '六日负荷实际减预测均正0.7—29.6、标准差31.89，固定负荷贡献70711元和实际缺额成本121407元；从固定重写为六小时总量比的收缩中心及0.90倍联合居中负荷残差，LT持续−2至−3和DA持续正5至13做较温和中位修正，锚点共用校准中心。保留封顶报价，六日不保证负荷偏差持续。', body='''
n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.55,1.55)-1
block = np.repeat(np.median(np.clip(safe_ratio(ha[:,:,0].reshape(n,4,6).sum(axis=2),hf[:,:,0].reshape(n,4,6).sum(axis=2)),.60,1.45)-1,axis=0),6)
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+.85*n/(n+.5)*block))
anchor[:,1] += .80*n/(n+2.)*np.median((ha[:,:,1]-hf[:,:,1]).mean(axis=1))
anchor[:,2] += .60*n/(n+2.)*np.median((ha[:,:,2]-hf[:,:,2]).mean(axis=1))
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.85*n/(n+.5)*block+.90*(r-r.mean(axis=0))))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])
''')

edit(8, '负荷比六日0.916—0.939且已有校准，DA日均误差六日22—30、四时段均值39、18、15、40；固定DA贡献8093元，当前−3656元仅为背景固定的敏感性；把DA全日均值换成时段中位中心以表达稳定正误差的时段差异，系数仍0.75，保留负荷。时段估计有样本误差。', [
    ('.75*e.mean()', '.75*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])

edit(9, '负荷比0.998—1.003，DA日均−44至22且小时标准差122.17；固定DA贡献304527元、当前234330元，均值方向不可靠；原始预测锚点权重2降至1，增加既有联合DA残差在目标中的相对比重，不增加偏差中心。六日无法确认尾部概率。', [
    ('np.r_[2.,np.ones(n)]', 'np.r_[1.,np.ones(n)]')])

edit(10, 'DA实际减预测六日−33至−36且小时标准差5.21，固定DA贡献48080元、当前20740元；负荷误差较不稳定；将原始锚点的DA改为0.95倍日均误差中位校准，维持锚点负荷及现有联合情景，避免稳定DA偏差被未修正锚点稀释。未来仍按历史更新而非锁定常数。', [
    ('    return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])', '    anchor = current.copy()\n    anchor[:,2] += .95*np.median(e.mean(axis=1))\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])')])

edit(11, '负荷标准差35.40、日均−13至8，固定负荷贡献117844元、当前105159元且实际缺额83729元；保留适合负荷比不稳定情况的加法残差，将负荷残差幅度0.90改为1.00，不增加偏差中心或追随最后一日。DA六日正偏差仍沿用现有校准，负荷尾部证据仅六日。', [
    ('.90*(d-d.mean(axis=0))', '1.00*(d-d.mean(axis=0))')])

edit(12, 'DA日均误差−50至25、标准差114.47，固定DA贡献246502元、当前186663元；负荷有20.71标准差且已有0.90残差；把DA居中残差0.45提高至0.85，保留对应日期的负荷与价格配对以及原收缩中心。LT负敏感性不能证明校准错误，六日不能确定未来波动范围。', [
    ('.45*(e-e.mean(axis=0))', '.85*(e-e.mean(axis=0))')])

edit(13, '负荷比0.994—0.996稳定，DA标准差159.44、日均除首日外均负，当前DA贡献347239元远大于其他维度；锚点权重2降至1，增加现有DA残差和收缩时段校准的相对份额，不把负偏差锁定成未来常数。六日分散估计仍不充分。', [
    ('np.r_[2.,np.ones(n)]', 'np.r_[1.,np.ones(n)]')])

record(BRANCH, WEEK, 14, '六日负荷比1.016—1.030，DA日均误差23—26且标准差9.78；固定负荷贡献16504元、DA3281元，实际缺额28304元；由固定改为收缩负荷总量比时段中心及0.60残差，DA用0.85时段校准及0.50残差，LT小幅正偏差用收缩中位修正。校准锚点与联合情景配合，持续性限于六日证据。', body='''
n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1
center = .85*n/(n+1.)*np.repeat(np.median(safe_ratio(ha[:,:,0].reshape(n,4,6).sum(axis=2),hf[:,:,0].reshape(n,4,6).sum(axis=2))-1,axis=0),6)
e = ha[:,:,2]-hf[:,:,2]
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+center))
anchor[:,1] += .70*n/(n+2.)*np.median((ha[:,:,1]-hf[:,:,1]).mean(axis=1))
anchor[:,2] += .85*n/(n+1.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+center+.60*(r-r.mean(axis=0))))
out[:,:,2] += .50*(e-e.mean(axis=0))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])
''')

edit(15, '负荷日均误差−14至8.5但比值日均0.956—1.144，小时标准差32.76；固定负荷贡献91234元、当前82015元、缺额113803元；以加法MW残差及弱收缩时段中位中心替换截在0.75—1.25的乘法残差，保留日期配对和价格校准，减少比值对低预测的放大及尾部截断。偏差方向不稳定，不追随单日。', [
    ('    r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1\n    b_load = np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)\n    out[:,:,0] = np.maximum(0,current[None,:,0]*(1+1.00*(r-r.mean(axis=0))+.10*r.mean()+.35*b_load))', '    d = ha[:,:,0]-hf[:,:,0]\n    b_load = np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)\n    out[:,:,0] = np.maximum(0,current[None,:,0]+1.00*(d-d.mean(axis=0))+.45*n/(n+2.)*b_load)')])

record(BRANCH, WEEK, 16, 'DA日均实际减预测六日21.5—26.8、四时段均值36、17、9、34且标准差30.40；固定DA贡献20404元和负荷14208元；从固定改为0.80收缩DA时段中心加0.70联合残差，负荷仅弱0.40中心加0.70残差，LT持续小正偏差做中位收缩修正。保留校准锚点及封顶报价，六日不保证模式持续。', body='''
n = len(hf)
e = ha-hf
d = e[:,:,0]
load_center = .40*n/(n+2.)*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]+load_center)
anchor[:,1] += .70*n/(n+2.)*np.median(e[:,:,1].mean(axis=1))
anchor[:,2] += .80*n/(n+1.)*np.repeat(np.median(e[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6)
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]+load_center+.70*(d-d.mean(axis=0)))
out[:,:,2] += .70*(e[:,:,2]-e[:,:,2].mean(axis=0))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])
''')

edit(17, '负荷比近1，DA六日日均−19至−7而标准差26.73；固定DA贡献36078元、当前24420元，实际正偏差成本27166元；DA居中残差幅度由0.45增至0.80，保留负偏差时段中心和LT校准，不仅依赖偏差点预测。六日样本对尾部识别有限。', [
    ('.45*(e[:,:,2]-e[:,:,2].mean(axis=0))', '.80*(e[:,:,2]-e[:,:,2].mean(axis=0))')])

edit(18, '负荷标准差31.99、五日负误差但一日比值均值2.318，现有加法形式可避免比值异常；固定负荷贡献102970元、当前55693元，缺额成本107517元；将加法负荷居中残差0.85增至1.00，保留稳健负偏差中心，不因固定LT负贡献推导过校准。六日负荷尾部仍不确定。', [
    ('.85*(d-d.mean(axis=0))', '1.00*(d-d.mean(axis=0))')])

edit(19, '负荷日均接近零且DA日均正负交替，DA标准差31.84；固定DA贡献23718元、当前22569元及实际正偏差成本22797元；DA居中残差0.55提高至0.90，保留原收缩时段中心及持续正LT偏差校准。六日未支持增加DA方向性中心。', [
    ('.55*(e[:,:,2]-e[:,:,2].mean(axis=0))', '.90*(e[:,:,2]-e[:,:,2].mean(axis=0))')])

edit(20, '负荷日均误差−1.5、7.8、5.8、1.1、1.7、−1.2，标准差25.66；固定负荷贡献64897元、当前55276元，缺额成本104383元；将负荷中心的最近三日均值0.25加全窗中位0.35改为全窗中位0.60，保留同等总收缩强度和残差，避免对短序列起伏施加额外近期倾向。不能从六日确认趋势。', [
    ('(.25*np.repeat(d[-min(n,3):].reshape(min(n,3),4,6).mean(axis=(0,2)),6)+.35*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6))', '(.60*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6))')])

edit(21, 'DA六日日均−26至−28且已有共同校准锚点，LT日均六日1.3—2.5但现策略未校准LT；固定LT贡献2486元、当前2437元；给锚点和情景共同加入0.80倍长度收缩LT日均中位校准，保留稳定DA校准和小负荷分散。小时LT噪声仍在，不能视为确定误差。', [
    ('    anchor[:,2] += shift', '    anchor[:,2] += shift\n    lt_shift = .80*n/(n+2.)*np.median((ha[:,:,1]-hf[:,:,1]).mean(axis=1))\n    out[:,:,1] += lt_shift\n    anchor[:,1] += lt_shift')])

edit(22, 'DA日均误差23、−42、−20、−60、−8、−5，小时标准差145.11；固定DA贡献305588元、当前214522元；去掉DA中心最近三日中位50%的额外权重，改用全历史日均中位并保留0.85及长度收缩，维持负荷加法和联合分散。六日混合符号与反复起伏不证明持续趋势。', [
    ('(.50*np.median(e.mean(axis=1))+.50*np.median(e[-min(n,3):].mean(axis=1)))', 'np.median(e.mean(axis=1))')])

edit(23, '负荷前四日日均约−4、后两日转正3至4，标准差15.15；固定负荷贡献35686元、当前19112元，缺额29501元；将加法居中负荷残差0.50提高至0.85，保留全窗中心和联合DA分散，不将两日转号当作确定新过程。LT负贡献也不作为撤销校准依据。', [
    ('.50*(d-d.mean(axis=0))', '.85*(d-d.mean(axis=0))')])

edit(24, '负荷比六日1.019—1.021稳定，LT实际减预测六日1.5—2.2；固定LT贡献3303元、当前4200元；现有情景校准LT但锚点未修正，因此给锚点加入与情景相同0.80倍LT均值校准，保留负荷及DA校准。负负荷敏感性不能推出过校准，六日LT偏差未来仍不确定。', [
    ('    anchor = current.copy()', '    anchor = current.copy()\n    anchor[:,1] += .80*(ha[:,:,1]-hf[:,:,1]).mean()')])

record(BRANCH, WEEK, 25, '负荷六日日均比1.014—1.018、小时误差标准差1.56，DA日均−4至15、标准差22.07；固定负荷贡献7662元与DA7198元，实际缺额22352元；由固定改为0.90收缩稳健负荷比中心及0.60残差，DA弱0.50中位中心加0.70居中残差，LT持续正偏差做0.70收缩修正。统一锚点中心，混合DA符号不支持强方向外推。', body='''
n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.80,1.20)-1
center = .90*n/(n+.5)*np.median(r.mean(axis=1))
e = ha[:,:,2]-hf[:,:,2]
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+center))
anchor[:,1] += .70*n/(n+2.)*np.median((ha[:,:,1]-hf[:,:,1]).mean(axis=1))
anchor[:,2] += .50*n/(n+2.)*np.median(e.mean(axis=1))
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+center+.60*(r-r.mean(axis=0))))
out[:,:,2] += .70*(e-e.mean(axis=0))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])
''')

edit(26, '负荷比0.992—0.995且现有校准后负荷敏感性829元；DA六日均值正负混合、标准差27.15，当前DA贡献22485元远大于其他维度；DA居中残差0.60增至0.90，保留当前弱中位中心和负荷处理。仅六日不能可靠估计尾部概率。', [
    ('.60*(e-e.mean(axis=0))', '.90*(e-e.mean(axis=0))')])

edit(27, '负荷比0.927—0.929稳定且已校准，DA日均−10.5至7.2、小时标准差24.40；固定DA贡献12380元、当前10143元；把原0.60原始DA残差拆为0.90居中分散与0.35收缩日均中位中心，锚点采用同一中心，避免把噪声均值和分散一同缩小。负负荷贡献不支持撤销稳定负荷校准，DA未来波动仍未知。', [
    ('    out[:,:,2] += .60*(ha[:,:,2]-hf[:,:,2])', '    e = ha[:,:,2]-hf[:,:,2]\n    price_center = .35*n/(n+2.)*np.median(e.mean(axis=1))\n    out[:,:,2] += .90*(e-e.mean(axis=0))+price_center'),
    ('    anchor[:,2] += .60*(ha[:,:,2]-hf[:,:,2]).mean()', '    anchor[:,2] += price_center')])

edit(28, '负荷比六日1.025—1.041、日均误差均正4至7，固定负荷贡献17258元、当前9106元，实际缺额37108元；负荷中心0.70乘n/(n+2)改为0.90乘n/(n+1)，加强反复出现的正偏差修正并保留0.75残差。DA与锚点结构保持，六日不足以证明长期幅度不变。', [
    ('center = .70*n/(n+2.)', 'center = .90*n/(n+1.)')])

edit(29, '负荷比六日0.940—0.943稳定且已做校准；DA日均大多负但一日近零、小时标准差126.21，固定DA贡献253063元、当前237469元且现策略无DA情景；增加0.85倍配对居中DA残差及0.50长度收缩时段中位中心，保留原负荷与锚点。LT负贡献不解释为可获收益，六日时段估计仍有限。', [
    ('    return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])', '    e = ha[:,:,2]-hf[:,:,2]\n    out[:,:,2] += .85*(e-e.mean(axis=0))+.50*n/(n+2.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)\n    return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])')])

edit(30, '负荷比六日1.019—1.022稳定，DA日均−50至21、小时标准差130.26；固定DA贡献308759元、当前261078元；校准锚点权重由2降至1，增加现有DA残差相对权重，保留时段中位收缩，不以负荷负敏感性撤销校准。六日不能确定尾部频率。', [
    ('np.r_[2.,np.ones(n)]', 'np.r_[1.,np.ones(n)]')])

edit(31, 'DA日均六日均负但−16至−160幅度很宽，标准差173.52；固定DA贡献528818元、当前395492元；DA居中残差幅度0.85改为1.00，保留中位校准中心而不跟随单日极端值扩大方向调整。负荷日均接近零且已处理，六日极端频率不能保证持续。', [
    ('.85*((ha[:,:,2]-hf[:,:,2])-(ha[:,:,2]-hf[:,:,2]).mean(axis=0))', '1.00*((ha[:,:,2]-hf[:,:,2])-(ha[:,:,2]-hf[:,:,2]).mean(axis=0))')])

edit(32, 'DA日均六日−10.7至−12.1、标准差4.47，固定DA贡献9534元、当前6105元；将DA校准0.70乘n/(n+2)提高为0.95乘n/(n+0.5)，锚点及情景同步，依据反复低噪声偏差减弱收缩。LT负贡献不用于推导套利，负荷处理保留，DA未来仍按历史更新。', [
    ('shift = .70*n/(n+2.)', 'shift = .95*n/(n+.5)')])

edit(33, 'DA六日日均均正6.5—27.4但小时标准差27.51，当前只有DA点校准；固定DA贡献10351元、当前6252元，正偏差成本15382元；在已有DA中心上增加0.70倍同日居中DA残差，保留负荷与DA中心，表达平均修正后仍有的价格不确定性。六日不足以外推完整分布。', [
    ('    out[:,:,2] += shift', '    e = ha[:,:,2]-hf[:,:,2]\n    out[:,:,2] += shift+.70*(e-e.mean(axis=0))')])

edit(34, 'DA六日日均−37.8至−39.1、标准差6.08，负荷则有29.75标准差；固定DA贡献51639元、当前23813元；将DA中位校准0.90乘n/(n+1)改成0.95乘n/(n+0.5)，锚点同步，保留负荷加法分散，不从LT负敏感性得出反向校准结论。稳定偏差仅限已见六日。', [
    ('.90*n/(n+1.)*np.median(e[:,:,2].mean(axis=1))', '.95*n/(n+.5)*np.median(e[:,:,2].mean(axis=1))')])

edit(35, '负荷比1.015—1.022稳定，DA日均−52至4且标准差123.81；固定DA贡献281343元、当前265376元；将DA时段中心的全样本均值改为每日时段均值的中位数并乘n/(n+2)，锚点同步，保留1.00残差及负荷校准。此改动由少样本均值不稳定支持，不把归因当作调参收益或过校准证明。', [
    ('b = np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)', 'b = n/(n+2.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])

edit(36, '负荷日均−8至15、标准差25.07，DA正负混合且标准差131.57；固定DA贡献292208元、当前244282元；将原始锚点权重2降至1，增加既有联合负荷及DA残差在目标中的相对份额，保留弱偏差中心。六日不支持把最后一日负荷跳升或任一DA转号外推。', [
    ('np.r_[2.,np.ones(n)]', 'np.r_[1.,np.ones(n)]')])

edit(37, 'DA实际减预测六日−27.5至−35.5，小时标准差21.67，现策略DA只有中心；固定DA贡献52466元、当前17751元，负荷残差已接近完整；加入0.70倍同日居中DA残差，保留稳定负偏差中心及加法负荷情景，使价格噪声与负荷成对进入模型。六日共同波动不代表未来必然重复。', [
    ('    out[:,:,2] += shift', '    out[:,:,2] += shift+.70*(e-e.mean(axis=0))')])

edit(38, 'DA日均−57至12、标准差170.26，固定DA贡献509684元、当前436587元；负荷误差标准差仅5.32；将校准锚点权重2降至1，增加已存在的完整DA残差相对份额，保留中位日均中心与负荷处理，不增加混合方向的中心幅度。仅六日尾部频率有不确定性。', [
    ('np.r_[2.,np.ones(n)]', 'np.r_[1.,np.ones(n)]')])

edit(39, 'DA六日日均−9至−12较稳定且已校准；LT六日实际减预测1.8—2.9，固定LT贡献1872元、当前1785元；给未修正LT的锚点加入与现有情景相同0.75倍LT均值修正，避免两个中心不一致。保留负荷分散和DA处理，LT校准不是保证收益。', [
    ('    anchor = current.copy()', '    anchor = current.copy()\n    anchor[:,1] += .75*(ha[:,:,1]-hf[:,:,1]).mean()')])

edit(40, '负荷比六日1.022—1.036且已有校准，DA日均−10至6、标准差32.78；固定DA贡献50543元、当前44532元，实际正偏差成本19947元；把DA居中残差0.50提高至0.90，保持较弱时段中心和负荷校准，避免均值接近零掩盖价格波动。六日样本仍限制分布识别。', [
    ('.50*(e-e.mean(axis=0))', '.90*(e-e.mean(axis=0))')])

edit(41, 'DA日均−73至2、标准差131.23，负荷标准差6.08；固定DA贡献283325元、当前179479元；把DA居中残差0.85增至1.00，保留收缩时段中位中心及负荷处理，不将单日极端偏差扩大成全日修正。六日分散的未来代表性有限。', [
    ('pc+.85*(e-e.mean(axis=0))', 'pc+1.00*(e-e.mean(axis=0))')])

edit(42, 'DA日均六日均负但−7至−93、标准差131.99，当前策略只有DA点修正；固定DA贡献257969元、当前230839元；增加0.85倍同日居中DA残差，保留负偏差中位中心、负荷情景及锚点。LT日均前后三日转号不追加趋势，DA负偏差幅度与尾部不能凭六日确定。', [
    ('    out[:,:,2] += pc', '    out[:,:,2] += pc+.85*(e[:,:,2]-e[:,:,2].mean(axis=0))')])

record(BRANCH, WEEK, 43, '负荷日均−0.8至0.5、标准差1.91，DA六日日均1.8—4.3、标准差4.00；固定负荷贡献5116元高于DA1077元，实际缺额5175元；从固定改为0.85加法居中负荷残差，不添加不明确负荷方向，DA采用0.75收缩日均中位中心与0.50残差，保留校准锚点。LT均值弱且噪声较大，六日小误差仍可能触及结算拐点。', body='''
n = len(hf)
d = ha[:,:,0]-hf[:,:,0]
e = ha[:,:,2]-hf[:,:,2]
anchor = current.copy()
anchor[:,2] += .75*n/(n+1.)*np.median(e.mean(axis=1))
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]+.85*(d-d.mean(axis=0)))
out[:,:,2] += .50*(e-e.mean(axis=0))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])
''')

edit(44, 'DA日均−80至31、标准差142.17，固定DA贡献351712元、当前321865元；当前价格仅中位点修正；给情景加入0.90倍同日居中DA残差，与负荷联合保留，锚点和原中位中心不变。六日有转正日，不能由负均值断定每小时方向或未来尾部。', [
    ('    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[3.,np.ones(n)])', '    e = ha[:,:,2]-hf[:,:,2]\n    out[:,:,2] += .90*(e-e.mean(axis=0))\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[3.,np.ones(n)])')])

edit(45, '负荷比六日0.923—0.941已有负中心校准，DA日均−79至28、标准差167.68；固定DA贡献454894元、当前357328元；将DA居中残差0.60恢复至1.00，保留原稳健时段中心与负荷校准，增加数据已有的分散表达。尾部频率及近期负荷比下行都不能据六日认定长期延续。', [
    ('pc+.60*(e-e.mean(axis=0))', 'pc+1.00*(e-e.mean(axis=0))')])

edit(46, '负荷日均−4至12、标准差30.86，固定负荷贡献93426元、当前80984元，实际缺额100401元；DA虽均负但小时标准差28.63；校准锚点权重2降至1，增加已配对负荷及DA残差的相对份额，保留现有中心，不加码最后一日负荷跳升。六日联合分布估计仍有限。', [
    ('np.r_[2.,np.ones(n)]', 'np.r_[1.,np.ones(n)]')])

edit(47, 'DA日均−13至6、标准差74.19且四时段正负交错，固定DA贡献58269元、当前54068元；将锚点与情景共同DA中心乘n/(n+2)收缩，保留1.00居中DA残差、负荷加法分散和LT修正。中心收缩依据短窗弱方向证据，不把敏感性视为可达到的收益，六日不能确认时段偏差持续。', [
    ('.65*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)+.30*np.median(e.mean(axis=1))', 'n/(n+2.)*(.65*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)+.30*np.median(e.mean(axis=1)))')])

edit(48, '负荷日均接近零但标准差4.62，固定负荷贡献12783元、当前11723元，缺额16531元；DA小正偏差校准后敏感性191元；负荷加法居中残差0.85提高至1.00，保留现有温和中心及DA处理，不把均值接近零等同不需表达负荷分散。六日误差范围不保证未来保持。', [
    ('.85*(d-d.mean(axis=0))', '1.00*(d-d.mean(axis=0))')])

record(BRANCH, WEEK, 49, '负荷比1.000—1.007较稳定，DA日均−46至36且标准差119.82，固定DA贡献230758元显著大于负荷3182元；由固定改为0.90倍配对DA居中残差和0.45收缩时段中位中心，负荷用弱0.50比值中心及0.70残差，LT持续−1.8至−2.2用0.70收缩中位修正。LT负贡献包含交互不意味反向校准收益，六日不能确定DA方向。', body='''
n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.85,1.15)-1
lc = .50*n/(n+2.)*np.median(r.mean(axis=1))
e = ha[:,:,2]-hf[:,:,2]
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+lc))
anchor[:,1] += .70*n/(n+2.)*np.median((ha[:,:,1]-hf[:,:,1]).mean(axis=1))
anchor[:,2] += .45*n/(n+2.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+lc+.70*(r-r.mean(axis=0))))
out[:,:,2] += .90*(e-e.mean(axis=0))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])
''')

edit(50, '负荷六日日均误差均正0.2—10.5但标准差28.09、比值最后一日1.126；固定负荷贡献76568元、当前73318元，实际缺额93376元；将截在0.90—1.10的乘法处理替换为0.95加法居中残差及0.45收缩时段中位中心，锚点共用中心，保留价格处理。避免窄截断压缩已观测负荷分散，六日不保证正偏差延续。', [
    ('    r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.90,1.10)-1\n    out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.70*(r-r.mean(axis=0))+.15*r.mean()))', '    d = ha[:,:,0]-hf[:,:,0]\n    lc = .45*n/(n+2.)*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)\n    out[:,:,0] = np.maximum(0,current[None,:,0]+lc+.95*(d-d.mean(axis=0)))'),
    ('    anchor = current.copy()', '    anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]+lc)')])
