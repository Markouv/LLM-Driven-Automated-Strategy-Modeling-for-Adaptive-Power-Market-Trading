"""Kov: explicit week-41 WITH proposals, each based only on its allowed packet."""
from record_three_day_proposals import record

BRANCH = 'with_attribution'
WEEK = 41
NOTE = ('；作者证据仅为1天，不能推断跨日持续。归因为固定模型货币反事实，'
        '当前策略敏感性固定此前7天校准与事实申报上限，不是可达后悔值；'
        '运行期仍只用求解日前7天，未调用优化器、回测或读取留后结果。')

record(BRANCH, WEEK, 1,
    '001负荷残差离散小，收窄已有情景扰动；负荷预测高11.35MW，实际/预测0.9437、比值标准差0.00365，四块均高估；固定模型负荷贡献60986元，实际超额成本2860元。保留0.95块中位校准与价格部分，把负荷中心化扰动系数0.25降至0.15；当前负荷敏感性-3478元本身不说明过度校准' + NOTE,
    edits=[('+.25*np.clip(r-rm[None],-.30,.30)', '+.15*np.clip(r-rm[None],-.30,.30)')])

record(BRANCH, WEEK, 2,
    '002温和增加负荷块偏差修正；负荷预测低13.41MW，四块实际减预测为5.13至20.60MW，比值标准差0.211，实际短缺成本12562元；固定模型负荷贡献32164元、当前敏感性14924元。把负荷块中心系数0.25增至0.40，保留0.85中心化扰动和45%原预测权重，避免用一天均值抹去大幅小时波动' + NOTE,
    edits=[('1.+.25*(rb[None]-1.)', '1.+.40*(rb[None]-1.)')])

record(BRANCH, WEEK, 3,
    '003小幅增强日前价格中心校准；日前价格预测高44.20元，四块实际减预测均在-46.85至-41.84元，价差方向错3小时；日前价格固定贡献7121元、当前敏感性7194元，负荷MAE仅1.20MW。将已有日前混合中位中心系数0.75增至0.85，保留情景扰动、负荷和40%原预测权重' + NOTE,
    edits=[('+.75*(.50*dm[None]+.50*db[None])', '+.85*(.50*dm[None]+.50*db[None])')])

record(BRANCH, WEEK, 4,
    '004由固定策略加入收缩负荷情景；负荷预测高2.72MW，四块残差均负但MAE4.07MW，实际超额成本22553元；固定模型负荷贡献21982元，显著大于日前2477元。以25%逐小时和75%六小时中位比值形成0.60中心修正、0.45中心化扰动，保留45%原预测情景；价格维持输入值' + NOTE,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.60*(.25*rm[None]+.75*rb[None]-1.)+.45*np.clip(r-rm[None],-.12,.12),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])''')

record(BRANCH, WEEK, 5,
    '005增加负荷校准中的小时信息；负荷MAE35.29MW、比值标准差0.240，六小时实际减预测从+5.28变至-42.99MW，实际超额成本102094元；固定模型负荷贡献188356元、当前敏感性96025元。把原纯块负荷中心改成35%小时中位和65%块中位，保留0.65收缩系数、0.90扰动及原价格联合情景，谨慎保留块内差异' + NOTE,
    edits=[('.65*(rb[None]-1.)', '.65*(.35*rm[None]+.65*rb[None]-1.)')])

record(BRANCH, WEEK, 6,
    '006围绕分块价格残差构造联合日情景；负荷MAE0.93MW，而日前价格MAE98.38元，四块实际减预测为96.80、-61.29、-36.54、83.26元，方向错4小时；固定日前贡献19294元。由固定策略加入0.50收缩的30%小时及70%块中位中心，叠加0.75限幅日残差，并保留50%原预测，避免以日均20.56元替代相反的时段误差' + NOTE,
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.50*(.30*dm[None]+.70*db[None])+.75*np.clip(d-dm[None],-260.,260.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])''')

record(BRANCH, WEEK, 7,
    '007针对当天一致负荷低估加入温和块校准；负荷预测低12.35MW，四块实际减预测11.98至13.18MW，比值1.0695、标准差0.00829，实际短缺成本6446元且超额为零；固定负荷贡献7520元。由固定策略加入0.75块中位中心及0.20限幅扰动，保留40%原预测情景；一天不足以将该偏差视作长期水平' + NOTE,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.75*(rb[None]-1.)+.20*np.clip(r-rm[None],-.15,.15),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])''')

record(BRANCH, WEEK, 8,
    '008稍增加负荷中心的小时分辨率；负荷预测高18.24MW、比值标准差0.0331，四块实际减预测-14.39至-21.37MW，实际超额成本5491元；固定负荷贡献86770元。保留现有全幅负荷中心和价格校准，仅将负荷中心小时/块权重由5/95改为20/80；当前负荷-1679元及日前-820元敏感性不作为过校准证明' + NOTE,
    edits=[('.05*rm[None]+.95*rb[None]', '.20*rm[None]+.80*rb[None]')])

record(BRANCH, WEEK, 9,
    '009以负荷残差情景为主而仅轻微修正中心；负荷预测均偏0.48MW但MAE3.28MW，四块实际减预测有正有负，实际超额成本9216元；固定负荷贡献9832元，两类价格贡献均零且价差方向全对。由固定策略加入0.30块中位中心及0.65限幅中心化负荷残差，50%权重保留原预测，不据小均偏实施强单向位移' + NOTE,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.30*(rb[None]-1.)+.65*np.clip(r-rm[None],-.10,.10),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])''')

record(BRANCH, WEEK, 10,
    '010在日前价格块中心中引入少量小时中位；日前价格预测高30.80元、标准差24.89元，四块实际减预测从-9.48至-43.59元，方向错3小时；固定日前贡献7101元、当前敏感性4024元，实际负荷短缺/超额成本1223/1361元。将0.85纯块价格中心改成25%小时及75%块中位，保留0.35扰动、负荷和50%原预测权重' + NOTE,
    edits=[('+.85*db[None]+.35*(d-dm[None])', '+.85*(.25*dm[None]+.75*db[None])+.35*(d-dm[None])')])

record(BRANCH, WEEK, 11,
    '011保留残差宽度并提高负荷中心小时权重；负荷预测高14.38MW、MAE22.15MW，四块实际减预测-1.84至-29.11MW；固定负荷贡献51412元、当前敏感性3144元，实际短缺/超额成本340/260元。把负荷中心小时/块权重25/75改成40/60，维持0.75收缩、0.95扰动与价格部分，避免仅加大整体向下校准' + NOTE,
    edits=[('.25*rm[None]+.75*rb[None]', '.40*rm[None]+.60*rb[None]')])

record(BRANCH, WEEK, 12,
    '012由固定策略加入以前述日为单位的负荷及日前联合残差；日前预测高59.25元、MAE114.27元，四块残差全负且第三块-113.19元，价差方向错8小时；日前固定贡献64793元，负荷15560元，负荷比值标准差0.189。日前中心使用0.60收缩的35%小时/65%块中位及0.85限幅扰动，负荷使用较弱0.35块中心和0.70扰动，保留40%原预测权重' + NOTE,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.35*(rb[None]-1.)+.70*np.clip(r-rm[None],-.30,.30),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.60*(.35*dm[None]+.65*db[None])+.85*np.clip(d-dm[None],-300.,300.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])''')

record(BRANCH, WEEK, 13,
    '013以分块日前修正为主并加入小幅负荷校准；日前MAE106.31元，四块实际减预测-130.92、18.37、-19.83、-195.03元，方向错6小时，日前固定贡献35937元；负荷预测高1.39MW、比值标准差0.00580，超额成本9642元。采用0.55收缩的20%小时/80%块价格中心和0.85限幅扰动，负荷0.65块中心与0.20扰动，保留45%原预测以限制一天信息影响' + NOTE,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.65*(rb[None]-1.)+.20*np.clip(r-rm[None],-.08,.08),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.55*(.20*dm[None]+.80*db[None])+.85*np.clip(d-dm[None],-350.,350.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])''')

record(BRANCH, WEEK, 14,
    '014在负荷中心中保留更多小时差异；负荷预测低5.08MW，但短缺/超额成本同时为3196/14624元、对应13/4小时，六小时实际减预测0.59至10.68MW；固定负荷贡献18810元、当前敏感性15936元。将负荷小时/块中心由30/70改成50/50，保留0.90幅度、0.65扰动和现有价格校准，不以日均低估统一扩大申报' + NOTE,
    edits=[('.30*rm[None]+.70*rb[None]', '.50*rm[None]+.50*rb[None]')])

record(BRANCH, WEEK, 15,
    '015收缩负荷中心化扰动并保留两段报价机制；负荷均偏-0.12MW、MAE4.19MW，比值标准差0.0282，实际超额4833元、负偏差1442元；固定负荷贡献16056元、两类价格贡献零，当前负荷敏感性5442元。将负荷扰动系数0.90减至0.70，其余负荷中心、价格校准和0/2000两段价格集合均保留，不从这一天价格贡献推断长期无用' + NOTE,
    edits=[('+.90*np.clip(r-hour_med[None],-.35,.35)', '+.70*np.clip(r-hour_med[None],-.35,.35)')])

record(BRANCH, WEEK, 16,
    '016轻微细化负荷小时校准；负荷MAE4.42MW、均偏-1.17MW，分块实际减预测-1.01至4.11MW，实际短缺1593元、超额429元；负荷固定贡献3437元、当前敏感性3238元，价差方向全对。将0.50纯块负荷中心改成25%小时/75%块混合，保留0.60扰动及现有日前部分；日前固定贡献-95元不被解释为过校准' + NOTE,
    edits=[('.50*(rb[None]-1.)', '.50*(.25*rm[None]+.75*rb[None]-1.)')])

record(BRANCH, WEEK, 17,
    '017小幅增加日前块中心校准；日前预测高20.75元，四块实际减预测均负且在-26.51至-15.80元，价差方向错3小时；日前固定贡献12585元、当前敏感性9714元，负荷MAE仅0.72MW。把日前块中心系数0.45增至0.60，继续保留70%原预测权重和0.50扰动，负荷代码不作扩张' + NOTE,
    edits=[('+.45*db[None]+.50*np.clip(d-dm[None],-100.,100.)', '+.60*db[None]+.50*np.clip(d-dm[None],-100.,100.)')])

record(BRANCH, WEEK, 18,
    '018为噪声较大的负荷增加小时中心；负荷预测高15.52MW、MAE33.16MW，六小时实际减预测-2.21至-42.16MW，比值标准差0.187；固定负荷贡献67740元、当前敏感性8477元，实际短缺5016元大于超额491元。把0.50纯块负荷中心改为40%小时/60%块，保留0.80扰动及50%原预测权重，不依据日均高估再加整体向下位移' + NOTE,
    edits=[('.50*(rb[None]-1.)', '.50*(.40*rm[None]+.60*rb[None]-1.)')])

record(BRANCH, WEEK, 19,
    '019在已有负荷情景上加入配对日前残差；日前MAE121.89元、标准差167.84元，方向错7小时，固定日前贡献73217元、当前敏感性71772元；此前代码只校准负荷。保留负荷与原权重，新增0.45收缩的25%小时/75%块价格中位中心及0.90限幅350元的中心化残差，逐历史日与负荷情景配对，不把28.63元日均偏差当作全部价格误差' + NOTE,
    edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])',
            '    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.45*(.25*dm[None]+.75*db[None])+.90*np.clip(d-dm[None],-350.,350.),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])')])

record(BRANCH, WEEK, 20,
    '020减少系统性负荷位移并保留宽残差；负荷均偏1.63MW远小于MAE16.50MW，比值标准差0.115，四块实际减预测-0.85、0.41、0.76、-6.84MW；固定负荷贡献48143元、当前敏感性4360元，实际短缺/超额7050/1996元。把负荷块中心系数0.75收缩到0.55，保留1.00非对称限幅残差和价格部分，让本案修正更侧重分散误差而非小日均偏移' + NOTE,
    edits=[('.75*(rb[None]-1.)', '.55*(rb[None]-1.)')])

record(BRANCH, WEEK, 21,
    '021扩大日前中心化残差的表示范围；日前均偏4.70元但MAE104.76元、标准差150.87元，四块残差有正有负且价差方向错7小时；固定日前贡献36240元、当前敏感性30065元。把此前0.25倍且限幅90元的价格残差改成0.55倍且限幅240元，保留0.55块中心、负荷和65%原预测权重，用有限宽度表达离散误差而非加大均值偏移' + NOTE,
    edits=[('+.25*np.clip(d-dm[None],-90.,90.)', '+.55*np.clip(d-dm[None],-240.,240.)')])

record(BRANCH, WEEK, 22,
    '022用加性负荷及价格残差建立联合情景；负荷均偏-1.80MW、MAE20.89MW、比值标准差0.318，日前均偏-4.55元但MAE143.02元，分块残差正负交替；固定贡献负荷76411元、日前70056元，实际超额68930元。由固定策略加入0.45收缩负荷中心和0.80限幅90MW残差，避免高比值直接外推；日前采用0.50混合中心及0.80限幅450元残差，保留40%原预测、按同一历史日配对' + NOTE,
    body='''le = ha[:,:,0]-hf[:,:,0]
lm = np.median(le,axis=0)
lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.45*(.30*lm[None]+.70*lb[None])+.80*np.clip(le-lm[None],-90.,90.),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.50*(.25*dm[None]+.75*db[None])+.80*np.clip(d-dm[None],-450.,450.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])''')

record(BRANCH, WEEK, 23,
    '023增加负荷小时中心占比，保留已有价差情景与两段报价；负荷MAE19.84MW，四块实际减预测3.87、-6.71、3.51、-18.77MW，实际超额54425元集中3小时；固定负荷贡献93138元、当前敏感性37305元。负荷中心系数由0.65块加0.20小时改成0.50块加0.35小时，保持总中心强度0.85和0.80残差，针对混合符号而不整体下调每小时负荷' + NOTE,
    edits=[('+.65*lb[None]+.20*lm[None]', '+.50*lb[None]+.35*lm[None]')])

record(BRANCH, WEEK, 24,
    '024温和加大日前价格块校准；日前预测高24.98元，四块实际减预测-14.56至-41.19元，价差方向错2小时；固定日前贡献6744元、当前敏感性6649元，而负荷当前敏感性881元、超额成本零。将日前块中心系数0.65增至0.80，保留0.35价格扰动、现有负荷及中长期校准和35%原预测权重' + NOTE,
    edits=[('+.65*db[None]+.35*(d-dm[None])', '+.80*db[None]+.35*(d-dm[None])')])

record(BRANCH, WEEK, 25,
    '025在负荷加性中心中增加小时信息；负荷预测低4.05MW但MAE19.44MW，分块实际减预测13.93、-6.68、-1.82、10.75MW，短缺/超额成本6584/1291元；固定负荷贡献33192元、当前敏感性11624元。将0.55收缩中心的小时/块权重由30/70改为45/55，保留0.85残差及价格部分，兼顾日内反向误差' + NOTE,
    edits=[('.30*lm[None]+.70*lb[None]', '.45*lm[None]+.55*lb[None]')])

record(BRANCH, WEEK, 26,
    '026保留一致负荷偏移并减小附加扰动；负荷预测高11.42MW、标准差1.30MW，四块实际减预测-10.75至-12.08MW；固定负荷贡献61581元，实际超额2387元、负偏差103元。将已有加性负荷中心化扰动系数0.25降至0.15，保留全幅混合中位中心与两段报价；当前负荷敏感性-2855元不作为过度校准证据' + NOTE,
    edits=[('+.25*(le-lm[None])', '+.15*(le-lm[None])')])

record(BRANCH, WEEK, 27,
    '027由固定策略加入以日前为主的联合情景；日前预测高54.50元、MAE95.94元，四块实际减预测均负且-26.79至-104.31元，方向错6小时；固定日前贡献58818元。负荷均偏-0.11MW但固定贡献15250元、超额成本14448元，故仅用0.25块负荷中心与0.45残差；日前用0.65混合中心及0.80限幅250元残差，保留40%原预测权重' + NOTE,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.25*(rb[None]-1.)+.45*np.clip(r-rm[None],-.10,.10),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.65*(.30*dm[None]+.70*db[None])+.80*np.clip(d-dm[None],-250.,250.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])''')

record(BRANCH, WEEK, 28,
    '028小幅增强已有价差残差块中心；日前MAE101.36元，四块实际减预测-19.74、1.76、71.24、70.30元，方向错4小时；固定日前贡献27115元、当前敏感性24803元。将价差残差块中心系数0.60增至0.75，保留0.90扰动及45%原预测；负荷预测高4.84MW但当前负荷敏感性-1236元不足以证明其已过度校准，负荷代码维持' + NOTE,
    edits=[('+.60*db[None]+.90*(d-dm[None])', '+.75*db[None]+.90*(d-dm[None])')])

record(BRANCH, WEEK, 29,
    '029细化日前中心而保留两段报价与残差宽度；日前MAE86.26元，四块实际减预测19.20、-106.91、-35.23、9.25元，方向错6小时；固定日前贡献46839元、当前敏感性15331元。将0.85纯块价格中心改成25%小时/75%块中位，保留1.05日残差、30%原预测和原负荷；当前负荷-801元敏感性不作为反转负荷校准的理由' + NOTE,
    edits=[('+.85*db[None]+1.05*(d-dm[None])', '+.85*(.25*dm[None]+.75*db[None])+1.05*(d-dm[None])')])

record(BRANCH, WEEK, 30,
    '030小幅增强日前价格收缩中心；日前预测高35.81元、MAE43.45元，四块实际减预测均负且-11.63至-47.67元，方向错4小时；固定日前贡献8815元、当前敏感性4145元。负荷均偏仅0.18MW且MAE12.89MW，保留其分散情景；日前混合中心系数0.45增至0.60，保留0.95残差与50%原预测' + NOTE,
    edits=[('+.45*(.20*dm[None]+.80*db[None])', '+.60*(.20*dm[None]+.80*db[None])')])

record(BRANCH, WEEK, 31,
    '031由固定策略加入保守的负荷和日前联合情景；日前MAE107.63元、标准差143.54元，四块实际减预测89.21、77.11、-45.12、-18.39元，固定日前贡献11824元但方向仅错1小时；负荷均偏0.07MW、固定贡献8147元。采用0.40收缩混合价格中心与0.65限幅300元残差，负荷0.25块中心与0.50限幅扰动，并保留55%原预测，避免强日均位移' + NOTE,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.25*(rb[None]-1.)+.50*np.clip(r-rm[None],-.12,.12),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.40*(.25*dm[None]+.75*db[None])+.65*np.clip(d-dm[None],-300.,300.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.55,np.full(len(hf),.45/len(hf))])''')

record(BRANCH, WEEK, 32,
    '032由固定策略加入中等收缩的负荷校准；负荷预测低3.98MW，四块实际减预测2.43至5.14MW，比值1.0216、标准差0.0253，短缺/超额成本2303/2189元；固定负荷贡献4980元高于日前1053元。采用0.65收缩的20%小时/80%块中位比值中心、0.35限幅扰动和45%原预测权重，仍容纳少数负荷反向误差' + NOTE,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.65*(.20*rm[None]+.80*rb[None]-1.)+.35*np.clip(r-rm[None],-.10,.10),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])''')

record(BRANCH, WEEK, 33,
    '033以负荷离散误差为主加入温和联合校准；负荷均偏0.30MW但MAE6.71MW，分块实际减预测2.71、-2.59、-5.65、4.33MW，超额成本6607元、固定负荷贡献10389元；日前预测低33.07元且四块残差皆正，固定日前贡献2403元。负荷采用0.40混合中位中心及0.65扰动，日前采用0.50块中心及0.35限幅扰动，保留50%原预测情景' + NOTE,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.40*(.40*rm[None]+.60*rb[None]-1.)+.65*np.clip(r-rm[None],-.15,.15),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.50*db[None]+.35*np.clip(d-dm[None],-90.,90.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])''')

record(BRANCH, WEEK, 34,
    '034分别表达负荷的高离散与日前的一致偏差；负荷预测低8.73MW但MAE25.27MW、比值标准差0.294，超额32371元与短缺8311元并存，固定负荷贡献42541元；日前预测高37.06元、标准差仅4.77元，四块残差-35.16至-39.09元。由固定策略加入0.40收缩加性负荷中心和0.85限幅80MW残差，日前0.80块中心加0.20限幅40元扰动，保留40%原预测' + NOTE,
    body='''le = ha[:,:,0]-hf[:,:,0]
lm = np.median(le,axis=0)
lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.40*(.40*lm[None]+.60*lb[None])+.85*np.clip(le-lm[None],-80.,80.),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.80*db[None]+.20*np.clip(d-dm[None],-40.,40.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])''')

record(BRANCH, WEEK, 35,
    '035优先为日前价格建立有界经验情景；日前预测高56.93元、MAE121.79元、标准差227.27元，四块实际减预测-129.43至-13.86元，方向错4小时；固定日前贡献30544元，负荷3841元。由固定策略新增0.55收缩的20%小时/80%块价格中位中心及0.75限幅450元残差，保留50%原预测且暂不改负荷，对极大离散保留不确定性' + NOTE,
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.55*(.20*dm[None]+.80*db[None])+.75*np.clip(d-dm[None],-450.,450.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])''')

record(BRANCH, WEEK, 36,
    '036加入日前与负荷成对的收缩经验情景；日前预测高71.87元、MAE141.33元，四块残差皆负、方向错10小时，固定日前贡献96057元；负荷MAE15.84MW、固定贡献39796元，超额成本31584元。日前采用0.65混合中位中心和0.90限幅350元扰动，负荷采用0.50混合中心及0.65限幅扰动，均为35%小时/65%块中心；保留35%原预测，避免直接复制一天的修正幅度' + NOTE,
    body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.50*(.35*rm[None]+.65*rb[None]-1.)+.65*np.clip(r-rm[None],-.25,.25),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.65*(.35*dm[None]+.65*db[None])+.90*np.clip(d-dm[None],-350.,350.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(BRANCH, WEEK, 37,
    '037在原负荷情景中加入收缩价差残差；日前预测高32.67元、MAE33.22元，四块实际减预测-29.16至-35.87元，方向错3小时，固定日前贡献12713元、当前敏感性12123元。用日前残差减中长期残差构造价差校准，0.65块中心加0.30限幅80元扰动，保留现有负荷和50%原预测；中长期负贡献-5447元包含交互，不能据此反向放大其预测误差' + NOTE,
    edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])',
            '    d = (ha[:,:,2]-hf[:,:,2])-(ha[:,:,1]-hf[:,:,1])\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.65*db[None]+.30*np.clip(d-dm[None],-80.,80.),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])')])

record(BRANCH, WEEK, 38,
    '038增加日前中心中的小时信息而不继续放宽残差；日前MAE173.51元、标准差207.46元，四块实际减预测-13.43至-92.30元，方向错9小时，固定日前贡献103798元、当前敏感性70940元；负荷MAE仅1.22MW。将0.85价格中心的小时/块权重25/75改为45/55，保留1.05限幅400元扰动、35%原预测和已有负荷，有限减弱块内平滑' + NOTE,
    edits=[('.25*dm[None]+.75*db[None]', '.45*dm[None]+.55*db[None]')])

record(BRANCH, WEEK, 39,
    '039适度增加日前块中心修正；日前预测高13.06元、MAE31.51元，四块实际减预测-12.53、-12.10、-27.29、-0.30元，方向错3小时；固定日前贡献16767元、当前敏感性12773元。把日前块中心0.35增至0.50，保留0.05小时中心、1.15残差、现有中长期及负荷校准和50%原预测权重，避免依据均偏完全消除离散情景' + NOTE,
    edits=[('+.35*db[None]+.05*dm[None]', '+.50*db[None]+.05*dm[None]')])

record(BRANCH, WEEK, 40,
    '040增加负荷中心的小时信息以容纳同时短缺和超额；负荷预测低7.17MW、MAE15.70MW，四块实际减预测-7.55、12.49、20.05、3.70MW，短缺/超额成本9259/22063元；固定负荷贡献28218元、当前敏感性27832元，两类价格固定贡献零且价差方向全对。将0.90纯块负荷中心改为35%小时/65%块，保留0.65非对称残差、价格部分和60%原预测' + NOTE,
    edits=[('.90*(rb[None]-1.)', '.90*(.35*rm[None]+.65*rb[None]-1.)')])

record(BRANCH, WEEK, 41,
    '041由固定策略加入分时日前残差情景；日前MAE80.09元、标准差113.06元，四块实际减预测-61.44、-42.47、36.83、9.96元，方向错4小时；固定日前贡献29918元，负荷5520元。仅新增0.50收缩的35%小时/65%块价格中心与0.85限幅250元残差，保留45%原预测，不把14.28元日均偏差扩成全天同幅修正' + NOTE,
    body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.50*(.35*dm[None]+.65*db[None])+.85*np.clip(d-dm[None],-250.,250.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])''')

record(BRANCH, WEEK, 42,
    '042适当提高已有日前残差幅度；日前MAE127.44元、标准差148.14元，四块实际减预测-18.94、-70.83、9.39、-91.78元，方向错6小时；固定日前贡献44537元、当前敏感性52837元，实际短缺和超额金额均零。将日前中心化扰动系数0.80增至0.95，保留限幅400元、0.70中心和两段报价；负荷当前敏感性仅43元，原负荷不改' + NOTE,
    edits=[('+.80*np.clip(d-dm[None],-400.,400.)', '+.95*np.clip(d-dm[None],-400.,400.)')])

record(BRANCH, WEEK, 43,
    '043小幅增加已有负荷校准情景的权重；负荷均偏0.39MW、MAE1.53MW，比值标准差0.0105，但实际超额成本8344元；固定负荷贡献9549元、当前敏感性8043元，两类价格贡献零且方向全对。保留负荷比值0.96至1.04截断、0.40中心及0.60残差，将原预测/经验情景权重65/35改为55/45，避免把微小均偏直接强制为固定下调' + NOTE,
    edits=[('np.r_[.65,np.full(len(hf),.35/len(hf))]', 'np.r_[.55,np.full(len(hf),.45/len(hf))]')])

record(BRANCH, WEEK, 44,
    '044为负向价格残差保留更大但有限的覆盖；日前MAE136.38元、标准差188.59元，允许小时输入中实际减预测最低-409.85元、最高441.44元，方向错9小时；固定日前贡献75769元、当前敏感性59003元。将原价差中心化残差下限由-320放至-420元，上限450、中心、负荷和两段报价均保留；单日极值只支持有限放宽，不能确定未来尾部频率' + NOTE,
    edits=[('np.clip(d-dm[None],-320.,450.)', 'np.clip(d-dm[None],-420.,450.)')])

record(BRANCH, WEEK, 45,
    '045稍提高日前中心的小时分辨率；日前MAE120.97元，四块实际减预测-81.67、-19.45、-64.66、5.40元，方向错6小时；固定日前贡献51280元、当前敏感性10291元。把0.70价格混合中心的小时/块权重40/60改为55/45，保留0.90非对称残差和30%原预测；负荷预测高12.41MW且当前敏感性-1036元，不仅据负号反转已有负荷校准' + NOTE,
    edits=[('.40*dm[None]+.60*db[None]', '.55*dm[None]+.45*db[None]')])

record(BRANCH, WEEK, 46,
    '046轻微增强日前价格块中心；日前预测高21.66元，四块实际减预测-35.01、-17.30、-17.35、-16.99元，方向错3小时；固定日前贡献7125元、当前敏感性2484元，负荷MAE1.40MW、实际超额零。将日前块中心0.55增至0.70，保留0.35残差、负荷校准和40%原预测，不把同一天的分块一致性当作多日稳定性' + NOTE,
    edits=[('+.55*db[None]+.35*np.clip(d-dm[None],-120.,120.)', '+.70*db[None]+.35*np.clip(d-dm[None],-120.,120.)')])

record(BRANCH, WEEK, 47,
    '047由固定策略加入分块加性负荷情景；负荷均偏0.08MW但MAE17.43MW，四块实际减预测5.16、-27.57、10.76、11.34MW，超额15589元与短缺3617元并存；固定负荷贡献24407元、日前零。采用0.50收缩的30%小时/70%块负荷中心及0.80限幅70MW的中心化残差，保留45%原预测，不用接近零的日均偏差消除分时信息' + NOTE,
    body='''le = ha[:,:,0]-hf[:,:,0]
lm = np.median(le,axis=0)
lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.50*(.30*lm[None]+.70*lb[None])+.80*np.clip(le-lm[None],-70.,70.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.45,np.full(len(hf),.55/len(hf))])''')

record(BRANCH, WEEK, 48,
    '048小幅增强已有负荷混合中心；负荷预测高7.05MW、MAE8.58MW，四块实际减预测-4.37至-11.45MW，实际超额9789元、短缺195元；固定负荷贡献39959元、当前敏感性10047元，价格贡献均零且方向全对。将负荷混合中心系数0.55增至0.70，保留60%小时/40%块结构、0.95残差和40%原预测，有限回应同日各块的负向误差' + NOTE,
    edits=[('.55*(.60*rm[None]+.40*rb[None]-1.)', '.70*(.60*rm[None]+.40*rb[None]-1.)')])

record(BRANCH, WEEK, 49,
    '049增强负荷加性中心的小时分辨率；负荷MAE22.64MW、标准差30.30MW，允许输入第10/22小时实际减预测-67.80/-82.49MW而第13小时为48.75MW，日均掩盖反向误差；实际超额56417元，固定负荷贡献95702元、当前敏感性60606元。将0.60收缩负荷中心由30%小时/70%块改为50/50，保留限幅90MW残差及25%原预测，不另行扩大所有小时的负偏差' + NOTE,
    edits=[('.30*lm[None]+.70*lb[None]', '.50*lm[None]+.50*lb[None]')])

record(BRANCH, WEEK, 50,
    '050将负荷比值外推改为有界加性误差外推；负荷MAE26.29MW、比值标准差0.350，允许小时输入中实际/预测从0.577至2.532、实际减预测约-129.96至128.43MW；实际超额27976元，固定负荷贡献51002元、当前敏感性37194元。保留0.75块及0.20小时中心权重，将负荷中心和0.85残差改用MW误差并把中心化残差限幅140MW；价差、两段报价及20%原预测权重维持，避免极端比值直接乘到不同负荷水平' + NOTE,
    edits=[('    r = safe_ratio(ha[:,:,0],hf[:,:,0])\n    rm = np.median(r,axis=0)\n    block = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)',
            '    le = ha[:,:,0]-hf[:,:,0]\n    lm = np.median(le,axis=0)\n    lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)'),
           ('    x[:,:,0] *= np.maximum(.75*block[None]+.20*rm[None]+.05+.85*(r-rm[None]),0.)',
            '    x[:,:,0] = np.maximum(current[None,:,0]+.75*lb[None]+.20*lm[None]+.85*np.clip(le-lm[None],-140.,140.),0.)')])
