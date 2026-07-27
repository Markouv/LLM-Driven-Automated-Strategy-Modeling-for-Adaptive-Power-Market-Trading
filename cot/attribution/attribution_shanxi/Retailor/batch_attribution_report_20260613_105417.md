
============================================================
批量归因分析报告
============================================================

[各时段目标值汇总] (11 个时段)
  20240721: 目标值差异=+1,818.45, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20240722: 目标值差异=+18,839.79, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20240723: 目标值差异=+21,442.05, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20240724: 目标值差异=-23,967.52, 最敏感约束=positive_curve_penalty_trigger, 最差预测=da_price
  20240725: 目标值差异=-4,826.92, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20240726: 目标值差异=+16,168.58, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20240727: 目标值差异=+34,830.99, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20240728: 目标值差异=-4,495.47, 最敏感约束=positive_curve_penalty_trigger, 最差预测=da_price
  20240729: 目标值差异=-25,739.56, 最敏感约束=positive_curve_penalty_trigger, 最差预测=da_price
  20240730: 目标值差异=+8,836.88, 最敏感约束=positive_curve_penalty_trigger, 最差预测=da_price
  20240731: 目标值差异=+4,235.26, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price

[跨时段优化模型归因]

============================================================
批量归因汇总
============================================================

[跨时段高频敏感约束] (11 个时段)

  deficit_penalty_trigger:
    出现频率: 9/11 (81.8%)
    平均敏感性: 0.688
    平均对偶变化: 68.67
    累计活跃集变化: 17 个时段

  positive_curve_penalty_trigger:
    出现频率: 9/11 (81.8%)
    平均敏感性: 0.665
    平均对偶变化: 62.98
    累计活跃集变化: 17 个时段

  excess_penalty_trigger:
    出现频率: 3/11 (27.3%)
    平均敏感性: 0.552
    平均对偶变化: 7.94
    累计活跃集变化: 11 个时段

[目标值差异统计]
  均值: +4285.68
  标准差: 18620.13
  最大值: +34830.99
  最小值: -25739.56

[批量预测偏差汇总]
  da_price: 平均MAE=28.35, 平均RMSE=35.08, 平均MBE=+2.98, 正态比例=0.91, 厚尾比例=0.45, 最差等级=失效
  forecast_load: 平均MAE=7.06, 平均RMSE=9.23, 平均MBE=-3.70, 正态比例=0.91, 厚尾比例=0.73, 最差等级=失效
  lt_price: 平均MAE=3.73, 平均RMSE=4.52, 平均MBE=+2.43, 正态比例=1.00, 厚尾比例=1.00, 最差等级=可靠

[全时段汇总预测-真实统计分析]

[预测误差统计]
  da_price: MAE=28.35, 偏差=+2.98, MAPE=9.3%
  forecast_load: MAE=7.06, 偏差=-3.70, MAPE=3.7%
  lt_price: MAE=3.73, 偏差=+2.43, MAPE=1.6%

[预测-真实偏差统计分析]
  分析特征数: 3
  RMSE 最差特征: da_price (RMSE=35.67)
  非正态特征: ['forecast_load']
  厚尾特征: ['forecast_load', 'lt_price']
  不可靠特征: ['da_price']
  展示前 3 / 3 个特征偏差报告

  [特征] da_price
    精度: MAE=28.35, RMSE=35.67, MAPE=9.35%, MBE=+2.98, R2=0.091
    分布: 标准差=35.54, 偏度=-0.25, 峰度=-0.13, Shapiro-Wilk检验 p=0.1273, 正态=True
    分位数: P5=-58.06, P50=6.32, P95=59.16, 厚尾=False (极端比例=3.41%)
    时序: 序列相关=False, 趋势=稳定 (+0.91)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=9.35%, 方向准确率=70.45%
    可用性: 失效 | 方向性完全失效，参考意义为零 | 建议: 停用该信号，切换至基于规则的决策逻辑

  [特征] forecast_load
    精度: MAE=7.06, RMSE=9.58, MAPE=3.74%, MBE=-3.70, R2=0.640
    分布: 标准差=8.84, 偏度=-0.41, 峰度=+0.62, Shapiro-Wilk检验 p=0.0014, 正态=False
    分位数: P5=-19.24, P50=-2.00, P95=8.37, 厚尾=True (极端比例=7.95%)
    时序: 序列相关=False, 趋势=稳定 (+0.81)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=3.74%, 方向准确率=86.74%
    可用性: 可靠 | R²满足决策参考信号要求 | 建议: 可用于辅助决策判断

  [特征] lt_price
    精度: MAE=3.73, RMSE=4.59, MAPE=1.59%, MBE=+2.43, R2=0.999
    分布: 标准差=3.90, 偏度=+0.06, 峰度=-0.53, Shapiro-Wilk检验 p=0.2794, 正态=True
    分位数: P5=-3.32, P50=2.54, P95=8.53, 厚尾=True (极端比例=9.85%)
    时序: 序列相关=False, 趋势=稳定 (+0.26)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=1.59%, 方向准确率=85.23%
    可用性: 可靠 | R²满足决策参考信号要求 | 建议: 可用于辅助决策判断

[批量汇总明细行]

  时段: 20240721
    objective_pred: -38027.8
    objective_true: -36209.3
    objective_diff: 1818.45
    objective_diff_pct: 4.78
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.254
    total_binding_change: 0
    worst_forecast_variable: da_price
    worst_forecast_mae: 18.06
    overall_diagnosis: da_price 系统性偏差最大（-2.69），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.253507
    top1_binding_change: 0
    top1_dual_max_change: 62.0887
    top2_constraint: segment_clear_ge_bid_minus_big_m
    top2_sensitivity: 0.248355
    top2_binding_change: 0
    top2_dual_max_change: 62.0887
    top3_constraint: total_bid_quantity
    top3_sensitivity: 0.248355
    top3_binding_change: 0
    top3_dual_max_change: 62.0887

  时段: 20240722
    objective_pred: -77586.4
    objective_true: -58746.6
    objective_diff: 18839.8
    objective_diff_pct: 24.28
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.797
    total_binding_change: 13
    worst_forecast_variable: da_price
    worst_forecast_mae: 32.67
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+16.55），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.796646
    top1_binding_change: -4
    top1_dual_max_change: 64.1615
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.789156
    top2_binding_change: 4
    top2_dual_max_change: 62.289
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.567684
    top3_binding_change: 4
    top3_dual_max_change: 6.921

  时段: 20240723
    objective_pred: -122014
    objective_true: -100572
    objective_diff: 21442
    objective_diff_pct: 17.57
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 2
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.596
    total_binding_change: 3
    worst_forecast_variable: da_price
    worst_forecast_mae: 30.53
    overall_diagnosis: da_price 系统性偏差最大（+11.76），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.596
    top1_binding_change: -1
    top1_dual_max_change: 59.0001
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.556132
    top2_binding_change: 1
    top2_dual_max_change: 49.0329
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.381792
    top3_binding_change: 1
    top3_dual_max_change: 5.44811

  时段: 20240724
    objective_pred: -114578
    objective_true: -138545
    objective_diff: -23967.5
    objective_diff_pct: -20.92
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: positive_curve_penalty_trigger
    top_sensitivity_score: 0.783
    total_binding_change: 9
    worst_forecast_variable: da_price
    worst_forecast_mae: 36.96
    overall_diagnosis: 高敏感约束: ['positive_curve_penalty_trigger', 'deficit_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（-8.50），是约束敏感性的主要触发因素
    top1_constraint: positive_curve_penalty_trigger
    top1_sensitivity: 0.783027
    top1_binding_change: -3
    top1_dual_max_change: 75.7567
    top2_constraint: deficit_penalty_trigger
    top2_sensitivity: 0.730856
    top2_binding_change: 3
    top2_dual_max_change: 62.7139
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.51367
    top3_binding_change: -3
    top3_dual_max_change: 8.41741

  时段: 20240725
    objective_pred: -72510.5
    objective_true: -77337.5
    objective_diff: -4826.92
    objective_diff_pct: -6.66
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 2
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.609
    total_binding_change: 3
    worst_forecast_variable: da_price
    worst_forecast_mae: 30.25
    overall_diagnosis: forecast_load 系统性偏差最大（-5.22），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.608868
    top1_binding_change: 1
    top1_dual_max_change: 62.217
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.521584
    top2_binding_change: -1
    top2_dual_max_change: 40.3961
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.377954
    top3_binding_change: -1
    top3_dual_max_change: 4.48845

  时段: 20240726
    objective_pred: -71605
    objective_true: -55436.5
    objective_diff: 16168.6
    objective_diff_pct: 22.58
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.702
    total_binding_change: 3
    worst_forecast_variable: da_price
    worst_forecast_mae: 34.01
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+6.51），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.702124
    top1_binding_change: -1
    top1_dual_max_change: 85.5309
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.624703
    top2_binding_change: 1
    top2_dual_max_change: 66.1756
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.389411
    top3_binding_change: 1
    top3_dual_max_change: 7.35285

  时段: 20240727
    objective_pred: -100735
    objective_true: -65903.9
    objective_diff: 34831
    objective_diff_pct: 34.58
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 2
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.645
    total_binding_change: 3
    worst_forecast_variable: da_price
    worst_forecast_mae: 30.22
    overall_diagnosis: da_price 系统性偏差最大（+15.72），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.644646
    top1_binding_change: -1
    top1_dual_max_change: 71.1615
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.580659
    top2_binding_change: 1
    top2_dual_max_change: 55.1647
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.384518
    top3_binding_change: 1
    top3_dual_max_change: 6.12942

  时段: 20240728
    objective_pred: -71496.2
    objective_true: -75991.6
    objective_diff: -4495.47
    objective_diff_pct: -6.29
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 2
    top_sensitive_constraint: positive_curve_penalty_trigger
    top_sensitivity_score: 0.601
    total_binding_change: 3
    worst_forecast_variable: da_price
    worst_forecast_mae: 25
    overall_diagnosis: da_price 系统性偏差最大（-4.68），是约束敏感性的主要触发因素
    top1_constraint: positive_curve_penalty_trigger
    top1_sensitivity: 0.600746
    top1_binding_change: -1
    top1_dual_max_change: 60.1865
    top2_constraint: deficit_penalty_trigger
    top2_sensitivity: 0.563752
    top2_binding_change: 1
    top2_dual_max_change: 50.9379
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.38675
    top3_binding_change: -1
    top3_dual_max_change: 6.68738

  时段: 20240729
    objective_pred: -67756.9
    objective_true: -93496.5
    objective_diff: -25739.6
    objective_diff_pct: -37.99
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 2
    top_sensitive_constraint: positive_curve_penalty_trigger
    top_sensitivity_score: 0.686
    total_binding_change: 3
    worst_forecast_variable: da_price
    worst_forecast_mae: 24.89
    overall_diagnosis: da_price 系统性偏差最大（-7.45），是约束敏感性的主要触发因素
    top1_constraint: positive_curve_penalty_trigger
    top1_sensitivity: 0.685572
    top1_binding_change: -1
    top1_dual_max_change: 81.3929
    top2_constraint: deficit_penalty_trigger
    top2_sensitivity: 0.629455
    top2_binding_change: 1
    top2_dual_max_change: 67.3638
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.396175
    top3_binding_change: -1
    top3_dual_max_change: 9.04366

  时段: 20240730
    objective_pred: -131785
    objective_true: -122948
    objective_diff: 8836.88
    objective_diff_pct: 6.71
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: positive_curve_penalty_trigger
    top_sensitivity_score: 0.224
    total_binding_change: 0
    worst_forecast_variable: da_price
    worst_forecast_mae: 20.01
    overall_diagnosis: da_price 系统性偏差最大（+6.75），是约束敏感性的主要触发因素
    top1_constraint: positive_curve_penalty_trigger
    top1_sensitivity: 0.223675
    top1_binding_change: 0
    top1_dual_max_change: 49.5863
    top2_constraint: deficit_penalty_trigger
    top2_sensitivity: 0.163531
    top2_binding_change: 0
    top2_dual_max_change: 34.3426
    top3_constraint: segment_clear_ge_bid_minus_big_m
    top3_sensitivity: 0.13737
    top3_binding_change: 0
    top3_dual_max_change: 34.3426

  时段: 20240731
    objective_pred: -1917.71
    objective_true: 2317.55
    objective_diff: 4235.26
    objective_diff_pct: 220.85
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.92
    total_binding_change: 12
    worst_forecast_variable: da_price
    worst_forecast_mae: 29.21
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；lt_price 系统性偏差最大（+4.04），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.919853
    top1_binding_change: -4
    top1_dual_max_change: 94.9633
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.845737
    top2_binding_change: 4
    top2_dual_max_change: 76.4343
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.573971
    top3_binding_change: 4
    top3_dual_max_change: 8.4927

[目标影响 Top 6 时段详细归因报告]

------------------------------------------------------------
时段 20240727 详细归因报告 (|目标值差异|=34,830.99)
------------------------------------------------------------

[目标值对比]
  预测场景: -100,734.85
  真实场景: -65,903.85
  差异: +34,830.99 (+34.6%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 0.645 | 优先级: 中
      对偶变化: 最大=71.16, 平均=13.89
      活跃集变化: -1 个时段
      预测场景新增紧约束时段: [7]
      真实场景新增紧约束时段: [2, 5]
      诊断: 对偶乘子最大变化为 71.2，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 1 个时段处于紧约束状态

  [2] positive_curve_penalty_trigger
      敏感性评分: 0.581 | 优先级: 中
      对偶变化: 最大=55.16, 平均=14.21
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [2, 5]
      真实场景新增紧约束时段: [7]
      诊断: 对偶乘子最大变化为 55.2，预测误差显著改变了该约束的边际价值；预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [2, 5]

  [3] excess_penalty_trigger
      敏感性评分: 0.385 | 优先级: 低
      对偶变化: 最大=6.13, 平均=1.58
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [2, 5]
      真实场景新增紧约束时段: [7]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [2, 5]

  [4] negative_curve_penalty_trigger
      敏感性评分: 0.300 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.285 | 优先级: 低
      对偶变化: 最大=71.16, 平均=13.89
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 71.2，预测误差显著改变了该约束的边际价值

[决策变化归因]

  Q_bid_seg:
    最大变化: 75.32, 平均变化: 11.72
    主导约束: positive_curve_penalty_trigger (贡献占比 34.5%)

  Q_bid:
    最大变化: 150.65, 平均变化: 23.45
    主导约束: total_bid_quantity (贡献占比 23.0%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 75.32, 平均变化: 11.72
    主导约束: positive_curve_penalty_trigger (贡献占比 34.5%)

  Q_LT_clear:
    最大变化: 150.65, 平均变化: 23.45
    主导约束: total_bid_quantity (贡献占比 23.0%)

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
    最大变化: 100.46, 平均变化: 14.18
    主导约束: positive_curve_penalty_trigger (贡献占比 23.9%)

[改进建议]
  展示前 4 / 4 条建议

  🟡 [中] deficit_penalty_trigger (敏感性=0.645)
    依据: 真实场景额外紧约束 1 个时段（时段 [2, 5]），预测误差掩盖了该约束的必要性
    依据: 对偶乘子最大变化 71.2，平均变化 13.9，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+15.72，MAE=30.22
    -> [收紧约束] 在 deficit_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [目标函数改进] 在目标函数中引入与 deficit_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +15.72）；在 deficit_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟡 [中] positive_curve_penalty_trigger (敏感性=0.581)
    依据: 预测场景额外紧约束 1 个时段（时段 [2, 5]），预测误差导致约束被过早触发
    依据: 对偶乘子最大变化 55.2，平均变化 14.2，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+15.72，MAE=30.22
    -> [放宽约束] 适度放宽 positive_curve_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [目标函数改进] 在目标函数中引入与 positive_curve_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +15.72）；在 positive_curve_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] excess_penalty_trigger (敏感性=0.385)
    依据: 预测场景额外紧约束 1 个时段（时段 [2, 5]），预测误差导致约束被过早触发
    依据: 相关预测误差: da_price，偏差=+15.72，MAE=30.22
    -> [放宽约束] 适度放宽 excess_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [非对称约束] da_price 存在系统性高估（偏差 +15.72）；在 excess_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.300)

[总体诊断]
  da_price 系统性偏差最大（+15.72），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240729 详细归因报告 (|目标值差异|=25,739.56)
------------------------------------------------------------

[目标值对比]
  预测场景: -67,756.91
  真实场景: -93,496.47
  差异: -25,739.56 (-38.0%)

[约束敏感性排名 (Top 5)]

  [1] positive_curve_penalty_trigger
      敏感性评分: 0.686 | 优先级: 中
      对偶变化: 最大=81.39, 平均=12.09
      活跃集变化: -1 个时段
      真实场景新增紧约束时段: [2]
      诊断: 对偶乘子最大变化为 81.4，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 1 个时段处于紧约束状态

  [2] deficit_penalty_trigger
      敏感性评分: 0.629 | 优先级: 中
      对偶变化: 最大=67.36, 平均=12.34
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [2]
      诊断: 对偶乘子最大变化为 67.4，预测误差显著改变了该约束的边际价值；预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [2]

  [3] excess_penalty_trigger
      敏感性评分: 0.396 | 优先级: 低
      对偶变化: 最大=9.04, 平均=1.34
      活跃集变化: -1 个时段
      真实场景新增紧约束时段: [2]
      诊断: 真实场景比预测场景多 1 个时段处于紧约束状态

  [4] negative_curve_penalty_trigger
      敏感性评分: 0.300 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.269 | 优先级: 低
      对偶变化: 最大=67.36, 平均=12.34
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 67.4，预测误差显著改变了该约束的边际价值

[决策变化归因]

  Q_bid_seg:
    最大变化: 73.15, 平均变化: 6.43
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 35.8%)

  Q_bid:
    最大变化: 146.30, 平均变化: 12.86
    主导约束: positive_curve_penalty_trigger (贡献占比 23.6%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 73.15, 平均变化: 6.43
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 35.8%)

  Q_LT_clear:
    最大变化: 146.30, 平均变化: 12.86
    主导约束: positive_curve_penalty_trigger (贡献占比 23.6%)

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
    最大变化: 95.86, 平均变化: 6.95
    主导约束: total_bid_quantity (贡献占比 23.0%)

[改进建议]
  展示前 4 / 4 条建议

  🟡 [中] positive_curve_penalty_trigger (敏感性=0.686)
    依据: 真实场景额外紧约束 1 个时段（时段 [2]），预测误差掩盖了该约束的必要性
    依据: 对偶乘子最大变化 81.4，平均变化 12.1，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-7.45，MAE=24.89
    -> [收紧约束] 在 positive_curve_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [目标函数改进] 在目标函数中引入与 positive_curve_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -7.45）；在 positive_curve_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🟡 [中] deficit_penalty_trigger (敏感性=0.629)
    依据: 预测场景额外紧约束 1 个时段（时段 [2]），预测误差导致约束被过早触发
    依据: 对偶乘子最大变化 67.4，平均变化 12.3，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-7.45，MAE=24.89
    -> [放宽约束] 适度放宽 deficit_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [目标函数改进] 在目标函数中引入与 deficit_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -7.45）；在 deficit_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] excess_penalty_trigger (敏感性=0.396)
    依据: 真实场景额外紧约束 1 个时段（时段 [2]），预测误差掩盖了该约束的必要性
    依据: 相关预测误差: da_price，偏差=-7.45，MAE=24.89
    -> [收紧约束] 在 excess_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [非对称约束] da_price 存在系统性低估（偏差 -7.45）；在 excess_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.300)

[总体诊断]
  da_price 系统性偏差最大（-7.45），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240724 详细归因报告 (|目标值差异|=23,967.52)
------------------------------------------------------------

[目标值对比]
  预测场景: -114,577.54
  真实场景: -138,545.07
  差异: -23,967.52 (-20.9%)

[约束敏感性排名 (Top 5)]

  [1] positive_curve_penalty_trigger
      敏感性评分: 0.783 | 优先级: 高
      对偶变化: 最大=75.76, 平均=20.81
      活跃集变化: -3 个时段
      预测场景新增紧约束时段: [1]
      真实场景新增紧约束时段: [3, 4, 16, 17]
      诊断: 对偶乘子最大变化为 75.8，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 3 个时段处于紧约束状态

  [2] deficit_penalty_trigger
      敏感性评分: 0.731 | 优先级: 高
      对偶变化: 最大=62.71, 平均=14.64
      活跃集变化: +3 个时段
      预测场景新增紧约束时段: [3, 4, 16, 17]
      真实场景新增紧约束时段: [1]
      诊断: 对偶乘子最大变化为 62.7，预测误差显著改变了该约束的边际价值；预测场景比真实场景多 3 个时段处于紧约束状态；新增紧约束时段: [3, 4, 16, 17]

  [3] excess_penalty_trigger
      敏感性评分: 0.514 | 优先级: 中
      对偶变化: 最大=8.42, 平均=2.31
      活跃集变化: -3 个时段
      预测场景新增紧约束时段: [1]
      真实场景新增紧约束时段: [3, 4, 16, 17]
      诊断: 真实场景比预测场景多 3 个时段处于紧约束状态

  [4] negative_curve_penalty_trigger
      敏感性评分: 0.300 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.251 | 优先级: 低
      对偶变化: 最大=62.71, 平均=14.64
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 62.7，预测误差显著改变了该约束的边际价值

[决策变化归因]

  Q_bid_seg:
    最大变化: 84.26, 平均变化: 17.68
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 43.8%)

  Q_bid:
    最大变化: 168.52, 平均变化: 35.35
    主导约束: positive_curve_penalty_trigger (贡献占比 22.9%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 84.26, 平均变化: 17.68
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 43.8%)

  Q_LT_clear:
    最大变化: 168.52, 平均变化: 35.35
    主导约束: positive_curve_penalty_trigger (贡献占比 22.9%)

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
    最大变化: 109.39, 平均变化: 22.51
    主导约束: positive_curve_penalty_trigger (贡献占比 22.8%)

[改进建议]
  展示前 4 / 4 条建议

  🔴 [高] positive_curve_penalty_trigger (敏感性=0.783)
    依据: 真实场景额外紧约束 3 个时段（时段 [3, 4, 16, 17]），预测误差掩盖了该约束的必要性
    依据: 对偶乘子最大变化 75.8，平均变化 20.8，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-8.50，MAE=36.96
    -> [收紧约束] 在 positive_curve_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [目标函数改进] 在目标函数中引入与 positive_curve_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -8.50）；在 positive_curve_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🔴 [高] deficit_penalty_trigger (敏感性=0.731)
    依据: 预测场景额外紧约束 3 个时段（时段 [3, 4, 16, 17]），预测误差导致约束被过早触发
    依据: 对偶乘子最大变化 62.7，平均变化 14.6，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-8.50，MAE=36.96
    -> [放宽约束] 适度放宽 deficit_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [目标函数改进] 在目标函数中引入与 deficit_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -8.50）；在 deficit_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🟡 [中] excess_penalty_trigger (敏感性=0.514)
    依据: 真实场景额外紧约束 3 个时段（时段 [3, 4, 16, 17]），预测误差掩盖了该约束的必要性
    依据: 相关预测误差: da_price，偏差=-8.50，MAE=36.96
    -> [收紧约束] 在 excess_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [非对称约束] da_price 存在系统性低估（偏差 -8.50）；在 excess_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.300)

[总体诊断]
  高敏感约束: ['positive_curve_penalty_trigger', 'deficit_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（-8.50），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240723 详细归因报告 (|目标值差异|=21,442.05)
------------------------------------------------------------

[目标值对比]
  预测场景: -122,013.94
  真实场景: -100,571.89
  差异: +21,442.05 (+17.6%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 0.596 | 优先级: 中
      对偶变化: 最大=59.00, 平均=10.96
      活跃集变化: -1 个时段
      预测场景新增紧约束时段: [4]
      真实场景新增紧约束时段: [1, 5]
      诊断: 对偶乘子最大变化为 59.0，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 1 个时段处于紧约束状态

  [2] positive_curve_penalty_trigger
      敏感性评分: 0.556 | 优先级: 中
      对偶变化: 最大=49.03, 平均=18.24
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [1, 5]
      真实场景新增紧约束时段: [4]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [1, 5]

  [3] excess_penalty_trigger
      敏感性评分: 0.382 | 优先级: 低
      对偶变化: 最大=5.45, 平均=2.03
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [1, 5]
      真实场景新增紧约束时段: [4]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [1, 5]

  [4] negative_curve_penalty_trigger
      敏感性评分: 0.300 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.236 | 优先级: 低
      对偶变化: 最大=59.00, 平均=10.96
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 59.0，预测误差显著改变了该约束的边际价值

[决策变化归因]

  Q_bid_seg:
    最大变化: 69.94, 平均变化: 10.57
    主导约束: positive_curve_penalty_trigger (贡献占比 42.6%)

  Q_bid:
    最大变化: 139.88, 平均变化: 21.14
    主导约束: total_bid_quantity (贡献占比 21.8%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 69.94, 平均变化: 10.57
    主导约束: positive_curve_penalty_trigger (贡献占比 42.6%)

  Q_LT_clear:
    最大变化: 139.88, 平均变化: 21.14
    主导约束: total_bid_quantity (贡献占比 21.8%)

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
    最大变化: 95.34, 平均变化: 13.15
    主导约束: total_bid_quantity (贡献占比 21.5%)

[改进建议]
  展示前 4 / 4 条建议

  🟡 [中] deficit_penalty_trigger (敏感性=0.596)
    依据: 真实场景额外紧约束 1 个时段（时段 [1, 5]），预测误差掩盖了该约束的必要性
    依据: 对偶乘子最大变化 59.0，平均变化 11.0，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+11.76，MAE=30.53
    -> [收紧约束] 在 deficit_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [目标函数改进] 在目标函数中引入与 deficit_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +11.76）；在 deficit_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟡 [中] positive_curve_penalty_trigger (敏感性=0.556)
    依据: 预测场景额外紧约束 1 个时段（时段 [1, 5]），预测误差导致约束被过早触发
    依据: 相关预测误差: da_price，偏差=+11.76，MAE=30.53
    -> [放宽约束] 适度放宽 positive_curve_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [非对称约束] da_price 存在系统性高估（偏差 +11.76）；在 positive_curve_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] excess_penalty_trigger (敏感性=0.382)
    依据: 预测场景额外紧约束 1 个时段（时段 [1, 5]），预测误差导致约束被过早触发
    依据: 相关预测误差: da_price，偏差=+11.76，MAE=30.53
    -> [放宽约束] 适度放宽 excess_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [非对称约束] da_price 存在系统性高估（偏差 +11.76）；在 excess_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.300)

[总体诊断]
  da_price 系统性偏差最大（+11.76），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240722 详细归因报告 (|目标值差异|=18,839.79)
------------------------------------------------------------

[目标值对比]
  预测场景: -77,586.43
  真实场景: -58,746.64
  差异: +18,839.79 (+24.3%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 0.797 | 优先级: 高
      对偶变化: 最大=64.16, 平均=16.13
      活跃集变化: -4 个时段
      真实场景新增紧约束时段: [1, 3, 4, 7]
      诊断: 对偶乘子最大变化为 64.2，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 4 个时段处于紧约束状态

  [2] positive_curve_penalty_trigger
      敏感性评分: 0.789 | 优先级: 高
      对偶变化: 最大=62.29, 平均=14.06
      活跃集变化: +4 个时段
      预测场景新增紧约束时段: [1, 3, 4, 7]
      诊断: 对偶乘子最大变化为 62.3，预测误差显著改变了该约束的边际价值；预测场景比真实场景多 4 个时段处于紧约束状态；新增紧约束时段: [1, 3, 4, 7]

  [3] excess_penalty_trigger
      敏感性评分: 0.568 | 优先级: 中
      对偶变化: 最大=6.92, 平均=1.56
      活跃集变化: +4 个时段
      预测场景新增紧约束时段: [1, 3, 4, 7]
      诊断: 预测场景比真实场景多 4 个时段处于紧约束状态；新增紧约束时段: [1, 3, 4, 7]

  [4] negative_curve_penalty_trigger
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: -1 个时段
      真实场景新增紧约束时段: [4]
      诊断: 真实场景比预测场景多 1 个时段处于紧约束状态

  [5] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.257 | 优先级: 低
      对偶变化: 最大=64.16, 平均=16.13
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 64.2，预测误差显著改变了该约束的边际价值

[决策变化归因]

  Q_bid_seg:
    最大变化: 96.09, 平均变化: 13.92
    主导约束: positive_curve_penalty_trigger (贡献占比 35.5%)

  Q_bid:
    最大变化: 192.18, 平均变化: 27.84
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 30.2%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 96.09, 平均变化: 13.92
    主导约束: positive_curve_penalty_trigger (贡献占比 35.5%)

  Q_LT_clear:
    最大变化: 192.18, 平均变化: 27.84
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 30.2%)

  Q_def:
    最大变化: 51.00, 平均变化: 2.12
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 71.6%)

  Q_exc:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_dev_neg:
    最大变化: 34.00, 平均变化: 1.42
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 71.6%)

  Q_dev_pos:
    最大变化: 96.03, 平均变化: 16.46
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 28.3%)

[改进建议]
  展示前 4 / 4 条建议

  🔴 [高] deficit_penalty_trigger (敏感性=0.797)
    依据: 真实场景额外紧约束 4 个时段（时段 [1, 3, 4, 7]），预测误差掩盖了该约束的必要性
    依据: 对偶乘子最大变化 64.2，平均变化 16.1，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+16.55，MAE=32.67
    -> [收紧约束] 在 deficit_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [目标函数改进] 在目标函数中引入与 deficit_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +16.55）；在 deficit_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🔴 [高] positive_curve_penalty_trigger (敏感性=0.789)
    依据: 预测场景额外紧约束 4 个时段（时段 [1, 3, 4, 7]），预测误差导致约束被过早触发
    依据: 对偶乘子最大变化 62.3，平均变化 14.1，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+16.55，MAE=32.67
    -> [放宽约束] 适度放宽 positive_curve_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [目标函数改进] 在目标函数中引入与 positive_curve_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +16.55）；在 positive_curve_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟡 [中] excess_penalty_trigger (敏感性=0.568)
    依据: 预测场景额外紧约束 4 个时段（时段 [1, 3, 4, 7]），预测误差导致约束被过早触发
    依据: 相关预测误差: da_price，偏差=+16.55，MAE=32.67
    -> [放宽约束] 适度放宽 excess_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [非对称约束] da_price 存在系统性高估（偏差 +16.55）；在 excess_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [4]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 negative_curve_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视

[总体诊断]
  高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+16.55），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240726 详细归因报告 (|目标值差异|=16,168.58)
------------------------------------------------------------

[目标值对比]
  预测场景: -71,605.04
  真实场景: -55,436.46
  差异: +16,168.58 (+22.6%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 0.702 | 优先级: 高
      对偶变化: 最大=85.53, 平均=15.28
      活跃集变化: -1 个时段
      预测场景新增紧约束时段: [17]
      真实场景新增紧约束时段: [5, 16]
      诊断: 对偶乘子最大变化为 85.5，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 1 个时段处于紧约束状态

  [2] positive_curve_penalty_trigger
      敏感性评分: 0.625 | 优先级: 中
      对偶变化: 最大=66.18, 平均=16.39
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [5, 16]
      真实场景新增紧约束时段: [17]
      诊断: 对偶乘子最大变化为 66.2，预测误差显著改变了该约束的边际价值；预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [5, 16]

  [3] excess_penalty_trigger
      敏感性评分: 0.389 | 优先级: 低
      对偶变化: 最大=7.35, 平均=1.82
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [5, 16]
      真实场景新增紧约束时段: [17]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [5, 16]

  [4] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.342 | 优先级: 低
      对偶变化: 最大=85.53, 平均=15.28
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 85.5，预测误差显著改变了该约束的边际价值

  [5] total_bid_quantity
      敏感性评分: 0.342 | 优先级: 低
      对偶变化: 最大=85.53, 平均=17.10
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 85.5，预测误差显著改变了该约束的边际价值

[决策变化归因]

  Q_bid_seg:
    最大变化: 81.81, 平均变化: 11.71
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 50.7%)

  Q_bid:
    最大变化: 163.63, 平均变化: 23.42
    主导约束: total_bid_quantity (贡献占比 25.0%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 81.81, 平均变化: 11.71
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 50.7%)

  Q_LT_clear:
    最大变化: 163.63, 平均变化: 23.42
    主导约束: total_bid_quantity (贡献占比 25.0%)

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
    最大变化: 111.83, 平均变化: 14.68
    主导约束: total_bid_quantity (贡献占比 25.3%)

[改进建议]
  展示前 7 / 7 条建议

  🔴 [高] deficit_penalty_trigger (敏感性=0.702)
    依据: 真实场景额外紧约束 1 个时段（时段 [5, 16]），预测误差掩盖了该约束的必要性
    依据: 对偶乘子最大变化 85.5，平均变化 15.3，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+6.51，MAE=34.01
    -> [收紧约束] 在 deficit_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [目标函数改进] 在目标函数中引入与 deficit_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +6.51）；在 deficit_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟡 [中] positive_curve_penalty_trigger (敏感性=0.625)
    依据: 预测场景额外紧约束 1 个时段（时段 [5, 16]），预测误差导致约束被过早触发
    依据: 对偶乘子最大变化 66.2，平均变化 16.4，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+6.51，MAE=34.01
    -> [放宽约束] 适度放宽 positive_curve_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [目标函数改进] 在目标函数中引入与 positive_curve_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +6.51）；在 positive_curve_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] excess_penalty_trigger (敏感性=0.389)
    依据: 预测场景额外紧约束 1 个时段（时段 [5, 16]），预测误差导致约束被过早触发
    依据: 相关预测误差: da_price，偏差=+6.51，MAE=34.01
    -> [放宽约束] 适度放宽 excess_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [非对称约束] da_price 存在系统性高估（偏差 +6.51）；在 excess_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] segment_clear_ge_bid_minus_big_m (敏感性=0.342)
    依据: 对偶乘子最大变化 85.5，平均变化 15.3，预测误差显著改变了该约束的边际价值
    -> [目标函数改进] 在目标函数中引入与 segment_clear_ge_bid_minus_big_m 相关的鲁棒性惩罚项，降低对预测误差的敏感性

  🟢 [低] total_bid_quantity (敏感性=0.342)
    依据: 对偶乘子最大变化 85.5，平均变化 17.1，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+6.51，MAE=34.01
    -> [目标函数改进] 在目标函数中引入与 total_bid_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +6.51）；在 total_bid_quantity 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] total_clear_quantity (敏感性=0.342)
    依据: 对偶乘子最大变化 85.5，平均变化 17.1，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+6.51，MAE=34.01
    -> [目标函数改进] 在目标函数中引入与 total_clear_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +6.51）；在 total_clear_quantity 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.300)

[总体诊断]
  高敏感约束: ['deficit_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+6.51），是约束敏感性的主要触发因素

[其余时段 Top 150 约束归因汇总]
  汇总自 5 个其余时段；按平均敏感性展示前 16 / 16 个约束。

  [1] deficit_penalty_trigger
    平均敏感性: 0.502 | 最大敏感性: 0.920 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,842.60
    平均变化: 对偶最大=60.910, 对偶平均=12.560, 活跃集=1.200, 松弛最大比=60583761.836, 松弛平均比=3662068.092
    优先级计数: 高=1, 中=2, 低=2
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240730', '20240725', '20240728', '20240731', '20240721']

  [2] positive_curve_penalty_trigger
    平均敏感性: 0.467 | 最大敏感性: 0.846 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,842.60
    平均变化: 对偶最大=52.108, 对偶平均=9.915, 活跃集=1.200, 松弛最大比=18183597.686, 松弛平均比=1889238.523
    优先级计数: 高=1, 中=2, 低=2
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240730', '20240725', '20240728', '20240731', '20240721']

  [3] excess_penalty_trigger
    平均敏感性: 0.282 | 最大敏感性: 0.574 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,842.60
    平均变化: 对偶最大=5.790, 对偶平均=1.102, 活跃集=1.200, 松弛最大比=56732824.309, 松弛平均比=5894424.110
    优先级计数: 高=0, 中=1, 低=4
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240730', '20240725', '20240728', '20240731', '20240721']

  [4] segment_clear_ge_bid_minus_big_m
    平均敏感性: 0.244 | 最大敏感性: 0.380 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,842.60
    平均变化: 对偶最大=60.910, 对偶平均=12.560, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240730', '20240725', '20240728', '20240731', '20240721']

  [5] total_bid_quantity
    平均敏感性: 0.244 | 最大敏感性: 0.380 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,842.60
    平均变化: 对偶最大=60.910, 对偶平均=13.661, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240730', '20240725', '20240728', '20240731', '20240721']

  [6] total_clear_quantity
    平均敏感性: 0.244 | 最大敏感性: 0.380 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,842.60
    平均变化: 对偶最大=60.910, 对偶平均=13.661, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240730', '20240725', '20240728', '20240731', '20240721']

  [7] negative_curve_penalty_trigger
    平均敏感性: 0.181 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,842.60
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=3.399, 松弛平均比=0.267
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240730', '20240725', '20240728', '20240731', '20240721']

  [8] segment_clear_le_bid
    平均敏感性: 0.023 | 最大敏感性: 0.034 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,842.60
    平均变化: 对偶最大=5.790, 对偶平均=1.102, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240730', '20240725', '20240728', '20240731', '20240721']

  [9] bid_upper_bound
    平均敏感性: 0.017 | 最大敏感性: 0.031 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,842.60
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.057, 松弛平均比=0.008
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240730', '20240725', '20240728', '20240731', '20240721']

  [10] segment_clear_le_binary_bound
    平均敏感性: 0.008 | 最大敏感性: 0.015 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,842.60
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.027, 松弛平均比=0.004
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240730', '20240725', '20240728', '20240731', '20240721']

  [11] price_clearing_if_cleared
    平均敏感性: 0.002 | 最大敏感性: 0.002 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,842.60
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.006, 松弛平均比=0.002
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240730', '20240725', '20240728', '20240731', '20240721']

  [12] price_clearing_if_not_cleared
    平均敏感性: 0.001 | 最大敏感性: 0.002 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,842.60
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.005, 松弛平均比=0.002
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240730', '20240725', '20240728', '20240731', '20240721']

  [13] bid_at_price_cap
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,842.60
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240730', '20240725', '20240728', '20240731', '20240721']

  [14] bid_price_lower_bound
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,842.60
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240730', '20240725', '20240728', '20240731', '20240721']

  [15] bid_price_upper_bound
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,842.60
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240730', '20240725', '20240728', '20240731', '20240721']

  [16] equal_bid_quantity_segments
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,842.60
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240730', '20240725', '20240728', '20240731', '20240721']

============================================================
