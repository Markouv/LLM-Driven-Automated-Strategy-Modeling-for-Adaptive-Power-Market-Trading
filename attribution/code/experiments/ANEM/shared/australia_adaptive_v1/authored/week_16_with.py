from engine import record,folder
record('thermal','with_attribution',16,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    target=np.clip(forecast+np.median(e[-3:],axis=0),np.quantile(history_actuals,.1,axis=0),np.quantile(history_actuals,.9,axis=0))
    old=baseline_scenarios.mean(0);s=np.repeat([.1,.3,.45,1.],12);center=old+s*(target-old)
    residual=np.clip(e-e.mean(0),-100,100);residual-=residual.mean(0)
    return dict(scenarios=center[None]+.5*residual,options={})
''','夜间净归因3.89万为主要损失，下午7143，上午3873；巨大夜间误差的经济作用远小于上一极端周。','采用历史范围校准时重点放在夜间，其余时段保留较多滚动输入，截尾并中心化异常残差。','不按误差千元级幅度直接放大交易调整。')
s=(folder('battery','with_attribution',16)/'previous_strategy.py').read_text()
assert '[:,36:],.2' in s
s=s.replace('[:,36:],.2','[:,36:],.15')
anchor='    old=baseline_scenarios.mean(0);'
s=s.replace(anchor,'    target[24:36]=np.minimum(target[24:36],np.quantile(history_actuals[:,24:36],.85,axis=0))\n'+anchor)
record('battery','with_attribution',16,s,'夜间、下午净贡献1842、1693，当前分别高估6.27、10.34；上午和凌晨贡献较小。','在已部署范围校准上轻降夜间下端到15%分位，并收窄下午上端到85%，保持其他权重和循环惩罚。','只做局部缩减，可能损失新上行机会，须历史验收。')
