from engine import record
record('thermal','without_attribution',11,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    hf=history_forecasts[-3:];ha=history_actuals[-3:]
    lag=int(np.clip(np.rint(np.median(hf.argmax(1)-ha.argmax(1))),0,3))
    threshold=np.quantile(hf,.85);excess=np.maximum(forecast-threshold,0)
    shifted=excess.copy() if lag==0 else np.r_[excess[lag:],np.zeros(lag)]
    ratio=np.clip(np.quantile(ha,.95)/max(np.quantile(hf,.95),1),.02,1.)
    target=forecast-excess+ratio*shifted+np.clip(np.median(ha-hf,axis=0),-35,35)
    old=baseline_scenarios.mean(0);s=np.repeat([.65,.65,.9,.95],12)
    return dict(scenarios=baseline_scenarios+s*(target-old),options={})
''','4月前3天夜间高估约974，夜间预测90%分位4799而实际282；预测日峰较实际晚1—2个半小时，前半日只高估约18。','将历史确认的过大峰值分量缩放并前移，普通残差修正限幅35；峰值幅度和时移均由此前3天估计。','峰值关系突变可能是暂时现象，不读取后4天确认；保留部分原滚动中心。')
record('battery','without_attribution',11,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    hf=history_forecasts[-3:];ha=history_actuals[-3:]
    lag=int(np.clip(np.rint(np.median(hf.argmax(1)-ha.argmax(1))),0,3))
    threshold=np.quantile(hf,.85);excess=np.maximum(forecast-threshold,0)
    shifted=excess.copy() if lag==0 else np.r_[excess[lag:],np.zeros(lag)]
    ratio=np.clip(np.quantile(ha,.95)/max(np.quantile(hf,.95),1),.02,1.)
    target=forecast-excess+ratio*shifted+np.clip(np.median(ha-hf,axis=0),-30,30)
    old=baseline_scenarios.mean(0);s=np.repeat([.5,.5,1.,1.],12)
    return dict(scenarios=baseline_scenarios+s*(target-old),options={})
''','与火电相同的可见误差信息显示下午低估131、晚间高估974，预测峰晚于实际峰1—2时段；循环成本三天1.61万。','完整修正后半日峰值位置和幅度，前半日保留50%滚动输入，使电池根据历史峰错位调整充放时序。','过往峰位不保证当日峰位；这是误差校准假设而非使用当日真实峰值。')
