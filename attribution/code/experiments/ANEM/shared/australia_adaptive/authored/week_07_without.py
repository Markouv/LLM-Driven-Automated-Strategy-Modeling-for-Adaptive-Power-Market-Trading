from engine import record
record('thermal','without_attribution',7,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    correction=.8*np.median(e[-2:],axis=0)+.2*np.median(e,axis=0)
    old=baseline_scenarios.mean(0);s=np.repeat([.35,.25,.2,.8],12)
    return dict(scenarios=baseline_scenarios+s*np.clip(forecast+correction-old,-80,80),options={})
''','夜间原始偏差17.45、-3.60、-3.66，校准后高估17.96；凌晨与上午仍低估8.20、6.73。','夜间优先转向最近两日偏差，其他时段小幅修正，纠正旧窗口向上校准的滞后。','短期反转可能不持续，保留20%七日中位信息。')
record('battery','without_attribution',7,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    correction=.75*np.median(e[-2:],axis=0)+.25*np.median(e,axis=0)
    old=baseline_scenarios.mean(0);s=np.repeat([.2,.2,.15,.8],12)
    return dict(scenarios=baseline_scenarios+s*np.clip(forecast+correction-old,-70,70),options={'throughput_premium':1.})
''','夜间有效高估18.78，后两日原始误差转负；三日循环成本9036，最后一日净利润445。','重点削弱过时的夜间上调，加入1澳元/MWh小幅规划循环惩罚，现金成本仍按原值。','低利润可能来自调频机会减少，额外循环惩罚只是待验证假设。')
