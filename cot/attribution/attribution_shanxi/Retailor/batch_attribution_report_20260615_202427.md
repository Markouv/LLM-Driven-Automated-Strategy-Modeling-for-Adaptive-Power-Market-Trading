
============================================================
批量归因分析报告
============================================================

[各时段目标值汇总] (11 个时段)
  20250119: 目标值差异=-18,756.70, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load
  20250120: 目标值差异=-18,757.68, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load
  20250121: 目标值差异=+3,254.54, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load
  20250122: 目标值差异=+3,773.63, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load
  20250123: 目标值差异=+12,261.53, 最敏感约束=positive_curve_penalty_trigger, 最差预测=forecast_load
  20250124: 目标值差异=+1,420.56, 最敏感约束=negative_curve_penalty_trigger, 最差预测=forecast_load
  20250125: 目标值差异=-13,723.70, 最敏感约束=negative_curve_penalty_trigger, 最差预测=forecast_load
  20250126: 目标值差异=-28,182.95, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load
  20250127: 目标值差异=-23,955.01, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load
  20250128: 目标值差异=-28,100.82, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load
  20250129: 目标值差异=-23,355.52, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load

[跨时段优化模型归因]

============================================================
批量归因汇总
============================================================

[跨时段高频敏感约束] (11 个时段)

  deficit_penalty_trigger:
    出现频率: 5/11 (45.5%)
    平均敏感性: 0.421
    平均对偶变化: 15.35
    累计活跃集变化: 5 个时段

  positive_curve_penalty_trigger:
    出现频率: 3/11 (27.3%)
    平均敏感性: 0.408
    平均对偶变化: 12.02
    累计活跃集变化: 3 个时段

  negative_curve_penalty_trigger:
    出现频率: 1/11 (9.1%)
    平均敏感性: 0.420
    平均对偶变化: 0.00
    累计活跃集变化: 2 个时段

[目标值差异统计]
  均值: -12192.92
  标准差: 14618.88
  最大值: +12261.53
  最小值: -28182.95

[批量预测偏差汇总]
  forecast_load: 平均MAE=10.04, 平均RMSE=10.13, 平均MBE=+10.04, 正态比例=1.00, 厚尾比例=1.00, 最差等级=失效
  da_price: 平均MAE=4.43, 平均RMSE=5.57, 平均MBE=-4.19, 正态比例=0.55, 厚尾比例=1.00, 最差等级=可靠
  lt_price: 平均MAE=2.50, 平均RMSE=2.89, 平均MBE=+2.37, 正态比例=0.91, 厚尾比例=1.00, 最差等级=可靠

[全时段汇总预测-真实统计分析]

[预测误差统计]
  da_price: MAE=4.43, 偏差=-4.19, MAPE=5709536.5%
  forecast_load: MAE=10.04, 偏差=+10.04, MAPE=5.4%
  lt_price: MAE=2.50, 偏差=+2.37, MAPE=1.1%

[预测-真实偏差统计分析]
  分析特征数: 3
  RMSE 最差特征: forecast_load (RMSE=10.15)
  非正态特征: ['da_price', 'forecast_load']
  厚尾特征: ['da_price', 'forecast_load', 'lt_price']
  不可靠特征: ['forecast_load']
  展示前 3 / 3 个特征偏差报告

  [特征] forecast_load
    精度: MAE=10.04, RMSE=10.15, MAPE=5.37%, MBE=+10.04, R2=0.560
    分布: 标准差=1.43, 偏度=+0.46, 峰度=+0.22, Shapiro-Wilk检验 p=0.0089, 正态=False
    分位数: P5=7.99, P50=9.88, P95=12.42, 厚尾=True (极端比例=100.00%)
    时序: 序列相关=False, 趋势=稳定 (-0.20)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=5.37%, 方向准确率=77.65%
    可用性: 不可靠 | 方向预测可靠性不足 | 建议: 结合其他信号综合判断，降低该信号权重

  [特征] da_price
    精度: MAE=4.43, RMSE=5.70, MAPE=5.60%, MBE=-4.19, R2=1.000
    分布: 标准差=3.86, 偏度=-0.19, 峰度=-0.68, Shapiro-Wilk检验 p=0.0000, 正态=False
    分位数: P5=-10.49, P50=-4.49, P95=0.46, 厚尾=True (极端比例=20.45%)
    时序: 序列相关=True, 趋势=退化 (+114190643942.82)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=57095321974.02%, 方向准确率=98.86%
    可用性: 可靠 | R²满足决策参考信号要求 | 建议: 可用于辅助决策判断

  [特征] lt_price
    精度: MAE=2.50, RMSE=2.91, MAPE=1.07%, MBE=+2.37, R2=1.000
    分布: 标准差=1.68, 偏度=-0.10, 峰度=+0.01, Shapiro-Wilk检验 p=0.7843, 正态=True
    分位数: P5=-0.49, P50=2.40, P95=4.95, 厚尾=True (极端比例=27.27%)
    时序: 序列相关=False, 趋势=稳定 (-0.05)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=1.07%, 方向准确率=92.42%
    可用性: 可靠 | R²满足决策参考信号要求 | 建议: 可用于辅助决策判断

[批量汇总明细行]

  时段: 20250119
    objective_pred: 168866
    objective_true: 150109
    objective_diff: -18756.7
    objective_diff_pct: -11.11
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.069
    total_binding_change: 0
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 11.03
    overall_diagnosis: forecast_load 系统性偏差最大（+11.03），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.0687566
    top1_binding_change: 0
    top1_dual_max_change: 12.6873
    top2_constraint: segment_clear_ge_bid_minus_big_m
    top2_sensitivity: 0.0507494
    top2_binding_change: 0
    top2_dual_max_change: 12.6873
    top3_constraint: total_bid_quantity
    top3_sensitivity: 0.0507494
    top3_binding_change: 0
    top3_dual_max_change: 12.6873

  时段: 20250120
    objective_pred: 165586
    objective_true: 146828
    objective_diff: -18757.7
    objective_diff_pct: -11.33
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.429
    total_binding_change: 3
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 9.77
    overall_diagnosis: forecast_load 系统性偏差最大（+9.77），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.428763
    top1_binding_change: 1
    top1_dual_max_change: 17.1906
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.399922
    top2_binding_change: -1
    top2_dual_max_change: 9.98054
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.364436
    top3_binding_change: -1
    top3_dual_max_change: 1.10895

  时段: 20250121
    objective_pred: -469305
    objective_true: -466050
    objective_diff: 3254.54
    objective_diff_pct: 0.69
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 2
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.413
    total_binding_change: 3
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 9.35
    overall_diagnosis: forecast_load 系统性偏差最大（+9.35），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.412901
    top1_binding_change: 1
    top1_dual_max_change: 13.2253
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.409428
    top2_binding_change: -1
    top2_dual_max_change: 12.3569
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.365492
    top3_binding_change: -1
    top3_dual_max_change: 1.37299

  时段: 20250122
    objective_pred: -405288
    objective_true: -401514
    objective_diff: 3773.63
    objective_diff_pct: 0.93
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 2
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.429
    total_binding_change: 4
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 10.02
    overall_diagnosis: forecast_load 系统性偏差最大（+10.02），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.428965
    top1_binding_change: 1
    top1_dual_max_change: 17.2413
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.403729
    top2_binding_change: -1
    top2_dual_max_change: 10.9323
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.364859
    top3_binding_change: -1
    top3_dual_max_change: 1.21471

  时段: 20250123
    objective_pred: -638442
    objective_true: -626181
    objective_diff: 12261.5
    objective_diff_pct: 1.92
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: positive_curve_penalty_trigger
    top_sensitivity_score: 0.072
    total_binding_change: 0
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 10.03
    overall_diagnosis: forecast_load 系统性偏差最大（+10.03），是约束敏感性的主要触发因素
    top1_constraint: positive_curve_penalty_trigger
    top1_sensitivity: 0.0720845
    top1_binding_change: 0
    top1_dual_max_change: 13.4296
    top2_constraint: deficit_penalty_trigger
    top2_sensitivity: 0.0517697
    top2_binding_change: 0
    top2_dual_max_change: 8.3976
    top3_constraint: segment_clear_ge_bid_minus_big_m
    top3_sensitivity: 0.0335904
    top3_binding_change: 0
    top3_dual_max_change: 8.3976

  时段: 20250124
    objective_pred: -368599
    objective_true: -367179
    objective_diff: 1420.56
    objective_diff_pct: 0.39
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: negative_curve_penalty_trigger
    top_sensitivity_score: 0.36
    total_binding_change: 1
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 10.34
    overall_diagnosis: forecast_load 系统性偏差最大（+10.34），是约束敏感性的主要触发因素
    top1_constraint: negative_curve_penalty_trigger
    top1_sensitivity: 0.36
    top1_binding_change: -1
    top1_dual_max_change: 0
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.344035
    top2_binding_change: 0
    top2_dual_max_change: 11.0086
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.101239
    top3_binding_change: 0
    top3_dual_max_change: 1.22318

  时段: 20250125
    objective_pred: -61777.6
    objective_true: -75501.3
    objective_diff: -13723.7
    objective_diff_pct: -22.21
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 3
    top_sensitive_constraint: negative_curve_penalty_trigger
    top_sensitivity_score: 0.42
    total_binding_change: 5
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 10.42
    overall_diagnosis: forecast_load 系统性偏差最大（+10.42），是约束敏感性的主要触发因素
    top1_constraint: negative_curve_penalty_trigger
    top1_sensitivity: 0.42
    top1_binding_change: -2
    top1_dual_max_change: 0
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.411108
    top2_binding_change: -1
    top2_dual_max_change: 12.777
    top3_constraint: deficit_penalty_trigger
    top3_sensitivity: 0.408565
    top3_binding_change: 1
    top3_dual_max_change: 12.1411

  时段: 20250126
    objective_pred: 366060
    objective_true: 337877
    objective_diff: -28183
    objective_diff_pct: -7.7
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.064
    total_binding_change: 0
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 9.81
    overall_diagnosis: forecast_load 系统性偏差最大（+9.81），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.0635708
    top1_binding_change: 0
    top1_dual_max_change: 15.8927
    top2_constraint: segment_clear_ge_bid_minus_big_m
    top2_sensitivity: 0.0635708
    top2_binding_change: 0
    top2_dual_max_change: 15.8927
    top3_constraint: total_bid_quantity
    top3_sensitivity: 0.0635708
    top3_binding_change: 0
    top3_dual_max_change: 15.8927

  时段: 20250127
    objective_pred: 364214
    objective_true: 340259
    objective_diff: -23955
    objective_diff_pct: -6.58
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.052
    total_binding_change: 0
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 9.47
    overall_diagnosis: forecast_load 系统性偏差最大（+9.47），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.0516694
    top1_binding_change: 0
    top1_dual_max_change: 12.9173
    top2_constraint: segment_clear_ge_bid_minus_big_m
    top2_sensitivity: 0.0516694
    top2_binding_change: 0
    top2_dual_max_change: 12.9173
    top3_constraint: total_bid_quantity
    top3_sensitivity: 0.0516694
    top3_binding_change: 0
    top3_dual_max_change: 12.9173

  时段: 20250128
    objective_pred: 471975
    objective_true: 443874
    objective_diff: -28100.8
    objective_diff_pct: -5.95
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.037
    total_binding_change: 0
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 10.58
    overall_diagnosis: forecast_load 系统性偏差最大（+10.58），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.0372924
    top1_binding_change: 0
    top1_dual_max_change: 9.3231
    top2_constraint: segment_clear_ge_bid_minus_big_m
    top2_sensitivity: 0.0372924
    top2_binding_change: 0
    top2_dual_max_change: 9.3231
    top3_constraint: total_bid_quantity
    top3_sensitivity: 0.0372924
    top3_binding_change: 0
    top3_dual_max_change: 9.3231

  时段: 20250129
    objective_pred: 297336
    objective_true: 273981
    objective_diff: -23355.5
    objective_diff_pct: -7.85
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.428
    total_binding_change: 3
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 9.67
    overall_diagnosis: forecast_load 系统性偏差最大（+9.67），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.4279
    top1_binding_change: 1
    top1_dual_max_change: 16.975
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.395883
    top2_binding_change: -1
    top2_dual_max_change: 8.97075
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.363987
    top3_binding_change: -1
    top3_dual_max_change: 0.99675

[目标影响 Top 6 时段详细归因报告]

------------------------------------------------------------
时段 20250126 详细归因报告 (|目标值差异|=28,182.95)
------------------------------------------------------------

[目标值对比]
  预测场景: 366,060.22
  真实场景: 337,877.26
  差异: -28,182.95 (-7.7%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 0.064 | 优先级: 低
      对偶变化: 最大=15.89, 平均=7.58
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [2] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.064 | 优先级: 低
      对偶变化: 最大=15.89, 平均=7.58
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [3] total_bid_quantity
      敏感性评分: 0.064 | 优先级: 低
      对偶变化: 最大=15.89, 平均=7.58
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [4] total_clear_quantity
      敏感性评分: 0.064 | 优先级: 低
      对偶变化: 最大=15.89, 平均=7.58
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] excess_penalty_trigger
      敏感性评分: 0.018 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

[决策变化归因]

  Q_bid_seg:
    最大变化: 1.92, 平均变化: 1.47
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 40.0%)

  Q_bid:
    最大变化: 3.84, 平均变化: 2.94
    主导约束: deficit_penalty_trigger (贡献占比 26.3%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 1.92, 平均变化: 1.47
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 40.0%)

  Q_LT_clear:
    最大变化: 3.84, 平均变化: 2.94
    主导约束: deficit_penalty_trigger (贡献占比 26.3%)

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
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

[改进建议]
  展示前 0 / 0 条建议

[总体诊断]
  forecast_load 系统性偏差最大（+9.81），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20250128 详细归因报告 (|目标值差异|=28,100.82)
------------------------------------------------------------

[目标值对比]
  预测场景: 471,974.83
  真实场景: 443,874.01
  差异: -28,100.82 (-6.0%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 0.037 | 优先级: 低
      对偶变化: 最大=9.32, 平均=2.43
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [2] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.037 | 优先级: 低
      对偶变化: 最大=9.32, 平均=2.43
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [3] total_bid_quantity
      敏感性评分: 0.037 | 优先级: 低
      对偶变化: 最大=9.32, 平均=2.43
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [4] total_clear_quantity
      敏感性评分: 0.037 | 优先级: 低
      对偶变化: 最大=9.32, 平均=2.43
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] excess_penalty_trigger
      敏感性评分: 0.020 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

[决策变化归因]

  Q_bid_seg:
    最大变化: 2.13, 平均变化: 1.59
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 43.0%)

  Q_bid:
    最大变化: 4.25, 平均变化: 3.17
    主导约束: deficit_penalty_trigger (贡献占比 25.9%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 2.13, 平均变化: 1.59
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 43.0%)

  Q_LT_clear:
    最大变化: 4.25, 平均变化: 3.17
    主导约束: deficit_penalty_trigger (贡献占比 25.9%)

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
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

[改进建议]
  展示前 0 / 0 条建议

[总体诊断]
  forecast_load 系统性偏差最大（+10.58），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20250127 详细归因报告 (|目标值差异|=23,955.01)
------------------------------------------------------------

[目标值对比]
  预测场景: 364,213.78
  真实场景: 340,258.77
  差异: -23,955.01 (-6.6%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 0.052 | 优先级: 低
      对偶变化: 最大=12.92, 平均=4.75
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [2] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.052 | 优先级: 低
      对偶变化: 最大=12.92, 平均=4.75
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [3] total_bid_quantity
      敏感性评分: 0.052 | 优先级: 低
      对偶变化: 最大=12.92, 平均=4.75
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [4] total_clear_quantity
      敏感性评分: 0.052 | 优先级: 低
      对偶变化: 最大=12.92, 平均=4.75
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] excess_penalty_trigger
      敏感性评分: 0.017 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

[决策变化归因]

  Q_bid_seg:
    最大变化: 1.83, 平均变化: 1.42
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 42.1%)

  Q_bid:
    最大变化: 3.67, 平均变化: 2.84
    主导约束: deficit_penalty_trigger (贡献占比 27.5%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 1.83, 平均变化: 1.42
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 42.1%)

  Q_LT_clear:
    最大变化: 3.67, 平均变化: 2.84
    主导约束: deficit_penalty_trigger (贡献占比 27.5%)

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
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

[改进建议]
  展示前 0 / 0 条建议

[总体诊断]
  forecast_load 系统性偏差最大（+9.47），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20250129 详细归因报告 (|目标值差异|=23,355.52)
------------------------------------------------------------

[目标值对比]
  预测场景: 297,336.30
  真实场景: 273,980.78
  差异: -23,355.52 (-7.8%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 0.428 | 优先级: 中
      对偶变化: 最大=16.98, 平均=5.19
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [17]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [17]

  [2] positive_curve_penalty_trigger
      敏感性评分: 0.396 | 优先级: 低
      对偶变化: 最大=8.97, 平均=0.37
      活跃集变化: -1 个时段
      真实场景新增紧约束时段: [17]
      诊断: 真实场景比预测场景多 1 个时段处于紧约束状态

  [3] excess_penalty_trigger
      敏感性评分: 0.364 | 优先级: 低
      对偶变化: 最大=1.00, 平均=0.04
      活跃集变化: -1 个时段
      真实场景新增紧约束时段: [17]
      诊断: 真实场景比预测场景多 1 个时段处于紧约束状态

  [4] negative_curve_penalty_trigger
      敏感性评分: 0.300 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.068 | 优先级: 低
      对偶变化: 最大=16.98, 平均=5.19
      活跃集变化: +0 个时段
      诊断: 敏感性较低

[决策变化归因]

  Q_bid_seg:
    最大变化: 79.36, 平均变化: 4.70
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 66.3%)

  Q_bid:
    最大变化: 158.73, 平均变化: 9.40
    主导约束: total_bid_quantity (贡献占比 21.2%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 79.36, 平均变化: 4.70
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 66.3%)

  Q_LT_clear:
    最大变化: 158.73, 平均变化: 9.40
    主导约束: total_bid_quantity (贡献占比 21.2%)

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
    最大变化: 109.74, 平均变化: 4.57
    主导约束: positive_curve_penalty_trigger (贡献占比 24.8%)

[改进建议]
  展示前 4 / 4 条建议

  🟡 [中] deficit_penalty_trigger (敏感性=0.428)
    依据: 预测场景额外紧约束 1 个时段（时段 [17]），预测误差导致约束被过早触发
    依据: 相关预测误差: da_price，偏差=-3.02，MAE=3.45
    -> [放宽约束] 适度放宽 deficit_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [非对称约束] da_price 存在系统性低估（偏差 -3.02）；在 deficit_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] positive_curve_penalty_trigger (敏感性=0.396)
    依据: 真实场景额外紧约束 1 个时段（时段 [17]），预测误差掩盖了该约束的必要性
    依据: 相关预测误差: da_price，偏差=-3.02，MAE=3.45
    -> [收紧约束] 在 positive_curve_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [非对称约束] da_price 存在系统性低估（偏差 -3.02）；在 positive_curve_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] excess_penalty_trigger (敏感性=0.364)
    依据: 真实场景额外紧约束 1 个时段（时段 [17]），预测误差掩盖了该约束的必要性
    依据: 相关预测误差: da_price，偏差=-3.02，MAE=3.45
    -> [收紧约束] 在 excess_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [非对称约束] da_price 存在系统性低估（偏差 -3.02）；在 excess_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.300)

[总体诊断]
  forecast_load 系统性偏差最大（+9.67），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20250120 详细归因报告 (|目标值差异|=18,757.68)
------------------------------------------------------------

[目标值对比]
  预测场景: 165,585.77
  真实场景: 146,828.09
  差异: -18,757.68 (-11.3%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 0.429 | 优先级: 中
      对偶变化: 最大=17.19, 平均=6.53
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [17]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [17]

  [2] positive_curve_penalty_trigger
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=9.98, 平均=0.70
      活跃集变化: -1 个时段
      真实场景新增紧约束时段: [17]
      诊断: 真实场景比预测场景多 1 个时段处于紧约束状态

  [3] excess_penalty_trigger
      敏感性评分: 0.364 | 优先级: 低
      对偶变化: 最大=1.11, 平均=0.08
      活跃集变化: -1 个时段
      真实场景新增紧约束时段: [17]
      诊断: 真实场景比预测场景多 1 个时段处于紧约束状态

  [4] negative_curve_penalty_trigger
      敏感性评分: 0.300 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.069 | 优先级: 低
      对偶变化: 最大=17.19, 平均=6.53
      活跃集变化: +0 个时段
      诊断: 敏感性较低

[决策变化归因]

  Q_bid_seg:
    最大变化: 71.88, 平均变化: 4.70
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 59.1%)

  Q_bid:
    最大变化: 143.76, 平均变化: 9.41
    主导约束: total_bid_quantity (贡献占比 24.0%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 71.88, 平均变化: 4.70
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 59.1%)

  Q_LT_clear:
    最大变化: 143.76, 平均变化: 9.41
    主导约束: total_bid_quantity (贡献占比 24.0%)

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
    最大变化: 99.89, 平均变化: 4.58
    主导约束: total_bid_quantity (贡献占比 23.9%)

[改进建议]
  展示前 4 / 4 条建议

  🟡 [中] deficit_penalty_trigger (敏感性=0.429)
    依据: 预测场景额外紧约束 1 个时段（时段 [17]），预测误差导致约束被过早触发
    依据: 相关预测误差: da_price，偏差=-4.76，MAE=4.76
    -> [放宽约束] 适度放宽 deficit_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [非对称约束] da_price 存在系统性低估（偏差 -4.76）；在 deficit_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] positive_curve_penalty_trigger (敏感性=0.400)
    依据: 真实场景额外紧约束 1 个时段（时段 [17]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 positive_curve_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] excess_penalty_trigger (敏感性=0.364)
    依据: 真实场景额外紧约束 1 个时段（时段 [17]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 excess_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.300)

[总体诊断]
  forecast_load 系统性偏差最大（+9.77），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20250119 详细归因报告 (|目标值差异|=18,756.70)
------------------------------------------------------------

[目标值对比]
  预测场景: 168,865.58
  真实场景: 150,108.89
  差异: -18,756.70 (-11.1%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 0.069 | 优先级: 低
      对偶变化: 最大=12.69, 平均=6.12
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [2] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.051 | 优先级: 低
      对偶变化: 最大=12.69, 平均=6.12
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [3] total_bid_quantity
      敏感性评分: 0.051 | 优先级: 低
      对偶变化: 最大=12.69, 平均=6.16
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [4] total_clear_quantity
      敏感性评分: 0.051 | 优先级: 低
      对偶变化: 最大=12.69, 平均=6.16
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] positive_curve_penalty_trigger
      敏感性评分: 0.042 | 优先级: 低
      对偶变化: 最大=5.54, 平均=0.34
      活跃集变化: +0 个时段
      诊断: 敏感性较低

[决策变化归因]

  Q_bid_seg:
    最大变化: 7.27, 平均变化: 2.03
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 35.9%)

  Q_bid:
    最大变化: 14.53, 平均变化: 4.06
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 27.0%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 7.27, 平均变化: 2.03
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 35.9%)

  Q_LT_clear:
    最大变化: 14.53, 平均变化: 4.06
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 27.0%)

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
    最大变化: 7.13, 平均变化: 0.51
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 45.0%)

[改进建议]
  展示前 0 / 0 条建议

[总体诊断]
  forecast_load 系统性偏差最大（+11.03），是约束敏感性的主要触发因素

[其余时段 Top 150 约束归因汇总]
  汇总自 5 个其余时段；按平均敏感性展示前 16 / 16 个约束。

  [1] positive_curve_penalty_trigger
    平均敏感性: 0.328 | 最大敏感性: 0.411 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 6,886.79
    平均变化: 对偶最大=12.101, 对偶平均=5.006, 活跃集=0.600, 松弛最大比=0.865, 松弛平均比=0.074
    优先级计数: 高=0, 中=3, 低=2
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20250125', '20250123', '20250122', '20250121', '20250124']

  [2] negative_curve_penalty_trigger
    平均敏感性: 0.292 | 最大敏感性: 0.420 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 6,886.79
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.800, 松弛最大比=4.633, 松弛平均比=0.266
    优先级计数: 高=0, 中=1, 低=4
    代表性诊断: 敏感性较低
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20250125', '20250123', '20250122', '20250121', '20250124']

  [3] deficit_penalty_trigger
    平均敏感性: 0.270 | 最大敏感性: 0.429 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 6,886.79
    平均变化: 对偶最大=11.716, 对偶平均=2.142, 活跃集=0.600, 松弛最大比=83121876.512, 松弛平均比=3463411.556
    优先级计数: 高=0, 中=3, 低=2
    代表性诊断: 敏感性较低
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20250125', '20250123', '20250122', '20250121', '20250124']

  [4] excess_penalty_trigger
    平均敏感性: 0.244 | 最大敏感性: 0.366 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 6,886.79
    平均变化: 对偶最大=1.345, 对偶平均=0.556, 活跃集=0.600, 松弛最大比=0.676, 松弛平均比=0.049
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20250125', '20250123', '20250122', '20250121', '20250124']

  [5] segment_clear_ge_bid_minus_big_m
    平均敏感性: 0.047 | 最大敏感性: 0.069 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 6,886.79
    平均变化: 对偶最大=11.716, 对偶平均=2.142, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250125', '20250123', '20250122', '20250121', '20250124']

  [6] total_bid_quantity
    平均敏感性: 0.047 | 最大敏感性: 0.069 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 6,886.79
    平均变化: 对偶最大=11.716, 对偶平均=2.698, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250125', '20250123', '20250122', '20250121', '20250124']

  [7] total_clear_quantity
    平均敏感性: 0.047 | 最大敏感性: 0.069 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 6,886.79
    平均变化: 对偶最大=11.716, 对偶平均=2.698, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250125', '20250123', '20250122', '20250121', '20250124']

  [8] bid_upper_bound
    平均敏感性: 0.017 | 最大敏感性: 0.024 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 6,886.79
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.055, 松弛平均比=0.008
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250125', '20250123', '20250122', '20250121', '20250124']

  [9] segment_clear_le_binary_bound
    平均敏感性: 0.008 | 最大敏感性: 0.012 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 6,886.79
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.027, 松弛平均比=0.004
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250125', '20250123', '20250122', '20250121', '20250124']

  [10] segment_clear_le_bid
    平均敏感性: 0.005 | 最大敏感性: 0.006 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 6,886.79
    平均变化: 对偶最大=1.345, 对偶平均=0.556, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250125', '20250123', '20250122', '20250121', '20250124']

  [11] price_clearing_if_cleared
    平均敏感性: 0.001 | 最大敏感性: 0.001 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 6,886.79
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.004, 松弛平均比=0.002
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250125', '20250123', '20250122', '20250121', '20250124']

  [12] price_clearing_if_not_cleared
    平均敏感性: 0.001 | 最大敏感性: 0.001 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 6,886.79
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.003, 松弛平均比=0.001
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250125', '20250123', '20250122', '20250121', '20250124']

  [13] bid_at_price_cap
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 6,886.79
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250125', '20250123', '20250122', '20250121', '20250124']

  [14] bid_price_lower_bound
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 6,886.79
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250125', '20250123', '20250122', '20250121', '20250124']

  [15] bid_price_upper_bound
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 6,886.79
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250125', '20250123', '20250122', '20250121', '20250124']

  [16] equal_bid_quantity_segments
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 6,886.79
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250125', '20250123', '20250122', '20250121', '20250124']

============================================================
