from engine import record
record('thermal','with_attribution',21,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts;med=np.median(e,axis=0);mad=np.median(abs(e-med),axis=0)
    shrink=mad/(mad+40.)
    target=(1-shrink)*(forecast+med)+shrink*np.quantile(history_actuals,.6,axis=0)
    old=baseline_scenarios.mean(0);s=np.repeat([0.,.45,.8,1.],12);center=old+s*(target-old)
    residual=np.clip(e-e.mean(0),-100,100);residual-=residual.mean(0)
    sc=baseline_scenarios.copy();sc[:,12:]=center[None,12:]+.5*residual[:,12:]
    return dict(scenarios=sc,options={})
''','夜间净归因91.27万、下午23.04万，上午6.60万，凌晨0；主要损失仍是后半日未实现的可盈利交易。','按残差稳定性收缩到真实历史轮廓，波动大时用60%分位而非中位，后半日强校准，凌晨内部输入完全保留。','上分位仅是过去机会损失支持的温和估值假设，不保证未来收益。')
record('battery','with_attribution',21,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts;med=np.median(e,axis=0);mad=np.median(abs(e-med),axis=0)
    shrink=mad/(mad+35.)
    target=(1-shrink)*(forecast+med)+shrink*np.median(history_actuals,axis=0)
    old=baseline_scenarios.mean(0);s=np.repeat([0.,0.,.85,1.],12);center=old+s*(target-old)
    residual=np.clip(e-e.mean(0),-100,100);residual-=residual.mean(0)
    sc=baseline_scenarios.copy();sc[:,24:]=center[None,24:]+.5*residual[:,24:]
    return dict(scenarios=sc,options={'throughput_premium':.5})
''','夜间11856、下午5522，前半日接近0且上午为负；夜间修正同时节约2319循环成本。','只替换后半日预测输入，按误差稳定性融合历史轮廓，加入轻循环规划惩罚；前半日情景输入保持。','输入局部修改仍可通过SOC影响整日动作，不声称动作独立。')
