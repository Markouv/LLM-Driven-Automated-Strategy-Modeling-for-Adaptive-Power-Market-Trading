from engine import record
record('thermal','with_attribution',7,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    correction=.7*np.median(e[-3:],axis=0)+.3*np.quantile(e,.6,axis=0)
    correction[36:]=.8*np.median(e[-2:,36:],axis=0)+.2*np.median(e[:,36:],axis=0)
    old=baseline_scenarios.mean(0);s=np.repeat([.8,.4,.15,.3],12)
    return dict(scenarios=baseline_scenarios+s*np.clip(forecast+correction-old,-80,80),options={})
''','凌晨净归因9.64万，占总额约66%，主要是可盈利增发；夜间虽高估17.96，修正净收益仅1.02万。','优先凌晨和上午的持续低估，夜间只30%追踪最近两日反转，避免按误差幅度盲目分配修改。','时段归因依赖历史价格和出力区间，未来可能转移。')
record('battery','with_attribution',7,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    correction=.65*np.median(e[-3:],axis=0)+.35*np.median(e,axis=0)
    correction[36:]=.8*np.median(e[-2:,36:],axis=0)+.2*np.median(e[:,36:],axis=0)
    old=baseline_scenarios.mean(0);s=np.repeat([.1,.6,.4,.65],12)
    return dict(scenarios=baseline_scenarios+s*np.clip(forecast+correction-old,-70,70),options={'throughput_premium':1.})
''','上午净归因1897最大，下午1472、晚间1488；晚间纠正带来682循环成本节约，上午另节约311。','同时修正上午形状与夜间过度校准，保留下午适度修正，增加1澳元规划循环惩罚。','下午仍有增循环带来的正收益，惩罚保持轻量。')
