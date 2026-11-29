"""Kov: explicit week-47 WITH proposals, authored separately from one-day packets.

This file only records the individually specified modifications; it does not
rank policies, invoke a solver, or inspect acceptance or future outcomes.
"""
from record_three_day_proposals import record


BRANCH = 'with_attribution'
WEEK = 47
LIMIT = ('；证据仅为2025-06-05一天，不能推出跨日持续性；固定模型归因与保持前7天校准的当前策略输入反事实均非可达收益，'
         '负贡献不单独证明过度校准；运行校准仍用求解日前7天，继承已部署previous_strategy.py，仅提交一次。')


record(BRANCH, WEEK, 1,
       '001负荷校准进一步按块平滑；负荷预测高10.35MW、实际/预测0.9426且比值标准差0.0035，四块均为负残差；'
       '固定负荷归因69547元，当前负荷输入反事实-3805元，仅作为敏感性提示；'
       '保留负荷校准幅度与DA情景，将负荷中心小时/块权重25/75改10/90，残差幅度0.15改0.10，降低无明显小时证据的细碎扰动。' + LIMIT,
       edits=[('1.00*(.25*rm[None]+.75*rb[None]-1.)+.15*np.clip(r-rm[None],-.30,.30)',
               '1.00*(.10*rm[None]+.90*rb[None]-1.)+.10*np.clip(r-rm[None],-.30,.30)')])

record(BRANCH, WEEK, 2,
       '002缩小负荷中心偏移；负荷偏差1.07MW而MAE24.05MW，比值标准差0.2801，四块残差16.23/0.57/-16.13/-4.94MW；'
       '固定/当前负荷贡献61214/18544元，价格方向无误；'
       '把负荷混合中心0.25改为0.15倍块中位数，保留原有联合负荷残差与权重，避免把日内抵消的误差当成强水平偏移。' + LIMIT,
       edits=[('.25*(.25*rm[None]+.75*rb[None]-1.)', '.15*(rb[None]-1.)')])

record(BRANCH, WEEK, 3,
       '003负荷弱中心保留局部差异；负荷MAE4.89MW、日均偏差0.58MW，四块残差接近零，现有超额成本5984元；'
       '固定/当前负荷贡献21749/5312元，DA方向无误，当前DA贡献-1031元不据此撤销校准；'
       '负荷中心由0.65倍纯块改为0.45倍小时40%/块60%，残差系数0.50改0.65，弱化整体偏移并保留小时不确定性。' + LIMIT,
       edits=[('.65*(rb[None]-1.)+.50*np.clip(r-rm[None],-.08,.08)',
               '.45*(.40*rm[None]+.60*rb[None]-1.)+.65*np.clip(r-rm[None],-.08,.08)')])

record(BRANCH, WEEK, 4,
       '004增加DA离散度而减弱中心；DA偏差-3.38而MAE104.97元/MWh，四块残差46.58/-34.05/-19.58/20.57且方向错7小时；'
       '固定/当前DA贡献32416/32461元，负荷亦有敏感性但本次保留其既有模型；'
       'DA块中心系数0.25改0.15，配对历史残差系数0.60改0.85，体现误差正负混杂而非确定单向漂移。' + LIMIT,
       edits=[('.25*db[None]+.60*np.clip(d-dm[None],-220.,220.)',
               '.15*db[None]+.85*np.clip(d-dm[None],-220.,220.)')])

record(BRANCH, WEEK, 5,
       '005DA中心采用更强块平滑；DA预测高41.26、MAE97.58元/MWh，四块实际减预测均负且第二块-90.13，方向错6小时；'
       '固定/当前DA贡献41337/21707元，当前负荷贡献9673元；'
       '保持两变量配对残差，DA中心幅度0.95改0.85、小时/块25/75改15/85，以温和单向修正兼顾很大的日内噪声。' + LIMIT,
       edits=[('.95*(.25*dm[None]+.75*db[None])', '.85*(.15*dm[None]+.85*db[None])')])

record(BRANCH, WEEK, 6,
       '006DA中心收缩且保留宽情景；负荷比0.9393、标准差0.0051，现有负荷块校准有直接误差依据；'
       'DA偏差-9.39而MAE82.31元/MWh、方向错7小时，固定/当前DA贡献29004/19045元；'
       '仅将DA中心系数0.70降为0.40，保留1.05倍配对残差及负荷校准，使不确定性主导、降低单一中心解释。' + LIMIT,
       edits=[('.70*(.30*dm[None]+.70*db[None])', '.40*(.30*dm[None]+.70*db[None])')])

record(BRANCH, WEEK, 7,
       '007扩展负荷尾部并收缩块偏移；负荷MAE18.05MW、比值标准差0.1841，块残差前负后正，超额成本34693元；'
       '固定/当前负荷贡献56002/36766元，价格贡献各仅约243元；'
       '负荷块中心系数0.35改0.25，残差截幅±0.18改±0.28，保留0.80残差强度，表达异向误差及尾部而非统一加量。' + LIMIT,
       edits=[('.35*(rb[None]-1.)+.80*np.clip(r-rm[None],-.18,.18)',
               '.25*(rb[None]-1.)+.80*np.clip(r-rm[None],-.28,.28)')])

record(BRANCH, WEEK, 8,
       '008负荷校准压低小时噪声；负荷预测高13.48MW，实际/预测0.9262且标准差0.0054，四块均近似同向；'
       '固定负荷归因84683元，当前负荷输入贡献-5645元不作为撤销修正依据；'
       '负荷中心小时/块35/65改15/85、残差幅度0.20改0.10，保留0.95中心幅度和DA情景。' + LIMIT,
       edits=[('.95*(.35*rm[None]+.65*rb[None]-1.)+.20*np.clip(r-rm[None],-.10,.10)',
               '.95*(.15*rm[None]+.85*rb[None]-1.)+.10*np.clip(r-rm[None],-.10,.10)')])

record(BRANCH, WEEK, 9,
       '009由固定策略加入温和DA校准；负荷MAE1.11MW，比值1.0053，DA预测低19.55元/MWh、四块残差均正，方向错2小时；'
       '固定和当前DA贡献均2463元，负荷1675元；'
       '用7天DA小时/块25/75中位数的半幅中心及半幅±80残差建立情景，原预测保留60%权重；负荷暂沿用输入。' + LIMIT,
       body='''d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,2] = np.maximum(current[None,:,2]+.50*(.25*dm[None]+.75*db[None])+.50*np.clip(d-dm[None],-80.,80.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.60,np.full(len(hf),.40/len(hf))])''')

record(BRANCH, WEEK, 10,
       '010负荷中心适度收缩；负荷日均偏差-0.43MW、MAE3.09MW，四块残差方向混合，现有超额成本8117元；'
       '固定/当前负荷贡献18380/7742元，DA方向无误且当前贡献-91元，仅视为输入敏感性；'
       '把负荷中心系数0.90降至0.65，保留小时/块结构、配对残差和DA模型，以有限证据避免强水平修正。' + LIMIT,
       edits=[('.90*(.45*rm[None]+.55*rb[None]-1.)', '.65*(.45*rm[None]+.55*rb[None]-1.)')])

record(BRANCH, WEEK, 11,
       '011小幅提高有界负荷加性校准；负荷预测高0.71MW、MAE1.01MW，四块残差均负，实际超额成本3469元且超额10小时；'
       '固定/当前负荷贡献5083/3214元，DA仅119元；'
       '将块残差修正从0.50改0.65倍，继续限制在±3MW，保持原单情景形式，温和处理一致方向的小误差。' + LIMIT,
       edits=[('np.clip(.50*eb,-3.,3.)', 'np.clip(.65*eb,-3.,3.)')])

record(BRANCH, WEEK, 12,
       '012适度增强DA块中心；DA预测高95.29、MAE127.39元/MWh，四块残差-230.13/-34.77/-51.84/-64.40，方向错3小时；'
       '固定/当前DA贡献13903/11912元，当前负荷贡献9762元；'
       '在既有配对负荷与宽DA残差不变时，将DA小时/块中心系数0.75改0.85；四块同向支持有限增强，尚不采用全幅修正。' + LIMIT,
       edits=[('.75*(.25*dm[None]+.75*db[None])', '.85*(.25*dm[None]+.75*db[None])')])

record(BRANCH, WEEK, 13,
       '013原预测锚点加入少量负荷校准；负荷预测低2.55MW，四块实际减预测均正1.39至3.50MW，缺额成本1319元、超额397元；'
       '固定/当前负荷贡献5932/2835元，当前DA贡献570元；'
       '原50%原预测锚点的负荷改为0.25倍块中位比修正，价格和其余情景不动，使全部质量都能部分反映同向小偏差。' + LIMIT,
       edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])',
               '    anchor = current.copy()\n    anchor[:,0] *= np.maximum(1.+.25*(rb-1.),0.)\n    return expected_cap(current,upper,np.concatenate([anchor[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])')])

record(BRANCH, WEEK, 14,
       '014减少负荷情景中的零散扰动；负荷预测低3.08MW、四块残差均正，比值标准差0.0074，未发生超额成本；'
       '固定负荷贡献2400元，当前输入反事实-6700元不能说明应撤回负荷校准，DA贡献仅568元；'
       '保留既有块中心和部分校准锚点，把负荷残差系数0.15降至0.08，匹配当日较整齐的水平误差，同时保留非零离散度。' + LIMIT,
       edits=[('.15*np.clip(r-rm[None],-.05,.05)', '.08*np.clip(r-rm[None],-.05,.05)')])

record(BRANCH, WEEK, 15,
       '015负荷改为更集中的块校准；负荷预测高14.56MW、比值0.9210及标准差0.0065，四块均明显负残差，超额成本25674元；'
       '固定/当前负荷贡献95576/20705元，当前DA39144元提示价格仍不确定；'
       '负荷中心块/小时/中性权重40/20/40改70/15/15，残差系数0.70及截幅±0.35改0.15及±0.08；保留DA联合情景和原两段报价求解。' + LIMIT,
       edits=[('.40*center[None]+.20*hour_med[None]+.400+.70*np.clip(r-hour_med[None],-.35,.35)',
               '.70*center[None]+.15*hour_med[None]+.150+.15*np.clip(r-hour_med[None],-.08,.08)')])

record(BRANCH, WEEK, 16,
       '016从固定策略加入弱联合情景；负荷偏差0.07MW而MAE2.67MW，DA预测低26.58元/MWh且四块残差均正，超额成本9302元；'
       '固定与当前负荷/DA贡献均约9361/2606元；'
       '负荷只加入0.65倍小时中位数中心化的±0.08比值残差，DA采用0.40倍块中心及0.25倍±120残差，原预测占60%，避免近零负荷均值被设为强偏移。' + LIMIT,
       body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.65*np.clip(r-rm[None],-.08,.08),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.40*db[None]+.25*np.clip(d-dm[None],-120.,120.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.60,np.full(len(hf),.40/len(hf))])''')

record(BRANCH, WEEK, 17,
       '017DA中心减弱但维持宽残差；DA偏差-4.80而MAE91.99元/MWh，第一块残差93.21而后3块为负，方向错8小时；'
       '固定/当前DA贡献32888/21403元，负荷日均误差近零；'
       '仅将DA混合中心系数0.80改0.55，仍使用0.90倍±450配对残差，表达相反方向的大误差而减少确定中心的强度。' + LIMIT,
       edits=[('.80*(.35*dm[None]+.65*db[None])', '.55*(.35*dm[None]+.65*db[None])')])

record(BRANCH, WEEK, 18,
       '018锚点部分修正负荷高估；负荷预测高12.81MW、四块残差均负且末块-24.35MW，现有超额成本91901元；'
       '固定/当前负荷贡献173526/83665元，当前DA仅4100元；'
       '将35%原预测锚点负荷改为0.35倍小时40%/块60%中心校准，保留原配对残差和DA模型，温和减少完全未经负荷修正的情景质量。' + LIMIT,
       edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])',
               '    anchor = current.copy()\n    anchor[:,0] *= np.maximum(1.+.35*(.40*rm+.60*rb-1.),0.)\n    return expected_cap(current,upper,np.concatenate([anchor[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])')])

record(BRANCH, WEEK, 19,
       '019弱化DA中心的确定性；DA偏差-15.30而MAE141.80元/MWh，块残差145.92/-21.55/-59.60/-3.59，方向错6小时；'
       '固定/当前DA贡献31343/29468元，当前负荷1101元；'
       'DA中心系数0.80改0.40，继续保留1.05倍±500历史残差及既有负荷模型，用宽分布表达主要误差来源。' + LIMIT,
       edits=[('.80*(.35*dm[None]+.65*db[None])', '.40*(.35*dm[None]+.65*db[None])')])

record(BRANCH, WEEK, 20,
       '020在负荷策略上加入温和DA情景；DA预测高12.95元/MWh，四块残差均负，MAE23.51，方向错2小时；'
       '固定/当前DA贡献7970/6357元，当前负荷仅538元，故保留既有负荷部分；'
       '追加DA小时25%/块75%中位中心的0.50幅度与0.40倍±100残差，保持原情景权重及负荷与价格的逐历史日配对。' + LIMIT,
       edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])',
               '    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.50*(.25*dm[None]+.75*db[None])+.40*np.clip(d-dm[None],-100.,100.),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])')])

record(BRANCH, WEEK, 21,
       '021适度加强DA分块修正；DA预测高98.07元/MWh、MAE143.22，前三块残差-100.37/-129.22/-183.06、末块20.37，方向错7小时；'
       '固定/当前DA贡献57690/42098元，当前负荷7455元；'
       '保持负荷及DA宽残差，将DA块中心0.70改0.85，按块保留正负差异并加强大幅高估的校准，仍不使用全幅中心。' + LIMIT,
       edits=[('.70*db[None]+1.00*np.clip(d-dm[None],-450.,450.)',
               '.85*db[None]+1.00*np.clip(d-dm[None],-450.,450.)')])

record(BRANCH, WEEK, 22,
       '022保留更深负荷下尾；负荷预测高15.56MW、MAE25.98MW，末块残差-47.64MW，逐小时可见一次-183.92MW；'
       '超额成本174552元，固定/当前负荷贡献260619/158573元，表明负荷误差仍有显著当日敏感性；'
       '负荷中心和价格模型不变，仅将负荷中心化残差下截限-90改-180MW、上限仍90MW，允许运行期7天中已出现的下尾进入情景，不假设该极端会重复。' + LIMIT,
       edits=[('np.clip(le-lm[None],-90.,90.)', 'np.clip(le-lm[None],-180.,90.)')])

record(BRANCH, WEEK, 23,
       '023由固定策略加入负荷与DA联合残差；负荷MAE22.54MW、小时残差约-83至55MW，四块均非正，超额成本105216元；'
       'DA MAE142.35元/MWh且方向错8小时，固定及当前负荷/DA贡献103122/44665元；'
       '负荷采用0.60倍块加性中心及0.80倍±100MW残差，DA采用0.50倍块中心和0.85倍±350残差，按同一历史日配对；保留35%原预测锚点。' + LIMIT,
       body='''le = ha[:,:,0]-hf[:,:,0]
lm = np.median(le,axis=0)
lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.60*lb[None]+.80*np.clip(le-lm[None],-100.,100.),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.50*db[None]+.85*np.clip(d-dm[None],-350.,350.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(BRANCH, WEEK, 24,
       '024DA中心收缩且保留已有联合情景；DA偏差-6.66而MAE81.31元/MWh，四块残差-14.11/-15.43/1.75/54.45，方向错6小时；'
       '固定/当前DA贡献20156/16257元，当前负荷3507元、LT为0；'
       '仅把DA中心幅度0.80改0.50，保持0.85倍配对残差、负荷和LT校准，避免将偏差抵消明显的一天解释为强中心漂移。' + LIMIT,
       edits=[('.80*(.40*dm[None]+.60*db[None])', '.50*(.40*dm[None]+.60*db[None])')])

record(BRANCH, WEEK, 25,
       '025负荷小偏差采用更集中修正；负荷预测高0.87MW、MAE1.11MW、标准差1.11MW，四块残差均负，超额成本4588元；'
       '固定/当前负荷贡献8713/3977元，当前DA108元、LT10元；'
       '负荷中心系数0.65改0.80、中心化残差系数0.50改0.35，仍保留原截幅、价格情景及45%原预测质量，温和突出小而同向的负荷误差。' + LIMIT,
       edits=[('.65*(.30*lm[None]+.70*lb[None])+.50*np.clip(le-lm[None],-60.,60.)',
               '.80*(.30*lm[None]+.70*lb[None])+.35*np.clip(le-lm[None],-60.,60.)')])

record(BRANCH, WEEK, 26,
       '026价差中心加强块平滑；负荷比0.9440且比值标准差0.0053，保留原有负荷校准；DA偏差-8.05、MAE20.23元/MWh且块误差有正有负；'
       '固定/当前DA贡献5008/4945元，当前负荷-2680元不据此取消负荷修正；'
       '价差中心的块/小时系数由0.35/0.15改0.45/0.05、总幅度仍0.50，保留残差和两段报价，减少单小时中心的影响。' + LIMIT,
       edits=[('.35*db[None]+.15*dm[None]', '.45*db[None]+.05*dm[None]')])

record(BRANCH, WEEK, 27,
       '027给既有DA情景补充弱LT中心；LT预测低2.83元/MWh，四块实际减预测均正2.02至4.56元/MWh；'
       '当前LT输入贡献3156元而固定LT为0，体现策略依赖的输入敏感性；DA当前贡献41343元但已有宽残差模型；'
       '新增0.50倍LT块中位数修正到同批情景，保留负荷、DA和原权重，谨慎表达一致的LT偏差而不固定报价或宣称必有收益。' + LIMIT,
       edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])',
               '    lt = ha[:,:,1]-hf[:,:,1]\n    ltb = np.repeat(np.median(lt.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,1] = np.maximum(current[None,:,1]+.50*ltb[None],0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])')])

record(BRANCH, WEEK, 28,
       '028价差中心减弱、保留残差；DA偏差10.60而MAE91.54元/MWh，块残差前负后正，负荷比0.9265且日内比值离散很小；'
       '固定/当前DA贡献2272/7399元，当前负荷-3007元仅为校准背景固定的反事实；'
       '把价差混合中心幅度0.75改0.45，保留完整历史残差、负荷校准和两段报价，使方向混合的价格误差主要通过不确定情景表达。' + LIMIT,
       edits=[('.75*(.40*dm[None]+.60*db[None])', '.45*(.40*dm[None]+.60*db[None])')])

record(BRANCH, WEEK, 29,
       '029负荷块中心移除上分位倾斜；负荷MAE22.73MW，四块残差14.76/-10.42/5.45/-30.36MW，超额成本19623元且没有缺额成本；'
       '固定/当前负荷贡献146795/8575元，DA方向无误、当前负贡献不据此删去价格校准；'
       '把块负荷中心从0.60分位改0.50分位，保留0.80中心幅度、历史残差与两段求解，以中性块位置处理相反方向的负荷误差。' + LIMIT,
       edits=[('np.quantile(le.reshape(len(hf),4,6),.60,axis=(0,2))',
               'np.quantile(le.reshape(len(hf),4,6),.50,axis=(0,2))')])

record(BRANCH, WEEK, 30,
       '030温和提高负荷校准情景权重；负荷预测高3.09MW且MAE同值、四块均负残差，实际/预测0.9821，超额成本4568元并发生10小时超额；'
       '固定/当前负荷贡献18250/3094元，两价格当前贡献均0；'
       '仅将原预测/校准情景权重55/45改45/55，保持比值边界、块中心和残差结构，适量增加对同向负荷误差的响应。' + LIMIT,
       edits=[('np.r_[.55,np.full(len(hf),.45/len(hf))]', 'np.r_[.45,np.full(len(hf),.55/len(hf))]')])

record(BRANCH, WEEK, 31,
       '031扩展过窄的联合残差支持；负荷MAE18.33MW、比值标准差0.1448，DA MAE124.01元/MWh、标准差168.30且方向错4小时；'
       '固定负荷/DA贡献39619/24994元，当前29442/23063元，超额成本24986元；'
       '负荷残差截幅±0.10改±0.20，DA残差由0.20倍±50改0.75倍±350，保留两变量逐日配对及50%原预测，避免把已观察的大误差压成几乎确定的中心。' + LIMIT,
       edits=[('np.clip(r-rm[None],-.10,.10)', 'np.clip(r-rm[None],-.20,.20)'),
              ('.20*np.clip(d-dm[None],-50.,50.)', '.75*np.clip(d-dm[None],-350.,350.)')])

record(BRANCH, WEEK, 32,
       '032负荷块中心适量向全日中位数收缩；负荷预测低2.91MW、比值标准差0.0089，四块残差均正2.13至3.93MW；'
       '固定负荷贡献2417元，当前-12800元是固定校准背景下的输入反事实，不能据此判定过度校准；'
       '保留0.65幅度和±6MW上限，将纯块中心改80%块中位数加20%全日中位数，在同向小误差下减少块位置噪声。' + LIMIT,
       edits=[('np.clip(.65*lb,-6.,6.)', 'np.clip(.65*(.80*lb+.20*np.median(le)),-6.,6.)')])

record(BRANCH, WEEK, 33,
       '033固定策略加入弱中心宽联合情景；负荷偏差0.30MW而MAE23.39MW，四块正负交替，DA偏差23.96而MAE138.33元/MWh，方向错10小时；'
       '固定及当前负荷/DA贡献42564/55953元，超额成本36998元；'
       '负荷使用0.25倍块中心与0.85倍±80MW残差，DA使用0.35倍块中心与全幅±400残差，历史逐日配对占60%、原预测40%，以分布而非强水平修正表达误差。' + LIMIT,
       body='''le = ha[:,:,0]-hf[:,:,0]
lm = np.median(le,axis=0)
lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.25*lb[None]+.85*np.clip(le-lm[None],-80.,80.),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.35*db[None]+1.00*np.clip(d-dm[None],-400.,400.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])''')

record(BRANCH, WEEK, 34,
       '034负荷加性中心增强并按块平滑；负荷预测高1.17MW、标准差0.79MW，四块残差约-1.07至-1.28MW，超额成本3745元且超额10小时；'
       '固定/当前负荷贡献7856/3129元，DA无方向错误且当前-561元不作为撤销校准依据；'
       '负荷中心0.55改0.75、小时/块40/60改15/85，残差0.35改0.20，保留价格模型与原预测权重，集中修正近似均匀的小高估。' + LIMIT,
       edits=[('.55*(.40*lm[None]+.60*lb[None])+.35*np.clip(le-lm[None],-12.,12.)',
               '.75*(.15*lm[None]+.85*lb[None])+.20*np.clip(le-lm[None],-12.,12.)')])

record(BRANCH, WEEK, 35,
       '035温和增强负荷分块中心；负荷预测低4.58MW、MAE4.96MW，四块残差全正2.08至6.74MW，缺额成本1869元且缺额9小时；'
       '固定/当前负荷贡献4231/3805元，两价格贡献均0；'
       '负荷中心系数0.65改0.80、小时/块30/70改20/80，保持残差与25%原预测锚点，增强同向水平修正并减少小时中位噪声。' + LIMIT,
       edits=[('.65*(.30*lm[None]+.70*lb[None])', '.80*(.20*lm[None]+.80*lb[None])')])

record(BRANCH, WEEK, 36,
       '036负荷校准维持幅度并略增平滑；负荷预测低16.41MW且MAE同值，比值1.1072、标准差0.0294，四块均明显正残差；'
       '固定负荷贡献10857元、当前-4979元不证明原校准过度，价格当前贡献仅116元；'
       '保留0.85负荷中心幅度，把小时/块25/75改15/85、残差幅度0.40改0.30，使当日全向的负荷误差主要由块中心表达，仍保留历史情景差异。' + LIMIT,
       edits=[('.85*(.25*rm[None]+.75*rb[None]-1.)+.40*np.clip(r-rm[None],-.15,.15)',
               '.85*(.15*rm[None]+.85*rb[None]-1.)+.30*np.clip(r-rm[None],-.15,.15)')])

record(BRANCH, WEEK, 37,
       '037负荷确定性中心提高块占比；负荷预测低3.29MW、比值标准差0.0053，四块残差均正2.28至4.49MW，价格方向无误；'
       '固定负荷贡献2596元、当前-15226元仅表示输入反事实敏感性，不由负数推断应取消修正；'
       '保持0.75中心幅度与±8MW边界，将小时/块25/75改10/90，减少单小时中心估计对有界修正的影响。' + LIMIT,
       edits=[('.75*(.25*lm+.75*lb)', '.75*(.10*lm+.90*lb)')])

record(BRANCH, WEEK, 38,
       '038为DA极端误差保留少量未截尾质量；DA MAE219.75、标准差479.88元/MWh，逐小时残差出现-2126.96与-591.81，方向错7小时；'
       '固定/当前DA贡献30058/24990元，负荷误差较小；'
       '原35%预测锚点不变，65%截尾历史质量拆为55%原情景和10%未截尾DA残差情景，尾部仍与该历史日负荷配对且价格下限为0；不把单次极端固定为未来事件。' + LIMIT,
       edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])',
               '    tail = x.copy()\n    tail[:,:,2] = np.maximum(current[None,:,2]+.60*(.45*dm[None]+.55*db[None])+(d-dm[None]),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x,tail]),np.r_[.35,np.full(len(hf),.55/len(hf)),np.full(len(hf),.10/len(hf))])')])

record(BRANCH, WEEK, 39,
       '039原预测锚点加入小幅DA中心；DA预测高28.80元/MWh、MAE36.17，四块残差均负且方向错3小时；'
       '固定/当前DA贡献18521/10136元，当前负荷5555元；'
       '将50%原预测锚点的DA改为加入0.25倍块中位残差，负荷、LT和历史分布不动，适量降低完全未校准价格的质量，同时保留原残差不确定性。' + LIMIT,
       edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])',
               '    anchor = current.copy()\n    anchor[:,2] = np.maximum(current[:,2]+.25*db,0.)\n    return expected_cap(current,upper,np.concatenate([anchor[None],x]),np.r_[.50,np.full(len(hf),.50/len(hf))])')])

record(BRANCH, WEEK, 40,
       '040负荷中心收缩、残差保留；负荷偏差1.17MW而MAE16.16MW，四块残差-5.38/9.69/-4.53/-4.45MW，比值标准差0.1563；'
       '固定/当前负荷贡献52093/9308元，当前DA1877元，主要观测为双向负荷误差；'
       '将负荷混合中心系数0.60改0.35，保留全幅±80MW历史残差及50%原预测，避免把接近零的日均误差放大为强中心校准。' + LIMIT,
       edits=[('.60*(.25*lm[None]+.75*lb[None])', '.35*(.25*lm[None]+.75*lb[None])')])

record(BRANCH, WEEK, 41,
       '041DA校准更集中于块中心；DA预测低27.85元/MWh且MAE同值，四块残差均正23.63至35.94，标准差11.93；'
       '固定/当前DA贡献563/567元，负荷误差仅0.83MW但保留既有负荷模型；'
       'DA中心幅度0.75改0.80、小时/块30/70改15/85，残差系数0.85改0.50，适量突出同向价格偏差并保留原预测及非零不确定性。' + LIMIT,
       edits=[('.75*(.30*dm[None]+.70*db[None])+.85*np.clip(d-dm[None],-250.,250.)',
               '.80*(.15*dm[None]+.85*db[None])+.50*np.clip(d-dm[None],-250.,250.)')])

record(BRANCH, WEEK, 42,
       '042负荷残差采用更小对称范围；负荷预测高4.55MW、MAE5.62MW，比值标准差0.0372，四块残差均负，现有超额成本235元；'
       '固定负荷贡献17823元、当前-860元不构成撤销校准证据，当前DA670元；'
       '保留块中心、DA与两段报价，把负荷残差0.95倍[-0.25,0.40]改0.75倍[-0.15,0.15]，弱化缺乏本日支持的宽上尾并维持双向情景。' + LIMIT,
       edits=[('.95*np.clip(r-rm[None],-.25,.40)', '.75*np.clip(r-rm[None],-.15,.15)')])

record(BRANCH, WEEK, 43,
       '043有界负荷比值中心加强块平滑；负荷预测低3.18MW、MAE3.27MW，四块残差均正2.44至4.08MW，比值标准差0.0089；'
       '固定负荷贡献1929元、当前-11318元不能证明过度修正，价格当前贡献为0；'
       '保留0.65幅度和[0.97,1.03]比值边界，仅将小时/块25/75改10/90，减少单小时估计噪声而保留一致的负荷校准方向。' + LIMIT,
       edits=[('.65*(.25*rm+.75*rb-1.)', '.65*(.10*rm+.90*rb-1.)')])

record(BRANCH, WEEK, 44,
       '044价差中心从全幅改为收缩块中心；DA偏差23.61而MAE118.12元/MWh，四块残差49.64/-51.87/-105.95/13.73，方向错10小时；'
       '固定/当前DA贡献58162/42048元，当前负荷966元；'
       '价差中心由小时45%/块55%的全幅改0.60倍小时25%/块75%，保留1.10倍宽残差和两段报价，减少在双向大误差下对精确中心的依赖。' + LIMIT,
       edits=[('.45*dm[None]+.55*db[None]+1.10*np.clip(d-dm[None],-420.,450.)',
               '.60*(.25*dm[None]+.75*db[None])+1.10*np.clip(d-dm[None],-420.,450.)')])

record(BRANCH, WEEK, 45,
       '045DA中心温和收缩并平滑；DA预测高64.11元/MWh、MAE136.97和标准差201.46，三块显著负残差而一块约2.55，方向错6小时；'
       '固定/当前DA贡献32187/34765元，当前负荷5845元，不能将两反事实之差称为实际后悔值；'
       'DA中心0.95改0.80、小时/块35/65改15/85，保留原不对称宽残差、负荷校准与两段报价，以有限证据保留向下校准而降低小时中心强度。' + LIMIT,
       edits=[('.95*(.35*dm[None]+.65*db[None])', '.80*(.15*dm[None]+.85*db[None])')])

record(BRANCH, WEEK, 46,
       '046负荷中心增加块权重；负荷预测高12.29MW、MAE12.31MW，四块残差均负且首块-5.12、其余约-13至-15MW；'
       '固定负荷贡献66754元、当前-6603元仅为输入敏感性，价格贡献很小且无方向错误；'
       '保留0.90幅度和0.65残差，把负荷中心小时/块55/45改30/70，维持块间差异并减少逐小时中位估计的主导性。' + LIMIT,
       edits=[('.90*(.55*lm[None]+.45*lb[None])', '.90*(.30*lm[None]+.70*lb[None])')])

record(BRANCH, WEEK, 47,
       '047负荷中心适度加强且按块表达；负荷预测高5.67MW、MAE14.12MW，三块残差为负、第二块2.05MW，超额成本5528元而缺额2136元；'
       '固定/当前负荷贡献79351/4087元，当前DA111元；'
       '负荷中心0.50改0.60、小时/块30/70改15/85，保留全幅±80MW残差及原权重，使校准保留不同块的符号并弱化小时中心噪声。' + LIMIT,
       edits=[('.50*(.30*lm[None]+.70*lb[None])', '.60*(.15*lm[None]+.85*lb[None])')])

record(BRANCH, WEEK, 48,
       '048固定策略加入弱中心负荷情景；负荷日均偏差-0.67MW而MAE3.89MW、标准差4.66MW，四块残差虽正但仅0.07至1.29MW；'
       '固定及当前负荷贡献8013元、DA约120元，超额成本6792元；'
       '使用0.25倍块加性中心及0.70倍±15MW中心化历史残差，保留55%原预测锚点，价格不另校准，以轻中心和有限分散回应主要负荷误差。' + LIMIT,
       body='''le = ha[:,:,0]-hf[:,:,0]
lm = np.median(le,axis=0)
lb = np.repeat(np.median(le.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.25*lb[None]+.70*np.clip(le-lm[None],-15.,15.),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.55,np.full(len(hf),.45/len(hf))])''')

record(BRANCH, WEEK, 49,
       '049温和加强负荷分块中心；负荷预测低6.11MW、MAE14.22MW，前三块正残差、末块-5.54MW，缺额成本3951元而超额为0；'
       '固定负荷贡献57357元、当前-197元不能单独解释为过校准，两价格当前各225元；'
       '仅将负荷混合中心系数0.55改0.65，保持各块方向、完整历史残差和35%原预测锚点，增加对大部分时块低估的有限响应。' + LIMIT,
       edits=[('.55*(.25*lm[None]+.75*lb[None])', '.65*(.25*lm[None]+.75*lb[None])')])

record(BRANCH, WEEK, 50,
       '050负荷块中心回到中位数；负荷日均偏差-2.41MW而MAE17.76MW，块残差前正后负，超额成本12698元、缺额111元；'
       '固定/当前负荷贡献67638/11707元，当前LT/DA贡献1413/2036元；'
       '将负荷块中心从0.60分位改为0.50分位，保留其幅度、小时中心、联合价差残差及两段报价，移除无单日充分支持的上分位倾斜。' + LIMIT,
       edits=[('np.quantile(le.reshape(len(hf),4,6),.60,axis=(0,2))',
               'np.quantile(le.reshape(len(hf),4,6),.50,axis=(0,2))')])
