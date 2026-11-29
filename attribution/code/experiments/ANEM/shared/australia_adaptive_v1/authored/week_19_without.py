from engine import record
record('thermal','without_attribution',19,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    distance=np.mean(abs(np.clip(history_forecasts,-500,1000)-np.clip(forecast,-500,1000)),axis=1)
    w=np.exp(-(distance-distance.min())/max(np.median(distance),10))*np.linspace(.6,1.,7);w/=w.sum()
    target=np.clip(forecast+w@e,np.quantile(history_actuals,.05,axis=0),np.quantile(history_actuals,.95,axis=0))
    old=baseline_scenarios.mean(0);s=np.repeat([.2,.4,.5,.9],12);center=old+s*(target-old)
    residual=np.clip(e-w@e,-150,150);residual-=w@residual
    return dict(scenarios=center[None]+.5*residual,weights=w,options={})
''','下午误差-33.81、144.73、-92.86翻转，夜间也混合正负；单纯近期均值难区分不同预测形状。','按当前预测曲线与7个历史预测曲线的相似程度加权误差，轻加近期权重并限制估值范围，减少不匹配历史日影响。','相似预测不保证相似真实价格，权重不按历史利润搜索。')
record('battery','without_attribution',19,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    distance=np.mean(abs(np.clip(history_forecasts,-500,1000)-np.clip(forecast,-500,1000)),axis=1)
    w=np.exp(-(distance-distance.min())/max(np.median(distance),10))*np.linspace(.6,1.,7);w/=w.sum()
    target=.6*(forecast+w@e)+.4*(w@history_actuals)
    target=np.clip(target,np.quantile(history_actuals,.05,axis=0),np.quantile(history_actuals,.95,axis=0))
    old=baseline_scenarios.mean(0);s=np.repeat([.2,.4,.65,1.],12);center=old+s*(target-old)
    residual=np.clip(e-w@e,-100,100);residual-=w@residual
    return dict(scenarios=center[None]+.5*residual,weights=w,options={'risk_weight':.04,'throughput_premium':.5})
''','三日能量收入1.59万几乎被循环成本1.55万抵消，存在一天负利润；后半日误差方向反复。','用预测形状相似度加权残差和真实价格轮廓，减少单一异常日支配，保留轻风险/循环偏好。','仅7个历史日，不能将相似度解释为可靠概率估计。')
