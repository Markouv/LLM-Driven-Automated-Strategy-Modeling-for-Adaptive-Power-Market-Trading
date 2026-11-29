from engine import record
record('thermal','without_attribution',3,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=np.clip(history_actuals-history_forecasts,-150,150)
    recent=.3*e[-2]+.7*e[-1]
    trend=np.repeat(np.clip(e[-1].reshape(4,12).mean(1)-e[-3].reshape(4,12).mean(1),-15,15),12)
    target=forecast+.8*recent+.2*np.median(e,axis=0)+.2*trend
    old=baseline_scenarios.mean(0);center=.35*old+.65*target
    return dict(scenarios=baseline_scenarios+center-old,options={})
''','先前提案已通过；下午原始偏差由58.28降至24.95，校准后高估15.60，晚间仍低估7.86。',
'保留近期校准架构，将近期均值改为最近两日并加入限幅的时段趋势，减少下降偏差的滞后。','三日趋势样本很短，趋势外推仅取20%且限幅。')
record('battery','without_attribution',3,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    level=np.median(e[-2:].reshape(2,4,12),axis=(0,2))*np.array([1.,1.,.85,1.])
    shape=np.median(e,axis=0);shape-=np.repeat(shape.reshape(4,12).mean(1),12)
    target=forecast+np.repeat(np.clip(level,-100,100),12)+.25*np.clip(shape,-30,30)
    old=baseline_scenarios.mean(0)
    return dict(scenarios=baseline_scenarios+.75*(target-old),options={})
''','此前策略通过；下午有效高估17.94，原始偏差连续下降，夜间剩余误差较小；能量收入占主要部分。',
'保留水平/形状分解，水平改用最近两日，下午水平校准缩减15%，减少价差误放大。','时段缩减来自当前已知误差，可能在偏差回升时错失机会。')
