"""Kov: with-attribution week 05, explicit one-day-evidence proposals.
Only record submissions; no optimizer invocation or candidate evaluation.
"""
from record_three_day_proposals import record

BRANCH = 'with_attribution'
WEEK = 5

record(BRANCH,WEEK,1,
 '001：当日DA预测高估70.95元，四个六小时实际减预测均为负（-46.91至-108.69）；固定参考DA贡献9040元、原策略当日DA输入敏感性7295元，高于负荷610元；仅将已部署DA分块中位位置修正系数由0.25提高到0.45，保留中心化扰动、负荷模型及原始预测权重。仅一天证据，不认定跨日持续；实际修正仍由运行前7天估计。',
 edits=[('+.25*db[None]','+.45*db[None]')])

record(BRANCH,WEEK,2,
 '002：当日负荷实际/预测四块为1.005、0.988、0.965、1.007，超额成本2956元；固定参考负荷贡献6726元、原策略负荷敏感性3096元。DA分块误差有正有负；将负荷中心内小时/六小时中位权重由0.40/0.35改为0.25/0.50，保留0.25中性收缩及联合DA情景，以较平滑的分块中心表达午间负荷偏低。仅一天不足以固定未来午间下调，运行时从前7天重估。',
 edits=[('base = .40*np.median(r,axis=0)+.35*block_ratio+.25','base = .25*np.median(r,axis=0)+.50*block_ratio+.25')])

record(BRANCH,WEEK,3,
 '003：当日DA MAE22.44元、价差方向错4小时，六小时残差11.54、-5.48、25.37、-11.87交替；原策略DA输入敏感性4765元高于负荷1282元。保留DA混合中心与负荷校准，仅将中心化DA残差幅度0.75提高到0.90，使历史情景更充分表达方向不确定性；不将小幅日均低估外推为固定上移。证据只有一天，历史扰动由运行前7天产生。',
 edits=[('+.75*(d-dm[None])','+.90*(d-dm[None])')])

record(BRANCH,WEEK,4,
 '004：当日LT预测偏差和MAE同为1.62元，四块实际减预测均约-1.4至-1.85；固定参考LT贡献为0，但已部署策略当日LT敏感性898元。DA误差很大且分块正负混合；本次保持其情景模型，仅补入半强度LT小时中位残差，使较小但一致的LT偏差进入联合价差。单日不能证明长期偏高，运行校准仍用前7天，原始预测保留40%权重。',
 edits=[('    x[:,:,0] *= np.maximum(.70+.30*r,0.)','    x[:,:,0] *= np.maximum(.70+.30*r,0.)\n    lt_error = ha[:,:,1]-hf[:,:,1]\n    x[:,:,1] = np.maximum(current[None,:,1]+.50*np.median(lt_error,axis=0)[None],0.)')])

record(BRANCH,WEEK,5,
 '005：当日负荷MAE5.59MW、实际/预测日均1.003，缺额/超额成本1834/1390元；固定参考负荷贡献6421元、当前负荷敏感性2242元高于DA1396元。将原0.60倍原始负荷比例拆为0.55倍小时中位位置修正与0.85倍中心化日情景扰动，弱化均值外推并增加两侧负荷不确定性，保留DA及30%原始预测情景。仅一天不支持持续偏高或偏低；参数运行时由前7天计算。',
 edits=[('    x[:,:,0] *= np.maximum(.40+.60*r,0.)','    rm = np.median(r,axis=0)\n    x[:,:,0] *= np.maximum(1.+.55*(rm[None]-1.)+.85*(r-rm[None]),0.)')])

record(BRANCH,WEEK,6,
 '006：当日负荷日均比例1.001，超额8小时、成本2868元，缺额成本280元；固定参考及当前负荷贡献3799.69元，DA2392.01元。本案从实际部署的固定策略重新写入负荷情景：小时/六小时中位各半的中心仅取45%位置修正，中心化同日负荷扰动取85%，保留25%原预测权重。重点表达接近均值时的上边界风险，不预设负荷统一下调；不复用未部署提案。一天证据不足，未来运行只用当日前7天估计。',
 body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(1.+.45*(.5*rm[None]+.5*rb[None]-1.)+.85*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])''')

record(BRANCH,WEEK,7,
 '007：当日DA预测高估6.32元，六小时实际减预测-1.18、5.98、-22.54、-7.55，价差方向错3小时；当前DA敏感性1941元高于负荷1037元，现有策略只校准负荷。在保留负荷模型和原始预测权重的基础上补入0.35倍DA六小时中位中心与0.60倍中心化残差，按历史同日保留负荷与DA配对。仅一天不足以认定固定午间偏差，均由运行前7天重估。',
 edits=[('    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.20,np.full(len(hf),.80/len(hf))])','    d = ha[:,:,2]-hf[:,:,2]\n    dm = np.median(d,axis=0)\n    db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,2] = np.maximum(current[None,:,2]+.35*db[None]+.60*(d-dm[None]),0.)\n    return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.20,np.full(len(hf),.80/len(hf))])')])

record(BRANCH,WEEK,8,
 '008：当日负荷日均比例1.002但06—11时块0.980，其他块1.006—1.013；超额7小时成本5501元，固定及当前负荷贡献5573元高于DA2065元。从已部署固定策略加入负荷情景，以35%小时/65%六小时中位混合为中心，位置收缩到75%、中心化扰动80%，原预测保留30%。用分时不确定性处理超额边界，不把日均中性误判为无负荷风险，也不复用未部署提案。仅一天，运行前7天重估。',
 body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.25+.75*(.35*rm+.65*rb)[None]+.80*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')

record(BRANCH,WEEK,9,
 '009：当日负荷实际/预测1.009、06—11时块1.028，缺额及超额各6小时；固定及当前负荷贡献2148元，而DA仅85.77元且价差方向只错1小时。从实际部署固定策略加入温和负荷校准：小时/六小时中位各半、位置修正60%、中心化历史扰动65%，保留35%原始预测。避免无据扩大价格校准；双侧成本并存不作单向数量削减。未使用前次未部署提案；一天不足以判断未来方向，运行用前7天。',
 body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.40+.60*(.5*rm+.5*rb)[None]+.65*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(BRANCH,WEEK,10,
 '010：当日负荷比例0.998、MAE4.75MW，缺额/超额成本1744/1050元；固定负荷贡献5762元、当前负荷敏感性1419元。原0.90倍原始比例同时放大位置与扰动；改为60%小时/六小时中位混合位置修正、保留90%中心化负荷扰动，减少小样本位置牵动，同时保留两侧风险与既有DA模型。只有一天观察，不能认定旧位置校准过强；这是保守结构调整，实际估计仍用运行前7天。',
 edits=[('    x[:,:,0] *= np.maximum(.10+.90*r,0.)','    rm = np.median(r,axis=0)\n    rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,0] *= np.maximum(.40+.60*(.5*rm+.5*rb)[None]+.90*(r-rm[None]),0.)')])

record(BRANCH,WEEK,11,
 '011：当日DA MAE189.80元、价差方向错7小时，六小时残差-80.68、-84.66、110.38、-68.75反向幅度大；固定与当前DA贡献53337元，负荷707元。从实际部署固定策略新增以DA为主的联合历史情景：30%混合中位位置、90%中心化DA扰动，负荷仅25%比例校准，原预测保留40%。避免把单日总体高估硬编码成全天下调；未复用未部署提案，一天不足以推断持续性，运行用前7天。',
 body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.75+.25*r,0.)
x[:,:,2] = np.maximum(current[None,:,2]+.30*(.25*dm+.75*db)[None]+.90*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.40,np.full(len(hf),.60/len(hf))])''')

record(BRANCH,WEEK,12,
 '012：当日DA预测偏差-28.97元且MAE28.97元，四块实际减预测26.88—31.09元；当前DA输入敏感性1591元高于负荷220元，已部署两价策略无缺额和超额。仅把DA六小时偏差位置修正从45%提高至65%，保留85%中心化扰动和两段报价结构。单日一致低估仅支持温和加大位置校准，不能断言跨日持续；运行偏差由前7天估计。',
 edits=[('+.45*bias[None]','+.65*bias[None]')])

record(BRANCH,WEEK,13,
 '013：当日负荷实际/预测日均0.995、末六小时0.972（残差-7.00MW），超额8小时成本3069元；固定及当前负荷贡献4965元高于DA1265元，价差方向仅错1小时。从已部署固定策略加入以MW计的分时负荷残差：35%小时/65%六小时中心、65%位置强度及75%中心化日扰动，保留25%原始预测。把晚间偏低作为分块建模依据，不固定未来减量；未复用未部署提案，运行取前7天，一天不能证明持续。',
 body='''e = ha[:,:,0]-hf[:,:,0]
em = np.median(e,axis=0)
eb = np.repeat(np.median(e.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.65*(.35*em+.65*eb)[None]+.75*(e-em[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])''')

record(BRANCH,WEEK,14,
 '014：当日负荷缺额5小时/超额6小时、成本1040/2592元，固定及当前负荷贡献3333元；DA贡献2052元，六小时残差11.50、9.07、4.48、-7.97。从实际部署固定策略新写配对负荷与DA情景：负荷混合中位位置50%、中心化扰动80%，DA六小时位置30%、中心化扰动60%，保留35%原预测。两类误差均有货币影响，不作一侧数量调整；不复用未部署提案。仅一天，运行校准取前7天。',
 body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.50+.50*(.5*rm+.5*rb)[None]+.80*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.30*db[None]+.60*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(BRANCH,WEEK,15,
 '015：当日负荷比例0.991、MAE5.48MW，当前超额5小时成本3958元且缺额0；固定负荷贡献9558元（超额项9456元）、当前负荷敏感性3504元。保留已部署三小时负荷中心和DA/两价结构，只将中心化负荷日情景扰动从0.60提高至0.90，使上边界更充分考虑低负荷样本，同时保留原中心。只有一天不能确认长期下偏，未硬编码负荷下降，扰动仍从运行前7天获取。',
 edits=[('+.6*(r-hour_med[None])','+.9*(r-hour_med[None])')])

record(BRANCH,WEEK,16,
 '016：当日负荷日均比例1.005掩盖首块1.052、第三块0.973，超额成本10983元；固定及当前负荷贡献10819元，DA453元。从实际部署固定策略加入分块负荷中心：25%小时/75%六小时中位，位置65%、中心化日扰动90%，保留25%原始预测。用分时样本而非全日比例表达相反误差，暂不扩大价格模型；未使用前次未部署提案。只有一天，不外推某块持续偏差，运行用前7天重估。',
 body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.35+.65*(.25*rm+.75*rb)[None]+.90*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.25,np.full(len(hf),.75/len(hf))])''')

record(BRANCH,WEEK,17,
 '017：当日DA MAE20.80元、价差方向错3小时，前三块残差接近0而末块-16.02；当前DA敏感性5345元高于负荷1560元。仅将DA中心化残差幅度0.70提高至0.90，保留位置、负荷和LT联合样本；较小日均误差仍可能在价差临界时有影响。当前LT贡献-229元并不能证明过度校准，不以其为删去LT的依据。仅一天，未来扰动按运行前7天估计。',
 edits=[('+.70*(d-dm[None])','+.90*(d-dm[None])')])

record(BRANCH,WEEK,18,
 '018：当日DA预测高估8.60元，四块实际减预测-7.27、-11.48、-11.39、-4.25均为负；当前DA敏感性2105元、负荷1961元。保留已部署加性负荷模型与DA中心化扰动，只把DA小时/六小时混合位置系数0.40提高到0.60，使运行估计能更多吸收一致方向偏差。负荷日内正负混合不作统一减量；仅一天不能断定跨日持续，位置仍取运行前7天。',
 edits=[('+.40*(.4*dm+.6*db)[None]','+.60*(.4*dm+.6*db)[None]')])

record(BRANCH,WEEK,19,
 '019：当日负荷实际/预测日均1.020，四块1.017、1.028、1.030、1.005均高于1；当前缺额4小时成本1195元、超额0，负荷输入敏感性1026元。保留小时中位权重0.30与中心化扰动0.85，将负荷六小时中位权重0.40提高至0.50、中性项0.30降至0.20，温和增强由历史确认的位置修正。只有一天不支持固定加量，DA模型不变，运行仍由前7天重估。',
 edits=[('.30*rm[None]+.40*rb[None]+.30+.85*(r-rm[None])','.30*rm[None]+.50*rb[None]+.20+.85*(r-rm[None])')])

record(BRANCH,WEEK,20,
 '020：当日DA MAE25.88元、价差方向错6小时，六小时残差-18.06、22.26、16.73、14.66方向有变；当前DA输入敏感性3582元明显高于负荷313元。仅将DA中心化日情景扰动0.80提高至1.00，保留平滑位置中心、负荷及LT模型，使历史中跨价差零点的情景不被额外缩小。仅一天不能认定未来全天低估，实际残差取运行前7天。',
 edits=[('+.80*(price_error[:,:,1]-price_center[None,:,1])','+1.00*(price_error[:,:,1]-price_center[None,:,1])')])

record(BRANCH,WEEK,21,
 '021：当日负荷实际/预测日均1.022，四块1.039、1.004、1.025、1.021均高于1；当前缺额6小时，负荷敏感性2472元高于DA1819元。保留负荷小时/六小时中心结构与75%扰动，将位置校准70%提高到80%、中性项30%降到20%；原始预测35%权重和价格模型均保留。超额成本1322元仍提示双侧风险，未硬加固定负荷；仅一天，位置从运行前7天重估。',
 edits=[('.30+.70*(.45*rm+.55*rb)[None]','.20+.80*(.45*rm+.55*rb)[None]')])

record(BRANCH,WEEK,22,
 '022：当日负荷日均比例约1，但四块1.018、0.980、1.013、0.989交替；当前仅2个超额小时却产生2262元成本，负荷敏感性3860元、DA3436元。保留分块中心与DA情景，将中心化负荷扰动由0.85改成1.00，使联合情景保留完整历史两侧幅度，原预测权重不变。不能由日均接近0忽略分时数量风险，也不能据一天断言未来下偏；运行用前7天。',
 edits=[('+.85*(r-rm[None])','+1.00*(r-rm[None])')])

record(BRANCH,WEEK,23,
 '023：当日负荷偏差0.018MW但MAE2.87MW，已部署两价策略仍有超额3小时、成本921元，当前负荷敏感性899元。原混合加性/比例负荷模型保留15%原值、85%位置中心，却只保留50%样本扰动；将load/center权重0.50/0.35改为0.70/0.15，位置总权重不变、扩大中心化负荷分散。保留DA和两价结构；单日不能证明均值过度校准，运行样本仍取前7天。',
 edits=[('.5*load+.35*center[None]+.15*current[None,:,0]','.70*load+.15*center[None]+.15*current[None,:,0]')])

record(BRANCH,WEEK,24,
 '024：当日负荷MAE5.70MW，首/第三六小时残差-4.29/+4.19MW，超额10小时成本2953元；固定及当前负荷贡献4456元，DA1460元且前三块DA预测偏高。从实际部署固定策略新写加性负荷/DA配对情景：负荷中心50%、扰动85%，DA六小时中心30%、扰动65%，原预测30%。同时保留正负负荷误差和DA尾块反向，不固定全天减量；未复用未部署提案，仅一天，运行用前7天。',
 body='''e = ha[:,:,0]-hf[:,:,0]
em = np.median(e,axis=0)
eb = np.repeat(np.median(e.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] = np.maximum(current[None,:,0]+.50*(.3*em+.7*eb)[None]+.85*(e-em[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.30*db[None]+.65*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')

record(BRANCH,WEEK,25,
 '025：当日固定策略超额15小时、成本3450元，正向曲线成本124011元；负荷/DA货币贡献4542/5070元、价差方向错4小时，负荷比例在06—17时偏低。从实际部署固定策略加入配对负荷和DA历史情景，并允许0/2000两段报价，用半量成交选项区分总申报与成交偏差；负荷位置70%、扰动85%，DA分块位置25%、扰动75%，原预测30%。不复用未部署提案；一天不足以证明未来偏差或收益，运行估计取前7天。',
 body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.30+.70*(.4*rm+.6*rb)[None]+.85*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.25*db[None]+.75*(d-dm[None]),0.)
return expected_two_price(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))],price_grid=np.array([0.,2000.]))''')

record(BRANCH,WEEK,26,
 '026：当日负荷实际/预测四块1.003、1.010、1.004、1.018均偏高，当前缺额10小时成本1124元、超额207元；当前负荷敏感性361元，LT虽低估1.90元但当前与固定货币贡献均0。维持以负荷为主的模型，仅把负荷混合中心位置权重70%升至85%、中性权重降至15%，保留扰动和35%原始预测。修正幅度由运行前7天决定；一天不能保证未来同向，未仅按LT的MAE扩展其模型。',
 edits=[('.30+.70*(.50*rm+.50*rb)[None]','.15+.85*(.50*rm+.50*rb)[None]')])

record(BRANCH,WEEK,27,
 '027：当日负荷MAE5.83MW、比例0.994，超额8小时成本7262元、缺额1766元；固定及当前负荷贡献8006元，DA700元。从实际部署固定策略新增负荷场景，40%小时/60%六小时中位中心取60%位置修正、完整保留中心化负荷扰动，原预测保留35%。主要处理上下边界的不确定性，不把日均偏低直接变成固定减量；未复用未部署价差提案。只有一天，运行负荷样本取前7天。',
 body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.40+.60*(.4*rm+.6*rb)[None]+(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.35,np.full(len(hf),.65/len(hf))])''')

record(BRANCH,WEEK,28,
 '028：当日负荷MAE5.93MW，六小时比例0.993、0.980、1.024、1.032前后反向；缺额/超额成本2384/2202元，当前负荷敏感性3290元。现有价差模型已保留90%中心化扰动；本次只把同日负荷扰动60%提高到85%，保留位置与价格配对，以表达双侧数量风险。固定LT负贡献不能证明过度校准，本次不据此改变价差模型；仅一天，未来情景仍取运行前7天。',
 edits=[('+.60*(r-rm[None])','+.85*(r-rm[None])')])

record(BRANCH,WEEK,29,
 '029：当日负荷MAE5.62MW、超额7小时成本2728元，固定及当前负荷贡献3881元；DA MAE25.84元、价差方向错5小时，六小时DA残差-3.70、18.50、-22.05、20.18交替，贡献2376元。从实际部署固定策略新写配对负荷与价差残差模型：负荷位置60%、扰动85%，价差混合中心30%、扰动90%，原预测30%。不固定价格单向移动；未复用未部署提案或添加单侧高负荷压力点，只有一天，运行用前7天。',
 body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
se = (ha[:,:,1]-ha[:,:,2])-(hf[:,:,1]-hf[:,:,2])
sm = np.median(se,axis=0)
sb = np.repeat(np.median(se.reshape(len(hf),4,6),axis=(0,2)),6)
spread = current[None,:,1]-current[None,:,2]+.30*(.35*sm+.65*sb)[None]+.90*(se-sm[None])
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.40+.60*(.5*rm+.5*rb)[None]+.85*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,1]-spread,0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')

record(BRANCH,WEEK,30,
 '030：当日负荷实际/预测日均1.023、四块均在1.018—1.030，缺额6小时/超额5小时；固定及当前负荷贡献2681元、DA2159元，DA分块正负反向且价差错3小时。从实际部署固定策略加入负荷位置85%、中心化扰动65%的平滑中心情景；DA只取20%六小时位置与70%中心化扰动，原预测30%。不添加未经当日证据支持的单侧尾点，不复用未部署提案；一天不能证明持续方向，运行用前7天估计。',
 body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.15+.85*(.3*rm+.7*rb)[None]+.65*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.20*db[None]+.70*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')

record(BRANCH,WEEK,31,
 '031：当日DA预测低估9.27元、MAE24.27元，四块实际减预测20.01、-4.31、8.71、12.67，固定及当前DA贡献3965元；负荷贡献2601元、超额8小时成本2046元。从实际部署固定策略加入配对情景，负荷比例仅60%校准，DA混合中位位置45%、中心化扰动85%，原预测保留30%。不把DA日均方向固定到每小时；未复用未部署提案。只有一天，所有运行残差由前7天估计。',
 body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.40+.60*r,0.)
x[:,:,2] = np.maximum(current[None,:,2]+.45*(.4*dm+.6*db)[None]+.85*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')

record(BRANCH,WEEK,32,
 '032：当日负荷比例1.005但缺额7小时/超额8小时，成本1643/4746元；固定及当前负荷贡献5112元高于DA1772元。从实际部署固定策略新增负荷情景，用45%小时/55%六小时中位中心、60%位置修正与90%中心化扰动，原始预测保留30%。双侧违约并存不宜仅按日均比例上移；本次以负荷分布处理非线性边界，未复用未部署提案。一天不足以判断持续性，运行用前7天。',
 body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.40+.60*(.45*rm+.55*rb)[None]+.90*(r-rm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')

record(BRANCH,WEEK,33,
 '033：当日负荷MAE6.02MW、日均比例0.999，第三六小时0.969而第二块1.021；当前超额5小时成本9269元、负荷敏感性9086元远高于DA1401元。保留负荷50%位置收缩与35%原预测情景，仅把中心化负荷扰动65%提高到95%，扩展上下边界情景，保留其与DA的历史配对。不能从近零日均偏差推断数量风险小，也不固定未来下调；仅一天，运行取前7天。',
 edits=[('+.65*(r-rm[None])','+.95*(r-rm[None])')])

record(BRANCH,WEEK,34,
 '034：当日DA MAE17.07元但价差方向错5小时，四块残差5.64、3.58、-11.98、-8.62；当前DA输入敏感性3717元，高于负荷1908元。保留两价结构及位置校准，把DA中心化残差85%提高至100%，让历史价差转向样本充分进入两段成交决策。LT的负贡献不用于推断过度校准，LT与负荷代码保持原结构。仅一天，不能保证方向延续，运行样本取前7天。',
 edits=[('+.85*(e[:,:,1]-dm[None])','+1.00*(e[:,:,1]-dm[None])')])

record(BRANCH,WEEK,35,
 '035：当日负荷日均比例1.006但超额成本4338元、缺额215元，固定及当前负荷贡献4341元；DA MAE26.39元、价差方向错4小时、贡献2026元。从实际部署固定策略加入负荷与DA配对场景：负荷混合中心50%、中心化扰动90%，DA六小时中心30%、扰动80%，原预测30%。以分布处理超额边界，同时纳入价格方向不确定性，不作固定下调；未复用未部署提案。单日证据，运行用前7天。',
 body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.50+.50*(.4*rm+.6*rb)[None]+.90*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.30*db[None]+.80*(d-dm[None]),0.)
return expected_cap(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))])''')

record(BRANCH,WEEK,36,
 '036：当日DA日均预测偏差-0.61元但MAE26.44元、价差方向错5小时，六小时残差0.67、14.05、-19.27、6.97反向；当前DA敏感性6410元高于负荷1681元。仅将DA中心化日情景扰动90%提高至100%，保持位置收缩、LT/负荷与两价结构及15%原预测权重。均值近零不代表临界价差风险小；仅一天不足以校准长期波动，实际分布仍使用运行前7天。',
 edits=[('+.90*(e[:,:,2]-price_center[None,:,1])','+1.00*(e[:,:,2]-price_center[None,:,1])')])

record(BRANCH,WEEK,37,
 '037：当日DA六小时残差-7.49、22.91、2.00、3.47分时不同，当前DA敏感性5993元高于负荷3508元，价差方向错3小时。将DA单独25%六小时中心改为40%强度的40%小时/60%六小时混合中位中心，保留65%中心化扰动和负荷模型，使运行校准可保留小时差异同时收缩。一天不能证明统一低估或未来规律，不把22.91元固化到时段；运行用前7天。',
 edits=[('+.25*db[None]+.65*(d-dm[None])','+.40*(.4*dm+.6*db)[None]+.65*(d-dm[None])')])

record(BRANCH,WEEK,38,
 '038：当日DA预测低估12.50元、MAE17.82元，四块实际减预测-2.64、21.46、8.31、22.87；当前DA敏感性827元略高于负荷610元，已部署两价策略仅1个超额小时。保持对数负荷与价格情景扰动，仅把DA混合中位位置45%提高至60%，温和纳入三个时块的同向证据。首块反向和单日窗口均限制外推，实际中心仍用运行前7天估计。',
 edits=[('+.45*(.35*dm+.65*db)[None]','+.60*(.35*dm+.65*db)[None]')])

record(BRANCH,WEEK,39,
 '039：当日DA预测高估7.21元，后三块实际减预测-1.90、-20.44、-7.55，首块仅1.03；当前DA输入敏感性3906元高于负荷2053元。保留混合负荷模型与80%DA中心化扰动，将DA小时/六小时中心位置系数25%升至45%，加强历史确认的分时偏差而非固定全天降价。当前LT负贡献不证明过度校准；只有一天，位置仍从运行前7天取得。',
 edits=[('+.25*(.5*dm+.5*db)[None]','+.45*(.5*dm+.5*db)[None]')])

record(BRANCH,WEEK,40,
 '040：当日负荷比例1.016、四块1.030、1.002、1.011、1.022，当前负荷敏感性282元且仅1个轻微超额小时；DA MAE4.02元、价差方向无误，固定DA贡献0、当前-98元。保持价格与两价结构，将负荷90%小时位置拆为55%小时/35%六小时中心，仍保留10%中性收缩和80%中心化扰动，作小幅平滑调整。负DA贡献本身不证明过度校准；只有一天，运行位置用前7天。',
 edits=[('    x[:,:,0] *= np.maximum(.80*r+.10*np.median(r,axis=0)[None]+.10,0.)','    rm = np.median(r,axis=0)\n    rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)\n    x[:,:,0] *= np.maximum(.10+.55*rm[None]+.35*rb[None]+.80*(r-rm[None]),0.)')])

record(BRANCH,WEEK,41,
 '041：当日固定策略缺额6小时/超额8小时，成本1009/5210元，正向曲线成本124277元；负荷/DA贡献5992/3972元，分块负荷有正有负、价差方向错3小时。从已部署固定策略加入负荷位置65%、扰动85%与DA混合位置35%、扰动85%的配对情景，原预测30%，并用0/2000两段报价允许半量成交以分别处理申报与成交边界。未复用未部署提案；单日不能承诺改善，运行样本取前7天。',
 body='''r = safe_ratio(ha[:,:,0],hf[:,:,0])
rm = np.median(r,axis=0)
rb = np.repeat(np.median(r.reshape(len(hf),4,6),axis=(0,2)),6)
d = ha[:,:,2]-hf[:,:,2]
dm = np.median(d,axis=0)
db = np.repeat(np.median(d.reshape(len(hf),4,6),axis=(0,2)),6)
x = np.repeat(current[None],len(hf),axis=0)
x[:,:,0] *= np.maximum(.35+.65*(.35*rm+.65*rb)[None]+.85*(r-rm[None]),0.)
x[:,:,2] = np.maximum(current[None,:,2]+.35*(.4*dm+.6*db)[None]+.85*(d-dm[None]),0.)
return expected_two_price(current,upper,np.concatenate([current[None],x]),np.r_[.30,np.full(len(hf),.70/len(hf))],price_grid=np.array([0.,2000.]))''')

record(BRANCH,WEEK,42,
 '042：当日DA预测低估18.62元、MAE36.02元，六小时实际减预测52.62、-6.68、12.14、16.38；当前DA输入敏感性4050元高于负荷808元。保留两价、负荷及DA扰动结构，将DA混合中位位置修正从35%提高至50%，温和吸收三块同向低估，但由分时中心保留第二块反向可能。一天不足以认定首块大误差会持续，位置按运行前7天重估，原预测25%权重保留。',
 edits=[('+.35*(.4*dm+.6*db)[None]','+.50*(.4*dm+.6*db)[None]')])

record(BRANCH,WEEK,43,
 '043：当日DA日均预测偏差-1.33元而MAE19.55元，四块残差2.79、11.04、-19.64、11.12分时反向；当前DA敏感性2932元高于负荷601元。现有DA已保留完整中心化扰动，本次只把位置中心内小时/六小时权重60%/40%改为35%/65%，保留55%位置总强度、报价与负荷模型。采用更平滑的分块中心表达局部方向，不由单日断定原校准过强；运行仍用前7天。',
 edits=[('+.55*(.6*dm+.4*db)[None]','+.55*(.35*dm+.65*db)[None]')])

record(BRANCH,WEEK,44,
 '044：当日DA预测低估12.12元，六小时残差9.33、26.09、16.75、-3.69，当前DA敏感性4555元高于负荷1643元；LT虽全天高估但当前货币敏感性仅58元。仅把DA混合小时/六小时中位位置强度50%提高至65%，保留80%扰动、负荷及原预测20%权重。第三块之后存在反向，不能固定全天上移；只有一天，运行中心由前7天估计。',
 edits=[('+.5*(.6*dm+.4*db)[None]','+.65*(.6*dm+.4*db)[None]')])

record(BRANCH,WEEK,45,
 '045：当日DA MAE24.98元、价差方向错3小时，六小时残差8.86、-12.06、5.90、9.15有反向；当前DA输入敏感性2234元高于负荷811元。保留现有分块优先的位置校准，仅把DA中心化情景扰动75%提高到90%，减少对历史跨价差零点样本的缩小。负荷两侧罚项已较小而不作统一减量，LT负贡献不作为过度校准证据；单日窗口，运行样本仍取前7天。',
 edits=[('+.75*(d-dm[None])','+.90*(d-dm[None])')])

record(BRANCH,WEEK,46,
 '046：当日负荷比例0.998但四块1.008、1.009、0.983、0.992前后相反；已部署两价策略超额3小时成本2898元、无缺额，当前负荷敏感性2971元高于DA2218元。保留加性负荷中心和价格模型，将负荷中心化MW扰动80%提高至100%，表达分时边界的不确定性，保持25%原预测权重。不是把日均轻微高估外推为固定减量；只有一天，运行扰动来自前7天。',
 edits=[('+.80*(e[:,:,0]-np.median(e[:,:,0],axis=0)[None])','+1.00*(e[:,:,0]-np.median(e[:,:,0],axis=0)[None])')])

record(BRANCH,WEEK,47,
 '047：当日负荷预测高估22.07MW、MAE27.73MW，四块实际/预测0.913、1.048、0.855、0.859；固定负荷贡献49647元，而当前输入敏感性2862元，不能把两者当部署后悔值。当前缺额/超额成本2180/6434元；在既有混合加性/比例校准基础上仅将负荷中心系数90%提高至95%，同时改动历史情景与中心情景，保留90%扰动。避免由大原始误差重新全幅改写；仅一天且第二块反向，运行用前7天。',
 edits=[('.90*load_center','.95*load_center')])

record(BRANCH,WEEK,48,
 '048：当日LT预测低估1.52元、四块残差1.39、1.05、1.56、2.06均正，DA中间两块残差-16.59/-25.08；固定LT贡献838元但当前LT敏感性-856元，符号变化提示与其他输入的相互作用，不能称过度校准。当前模型没有LT情景，本次补入50%小时中位位置与65%中心化LT残差，与现有负荷/DA按同日配对；保留原模型及20%原预测情景。只有一天，运行参数由前7天估计。',
 edits=[('    x[:,:,2] = np.maximum(current[None,:,2]+.50*(.35*dm+.65*db)[None]+.75*(d-dm[None]),0.)','    x[:,:,2] = np.maximum(current[None,:,2]+.50*(.35*dm+.65*db)[None]+.75*(d-dm[None]),0.)\n    lt_error = ha[:,:,1]-hf[:,:,1]\n    lt_center = np.median(lt_error,axis=0)\n    x[:,:,1] = np.maximum(current[None,:,1]+.50*lt_center[None]+.65*(lt_error-lt_center[None]),0.)')])

record(BRANCH,WEEK,49,
 '049：当日DA MAE33.19元而日均偏差5.03元，价差方向错7小时；固定DA贡献10850元、当前DA输入敏感性12655元，高于负荷2099元。保留已有双侧价差压力情景及其权重，只把配对历史情景的中心化DA扰动85%提高至100%，完整保留历史残差幅度，不以小幅日均高估替代较大的方向不确定性。单日不足以认定长期波动或收益，运行仍用前7天。',
 edits=[('+.85*(e[:,:,2]-dm[None])','+1.00*(e[:,:,2]-dm[None])')])

record(BRANCH,WEEK,50,
 '050：当日负荷比例0.988，前三个六小时块0.979、0.983、0.981而末块1.009；当前超额3小时成本2312元、无缺额，负荷敏感性1827元高于DA1277元。保留三小时分块与85%中心化扰动，将负荷中心位置80%提高到90%、中性项20%降至10%，由历史分时修正吸收多数时块的高估，同时允许末块反向。LT负贡献不证明过度校准；一天不足以外推方向，运行仍取前7天。',
 edits=[('.80*block[None]+.20+.85*(r-rm[None])','.90*block[None]+.10+.85*(r-rm[None])')])
