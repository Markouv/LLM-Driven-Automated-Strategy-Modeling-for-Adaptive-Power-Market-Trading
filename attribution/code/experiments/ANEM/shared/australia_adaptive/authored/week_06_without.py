from engine import record
record('thermal','without_attribution',6,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    correction=.8*np.median(e[-3:],axis=0)+.2*np.median(e,axis=0)
    old=baseline_scenarios.mean(0);s=np.repeat([.1,.65,.1,.45],12)
    return dict(scenarios=baseline_scenarios+s*np.clip(forecast+correction-old,-60,60),options={})
''','校准后上午低估15.67且三日原始偏差43.58至50.59稳定，晚间低估10.17，其余均值偏差约3。','改为上午和晚间重点近期校准，保持其他时段90%基线。','晚间第三日偏差较大，45%强度避免完全追随单日变化。')
record('battery','without_attribution',6,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    correction=.7*np.median(e[-3:],axis=0)+.3*np.median(e,axis=0)
    correction=np.convolve(np.pad(correction,(1,1),mode='edge'),np.ones(3)/3,mode='valid')
    old=baseline_scenarios.mean(0);s=np.repeat([.15,.6,.15,.6],12)
    return dict(scenarios=baseline_scenarios+s*np.clip(forecast+correction-old,-60,60),options={})
''','滚动全为强度1，仍在上午和晚间低估；三天能量收入3.32万，FCAS0.99万，循环成本1.18万。','重点校准两个剩余偏差时段，平滑历史残差，保持真实循环成本与风险中性规划。','近期调频收益较小不代表未来仍小，不据此删除调频权限。')
