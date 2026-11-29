from engine import record
record('thermal','without_attribution',8,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    correction=.7*np.median(e,axis=0)+.3*np.median(e[-3:],axis=0)
    old=baseline_scenarios.mean(0);s=np.repeat([.15,.25,.35,.35],12)
    return dict(scenarios=baseline_scenarios+s*np.clip(forecast+correction-old,-60,60),options={})
''','当前策略通过，但夜间原始日偏差45.37、-16.86、24.77明显翻转，均值剩余偏差小而MAE33.79。','撤回激进的两日夜间追踪，改以7日中位为主，缩小夜间权重，保留原预测尖峰。','稳健中位也可能错过真正状态变化，需验收。')
record('battery','without_attribution',8,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    correction=np.median(e,axis=0)
    correction=np.convolve(np.pad(correction,(1,1),mode='edge'),np.ones(3)/3,mode='valid')
    old=baseline_scenarios.mean(0)
    return dict(scenarios=baseline_scenarios+.3*np.clip(forecast+correction-old,-60,60),options={'risk_weight':.03,'tail_mass':.25})
''','基线校准后均值误差均在±5.1内，但后半日MAE26.63、30.96；能量收入受单日尖峰主导。','仅小幅修正中位残差形状，并加入0.03尾部短缺权重；不裁剪原预测尖峰、不改变真实现金。','尾部风险偏好可能减少尖峰收益，不能从历史大盈利推断需要完全避险。')
