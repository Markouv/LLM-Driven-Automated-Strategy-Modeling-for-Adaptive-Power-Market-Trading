from engine import record
record('thermal','with_attribution',3,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    correction=.8*np.median(e[-2:],axis=0)+.2*np.median(e,axis=0)
    correction[24:36]*=.8
    old=baseline_scenarios.mean(0);s=np.repeat([.15,.4,.8,.65],12)
    return dict(scenarios=baseline_scenarios+s*(forecast+np.clip(correction,-100,120)-old),options={})
''','下午有效高估18.73，修正可节省23.73万成本、减少15.42万收入，净增8.35万；晚间净增5.37万，凌晨仅0.31万。',
'保留时段校准，重点降低下午过度修正，转用最近两日；加强晚间校准，弱化凌晨修改。','日内成本收益关系可能改变，时段目标仅由历史确定。')
record('battery','with_attribution',3,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    correction=.65*np.median(e[-3:],axis=0)+.35*np.median(e,axis=0)
    correction=np.convolve(np.pad(correction,(1,1),mode='edge'),np.ones(3)/3,mode='valid')
    old=baseline_scenarios.mean(0);s=np.repeat([.1,.3,.4,.65],12)
    return dict(scenarios=baseline_scenarios+s*(forecast+np.clip(correction,-80,100)-old),options={'throughput_premium':.5})
''','当前为滚动回退；晚间归因2713澳元最高，包含898循环成本节约；下午虽增加1945循环成本仍净增1704。',
'从滚动中心作小幅时段修正，主要修正晚间，加入每MWh仅0.5澳元规划循环惩罚，真实循环成本不变。','惩罚过大会损失有价值的下午循环，故只采用很小幅度并验收。')
