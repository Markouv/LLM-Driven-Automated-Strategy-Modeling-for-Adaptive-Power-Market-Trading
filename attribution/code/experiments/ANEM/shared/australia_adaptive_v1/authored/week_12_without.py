from engine import record
record('thermal','without_attribution',12,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    hf=history_forecasts[-3:];ha=history_actuals[-3:]
    cap=max(200.,2*np.quantile(history_actuals,.99))
    target=np.minimum(forecast,cap)+np.clip(np.median(ha-hf,axis=0),-40,40)
    old=baseline_scenarios.mean(0);s=np.repeat([.6,.6,.9,1.],12)
    return dict(scenarios=baseline_scenarios+s*(target-old),options={})
''','上一峰位校准已通过但新三日造成下午高估629.69；峰差变成3、5、1时段，不再稳定。单日预测最大12507、实际280。','取消峰位搬移，以历史真实99%分位的两倍限制异常上尾，只调整预测输入；普通误差仍小幅校准。','真实尖峰也可能超过历史上限，需验收，不能将此界限称为市场价格上限。')
record('battery','without_attribution',12,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    hf=history_forecasts[-3:];ha=history_actuals[-3:]
    cap=max(200.,1.5*np.quantile(history_actuals,.99))
    target=np.minimum(forecast,cap)+np.clip(np.median(ha-hf,axis=0),-35,35)
    old=baseline_scenarios.mean(0);s=np.repeat([.5,.5,1.,1.],12)
    return dict(scenarios=baseline_scenarios+s*(target-old),options={'risk_weight':.08,'tail_mass':.25,'throughput_premium':.5})
''','新三日已部署策略下午高估711.53，能量结算合计为-1049，循环成本1.37万；峰位差3、5、1且存在12507对280的异常预测。','停止时移，按既有真实历史作动态上尾校准，加入轻度风险和循环规划惩罚，真实结算不变。','可能牺牲未见过的真实尖峰，需要与滚动基线共同验收。')
