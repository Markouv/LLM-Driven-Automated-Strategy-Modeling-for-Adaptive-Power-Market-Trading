
============================================================
批量归因分析报告
============================================================

[各时段目标值汇总] (14 个时段)
  20241212: 目标值差异=+25,873.12, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20241213: 目标值差异=+16,978.26, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20241214: 目标值差异=+65,436.64, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20241215: 目标值差异=+174,622.44, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20241216: 目标值差异=+93,723.64, 最敏感约束=positive_curve_penalty_trigger, 最差预测=da_price
  20241217: 目标值差异=+61,351.98, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20241218: 目标值差异=+92,895.29, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20241219: 目标值差异=+143,078.65, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20241220: 目标值差异=+124,360.71, 最敏感约束=positive_curve_penalty_trigger, 最差预测=da_price
  20241221: 目标值差异=+135,581.02, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20241222: 目标值差异=+56,838.02, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20241223: 目标值差异=+8,370.33, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20241224: 目标值差异=+143,118.00, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20241225: 目标值差异=-29,120.13, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price

[跨时段优化模型归因]

============================================================
批量归因汇总
============================================================

[跨时段高频敏感约束] (14 个时段)

  deficit_penalty_trigger:
    出现频率: 14/14 (100.0%)
    平均敏感性: 0.863
    平均对偶变化: 179.28
    累计活跃集变化: 48 个时段

  positive_curve_penalty_trigger:
    出现频率: 14/14 (100.0%)
    平均敏感性: 0.857
    平均对偶变化: 226.60
    累计活跃集变化: 48 个时段

  excess_penalty_trigger:
    出现频率: 14/14 (100.0%)
    平均敏感性: 0.572
    平均对偶变化: 25.18
    累计活跃集变化: 48 个时段

[目标值差异统计]
  均值: +79507.71
  标准差: 60358.13
  最大值: +174622.44
  最小值: -29120.13

[批量预测偏差汇总]
  da_price: 平均MAE=102.72, 平均RMSE=129.36, 平均MBE=+21.98, 正态比例=0.93, 厚尾比例=0.50, 最差等级=失效
  lt_price: 平均MAE=4.03, 平均RMSE=4.99, 平均MBE=-2.80, 正态比例=0.86, 厚尾比例=0.86, 最差等级=可靠
  forecast_load: 平均MAE=2.13, 平均RMSE=2.58, 平均MBE=+1.52, 正态比例=1.00, 厚尾比例=0.79, 最差等级=可靠

[全时段汇总预测-真实统计分析]

[预测误差统计]
  da_price: MAE=102.72, 偏差=+21.98, MAPE=70.6%
  forecast_load: MAE=2.13, 偏差=+1.52, MAPE=1.1%
  lt_price: MAE=4.03, 偏差=-2.80, MAPE=1.7%

[预测-真实偏差统计分析]
  分析特征数: 3
  RMSE 最差特征: da_price (RMSE=130.87)
  非正态特征: ['lt_price']
  厚尾特征: ['da_price', 'forecast_load', 'lt_price']
  展示前 3 / 3 个特征偏差报告

  [特征] da_price
    精度: MAE=102.72, RMSE=130.87, MAPE=70.65%, MBE=+21.98, R2=0.726
    分布: 标准差=129.01, 偏度=+0.15, 峰度=-0.09, Shapiro-Wilk检验 p=0.1362, 正态=True
    分位数: P5=-181.37, P50=9.60, P95=251.93, 厚尾=True (极端比例=5.65%)
    时序: 序列相关=False, 趋势=退化 (+12.09)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=70.65%, 方向准确率=73.81%
    可用性: 可靠 | R²满足决策参考信号要求 | 建议: 可用于辅助决策判断

  [特征] lt_price
    精度: MAE=4.03, RMSE=5.07, MAPE=1.72%, MBE=-2.80, R2=0.999
    分布: 标准差=4.22, 偏度=-0.18, 峰度=+1.36, Shapiro-Wilk检验 p=0.0021, 正态=False
    分位数: P5=-9.15, P50=-2.83, P95=4.00, 厚尾=True (极端比例=7.44%)
    时序: 序列相关=False, 趋势=稳定 (-0.26)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=1.72%, 方向准确率=99.11%
    可用性: 可靠 | R²满足决策参考信号要求 | 建议: 可用于辅助决策判断

  [特征] forecast_load
    精度: MAE=2.13, RMSE=2.60, MAPE=1.14%, MBE=+1.52, R2=0.977
    分布: 标准差=2.11, 偏度=-0.16, 峰度=-0.09, Shapiro-Wilk检验 p=0.2490, 正态=True
    分位数: P5=-2.17, P50=1.47, P95=5.04, 厚尾=True (极端比例=11.61%)
    时序: 序列相关=False, 趋势=稳定 (-0.05)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=1.14%, 方向准确率=96.13%
    可用性: 可靠 | R²满足决策参考信号要求 | 建议: 可用于辅助决策判断

[批量汇总明细行]

  时段: 20241212
    objective_pred: -137887
    objective_true: -112014
    objective_diff: 25873.1
    objective_diff_pct: 18.76
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 1
    total_binding_change: 15
    worst_forecast_variable: da_price
    worst_forecast_mae: 89.96
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger', 'excess_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（-5.59），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 1
    top1_binding_change: 5
    top1_dual_max_change: 213.367
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 1
    top2_binding_change: -5
    top2_dual_max_change: 285.496
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.726887
    top3_binding_change: -5
    top3_dual_max_change: 31.7218

  时段: 20241213
    objective_pred: 108686
    objective_true: 125665
    objective_diff: 16978.3
    objective_diff_pct: 15.62
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.88
    total_binding_change: 9
    worst_forecast_variable: da_price
    worst_forecast_mae: 76.99
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+4.35），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.88
    top1_binding_change: -3
    top1_dual_max_change: 172.511
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.88
    top2_binding_change: 3
    top2_dual_max_change: 105.42
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.526853
    top3_binding_change: 3
    top3_dual_max_change: 11.7133

  时段: 20241214
    objective_pred: 58568.1
    objective_true: 124005
    objective_diff: 65436.6
    objective_diff_pct: 111.73
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 1
    total_binding_change: 18
    worst_forecast_variable: da_price
    worst_forecast_mae: 111.1
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+14.29），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 1
    top1_binding_change: -6
    top1_dual_max_change: 190.706
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 1
    top2_binding_change: 6
    top2_dual_max_change: 197.19
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.68764
    top3_binding_change: 6
    top3_dual_max_change: 21.91

  时段: 20241215
    objective_pred: -95571.4
    objective_true: 79051
    objective_diff: 174622
    objective_diff_pct: 182.71
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 1
    total_binding_change: 21
    worst_forecast_variable: da_price
    worst_forecast_mae: 119.93
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger', 'excess_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+59.34），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 1
    top1_binding_change: -7
    top1_dual_max_change: 246.153
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 1
    top2_binding_change: 7
    top2_dual_max_change: 262.146
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.716509
    top3_binding_change: 7
    top3_dual_max_change: 29.1273

  时段: 20241216
    objective_pred: -723000
    objective_true: -629276
    objective_diff: 93723.6
    objective_diff_pct: 12.96
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 2
    top_sensitive_constraint: positive_curve_penalty_trigger
    top_sensitivity_score: 0.76
    total_binding_change: 3
    worst_forecast_variable: da_price
    worst_forecast_mae: 85.05
    overall_diagnosis: 高敏感约束: ['positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+26.88），是约束敏感性的主要触发因素
    top1_constraint: positive_curve_penalty_trigger
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 204.773
    top2_constraint: deficit_penalty_trigger
    top2_sensitivity: 0.641614
    top2_binding_change: -1
    top2_dual_max_change: 70.4035
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.45101
    top3_binding_change: 1
    top3_dual_max_change: 22.7525

  时段: 20241217
    objective_pred: -146125
    objective_true: -84773.2
    objective_diff: 61352
    objective_diff_pct: 41.99
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.76
    total_binding_change: 3
    worst_forecast_variable: da_price
    worst_forecast_mae: 104.24
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+6.15），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 243.228
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.76
    top2_binding_change: -1
    top2_dual_max_change: 281.707
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.485203
    top3_binding_change: -1
    top3_dual_max_change: 31.3008

  时段: 20241218
    objective_pred: -894500
    objective_true: -801605
    objective_diff: 92895.3
    objective_diff_pct: 10.39
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.76
    total_binding_change: 3
    worst_forecast_variable: da_price
    worst_forecast_mae: 113.38
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+21.16），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 170.878
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.76
    top2_binding_change: -1
    top2_dual_max_change: 323.613
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.503828
    top3_binding_change: -1
    top3_dual_max_change: 35.9571

  时段: 20241219
    objective_pred: -284775
    objective_true: -141696
    objective_diff: 143079
    objective_diff_pct: 50.24
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.76
    total_binding_change: 3
    worst_forecast_variable: da_price
    worst_forecast_mae: 91.25
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+50.68），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.76
    top1_binding_change: -1
    top1_dual_max_change: 139.928
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 236.232
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.464992
    top3_binding_change: 1
    top3_dual_max_change: 26.248

  时段: 20241220
    objective_pred: 4620.06
    objective_true: 128981
    objective_diff: 124361
    objective_diff_pct: 2691.75
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: positive_curve_penalty_trigger
    top_sensitivity_score: 1
    total_binding_change: 24
    worst_forecast_variable: da_price
    worst_forecast_mae: 121.37
    overall_diagnosis: 高敏感约束: ['positive_curve_penalty_trigger', 'deficit_penalty_trigger', 'excess_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+43.27），是约束敏感性的主要触发因素
    top1_constraint: positive_curve_penalty_trigger
    top1_sensitivity: 1
    top1_binding_change: 8
    top1_dual_max_change: 257.226
    top2_constraint: deficit_penalty_trigger
    top2_sensitivity: 1
    top2_binding_change: -8
    top2_dual_max_change: 192.169
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.714323
    top3_binding_change: 8
    top3_dual_max_change: 28.5807

  时段: 20241221
    objective_pred: -56125.9
    objective_true: 79455.1
    objective_diff: 135581
    objective_diff_pct: 241.57
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 1
    total_binding_change: 21
    worst_forecast_variable: da_price
    worst_forecast_mae: 104.38
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+52.30），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 1
    top1_binding_change: -7
    top1_dual_max_change: 122.608
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 1
    top2_binding_change: 7
    top2_dual_max_change: 187.557
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.683359
    top3_binding_change: 7
    top3_dual_max_change: 20.8397

  时段: 20241222
    objective_pred: -721344
    objective_true: -664506
    objective_diff: 56838
    objective_diff_pct: 7.88
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.76
    total_binding_change: 3
    worst_forecast_variable: da_price
    worst_forecast_mae: 116.12
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+17.97），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.76
    top1_binding_change: -1
    top1_dual_max_change: 120.436
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 318.147
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.501399
    top3_binding_change: 1
    top3_dual_max_change: 35.3497

  时段: 20241223
    objective_pred: -662013
    objective_true: -653642
    objective_diff: 8370.33
    objective_diff_pct: 1.26
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.82
    total_binding_change: 6
    worst_forecast_variable: da_price
    worst_forecast_mae: 75.15
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（-5.18），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.82
    top1_binding_change: 2
    top1_dual_max_change: 117.318
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.82
    top2_binding_change: -2
    top2_dual_max_change: 171.492
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.496219
    top3_binding_change: -2
    top3_dual_max_change: 19.0547

  时段: 20241224
    objective_pred: -102765
    objective_true: 40353.4
    objective_diff: 143118
    objective_diff_pct: 139.27
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.88
    total_binding_change: 9
    worst_forecast_variable: da_price
    worst_forecast_mae: 124.1
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+41.70），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.88
    top1_binding_change: -3
    top1_dual_max_change: 231.54
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.88
    top2_binding_change: 3
    top2_dual_max_change: 291.932
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.609747
    top3_binding_change: 3
    top3_dual_max_change: 32.4369

  时段: 20241225
    objective_pred: 202255
    objective_true: 173135
    objective_diff: -29120.1
    objective_diff_pct: -14.4
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 2
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.82
    total_binding_change: 6
    worst_forecast_variable: da_price
    worst_forecast_mae: 104.99
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（-19.54），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.82
    top1_binding_change: -2
    top1_dual_max_change: 278.678
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.617956
    top2_binding_change: 2
    top2_dual_max_change: 49.4891
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.441995
    top3_binding_change: 2
    top3_dual_max_change: 5.49879

[目标影响 Top 6 时段详细归因报告]

------------------------------------------------------------
时段 20241215 详细归因报告 (|目标值差异|=174,622.44)
------------------------------------------------------------

[目标值对比]
  预测场景: -95,571.45
  真实场景: 79,050.99
  差异: +174,622.44 (+182.7%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 1.000 | 优先级: 高
      对偶变化: 最大=246.15, 平均=47.32
      活跃集变化: -7 个时段
      预测场景新增紧约束时段: [8]
      真实场景新增紧约束时段: [2, 3, 4, 5, 6, 7, 11, 14]
      诊断: 对偶乘子最大变化为 246.2，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 7 个时段处于紧约束状态

  [2] positive_curve_penalty_trigger
      敏感性评分: 1.000 | 优先级: 高
      对偶变化: 最大=262.15, 平均=65.16
      活跃集变化: +7 个时段
      预测场景新增紧约束时段: [2, 3, 4, 5, 6, 7, 11, 14]
      真实场景新增紧约束时段: [8]
      诊断: 对偶乘子最大变化为 262.1，预测误差显著改变了该约束的边际价值；预测场景比真实场景多 7 个时段处于紧约束状态；新增紧约束时段: [2, 3, 4, 5, 6, 7, 11, 14]

  [3] excess_penalty_trigger
      敏感性评分: 0.717 | 优先级: 高
      对偶变化: 最大=29.13, 平均=7.24
      活跃集变化: +7 个时段
      预测场景新增紧约束时段: [2, 3, 4, 5, 6, 7, 11, 14]
      真实场景新增紧约束时段: [8]
      诊断: 预测场景比真实场景多 7 个时段处于紧约束状态；新增紧约束时段: [2, 3, 4, 5, 6, 7, 11, 14]

  [4] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=246.15, 平均=47.32
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 246.2，预测误差显著改变了该约束的边际价值

  [5] total_bid_quantity
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=246.15, 平均=54.56
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 246.2，预测误差显著改变了该约束的边际价值

[决策变化归因]

  Q_bid_seg:
    最大变化: 74.40, 平均变化: 26.60
    主导约束: positive_curve_penalty_trigger (贡献占比 24.3%)

  Q_bid:
    最大变化: 148.80, 平均变化: 53.20
    主导约束: positive_curve_penalty_trigger (贡献占比 44.8%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 74.40, 平均变化: 26.60
    主导约束: positive_curve_penalty_trigger (贡献占比 24.3%)

  Q_LT_clear:
    最大变化: 148.80, 平均变化: 53.20
    主导约束: positive_curve_penalty_trigger (贡献占比 44.8%)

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
    最大变化: 100.26, 平均变化: 35.90
    主导约束: positive_curve_penalty_trigger (贡献占比 44.9%)

[改进建议]
  展示前 7 / 7 条建议

  🔴 [高] deficit_penalty_trigger (敏感性=1.000)
    依据: 真实场景额外紧约束 7 个时段（时段 [2, 3, 4, 5, 6, 7, 11, 14]），预测误差掩盖了该约束的必要性
    依据: 对偶乘子最大变化 246.2，平均变化 47.3，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+59.34，MAE=119.93
    -> [收紧约束] 在 deficit_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [目标函数改进] 在目标函数中引入与 deficit_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +59.34）；在 deficit_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🔴 [高] positive_curve_penalty_trigger (敏感性=1.000)
    依据: 预测场景额外紧约束 7 个时段（时段 [2, 3, 4, 5, 6, 7, 11, 14]），预测误差导致约束被过早触发
    依据: 对偶乘子最大变化 262.1，平均变化 65.2，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+59.34，MAE=119.93
    -> [放宽约束] 适度放宽 positive_curve_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [目标函数改进] 在目标函数中引入与 positive_curve_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +59.34）；在 positive_curve_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🔴 [高] excess_penalty_trigger (敏感性=0.717)
    依据: 预测场景额外紧约束 7 个时段（时段 [2, 3, 4, 5, 6, 7, 11, 14]），预测误差导致约束被过早触发
    依据: 相关预测误差: da_price，偏差=+59.34，MAE=119.93
    -> [放宽约束] 适度放宽 excess_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [非对称约束] da_price 存在系统性高估（偏差 +59.34）；在 excess_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] segment_clear_ge_bid_minus_big_m (敏感性=0.400)
    依据: 对偶乘子最大变化 246.2，平均变化 47.3，预测误差显著改变了该约束的边际价值
    -> [目标函数改进] 在目标函数中引入与 segment_clear_ge_bid_minus_big_m 相关的鲁棒性惩罚项，降低对预测误差的敏感性

  🟢 [低] total_bid_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 246.2，平均变化 54.6，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+59.34，MAE=119.93
    -> [目标函数改进] 在目标函数中引入与 total_bid_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +59.34）；在 total_bid_quantity 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] total_clear_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 246.2，平均变化 54.6，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+59.34，MAE=119.93
    -> [目标函数改进] 在目标函数中引入与 total_clear_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +59.34）；在 total_clear_quantity 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.300)

[总体诊断]
  高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger', 'excess_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+59.34），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20241224 详细归因报告 (|目标值差异|=143,118.00)
------------------------------------------------------------

[目标值对比]
  预测场景: -102,764.56
  真实场景: 40,353.44
  差异: +143,118.00 (+139.3%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 0.880 | 优先级: 高
      对偶变化: 最大=231.54, 平均=54.85
      活跃集变化: -3 个时段
      预测场景新增紧约束时段: [4, 6]
      真实场景新增紧约束时段: [0, 1, 5, 12, 13]
      诊断: 对偶乘子最大变化为 231.5，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 3 个时段处于紧约束状态

  [2] positive_curve_penalty_trigger
      敏感性评分: 0.880 | 优先级: 高
      对偶变化: 最大=291.93, 平均=62.55
      活跃集变化: +3 个时段
      预测场景新增紧约束时段: [0, 1, 5, 12, 13]
      真实场景新增紧约束时段: [4, 6]
      诊断: 对偶乘子最大变化为 291.9，预测误差显著改变了该约束的边际价值；预测场景比真实场景多 3 个时段处于紧约束状态；新增紧约束时段: [0, 1, 5, 12, 13]

  [3] excess_penalty_trigger
      敏感性评分: 0.610 | 优先级: 中
      对偶变化: 最大=32.44, 平均=6.95
      活跃集变化: +3 个时段
      预测场景新增紧约束时段: [0, 1, 5, 12, 13]
      真实场景新增紧约束时段: [4, 6]
      诊断: 预测场景比真实场景多 3 个时段处于紧约束状态；新增紧约束时段: [0, 1, 5, 12, 13]

  [4] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=231.54, 平均=54.85
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 231.5，预测误差显著改变了该约束的边际价值

  [5] total_bid_quantity
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=231.54, 平均=61.80
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 231.5，预测误差显著改变了该约束的边际价值

[决策变化归因]

  Q_bid_seg:
    最大变化: 76.38, 平均变化: 21.37
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 28.3%)

  Q_bid:
    最大变化: 152.77, 平均变化: 42.75
    主导约束: positive_curve_penalty_trigger (贡献占比 29.2%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 76.38, 平均变化: 21.37
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 28.3%)

  Q_LT_clear:
    最大变化: 152.77, 平均变化: 42.75
    主导约束: positive_curve_penalty_trigger (贡献占比 29.2%)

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
    最大变化: 103.27, 平均变化: 28.78
    主导约束: positive_curve_penalty_trigger (贡献占比 29.0%)

[改进建议]
  展示前 7 / 7 条建议

  🔴 [高] deficit_penalty_trigger (敏感性=0.880)
    依据: 真实场景额外紧约束 3 个时段（时段 [0, 1, 5, 12, 13]），预测误差掩盖了该约束的必要性
    依据: 对偶乘子最大变化 231.5，平均变化 54.8，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+41.70，MAE=124.10
    -> [收紧约束] 在 deficit_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [目标函数改进] 在目标函数中引入与 deficit_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +41.70）；在 deficit_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🔴 [高] positive_curve_penalty_trigger (敏感性=0.880)
    依据: 预测场景额外紧约束 3 个时段（时段 [0, 1, 5, 12, 13]），预测误差导致约束被过早触发
    依据: 对偶乘子最大变化 291.9，平均变化 62.5，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+41.70，MAE=124.10
    -> [放宽约束] 适度放宽 positive_curve_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [目标函数改进] 在目标函数中引入与 positive_curve_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +41.70）；在 positive_curve_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟡 [中] excess_penalty_trigger (敏感性=0.610)
    依据: 预测场景额外紧约束 3 个时段（时段 [0, 1, 5, 12, 13]），预测误差导致约束被过早触发
    依据: 相关预测误差: da_price，偏差=+41.70，MAE=124.10
    -> [放宽约束] 适度放宽 excess_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [非对称约束] da_price 存在系统性高估（偏差 +41.70）；在 excess_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] segment_clear_ge_bid_minus_big_m (敏感性=0.400)
    依据: 对偶乘子最大变化 231.5，平均变化 54.8，预测误差显著改变了该约束的边际价值
    -> [目标函数改进] 在目标函数中引入与 segment_clear_ge_bid_minus_big_m 相关的鲁棒性惩罚项，降低对预测误差的敏感性

  🟢 [低] total_bid_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 231.5，平均变化 61.8，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+41.70，MAE=124.10
    -> [目标函数改进] 在目标函数中引入与 total_bid_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +41.70）；在 total_bid_quantity 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] total_clear_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 231.5，平均变化 61.8，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+41.70，MAE=124.10
    -> [目标函数改进] 在目标函数中引入与 total_clear_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +41.70）；在 total_clear_quantity 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.300)

[总体诊断]
  高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+41.70），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20241219 详细归因报告 (|目标值差异|=143,078.65)
------------------------------------------------------------

[目标值对比]
  预测场景: -284,774.56
  真实场景: -141,695.91
  差异: +143,078.65 (+50.2%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 0.760 | 优先级: 高
      对偶变化: 最大=139.93, 平均=24.85
      活跃集变化: -1 个时段
      预测场景新增紧约束时段: [6]
      真实场景新增紧约束时段: [22, 23]
      诊断: 对偶乘子最大变化为 139.9，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 1 个时段处于紧约束状态

  [2] positive_curve_penalty_trigger
      敏感性评分: 0.760 | 优先级: 高
      对偶变化: 最大=236.23, 平均=60.69
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [22, 23]
      真实场景新增紧约束时段: [6]
      诊断: 对偶乘子最大变化为 236.2，预测误差显著改变了该约束的边际价值；预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [22, 23]

  [3] excess_penalty_trigger
      敏感性评分: 0.465 | 优先级: 中
      对偶变化: 最大=26.25, 平均=6.74
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [22, 23]
      真实场景新增紧约束时段: [6]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [22, 23]

  [4] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=139.93, 平均=24.85
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 139.9，预测误差显著改变了该约束的边际价值

  [5] total_bid_quantity
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=140.72, 平均=31.59
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 140.7，预测误差显著改变了该约束的边际价值

[决策变化归因]

  Q_bid_seg:
    最大变化: 78.71, 平均变化: 10.10
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 76.4%)

  Q_bid:
    最大变化: 157.43, 平均变化: 20.20
    主导约束: total_bid_quantity (贡献占比 28.3%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 78.71, 平均变化: 10.10
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 76.4%)

  Q_LT_clear:
    最大变化: 157.43, 平均变化: 20.20
    主导约束: total_bid_quantity (贡献占比 28.3%)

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
    最大变化: 107.01, 平均变化: 13.44
    主导约束: total_bid_quantity (贡献占比 28.5%)

[改进建议]
  展示前 7 / 7 条建议

  🔴 [高] deficit_penalty_trigger (敏感性=0.760)
    依据: 真实场景额外紧约束 1 个时段（时段 [22, 23]），预测误差掩盖了该约束的必要性
    依据: 对偶乘子最大变化 139.9，平均变化 24.9，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+50.68，MAE=91.25
    -> [收紧约束] 在 deficit_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [目标函数改进] 在目标函数中引入与 deficit_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +50.68）；在 deficit_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🔴 [高] positive_curve_penalty_trigger (敏感性=0.760)
    依据: 预测场景额外紧约束 1 个时段（时段 [22, 23]），预测误差导致约束被过早触发
    依据: 对偶乘子最大变化 236.2，平均变化 60.7，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+50.68，MAE=91.25
    -> [放宽约束] 适度放宽 positive_curve_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [目标函数改进] 在目标函数中引入与 positive_curve_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +50.68）；在 positive_curve_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟡 [中] excess_penalty_trigger (敏感性=0.465)
    依据: 预测场景额外紧约束 1 个时段（时段 [22, 23]），预测误差导致约束被过早触发
    依据: 相关预测误差: da_price，偏差=+50.68，MAE=91.25
    -> [放宽约束] 适度放宽 excess_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [非对称约束] da_price 存在系统性高估（偏差 +50.68）；在 excess_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] segment_clear_ge_bid_minus_big_m (敏感性=0.400)
    依据: 对偶乘子最大变化 139.9，平均变化 24.9，预测误差显著改变了该约束的边际价值
    -> [目标函数改进] 在目标函数中引入与 segment_clear_ge_bid_minus_big_m 相关的鲁棒性惩罚项，降低对预测误差的敏感性

  🟢 [低] total_bid_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 140.7，平均变化 31.6，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+50.68，MAE=91.25
    -> [目标函数改进] 在目标函数中引入与 total_bid_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +50.68）；在 total_bid_quantity 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] total_clear_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 140.7，平均变化 31.6，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+50.68，MAE=91.25
    -> [目标函数改进] 在目标函数中引入与 total_clear_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +50.68）；在 total_clear_quantity 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.300)

[总体诊断]
  高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+50.68），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20241221 详细归因报告 (|目标值差异|=135,581.02)
------------------------------------------------------------

[目标值对比]
  预测场景: -56,125.94
  真实场景: 79,455.08
  差异: +135,581.02 (+241.6%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 1.000 | 优先级: 高
      对偶变化: 最大=122.61, 平均=51.52
      活跃集变化: -7 个时段
      预测场景新增紧约束时段: [8]
      真实场景新增紧约束时段: [2, 3, 4, 6, 7, 9, 22, 23]
      诊断: 对偶乘子最大变化为 122.6，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 7 个时段处于紧约束状态

  [2] positive_curve_penalty_trigger
      敏感性评分: 1.000 | 优先级: 高
      对偶变化: 最大=187.56, 平均=48.66
      活跃集变化: +7 个时段
      预测场景新增紧约束时段: [2, 3, 4, 6, 7, 9, 22, 23]
      真实场景新增紧约束时段: [8]
      诊断: 对偶乘子最大变化为 187.6，预测误差显著改变了该约束的边际价值；预测场景比真实场景多 7 个时段处于紧约束状态；新增紧约束时段: [2, 3, 4, 6, 7, 9, 22, 23]

  [3] excess_penalty_trigger
      敏感性评分: 0.683 | 优先级: 中
      对偶变化: 最大=20.84, 平均=5.41
      活跃集变化: +7 个时段
      预测场景新增紧约束时段: [2, 3, 4, 6, 7, 9, 22, 23]
      真实场景新增紧约束时段: [8]
      诊断: 预测场景比真实场景多 7 个时段处于紧约束状态；新增紧约束时段: [2, 3, 4, 6, 7, 9, 22, 23]

  [4] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=122.61, 平均=51.52
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 122.6，预测误差显著改变了该约束的边际价值

  [5] total_bid_quantity
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=130.44, 平均=56.93
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 130.4，预测误差显著改变了该约束的边际价值

[决策变化归因]

  Q_bid_seg:
    最大变化: 77.91, 平均变化: 26.01
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 25.3%)

  Q_bid:
    最大变化: 155.82, 平均变化: 52.02
    主导约束: positive_curve_penalty_trigger (贡献占比 24.0%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 77.91, 平均变化: 26.01
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 25.3%)

  Q_LT_clear:
    最大变化: 155.82, 平均变化: 52.02
    主导约束: positive_curve_penalty_trigger (贡献占比 24.0%)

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
    最大变化: 105.41, 平均变化: 35.00
    主导约束: positive_curve_penalty_trigger (贡献占比 24.1%)

[改进建议]
  展示前 7 / 7 条建议

  🔴 [高] deficit_penalty_trigger (敏感性=1.000)
    依据: 真实场景额外紧约束 7 个时段（时段 [2, 3, 4, 6, 7, 9, 22, 23]），预测误差掩盖了该约束的必要性
    依据: 对偶乘子最大变化 122.6，平均变化 51.5，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+52.30，MAE=104.38
    -> [收紧约束] 在 deficit_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [目标函数改进] 在目标函数中引入与 deficit_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +52.30）；在 deficit_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🔴 [高] positive_curve_penalty_trigger (敏感性=1.000)
    依据: 预测场景额外紧约束 7 个时段（时段 [2, 3, 4, 6, 7, 9, 22, 23]），预测误差导致约束被过早触发
    依据: 对偶乘子最大变化 187.6，平均变化 48.7，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+52.30，MAE=104.38
    -> [放宽约束] 适度放宽 positive_curve_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [目标函数改进] 在目标函数中引入与 positive_curve_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +52.30）；在 positive_curve_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟡 [中] excess_penalty_trigger (敏感性=0.683)
    依据: 预测场景额外紧约束 7 个时段（时段 [2, 3, 4, 6, 7, 9, 22, 23]），预测误差导致约束被过早触发
    依据: 相关预测误差: da_price，偏差=+52.30，MAE=104.38
    -> [放宽约束] 适度放宽 excess_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [非对称约束] da_price 存在系统性高估（偏差 +52.30）；在 excess_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] segment_clear_ge_bid_minus_big_m (敏感性=0.400)
    依据: 对偶乘子最大变化 122.6，平均变化 51.5，预测误差显著改变了该约束的边际价值
    -> [目标函数改进] 在目标函数中引入与 segment_clear_ge_bid_minus_big_m 相关的鲁棒性惩罚项，降低对预测误差的敏感性

  🟢 [低] total_bid_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 130.4，平均变化 56.9，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+52.30，MAE=104.38
    -> [目标函数改进] 在目标函数中引入与 total_bid_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +52.30）；在 total_bid_quantity 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] total_clear_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 130.4，平均变化 56.9，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+52.30，MAE=104.38
    -> [目标函数改进] 在目标函数中引入与 total_clear_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +52.30）；在 total_clear_quantity 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.300)

[总体诊断]
  高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+52.30），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20241220 详细归因报告 (|目标值差异|=124,360.71)
------------------------------------------------------------

[目标值对比]
  预测场景: 4,620.06
  真实场景: 128,980.77
  差异: +124,360.71 (+2691.8%)

[约束敏感性排名 (Top 5)]

  [1] positive_curve_penalty_trigger
      敏感性评分: 1.000 | 优先级: 高
      对偶变化: 最大=257.23, 平均=44.38
      活跃集变化: +8 个时段
      预测场景新增紧约束时段: [0, 2, 3, 4, 5, 12, 15, 16]
      诊断: 对偶乘子最大变化为 257.2，预测误差显著改变了该约束的边际价值；预测场景比真实场景多 8 个时段处于紧约束状态；新增紧约束时段: [0, 2, 3, 4, 5, 12, 15, 16]

  [2] deficit_penalty_trigger
      敏感性评分: 1.000 | 优先级: 高
      对偶变化: 最大=192.17, 平均=72.28
      活跃集变化: -8 个时段
      真实场景新增紧约束时段: [0, 2, 3, 4, 5, 12, 15, 16]
      诊断: 对偶乘子最大变化为 192.2，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 8 个时段处于紧约束状态

  [3] excess_penalty_trigger
      敏感性评分: 0.714 | 优先级: 高
      对偶变化: 最大=28.58, 平均=4.93
      活跃集变化: +8 个时段
      预测场景新增紧约束时段: [0, 2, 3, 4, 5, 12, 15, 16]
      诊断: 预测场景比真实场景多 8 个时段处于紧约束状态；新增紧约束时段: [0, 2, 3, 4, 5, 12, 15, 16]

  [4] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=192.17, 平均=72.28
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 192.2，预测误差显著改变了该约束的边际价值

  [5] total_bid_quantity
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=192.17, 平均=77.21
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 192.2，预测误差显著改变了该约束的边际价值

[决策变化归因]

  Q_bid_seg:
    最大变化: 78.55, 平均变化: 24.01
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 30.8%)

  Q_bid:
    最大变化: 157.10, 平均变化: 48.03
    主导约束: positive_curve_penalty_trigger (贡献占比 27.5%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 78.55, 平均变化: 24.01
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 30.8%)

  Q_LT_clear:
    最大变化: 157.10, 平均变化: 48.03
    主导约束: positive_curve_penalty_trigger (贡献占比 27.5%)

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
    最大变化: 106.10, 平均变化: 32.19
    主导约束: positive_curve_penalty_trigger (贡献占比 27.7%)

[改进建议]
  展示前 6 / 6 条建议

  🔴 [高] positive_curve_penalty_trigger (敏感性=1.000)
    依据: 预测场景额外紧约束 8 个时段（时段 [0, 2, 3, 4, 5, 12, 15, 16]），预测误差导致约束被过早触发
    依据: 对偶乘子最大变化 257.2，平均变化 44.4，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+43.27，MAE=121.37
    -> [放宽约束] 适度放宽 positive_curve_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [目标函数改进] 在目标函数中引入与 positive_curve_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +43.27）；在 positive_curve_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🔴 [高] deficit_penalty_trigger (敏感性=1.000)
    依据: 真实场景额外紧约束 8 个时段（时段 [0, 2, 3, 4, 5, 12, 15, 16]），预测误差掩盖了该约束的必要性
    依据: 对偶乘子最大变化 192.2，平均变化 72.3，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+43.27，MAE=121.37
    -> [收紧约束] 在 deficit_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [目标函数改进] 在目标函数中引入与 deficit_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +43.27）；在 deficit_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🔴 [高] excess_penalty_trigger (敏感性=0.714)
    依据: 预测场景额外紧约束 8 个时段（时段 [0, 2, 3, 4, 5, 12, 15, 16]），预测误差导致约束被过早触发
    依据: 相关预测误差: da_price，偏差=+43.27，MAE=121.37
    -> [放宽约束] 适度放宽 excess_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [非对称约束] da_price 存在系统性高估（偏差 +43.27）；在 excess_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] segment_clear_ge_bid_minus_big_m (敏感性=0.400)
    依据: 对偶乘子最大变化 192.2，平均变化 72.3，预测误差显著改变了该约束的边际价值
    -> [目标函数改进] 在目标函数中引入与 segment_clear_ge_bid_minus_big_m 相关的鲁棒性惩罚项，降低对预测误差的敏感性

  🟢 [低] total_bid_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 192.2，平均变化 77.2，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+43.27，MAE=121.37
    -> [目标函数改进] 在目标函数中引入与 total_bid_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +43.27）；在 total_bid_quantity 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] total_clear_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 192.2，平均变化 77.2，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+43.27，MAE=121.37
    -> [目标函数改进] 在目标函数中引入与 total_clear_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +43.27）；在 total_clear_quantity 中引入非对称裕量，为高估留出更多缓冲

[总体诊断]
  高敏感约束: ['positive_curve_penalty_trigger', 'deficit_penalty_trigger', 'excess_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+43.27），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20241216 详细归因报告 (|目标值差异|=93,723.64)
------------------------------------------------------------

[目标值对比]
  预测场景: -722,999.88
  真实场景: -629,276.24
  差异: +93,723.64 (+13.0%)

[约束敏感性排名 (Top 5)]

  [1] positive_curve_penalty_trigger
      敏感性评分: 0.760 | 优先级: 高
      对偶变化: 最大=204.77, 平均=68.79
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [1, 2, 12]
      真实场景新增紧约束时段: [3, 10]
      诊断: 对偶乘子最大变化为 204.8，预测误差显著改变了该约束的边际价值；预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [1, 2, 12]

  [2] deficit_penalty_trigger
      敏感性评分: 0.642 | 优先级: 中
      对偶变化: 最大=70.40, 平均=11.00
      活跃集变化: -1 个时段
      预测场景新增紧约束时段: [3, 10]
      真实场景新增紧约束时段: [1, 2, 12]
      诊断: 对偶乘子最大变化为 70.4，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 1 个时段处于紧约束状态

  [3] excess_penalty_trigger
      敏感性评分: 0.451 | 优先级: 中
      对偶变化: 最大=22.75, 平均=7.64
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [1, 2, 12]
      真实场景新增紧约束时段: [3, 10]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [1, 2, 12]

  [4] negative_curve_penalty_trigger
      敏感性评分: 0.300 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] total_bid_quantity
      敏感性评分: 0.286 | 优先级: 低
      对偶变化: 最大=71.47, 平均=18.65
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 71.5，预测误差显著改变了该约束的边际价值

[决策变化归因]

  Q_bid_seg:
    最大变化: 79.06, 平均变化: 16.02
    主导约束: positive_curve_penalty_trigger (贡献占比 48.7%)

  Q_bid:
    最大变化: 158.13, 平均变化: 32.04
    主导约束: positive_curve_penalty_trigger (贡献占比 23.4%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 79.06, 平均变化: 16.02
    主导约束: positive_curve_penalty_trigger (贡献占比 48.7%)

  Q_LT_clear:
    最大变化: 158.13, 平均变化: 32.04
    主导约束: positive_curve_penalty_trigger (贡献占比 23.4%)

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
    最大变化: 106.59, 平均变化: 21.33
    主导约束: positive_curve_penalty_trigger (贡献占比 23.0%)

[改进建议]
  展示前 4 / 4 条建议

  🔴 [高] positive_curve_penalty_trigger (敏感性=0.760)
    依据: 预测场景额外紧约束 1 个时段（时段 [1, 2, 12]），预测误差导致约束被过早触发
    依据: 对偶乘子最大变化 204.8，平均变化 68.8，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+26.88，MAE=85.05
    -> [放宽约束] 适度放宽 positive_curve_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [目标函数改进] 在目标函数中引入与 positive_curve_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +26.88）；在 positive_curve_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟡 [中] deficit_penalty_trigger (敏感性=0.642)
    依据: 真实场景额外紧约束 1 个时段（时段 [1, 2, 12]），预测误差掩盖了该约束的必要性
    依据: 对偶乘子最大变化 70.4，平均变化 11.0，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: forecast_load，偏差=+1.50，MAE=2.16
    -> [收紧约束] 在 deficit_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [目标函数改进] 在目标函数中引入与 deficit_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] forecast_load 存在系统性高估（偏差 +1.50）；在 deficit_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟡 [中] excess_penalty_trigger (敏感性=0.451)
    依据: 预测场景额外紧约束 1 个时段（时段 [1, 2, 12]），预测误差导致约束被过早触发
    依据: 相关预测误差: da_price，偏差=+26.88，MAE=85.05
    -> [放宽约束] 适度放宽 excess_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [非对称约束] da_price 存在系统性高估（偏差 +26.88）；在 excess_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.300)

[总体诊断]
  高敏感约束: ['positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+26.88），是约束敏感性的主要触发因素

[其余时段 Top 150 约束归因汇总]
  汇总自 8 个其余时段；按平均敏感性展示前 16 / 16 个约束。

  [1] deficit_penalty_trigger
    平均敏感性: 0.850 | 最大敏感性: 1.000 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 44,607.97
    平均变化: 对偶最大=188.390, 对偶平均=40.749, 活跃集=2.625, 松弛最大比=154544757.071, 松弛平均比=12966307.070
    优先级计数: 高=8, 中=0, 低=0
    代表性诊断: 对偶乘子最大变化为 170.9，预测误差显著改变了该约束的边际价值；预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [1, 4, 13]
    代表性建议: 约束可能过紧，建议适度放宽；高优先级改进项
    示例时段: ['20241218', '20241214', '20241217', '20241222', '20241225']

  [2] positive_curve_penalty_trigger
    平均敏感性: 0.825 | 最大敏感性: 1.000 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 44,607.97
    平均变化: 对偶最大=216.569, 对偶平均=51.720, 活跃集=2.625, 松弛最大比=37117115.355, 松弛平均比=4801164.876
    优先级计数: 高=7, 中=1, 低=0
    代表性诊断: 对偶乘子最大变化为 323.6，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 1 个时段处于紧约束状态
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量；高优先级改进项
    示例时段: ['20241218', '20241214', '20241217', '20241222', '20241225']

  [3] excess_penalty_trigger
    平均敏感性: 0.546 | 最大敏感性: 0.727 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 44,607.97
    平均变化: 对偶最大=24.063, 对偶平均=5.747, 活跃集=2.625, 松弛最大比=115805399.379, 松弛平均比=14979634.218
    优先级计数: 高=1, 中=7, 低=0
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20241218', '20241214', '20241217', '20241222', '20241225']

  [4] segment_clear_ge_bid_minus_big_m
    平均敏感性: 0.400 | 最大敏感性: 0.400 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 44,607.97
    平均变化: 对偶最大=188.390, 对偶平均=40.749, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 对偶乘子最大变化为 170.9，预测误差显著改变了该约束的边际价值
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241218', '20241214', '20241217', '20241222', '20241225']

  [5] total_bid_quantity
    平均敏感性: 0.400 | 最大敏感性: 0.400 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 44,607.97
    平均变化: 对偶最大=192.530, 对偶平均=46.496, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 对偶乘子最大变化为 173.3，预测误差显著改变了该约束的边际价值
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241218', '20241214', '20241217', '20241222', '20241225']

  [6] total_clear_quantity
    平均敏感性: 0.400 | 最大敏感性: 0.400 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 44,607.97
    平均变化: 对偶最大=192.530, 对偶平均=46.496, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 对偶乘子最大变化为 173.3，预测误差显著改变了该约束的边际价值
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241218', '20241214', '20241217', '20241222', '20241225']

  [7] negative_curve_penalty_trigger
    平均敏感性: 0.300 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 44,607.97
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=7.769, 松弛平均比=0.784
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241218', '20241214', '20241217', '20241222', '20241225']

  [8] segment_clear_le_bid
    平均敏感性: 0.096 | 最大敏感性: 0.144 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 44,607.97
    平均变化: 对偶最大=24.063, 对偶平均=5.747, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241218', '20241214', '20241217', '20241222', '20241225']

  [9] bid_upper_bound
    平均敏感性: 0.026 | 最大敏感性: 0.028 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 44,607.97
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.088, 松弛平均比=0.017
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241218', '20241214', '20241217', '20241222', '20241225']

  [10] segment_clear_le_binary_bound
    平均敏感性: 0.013 | 最大敏感性: 0.013 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 44,607.97
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.042, 松弛平均比=0.008
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241218', '20241214', '20241217', '20241222', '20241225']

  [11] price_clearing_if_cleared
    平均敏感性: 0.002 | 最大敏感性: 0.003 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 44,607.97
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.007, 松弛平均比=0.002
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241218', '20241214', '20241217', '20241222', '20241225']

  [12] price_clearing_if_not_cleared
    平均敏感性: 0.002 | 最大敏感性: 0.002 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 44,607.97
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.005, 松弛平均比=0.002
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241218', '20241214', '20241217', '20241222', '20241225']

  [13] bid_at_price_cap
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 44,607.97
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241218', '20241214', '20241217', '20241222', '20241225']

  [14] bid_price_lower_bound
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 44,607.97
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241218', '20241214', '20241217', '20241222', '20241225']

  [15] bid_price_upper_bound
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 44,607.97
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241218', '20241214', '20241217', '20241222', '20241225']

  [16] equal_bid_quantity_segments
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 44,607.97
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241218', '20241214', '20241217', '20241222', '20241225']

============================================================
