
============================================================
批量归因分析报告
============================================================

[各时段目标值汇总] (15 个时段)
  20240904: 目标值差异=-23,891.91, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load
  20240905: 目标值差异=-23,896.81, 最敏感约束=positive_curve_penalty_trigger, 最差预测=forecast_load
  20240906: 目标值差异=-41,554.95, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20240907: 目标值差异=-27,436.76, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20240908: 目标值差异=-38,903.56, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20240909: 目标值差异=-531.13, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20240910: 目标值差异=-69,691.74, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20240911: 目标值差异=-61,511.42, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20240912: 目标值差异=-124,998.85, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20240913: 目标值差异=-90,419.98, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20240914: 目标值差异=-100,786.55, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20240915: 目标值差异=-11,531.41, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20240916: 目标值差异=-115,910.22, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20240917: 目标值差异=-14,294.47, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20240918: 目标值差异=-114,572.79, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price

[跨时段优化模型归因]

============================================================
批量归因汇总
============================================================

[跨时段高频敏感约束] (15 个时段)

  deficit_penalty_trigger:
    出现频率: 15/15 (100.0%)
    平均敏感性: 0.866
    平均对偶变化: 233.17
    累计活跃集变化: 65 个时段

  positive_curve_penalty_trigger:
    出现频率: 15/15 (100.0%)
    平均敏感性: 0.867
    平均对偶变化: 186.36
    累计活跃集变化: 65 个时段

  excess_penalty_trigger:
    出现频率: 13/15 (86.7%)
    平均敏感性: 0.628
    平均对偶变化: 21.88
    累计活跃集变化: 64 个时段

[目标值差异统计]
  均值: -57328.84
  标准差: 42539.66
  最大值: -531.13
  最小值: -124998.85

[批量预测偏差汇总]
  da_price: 平均MAE=106.68, 平均RMSE=128.69, 平均MBE=-45.62, 正态比例=0.93, 厚尾比例=0.47, 最差等级=失效
  forecast_load: 平均MAE=4.05, 平均RMSE=5.19, 平均MBE=-0.97, 正态比例=0.93, 厚尾比例=0.80, 最差等级=失效
  lt_price: 平均MAE=1.46, 平均RMSE=1.63, 平均MBE=-1.03, 正态比例=1.00, 厚尾比例=1.00, 最差等级=可靠

[全时段汇总预测-真实统计分析]

[预测误差统计]
  da_price: MAE=106.68, 偏差=-45.62, MAPE=32.9%
  forecast_load: MAE=4.05, 偏差=-0.97, MAPE=2.3%
  lt_price: MAE=1.46, 偏差=-1.03, MAPE=0.7%

[预测-真实偏差统计分析]
  分析特征数: 3
  RMSE 最差特征: da_price (RMSE=138.01)
  非正态特征: ['da_price', 'forecast_load', 'lt_price']
  厚尾特征: ['da_price', 'forecast_load', 'lt_price']
  不可靠特征: ['da_price']
  展示前 3 / 3 个特征偏差报告

  [特征] da_price
    精度: MAE=106.68, RMSE=138.01, MAPE=32.88%, MBE=-45.62, R2=-3.534
    分布: 标准差=130.25, 偏度=+0.14, 峰度=-0.20, Shapiro-Wilk检验 p=0.0052, 正态=False
    分位数: P5=-260.15, P50=-29.76, P95=187.33, 厚尾=True (极端比例=6.11%)
    时序: 序列相关=False, 趋势=退化 (+9.28)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=32.88%, 方向准确率=62.50%
    可用性: 失效 | 方向性完全失效，参考意义为零 | 建议: 停用该信号，切换至基于规则的决策逻辑

  [特征] forecast_load
    精度: MAE=4.05, RMSE=9.73, MAPE=2.28%, MBE=-0.97, R2=0.698
    分布: 标准差=9.68, 偏度=-3.61, 峰度=+20.49, Shapiro-Wilk检验 p=0.0000, 正态=False
    分位数: P5=-18.34, P50=0.78, P95=4.72, 厚尾=True (极端比例=5.83%)
    时序: 序列相关=True, 趋势=改善 (-2.73)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=2.28%, 方向准确率=93.33%
    可用性: 可靠 | R²满足决策参考信号要求 | 建议: 可用于辅助决策判断

  [特征] lt_price
    精度: MAE=1.46, RMSE=1.63, MAPE=0.67%, MBE=-1.03, R2=1.000
    分布: 标准差=1.27, 偏度=+0.80, 峰度=+0.13, Shapiro-Wilk检验 p=0.0000, 正态=False
    分位数: P5=-2.78, P50=-1.26, P95=1.66, 厚尾=True (极端比例=8.06%)
    时序: 序列相关=True, 趋势=稳定 (-0.08)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=0.67%, 方向准确率=98.33%
    可用性: 可靠 | R²满足决策参考信号要求 | 建议: 可用于辅助决策判断

[批量汇总明细行]

  时段: 20240904
    objective_pred: -152807
    objective_true: -176699
    objective_diff: -23891.9
    objective_diff_pct: -15.64
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 3
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.481
    total_binding_change: 6
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 23.09
    overall_diagnosis: forecast_load 系统性偏差最大（-15.06），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.48098
    top1_binding_change: 2
    top1_dual_max_change: 15.245
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.4713
    top2_binding_change: -2
    top2_dual_max_change: 12.825
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.4257
    top3_binding_change: -2
    top3_dual_max_change: 1.425

  时段: 20240905
    objective_pred: -173277
    objective_true: -197174
    objective_diff: -23896.8
    objective_diff_pct: -13.79
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 2
    top_sensitive_constraint: positive_curve_penalty_trigger
    top_sensitivity_score: 0.427
    total_binding_change: 3
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 16.88
    overall_diagnosis: forecast_load 系统性偏差最大（-11.92），是约束敏感性的主要触发因素
    top1_constraint: positive_curve_penalty_trigger
    top1_sensitivity: 0.427274
    top1_binding_change: -1
    top1_dual_max_change: 16.8184
    top2_constraint: deficit_penalty_trigger
    top2_sensitivity: 0.410827
    top2_binding_change: 1
    top2_dual_max_change: 12.7068
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.367475
    top3_binding_change: -1
    top3_dual_max_change: 1.86872

  时段: 20240906
    objective_pred: -70882.9
    objective_true: -112438
    objective_diff: -41554.9
    objective_diff_pct: -58.62
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 1
    total_binding_change: 18
    worst_forecast_variable: da_price
    worst_forecast_mae: 153.8
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger', 'excess_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（-53.43），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 1
    top1_binding_change: 6
    top1_dual_max_change: 293.368
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 1
    top2_binding_change: -6
    top2_dual_max_change: 261.381
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.716169
    top3_binding_change: -6
    top3_dual_max_change: 29.0423

  时段: 20240907
    objective_pred: -161741
    objective_true: -189178
    objective_diff: -27436.8
    objective_diff_pct: -16.96
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.94
    total_binding_change: 12
    worst_forecast_variable: da_price
    worst_forecast_mae: 122.82
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（-41.11），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.94
    top1_binding_change: 4
    top1_dual_max_change: 243.543
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.94
    top2_binding_change: -4
    top2_dual_max_change: 222.329
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.638813
    top3_binding_change: -4
    top3_dual_max_change: 24.7032

  时段: 20240908
    objective_pred: -59753.9
    objective_true: -98657.4
    objective_diff: -38903.6
    objective_diff_pct: -65.11
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.82
    total_binding_change: 6
    worst_forecast_variable: da_price
    worst_forecast_mae: 130.2
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（-41.04），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.82
    top1_binding_change: 2
    top1_dual_max_change: 267.833
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.82
    top2_binding_change: -2
    top2_dual_max_change: 239.427
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.526412
    top3_binding_change: -2
    top3_dual_max_change: 26.603

  时段: 20240909
    objective_pred: -162819
    objective_true: -163350
    objective_diff: -531.13
    objective_diff_pct: -0.33
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.76
    total_binding_change: 3
    worst_forecast_variable: da_price
    worst_forecast_mae: 111.28
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（-28.04），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 283.818
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.76
    top2_binding_change: -1
    top2_dual_max_change: 213.256
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.454781
    top3_binding_change: -1
    top3_dual_max_change: 23.6952

  时段: 20240910
    objective_pred: -230792
    objective_true: -300484
    objective_diff: -69691.7
    objective_diff_pct: -30.2
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.94
    total_binding_change: 12
    worst_forecast_variable: da_price
    worst_forecast_mae: 140.17
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（-48.25），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.94
    top1_binding_change: 4
    top1_dual_max_change: 312.515
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.94
    top2_binding_change: -4
    top2_dual_max_change: 196.659
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.627404
    top3_binding_change: -4
    top3_dual_max_change: 21.851

  时段: 20240911
    objective_pred: -84175.2
    objective_true: -145687
    objective_diff: -61511.4
    objective_diff_pct: -73.08
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.94
    total_binding_change: 12
    worst_forecast_variable: da_price
    worst_forecast_mae: 100.47
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（-46.04），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.94
    top1_binding_change: 4
    top1_dual_max_change: 237.847
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.94
    top2_binding_change: -4
    top2_dual_max_change: 171.389
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.616173
    top3_binding_change: -4
    top3_dual_max_change: 19.0433

  时段: 20240912
    objective_pred: 22730.2
    objective_true: -102269
    objective_diff: -124999
    objective_diff_pct: -549.93
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 1
    total_binding_change: 30
    worst_forecast_variable: da_price
    worst_forecast_mae: 114.91
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger', 'excess_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（-79.25），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 1
    top1_binding_change: 10
    top1_dual_max_change: 241.548
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 1
    top2_binding_change: -10
    top2_dual_max_change: 257.689
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.714528
    top3_binding_change: -10
    top3_dual_max_change: 28.6321

  时段: 20240913
    objective_pred: -152811
    objective_true: -243231
    objective_diff: -90420
    objective_diff_pct: -59.17
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 1
    total_binding_change: 24
    worst_forecast_variable: da_price
    worst_forecast_mae: 106.18
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（-55.96），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 1
    top1_binding_change: 8
    top1_dual_max_change: 160.38
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 1
    top2_binding_change: -8
    top2_dual_max_change: 197.211
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.687649
    top3_binding_change: -8
    top3_dual_max_change: 21.9123

  时段: 20240914
    objective_pred: -41918.5
    objective_true: -142705
    objective_diff: -100787
    objective_diff_pct: -240.43
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 1
    total_binding_change: 18
    worst_forecast_variable: da_price
    worst_forecast_mae: 118.89
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（-66.47），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 1
    top1_binding_change: 6
    top1_dual_max_change: 242.437
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 1
    top2_binding_change: -6
    top2_dual_max_change: 201.127
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.68939
    top3_binding_change: -6
    top3_dual_max_change: 22.3474

  时段: 20240915
    objective_pred: -87642.9
    objective_true: -99174.3
    objective_diff: -11531.4
    objective_diff_pct: -13.16
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 2
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.7
    total_binding_change: 0
    worst_forecast_variable: da_price
    worst_forecast_mae: 102.68
    overall_diagnosis: da_price 系统性偏差最大（-29.20），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.7
    top1_binding_change: 0
    top1_dual_max_change: 223.615
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.7
    top2_binding_change: 0
    top2_dual_max_change: 219.258
    top3_constraint: segment_clear_ge_bid_minus_big_m
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 223.615

  时段: 20240916
    objective_pred: -28395.4
    objective_true: -144306
    objective_diff: -115910
    objective_diff_pct: -408.2
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 1
    total_binding_change: 15
    worst_forecast_variable: da_price
    worst_forecast_mae: 123.77
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（-76.66），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 1
    top1_binding_change: 5
    top1_dual_max_change: 320.076
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 1
    top2_binding_change: -5
    top2_dual_max_change: 173.592
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.677152
    top3_binding_change: -5
    top3_dual_max_change: 19.288

  时段: 20240917
    objective_pred: -89465.1
    objective_true: -103760
    objective_diff: -14294.5
    objective_diff_pct: -15.98
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 1
    total_binding_change: 15
    worst_forecast_variable: da_price
    worst_forecast_mae: 129.51
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger', 'excess_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（-34.89），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 1
    top1_binding_change: 5
    top1_dual_max_change: 296.518
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 1
    top2_binding_change: -5
    top2_dual_max_change: 225.53
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.700236
    top3_binding_change: -5
    top3_dual_max_change: 25.0589

  时段: 20240918
    objective_pred: -47980.9
    objective_true: -162554
    objective_diff: -114573
    objective_diff_pct: -238.79
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 1
    total_binding_change: 21
    worst_forecast_variable: da_price
    worst_forecast_mae: 134.61
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（-78.57），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 1
    top1_binding_change: 7
    top1_dual_max_change: 346.15
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 1
    top2_binding_change: -7
    top2_dual_max_change: 186.977
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.683101
    top3_binding_change: -7
    top3_dual_max_change: 20.7752

[目标影响 Top 6 时段详细归因报告]

------------------------------------------------------------
时段 20240912 详细归因报告 (|目标值差异|=124,998.85)
------------------------------------------------------------

[目标值对比]
  预测场景: 22,730.16
  真实场景: -102,268.69
  差异: -124,998.85 (-549.9%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 1.000 | 优先级: 高
      对偶变化: 最大=241.55, 平均=68.25
      活跃集变化: +10 个时段
      预测场景新增紧约束时段: [0, 2, 3, 5, 6, 7, 8, 18, 20, 21, 22]
      真实场景新增紧约束时段: [14]
      诊断: 对偶乘子最大变化为 241.5，预测误差显著改变了该约束的边际价值；预测场景比真实场景多 10 个时段处于紧约束状态；新增紧约束时段: [0, 2, 3, 5, 6, 7, 8, 18, 20, 21, 22]

  [2] positive_curve_penalty_trigger
      敏感性评分: 1.000 | 优先级: 高
      对偶变化: 最大=257.69, 平均=40.92
      活跃集变化: -10 个时段
      预测场景新增紧约束时段: [14]
      真实场景新增紧约束时段: [0, 2, 3, 5, 6, 7, 8, 18, 20, 21, 22]
      诊断: 对偶乘子最大变化为 257.7，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 10 个时段处于紧约束状态

  [3] excess_penalty_trigger
      敏感性评分: 0.715 | 优先级: 高
      对偶变化: 最大=28.63, 平均=4.55
      活跃集变化: -10 个时段
      预测场景新增紧约束时段: [14]
      真实场景新增紧约束时段: [0, 2, 3, 5, 6, 7, 8, 18, 20, 21, 22]
      诊断: 真实场景比预测场景多 10 个时段处于紧约束状态

  [4] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=241.55, 平均=68.25
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 241.5，预测误差显著改变了该约束的边际价值

  [5] total_bid_quantity
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=242.75, 平均=72.80
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 242.7，预测误差显著改变了该约束的边际价值

[决策变化归因]

  Q_bid_seg:
    最大变化: 82.10, 平均变化: 36.11
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 40.7%)

  Q_bid:
    最大变化: 164.20, 平均变化: 72.21
    主导约束: total_bid_quantity (贡献占比 25.3%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 82.10, 平均变化: 36.11
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 40.7%)

  Q_LT_clear:
    最大变化: 164.20, 平均变化: 72.21
    主导约束: total_bid_quantity (贡献占比 25.3%)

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
    最大变化: 111.96, 平均变化: 49.01
    主导约束: total_bid_quantity (贡献占比 25.3%)

[改进建议]
  展示前 7 / 7 条建议

  🔴 [高] deficit_penalty_trigger (敏感性=1.000)
    依据: 预测场景额外紧约束 10 个时段（时段 [0, 2, 3, 5, 6, 7, 8, 18, 20, 21, 22]），预测误差导致约束被过早触发
    依据: 对偶乘子最大变化 241.5，平均变化 68.2，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-79.25，MAE=114.91
    -> [放宽约束] 适度放宽 deficit_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [目标函数改进] 在目标函数中引入与 deficit_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -79.25）；在 deficit_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🔴 [高] positive_curve_penalty_trigger (敏感性=1.000)
    依据: 真实场景额外紧约束 10 个时段（时段 [0, 2, 3, 5, 6, 7, 8, 18, 20, 21, 22]），预测误差掩盖了该约束的必要性
    依据: 对偶乘子最大变化 257.7，平均变化 40.9，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-79.25，MAE=114.91
    -> [收紧约束] 在 positive_curve_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [目标函数改进] 在目标函数中引入与 positive_curve_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -79.25）；在 positive_curve_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🔴 [高] excess_penalty_trigger (敏感性=0.715)
    依据: 真实场景额外紧约束 10 个时段（时段 [0, 2, 3, 5, 6, 7, 8, 18, 20, 21, 22]），预测误差掩盖了该约束的必要性
    依据: 相关预测误差: da_price，偏差=-79.25，MAE=114.91
    -> [收紧约束] 在 excess_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [非对称约束] da_price 存在系统性低估（偏差 -79.25）；在 excess_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] segment_clear_ge_bid_minus_big_m (敏感性=0.400)
    依据: 对偶乘子最大变化 241.5，平均变化 68.2，预测误差显著改变了该约束的边际价值
    -> [目标函数改进] 在目标函数中引入与 segment_clear_ge_bid_minus_big_m 相关的鲁棒性惩罚项，降低对预测误差的敏感性

  🟢 [低] total_bid_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 242.7，平均变化 72.8，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-79.25，MAE=114.91
    -> [目标函数改进] 在目标函数中引入与 total_bid_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -79.25）；在 total_bid_quantity 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] total_clear_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 242.7，平均变化 72.8，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-79.25，MAE=114.91
    -> [目标函数改进] 在目标函数中引入与 total_clear_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -79.25）；在 total_clear_quantity 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.300)

[总体诊断]
  高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger', 'excess_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（-79.25），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240916 详细归因报告 (|目标值差异|=115,910.22)
------------------------------------------------------------

[目标值对比]
  预测场景: -28,395.44
  真实场景: -144,305.66
  差异: -115,910.22 (-408.2%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 1.000 | 优先级: 高
      对偶变化: 最大=320.08, 平均=68.87
      活跃集变化: +5 个时段
      预测场景新增紧约束时段: [1, 6, 7, 8, 10, 13, 16]
      真实场景新增紧约束时段: [22, 23]
      诊断: 对偶乘子最大变化为 320.1，预测误差显著改变了该约束的边际价值；预测场景比真实场景多 5 个时段处于紧约束状态；新增紧约束时段: [1, 6, 7, 8, 10, 13, 16]

  [2] positive_curve_penalty_trigger
      敏感性评分: 1.000 | 优先级: 高
      对偶变化: 最大=173.59, 平均=48.95
      活跃集变化: -5 个时段
      预测场景新增紧约束时段: [22, 23]
      真实场景新增紧约束时段: [1, 6, 7, 8, 10, 13, 16]
      诊断: 对偶乘子最大变化为 173.6，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 5 个时段处于紧约束状态

  [3] excess_penalty_trigger
      敏感性评分: 0.677 | 优先级: 中
      对偶变化: 最大=19.29, 平均=5.44
      活跃集变化: -5 个时段
      预测场景新增紧约束时段: [22, 23]
      真实场景新增紧约束时段: [1, 6, 7, 8, 10, 13, 16]
      诊断: 真实场景比预测场景多 5 个时段处于紧约束状态

  [4] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=320.08, 平均=68.87
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 320.1，预测误差显著改变了该约束的边际价值

  [5] total_bid_quantity
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=323.82, 平均=74.31
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 323.8，预测误差显著改变了该约束的边际价值

[决策变化归因]

  Q_bid_seg:
    最大变化: 84.74, 平均变化: 27.68
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 45.3%)

  Q_bid:
    最大变化: 169.47, 平均变化: 55.35
    主导约束: total_bid_quantity (贡献占比 25.5%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 84.74, 平均变化: 27.68
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 45.3%)

  Q_LT_clear:
    最大变化: 169.47, 平均变化: 55.35
    主导约束: total_bid_quantity (贡献占比 25.5%)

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
    最大变化: 114.55, 平均变化: 37.44
    主导约束: total_bid_quantity (贡献占比 25.5%)

[改进建议]
  展示前 7 / 7 条建议

  🔴 [高] deficit_penalty_trigger (敏感性=1.000)
    依据: 预测场景额外紧约束 5 个时段（时段 [1, 6, 7, 8, 10, 13, 16]），预测误差导致约束被过早触发
    依据: 对偶乘子最大变化 320.1，平均变化 68.9，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-76.66，MAE=123.77
    -> [放宽约束] 适度放宽 deficit_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [目标函数改进] 在目标函数中引入与 deficit_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -76.66）；在 deficit_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🔴 [高] positive_curve_penalty_trigger (敏感性=1.000)
    依据: 真实场景额外紧约束 5 个时段（时段 [1, 6, 7, 8, 10, 13, 16]），预测误差掩盖了该约束的必要性
    依据: 对偶乘子最大变化 173.6，平均变化 48.9，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-76.66，MAE=123.77
    -> [收紧约束] 在 positive_curve_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [目标函数改进] 在目标函数中引入与 positive_curve_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -76.66）；在 positive_curve_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🟡 [中] excess_penalty_trigger (敏感性=0.677)
    依据: 真实场景额外紧约束 5 个时段（时段 [1, 6, 7, 8, 10, 13, 16]），预测误差掩盖了该约束的必要性
    依据: 相关预测误差: da_price，偏差=-76.66，MAE=123.77
    -> [收紧约束] 在 excess_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [非对称约束] da_price 存在系统性低估（偏差 -76.66）；在 excess_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] segment_clear_ge_bid_minus_big_m (敏感性=0.400)
    依据: 对偶乘子最大变化 320.1，平均变化 68.9，预测误差显著改变了该约束的边际价值
    -> [目标函数改进] 在目标函数中引入与 segment_clear_ge_bid_minus_big_m 相关的鲁棒性惩罚项，降低对预测误差的敏感性

  🟢 [低] total_bid_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 323.8，平均变化 74.3，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-76.66，MAE=123.77
    -> [目标函数改进] 在目标函数中引入与 total_bid_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -76.66）；在 total_bid_quantity 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] total_clear_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 323.8，平均变化 74.3，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-76.66，MAE=123.77
    -> [目标函数改进] 在目标函数中引入与 total_clear_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -76.66）；在 total_clear_quantity 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.300)

[总体诊断]
  高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（-76.66），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240918 详细归因报告 (|目标值差异|=114,572.79)
------------------------------------------------------------

[目标值对比]
  预测场景: -47,980.91
  真实场景: -162,553.70
  差异: -114,572.79 (-238.8%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 1.000 | 优先级: 高
      对偶变化: 最大=346.15, 平均=79.64
      活跃集变化: +7 个时段
      预测场景新增紧约束时段: [1, 3, 4, 5, 6, 7, 16]
      诊断: 对偶乘子最大变化为 346.2，预测误差显著改变了该约束的边际价值；预测场景比真实场景多 7 个时段处于紧约束状态；新增紧约束时段: [1, 3, 4, 5, 6, 7, 16]

  [2] positive_curve_penalty_trigger
      敏感性评分: 1.000 | 优先级: 高
      对偶变化: 最大=186.98, 平均=48.95
      活跃集变化: -7 个时段
      真实场景新增紧约束时段: [1, 3, 4, 5, 6, 7, 16]
      诊断: 对偶乘子最大变化为 187.0，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 7 个时段处于紧约束状态

  [3] excess_penalty_trigger
      敏感性评分: 0.683 | 优先级: 中
      对偶变化: 最大=20.78, 平均=5.44
      活跃集变化: -7 个时段
      真实场景新增紧约束时段: [1, 3, 4, 5, 6, 7, 16]
      诊断: 真实场景比预测场景多 7 个时段处于紧约束状态

  [4] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=346.15, 平均=79.64
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 346.2，预测误差显著改变了该约束的边际价值

  [5] total_bid_quantity
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=346.15, 平均=85.08
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 346.2，预测误差显著改变了该约束的边际价值

[决策变化归因]

  Q_bid_seg:
    最大变化: 76.83, 平均变化: 21.45
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 40.8%)

  Q_bid:
    最大变化: 153.66, 平均变化: 42.90
    主导约束: total_bid_quantity (贡献占比 26.7%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 76.83, 平均变化: 21.45
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 40.8%)

  Q_LT_clear:
    最大变化: 153.66, 平均变化: 42.90
    主导约束: total_bid_quantity (贡献占比 26.7%)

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
    最大变化: 105.76, 平均变化: 28.97
    主导约束: total_bid_quantity (贡献占比 26.7%)

[改进建议]
  展示前 7 / 7 条建议

  🔴 [高] deficit_penalty_trigger (敏感性=1.000)
    依据: 预测场景额外紧约束 7 个时段（时段 [1, 3, 4, 5, 6, 7, 16]），预测误差导致约束被过早触发
    依据: 对偶乘子最大变化 346.2，平均变化 79.6，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-78.57，MAE=134.61
    -> [放宽约束] 适度放宽 deficit_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [目标函数改进] 在目标函数中引入与 deficit_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -78.57）；在 deficit_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🔴 [高] positive_curve_penalty_trigger (敏感性=1.000)
    依据: 真实场景额外紧约束 7 个时段（时段 [1, 3, 4, 5, 6, 7, 16]），预测误差掩盖了该约束的必要性
    依据: 对偶乘子最大变化 187.0，平均变化 49.0，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-78.57，MAE=134.61
    -> [收紧约束] 在 positive_curve_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [目标函数改进] 在目标函数中引入与 positive_curve_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -78.57）；在 positive_curve_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🟡 [中] excess_penalty_trigger (敏感性=0.683)
    依据: 真实场景额外紧约束 7 个时段（时段 [1, 3, 4, 5, 6, 7, 16]），预测误差掩盖了该约束的必要性
    依据: 相关预测误差: da_price，偏差=-78.57，MAE=134.61
    -> [收紧约束] 在 excess_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [非对称约束] da_price 存在系统性低估（偏差 -78.57）；在 excess_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] segment_clear_ge_bid_minus_big_m (敏感性=0.400)
    依据: 对偶乘子最大变化 346.2，平均变化 79.6，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-78.57，MAE=134.61
    -> [目标函数改进] 在目标函数中引入与 segment_clear_ge_bid_minus_big_m 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -78.57）；在 segment_clear_ge_bid_minus_big_m 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] total_bid_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 346.2，平均变化 85.1，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-78.57，MAE=134.61
    -> [目标函数改进] 在目标函数中引入与 total_bid_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -78.57）；在 total_bid_quantity 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] total_clear_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 346.2，平均变化 85.1，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-78.57，MAE=134.61
    -> [目标函数改进] 在目标函数中引入与 total_clear_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -78.57）；在 total_clear_quantity 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.300)

[总体诊断]
  高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（-78.57），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240914 详细归因报告 (|目标值差异|=100,786.55)
------------------------------------------------------------

[目标值对比]
  预测场景: -41,918.54
  真实场景: -142,705.09
  差异: -100,786.55 (-240.4%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 1.000 | 优先级: 高
      对偶变化: 最大=242.44, 平均=58.84
      活跃集变化: +6 个时段
      预测场景新增紧约束时段: [0, 1, 3, 6, 9, 12, 16]
      真实场景新增紧约束时段: [22]
      诊断: 对偶乘子最大变化为 242.4，预测误差显著改变了该约束的边际价值；预测场景比真实场景多 6 个时段处于紧约束状态；新增紧约束时段: [0, 1, 3, 6, 9, 12, 16]

  [2] positive_curve_penalty_trigger
      敏感性评分: 1.000 | 优先级: 高
      对偶变化: 最大=201.13, 平均=53.51
      活跃集变化: -6 个时段
      预测场景新增紧约束时段: [22]
      真实场景新增紧约束时段: [0, 1, 3, 6, 9, 12, 16]
      诊断: 对偶乘子最大变化为 201.1，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 6 个时段处于紧约束状态

  [3] excess_penalty_trigger
      敏感性评分: 0.689 | 优先级: 中
      对偶变化: 最大=22.35, 平均=5.95
      活跃集变化: -6 个时段
      预测场景新增紧约束时段: [22]
      真实场景新增紧约束时段: [0, 1, 3, 6, 9, 12, 16]
      诊断: 真实场景比预测场景多 6 个时段处于紧约束状态

  [4] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=242.44, 平均=58.84
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 242.4，预测误差显著改变了该约束的边际价值

  [5] total_bid_quantity
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=242.44, 平均=64.79
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 242.4，预测误差显著改变了该约束的边际价值

[决策变化归因]

  Q_bid_seg:
    最大变化: 81.50, 平均变化: 24.75
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 27.6%)

  Q_bid:
    最大变化: 162.99, 平均变化: 49.50
    主导约束: total_bid_quantity (贡献占比 22.1%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 81.50, 平均变化: 24.75
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 27.6%)

  Q_LT_clear:
    最大变化: 162.99, 平均变化: 49.50
    主导约束: total_bid_quantity (贡献占比 22.1%)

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
    最大变化: 111.24, 平均变化: 33.46
    主导约束: total_bid_quantity (贡献占比 22.0%)

[改进建议]
  展示前 7 / 7 条建议

  🔴 [高] deficit_penalty_trigger (敏感性=1.000)
    依据: 预测场景额外紧约束 6 个时段（时段 [0, 1, 3, 6, 9, 12, 16]），预测误差导致约束被过早触发
    依据: 对偶乘子最大变化 242.4，平均变化 58.8，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-66.47，MAE=118.89
    -> [放宽约束] 适度放宽 deficit_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [目标函数改进] 在目标函数中引入与 deficit_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -66.47）；在 deficit_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🔴 [高] positive_curve_penalty_trigger (敏感性=1.000)
    依据: 真实场景额外紧约束 6 个时段（时段 [0, 1, 3, 6, 9, 12, 16]），预测误差掩盖了该约束的必要性
    依据: 对偶乘子最大变化 201.1，平均变化 53.5，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-66.47，MAE=118.89
    -> [收紧约束] 在 positive_curve_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [目标函数改进] 在目标函数中引入与 positive_curve_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -66.47）；在 positive_curve_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🟡 [中] excess_penalty_trigger (敏感性=0.689)
    依据: 真实场景额外紧约束 6 个时段（时段 [0, 1, 3, 6, 9, 12, 16]），预测误差掩盖了该约束的必要性
    依据: 相关预测误差: da_price，偏差=-66.47，MAE=118.89
    -> [收紧约束] 在 excess_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [非对称约束] da_price 存在系统性低估（偏差 -66.47）；在 excess_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] segment_clear_ge_bid_minus_big_m (敏感性=0.400)
    依据: 对偶乘子最大变化 242.4，平均变化 58.8，预测误差显著改变了该约束的边际价值
    -> [目标函数改进] 在目标函数中引入与 segment_clear_ge_bid_minus_big_m 相关的鲁棒性惩罚项，降低对预测误差的敏感性

  🟢 [低] total_bid_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 242.4，平均变化 64.8，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-66.47，MAE=118.89
    -> [目标函数改进] 在目标函数中引入与 total_bid_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -66.47）；在 total_bid_quantity 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] total_clear_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 242.4，平均变化 64.8，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-66.47，MAE=118.89
    -> [目标函数改进] 在目标函数中引入与 total_clear_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -66.47）；在 total_clear_quantity 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.300)

[总体诊断]
  高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（-66.47），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240913 详细归因报告 (|目标值差异|=90,419.98)
------------------------------------------------------------

[目标值对比]
  预测场景: -152,811.29
  真实场景: -243,231.27
  差异: -90,419.98 (-59.2%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 1.000 | 优先级: 高
      对偶变化: 最大=160.38, 平均=41.03
      活跃集变化: +8 个时段
      预测场景新增紧约束时段: [3, 4, 5, 8, 10, 16, 17, 20]
      诊断: 对偶乘子最大变化为 160.4，预测误差显著改变了该约束的边际价值；预测场景比真实场景多 8 个时段处于紧约束状态；新增紧约束时段: [3, 4, 5, 8, 10, 16, 17, 20]

  [2] positive_curve_penalty_trigger
      敏感性评分: 1.000 | 优先级: 高
      对偶变化: 最大=197.21, 平均=58.55
      活跃集变化: -8 个时段
      真实场景新增紧约束时段: [3, 4, 5, 8, 10, 16, 17, 20]
      诊断: 对偶乘子最大变化为 197.2，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 8 个时段处于紧约束状态

  [3] excess_penalty_trigger
      敏感性评分: 0.688 | 优先级: 中
      对偶变化: 最大=21.91, 平均=6.51
      活跃集变化: -8 个时段
      真实场景新增紧约束时段: [3, 4, 5, 8, 10, 16, 17, 20]
      诊断: 真实场景比预测场景多 8 个时段处于紧约束状态

  [4] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=160.38, 平均=41.03
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 160.4，预测误差显著改变了该约束的边际价值

  [5] total_bid_quantity
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=171.31, 平均=47.54
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 171.3，预测误差显著改变了该约束的边际价值

[决策变化归因]

  Q_bid_seg:
    最大变化: 84.77, 平均变化: 24.15
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 38.8%)

  Q_bid:
    最大变化: 169.54, 平均变化: 48.30
    主导约束: total_bid_quantity (贡献占比 23.2%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 84.77, 平均变化: 24.15
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 38.8%)

  Q_LT_clear:
    最大变化: 169.54, 平均变化: 48.30
    主导约束: total_bid_quantity (贡献占比 23.2%)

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
    最大变化: 114.62, 平均变化: 32.55
    主导约束: total_bid_quantity (贡献占比 23.2%)

[改进建议]
  展示前 7 / 7 条建议

  🔴 [高] deficit_penalty_trigger (敏感性=1.000)
    依据: 预测场景额外紧约束 8 个时段（时段 [3, 4, 5, 8, 10, 16, 17, 20]），预测误差导致约束被过早触发
    依据: 对偶乘子最大变化 160.4，平均变化 41.0，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-55.96，MAE=106.18
    -> [放宽约束] 适度放宽 deficit_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [目标函数改进] 在目标函数中引入与 deficit_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -55.96）；在 deficit_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🔴 [高] positive_curve_penalty_trigger (敏感性=1.000)
    依据: 真实场景额外紧约束 8 个时段（时段 [3, 4, 5, 8, 10, 16, 17, 20]），预测误差掩盖了该约束的必要性
    依据: 对偶乘子最大变化 197.2，平均变化 58.5，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-55.96，MAE=106.18
    -> [收紧约束] 在 positive_curve_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [目标函数改进] 在目标函数中引入与 positive_curve_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -55.96）；在 positive_curve_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🟡 [中] excess_penalty_trigger (敏感性=0.688)
    依据: 真实场景额外紧约束 8 个时段（时段 [3, 4, 5, 8, 10, 16, 17, 20]），预测误差掩盖了该约束的必要性
    依据: 相关预测误差: da_price，偏差=-55.96，MAE=106.18
    -> [收紧约束] 在 excess_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [非对称约束] da_price 存在系统性低估（偏差 -55.96）；在 excess_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] segment_clear_ge_bid_minus_big_m (敏感性=0.400)
    依据: 对偶乘子最大变化 160.4，平均变化 41.0，预测误差显著改变了该约束的边际价值
    -> [目标函数改进] 在目标函数中引入与 segment_clear_ge_bid_minus_big_m 相关的鲁棒性惩罚项，降低对预测误差的敏感性

  🟢 [低] total_bid_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 171.3，平均变化 47.5，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-55.96，MAE=106.18
    -> [目标函数改进] 在目标函数中引入与 total_bid_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -55.96）；在 total_bid_quantity 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] total_clear_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 171.3，平均变化 47.5，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-55.96，MAE=106.18
    -> [目标函数改进] 在目标函数中引入与 total_clear_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -55.96）；在 total_clear_quantity 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.300)

[总体诊断]
  高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（-55.96），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240910 详细归因报告 (|目标值差异|=69,691.74)
------------------------------------------------------------

[目标值对比]
  预测场景: -230,792.49
  真实场景: -300,484.23
  差异: -69,691.74 (-30.2%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 0.940 | 优先级: 高
      对偶变化: 最大=312.51, 平均=50.94
      活跃集变化: +4 个时段
      预测场景新增紧约束时段: [0, 2, 5, 17, 22]
      真实场景新增紧约束时段: [21]
      诊断: 对偶乘子最大变化为 312.5，预测误差显著改变了该约束的边际价值；预测场景比真实场景多 4 个时段处于紧约束状态；新增紧约束时段: [0, 2, 5, 17, 22]

  [2] positive_curve_penalty_trigger
      敏感性评分: 0.940 | 优先级: 高
      对偶变化: 最大=196.66, 平均=80.05
      活跃集变化: -4 个时段
      预测场景新增紧约束时段: [21]
      真实场景新增紧约束时段: [0, 2, 5, 17, 22]
      诊断: 对偶乘子最大变化为 196.7，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 4 个时段处于紧约束状态

  [3] excess_penalty_trigger
      敏感性评分: 0.627 | 优先级: 中
      对偶变化: 最大=21.85, 平均=8.89
      活跃集变化: -4 个时段
      预测场景新增紧约束时段: [21]
      真实场景新增紧约束时段: [0, 2, 5, 17, 22]
      诊断: 真实场景比预测场景多 4 个时段处于紧约束状态

  [4] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=312.51, 平均=50.94
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 312.5，预测误差显著改变了该约束的边际价值

  [5] total_bid_quantity
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=312.51, 平均=59.84
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 312.5，预测误差显著改变了该约束的边际价值

[决策变化归因]

  Q_bid_seg:
    最大变化: 78.79, 平均变化: 18.32
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 43.4%)

  Q_bid:
    最大变化: 157.58, 平均变化: 36.65
    主导约束: total_bid_quantity (贡献占比 24.9%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 78.79, 平均变化: 18.32
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 43.4%)

  Q_LT_clear:
    最大变化: 157.58, 平均变化: 36.65
    主导约束: total_bid_quantity (贡献占比 24.9%)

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
    最大变化: 106.66, 平均变化: 24.65
    主导约束: total_bid_quantity (贡献占比 24.9%)

[改进建议]
  展示前 7 / 7 条建议

  🔴 [高] deficit_penalty_trigger (敏感性=0.940)
    依据: 预测场景额外紧约束 4 个时段（时段 [0, 2, 5, 17, 22]），预测误差导致约束被过早触发
    依据: 对偶乘子最大变化 312.5，平均变化 50.9，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-48.25，MAE=140.17
    -> [放宽约束] 适度放宽 deficit_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [目标函数改进] 在目标函数中引入与 deficit_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -48.25）；在 deficit_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🔴 [高] positive_curve_penalty_trigger (敏感性=0.940)
    依据: 真实场景额外紧约束 4 个时段（时段 [0, 2, 5, 17, 22]），预测误差掩盖了该约束的必要性
    依据: 对偶乘子最大变化 196.7，平均变化 80.1，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-48.25，MAE=140.17
    -> [收紧约束] 在 positive_curve_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [目标函数改进] 在目标函数中引入与 positive_curve_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -48.25）；在 positive_curve_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🟡 [中] excess_penalty_trigger (敏感性=0.627)
    依据: 真实场景额外紧约束 4 个时段（时段 [0, 2, 5, 17, 22]），预测误差掩盖了该约束的必要性
    依据: 相关预测误差: da_price，偏差=-48.25，MAE=140.17
    -> [收紧约束] 在 excess_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [非对称约束] da_price 存在系统性低估（偏差 -48.25）；在 excess_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] segment_clear_ge_bid_minus_big_m (敏感性=0.400)
    依据: 对偶乘子最大变化 312.5，平均变化 50.9，预测误差显著改变了该约束的边际价值
    -> [目标函数改进] 在目标函数中引入与 segment_clear_ge_bid_minus_big_m 相关的鲁棒性惩罚项，降低对预测误差的敏感性

  🟢 [低] total_bid_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 312.5，平均变化 59.8，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-48.25，MAE=140.17
    -> [目标函数改进] 在目标函数中引入与 total_bid_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -48.25）；在 total_bid_quantity 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] total_clear_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 312.5，平均变化 59.8，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-48.25，MAE=140.17
    -> [目标函数改进] 在目标函数中引入与 total_clear_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -48.25）；在 total_clear_quantity 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.300)

[总体诊断]
  高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（-48.25），是约束敏感性的主要触发因素

[其余时段 Top 150 约束归因汇总]
  汇总自 9 个其余时段；按平均敏感性展示前 16 / 16 个约束。

  [1] positive_curve_penalty_trigger
    平均敏感性: 0.784 | 最大敏感性: 1.000 | 主导优先级: 高
    覆盖时段数: 9 | 平均 |目标值差异|: 27,061.38
    平均变化: 对偶最大=175.802, 对偶平均=43.793, 活跃集=2.778, 松弛最大比=32778959.714, 松弛平均比=3217739.440
    优先级计数: 高=6, 中=3, 低=0
    代表性诊断: 对偶乘子最大变化为 171.4，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 4 个时段处于紧约束状态
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量；高优先级改进项
    示例时段: ['20240911', '20240906', '20240908', '20240907', '20240905']

  [2] deficit_penalty_trigger
    平均敏感性: 0.784 | 最大敏感性: 1.000 | 主导优先级: 高
    覆盖时段数: 9 | 平均 |目标值差异|: 27,061.38
    平均变化: 对偶最大=208.277, 对偶平均=46.951, 活跃集=2.778, 松弛最大比=141096320.969, 松弛平均比=24868783.379
    优先级计数: 高=6, 中=3, 低=0
    代表性诊断: 对偶乘子最大变化为 237.8，预测误差显著改变了该约束的边际价值；预测场景比真实场景多 4 个时段处于紧约束状态；新增紧约束时段: [0, 2, 4, 12]
    代表性建议: 约束可能过紧，建议适度放宽；高优先级改进项
    示例时段: ['20240911', '20240906', '20240908', '20240907', '20240905']

  [3] excess_penalty_trigger
    平均敏感性: 0.538 | 最大敏感性: 0.716 | 主导优先级: 高
    覆盖时段数: 9 | 平均 |目标值差异|: 27,061.38
    平均变化: 对偶最大=19.534, 对偶平均=4.866, 活跃集=2.778, 松弛最大比=102270353.602, 松弛平均比=10039346.644
    优先级计数: 高=2, 中=5, 低=2
    代表性诊断: 真实场景比预测场景多 4 个时段处于紧约束状态
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240911', '20240906', '20240908', '20240907', '20240905']

  [4] segment_clear_ge_bid_minus_big_m
    平均敏感性: 0.324 | 最大敏感性: 0.400 | 主导优先级: 高
    覆盖时段数: 9 | 平均 |目标值差异|: 27,061.38
    平均变化: 对偶最大=208.277, 对偶平均=46.951, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=9
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240911', '20240906', '20240908', '20240907', '20240905']

  [5] total_bid_quantity
    平均敏感性: 0.324 | 最大敏感性: 0.400 | 主导优先级: 高
    覆盖时段数: 9 | 平均 |目标值差异|: 27,061.38
    平均变化: 对偶最大=208.712, 对偶平均=51.817, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=9
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240911', '20240906', '20240908', '20240907', '20240905']

  [6] total_clear_quantity
    平均敏感性: 0.324 | 最大敏感性: 0.400 | 主导优先级: 高
    覆盖时段数: 9 | 平均 |目标值差异|: 27,061.38
    平均变化: 对偶最大=208.712, 对偶平均=51.817, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=9
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240911', '20240906', '20240908', '20240907', '20240905']

  [7] negative_curve_penalty_trigger
    平均敏感性: 0.300 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 9 | 平均 |目标值差异|: 27,061.38
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=8.452, 松弛平均比=1.551
    优先级计数: 高=0, 中=0, 低=9
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240911', '20240906', '20240908', '20240907', '20240905']

  [8] segment_clear_le_bid
    平均敏感性: 0.078 | 最大敏感性: 0.116 | 主导优先级: 高
    覆盖时段数: 9 | 平均 |目标值差异|: 27,061.38
    平均变化: 对偶最大=19.534, 对偶平均=4.866, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=9
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240911', '20240906', '20240908', '20240907', '20240905']

  [9] bid_upper_bound
    平均敏感性: 0.026 | 最大敏感性: 0.027 | 主导优先级: 高
    覆盖时段数: 9 | 平均 |目标值差异|: 27,061.38
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.088, 松弛平均比=0.024
    优先级计数: 高=0, 中=0, 低=9
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240911', '20240906', '20240908', '20240907', '20240905']

  [10] segment_clear_le_binary_bound
    平均敏感性: 0.013 | 最大敏感性: 0.013 | 主导优先级: 高
    覆盖时段数: 9 | 平均 |目标值差异|: 27,061.38
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.042, 松弛平均比=0.011
    优先级计数: 高=0, 中=0, 低=9
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240911', '20240906', '20240908', '20240907', '20240905']

  [11] price_clearing_if_cleared
    平均敏感性: 0.001 | 最大敏感性: 0.001 | 主导优先级: 高
    覆盖时段数: 9 | 平均 |目标值差异|: 27,061.38
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.002, 松弛平均比=0.001
    优先级计数: 高=0, 中=0, 低=9
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240911', '20240906', '20240908', '20240907', '20240905']

  [12] price_clearing_if_not_cleared
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 9 | 平均 |目标值差异|: 27,061.38
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.001, 松弛平均比=0.001
    优先级计数: 高=0, 中=0, 低=9
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240911', '20240906', '20240908', '20240907', '20240905']

  [13] bid_at_price_cap
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 9 | 平均 |目标值差异|: 27,061.38
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=9
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240911', '20240906', '20240908', '20240907', '20240905']

  [14] bid_price_lower_bound
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 9 | 平均 |目标值差异|: 27,061.38
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=9
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240911', '20240906', '20240908', '20240907', '20240905']

  [15] bid_price_upper_bound
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 9 | 平均 |目标值差异|: 27,061.38
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=9
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240911', '20240906', '20240908', '20240907', '20240905']

  [16] equal_bid_quantity_segments
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 9 | 平均 |目标值差异|: 27,061.38
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=9
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240911', '20240906', '20240908', '20240907', '20240905']

============================================================
