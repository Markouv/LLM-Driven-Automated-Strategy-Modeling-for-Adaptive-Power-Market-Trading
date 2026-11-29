from engine import record
record('thermal','without_attribution',14,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts;old=baseline_scenarios.mean(0)
    target=forecast+np.clip(np.median(e[-3:],axis=0),-80,80)
    target[24:36]=np.minimum(target[24:36],np.quantile(history_actuals[:,24:36],.85,axis=0))
    target[36:]=np.median(history_actuals[:,36:],axis=0)
    s=np.repeat([.5,.5,.65,.95],12);center=old+s*(target-old)
    residual=np.clip(history_actuals-history_actuals.mean(0),-100,100);residual-=residual.mean(0)
    return dict(scenarios=center[None]+.5*residual,options={})
''','已部署策略下午高估35.96、夜间高估31.49；夜间原始偏差仍极不稳定，但历史轮廓校准大幅缩小了有效误差。','保留历史轮廓结构，夜间权重提高至95%；下午修正限幅扩大并受历史85%分位约束，减少高估。','上分位校准可能遗漏新的真实峰值，不能据此前盈利跳过验收。')
record('battery','without_attribution',14,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts;old=baseline_scenarios.mean(0)
    target=forecast+np.clip(np.median(e[-3:],axis=0),-70,70)
    target[24:36]=np.minimum(target[24:36],np.quantile(history_actuals[:,24:36],.85,axis=0))
    target[36:]=np.median(history_actuals[:,36:],axis=0)
    s=np.repeat([.5,.5,.65,.9],12);center=old+s*(target-old)
    residual=np.clip(history_actuals-history_actuals.mean(0),-100,100);residual-=residual.mean(0)
    return dict(scenarios=center[None]+.5*residual,options={'risk_weight':.03,'throughput_premium':.5})
''','当前策略通过，下午高估35.59，夜间仅高估10.16；调频收入三天2159，能量收入2.16万。','保持夜间及规划偏好，只增强下午校准并限制异常上尾，减少错误的日内价差。','真实峰值出现时历史范围会滞后，仍保留35%原滚动中心。')
