from engine import record,folder
record('thermal','without_attribution',18,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts;lo=np.quantile(history_actuals,.1,axis=0);hi=np.quantile(history_actuals,.9,axis=0)
    profile=np.clip(history_actuals,lo,hi).mean(0)
    target=forecast+np.clip(np.median(e[-3:],axis=0),-35,35)
    target[24:]=.85*profile[24:]+.15*np.clip(forecast[24:]+np.median(e[-3:,24:],axis=0),lo[24:],hi[24:])
    old=baseline_scenarios.mean(0);s=np.repeat([.6,.5,.9,1.],12);center=old+s*(target-old)
    residual=np.clip(history_actuals-profile,-100,100);residual-=residual.mean(0)
    return dict(scenarios=center[None]+.5*residual,options={})
''','三日夜间原始低估580、1294、470，下午偏差29、68、109持续增大；基线强度0，前两日实际利润为0。','后半日主要采用7日真实时点截尾均值，少量融合校准预测，避免继续将不稳定的大误差简单平移到未来。','历史轮廓可能错失真实新峰，零利润也不能单独证明失去多少机会。')
s=(folder('battery','without_attribution',18)/'previous_strategy.py').read_text()
assert '[.45,.6,.85,1.]' in s
s=s.replace('[.45,.6,.85,1.]','[.7,.6,.85,1.]')
anchor='    old=baseline_scenarios.mean(0);'
s=s.replace(anchor,'    target[36:]=np.minimum(target[36:],np.quantile(history_actuals[:,36:],.85,axis=0))\n'+anchor)
record('battery','without_attribution',18,s,'已有策略使下午有效偏差接近0，夜间仍高估18.91，凌晨高估12.78；三天循环成本1.06万。','保持下午规则，增强凌晨普通校准并轻降夜间上端至85%分位，其余风险参数保持。','夜间收益峰可能被截低，仍通过同一验收决定。')
