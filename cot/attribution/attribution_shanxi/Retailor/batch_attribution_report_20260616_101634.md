
============================================================
批量归因分析报告
============================================================

[各时段目标值汇总] (13 个时段)
  20250510: 目标值差异=+7,585.11, 最敏感约束=excess_penalty_trigger, 最差预测=forecast_load
  20250511: 目标值差异=+12,879.06, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load
  20250512: 目标值差异=-3,147.11, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load
  20250513: 目标值差异=+3,231.32, 最敏感约束=positive_curve_penalty_trigger, 最差预测=forecast_load
  20250514: 目标值差异=-71,843.74, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load
  20250515: 目标值差异=+18,792.23, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load
  20250516: 目标值差异=+14,921.47, 最敏感约束=excess_penalty_trigger, 最差预测=forecast_load
  20250517: 目标值差异=+19,277.55, 最敏感约束=positive_curve_penalty_trigger, 最差预测=forecast_load
  20250518: 目标值差异=+17,143.04, 最敏感约束=positive_curve_penalty_trigger, 最差预测=forecast_load
  20250519: 目标值差异=-49,983.84, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load
  20250520: 目标值差异=+2,389.57, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load
  20250521: 目标值差异=+10,139.90, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load
  20250522: 目标值差异=+3,936.45, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load

[跨时段优化模型归因]

============================================================
批量归因汇总
============================================================

[跨时段高频敏感约束] (13 个时段)

  deficit_penalty_trigger:
    出现频率: 4/13 (30.8%)
    平均敏感性: 0.419
    平均对偶变化: 10.90
    累计活跃集变化: 5 个时段

  positive_curve_penalty_trigger:
    出现频率: 1/13 (7.7%)
    平均敏感性: 0.446
    平均对偶变化: 6.52
    累计活跃集变化: 2 个时段

  excess_penalty_trigger:
    出现频率: 1/13 (7.7%)
    平均敏感性: 0.423
    平均对偶变化: 0.72
    累计活跃集变化: 2 个时段

[目标值差异统计]
  均值: -1129.15
  标准差: 27767.50
  最大值: +19277.55
  最小值: -71843.74

[批量预测偏差汇总]
  forecast_load: 平均MAE=21.96, 平均RMSE=26.91, 平均MBE=-8.54, 正态比例=1.00, 厚尾比例=0.31, 最差等级=失效
  da_price: 平均MAE=4.32, 平均RMSE=5.28, 平均MBE=+3.70, 正态比例=1.00, 厚尾比例=1.00, 最差等级=可靠
  lt_price: 平均MAE=1.16, 平均RMSE=1.45, 平均MBE=+0.82, 正态比例=0.92, 厚尾比例=0.92, 最差等级=可靠

[全时段汇总预测-真实统计分析]

[预测误差统计]
  da_price: MAE=4.32, 偏差=+3.70, MAPE=4826097.0%
  forecast_load: MAE=21.96, 偏差=-8.54, MAPE=11.9%
  lt_price: MAE=1.16, 偏差=+0.82, MAPE=0.6%

[预测-真实偏差统计分析]
  分析特征数: 3
  RMSE 最差特征: forecast_load (RMSE=27.27)
  厚尾特征: ['da_price', 'forecast_load', 'lt_price']
  不可靠特征: ['forecast_load']
  展示前 3 / 3 个特征偏差报告

  [特征] forecast_load
    精度: MAE=21.96, RMSE=27.27, MAPE=11.90%, MBE=-8.54, R2=-1.436
    分布: 标准差=25.90, 偏度=-0.15, 峰度=-0.01, Shapiro-Wilk检验 p=0.5854, 正态=True
    分位数: P5=-50.37, P50=-8.40, P95=31.93, 厚尾=True (极端比例=5.45%)
    时序: 序列相关=False, 趋势=稳定 (-1.35)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=11.90%, 方向准确率=71.15%
    可用性: 失效 | 方向性完全失效，参考意义为零 | 建议: 停用该信号，切换至基于规则的决策逻辑

  [特征] da_price
    精度: MAE=4.32, RMSE=5.30, MAPE=7.13%, MBE=+3.70, R2=1.000
    分布: 标准差=3.79, 偏度=+0.14, 峰度=-0.27, Shapiro-Wilk检验 p=0.5584, 正态=True
    分位数: P5=-2.46, P50=3.77, P95=10.55, 厚尾=True (极端比例=16.35%)
    时序: 序列相关=False, 趋势=退化 (+30813929486.81)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=48260900648.00%, 方向准确率=95.83%
    可用性: 可靠 | R²满足决策参考信号要求 | 建议: 可用于辅助决策判断

  [特征] lt_price
    精度: MAE=1.16, RMSE=1.46, MAPE=0.55%, MBE=+0.82, R2=1.000
    分布: 标准差=1.21, 偏度=-0.07, 峰度=+0.14, Shapiro-Wilk检验 p=0.3258, 正态=True
    分位数: P5=-1.08, P50=0.77, P95=2.67, 厚尾=True (极端比例=11.86%)
    时序: 序列相关=False, 趋势=稳定 (+0.05)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=0.55%, 方向准确率=100.00%
    可用性: 可靠 | R²满足决策参考信号要求 | 建议: 可用于辅助决策判断

[批量汇总明细行]

  时段: 20250510
    objective_pred: 98285.4
    objective_true: 105870
    objective_diff: 7585.11
    objective_diff_pct: 7.72
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: excess_penalty_trigger
    top_sensitivity_score: 0.161
    total_binding_change: 0
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 21.23
    overall_diagnosis: da_price 系统性偏差最大（+4.08），是约束敏感性的主要触发因素
    top1_constraint: excess_penalty_trigger
    top1_sensitivity: 0.160734
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.160734
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: negative_curve_penalty_trigger
    top3_sensitivity: 0.160734
    top3_binding_change: 0
    top3_dual_max_change: 0

  时段: 20250511
    objective_pred: 116096
    objective_true: 128975
    objective_diff: 12879.1
    objective_diff_pct: 11.09
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.412
    total_binding_change: 3
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 19.39
    overall_diagnosis: forecast_load 系统性偏差最大（-9.91），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.412258
    top1_binding_change: -1
    top1_dual_max_change: 13.0645
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.397427
    top2_binding_change: 1
    top2_dual_max_change: 9.35671
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.364159
    top3_binding_change: 1
    top3_dual_max_change: 1.03963

  时段: 20250512
    objective_pred: -74400.3
    objective_true: -77547.4
    objective_diff: -3147.11
    objective_diff_pct: -4.23
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 3
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.458
    total_binding_change: 6
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 28.4
    overall_diagnosis: forecast_load 系统性偏差最大（-13.17），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.45768
    top1_binding_change: -2
    top1_dual_max_change: 9.4201
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.446063
    top2_binding_change: 2
    top2_dual_max_change: 6.51583
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.422896
    top3_binding_change: 2
    top3_dual_max_change: 0.723981

  时段: 20250513
    objective_pred: 3787.95
    objective_true: 7019.28
    objective_diff: 3231.32
    objective_diff_pct: 85.31
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: positive_curve_penalty_trigger
    top_sensitivity_score: 0.189
    total_binding_change: 0
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 23.85
    overall_diagnosis: forecast_load 系统性偏差最大（-8.07），是约束敏感性的主要触发因素
    top1_constraint: positive_curve_penalty_trigger
    top1_sensitivity: 0.189392
    top1_binding_change: 0
    top1_dual_max_change: 8.10071
    top2_constraint: excess_penalty_trigger
    top2_sensitivity: 0.160589
    top2_binding_change: 0
    top2_dual_max_change: 0.900079
    top3_constraint: deficit_penalty_trigger
    top3_sensitivity: 0.159697
    top3_binding_change: 0
    top3_dual_max_change: 12.742

  时段: 20250514
    objective_pred: -650572
    objective_true: -722416
    objective_diff: -71843.7
    objective_diff_pct: -11.04
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.145
    total_binding_change: 0
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 19.83
    overall_diagnosis: forecast_load 系统性偏差最大（-10.21），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.145446
    top1_binding_change: 0
    top1_dual_max_change: 9.8301
    top2_constraint: negative_curve_penalty_trigger
    top2_sensitivity: 0.106126
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: positive_curve_penalty_trigger
    top3_sensitivity: 0.0921568
    top3_binding_change: 0
    top3_dual_max_change: 5.10505

  时段: 20250515
    objective_pred: 108839
    objective_true: 127631
    objective_diff: 18792.2
    objective_diff_pct: 17.27
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.401
    total_binding_change: 3
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 27.5
    overall_diagnosis: forecast_load 系统性偏差最大（-14.01），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.400897
    top1_binding_change: -1
    top1_dual_max_change: 10.2243
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.389059
    top2_binding_change: 1
    top2_dual_max_change: 7.26479
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.363229
    top3_binding_change: 1
    top3_dual_max_change: 0.807199

  时段: 20250516
    objective_pred: 199018
    objective_true: 213940
    objective_diff: 14921.5
    objective_diff_pct: 7.5
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: excess_penalty_trigger
    top_sensitivity_score: 0.102
    total_binding_change: 0
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 20.43
    overall_diagnosis: forecast_load 系统性偏差最大（-11.06），是约束敏感性的主要触发因素
    top1_constraint: excess_penalty_trigger
    top1_sensitivity: 0.101714
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.101714
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: negative_curve_penalty_trigger
    top3_sensitivity: 0.101714
    top3_binding_change: 0
    top3_dual_max_change: 0

  时段: 20250517
    objective_pred: -304104
    objective_true: -284827
    objective_diff: 19277.5
    objective_diff_pct: 6.34
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: positive_curve_penalty_trigger
    top_sensitivity_score: 0.161
    total_binding_change: 0
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 20.69
    overall_diagnosis: forecast_load 系统性偏差最大（-5.32），是约束敏感性的主要触发因素
    top1_constraint: positive_curve_penalty_trigger
    top1_sensitivity: 0.161011
    top1_binding_change: 0
    top1_dual_max_change: 5.36484
    top2_constraint: excess_penalty_trigger
    top2_sensitivity: 0.141936
    top2_binding_change: 0
    top2_dual_max_change: 0.596093
    top3_constraint: negative_curve_penalty_trigger
    top3_sensitivity: 0.139551
    top3_binding_change: 0
    top3_dual_max_change: 0

  时段: 20250518
    objective_pred: 135200
    objective_true: 152343
    objective_diff: 17143
    objective_diff_pct: 12.68
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: positive_curve_penalty_trigger
    top_sensitivity_score: 0.209
    total_binding_change: 0
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 19.69
    overall_diagnosis: forecast_load 系统性偏差最大（-11.31），是约束敏感性的主要触发因素
    top1_constraint: positive_curve_penalty_trigger
    top1_sensitivity: 0.208779
    top1_binding_change: 0
    top1_dual_max_change: 6.98302
    top2_constraint: excess_penalty_trigger
    top2_sensitivity: 0.18395
    top2_binding_change: 0
    top2_dual_max_change: 0.775891
    top3_constraint: negative_curve_penalty_trigger
    top3_sensitivity: 0.180847
    top3_binding_change: 0
    top3_dual_max_change: 0

  时段: 20250519
    objective_pred: -433153
    objective_true: -483136
    objective_diff: -49983.8
    objective_diff_pct: -11.54
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.163
    total_binding_change: 0
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 18
    overall_diagnosis: forecast_load 系统性偏差最大（-9.36），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.162529
    top1_binding_change: 0
    top1_dual_max_change: 8.10456
    top2_constraint: negative_curve_penalty_trigger
    top2_sensitivity: 0.13011
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: positive_curve_penalty_trigger
    top3_sensitivity: 0.0882061
    top3_binding_change: 0
    top3_dual_max_change: 7.54679

  时段: 20250520
    objective_pred: 86047.3
    objective_true: 88436.9
    objective_diff: 2389.57
    objective_diff_pct: 2.78
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.4
    total_binding_change: 3
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 16.76
    overall_diagnosis: da_price 系统性偏差最大（+2.66），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.4
    top1_binding_change: -1
    top1_dual_max_change: 10
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.361735
    top2_binding_change: 1
    top2_dual_max_change: 0.433646
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.360193
    top3_binding_change: 1
    top3_dual_max_change: 0.0481829

  时段: 20250521
    objective_pred: 129012
    objective_true: 139152
    objective_diff: 10139.9
    objective_diff_pct: 7.86
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.404
    total_binding_change: 3
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 21.8
    overall_diagnosis: da_price 系统性偏差最大（+3.47），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.403574
    top1_binding_change: -1
    top1_dual_max_change: 10.8934
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.380608
    top2_binding_change: 1
    top2_dual_max_change: 5.15212
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.36229
    top3_binding_change: 1
    top3_dual_max_change: 0.572458

  时段: 20250522
    objective_pred: 34893.5
    objective_true: 38829.9
    objective_diff: 3936.45
    objective_diff_pct: 11.28
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.199
    total_binding_change: 0
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 27.93
    overall_diagnosis: forecast_load 系统性偏差最大（-9.84），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.198842
    top1_binding_change: 0
    top1_dual_max_change: 10.3356
    top2_constraint: negative_curve_penalty_trigger
    top2_sensitivity: 0.1575
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: positive_curve_penalty_trigger
    top3_sensitivity: 0.155781
    top3_binding_change: 0
    top3_dual_max_change: 5.27498

[目标影响 Top 6 时段详细归因报告]

------------------------------------------------------------
时段 20250514 详细归因报告 (|目标值差异|=71,843.74)
------------------------------------------------------------

[目标值对比]
  预测场景: -650,572.50
  真实场景: -722,416.24
  差异: -71,843.74 (-11.0%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 0.145 | 优先级: 低
      对偶变化: 最大=9.83, 平均=2.71
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [2] negative_curve_penalty_trigger
      敏感性评分: 0.106 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [3] positive_curve_penalty_trigger
      敏感性评分: 0.092 | 优先级: 低
      对偶变化: 最大=5.11, 平均=0.79
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [4] excess_penalty_trigger
      敏感性评分: 0.074 | 优先级: 低
      对偶变化: 最大=0.57, 平均=0.09
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.039 | 优先级: 低
      对偶变化: 最大=9.83, 平均=2.71
      活跃集变化: +0 个时段
      诊断: 敏感性较低

[决策变化归因]

  Q_bid_seg:
    最大变化: 30.98, 平均变化: 6.08
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 34.0%)

  Q_bid:
    最大变化: 61.95, 平均变化: 12.16
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 48.3%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 30.98, 平均变化: 6.08
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 34.0%)

  Q_LT_clear:
    最大变化: 61.95, 平均变化: 12.16
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 48.3%)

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
    最大变化: 30.40, 平均变化: 4.22
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 62.4%)

[改进建议]
  展示前 0 / 0 条建议

[总体诊断]
  forecast_load 系统性偏差最大（-10.21），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20250519 详细归因报告 (|目标值差异|=49,983.84)
------------------------------------------------------------

[目标值对比]
  预测场景: -433,152.51
  真实场景: -483,136.35
  差异: -49,983.84 (-11.5%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 0.163 | 优先级: 低
      对偶变化: 最大=8.10, 平均=2.56
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [2] negative_curve_penalty_trigger
      敏感性评分: 0.130 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [3] positive_curve_penalty_trigger
      敏感性评分: 0.088 | 优先级: 低
      对偶变化: 最大=7.55, 平均=0.73
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [4] excess_penalty_trigger
      敏感性评分: 0.061 | 优先级: 低
      对偶变化: 最大=0.84, 平均=0.08
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.032 | 优先级: 低
      对偶变化: 最大=8.10, 平均=2.56
      活跃集变化: +0 个时段
      诊断: 敏感性较低

[决策变化归因]

  Q_bid_seg:
    最大变化: 34.55, 平均变化: 5.23
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 33.6%)

  Q_bid:
    最大变化: 69.11, 平均变化: 10.46
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 41.6%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 34.55, 平均变化: 5.23
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 33.6%)

  Q_LT_clear:
    最大变化: 69.11, 平均变化: 10.46
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 41.6%)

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
    最大变化: 33.91, 平均变化: 3.44
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 53.0%)

[改进建议]
  展示前 0 / 0 条建议

[总体诊断]
  forecast_load 系统性偏差最大（-9.36），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20250517 详细归因报告 (|目标值差异|=19,277.55)
------------------------------------------------------------

[目标值对比]
  预测场景: -304,104.29
  真实场景: -284,826.74
  差异: +19,277.55 (+6.3%)

[约束敏感性排名 (Top 5)]

  [1] positive_curve_penalty_trigger
      敏感性评分: 0.161 | 优先级: 低
      对偶变化: 最大=5.36, 平均=0.69
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [2] excess_penalty_trigger
      敏感性评分: 0.142 | 优先级: 低
      对偶变化: 最大=0.60, 平均=0.08
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [3] negative_curve_penalty_trigger
      敏感性评分: 0.140 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [4] deficit_penalty_trigger
      敏感性评分: 0.113 | 优先级: 低
      对偶变化: 最大=12.91, 平均=3.45
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.052 | 优先级: 低
      对偶变化: 最大=12.91, 平均=3.45
      活跃集变化: +0 个时段
      诊断: 敏感性较低

[决策变化归因]

  Q_bid_seg:
    最大变化: 28.38, 平均变化: 5.87
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 38.0%)

  Q_bid:
    最大变化: 56.76, 平均变化: 11.74
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 33.7%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 28.38, 平均变化: 5.87
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 38.0%)

  Q_LT_clear:
    最大变化: 56.76, 平均变化: 11.74
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 33.7%)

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
    最大变化: 27.85, 平均变化: 3.76
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 43.9%)

[改进建议]
  展示前 0 / 0 条建议

[总体诊断]
  forecast_load 系统性偏差最大（-5.32），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20250515 详细归因报告 (|目标值差异|=18,792.23)
------------------------------------------------------------

[目标值对比]
  预测场景: 108,839.24
  真实场景: 127,631.47
  差异: +18,792.23 (+17.3%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 0.401 | 优先级: 中
      对偶变化: 最大=10.22, 平均=3.38
      活跃集变化: -1 个时段
      真实场景新增紧约束时段: [0]
      诊断: 真实场景比预测场景多 1 个时段处于紧约束状态

  [2] positive_curve_penalty_trigger
      敏感性评分: 0.389 | 优先级: 低
      对偶变化: 最大=7.26, 平均=0.95
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]

  [3] excess_penalty_trigger
      敏感性评分: 0.363 | 优先级: 低
      对偶变化: 最大=0.81, 平均=0.11
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]

  [4] negative_curve_penalty_trigger
      敏感性评分: 0.259 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.041 | 优先级: 低
      对偶变化: 最大=10.22, 平均=3.38
      活跃集变化: +0 个时段
      诊断: 敏感性较低

[决策变化归因]

  Q_bid_seg:
    最大变化: 60.81, 平均变化: 8.25
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 24.5%)

  Q_bid:
    最大变化: 121.61, 平均变化: 16.50
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 23.2%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 60.81, 平均变化: 8.25
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 24.5%)

  Q_LT_clear:
    最大变化: 121.61, 平均变化: 16.50
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 23.2%)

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
    最大变化: 89.24, 平均变化: 6.16
    主导约束: total_bid_quantity (贡献占比 22.4%)

[改进建议]
  展示前 3 / 3 条建议

  🟡 [中] deficit_penalty_trigger (敏感性=0.401)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    依据: 相关预测误差: da_price，偏差=+4.67，MAE=4.83
    -> [收紧约束] 在 deficit_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [非对称约束] da_price 存在系统性高估（偏差 +4.67）；在 deficit_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] positive_curve_penalty_trigger (敏感性=0.389)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 positive_curve_penalty_trigger 的边界，为预测误差留出缓冲空间

  🟢 [低] excess_penalty_trigger (敏感性=0.363)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 excess_penalty_trigger 的边界，为预测误差留出缓冲空间

[总体诊断]
  forecast_load 系统性偏差最大（-14.01），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20250518 详细归因报告 (|目标值差异|=17,143.04)
------------------------------------------------------------

[目标值对比]
  预测场景: 135,199.83
  真实场景: 152,342.87
  差异: +17,143.04 (+12.7%)

[约束敏感性排名 (Top 5)]

  [1] positive_curve_penalty_trigger
      敏感性评分: 0.209 | 优先级: 低
      对偶变化: 最大=6.98, 平均=0.74
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [2] excess_penalty_trigger
      敏感性评分: 0.184 | 优先级: 低
      对偶变化: 最大=0.78, 平均=0.08
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [3] negative_curve_penalty_trigger
      敏感性评分: 0.181 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [4] deficit_penalty_trigger
      敏感性评分: 0.129 | 优先级: 低
      对偶变化: 最大=8.61, 平均=2.95
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.034 | 优先级: 低
      对偶变化: 最大=8.61, 平均=2.95
      活跃集变化: +0 个时段
      诊断: 敏感性较低

[决策变化归因]

  Q_bid_seg:
    最大变化: 23.62, 平均变化: 4.85
    主导约束: total_bid_quantity (贡献占比 22.8%)

  Q_bid:
    最大变化: 47.24, 平均变化: 9.69
    主导约束: total_bid_quantity (贡献占比 22.8%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 23.62, 平均变化: 4.85
    主导约束: total_bid_quantity (贡献占比 22.8%)

  Q_LT_clear:
    最大变化: 47.24, 平均变化: 9.69
    主导约束: total_bid_quantity (贡献占比 22.8%)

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
    最大变化: 23.18, 平均变化: 2.57
    主导约束: positive_curve_penalty_trigger (贡献占比 63.6%)

[改进建议]
  展示前 0 / 0 条建议

[总体诊断]
  forecast_load 系统性偏差最大（-11.31），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20250516 详细归因报告 (|目标值差异|=14,921.47)
------------------------------------------------------------

[目标值对比]
  预测场景: 199,018.35
  真实场景: 213,939.82
  差异: +14,921.47 (+7.5%)

[约束敏感性排名 (Top 5)]

  [1] excess_penalty_trigger
      敏感性评分: 0.102 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [2] positive_curve_penalty_trigger
      敏感性评分: 0.102 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [3] negative_curve_penalty_trigger
      敏感性评分: 0.102 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [4] deficit_penalty_trigger
      敏感性评分: 0.036 | 优先级: 低
      对偶变化: 最大=9.09, 平均=4.13
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.036 | 优先级: 低
      对偶变化: 最大=9.09, 平均=4.13
      活跃集变化: +0 个时段
      诊断: 敏感性较低

[决策变化归因]

  Q_bid_seg:
    最大变化: 7.18, 平均变化: 3.06
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 43.7%)

  Q_bid:
    最大变化: 14.37, 平均变化: 6.13
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 25.9%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: excess_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: excess_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 7.18, 平均变化: 3.06
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 43.7%)

  Q_LT_clear:
    最大变化: 14.37, 平均变化: 6.13
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 25.9%)

  Q_def:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: excess_penalty_trigger (贡献占比 0.0%)

  Q_exc:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: excess_penalty_trigger (贡献占比 0.0%)

  Q_dev_neg:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: excess_penalty_trigger (贡献占比 0.0%)

  Q_dev_pos:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: excess_penalty_trigger (贡献占比 0.0%)

[改进建议]
  展示前 0 / 0 条建议

[总体诊断]
  forecast_load 系统性偏差最大（-11.06），是约束敏感性的主要触发因素

[其余时段 Top 150 约束归因汇总]
  汇总自 7 个其余时段；按平均敏感性展示前 16 / 16 个约束。

  [1] positive_curve_penalty_trigger
    平均敏感性: 0.299 | 最大敏感性: 0.446 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 6,186.93
    平均变化: 对偶最大=4.976, 对偶平均=0.582, 活跃集=0.714, 松弛最大比=25819205.429, 松弛平均比=1334981.999
    优先级计数: 高=0, 中=1, 低=6
    代表性诊断: 敏感性较低
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20250511', '20250521', '20250510', '20250522', '20250513']

  [2] deficit_penalty_trigger
    平均敏感性: 0.296 | 最大敏感性: 0.458 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 6,186.93
    平均变化: 对偶最大=10.982, 对偶平均=3.198, 活跃集=0.714, 松弛最大比=0.698, 松弛平均比=0.053
    优先级计数: 高=0, 中=3, 低=4
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20250511', '20250521', '20250510', '20250522', '20250513']

  [3] excess_penalty_trigger
    平均敏感性: 0.281 | 最大敏感性: 0.423 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 6,186.93
    平均变化: 对偶最大=0.553, 对偶平均=0.065, 活跃集=0.714, 松弛最大比=80555920.483, 松弛平均比=4165143.587
    优先级计数: 高=0, 中=1, 低=6
    代表性诊断: 敏感性较低
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20250511', '20250521', '20250510', '20250522', '20250513']

  [4] negative_curve_penalty_trigger
    平均敏感性: 0.220 | 最大敏感性: 0.272 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 6,186.93
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.733, 松弛平均比=0.167
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250511', '20250521', '20250510', '20250522', '20250513']

  [5] total_bid_quantity
    平均敏感性: 0.044 | 最大敏感性: 0.052 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 6,186.93
    平均变化: 对偶最大=10.988, 对偶平均=3.262, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250511', '20250521', '20250510', '20250522', '20250513']

  [6] total_clear_quantity
    平均敏感性: 0.044 | 最大敏感性: 0.052 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 6,186.93
    平均变化: 对偶最大=10.988, 对偶平均=3.262, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250511', '20250521', '20250510', '20250522', '20250513']

  [7] segment_clear_ge_bid_minus_big_m
    平均敏感性: 0.044 | 最大敏感性: 0.052 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 6,186.93
    平均变化: 对偶最大=10.982, 对偶平均=3.198, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250511', '20250521', '20250510', '20250522', '20250513']

  [8] bid_upper_bound
    平均敏感性: 0.019 | 最大敏感性: 0.035 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 6,186.93
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.064, 松弛平均比=0.008
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250511', '20250521', '20250510', '20250522', '20250513']

  [9] segment_clear_le_binary_bound
    平均敏感性: 0.009 | 最大敏感性: 0.016 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 6,186.93
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.030, 松弛平均比=0.004
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250511', '20250521', '20250510', '20250522', '20250513']

  [10] segment_clear_le_bid
    平均敏感性: 0.002 | 最大敏感性: 0.004 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 6,186.93
    平均变化: 对偶最大=0.553, 对偶平均=0.065, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250511', '20250521', '20250510', '20250522', '20250513']

  [11] price_clearing_if_cleared
    平均敏感性: 0.001 | 最大敏感性: 0.001 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 6,186.93
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.002, 松弛平均比=0.001
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250511', '20250521', '20250510', '20250522', '20250513']

  [12] price_clearing_if_not_cleared
    平均敏感性: 0.000 | 最大敏感性: 0.001 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 6,186.93
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.001, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250511', '20250521', '20250510', '20250522', '20250513']

  [13] bid_at_price_cap
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 6,186.93
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250511', '20250521', '20250510', '20250522', '20250513']

  [14] bid_price_lower_bound
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 6,186.93
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250511', '20250521', '20250510', '20250522', '20250513']

  [15] bid_price_upper_bound
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 6,186.93
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250511', '20250521', '20250510', '20250522', '20250513']

  [16] equal_bid_quantity_segments
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 6,186.93
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250511', '20250521', '20250510', '20250522', '20250513']

============================================================
