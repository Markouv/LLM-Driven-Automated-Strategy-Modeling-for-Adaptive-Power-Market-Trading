from engine import record
record('thermal','with_attribution',11,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    hf=history_forecasts[-3:];ha=history_actuals[-3:]
    lag=int(np.clip(np.rint(np.median(hf.argmax(1)-ha.argmax(1))),0,3))
    excess=np.maximum(forecast-np.quantile(hf,.85),0)
    moved=excess.copy() if lag==0 else np.r_[excess[lag:],np.zeros(lag)]
    scale=np.clip(np.quantile(ha,.95)/max(np.quantile(hf,.95),1),.02,1.)
    correction=np.clip(np.median(ha-hf,axis=0),-35,35)
    old=baseline_scenarios.mean(0);center=old.copy()
    center[:24]+=.35*(forecast[:24]+correction[:24]-old[:24])
    center[24:36]+=.8*(forecast[24:36]+correction[24:36]+scale*moved[24:36]-old[24:36])
    return dict(scenarios=baseline_scenarios+center-old,options={})
''','下午净归因45.05万，夜间却为-25.81万，前半日仅2.25万；不能按夜间千元级误差幅度直接全盘削减。','将历史峰位提前信号主要用于提高下午预测，夜间沿用滚动输入以保留当前有利的跨时段出力状态，上午小幅修正。','冻结残差下负Shapley不是永恒结论，候选仍需现金验收。')
record('battery','with_attribution',11,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    hf=history_forecasts[-3:];ha=history_actuals[-3:]
    lag=int(np.clip(np.rint(np.median(hf.argmax(1)-ha.argmax(1))),0,3))
    shifted_h=hf.copy() if lag==0 else np.c_[hf[:,lag:],np.repeat(hf[:,-1:],lag,axis=1)]
    shifted_f=forecast.copy() if lag==0 else np.r_[forecast[lag:],np.repeat(forecast[-1],lag)]
    x=shifted_h[:,24:].ravel();y=ha[:,24:].ravel();xc=x-x.mean()
    slope=np.clip(np.dot(xc,y-y.mean())/(np.dot(xc,xc)+len(x)*400),.02,1.5)
    intercept=np.median(y-slope*x)
    target=forecast+np.clip(np.median(ha-hf,axis=0),-30,30);target[24:]=intercept+slope*shifted_f[24:]
    old=baseline_scenarios.mean(0);s=np.repeat([.1,.25,.85,1.],12)
    return dict(scenarios=baseline_scenarios+s*(target-old),options={})
''','夜间净归因8.75万，下午0.69万，其余不足600；主要损失明确来自错误能量价差信号而非成本。','先用历史峰位对齐，再在后半日拟合收缩价格尺度；夜间完全采用校准后的输入，下午85%，不增加循环惩罚。','只有3天峰值样本，幅度拟合不稳定，斜率设0.02至1.5边界并由4天验收。')
