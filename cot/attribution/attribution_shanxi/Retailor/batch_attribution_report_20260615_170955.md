
============================================================
批量归因分析报告
============================================================

[各时段目标值汇总] (3 个时段)
  20241021: 目标值差异=-5,920.92, 最敏感约束=deficit_penalty_trigger, 最差预测=forecast_load
  20241022: 目标值差异=+30,160.99, 最敏感约束=positive_curve_penalty_trigger, 最差预测=forecast_load
  20241023: 目标值差异=+13,851.54, 最敏感约束=positive_curve_penalty_trigger, 最差预测=forecast_load

[跨时段优化模型归因]

============================================================
批量归因汇总
============================================================

[跨时段高频敏感约束] (3 个时段)

  deficit_penalty_trigger:
    出现频率: 1/3 (33.3%)
    平均敏感性: 0.403
    平均对偶变化: 25.70
    累计活跃集变化: 0 个时段

[目标值差异统计]
  均值: +12697.20
  标准差: 18068.63
  最大值: +30160.99
  最小值: -5920.92

[批量预测偏差汇总]
  forecast_load: 平均MAE=32.16, 平均RMSE=39.26, 平均MBE=-24.16, 正态比例=1.00, 厚尾比例=0.33, 最差等级=失效
  da_price: 平均MAE=5.89, 平均RMSE=7.51, 平均MBE=+3.06, 正态比例=1.00, 厚尾比例=0.67, 最差等级=可靠
  lt_price: 平均MAE=1.84, 平均RMSE=2.08, 平均MBE=+1.76, 正态比例=1.00, 厚尾比例=1.00, 最差等级=可靠

[全时段汇总预测-真实统计分析]

[预测误差统计]
  da_price: MAE=5.89, 偏差=+3.06, MAPE=74288849.0%
  forecast_load: MAE=32.16, 偏差=-24.16, MAPE=17.7%
  lt_price: MAE=1.84, 偏差=+1.76, MAPE=0.8%

[预测-真实偏差统计分析]
  分析特征数: 3
  RMSE 最差特征: forecast_load (RMSE=39.28)
  厚尾特征: ['da_price', 'forecast_load', 'lt_price']
  不可靠特征: ['forecast_load']
  展示前 3 / 3 个特征偏差报告

  [特征] forecast_load
    精度: MAE=32.16, RMSE=39.28, MAPE=17.70%, MBE=-24.16, R2=-5.704
    分布: 标准差=30.97, 偏度=+0.32, 峰度=+0.22, Shapiro-Wilk检验 p=0.2852, 正态=True
    分位数: P5=-65.30, P50=-27.32, P95=30.66, 厚尾=True (极端比例=8.33%)
    时序: 序列相关=False, 趋势=退化 (+2.85)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=17.70%, 方向准确率=66.67%
    可用性: 失效 | 方向性完全失效，参考意义为零 | 建议: 停用该信号，切换至基于规则的决策逻辑

  [特征] da_price
    精度: MAE=5.89, RMSE=7.51, MAPE=2.14%, MBE=+3.06, R2=0.996
    分布: 标准差=6.86, 偏度=-0.66, 峰度=+1.57, Shapiro-Wilk检验 p=0.0627, 正态=True
    分位数: P5=-7.32, P50=3.35, P95=13.92, 厚尾=True (极端比例=8.33%)
    时序: 序列相关=True, 趋势=退化 (+463590499999.63)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=742888472223.97%, 方向准确率=100.00%
    可用性: 可靠 | R²满足决策参考信号要求 | 建议: 可用于辅助决策判断

  [特征] lt_price
    精度: MAE=1.84, RMSE=2.09, MAPE=0.76%, MBE=+1.76, R2=1.000
    分布: 标准差=1.13, 偏度=-0.11, 峰度=+0.24, Shapiro-Wilk检验 p=0.8455, 正态=True
    分位数: P5=0.02, P50=1.74, P95=3.31, 厚尾=True (极端比例=34.72%)
    时序: 序列相关=True, 趋势=稳定 (-0.06)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=0.76%, 方向准确率=87.50%
    可用性: 可靠 | R²满足决策参考信号要求 | 建议: 可用于辅助决策判断

[批量汇总明细行]

  时段: 20241021
    objective_pred: -19330
    objective_true: -25250.9
    objective_diff: -5920.92
    objective_diff_pct: -30.63
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: deficit_penalty_trigger
    top_sensitivity_score: 0.403
    total_binding_change: 0
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 33.11
    overall_diagnosis: forecast_load 系统性偏差最大（-25.37），是约束敏感性的主要触发因素
    top1_constraint: deficit_penalty_trigger
    top1_sensitivity: 0.402801
    top1_binding_change: 0
    top1_dual_max_change: 25.7003
    top2_constraint: negative_curve_penalty_trigger
    top2_sensitivity: 0.3
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: positive_curve_penalty_trigger
    top3_sensitivity: 0.177989
    top3_binding_change: 0
    top3_dual_max_change: 9.76822

  时段: 20241022
    objective_pred: 115741
    objective_true: 145902
    objective_diff: 30161
    objective_diff_pct: 26.06
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: positive_curve_penalty_trigger
    top_sensitivity_score: 0.266
    total_binding_change: 0
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 30.19
    overall_diagnosis: forecast_load 系统性偏差最大（-28.38），是约束敏感性的主要触发因素
    top1_constraint: positive_curve_penalty_trigger
    top1_sensitivity: 0.266483
    top1_binding_change: 0
    top1_dual_max_change: 5.87288
    top2_constraint: excess_penalty_trigger
    top2_sensitivity: 0.245602
    top2_binding_change: 0
    top2_dual_max_change: 0.652542
    top3_constraint: negative_curve_penalty_trigger
    top3_sensitivity: 0.242992
    top3_binding_change: 0
    top3_dual_max_change: 0

  时段: 20241023
    objective_pred: 124139
    objective_true: 137991
    objective_diff: 13851.5
    objective_diff_pct: 11.16
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: positive_curve_penalty_trigger
    top_sensitivity_score: 0.204
    total_binding_change: 0
    worst_forecast_variable: forecast_load
    worst_forecast_mae: 33.19
    overall_diagnosis: forecast_load 系统性偏差最大（-18.71），是约束敏感性的主要触发因素
    top1_constraint: positive_curve_penalty_trigger
    top1_sensitivity: 0.20408
    top1_binding_change: 0
    top1_dual_max_change: 5.04867
    top2_constraint: excess_penalty_trigger
    top2_sensitivity: 0.18613
    top2_binding_change: 0
    top2_dual_max_change: 0.560963
    top3_constraint: negative_curve_penalty_trigger
    top3_sensitivity: 0.183886
    top3_binding_change: 0
    top3_dual_max_change: 0

[目标影响 Top 3 时段详细归因报告]

------------------------------------------------------------
时段 20241022 详细归因报告 (|目标值差异|=30,160.99)
------------------------------------------------------------

[目标值对比]
  预测场景: 115,740.98
  真实场景: 145,901.97
  差异: +30,160.99 (+26.1%)

[约束敏感性排名 (Top 5)]

  [1] positive_curve_penalty_trigger
      敏感性评分: 0.266 | 优先级: 低
      对偶变化: 最大=5.87, 平均=0.24
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [2] excess_penalty_trigger
      敏感性评分: 0.246 | 优先级: 低
      对偶变化: 最大=0.65, 平均=0.03
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [3] negative_curve_penalty_trigger
      敏感性评分: 0.243 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [4] deficit_penalty_trigger
      敏感性评分: 0.142 | 优先级: 低
      对偶变化: 最大=16.94, 平均=5.34
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.068 | 优先级: 低
      对偶变化: 最大=16.94, 平均=5.34
      活跃集变化: +0 个时段
      诊断: 敏感性较低

[决策变化归因]

  Q_bid_seg:
    最大变化: 20.78, 平均变化: 5.15
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 45.7%)

  Q_bid:
    最大变化: 41.57, 平均变化: 10.31
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 28.3%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 20.78, 平均变化: 5.15
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 45.7%)

  Q_LT_clear:
    最大变化: 41.57, 平均变化: 10.31
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 28.3%)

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
    最大变化: 20.40, 平均变化: 0.85
    主导约束: positive_curve_penalty_trigger (贡献占比 55.1%)

[改进建议]
  展示前 0 / 0 条建议

[总体诊断]
  forecast_load 系统性偏差最大（-28.38），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20241023 详细归因报告 (|目标值差异|=13,851.54)
------------------------------------------------------------

[目标值对比]
  预测场景: 124,139.36
  真实场景: 137,990.91
  差异: +13,851.54 (+11.2%)

[约束敏感性排名 (Top 5)]

  [1] positive_curve_penalty_trigger
      敏感性评分: 0.204 | 优先级: 低
      对偶变化: 最大=5.05, 平均=0.21
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [2] excess_penalty_trigger
      敏感性评分: 0.186 | 优先级: 低
      对偶变化: 最大=0.56, 平均=0.02
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [3] negative_curve_penalty_trigger
      敏感性评分: 0.184 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [4] deficit_penalty_trigger
      敏感性评分: 0.115 | 优先级: 低
      对偶变化: 最大=16.12, 平均=4.94
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.064 | 优先级: 低
      对偶变化: 最大=16.12, 平均=4.94
      活跃集变化: +0 个时段
      诊断: 敏感性较低

[决策变化归因]

  Q_bid_seg:
    最大变化: 15.81, 平均变化: 5.45
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 37.8%)

  Q_bid:
    最大变化: 31.63, 平均变化: 10.91
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 32.1%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: positive_curve_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 15.81, 平均变化: 5.45
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 37.8%)

  Q_LT_clear:
    最大变化: 31.63, 平均变化: 10.91
    主导约束: segment_clear_ge_bid_minus_big_m (贡献占比 32.1%)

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
    最大变化: 15.52, 平均变化: 0.65
    主导约束: positive_curve_penalty_trigger (贡献占比 70.8%)

[改进建议]
  展示前 0 / 0 条建议

[总体诊断]
  forecast_load 系统性偏差最大（-18.71），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20241021 详细归因报告 (|目标值差异|=5,920.92)
------------------------------------------------------------

[目标值对比]
  预测场景: -19,329.98
  真实场景: -25,250.90
  差异: -5,920.92 (-30.6%)

[约束敏感性排名 (Top 5)]

  [1] deficit_penalty_trigger
      敏感性评分: 0.403 | 优先级: 中
      对偶变化: 最大=25.70, 平均=3.10
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [2] negative_curve_penalty_trigger
      敏感性评分: 0.300 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [3] positive_curve_penalty_trigger
      敏感性评分: 0.178 | 优先级: 低
      对偶变化: 最大=9.77, 平均=2.57
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [4] excess_penalty_trigger
      敏感性评分: 0.143 | 优先级: 低
      对偶变化: 最大=1.09, 平均=0.29
      活跃集变化: +0 个时段
      诊断: 敏感性较低

  [5] segment_clear_ge_bid_minus_big_m
      敏感性评分: 0.103 | 优先级: 低
      对偶变化: 最大=25.70, 平均=3.10
      活跃集变化: +0 个时段
      诊断: 敏感性较低

[决策变化归因]

  Q_bid_seg:
    最大变化: 53.69, 平均变化: 10.85
    主导约束: total_bid_quantity (贡献占比 20.2%)

  Q_bid:
    最大变化: 107.37, 平均变化: 21.70
    主导约束: positive_curve_penalty_trigger (贡献占比 28.6%)

  P_bid:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: deficit_penalty_trigger (贡献占比 0.0%)

  Q_clear_seg:
    最大变化: 53.69, 平均变化: 10.85
    主导约束: total_bid_quantity (贡献占比 20.2%)

  Q_LT_clear:
    最大变化: 107.37, 平均变化: 21.70
    主导约束: positive_curve_penalty_trigger (贡献占比 28.6%)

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
    最大变化: 52.69, 平均变化: 8.00
    主导约束: positive_curve_penalty_trigger (贡献占比 58.5%)

[改进建议]
  展示前 2 / 2 条建议

  🟡 [中] deficit_penalty_trigger (敏感性=0.403)
    依据: 相关预测误差: da_price，偏差=+1.49，MAE=5.93
    -> [非对称约束] da_price 存在系统性高估（偏差 +1.49）；在 deficit_penalty_trigger 中引入非对称裕量，为高估留出更多缓冲

  🟢 [低] negative_curve_penalty_trigger (敏感性=0.300)

[总体诊断]
  forecast_load 系统性偏差最大（-25.37），是约束敏感性的主要触发因素

[其余时段 Top 150 约束归因汇总]
  无其余时段。

============================================================
