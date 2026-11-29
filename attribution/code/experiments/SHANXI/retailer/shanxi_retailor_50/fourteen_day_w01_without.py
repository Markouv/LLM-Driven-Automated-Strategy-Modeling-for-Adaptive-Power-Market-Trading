"""Kov: week 01, without attribution; fifty explicitly authored case decisions.
Only prepared six-day feedback and each case's as-of fixed strategy were read.
This script records decisions; it never executes a policy or compares returns.
"""
from record_fourteen_day_proposals import record

BRANCH = 'without_attribution'
WEEK = 1

record(BRANCH, WEEK, 1,
    '001：均值信号弱，加入联合误差情景；负荷实际减预测均值−0.144 MW、六日日均有正有负，日前误差标准差25.327元而均值仅+2.421元；六日超额成本23489元、正偏差成本932946元，不据此推定因果。撤掉小时样本均值，将同日同小时三变量残差以80%幅度联合保留，中心仅给日前全局均值四分之一并随样本长度收缩，中心情景权重40%。六天不足以确认小时偏差或趋势，保留2000元两段报价及外部upper。',
    body='''r = ha - hf
center = r.mean(axis=0)
shift = r.mean(axis=(0,1)) * np.array([0.,0.,0.25]) * (len(hf)/(len(hf)+4.))
base = current + shift
outcomes = np.concatenate([base[None], base[None] + 0.8*(r-center)], axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.4, np.full(len(hf),0.6/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH, WEEK, 2,
    '002：六日负荷残差均为负；日均−1.009、−0.832、−1.315、−2.181、−0.746、−0.156 MW，但最后一天负荷比已接近1，不能假设继续扩大。负荷全局均值使用75%且按历史长度收缩，日前均值+4.062元仅使用四分之一，长协不做方向校准；超额成本40154元提示应显式考虑负荷分散，加入80%幅度的中心化同小时联合残差，中心权重35%。保留原两段封顶价格与upper，不声称历史超额成本可全部消除。',
    body='''r = ha - hf
shift = r.mean(axis=(0,1)) * np.array([0.75,0.,0.25]) * (len(hf)/(len(hf)+3.))
base = current + shift
outcomes = np.concatenate([base[None], base[None]+0.8*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.35,np.full(len(hf),0.65/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH, WEEK, 3,
    '003：负荷方向在窗口内反转；前三日日均残差−1.029、−1.449、−1.965 MW，后三日+0.222、+0.845、+2.087 MW，六日总体−0.215 MW不宜外推单向漂移。长协实际减预测−0.264元、日前+0.624元均远小于误差波动；本案不校准全局方向，改用85%幅度中心化三变量联合残差与40%原预测中心。超额成本32562元、缺额4152元说明数量风险存在但不确定由何误差主导；不追逐最后一天趋势。',
    body='''r = ha - hf
noise = r-r.mean(axis=0)
outcomes = np.concatenate([current[None],current[None]+0.85*noise],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.4,np.full(len(hf),0.6/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH, WEEK, 4,
    '004：日前日均残差从+13.906元转至−6.639、−7.777元再回+6.382元，方向不稳；负荷总体+0.318 MW也在逐日变号。六日超额成本25430元、缺额4720元。以原预测为中心保留80%幅度的三变量同日同小时误差离散情景，中心权重45%，不拟合六小时均值或短趋势。样本量仅六天，缩小经验分布权重体现未知持续性；维持原2000元两段报价和申报界限。',
    body='''r = ha - hf
outcomes = np.concatenate([current[None],current[None]+0.8*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.45,np.full(len(hf),0.55/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH, WEEK, 5,
    '005：负荷实际减预测均值+0.783 MW但两日为负，标准差6.859 MW明显大于中心；日前日均正负交替，+1.341元总体均值不足支持价格漂移。六日超额22431元、缺额3005元。仅给负荷全局均值25%方向校准并按历史长度收缩，价格中心维持原预测；以90%幅度的联合中心化残差及35%中心质量表示数量和价差波动。不会将四个正日解释成持续增长。',
    body='''r = ha - hf
shift = r.mean(axis=(0,1))*np.array([0.25,0.,0.])*(len(hf)/(len(hf)+4.))
base = current+shift
outcomes = np.concatenate([base[None],base[None]+0.9*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.35,np.full(len(hf),0.65/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH, WEEK, 6,
    '006：日前前三日日均+6.072、+8.557、+2.468元，后三日−4.172、−6.120、−3.009元，无法把总体+0.633元当稳定偏差；负荷五日日均为负但末两日接近零。负荷全局残差只取25%并收缩，价格中心不改；保留85%同小时联合残差，中心权重40%。超额32826元高于缺额2903元支持显式分散建模，不等于证明应固定削减申报。',
    body='''r = ha - hf
shift = r.mean(axis=(0,1))*np.array([0.25,0.,0.])*(len(hf)/(len(hf)+4.))
base = current+shift
outcomes = np.concatenate([base[None],base[None]+0.85*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.4,np.full(len(hf),0.6/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH, WEEK, 7,
    '007：日前日均残差六天中五天为负，总体−3.282元，四个六小时块也均负；负荷总体−0.795 MW但末两日转为小幅正值。给日前均值50%、负荷均值25%的收缩中心修正，长协不校准；85%联合中心化残差加35%中心权重。六日超额38288元、正偏差932170元仅作为实际交易背景。六日不能确认负价格偏差持续，故不使用全量校准或趋势外推。',
    body='''r = ha - hf
shift = r.mean(axis=(0,1))*np.array([0.25,0.,0.5])*(len(hf)/(len(hf)+4.))
base = current+shift
outcomes = np.concatenate([base[None],base[None]+0.85*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.35,np.full(len(hf),0.65/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH, WEEK, 8,
    '008：负荷均值仅+0.169 MW且有一次+2.614 MW，日前日均−11.209至+7.007元，方向反复。长协全局−0.152元相对标准差1.183元仍弱。六日超额28218元、缺额3044元；本案保留原预测中心，仅引入85%幅度的中心化联合残差，原预测权重45%。不将最后两日负日前残差推成稳定趋势，也不把单日负荷高值直接用于抬升所有时段。',
    body='''r = ha-hf
outcomes = np.concatenate([current[None],current[None]+0.85*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.45,np.full(len(hf),0.55/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH, WEEK, 9,
    '009：日前误差标准差34.027元而六日平均实际减预测仅+2.191元，日均−9.389至+11.282元；负荷均值+0.151 MW且交替变号，长协均值+0.096元。超额23820元、正偏差928340元不能辨识逐项贡献。采用不偏移的预测中心和90%幅度联合残差，中心权重40%，保留三变量的当日联动；六小时第2块+12.963元缺乏逐日重复证据，不拟合该块方向。',
    body='''r = ha-hf
outcomes = np.concatenate([current[None],current[None]+0.9*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.4,np.full(len(hf),0.6/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH, WEEK, 10,
    '010：六日负荷实际减预测均为正，日均+0.507至+2.633 MW，总体+1.479 MW，负荷比1.0034至1.0163；日前日均−11.377至+18.719元，方向不稳定。以75%全局负荷均值经历史长度收缩提高内部负荷中心，价格不作方向修正，加入80%联合残差，中心权重35%。六日缺额5089元、超额20076元并存，不据此直接固定增加申报；上限仍由外部输入约束，持续偏低预测只是待验证解释。',
    body='''r = ha-hf
shift = r.mean(axis=(0,1))*np.array([0.75,0.,0.])*(len(hf)/(len(hf)+3.))
base = current+shift
outcomes = np.concatenate([base[None],base[None]+0.8*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.35,np.full(len(hf),0.65/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,11,
    '011：长协六日日均残差均为负，总体−0.231元，幅度仍小于1.352元标准差；负荷−0.256 MW、日前+0.120元的整体中心均弱。六日超额28830元、缺额2759元。仅将长协全局残差50%按样本数收缩进入中心，负荷与日前不偏移；80%中心化联合残差配40%中心权重。长协方向有重复但不能保证长期存在，不拟合小时均值。',
    body='''r = ha-hf
shift = r.mean(axis=(0,1))*np.array([0.,0.5,0.])*(len(hf)/(len(hf)+4.))
base = current+shift
outcomes = np.concatenate([base[None],base[None]+0.8*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.4,np.full(len(hf),0.6/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,12,
    '012：负荷日均正负混合，总体+0.008 MW，日前+1.191元而有四个非正日；长协五日日均为正、总体+0.148元。六日超额26420元。给长协中心50%全局均值的收缩修正，不动负荷和日前中心；80%同小时联合残差加45%中心质量。长协误差标准差0.875元仍超过均值，弱信号不支持价格截止规则。',
    body='''r = ha-hf
shift = r.mean(axis=(0,1))*np.array([0.,0.5,0.])*(len(hf)/(len(hf)+4.))
base = current+shift
outcomes = np.concatenate([base[None],base[None]+0.8*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.45,np.full(len(hf),0.55/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,13,
    '013：日前标准差41.009元显著高于均值−2.009元，后四日日均为负但前两日为正；长协六日日均均为正、总体+0.179元，负荷总体−0.116 MW近中性。六日超额35327元、缺额4582元。长协取50%、日前取25%的收缩全局修正；保留90%幅度联合残差和40%中心权重。负荷第3块−3.242 MW可能含偶然冲击，不把该块聚合均值固化成偏差。',
    body='''r = ha-hf
shift = r.mean(axis=(0,1))*np.array([0.,0.5,0.25])*(len(hf)/(len(hf)+4.))
base = current+shift
outcomes = np.concatenate([base[None],base[None]+0.9*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.4,np.full(len(hf),0.6/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,14,
    '014：负荷日均−0.900、+1.584、−1.829、+0.558、+0.851、−3.055 MW，最后一日低值不足证明新状态；日前四块均值+9.558到−9.277元但日均反复变号。六日超额32699元。保留原预测中心，以85%中心化同小时联合残差表示风险、原预测权重40%；不外推最后一天或把跨日聚合块值当稳定小时偏差。长协均值几乎零，维持原报价结构。',
    body='''r = ha-hf
outcomes = np.concatenate([current[None],current[None]+0.85*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.4,np.full(len(hf),0.6/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,15,
    '015：负荷四日日均为正、总体+0.674 MW但有−1.761 MW负日，日前总体+1.168元主要伴随第4日+12.324元，其余正负混合。超额25036元、缺额3879元。负荷全局残差仅25%收缩校准，价格不作方向偏移；85%幅度联合残差配40%中心权重。六天不够判定负荷持续偏低或日前正偏差，应保留分散而非全量纠偏。',
    body='''r = ha-hf
shift = r.mean(axis=(0,1))*np.array([0.25,0.,0.])*(len(hf)/(len(hf)+4.))
base = current+shift
outcomes = np.concatenate([base[None],base[None]+0.85*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.4,np.full(len(hf),0.6/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,16,
    '016：日前五日日均为负、总体−3.351元，末日−10.152元不宜单独外推；负荷总体−0.026 MW接近零，长协残差亦有正有负。六日超额24258元、正偏差925550元不能作归因。只给日前均值50%并随样本长度收缩，其他中心保持预测；85%联合残差、40%中心权重。保留同日价差联动并承认六日负价格偏差可能不持续。',
    body='''r = ha-hf
shift = r.mean(axis=(0,1))*np.array([0.,0.,0.5])*(len(hf)/(len(hf)+4.))
base = current+shift
outcomes = np.concatenate([base[None],base[None]+0.85*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.4,np.full(len(hf),0.6/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,17,
    '017：日前六日日均残差均为正，+0.265至+10.696元，总体+3.992元；负荷末日−1.430 MW且总体仅+0.251 MW，长协均值−0.043元近中性。六日超额22328元、缺额1920元。日前全局均值取75%再按历史长度收缩，负荷和长协中心不改；80%联合残差配35%中心质量。价格方向重复但幅度不稳定，不采用全量或分小时修正。',
    body='''r = ha-hf
shift = r.mean(axis=(0,1))*np.array([0.,0.,0.75])*(len(hf)/(len(hf)+3.))
base = current+shift
outcomes = np.concatenate([base[None],base[None]+0.8*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.35,np.full(len(hf),0.65/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,18,
    '018：日前前三日日均−14.414、−11.116、−7.184元而后三日+0.558、−0.987、+1.005元，六日均值−5.356元可能高估近期偏差；负荷总体−0.335 MW且变号。六日超额38025元、缺额4319元。日前方向仅保留25%全局均值并收缩，不追逐线性回升；负荷中心不动，90%联合残差加45%中心权重。短窗口未能区分变化与偶然性，保留原两段报价。',
    body='''r = ha-hf
shift = r.mean(axis=(0,1))*np.array([0.,0.,0.25])*(len(hf)/(len(hf)+5.))
base = current+shift
outcomes = np.concatenate([base[None],base[None]+0.9*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.45,np.full(len(hf),0.55/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,19,
    '019：日前六日全局残差−0.372元接近零，块均值却从+9.871到−15.357元；这些聚合块尚无重复稳定证据。负荷+0.251 MW且逐日变号，六日超额24537元。取消方向拟合，使用85%中心化联合残差和40%原预测权重，使风险模型保留同小时分散而不承诺小时均值持续；价格及数量的外部边界不改。',
    body='''r = ha-hf
outcomes = np.concatenate([current[None],current[None]+0.85*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.4,np.full(len(hf),0.6/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,20,
    '020：长协五日日均负、总体−0.189元，日前五日正、总体+1.475元，但两类均值远小于波动；负荷比标准差4.25%，后两日日均正不足证明持续上行。六日超额28197元。长协和日前各取50%全局均值再收缩，负荷中心维持原值；90%联合残差配40%中心权重。该修改表达已见方向与负荷分散，不把五日同号视作确定规律。',
    body='''r = ha-hf
shift = r.mean(axis=(0,1))*np.array([0.,0.5,0.5])*(len(hf)/(len(hf)+5.))
base = current+shift
outcomes = np.concatenate([base[None],base[None]+0.9*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.4,np.full(len(hf),0.6/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,21,
    '021：负荷总体实际减预测−0.683 MW，日均−2.618 MW低值拉低中心但其他日有正值；日前均值−0.778元相对36.745元标准差很弱，末两日反而为正。六日超额39520元、缺额1805元。给负荷25%全局均值的收缩修正，价格不偏移；90%幅度联合残差配40%中心权重。六日样本不足识别低负荷尾部概率，不凭一日固定大幅减量。',
    body='''r = ha-hf
shift = r.mean(axis=(0,1))*np.array([0.25,0.,0.])*(len(hf)/(len(hf)+4.))
base = current+shift
outcomes = np.concatenate([base[None],base[None]+0.9*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.4,np.full(len(hf),0.6/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,22,
    '022：负荷五日日均负、总体−0.736 MW，两次−1.732 MW但第5日+0.922 MW；日前−9.087到+10.542元的日均变化不支持趋势，长协中心也近零。六日超额41904元。采用50%负荷全局均值收缩修正，90%中心化联合残差和35%中心权重；价格中心保持预测。五个负日构成有限方向证据，不能确定负偏差会延续，故只部分校准。',
    body='''r = ha-hf
shift = r.mean(axis=(0,1))*np.array([0.5,0.,0.])*(len(hf)/(len(hf)+4.))
base = current+shift
outcomes = np.concatenate([base[None],base[None]+0.9*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.35,np.full(len(hf),0.65/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,23,
    '023：负荷和日前日均均有三正三负，六日中心分别+0.271 MW和+1.074元；日前末块+10.552元的聚合值不足确认时段规律。长协+0.153元方向亦非六日一致，超额30681元、缺额1860元。维持预测中心，保留85%联合中心化残差及40%中心权重，用情景刻画分散而不固化弱偏差。仅六天对未来波动与相关性的代表性仍不确定。',
    body='''r = ha-hf
outcomes = np.concatenate([current[None],current[None]+0.85*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.4,np.full(len(hf),0.6/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,24,
    '024：长协五日日均为负、总体−0.235元；日前总体+4.134元但两日负、两次约+12元，存在少量大日影响；负荷总体−0.028 MW接近零。六日超额28287元。长协均值取50%、日前取25%再按历史长度收缩，负荷不移中心；85%联合残差、40%中心权重。最近两次日前高值不证明持续偏低预测，不采用全量价格修正。',
    body='''r = ha-hf
shift = r.mean(axis=(0,1))*np.array([0.,0.5,0.25])*(len(hf)/(len(hf)+4.))
base = current+shift
outcomes = np.concatenate([base[None],base[None]+0.85*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.4,np.full(len(hf),0.6/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,25,
    '025：日前六日日均全正、总体+6.481元且四个块均正，支持有限方向修正；负荷总体+0.713 MW但两日负，长协残差正负混合。六日超额23806元、缺额2296元。日前全局均值取75%、负荷取25%并按历史长度收缩，长协保持中心；90%联合残差配35%中心权重。日前标准差31.426元仍大于中心，六日同号不是持续性保证。',
    body='''r = ha-hf
shift = r.mean(axis=(0,1))*np.array([0.25,0.,0.75])*(len(hf)/(len(hf)+3.))
base = current+shift
outcomes = np.concatenate([base[None],base[None]+0.9*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.35,np.full(len(hf),0.65/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,26,
    '026：长协六日日均全负、总体−0.216元，日前首日−12.460元后五日均正而总体仅+1.671元；负荷均值−0.007 MW接近零但第3日+3.202 MW。六日超额42437元。长协取75%、日前取25%的收缩全局修正，不给负荷定向偏移；90%联合残差配40%中心权重。避免把首日或第3日单点支配为未来状态，六日关联仅作有限情景证据。',
    body='''r = ha-hf
shift = r.mean(axis=(0,1))*np.array([0.,0.75,0.25])*(len(hf)/(len(hf)+4.))
base = current+shift
outcomes = np.concatenate([base[None],base[None]+0.9*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.4,np.full(len(hf),0.6/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,27,
    '027：负荷首日+1.694 MW后五日日均负，但第4、5日仅−0.045、−0.072 MW；日前总体+1.376元且日均三正三负，长协近零。六日超额35825元。负荷仅25%全局残差收缩校准，价格中心不改；90%联合残差配40%中心权重。第1块日前−8.720元与末块+8.210元的聚合差异未证明逐日重复，不做分块纠偏。',
    body='''r = ha-hf
shift = r.mean(axis=(0,1))*np.array([0.25,0.,0.])*(len(hf)/(len(hf)+4.))
base = current+shift
outcomes = np.concatenate([base[None],base[None]+0.9*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.4,np.full(len(hf),0.6/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,28,
    '028：负荷总体−0.814 MW、四块均负，但末日−3.084 MW较突出；长协五日日均负、总体−0.136元，日前方向混合。六日超额34972元。给负荷均值50%、长协25%的收缩修正，不追随最后一日放大减量；80%中心化联合残差、40%中心质量。负荷六日中仍有两正日，历史负中心仅是部分证据。',
    body='''r = ha-hf
shift = r.mean(axis=(0,1))*np.array([0.5,0.25,0.])*(len(hf)/(len(hf)+4.))
base = current+shift
outcomes = np.concatenate([base[None],base[None]+0.8*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.4,np.full(len(hf),0.6/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,29,
    '029：负荷首日+1.543 MW后五日日均均负且−0.498至−1.719 MW，总体−0.701 MW；日前均值+0.138元但正负混合，长协六日方向也不一致。六日超额43186元、缺额3510元。使用75%负荷全局均值再经历史长度收缩，价格中心不变；85%联合残差和35%中心权重。多数负日支持适度纠偏而不说明所有时段需同比例削减。',
    body='''r = ha-hf
shift = r.mean(axis=(0,1))*np.array([0.75,0.,0.])*(len(hf)/(len(hf)+4.))
base = current+shift
outcomes = np.concatenate([base[None],base[None]+0.85*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.35,np.full(len(hf),0.65/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,30,
    '030：负荷总体+0.301 MW、日前+0.274元、长协+0.077元均小于各自标准差；负荷第3块+2.324、第4块−2.124 MW，聚合抵消并不足证明稳定小时形态。六日超额19976元、缺额3089元。保持原预测中心并加入85%联合中心化残差，中心权重45%。不依据低整体均值忽略分散，也不根据块值机械重塑负荷曲线。',
    body='''r = ha-hf
outcomes = np.concatenate([current[None],current[None]+0.85*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.45,np.full(len(hf),0.55/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,31,
    '031：负荷四日日均正、总体+0.518 MW，另两日仅−0.360和−0.151 MW；日前从前两日负转后三日中两日正、末日再负，整体−0.549元不稳定。六日超额28525元、缺额3684元。给负荷全局均值25%收缩修正，价格保持预测中心；85%联合残差配40%中心权重。负荷部分正偏差有有限支持，不能确定其规模或持续性。',
    body='''r = ha-hf
shift = r.mean(axis=(0,1))*np.array([0.25,0.,0.])*(len(hf)/(len(hf)+4.))
base = current+shift
outcomes = np.concatenate([base[None],base[None]+0.85*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.4,np.full(len(hf),0.6/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,32,
    '032：负荷中心−0.052 MW近零、日前+1.704元但日均四正两负，长协均值+0.102元相对1.697元标准差很小。六日超额31329元、缺额2729元。使用不偏移的原预测中心与85%幅度联合残差，中心权重45%；不将第2块日前−9.727元作为确定偏差。小样本无法可靠估计尾部与小时方向，维持2000元两段价格。',
    body='''r = ha-hf
outcomes = np.concatenate([current[None],current[None]+0.85*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.45,np.full(len(hf),0.55/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,33,
    '033：负荷总体−0.534 MW含第2日−2.981 MW低值，标准差7.156 MW；长协五日日均正、总体+0.189元但标准差1.727元，日前均值−1.160元方向混合。六日超额48541元。负荷与长协全局均值各取25%并收缩，日前中心保持预测；90%联合残差及35%中心权重。超额成本较突出只支持纳入分散，不能证明某个输入的贡献或强制减量幅度。',
    body='''r = ha-hf
shift = r.mean(axis=(0,1))*np.array([0.25,0.25,0.])*(len(hf)/(len(hf)+4.))
base = current+shift
outcomes = np.concatenate([base[None],base[None]+0.9*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.35,np.full(len(hf),0.65/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,34,
    '034：负荷五日日均正而唯一负日仅−0.062 MW，总体+1.068 MW，各日负荷比均大于1；日前总体−2.232元受首日−16.878元影响且后续有正日。六日超额25367元、缺额3837元。仅对负荷全局均值作75%收缩修正，价格不定向调整；90%同小时联合残差配35%中心质量。样本重复支持有限负荷抬升，不保证未来误差同号或尾部不变。',
    body='''r = ha-hf
shift = r.mean(axis=(0,1))*np.array([0.75,0.,0.])*(len(hf)/(len(hf)+4.))
base = current+shift
outcomes = np.concatenate([base[None],base[None]+0.9*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.35,np.full(len(hf),0.65/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,35,
    '035：负荷日均三正三负、范围−2.545到+1.481 MW；日前日均有+12.330和−14.687元，而全局均值−0.719元很小。长协中心+0.046元近零，超额27123元。保留原预测中心并引入85%中心化联合残差、45%中心权重；不追随最近两日负荷低值。六天中极端日正负并存，无法用均值或末日判断持续状态。',
    body='''r = ha-hf
outcomes = np.concatenate([current[None],current[None]+0.85*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.45,np.full(len(hf),0.55/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,36,
    '036：负荷六日均值+0.006 MW近零但日均−2.052至+2.373 MW；日前−9.143至+15.954元、整体+0.944元，波动远大于方向。六日超额22761元、缺额3310元。采用90%幅度的同小时联合中心化残差与45%原预测质量，所有变量不作方向校准。六日样本的极值不能解释成未来上下界或稳定块偏差，保留原申报边界。',
    body='''r = ha-hf
outcomes = np.concatenate([current[None],current[None]+0.9*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.45,np.full(len(hf),0.55/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,37,
    '037：日前六日日均全负、总体−4.000元但含−14.752元大日，长协五日日均负且四块均负、总体−0.292元；负荷总体+0.020 MW近零。六日超额27455元。日前和长协均值各取50%后按样本数收缩，负荷中心不动；85%联合残差、35%中心权重。重复负方向支持部分校准，但大日影响限制全量修正，不能保证未来同号。',
    body='''r = ha-hf
shift = r.mean(axis=(0,1))*np.array([0.,0.5,0.5])*(len(hf)/(len(hf)+4.))
base = current+shift
outcomes = np.concatenate([base[None],base[None]+0.85*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.35,np.full(len(hf),0.65/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,38,
    '038：日前六日均值+1.627元与四个负日并存，首日+12.227元影响中心；负荷前三日日均负而后续有正值，总体−0.293 MW。六日超额35215元、缺额2002元。保持原预测中心，加入90%幅度联合中心化残差，中心权重40%；不根据首日抬升日前或据末两日改写负荷趋势。六日样本对偏差方向支持不足，但分散需要进入内部目标。',
    body='''r = ha-hf
outcomes = np.concatenate([current[None],current[None]+0.9*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.4,np.full(len(hf),0.6/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,39,
    '039：负荷五日日均正、总体+0.702 MW，日前五日日均正、总体+4.934元；长协总体−0.023元近零。六日超额24718元、缺额4327元。负荷与日前全局均值各取50%再收缩，长协不移中心；85%联合残差配35%中心权重，保留同日负荷和价格误差关系。两变量均有反向日且价格标准差26.825元，不使用确定性全量修正。',
    body='''r = ha-hf
shift = r.mean(axis=(0,1))*np.array([0.5,0.,0.5])*(len(hf)/(len(hf)+4.))
base = current+shift
outcomes = np.concatenate([base[None],base[None]+0.85*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.35,np.full(len(hf),0.65/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,40,
    '040：日前五日日均负、总体−3.599元，但另一天+10.978元；负荷比标准差4.20%、均值残差−0.387 MW，分散比中心更突出。六日超额38616元、缺额2685元。给日前全局均值50%按历史长度收缩，负荷及长协中心不改；保留90%联合残差、35%中心权重。负价格方向只是有限重复证据，不把负荷分散误判为固定需求下降。',
    body='''r = ha-hf
shift = r.mean(axis=(0,1))*np.array([0.,0.,0.5])*(len(hf)/(len(hf)+4.))
base = current+shift
outcomes = np.concatenate([base[None],base[None]+0.9*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.35,np.full(len(hf),0.65/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,41,
    '041：负荷整体+0.409 MW受第4日+3.141 MW影响，其他五日均不超过+0.914 MW且有负日；日前+10.820和−9.752元并存、全局仅+1.017元。六日超额22478元、缺额3514元。采用80%联合中心化残差与45%原预测质量，三变量中心均不偏移；不将单日需求高值推广至未来全天。六天不足证明长期中心或小时形态。',
    body='''r = ha-hf
outcomes = np.concatenate([current[None],current[None]+0.8*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.45,np.full(len(hf),0.55/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,42,
    '042：负荷日均三正三负、整体−0.178 MW；日前日均同样三正三负，+15.976元高日使均值达到+1.440元，长协均值+0.083元很小。六日超额27312元、缺额3728元。保持原预测中心、引入85%同小时联合残差并给予中心45%权重；不把单个日前高日或末块+6.685元聚合均值解释成持续偏差。对小样本不确定性保留收缩。',
    body='''r = ha-hf
outcomes = np.concatenate([current[None],current[None]+0.85*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.45,np.full(len(hf),0.55/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,43,
    '043：负荷末日日均+4.896 MW与第4日−2.467 MW并存，六日均值+0.331 MW，末日负荷比1.0302不足证明新水平；日前整体−0.985元且有正日。六日超额32357元。不给最后一天额外权重或中心修正，采用90%中心化联合残差及45%原预测质量；历史高低日作为不确定性情景保留。无法从六日识别是否状态变化，禁止趋势外推式加量。',
    body='''r = ha-hf
outcomes = np.concatenate([current[None],current[None]+0.9*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.45,np.full(len(hf),0.55/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,44,
    '044：负荷四日日均负、总体−0.399 MW但标准差6.995 MW，日前整体+1.880元而日均仍有两个负值，长协−0.035元近零。六日超额37139元、缺额2841元。负荷仅取25%全局均值并收缩，价格中心不动；90%联合中心化残差配40%中心权重。负荷偏差相对分散很小，六日不能支持大幅校准或固定百分比削减申报。',
    body='''r = ha-hf
shift = r.mean(axis=(0,1))*np.array([0.25,0.,0.])*(len(hf)/(len(hf)+4.))
base = current+shift
outcomes = np.concatenate([base[None],base[None]+0.9*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.4,np.full(len(hf),0.6/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,45,
    '045：日前前四日日均正、末日−17.332元使总体变为−0.889元，均值符号对单日敏感；负荷末日+1.773 MW而六日总体−0.109 MW近零。六日超额35570元、缺额4846元。保留原预测中心并加入85%联合中心化残差、45%中心质量，不对末日设置额外权重。低整体偏差不表示没有风险，但末日负日前误差不证明未来持续下降。',
    body='''r = ha-hf
outcomes = np.concatenate([current[None],current[None]+0.85*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.45,np.full(len(hf),0.55/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,46,
    '046：日前前三日日均+13.342、+8.136、+1.071元，后三日−4.605、−5.400、−4.616元，整体+1.321元不宜外推；负荷前五日正但末日−1.879 MW，整体仅+0.104 MW。六日超额28338元。三变量中心保持预测，采用90%同小时联合残差与45%中心权重，不用线性趋势或最后三日替代整个窗口。六日无法区分持续状态变化与偶然反转。',
    body='''r = ha-hf
outcomes = np.concatenate([current[None],current[None]+0.9*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.45,np.full(len(hf),0.55/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,47,
    '047：负荷总体+0.783 MW含两次约+3 MW高日而末两日为负，不把全局正中心当稳定需求上升；日前五日日均负，但第4日+11.081元，整体−1.941元。六日超额24924元。仅给日前25%全局均值收缩校准，负荷与长协中心保持预测；85%联合残差和40%中心质量。负日前方向有重复但幅度不稳，六日不足支持全量校准。',
    body='''r = ha-hf
shift = r.mean(axis=(0,1))*np.array([0.,0.,0.25])*(len(hf)/(len(hf)+4.))
base = current+shift
outcomes = np.concatenate([base[None],base[None]+0.85*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.4,np.full(len(hf),0.6/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,48,
    '048：负荷总体−0.004 MW、长协+0.023元几乎无方向，日前总体−0.617元而四日日均为正，块均值−9.793至+14.234元彼此抵消。六日超额31429元。保持原预测中心，使用90%中心化三变量联合残差、40%中心权重；不把块间差异解释成已确认小时偏差。六日仍显示较大日前波动，标准差34.175元支持显式经验情景但不证明其未来概率。',
    body='''r = ha-hf
outcomes = np.concatenate([current[None],current[None]+0.9*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.4,np.full(len(hf),0.6/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,49,
    '049：负荷三日日均正、三日负，整体+0.489 MW受+2.984和+1.957 MW两个高日影响，块均值亦正负交替；日前整体+1.133元但日均−6.222至+8.040元。六日超额32877元、缺额2468元。采用90%联合中心化残差及40%原预测中心权重，不作方向校准。整体均值与块差异均没有足够重复证据支持未来固定修正，风险表达保留历史联动。',
    body='''r = ha-hf
outcomes = np.concatenate([current[None],current[None]+0.9*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.4,np.full(len(hf),0.6/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')

record(BRANCH,WEEK,50,
    '050：负荷总体−0.035 MW、长协+0.028元近中性；日前前三日含−7.091、−4.738元，末三日日均+2.959、+0.132、−0.163元，整体−1.413元可能不代表近期中心。六日超额26903元、缺额3496元。以原预测为中心加入85%同小时联合残差，中心权重45%；不使用短期方向外推，也不固化末块−8.181元聚合偏差。六日只能支持有限的分散建模。',
    body='''r = ha-hf
outcomes = np.concatenate([current[None],current[None]+0.85*(r-r.mean(axis=0))],axis=0)
outcomes[:,:,0] = np.maximum(outcomes[:,:,0],0.)
weights = np.r_[0.45,np.full(len(hf),0.55/len(hf))]
return expected_cap(current,upper,outcomes,weights)''')
