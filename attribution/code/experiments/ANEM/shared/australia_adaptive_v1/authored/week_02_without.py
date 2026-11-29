from engine import record
record('thermal','without_attribution',2,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    recent=np.average(np.clip(e[-3:],-150,150),axis=0,weights=[.2,.3,.5])
    estimate=.8*recent+.2*np.median(e,axis=0)
    old=baseline_scenarios.mean(0)
    center=.35*old+.65*(forecast+estimate)
    return dict(scenarios=baseline_scenarios+center-old,options={})
''','2月1—3日四个时段均持续低估，平均33.69至58.50；滚动校准后下午低估仍66.75，三日同向。',
'增加近期三日误差的时间权重，向近期截尾校准中心移动65%，改善旧7天混合记录的滞后。',
'跨月出现的均值变化未必持续；不查看后4天结果再改参数。')
record('battery','without_attribution',2,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    level=np.median(e[-3:].reshape(3,4,12),axis=(0,2))
    shape=np.median(e,axis=0);shape-=np.repeat(shape.reshape(4,12).mean(1),12)
    correction=np.repeat(np.clip(level,-100,100),12)+.3*np.clip(shape,-30,30)
    old=baseline_scenarios.mean(0);center=.25*old+.75*(forecast+correction)
    return dict(scenarios=baseline_scenarios+center-old,options={})
''','三日所有时段价格明显低估，基线校准强度均为0，平均偏差33.69至58.50澳元；循环成本三日1.35万。',
'将时段价格水平与半小时形状分开，主要修正持续水平偏差，较小修正局部形状；本周不增加额外循环或风险惩罚。',
'只提高水平也可能改变FCAS与能量配置，收益仍取决于后4天验收。')
