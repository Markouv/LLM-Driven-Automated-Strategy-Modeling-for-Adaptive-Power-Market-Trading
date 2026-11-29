from engine import record,folder
record('thermal','with_attribution',18,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    target=np.clip(forecast+np.median(e[-3:],axis=0),np.quantile(history_actuals,.1,axis=0),np.quantile(history_actuals,.9,axis=0))
    old=baseline_scenarios.mean(0);s=np.repeat([.15,.2,.8,1.],12);center=old+s*(target-old)
    residual=np.clip(e-e.mean(0),-100,100);residual-=residual.mean(0)
    return dict(scenarios=center[None]+.5*residual,options={})
''','夜间修正净收益201.01万、下午48.03万，前半日不足3万；后半日低估已造成显著经济损失。','从滚动回退重新提出后半日历史范围校准，夜间完全替换有效中心，下午80%，前半日只小改。','前两日0利润是历史事实；候选是否能挽回未来利润只由后续交易决定。')
s=(folder('battery','with_attribution',18)/'previous_strategy.py').read_text()
old='    target[24:36]=np.minimum(target[24:36],np.quantile(history_actuals[:,24:36],.8,axis=0))'
assert old in s and '[:,36:],.15' in s
s=s.replace(old,'    target[24:36]=np.clip(forecast[24:36]+np.median(e[-3:,24:36],axis=0),np.quantile(history_actuals[:,24:36],.05,axis=0),np.quantile(history_actuals[:,24:36],.95,axis=0))')
s=s.replace('[:,36:],.15','[:,36:],.05')
record('battery','with_attribution',18,s,'下午净归因7479，包含能量、调频和循环成本改善；夜间2968且有效高估28.18；凌晨贡献为-187。','放宽下午估值范围以恢复被过度平滑的价差形状，夜间下端降至5%分位缓和高估；凌晨和其他参数不变。','扩大范围可能引入峰值噪声，保持单份提案预算与共同验收。')
