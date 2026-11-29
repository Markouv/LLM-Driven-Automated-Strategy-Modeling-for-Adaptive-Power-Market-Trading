from engine import record,folder
record('thermal','with_attribution',17,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts;old=baseline_scenarios.mean(0)
    correction=.85*np.median(e[-3:],axis=0)+.15*np.median(e,axis=0)
    s=np.repeat([.3,.7,.9,0.],12);center=old+s*(forecast+correction-old)
    residual=np.clip(e-e.mean(0),-100,100);residual-=residual.mean(0)
    sc=baseline_scenarios.copy();sc[:,:36]=center[None,:36]+.5*residual[:,:36]
    return dict(scenarios=sc,options={})
''','夜间虽高估1264.57，净归因仅152；下午7.64万、上午3.10万，主要可节省运行成本。','完全保留夜间内部情景，仅校准前三时段，重点消除下午和上午稳定高估，采用中心化截尾残差。','大误差时段可能仍处于相同最优出力区间，本周不把误差幅度当作调整预算。')
s=(folder('battery','with_attribution',17)/'previous_strategy.py').read_text()
assert '[:,24:36],.85' in s
s=s.replace('[:,24:36],.85','[:,24:36],.8')
anchor='    old=baseline_scenarios.mean(0);'
s=s.replace(anchor,'    target[36:]=np.minimum(target[36:],np.quantile(history_actuals[:,36:],.85,axis=0))\n'+anchor)
record('battery','with_attribution',17,s,'下午及夜间净归因2121、2034，夜间主要增益来自调频收入1366；两时段当前均高估20至30。','轻降下午历史上端到80%、夜间上端到85%分位，保留循环惩罚，减少能量高估对调频配置的挤占。','这不是调频专用容量限制，原物理权限和实际价格均保留。')
