from engine import record
record('thermal','with_attribution',4,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    correction=.8*np.median(e[-3:],axis=0)+.2*np.median(e,axis=0)
    old=baseline_scenarios.mean(0);s=np.repeat([.1,.25,.8,.55],12)
    return dict(scenarios=baseline_scenarios+s*(forecast+np.clip(correction,-100,120)-old),options={})
''','下午仍低估27.97，净归因5.05万最高；晚上1.73万，凌晨仅2808。前次下午缩减已转为低估。',
'取消下午0.8缩减，恢复近期三日中位校准；减少上午和凌晨不必要改动，保留晚间修正。','继续追踪真实误差，不能将反事实收益当作必然可实现的利润。')
record('battery','with_attribution',4,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    correction=.8*np.median(e[-3:],axis=0)+.2*np.median(e,axis=0)
    correction=np.convolve(np.pad(correction,(1,1),mode='edge'),np.ones(3)/3,mode='valid')
    old=baseline_scenarios.mean(0);s=np.repeat([.15,.55,.3,.7],12)
    return dict(scenarios=baseline_scenarios+s*(forecast+np.clip(correction,-80,100)-old),options={'throughput_premium':.5})
''','晚间净归因1904、上午1044，下午虽有效低估33.55但净贡献仅420且损失630调频收入。',
'保留已通过的轻循环惩罚，进一步集中在上午/晚间，下午修改缩小；近期中位误差权重增至80%。','调频收入替代可能随日变化，修改仍需独立验收。')
