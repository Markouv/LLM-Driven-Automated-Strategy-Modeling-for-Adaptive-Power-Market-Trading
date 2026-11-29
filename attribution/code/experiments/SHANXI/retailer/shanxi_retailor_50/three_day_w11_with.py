"""Explicit week-11 WITH proposals; one authored change per case, no solver calls."""
from record_three_day_proposals import record

BRANCH = 'with_attribution'
WEEK = 11
LIMIT = '；仅有同一天24小时证据，不推断跨日稳定性；归因为固定背景的输入反事实而非可达收益，运行校准仍用此前7天。'

record(BRANCH, WEEK, 1,
    '001：日前价当日实际减预测均值65.10，四块为67.65、24.94、-39.91、207.70，价差方向错5小时；固定参考及现策略日前价贡献18245.91，负荷贡献4433.39；负荷比均值1.006且离散0.039，采用弱负荷中心和成对负荷/日前价扰动，并给日前价六小时中心部分修正，保留30%原预测锚点，避免将单日大晚间误差全量平移' + LIMIT,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.25*(.4*rm[None]+.6*rb[None]-1.)+.90*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.15*dm[None]+.30*db[None]+.95*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')

record(BRANCH, WEEK, 2,
    '002：负荷比1.0033、离散0.0280，负荷四块误差0.89、5.01、-1.22、-3.43，日均接近零但局部异号；现策略负荷贡献3118.55，高于日前价896.53，缺额6小时；将逐小时负荷中心改为40%小时和60%六小时的混合并把校准幅度0.50降至0.35、离散0.90增至1.00，降低单点中心依赖并保留双向量误差' + LIMIT,
    edits=[('    rm = np.median(r,axis=0)\n', '    rm = np.median(r,axis=0)\n    rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)\n'),
           ('1.+.50*(rm[None]-1.)+.90*(r-rm[None])', '1.+.35*(.4*rm[None]+.6*rb[None]-1.)+1.00*(r-rm[None])')])

record(BRANCH, WEEK, 3,
    '003：负荷实际减预测-29.78、比值0.8756，四个六小时块均为-23.40至-37.71；现策略负荷贡献5445.04且原参考29443.84，日前价误差较小；保留原联合负荷情景结构，把负荷中心幅度0.55提高到0.70并把六小时占比0.60提高到0.70，对当日一致负荷高估做更充分但仍收缩的校准' + LIMIT,
    edits=[('1.+.55*(.4*rm[None]+.6*rb[None]-1.)+.90*(r-rm[None])', '1.+.70*(.3*rm[None]+.7*rb[None]-1.)+.90*(r-rm[None])')])

record(BRANCH, WEEK, 4,
    '004：日前价日均残差-5.13但六小时块-6.35、113.80、-100.23、-27.75，方向错8小时，固定参考/现策略日前价贡献105167.09；负荷归一MAE仅0.0087，负荷负贡献不解释为过校准；由固定策略加入日前价小时/块收缩中心和较完整的历史中心化离散，25%原预测锚点，保留负荷与中长期价原输入' + LIMIT,
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.15*dm[None]+.25*db[None]+.95*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])''')

record(BRANCH, WEEK, 5,
    '005：负荷实际减预测20.33，四块均为正12.21至28.15，负荷比1.1684；当日缺额成本18529.58、缺额10小时，现策略负荷和日前价贡献11988.43、12243.43；现有日前价分块与成对扰动继续保留，只将负荷中心幅度0.60提高至0.75，针对一致负荷低估作部分加强；比值离散0.2528仍不支持全量补偿' + LIMIT,
    edits=[('1.+.60*(.4*rm[None]+.6*rb[None]-1.)+.85*(r-rm[None])', '1.+.75*(.4*rm[None]+.6*rb[None]-1.)+.85*(r-rm[None])')])

record(BRANCH, WEEK, 6,
    '006：负荷比0.9957但离散0.0415，负荷现策略贡献3946.79；当日价差方向无误，日前价贡献仅17.32；将负荷中心幅度0.25降至0.15、中心化离散1.00增至1.10，回应小均值与双向小时偏差，而非按中长期价负贡献判断校准方向；保留现有价格处理' + LIMIT,
    edits=[('1.+.25*(.35*rm[None]+.65*rb[None]-1.)+1.00*(r-rm[None])', '1.+.15*(.35*rm[None]+.65*rb[None]-1.)+1.10*(r-rm[None])')])

record(BRANCH, WEEK, 7,
    '007：负荷四块均低于预测12.16至17.87，支持继续现有负荷中心；现策略负荷贡献-738.96不独立证明过校准；日前价均值-0.57但块残差-5.37、13.93、-10.74、-0.10，方向错2小时且贡献922.84；仅将日前价中心化离散0.85增至1.00，容纳该日相反方向的局部误差' + LIMIT,
    edits=[('+.15*dm[None]+.35*db[None]+.85*(d-dm[None])', '+.15*dm[None]+.35*db[None]+1.00*(d-dm[None])')])

record(BRANCH, WEEK, 8,
    '008：负荷比0.9901、离散0.0329，前三块误差接近零而末块-8.83；现策略负荷贡献4330.30、日前价1020.99；将负荷中心幅度0.65降至0.45、离散0.85增至1.00，用更多小时不确定性和更少中心平移处理局部负荷误差；日前价四块正残差的原部分校准保持' + LIMIT,
    edits=[('1.+.65*(.25*rm[None]+.75*rb[None]-1.)+.85*(r-rm[None])', '1.+.45*(.25*rm[None]+.75*rb[None]-1.)+1.00*(r-rm[None])')])

record(BRANCH, WEEK, 9,
    '009：负荷比0.9906、离散0.0527，缺额和超额成本分别2149.24、2184.57；现策略负荷贡献4635.08而日前价180.05；保留负荷分块中心和价格模块，只将负荷中心化离散0.80提高至1.05，使情景覆盖该日双向数量偏差，不根据轻微日均偏差作强方向调整' + LIMIT,
    edits=[('+.80*(r-rm[None])', '+1.05*(r-rm[None])')])

record(BRANCH, WEEK, 10,
    '010：日前价实际减预测-11.40，四块均负-14.32、-17.07、-4.53、-9.67，方向错3小时；现策略日前价贡献3159.68、负荷2841.48；将日前价中心由0.20块中位数改为0.15小时加0.35块中位数，增强同日一致高估的部分修正，保留原离散与负荷模块' + LIMIT,
    edits=[('+.20*db[None]+.60*(d-dm[None])', '+.15*dm[None]+.35*db[None]+.60*(d-dm[None])')])

record(BRANCH, WEEK, 11,
    '011：负荷比1.0410且离散0.1586，负荷四块13.03、-4.90、-4.78、13.77与日前价68.26、-54.57、-52.28、35.78同块同号；缺额/超额成本13689.77/12530.80，负荷及日前价参考和现策略贡献18976.41/12240.57；从固定策略加入按历史日配对的量价扰动和收缩分块中心，保留25%原预测锚点，不用接近零的日前价日均掩盖局部变化' + LIMIT,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.35*(.4*rm[None]+.6*rb[None]-1.)+1.00*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.15*dm[None]+.20*db[None]+1.00*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])''')

record(BRANCH, WEEK, 12,
    '012：日前价四块实际减预测均为正20.57至31.72，负荷比1.0088且离散0.0146；现策略日前价贡献-7049.37与原参考977.61方向不同，这不是反转校准的证据；保留正向校准及两段报价结构，但给现有全历史情景加入15%原预测锚点，以反映仅一天反馈对中心及扰动的有限识别' + LIMIT,
    edits=[('return expected_two_price(current,upper,x,price_grid=np.array([0.,2000.]))', 'return expected_two_price(current,upper,np.concatenate([current[None],x]),np.r_[.15,np.full(len(hf),.85/len(hf))],price_grid=np.array([0.,2000.]))')])

record(BRANCH, WEEK, 13,
    '013：负荷日均残差1.06而块误差-1.50、1.18、5.14、-0.60，负荷比离散0.0416；现策略负荷贡献3060.06、日前价39.27，缺额成本2986.23；保持弱负荷中心和既有价格处理，只把负荷中心化离散1.00增至1.15，覆盖该日均值不能解释的局部负荷偏差' + LIMIT,
    edits=[('+1.00*(r-rm[None])', '+1.15*(r-rm[None])')])

record(BRANCH, WEEK, 14,
    '014：日前价六小时残差-28.72、4.05、-29.32、43.34，方向错6小时，日前价参考/现策略贡献34889.72；负荷四块均低估3.29至4.03、比值1.0202；从固定策略加入半幅平滑负荷中心和日前价部分分块中心及较完整离散，35%原预测锚点，主要回应日均-2.66掩盖的分时价差风险' + LIMIT,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.50*(.3*rm[None]+.7*rb[None]-1.)+.70*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.20*db[None]+.90*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(BRANCH, WEEK, 15,
    '015：负荷比1.0013、离散0.0351，四块小幅异号，现策略负荷贡献1021.45而日前价贡献-0.24；当日负偏离成本2700.00且有2小时超额，重点是局部数量不确定性；保留两段报价、20%原预测锚点及价格模块，将负荷中心化离散0.90提高至1.05，不扩大接近零的负荷中心' + LIMIT,
    edits=[('+.9*(r-hour_med[None])', '+1.05*(r-hour_med[None])')])

record(BRANCH, WEEK, 16,
    '016：负荷四块均低估12.78至18.75，现策略负荷负贡献-7884.94不支持据此撤销原负荷修正；日前价四块-3.12、-18.94、-4.41、10.60且方向错5小时，现策略日前价贡献1974.67；仅把日前价中心化离散0.60增至0.85，保留原负荷中心与报价结构以覆盖分时价差误判' + LIMIT,
    edits=[('+.35*db[None]+.60*(d-dm[None])', '+.35*db[None]+.85*(d-dm[None])')])

record(BRANCH, WEEK, 17,
    '017：日前价四块残差115.17、57.01、-60.92、-85.09，日均6.54掩盖相反方向且价差错7小时；现策略日前价贡献46122.66大于负荷13975.43和中长期价1543.64；将日前价中心由0.15块中位数增强为0.15小时加0.30块中位数，保留0.90中心化离散与原联合负荷情景，部分吸收局部价格水平误差' + LIMIT,
    edits=[('+.15*db[None]+.90*(d-dm[None])', '+.15*dm[None]+.30*db[None]+.90*(d-dm[None])')])

record(BRANCH, WEEK, 18,
    '018：日前价实际减预测-9.55且四块均负-6.39、-10.09、-21.00、-0.74，现策略日前价贡献3466.53；负荷误差块异号且现有加法情景已覆盖，负荷贡献4409.61；仅将日前价中心从0.20块中位数改为0.10小时加0.35块中位数，对当日一致价格高估做收缩增强，保留原数量扰动' + LIMIT,
    edits=[('+.20*db[None]+.60*(d-dm[None])', '+.10*dm[None]+.35*db[None]+.60*(d-dm[None])')])

record(BRANCH, WEEK, 19,
    '019：负荷实际减预测4.89，四块均为正3.79至7.29，缺额13小时且成本4399.84；现策略负荷贡献2513.27而日前价25.59；把加法负荷中心幅度0.35提高至0.55，继续使用小时/六小时混合及原离散，部分补偿当日一致负荷低估' + LIMIT,
    edits=[('+.35*(.4*lm[None]+.6*lb[None])+.75*(le-lm[None])', '+.55*(.4*lm[None]+.6*lb[None])+.75*(le-lm[None])')])

record(BRANCH, WEEK, 20,
    '020：负荷日均残差-1.08但四块-14.41、-4.77、11.40、3.46，负荷比离散0.1294；负荷现策略贡献9598.43且缺额成本11647.33，日前价贡献521.66；保留收缩分块中心与40%原预测锚点，把负荷中心化离散1.00增至1.15，针对同日双向局部偏差扩大情景覆盖' + LIMIT,
    edits=[('+1.00*(r-rm[None])', '+1.15*(r-rm[None])')])

record(BRANCH, WEEK, 21,
    '021：负荷四块均低估2.66至7.37且缺额13小时，日前价块残差-3.62、21.50、3.14、-37.28，价差方向错5小时；参考及现策略贡献负荷2219.09、日前价4547.47、中长期价192.85；从固定策略加入负荷半幅中心和配对价差残差，价差残差同时扣除当日一致正向的中长期价误差，40%原预测锚点以限制单日证据下的调整' + LIMIT,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = (ha[:,:,2]-hf[:,:,2])-(ha[:,:,1]-hf[:,:,1])
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.50*(.3*rm[None]+.7*rb[None]-1.)+.90*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None]+.75*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])''')

record(BRANCH, WEEK, 22,
    '022：负荷比1.0545、离散0.1863，四块误差-13.33、7.70、15.92、11.36，缺额成本12653.69；现策略负荷贡献6155.55高于日前价1151.27，日前价四块均负且原有中心修正予以保留；仅把负荷中心化离散1.00提高至1.15，覆盖异号且幅度较大的数量误差，不把日均低估全量加到各小时' + LIMIT,
    edits=[('+1.00*(r-rm[None])', '+1.15*(r-rm[None])')])

record(BRANCH, WEEK, 23,
    '023：日前价块残差-35.28、9.31、41.82、23.73，价差方向错7小时；现策略日前价贡献15393.95，大于负荷3195.66；将日前价块中心系数0.20提高至0.35并保持0.15小时中心和0.90离散，部分识别首块与后段不同的偏差，不采用全日统一平移' + LIMIT,
    edits=[('+.15*dm[None]+.20*db[None]+.90*(d-dm[None])', '+.15*dm[None]+.35*db[None]+.90*(d-dm[None])')])

record(BRANCH, WEEK, 24,
    '024：负荷四块均高估11.03至14.90，现策略负荷贡献仅456.01；日前价归一MAE0.4838，首块残差39.95而其余-10.58、-48.54、-38.86，现策略日前价贡献17460.54；保留两段报价与既有日前价离散，将日前价中心内部权重从30%小时/70%块改为15%小时/85%块，在相同0.55收缩幅度下更集中使用分块证据' + LIMIT,
    edits=[('+.55*(.3*dm+.7*db)[None]+1.00*(d-dm[None])', '+.55*(.15*dm+.85*db)[None]+1.00*(d-dm[None])')])

record(BRANCH, WEEK, 25,
    '025：负荷四块均低估15.38至18.15，比值1.0936且离散仅0.0085，现策略负荷贡献1433.50；日前价负贡献-536.26不解释为过校准；保留两段报价及负荷0.95中心幅度，将负荷中心的小时/块/全窗权重由0.15/0.35/0.50改为0.10/0.25/0.65，利用该日接近统一的比例误差减少小时中心波动' + LIMIT,
    edits=[('(.15*rm+.35*rb+.50*np.median(r))[None]', '(.10*rm+.25*rb+.65*np.median(r))[None]')])

record(BRANCH, WEEK, 26,
    '026：负荷日均残差2.16而四块13.67、-5.73、0.88、-0.18，负荷比离散0.1607；现策略负荷/日前价贡献5547.08/3688.72，缺额和超额均出现；将负荷中心幅度0.85收缩至0.65、中心化离散1.00增至1.10，保留既有价差残差模块，用较弱位置假设和更充分扰动描述该日负荷误差' + LIMIT,
    edits=[('.15+.85*(.35*rm+.65*rb)[None]+1.00*(r-rm[None])', '.35+.65*(.35*rm+.65*rb)[None]+1.10*(r-rm[None])')])

record(BRANCH, WEEK, 27,
    '027：负荷比0.9962、离散0.0383，块残差-1.41、2.38、0.06、-5.45，缺额8小时；现策略负荷贡献4404.06而日前价175.67；保留原负荷分块中心及价格原输入，仅将负荷中心化离散0.90提高至1.05，针对小日均掩盖的局部数量偏差扩展情景' + LIMIT,
    edits=[('+.90*(r-rm[None])', '+1.05*(r-rm[None])')])

record(BRANCH, WEEK, 28,
    '028：日前价块残差4.53、-5.66、-2.16、25.01，中长期价四块均低估1.29至2.89；现策略日前价和负荷贡献2405.04/2319.92、中长期价139.74；原策略始终封顶报价，将内部日前价残差改为日前价残差减中长期价残差，使原部分中心与扰动直接描述决定结算成本的价差误差，保留负荷模块和上限' + LIMIT,
    edits=[('d = ha[:,:,2]-hf[:,:,2]', 'd = (ha[:,:,2]-hf[:,:,2])-(ha[:,:,1]-hf[:,:,1])')])

record(BRANCH, WEEK, 29,
    '029：负荷比1.0059、离散0.0357，块残差-2.97、0.88、4.70、1.06；固定参考/现策略负荷贡献3028.27而日前价6.47，缺额/超额成本2361.23/1728.34；由固定策略加入弱平滑负荷中心及完整中心化负荷离散，保留35%原预测锚点和原价格，避免将近零日均误差视为无数量风险' + LIMIT,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.25*(.4*rm[None]+.6*rb[None]-1.)+1.00*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(BRANCH, WEEK, 30,
    '030：负荷四块实际减预测6.78、4.43、2.24、0.04，缺额10小时；日前价前三块为负而末块16.06，方向错2小时；固定参考及现策略贡献负荷2912.06、日前价1597.60；由固定策略加入0.55幅度负荷平滑中心和配对量价扰动、弱日前价分块中心，35%原预测锚点以部分处理一致负荷低估及分时价差误差' + LIMIT,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.55*(.3*rm[None]+.7*rb[None]-1.)+.85*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.20*db[None]+.65*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(BRANCH, WEEK, 31,
    '031：负荷块残差-5.03、-1.29、-1.74、2.43，缺额/超额成本1936.17/1757.53；日前价块残差-18.57、19.44、16.32、-3.09，现策略和原参考负荷/日前价贡献3064.62/1526.17；由固定策略加入弱负荷中心及成对量价扰动，价格用0.20分块中心和0.65中心化离散，45%原预测锚点应对仅单日且方向混合的证据' + LIMIT,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
e = ha[:,:,1:]-hf[:,:,1:]
em = np.median(e,axis=0)
eb = np.repeat(np.median(e.reshape(len(hf),4,6,2),axis=(0,2)),6,axis=0)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.30*(.35*rm[None]+.65*rb[None]-1.)+.95*(r-rm[None]),0.)
x[:,:,1:] = np.maximum(current[None,:,1:]+.20*eb[None]+.65*(e-em[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])''')

record(BRANCH, WEEK, 32,
    '032：日前价四块残差-39.50、16.31、19.13、-33.98，方向错6小时且现策略日前价贡献14288.20；负荷比0.9824、离散0.0043且现贡献390.61；保持原负荷修正与价差扰动，把价差中心由0.25块中位数改为0.15小时加0.35块中位数，增强对不同六小时方向的部分校准' + LIMIT,
    edits=[('+.25*sb[None]+.90*(se-sm[None])', '+.15*sm[None]+.35*sb[None]+.90*(se-sm[None])')])

record(BRANCH, WEEK, 33,
    '033：负荷块残差均为负-3.71、-0.91、-0.80、-4.13，继续支持原负荷中心方向，但负荷比离散0.0268且当日仍有6小时缺额；现策略负荷贡献1736.79高于日前价619.98；保留0.70负荷中心及价格模块，把负荷中心化离散0.90提高至1.00以覆盖同日小时波动' + LIMIT,
    edits=[('+.90*(r-rm[None])', '+1.00*(r-rm[None])')])

record(BRANCH, WEEK, 34,
    '034：日前价当日实际减预测19.23，四块均为正13.16至22.71；现策略日前价贡献1171.80与负荷1086.62同量级，中长期价48.68；保留两段报价和负荷模块，将日前价混合中心幅度0.35提高至0.50，针对同日一致低估作部分增强，保持原中心化离散1.00与25%锚点' + LIMIT,
    edits=[('+.35*(.35*dm+.65*db)[None]+1.00*(e[:,:,1]-dm[None])', '+.50*(.35*dm+.65*db)[None]+1.00*(e[:,:,1]-dm[None])')])

record(BRANCH, WEEK, 35,
    '035：负荷比1.0078、离散0.0416，四块残差0.51、0.44、5.37、-1.17，缺额12小时；固定参考和现策略负荷贡献2331.41而日前价13.40；由固定策略加入0.30幅度的混合负荷中心及1.05中心化离散、40%原预测锚点，重点覆盖局部负荷误差，价格沿用原输入' + LIMIT,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.30*(.4*rm[None]+.6*rb[None]-1.)+1.05*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])''')

record(BRANCH, WEEK, 36,
    '036：负荷四块残差-0.18、4.01、0.35、8.99，比值1.0177；现策略负荷贡献476.15，负偏离成本6037.96，价格贡献接近零且不能由其负值判为过校准；保留两段报价、价格模型和15%锚点，仅把负荷混合中心幅度0.80小幅提高到0.90，以部分响应主要集中在末块的负荷低估' + LIMIT,
    edits=[('.20+.80*(.35*rm+.65*rb)[None]+.90*(r-rm[None])', '.10+.90*(.35*rm+.65*rb)[None]+.90*(r-rm[None])')])

record(BRANCH, WEEK, 37,
    '037：日前价归一MAE0.5108且方向错9小时，参考/现策略日前价贡献115632.62，价差成本141399.39；日均残差-6.33掩盖块残差12.57、-52.29、14.32、0.10；从固定策略加入弱中心、完整日前价离散及成对负荷扰动，并启用0/2000两段报价由内部模型权衡成交与原偏差成本，保留25%原预测锚点，单日证据不足以认定任何固定降价方向' + LIMIT,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.25*(.35*rm[None]+.65*rb[None]-1.)+.90*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.10*dm[None]+.15*db[None]+1.00*(d-dm[None]),0.)
return expected_two_price(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))],price_grid=np.array([0.,2000.]))''')

record(BRANCH, WEEK, 38,
    '038：日前价块残差-14.32、30.55、2.55、20.67，价差方向错6小时；现策略日前价贡献8222.93远大于负荷659.01，负荷日均残差接近零；保留原两段报价及日前价分块中心，仅把日前价中心化离散0.90提高到1.05，回应该日不同块方向与小时不确定性' + LIMIT,
    edits=[('+.45*(.15*dm+.85*db)[None]+.90*(d-dm[None])', '+.45*(.15*dm+.85*db)[None]+1.05*(d-dm[None])')])

record(BRANCH, WEEK, 39,
    '039：负荷归一MAE0.0049且比值离散0.0065，现策略负荷贡献648.68；日前价块残差-12.13、-3.90、-8.33、8.45，方向错2小时、现贡献836.00，而原策略仅包含负荷扰动；在既有历史日情景中加入0.20分块日前价中心及0.55中心化离散，保留60%原预测锚点，作有限价格风险补充' + LIMIT,
    edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.60,np.full(len(hf),.40/len(hf))])',
            '    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.20*db[None]+.55*(d-dm[None]),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.60,np.full(len(hf),.40/len(hf))])')])

record(BRANCH, WEEK, 40,
    '040：负荷比0.9940、离散0.0381，前两块残差-3.00、-4.26而后两块0.78、1.64；现策略负荷贡献880.57、两项价格贡献均接近零；保留两段报价和1.05负荷中心化离散，把负荷中心由0.20小时加0.50块降为0.15小时加0.35块并增大中性常数至0.50，降低小日均和异号分块下的位置假设' + LIMIT,
    edits=[('.30+.20*rm[None]+.50*rb[None]+1.05*(r-rm[None])', '.50+.15*rm[None]+.35*rb[None]+1.05*(r-rm[None])')])

record(BRANCH, WEEK, 41,
    '041：负荷比0.9303且同日离散0.0038，四块实际减预测均为负-13.07至-16.07；超额6小时、成本4267.45，现策略负荷贡献5767.03而两项价格贡献约41；保留两段报价、价格处理及30%原预测锚点，将负荷混合中心幅度0.65提高到0.85，针对同日一致负荷高估作更充分的部分修正' + LIMIT,
    edits=[('.35+.65*(.35*rm+.65*rb)[None]+1.10*(r-rm[None])', '.15+.85*(.35*rm+.65*rb)[None]+1.10*(r-rm[None])')])

record(BRANCH, WEEK, 42,
    '042：日前价前三块残差-10.42、-3.47、-16.49而末块22.46，日均仅-1.98；现策略日前价贡献3775.46大于负荷967.84；保留现有两段报价、中心与锚点，仅将日前价中心化离散0.90提高到1.05，覆盖该日不同块相反方向的价差不确定性' + LIMIT,
    edits=[('+.50*(.2*dm+.8*db)[None]+.90*(d-dm[None])', '+.50*(.2*dm+.8*db)[None]+1.05*(d-dm[None])')])

record(BRANCH, WEEK, 43,
    '043：中长期价四块均低估0.86至5.03，当日均值2.50且现策略贡献743.04；日前价四块均低估20.06至35.13，其现策略负贡献-2614.95不作为逆转校准依据；保持日前价与负荷模块，将中长期价中心从0.45块中位数改为0.15小时加0.45块中位数、中心化离散0.35提高至0.50，部分处理该日局部中长期价误差' + LIMIT,
    edits=[('+.45*lb[None]+.35*(le-lm[None])', '+.15*lm[None]+.45*lb[None]+.50*(le-lm[None])')])

record(BRANCH, WEEK, 44,
    '044：负荷四块均高估12.62至24.37，现策略负荷贡献-128.79不独立证明过校准，故保留原负荷修正；日前价块残差-10.00、-11.69、12.48、-3.29，现策略日前价贡献1814.38且方向错2小时；仅将日前价中心化离散0.65提高到0.85以覆盖局部反向价格误差' + LIMIT,
    edits=[('+.25*db[None]+.65*(d-dm[None])', '+.25*db[None]+.85*(d-dm[None])')])

record(BRANCH, WEEK, 45,
    '045：日前价实际减预测-59.51、块残差-56.92、23.46、-129.18、-75.41，方向错12小时；现策略日前价贡献113155.51且价差成本164039.86，中长期价高货币敏感性9377.70不等于其大幅平均偏差；将日前价中心从0.30块增强为0.15小时加0.40块、离散0.85增至1.00，并启用0/2000两段报价让既有成本模型权衡成交和偏差，保持负荷模块及30%锚点' + LIMIT,
    edits=[('+.30*db[None]+.85*(d-dm[None])', '+.15*dm[None]+.40*db[None]+1.00*(d-dm[None])'),
           ('return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])', 'return expected_two_price(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))],price_grid=np.array([0.,2000.]))')])

record(BRANCH, WEEK, 46,
    '046：日前价四块残差0.58、15.97、-101.79、-52.56，日均-34.45且方向错8小时；现策略日前价贡献18673.21高于负荷2157.39；将日前价中心从0.20小时加0.20块改为0.10小时加0.40块，保持0.90离散及35%锚点，用更多分块池化部分处理后半日较大的同向误差，不作全时段同幅平移' + LIMIT,
    edits=[('+.20*dm[None]+.20*db[None]+.90*(d-dm[None])', '+.10*dm[None]+.40*db[None]+.90*(d-dm[None])')])

record(BRANCH, WEEK, 47,
    '047：负荷四块均高估3.28至27.61但比值离散0.1276，当日仍有8小时缺额、成本8843.01；现策略负荷贡献2853.41，日前价负贡献-247.59不作为过校准证据；保留混合加法/比例负荷中心与价格模块，仅将负荷中心化离散1.05提高到1.20，覆盖大均值修正以外的小时数量偏差' + LIMIT,
    edits=[('+1.05*(load_error-load_med[None])', '+1.20*(load_error-load_med[None])')])

record(BRANCH, WEEK, 48,
    '048：负荷日均残差-0.35但四块1.05、5.91、-4.66、-3.72，负荷比离散0.0537；现策略负荷贡献3033.12高于中长期价409.82和日前价408.63；保留三小时块中心及35%原预测锚点，只将负荷中心化离散0.95增至1.10，重点处理小均值掩盖的正负小时偏差' + LIMIT,
    edits=[('+.95*(r-rm[None])', '+1.10*(r-rm[None])')])

record(BRANCH, WEEK, 49,
    '049：负荷块残差0.82、-13.82、-17.28、10.62，比值离散0.1498，现策略负荷贡献6462.70远大于两项价格贡献57.74/102.70；缺额及负偏离成本5253.15/15539.19；保留70%成对历史情景，把原两项纯价格压力各15%降为各5%，加入各10%的负荷20%/80%分位压力且价格用当前预测，避免所有附加压力都把负荷固定在中位数' + LIMIT,
    edits=[('    outcomes = np.concatenate([x,low[None],high[None]])\n    weights = np.r_[np.full(len(hf),.70/len(hf)),.15,.15]',
            '    load_low = current.copy()\n    load_high = current.copy()\n    load_low[:,0] = np.quantile(x[:,:,0],.20,axis=0)\n    load_high[:,0] = np.quantile(x[:,:,0],.80,axis=0)\n    outcomes = np.concatenate([x,low[None],high[None],load_low[None],load_high[None]])\n    weights = np.r_[np.full(len(hf),.70/len(hf)),.05,.05,.10,.10]')])

record(BRANCH, WEEK, 50,
    '050：日前价四块残差10.24、5.21、9.34、-11.12，价差方向错4小时；现策略日前价贡献4485.09大于负荷1465.84，不能把与原参考贡献的差别解释为部署后悔；保留既有两段报价及日前价混合中心，将日前价中心化离散1.00小幅提高至1.10，响应当日相反方向的局部价格不确定性' + LIMIT,
    edits=[('+1.00*(e-np.median(e,axis=0)[None])', '+1.10*(e-np.median(e,axis=0)[None])')])
