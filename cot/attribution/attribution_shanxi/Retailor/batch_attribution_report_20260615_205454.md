
============================================================
批量归因分析报告
============================================================

[各时段目标值汇总] (8 个时段)
  20250305: 目标值差异=+94,240.39, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20250306: 目标值差异=+99,715.49, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20250307: 目标值差异=-12,168.97, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20250308: 目标值差异=+65,625.85, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20250309: 目标值差异=+16,803.85, 最敏感约束=positive_curve_penalty_trigger, 最差预测=da_price
  20250310: 目标值差异=+123,340.03, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price
  20250311: 目标值差异=+192,113.68, 最敏感约束=positive_curve_penalty_trigger, 最差预测=da_price
  20250312: 目标值差异=+3,739.36, 最敏感约束=deficit_penalty_trigger, 最差预测=da_price

[跨时段优化模型归因]

============================================================
批量归因汇总
============================================================

[跨时段高频敏感约束] (8 个时段)

  deficit_penalty_trigger:
    出现频率: 8/8 (100.0%)
    平均敏感性: 0.910
    平均对偶变化: 327.14
    累计活跃集变化: 36 个时段

  positive_curve_penalty_trigger:
    出现频率: 8/8 (100.0%)
    平均敏感性: 0.910
    平均对偶变化: 597.48
    累计活跃集变化: 36 个时段

  excess_penalty_trigger:
    出现频率: 8/8 (100.0%)
    平均敏感性: 0.760
    平均对偶变化: 66.39
    累计活跃集变化: 36 个时段

[目标值差异统计]
  均值: +72926.21
  标准差: 68816.72
  最大值: +192113.68
  最小值: -12168.97

[批量预测偏差汇总]
  da_price: 平均MAE=193.85, 平均RMSE=262.00, 平均MBE=+4.54, 正态比例=0.50, 厚尾比例=0.38, 最差等级=失效
  lt_price: 平均MAE=2.11, 平均RMSE=2.23, 平均MBE=-2.11, 正态比例=1.00, 厚尾比例=1.00, 最差等级=可靠
  forecast_load: 平均MAE=1.23, 平均RMSE=1.58, 平均MBE=-0.59, 正态比例=1.00, 厚尾比例=0.62, 最差等级=可靠

[全时段汇总预测-真实统计分析]

[预测误差统计]
  da_price: MAE=193.85, 偏差=+4.54, MAPE=232586006.8%
  forecast_load: MAE=1.23, 偏差=-0.59, MAPE=0.7%
  lt_price: MAE=2.11, 偏差=-2.11, MAPE=1.0%

[预测-真实偏差统计分析]
  分析特征数: 3
  RMSE 最差特征: da_price (RMSE=265.02)
  非正态特征: ['da_price']
  厚尾特征: ['da_price', 'forecast_load', 'lt_price']
  不可靠特征: ['da_price']
  展示前 3 / 3 个特征偏差报告

  [特征] da_price
    精度: MAE=193.85, RMSE=265.02, MAPE=194.58%, MBE=+4.54, R2=-0.492
    分布: 标准差=264.98, 偏度=+1.19, 峰度=+3.31, Shapiro-Wilk检验 p=0.0000, 正态=False
    分位数: P5=-329.38, P50=-20.50, P95=436.15, 厚尾=True (极端比例=4.69%)
    时序: 序列相关=False, 趋势=退化 (+4651716406371.27)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=2325858203311.47%, 方向准确率=58.33%
    可用性: 失效 | 方向性完全失效，参考意义为零 | 建议: 停用该信号，切换至基于规则的决策逻辑

  [特征] lt_price
    精度: MAE=2.11, RMSE=2.23, MAPE=1.02%, MBE=-2.11, R2=1.000
    分布: 标准差=0.72, 偏度=+0.10, 峰度=+0.32, Shapiro-Wilk检验 p=0.6474, 正态=True
    分位数: P5=-3.23, P50=-2.09, P95=-0.81, 厚尾=True (极端比例=85.42%)
    时序: 序列相关=False, 趋势=稳定 (-0.07)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=1.02%, 方向准确率=100.00%
    可用性: 可靠 | R²满足决策参考信号要求 | 建议: 可用于辅助决策判断

  [特征] forecast_load
    精度: MAE=1.23, RMSE=1.59, MAPE=0.70%, MBE=-0.59, R2=0.988
    分布: 标准差=1.48, 偏度=-0.20, 峰度=+0.19, Shapiro-Wilk检验 p=0.2944, 正态=True
    分位数: P5=-3.22, P50=-0.48, P95=2.02, 厚尾=True (极端比例=7.29%)
    时序: 序列相关=False, 趋势=稳定 (+0.11)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=0.70%, 方向准确率=97.40%
    可用性: 可靠 | R²满足决策参考信号要求 | 建议: 可用于辅助决策判断

[批量汇总明细行]

  时段: 20250305
    objective_pred: -69141.4
    objective_true: 25099
    objective_diff: 94240.4
    objective_diff_pct: 136.3
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.82
    total_binding_change: 6
    worst_forecast_variable: da_price
    worst_forecast_mae: 196.04
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+4.71），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.82
    top1_binding_change: -2
    top1_dual_max_change: 327.02
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.82
    top2_binding_change: 2
    top2_dual_max_change: 538.33
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.659258
    top3_binding_change: 2
    top3_dual_max_change: 59.8144

  时段: 20250306
    objective_pred: -593714
    objective_true: -493998
    objective_diff: 99715.5
    objective_diff_pct: 16.8
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 3
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.7
    total_binding_change: 0
    worst_forecast_variable: da_price
    worst_forecast_mae: 226.08
    overall_diagnosis: da_price 系统性偏差最大（+22.07），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.7
    top1_binding_change: 0
    top1_dual_max_change: 240.953
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.7
    top2_binding_change: 0
    top2_dual_max_change: 741.32
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.629475
    top3_binding_change: 0
    top3_dual_max_change: 82.3689

  时段: 20250307
    objective_pred: -133779
    objective_true: -145948
    objective_diff: -12169
    objective_diff_pct: -9.1
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 1
    total_binding_change: 21
    worst_forecast_variable: da_price
    worst_forecast_mae: 242.42
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger', 'excess_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（-64.05），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 1
    top1_binding_change: 7
    top1_dual_max_change: 394.647
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 1
    top2_binding_change: -7
    top2_dual_max_change: 536.469
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.838431
    top3_binding_change: -7
    top3_dual_max_change: 59.6076

  时段: 20250308
    objective_pred: -60778
    objective_true: 4847.82
    objective_diff: 65625.9
    objective_diff_pct: 107.98
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.88
    total_binding_change: 9
    worst_forecast_variable: da_price
    worst_forecast_mae: 198.07
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'excess_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（-22.72），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.88
    top1_binding_change: 3
    top1_dual_max_change: 353.364
    top2_constraint: excess_penalty_trigger
    top2_sensitivity: 0.88
    top2_binding_change: -3
    top2_dual_max_change: 131.416
    top3_constraint: positive_curve_penalty_trigger
    top3_sensitivity: 0.88
    top3_binding_change: -3
    top3_dual_max_change: 1182.74

  时段: 20250309
    objective_pred: 78745.7
    objective_true: 95549.5
    objective_diff: 16803.8
    objective_diff_pct: 21.34
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: positive_curve_penalty_trigger
    top_sensitivity_score: 1
    total_binding_change: 18
    worst_forecast_variable: da_price
    worst_forecast_mae: 167.8
    overall_diagnosis: 高敏感约束: ['positive_curve_penalty_trigger', 'deficit_penalty_trigger', 'excess_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（-36.08），是约束敏感性的主要触发因素
    top1_constraint: positive_curve_penalty_trigger
    top1_sensitivity: 1
    top1_binding_change: 6
    top1_dual_max_change: 410.633
    top2_constraint: deficit_penalty_trigger
    top2_sensitivity: 1
    top2_binding_change: -6
    top2_dual_max_change: 300.29
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.782504
    top3_binding_change: 6
    top3_dual_max_change: 45.6259

  时段: 20250310
    objective_pred: -65632.1
    objective_true: 57708
    objective_diff: 123340
    objective_diff_pct: 187.93
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 1
    total_binding_change: 18
    worst_forecast_variable: da_price
    worst_forecast_mae: 166.06
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger', 'excess_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+35.35），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 1
    top1_binding_change: -6
    top1_dual_max_change: 282.123
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 1
    top2_binding_change: 6
    top2_dual_max_change: 471.893
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.80973
    top3_binding_change: 6
    top3_dual_max_change: 52.4326

  时段: 20250311
    objective_pred: 42230
    objective_true: 234344
    objective_diff: 192114
    objective_diff_pct: 454.92
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: positive_curve_penalty_trigger
    top_sensitivity_score: 1
    total_binding_change: 27
    worst_forecast_variable: da_price
    worst_forecast_mae: 164.96
    overall_diagnosis: 高敏感约束: ['positive_curve_penalty_trigger', 'deficit_penalty_trigger', 'excess_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+86.20），是约束敏感性的主要触发因素
    top1_constraint: positive_curve_penalty_trigger
    top1_sensitivity: 1
    top1_binding_change: 9
    top1_dual_max_change: 400.337
    top2_constraint: deficit_penalty_trigger
    top2_sensitivity: 1
    top2_binding_change: -9
    top2_dual_max_change: 407.97
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.777928
    top3_binding_change: 9
    top3_dual_max_change: 44.4819

  时段: 20250312
    objective_pred: -179273
    objective_true: -175534
    objective_diff: 3739.36
    objective_diff_pct: 2.09
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.88
    total_binding_change: 9
    worst_forecast_variable: da_price
    worst_forecast_mae: 189.38
    overall_diagnosis: 高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger', 'excess_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+10.84），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.88
    top1_binding_change: -3
    top1_dual_max_change: 310.718
    top2_constraint: positive_curve_penalty_trigger
    top2_sensitivity: 0.88
    top2_binding_change: 3
    top2_dual_max_change: 498.127
    top3_constraint: excess_penalty_trigger
    top3_sensitivity: 0.70139
    top3_binding_change: 3
    top3_dual_max_change: 55.3474

[目标影响 Top 6 时段详细归因报告]

------------------------------------------------------------
时段 20250311 详细归因报告 (|目标值差异|=192,113.68)
------------------------------------------------------------

[目标值对比]
  预测场景: 42,230.01
  真实场景: 234,343.68
  差异: +192,113.68 (+454.9%)

[约束敏感性排名 (Top 5)]

  [1] positive_curve_penalty_trigger
      敏感性评分: 1.000 | 优先级: 高
      对偶变化: 最大=400.34, 平均=55.47
      活跃集变化: +9 个时段
      预测场景新增紧约束时段: [3, 4, 5, 7, 8, 9, 11, 13, 18]
      诊断: 对偶乘子最大变化为 400.3，预测误差显著改变了该约束的边际价值；预测场景比真实场景多 9 个时段处于紧约束状态；新增紧约束时段: [3, 4, 5, 7, 8, 9, 11, 13, 18]

  [2] deficit_penalty_trigger
      敏感性评分: 1.000 | 优先级: 高
      对偶变化: 最大=407.97, 平均=103.39
      活跃集变化: -9 个时段
      真实场景新增紧约束时段: [3, 4, 5, 7, 8, 9, 11, 13, 18]
      诊断: 对偶乘子最大变化为 408.0，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 9 个时段处于紧约束状态

  [3] excess_penalty_trigger
      敏感性评分: 0.778 | 优先级: 高
      对偶变化: 最大=44.48, 平均=6.16
      活跃集变化: +9 个时段
      预测场景新增紧约束时段: [3, 4, 5, 7, 8, 9, 11, 13, 18]
      诊断: 预测场景比真实场景多 9 个时段处于紧约束状态；新增紧约束时段: [3, 4, 5, 7, 8, 9, 11, 13, 18]

  [4] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=407.97, 平均=103.39
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 408.0，预测误差显著改变了该约束的边际价值

  [5] total_bid_quantity
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=452.45, 平均=109.55
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 452.5，预测误差显著改变了该约束的边际价值

[决策变化归因]

  Q_bid_seg:
    最大变化: 78.07, 平均变化: 24.46
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 26.1%)

  Q_bid:
    最大变化: 156.15, 平均变化: 48.92
    主导约束: positive_curve_penalty_trigger (贡献占比 23.1%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 78.07, 平均变化: 24.46
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 26.1%)

  Q_LT_clear:
    最大变化: 156.15, 平均变化: 48.92
    主导约束: positive_curve_penalty_trigger (贡献占比 23.1%)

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
    最大变化: 105.65, 平均变化: 33.18
    主导约束: positive_curve_penalty_trigger (贡献占比 23.2%)

[改进建议]
  展示前 6 / 6 条建议

  🔴 [高] positive_curve_penalty_trigger (敏感性=1.000)
    依据: 预测场景额外紧约束 9 个时段（时段 [3, 4, 5, 7, 8, 9, 11, 13, 18]），预测误差导致约束被过早触发
    依据: 对偶乘子最大变化 400.3，平均变化 55.5，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+86.20，MAE=164.96
    -> [放宽约束] 适度放宽 positive_curve_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [目标函数改进] 在目标函数中引入与 positive_curve_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +86.20）；在 positive_curve_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🔴 [高] deficit_penalty_trigger (敏感性=1.000)
    依据: 真实场景额外紧约束 9 个时段（时段 [3, 4, 5, 7, 8, 9, 11, 13, 18]），预测误差掩盖了该约束的必要性
    依据: 对偶乘子最大变化 408.0，平均变化 103.4，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+86.20，MAE=164.96
    -> [收紧约束] 在 deficit_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [目标函数改进] 在目标函数中引入与 deficit_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +86.20）；在 deficit_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🔴 [高] excess_penalty_trigger (敏感性=0.778)
    依据: 预测场景额外紧约束 9 个时段（时段 [3, 4, 5, 7, 8, 9, 11, 13, 18]），预测误差导致约束被过早触发
    依据: 相关预测误差: da_price，偏差=+86.20，MAE=164.96
    -> [放宽约束] 适度放宽 excess_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [非对称约束] da_price 存在系统性高估（偏差 +86.20）；在 excess_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] segment_clear_ge_bid_minus_big_m (敏感性=0.400)
    依据: 对偶乘子最大变化 408.0，平均变化 103.4，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+86.20，MAE=164.96
    -> [目标函数改进] 在目标函数中引入与 segment_clear_ge_bid_minus_big_m 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +86.20）；在 segment_clear_ge_bid_minus_big_m 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] total_bid_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 452.5，平均变化 109.5，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+86.20，MAE=164.96
    -> [目标函数改进] 在目标函数中引入与 total_bid_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +86.20）；在 total_bid_quantity 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] total_clear_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 452.5，平均变化 109.5，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+86.20，MAE=164.96
    -> [目标函数改进] 在目标函数中引入与 total_clear_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +86.20）；在 total_clear_quantity 中引入非对称裕量，为高估留出更多缓冲

[总体诊断]
  高敏感约束: ['positive_curve_penalty_trigger', 'deficit_penalty_trigger', 'excess_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+86.20），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20250310 详细归因报告 (|目标值差异|=123,340.03)
------------------------------------------------------------

[目标值对比]
  预测场景: -65,632.06
  真实场景: 57,707.97
  差异: +123,340.03 (+187.9%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 1.000 | 优先级: 高
      对偶变化: 最大=282.12, 平均=88.51
      活跃集变化: -6 个时段
      预测场景新增紧约束时段: [8, 17]
      真实场景新增紧约束时段: [0, 2, 12, 13, 14, 15, 20, 23]
      诊断: 对偶乘子最大变化为 282.1，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 6 个时段处于紧约束状态

  [2] positive_curve_penalty_trigger
      敏感性评分: 1.000 | 优先级: 高
      对偶变化: 最大=471.89, 平均=69.90
      活跃集变化: +6 个时段
      预测场景新增紧约束时段: [0, 2, 12, 13, 14, 15, 20, 23]
      真实场景新增紧约束时段: [8, 17]
      诊断: 对偶乘子最大变化为 471.9，预测误差显著改变了该约束的边际价值；预测场景比真实场景多 6 个时段处于紧约束状态；新增紧约束时段: [0, 2, 12, 13, 14, 15, 20, 23]

  [3] excess_penalty_trigger
      敏感性评分: 0.810 | 优先级: 高
      对偶变化: 最大=52.43, 平均=7.77
      活跃集变化: +6 个时段
      预测场景新增紧约束时段: [0, 2, 12, 13, 14, 15, 20, 23]
      真实场景新增紧约束时段: [8, 17]
      诊断: 对偶乘子最大变化为 52.4，预测误差显著改变了该约束的边际价值；预测场景比真实场景多 6 个时段处于紧约束状态；新增紧约束时段: [0, 2, 12, 13, 14, 15, 20, 23]

  [4] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=282.12, 平均=88.51
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 282.1，预测误差显著改变了该约束的边际价值

  [5] total_bid_quantity
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=282.12, 平均=96.28
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 282.1，预测误差显著改变了该约束的边际价值

[决策变化归因]

  Q_bid_seg:
    最大变化: 75.62, 平均变化: 28.58
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 40.2%)

  Q_bid:
    最大变化: 151.25, 平均变化: 57.15
    主导约束: positive_curve_penalty_trigger (贡献占比 22.9%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 75.62, 平均变化: 28.58
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 40.2%)

  Q_LT_clear:
    最大变化: 151.25, 平均变化: 57.15
    主导约束: positive_curve_penalty_trigger (贡献占比 22.9%)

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
    最大变化: 103.88, 平均变化: 38.74
    主导约束: positive_curve_penalty_trigger (贡献占比 22.9%)

[改进建议]
  展示前 7 / 7 条建议

  🔴 [高] deficit_penalty_trigger (敏感性=1.000)
    依据: 真实场景额外紧约束 6 个时段（时段 [0, 2, 12, 13, 14, 15, 20, 23]），预测误差掩盖了该约束的必要性
    依据: 对偶乘子最大变化 282.1，平均变化 88.5，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+35.35，MAE=166.06
    -> [收紧约束] 在 deficit_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [目标函数改进] 在目标函数中引入与 deficit_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +35.35）；在 deficit_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🔴 [高] positive_curve_penalty_trigger (敏感性=1.000)
    依据: 预测场景额外紧约束 6 个时段（时段 [0, 2, 12, 13, 14, 15, 20, 23]），预测误差导致约束被过早触发
    依据: 对偶乘子最大变化 471.9，平均变化 69.9，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+35.35，MAE=166.06
    -> [放宽约束] 适度放宽 positive_curve_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [目标函数改进] 在目标函数中引入与 positive_curve_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +35.35）；在 positive_curve_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🔴 [高] excess_penalty_trigger (敏感性=0.810)
    依据: 预测场景额外紧约束 6 个时段（时段 [0, 2, 12, 13, 14, 15, 20, 23]），预测误差导致约束被过早触发
    依据: 对偶乘子最大变化 52.4，平均变化 7.8，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+35.35，MAE=166.06
    -> [放宽约束] 适度放宽 excess_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [目标函数改进] 在目标函数中引入与 excess_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +35.35）；在 excess_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] segment_clear_ge_bid_minus_big_m (敏感性=0.400)
    依据: 对偶乘子最大变化 282.1，平均变化 88.5，预测误差显著改变了该约束的边际价值
    -> [目标函数改进] 在目标函数中引入与 segment_clear_ge_bid_minus_big_m 相关的鲁棒性惩罚项，降低对预测误差的敏感性

  🟢 [低] total_bid_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 282.1，平均变化 96.3，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+35.35，MAE=166.06
    -> [目标函数改进] 在目标函数中引入与 total_bid_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +35.35）；在 total_bid_quantity 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] total_clear_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 282.1，平均变化 96.3，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+35.35，MAE=166.06
    -> [目标函数改进] 在目标函数中引入与 total_clear_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +35.35）；在 total_clear_quantity 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.300)

[总体诊断]
  高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger', 'excess_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+35.35），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20250306 详细归因报告 (|目标值差异|=99,715.49)
------------------------------------------------------------

[目标值对比]
  预测场景: -593,713.54
  真实场景: -493,998.05
  差异: +99,715.49 (+16.8%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 0.700 | 优先级: 中
      对偶变化: 最大=240.95, 平均=36.90
      活跃集变化: +0 个时段
      预测场景新增紧约束时段: [1, 5, 9, 18]
      真实场景新增紧约束时段: [13, 15, 16, 23]
      诊断: 对偶乘子最大变化为 241.0，预测误差显著改变了该约束的边际价值

  [2] positive_curve_penalty_trigger
      敏感性评分: 0.700 | 优先级: 中
      对偶变化: 最大=741.32, 平均=170.37
      活跃集变化: +0 个时段
      预测场景新增紧约束时段: [13, 15, 16, 23]
      真实场景新增紧约束时段: [1, 5, 9, 18]
      诊断: 对偶乘子最大变化为 741.3，预测误差显著改变了该约束的边际价值

  [3] excess_penalty_trigger
      敏感性评分: 0.629 | 优先级: 中
      对偶变化: 最大=82.37, 平均=18.93
      活跃集变化: +0 个时段
      预测场景新增紧约束时段: [13, 15, 16, 23]
      真实场景新增紧约束时段: [1, 5, 9, 18]
      诊断: 对偶乘子最大变化为 82.4，预测误差显著改变了该约束的边际价值

  [4] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=240.95, 平均=36.90
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 241.0，预测误差显著改变了该约束的边际价值

  [5] total_bid_quantity
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=254.07, 平均=55.83
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 254.1，预测误差显著改变了该约束的边际价值

[决策变化归因]

  Q_bid_seg:
    最大变化: 78.31, 平均变化: 23.00
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 37.4%)

  Q_bid:
    最大变化: 156.62, 平均变化: 46.00
    主导约束: positive_curve_penalty_trigger (贡献占比 34.7%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 78.31, 平均变化: 23.00
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 37.4%)

  Q_LT_clear:
    最大变化: 156.62, 平均变化: 46.00
    主导约束: positive_curve_penalty_trigger (贡献占比 34.7%)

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
    最大变化: 106.28, 平均变化: 31.05
    主导约束: positive_curve_penalty_trigger (贡献占比 34.6%)

[改进建议]
  展示前 8 / 8 条建议

  🟡 [中] deficit_penalty_trigger (敏感性=0.700)
    依据: 对偶乘子最大变化 241.0，平均变化 36.9，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+22.07，MAE=226.08
    -> [目标函数改进] 在目标函数中引入与 deficit_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +22.07）；在 deficit_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟡 [中] positive_curve_penalty_trigger (敏感性=0.700)
    依据: 对偶乘子最大变化 741.3，平均变化 170.4，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+22.07，MAE=226.08
    -> [目标函数改进] 在目标函数中引入与 positive_curve_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +22.07）；在 positive_curve_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟡 [中] excess_penalty_trigger (敏感性=0.629)
    依据: 对偶乘子最大变化 82.4，平均变化 18.9，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+22.07，MAE=226.08
    -> [目标函数改进] 在目标函数中引入与 excess_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +22.07）；在 excess_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] segment_clear_ge_bid_minus_big_m (敏感性=0.400)
    依据: 对偶乘子最大变化 241.0，平均变化 36.9，预测误差显著改变了该约束的边际价值
    -> [目标函数改进] 在目标函数中引入与 segment_clear_ge_bid_minus_big_m 相关的鲁棒性惩罚项，降低对预测误差的敏感性

  🟢 [低] total_bid_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 254.1，平均变化 55.8，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+22.07，MAE=226.08
    -> [目标函数改进] 在目标函数中引入与 total_bid_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +22.07）；在 total_bid_quantity 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] total_clear_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 254.1，平均变化 55.8，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+22.07，MAE=226.08
    -> [目标函数改进] 在目标函数中引入与 total_clear_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +22.07）；在 total_clear_quantity 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] segment_clear_le_bid (敏感性=0.329)
    依据: 对偶乘子最大变化 82.4，平均变化 18.9，预测误差显著改变了该约束的边际价值
    -> [目标函数改进] 在目标函数中引入与 segment_clear_le_bid 相关的鲁棒性惩罚项，降低对预测误差的敏感性

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.300)

[总体诊断]
  da_price 系统性偏差最大（+22.07），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20250305 详细归因报告 (|目标值差异|=94,240.39)
------------------------------------------------------------

[目标值对比]
  预测场景: -69,141.41
  真实场景: 25,098.98
  差异: +94,240.39 (+136.3%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 0.820 | 优先级: 高
      对偶变化: 最大=327.02, 平均=99.31
      活跃集变化: -2 个时段
      预测场景新增紧约束时段: [1, 2, 5, 7, 8]
      真实场景新增紧约束时段: [0, 12, 13, 15, 17, 21, 23]
      诊断: 对偶乘子最大变化为 327.0，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 2 个时段处于紧约束状态

  [2] positive_curve_penalty_trigger
      敏感性评分: 0.820 | 优先级: 高
      对偶变化: 最大=538.33, 平均=86.85
      活跃集变化: +2 个时段
      预测场景新增紧约束时段: [0, 12, 13, 15, 17, 21, 23]
      真实场景新增紧约束时段: [1, 2, 5, 7, 8]
      诊断: 对偶乘子最大变化为 538.3，预测误差显著改变了该约束的边际价值；预测场景比真实场景多 2 个时段处于紧约束状态；新增紧约束时段: [0, 12, 13, 15, 17, 21, 23]

  [3] excess_penalty_trigger
      敏感性评分: 0.659 | 优先级: 中
      对偶变化: 最大=59.81, 平均=9.65
      活跃集变化: +2 个时段
      预测场景新增紧约束时段: [0, 12, 13, 15, 17, 21, 23]
      真实场景新增紧约束时段: [1, 2, 5, 7, 8]
      诊断: 对偶乘子最大变化为 59.8，预测误差显著改变了该约束的边际价值；预测场景比真实场景多 2 个时段处于紧约束状态；新增紧约束时段: [0, 12, 13, 15, 17, 21, 23]

  [4] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=327.02, 平均=99.31
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 327.0，预测误差显著改变了该约束的边际价值

  [5] total_bid_quantity
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=327.02, 平均=108.95
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 327.0，预测误差显著改变了该约束的边际价值

[决策变化归因]

  Q_bid_seg:
    最大变化: 76.87, 平均变化: 32.92
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 37.0%)

  Q_bid:
    最大变化: 153.74, 平均变化: 65.85
    主导约束: positive_curve_penalty_trigger (贡献占比 22.6%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 76.87, 平均变化: 32.92
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 37.0%)

  Q_LT_clear:
    最大变化: 153.74, 平均变化: 65.85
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
    最大变化: 104.68, 平均变化: 44.61
    主导约束: positive_curve_penalty_trigger (贡献占比 22.6%)

[改进建议]
  展示前 7 / 7 条建议

  🔴 [高] deficit_penalty_trigger (敏感性=0.820)
    依据: 真实场景额外紧约束 2 个时段（时段 [0, 12, 13, 15, 17, 21, 23]），预测误差掩盖了该约束的必要性
    依据: 对偶乘子最大变化 327.0，平均变化 99.3，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+4.71，MAE=196.04
    -> [收紧约束] 在 deficit_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [目标函数改进] 在目标函数中引入与 deficit_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +4.71）；在 deficit_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🔴 [高] positive_curve_penalty_trigger (敏感性=0.820)
    依据: 预测场景额外紧约束 2 个时段（时段 [0, 12, 13, 15, 17, 21, 23]），预测误差导致约束被过早触发
    依据: 对偶乘子最大变化 538.3，平均变化 86.8，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+4.71，MAE=196.04
    -> [放宽约束] 适度放宽 positive_curve_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [目标函数改进] 在目标函数中引入与 positive_curve_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +4.71）；在 positive_curve_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟡 [中] excess_penalty_trigger (敏感性=0.659)
    依据: 预测场景额外紧约束 2 个时段（时段 [0, 12, 13, 15, 17, 21, 23]），预测误差导致约束被过早触发
    依据: 对偶乘子最大变化 59.8，平均变化 9.6，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+4.71，MAE=196.04
    -> [放宽约束] 适度放宽 excess_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [目标函数改进] 在目标函数中引入与 excess_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +4.71）；在 excess_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] segment_clear_ge_bid_minus_big_m (敏感性=0.400)
    依据: 对偶乘子最大变化 327.0，平均变化 99.3，预测误差显著改变了该约束的边际价值
    -> [目标函数改进] 在目标函数中引入与 segment_clear_ge_bid_minus_big_m 相关的鲁棒性惩罚项，降低对预测误差的敏感性

  🟢 [低] total_bid_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 327.0，平均变化 109.0，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+4.71，MAE=196.04
    -> [目标函数改进] 在目标函数中引入与 total_bid_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +4.71）；在 total_bid_quantity 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] total_clear_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 327.0，平均变化 109.0，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=+4.71，MAE=196.04
    -> [目标函数改进] 在目标函数中引入与 total_clear_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性高估（偏差 +4.71）；在 total_clear_quantity 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.300)

[总体诊断]
  高敏感约束: ['deficit_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（+4.71），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20250308 详细归因报告 (|目标值差异|=65,625.85)
------------------------------------------------------------

[目标值对比]
  预测场景: -60,778.03
  真实场景: 4,847.82
  差异: +65,625.85 (+108.0%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 0.880 | 优先级: 高
      对偶变化: 最大=353.36, 平均=107.24
      活跃集变化: +3 个时段
      预测场景新增紧约束时段: [1, 2, 3, 5, 6, 10, 17]
      真实场景新增紧约束时段: [0, 16, 22, 23]
      诊断: 对偶乘子最大变化为 353.4，预测误差显著改变了该约束的边际价值；预测场景比真实场景多 3 个时段处于紧约束状态；新增紧约束时段: [1, 2, 3, 5, 6, 10, 17]

  [2] excess_penalty_trigger
      敏感性评分: 0.880 | 优先级: 高
      对偶变化: 最大=131.42, 平均=9.03
      活跃集变化: -3 个时段
      预测场景新增紧约束时段: [0, 16, 22, 23]
      真实场景新增紧约束时段: [1, 2, 3, 5, 6, 10, 17]
      诊断: 对偶乘子最大变化为 131.4，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 3 个时段处于紧约束状态

  [3] positive_curve_penalty_trigger
      敏感性评分: 0.880 | 优先级: 高
      对偶变化: 最大=1182.74, 平均=81.29
      活跃集变化: -3 个时段
      预测场景新增紧约束时段: [0, 16, 22, 23]
      真实场景新增紧约束时段: [1, 2, 3, 5, 6, 10, 17]
      诊断: 对偶乘子最大变化为 1182.7，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 3 个时段处于紧约束状态

  [4] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=353.36, 平均=107.24
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 353.4，预测误差显著改变了该约束的边际价值

  [5] segment_clear_le_bid
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=131.42, 平均=9.03
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 131.4，预测误差显著改变了该约束的边际价值

[决策变化归因]

  Q_bid_seg:
    最大变化: 73.93, 平均变化: 31.73
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 32.1%)

  Q_bid:
    最大变化: 147.87, 平均变化: 63.46
    主导约束: positive_curve_penalty_trigger (贡献占比 23.6%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 73.93, 平均变化: 31.73
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 32.1%)

  Q_LT_clear:
    最大变化: 147.87, 平均变化: 63.46
    主导约束: positive_curve_penalty_trigger (贡献占比 23.6%)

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
    最大变化: 100.50, 平均变化: 42.96
    主导约束: positive_curve_penalty_trigger (贡献占比 23.6%)

[改进建议]
  展示前 8 / 8 条建议

  🔴 [高] deficit_penalty_trigger (敏感性=0.880)
    依据: 预测场景额外紧约束 3 个时段（时段 [1, 2, 3, 5, 6, 10, 17]），预测误差导致约束被过早触发
    依据: 对偶乘子最大变化 353.4，平均变化 107.2，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-22.72，MAE=198.07
    -> [放宽约束] 适度放宽 deficit_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [目标函数改进] 在目标函数中引入与 deficit_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -22.72）；在 deficit_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🔴 [高] excess_penalty_trigger (敏感性=0.880)
    依据: 真实场景额外紧约束 3 个时段（时段 [1, 2, 3, 5, 6, 10, 17]），预测误差掩盖了该约束的必要性
    依据: 对偶乘子最大变化 131.4，平均变化 9.0，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-22.72，MAE=198.07
    -> [收紧约束] 在 excess_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [目标函数改进] 在目标函数中引入与 excess_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -22.72）；在 excess_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🔴 [高] positive_curve_penalty_trigger (敏感性=0.880)
    依据: 真实场景额外紧约束 3 个时段（时段 [1, 2, 3, 5, 6, 10, 17]），预测误差掩盖了该约束的必要性
    依据: 对偶乘子最大变化 1182.7，平均变化 81.3，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-22.72，MAE=198.07
    -> [收紧约束] 在 positive_curve_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [目标函数改进] 在目标函数中引入与 positive_curve_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -22.72）；在 positive_curve_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] segment_clear_ge_bid_minus_big_m (敏感性=0.400)
    依据: 对偶乘子最大变化 353.4，平均变化 107.2，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: forecast_load，偏差=-0.51，MAE=0.98
    -> [目标函数改进] 在目标函数中引入与 segment_clear_ge_bid_minus_big_m 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] forecast_load 存在系统性低估（偏差 -0.51）；在 segment_clear_ge_bid_minus_big_m 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] segment_clear_le_bid (敏感性=0.400)
    依据: 对偶乘子最大变化 131.4，平均变化 9.0，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: forecast_load，偏差=-0.51，MAE=0.98
    -> [目标函数改进] 在目标函数中引入与 segment_clear_le_bid 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] forecast_load 存在系统性低估（偏差 -0.51）；在 segment_clear_le_bid 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] total_bid_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 353.4，平均变化 116.3，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-22.72，MAE=198.07
    -> [目标函数改进] 在目标函数中引入与 total_bid_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -22.72）；在 total_bid_quantity 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] total_clear_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 353.4，平均变化 116.3，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-22.72，MAE=198.07
    -> [目标函数改进] 在目标函数中引入与 total_clear_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -22.72）；在 total_clear_quantity 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.300)

[总体诊断]
  高敏感约束: ['deficit_penalty_trigger', 'excess_penalty_trigger', 'positive_curve_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（-22.72），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20250309 详细归因报告 (|目标值差异|=16,803.85)
------------------------------------------------------------

[目标值对比]
  预测场景: 78,745.67
  真实场景: 95,549.51
  差异: +16,803.85 (+21.3%)

[约束敏感性排名 (Top 5)]

  [1] positive_curve_penalty_trigger
      敏感性评分: 1.000 | 优先级: 高
      对偶变化: 最大=410.63, 平均=45.86
      活跃集变化: +6 个时段
      预测场景新增紧约束时段: [0, 1, 2, 3, 10, 23]
      诊断: 对偶乘子最大变化为 410.6，预测误差显著改变了该约束的边际价值；预测场景比真实场景多 6 个时段处于紧约束状态；新增紧约束时段: [0, 1, 2, 3, 10, 23]

  [2] deficit_penalty_trigger
      敏感性评分: 1.000 | 优先级: 高
      对偶变化: 最大=300.29, 平均=116.57
      活跃集变化: -6 个时段
      真实场景新增紧约束时段: [0, 1, 2, 3, 10, 23]
      诊断: 对偶乘子最大变化为 300.3，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 6 个时段处于紧约束状态

  [3] excess_penalty_trigger
      敏感性评分: 0.783 | 优先级: 高
      对偶变化: 最大=45.63, 平均=5.10
      活跃集变化: +6 个时段
      预测场景新增紧约束时段: [0, 1, 2, 3, 10, 23]
      诊断: 预测场景比真实场景多 6 个时段处于紧约束状态；新增紧约束时段: [0, 1, 2, 3, 10, 23]

  [4] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=300.29, 平均=116.57
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 300.3，预测误差显著改变了该约束的边际价值

  [5] total_bid_quantity
      敏感性评分: 0.400 | 优先级: 低
      对偶变化: 最大=300.29, 平均=121.67
      活跃集变化: +0 个时段
      诊断: 对偶乘子最大变化为 300.3，预测误差显著改变了该约束的边际价值

[决策变化归因]

  Q_bid_seg:
    最大变化: 70.42, 平均变化: 17.00
    主导约束: total_bid_quantity (贡献占比 25.9%)

  Q_bid:
    最大变化: 140.83, 平均变化: 34.00
    主导约束: positive_curve_penalty_trigger (贡献占比 42.6%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 70.42, 平均变化: 17.00
    主导约束: total_bid_quantity (贡献占比 25.9%)

  Q_LT_clear:
    最大变化: 140.83, 平均变化: 34.00
    主导约束: positive_curve_penalty_trigger (贡献占比 42.6%)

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
    最大变化: 95.25, 平均变化: 22.87
    主导约束: positive_curve_penalty_trigger (贡献占比 43.1%)

[改进建议]
  展示前 6 / 6 条建议

  🔴 [高] positive_curve_penalty_trigger (敏感性=1.000)
    依据: 预测场景额外紧约束 6 个时段（时段 [0, 1, 2, 3, 10, 23]），预测误差导致约束被过早触发
    依据: 对偶乘子最大变化 410.6，平均变化 45.9，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-36.08，MAE=167.80
    -> [放宽约束] 适度放宽 positive_curve_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [目标函数改进] 在目标函数中引入与 positive_curve_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -36.08）；在 positive_curve_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🔴 [高] deficit_penalty_trigger (敏感性=1.000)
    依据: 真实场景额外紧约束 6 个时段（时段 [0, 1, 2, 3, 10, 23]），预测误差掩盖了该约束的必要性
    依据: 对偶乘子最大变化 300.3，平均变化 116.6，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-36.08，MAE=167.80
    -> [收紧约束] 在 deficit_penalty_trigger 中增加安全裕量，防止预测误差导致约束被忽视
    -> [目标函数改进] 在目标函数中引入与 deficit_penalty_trigger 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -36.08）；在 deficit_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🔴 [高] excess_penalty_trigger (敏感性=0.783)
    依据: 预测场景额外紧约束 6 个时段（时段 [0, 1, 2, 3, 10, 23]），预测误差导致约束被过早触发
    依据: 相关预测误差: da_price，偏差=-36.08，MAE=167.80
    -> [放宽约束] 适度放宽 excess_penalty_trigger 的边界，为预测误差留出缓冲空间
    -> [非对称约束] da_price 存在系统性低估（偏差 -36.08）；在 excess_penalty_trigger 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] segment_clear_ge_bid_minus_big_m (敏感性=0.400)
    依据: 对偶乘子最大变化 300.3，平均变化 116.6，预测误差显著改变了该约束的边际价值
    -> [目标函数改进] 在目标函数中引入与 segment_clear_ge_bid_minus_big_m 相关的鲁棒性惩罚项，降低对预测误差的敏感性

  🟢 [低] total_bid_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 300.3，平均变化 121.7，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-36.08，MAE=167.80
    -> [目标函数改进] 在目标函数中引入与 total_bid_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -36.08）；在 total_bid_quantity 中引入非对称裕量，为低估留出更多缓冲

  🟢 [低] total_clear_quantity (敏感性=0.400)
    依据: 对偶乘子最大变化 300.3，平均变化 121.7，预测误差显著改变了该约束的边际价值
    依据: 相关预测误差: da_price，偏差=-36.08，MAE=167.80
    -> [目标函数改进] 在目标函数中引入与 total_clear_quantity 相关的鲁棒性惩罚项，降低对预测误差的敏感性
    -> [非对称约束] da_price 存在系统性低估（偏差 -36.08）；在 total_clear_quantity 中引入非对称裕量，为低估留出更多缓冲

[总体诊断]
  高敏感约束: ['positive_curve_penalty_trigger', 'deficit_penalty_trigger', 'excess_penalty_trigger']；这些约束在预测误差下会显著影响决策；da_price 系统性偏差最大（-36.08），是约束敏感性的主要触发因素

[其余时段 Top 150 约束归因汇总]
  汇总自 2 个其余时段；按平均敏感性展示前 16 / 16 个约束。

  [1] deficit_penalty_trigger
    平均敏感性: 0.940 | 最大敏感性: 1.000 | 主导优先级: 高
    覆盖时段数: 2 | 平均 |目标值差异|: 7,954.16
    平均变化: 对偶最大=352.683, 对偶平均=93.541, 活跃集=5.000, 松弛最大比=155694066.068, 松弛平均比=31451503.408
    优先级计数: 高=2, 中=0, 低=0
    代表性诊断: 对偶乘子最大变化为 394.6，预测误差显著改变了该约束的边际价值；预测场景比真实场景多 7 个时段处于紧约束状态；新增紧约束时段: [2, 3, 5, 6, 7, 8, 9, 14, 22]
    代表性建议: 约束可能过紧，建议适度放宽；高优先级改进项
    示例时段: ['20250307', '20250312']

  [2] positive_curve_penalty_trigger
    平均敏感性: 0.940 | 最大敏感性: 1.000 | 主导优先级: 高
    覆盖时段数: 2 | 平均 |目标值差异|: 7,954.16
    平均变化: 对偶最大=517.298, 对偶平均=109.536, 活跃集=5.000, 松弛最大比=48709575.069, 松弛平均比=6373011.373
    优先级计数: 高=2, 中=0, 低=0
    代表性诊断: 对偶乘子最大变化为 536.5，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 7 个时段处于紧约束状态
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量；高优先级改进项
    示例时段: ['20250307', '20250312']

  [3] excess_penalty_trigger
    平均敏感性: 0.770 | 最大敏感性: 0.838 | 主导优先级: 高
    覆盖时段数: 2 | 平均 |目标值差异|: 7,954.16
    平均变化: 对偶最大=57.478, 对偶平均=12.171, 活跃集=5.000, 松弛最大比=151973874.215, 松弛平均比=19883794.992
    优先级计数: 高=2, 中=0, 低=0
    代表性诊断: 对偶乘子最大变化为 59.6，预测误差显著改变了该约束的边际价值；真实场景比预测场景多 7 个时段处于紧约束状态
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量；高优先级改进项
    示例时段: ['20250307', '20250312']

  [4] segment_clear_ge_bid_minus_big_m
    平均敏感性: 0.400 | 最大敏感性: 0.400 | 主导优先级: 高
    覆盖时段数: 2 | 平均 |目标值差异|: 7,954.16
    平均变化: 对偶最大=352.683, 对偶平均=93.541, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=2
    代表性诊断: 对偶乘子最大变化为 394.6，预测误差显著改变了该约束的边际价值
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250307', '20250312']

  [5] total_bid_quantity
    平均敏感性: 0.400 | 最大敏感性: 0.400 | 主导优先级: 高
    覆盖时段数: 2 | 平均 |目标值差异|: 7,954.16
    平均变化: 对偶最大=352.683, 对偶平均=105.712, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=2
    代表性诊断: 对偶乘子最大变化为 394.6，预测误差显著改变了该约束的边际价值
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250307', '20250312']

  [6] total_clear_quantity
    平均敏感性: 0.400 | 最大敏感性: 0.400 | 主导优先级: 高
    覆盖时段数: 2 | 平均 |目标值差异|: 7,954.16
    平均变化: 对偶最大=352.683, 对偶平均=105.712, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=2
    代表性诊断: 对偶乘子最大变化为 394.6，预测误差显著改变了该约束的边际价值
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250307', '20250312']

  [7] negative_curve_penalty_trigger
    平均敏感性: 0.300 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 2 | 平均 |目标值差异|: 7,954.16
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=7.892, 松弛平均比=1.931
    优先级计数: 高=0, 中=0, 低=2
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250307', '20250312']

  [8] segment_clear_le_bid
    平均敏感性: 0.230 | 最大敏感性: 0.238 | 主导优先级: 高
    覆盖时段数: 2 | 平均 |目标值差异|: 7,954.16
    平均变化: 对偶最大=57.478, 对偶平均=12.171, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=2
    代表性诊断: 对偶乘子最大变化为 59.6，预测误差显著改变了该约束的边际价值
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250307', '20250312']

  [9] bid_upper_bound
    平均敏感性: 0.026 | 最大敏感性: 0.027 | 主导优先级: 高
    覆盖时段数: 2 | 平均 |目标值差异|: 7,954.16
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.088, 松弛平均比=0.031
    优先级计数: 高=0, 中=0, 低=2
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250307', '20250312']

  [10] segment_clear_le_binary_bound
    平均敏感性: 0.012 | 最大敏感性: 0.013 | 主导优先级: 高
    覆盖时段数: 2 | 平均 |目标值差异|: 7,954.16
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.042, 松弛平均比=0.015
    优先级计数: 高=0, 中=0, 低=2
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250307', '20250312']

  [11] price_clearing_if_cleared
    平均敏感性: 0.001 | 最大敏感性: 0.001 | 主导优先级: 高
    覆盖时段数: 2 | 平均 |目标值差异|: 7,954.16
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.002, 松弛平均比=0.001
    优先级计数: 高=0, 中=0, 低=2
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250307', '20250312']

  [12] price_clearing_if_not_cleared
    平均敏感性: 0.001 | 最大敏感性: 0.001 | 主导优先级: 高
    覆盖时段数: 2 | 平均 |目标值差异|: 7,954.16
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.002, 松弛平均比=0.001
    优先级计数: 高=0, 中=0, 低=2
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250307', '20250312']

  [13] bid_at_price_cap
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 2 | 平均 |目标值差异|: 7,954.16
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=2
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250307', '20250312']

  [14] bid_price_lower_bound
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 2 | 平均 |目标值差异|: 7,954.16
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=2
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250307', '20250312']

  [15] bid_price_upper_bound
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 2 | 平均 |目标值差异|: 7,954.16
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=2
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250307', '20250312']

  [16] equal_bid_quantity_segments
    平均敏感性: 0.000 | 最大敏感性: 0.000 | 主导优先级: 高
    覆盖时段数: 2 | 平均 |目标值差异|: 7,954.16
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.000, 松弛平均比=0.000
    优先级计数: 高=0, 中=0, 低=2
    代表性诊断: 敏感性较低
    代表性建议: 当前阶段暂无建议
    示例时段: ['20250307', '20250312']

============================================================
