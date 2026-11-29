from engine import record
record('thermal','with_attribution',12,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    lo=np.quantile(history_actuals,.1,axis=0);hi=np.quantile(history_actuals,.9,axis=0)
    target=np.clip(forecast+np.median(e[-3:],axis=0),lo,hi)
    old=baseline_scenarios.mean(0);s=np.repeat([.1,.5,.6,1.],12);center=old+s*(target-old)
    residual=np.clip(e-e.mean(0),-100,100);residual-=residual.mean(0)
    return dict(scenarios=center[None]+.5*residual,options={})
''','夜间净归因176.93万，能量收入增加237.08万远超成本增59.56万，方向与上一周相反；下午另有28.98万。','按7天历史真实时点范围校准异常高低预测，夜间完整采用该历史校准；将内部异常残差截尾并重新中心化，避免大残差和公共价格投影再次扭曲中心。','历史范围不是实际市场边界，会错过新极端价格；所有验收仍按真实价格。')
record('battery','with_attribution',12,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    hf=history_forecasts[-3:];ha=history_actuals[-3:];lags=hf.argmax(1)-ha.argmax(1)
    lag=int(np.clip(np.rint(np.median(lags)),0,3)) if np.median(abs(lags-np.median(lags)))<=1 else 0
    xh=hf.copy() if lag==0 else np.c_[hf[:,lag:],np.repeat(hf[:,-1:],lag,axis=1)]
    xf=forecast.copy() if lag==0 else np.r_[forecast[lag:],np.repeat(forecast[-1],lag)]
    target=forecast+np.clip(np.median(ha-hf,axis=0),-30,30)
    for start in (24,36):
        sl=slice(start,start+12);x=xh[:,sl].ravel();y=ha[:,sl].ravel();xc=x-x.mean()
        beta=np.clip(np.dot(xc,y-y.mean())/(np.dot(xc,xc)+len(x)*400),.02,1.5)
        target[sl]=np.median(y-beta*x)+beta*xf[sl]
    old=baseline_scenarios.mean(0);s=np.repeat([.1,.3,1.,.85],12)
    return dict(scenarios=baseline_scenarios+s*(target-old),options={})
''','已部署回归校准后，下午净归因24040最高，含4217调频增收；夜间7515。下午仍高估40.89，夜间低估52.18，不能共用同一尺度。','将后半日回归拆成下午与夜间两段；只有历史峰时移足够一致才启用时移，重点改善下午并保持循环权限。','每段36个半小时观测仍少，保留斜率边界和共同验收。')
