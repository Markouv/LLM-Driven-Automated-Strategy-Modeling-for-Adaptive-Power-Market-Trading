from engine import record
record('thermal','with_attribution',5,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    correction=.55*np.median(e,axis=0)+.25*np.quantile(e,.7,axis=0)+.2*np.median(e[-3:],axis=0)
    old=baseline_scenarios.mean(0);s=np.repeat([.3,.15,.8,.3],12)
    return dict(scenarios=baseline_scenarios+s*(forecast+np.clip(correction,-100,120)-old),options={})
''','下午修正净增8.86万，收入增24.98万、成本增16.02万；其余各时段影响不超过1.31万。',
'保留下午优先，但在中位残差中加入25%的历史70%分位以避免忽视有利润的上偏误差；只用已知历史分位。','上偏预测会增加成本，因此分位权重较小且必须验收。')
record('battery','with_attribution',5,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts
    correction=.65*np.median(e[-3:],axis=0)+.35*np.median(e,axis=0)
    smooth=np.convolve(np.pad(correction,(1,1),mode='edge'),np.ones(3)/3,mode='valid')
    smooth[36:]=correction[36:]
    old=baseline_scenarios.mean(0);s=np.repeat([.3,.35,.55,.7],12)
    return dict(scenarios=baseline_scenarios+s*(forecast+np.clip(smooth,-80,100)-old),options={'throughput_premium':.5})
''','晚间净归因2416最高且同时增加1004调频收入；晚间均值误差仅1.05而MAE16.94，主要剩余问题是时段内形状。下午净贡献1517。',
'晚间保留半小时中位残差形状、不再邻近平滑；适度增强下午及凌晨校准，保留已通过的0.5循环规划惩罚。','细粒度形状可能含噪声，仅改残差而保留原预测曲线。')
