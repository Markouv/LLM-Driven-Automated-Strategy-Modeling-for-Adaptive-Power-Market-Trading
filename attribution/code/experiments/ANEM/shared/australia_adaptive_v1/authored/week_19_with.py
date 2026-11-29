from engine import record
record('thermal','with_attribution',19,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts;importance=np.repeat([.05,.05,.4,.5],12)
    distance=np.sum(importance*abs(np.clip(history_forecasts,-500,1000)-np.clip(forecast,-500,1000)),axis=1)/importance.sum()
    w=np.exp(-(distance-distance.min())/max(np.median(distance),10))*np.linspace(.6,1.,7);w/=w.sum()
    target=.75*(forecast+w@e)+.25*(w@history_actuals)
    target=np.clip(target,np.quantile(history_actuals,.05,axis=0),np.quantile(history_actuals,.95,axis=0))
    old=baseline_scenarios.mean(0);s=np.repeat([.05,.05,.75,1.],12);center=old+s*(target-old)
    residual=np.clip(e-w@e,-150,150);residual-=w@residual
    return dict(scenarios=center[None]+.5*residual,weights=w,options={})
''','后半日净归因7.14万、9.55万，前半日各约1500；误差反转意味着统一近期均值不够。','按后半日预测形状衡量历史相似度，集中校准有经济影响的时段，混入少量真实历史轮廓缓和异常预测。','相似度权重来自预测输入而非验证利润，条件分布仍不确定。')
record('battery','with_attribution',19,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts;importance=np.repeat([.03,.03,.48,.46],12)
    distance=np.sum(importance*abs(np.clip(history_forecasts,-500,1000)-np.clip(forecast,-500,1000)),axis=1)/importance.sum()
    w=np.exp(-(distance-distance.min())/max(np.median(distance),10))*np.linspace(.6,1.,7);w/=w.sum()
    target=.6*(forecast+w@e)+.4*(w@history_actuals)
    target=np.clip(target,np.quantile(history_actuals,.05,axis=0),np.quantile(history_actuals,.95,axis=0))
    old=baseline_scenarios.mean(0);s=np.repeat([.1,.1,1.,1.],12);center=old+s*(target-old)
    residual=np.clip(e-w@e,-100,100);residual-=w@residual
    return dict(scenarios=center[None]+.5*residual,weights=w,options={'risk_weight':.03,'throughput_premium':1.})
''','下午和夜间净归因10419、9807，分别含2244和3610循环成本节约，前半日贡献小。','用经济相关后半日形状加权7天误差，完整校准后半日，保留轻尾部风险和1澳元循环规划惩罚。','时段权重固定于本次提案，不在验收后更换。')
