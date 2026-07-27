
============================================================
批量归因分析报告
============================================================

[各时段目标值汇总] (11 个时段)
  20240721: 目标值差异=+44,150.28, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20240722: 目标值差异=-13,400.73, 最敏感约束=negative_curve_penalty_trigger, 最差预测=forecast_load
  20240723: 目标值差异=-413.35, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load
  20240724: 目标值差异=-22,406.92, 最敏感约束=positive_curve_penalty_trigger, 最差预测=forecast_load
  20240725: 目标值差异=-5,728.55, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load
  20240726: 目标值差异=-9,517.56, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load
  20240727: 目标值差异=-5,805.18, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load
  20240728: 目标值差异=-3,725.12, 最敏感约束=positive_curve_penalty_trigger, 最差预测=forecast_load
  20240729: 目标值差异=-15,359.72, 最敏感约束=positive_curve_penalty_trigger, 最差预测=forecast_load
  20240730: 目标值差异=-13,932.00, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load
  20240731: 目标值差异=-6,411.90, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load

[跨时段优化模型归因]

============================================================
批量归因汇总
============================================================

[跨时段高频敏感约束] (11 个时段)

  deficit_penalty_trigger:
    出现频率: 6/11 (54.5%)
    平均敏感性: 0.494
    平均对偶变化: 63.10
    累计活跃集变化: 8 个时段

  positive_curve_penalty_trigger:
    出现频率: 3/11 (27.3%)
    平均敏感性: 0.566
    平均对偶变化: 49.44
    累计活跃集变化: 5 个时段

  excess_penalty_trigger:
    出现频率: 1/11 (9.1%)
    平均敏感性: 0.535
    平均对偶变化: 13.75
    累计活跃集变化: 3 个时段

[目标值差异统计]
  均值: -4777.34
  标准差: 17384.26
  最大值: +44150.28
  最小值: -22406.92

[批量预测偏差汇总]
  forecast_load: 平均MAE=17.41, 平均RMSE=22.67, 平均MBE=-10.34, 正态比例=0.91, 厚尾比例=0.91, 最差等级=失效
  da_price: 平均MAE=12.74, 平均RMSE=15.86, 平均MBE=-1.55, 正态比例=0.91, 厚尾比例=0.55, 最差等级=失效
  lt_price: 平均MAE=1.35, 平均RMSE=1.45, 平均MBE=+1.18, 正态比例=1.00, 厚尾比例=1.00, 最差等级=可靠

[全时段汇总预测-真实统计分析]

[预测误差统计]
  da_price: MAE=12.74, 偏差=-1.55, MAPE=4.1%
  forecast_load: MAE=17.41, 偏差=-10.34, MAPE=9.2%
  lt_price: MAE=1.35, 偏差=+1.18, MAPE=0.6%

[预测-真实偏差统计分析]
  分析特征数: 3
  RMSE 最差特征: da_price (RMSE=35.99)
  非正态特征: ['da_price', 'forecast_load', 'lt_price']
  厚尾特征: ['da_price', 'forecast_load', 'lt_price']
  不可靠特征: ['da_price', 'forecast_load']
  展示前 3 / 3 个特征偏差报告

  [特征] da_price
    精度: MAE=12.74, RMSE=35.99, MAPE=4.07%, MBE=-1.55, R2=0.074
    分布: 标准差=35.96, 偏度=-3.13, 峰度=+32.48, Shapiro-Wilk检验 p=0.0000, 正态=False
    分位数: P5=-14.55, P50=-1.70, P95=29.89, 厚尾=True (极端比例=4.92%)
    时序: 序列相关=True, 趋势=改善 (-5.12)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=4.07%, 方向准确率=88.64%
    可用性: 失效 | 方向性完全失效，参考意义为零 | 建议: 停用该信号，切换至基于规则的决策逻辑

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
    objective_pred: -80359.6
    objective_true: -36209.3
    objective_diff: 44150.3
    objective_diff_pct: 54.94
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.88
    total_binding_change: 9
    worst_forecast_variable: da_price
    worst_forecast_mae: 94.73
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+4.34），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.88
    top1_binding_change: -3
    top1_dual_max_change: 307.744
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.88
    top2_binding_change: 3
    top2_dual_max_change: 123.75
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.535
    top3_binding_change: 3
    top3_dual_max_change: 13.75

  时段: 20240722
    objective_pred: -45345.9
    objective_true: -58746.6
    objective_diff: -13400.7
    objective_diff_pct: -29.55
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
    top2_sensitivity: 0.346223
    top2_binding_change: 0
    top2_dual_max_change: 12.3442
    top3_constraint: deficit_penalty_trigger
    top3_sensitivity: 0.134717
    top3_binding_change: 0
    top3_dual_max_change: 11.9815

  时段: 20240723
    objective_pred: -100159
    objective_true: -100572
    objective_diff: -413.35
    objective_diff_pct: -0.41
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.409
    total_binding_change: 3
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 16.17
    overall_diagnosis: forecast_load 系统性偏差最大（-13.17），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.408921
    top1_binding_change: -1
    top1_dual_max_change: 12.2302
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.396271
    top2_binding_change: 1
    top2_dual_max_change: 9.06769
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.36403
    top3_binding_change: 1
    top3_dual_max_change: 1.00752

  时段: 20240724
    objective_pred: -116138
    objective_true: -138545
    objective_diff: -22406.9
    objective_diff_pct: -19.29
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: positive_curve_penalty_trigger
    top_sensitivity_score: 0.225
    total_binding_change: 0
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 20.13
    overall_diagnosis: forecast_load 系统性偏差最大（-16.02），是约束敏感性的主要触发因素
    top1_constraint: positive_curve_penalty_trigger
    top1_sensitivity: 0.225068
    top1_binding_change: 0
    top1_dual_max_change: 16.4836
    top2_constraint: deficit_penalty_trigger
    top2_sensitivity: 0.181584
    top2_binding_change: 0
    top2_dual_max_change: 12.7705
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.166459
    top3_binding_change: 0
    top3_dual_max_change: 1.83151

  时段: 20240725
    objective_pred: -71608.9
    objective_true: -77337.5
    objective_diff: -5728.55
    objective_diff_pct: -8
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 2
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.411
    total_binding_change: 3
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 20.88
    overall_diagnosis: forecast_load 系统性偏差最大（-14.29），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.410793
    top1_binding_change: 1
    top1_dual_max_change: 12.6982
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.400655
    top2_binding_change: -1
    top2_dual_max_change: 10.1637
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.364517
    top3_binding_change: -1
    top3_dual_max_change: 1.1293

  时段: 20240726
    objective_pred: -45918.9
    objective_true: -55436.5
    objective_diff: -9517.56
    objective_diff_pct: -20.73
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.424
    total_binding_change: 3
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 19.35
    overall_diagnosis: forecast_load 系统性偏差最大（-13.75），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.424362
    top1_binding_change: 1
    top1_dual_max_change: 16.0905
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.393991
    top2_binding_change: -1
    top2_dual_max_change: 8.49768
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.363777
    top3_binding_change: -1
    top3_dual_max_change: 0.944186

  时段: 20240727
    objective_pred: -60098.7
    objective_true: -65903.9
    objective_diff: -5805.18
    objective_diff_pct: -9.66
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.41
    total_binding_change: 3
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 23.8
    overall_diagnosis: forecast_load 系统性偏差最大（-14.84），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.409574
    top1_binding_change: 1
    top1_dual_max_change: 12.3936
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.383128
    top2_binding_change: -1
    top2_dual_max_change: 5.78198
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.36257
    top3_binding_change: -1
    top3_dual_max_change: 0.642442

  时段: 20240728
    objective_pred: -72266.5
    objective_true: -75991.6
    objective_diff: -3725.12
    objective_diff_pct: -5.15
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: positive_curve_penalty_trigger
    top_sensitivity_score: 0.159
    total_binding_change: 0
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 16.19
    overall_diagnosis: forecast_load 系统性偏差最大（-7.56），是约束敏感性的主要触发因素
    top1_constraint: positive_curve_penalty_trigger
    top1_sensitivity: 0.158951
    top1_binding_change: 0
    top1_dual_max_change: 12.0382
    top2_constraint: excess_penalty_trigger
    top2_sensitivity: 0.116148
    top2_binding_change: 0
    top2_dual_max_change: 1.33758
    top3_constraint: negative_curve_penalty_trigger
    top3_sensitivity: 0.110798
    top3_binding_change: 0
    top3_dual_max_change: 0

  时段: 20240729
    objective_pred: -78136.8
    objective_true: -93496.5
    objective_diff: -15359.7
    objective_diff_pct: -19.66
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: positive_curve_penalty_trigger
    top_sensitivity_score: 0.146
    total_binding_change: 0
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 21.45
    overall_diagnosis: forecast_load 系统性偏差最大（-9.05），是约束敏感性的主要触发因素
    top1_constraint: positive_curve_penalty_trigger
    top1_sensitivity: 0.14574
    top1_binding_change: 0
    top1_dual_max_change: 15.1238
    top2_constraint: deficit_penalty_trigger
    top2_sensitivity: 0.138732
    top2_binding_change: 0
    top2_dual_max_change: 9.46565
    top3_constraint: negative_curve_penalty_trigger
    top3_sensitivity: 0.10087
    top3_binding_change: 0
    top3_dual_max_change: 0

  时段: 20240730
    objective_pred: -109016
    objective_true: -122948
    objective_diff: -13932
    objective_diff_pct: -12.78
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.104
    total_binding_change: 0
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 16.58
    overall_diagnosis: forecast_load 系统性偏差最大（-8.80），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.103915
    top1_binding_change: 0
    top1_dual_max_change: 6.91615
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.103526
    top2_binding_change: 0
    top2_dual_max_change: 7.48374
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.0769169
    top3_binding_change: 0
    top3_dual_max_change: 0.831527

  时段: 20240731
    objective_pred: 8729.45
    objective_true: 2317.55
    objective_diff: -6411.9
    objective_diff_pct: -73.45
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 2
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.43
    total_binding_change: 3
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 17.38
    overall_diagnosis: forecast_load 系统性偏差最大（-7.04），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.429852
    top1_binding_change: -1
    top1_dual_max_change: 17.4629
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.417609
    top2_binding_change: 1
    top2_dual_max_change: 14.4024
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.366401
    top3_binding_change: 1
    top3_dual_max_change: 1.60026

[目标影响 Top 6 时段详细归因报告]

------------------------------------------------------------
时段 20240721 详细归因报告 (|目标值差异|=44,150.28)
------------------------------------------------------------

[目标值对比]
  预测场景: -80,359.61
  真实场景: -36,209.32
  差异: +44,150.28 (+54.9%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 0.880 | 优先级: 高
      对偶变化: 最大=307.74, 平均=49.34
      活跃集变化: -3 个时段
      预测场景新增紧约束时段: [9]
      真实场景新增紧约束时段: [2, 4, 5, 23]
      诊断: 对偶乘子最大变化为 307.7，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 3 个时段处于紧约束状态

  [2] positive_curve_penalty_trigger
      敏感性评分: 0.880 | 优先级: 高
      对偶变化: 最大=123.75, 平均=40.95
      活跃集变化: +3 个时段
      预测场景新增紧约束时段: [2, 4, 5, 23]
      真实场景新增紧约束时段: [9]
      诊断: 对偶乘子最大变化为 123.8，预测误差显著改变了该约束的边际价值；预测场景比真实场景多 3 个时段处于紧约束状态；新增紧约束时段: [2, 4, 5, 23]

  [3] excess_penalty_trigger
      敏感性评分: 0.535 | 优先级: 中
      对偶变化: 最大=13.75, 平均=4.55
      活跃集变化: +3 个时段
      预测场景新增紧约束时段: [2, 4, 5, 23]
      真实场景新增紧约束时段: [9]
      诊断: 预测场景比真实场景多 3 个时段处于紧约束状态；新增紧约束时段: [2, 4, 5, 23]

  [4] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=307.74, 平均=49.34
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 307.7，预测误差显著改变了该约束的边际价值

  [5] total_bid_quantity
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=307.74, 平均=53.89
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 307.7，预测误差显著改变了该约束的边际价值

[决策变化归因]

  Q_bid_seg:
    最大变化: 72.56, 平均变化: 14.26
    主导约束: positive_curve_penalty_trigger (贡献占比 28.3%)

  Q_bid:
    最大变化: 145.12, 平均变化: 28.52
    主导约束: positive_curve_penalty_trigger (贡献占比 22.6%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 72.56, 平均变化: 14.26
    主导约束: positive_curve_penalty_trigger (贡献占比 28.3%)

  Q_LT_clear:
    最大变化: 145.12, 平均变化: 28.52
    主导约束: positive_curve_penalty_trigger (贡献占比 22.6%)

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
    最大变化: 99.00, 平均变化: 19.29
    主导约束: positive_curve_penalty_trigger (贡献占比 22.8%)

[改进建议]
  展示前 7 / 7 条建议

  🔴 [高] deficit_penalty_trigger (敏感性=0.880)
    依据: 真实场景额外紧约束 3 个时段（时段 [2, 4, 5, 23]），预测误差掩盖了该约束的必要性
    依据: 对偶乘子最大变化 307.7，平均变化 49.3，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+4.34，MAE=94.73
    -> [收紧约束] 在 deficit_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [目标函数改进] 在目标函数中引入与 deficit_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +4.34）；在 deficit_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🔴 [高] positive_curve_penalty_trigger (敏感性=0.880)
    依据: 预测场景额外紧约束 3 个时段（时段 [2, 4, 5, 23]），预测误差导致约束被过早触发
    依据: 对偶乘子最大变化 123.8，平均变化 40.9，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+4.34，MAE=94.73
    -> [放宽约束] 适度放宽 positive_curve_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [目标函数改进] 在目标函数中引入与 positive_curve_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +4.34）；在 positive_curve_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟡 [中] excess_penalty_trigger (敏感性=0.535)
    依据: 预测场景额外紧约束 3 个时段（时段 [2, 4, 5, 23]），预测误差导致约束被过早触发
    依据: 相关预测误差: da_price，偏差=+4.34，MAE=94.73
    -> [放宽约束] 适度放宽 excess_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [非对称约束] da_price 存在系统性高估（偏差 +4.34）；在 excess_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] segment_clear_ge_bid_minus_big_m (敏感性=0.400)
    依据: 对偶乘子最大变化 307.7，平均变化 49.3，预测误差显著改变了该约束的边际价值
    -> [目标函数改进] 在目标函数中引入与 segment_clear_ge_bid_minus_big_m 相关的鲁棒性惩罚项，降低对预测误差的敏感性

  🟢 [低] total_bid_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 307.7，平均变化 53.9，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+4.34，MAE=94.73
    -> [目标函数改进] 在目标函数中引入与 total_bid_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +4.34）；在 total_bid_quantity 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] total_clear_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 307.7，平均变化 53.9，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+4.34，MAE=94.73
    -> [目标函数改进] 在目标函数中引入与 total_clear_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +4.34）；在 total_clear_quantity 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.300)

[总体诊断]
  高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+4.34），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240724 详细归因报告 (|目标值差异|=22,406.92)
------------------------------------------------------------

[目标值对比]
  预测场景: -116,138.14
  真实场景: -138,545.07
  差异: -22,406.92 (-19.3%)

[约束敏感性排名 (Top 5)]

  [1] positive_curve_penalty_trigger
      敏感性评分: 0.225 | 优先级: 低
      对偶变化: 最大=16.48, 平均=4.34
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [2] deficit_penalty_trigger
      敏感性评分: 0.182 | 优先级: 低
      对偶变化: 最大=12.77, 平均=2.10
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [3] excess_penalty_trigger
      敏感性评分: 0.166 | 优先级: 低
      对偶变化: 最大=1.83, 平均=0.48
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [4] negative_curve_penalty_trigger
      敏感性评分: 0.159 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.051 | 优先级: 低
      对偶变化: 最大=12.77, 平均=2.10
      活跃集变化: +0 个时段
      诊断: 敏感性较低

[决策变化归因]

  Q_bid_seg:
    最大变化: 33.78, 平均变化: 7.82
    主导约束: positive_curve_penalty_trigger (贡献占比 19.9%)

  Q_bid:
    最大变化: 67.57, 平均变化: 15.64
    主导约束: positive_curve_penalty_trigger (贡献占比 48.5%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 33.78, 平均变化: 7.82
    主导约束: positive_curve_penalty_trigger (贡献占比 19.9%)

  Q_LT_clear:
    最大变化: 67.57, 平均变化: 15.64
    主导约束: positive_curve_penalty_trigger (贡献占比 48.5%)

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
    主导约束: positive_curve_penalty_trigger (贡献占比 65.9%)

[改进建议]
  展示前 0 / 0 条建议

[总体诊断]
  forecast_load 系统性偏差最大（-16.02），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240729 详细归因报告 (|目标值差异|=15,359.72)
------------------------------------------------------------

[目标值对比]
  预测场景: -78,136.75
  真实场景: -93,496.47
  差异: -15,359.72 (-19.7%)

[约束敏感性排名 (Top 5)]

  [1] positive_curve_penalty_trigger
      敏感性评分: 0.146 | 优先级: 低
      对偶变化: 最大=15.12, 平均=3.44
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [2] deficit_penalty_trigger
      敏感性评分: 0.139 | 优先级: 低
      对偶变化: 最大=9.47, 平均=2.05
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [3] negative_curve_penalty_trigger
      敏感性评分: 0.101 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [4] excess_penalty_trigger
      敏感性评分: 0.092 | 优先级: 低
      对偶变化: 最大=1.68, 平均=0.38
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.038 | 优先级: 低
      对偶变化: 最大=9.47, 平均=2.05
      活跃集变化: +0 个时段
      诊断: 敏感性较低

[决策变化归因]

  Q_bid_seg:
    最大变化: 27.31, 平均变化: 9.27
    主导约束: total_bid_quantity (贡献占比 21.8%)

  Q_bid:
    最大变化: 54.61, 平均变化: 18.54
    主导约束: positive_curve_penalty_trigger (贡献占比 55.8%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 27.31, 平均变化: 9.27
    主导约束: total_bid_quantity (贡献占比 21.8%)

  Q_LT_clear:
    最大变化: 54.61, 平均变化: 18.54
    主导约束: positive_curve_penalty_trigger (贡献占比 55.8%)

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
    最大变化: 26.80, 平均变化: 8.23
    主导约束: positive_curve_penalty_trigger (贡献占比 69.7%)

[改进建议]
  展示前 0 / 0 条建议

[总体诊断]
  forecast_load 系统性偏差最大（-9.05），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240730 详细归因报告 (|目标值差异|=13,932.00)
------------------------------------------------------------

[目标值对比]
  预测场景: -109,015.97
  真实场景: -122,947.97
  差异: -13,932.00 (-12.8%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 0.104 | 优先级: 低
      对偶变化: 最大=6.92, 平均=1.47
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [2] positive_curve_penalty_trigger
      敏感性评分: 0.104 | 优先级: 低
      对偶变化: 最大=7.48, 平均=1.95
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [3] excess_penalty_trigger
      敏感性评分: 0.077 | 优先级: 低
      对偶变化: 最大=0.83, 平均=0.22
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [4] negative_curve_penalty_trigger
      敏感性评分: 0.076 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.028 | 优先级: 低
      对偶变化: 最大=6.92, 平均=1.47
      活跃集变化: +0 个时段
      诊断: 敏感性较低

[决策变化归因]

  Q_bid_seg:
    最大变化: 22.73, 平均变化: 6.15
    主导约束: total_bid_quantity (贡献占比 21.2%)

  Q_bid:
    最大变化: 45.46, 平均变化: 12.30
    主导约束: positive_curve_penalty_trigger (贡献占比 44.7%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 22.73, 平均变化: 6.15
    主导约束: total_bid_quantity (贡献占比 21.2%)

  Q_LT_clear:
    最大变化: 45.46, 平均变化: 12.30
    主导约束: positive_curve_penalty_trigger (贡献占比 44.7%)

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
    主导约束: positive_curve_penalty_trigger (贡献占比 57.9%)

[改进建议]
  展示前 0 / 0 条建议

[总体诊断]
  forecast_load 系统性偏差最大（-8.80），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240722 详细归因报告 (|目标值差异|=13,400.73)
------------------------------------------------------------

[目标值对比]
  预测场景: -45,345.91
  真实场景: -58,746.64
  差异: -13,400.73 (-29.6%)

[约束敏感性排名 (Top 5)]

  [1] negative_curve_penalty_trigger
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: -1 个时段
      真实场景新增紧约束时段: [4]
      诊断: 真实场景比预测场景多 1 个时段处于紧约束状态

  [2] positive_curve_penalty_trigger
      敏感性评分: 0.346 | 优先级: 低
      对偶变化: 最大=12.34, 平均=1.91
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [3] deficit_penalty_trigger
      敏感性评分: 0.135 | 优先级: 低
      对偶变化: 最大=11.98, 平均=2.10
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [4] excess_penalty_trigger
      敏感性评分: 0.114 | 优先级: 低
      对偶变化: 最大=1.37, 平均=0.21
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.048 | 优先级: 低
      对偶变化: 最大=11.98, 平均=2.10
      活跃集变化: +0 个时段
      诊断: 敏感性较低

[决策变化归因]

  Q_bid_seg:
    最大变化: 28.18, 平均变化: 6.96
    主导约束: positive_curve_penalty_trigger (贡献占比 31.6%)

  Q_bid:
    最大变化: 56.36, 平均变化: 13.91
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 32.7%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: negative_curve_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: negative_curve_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 28.18, 平均变化: 6.96
    主导约束: positive_curve_penalty_trigger (贡献占比 31.6%)

  Q_LT_clear:
    最大变化: 56.36, 平均变化: 13.91
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 32.7%)

  Q_def:
    最大变化: 51.00, 平均变化: 2.12
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 81.7%)

  Q_exc:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: negative_curve_penalty_trigger (贡献占比 0.0%)

  Q_dev_neg:
    最大变化: 34.00, 平均变化: 1.42
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 81.7%)

  Q_dev_pos:
    最大变化: 20.29, 平均变化: 4.19
    主导约束: positive_curve_penalty_trigger (贡献占比 65.4%)

[改进建议]
  展示前 2 / 2 条建议

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [4]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 negative_curve_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] positive_curve_penalty_trigger (敏感性=0.346)
    依据: 相关预测误差: da_price，偏差=-0.25，MAE=4.02
    -> [非对称约束] da_price 存在系统性低估（偏差 -0.25）；在 positive_curve_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

[总体诊断]
  forecast_load 系统性偏差最大（-9.62），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240726 详细归因报告 (|目标值差异|=9,517.56)
------------------------------------------------------------

[目标值对比]
  预测场景: -45,918.90
  真实场景: -55,436.46
  差异: -9,517.56 (-20.7%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 0.424 | 优先级: 中
      对偶变化: 最大=16.09, 平均=2.70
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [17]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [17]

  [2] positive_curve_penalty_trigger
      敏感性评分: 0.394 | 优先级: 低
      对偶变化: 最大=8.50, 平均=2.16
      活跃集变化: -1 个时段
      真实场景新增紧约束时段: [17]
      诊断: 真实场景比预测场景多 1 个时段处于紧约束状态

  [3] excess_penalty_trigger
      敏感性评分: 0.364 | 优先级: 低
      对偶变化: 最大=0.94, 平均=0.24
      活跃集变化: -1 个时段
      真实场景新增紧约束时段: [17]
      诊断: 真实场景比预测场景多 1 个时段处于紧约束状态

  [4] negative_curve_penalty_trigger
      敏感性评分: 0.300 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.064 | 优先级: 低
      对偶变化: 最大=16.09, 平均=2.70
      活跃集变化: +0 个时段
      诊断: 敏感性较低

[决策变化归因]

  Q_bid_seg:
    最大变化: 81.42, 平均变化: 10.04
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 42.4%)

  Q_bid:
    最大变化: 162.83, 平均变化: 20.09
    主导约束: positive_curve_penalty_trigger (贡献占比 34.8%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 81.42, 平均变化: 10.04
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 42.4%)

  Q_LT_clear:
    最大变化: 162.83, 平均变化: 20.09
    主导约束: positive_curve_penalty_trigger (贡献占比 34.8%)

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
    最大变化: 111.83, 平均变化: 9.80
    主导约束: positive_curve_penalty_trigger (贡献占比 39.8%)

[改进建议]
  展示前 4 / 4 条建议

  🟡 [中] deficit_penalty_trigger (敏感性=0.424)
    依据: 预测场景额外紧约束 1 个时段（时段 [17]），预测误差导致约束被过早触发
    依据: 相关预测误差: da_price，偏差=-1.71，MAE=4.84
    -> [放宽约束] 适度放宽 deficit_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [非对称约束] da_price 存在系统性低估（偏差 -1.71）；在 deficit_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] positive_curve_penalty_trigger (敏感性=0.394)
    依据: 真实场景额外紧约束 1 个时段（时段 [17]），预测误差掩盖了该约束的必要性
    依据: 相关预测误差: da_price，偏差=-1.71，MAE=4.84
    -> [收紧约束] 在 positive_curve_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [非对称约束] da_price 存在系统性低估（偏差 -1.71）；在 positive_curve_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] excess_penalty_trigger (敏感性=0.364)
    依据: 真实场景额外紧约束 1 个时段（时段 [17]），预测误差掩盖了该约束的必要性
    依据: 相关预测误差: da_price，偏差=-1.71，MAE=4.84
    -> [收紧约束] 在 excess_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [非对称约束] da_price 存在系统性低估（偏差 -1.71）；在 excess_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.300)

[总体诊断]
  forecast_load 系统性偏差最大（-13.75），是约束敏感性的主要触发因素

[其余时段 Top 150 约束归因汇总]
  汇总自 5 个其余时段；按平均敏感性展示前 16 / 16 个约束。

  [1] deficit_penalty_trigger
    平均敏感性: 0.354 | 最大敏感性: 0.430 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,416.82
    平均变化: 对偶最大=13.168, 对偶平均=2.766, 活跃集=0.800, 松弛最大比=54700454.990, 松弛平均比=2279185.677
    优先级计数: 高=0, 中=4, 低=1
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240731', '20240727', '20240725', '20240728', '20240723']

  [2] positive_curve_penalty_trigger
    平均敏感性: 0.351 | 最大敏感性: 0.418 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,416.82
    平均变化: 对偶最大=10.291, 对偶平均=1.986, 活跃集=0.800, 松弛最大比=17854841.344, 松弛平均比=743951.779
    优先级计数: 高=0, 中=2, 低=3
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240731', '20240727', '20240725', '20240728', '20240723']

  [3] excess_penalty_trigger
    平均敏感性: 0.315 | 最大敏感性: 0.366 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,416.82
    平均变化: 对偶最大=1.143, 对偶平均=0.221, 活跃集=0.800, 松弛最大比=55707103.990, 松弛平均比=2321129.389
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240731', '20240727', '20240725', '20240728', '20240723']

  [4] negative_curve_penalty_trigger
    平均敏感性: 0.250 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,416.82
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=3.493, 松弛平均比=0.255
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240731', '20240727', '20240725', '20240728', '20240723']

  [5] segment_clear_ge_bid_minus_big_m
    平均敏感性: 0.053 | 最大敏感性: 0.070 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,416.82
    平均变化: 对偶最大=13.168, 对偶平均=2.766, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240731', '20240727', '20240725', '20240728', '20240723']

  [6] total_bid_quantity
    平均敏感性: 0.053 | 最大敏感性: 0.070 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,416.82
    平均变化: 对偶最大=13.168, 对偶平均=2.987, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240731', '20240727', '20240725', '20240728', '20240723']

  [7] total_clear_quantity
    平均敏感性: 0.053 | 最大敏感性: 0.070 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,416.82
    平均变化: 对偶最大=13.168, 对偶平均=2.987, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240731', '20240727', '20240725', '20240728', '20240723']

  [8] bid_upper_bound
    平均敏感性: 0.024 | 最大敏感性: 0.038 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,416.82
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.080, 松弛平均比=0.010
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240731', '20240727', '20240725', '20240728', '20240723']

  [9] segment_clear_le_binary_bound
    平均敏感性: 0.011 | 最大敏感性: 0.018 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,416.82
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.038, 松弛平均比=0.005
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240731', '20240727', '20240725', '20240728', '20240723']

  [10] segment_clear_le_bid
    平均敏感性: 0.005 | 最大敏感性: 0.006 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,416.82
    平均变化: 对偶最大=1.143, 对偶平均=0.221, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240731', '20240727', '20240725', '20240728', '20240723']

  [11] price_clearing_if_cleared
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,416.82
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.001, 松弛平均比=0.001
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240731', '20240727', '20240725', '20240728', '20240723']

  [12] price_clearing_if_not_cleared
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,416.82
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.001, 松弛平均比=0.001
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240731', '20240727', '20240725', '20240728', '20240723']

  [13] bid_at_price_cap
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,416.82
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240731', '20240727', '20240725', '20240728', '20240723']

  [14] bid_price_lower_bound
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,416.82
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240731', '20240727', '20240725', '20240728', '20240723']

  [15] bid_price_upper_bound
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,416.82
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240731', '20240727', '20240725', '20240728', '20240723']

  [16] equal_bid_quantity_segments
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 5 | 平均 |目标值差异|: 4,416.82
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=5
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240731', '20240727', '20240725', '20240728', '20240723']

============================================================
