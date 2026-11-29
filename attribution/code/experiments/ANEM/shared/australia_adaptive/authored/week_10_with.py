from engine import record
record('thermal','with_attribution',10,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    correction=.65*np.median(e[-3:],axis=0)+.35*np.median(e,axis=0)
    correction[24:36]=.5*np.median(e[-3:,24:36],axis=0)+.5*np.quantile(e[:,24:36],.6,axis=0)
    old=baseline_scenarios.mean(0);s=np.repeat([.45,.3,.65,.5],12)
    return dict(scenarios=baseline_scenarios+s*np.clip(forecast+correction-old,-70,70),options={})
''','下午净归因5.40万、凌晨3.06万、晚间3.12万，均表现为增发收入超过额外运行成本，启停贡献0。','采用半小时近期中位修正，下午适度引入60%分位减少持续低估，不新增无依据的启停惩罚。','提高预测中心并不总会增加真实利润，仍由4天验收约束。')
record('battery','with_attribution',10,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    correction=.6*np.median(e[-3:],axis=0)+.4*np.median(e,axis=0)
    old=baseline_scenarios.mean(0);s=np.repeat([0.,.2,.7,.1],12)
    return dict(scenarios=baseline_scenarios+s*np.clip(forecast+correction-old,-60,60),options={})
''','下午净归因2286显著大于其余时段，晚间增能量1309却损失1073调频，净收益仅119。','主要修改下午，减少晚间对调频的替代，风险中性且不额外限制有收益的循环。','历史调频替代关系不能保证未来不变。')
