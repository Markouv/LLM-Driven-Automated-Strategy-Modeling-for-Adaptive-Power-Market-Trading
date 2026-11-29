from engine import record
record('thermal','without_attribution',16,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts;target=forecast+np.clip(np.median(e[-3:],axis=0),-35,35)
    target[24:]=np.clip(forecast[24:]+np.median(e[-3:,24:],axis=0),np.quantile(history_actuals[:,24:],.05,axis=0),np.quantile(history_actuals[:,24:],.95,axis=0))
    old=baseline_scenarios.mean(0);s=np.repeat([.3,.6,.8,.95],12);center=old+s*(target-old)
    residual=np.clip(history_actuals-history_actuals.mean(0),-100,100);residual-=residual.mean(0)
    return dict(scenarios=center[None]+.5*residual,options={})
''','滚动回退后下午有效高估77、夜间636，原始误差连续向负变化；前半日均值误差很小。','后半日用近期残差校准并限制在历史真实5%至95%时点范围，前半日保守修改，重建中心化波动。','范围可能滞后新行情，但比无限外推巨大残差更易验证。')
record('battery','without_attribution',16,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts;target=forecast+np.clip(np.median(e[-3:],axis=0),-35,35)
    target[24:]=np.clip(forecast[24:]+np.median(e[-3:,24:],axis=0),np.quantile(history_actuals[:,24:],.05,axis=0),np.quantile(history_actuals[:,24:],.95,axis=0))
    old=baseline_scenarios.mean(0);s=np.repeat([.25,.6,.85,1.],12);center=old+s*(target-old)
    residual=np.clip(history_actuals-history_actuals.mean(0),-100,100);residual-=residual.mean(0)
    return dict(scenarios=center[None]+.5*residual,options={'risk_weight':.04,'throughput_premium':.5})
''','后半日高估72.54和583.53，循环成本1.07万；基线强度0.5至1仍无法修正突变。','将异常误差校准投影到过去真实时点范围，保留轻度风险和循环偏好，避免巨大错误峰位主导充放电。','这是基于过去数据的估值校准，未来真实价格仍可超出范围。')
