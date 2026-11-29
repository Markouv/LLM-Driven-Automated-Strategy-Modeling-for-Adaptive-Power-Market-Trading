from engine import record
record('thermal','with_attribution',9,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    correction=.6*np.median(e[-3:],axis=0)+.4*np.median(e,axis=0)
    old=baseline_scenarios.mean(0);s=np.repeat([0.,.55,.65,.15],12)
    return dict(scenarios=baseline_scenarios+s*np.clip(forecast+correction-old,-70,70),options={})
''','上午、下午净归因3.03万和5.58万，凌晨仅513、夜间6216；四时段偏差均下降。','将修改集中在06—18时的半小时残差，避免因为夜间均值误差较大而大幅改动低价值时段。','近期下降并非充分的收益信号，采用60%近期中位而不强趋势外推。')
record('battery','with_attribution',9,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    correction=.65*np.median(e[-2:],axis=0)+.35*np.median(e,axis=0)
    old=baseline_scenarios.mean(0);s=np.repeat([0.,.65,.6,0.],12)
    return dict(scenarios=baseline_scenarios+s*np.clip(forecast+correction-old,-70,70),options={})
''','上午、下午净归因2749、2464，凌晨为-108，晚间仅70；上午增加循环仍有正净收益。','只调整上午和下午，近期窗口缩至两日追踪已知下降；不额外惩罚循环，不触碰两端低/负贡献时段。','时段优先级只是本周历史证据，不能保证后续排序。')
