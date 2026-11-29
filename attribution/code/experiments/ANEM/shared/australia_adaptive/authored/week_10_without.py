from engine import record
record('thermal','without_attribution',10,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts;correction=np.zeros(48)
    for k in range(4):
        sl=slice(12*k,12*k+12);x=history_forecasts[:,sl].ravel();y=e[:,sl].ravel();y=np.clip(y,*np.quantile(y,[.1,.9]))
        xc=x-x.mean();beta=np.clip(np.dot(xc,y-y.mean())/(np.dot(xc,xc)+len(x)*500),-.35,.35)
        correction[sl]=np.median(e[:,sl],axis=0)+beta*(forecast[sl]-x.mean())
    old=baseline_scenarios.mean(0);s=np.repeat([.3,.35,.55,.2],12)
    return dict(scenarios=baseline_scenarios+s*np.clip(forecast+correction-old,-60,60),options={})
''','基线校准后下午偏差7.90、MAE19.89，其他时段均值偏差较小；没有共同单向三日趋势。','尝试收缩的价格条件残差回归，修正不同价格水平下的误差，保留时点中位残差及大部分基线。','条件回归样本仅7天，斜率限制±0.35并截尾。')
record('battery','without_attribution',10,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    correction=.6*np.median(e,axis=0)+.4*np.median(e[-3:],axis=0)
    old=baseline_scenarios.mean(0);s=np.repeat([.2,.3,.45,.2],12)
    return dict(scenarios=baseline_scenarios+s*np.clip(forecast+correction-old,-60,60),options={'risk_weight':.05,'tail_mass':.25})
''','下午MAE19.89较大，三天FCAS收入1.94万高于能量0.73万，循环成本0.77万。','有限校准残差并加入0.05尾部短缺权重，减少能量预测噪声导致的激进交易；保留全部调频权限。','历史收入占比不是未来保证，风险权重仍须经济验收。')
