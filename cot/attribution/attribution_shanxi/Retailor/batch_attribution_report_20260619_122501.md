
============================================================
批量归因分析报告
============================================================

[各时段目标值汇总] (11 个时段)
  20240721: 目标值差异=-28,938.31, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20240722: 目标值差异=-20,455.21, 最敏感约束=negative_curve_penalty_trigger, 最差预测=forecast_load
  20240723: 目标值差异=+427.32, 最敏感约束=positive_curve_penalty_trigger, 最差预测=forecast_load
  20240724: 目标值差异=-18,060.41, 最敏感约束=positive_curve_penalty_trigger, 最差预测=forecast_load
  20240725: 目标值差异=-4,176.30, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load
  20240726: 目标值差异=-12,844.75, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load
  20240727: 目标值差异=-9,712.72, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load
  20240728: 目标值差异=-3,937.56, 最敏感约束=positive_curve_penalty_trigger, 最差预测=forecast_load
  20240729: 目标值差异=-13,000.58, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load
  20240730: 目标值差异=-13,665.68, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load
  20240731: 目标值差异=-6,333.47, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load

[跨时段优化模型归因]

============================================================
批量归因汇总
============================================================

[跨时段高频敏感约束] (11 个时段)

  positive_curve_penalty_trigger:
    出现频率: 6/11 (54.5%)
    平均敏感性: 0.485
    平均对偶变化: 23.82
    累计活跃集变化: 9 个时段

  deficit_penalty_trigger:
    出现频率: 5/11 (45.5%)
    平均敏感性: 0.525
    平均对偶变化: 52.24
    累计活跃集变化: 8 个时段

  excess_penalty_trigger:
    出现频率: 3/11 (27.3%)
    平均敏感性: 0.446
    平均对偶变化: 1.41
    累计活跃集变化: 7 个时段

[目标值差异统计]
  均值: -11881.61
  标准差: 8470.26
  最大值: +427.32
  最小值: -28938.31

[批量预测偏差汇总]
  forecast_load: 平均MAE=17.41, 平均RMSE=22.67, 平均MBE=-10.34, 正态比例=0.91, 厚尾比例=0.91, 最差等级=失效
  da_price: 平均MAE=11.07, 平均RMSE=13.96, 平均MBE=-4.89, 正态比例=1.00, 厚尾比例=0.73, 最差等级=失效
  lt_price: 平均MAE=1.35, 平均RMSE=1.45, 平均MBE=+1.18, 正态比例=1.00, 厚尾比例=1.00, 最差等级=可靠

[全时段汇总预测-真实统计分析]

[预测误差统计]
  da_price: MAE=11.07, 偏差=-4.89, MAPE=3.5%
  forecast_load: MAE=17.41, 偏差=-10.34, MAPE=9.2%
  lt_price: MAE=1.35, 偏差=+1.18, MAPE=0.6%

[预测-真实偏差统计分析]
  分析特征数: 3
  RMSE 最差特征: da_price (RMSE=27.71)
  非正态特征: ['da_price', 'forecast_load', 'lt_price']
  厚尾特征: ['da_price', 'forecast_load', 'lt_price']
  不可靠特征: ['da_price', 'forecast_load']
  展示前 3 / 3 个特征偏差报告

  [特征] da_price
    精度: MAE=11.07, RMSE=27.71, MAPE=3.47%, MBE=-4.89, R2=0.451
    分布: 标准差=27.28, 偏度=-2.31, 峰度=+23.16, Shapiro-Wilk检验 p=0.0000, 正态=False
    分位数: P5=-18.35, P50=-2.69, P95=8.72, 厚尾=True (极端比例=4.55%)
    时序: 序列相关=False, 趋势=改善 (-3.58)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=3.47%, 方向准确率=92.05%
    可用性: 不可靠 | 方向预测可靠性不足 | 建议: 结合其他信号综合判断，降低该信号权重

  [特征] forecast_load
    精度: MAE=17.41, RMSE=23.82, MAPE=9.20%, MBE=-10.34, R2=-1.226
    分布: 标准差=21.46, 偏度=-0.44, 峰度=+0.60, Shapiro-Wilk检验 p=0.0004, 正态=False
    分位数: P5=-48.26, P50=-5.19, P95=18.72, 厚尾=True (极端比例=9.47%)
    时序: 序列相关=False, 趋势=退化 (+2.26)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=9.20%, 方向准确率=73.86%
    可用性: 失效 | 方向性完全失效，参考意义为零 | 建议: 停用该信号，切换至基于规则的决策逻辑

  [特征] lt_price
    精度: MAE=1.35, RMSE=1.46, MAPE=0.57%, MBE=+1.18, R2=1.000
    分布: 标准差=0.86, 偏度=-1.13, 峰度=+1.22, Shapiro-Wilk检验 p=0.0000, 正态=False
    分位数: P5=-0.90, P50=1.34, P95=2.23, 厚尾=True (极端比例=25.00%)
    时序: 序列相关=True, 趋势=稳定 (+0.04)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=0.57%, 方向准确率=91.29%
    可用性: 可靠 | R²满足决策参考信号要求 | 建议: 可用于辅助决策判断

[批量汇总明细行]

  时段: 20240721
    objective_pred: -7271.01
    objective_true: -36209.3
    objective_diff: -28938.3
    objective_diff_pct: -398
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 2
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.7
    total_binding_change: 0
    worst_forecast_variable: da_price
    worst_forecast_mae: 71.44
    overall_diagnosis: da_price 系统性偏差最大（-27.67），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.7
    top1_binding_change: 0
    top1_dual_max_change: 199.623
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.626611
    top2_binding_change: 0
    top2_dual_max_change: 81.6529
    top3_constraint: segment_clear_ge_bid_minus_big_m
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 199.623

  时段: 20240722
    objective_pred: -38291.4
    objective_true: -58746.6
    objective_diff: -20455.2
    objective_diff_pct: -53.42
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: negative_curve_penalty_trigger
    top_sensitivity_score: 0.36
    total_binding_change: 1
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 18.77
    overall_diagnosis: forecast_load 系统性偏差最大（-9.62），是约束敏感性的主要触发因素
    top1_constraint: negative_curve_penalty_trigger
    top1_sensitivity: 0.36
    top1_binding_change: -1
    top1_dual_max_change: 0
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.351536
    top2_binding_change: 0
    top2_dual_max_change: 13.6724
    top3_constraint: deficit_penalty_trigger
    top3_sensitivity: 0.147737
    top3_binding_change: 0
    top3_dual_max_change: 15.2364

  时段: 20240723
    objective_pred: -100999
    objective_true: -100572
    objective_diff: 427.32
    objective_diff_pct: 0.42
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: positive_curve_penalty_trigger
    top_sensitivity_score: 0.402
    total_binding_change: 3
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 16.17
    overall_diagnosis: forecast_load 系统性偏差最大（-13.17），是约束敏感性的主要触发因素
    top1_constraint: positive_curve_penalty_trigger
    top1_sensitivity: 0.402329
    top1_binding_change: -1
    top1_dual_max_change: 10.5823
    top2_constraint: deficit_penalty_trigger
    top2_sensitivity: 0.398957
    top2_binding_change: 1
    top2_dual_max_change: 9.73923
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.364703
    top3_binding_change: -1
    top3_dual_max_change: 1.17581

  时段: 20240724
    objective_pred: -120485
    objective_true: -138545
    objective_diff: -18060.4
    objective_diff_pct: -14.99
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: positive_curve_penalty_trigger
    top_sensitivity_score: 0.21
    total_binding_change: 0
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 20.13
    overall_diagnosis: forecast_load 系统性偏差最大（-16.02），是约束敏感性的主要触发因素
    top1_constraint: positive_curve_penalty_trigger
    top1_sensitivity: 0.209986
    top1_binding_change: 0
    top1_dual_max_change: 12.7133
    top2_constraint: deficit_penalty_trigger
    top2_sensitivity: 0.199168
    top2_binding_change: 0
    top2_dual_max_change: 17.1665
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.164784
    top3_binding_change: 0
    top3_dual_max_change: 1.41259

  时段: 20240725
    objective_pred: -73161.2
    objective_true: -77337.5
    objective_diff: -4176.3
    objective_diff_pct: -5.71
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 3
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.54
    total_binding_change: 9
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 20.88
    overall_diagnosis: forecast_load 系统性偏差最大（-14.29），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.540392
    top1_binding_change: 3
    top1_dual_max_change: 15.0981
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.523181
    top2_binding_change: -3
    top2_dual_max_change: 10.7951
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.484798
    top3_binding_change: -3
    top3_dual_max_change: 1.19946

  时段: 20240726
    objective_pred: -42591.7
    objective_true: -55436.5
    objective_diff: -12844.8
    objective_diff_pct: -30.16
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.204
    total_binding_change: 0
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 19.35
    overall_diagnosis: forecast_load 系统性偏差最大（-13.75），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.203618
    top1_binding_change: 0
    top1_dual_max_change: 13.9894
    top2_constraint: negative_curve_penalty_trigger
    top2_sensitivity: 0.14766
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: positive_curve_penalty_trigger
    top3_sensitivity: 0.131572
    top3_binding_change: 0
    top3_dual_max_change: 14.3297

  时段: 20240727
    objective_pred: -56191.1
    objective_true: -65903.9
    objective_diff: -9712.72
    objective_diff_pct: -17.29
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 2
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.417
    total_binding_change: 3
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 23.8
    overall_diagnosis: forecast_load 系统性偏差最大（-14.84），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.416608
    top1_binding_change: 1
    top1_dual_max_change: 14.152
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.410174
    top2_binding_change: -1
    top2_dual_max_change: 12.5434
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.365575
    top3_binding_change: -1
    top3_dual_max_change: 1.39371

  时段: 20240728
    objective_pred: -72054.1
    objective_true: -75991.6
    objective_diff: -3937.56
    objective_diff_pct: -5.46
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 3
    top_sensitive_constraint: positive_curve_penalty_trigger
    top_sensitivity_score: 0.491
    total_binding_change: 6
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 16.19
    overall_diagnosis: forecast_load 系统性偏差最大（-7.56），是约束敏感性的主要触发因素
    top1_constraint: positive_curve_penalty_trigger
    top1_sensitivity: 0.491294
    top1_binding_change: -2
    top1_dual_max_change: 17.8234
    top2_constraint: deficit_penalty_trigger
    top2_sensitivity: 0.470934
    top2_binding_change: 2
    top2_dual_max_change: 12.7336
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.427922
    top3_binding_change: -2
    top3_dual_max_change: 1.98038

  时段: 20240729
    objective_pred: -80495.9
    objective_true: -93496.5
    objective_diff: -13000.6
    objective_diff_pct: -16.15
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.139
    total_binding_change: 0
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 21.45
    overall_diagnosis: forecast_load 系统性偏差最大（-9.05），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.139269
    top1_binding_change: 0
    top1_dual_max_change: 9.59989
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.137261
    top2_binding_change: 0
    top2_dual_max_change: 13.004
    top3_constraint: negative_curve_penalty_trigger
    top3_sensitivity: 0.10087
    top3_binding_change: 0
    top3_dual_max_change: 0

  时段: 20240730
    objective_pred: -109282
    objective_true: -122948
    objective_diff: -13665.7
    objective_diff_pct: -12.5
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.123
    total_binding_change: 0
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 16.58
    overall_diagnosis: forecast_load 系统性偏差最大（-8.80），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.123425
    top1_binding_change: 0
    top1_dual_max_change: 11.7935
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.117704
    top2_binding_change: 0
    top2_dual_max_change: 11.0283
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.0784922
    top3_binding_change: 0
    top3_dual_max_change: 1.22536

  时段: 20240731
    objective_pred: 8651.02
    objective_true: 2317.55
    objective_diff: -6333.47
    objective_diff_pct: -73.21
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 3
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.498
    total_binding_change: 6
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 17.38
    overall_diagnosis: forecast_load 系统性偏差最大（-7.04），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.498469
    top1_binding_change: -2
    top1_dual_max_change: 19.6173
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.458039
    top2_binding_change: 2
    top2_dual_max_change: 9.50962
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.424226
    top3_binding_change: 2
    top3_dual_max_change: 1.05662

[目标影响 Top 6 时段详细归因报告]

------------------------------------------------------------
时段 20240721 详细归因报告 (|目标值差异|=28,938.31)
------------------------------------------------------------

[目标值对比]
  预测场景: -7,271.01
  真实场景: -36,209.32
  差异: -28,938.31 (-398.0%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 0.700 | 优先级: 中
      对偶变化: 最大=199.62, 平均=54.79
      活跃集变化: +0 个时段
      预测场景新增紧约束时段: [6, 17]
      真实场景新增紧约束时段: [1, 16]
      诊断: 对偶乘子最大变化为 199.6，预测误差显著改变了该约束的边际价值

  [2] positive_curve_penalty_trigger
      敏感性评分: 0.627 | 优先级: 中
      对偶变化: 最大=81.65, 平均=14.78
      活跃集变化: +0 个时段
      预测场景新增紧约束时段: [1, 16]
      真实场景新增紧约束时段: [6, 17]
      诊断: 对偶乘子最大变化为 81.7，预测误差显著改变了该约束的边际价值

  [3] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=199.62, 平均=54.79
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 199.6，预测误差显著改变了该约束的边际价值

  [4] total_bid_quantity
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=199.62, 平均=56.43
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 199.6，预测误差显著改变了该约束的边际价值

  [5] total_clear_quantity
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=199.62, 平均=56.43
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 199.6，预测误差显著改变了该约束的边际价值

[决策变化归因]

  Q_bid_seg:
    最大变化: 76.27, 平均变化: 12.19
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 64.5%)

  Q_bid:
    最大变化: 152.54, 平均变化: 24.37
    主导约束: total_bid_quantity (贡献占比 21.9%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 76.27, 平均变化: 12.19
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 64.5%)

  Q_LT_clear:
    最大变化: 152.54, 平均变化: 24.37
    主导约束: total_bid_quantity (贡献占比 21.9%)

  Q_def:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_exc:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_dev_neg:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_dev_pos:
    最大变化: 103.67, 平均变化: 16.41
    主导约束: total_bid_quantity (贡献占比 21.9%)

[改进建议]
  展示前 7 / 7 条建议

  🟡 [中] deficit_penalty_trigger (敏感性=0.700)
    依据: 对偶乘子最大变化 199.6，平均变化 54.8，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-27.67，MAE=71.44
    -> [目标函数改进] 在目标函数中引入与 deficit_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -27.67）；在 deficit_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🟡 [中] positive_curve_penalty_trigger (敏感性=0.627)
    依据: 对偶乘子最大变化 81.7，平均变化 14.8，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-27.67，MAE=71.44
    -> [目标函数改进] 在目标函数中引入与 positive_curve_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -27.67）；在 positive_curve_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] segment_clear_ge_bid_minus_big_m (敏感性=0.400)
    依据: 对偶乘子最大变化 199.6，平均变化 54.8，预测误差显著改变了该约束的边际价值
    -> [目标函数改进] 在目标函数中引入与 segment_clear_ge_bid_minus_big_m 相关的鲁棒性惩罚项，降低对预测误差的敏感性

  🟢 [低] total_bid_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 199.6，平均变化 56.4，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-27.67，MAE=71.44
    -> [目标函数改进] 在目标函数中引入与 total_bid_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -27.67）；在 total_bid_quantity 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] total_clear_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 199.6，平均变化 56.4，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-27.67，MAE=71.44
    -> [目标函数改进] 在目标函数中引入与 total_clear_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -27.67）；在 total_clear_quantity 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] excess_penalty_trigger (敏感性=0.336)
    依据: 相关预测误差: da_price，偏差=-27.67，MAE=71.44
    -> [非对称约束] da_price 存在系统性低估（偏差 -27.67）；在 excess_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.300)

[总体诊断]
  da_price 系统性偏差最大（-27.67），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240722 详细归因报告 (|目标值差异|=20,455.21)
------------------------------------------------------------

[目标值对比]
  预测场景: -38,291.43
  真实场景: -58,746.64
  差异: -20,455.21 (-53.4%)

[约束敏感性排名 (Top 5)]

  [1] negative_curve_penalty_trigger
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: -1 个时段
      真实场景新增紧约束时段: [4]
      诊断: 真实场景比预测场景多 1 个时段处于紧约束状态

  [2] positive_curve_penalty_trigger
      敏感性评分: 0.352 | 优先级: 低
      对偶变化: 最大=13.67, 平均=2.45
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [3] deficit_penalty_trigger
      敏感性评分: 0.148 | 优先级: 低
      对偶变化: 最大=15.24, 平均=4.20
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [4] excess_penalty_trigger
      敏感性评分: 0.115 | 优先级: 低
      对偶变化: 最大=1.52, 平均=0.27
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.061 | 优先级: 低
      对偶变化: 最大=15.24, 平均=4.20
      活跃集变化: +0 个时段
      诊断: 敏感性较低

[决策变化归因]

  Q_bid_seg:
    最大变化: 28.18, 平均变化: 6.96
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 28.1%)

  Q_bid:
    最大变化: 56.36, 平均变化: 13.91
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 24.2%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: negative_curve_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: negative_curve_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 28.18, 平均变化: 6.96
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 28.1%)

  Q_LT_clear:
    最大变化: 56.36, 平均变化: 13.91
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 24.2%)

  Q_def:
    最大变化: 51.00, 平均变化: 2.12
    主导约束: deficit_penalty_trigger (贡献占比 28.6%)

  Q_exc:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: negative_curve_penalty_trigger (贡献占比 0.0%)

  Q_dev_neg:
    最大变化: 34.00, 平均变化: 1.42
    主导约束: deficit_penalty_trigger (贡献占比 28.6%)

  Q_dev_pos:
    最大变化: 20.29, 平均变化: 4.19
    主导约束: positive_curve_penalty_trigger (贡献占比 46.9%)

[改进建议]
  展示前 2 / 2 条建议

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [4]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 negative_curve_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] positive_curve_penalty_trigger (敏感性=0.352)
    依据: 相关预测误差: da_price，偏差=-5.07，MAE=5.92
    -> [非对称约束] da_price 存在系统性低估（偏差 -5.07）；在 positive_curve_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

[总体诊断]
  forecast_load 系统性偏差最大（-9.62），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240724 详细归因报告 (|目标值差异|=18,060.41)
------------------------------------------------------------

[目标值对比]
  预测场景: -120,484.65
  真实场景: -138,545.07
  差异: -18,060.41 (-15.0%)

[约束敏感性排名 (Top 5)]

  [1] positive_curve_penalty_trigger
      敏感性评分: 0.210 | 优先级: 低
      对偶变化: 最大=12.71, 平均=2.53
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [2] deficit_penalty_trigger
      敏感性评分: 0.199 | 优先级: 低
      对偶变化: 最大=17.17, 平均=2.29
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [3] excess_penalty_trigger
      敏感性评分: 0.165 | 优先级: 低
      对偶变化: 最大=1.41, 平均=0.28
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [4] negative_curve_penalty_trigger
      敏感性评分: 0.159 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.069 | 优先级: 低
      对偶变化: 最大=17.17, 平均=2.29
      活跃集变化: +0 个时段
      诊断: 敏感性较低

[决策变化归因]

  Q_bid_seg:
    最大变化: 33.78, 平均变化: 7.82
    主导约束: total_bid_quantity (贡献占比 22.7%)

  Q_bid:
    最大变化: 67.57, 平均变化: 15.64
    主导约束: positive_curve_penalty_trigger (贡献占比 29.8%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 33.78, 平均变化: 7.82
    主导约束: total_bid_quantity (贡献占比 22.7%)

  Q_LT_clear:
    最大变化: 67.57, 平均变化: 15.64
    主导约束: positive_curve_penalty_trigger (贡献占比 29.8%)

  Q_def:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  Q_exc:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  Q_dev_neg:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  Q_dev_pos:
    最大变化: 33.16, 平均变化: 6.52
    主导约束: positive_curve_penalty_trigger (贡献占比 56.1%)

[改进建议]
  展示前 0 / 0 条建议

[总体诊断]
  forecast_load 系统性偏差最大（-16.02），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240730 详细归因报告 (|目标值差异|=13,665.68)
------------------------------------------------------------

[目标值对比]
  预测场景: -109,282.29
  真实场景: -122,947.97
  差异: -13,665.68 (-12.5%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 0.123 | 优先级: 低
      对偶变化: 最大=11.79, 平均=2.41
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [2] positive_curve_penalty_trigger
      敏感性评分: 0.118 | 优先级: 低
      对偶变化: 最大=11.03, 平均=2.99
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [3] excess_penalty_trigger
      敏感性评分: 0.078 | 优先级: 低
      对偶变化: 最大=1.23, 平均=0.33
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [4] negative_curve_penalty_trigger
      敏感性评分: 0.076 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.047 | 优先级: 低
      对偶变化: 最大=11.79, 平均=2.41
      活跃集变化: +0 个时段
      诊断: 敏感性较低

[决策变化归因]

  Q_bid_seg:
    最大变化: 22.73, 平均变化: 6.15
    主导约束: total_bid_quantity (贡献占比 21.9%)

  Q_bid:
    最大变化: 45.46, 平均变化: 12.30
    主导约束: positive_curve_penalty_trigger (贡献占比 36.9%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 22.73, 平均变化: 6.15
    主导约束: total_bid_quantity (贡献占比 21.9%)

  Q_LT_clear:
    最大变化: 45.46, 平均变化: 12.30
    主导约束: positive_curve_penalty_trigger (贡献占比 36.9%)

  Q_def:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_exc:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_dev_neg:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_dev_pos:
    最大变化: 22.31, 平均变化: 4.98
    主导约束: positive_curve_penalty_trigger (贡献占比 54.8%)

[改进建议]
  展示前 0 / 0 条建议

[总体诊断]
  forecast_load 系统性偏差最大（-8.80），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240729 详细归因报告 (|目标值差异|=13,000.58)
------------------------------------------------------------

[目标值对比]
  预测场景: -80,495.89
  真实场景: -93,496.47
  差异: -13,000.58 (-16.1%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 0.139 | 优先级: 低
      对偶变化: 最大=9.60, 平均=1.57
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [2] positive_curve_penalty_trigger
      敏感性评分: 0.137 | 优先级: 低
      对偶变化: 最大=13.00, 平均=3.22
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [3] negative_curve_penalty_trigger
      敏感性评分: 0.101 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [4] excess_penalty_trigger
      敏感性评分: 0.091 | 优先级: 低
      对偶变化: 最大=1.44, 平均=0.36
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.038 | 优先级: 低
      对偶变化: 最大=9.60, 平均=1.57
      活跃集变化: +0 个时段
      诊断: 敏感性较低

[决策变化归因]

  Q_bid_seg:
    最大变化: 27.31, 平均变化: 9.27
    主导约束: total_bid_quantity (贡献占比 21.1%)

  Q_bid:
    最大变化: 54.61, 平均变化: 18.54
    主导约束: positive_curve_penalty_trigger (贡献占比 52.4%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 27.31, 平均变化: 9.27
    主导约束: total_bid_quantity (贡献占比 21.1%)

  Q_LT_clear:
    最大变化: 54.61, 平均变化: 18.54
    主导约束: positive_curve_penalty_trigger (贡献占比 52.4%)

  Q_def:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_exc:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_dev_neg:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_dev_pos:
    最大变化: 26.80, 平均变化: 8.23
    主导约束: positive_curve_penalty_trigger (贡献占比 64.2%)

[改进建议]
  展示前 0 / 0 条建议

[总体诊断]
  forecast_load 系统性偏差最大（-9.05），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240726 详细归因报告 (|目标值差异|=12,844.75)
------------------------------------------------------------

[目标值对比]
  预测场景: -42,591.71
  真实场景: -55,436.46
  差异: -12,844.75 (-30.2%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 0.204 | 优先级: 低
      对偶变化: 最大=13.99, 平均=3.01
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [2] negative_curve_penalty_trigger
      敏感性评分: 0.148 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [3] positive_curve_penalty_trigger
      敏感性评分: 0.132 | 优先级: 低
      对偶变化: 最大=14.33, 平均=2.94
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [4] excess_penalty_trigger
      敏感性评分: 0.081 | 优先级: 低
      对偶变化: 最大=1.59, 平均=0.33
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.056 | 优先级: 低
      对偶变化: 最大=13.99, 平均=3.01
      活跃集变化: +0 个时段
      诊断: 敏感性较低

[决策变化归因]

  Q_bid_seg:
    最大变化: 33.12, 平均变化: 6.78
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 27.7%)

  Q_bid:
    最大变化: 66.24, 平均变化: 13.57
    主导约束: positive_curve_penalty_trigger (贡献占比 30.9%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 33.12, 平均变化: 6.78
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 27.7%)

  Q_LT_clear:
    最大变化: 66.24, 平均变化: 13.57
    主导约束: positive_curve_penalty_trigger (贡献占比 30.9%)

  Q_def:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_exc:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_dev_neg:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_dev_pos:
    最大变化: 32.51, 平均变化: 5.27
    主导约束: positive_curve_penalty_trigger (贡献占比 60.1%)

[改进建议]
  展示前 0 / 0 条建议

[总体诊断]
  forecast_load 系统性偏差最大（-13.75），是约束敏感性的主要触发因素

[其余时段 Top 150 约束归因汇总]
  汇总自 5 个其余时段；按平均敏感性展示前 16 / 16 个约束。

  [1] deficit_penalty_trigger
    平均敏感性: 0.465 | 最大敏感性: 0.540 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,917.47
    平均变化: 对偶最大=14.268, 对偶平均=2.901, 活跃集=1.800, 松弛最大比=112394733.218, 松弛平均比=8174587.337
    优先级计数: 高=0, 中=4, 低=1
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [7]
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240727', '20240731', '20240725', '20240728', '20240723']

  [2] positive_curve_penalty_trigger
    平均敏感性: 0.457 | 最大敏感性: 0.523 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,917.47
    平均变化: 对偶最大=12.251, 对偶平均=2.229, 活跃集=1.800, 松弛最大比=9102830.677, 松弛平均比=747871.710
    优先级计数: 高=0, 中=5, 低=0
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240727', '20240731', '20240725', '20240728', '20240723']

  [3] excess_penalty_trigger
    平均敏感性: 0.413 | 最大敏感性: 0.485 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,917.47
    平均变化: 对偶最大=1.361, 对偶平均=0.248, 活跃集=1.800, 松弛最大比=28400830.018, 松弛平均比=2333359.484
    优先级计数: 高=0, 中=3, 低=2
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240727', '20240731', '20240725', '20240728', '20240723']

  [4] negative_curve_penalty_trigger
    平均敏感性: 0.295 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,917.47
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=6.646, 松弛平均比=0.602
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240727', '20240731', '20240725', '20240728', '20240723']

  [5] total_bid_quantity
    平均敏感性: 0.057 | 最大敏感性: 0.078 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,917.47
    平均变化: 对偶最大=14.274, 对偶平均=3.149, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240727', '20240731', '20240725', '20240728', '20240723']

  [6] total_clear_quantity
    平均敏感性: 0.057 | 最大敏感性: 0.078 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,917.47
    平均变化: 对偶最大=14.274, 对偶平均=3.149, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240727', '20240731', '20240725', '20240728', '20240723']

  [7] segment_clear_ge_bid_minus_big_m
    平均敏感性: 0.057 | 最大敏感性: 0.078 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,917.47
    平均变化: 对偶最大=14.268, 对偶平均=2.901, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240727', '20240731', '20240725', '20240728', '20240723']

  [8] bid_upper_bound
    平均敏感性: 0.027 | 最大敏感性: 0.038 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,917.47
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.090, 松弛平均比=0.013
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240727', '20240731', '20240725', '20240728', '20240723']

  [9] segment_clear_le_binary_bound
    平均敏感性: 0.013 | 最大敏感性: 0.018 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,917.47
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.044, 松弛平均比=0.006
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240727', '20240731', '20240725', '20240728', '20240723']

  [10] segment_clear_le_bid
    平均敏感性: 0.005 | 最大敏感性: 0.008 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,917.47
    平均变化: 对偶最大=1.361, 对偶平均=0.248, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240727', '20240731', '20240725', '20240728', '20240723']

  [11] price_clearing_if_cleared
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,917.47
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.001, 松弛平均比=0.001
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240727', '20240731', '20240725', '20240728', '20240723']

  [12] price_clearing_if_not_cleared
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,917.47
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.001, 松弛平均比=0.001
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240727', '20240731', '20240725', '20240728', '20240723']

  [13] bid_at_price_cap
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,917.47
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240727', '20240731', '20240725', '20240728', '20240723']

  [14] bid_price_lower_bound
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,917.47
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240727', '20240731', '20240725', '20240728', '20240723']

  [15] bid_price_upper_bound
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,917.47
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240727', '20240731', '20240725', '20240728', '20240723']

  [16] equal_bid_quantity_segments
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,917.47
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240727', '20240731', '20240725', '20240728', '20240723']

============================================================
