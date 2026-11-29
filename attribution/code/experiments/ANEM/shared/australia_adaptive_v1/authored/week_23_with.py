from engine import record
record('thermal','with_attribution',23,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts;old=baseline_scenarios.mean(0)
    target=forecast+np.median(e[-3:],axis=0);sc=baseline_scenarios.copy()
    sc[:,12:24]+=.1*np.clip(target[12:24]-old[12:24],-50,50)
    sc[:,24:36]+=.15*np.clip(target[24:36]-old[24:36],-50,50)
    return dict(scenarios=sc,options={})
''','三日火电利润合计约2866万，全部可归因净改善仅4703；凌晨和夜间为0，下午3880、上午823。','只对上午/下午作上限5至7.5澳元的微小价格校准，完全保留两端情景，避免对已处相同出力区间的大误差作大调整。','小幅修改也可能影响离散启停，验收规则不放宽。')
record('battery','with_attribution',23,'''import numpy as np
def build_distribution(forecast, history_forecasts, history_actuals, baseline_scenarios, baseline_alpha):
    e=history_actuals-history_forecasts;old=baseline_scenarios.mean(0)
    target=forecast+np.median(e[-3:],axis=0);sc=baseline_scenarios.copy()
    sc[:,:12]+=.25*np.clip(target[:12]-old[:12],-30,30)
    sc[:,24:36]+=.15*np.clip(target[24:36]-old[24:36],-30,30)
    return dict(scenarios=sc,options={})
''','凌晨648、下午380为主要正贡献，上午为-107，夜间仅192；当前三日均盈利。','只小幅调整凌晨和下午，保持上午与夜间输入及原循环成本规划，避免大幅削弱有效价差。','贡献数值较小，不宣称已证明比基线稳定更优。')
