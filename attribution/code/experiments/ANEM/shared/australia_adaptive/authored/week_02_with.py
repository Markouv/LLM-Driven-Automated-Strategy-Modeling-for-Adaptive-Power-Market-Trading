from engine import record
record('thermal','with_attribution',2,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    correction=.75*np.median(e[-3:],axis=0)+.25*np.median(e,axis=0)
    old=baseline_scenarios.mean(0);strength=np.repeat([.7,.55,.8,.35],12)
    center=old+strength*(forecast+np.clip(correction,-100,150)-old)
    return dict(scenarios=baseline_scenarios+center-old,options={})
''','下午及凌晨净归因49.70万、32.04万，高于上午22.56万和晚间10.96万；四时段低估持续三日，启停成本贡献为0。',
'校准重点转为下午和凌晨，近期三日中位误差占75%；不改变启停约束，也不为无启停证据的成本追加惩罚。',
'归因优先级可随价格区间变化；较强校准依赖三日同向偏差延续。')
record('battery','with_attribution',2,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    level=np.median(e[-3:].reshape(3,4,12),axis=(0,2))
    local=np.median(e[-3:],axis=0);local-=np.repeat(local.reshape(4,12).mean(1),12)
    target=forecast+np.repeat(np.clip(level,-100,120),12)+.35*np.clip(local,-40,40)
    old=baseline_scenarios.mean(0);strength=np.repeat([.3,.8,.2,.75],12)
    return dict(scenarios=baseline_scenarios+strength*(target-old),options={})
''','上午和晚间净归因4094、4006澳元，下午仅745，虽然下午原始误差最大；下午修正损失4432澳元FCAS，存在明显收入替代。',
'加强上午及晚间的近期水平和局部价差校准，下午仅20%移动以保留调频配置，采用风险中性规划。',
'有经济意义的历史时段未必在下一周仍最重要，需共同验收。')
