"""Kov: week 39, explicit per-case authorship; no strategy search or evaluation."""
from record_fourteen_day_proposals import record

BRANCH='with_attribution'
WEEK=39
NOTE='；六日样本不保证持续，归因仅是受控输入敏感性，负贡献不直接解释为过度校准；仅提交一次，不读取留后结果。'

def edit(sid,evidence,edits):
    record(BRANCH,WEEK,sid,evidence+NOTE,edits=edits,source_kind='previous_strategy.py')

def body(sid,evidence,code):
    record(BRANCH,WEEK,sid,evidence+NOTE,body=code)

edit(1,'负荷比六日0.9424—0.9454且日前残差全部负；日前固定归因86472元、当前敏感性24276元。保留稳定负荷校准，将日前块中心系数0.85升至1.00，仍保留残差情景，增强重复负偏差修正',[
 ('.85*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)','1.00*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])
edit(2,'负荷比六日1.0784—1.0961，日前实际减预测15.23—41.66且末日较小；固定负荷归因46304元、日前12170元。保留负荷与日前中心，在日前加入0.45倍逐日去中心残差，避免仅用单中心表达六日价格变动',[
 ('out[:,:,2] += .85*n/(n+2.)*','out[:,:,2] += .45*(e-e.mean(axis=0))+.85*n/(n+2.)*')])
edit(3,'日前四块残差4.11、-26.15、-60.07、19.07，日均最近四日为负但不外推趋势；日前固定归因290198元、当前218905元。将既有日前块均值权重0.50升至0.75，保留去中心残差与全日平滑，强化已观测时段差异',[
 ('+.50*block_price','+.75*block_price')])
body(4,'六日负荷比0.9975—1.0167、五日大于1，日前日均残差-3.63—4.90不稳定；固定负荷归因30116元高于日前7497元。由固定改为0.60倍四块负荷比校准并按n/(n+2)收缩，价格保留输入，避免把细小价格摆动当偏差', '''n = len(hf)
r = safe_ratio(ha[:,:,0].reshape(n,4,6).sum(axis=2),hf[:,:,0].reshape(n,4,6).sum(axis=2))-1
center = .60*n/(n+2.)*np.repeat(np.median(r,axis=0),6)
out = current.copy()
out[:,0] = np.maximum(0,current[:,0]*(1+center))
return expected_cap(current,upper,out[None])''')
edit(5,'负荷日均正负交错，日前日均-33.00—35.24、四块15.91、-10.52、-34.82、33.65；日前当前敏感性163129元。前版仅有负荷残差情景，本次加入0.75倍同日同小时日前去中心残差，保持两者历史配对和原有块中心',[
 ('    return expected_cap(current,upper,np.concatenate([out[None],joint]),np.r_[2.,np.ones(n)])','    joint[:,:,2] += .75*(e[:,:,2]-e[:,:,2].mean(axis=0))\n    return expected_cap(current,upper,np.concatenate([out[None],joint]),np.r_[2.,np.ones(n)])')])
edit(6,'负荷比0.9973—1.0037接近1，日前四块-0.26、-9.82、-42.41、-16.96且五日均值为负；日前固定归因160557元、当前103267元。日前中心增加0.20倍小时中位残差并把块权重0.60降至0.45，保留经验分散度以表达块内形状',[
 ('+.15*e.mean()+.60*block','+.15*e.mean()+.45*block+.20*np.median(e,axis=0)')])
body(7,'六日负荷比均高于1，为1.0562—1.1145，四块实际负荷增量6.28—13.66；固定负荷归因211995元远高于日前28235元。由固定改为0.90倍负荷四块中位比校准及0.40倍去中心比例残差，短历史收缩，价格暂保留原输入', '''n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.60,1.40)-1
block = np.repeat(np.median(safe_ratio(ha[:,:,0].reshape(n,4,6).sum(axis=2),hf[:,:,0].reshape(n,4,6).sum(axis=2))-1,axis=0),6)
center = .90*n/(n+1.)*block
out = np.repeat(current[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+center+.40*(r-r.mean(axis=0))))
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+center))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')
edit(8,'六日负荷比0.9214—0.9357稳定低于1，固定负荷归因269042元、当前78945元；日前归因仅4657元。将负荷块中心与小时中位比按0.70/0.30混合，使校准可表达块内差异，维持原日前中心，不用负日前敏感性推断过校准',[
 ('    out = np.repeat(current[None],n,axis=0)','    center = .70*center+.30*n/(n+.10)*np.median(r,axis=0)\n    out = np.repeat(current[None],n,axis=0)')])
edit(9,'负荷比1.0002—1.0034很小，日前日均-67.10—7.82、四块-45.44、-39.13、-23.93、6.33；日前固定归因258093元、当前204092元。日前块中心由纯中位数改为中位数与均值各半，保留原强度与残差情景，让反复负价格误差的幅度进入中心',[
 ('np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)','np.repeat(.50*np.median(e.reshape(n,4,6).mean(axis=2),axis=0)+.50*e.reshape(n,4,6).mean(axis=(0,2)),6)')])
edit(10,'六日负荷比0.9773—0.9890均低于1，日前均值稳定在-36.25—-33.32；负荷固定归因82654元、当前39431元。前版锚点仅改价格，现为锚点加入与残差情景一致的0.40块均值加0.40全局负荷比中心，消除锚点未校准负荷的混合',[
 ('    anchor = current.copy()','    anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]*(1+.40*np.repeat(r.reshape(n,4,6).mean(axis=(0,2)),6)+.40*r.mean()))')])

edit(11,'负荷六日日均实际减预测均负，为-15.74—-6.93，四块均约-11至-13；负荷固定归因241584元、当前169394元。将原加性负荷中心0.70*n/(n+2)改为0.90*n/(n+1)，提高重复负偏差的校准比例，保留日内残差与原价格处理',[
 ('.70*n/(n+2.)*center','.90*n/(n+1.)*center')])
edit(12,'日前日均-57.37—46.01交错，四块5.23、-7.82、-36.64、34.32；日前固定归因256253元、当前227747元。保持联合经验残差，将日前块中位中心0.55升至0.75，仍按n/(n+2)收缩，不用全日统一偏移覆盖异号时段',[
 ('+.55*n/(n+2.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)','+.75*n/(n+2.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])
edit(13,'负荷比0.9950—0.9957稳定小于1，日前六日日均均负且第三块-65.37；日前固定归因393640元、当前284797元。保留价格残差，将日前块中位中心0.65升至0.85，仍与0.25全日中心共同受n/(n+2)收缩',[
 ('+.65*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)','+.85*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])
edit(14,'六日负荷比1.0087—1.0302均大于1，固定负荷归因40832元、当前34929元；日前均值20.22—27.47已由前版修正。负荷中心系数由0.85升至1.00并保留n/(n+1)收缩，价格和残差结构保持原案设定',[
 ('center = .85*n/(n+1.)','center = 1.00*n/(n+1.)')])
body(15,'负荷日均-1.63—1.83接近零但固定负荷归因102546元，日前六日均负为-14.87—-4.09；仅用全局负荷偏移会忽略分散。由固定改为0.70倍加性去中心负荷残差及0.35倍四块中位中心，日前采用0.70倍全日中位偏移并短历史收缩', '''n = len(hf)
d = ha[:,:,0]-hf[:,:,0]
e = ha[:,:,2]-hf[:,:,2]
center = .35*n/(n+2.)*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]+center)
anchor[:,2] += .70*n/(n+2.)*np.median(e.mean(axis=1))
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]+center+.70*(d-d.mean(axis=0)))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')
body(16,'负荷日均-0.91—1.95变化，日前六日均正但由24—29降至末日2.72，不外推下降；负荷固定归因41974元、日前9387元。由固定引入0.45倍加性负荷残差、0.40倍块中位中心及0.45倍全日日前中位偏移，中心均短历史收缩', '''n = len(hf)
d = ha[:,:,0]-hf[:,:,0]
e = ha[:,:,2]-hf[:,:,2]
center = .40*n/(n+2.)*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]+center)
anchor[:,2] += .45*n/(n+2.)*np.median(e.mean(axis=1))
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]+center+.45*(d-d.mean(axis=0)))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')
edit(17,'负荷比0.9978—1.0011无明显方向，日前六日均值均负、末块-15.51；日前固定归因32706元、当前21221元。将日前块中心0.75升至0.90，保留n/(n+2)收缩、0.80残差与长期价格小幅修正',[
 ('+.75*n/(n+2.)*np.repeat(np.median(e[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6)','+.90*n/(n+2.)*np.repeat(np.median(e[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6)')])
edit(18,'六日负荷加性均值均负-21.74—-6.18而简单比例首日大于1，继续采用加性误差；负荷固定归因374536元、当前157782元。负荷中心由0.85块中位改为0.60块中位加0.30小时中位，锚点同步，使时段差异更细且保留日际分散',[
 ('.85*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)','.60*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)+.30*np.median(d,axis=0)')])
body(19,'负荷比六日0.9795—0.9926均低于1，日前日均交错且末日-111.18显著偏离其余日；固定归因负荷63867元、日前195254元。由固定引入0.80倍负荷块中位比中心与0.40倍残差，日前用0.50倍块中位中心和0.65倍配对去中心残差，不把末日直接设为未来均值', '''n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.60,1.40)-1
e = ha[:,:,2]-hf[:,:,2]
lc = .80*n/(n+1.)*np.repeat(np.median(safe_ratio(ha[:,:,0].reshape(n,4,6).sum(axis=2),hf[:,:,0].reshape(n,4,6).sum(axis=2))-1,axis=0),6)
pc = .50*n/(n+2.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+lc))
anchor[:,2] += pc
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+lc+.40*(r-r.mean(axis=0))))
out[:,:,2] += .65*(e-e.mean(axis=0))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')
edit(20,'负荷实际减预测最近四日均负-8.44、-0.97、-5.70、-4.64，四块均负而比例首日1.1122与加性日均0.52差异明显；负荷固定归因239921元、当前179183元。继续加性表示，将块中心0.60升至0.80，保留n/(n+3)收缩和0.95残差',[
 ('n/(n+3.)*(.60*np.repeat','n/(n+3.)*(.80*np.repeat')])

edit(21,'日前日均-28.56—-21.55稳定且前版修正后的日前输入敏感性仅102元；负荷均值近零但当前负荷敏感性7324元。保留价格校准，把负荷去中心比例残差0.65增至0.85，增强小时误差分散而不另加负荷方向偏移',[
 ('1+.65*(r-r.mean(axis=0))','1+.85*(r-r.mean(axis=0))')])
edit(22,'日前四块残差28.04、-42.75、-104.10、46.84，六日日均正负交错；日前固定归因251088元、当前181439元。把日前块间形状系数0.30升至0.55并给锚点加同一形状，保持原全局中位中心和配对残差，避免锚点抹平明显异号时段',[
 ('+.30*(np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)-e.mean())','+.55*(np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)-e.mean())'),
 ('    anchor[:,2] += shift','    anchor[:,2] += shift+.55*(np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)-e.mean())')])
edit(23,'日前日均50.39、-25.67、21.73、11.68、-43.87、-105.90幅度变化大，四块异号；日前固定归因242809元、当前134627元。将日前块中心从纯均值改为均值与逐日块中位数各半，锚点自动同步，保留全部去中心残差而不把末日冲击全部当均值',[
 ('    b = np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)','    b = np.repeat(.50*e.reshape(n,4,6).mean(axis=(0,2))+.50*np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])
edit(24,'负荷比1.0156—1.0194稳定，日前六日均负但-32.33与-34.88分散在首日和第五日，不构成单向趋势；日前固定归因37170元、当前6481元。移除残差情景独有的0.20最近三日减全期偏移，使情景与锚点采用同一稳健价格中心，保留其余校准',[
 ('+.20*(e[-min(n,3):].mean()-e.mean())','')])
edit(25,'日前六日日均6.53—9.76稳定正偏差，负荷末两日1.0781与0.9741异动；日前固定归因10692元、当前11393元。保留负荷稳健中位中心，将日前全日中位偏移0.50升至0.85并保留n/(n+2)收缩及残差，响应更重复的价格信号',[
 ('anchor[:,2] += .50*n/(n+2.)','anchor[:,2] += .85*n/(n+2.)')])
edit(26,'负荷比0.9933—0.9962稳定小于1已校准，日前日均-3.44—13.51交错，四块0.18、6.96、-5.78、6.43；日前当前敏感性19486元。为日前增加0.45*n/(n+2)倍块中位相对全日中心的形状修正，锚点同步，保留全日稳健偏移和残差',[
 ('    out[:,:,2] += .90*(e-e.mean(axis=0))','    shape = .45*n/(n+2.)*(np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)-np.median(e.mean(axis=1)))\n    out[:,:,2] += .90*(e-e.mean(axis=0))+shape\n    anchor[:,2] += shape')])
edit(27,'日前四块17.12、-40.10、-22.68、5.15，方向错误每日至少3小时，固定日前归因234258元、当前197416元。前版仅全日价格中心，本次改为0.15全日中位加0.55块中位并整体n/(n+2)收缩，锚点同步，保留负荷处理和价格分散',[
 ('price_center = .35*n/(n+2.)*np.median(e.mean(axis=1))','price_center = n/(n+2.)*(.15*np.median(e.mean(axis=1))+.55*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6))')])
body(28,'负荷比六日1.0234—1.0343且日前六日均值-33.17—-19.16均负；固定归因负荷25909元、日前47515元。由固定改为0.85负荷块中位比与0.80日前块中位中心、均按n/(n+1)收缩，并保留0.40负荷和0.50日前配对残差，长期价作0.70短历史校准', '''n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.70,1.30)-1
e = ha[:,:,2]-hf[:,:,2]
lc = .85*n/(n+1.)*np.repeat(np.median(safe_ratio(ha[:,:,0].reshape(n,4,6).sum(axis=2),hf[:,:,0].reshape(n,4,6).sum(axis=2))-1,axis=0),6)
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+lc))
anchor[:,1] += .70*n/(n+2.)*np.median((ha[:,:,1]-hf[:,:,1]).mean(axis=1))
anchor[:,2] += .80*n/(n+1.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+lc+.40*(r-r.mean(axis=0))))
out[:,:,2] += .50*(e-e.mean(axis=0))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')
edit(29,'负荷比六日0.9390—0.9444且加性误差均负，日前日均正负交错；固定负荷归因203300元、当前63849元。前版锚点负荷未校准，本次替换为采用与情景一致的n/(n+0.5)*(0.80块中心+0.10全局均值)负荷锚点，价格锚点保留原预测',[
 ('    return expected_cap(current,upper,np.concatenate([current[None],out]),np.r_[2.,np.ones(n)])','    anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]+n/(n+.5)*(.80*b+.10*d.mean()))\n    return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])')])
edit(30,'负荷比1.0204—1.0232稳定，日前四块16.31、-75.55、-37.87、-7.69而末日日均转正；日前固定归因286498元、当前207181元。将日前块中位中心0.65升至0.85、保留n/(n+2)收缩和0.85残差，强化时段信号且不外推末日翻转',[
 ('price_center = .65*n/(n+2.)','price_center = .85*n/(n+2.)')])

edit(31,'日前六日日均-81.65—-36.98均负，四块-66.36、-81.68、-80.30、-15.22；日前固定归因502024元、当前341437元。日前中心由0.35全日加0.50块改为0.20全日加0.80块，仍按n/(n+1)收缩，增强重复时段偏差并减少全日均摊',[
 ('(.35*np.median(e.mean(axis=1))+.50*np.repeat','(.20*np.median(e.mean(axis=1))+.80*np.repeat')])
body(32,'负荷六日比1.0166—1.0270均正偏，日前六日日均稳定-12.91—-10.57；固定负荷归因38077元、日前4836元。由固定加入0.85负荷块中位比中心和0.40负荷残差、日前0.70全日中位偏移，中心短历史收缩，优先修正重复负荷低预测', '''n = len(hf)
r = np.clip(safe_ratio(ha[:,:,0],hf[:,:,0]),.70,1.30)-1
lc = .85*n/(n+1.)*np.repeat(np.median(safe_ratio(ha[:,:,0].reshape(n,4,6).sum(axis=2),hf[:,:,0].reshape(n,4,6).sum(axis=2))-1,axis=0),6)
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]*(1+lc))
anchor[:,2] += .70*n/(n+2.)*np.median((ha[:,:,2]-hf[:,:,2]).mean(axis=1))
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]*(1+lc+.40*(r-r.mean(axis=0))))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')
edit(33,'日前日均5.95—27.67六日均正，四块25.77、10.89、9.45、27.04；日前固定归因17075元、当前15795元。保持中心总强度0.90，将全日中位偏移改为0.40全日中位加0.50块中位并继续n/(n+2)收缩，锚点同步反映首尾时段较大误差',[
 ('shift = .90*n/(n+2.)*np.median((ha[:,:,2]-hf[:,:,2]).mean(axis=1))','shift = n/(n+2.)*(.40*np.median((ha[:,:,2]-hf[:,:,2]).mean(axis=1))+.50*np.repeat(np.median((ha[:,:,2]-hf[:,:,2]).reshape(n,4,6).mean(axis=2),axis=0),6))')])
edit(34,'负荷日均前三日-2.98、-10.01、-1.00而后三日9.13、2.33、6.37，六日不足以外推趋势；负荷当前敏感性189185元，日前偏差-40.43—-36.82已被校准。负荷中心总强度0.40不变，改为0.20块中位加0.20小时中位，增强块内结构而不追逐末三日',[
 ('+.40*n/(n+2.)*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)','+n/(n+2.)*(.20*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)+.20*np.median(d,axis=0))')])
edit(35,'负荷比1.0168—1.0191稳定，日前日均30.22至-81.21正负交错，第三块均值-50.21；日前固定归因334724元、当前209170元。日前块中心由纯中位改为0.60中位加0.40均值，保留n/(n+2)、0.95强度与全经验残差，使大幅误差影响中心但不完全支配',[
 ('b = n/(n+2.)*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)','b = n/(n+2.)*np.repeat(.60*np.median(e.reshape(n,4,6).mean(axis=2),axis=0)+.40*e.reshape(n,4,6).mean(axis=(0,2)),6)')])
edit(36,'负荷比0.9818—1.0911波动，负荷加性日均-5.84—9.91，四块均值0.74—3.01；负荷固定归因169479元、当前136295元。将比例负荷情景改为0.85倍加性去中心残差与0.35倍块中位中心并短历史收缩，保留同日价格残差配对，减少低分母比例对负荷表达的影响',[
 ('    center = .25*n/(n+2.)*np.median(r.mean(axis=1))','    d = ha[:,:,0]-hf[:,:,0]\n    center = .35*n/(n+2.)*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)'),
 ('out[:,:,0] = np.maximum(0,current[None,:,0]*(1+center+.75*(r-r.mean(axis=0))))','out[:,:,0] = np.maximum(0,current[None,:,0]+center+.85*(d-d.mean(axis=0)))')])
edit(37,'日前六日均负-35.84—-29.14，四块-41.46、-44.34、-30.10、-17.62；日前固定归因75943元、当前45705元。保持中心总强度0.95，将0.75全日加0.20块改为0.35全日加0.60块，保持n/(n+1)收缩、负荷与残差，减少末块被统一负偏移拉低',[
 ('(.75*np.median(e.mean(axis=1))+.20*np.repeat','(.35*np.median(e.mean(axis=1))+.60*np.repeat')])
edit(38,'日前日均-51.09—43.83变动，四块54.15、-36.67、-45.90、20.34明显异号；日前固定归因265162元、当前211568元。前版情景含0.40块均值而锚点仅含全局中位，本次锚点补入同一0.40块形状，使中心一致，保留全部经验残差',[
 ('    anchor[:,2] += .30*np.median(e.mean(axis=1))','    anchor[:,2] += .30*np.median(e.mean(axis=1))+.40*np.repeat(e.reshape(n,4,6).mean(axis=(0,2)),6)')])
edit(39,'日前六日日均-12.27—-10.16稳定且当前敏感性1119元；负荷比0.9885—1.0030、加性均值近零但当前负荷敏感性25931元。把负荷去中心加性残差系数0.90升至1.00，保留中心与价格校准，强化已观测小时分散而不增加全日偏移',[
 ('current[None,:,0]+.90*(d-d.mean(axis=0))','current[None,:,0]+1.00*(d-d.mean(axis=0))')])
edit(40,'负荷六日比1.0055—1.0477均大于1、四块增量1.44—4.76；负荷固定归因92269元、当前80100元。原块中心使用小时比例平均，现用每块实际负荷之和除预测之和再取日间中位，保留0.75强度、n/(n+1)与残差，使块校准按电量加权',[
 ('np.repeat(np.median(r.reshape(n,4,6).mean(axis=2),axis=0),6)','np.repeat(np.median(safe_ratio(ha[:,:,0].reshape(n,4,6).sum(axis=2),hf[:,:,0].reshape(n,4,6).sum(axis=2))-1,axis=0),6)')])

edit(41,'日前六日日均均负-78.53—-4.07，四块-3.00、-42.38、-85.34、-8.43；日前固定归因277989元、当前249465元。把日前块中位中心0.70升至0.90，维持n/(n+2)收缩与完整残差，使中间时段的重复负偏差进入中心',[
 ('pc = .70*n/(n+2.)','pc = .90*n/(n+2.)')])
edit(42,'日前首日正36.91而后五日负，四块39.51、-5.86、-69.91、-40.06；日前固定归因394214元、当前290191元。保持中心总强度0.85与n/(n+1)，由纯全日中位改为0.25全日加0.60块中位，避免首块被全日负值覆盖',[
 ('pc = .85*n/(n+1.)*np.median(e[:,:,2].mean(axis=1))','pc = n/(n+1.)*(.25*np.median(e[:,:,2].mean(axis=1))+.60*np.repeat(np.median(e[:,:,2].reshape(n,4,6).mean(axis=2),axis=0),6))')])
edit(43,'负荷六日日均-0.50—0.15、比例0.9974—1.0011方向很小；固定负荷归因17856元、当前10549元，而两类价格固定贡献各仅约7元。将加性负荷去中心残差0.85升至1.00，保持零负荷中心和既有价格处理，着重表达小时分散',[
 ('current[None,:,0]+.85*(d-d.mean(axis=0))','current[None,:,0]+1.00*(d-d.mean(axis=0))')])
edit(44,'六日负荷比五日低于1，为0.9721—1.0021，四块加性均值均负；固定负荷归因55251元、当前44106元。前版负荷只有去中心残差，本次增加0.75*n/(n+2)倍电量加权块中位比中心并同步锚点，保留原价格分散',[
 ('    out = np.repeat(current[None],n,axis=0)','    lc = .75*n/(n+2.)*np.repeat(np.median(safe_ratio(ha[:,:,0].reshape(n,4,6).sum(axis=2),hf[:,:,0].reshape(n,4,6).sum(axis=2))-1,axis=0),6)\n    out = np.repeat(current[None],n,axis=0)'),
 ('1+.90*(r-r.mean(axis=0))','1+lc+.90*(r-r.mean(axis=0))'),
 ('    anchor = current.copy()','    anchor = current.copy()\n    anchor[:,0] = np.maximum(0,current[:,0]*(1+lc))')])
edit(45,'负荷比0.9310—0.9451已作负校准；日前六日日均全负-59.36—-7.34，四块-3.95、-68.95、-54.56、-22.81；日前固定归因386956元、当前292455元。将日前块中位中心0.65升至0.90，保留n/(n+2)、原负荷中心和全部日前残差',[
 ('pc = .65*n/(n+2.)','pc = .90*n/(n+2.)')])
edit(46,'日前六日均负-39.96—-30.02，四块-37.65、-30.32、-42.99、-29.14；日前固定归因52993元、当前17224元。保持价格中心总强度0.80，改成0.40全日中位加0.40块中位，情景和锚点同步，反映第三块较深负偏差',[
 ('.80*np.median(e.mean(axis=1))','.40*np.median(e.mean(axis=1))+.40*np.repeat(np.median(e.reshape(n,4,6).mean(axis=2),axis=0),6)')])
edit(47,'负荷日均-5.66—4.96跨零，四块1.96、1.57、-3.14、-2.87异号；固定负荷归因146100元、当前111700元而日前仅4719元。负荷中心由0.45块均值加0.20全局改为0.65块均值加0.10全局，锚点同步并保留配对残差，增加时段结构权重',[
 ('.45*b_load+.20*load_error.mean()','.65*b_load+.10*load_error.mean()')])
edit(48,'负荷比0.9947—1.0077、日均-1.24—1.25，固定负荷归因35192元、当前17144元；价格固定贡献各约7元。使负荷锚点采用与情景一致的0.35全局均值+0.30日均中位+0.15块均值，修正锚点中心差异，保持残差和价格不变',[
 ('current[:,0]+.25*d.mean()+.25*np.median(d.mean(axis=1))','current[:,0]+.35*d.mean()+.30*np.median(d.mean(axis=1))+.15*b')])
edit(49,'负荷日均第二日17.78而其余日-4.47—1.11，比例第二日1.2176且第五日1.0794对应加性仅0.71；负荷固定归因106721元、当前78899元。以0.50*n/(n+2)倍加性块中位中心及0.80倍加性去中心残差替换裁剪比例负荷表示，锚点同步，保留价格处理',[
 ('    lc = .50*n/(n+2.)*np.median(r.mean(axis=1))','    d = ha[:,:,0]-hf[:,:,0]\n    lc = .50*n/(n+2.)*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)'),
 ('anchor[:,0] = np.maximum(0,current[:,0]*(1+lc))','anchor[:,0] = np.maximum(0,current[:,0]+lc)'),
 ('out[:,:,0] = np.maximum(0,current[None,:,0]*(1+lc+.70*(r-r.mean(axis=0))))','out[:,:,0] = np.maximum(0,current[None,:,0]+lc+.80*(d-d.mean(axis=0)))')])
body(50,'负荷加性日均15.29、-0.02、6.11、9.33、-4.41、0.85有明显变动而四块均值均正；固定负荷归因136556元远高于日前8839元，日前六日日均均正。由固定加入0.60倍加性块中位中心和0.85倍同小时残差，日前0.50全日中位偏移，中心按n/(n+2)收缩，不外推首日高负荷', '''n = len(hf)
d = ha[:,:,0]-hf[:,:,0]
e = ha[:,:,2]-hf[:,:,2]
lc = .60*n/(n+2.)*np.repeat(np.median(d.reshape(n,4,6).mean(axis=2),axis=0),6)
anchor = current.copy()
anchor[:,0] = np.maximum(0,current[:,0]+lc)
anchor[:,2] += .50*n/(n+2.)*np.median(e.mean(axis=1))
out = np.repeat(anchor[None],n,axis=0)
out[:,:,0] = np.maximum(0,current[None,:,0]+lc+.85*(d-d.mean(axis=0)))
return expected_cap(current,upper,np.concatenate([anchor[None],out]),np.r_[2.,np.ones(n)])''')
