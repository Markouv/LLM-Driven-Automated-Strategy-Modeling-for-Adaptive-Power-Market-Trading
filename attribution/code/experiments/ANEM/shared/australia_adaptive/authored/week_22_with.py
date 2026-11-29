from engine import record
record('thermal','with_attribution',22,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    profile=.6*np.median(history_actuals[-3:],axis=0)+.4*np.quantile(history_actuals,.6,axis=0)
    residual=np.clip(history_actuals-history_actuals.mean(0),-100,100);residual-=residual.mean(0)
    sc=baseline_scenarios.copy();sc[:,24:]=profile[None,24:]+.5*residual[:,24:]
    return dict(scenarios=sc,options={})
''','下午和夜间净归因169.64万、240.64万；前半日贡献分别为-46.00万、-22.24万，存在明显跨时段调度耦合。','完全保留前半日内部输入，只将后半日替换为近期真实轮廓与60%分位融合估值，避免机械修正负贡献时段。','Shapley负贡献受联合状态影响，保留输入不等于固定其调度动作。')
record('battery','with_attribution',22,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    profile=.6*np.median(history_actuals[-3:],axis=0)+.4*np.median(history_actuals,axis=0)
    old=baseline_scenarios.mean(0);center=old.copy();center[12:24]+=.2*(forecast[12:24]+np.median(e[-3:,12:24],axis=0)-old[12:24]);center[24:]=profile[24:]
    residual=np.clip(history_actuals-history_actuals.mean(0),-100,100);residual-=residual.mean(0)
    sc=baseline_scenarios.copy();sc[:,12:]=center[None,12:]+.5*residual[:,12:]
    return dict(scenarios=sc,options={'throughput_premium':2.})
''','夜间净归因27206，含4889循环成本节约；下午7473，前半日影响很小，当前三日均亏损。','强校准后半日真实历史轮廓，凌晨输入保留、上午轻调；循环规划附加价设2澳元/MWh，实际成本仍20。','较高规划循环惩罚仍只有原实际循环单价的10%，可能减少正收益循环，必须验收。')
