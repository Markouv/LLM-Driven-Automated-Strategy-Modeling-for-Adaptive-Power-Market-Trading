from engine import record
record('thermal','with_attribution',6,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts;target=forecast.copy()
    for k in range(4):
        sl=slice(12*k,12*k+12);x=history_forecasts[:,sl].ravel();y=e[:,sl].ravel()
        y=np.clip(y,*np.quantile(y,[.1,.9]));xm=x.mean();ym=y.mean()
        beta=np.clip(np.dot(x-xm,y-ym)/(np.dot(x-xm,x-xm)+len(x)*400),-.5,.5)
        shape=np.median(e[:,sl],axis=0);shape-=shape.mean()
        target[sl]+=np.median(y)+beta*(forecast[sl]-xm)+.3*shape
    old=baseline_scenarios.mean(0);s=np.repeat([.15,.45,.65,.55],12)
    return dict(scenarios=baseline_scenarios+s*np.clip(target-old,-80,80),options={})
''','下午平均误差仅2.44但净归因7.45万最高，显示均值误差掩盖时段内经济损失；晚间4.97万、上午3.77万。',
'拟合历史预测价格与残差的收缩线性关系，并保留部分半小时形状，重点校准下午/晚间，检查单纯均值校准以外的条件偏差。','仅7天样本，斜率限制±0.5且岭收缩，不能保证条件关系持续。')
record('battery','with_attribution',6,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    correction=.65*np.median(e[-3:],axis=0)+.35*np.median(e,axis=0)
    old=baseline_scenarios.mean(0);s=np.repeat([.1,.4,.65,.45],12)
    return dict(scenarios=baseline_scenarios+s*np.clip(forecast+correction-old,-80,80),options={})
''','下午净归因1415最高，其中FCAS增加537，虽均值误差小仍有形状收益；上午983、晚间1037。',
'保留半小时残差形状而非时段统一平移，主要修改下午；本周不增加循环惩罚以免阻断有价值的能量/调频协同。','同一时段内的误差形状未必能稳定复现。')
