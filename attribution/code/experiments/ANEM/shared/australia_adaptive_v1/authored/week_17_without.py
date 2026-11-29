from engine import record,folder
record('thermal','without_attribution',17,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    correction=.85*np.median(e[-3:],axis=0)+.15*np.median(e,axis=0)
    old=baseline_scenarios.mean(0);s=np.repeat([.5,.6,.8,.95],12);center=old+s*(forecast+correction-old)
    residual=np.clip(e-e.mean(0),-150,150);residual-=residual.mean(0)
    return dict(scenarios=center[None]+.5*residual,options={})
''','下午连续三日高估151至215，夜间1587至1663，误差方向及幅度比前几周更稳定；滚动强度始终0.25。','使用近期3天为主的半小时残差校准，取消小额修正限幅以处理稳定的大误差，同时截尾中心化内部波动。','稳定三日仍不足以保证下周稳定，验收失败即回退。')
s=(folder('battery','without_attribution',17)/'previous_strategy.py').read_text()
assert '[:,24:],.95' in s and '[.25,.6,.85,1.]' in s
s=s.replace('[:,24:],.95','[:,24:],.9').replace('[.25,.6,.85,1.]','[.45,.6,.85,1.]')
record('battery','without_attribution',17,s,'此前策略通过后，下午和夜间有效高估已缩小至20.44、25.79；凌晨仍高估9.67，三天能量收益较高。','保留当前结构及风险参数，后半日历史上端从95%降到90%分位，适度加强凌晨普通误差校准。','较窄上端可能遗漏真实尖峰，不能把已经实现的高利润外推。')
