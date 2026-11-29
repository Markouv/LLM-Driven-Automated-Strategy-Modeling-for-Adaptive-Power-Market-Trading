"""Week 50: explicit individually reasoned edits, with attribution."""
from record_fourteen_day_proposals import record

B = 'with_attribution'
W = 50

record(B,W,1,'负荷误差由负转正；六日负荷比从0.961升至1.029，固定负荷归因107466元、当前42508元，DA后段接近零。既有负荷中心全期中位数可能滞后，改成全期与近三日块中位数各半，保留扰动与DA代码；六天不足以外推趋势。',edits=[('np.repeat(np.median(ratio.reshape(n,4,6).mean(axis=2),axis=0),6)','np.repeat(0.5*np.median(ratio.reshape(n,4,6).mean(axis=2),axis=0)+0.5*np.median(ratio[-3:].reshape(len(ratio[-3:]),4,6).mean(axis=2),axis=0),6)')])

record(B,W,2,'午间负荷加性偏差集中；四块均值-0.49、4.01、13.69、-0.43 MW，负荷比标准差1.787不宜强化比率，当前负荷归因104040元。将全日中心改为一半全日、一半六小时块中位数并将收缩常数5降到3；保留0.75残差幅度，不能断言午间结构持续。',edits=[('center = n/(n+5.0)*np.median(r[:,:,0].mean(axis=1))','center = n/(n+3.0)*(0.5*np.median(r[:,:,0].mean(axis=1))+0.5*np.repeat(np.median(r[:,:,0].reshape(n,4,6).mean(axis=2),axis=0),6))')])

record(B,W,3,'晚间负荷误差较其他块负；四块负荷残差-0.02、-0.04、0.66、-2.53 MW，当前负荷归因19408元。DA连续六日-27至-46元且固定归因52848元，当前负值不证明过校准。仅将负荷中心增加25%块中位数，保留50%全日和25%近期及DA模型；时段证据仅六天。',edits=[('0.75 * np.median(residual[:,:,0].mean(axis=1)) + 0.25 * np.median(residual[-3:,:,0].mean(axis=1))','0.5 * np.median(residual[:,:,0].mean(axis=1)) + 0.25 * np.median(residual[-3:,:,0].mean(axis=1)) + 0.25 * np.repeat(np.median(residual[:,:,0].reshape(n,4,6).mean(axis=2),axis=0),6)')])

record(B,W,4,'DA六日均负且分块明显；日均-11至-59元，块均值-49、-23、-42、-1元，固定DA归因206927元、当前158747元。将DA中心由0.35乘n/(n+4)均值改为0.8乘n/(n+2)块中位数，加强反复方向并稳健处理大日误差；保留扰动和负荷，幅度未来仍不确定。',edits=[('0.35*n/(n+4.0)*np.repeat(r[:,:,2].reshape(n,4,6).mean(axis=(0,2)),6)','0.8*n/(n+2.0)*np.repeat(np.median(r[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6)')])

record(B,W,5,'负荷晚块误差集中；块均值3.59、-2.46、-2.78、-18.04 MW，当前负荷归因92408元。DA日误差-69至接近零，保留既有联合扰动。负荷中心改为全日与块中位数各半、收缩常数3，避免全日统一修正掩盖晚间；单周结构仍待未来检验。',edits=[('center = n/(n+5.0)*np.median(r[:,:,0].mean(axis=1))','center = n/(n+3.0)*(0.5*np.median(r[:,:,0].mean(axis=1))+0.5*np.repeat(np.median(r[:,:,0].reshape(n,4,6).mean(axis=2),axis=0),6))')])

record(B,W,6,'负荷比稳定约0.94而DA分块异号；DA块均值15.48、-8.86、-41.40、20.93元，当前DA归因187416元，负荷校正后贡献有负不等于过度校正。保留负荷比模型，将DA中心块权重0.75升0.9、收缩常数2降1，保留0.8联合残差；六日日间波动大，未外推趋势。',edits=[('center = n/(n+2.0)*(0.25*np.median(r[:,:,2].mean(axis=1))+0.75*np.repeat','center = n/(n+1.0)*(0.1*np.median(r[:,:,2].mean(axis=1))+0.9*np.repeat')])

record(B,W,7,'负荷日均正误差后段减小；由7至11 MW变为2至4 MW，块均值9.78、1.03、5.16、7.39，归因仅负荷且当前78243元。将中心设为25%全日、50%近三日、25%块中位数，保留收缩与扰动，不将前半段偏差永久延续；后段变化可能偶然。',edits=[('0.75*np.median(r[:,:,0].mean(axis=1))+0.25*np.median(r[-3:,:,0].mean(axis=1))','0.25*np.median(r[:,:,0].mean(axis=1))+0.5*np.median(r[-3:,:,0].mean(axis=1))+0.25*np.repeat(np.median(r[:,:,0].reshape(n,4,6).mean(axis=2),axis=0),6)')])

record(B,W,8,'DA正残差后段扩大；日均10.82、9.63、23.33、33.49、29.51、32.45元，当前DA归因9513元；负荷比稳定0.925至0.929，维持既有校准。DA中心改为25%全日、35%全期块、40%近三日块中位数，保留残差与锚点；不外推增幅。',edits=[('0.25*np.median(r[:,:,2].mean(axis=1))+0.75*np.repeat(np.median(r[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6)','0.25*np.median(r[:,:,2].mean(axis=1))+0.35*np.repeat(np.median(r[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6)+0.4*np.repeat(np.median(r[-3:,:,2].reshape(len(r[-3:]),4,6).mean(axis=2),axis=0),6)')])

record(B,W,9,'固定策略下DA误差较重要；DA归因17997元、负荷5811元，负荷日均稳定正0.64至1.39 MW，DA日均-2.20至18.37元。重写为轻度收缩的加性负荷中心、半幅块DA中心与同日联合残差，保留35%原预测锚点及封顶价格；六日不足以确定DA正偏永久存在。',body='''n = len(hf)
r = ha-hf
x = np.repeat(current[None],n+1,axis=0)
x[1:,:,0] = np.maximum(0.0,current[None,:,0]+n/(n+2.0)*np.median(r[:,:,0].mean(axis=1))+0.75*(r[:,:,0]-r[:,:,0].mean(axis=0)))
x[1:,:,2] = current[None,:,2]+0.5*n/(n+3.0)*np.repeat(np.median(r[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6)+0.75*(r[:,:,2]-r[:,:,2].mean(axis=0))
return expected_cap(current,upper,x,weights=np.r_[0.35,np.full(n,0.65/n)])''')

record(B,W,10,'负荷存在弱时段差异；块残差-0.20、1.62、-0.28、2.27 MW，当前负荷归因22301元；DA六日持续负且固定DA归因56633元，当前负贡献不独立证明过校准。仅将负荷中心从全日与近期各半改成三者25%、25%、50%块中位数，维持原收缩；弱偏差可能抽样波动。',edits=[('0.5*np.median(r[:,:,0].mean(axis=1))+0.5*np.median(r[-3:,:,0].mean(axis=1))','0.25*np.median(r[:,:,0].mean(axis=1))+0.25*np.median(r[-3:,:,0].mean(axis=1))+0.5*np.repeat(np.median(r[:,:,0].reshape(n,4,6).mean(axis=2),axis=0),6)')])

record(B,W,11,'负荷小幅负误差方向稳定；六日日均-0.75至-1.27 MW，价格固定归因均零，当前负荷4474元且末日1428元。将负荷中心收缩常数0.75降0.4，适度提高稳定偏差修正，保留半幅残差和20%原预测；不据小额反事实负贡献反转方向。',edits=[('center = n/(n+0.75)','center = n/(n+0.4)')])

record(B,W,12,'DA早晚块误差相反；四块-26.93、-49.21、20.95、60.57元，日均由负转正且当前DA归因111092元。既有块中心仍被n/(n+6)强收缩，改为n/(n+3)，保留全幅同日扰动和20%锚点；只适度加强块结构，不把末期正误差外推。',edits=[('dc = n/(n+6.0)','dc = n/(n+3.0)')])

record(B,W,13,'负荷和DA六日日均均偏负；负荷-3.53至-17.40 MW、DA-27.62至-49.54元，固定归因分别211210、92918元，实际超量成本139352元。重写为全日及块中位数各半的加性负荷中心、以全日为主的DA中心及联合经验残差，原预测权重20%；收缩应对六日样本，未断言长期偏差。',body='''n = len(hf)
r = ha-hf
x = np.repeat(current[None],n+1,axis=0)
lc = n/(n+1.5)*(0.5*np.median(r[:,:,0].mean(axis=1))+0.5*np.repeat(np.median(r[:,:,0].reshape(n,4,6).mean(axis=2),axis=0),6))
dc = n/(n+1.0)*(0.75*np.median(r[:,:,2].mean(axis=1))+0.25*np.repeat(np.median(r[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6))
x[1:,:,0] = np.maximum(0.0,current[None,:,0]+lc+r[:,:,0]-r[:,:,0].mean(axis=0))
x[1:,:,2] = current[None,:,2]+dc+0.8*(r[:,:,2]-r[:,:,2].mean(axis=0))
return expected_cap(current,upper,x,weights=np.r_[0.20,np.full(n,0.80/n)])''')

record(B,W,14,'DA六日正误差后四日较大；日均11.75、6.27、36.09、28.08、34.43、23.77元，当前DA归因13941元。负荷正偏约3.5 MW稳定，保持负荷；DA中心改成全期与近三日各半且收缩常数2降1，保留0.6扰动，近期幅度不作趋势外推。',edits=[('dc = n/(n+2.0)*np.median(r[:,:,2].mean(axis=1))','dc = n/(n+1.0)*(0.5*np.median(r[:,:,2].mean(axis=1))+0.5*np.median(r[-3:,:,2].mean(axis=1)))')])

record(B,W,15,'负荷比六日稳定0.922至0.925；绝对误差四块-15.54、-14.69、-15.41、-17.57 MW，固定负荷归因190277元，现有中心为统一加性值。改为当前小时负荷乘历史日均比率中位偏差、收缩常数0.25；保留加性离散项与波动DA模型。比例结构仅由六日支持。',edits=[('lc = n/(n+0.5)*np.median(r[:,:,0].mean(axis=1))','lc = current[:,0]*n/(n+0.25)*np.median((safe_ratio(ha[:,:,0],hf[:,:,0])-1.0).mean(axis=1))')])

record(B,W,16,'负荷午间正晚间负；四块-0.07、2.74、9.72、-7.41 MW，当前负荷归因70671元而DA仅271元。将负荷中心从全日中位数改为25%全日、75%块中位数，保留0.75幅度及n/(n+3)收缩，避免日均抵消时段；六日噪声仍较大。',edits=[('lc = 0.75*n/(n+3.0)*np.median(r[:,:,0].mean(axis=1))','lc = 0.75*n/(n+3.0)*(0.25*np.median(r[:,:,0].mean(axis=1))+0.75*np.repeat(np.median(r[:,:,0].reshape(n,4,6).mean(axis=2),axis=0),6))')])

record(B,W,17,'DA前三块负晚块正；均值-49.08、-68.01、-59.74、25.01元，当前DA归因256045元。将DA中心全日25%与块75%的混合改为纯块中位数，保持n/(n+1)收缩、1.10经验残差及35%原预测，减少全日中心对晚间异号的污染；大波动仍保留而非当确定偏差。',edits=[('dc = n/(n+1.0)*(0.25*np.median(r[:,:,2].mean(axis=1))+0.75*np.repeat(np.median(r[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6))','dc = n/(n+1.0)*np.repeat(np.median(r[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6)')])

record(B,W,18,'DA六日负误差并有块差；均值-16至-77元、四块-9、-58、-38、-35元，当前DA归因177935元；负荷比存在极端值，保持加性负荷。DA中心收缩常数3降1.5，块权重50%升75%，保留经验波动；不能从反事实归因认定可达收益。',edits=[('dc = n/(n+3.0)*(0.5*np.median(r[:,:,2].mean(axis=1))+0.5*np.repeat','dc = n/(n+1.5)*(0.25*np.median(r[:,:,2].mean(axis=1))+0.75*np.repeat')])

record(B,W,19,'DA午后负晚间正且日均抵消；块均值2.99、3.20、-44.34、39.75元，当前DA归因188317元。将块DA中心由0.85乘n/(n+4)提高为n/(n+2)，保留近期25%混合、全幅残差和35%锚点；负荷稳定负约4 MW，沿用其校准，块误差仍可能变化。',edits=[('0.85*n/(n+4.0)*np.repeat','1.0*n/(n+2.0)*np.repeat')])

record(B,W,20,'负荷第二块偏差最明显；四块1.68、8.69、3.03、0.34 MW，当前负荷归因141851元且第二日91291元，单日集中不支持统一放大。把负荷中心块权重35%升60%、全期及近期各20%，保留收缩和全幅残差，未强化DA；时段均值可能受离群日影响。',edits=[('0.325*np.median(r[:,:,0].mean(axis=1))+0.325*np.median(r[-3:,:,0].mean(axis=1))+0.35*np.repeat','0.2*np.median(r[:,:,0].mean(axis=1))+0.2*np.median(r[-3:,:,0].mean(axis=1))+0.6*np.repeat')])

record(B,W,21,'DA首块与其他块方向不同；四块8.19、-34.85、-40.31、-31.31元，当前DA归因132861元。DA中心由25%全日75%块改为10%全日90%块，收缩常数2降1.5，保留1.10扰动与25%原预测；六日全日误差不稳，不能统一负移解释首块。',edits=[('da_center = n/(n+2.0) * (0.25*np.median(residual[:,:,2].mean(axis=1))+0.75*np.repeat','da_center = n/(n+1.5) * (0.1*np.median(residual[:,:,2].mean(axis=1))+0.9*np.repeat')])

record(B,W,22,'负荷后段日均持续负；六日日均4.15、-13.36、-0.73、-10.02、-9.06、-16.06 MW，当前负荷归因117935元。将中心中的25%全日项改为近三日日均中位数，保留75%块和0.8收缩及1.15残差；不追逐某一离群日，近期负偏可能变化。',edits=[('0.25 * np.median(residual[:, :, 0].mean(axis=1)) + 0.75','0.25 * np.median(residual[-3:, :, 0].mean(axis=1)) + 0.75')])

record(B,W,23,'DA首晚块正而中间负；块均值18.34、-39.91、-57.01、15.04元，当前DA归因261605元。DA中心改为15%全日85%块，收缩常数3降1.5；保留全幅联合残差和20%锚点。日均由大负转小正，不作方向持续假设，仅强化时段分辨。',edits=[('1.0*n/(n+3.0)*(0.5*np.median(r[:,:,2].mean(axis=1))+0.5*np.repeat','1.0*n/(n+1.5)*(0.15*np.median(r[:,:,2].mean(axis=1))+0.85*np.repeat')])

record(B,W,24,'DA高波动且中间时段偏负；日均-87.66至26.55元，块均值-3.65、-49.16、-34.33、-3.40，当前DA归因194595元。中心块权重50%升75%，残差由0.75恢复1.0保留观察到的波动；收缩常数和30%原预测不变，不能将均值视为确定下一日误差。',edits=[('dc = n/(n+2.0)*(0.5*np.median(r[:,:,2].mean(axis=1))+0.5*np.repeat','dc = n/(n+2.0)*(0.25*np.median(r[:,:,2].mean(axis=1))+0.75*np.repeat'),('dc+0.75*(r[:,:,2]-r[:,:,2].mean(axis=0))','dc+1.0*(r[:,:,2]-r[:,:,2].mean(axis=0))')])

record(B,W,25,'负荷六日小幅稳定负偏；日均-0.66至-1.19 MW，固定负荷归因14744元、当前3790元，价格归因零。将中心收缩常数1降0.5，保留经验离散和25%锚点；不因后两日负反事实贡献断言过校准，修正强度仍有限。',edits=[('center = n/(n+1.0)','center = n/(n+0.5)')])

record(B,W,26,'DA后两块相反且强；块均值-1.69、0.43、34.61、-60.44元，当前DA归因177123元。将DA中心全日50%块50%改为全日10%块90%，维持n/(n+2)收缩、1.15扰动及15%锚点；负荷正偏保持，六日块证据仍有抽样误差。',edits=[('da_center = n/(n+2.0) * (0.5*np.median(residual[:,:,2].mean(axis=1))+0.5*np.repeat','da_center = n/(n+2.0) * (0.1*np.median(residual[:,:,2].mean(axis=1))+0.9*np.repeat')])

record(B,W,27,'DA六日负偏且中午更强；日均-12.79至-72.94元，块均值-4.71、-51.52、-70.54、-30.14，当前DA归因202250元。将DA中心全日权重50%降25%、块升75%，收缩常数2.5降1.5；保留全幅残差，不把极端负日当未来定值。',edits=[('da_center = n/(n+2.5) * (0.50 * np.median(residual[:, :, 2].mean(axis=1)) + 0.5 * np.repeat','da_center = n/(n+1.5) * (0.25 * np.median(residual[:, :, 2].mean(axis=1)) + 0.75 * np.repeat')])

record(B,W,28,'负荷比高度稳定；六日0.924至0.925、标准差0.005，固定负荷归因183793元，当前25279元含暖机27064元。仅将负荷比中心收缩常数0.5降0.25，保留DA异号波动模型与0.85负荷扰动；负敏感性不视作过度修正，稳定比例也不保证延续。',edits=[('current[None,:,0]*n/(n+0.5)*np.median','current[None,:,0]*n/(n+0.25)*np.median')])

record(B,W,29,'负荷偏差方向不稳定；日均10.85、-6.85、-2.56、6.74、-0.29、0.19 MW，块均值-1.09至2.83，当前负荷归因130307元且末日52461元。将负荷中心收缩常数2升4，保留完整同日残差表达不确定性，稳定负DA校准不变；不能将高归因等同可预测均值偏差。',edits=[('load_center = n/(n+2.0)','load_center = n/(n+4.0)')])

record(B,W,30,'负荷日均稳定约负3.15 MW；六日-2.98至-3.37，四块也近似一致，固定负荷归因38848元。将负荷中心收缩常数1降0.5，保留其经验残差和20%锚点，DA扰动仍沿用；当前负贡献不单独驱动逆向修正，稳定性仅局限已观测六日。',edits=[('current[None,:,0]+n/(n+1.0)*np.median','current[None,:,0]+n/(n+0.5)*np.median')])

record(B,W,31,'DA晚块接近零而前三块负；块均值-37.67、-30.60、-38.53、-0.99元，当前DA归因230620元。原中心80%全日会模糊晚间差别，改为25%全日75%块、收缩常数3降2，保留0.9残差与30%原预测；六日日均变化较大，不外推单日幅度。',edits=[('n/(n+3.0)*(0.80*np.median(d.mean(axis=1))+0.20*np.repeat','n/(n+2.0)*(0.25*np.median(d.mean(axis=1))+0.75*np.repeat')])

record(B,W,32,'DA六日日均皆负；-5.37至-17.48元且当前DA归因12310元，负荷正约3.3 MW已校准。将DA中心收缩常数2降1，保留全日和块各半及0.75波动；LT负归因不证明应反转价格校正，也不由此调整负荷。',edits=[('dc = n/(n+2.0)','dc = n/(n+1.0)')])

record(B,W,33,'DA首晚块正中间负；四块40.08、-35.84、-20.46、12.05元，当前DA归因236976元，日均含-65.27与36.67的波动。将DA中心0.6乘n/(n+4)改0.85乘n/(n+3)，块权重升75%，保留完整残差及35%锚点；不用近两日正误差外推。',edits=[('dc = 0.6*n/(n+4.0)*(0.5*np.median(r[:,:,2].mean(axis=1))+0.5*np.repeat','dc = 0.85*n/(n+3.0)*(0.25*np.median(r[:,:,2].mean(axis=1))+0.75*np.repeat')])

record(B,W,34,'负荷六日小幅负偏且DA持续负约38元；负荷均值-0.71至-1.53 MW，当前负荷归因5113元。保持稳定DA校准，不能由其负反事实贡献认定过度校准；仅将负荷中心收缩常数0.75降0.4，保留分块混合与经验扰动，避免新增趋势假设。',edits=[('current[None,:,0]+n/(n+0.75)','current[None,:,0]+n/(n+0.4)')])

record(B,W,35,'固定策略下负荷正偏连续六日；均值2.48升至4.54 MW，负荷固定归因21509元、实际缺额成本26205元，价格归因各830元集中末日。重写负荷加性中心为全期与近三日中位数各半、n/(n+1.5)收缩及0.75残差，保留25%原预测和封顶价格；不把上升轨迹线性外推。',body='''n = len(hf)
r = ha[:,:,0]-hf[:,:,0]
x = np.repeat(current[None],n+1,axis=0)
lc = n/(n+1.5)*(0.5*np.median(r.mean(axis=1))+0.5*np.median(r[-3:].mean(axis=1)))
x[1:,:,0] = np.maximum(0.0,current[None,:,0]+lc+0.75*(r-r.mean(axis=0)))
return expected_cap(current,upper,x,weights=np.r_[0.25,np.full(n,0.75/n)])''')

record(B,W,36,'负荷六日正偏约17至18 MW；负荷比1.097至1.113、实际缺额成本57974元、当前负荷归因17312元。将负荷比中心收缩常数1降0.5，保留经验同日扰动及25%原预测，DA继续沿用现有模型；负反事实日不能否认普通误差的稳定方向，未来仍可能改变。',edits=[('lc = n/(n+1.0)*np.median(ratio.mean(axis=1))','lc = n/(n+0.5)*np.median(ratio.mean(axis=1))')])

record(B,W,37,'负荷六日正偏稳定；日均3.14至3.86 MW、块均值3.27至3.80，当前负荷归因3467元，价格归因零。中心收缩常数0.75降0.4，保留半幅残差与20%原预测，改善小样本初期修正幅度；只依据稳定误差，不将诊断贡献当可达收益。',edits=[('lc = n/(n+0.75)','lc = n/(n+0.4)')])

record(B,W,38,'DA误差包含大正异常日且分块异号；日均-49.52至108.04元，四块-19.73、0.82、-26.67、48.67，当前DA归因283594元。保留块中位数稳健中心和完整残差，仅把其收缩常数6降3，0.85系数不变；不直接追随108元日或推断持续上行。',edits=[('0.85*n/(n+6.0)','0.85*n/(n+3.0)')])

record(B,W,39,'DA六日负偏且前两块较强；日均-4.44至-26.19元，块均值-18.67、-18.45、-12.11、-8.87，当前DA归因19879元。把DA中心块权重25%升60%、全日降40%，保留n/(n+1)收缩及完整残差；不依LT负贡献认定负荷校准有问题，结构仍只支持六日。',edits=[('1.0*n/(n+1.0)*(0.75*np.median(r[:,:,2].mean(axis=1))+0.25*np.repeat','1.0*n/(n+1.0)*(0.4*np.median(r[:,:,2].mean(axis=1))+0.6*np.repeat')])

record(B,W,40,'负荷首块正其余负；块均值5.86、-3.53、-3.65、-5.87 MW，日均符号多次变化，当前负荷归因106726元。将负荷中心由75%全日25%块改为25%全日75%块，保持收缩和全幅残差；不依末日大贡献单独放大整体负偏，DA保留。',edits=[('lc = n/(n+2.0)*(0.75*np.median(r[:,:,0].mean(axis=1))+0.25*np.repeat','lc = n/(n+2.0)*(0.25*np.median(r[:,:,0].mean(axis=1))+0.75*np.repeat')])

record(B,W,41,'DA正偏后段约30元；日均15.87、17.36、25.86、32.03、30.15、31.00，当前DA归因7434元。将DA中心改为25%全期、50%近三日日均、25%全期块，保持0.8幅度与n/(n+2)收缩；只向近期水平部分移动，不外推上升趋势，负荷保持。',edits=[('0.5*np.median(d.mean(axis=1))+0.5*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)','0.25*np.median(d.mean(axis=1))+0.5*np.median(d[-3:].mean(axis=1))+0.25*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)')])

record(B,W,42,'负荷负误差后两日扩大；日均-2.03、-3.12、-2.24、-2.53、-4.44、-4.60 MW，当前负荷归因23260元且价格归因零。将经验情景负荷中心由80%全日20%块改为40%全日40%近三日20%块；锚点及扰动保持，近期变化不作永久假设。',edits=[('0.80*np.median(r[:,:,0].mean(axis=1))+0.20*np.repeat','0.40*np.median(r[:,:,0].mean(axis=1))+0.40*np.median(r[-3:,:,0].mean(axis=1))+0.20*np.repeat')])

record(B,W,43,'负荷正偏稳定且价格归因较小；日均3.18至4.11 MW、负荷比1.017至1.022，当前负荷归因4441元。负荷比中心收缩常数0.5降0.25，保留0.5残差幅度及20%锚点；不将偶然负贡献等同过校准，不改价格模型。',edits=[('lc = n/(n+0.5)','lc = n/(n+0.25)')])

record(B,W,44,'DA前三块负而晚间正；块均值-48.13、-51.30、-31.84、17.90元，当前DA归因230289元。维持块中位数和1.10联合残差，仅将DA中心收缩常数2降1.25；负荷已有稳定负校准，六日日均仍有31.35元正异常，保留20%原预测锚点。',edits=[('dc = n/(n+2.0)*np.repeat','dc = n/(n+1.25)*np.repeat')])

record(B,W,45,'DA六日负且第三块偏差大；日均-22.86至-65.09元、第三块-111.35元，其余-14.44至-29.64，当前DA归因311507元。将DA块中心收缩常数1.5降0.75，保留全幅残差及20%原预测，不改变LT噪声或稳定负荷；大归因不是可达到的收益承诺。',edits=[('dc = n/(n+1.5)*np.repeat','dc = n/(n+0.75)*np.repeat')])

record(B,W,46,'负荷比六日稳定约0.923；日均绝对误差-14.66至-17.11 MW，固定负荷归因194250元、当前37702元。把加性近期混合中心替换为当前小时负荷乘历史日均比率中位偏差、n/(n+0.5)收缩，保留0.75加性残差与价格模型；比例关系尚未证明长期持续。',edits=[('n/(n+1.0)*(0.35*np.median(r[:,:,0].mean(axis=1))+0.65*np.median(r[-3:,:,0].mean(axis=1)))','current[None,:,0]*n/(n+0.5)*np.median((safe_ratio(ha[:,:,0],hf[:,:,0])-1.0).mean(axis=1))')])

record(B,W,47,'负荷日均反复变号但块均值明显；四块-9.43、2.54、-3.82、9.34 MW，当前负荷归因80562元。将中心从全日与块各半改为25%全日75%块，并将收缩常数6降4，保留完整经验残差与30%锚点；不把末日正9.76 MW外推。',edits=[('lc = n/(n+6.0)*(0.5*np.median(r.mean(axis=1))+0.5*np.repeat','lc = n/(n+4.0)*(0.25*np.median(r.mean(axis=1))+0.75*np.repeat')])

record(B,W,48,'固定策略负荷均值近零但仍有离散；日均-0.49至0.66 MW、负荷比标准差0.012，固定负荷归因13673元、DA638元。重写为负荷零中心经验残差情景、0.8幅度和35%原预测锚点，不凭微弱样本均值作定向校正；价格影响小而保持封顶，样本尾部覆盖有限。',body='''n = len(hf)
r = ha[:,:,0]-hf[:,:,0]
x = np.repeat(current[None],n+1,axis=0)
x[1:,:,0] = np.maximum(0.0,current[None,:,0]+0.8*(r-r.mean(axis=0)))
return expected_cap(current,upper,x,weights=np.r_[0.35,np.full(n,0.65/n)])''')

record(B,W,49,'固定策略负荷误差大且时段不均；日均含18.13 MW后多接近零，四块-0.68、12.51、-3.78、5.69，固定负荷归因128899元、实际缺额106717元及超量56422元。重写为25%全日75%块中位中心、n/(n+3)收缩和完整负荷残差，保留30%锚点；不把首日或负荷比极端当永久偏差，DA小归因暂保持。',body='''n = len(hf)
r = ha[:,:,0]-hf[:,:,0]
x = np.repeat(current[None],n+1,axis=0)
lc = n/(n+3.0)*(0.25*np.median(r.mean(axis=1))+0.75*np.repeat(np.median(r.reshape(n,4,6).mean(axis=2),axis=0),6))
x[1:,:,0] = np.maximum(0.0,current[None,:,0]+lc+r-r.mean(axis=0))
return expected_cap(current,upper,x,weights=np.r_[0.30,np.full(n,0.70/n)])''')

record(B,W,50,'负荷比六日稳定正约7.7%；比率1.073至1.079、日均误差13.23至13.96 MW，实际缺额70359元且当前负荷归因18841元。将较强收缩的加性中心替换为当前小时负荷乘历史日均比率中位偏差，收缩常数0.75；保留加性经验扰动和高波动DA模型，不把DA大归因误作稳定校准方向。',edits=[('lc = n/(n+4.0)*(0.5*np.median(r[:,:,0].mean(axis=1))+0.5*np.repeat(np.median(r[:,:,0].reshape(n,4,6).mean(axis=2),axis=0),6))','lc = current[:,0]*n/(n+0.75)*np.median((safe_ratio(ha[:,:,0],hf[:,:,0])-1.0).mean(axis=1))')])
