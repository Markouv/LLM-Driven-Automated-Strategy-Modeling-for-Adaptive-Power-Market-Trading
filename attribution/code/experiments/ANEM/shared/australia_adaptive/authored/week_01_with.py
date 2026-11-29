from engine import record
record('thermal','with_attribution',1,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    robust=.7*np.median(e,axis=0)+.3*np.mean(np.clip(e[-3:],-80,80),axis=0)
    strength=np.repeat([.1,.15,.65,.15],12)
    old=baseline_scenarios.mean(0)
    center=old+strength*(forecast+np.clip(robust,-45,60)-old)
    return dict(scenarios=baseline_scenarios+center-old,options={})
''','下午归因利润15.52万，占四时段20.65万的大部分；增加收入44.80万但额外运行成本29.21万。晚间误差虽大，净影响仅1.26万。',
'将校准主要放在12—18时，采用中位残差与近期截尾均值融合，其他时段保留85%至90%滚动中心；不添加与主要损失方向相反的全面保守惩罚。',
'下午正偏差可能是短时冲击，65%调整仍须独立4天验收。')
record('battery','with_attribution',1,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    correction=.6*np.median(e,axis=0)+.4*np.median(e[-3:],axis=0)
    correction=np.convolve(np.pad(correction,(1,1),mode='edge'),np.ones(3)/3,mode='valid')
    strength=np.repeat([.1,.25,.55,.5],12)
    old=baseline_scenarios.mean(0)
    center=old+strength*(forecast+np.clip(correction,-45,45)-old)
    return dict(scenarios=baseline_scenarios+center-old,options={'risk_weight':.04,'tail_mass':.25})
''','下午与晚间贡献3668、2923澳元，合计约75%；下午修正同时损失1651澳元FCAS但降低547澳元循环成本，需兼顾能量与调频。',
'重点修正后半日相对价差，保留前半日滚动结构；轻度CVaR权重0.04缓和近期尖峰误差，不更改真实FCAS或循环成本。',
'归因是已实现历史上的反事实，不能保证未来存在同方向可交易价差。')
