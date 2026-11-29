from engine import record
record('thermal','without_attribution',5,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    estimate=.5*np.median(e[-3:],axis=0)+.5*np.median(e,axis=0)
    estimate=np.convolve(np.pad(estimate,(1,1),mode='edge'),np.ones(3)/3,mode='valid')
    old=baseline_scenarios.mean(0);s=np.repeat([.15,.15,.65,.1],12)
    return dict(scenarios=baseline_scenarios+s*np.clip(forecast+estimate-old,-60,60),options={})
''','前次策略已通过，下午剩余偏差8.03、MAE21.15，其余时段均值误差约3，三日未见启停成本。',
'保留下午主校准，略降低近期权重并对估计做邻近三点平滑，减少半小时噪声。','平滑可能抹去真实尖峰，故只作用于残差估计。')
record('battery','without_attribution',5,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    estimate=.7*np.median(e,axis=0)+.3*np.median(e[-3:],axis=0)
    old=baseline_scenarios.mean(0);center=.4*old+.6*(forecast+np.clip(estimate,-80,100))
    return dict(scenarios=baseline_scenarios+center-old,options={'risk_weight':.02,'tail_mass':.25})
''','当前回退基线强度0.5、0.25、1，全时段仍低估9.14至22.20；能量和调频收益规模相近。',
'用7天为主的中位误差修正剩余低估，保持40%滚动中心并给很轻尾部风险权重。','均值校准未必提高套利收益，不能仅凭MAE判断验收。')
