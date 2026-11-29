from engine import record
record('thermal','without_attribution',4,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    target=forecast+.7*np.median(e[-3:],axis=0)+.3*np.median(e,axis=0)
    old=baseline_scenarios.mean(0);s=np.repeat([.1,.1,.7,.1],12)
    return dict(scenarios=baseline_scenarios+s*np.clip(target-old,-70,70),options={})
''','当前滚动回退，下午有效低估24.31且三日原始误差均超过52，其余时段平均剩余误差不足3.3。',
'本周只重点修正下午，采用近期与7天中位误差融合，其他时段保持90%滚动输入。','下午上涨可能结束，保留70澳元单次校准限幅。')
record('battery','without_attribution',4,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    level=np.median(e[-3:].reshape(3,4,12),axis=(0,2))*np.array([1.,1.,1.05,1.])
    shape=np.median(e,axis=0);shape-=np.repeat(shape.reshape(4,12).mean(1),12)
    target=forecast+np.repeat(np.clip(level,-100,120),12)+.25*np.clip(shape,-30,30)
    old=baseline_scenarios.mean(0)
    return dict(scenarios=baseline_scenarios+.75*(target-old),options={})
''','已部署前次策略，下午低估29.50，三日偏差52.72、74.74、55.33；其他时段均值误差较小。',
'保留水平/形状架构，将下午原0.85缩减改为1.05，水平窗口恢复3天避免两日跳变。','不把日前利润波动直接解释为可校准收益。')
