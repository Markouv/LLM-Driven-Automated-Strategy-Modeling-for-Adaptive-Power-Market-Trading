from engine import record
record('thermal','without_attribution',21,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts;med=np.median(e,axis=0);mad=np.median(abs(e-med),axis=0)
    shrink=mad/(mad+40.)
    target=(1-shrink)*(forecast+med)+shrink*np.median(history_actuals,axis=0)
    old=baseline_scenarios.mean(0);s=np.repeat([.5,.5,.65,.85],12);center=old+s*(target-old)
    residual=np.clip(e-e.mean(0),-150,150);residual-=residual.mean(0)
    return dict(scenarios=center[None]+.5*residual,options={})
''','夜间原始误差850.60、67.96、-228.19快速变向，下午误差也翻转；前半日偏差较小。','按各半小时时点历史残差MAD自适应收缩：误差稳定则校准预测，误差波动大则更多采用历史真实中位轮廓。','MAD仅7个样本，收缩是候选估值规则，不声称已识别未来状态。')
record('battery','without_attribution',21,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts;med=np.median(e,axis=0);mad=np.median(abs(e-med),axis=0)
    shrink=mad/(mad+35.)
    target=(1-shrink)*(forecast+med)+shrink*np.median(history_actuals,axis=0)
    old=baseline_scenarios.mean(0);s=np.repeat([.5,.5,.75,.9],12);center=old+s*(target-old)
    residual=np.clip(e-e.mean(0),-100,100);residual-=residual.mean(0)
    return dict(scenarios=center[None]+.5*residual,options={'risk_weight':.04,'throughput_premium':1.})
''','后半日误差大且反转，三日含一次负利润；循环成本1.12万，接近能量收益1.59万。','用残差稳定性决定向历史轮廓收缩程度，后半日权重较大，保留轻风险并将循环规划附加价设为1。','历史轮廓和预测均可能失准，不按候选利润再选收缩参数。')
