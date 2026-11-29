"""Kov: explicit week-21 with-attribution proposals; no policy search or solves."""
from record_three_day_proposals import record

BRANCH = 'with_attribution'
WEEK = 21
LIMIT = '；仅有目标历史1天，不能判断跨日延续；归因是受控固定模型贡献，当前策略数值是固定7天校准下输入敏感性，均非可达收益。修改仅由运行日前7天计算，不回测候选。'

record(BRANCH, WEEK, 1,
    '日前价格分布在本案仍是主要敏感来源；12月5日DA绝对误差125.09，四块实际减预测为-24.40/-10.47/61.90/8.82，4小时价差方向错；固定DA贡献66607，当前DA敏感性30538，负荷仅2156。保留已有价格块中心和联合残差，将原预测锚权重0.65降至0.55、历史情景总权重0.35升至0.45，温和扩大价格不确定性的决策作用' + LIMIT,
    edits=[('np.r_[.65,np.full(len(hf),.35/len(hf))]', 'np.r_[.55,np.full(len(hf),.45/len(hf))]')])

record(BRANCH, WEEK, 2,
    '负荷小幅低估与缺额是本案可见偏差；12月5日四块负荷比1.0058/1.0169/0.9942/1.0138，缺额4399且15小时不足，固定与当前负荷贡献均2826，价格贡献为0且价差方向全对。由固定策略改为单个谨慎负荷校准情景：7天六小时中位比偏移取0.30，小时相对块差取0.10；价格仍取当前预测' + LIMIT,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = current.copy()
x[:,0] *= np.maximum(1.+.30*(rb-1.)+.10*(rm-rb),0.)
return expected_cap(current,upper,x[None])''')

record(BRANCH, WEEK, 3,
    '日前价格小时定位需要更多体现；12月5日DA四块实际减预测全部负，午间块-166.23，6个价差方向错集中在11—17时附近；固定DA贡献62885、当前38236，高于当前负荷8706。已有DA中心0.05小时加0.55块，将小时中位项0.05增至0.25，维持块项、联合残差及负荷处理，有限恢复块内时形' + LIMIT,
    edits=[('+.05*dm[None]+.55*db[None]', '+.25*dm[None]+.55*db[None]')])

record(BRANCH, WEEK, 4,
    '小幅负荷块校准对应轻微缺额；12月5日负荷绝对误差1.27，四块实际/预测1.0088/1.0015/1.0026/1.0041，14个缺额小时及缺额费用1579；固定和当前负荷贡献730，价格均为0且方向无错。由固定策略仅引入0.25倍7天六小时负荷中位比偏移，避免把很小的一天误差外推为完整校正' + LIMIT,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = current.copy()
x[:,0] *= np.maximum(1.+.25*(rb-1.),0.)
return expected_cap(current,upper,x[None])''')

record(BRANCH, WEEK, 5,
    '补入弱日前价格块校准；12月5日DA四块实际减预测-0.30/-12.01/-16.48/-13.50，17时方向错，固定DA贡献4954、当前4953，明显高于负荷633。已有策略只校准负荷；在其历史情景中增设0.30倍7天DA块中位残差，保留0.80原预测锚与原负荷处理，限制单日证据的外推' + LIMIT,
    edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.80,np.full(len(hf),.20/len(hf))])',
            '    d = ha[:,:,2]-hf[:,:,2]\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.30*db[None],0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.80,np.full(len(hf),.20/len(hf))])')])

record(BRANCH, WEEK, 6,
    '负荷块中心需要适度加强；12月5日负荷比四块0.9710/0.9624/1.0568/1.1044，缺额费用12012，当前负荷敏感性9527而DA1358；DA约-41的同向块残差已由现策略处理。将负荷中心偏移系数0.50升至0.65，保留小时/块比例、残差离散和原预测权重，针对当天前后半日相反的负荷偏差增加部分校准' + LIMIT,
    edits=[('1.+.50*(.25*rm[None]+.75*rb[None]-1.)', '1.+.65*(.25*rm[None]+.75*rb[None]-1.)')])

record(BRANCH, WEEK, 7,
    '增强日前价格分块中心以保留当日不同时段符号；12月5日DA实际减预测四块-170.71/27.46/34.87/53.01，5个方向错；固定DA贡献65892，当前32051，负荷当前2803。已有DA块项0.35增至0.50，小时项0.05和联合残差1.15保留，使运行7天块位置对情景更有作用，不能据此断言次日仍同向' + LIMIT,
    edits=[('+.05*dm[None]+.35*db[None]', '+.05*dm[None]+.50*db[None]')])

record(BRANCH, WEEK, 8,
    '从固定策略加入有限负荷时段校准；12月5日负荷比前两块1.0235/1.0383，后两块近1，15个缺额小时、缺额4537；负荷受控贡献2911，DA仅320，当前敏感性相同。按运行7天中位比构造一个负荷情景，块偏移0.45、小时相对块差0.15；保留原预测价格，不把DA统一低估直接转为强价格修正' + LIMIT,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = current.copy()
x[:,0] *= np.maximum(1.+.45*(rb-1.)+.15*(rm-rb),0.)
return expected_cap(current,upper,x[None])''')

record(BRANCH, WEEK, 9,
    '负荷校准中心比价格修改更有依据；12月5日负荷比四块0.9563/0.9512/0.9953/0.9727，当前负荷敏感性5590、DA303，缺额仅3小时。将已有小时/块混合负荷中心系数0.25增至0.45，保留0.95残差与0.40原预测锚；这是对当天普遍负荷高估的部分响应，并非认定历史各日同样高估' + LIMIT,
    edits=[('1.+.25*(.25*rm[None]+.75*rb[None]-1.)', '1.+.45*(.25*rm[None]+.75*rb[None]-1.)')])

record(BRANCH, WEEK, 10,
    '负荷分块及块内形状都需保留；12月5日负荷四块比0.9957/1.0850/0.9799/1.1371，缺额费用17154且13小时不足；当前负荷敏感性12132，两个价格各167。已有负荷0.20块中心改为0.45块偏移加0.15小时相对块差，保留0.85联合残差与一半原预测锚，谨慎反映当日晨晚与中午差异' + LIMIT,
    edits=[('1.+.20*(rb[None]-1.)+.85*(r-rm[None])', '1.+.45*(rb[None]-1.)+.15*(rm[None]-rb[None])+.85*(r-rm[None])')])

record(BRANCH, WEEK, 11,
    '先加强日前价格时段中心；12月5日DA绝对误差143.74，四块实际减预测-150.46/-1.66/50.59/-107.37，有9个方向错；固定DA贡献131700、当前94562，当前负荷7796。将DA块中位位置系数0.15升至0.40，保留0.85中心化残差、一半原预测锚和现有负荷处理；用分块而非全日同向常数处理当日相反的残差符号' + LIMIT,
    edits=[('+.15*db[None]+.85*(d-dm[None])', '+.40*db[None]+.85*(d-dm[None])')])

record(BRANCH, WEEK, 12,
    '小幅减少未校准负荷锚的比重；12月5日负荷比四块1.0824/1.0822/1.0810/1.0802，现策略无申报缺额但负偏差费用8240；受控负荷贡献5634，当前敏感性740。保留已有整体负荷中位中心和两段0/2000报价，将原预测锚0.15降至0.10、校准情景0.85升至0.90。负偏差费用不能直接归因于负荷误差，这里只作有限权重调整' + LIMIT,
    edits=[('np.r_[.15,np.full(len(hf),.85/len(hf))]', 'np.r_[.10,np.full(len(hf),.90/len(hf))]')])

record(BRANCH, WEEK, 13,
    '细化日前价格中心而保持负荷原状；12月5日负荷绝对误差0.92，DA绝对误差144.70，四块DA实际减预测-27.80/-195.78/-11.01/-67.55，有6个方向错；当前DA敏感性67454而负荷480。现DA仅0.20块中心改为0.35块加0.15小时中位残差，保留0.90残差离散和0.60原预测锚，有限恢复块内定位' + LIMIT,
    edits=[('+.20*db[None]+.90*(d-dm[None])', '+.35*db[None]+.15*dm[None]+.90*(d-dm[None])')])

record(BRANCH, WEEK, 14,
    '从固定策略加入以日前价格为主的联合情景；12月5日DA四块残差-17.55/-95.01/32.50/-19.00，4个方向错，受控与当前DA贡献33896；负荷比四块1.0174/1.0225/1.0205/1.0290，缺额4930。历史情景使用DA块0.35加小时0.15中心、0.75残差，负荷块0.30中心及0.35残差；保留0.55原预测锚，价格和负荷同日联合取样' + LIMIT,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.30*(rb[None]-1.)+.35*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.35*db[None]+.15*dm[None]+.75*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.55,np.full(len(hf),.45/len(hf))])''')

record(BRANCH, WEEK, 15,
    '对低误差日前价格作有限去噪；12月5日DA绝对误差4.55、四块残差0.02/-0.12/-3.37/2.08，价差方向全对，受控及当前价格贡献均0；当前负荷敏感性267。保留两段报价与负荷处理，将DA中心化残差系数0.20降至0.10，保留原弱中心；不能从一天零贡献断言价格永久不重要，也不把负偏差费用5003解释成价格误差损失' + LIMIT,
    edits=[('+.20*(d-dm[None])', '+.10*(d-dm[None])')])

record(BRANCH, WEEK, 16,
    '日前价格整体偏移和离散同时需要表达；12月5日DA四块实际减预测-78.77/-82.79/-95.76/-96.76、绝对误差146.94，7小时方向错，DA受控及当前贡献97511。负荷贡献-298含交互，不能解释成负荷校准过度。由固定策略加入DA情景：0.25全局加0.35块中位残差中心及0.75中心化离散，0.45原预测锚；本次优先处理价格，负荷保持原输入' + LIMIT,
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
dg = np.median(d)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.25*dg+.35*db[None]+.75*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])''')

record(BRANCH, WEEK, 17,
    '加强加性负荷中心但保留离散；12月5日负荷四块实际减预测13.17/2.39/4.90/4.52，绝对误差17.87，缺额13351；当前负荷敏感性7681、DA1318。将已有小时/块混合负荷中心系数0.35升至0.55，维持加性形式、1.15残差和价格校准，避免用较小预测负荷下的大比例比值替代MW误差' + LIMIT,
    edits=[('+.35*(.25*lm[None]+.75*lb[None])', '+.55*(.25*lm[None]+.75*lb[None])')])

record(BRANCH, WEEK, 18,
    '用部分日前价格联合残差替代单点固定输入；12月5日负荷绝对误差1.20，DA119.39，DA四块实际减预测35.77/-84.72/-91.12/-28.87，有7个方向错；DA受控及当前贡献67630、负荷312。引入0.40块加0.10小时DA中心及0.80中心化残差，原预测与历史情景各半；负荷保持原输入，避免把不同符号时段压成一个均值' + LIMIT,
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.40*db[None]+.10*dm[None]+.80*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])''')

record(BRANCH, WEEK, 19,
    '负荷中心有限上调校准强度；12月5日第一及末块实际负荷减预测19.49和12.28，负荷绝对误差22.53；缺额24523、15个不足小时，同时有1个超额小时。受控负荷贡献14540、当前14301，价格贡献0。将现负荷混合中心系数0.60升至0.75，保持0.90残差及0.35原预测锚，保留负荷反向变化的情景而不作固定上调' + LIMIT,
    edits=[('1.+.60*(center[None]-1.)', '1.+.75*(center[None]-1.)')])

record(BRANCH, WEEK, 20,
    '补足当前策略缺少的负荷维度；12月5日负荷四块比1.0390/1.0691/0.9908/1.0705，绝对误差15.82，缺额13900；当前负荷敏感性8560、价格均0且方向全对。原策略仅有DA情景，新增负荷0.40块中位偏移及0.60小时中心化比例残差，与已有DA逐日配对；保留价格校准和0.55原预测锚' + LIMIT,
    edits=[('    x = np.repeat(current[None],len(hf),axis=0)',
            '    r = safe_ratio(ha[:,:,0],hf[:,:,0])\n    rm = np.median(r,axis=0)\n    rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)\n    x = np.repeat(current[None],len(hf),axis=0)\n    x[:,:,0] *= np.maximum(1.+.40*(rb[None]-1.)+.60*(r-rm[None]),0.)')])

record(BRANCH, WEEK, 21,
    '保留加性负荷误差并提高小时定位；12月5日0时负荷预测37.14、实际180.52，2—3时却高估，首块平均比例1.6713并非块内一致偏差；当前负荷敏感性18837、DA248，缺额18441。将负荷中心内小时/块权重0.25/0.75改为0.50/0.50，保留总中心强度0.55与加性残差1.10；运行7天小时中位数决定校准，不把该日单个峰值硬编码' + LIMIT,
    edits=[('+.55*(.25*lm[None]+.75*lb[None])', '+.55*(.50*lm[None]+.50*lb[None])')])

record(BRANCH, WEEK, 22,
    '加强负荷加性中心；12月5日四块负荷实际减预测4.28/4.21/20.62/23.47，缺额22632且16小时不足；当前负荷敏感性10598，LT及DA分别-14/-285。负价格贡献含交互，不能证明现价格校准过度，故保留价格建模；将负荷中心强度0.50增至0.70，保留小时/块混合、1.10残差和0.45原预测锚' + LIMIT,
    edits=[('+.50*(.25*lm[None]+.75*lb[None])', '+.70*(.25*lm[None]+.75*lb[None])')])

record(BRANCH, WEEK, 23,
    '以加性负荷情景表达正负相间的日内误差；12月5日四块负荷实际减预测0.67/-10.65/-10.46/31.99，缺额22119及负偏差1542；当前与受控负荷贡献15234，DA232。由固定策略改为0.45倍小时/块混合MW中心和0.80中心化负荷残差，原预测与历史情景各半；保持原价格，避免全日小均值掩盖末块短缺' + LIMIT,
    body='''le = ha[:,:,0]-hf[:,:,0]
lm = np.median(le,axis=0)
lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.45*(.25*lm[None]+.75*lb[None])+.80*(le-lm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])''')

record(BRANCH, WEEK, 24,
    '加重价差残差的分块位置；12月5日DA四块实际减预测-34.26/-0.50/-119.64/4.30，7个方向错；固定DA贡献71455，当前DA46122、LT-2210、负荷649。保留DA减LT的联合价差残差，块中心系数0.25升至0.45，小时0.15与离散1.00不变；LT负贡献不是剔除LT或判定过校准的依据' + LIMIT,
    edits=[('+.15*dm[None]+.25*db[None]', '+.15*dm[None]+.45*db[None]')])

record(BRANCH, WEEK, 25,
    '对负荷中心作轻微跨小时平滑；12月5日四块负荷比1.0959/1.0946/1.0921/1.0924，块间差小，当前负荷敏感性852而固定6348，价格贡献均0且无方向错。将负荷中心的小时/块/全局权重0.05/0.15/0.80改为0.05/0.05/0.90，保留完整中心强度、残差0.40、两段报价及所有权重；该日一致性只支持有限平滑' + LIMIT,
    edits=[('rc = .05*rm+.15*rb+.80*np.median(r)', 'rc = .05*rm+.05*rb+.90*np.median(r)')])

record(BRANCH, WEEK, 26,
    '降低价差中心化残差幅度；12月5日DA绝对误差4.23、LT1.79，价差方向全对，当前与受控价格贡献0；负荷绝对误差1.23，当前负荷敏感性308。保留加性负荷、价差块中心和两段报价，仅将价差残差系数0.70降至0.40，使准确的当日价格输入附近情景更集中；一天零敏感性不代表以后无需价格不确定性' + LIMIT,
    edits=[('+.10*db[None]+.70*(d-dm[None])', '+.10*db[None]+.40*(d-dm[None])')])

record(BRANCH, WEEK, 27,
    '将负荷混合中心补到完整中位偏移；12月5日四块负荷实际减预测-6.73/-21.91/-8.16/-30.09，受控负荷贡献18855、当前10872，价格方向全对。将加性负荷中心系数0.90改为1.00，保留1.10残差和0.30原预测锚以容纳7个缺额小时的反向风险；当前DA敏感性-19不用于断言价格过校准，价格代码不动' + LIMIT,
    edits=[('+.90*(.30*lm[None]+.70*lb[None])', '+1.00*(.30*lm[None]+.70*lb[None])')])

record(BRANCH, WEEK, 28,
    '小幅扩展联合价差的离散；12月5日DA绝对误差90.49但日偏差仅-2.08，四块实际减预测25.04/10.33/-23.20/-3.84，3个方向错；当前DA及LT敏感性13474和4992，负荷217。保留DA减LT的联动中心，将中心化价差残差1.10增至1.20，原预测锚0.35和块中心不变；日均相消不能支持忽略小时价格不确定性' + LIMIT,
    edits=[('+1.10*(d-dm[None])', '+1.20*(d-dm[None])')])

record(BRANCH, WEEK, 29,
    '用MW残差替换比例残差以减弱分母影响；12月5日7时负荷预测253.14、实际156.10，而11时79.04对156.60，后者比例1.981；负荷绝对误差22.66，当前负荷敏感性12712且价格均0。重写为加性负荷情景：0.50倍小时/块权重0.30/0.70的中位中心加0.90中心化残差，保留一半原预测锚，价格保持当前预测' + LIMIT,
    body='''le = ha[:,:,0]-hf[:,:,0]
lm = np.median(le,axis=0)
lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.50*(.30*lm[None]+.70*lb[None])+.90*(le-lm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])''')

record(BRANCH, WEEK, 30,
    '对日前价格块中心作小幅调整；12月5日DA四块实际减预测9.45/13.87/-3.96/-13.09，仅8时方向错；当前DA敏感性344、负荷238，现策略无申报缺额但有负偏差3255。保持两段报价、联合残差及负荷处理，仅将DA块中位中心0.30增至0.40；敏感性较小且单日证据不足，故不作大幅权重或价格机制改变' + LIMIT,
    edits=[('+.10*dm[None]+.30*db[None]', '+.10*dm[None]+.40*db[None]')])

record(BRANCH, WEEK, 31,
    '给负荷块中心增加少量块内形状；12月5日负荷日均实际减预测0.53但绝对误差3.74，四块比0.9893/1.0003/1.0233/1.0022；14个缺额小时、缺额3015，当前负荷敏感性2698而DA313。保留0.35块中心，新增0.15倍小时中位比相对块中位比差，维持0.85残差、价格及原预测权重，避免用接近日均零误差忽略时点差异' + LIMIT,
    edits=[('1.+.35*(rb[None]-1.)+.85*(r-rm[None])', '1.+.35*(rb[None]-1.)+.15*(rm[None]-rb[None])+.85*(r-rm[None])')])

record(BRANCH, WEEK, 32,
    '负荷块中心作有限增强；12月5日四块负荷比1.0129/1.0249/0.9942/1.0252，缺额4906且15小时不足，当前负荷敏感性2177；DA当前-72与LT1不能解释为过校准。保持价格建模，仅将负荷块中心强度0.45改为0.60，保留0.75比例残差和0.40原预测锚，允许午间负荷修正方向与其他时段不同' + LIMIT,
    edits=[('1.+.45*(rb[None]-1.)+.75*(r-rm[None])', '1.+.60*(rb[None]-1.)+.75*(r-rm[None])')])

record(BRANCH, WEEK, 33,
    '保持DA校准总强度并平滑位置；12月5日DA实际减预测四块12.67/11.82/12.01/8.30，绝对误差11.24，只有8时方向错；当前DA敏感性314、负荷426。将DA中心从0.10小时加0.40块改为0.10块加0.40全局中位残差，总强度仍0.50；保留离散、负荷及权重，仅对当天较一致的价格偏移作谨慎平滑' + LIMIT,
    edits=[('+.10*dm[None]+.40*db[None]+.90*(d-dm[None])', '+.10*db[None]+.40*np.median(d)+.90*(d-dm[None])')])

record(BRANCH, WEEK, 34,
    '围绕原预测加入弱中心的负荷情景；12月5日负荷日偏差0.25但绝对误差4.25，四块比0.9884/1.0124/0.9842/1.0117正负交替；受控及当前负荷贡献2635，价格贡献0且价差方向全对。由固定策略加入0.25块中位偏移加0.60中心化比例残差，原预测权重0.60、历史情景合计0.40；保留价格，强调离散而非全日同向修正' + LIMIT,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.25*(rb[None]-1.)+.60*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.60,np.full(len(hf),.40/len(hf))])''')

record(BRANCH, WEEK, 35,
    '补充负荷块内中心形状；12月5日负荷绝对误差17.16，四块实际减预测-6.31/-6.36/3.71/-12.23，当前负荷敏感性4185，高于DA的-305；既有2个缺额小时也有1个超额小时。已有0.75块中心新增0.20小时相对块差，保留0.75残差和两段报价。DA负贡献不证明过校准，本次不据此削减价格修正' + LIMIT,
    edits=[('1.+.75*(rb[None]-1.)+.75*(r-rm[None])', '1.+.75*(rb[None]-1.)+.20*(rm[None]-rb[None])+.75*(r-rm[None])')])

record(BRANCH, WEEK, 36,
    '仅平滑长期价格的校准中心；12月5日LT实际减预测四块-5.26/-5.19/-4.30/-6.86，同号且幅度接近，DA绝对误差3.46；当前两个价格敏感性各31、负荷311。保留LT中心总系数0.50和离散0.85，将LT小时中位中心改成0.25小时加0.75全局中位，其他负荷、DA和两段报价不动；小敏感性只支持局部平滑' + LIMIT,
    edits=[('    db = np.repeat(np.median(e[:,:,2].reshape(len(hf),4,6),axis=(0,2)),6)',
            '    lt_center = .25*price_center[:,0]+.75*np.median(e[:,:,1])\n    x[:,:,1] = np.maximum(current[None,:,1]+.50*lt_center[None]+.85*(e[:,:,1]-price_center[None,:,0]),0.)\n    db = np.repeat(np.median(e[:,:,2].reshape(len(hf),4,6),axis=(0,2)),6)')])

record(BRANCH, WEEK, 37,
    '在价差策略中补入微弱负荷校准；12月5日负荷绝对误差1.29，四块比1.0058/1.0070/1.0033/1.0062，21个缺额小时和缺额1513；当前负荷敏感性579，DA-316不说明价格过校准。新增0.25块负荷中位偏移及0.20中心化比例残差，与现有价差情景同日配对，保留全部价格系数和一半原预测锚' + LIMIT,
    edits=[('    x = np.repeat(current[None],len(hf),axis=0)',
            '    r = safe_ratio(ha[:,:,0],hf[:,:,0])\n    rm = np.median(r,axis=0)\n    rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)\n    x = np.repeat(current[None],len(hf),axis=0)\n    x[:,:,0] *= np.maximum(1.+.25*(rb[None]-1.)+.20*(r-rm[None]),0.)')])

record(BRANCH, WEEK, 38,
    '同时表示均匀负荷偏移与高离散DA误差；12月5日负荷四块比1.0896/1.0915/1.0933/1.0916且缺额15324，DA绝对误差107.08而日偏差仅-1.30，4个方向错；DA受控及当前贡献65648，负荷1317。由固定策略加入负荷0.60全局中位偏移及0.25残差，DA0.25块中位偏移及0.90残差，逐日联合取样，保留0.45原预测锚' + LIMIT,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rg = np.median(r)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.60*(rg-1.)+.25*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None]+.90*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])''')

record(BRANCH, WEEK, 39,
    '用联合情景同时覆盖负荷及日前价格误差；12月5日负荷绝对误差16.07、DA94.62，DA末块实际减预测-86.30而第一和第三块为正，5个方向错；当前与受控负荷贡献9472、DA42806。由固定策略加入负荷0.40倍小时/块0.35/0.65的加性中心及0.75残差，DA0.35块加0.15小时中心及0.85残差；同日配对且保留一半原预测锚' + LIMIT,
    body='''le = ha[:,:,0]-hf[:,:,0]
lm = np.median(le,axis=0)
lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.40*(.35*lm[None]+.65*lb[None])+.75*(le-lm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.35*db[None]+.15*dm[None]+.85*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])''')

record(BRANCH, WEEK, 40,
    '主要扩展日前价格情景并轻校准负荷；12月5日DA四块实际减预测-35.33/-189.69/-32.30/46.34，7个方向错，DA受控及当前贡献84758，负荷3816；负荷比四块0.9850/0.9843/0.9825/0.9749且有8个超额小时。由固定策略加入DA0.40块加0.10小时中心及0.90残差，负荷仅0.35全局中位比偏移，保留0.45原预测锚和原申报上限' + LIMIT,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rg = np.median(r)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.35*(rg-1.),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.40*db[None]+.10*dm[None]+.90*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])''')

record(BRANCH, WEEK, 41,
    '对弱价格信号仅作小幅离散收缩；12月5日DA绝对误差5.81，四块实际减预测-4.68/-4.40/-3.72/-3.20，价差方向全对；当前负荷/DA敏感性仅43/36，LT-29不代表过校准。保留接近完整的负荷中心、两段报价和DA弱中心，将DA中心化残差0.50降至0.35；该日价格误差较小，只支持有限收缩而非删除不确定性' + LIMIT,
    edits=[('+.50*(d-dm[None])', '+.35*(d-dm[None])')])

record(BRANCH, WEEK, 42,
    '加入平滑的半强度负荷校准；12月5日负荷四块比1.0216/1.0171/1.0258/1.0163，23个缺额小时、缺额4324，受控及当前负荷贡献1444；虽然DA高估27.48，价格贡献0且方向全对。由固定策略改为一个负荷中心情景，中心为0.65全局加0.35块中位比例，其偏移取0.50，价格保持原预测' + LIMIT,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
center = .65*np.median(r)+.35*rb
x = current.copy()
x[:,0] *= np.maximum(1.+.50*(center-1.),0.)
return expected_cap(current,upper,x[None])''')

record(BRANCH, WEEK, 43,
    '在同等价差中心强度下恢复小时定位；12月5日DA四块实际减预测-104.83/-95.85/-74.07/22.91，8个方向错，当前DA敏感性39656、负荷6470；LT-40是受控交互结果。将价差中心0.60块项改为0.45块加0.15小时中位项，保留1.00残差、负荷及一半原预测锚，以有限块内定位应对不同小时的方向错误' + LIMIT,
    edits=[('+.60*db[None]+1.00*(d-dm[None])', '+.45*db[None]+.15*dm[None]+1.00*(d-dm[None])')])

record(BRANCH, WEEK, 44,
    '将部分价差块中心转给小时中心；12月5日DA四块实际减预测21.06/-100.11/4.01/37.65，第三块均值近零但12、13时仍方向错，总计6小时错；当前DA敏感性37324、负荷1838。保持总中心强度0.80，将小时/块系数0.20/0.60改为0.35/0.45，保留1.10残差、两段报价和原有权重，不把整块均值当作每小时误差' + LIMIT,
    edits=[('+.20*dm[None]+.60*db[None]', '+.35*dm[None]+.45*db[None]')])

record(BRANCH, WEEK, 45,
    '只增强日前价格块位置；12月5日DA四块实际减预测8.56/65.38/13.97/1.06，有5个方向错；固定DA贡献44112、当前20467，负荷2677，LT贡献0。现两价格共用0.20块中心，改成LT0.20与DA0.40分列系数；保留两价格联合残差及负荷处理，避免把较大的DA误差折成两个价格相同校准强度' + LIMIT,
    edits=[('+.20*pb[None]+np.array([.85,1.00])', '+np.array([.20,.40])*pb[None]+np.array([.85,1.00])')])

record(BRANCH, WEEK, 46,
    '小幅扩展加性负荷残差宽度；12月5日负荷日均高估2.89而绝对误差18.77，四块实际减预测-8.17/-4.70/3.10/-1.78，缺额8106，当前负荷敏感性9805而DA919。保留0.35负荷中心和全部价格设置，仅将中心化MW残差系数1.10增至1.20；以轻微扩大不确定性响应块均值掩盖的小时误差，不作统一向上或向下修正' + LIMIT,
    edits=[('+1.10*(le-lm[None])', '+1.20*(le-lm[None])')])

record(BRANCH, WEEK, 47,
    '用联合校准同时覆盖负荷不足和DA方向风险；12月5日负荷比四块1.1751/1.1167/1.1064/1.0995，21个缺额小时、缺额20259；DA四块残差16.72/55.75/43.43/-20.09，4个方向错，受控及当前DA贡献41977、负荷4982。由固定策略加入负荷0.65倍小时/块0.35/0.65中心加0.45残差，DA0.30块加0.10小时中心及0.90残差，同日配对并保留0.45原预测锚' + LIMIT,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.65*(.35*rm[None]+.65*rb[None]-1.)+.45*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.30*db[None]+.10*dm[None]+.90*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])''')

record(BRANCH, WEEK, 48,
    '将主要修改放在分块负荷；12月5日负荷四块实际减预测17.93/19.06/14.51/-2.47，19个缺额小时、缺额16985；当前及受控负荷贡献10050、DA330，DA四块虽同向约11但仅8时方向错。由固定策略加入0.55倍小时/块0.25/0.75的加性负荷中心和0.85残差，原预测锚0.40、历史0.60，保留价格并允许末块不同于前三块' + LIMIT,
    body='''le = ha[:,:,0]-hf[:,:,0]
lm = np.median(le,axis=0)
lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.55*(.25*lm[None]+.75*lb[None])+.85*(le-lm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])''')

record(BRANCH, WEEK, 49,
    '温和降低独立价格压力情景权重；12月5日DA绝对误差5.62、LT2.89，价差方向全对、当前两个价格贡献0；负荷比四块0.9388/0.9305/0.9357/0.9344，当前负荷贡献-184含交互，不能认定负荷过校准。保留负荷中心和两个负荷压力情景各0.10，将独立价格高低情景各0.05降为0.025，释放0.05给联合历史情景使其总权重0.70升至0.75' + LIMIT,
    edits=[('np.r_[np.full(len(hf),.70/len(hf)),.05,.05,.10,.10]', 'np.r_[np.full(len(hf),.75/len(hf)),.025,.025,.10,.10]')])

record(BRANCH, WEEK, 50,
    '小幅平滑日前价格中心的小时噪声；12月5日负荷绝对误差0.80、当前敏感性43，DA四块实际减预测-23.86/18.06/5.05/21.36、当前敏感性363，仅8时方向错。保留DA中心总强度0.45、离散0.85和两段报价，将中心内部小时/块权重0.35/0.65改为0.20/0.80；负荷处理不变，依据只有当日时段反向模式，不能确认未来持续' + LIMIT,
    edits=[('da_center = .35*np.median(e,axis=0)+.65*da_block', 'da_center = .20*np.median(e,axis=0)+.80*da_block')])
