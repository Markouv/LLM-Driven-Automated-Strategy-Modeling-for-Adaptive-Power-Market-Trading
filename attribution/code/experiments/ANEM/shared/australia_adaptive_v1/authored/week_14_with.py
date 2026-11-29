from engine import record
record('thermal','with_attribution',14,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    target=np.clip(forecast+np.median(e[-3:],axis=0),np.quantile(history_actuals,.1,axis=0),np.quantile(history_actuals,.9,axis=0))
    proposed=forecast+.7*np.median(e[-3:],axis=0)+.3*np.median(e,axis=0)
    target[24:36]=np.clip(proposed[24:36],np.quantile(history_actuals[:,24:36],.05,axis=0),np.quantile(history_actuals[:,24:36],.95,axis=0))
    old=baseline_scenarios.mean(0);s=np.repeat([.1,.75,.9,1.],12);center=old+s*(target-old)
    residual=np.clip(e-e.mean(0),-100,100);residual-=residual.mean(0)
    return dict(scenarios=center[None]+.5*residual,options={})
''','夜间和凌晨归因均为0，即使夜间仍有22.44均值误差；上午2.74万、下午5.61万。','保持两端已部署规则，仅提高上午及下午有效校准权重，避免为零经济贡献时段增加调整。','零贡献只针对本次冻结历史状态，不能理解为永久不敏感。')
record('battery','with_attribution',14,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    lo=np.quantile(history_actuals,.1,axis=0);lo[36:]=np.quantile(history_actuals[:,36:],.25,axis=0)
    target=np.clip(forecast+np.median(e[-3:],axis=0),lo,np.quantile(history_actuals,.9,axis=0))
    old=baseline_scenarios.mean(0);s=np.repeat([.2,.4,.75,1.],12);center=old+s*(target-old)
    residual=np.clip(e-e.mean(0),-100,100);residual-=residual.mean(0)
    return dict(scenarios=center[None]+.5*residual,options={'throughput_premium':1.})
''','下午净贡献3124、夜间1230；夜间有效低估22.44，上午803主要是循环成本节约。','提高下午校准权重，夜间历史估值下端由10%改为25%分位缓和持续低估，保留1澳元循环规划惩罚。','上移历史估值下端会错过真正负价，仍保留负价格且仅修改夜间预测估值。')
