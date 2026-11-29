"""Kov: explicit case-by-case numerical proposals for with_attribution week 52.
Only record() interface checks use the three authorized historical days.
No optimizer, candidate search, external API, or future/other-branch reads.
All numeric edits below were individually authored after reading the permitted packet.
"""
from record_proposals import record

BRANCH = "with_attribution"
WEEK = 52

# Case 001: explicitly authored numerical changes.
record(BRANCH, WEEK, 1,
    "Q日均误差4.349/-8.116/7.572 MW变号，DA三日均为正且均值3.119，RT标准差105.138、末六小时均差59.404。归因Q=-5144.453、DA=866.377、RT=20821.534元，当前敏感性相同。将DA整体校准提高到0.80，Q整体降为0.04，RT以0.45块间修正与0.95联合振幅表达晚间偏差，情景质量0.55，避免用8.535的全日均值替代波动。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.12,0.3,0.95]，原预测/校准中心/联合日情景总质量[0.2,0.25,0.55]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.12, 0.65, 0.08])*pooled + np.array([0.12, 0.18, 0.22])*(block_mean-pooled) + np.array([0.04, 0.18, 0.12])*(hour_mean-block_mean)",
         "    delta = np.array([0.04,0.8,0.05])*pooled + np.array([0.06,0.14,0.45])*(block_mean-pooled) + np.array([0.02,0.12,0.1])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.2, 0.38, 1.0])",
         "    joint = joint*np.array([0.12,0.3,0.95])"),
        ("    weights = np.concatenate((np.array([0.12, 0.26]),0.62*w))",
         "    weights = np.concatenate((np.array([0.2,0.25]),0.55*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 002: explicitly authored numerical changes.
record(BRANCH, WEEK, 2,
    "Q均差1.229但标准差31.864；DA均差-0.425，RT三日日均-15.686/4.709/-7.922。三维归因和当前敏感性均为0，不代表未来无价值，当前不足以支持大幅改动。设置DA整体0.10、RT整体0.15，降低联合振幅至[0.12,0.20,0.25]，保留0.55原预测质量，只让0.15质量承载联合日误差。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.12,0.2,0.25]，原预测/校准中心/联合日情景总质量[0.55,0.3,0.15]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.08, 0.15, 0.1])*pooled + np.array([0.08, 0.08, 0.12])*(block_mean-pooled) + np.array([0.03, 0.08, 0.05])*(hour_mean-block_mean)",
         "    delta = np.array([0.06,0.1,0.15])*pooled + np.array([0.06,0.06,0.1])*(block_mean-pooled) + np.array([0.02,0.06,0.04])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.16, 0.25, 0.32])",
         "    joint = joint*np.array([0.12,0.2,0.25])"),
        ("    weights = np.concatenate((np.array([0.45, 0.3]),0.25*w))",
         "    weights = np.concatenate((np.array([0.55,0.3]),0.15*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 003: explicitly authored numerical changes.
record(BRANCH, WEEK, 3,
    "DA日均误差-43.970/-40.408/-34.320持续为负；RT由10.143转至-40.638/-77.559，末块-88.120。固定模型DA/RT归因36390.628/62130.536元，而现策略敏感性-14346.243/464.461。保留负DA校准但整体系数从1.0温和降至0.85，RT整体从0.12增至0.30并保留0.35块修正；联合RT振幅改0.80、中心质量0.42。敏感性差异只说明局部作用依赖策略。上一提案已接受，且与此前实际执行源码一致；本次沿其数值结构作上述明确修改。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.05,0.3,0.8]，原预测/校准中心/联合日情景总质量[0.08,0.42,0.5]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.02, 1.0, 0.12])*pooled + np.array([0.03, 0.22, 0.4])*(block_mean-pooled) + np.array([0.02, 0.16, 0.12])*(hour_mean-block_mean)",
         "    delta = np.array([0.04,0.85,0.3])*pooled + np.array([0.05,0.18,0.35])*(block_mean-pooled) + np.array([0.02,0.12,0.1])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.03, 0.35, 0.95])",
         "    joint = joint*np.array([0.05,0.3,0.8])"),
        ("    weights = np.concatenate((np.array([0.04, 0.36]),0.6*w))",
         "    weights = np.concatenate((np.array([0.08,0.42]),0.5*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 004: explicitly authored numerical changes.
record(BRANCH, WEEK, 4,
    "DA三日均差-65.708/-41.026/-53.648且标准差143.907；前18小时块偏差明显为负。DA归因233147.991元、当前敏感性141329.973；RT均差仅-2.934但当前敏感性83748.123，不能忽略该维。提高DA整体校准至0.75、块系数调整为0.45，保留0.85联合DA振幅；RT整体0.20、块0.25及联合0.35，小幅保留其决策作用。上一提案已接受，且与此前实际执行源码一致；本次沿其数值结构作上述明确修改。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.15,0.85,0.35]，原预测/校准中心/联合日情景总质量[0.08,0.32,0.6]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.04, 0.5, 0.12])*pooled + np.array([0.05, 0.55, 0.12])*(block_mean-pooled) + np.array([0.02, 0.18, 0.05])*(hour_mean-block_mean)",
         "    delta = np.array([0.04,0.75,0.2])*pooled + np.array([0.05,0.45,0.25])*(block_mean-pooled) + np.array([0.02,0.16,0.06])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.15, 1.0, 0.25])",
         "    joint = joint*np.array([0.15,0.85,0.35])"),
        ("    weights = np.concatenate((np.array([0.1, 0.25]),0.65*w))",
         "    weights = np.concatenate((np.array([0.08,0.32]),0.6*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 005: explicitly authored numerical changes.
record(BRANCH, WEEK, 5,
    "Q三日均差8.766/-9.229/1.361，DA-40.009/4.487/16.243，RT-0.616/-45.527/28.506均变号。DA/RT归因15747.359/19758.512元且现策略仍有18472.018/19758.512敏感性。减弱Q/DA整体校准为0.06/0.20，价格联合振幅设0.85/0.80、场景质量0.60，并将RT块系数增至0.30，重点保留同日相依性而非追逐总体均值。上一提案已接受，且与此前实际执行源码一致；本次沿其数值结构作上述明确修改。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.12,0.85,0.8]，原预测/校准中心/联合日情景总质量[0.18,0.22,0.6]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.18, 0.55, 0.18])*pooled + np.array([0.1, 0.45, 0.2])*(block_mean-pooled) + np.array([0.03, 0.18, 0.08])*(hour_mean-block_mean)",
         "    delta = np.array([0.06,0.2,0.12])*pooled + np.array([0.06,0.45,0.3])*(block_mean-pooled) + np.array([0.02,0.14,0.08])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.24, 0.95, 0.72])",
         "    joint = joint*np.array([0.12,0.85,0.8])"),
        ("    weights = np.concatenate((np.array([0.12, 0.25]),0.63*w))",
         "    weights = np.concatenate((np.array([0.18,0.22]),0.6*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 006: explicitly authored numerical changes.
record(BRANCH, WEEK, 6,
    "Q日均-12.979/-12.801/-12.262且标准差5.237，负偏差可靠；DA三日23.396/29.721/20.345均为正，RT均差10.604。Q归因-6092.266与敏感性-57328.966并不单独证明校准过量；保留Q整体0.95。DA整体由0.25增0.50、RT由0.35增0.45，联合DA/RT振幅改0.85/0.55，中心质量0.33；响应DA与RT正敏感性而避免激进Q反向。上一提案已接受，且与此前实际执行源码一致；本次沿其数值结构作上述明确修改。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.05,0.85,0.55]，原预测/校准中心/联合日情景总质量[0.12,0.33,0.55]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.95, 0.25, 0.35])*pooled + np.array([0.06, 0.4, 0.22])*(block_mean-pooled) + np.array([0.02, 0.16, 0.08])*(hour_mean-block_mean)",
         "    delta = np.array([0.95,0.5,0.45])*pooled + np.array([0.06,0.35,0.25])*(block_mean-pooled) + np.array([0.02,0.14,0.08])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.05, 1.0, 0.45])",
         "    joint = joint*np.array([0.05,0.85,0.55])"),
        ("    weights = np.concatenate((np.array([0.12, 0.28]),0.6*w))",
         "    weights = np.concatenate((np.array([0.12,0.33]),0.55*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 007: explicitly authored numerical changes.
record(BRANCH, WEEK, 7,
    "Q三日日均8.396/2.328/13.032均为正；DA三日约-2.7且稳定，RT日均16.217/25.982/-47.857变号。归因RT21408.436，Q与DA仅-582.604/6.967。Q整体采用0.35、DA0.75进行适度校准；RT整体降至0.02，同时联合振幅由0.50增0.75、质量0.50以表达真实波动，不把低DA归因当作无须校准。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.22,0.25,0.75]，原预测/校准中心/联合日情景总质量[0.2,0.3,0.5]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.08, 0.55, 0.08])*pooled + np.array([0.1, 0.14, 0.2])*(block_mean-pooled) + np.array([0.03, 0.12, 0.08])*(hour_mean-block_mean)",
         "    delta = np.array([0.35,0.75,0.02])*pooled + np.array([0.12,0.12,0.2])*(block_mean-pooled) + np.array([0.03,0.1,0.08])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.18, 0.3, 0.5])",
         "    joint = joint*np.array([0.22,0.25,0.75])"),
        ("    weights = np.concatenate((np.array([0.4, 0.3]),0.3*w))",
         "    weights = np.concatenate((np.array([0.2,0.3]),0.5*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 008: explicitly authored numerical changes.
record(BRANCH, WEEK, 8,
    "Q均差-14.257、标准差2.067；DA日均31.497/44.274/25.332与RT日均-20.610/-10.478/-31.693各自同号。RT归因51552.510高于DA8546.049，Q负归因-17640.537不否定稳定偏差。保留Q整体0.95，DA0.85，RT由0.08增至0.30并采用0.35块系数；DA/RT联合振幅0.40/0.95，情景质量0.55，同时中心0.33。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.04,0.4,0.95]，原预测/校准中心/联合日情景总质量[0.12,0.33,0.55]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.95, 0.75, 0.08])*pooled + np.array([0.06, 0.18, 0.25])*(block_mean-pooled) + np.array([0.02, 0.12, 0.12])*(hour_mean-block_mean)",
         "    delta = np.array([0.95,0.85,0.3])*pooled + np.array([0.06,0.16,0.35])*(block_mean-pooled) + np.array([0.02,0.1,0.1])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.04, 0.45, 1.0])",
         "    joint = joint*np.array([0.04,0.4,0.95])"),
        ("    weights = np.concatenate((np.array([0.1, 0.25]),0.65*w))",
         "    weights = np.concatenate((np.array([0.12,0.33]),0.55*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 009: explicitly authored numerical changes.
record(BRANCH, WEEK, 9,
    "Q误差小且略正；DA均差12.465三日为正，RT日均-63.145/-33.906/6.218、午后块-93.294。RT归因65441.867和现策略敏感性142707.211突出，DA归因-66673.092但当前敏感性6898.579。将RT整体由0.35增至0.55、块0.50，DA整体温和设0.40，联合RT0.85、中心0.35以让负RT偏差更充分进入决策；不根据单一负归因倒置DA方向。上一提案已接受，且与此前实际执行源码一致；本次沿其数值结构作上述明确修改。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.03,0.4,0.85]，原预测/校准中心/联合日情景总质量[0.1,0.35,0.55]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.35, 0.45, 0.35])*pooled + np.array([0.03, 0.2, 0.4])*(block_mean-pooled) + np.array([0.01, 0.14, 0.12])*(hour_mean-block_mean)",
         "    delta = np.array([0.35,0.4,0.55])*pooled + np.array([0.03,0.18,0.5])*(block_mean-pooled) + np.array([0.01,0.12,0.1])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.03, 0.45, 0.95])",
         "    joint = joint*np.array([0.03,0.4,0.85])"),
        ("    weights = np.concatenate((np.array([0.12, 0.28]),0.6*w))",
         "    weights = np.concatenate((np.array([0.1,0.35]),0.55*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 010: explicitly authored numerical changes.
record(BRANCH, WEEK, 10,
    "DA三日日均-36.518/-40.802/-29.442，RT20.403/8.328/31.360均正，Q接近无偏。DA/RT归因75004.945/80272.269且当前敏感性相同。保留DA强负校准0.95，RT整体从0.20增0.55、块0.25，联合DA/RT振幅0.35/0.45、中心0.50，明确修正两类价格价差；Q整体0.03保持轻微。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.04,0.35,0.45]，原预测/校准中心/联合日情景总质量[0.1,0.5,0.4]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.03, 0.98, 0.2])*pooled + np.array([0.03, 0.18, 0.16])*(block_mean-pooled) + np.array([0.01, 0.12, 0.06])*(hour_mean-block_mean)",
         "    delta = np.array([0.03,0.95,0.55])*pooled + np.array([0.03,0.18,0.25])*(block_mean-pooled) + np.array([0.01,0.1,0.06])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.04, 0.3, 0.35])",
         "    joint = joint*np.array([0.04,0.35,0.45])"),
        ("    weights = np.concatenate((np.array([0.12, 0.55]),0.33*w))",
         "    weights = np.concatenate((np.array([0.1,0.5]),0.4*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 011: explicitly authored numerical changes.
record(BRANCH, WEEK, 11,
    "Q均差-0.760且标准差1.101，DA均差-0.504但归因45863.351元，RT日均三日均负且末块-68.587。Q/RT归因18858.368/84662.963显示小Q误差也可能有决策作用。Q整体0.40，DA整体0.15但块/小时均0.20并增DA联合振幅0.45，RT整体0.30、块0.40及联合0.90；质量[0.18,0.27,0.55]，保留细小时DA变化。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.7小时残差加0.3同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.04,0.45,0.9]，原预测/校准中心/联合日情景总质量[0.18,0.27,0.55]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.2, 0.08, 0.15])*pooled + np.array([0.02, 0.08, 0.2])*(block_mean-pooled) + np.array([0.01, 0.12, 0.1])*(hour_mean-block_mean)",
         "    delta = np.array([0.4,0.15,0.3])*pooled + np.array([0.03,0.2,0.4])*(block_mean-pooled) + np.array([0.02,0.2,0.1])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.02, 0.35, 1.0])",
         "    joint = joint*np.array([0.04,0.45,0.9])"),
        ("    weights = np.concatenate((np.array([0.18, 0.2]),0.62*w))",
         "    weights = np.concatenate((np.array([0.18,0.27]),0.55*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.7*residual + 0.3*day_blocks"),
    ])

# Case 012: explicitly authored numerical changes.
record(BRANCH, WEEK, 12,
    "Q均差-0.664，DA三日-6.097/-26.665/1.318、RT8.515/19.271/-20.926，均值不稳定。DA/RT标准差134.161/118.905，归因47486.909/26020.949。DA整体从0.55减0.25、RT从0.50减0.10，改用DA/RT块系数0.40/0.35、联合振幅0.90/0.85，情景质量0.57；让同日价格残差主导不确定性。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.12,0.9,0.85]，原预测/校准中心/联合日情景总质量[0.18,0.25,0.57]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.03, 0.55, 0.5])*pooled + np.array([0.05, 0.45, 0.22])*(block_mean-pooled) + np.array([0.02, 0.18, 0.08])*(hour_mean-block_mean)",
         "    delta = np.array([0.03,0.25,0.1])*pooled + np.array([0.05,0.4,0.35])*(block_mean-pooled) + np.array([0.02,0.14,0.1])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.16, 0.95, 0.78])",
         "    joint = joint*np.array([0.12,0.9,0.85])"),
        ("    weights = np.concatenate((np.array([0.12, 0.26]),0.62*w))",
         "    weights = np.concatenate((np.array([0.18,0.25]),0.57*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 013: explicitly authored numerical changes.
record(BRANCH, WEEK, 13,
    "Q三日日均全部负、DA约-31，RT47.655/30.349/2.994均正但减弱。DA固定归因38127.628与现策略敏感性-18858.908异号；RT敏感性15417.581仍正。保留Q/DA负校准系数0.65/0.85，将RT整体从0.15增至0.40、块0.30；联合DA/RT振幅0.35/0.70，中心质量0.42。DA仅温和收缩而不由负敏感性认定过度。上一提案已接受，且与此前实际执行源码一致；本次沿其数值结构作上述明确修改。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.25,0.35,0.7]，原预测/校准中心/联合日情景总质量[0.1,0.42,0.48]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.7, 0.95, 0.15])*pooled + np.array([0.2, 0.22, 0.24])*(block_mean-pooled) + np.array([0.05, 0.14, 0.1])*(hour_mean-block_mean)",
         "    delta = np.array([0.65,0.85,0.4])*pooled + np.array([0.18,0.2,0.3])*(block_mean-pooled) + np.array([0.04,0.12,0.1])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.25, 0.4, 0.75])",
         "    joint = joint*np.array([0.25,0.35,0.7])"),
        ("    weights = np.concatenate((np.array([0.08, 0.4]),0.52*w))",
         "    weights = np.concatenate((np.array([0.1,0.42]),0.48*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 014: explicitly authored numerical changes.
record(BRANCH, WEEK, 14,
    "Q日均3.606/3.190/3.301稳定，DA日均25.548/31.645/36.603持续正；RT52.157/37.380/-54.871变号。Q/DA归因16032.354/43756.552，RT固定归因-4304.498而现敏感性3711.679。加强Q/DA整体0.90/0.85，RT整体收缩到0.05而保留0.25块系数与0.80联合振幅；中心质量0.38，防止均值校准追逐RT不稳定方向。上一提案已接受，且与此前实际执行源码一致；本次沿其数值结构作上述明确修改。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.04,0.4,0.8]，原预测/校准中心/联合日情景总质量[0.12,0.38,0.5]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.85, 0.65, 0.1])*pooled + np.array([0.04, 0.2, 0.22])*(block_mean-pooled) + np.array([0.02, 0.12, 0.1])*(hour_mean-block_mean)",
         "    delta = np.array([0.9,0.85,0.05])*pooled + np.array([0.04,0.16,0.25])*(block_mean-pooled) + np.array([0.02,0.1,0.08])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.04, 0.45, 0.9])",
         "    joint = joint*np.array([0.04,0.4,0.8])"),
        ("    weights = np.concatenate((np.array([0.15, 0.27]),0.58*w))",
         "    weights = np.concatenate((np.array([0.12,0.38]),0.5*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 015: explicitly authored numerical changes.
record(BRANCH, WEEK, 15,
    "Q均差-15.376、标准差2.068支持强负校准；DA日均7.679/-17.020/4.103、标准差159.814而总体接近零，DA归因97717.035。RT均差-5.675、归因-12106.965。维持Q整体0.98，把DA整体由0.80改0.15、块0.40、联合0.95；RT保留0.15整体并将联合0.25，中心0.33、情景0.55。归因用于识别DA波动作用。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.04,0.95,0.25]，原预测/校准中心/联合日情景总质量[0.12,0.33,0.55]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.98, 0.8, 0.15])*pooled + np.array([0.06, 0.55, 0.15])*(block_mean-pooled) + np.array([0.02, 0.18, 0.05])*(hour_mean-block_mean)",
         "    delta = np.array([0.98,0.15,0.15])*pooled + np.array([0.06,0.4,0.15])*(block_mean-pooled) + np.array([0.02,0.14,0.05])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.04, 0.95, 0.3])",
         "    joint = joint*np.array([0.04,0.95,0.25])"),
        ("    weights = np.concatenate((np.array([0.08, 0.32]),0.6*w))",
         "    weights = np.concatenate((np.array([0.12,0.33]),0.55*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 016: explicitly authored numerical changes.
record(BRANCH, WEEK, 16,
    "DA三日11.766/13.896/12.661高度稳定，Q8.898/6.371/2.745为正但减弱，RT-22.458/16.511/-36.737变号。DA/Q归因-2480.455/-2462.448、RT4942.904，不能据此否认稳定DA偏差。采用Q/DA整体0.35/0.85、RT0.25，块RT0.30，联合RT0.70并把情景质量由0.55收至0.40、中心0.42，减少小样本波动驱动。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.18,0.3,0.7]，原预测/校准中心/联合日情景总质量[0.18,0.42,0.4]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.4, 0.9, 0.1])*pooled + np.array([0.15, 0.16, 0.35])*(block_mean-pooled) + np.array([0.04, 0.14, 0.12])*(hour_mean-block_mean)",
         "    delta = np.array([0.35,0.85,0.25])*pooled + np.array([0.12,0.12,0.3])*(block_mean-pooled) + np.array([0.03,0.1,0.1])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.2, 0.35, 0.85])",
         "    joint = joint*np.array([0.18,0.3,0.7])"),
        ("    weights = np.concatenate((np.array([0.1, 0.35]),0.55*w))",
         "    weights = np.concatenate((np.array([0.18,0.42]),0.4*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 017: explicitly authored numerical changes.
record(BRANCH, WEEK, 17,
    "DA日均21.255/-49.223/5.499反复变号，RT-11.046/-8.281/-28.329均负且标准差165.180。第3日已实现利润-263233.555，DA/RT当前敏感性20246.980/31729.798。将DA整体从0.30降0.10，RT整体由0.65增0.70、块0.40；联合价格振幅均0.90，中心0.30与情景0.55。Q三日均正但误差小，整体0.15温和校准。上一提案已接受，且与此前实际执行源码一致；本次沿其数值结构作上述明确修改。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.05,0.9,0.9]，原预测/校准中心/联合日情景总质量[0.15,0.3,0.55]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.03, 0.3, 0.65])*pooled + np.array([0.03, 0.35, 0.35])*(block_mean-pooled) + np.array([0.01, 0.18, 0.12])*(hour_mean-block_mean)",
         "    delta = np.array([0.15,0.1,0.7])*pooled + np.array([0.04,0.3,0.4])*(block_mean-pooled) + np.array([0.02,0.14,0.1])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.04, 1.0, 0.9])",
         "    joint = joint*np.array([0.05,0.9,0.9])"),
        ("    weights = np.concatenate((np.array([0.1, 0.25]),0.65*w))",
         "    weights = np.concatenate((np.array([0.15,0.3]),0.55*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 018: explicitly authored numerical changes.
record(BRANCH, WEEK, 18,
    "Q三日日均22.513/10.924/17.703，RT15.162/21.122/28.861均正；DA88.250/7.200/-28.445变化大，标准差181.474。DA/RT归因113423.969/135677.271，Q=-15483.477。Q整体设0.60保持正偏修正，DA整体从0.85收至0.35，RT整体0.65和块0.35加强稳定方向；DA/RT联合0.90/0.75、质量0.53，避免把首日DA偏差外推。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.25,0.9,0.75]，原预测/校准中心/联合日情景总质量[0.12,0.35,0.53]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.7, 0.85, 0.45])*pooled + np.array([0.15, 0.32, 0.28])*(block_mean-pooled) + np.array([0.04, 0.16, 0.1])*(hour_mean-block_mean)",
         "    delta = np.array([0.6,0.35,0.65])*pooled + np.array([0.15,0.35,0.35])*(block_mean-pooled) + np.array([0.04,0.14,0.1])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.22, 0.95, 0.65])",
         "    joint = joint*np.array([0.25,0.9,0.75])"),
        ("    weights = np.concatenate((np.array([0.08, 0.34]),0.58*w))",
         "    weights = np.concatenate((np.array([0.12,0.35]),0.53*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 019: explicitly authored numerical changes.
record(BRANCH, WEEK, 19,
    "Q负偏差-3.738稳定；DA日均-17.775/-14.828/-47.219均负，RT19.730/-32.756/-22.489有变号。第3日利润-287619.367，DA/RT当前敏感性158023.336/155676.738均显著。DA整体由0.35提0.55、块0.45，RT整体从0.65收0.40、块0.40；联合价格0.90/0.85、中心0.33，兼顾持续DA高估与RT不确定性。上一提案已接受，且与此前实际执行源码一致；本次沿其数值结构作上述明确修改。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.04,0.9,0.85]，原预测/校准中心/联合日情景总质量[0.12,0.33,0.55]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.75, 0.35, 0.65])*pooled + np.array([0.04, 0.4, 0.45])*(block_mean-pooled) + np.array([0.02, 0.16, 0.1])*(hour_mean-block_mean)",
         "    delta = np.array([0.75,0.55,0.4])*pooled + np.array([0.04,0.45,0.4])*(block_mean-pooled) + np.array([0.02,0.14,0.1])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.04, 1.0, 0.85])",
         "    joint = joint*np.array([0.04,0.9,0.85])"),
        ("    weights = np.concatenate((np.array([0.1, 0.25]),0.65*w))",
         "    weights = np.concatenate((np.array([0.12,0.33]),0.55*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 020: explicitly authored numerical changes.
record(BRANCH, WEEK, 20,
    "Q日均-2.340/-2.049/14.259，DA均差0.128、RT日均8.594/-27.509/7.426，方向不稳。Q归因12006.798高于DA5177.289和RT4619.453但仍不意味着增加均值必然盈利。Q整体0.12和联合0.22温和提高，DA整体从0.45降0.10，RT块0.20、联合0.35；保持0.40原预测质量，情景0.30。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.22,0.3,0.35]，原预测/校准中心/联合日情景总质量[0.4,0.3,0.3]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.03, 0.45, 0.08])*pooled + np.array([0.05, 0.18, 0.12])*(block_mean-pooled) + np.array([0.02, 0.1, 0.05])*(hour_mean-block_mean)",
         "    delta = np.array([0.12,0.1,0.1])*pooled + np.array([0.08,0.12,0.2])*(block_mean-pooled) + np.array([0.03,0.08,0.05])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.14, 0.35, 0.3])",
         "    joint = joint*np.array([0.22,0.3,0.35])"),
        ("    weights = np.concatenate((np.array([0.45, 0.3]),0.25*w))",
         "    weights = np.concatenate((np.array([0.4,0.3]),0.3*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 021: explicitly authored numerical changes.
record(BRANCH, WEEK, 21,
    "DA日均-45.141/-2.875/18.282、RT-45.670/-24.011/3.212均向上变动；Q接近无偏。DA归因71989.443而RT=-11714.189，支持关注DA波动但不决定校准符号。DA整体由0.65改0.20、块0.40，RT整体0.20和块0.30；联合DA/RT0.95/0.85、情景质量由0.70收至0.55，原预测0.18避免重放三日残差过强。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.15,0.95,0.85]，原预测/校准中心/联合日情景总质量[0.18,0.27,0.55]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.03, 0.65, 0.15])*pooled + np.array([0.06, 0.5, 0.32])*(block_mean-pooled) + np.array([0.02, 0.16, 0.12])*(hour_mean-block_mean)",
         "    delta = np.array([0.03,0.2,0.2])*pooled + np.array([0.06,0.4,0.3])*(block_mean-pooled) + np.array([0.02,0.14,0.1])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.18, 1.0, 1.05])",
         "    joint = joint*np.array([0.15,0.95,0.85])"),
        ("    weights = np.concatenate((np.array([0.08, 0.22]),0.7*w))",
         "    weights = np.concatenate((np.array([0.18,0.27]),0.55*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 022: explicitly authored numerical changes.
record(BRANCH, WEEK, 22,
    "Q三日日均均负；DA12.835/18.731/-9.985变号，RT-22.389/-1.741/-76.279均负、末块-64.804。RT归因72715.172，DA=-4794.022、Q=0。DA整体从0.50降0.20是因偏差变号；RT整体0.55、块0.45加强持续负偏和晚间结构。联合RT0.90与情景0.50、中心0.35，Q整体0.20维持收缩。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.2,0.4,0.9]，原预测/校准中心/联合日情景总质量[0.15,0.35,0.5]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.2, 0.5, 0.28])*pooled + np.array([0.1, 0.22, 0.4])*(block_mean-pooled) + np.array([0.03, 0.14, 0.1])*(hour_mean-block_mean)",
         "    delta = np.array([0.2,0.2,0.55])*pooled + np.array([0.1,0.18,0.45])*(block_mean-pooled) + np.array([0.03,0.1,0.1])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.22, 0.45, 0.85])",
         "    joint = joint*np.array([0.2,0.4,0.9])"),
        ("    weights = np.concatenate((np.array([0.22, 0.28]),0.5*w))",
         "    weights = np.concatenate((np.array([0.15,0.35]),0.5*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 023: explicitly authored numerical changes.
record(BRANCH, WEEK, 23,
    "DA日均-24.464/-60.695/-39.045均负、标准差200.268，末块-80.738；Q均差0.096，RT日均变号。仅DA归因57581.851，Q/RT均0。DA采用0.75整体、0.45块和0.90联合振幅，中心质量0.38；Q整体由0.10降0.03、RT由0.20降0.10，联合Q/RT0.12/0.25。既修正DA方向，也保留大幅时点误差。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.12,0.9,0.25]，原预测/校准中心/联合日情景总质量[0.12,0.38,0.5]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.1, 0.85, 0.2])*pooled + np.array([0.08, 0.5, 0.12])*(block_mean-pooled) + np.array([0.03, 0.16, 0.06])*(hour_mean-block_mean)",
         "    delta = np.array([0.03,0.75,0.1])*pooled + np.array([0.06,0.45,0.1])*(block_mean-pooled) + np.array([0.02,0.14,0.04])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.18, 0.95, 0.3])",
         "    joint = joint*np.array([0.12,0.9,0.25])"),
        ("    weights = np.concatenate((np.array([0.08, 0.32]),0.6*w))",
         "    weights = np.concatenate((np.array([0.12,0.38]),0.5*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 024: explicitly authored numerical changes.
record(BRANCH, WEEK, 24,
    "DA日均-42.623/13.597/-50.603不稳定，RT-18.049/-4.801/-20.334均负、标准差28.240。DA归因85450.031、RT=-14761.647，负RT归因不否定其偏差事实。DA整体0.45、块0.35、联合0.90；RT整体提高至0.60、块0.20、联合0.35，保留0.15原预测、0.35中心、0.50联合质量，Q继续极小修正。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.04,0.9,0.35]，原预测/校准中心/联合日情景总质量[0.15,0.35,0.5]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.02, 0.55, 0.5])*pooled + np.array([0.03, 0.25, 0.15])*(block_mean-pooled) + np.array([0.01, 0.14, 0.06])*(hour_mean-block_mean)",
         "    delta = np.array([0.02,0.45,0.6])*pooled + np.array([0.03,0.35,0.2])*(block_mean-pooled) + np.array([0.01,0.12,0.06])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.04, 1.0, 0.3])",
         "    joint = joint*np.array([0.04,0.9,0.35])"),
        ("    weights = np.concatenate((np.array([0.12, 0.28]),0.6*w))",
         "    weights = np.concatenate((np.array([0.15,0.35]),0.5*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 025: explicitly authored numerical changes.
record(BRANCH, WEEK, 25,
    "DA日均5.871/5.075/4.239稳定为正，RT6.859/66.689/41.075均正且午后块105.486，标准差177.060。RT归因24022.972高于DA136.551，Q=0。DA整体加强0.70；RT整体从0.75温和收至0.65、块提高0.40，更重视时段结构。联合RT0.90、中心0.35、情景0.50；不因小DA归因放弃稳定价格校准。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.02,0.25,0.9]，原预测/校准中心/联合日情景总质量[0.15,0.35,0.5]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.25, 0.45, 0.75])*pooled + np.array([0.02, 0.12, 0.35])*(block_mean-pooled) + np.array([0.01, 0.12, 0.1])*(hour_mean-block_mean)",
         "    delta = np.array([0.25,0.7,0.65])*pooled + np.array([0.02,0.1,0.4])*(block_mean-pooled) + np.array([0.01,0.1,0.1])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.02, 0.35, 0.95])",
         "    joint = joint*np.array([0.02,0.25,0.9])"),
        ("    weights = np.concatenate((np.array([0.14, 0.26]),0.6*w))",
         "    weights = np.concatenate((np.array([0.15,0.35]),0.5*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 026: explicitly authored numerical changes.
record(BRANCH, WEEK, 26,
    "Q三日均正2.706/2.556/4.152；DA33.678/2.699/-24.445变号，RT日均2.762/-3.020/-3.731接近零。DA/RT当前敏感性119336.670/141183.928高于固定归因。DA整体降至0.05，价格块均0.25；保留联合DA/RT0.90/0.95但情景质量由0.68收至0.50，原预测0.22。Q整体0.40轻度加强，减少短窗价格形状过拟合。上一提案已接受，且与此前实际执行源码一致；本次沿其数值结构作上述明确修改。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.06,0.9,0.95]，原预测/校准中心/联合日情景总质量[0.22,0.28,0.5]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.35, 0.18, 0.05])*pooled + np.array([0.05, 0.35, 0.4])*(block_mean-pooled) + np.array([0.02, 0.14, 0.12])*(hour_mean-block_mean)",
         "    delta = np.array([0.4,0.05,0.05])*pooled + np.array([0.05,0.25,0.25])*(block_mean-pooled) + np.array([0.02,0.12,0.1])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.06, 0.95, 1.05])",
         "    joint = joint*np.array([0.06,0.9,0.95])"),
        ("    weights = np.concatenate((np.array([0.12, 0.2]),0.68*w))",
         "    weights = np.concatenate((np.array([0.22,0.28]),0.5*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 027: explicitly authored numerical changes.
record(BRANCH, WEEK, 27,
    "Q三日日均-2.900/-2.399/-0.632，DA-13.183/27.560/9.461、RT-15.619/-6.190/22.815均变号。DA/RT归因8466.364/15889.723；Q=0。Q整体0.20用稳定负偏作小修正；DA整体0.10、RT0.05，块0.30/0.20，联合0.85/0.60。原预测质量0.20、中心0.30、联合0.50，削弱原先1.05 DA振幅及0.65质量的激进重放。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.05,0.85,0.6]，原预测/校准中心/联合日情景总质量[0.2,0.3,0.5]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.05, 0.15, 0.15])*pooled + np.array([0.03, 0.4, 0.25])*(block_mean-pooled) + np.array([0.01, 0.18, 0.1])*(hour_mean-block_mean)",
         "    delta = np.array([0.2,0.1,0.05])*pooled + np.array([0.04,0.3,0.2])*(block_mean-pooled) + np.array([0.01,0.14,0.08])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.04, 1.05, 0.55])",
         "    joint = joint*np.array([0.05,0.85,0.6])"),
        ("    weights = np.concatenate((np.array([0.1, 0.25]),0.65*w))",
         "    weights = np.concatenate((np.array([0.2,0.3]),0.5*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 028: explicitly authored numerical changes.
record(BRANCH, WEEK, 28,
    "Q日均约-14.5、标准差2.059；DA均差-13.325但日均-6.121/-34.742/0.889，RT均差0.961且变号。DA/RT归因119953.393/35924.785，而Q=0仍不能认为Q无关。保留Q0.95强负校准，DA整体0.30、块0.35、联合0.95，RT整体降0.05但联合振幅升0.45；质量[0.15,0.35,0.50]。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.03,0.95,0.45]，原预测/校准中心/联合日情景总质量[0.15,0.35,0.5]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.98, 0.25, 0.1])*pooled + np.array([0.05, 0.45, 0.15])*(block_mean-pooled) + np.array([0.02, 0.16, 0.05])*(hour_mean-block_mean)",
         "    delta = np.array([0.95,0.3,0.05])*pooled + np.array([0.05,0.35,0.2])*(block_mean-pooled) + np.array([0.02,0.14,0.06])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.03, 1.0, 0.3])",
         "    joint = joint*np.array([0.03,0.95,0.45])"),
        ("    weights = np.concatenate((np.array([0.12, 0.28]),0.6*w))",
         "    weights = np.concatenate((np.array([0.15,0.35]),0.5*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 029: explicitly authored numerical changes.
record(BRANCH, WEEK, 29,
    "DA三日-9.893/-12.469/-9.618稳定为负，Q日均9.889/-2.023/-5.971、RT12.106/8.464/-16.919变号。三维归因均为4879.619，提示共同决策交互而非三个独立必得增益。保留DA整体0.95，RT整体由0.20降0.05，块增至0.30、联合0.80；中心0.40、情景0.45，Q整体继续0.03而保留0.18联合振幅。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.18,0.25,0.8]，原预测/校准中心/联合日情景总质量[0.15,0.4,0.45]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.03, 0.95, 0.2])*pooled + np.array([0.06, 0.1, 0.24])*(block_mean-pooled) + np.array([0.02, 0.12, 0.1])*(hour_mean-block_mean)",
         "    delta = np.array([0.03,0.95,0.05])*pooled + np.array([0.06,0.1,0.3])*(block_mean-pooled) + np.array([0.02,0.1,0.1])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.18, 0.25, 0.75])",
         "    joint = joint*np.array([0.18,0.25,0.8])"),
        ("    weights = np.concatenate((np.array([0.12, 0.45]),0.43*w))",
         "    weights = np.concatenate((np.array([0.15,0.4]),0.45*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 030: explicitly authored numerical changes.
record(BRANCH, WEEK, 30,
    "Q日均-2.858/-3.289/-2.380稳定，DA均差0.155且三日近零，RT-3.691/-17.763/-8.571均负、第二块-30.022。RT归因4884.778而DA=-1325.392。Q整体0.80、RT整体由0.20增0.40并块0.25；DA整体降0.05及联合0.20。中心质量0.45、原预测0.30与情景0.25，谨慎利用两维稳定负偏。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.04,0.2,0.3]，原预测/校准中心/联合日情景总质量[0.3,0.45,0.25]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.75, 0.08, 0.2])*pooled + np.array([0.05, 0.08, 0.12])*(block_mean-pooled) + np.array([0.02, 0.1, 0.05])*(hour_mean-block_mean)",
         "    delta = np.array([0.8,0.05,0.4])*pooled + np.array([0.05,0.06,0.25])*(block_mean-pooled) + np.array([0.02,0.08,0.05])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.04, 0.25, 0.25])",
         "    joint = joint*np.array([0.04,0.2,0.3])"),
        ("    weights = np.concatenate((np.array([0.35, 0.4]),0.25*w))",
         "    weights = np.concatenate((np.array([0.3,0.45]),0.25*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 031: explicitly authored numerical changes.
record(BRANCH, WEEK, 31,
    "DA三日日均-29.669/-5.310/-23.152均负，RT-0.607/-7.150/-6.198也同号；Q误差标准差34.139。DA归因55185.653明显高于Q1231.224、RT1297.475。DA整体从0.45增0.60、块0.40，RT整体0.25；DA联合振幅0.90并场景质量0.50，中心0.35。Q整体0.10仅温和反映近两日正偏，保留0.18联合量。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.18,0.9,0.3]，原预测/校准中心/联合日情景总质量[0.15,0.35,0.5]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.08, 0.45, 0.1])*pooled + np.array([0.06, 0.4, 0.15])*(block_mean-pooled) + np.array([0.02, 0.16, 0.05])*(hour_mean-block_mean)",
         "    delta = np.array([0.1,0.6,0.25])*pooled + np.array([0.08,0.4,0.2])*(block_mean-pooled) + np.array([0.02,0.14,0.06])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.15, 1.0, 0.3])",
         "    joint = joint*np.array([0.18,0.9,0.3])"),
        ("    weights = np.concatenate((np.array([0.12, 0.24]),0.64*w))",
         "    weights = np.concatenate((np.array([0.15,0.35]),0.5*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 032: explicitly authored numerical changes.
record(BRANCH, WEEK, 32,
    "Q三日约3.18，DA-17.056/-16.358/-12.942，RT-40.915/-48.709/-41.129，三维方向均稳定；RT首块-104.885且末块42.199。DA/RT归因8332.363/4670.722，Q=0。整体系数调至[0.90,0.80,0.75]，RT块0.45保留日内异号；联合DA/RT0.45/0.90、中心0.40、情景0.48，避免仅扩大RT随机幅度。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.04,0.45,0.9]，原预测/校准中心/联合日情景总质量[0.12,0.4,0.48]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.85, 0.65, 0.55])*pooled + np.array([0.04, 0.22, 0.5])*(block_mean-pooled) + np.array([0.02, 0.14, 0.12])*(hour_mean-block_mean)",
         "    delta = np.array([0.9,0.8,0.75])*pooled + np.array([0.04,0.18,0.45])*(block_mean-pooled) + np.array([0.02,0.12,0.1])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.04, 0.5, 1.0])",
         "    joint = joint*np.array([0.04,0.45,0.9])"),
        ("    weights = np.concatenate((np.array([0.1, 0.27]),0.63*w))",
         "    weights = np.concatenate((np.array([0.12,0.4]),0.48*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 033: explicitly authored numerical changes.
record(BRANCH, WEEK, 33,
    "Q三日日均均正但标准差36.573，DA1.489/-40.023/24.783变号，RT5.006/-9.083/-16.659。DA归因15436.433、Q3429.635、RT=-1189.818。DA整体0.10、块从0.50降0.35，联合0.90；RT整体0.30和块0.20小幅反映近两日负偏，Q保留0.15整体、联合0.18。原预测质量0.20、联合0.50，防止DA大噪声均值主导。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.18,0.9,0.3]，原预测/校准中心/联合日情景总质量[0.2,0.3,0.5]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.15, 0.18, 0.25])*pooled + np.array([0.1, 0.5, 0.15])*(block_mean-pooled) + np.array([0.03, 0.16, 0.06])*(hour_mean-block_mean)",
         "    delta = np.array([0.15,0.1,0.3])*pooled + np.array([0.1,0.35,0.2])*(block_mean-pooled) + np.array([0.03,0.14,0.06])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.2, 1.0, 0.3])",
         "    joint = joint*np.array([0.18,0.9,0.3])"),
        ("    weights = np.concatenate((np.array([0.12, 0.23]),0.65*w))",
         "    weights = np.concatenate((np.array([0.2,0.3]),0.5*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 034: explicitly authored numerical changes.
record(BRANCH, WEEK, 34,
    "DA日均-36.868/-39.640/-37.181且标准差5.903极稳定；RT-33.726/-57.035/-47.891同号但原提案整体系数仅0.05。现策略Q/DA/RT敏感性19193.950/10377.501/20623.054。保持DA整体1.00，RT整体升0.65、块0.35并联合0.95，Q整体0.30温和利用-0.762偏差；中心0.44、情景0.50，让可靠RT方向进入而非主要依赖残差扩散。上一提案已接受，且与此前实际执行源码一致；本次沿其数值结构作上述明确修改。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.03,0.2,0.95]，原预测/校准中心/联合日情景总质量[0.06,0.44,0.5]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.15, 1.0, 0.05])*pooled + np.array([0.02, 0.08, 0.4])*(block_mean-pooled) + np.array([0.01, 0.1, 0.12])*(hour_mean-block_mean)",
         "    delta = np.array([0.3,1,0.65])*pooled + np.array([0.03,0.08,0.35])*(block_mean-pooled) + np.array([0.01,0.08,0.1])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.02, 0.2, 1.05])",
         "    joint = joint*np.array([0.03,0.2,0.95])"),
        ("    weights = np.concatenate((np.array([0.04, 0.31]),0.65*w))",
         "    weights = np.concatenate((np.array([0.06,0.44]),0.5*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 035: explicitly authored numerical changes.
record(BRANCH, WEEK, 35,
    "DA三日-2.999/-6.318/-2.340同负；RT23.906/72.943/-43.750变号且末块115.508，标准差184.761。RT归因31508.947，DA=-3105.085不证明负偏校准方向错误。DA整体0.75，Q整体0.20，RT整体从0.20收至0.05并块增0.40，联合RT0.95；保留既有质量0.25/0.25/0.50，将变化集中在校准和小时噪声收缩。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.07,0.25,0.95]，原预测/校准中心/联合日情景总质量[0.25,0.25,0.5]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.3, 0.65, 0.2])*pooled + np.array([0.05, 0.12, 0.3])*(block_mean-pooled) + np.array([0.02, 0.1, 0.1])*(hour_mean-block_mean)",
         "    delta = np.array([0.2,0.75,0.05])*pooled + np.array([0.05,0.1,0.4])*(block_mean-pooled) + np.array([0.02,0.08,0.1])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.07, 0.25, 0.85])",
         "    joint = joint*np.array([0.07,0.25,0.95])"),
        ("    weights = np.concatenate((np.array([0.25, 0.25]),0.5*w))",
         "    weights = np.concatenate((np.array([0.25,0.25]),0.5*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 036: explicitly authored numerical changes.
record(BRANCH, WEEK, 36,
    "Q日均16.959/15.725/14.558为稳定正偏；DA-4.437/-13.925/-21.448持续负且加深，RT均差-4.524。Q当前敏感性-28790.925与固定归因3693.673异号，DA当前25079.246。保留Q整体0.95，不据负敏感性倒转方向；DA整体从0.65增0.80、块0.20和联合0.40，RT整体0.15、联合0.35。保留0.50中心质量，平滑日内残差。上一提案已接受，且与此前实际执行源码一致；本次沿其数值结构作上述明确修改。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.08,0.4,0.35]，原预测/校准中心/联合日情景总质量[0.15,0.5,0.35]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.95, 0.65, 0.1])*pooled + np.array([0.08, 0.18, 0.12])*(block_mean-pooled) + np.array([0.03, 0.12, 0.05])*(hour_mean-block_mean)",
         "    delta = np.array([0.95,0.8,0.15])*pooled + np.array([0.08,0.2,0.15])*(block_mean-pooled) + np.array([0.03,0.1,0.05])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.08, 0.35, 0.3])",
         "    joint = joint*np.array([0.08,0.4,0.35])"),
        ("    weights = np.concatenate((np.array([0.15, 0.5]),0.35*w))",
         "    weights = np.concatenate((np.array([0.15,0.5]),0.35*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 037: explicitly authored numerical changes.
record(BRANCH, WEEK, 37,
    "Q三日3.557/3.526/3.483稳定，DA均差-0.453且近零，RT日均变号而四块均为小负值。RT归因11085元、Q/DA均0。Q整体0.90保留稳定修正，DA整体0.05、RT0.05，RT块从0.20收0.12；联合RT0.85、质量0.50，原预测增0.25。表达RT不确定性但避免原0.65情景质量过度支配稀疏历史。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.04,0.3,0.85]，原预测/校准中心/联合日情景总质量[0.25,0.25,0.5]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.85, 0.08, 0.04])*pooled + np.array([0.04, 0.1, 0.2])*(block_mean-pooled) + np.array([0.02, 0.15, 0.1])*(hour_mean-block_mean)",
         "    delta = np.array([0.9,0.05,0.05])*pooled + np.array([0.04,0.08,0.12])*(block_mean-pooled) + np.array([0.02,0.1,0.08])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.04, 0.4, 1.0])",
         "    joint = joint*np.array([0.04,0.3,0.85])"),
        ("    weights = np.concatenate((np.array([0.15, 0.2]),0.65*w))",
         "    weights = np.concatenate((np.array([0.25,0.25]),0.5*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 038: explicitly authored numerical changes.
record(BRANCH, WEEK, 38,
    "Q日均-0.528/-0.941/-1.112小且稳定；DA-17.068/4.084/6.819，RT1.346/-51.456/8.001的均值易受单日影响。DA归因53049.124、RT9065.454、Q=-4532.727。Q整体0.35小修正，DA整体0.05、块0.40，RT整体0.10、块0.25，联合DA/RT0.90/0.60。情景质量0.55、原预测0.18，抑制单日均值同时保留价格共同波动。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.02,0.9,0.6]，原预测/校准中心/联合日情景总质量[0.18,0.27,0.55]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.25, 0.15, 0.18])*pooled + np.array([0.03, 0.5, 0.18])*(block_mean-pooled) + np.array([0.01, 0.16, 0.06])*(hour_mean-block_mean)",
         "    delta = np.array([0.35,0.05,0.1])*pooled + np.array([0.03,0.4,0.25])*(block_mean-pooled) + np.array([0.01,0.14,0.08])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.02, 1.05, 0.4])",
         "    joint = joint*np.array([0.02,0.9,0.6])"),
        ("    weights = np.concatenate((np.array([0.12, 0.23]),0.65*w))",
         "    weights = np.concatenate((np.array([0.18,0.27]),0.55*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 039: explicitly authored numerical changes.
record(BRANCH, WEEK, 39,
    "DA日均-18.097/-11.003/-42.785均负，RT-8.232/-30.179/9.779变号，Q三日均小负。第3日利润-309806.754，DA/RT归因188594.331/119375.143。DA整体由0.60增0.85、联合0.55，RT整体从0.30收0.20、块0.25和联合0.85；中心0.40、情景0.50，加强较稳定DA校准而不把单日亏损当作可保证追回收益。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.05,0.55,0.85]，原预测/校准中心/联合日情景总质量[0.1,0.4,0.5]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.05, 0.6, 0.3])*pooled + np.array([0.03, 0.22, 0.35])*(block_mean-pooled) + np.array([0.01, 0.14, 0.12])*(hour_mean-block_mean)",
         "    delta = np.array([0.15,0.85,0.2])*pooled + np.array([0.04,0.2,0.25])*(block_mean-pooled) + np.array([0.01,0.12,0.1])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.04, 0.5, 0.95])",
         "    joint = joint*np.array([0.05,0.55,0.85])"),
        ("    weights = np.concatenate((np.array([0.1, 0.3]),0.6*w))",
         "    weights = np.concatenate((np.array([0.1,0.4]),0.5*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 040: explicitly authored numerical changes.
record(BRANCH, WEEK, 40,
    "Q日均-0.649/-1.410/-10.839、DA6.122/4.419/4.286各自同号，RT-6.169/-22.683/13.347变号且标准差137.865。仅DA归因1252.838，Q/RT为0。DA整体0.40，Q0.20以较小幅度利用负偏，RT整体0.05；联合RT0.45、情景质量0.20、原预测0.50，避免单凭首末块大误差放大风险。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.15,0.3,0.45]，原预测/校准中心/联合日情景总质量[0.5,0.3,0.2]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.05, 0.2, 0.08])*pooled + np.array([0.06, 0.12, 0.18])*(block_mean-pooled) + np.array([0.02, 0.08, 0.06])*(hour_mean-block_mean)",
         "    delta = np.array([0.2,0.4,0.05])*pooled + np.array([0.08,0.12,0.2])*(block_mean-pooled) + np.array([0.02,0.08,0.06])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.15, 0.35, 0.55])",
         "    joint = joint*np.array([0.15,0.3,0.45])"),
        ("    weights = np.concatenate((np.array([0.45, 0.25]),0.3*w))",
         "    weights = np.concatenate((np.array([0.5,0.3]),0.2*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 041: explicitly authored numerical changes.
record(BRANCH, WEEK, 41,
    "DA日均32.902/29.492/30.672、标准差4.899，正偏高度稳定；RT-47.133/-20.127/43.001变号、标准差218.653。DA/RT归因21012.269/33552.267。DA整体由0.75提高至0.95，RT整体降0.05、块0.25并联合1.00；中心0.35、情景0.55。Q均差-0.908且稳定，整体0.20轻微修正。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.02,0.25,1]，原预测/校准中心/联合日情景总质量[0.1,0.35,0.55]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.15, 0.75, 0.1])*pooled + np.array([0.02, 0.12, 0.2])*(block_mean-pooled) + np.array([0.01, 0.1, 0.1])*(hour_mean-block_mean)",
         "    delta = np.array([0.2,0.95,0.05])*pooled + np.array([0.02,0.1,0.25])*(block_mean-pooled) + np.array([0.01,0.08,0.1])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.02, 0.3, 1.05])",
         "    joint = joint*np.array([0.02,0.25,1])"),
        ("    weights = np.concatenate((np.array([0.12, 0.23]),0.65*w))",
         "    weights = np.concatenate((np.array([0.1,0.35]),0.55*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 042: explicitly authored numerical changes.
record(BRANCH, WEEK, 42,
    "Q日均-2.817/-4.186/-3.144持续负，DA3.198/-0.314/3.719不完全同号，RT均差8.987但标准差89.466。固定归因和当前敏感性全0且原提案曾执行，故选择幅度有限的调整。Q整体0.25，DA整体从0.50收0.35、RT0.10，联合DA/RT0.25/0.45、质量0.25，原预测0.45；不是将零归因解释为维度永久无效。上一提案已接受，且与此前实际执行源码一致；本次沿其数值结构作上述明确修改。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.07,0.25,0.45]，原预测/校准中心/联合日情景总质量[0.45,0.3,0.25]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.05, 0.5, 0.12])*pooled + np.array([0.05, 0.12, 0.2])*(block_mean-pooled) + np.array([0.02, 0.1, 0.06])*(hour_mean-block_mean)",
         "    delta = np.array([0.25,0.35,0.1])*pooled + np.array([0.05,0.1,0.18])*(block_mean-pooled) + np.array([0.02,0.08,0.06])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.07, 0.3, 0.55])",
         "    joint = joint*np.array([0.07,0.25,0.45])"),
        ("    weights = np.concatenate((np.array([0.4, 0.28]),0.32*w))",
         "    weights = np.concatenate((np.array([0.45,0.3]),0.25*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 043: explicitly authored numerical changes.
record(BRANCH, WEEK, 43,
    "Q三日3.999/3.744/2.890、DA4.697/1.629/3.534均正，RT-2.231/-28.445/-0.508均负但幅度不稳定。Q/DA/RT归因6650.352/7101.642/34476.057。整体校准设[0.85,0.75,0.25]，RT块0.25及联合0.85、情景质量0.50，更充分表达RT负方向及波动；中心0.30、原预测0.20。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.04,0.25,0.85]，原预测/校准中心/联合日情景总质量[0.2,0.3,0.5]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.75, 0.65, 0.18])*pooled + np.array([0.04, 0.12, 0.18])*(block_mean-pooled) + np.array([0.02, 0.1, 0.06])*(hour_mean-block_mean)",
         "    delta = np.array([0.85,0.75,0.25])*pooled + np.array([0.04,0.1,0.25])*(block_mean-pooled) + np.array([0.02,0.08,0.08])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.04, 0.3, 0.65])",
         "    joint = joint*np.array([0.04,0.25,0.85])"),
        ("    weights = np.concatenate((np.array([0.3, 0.32]),0.38*w))",
         "    weights = np.concatenate((np.array([0.2,0.3]),0.5*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 044: explicitly authored numerical changes.
record(BRANCH, WEEK, 44,
    "Q三日日均-4.545/-3.798/-3.309均负；DA-9.035/22.921/1.297、RT-26.443/15.578/5.737变号。RT首/末块66.733/-61.037，DA/RT归因46188.210/17966.575。Q整体0.50，DA0.10和RT0.05减小不稳定均值，RT块0.40保留时段异号，联合价格均0.90、质量0.55；中心0.30。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.07,0.9,0.9]，原预测/校准中心/联合日情景总质量[0.15,0.3,0.55]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.35, 0.2, 0.5])*pooled + np.array([0.06, 0.4, 0.3])*(block_mean-pooled) + np.array([0.02, 0.16, 0.1])*(hour_mean-block_mean)",
         "    delta = np.array([0.5,0.1,0.05])*pooled + np.array([0.06,0.3,0.4])*(block_mean-pooled) + np.array([0.02,0.14,0.1])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.07, 0.95, 1.0])",
         "    joint = joint*np.array([0.07,0.9,0.9])"),
        ("    weights = np.concatenate((np.array([0.1, 0.25]),0.65*w))",
         "    weights = np.concatenate((np.array([0.15,0.3]),0.55*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 045: explicitly authored numerical changes.
record(BRANCH, WEEK, 45,
    "Q日均约-4且标准差1.255；DA-120.043/-7.040/-64.870均负但跨度大，RT-56.106/39.454/-12.309变号。DA/RT归因42582.140/19347.306，Q=0。Q整体0.85，DA整体0.75且块0.40，RT整体由0.40降0.15、块0.30；联合DA/RT0.90/0.85、中心0.35、情景0.53，减少单个DA极端日对中心的支配。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.03,0.9,0.85]，原预测/校准中心/联合日情景总质量[0.12,0.35,0.53]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.8, 0.8, 0.4])*pooled + np.array([0.04, 0.45, 0.22])*(block_mean-pooled) + np.array([0.02, 0.16, 0.08])*(hour_mean-block_mean)",
         "    delta = np.array([0.85,0.75,0.15])*pooled + np.array([0.04,0.4,0.3])*(block_mean-pooled) + np.array([0.02,0.14,0.1])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.03, 1.0, 0.75])",
         "    joint = joint*np.array([0.03,0.9,0.85])"),
        ("    weights = np.concatenate((np.array([0.08, 0.32]),0.6*w))",
         "    weights = np.concatenate((np.array([0.12,0.35]),0.53*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 046: explicitly authored numerical changes.
record(BRANCH, WEEK, 46,
    "Q日均-15.748/-13.720/-12.551，DA3.520/2.382/5.349，RT14.703/47.045/25.635各自同号。Q归因-13598.181、RT13382.460、DA215.720，不能将Q负归因视为偏差方向相反。Q整体0.90、DA0.70，RT整体由0.15加强0.55、块0.35；联合RT0.85，中心0.40、情景0.45，更重稳定RT正偏。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.08,0.25,0.85]，原预测/校准中心/联合日情景总质量[0.15,0.4,0.45]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.95, 0.55, 0.15])*pooled + np.array([0.1, 0.12, 0.3])*(block_mean-pooled) + np.array([0.03, 0.1, 0.1])*(hour_mean-block_mean)",
         "    delta = np.array([0.9,0.7,0.55])*pooled + np.array([0.08,0.1,0.35])*(block_mean-pooled) + np.array([0.02,0.08,0.1])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.08, 0.3, 0.9])",
         "    joint = joint*np.array([0.08,0.25,0.85])"),
        ("    weights = np.concatenate((np.array([0.15, 0.3]),0.55*w))",
         "    weights = np.concatenate((np.array([0.15,0.4]),0.45*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 047: explicitly authored numerical changes.
record(BRANCH, WEEK, 47,
    "Q日均2.723/8.014/10.750持续正；DA均差-2.100，RT14.295/-65.976/63.816大幅变号、末块61.632。DA/RT归因1750.654/-1344.104且Q=0，暂缺强经济证据。Q整体0.35轻度修正，DA0.10、RT0.05；RT块从0.42收0.30、联合0.80和质量0.40，原预测0.30，减轻小样本波动牵引。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.2,0.35,0.8]，原预测/校准中心/联合日情景总质量[0.3,0.3,0.4]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.05, 0.3, 0.2])*pooled + np.array([0.1, 0.18, 0.42])*(block_mean-pooled) + np.array([0.03, 0.12, 0.12])*(hour_mean-block_mean)",
         "    delta = np.array([0.35,0.1,0.05])*pooled + np.array([0.12,0.14,0.3])*(block_mean-pooled) + np.array([0.03,0.1,0.1])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.2, 0.4, 1.0])",
         "    joint = joint*np.array([0.2,0.35,0.8])"),
        ("    weights = np.concatenate((np.array([0.15, 0.23]),0.62*w))",
         "    weights = np.concatenate((np.array([0.3,0.3]),0.4*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 048: explicitly authored numerical changes.
record(BRANCH, WEEK, 48,
    "Q均差-0.029接近零；DA日均2.793/1.673/4.747为正；RT-25.122/9.391/32.409变号，午后53.629、末块-47.376。RT归因37556.471高于DA1002.877。DA整体0.70增强稳定校准；RT整体0.10、块0.40和联合0.85，联合质量由0.35增0.50、中心0.30，重点表达时段相反的价格误差。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.02,0.25,0.85]，原预测/校准中心/联合日情景总质量[0.2,0.3,0.5]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.02, 0.4, 0.2])*pooled + np.array([0.02, 0.1, 0.25])*(block_mean-pooled) + np.array([0.01, 0.1, 0.07])*(hour_mean-block_mean)",
         "    delta = np.array([0.02,0.7,0.1])*pooled + np.array([0.02,0.1,0.4])*(block_mean-pooled) + np.array([0.01,0.08,0.1])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.02, 0.3, 0.65])",
         "    joint = joint*np.array([0.02,0.25,0.85])"),
        ("    weights = np.concatenate((np.array([0.4, 0.25]),0.35*w))",
         "    weights = np.concatenate((np.array([0.2,0.3]),0.5*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 049: explicitly authored numerical changes.
record(BRANCH, WEEK, 49,
    "DA日均9.376/8.956/7.926稳定，Q-3.822/-1.185/0.183变号，RT-4.075/-17.762/3.970也变号但午后块-26.178。固定归因全0，而当前敏感性Q/DA=-8269.102、RT16538.204。DA整体0.85保留正校准；RT整体0.25、块0.25、联合0.45以增强其结构表达，中心0.45、情景0.35。负敏感性不单独作为撤销DA校准理由。上一提案已接受，且与此前实际执行源码一致；本次沿其数值结构作上述明确修改。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.14,0.25,0.45]，原预测/校准中心/联合日情景总质量[0.2,0.45,0.35]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.02, 0.9, 0.2])*pooled + np.array([0.07, 0.12, 0.12])*(block_mean-pooled) + np.array([0.02, 0.12, 0.05])*(hour_mean-block_mean)",
         "    delta = np.array([0.02,0.85,0.25])*pooled + np.array([0.07,0.1,0.25])*(block_mean-pooled) + np.array([0.02,0.1,0.06])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.16, 0.3, 0.3])",
         "    joint = joint*np.array([0.14,0.25,0.45])"),
        ("    weights = np.concatenate((np.array([0.2, 0.5]),0.3*w))",
         "    weights = np.concatenate((np.array([0.2,0.45]),0.35*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

# Case 050: explicitly authored numerical changes.
record(BRANCH, WEEK, 50,
    "Q日均13.071/13.183/12.190稳定正偏；DA-24.514/24.967/-4.380变号，RT-37.587/-17.879/-8.238均负。历史第2日利润-167643.568，Q/DA/RT归因38150.983/141036.691/96054.575。维持Q整体0.98，DA整体由0.55降0.10、块0.40，RT整体增0.55、块0.40；联合价格0.95/0.95、中心0.32、情景0.58，兼顾Q和RT稳定方向与DA噪声。上一提案未接受，当前实际执行源码为固定点预测；本次仅沿用未执行提案的数值结构，依据本窗证据重设上述参数，不把原提案当作已实现策略。联合残差以0.65小时残差加0.35同日六小时块残差平滑，再按历史权重中心化，以保留同日跨变量联系并降低三天样本中的小时噪声；联合振幅[0.04,0.95,0.95]，原预测/校准中心/联合日情景总质量[0.1,0.32,0.58]。证据仅为本案2025-06-29至2025-07-01三天，误差方向为实际减预测。Q为在线交付出力代理；Q单位MW、DA/RT误差单位元/MWh，归因/利润单位元。归因是三日货币反事实，不等于可实现增益，当前敏感性只局部替换输入；负值不自动证明过度校准，零值也不证明无价值。不外推方法排名或保证利润。保持继承提案的截尾阈值、历史衰减、中心收缩和期望利润目标，所列三维系数顺序统一Q/DA/RT；公共投影和交易规则不改。",
    source_kind="previous_proposal.py",
    edits=[
        ("    delta = np.array([0.98, 0.55, 0.35])*pooled + np.array([0.05, 0.4, 0.35])*(block_mean-pooled) + np.array([0.02, 0.16, 0.12])*(hour_mean-block_mean)",
         "    delta = np.array([0.98,0.1,0.55])*pooled + np.array([0.05,0.4,0.4])*(block_mean-pooled) + np.array([0.02,0.14,0.1])*(hour_mean-block_mean)"),
        ("    joint = joint*np.array([0.04, 1.0, 1.0])",
         "    joint = joint*np.array([0.04,0.95,0.95])"),
        ("    weights = np.concatenate((np.array([0.08, 0.24]),0.68*w))",
         "    weights = np.concatenate((np.array([0.1,0.32]),0.58*w))"),
        ("    joint = 0.75*residual + 0.25*day_blocks",
         "    joint = 0.65*residual + 0.35*day_blocks"),
    ])

print("Submitted 50 explicit proposals for with_attribution week 52.")

