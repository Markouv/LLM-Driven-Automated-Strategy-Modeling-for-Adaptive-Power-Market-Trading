from engine import record
record('thermal','without_attribution',22,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts;lo=np.quantile(history_actuals,.1,axis=0);hi=np.quantile(history_actuals,.9,axis=0)
    profile=.5*np.median(history_actuals[-3:],axis=0)+.5*np.clip(history_actuals,lo,hi).mean(0)
    target=forecast+np.clip(np.median(e[-3:],axis=0),-35,35);target[24:]=profile[24:]
    old=baseline_scenarios.mean(0);s=np.repeat([.5,.5,.9,1.],12);center=old+s*(target-old)
    residual=np.clip(history_actuals-history_actuals.mean(0),-100,100);residual-=residual.mean(0)
    return dict(scenarios=center[None]+.5*residual,options={})
''','下午连续三日低估43至65，夜间690至1211，有效中心仍低估75和298。','后半日不再平移巨额混合误差，采用近期真实中位与7日截尾均值的联合轮廓，夜间完整替换。','新的价格水平可能超过历史轮廓，仍需验收。')
record('battery','without_attribution',22,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts;lo=np.quantile(history_actuals,.1,axis=0);hi=np.quantile(history_actuals,.9,axis=0)
    profile=.6*np.median(history_actuals[-3:],axis=0)+.4*np.clip(history_actuals,lo,hi).mean(0)
    target=forecast+np.clip(np.median(e[-3:],axis=0),-35,35);target[24:]=profile[24:]
    old=baseline_scenarios.mean(0);s=np.repeat([.5,.5,1.,1.],12);center=old+s*(target-old)
    residual=np.clip(history_actuals-history_actuals.mean(0),-100,100);residual-=residual.mean(0)
    return dict(scenarios=center[None]+.5*residual,options={'risk_weight':.04,'throughput_premium':1.})
''','三日净利润均为负，能量合计-2880、循环成本13457；后半日持续大幅低估。','完整替换后半日为历史真实轮廓估值，维持轻风险及循环规划惩罚，减少假低价导致的交易。','不能据三天亏损保证新策略盈利，未通过验收仍回退。')
