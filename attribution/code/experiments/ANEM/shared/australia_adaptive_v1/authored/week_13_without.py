from engine import record
record('thermal','without_attribution',13,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts;old=baseline_scenarios.mean(0)
    target=forecast+np.clip(np.median(e[-3:],axis=0),-40,40)
    target[36:]=np.median(history_actuals[:,36:],axis=0)
    s=np.repeat([.5,.5,.3,.85],12);center=old+s*(target-old)
    residual=np.clip(history_actuals-history_actuals.mean(0),-100,100);residual-=residual.mean(0)
    return dict(scenarios=center[None]+.5*residual,options={})
''','夜间连续三日低估201.56、656.30、419.44，有效低估225.09；滚动反馈中一天利润为0，前半日剩余偏差较小。','夜间改为向7天真实同一时点中位价格收缩，减少相互抵消的巨额误差校准；内部波动用截尾真实历史价格离差。','历史价格轮廓可能不能预测新尖峰，不将零利润直接归因于某一约束。')
record('battery','without_attribution',13,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts;old=baseline_scenarios.mean(0)
    target=forecast+np.clip(np.median(e[-3:],axis=0),-35,35)
    target[36:]=np.median(history_actuals[:,36:],axis=0)
    s=np.repeat([.5,.5,.25,.9],12);center=old+s*(target-old)
    residual=np.clip(history_actuals-history_actuals.mean(0),-100,100);residual-=residual.mean(0)
    return dict(scenarios=center[None]+.5*residual,options={'risk_weight':.03,'throughput_premium':.5})
''','夜间有效低估245.68且三日同向；能量收入1.36万低于循环成本1.87万，部分利润靠调频弥补。','夜间主要采用历史真实时点轮廓，降低原预测异常影响，保留轻风险及循环规划惩罚。','过去价格轮廓同样可能失准；候选只提交一次。')
