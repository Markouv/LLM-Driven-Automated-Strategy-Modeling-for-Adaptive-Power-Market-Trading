from engine import record
record('thermal','with_attribution',8,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    correction=.6*np.median(e,axis=0)+.4*np.median(e[-3:],axis=0)
    correction[24:36]*=.9
    old=baseline_scenarios.mean(0);s=np.repeat([.1,.05,.7,.35],12)
    return dict(scenarios=baseline_scenarios+s*np.clip(forecast+correction-old,-70,70),options={})
''','下午净归因12.04万，修正同时增收入5.09万并节省成本7.11万；上午仅231，凌晨3803。','从凌晨优先转为下午形状和轻度下调校准，上午基本保留基线；夜间取消两日激进追踪。','归因涉及日内耦合，不能把各时段当作独立套利机会。')
record('battery','with_attribution',8,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    correction=.5*np.median(e,axis=0)+.5*np.median(e[-3:],axis=0)
    old=baseline_scenarios.mean(0);s=np.repeat([0.,.25,.7,0.],12)
    return dict(scenarios=baseline_scenarios+s*np.clip(forecast+correction-old,-70,70),options={})
''','下午净贡献3121占主要部分，上午756；夜间贡献为-83.76，凌晨仅3.06，负贡献原样保留。','仅重点调整下午并轻调上午，不修改夜间/凌晨预测，不新增可能削弱尖峰收益的风险惩罚。','负归因是当前历史和冻结残差下的结果，不代表夜间永远无需改进。')
