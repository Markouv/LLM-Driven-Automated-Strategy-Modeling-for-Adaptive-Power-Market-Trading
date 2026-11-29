from engine import record
record('thermal','without_attribution',1,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    errors=history_actuals-history_forecasts
    block=errors.reshape(7,4,12).mean(2)
    estimate=.6*np.median(block,axis=0)+.4*np.median(block[-3:],axis=0)
    target=forecast+np.repeat(np.clip(estimate,-30,30),12)
    center=.7*baseline_scenarios.mean(0)+.3*target
    return dict(scenarios=center[None]+baseline_scenarios-baseline_scenarios.mean(0),options={})
''','前3天上午和下午平均低估11.07、21.65澳元，晚间高估10.68；其中下午单日偏差62.19，不能直接全量追随。原滚动强度三日均为0。',
'使用7天和最近3天的时段中位偏差，限幅30，向该预测中心移动30%，保留原内部离散程度。',
'只有3天直接证据，近期偏差可能反转；后4天验收决定是否启用。')
record('battery','without_attribution',1,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    errors=history_actuals-history_forecasts
    robust=np.median(errors,axis=0)
    smooth=np.convolve(np.pad(robust,(1,1),mode='edge'),np.ones(3)/3,mode='valid')
    center=.65*baseline_scenarios.mean(0)+.35*(forecast+np.clip(smooth,-35,35))
    residual=baseline_scenarios-baseline_scenarios.mean(0)
    return dict(scenarios=center[None]+residual,options={'risk_weight':.05,'tail_mass':.25})
''','上午、下午低估而晚间高估；三天利润由12034.74降至5490.07，循环成本每天3766至4100澳元。',
'用半小时中位残差的邻近三点平滑校准套利价差，保留65%原滚动中心；加入0.05的轻度尾部短缺惩罚。',
'FCAS收益波动也可能解释利润变化，不能仅凭总利润判断预测改进必然有效。')
