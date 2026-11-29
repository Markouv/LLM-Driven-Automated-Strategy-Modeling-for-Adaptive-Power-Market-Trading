"""Kov: week 29 with-attribution, 50 explicitly authored proposals; no strategy search."""
from record_fourteen_day_proposals import record
B='with_attribution'
W=29

def edit(sid,evidence,edits):
    record(B,W,sid,evidence,edits=edits,source_kind='previous_strategy.py')

def body(sid,evidence,code):
    record(B,W,sid,evidence,body=code,source_kind='previous_strategy.py')

edit(1,'日前校准采用稳健分块中心；六日日前实际减预测为−47、−64、−87、16、−1、−8，当前日前敏感性188775元，负荷92151元。负荷比后五日接近1，不扩大负荷中心。日前日均方向变化且第三块均误差−87；把日前块中心由0.60均值改成0.45日块中位数，保留0.95日际离散，六日不足以假定持续下降。',[
('.60*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)', '.45*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])
edit(2,'重复负荷低估加快中心校准；六日负荷比1.088—1.103，负荷日残差14.44—16.78，日前均误差23—48。当前负荷贡献−43504是输入反事实而非过校准证据。将负荷中心0.80*n/(n+2)改为1.00*n/(n+0.75)，保留同日离散与原日前规则；短窗仍保留收缩。',[
('center = .80*n/(n+2.)*np.clip(block,-.30,.35)', 'center = 1.00*n/(n+.75)*np.clip(block,-.30,.35)')])
edit(3,'降低比例残差离散对稳定负荷高估的干扰；六日负荷实际减预测均为−15.67至−21.93，但小时比例标准差0.203。固定负荷贡献511972、当前119088元；保留0.95分块中心，把中心化比例离散系数0.95降至0.70，不用负贡献单日判断过校准。日前日均正负交替，原日前校准保留。',[
('adjust = .95*(r-r.mean(axis=0))+.95*block','adjust = .70*(r-r.mean(axis=0))+.95*block')])
body(4,'引入小幅负荷误差分布；六日负荷比1.004—1.010、小时比例标准差0.037，固定负荷贡献72085元高于日前19796元，实际超额成本67231元。负荷均偏差很小，采用0.85中心化比例残差与0.25收缩分块中心，原预测权重2；价格先保留，六日不足以识别稳定价格形状。', '''n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.80,1.20)-1
center = .25*n/(n+2.)*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+center+.85*(r-r.mean(axis=0))))
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])''')
edit(5,'在既有价格中心上加入微小负荷离散；六日负荷日均误差−0.22至0.16、比例标准差0.008，当前负荷敏感性13432元、日前7288元，实际超额成本12096元。保持价格校准，增加0.80中心化负荷比例残差情景并以原校准点权重2锚定；不把接近零均差扩大成方向性修正。',[
('return expected_cap(current,upper,out[None])','r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.90,1.10)-1\n    joint = np.repeat(out[None],n,axis=0)\n    joint[:,:,0] = np.maximum(0,out[None,:,0]*(1+.80*(r-r.mean(axis=0))))\n    return expected_cap(current,upper,np.concatenate([out[None],joint]),np.r_[2.,np.ones(n)])')])
edit(6,'充分保留日前误差离散；负荷MAE0.89，日前MAE97.29且日均误差−16至70，当前日前敏感性119725元远高于负荷9063元。把日前中心化残差幅度0.85改为1.00，保留小幅均值和块中心及原预测锚点；日均符号不稳定，不增加方向性平移。',[
('.85*(e-e.mean(axis=0))','.1e1*(e-e.mean(axis=0))')])
edit(7,'减小不稳定日前全日偏置；六日负荷比0.924—0.938支持保留负荷校准，日前日残差28、−42、−19、75、−22、50且当前贡献248702元。保留0.95离散和分块项，将日前全局项0.30降为0.10、锚点0.50降为0.20；不从当前负荷负贡献推断过度校准。',[
('+.30*e.mean()+.35*','+.10*e.mean()+.35*'),('anchor[:,2] += .50*e.mean()','anchor[:,2] += .20*e.mean()')])
edit(8,'让锚点也体现重复日前低估；负荷比0.921—0.933支持原负荷中心，日前六日实际减预测23.25—34.68，当前日前敏感性5967元。既有情景已加0.75日前均差而锚点未加；锚点新增同样0.75均差，使情景中心一致，保留负荷和权重，六日偏差不外推成趋势。',[
('return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])','anchor[:,2] += .75*e.mean()\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])')])
edit(9,'扩大近零均差负荷的经验离散；六日负荷日均−2.59至0.89、比例标准差0.035，当前负荷敏感性30125元而两价约242元。负荷中心无一致方向，把负荷中心化离散0.90改为1.00以更完整保留样本小时幅度，其余校准保留；该变化不预设未来误差符号。',[
('1+.90*(r-r.mean(axis=0))','1+1.00*(r-r.mean(axis=0))')])
edit(10,'收缩前三日与后三日均差差异的追随；日前日均−29、−28、−14、−47、49、−20，块均差第三块−72、第四块24，当前日前敏感性166881元。保留0.80离散和0.50块中心，把最近三日相对全样本项0.25降为0.10，避免单个正误差日主导时移；负荷小误差校准保留。',[
('+.25*(e[-min(n,3):].mean()-e.mean())','+.10*(e[-min(n,3):].mean()-e.mean())')])

edit(11,'保留更完整的加性负荷离散；负荷MAE21.97、比例标准差0.171，日均误差最后一天转为−10.65而前五天为正，当前负荷敏感性145202元、实际超额成本85714元。将中心化加性残差0.80提高至1.00，弱分块中心保持，避免把六日均值当稳定方向；日前重复正均差校准保留。',[
('+.80*(d-d.mean(axis=0))','+1.00*(d-d.mean(axis=0))')])
body(12,'以加性负荷联合样本替代固定点；六日负荷均差−5.15至9.18且比例标准差0.184，固定负荷贡献149876元、实际超额成本124396元，价格贡献小。采用0.90中心化加性负荷残差和0.25收缩分块均差，原预测权重2；方向不稳，不扩大统一负荷中心。', '''n = len(hf)
d = ha[:,:,0]-hf[:,:,0]
b = np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]+.90*(d-d.mean(axis=0))+.25*n/(n+2.)*b)
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])''')
edit(13,'补足日前残差幅度；负荷MAE0.86而日前MAE140.71，日前日均−30、−99、15、−23、19、21，当前日前敏感性303439元。将日前中心化离散0.85提高至1.00，保留已有中位数和分块收缩，避免用第二天大负误差直接确定未来方向。',[
('.85*(e-e.mean(axis=0))','1.00*(e-e.mean(axis=0))')])
edit(14,'为价格锚点补入重复的日前修正；六日日前实际减预测均为负（−0.71至−60.69），第一块−103.63而第三块36.99，当前日前贡献130583元。锚点增加与情景相同的0.35块均差加0.30日均中位数，保留原情景离散及负荷；六日只支持部分校准，不做趋势推演。',[
('return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])','anchor[:,2] += .35*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)+.30*np.median(e.mean(axis=1))\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])')])
edit(15,'将负荷中心更多分配到分块误差；负荷五日日均为负、最后六小时均差−3.71而其他块−0.77至−1.09，当前负荷贡献23314元，价格贡献约零。负荷全局系数0.45降至0.25、分块0.35升至0.55，总中心强度不变，保留完整离散；短窗分块形状仍需收缩。',[
('+.45*r.mean()+.35*b_load','+.25*r.mean()+.55*b_load')])
edit(16,'用稳定比例表达重复负荷低估；六日负荷比1.093—1.097、比例标准差0.007，负荷日均误差15.28—17.11，当前负荷负贡献不表示过校准。负荷加性0.90全局中心改为0.95比例中心、0.50中心化比例离散，锚点同步；日前大误差且符号交替，原价格规则保留。',[
('d = ha[:,:,0]-hf[:,:,0]','r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.75,1.25)-1'),
('out[:,:,0] = np.maximum(0,current[None,:,0]+.50*(d-d.mean(axis=0))+.90*d.mean())','out[:,:,0] = np.maximum(0,current[None,:,0]*(1+.95*r.mean()+.50*(r-r.mean(axis=0))))'),
('anchor[:,0] = np.maximum(0,current[:,0]+.90*d.mean())','anchor[:,0] = np.maximum(0,current[:,0]*(1+.95*r.mean()))')])
edit(17,'将不稳定负荷块中心改为收缩中位数；六日负荷均差13.44、−0.41、3.69、−6.50、−2.67、7.59，MAE23.18，当前负荷贡献108516元且实际缺额成本49978元。保留完整加性离散，将0.45块均差改成0.30*n/(n+2)日块中位数；当前六日没有稳定整体偏差，价格处理保留。',[
('+.45*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)','+.30*n/(n+2.)*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)')])
edit(18,'为持续高估负荷加入分布与分块中心；六日负荷日均−12.71至−22.68、MAE25.61，当前负荷敏感性304346元、实际超额成本342335元。原负荷只有0.60全局平移，改为0.85中心化加性残差加0.85分块均差，以覆盖小时离散与晚间更负的均差；保留原预测锚点表达短窗不确定性。',[
('out[:,:,0] = np.maximum(0,current[None,:,0]+.60*d.mean())','out[:,:,0] = np.maximum(0,current[None,:,0]+.85*(d-d.mean(axis=0))+.85*np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6))')])
body(19,'以加性分布表示高离散负荷；负荷日均−21.60至16.05、比例标准差0.391，固定负荷贡献182233元而日前563元，实际超额成本128502元。采用完整中心化加性残差和0.20收缩日均中位数，保留原预测权重2，不把高比例异常或单日均差当方向性规律。', '''n = len(hf)
d = ha[:,:,0]-hf[:,:,0]
center = .20*n/(n+2.)*np.median(d.mean(axis=1))
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]+1.00*(d-d.mean(axis=0))+center)
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])''')
edit(20,'增强负荷分块中心的稳健部分；负荷五日均差为负，四块均差−11.11、−5.85、−0.22、3.20，当前负荷贡献92248元高于日前15066元。负荷块均差系数0.20改为0.25、日块中位数0.20改为0.35，保留0.95离散与原预测锚点；短窗仍不支持全时段统一下降。',[
('+.20*bd+.20*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)','+.25*bd+.35*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)')])

edit(21,'补足日前离散而不扩大方向中心；负荷比例标准差0.433支持保留既有加性结构，日前MAE144.26、日均−104至62，当前日前贡献215346元。日前中心化残差幅度0.80升至1.00，保留块均差、中位数与锚点；负均差多数日出现但有大正误差，不推断单向延续。',[
('.80*(e-e.mean(axis=0))','1.00*(e-e.mean(axis=0))')])
body(22,'同时表达负荷离散和重复日前高估；负荷日均−5.27至5.02、MAE18.07，固定负荷贡献211181元；日前六日均差−34.83至−37.12、固定贡献31315元。采用0.95中心化加性负荷残差和0.20收缩块中心，日前0.85*n/(n+1)日均中位数平移并同步锚点；不放大不稳定负荷方向。', '''n = len(hf)
d = ha[:,:,0]-hf[:,:,0]
e = ha[:,:,2]-hf[:,:,2]
b = np.repeat(d.reshape(n,4,6).mean(axis=(0,2)),6)
shift = .85*n/(n+1.)*np.median(e.mean(axis=1))
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]+.95*(d-d.mean(axis=0))+.20*n/(n+2.)*b)
out[:,:,2] += shift
anchor = current.copy()
anchor[:,2] += shift
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')
edit(23,'同步日前锚点校准；六日负荷比0.979—0.983支持原负荷修正，日前实际减预测10.35—33.74且当前敏感性18915元。既有情景含0.80块均差而锚点未修正，给锚点加入同一0.80块均差；保留价格离散与负荷，不把已知六日差异外推为新趋势。',[
('return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])','anchor[:,2] += .80*b\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])')])
edit(24,'补齐负荷锚点中心；六日负荷比1.018—1.021、比例标准差0.007，当前负荷敏感性8483元，实际缺额成本4166元。情景已含0.70负荷均比例而锚点仍是原负荷；给锚点加入同样0.70均比例。日前误差−74至5且贡献160180元，保留现有价格分布，不借负贡献判断校准方向。',[
('anchor = current.copy()','anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]*(1+.70*r.mean()))')])
edit(25,'给锚点加入重复正日前中心；六日负荷日均2.10—2.94支持既有负荷校准，日前实际减预测0.26—17.75，当前日前贡献8593元。锚点增加与情景相同的0.70*n/(n+1)日前日均中位数；负荷贡献−19357不是过校准结论，不据此撤销有重复证据的中心。',[
('return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])','anchor[:,2] += .70*n/(n+1.)*np.median(e.mean(axis=1))\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])')])
edit(26,'对稳定小幅负荷高估使用全窗中心；六日负荷比0.994—0.996，日均误差−0.71至−1.13，当前负荷敏感性3017元。将情景和锚点的0.70全窗加0.30最近三日中心改为1.00全窗中心，降低无明显方向变化时的近期抽样噪声；价格校准与负荷离散保留。',[
('+.70*r.mean()+.30*r[-min(n,3):].mean()','+1.00*r.mean()')])
edit(27,'为价格锚点补齐经验均值；六日负荷均差−13.35至−17.79，当前负荷贡献22980元支持继续负荷分布；中长期实际减预测1.52—2.89，日前五日为正且均差−4.31至13.62。锚点补0.75中长期均差和0.60日前均差，与现有情景中心一致；保留一份锚点权重，六日仍不足以固定价格走势。',[
('return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[1.,np.ones(n)])','anchor[:,1] += .75*(ha[:,:,1]-hf[:,:,1]).mean()\n    anchor[:,2] += .60*(ha[:,:,2]-hf[:,:,2]).mean()\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[1.,np.ones(n)])')])
edit(28,'加强重复小幅负荷低估中心；六日负荷比1.022—1.026、比例标准差0.010，负荷日均3.78—4.83，实际缺额成本4938元。将情景和锚点负荷均比例系数0.75改成0.95；当前负荷贡献−43796只是固定背景下输入敏感性，不能用其否定稳定低估。日前重复负均差已有校准，保持。',[
('+.75*r.mean()','+.95*r.mean()')])
edit(29,'保留完整加性负荷离散；六日负荷均差−6.88至4.91、MAE19.87，当前负荷贡献86393元而价格贡献为零，实际超额成本48205元。将负荷中心化残差0.85升至1.00，弱全窗与分块中心保持，避免从混合符号均差推出统一方向。',[
('+.85*(d-d.mean(axis=0))','+1.00*(d-d.mean(axis=0))')])
edit(30,'提高日前分布对宽误差的覆盖；日前MAE91.90、日均从约−39至27.49，当前日前敏感性133432元高于负荷31469元。把日前中心化残差系数0.55升至0.80，保持收缩中位数和原预测锚点；六日变化不作持续趋势假设，负荷原规则保留。',[
('.55*(e-e.mean(axis=0))','.80*(e-e.mean(axis=0))')])

edit(31,'增加重复负日前误差的收缩中心；六日负荷均差11.04—13.99支持保持原负荷中心，日前均差−3.43至−10.37且当前日前敏感性9894元。情景和锚点均加入0.50*n/(n+2)日前日均中位数；当前负荷贡献−86248并非过度校准证明，不据其反转负荷修正。',[
('anchor = current.copy()','shift_da = .50*n/(n+2.)*np.median((ha[:,:,2]-hf[:,:,2]).mean(axis=1))\n    out[:,:,2] += shift_da\n    anchor = current.copy()\n    anchor[:,2] += shift_da')])
edit(32,'补足负荷样本小时离散；六日负荷MAE4.52、日均−3.48至0.20，当前负荷敏感性16559元，价格敏感性约150和−604元。把加性中心化负荷系数0.80改为1.00，保留0.95均差中心及价格校准；价格负贡献不作为取消已观测稳定偏差的依据。',[
('+.80*(d-d.mean(axis=0))','+1.00*(d-d.mean(axis=0))')])
edit(33,'增加微小负荷分布宽度；六日负荷日均均负（−0.41至−1.17）、比例标准差0.009，当前负荷敏感性6920元高于日前677元，实际超额成本3698元。负荷加性中心化离散0.75改为0.90，已存在的全局与块中心不变；不因量级小就忽略铰链附近负荷误差。',[
('+.75*(d-d.mean(axis=0))','+.90*(d-d.mean(axis=0))')])
edit(34,'稳定比例偏差使用完整全窗中心；六日负荷比0.926—0.929、比例标准差0.005，实际超额成本24826元，当前负荷敏感性12007元。负荷情景中心从0.90全窗加0.20近期差改成1.00全窗，锚点同步1.00；不沿六日微小波动外推趋势，原离散保留。',[
('+.90*r.mean()+.20*(r[-min(n,3):].mean()-r.mean())','+1.00*r.mean()'),
('anchor[:,0] = np.maximum(0,current[:,0]*(1+.90*r.mean()))','anchor[:,0] = np.maximum(0,current[:,0]*(1+1.00*r.mean()))')])
edit(35,'使负荷锚点与分块中心一致；负荷MAE17.23、第二块均差−9.99明显比其他块更负，当前负荷敏感性99495元且实际超额成本55718元。将锚点0.35全均加0.35日中位数换为情景已有的0.25全均、0.25日中位数、0.35块均差；日前六日稳定约−38，负贡献不作为撤销价格校准理由。',[
('anchor[:,0] = np.maximum(0,current[:,0]+.35*d.mean()+.35*np.median(d.mean(axis=1)))','anchor[:,0] = np.maximum(0,current[:,0]+.25*d.mean()+.25*np.median(d.mean(axis=1))+.35*bd)')])
body(36,'对接近零均差负荷保留小幅离散；负荷MAE0.92、比例标准差0.007，固定负荷贡献11921元而日前382元，实际超额成本10642元。用0.75中心化比例残差加0.25收缩日均比例中位数，原预测锚点权重2；价格日均混合符号且贡献小，保持输入。', '''n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.90,1.10)-1
center = .25*n/(n+2.)*np.median(r.mean(axis=1))
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+center+.75*(r-r.mean(axis=0))))
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])''')
body(37,'建立负荷分布并收缩重复日前高估；负荷MAE18.77、比例标准差0.157且日均符号混合，固定负荷贡献240955元、超额成本220349元。日前六日均差−21.86至−39.51、贡献62399元。用0.95中心化加性负荷残差与0.25收缩日块中位数，日前0.80*n/(n+1)日均中位数并同步锚点；不把负荷均差当稳定整体偏置。', '''n = len(hf)
d = ha[:,:,0]-hf[:,:,0]
e = ha[:,:,2]-hf[:,:,2]
center = .25*n/(n+2.)*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)
shift = .80*n/(n+1.)*np.median(e.mean(axis=1))
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]+center+.95*(d-d.mean(axis=0)))
out[:,:,2] += shift
anchor = current.copy()
anchor[:,2] += shift
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')
edit(38,'稳定负荷低估采用更完整比例中心；六日负荷比1.092—1.095、比例标准差0.007，日均误差15.39—16.56。将情景与锚点负荷均比例0.85升至0.95，保持0.35离散和价格校准；当前负荷贡献−60585是固定校准背景下的输入反事实，不足以否定重复低估。',[
('+.85*r.mean()','+.95*r.mean()')])
edit(39,'加强重复负荷高估中心并同步锚点；负荷六日日均−1.67至−4.67，所有块均差为负，当前负荷敏感性20841元、超额成本5328元。情景负荷全局系数0.25改为0.65，锚点增加0.65均差，保留0.90离散；小幅负价格贡献不作为反向调价格的证据。',[
('+.25*d.mean()','+.65*d.mean()'),
('anchor = current.copy()','anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]+.65*d.mean())')])
edit(40,'减少确定性锚点对宽日前分布的稀释；日前MAE123.46、六日日均−110至3.44，当前日前敏感性347761元远高于负荷7845元。锚点权重由3降至1.5，保留全部配对历史情景及现有中心；五日负均差仍伴明显日际波动，不能用单个校准点代表全部不确定性。',[
('np.r_[3.,np.ones(n)]','np.r_[1.5,np.ones(n)]')])

body(41,'加入近零均差负荷的经验离散；负荷日均−0.95至2.15、比例标准差0.033，固定负荷贡献51366元而两价各243元，实际超额成本43589元。采用0.90中心化比例残差和0.20收缩分块中心，保留原预测锚点权重2；均差方向不稳，不设置强全局平移。', '''n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.80,1.20)-1
center = .20*n/(n+2.)*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+center+.90*(r-r.mean(axis=0))))
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])''')
edit(42,'更完整校准高度一致的日前高估；六日日前实际减预测−25.36至−28.31，四块均差也约−26至−28。将情景与锚点日前全局系数0.85改为0.95，保留离散和负荷；当前三项贡献均负只是已校准背景下输入替换结果，不能据其逆转连续六日观察，仍保留部分收缩。',[
('+.85*e.mean()','+.95*e.mean()'),('anchor[:,2] += .85*e.mean()','anchor[:,2] += .95*e.mean()')])
edit(43,'提高日前宽分布的样本幅度；日前MAE103.29、日均−36.74至38.52，当前日前敏感性158631元远高于负荷4533元。把日前中心化残差0.85改为1.00，保留小全局中心与分块项，不把接近零的整体偏差解释成无风险或持续价格方向。',[
('.85*(e-e.mean(axis=0))','1.00*(e-e.mean(axis=0))')])
body(44,'用负荷加性分布覆盖不稳定误差；负荷MAE10.79，首日日均−10.73而余日−1.42至2.64，固定负荷贡献107981元、价格贡献为零，实际超额成本84755元。采用0.90中心化加性残差与0.20收缩日块中位数，原预测权重2，避免首日负差主导未来中心。', '''n = len(hf)
d = ha[:,:,0]-hf[:,:,0]
center = .20*n/(n+2.)*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]+center+.90*(d-d.mean(axis=0)))
return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])''')
body(45,'建立收缩的负荷与日前联合情景；六日负荷比1.004—1.006、比例标准差0.007，日前MAE22.92且五日日均为正，固定贡献负荷6352、日前10595元。负荷用0.70收缩均比例和0.60中心化离散；日前用0.55收缩日均中位数和0.60中心化离散，锚点同步中心；日前日均−1.39至18.05，不采用全量偏移。', '''n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.90,1.10)-1
e = ha[:,:,2]-hf[:,:,2]
lc = .70*n/(n+2.)*r.mean()
pc = .55*n/(n+2.)*np.median(e.mean(axis=1))
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+lc+.60*(r-r.mean(axis=0))))
out[:,:,2] += pc+.60*(e-e.mean(axis=0))
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+lc))
anchor[:,2] += pc
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')
edit(46,'增强负荷中心的稳健分块部分；负荷日均五负一正、MAE20.83，四块均差−5.20、5.15、−6.38、−10.20，当前负荷敏感性164472元、实际超额成本69912元。日块中位数系数0.15升至0.35，保留0.95加性离散与原预测负荷锚点；混合块符号不宜用强全局下降替代。',[
('+.15*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)','+.35*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)')])
edit(47,'保留完整日前误差幅度；日前MAE135.21、日均−43至59，第三第四块均差−77与94，当前日前贡献308237元。日前中心化残差0.85升至1.00，维持已有块中心和日均中位数以免少量日期主导方向，负荷和中长期联合结构保留。',[
('.85*(e-e.mean(axis=0))','1.00*(e-e.mean(axis=0))')])
edit(48,'日前中心由全日偏置转向收缩分块；日前MAE133.02、六日日均正负混合，块均差28、−75、−16、26，当前日前敏感性242548元。情景与锚点0.55日均中位数改为0.20日均中位数加0.30块均差，保留0.85离散；六日仅支持部分时段修正，不推演价格趋势。',[
('.55*np.median(e.mean(axis=1))','.20*np.median(e.mean(axis=1))+.30*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)')])
edit(49,'日前误差采用分块中心和更充分离散；负荷比0.934—0.938支持原负荷中心，日前MAE75.28但日均大多近零，第一块均差19.86、后三块−1.25、−9.72、−10.56，当前日前贡献71151元。日前中心改为0.15日均中位数加0.25块均差，离散0.60升至0.85并同步锚点；负荷负贡献不作为过校准证据。',[
('out[:,:,2] += .60*(e-e.mean(axis=0))+.65*e.mean()','price_center = .15*np.median(e.mean(axis=1))+.25*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)\n    out[:,:,2] += .85*(e-e.mean(axis=0))+price_center'),
('anchor = current.copy()','anchor = current.copy()\n    anchor[:,2] += price_center')])
edit(50,'同步重复价格偏差的锚点；中长期六日均差2.11—2.51，日前块均差−1.23、5.86、10.26、−1.61，当前日前敏感性12934元。将未修正原预测锚点改成与现有情景相同的中长期收缩中位数及0.15日前块中心，保持负荷与日前离散；日前整体偏差小，保留弱分块强度。',[
('return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])','anchor = current.copy()\n    anchor[:,1] += .80*n/(n+2.)*np.median(z.mean(axis=1))\n    anchor[:,2] += .15*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])')])
