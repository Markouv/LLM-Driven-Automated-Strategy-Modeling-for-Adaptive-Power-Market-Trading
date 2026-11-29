"""Kov: 50 individually authored proposals, without attribution, week 4.

This script records explicit decisions. It does not inspect evidence, choose a
candidate, run economics, or call an optimizer. All observations were read via
the authorized author_view interface before these decisions were written.
"""
from record_proposals import record

BRANCH = 'without_attribution'
WEEK = 4

# Reusable numerical summaries only; every center, residual scale and weight
# below was specified individually from that case's three permitted days.
COMMON = '''
e=ha-hf
n=len(e)
h=e.mean(axis=0)
g=h.mean(axis=0)
d=e.mean(axis=1)
m=np.median(d,axis=0)
b=np.repeat(h.reshape(4,6,3).mean(axis=1),6,axis=0)
rb=np.repeat(np.median(e.reshape(n,4,6,3).mean(axis=2),axis=0),6,axis=0)
center=current.copy()
'''

LIMITS = (' 仅据本案2024-07-28至07-30三天资料，误差符号始终为实际减预测；'
          '三天不能确认偏差持久性、尾部分布或利润因果关系。'
          '目标为下一期实际利润，但不保证改善或方法排名。'
          '采用期望利润接口，不附加风险目标；内部联合情景不代表外部轨迹。'
          '源码随可用历史重新估计，零历史返回point；容量和价格投影由公共接口记录。'
          '没有读取归因、反事实、验收、部署或未来资料，没有经济试选。')

CASES = [
    (1, '此前提案未接受，当前执行点预测。Q均误差-0.438、DA-0.464接近零，'
        'RT日均误差为-24.642、63.099、-10.022，均值9.478受中间一天影响。'
        '因此Q中心不动，DA仅弱六小时校准；RT改用日均中位数并仅加入去均值块形状，'
        '历史收缩常数5。中心权重0.65，联合残差权重0.35，Q/DA/RT尺度0.40/0.70/0.75；'
        '相较未执行旧提案较强RT均值修正，本次强调方向不确定性。', '''
gain=n/(n+5.0)
center[:,1]+=gain*0.15*b[:,1]
center[:,2]+=gain*(0.20*m[2]+0.10*(b[:,2]-g[2]))
r=(e-h)*np.array([0.40,0.70,0.75])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.65,np.full(n,0.35/n)])
'''),
    (2, '此前提案未接受，当前为点预测。RT日均误差-53.694、1.367、-24.442，'
        '六小时第二、三块分别-50.227、-70.346；DA三天均为负，均值-2.809。'
        '采用RT全局0.55和块0.20的加性校准，收缩常数2.5；DA全局0.45和块0.10、常数3。'
        'Q均误差0.520不作中心校准。中心权重0.55，联合残差0.45，尺度0.40/0.70/0.80，'
        '让日内RT不确定性进入报价决策；不沿用未执行提案仅修正RT块的设定。', '''
center[:,1]+=n/(n+3.0)*(0.45*g[1]+0.10*b[:,1])
center[:,2]+=n/(n+2.5)*(0.55*g[2]+0.20*b[:,2])
r=(e-h)*np.array([0.40,0.70,0.80])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
'''),
    (3, '此前提案未接受，当前执行点预测。DA日均误差-0.749、-4.830、-2.144一致偏负；'
        'RT为5.792、-26.510、51.338，RMSE133.421，方向不稳。'
        'DA全局0.50与块0.10、收缩常数3；RT日均中位数0.20与稳健块0.12、常数6。'
        'Q中心不动；残差先在18MW、90元、320元内截尾并重新中心化，以削弱三日孤立极值，'
        '再按0.45/0.75/0.70缩放，中心/联合情景权重0.65/0.35。', '''
center[:,1]+=n/(n+3.0)*(0.50*g[1]+0.10*b[:,1])
center[:,2]+=n/(n+6.0)*(0.20*m[2]+0.12*rb[:,2])
r=np.clip(e-h,-np.array([18.0,90.0,320.0]),np.array([18.0,90.0,320.0]))
r-=r.mean(axis=0)
r*=np.array([0.45,0.75,0.70])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.65,np.full(n,0.35/n)])
'''),
    (4, '此前提案未接受，当前为点预测。RT日均误差连续为负但从-30.359减至-7.409，'
        'DA均误差1.326、Q0.233较小。使用0.80逐日衰减权重估计RT中心和残差，'
        '以免把较早的大负偏差完整外推；RT全局0.45、六小时块0.20、收缩常数3。'
        'DA仅全局0.15和块0.10、常数5，Q中心不动。中心权重0.60，余下0.40按同一日权重，'
        '联合尺度0.40/0.65/0.75，替换未执行旧提案对DA较强的校准。', '''
w=0.80**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
bw=np.repeat(hw.reshape(4,6,3).mean(axis=1),6,axis=0)
center[:,1]+=n/(n+5.0)*(0.15*g[1]+0.10*b[:,1])
center[:,2]+=n/(n+3.0)*(0.45*hw[:,2].mean()+0.20*bw[:,2])
r=(e-hw)*np.array([0.40,0.65,0.75])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,0.40*w])
'''),
    (5, '此前提案未接受，当前为点预测。Q/DA/RT均误差-0.168/0.505/1.064，'
        'RT日均7.517、-33.695、29.370互相抵消，第二块RT均误差36.347。'
        '不把接近零的总体误差当作无决策价值：中心只保留常数5收缩后的RT去均值块形状0.15，'
        'DA和Q中心维持当前预测。联合日残差混合80%逐小时和20%六小时均值，'
        '尺度0.45/0.75/0.70，中心权重0.55、其余0.45；削弱逐小时三点估计噪声。', '''
center[:,2]+=n/(n+5.0)*0.15*(b[:,2]-g[2])
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.80*r+0.20*br)*np.array([0.45,0.75,0.70])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
'''),
    (6, '此前提案已接受并执行。DA三天均负，日均-0.664、-11.529、-5.535，'
        '四个六小时块也均负；RT日均9.174、-0.274、-36.278，方向较弱。'
        '在已执行联合情景基础上提高DA中心修正为全局0.55和块0.20、收缩常数2.5，'
        'RT使用全局0.15与稳健块0.15、常数5。Q仅全局0.10、常数5。'
        '残差尺度0.45/0.75/0.70，中心权重0.55、联合权重0.45；接受标记仅表明继承来源。', '''
center[:,0]+=n/(n+5.0)*0.10*g[0]
center[:,1]+=n/(n+2.5)*(0.55*g[1]+0.20*b[:,1])
center[:,2]+=n/(n+5.0)*(0.15*g[2]+0.15*rb[:,2])
r=(e-h)*np.array([0.45,0.75,0.70])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
'''),
    (7, '此前提案未接受，当前执行点预测。DA日均-12.692、-0.234、7.612，'
        'RT48.787、-44.700、5.676均有符号翻转；RT第三块-51.661、第四块58.170。'
        '采用较弱的日均中位数和块修正：DA0.15中位数+0.15块，RT0.10中位数+0.15块，'
        '共同收缩常数5，Q不改中心。联合日残差按0.40/0.75/0.80缩放并保留45%权重，'
        '中心55%；让相反日型共存，不外推三日趋势。', '''
gain=n/(n+5.0)
center[:,1]+=gain*(0.15*m[1]+0.15*b[:,1])
center[:,2]+=gain*(0.10*m[2]+0.15*b[:,2])
r=(e-h)*np.array([0.40,0.75,0.80])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
'''),
    (8, '此前提案未接受，当前为点预测。RT日均-46.586、-12.464、31.589跨零，'
        '六小时第二块-55.101与第一块27.992方向不同；DA均值-1.763但第三块-11.133。'
        'DA全局0.15、块0.20，RT日均中位数0.20、稳健块0.20，收缩常数5；Q不校准。'
        '保留日内块差异但不延伸RT上升趋势；联合残差尺度0.40/0.70/0.75，'
        '中心0.60、情景0.40，以替换当前单点分布。', '''
gain=n/(n+5.0)
center[:,1]+=gain*(0.15*g[1]+0.20*b[:,1])
center[:,2]+=gain*(0.20*m[2]+0.20*rb[:,2])
r=(e-h)*np.array([0.40,0.70,0.75])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''),
    (9, '此前提案已接受并执行。RT日均-54.678、52.731、-37.192，日均中位数比总均值'
        '-13.046更负；DA均值0.554、Q0.290，中心偏差有限。'
        '将已执行方案的RT中位数中心改为0.30全局与0.15块、收缩常数4，避免仅按多数日幅度修正；'
        'Q减至0.10全局，DA0.10块、常数5。残差保持联合结构，在20/100/300处截尾再中心化，'
        '尺度0.45/0.70/0.75，中心0.60、情景0.40。', '''
center[:,0]+=n/(n+5.0)*0.10*g[0]
center[:,1]+=n/(n+5.0)*0.10*b[:,1]
center[:,2]+=n/(n+4.0)*(0.30*g[2]+0.15*b[:,2])
r=np.clip(e-h,-np.array([20.0,100.0,300.0]),np.array([20.0,100.0,300.0]))
r-=r.mean(axis=0)
r*=np.array([0.45,0.70,0.75])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''),
    (10, '此前提案未接受，当前执行点预测。DA日均-0.657、10.557、8.737，'
        '均值6.212，第二第三块9.989和11.293；RT日均2.492、14.865、4.977均正，'
        '但块误差-62.001至53.491。DA改为0.45全局+0.20块、收缩常数3；'
        'RT用0.35日均中位数+0.10去均值块、常数4，限制不稳定小时形状。'
        'Q均值0.201不校准。联合尺度0.45/0.70/0.70、中心0.60、情景0.40。', '''
center[:,1]+=n/(n+3.0)*(0.45*g[1]+0.20*b[:,1])
center[:,2]+=n/(n+4.0)*(0.35*m[2]+0.10*(b[:,2]-g[2]))
r=(e-h)*np.array([0.45,0.70,0.70])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''),
]


CASES += [
    (11, '此前提案已接受并执行。DA日均-4.836、-10.001、-10.557连续偏负，'
         '前三个六小时块约-11至-13；RT总均值4.375，日均20.775、-2.897、-4.754。'
         '将已执行DA校准增强为0.55全局+0.20块、收缩常数2.5；'
         'RT收缩常数5，仅0.15日均中位数+0.15稳健块，Q不作中心校准。'
         '联合残差尺度0.40/0.75/0.70，中心0.60、情景0.40；RT小时噪声仍保留为情景。', '''
center[:,1]+=n/(n+2.5)*(0.55*g[1]+0.20*b[:,1])
center[:,2]+=n/(n+5.0)*(0.15*m[2]+0.15*rb[:,2])
r=(e-h)*np.array([0.40,0.75,0.70])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''),
    (12, '此前提案未接受，当前为点预测。RT日均1.990、4.749、33.305均正，'
         '均值13.348明显受末日推动；Q日均2.308、0.565、-0.043，DA方向交替。'
         'RT用0.35全局+0.20日均中位数+0.15块、收缩常数3，兼顾同向与末日异常可能。'
         'DA只0.20全局+0.10块、常数5，Q为0.25日均中位数、常数4。'
         '中心0.55、情景0.45，联合尺度0.45/0.70/0.75，替换当前点分布。', '''
center[:,0]+=n/(n+4.0)*0.25*m[0]
center[:,1]+=n/(n+5.0)*(0.20*g[1]+0.10*b[:,1])
center[:,2]+=n/(n+3.0)*(0.35*g[2]+0.20*m[2]+0.15*b[:,2])
r=(e-h)*np.array([0.45,0.70,0.75])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
'''),
    (13, '此前提案未接受，当前为点预测。DA日均-5.590、-4.786、-13.215，'
         '总均值-7.864，第一块-19.093；RT日均31.015、-19.788、4.329，Q均值-0.184。'
         'DA取0.50全局与0.25稳健六小时块、收缩常数2.5，增强有重复方向的水平校准；'
         'RT仅0.15日均中位数与0.15稳健块、常数5，Q不校准。'
         '中心0.55、情景0.45，联合残差尺度0.40/0.75/0.70，保留价格联动。', '''
center[:,1]+=n/(n+2.5)*(0.50*g[1]+0.25*rb[:,1])
center[:,2]+=n/(n+5.0)*(0.15*m[2]+0.15*rb[:,2])
r=(e-h)*np.array([0.40,0.75,0.70])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
'''),
    (14, '此前提案已接受并执行。RT日均0.832、-14.293、-18.797，最近两日负偏差相近，'
         '第二第三块-21.871与-17.186；DA均值-2.111且日际有正有负。'
         '将RT改为0.85逐日衰减加权，全局0.50、块0.20、收缩常数3，'
         '只重加权历史不延伸趋势。DA0.25全局+0.10块、常数5；Q维持中心。'
         '中心0.55、情景0.45按同一日权重分配，联合尺度0.40/0.65/0.75。', '''
w=0.85**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
bw=np.repeat(hw.reshape(4,6,3).mean(axis=1),6,axis=0)
center[:,1]+=n/(n+5.0)*(0.25*g[1]+0.10*b[:,1])
center[:,2]+=n/(n+3.0)*(0.50*hw[:,2].mean()+0.20*bw[:,2])
r=(e-hw)*np.array([0.40,0.65,0.75])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,0.45*w])
'''),
    (15, '此前提案已接受并执行。DA日均-5.482、7.135、12.830，第三块18.086；'
         'RT日均-13.879、10.021、-12.580，均值-5.480且块形状交替。'
         '提高DA至0.40全局+0.20块、收缩常数3.5，RT从已执行较强均值修正减为'
         '0.20全局+0.15稳健块、常数5；Q仅0.10全局、常数6。'
         '残差混合85%小时与15%块，尺度0.45/0.75/0.70，中心0.60、情景0.40。', '''
center[:,0]+=n/(n+6.0)*0.10*g[0]
center[:,1]+=n/(n+3.5)*(0.40*g[1]+0.20*b[:,1])
center[:,2]+=n/(n+5.0)*(0.20*g[2]+0.15*rb[:,2])
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.85*r+0.15*br)*np.array([0.45,0.75,0.70])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''),
    (16, '此前提案未接受，当前为点预测。DA日均-6.474、6.131、-0.245相互抵消，'
         'RT日均-18.798、1.779、-3.529，第三块-51.920而首末块为正。'
         'DA仅0.10块、收缩常数6，RT0.20日均中位数+0.20稳健块、常数4，'
         'Q均误差-0.400不改中心。联合残差尺度0.40/0.75/0.75，中心0.60、情景0.40；'
         '减少未执行旧方案中DA中位数的中心作用，让价差不确定性通过联合样本体现。', '''
center[:,1]+=n/(n+6.0)*0.10*b[:,1]
center[:,2]+=n/(n+4.0)*(0.20*m[2]+0.20*rb[:,2])
r=(e-h)*np.array([0.40,0.75,0.75])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''),
    (17, '此前提案已接受并执行。RT三日日均25.963、13.237、24.256均正，'
         '均值21.152；Q三日小幅负偏，DA日均6.267、-6.242、5.474。'
         '将RT中心增强至0.65全局+0.20稳健块、收缩常数2，Q0.25全局、常数4；'
         'DA减为0.10全局+0.10块、常数5，避免把交替误差放大。'
         '保留中心0.55、联合情景0.45，残差尺度0.40/0.70/0.75；一致RT方向仍非持久性证明。', '''
center[:,0]+=n/(n+4.0)*0.25*g[0]
center[:,1]+=n/(n+5.0)*(0.10*g[1]+0.10*b[:,1])
center[:,2]+=n/(n+2.0)*(0.65*g[2]+0.20*rb[:,2])
r=(e-h)*np.array([0.40,0.70,0.75])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
'''),
    (18, '此前提案已接受并执行。RT日均-5.968、-7.630、-16.904连续负，'
         '第二块-54.051，DA仅均值-1.751；Q日均-0.267、-2.122、1.050不稳定。'
         '取消Q比例中心调整，RT提高为0.45全局+0.20稳健块、收缩常数3，'
         'DA仅0.15全局+0.10块、常数5。联合残差尺度0.45/0.70/0.75，'
         '中心权重由已执行0.65调至0.60，余下0.40用于对应历史日联合误差。', '''
center[:,1]+=n/(n+5.0)*(0.15*g[1]+0.10*b[:,1])
center[:,2]+=n/(n+3.0)*(0.45*g[2]+0.20*rb[:,2])
r=(e-h)*np.array([0.45,0.70,0.75])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''),
    (19, '此前提案未接受，当前执行点预测。RT日均-19.053、44.783、45.770，'
         '四块均值16.666至32.554全正；DA均误差-1.012但RMSE45.694，Q均值0.016。'
         'RT采用0.45全局+0.15中位数+0.15块、收缩常数3，避免完全复制两天高值。'
         'DA仅0.15全局、常数5，Q中心不动；DA较大波动主要放入联合残差，'
         '尺度0.40/0.85/0.70，中心0.55、情景0.45；不把DA近零均值理解成报价无价值。', '''
center[:,1]+=n/(n+5.0)*0.15*g[1]
center[:,2]+=n/(n+3.0)*(0.45*g[2]+0.15*m[2]+0.15*b[:,2])
r=(e-h)*np.array([0.40,0.85,0.70])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
'''),
    (20, '此前提案未接受，当前为点预测。Q日均6.948、8.575、1.948都正，'
         '比率日均1.037、1.049、1.014，DA均值4.538；RT日均-19.584、-13.000、-0.331，'
         'RMSE152.354。新增Q中位日比率校准，强度0.65、收缩常数2.5，'
         '避免将固定MW偏移施加到所有出力；DA0.35全局+0.10块、常数4，'
         'RT0.30中位数+0.15稳健块、常数5。残差截尾25/100/350并中心化，'
         '尺度0.55/0.65/0.75，中心0.60、情景0.40；此前未执行提案没有Q中心修正。', '''
ratio=np.median(safe_ratio(ha[:,:,0],hf[:,:,0]).mean(axis=1))
center[:,0]*=1.0+n/(n+2.5)*0.65*(ratio-1.0)
center[:,1]+=n/(n+4.0)*(0.35*g[1]+0.10*b[:,1])
center[:,2]+=n/(n+5.0)*(0.30*m[2]+0.15*rb[:,2])
r=np.clip(e-h,-np.array([25.0,100.0,350.0]),np.array([25.0,100.0,350.0]))
r-=r.mean(axis=0)
r*=np.array([0.55,0.65,0.75])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''),
]


CASES += [
    (21, '此前提案已接受并执行。Q日均3.449、0.906、0.929连续正，'
         'DA-1.987、-0.726、-5.818连续负；RT均值1.895而第二块-46.119。'
         '新增Q中心0.40全局+0.15块、收缩常数3，DA增强至0.40全局+0.15稳健块、常数3。'
         'RT仅0.15稳健块、常数6。继承块平滑思路并采用80%小时加20%块残差，'
         '尺度0.50/0.70/0.75，中心0.60、情景0.40；接受标记不证明本次修改会增益。', '''
center[:,0]+=n/(n+3.0)*(0.40*g[0]+0.15*b[:,0])
center[:,1]+=n/(n+3.0)*(0.40*g[1]+0.15*rb[:,1])
center[:,2]+=n/(n+6.0)*0.15*rb[:,2]
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.80*r+0.20*br)*np.array([0.50,0.70,0.75])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''),
    (22, '此前提案未接受，当前为点预测。RT均误差-0.330，日均-1.928、-6.356、7.293；'
         'DA均值-3.351、RMSE40.279，第二块-14.689与第三块12.856相反。'
         '本次不继承未执行提案的价差中心修正，RT与Q维持中心；'
         'DA取0.20日均中位数+0.15稳健块、收缩常数5。'
         '联合残差尺度0.50/0.85/0.70，中心0.55、情景0.45；较大DA波动通过情景影响出清，'
         '不据近零RT均误差排除其决策影响。', '''
center[:,1]+=n/(n+5.0)*(0.20*m[1]+0.15*rb[:,1])
r=(e-h)*np.array([0.50,0.85,0.70])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
'''),
    (23, '此前提案未接受，当前为点预测。Q日均-0.173、-0.467、-0.713均负；'
         'DA日均9.313、2.996、-8.554跨零，RT-48.395、37.743、-4.318也跨零，'
         '但RT四块均为小负值。Q用0.30全局、收缩常数4；DA仅0.20块、常数5，'
         'RT仅0.25全局、常数5，不追随单日RT幅度或DA趋势。'
         '中心0.65、联合情景0.35，尺度0.40/0.70/0.75。', '''
center[:,0]+=n/(n+4.0)*0.30*g[0]
center[:,1]+=n/(n+5.0)*0.20*b[:,1]
center[:,2]+=n/(n+5.0)*0.25*g[2]
r=(e-h)*np.array([0.40,0.70,0.75])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.65,np.full(n,0.35/n)])
'''),
    (24, '此前提案已接受并执行。Q日均-1.360、-1.256、-2.361及四个块均为负；'
         'RT日均44.568、0.769、17.188全正，均值20.842，末块却为-25.068。'
         '加强Q为0.50日均中位数+0.15块，RT为0.45全局+0.20稳健块，收缩常数均3；'
         'DA仅0.15全局+0.10块、常数5。残差采用75%小时与25%块，'
         '尺度0.45/0.70/0.80，中心0.55、情景0.45；用稳健块保留RT时段差异。', '''
center[:,0]+=n/(n+3.0)*(0.50*m[0]+0.15*b[:,0])
center[:,1]+=n/(n+5.0)*(0.15*g[1]+0.10*b[:,1])
center[:,2]+=n/(n+3.0)*(0.45*g[2]+0.20*rb[:,2])
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.75*r+0.25*br)*np.array([0.45,0.70,0.80])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
'''),
    (25, '此前提案已接受并执行。Q均误差0.135、DA-0.112，RT日均21.050、1.463、-5.117，'
         'RT均值5.799并非三日同向；DA第二块-11.362，其他块方向不一。'
         'DA保留0.15块、收缩常数5，RT降低为0.15日均中位数+0.10稳健块、常数6，'
         'Q中心不动。中心权重提高至0.65；其余0.35用85%小时加15%块的联合残差，'
         '尺度0.45/0.75/0.75，减少三日方向不稳时的中心迁移。', '''
center[:,1]+=n/(n+5.0)*0.15*b[:,1]
center[:,2]+=n/(n+6.0)*(0.15*m[2]+0.10*rb[:,2])
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.85*r+0.15*br)*np.array([0.45,0.75,0.75])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.65,np.full(n,0.35/n)])
'''),
    (26, '此前提案未接受，当前为点预测。Q日均2.510、1.035、0.279均正；'
         'DA均值0.045，RT日均44.302、-11.271、-9.660，RMSE156.000，'
         '第二第三块50.372与-65.507。Q取0.40日均中位数、收缩常数3；'
         'DA仅0.10块、常数6，RT取0.20日均中位数+0.15稳健块、常数6。'
         '不沿用未执行提案的加权全局RT均值；残差截尾20/100/375再中心化，'
         '尺度0.45/0.70/0.80，中心0.60、情景0.40，以保留较宽RT分布。', '''
center[:,0]+=n/(n+3.0)*0.40*m[0]
center[:,1]+=n/(n+6.0)*0.10*b[:,1]
center[:,2]+=n/(n+6.0)*(0.20*m[2]+0.15*rb[:,2])
r=np.clip(e-h,-np.array([20.0,100.0,375.0]),np.array([20.0,100.0,375.0]))
r-=r.mean(axis=0)
r*=np.array([0.45,0.70,0.80])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''),
    (27, '此前提案已接受并执行。DA三日日均-4.432、-7.055、-17.620，四块均负，'
         'RT均值21.196且四块均正，但中间日-6.234；Q均值0.828、日均有正有负。'
         '相较执行方案弱DA/RT中心，DA改0.55全局+0.20块、收缩常数2.5，'
         'RT0.40全局+0.15中位数+0.15稳健块、常数3。Q改弱0.20中位数、常数5。'
         '继承80%小时加20%块残差，尺度0.45/0.75/0.75，中心0.55、情景0.45。', '''
center[:,0]+=n/(n+5.0)*0.20*m[0]
center[:,1]+=n/(n+2.5)*(0.55*g[1]+0.20*b[:,1])
center[:,2]+=n/(n+3.0)*(0.40*g[2]+0.15*m[2]+0.15*rb[:,2])
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.80*r+0.20*br)*np.array([0.45,0.75,0.75])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
'''),
    (28, '此前提案已接受并执行。DA日均-1.694、-11.061、-0.050均非正，'
         '末块-15.985、首块9.525；RT均误差0.286，日均-4.920、-6.579、12.358。'
         'DA中心改为0.35全局+0.20稳健块、收缩常数3.5；'
         'RT去掉执行源码中较重日均中位数项，只用0.10去均值块、常数6。'
         'Q中心不动，联合残差尺度0.40/0.75/0.70，中心0.65、情景0.35；'
         'RT近零总体偏差并不消除联合波动的作用。', '''
center[:,1]+=n/(n+3.5)*(0.35*g[1]+0.20*rb[:,1])
center[:,2]+=n/(n+6.0)*0.10*(b[:,2]-g[2])
r=(e-h)*np.array([0.40,0.75,0.70])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.65,np.full(n,0.35/n)])
'''),
    (29, '此前提案已接受并执行。DA日均-4.203、1.616、3.458，总均值0.290；'
         'RT日均-16.272、15.927、27.617，第三块-33.251，其他块正。'
         '弱化已执行较重DA中位数校准为0.10全局+0.15块、收缩常数5；'
         'RT采用0.30全局+0.20稳健块、常数4，Q仅0.15全局、常数5。'
         '联合残差尺度0.45/0.70/0.75，中心0.60、情景0.40；不上调为末日趋势外推。', '''
center[:,0]+=n/(n+5.0)*0.15*g[0]
center[:,1]+=n/(n+5.0)*(0.10*g[1]+0.15*b[:,1])
center[:,2]+=n/(n+4.0)*(0.30*g[2]+0.20*rb[:,2])
r=(e-h)*np.array([0.45,0.70,0.75])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''),
    (30, '此前提案已接受并执行。Q均值0.209但RMSE8.043，日均-0.986、-0.407、2.018；'
         'DA均值-1.261，RT-0.394，二者日均均跨零。'
         '去掉执行源码的Q比例中心项，DA仅0.15日均中位数+0.10块、收缩常数6；'
         'RT只0.15稳健块、常数6。用85%小时与15%块联合残差，'
         '尺度0.60/0.75/0.75、中心0.60、情景0.40；Q较大误差进入分布而非方向校准。', '''
center[:,1]+=n/(n+6.0)*(0.15*m[1]+0.10*b[:,1])
center[:,2]+=n/(n+6.0)*0.15*rb[:,2]
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.85*r+0.15*br)*np.array([0.60,0.75,0.75])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''),
]


CASES += [
    (31, '此前提案未接受，当前为点预测。DA均误差-7.928且四块均负；RT均误差-9.979，'
         '日均4.032、-12.627、-21.342，第三块-39.555。'
         '采用共享价格水平与价差校准：DA水平由0.40全局+0.15块、收缩常数3.5确定，'
         'RT在同一水平偏移上增加0.25全局价差误差+0.15稳健块价差误差、常数5。'
         '这只是类似全局偏差的收缩建模假设，非因果结论。Q不校准，'
         '联合尺度0.40/0.75/0.75，中心0.60、情景0.40。', '''
level=n/(n+3.5)*(0.40*g[1]+0.15*b[:,1])
spread=n/(n+5.0)*(0.25*(g[2]-g[1])+0.15*(rb[:,2]-rb[:,1]))
center[:,1]+=level
center[:,2]+=level+spread
r=(e-h)*np.array([0.40,0.75,0.75])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''),
    (32, '此前提案未接受，当前为点预测。DA日均-4.124、16.445、10.440，'
         '第一第四块15.326和9.419；RT三日日均-2.236、-2.228、-19.668均负。'
         '增强DA校准为0.45全局+0.20块、收缩常数3；RT用0.35全局+0.15稳健块、常数4，'
         '同时保留末日负偏差可能暂时的限制。Q均值-0.240不改中心。'
         '中心0.60、情景0.40，联合尺度0.40/0.65/0.70，取代当前单点预测。', '''
center[:,1]+=n/(n+3.0)*(0.45*g[1]+0.20*b[:,1])
center[:,2]+=n/(n+4.0)*(0.35*g[2]+0.15*rb[:,2])
r=(e-h)*np.array([0.40,0.65,0.70])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''),
    (33, '此前提案未接受，当前为点预测。DA日均16.989、-3.763、0.556，'
         '其均值4.594由第一日拉动；RT日均-46.890、-30.718、19.542，'
         '第二至第四块均负，Q均值-0.889。DA用0.25中位数+0.10块、收缩常数5，'
         'RT0.40全局+0.20稳健块、常数4，Q仅0.20全局、常数5。'
         '残差截尾20/100/325后再中心化，尺度0.45/0.70/0.80，中心0.60、情景0.40；'
         'RT末日反向使校准不能视为确定下调。', '''
center[:,0]+=n/(n+5.0)*0.20*g[0]
center[:,1]+=n/(n+5.0)*(0.25*m[1]+0.10*b[:,1])
center[:,2]+=n/(n+4.0)*(0.40*g[2]+0.20*rb[:,2])
r=np.clip(e-h,-np.array([20.0,100.0,325.0]),np.array([20.0,100.0,325.0]))
r-=r.mean(axis=0)
r*=np.array([0.45,0.70,0.80])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''),
    (34, '此前提案未接受，当前为点预测。RT日均5.930、2.014、7.657均正，'
         '但第一块49.204而其余块负；DA日均2.723、-1.270、-7.726，Q均误差0.208。'
         'RT采用0.45日均中位数+0.15稳健块、收缩常数4，使稳定的小全局偏差优先于单块幅度；'
         'DA0.20全局+0.15稳健块、常数5，Q不校准。'
         '中心0.65、情景0.35，联合残差尺度0.45/0.70/0.70，保留跨变量和时序对应。', '''
center[:,1]+=n/(n+5.0)*(0.20*g[1]+0.15*rb[:,1])
center[:,2]+=n/(n+4.0)*(0.45*m[2]+0.15*rb[:,2])
r=(e-h)*np.array([0.45,0.70,0.70])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.65,np.full(n,0.35/n)])
'''),
    (35, '此前提案已接受并执行。RT日均-9.347、-5.144、-6.706相近且均负，'
         '首块-49.203、第三块32.319；Q均值-0.127、DA-0.644较小。'
         'RT改为0.60日均中位数+0.15稳健块、收缩常数2.5，'
         'DA减为0.15块、常数5，取消Q中心调整。残差仍作块平滑但调整为80%小时+20%块，'
         '尺度0.40/0.75/0.70，中心0.60、情景0.40。稳定日均并不能验证块形状外推。', '''
center[:,1]+=n/(n+5.0)*0.15*b[:,1]
center[:,2]+=n/(n+2.5)*(0.60*m[2]+0.15*rb[:,2])
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.80*r+0.20*br)*np.array([0.40,0.75,0.70])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''),
    (36, '此前提案未接受，当前为点预测。DA日均-3.298、3.065、-0.384均值近零，'
         'RT日均0.877、4.344、7.241均正，首块-32.989而末块40.129。'
         'DA只保留0.10块、收缩常数6；RT采用0.40全局+0.20稳健块、常数4，'
         'Q仅0.15日均中位数、常数5。与未执行旧方案相比削弱DA总体校准、强化RT结构。'
         '中心0.60、情景0.40，联合残差尺度0.40/0.70/0.70；不直接把历史补偿项当作修改收益。', '''
center[:,0]+=n/(n+5.0)*0.15*m[0]
center[:,1]+=n/(n+6.0)*0.10*b[:,1]
center[:,2]+=n/(n+4.0)*(0.40*g[2]+0.20*rb[:,2])
r=(e-h)*np.array([0.40,0.70,0.70])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''),
    (37, '此前提案未接受，当前为点预测。RT日均0.468、-21.126、-20.539，'
         '四个六小时块均值-10.315至-17.193，全天负向较一致；DA日均4.941、7.629、-5.591。'
         'RT用0.50全局+0.20日均中位数、收缩常数3，选择全日水平以免从三天拟合多块。'
         'DA仅0.20全局+0.10块、常数5，Q均误差0.636不校准。'
         '联合尺度0.45/0.65/0.75，中心0.60、情景0.40，保留第一日近零RT的可能。', '''
center[:,1]+=n/(n+5.0)*(0.20*g[1]+0.10*b[:,1])
center[:,2]+=n/(n+3.0)*(0.50*g[2]+0.20*m[2])
r=(e-h)*np.array([0.45,0.65,0.75])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''),
    (38, '此前提案未接受，当前为点预测。DA日均18.305、-9.222、1.449，'
         'RT38.418、-25.661、-4.860同时存在大幅反向日；DA RMSE40.618，Q7.298。'
         'DA改0.20日均中位数+0.15稳健块，RT0.10日均中位数+0.15稳健块，收缩常数均5；'
         'Q仅0.10全局、常数6。相较旧未执行提案较强DA均值修正，更多表达联合不确定性。'
         '残差混合85%小时+15%块，尺度0.50/0.85/0.75，中心0.55、情景0.45。', '''
center[:,0]+=n/(n+6.0)*0.10*g[0]
center[:,1]+=n/(n+5.0)*(0.20*m[1]+0.15*rb[:,1])
center[:,2]+=n/(n+5.0)*(0.10*m[2]+0.15*rb[:,2])
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.85*r+0.15*br)*np.array([0.50,0.85,0.75])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
'''),
    (39, '此前提案未接受，当前为点预测。DA日均-0.494、7.176、8.103，'
         '首末块10.764与8.989而中间两块接近零；RT日均12.079、26.021、-13.795。'
         'DA采用0.35全局+0.20稳健块、收缩常数3.5，RT仅0.25全局+0.15稳健块、常数5；'
         'Q均误差-0.377不校准。联合残差尺度0.40/0.75/0.75，中心0.60、情景0.40。'
         'DA两日重复方向支持有限调高，但没有归因证据把现有利润解释为某价格维度造成。', '''
center[:,1]+=n/(n+3.5)*(0.35*g[1]+0.20*rb[:,1])
center[:,2]+=n/(n+5.0)*(0.25*g[2]+0.15*rb[:,2])
r=(e-h)*np.array([0.40,0.75,0.75])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''),
    (40, '此前提案已接受并执行。DA日均-1.702、-5.498、15.307，均值2.702受末日影响；'
         'RT4.165、1.008、4.330小幅同正，Q均值0.526但RMSE8.890。'
         'DA中心减为0.20日均中位数+0.10块、收缩常数6；RT采用0.35日均中位数+0.10稳健块、'
         '常数4。Q不调整中心，但联合残差Q尺度提高到0.65，DA/RT为0.75/0.70。'
         '中心0.60、情景0.40，减少对单个DA正偏日的中心依赖。', '''
center[:,1]+=n/(n+6.0)*(0.20*m[1]+0.10*b[:,1])
center[:,2]+=n/(n+4.0)*(0.35*m[2]+0.10*rb[:,2])
r=(e-h)*np.array([0.65,0.75,0.70])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''),
]


CASES += [
    (41, '此前提案未接受，当前为点预测。DA日均5.236、0.526、8.953均正；'
         'RT日均-42.754、-27.984、-2.708虽均负但向零回归，第三块-68.546。'
         'DA取0.45全局+0.15稳健块、收缩常数3；RT使用0.85逐日衰减权重，'
         '0.45加权全局+0.15加权块、常数3.5，降低最早负偏日的影响。'
         'Q中心不动；中心0.60、其余0.40按同一日权重，联合尺度0.40/0.65/0.80。'
         '不外推RT回升趋势，只在已有历史内加权。', '''
w=0.85**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
bw=np.repeat(hw.reshape(4,6,3).mean(axis=1),6,axis=0)
center[:,1]+=n/(n+3.0)*(0.45*g[1]+0.15*rb[:,1])
center[:,2]+=n/(n+3.5)*(0.45*hw[:,2].mean()+0.15*bw[:,2])
r=(e-hw)*np.array([0.40,0.65,0.80])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,0.40*w])
'''),
    (42, '此前提案已接受并执行。RT日均-45.190、-6.602、-7.805，首块-102.528，'
         '第二块46.257；DA日均1.135、-9.679、3.635，Q均误差-0.255。'
         'RT中心改为0.40日均中位数+0.15稳健块、收缩常数3.5，减少首日对全局均值的影响；'
         'DA减为0.10全局+0.10块、常数6，Q不校准。'
         '残差截尾20/100/325再中心化，尺度0.45/0.70/0.80，中心0.60、情景0.40；'
         '截尾是有限样本尾部收缩，不是确定极值不会重现。', '''
center[:,1]+=n/(n+6.0)*(0.10*g[1]+0.10*b[:,1])
center[:,2]+=n/(n+3.5)*(0.40*m[2]+0.15*rb[:,2])
r=np.clip(e-h,-np.array([20.0,100.0,325.0]),np.array([20.0,100.0,325.0]))
r-=r.mean(axis=0)
r*=np.array([0.45,0.70,0.80])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''),
    (43, '此前提案未接受，当前为点预测。DA日均-16.047、-7.936、2.826，'
         'RT日均17.755、40.547、0.567全正，末块DA-17.595与RT47.158方向相反。'
         'DA采用0.35全局+0.15稳健块、收缩常数4；RT0.40全局+0.20中位数+0.15稳健块、'
         '常数3；Q仅0.10全局、常数6。保留价格间相反误差的同日对应，'
         '联合尺度0.45/0.75/0.75，中心0.55、情景0.45；较大价差误差不等价于可获得收益。', '''
center[:,0]+=n/(n+6.0)*0.10*g[0]
center[:,1]+=n/(n+4.0)*(0.35*g[1]+0.15*rb[:,1])
center[:,2]+=n/(n+3.0)*(0.40*g[2]+0.20*m[2]+0.15*rb[:,2])
r=(e-h)*np.array([0.45,0.75,0.75])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
'''),
    (44, '此前提案已接受并执行。RT日均26.201、-52.402、-64.111，'
         '第二第三块-40.881和-80.627；DA日均8.147、8.060、-10.814，Q均值0.497。'
         'RT从等权校准改为0.80逐日衰减，0.50加权全局+0.20加权块、收缩常数3，'
         '保留第一日正向情景而不延伸负趋势。DA仅0.10全局+0.10块、常数6，'
         'Q减为0.10全局、常数6。中心0.55、其余0.45按日权重，联合尺度0.50/0.70/0.80。', '''
w=0.80**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
bw=np.repeat(hw.reshape(4,6,3).mean(axis=1),6,axis=0)
center[:,0]+=n/(n+6.0)*0.10*g[0]
center[:,1]+=n/(n+6.0)*(0.10*g[1]+0.10*b[:,1])
center[:,2]+=n/(n+3.0)*(0.50*hw[:,2].mean()+0.20*bw[:,2])
r=(e-hw)*np.array([0.50,0.70,0.80])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,0.45*w])
'''),
    (45, '此前提案未接受，当前为点预测。Q均值-1.062且四块均负；'
         'DA日均2.746、1.357、0.347全正，RT-5.746、37.748、-9.202，均值7.600受中间日影响。'
         'Q新增0.35中位数+0.10全局、收缩常数4；DA0.40全局+0.10稳健块、常数4；'
         'RT由未执行提案的正均值中心改为0.15日均中位数+0.10稳健块、常数6。'
         '中心0.65、情景0.35，联合尺度0.45/0.60/0.80，保留RT较宽误差分布。', '''
center[:,0]+=n/(n+4.0)*(0.35*m[0]+0.10*g[0])
center[:,1]+=n/(n+4.0)*(0.40*g[1]+0.10*rb[:,1])
center[:,2]+=n/(n+6.0)*(0.15*m[2]+0.10*rb[:,2])
r=(e-h)*np.array([0.45,0.60,0.80])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.65,np.full(n,0.35/n)])
'''),
    (46, '此前提案已接受并执行。Q日均-1.624、-1.186、-1.215，'
         'DA1.332、1.599、1.790均同向且稳定；RT-3.774、36.732、-25.515方向不定。'
         '新增Q0.55全局、收缩常数2.5；DA采用0.50全局+0.10稳健块、常数3。'
         'RT减为0.10全局+0.10稳健块、常数6，减少中位数方向强加。'
         '联合尺度0.45/0.65/0.80，中心0.60、情景0.40；Q校准仍针对代理出力，非遥测。', '''
center[:,0]+=n/(n+2.5)*0.55*g[0]
center[:,1]+=n/(n+3.0)*(0.50*g[1]+0.10*rb[:,1])
center[:,2]+=n/(n+6.0)*(0.10*g[2]+0.10*rb[:,2])
r=(e-h)*np.array([0.45,0.65,0.80])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''),
    (47, '此前提案未接受，当前为点预测。Q日均-3.566、-9.416、-17.602，'
         '比率0.986、0.956、0.925，均误差-10.195、RMSE21.186；DA日均均正约5至8，'
         'RT日均9.519、9.105、25.826也均正。用0.85逐日衰减加权估计Q比率，'
         '强度0.75、收缩常数2，并以0.10去均值Q块补充、常数4；不延伸Q下降趋势。'
         'DA0.60全局+0.15块、常数2，RT0.45全局+0.20中位数、常数2.5。'
         '联合残差同样按日权重中心化，尺度0.70/0.65/0.70，中心0.50、情景0.50。', '''
w=0.85**np.arange(n-1,-1,-1)
w/=w.sum()
hw=np.sum(e*w[:,None,None],axis=0)
ratio=np.sum(safe_ratio(ha[:,:,0],hf[:,:,0]).mean(axis=1)*w)
center[:,0]*=1.0+n/(n+2.0)*0.75*(ratio-1.0)
center[:,0]+=n/(n+4.0)*0.10*(b[:,0]-g[0])
center[:,1]+=n/(n+2.0)*(0.60*g[1]+0.15*b[:,1])
center[:,2]+=n/(n+2.5)*(0.45*g[2]+0.20*m[2])
r=(e-hw)*np.array([0.70,0.65,0.70])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.50,0.50*w])
'''),
    (48, '此前提案已接受并执行。Q日均2.092、1.297、0.420均正，'
         'RT2.011、16.761、27.898均正，第二块49.274；DA-9.778、4.875、-3.056交替。'
         '在执行方案基础上新增Q0.40日均中位数、收缩常数3；RT增强为0.45全局+0.20稳健块、'
         '常数3，DA仅0.20全局+0.10块、常数5。联合残差80%小时+20%块，'
         '尺度0.45/0.70/0.75，中心0.55、情景0.45；不把三日RT递增外推为下一期趋势。', '''
center[:,0]+=n/(n+3.0)*0.40*m[0]
center[:,1]+=n/(n+5.0)*(0.20*g[1]+0.10*b[:,1])
center[:,2]+=n/(n+3.0)*(0.45*g[2]+0.20*rb[:,2])
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.80*r+0.20*br)*np.array([0.45,0.70,0.75])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.55,np.full(n,0.45/n)])
'''),
    (49, '此前提案已接受并执行。DA日均9.342、5.372、5.193，四块均正，'
         'RT日均-0.301、67.436、0.329，均值22.488主要由一日拉动；Q均值0.006、RMSE7.995。'
         'DA提高为0.55全局+0.15块、收缩常数2.5；RT改0.20日均中位数+0.15稳健块、常数6，'
         'Q取消中心修正并在联合分布保留0.60残差尺度。DA/RT残差尺度0.70/0.80，'
         '中心0.60、情景0.40；高RT日仍作为情景，不全部移入预测中心。', '''
center[:,1]+=n/(n+2.5)*(0.55*g[1]+0.15*b[:,1])
center[:,2]+=n/(n+6.0)*(0.20*m[2]+0.15*rb[:,2])
r=(e-h)*np.array([0.60,0.70,0.80])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''),
    (50, '此前提案已接受并执行。DA日均6.628、1.128、0.703均正但趋小，'
         'RT-17.064、-15.512、18.555跨零；RT末块23.478而前三块负，Q均值-0.649。'
         'DA改0.30全局+0.20日均中位数+0.10块、收缩常数4，'
         'RT采用0.15全局+0.15稳健块、常数5，减少负中位数的中心作用；'
         'Q新增0.15全局、常数5。残差混合85%小时+15%块，尺度0.45/0.70/0.75，'
         '中心0.60、情景0.40；保留末日RT反向样本，不按历史利润重选方案。', '''
center[:,0]+=n/(n+5.0)*0.15*g[0]
center[:,1]+=n/(n+4.0)*(0.30*g[1]+0.20*m[1]+0.10*b[:,1])
center[:,2]+=n/(n+5.0)*(0.15*g[2]+0.15*rb[:,2])
r=e-h
br=np.repeat(r.reshape(n,4,6,3).mean(axis=2),6,axis=1)
r=(0.85*r+0.15*br)*np.array([0.45,0.70,0.75])
outcomes=np.concatenate((center[None],center[None]+r),axis=0)
return dict(outcomes=outcomes,weights=np.r_[0.60,np.full(n,0.40/n)])
'''),
]


def main():
    assert len(CASES) == 50
    assert [case[0] for case in CASES] == list(range(1, 51))
    for sid, evidence, body in CASES:
        record(BRANCH, WEEK, sid, evidence + LIMITS, body=COMMON + body)
    print('Submitted 50 without_attribution week 4 proposals.')


if __name__ == '__main__':
    main()
