from engine import record
record('thermal','with_attribution',13,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    target=np.clip(forecast+np.median(e[-3:],axis=0),np.quantile(history_actuals,.1,axis=0),np.quantile(history_actuals,.9,axis=0))
    proposed=forecast+.7*np.median(e[-3:],axis=0)+.3*np.median(e,axis=0)
    target[24:36]=np.clip(proposed[24:36],np.quantile(history_actuals[:,24:36],.05,axis=0),np.quantile(history_actuals[:,24:36],.95,axis=0))
    old=baseline_scenarios.mean(0);s=np.repeat([.1,.5,.8,1.],12);center=old+s*(target-old)
    residual=np.clip(e-e.mean(0),-100,100);residual-=residual.mean(0)
    return dict(scenarios=center[None]+.5*residual,options={})
''','先前范围校准已通过，夜间剩余净归因仅1226；下午6.43万占绝大部分，平均误差-19.92、MAE35.33。','保留夜间已部署规则，下午采用更宽历史范围与近期/七日融合，校准权重由60%增到80%，其余保持。','放宽范围可能增加极端误差，只在独立验收通过后使用。')
record('battery','with_attribution',13,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    target=np.clip(forecast+np.median(e[-3:],axis=0),np.quantile(history_actuals,.1,axis=0),np.quantile(history_actuals,.9,axis=0))
    old=baseline_scenarios.mean(0);s=np.repeat([.2,.3,.5,1.],12);center=old+s*(target-old)
    residual=np.clip(e-e.mean(0),-100,100);residual-=residual.mean(0)
    return dict(scenarios=center[None]+.5*residual,options={'throughput_premium':1.})
''','夜间净归因19352，其中能量增加14190、循环成本节省6104；下午1923，其余不足600。','重点将夜间异常预测拉回历史真实时点范围，重建中心化截尾残差，加入1澳元轻循环规划惩罚。','节省循环不等于总收益一定提高，已保留真实FCAS及现金规则。')
