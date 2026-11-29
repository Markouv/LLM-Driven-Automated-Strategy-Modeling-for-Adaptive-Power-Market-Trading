from engine import record
record('thermal','without_attribution',9,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts;b=e.reshape(7,4,12).mean(2)
    level=.5*b[-1]+.5*np.median(b[-3:],axis=0)+.25*np.clip(b[-1]-b[-3],-15,15)
    shape=np.median(e,axis=0);shape-=np.repeat(shape.reshape(4,12).mean(1),12)
    target=forecast+np.repeat(level,12)+.4*shape
    old=baseline_scenarios.mean(0);s=np.repeat([.45,.45,.4,.6],12)
    return dict(scenarios=baseline_scenarios+s*np.clip(target-old,-60,60),options={})
''','四时段原始偏差均连续下降，晚间48.28降至21.65；滚动剩余均值偏差5.56、5.41、1.51、10.66。','使用时段水平与形状分解，并在近期水平加入限幅趋势，降低全局七天窗口滞后。','趋势只能弱外推，未把整个三日降幅直接延伸。')
record('battery','without_attribution',9,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts;b=np.median(e.reshape(7,4,12),axis=2)
    level=.6*b[-1]+.4*np.median(b[-3:],axis=0)+.2*np.clip(b[-1]-b[-3],-15,15)
    shape=np.median(e,axis=0);shape-=np.repeat(shape.reshape(4,12).mean(1),12)
    target=forecast+np.repeat(level,12)+.4*shape;old=baseline_scenarios.mean(0)
    return dict(scenarios=baseline_scenarios+.55*np.clip(target-old,-60,60),options={})
''','四时段仍低估9至14澳元，但原始偏差三日同向下降，夜间由48.28降至21.65；能量收入主导。','按近期稳健水平和弱趋势修正残差，保留45%滚动中心与部分半小时形状。','均值趋势和价差形状可能不同，不把水平校准视作确定利润改进。')
