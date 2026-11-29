from engine import record
source='''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    target=forecast.copy()
    for k in range(4):
        sl=slice(k*12,(k+1)*12);x=history_forecasts[:,sl].ravel();y=history_actuals[:,sl].ravel()
        xc=np.clip(x,*np.quantile(x,[.05,.95]));yc=np.clip(y,*np.quantile(y,[.05,.95]));z=xc-xc.mean()
        slope=np.clip((np.dot(z,yc-yc.mean())+len(x)*100)/(np.dot(z,z)+len(x)*100),0.,1.5)
        target[sl]=np.median(yc-slope*xc)+slope*forecast[sl]
    old=baseline_scenarios.mean(0);s=np.repeat([.4,.6,.8,.95],12);center=old+s*(target-old)
    e=history_actuals-history_forecasts;residual=np.clip(e-e.mean(0),-150,150);residual-=residual.mean(0)
    return dict(scenarios=center[None]+.5*residual,options={})
'''
record('thermal','without_attribution',23,source,'四时段均高估，下午三日全为负误差，夜间有效高估983；能量利润很高，不能仅凭误差幅度假定需要停机。','按6小时时段拟合截尾价格尺度和截距，保留原预测的时段内变化，并交给同一物理模型优化。','只有7天回归样本，斜率向1收缩并设0至1.5范围。')
record('battery','without_attribution',23,source,'可见预测误差与火电相同，三天能量收入5.37万、循环成本1.04万，当前交易仍盈利。','采用同一价格尺度校准，不额外惩罚盈利循环；资产差异由储能物理约束和现金目标处理。','校准可能削弱有效价差，即使误差下降也须现金验收。')
