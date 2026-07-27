
============================================================
批量归因分析报告
============================================================

[各时段目标值汇总] (13 个时段)
  20240906: 目标值差异=-93,265.73, 最敏感约束=C11_monotone_1, 最差预测=pi_RT
  20240907: 目标值差异=-49,815.49, 最敏感约束=C11_monotone_0, 最差预测=pi_RT
  20240908: 目标值差异=-55,364.81, 最敏感约束=C11_monotone_1, 最差预测=pi_RT
  20240909: 目标值差异=-47,354.08, 最敏感约束=C11_monotone_8, 最差预测=pi_RT
  20240910: 目标值差异=+28,249.58, 最敏感约束=C13b_clear_23_5, 最差预测=pi_RT
  20240911: 目标值差异=-109,062.20, 最敏感约束=C13b_clear_10_0, 最差预测=pi_RT
  20240912: 目标值差异=-18,493.88, 最敏感约束=C11_monotone_8, 最差预测=pi_RT
  20240913: 目标值差异=-30,986.00, 最敏感约束=C13a_clear_9_9, 最差预测=pi_RT
  20240914: 目标值差异=-247,465.25, 最敏感约束=C11_monotone_3, 最差预测=pi_RT
  20240915: 目标值差异=-72,186.40, 最敏感约束=C15_p_ub_clear_10_0, 最差预测=pi_RT
  20240916: 目标值差异=-8,574.79, 最敏感约束=C14a_marginal_21_0, 最差预测=pi_RT
  20240917: 目标值差异=-12,879.14, 最敏感约束=C11_monotone_3, 最差预测=pi_RT
  20240918: 目标值差异=+84,534.49, 最敏感约束=C15_p_ub_clear_19_0, 最差预测=pi_RT

[跨时段优化模型归因]

============================================================
批量归因汇总
============================================================

[跨时段高频敏感约束] (13 个时段)

[目标值差异统计]
  均值: -48666.44
  标准差: 78277.51
  最大值: +84534.49
  最小值: -247465.25

[批量预测偏差汇总]
  pi_RT: 平均MAE=97.66, 平均RMSE=116.34, 平均MBE=-11.31, 正态比例=0.77, 厚尾比例=0.08, 最差等级=失效
  p_RT_hat: 平均MAE=27.74, 平均RMSE=34.82, 平均MBE=+8.01, 正态比例=1.00, 厚尾比例=0.62, 最差等级=不可靠
  pi_DA: 平均MAE=7.95, 平均RMSE=9.73, 平均MBE=-6.29, 正态比例=0.92, 厚尾比例=1.00, 最差等级=降级

[全时段汇总预测-真实统计分析]

[预测误差统计]
  p_RT_hat: MAE=27.74, 偏差=+8.01, MAPE=15.1%
  pi_DA: MAE=7.95, 偏差=-6.29, MAPE=2.5%
  pi_RT: MAE=97.66, 偏差=-11.31, MAPE=29.7%

[预测-真实偏差统计分析]
  分析特征数: 3
  RMSE 最差特征: pi_RT (RMSE=117.20)
  非正态特征: ['pi_RT']
  厚尾特征: ['p_RT_hat', 'pi_DA']
  不可靠特征: ['p_RT_hat', 'pi_RT']
  展示前 3 / 3 个特征偏差报告

  [特征] pi_RT
    精度: MAE=97.66, RMSE=117.20, MAPE=29.68%, MBE=-11.31, R2=0.044
    分布: 标准差=116.65, 偏度=+0.46, 峰度=-0.37, Shapiro-Wilk检验 p=0.0000, 正态=False
    分位数: P5=-171.80, P50=-27.97, P95=186.33, 厚尾=False (极端比例=2.88%)
    时序: 序列相关=False, 趋势=稳定 (+1.42)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=29.68%, 方向准确率=62.82%
    可用性: 不可靠 | MAPE超标，价差计算不可靠 | 建议: 仅用于定性方向判断，不可用于精确套利计算

  [特征] p_RT_hat
    精度: MAE=27.74, RMSE=35.07, MAPE=15.10%, MBE=+8.01, R2=-3.018
    分布: 标准差=34.14, 偏度=+0.18, 峰度=-0.03, Shapiro-Wilk检验 p=0.2616, 正态=True
    分位数: P5=-46.94, P50=7.81, P95=68.71, 厚尾=True (极端比例=6.09%)
    时序: 序列相关=False, 趋势=稳定 (-0.30)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=15.10%, 方向准确率=63.14%
    可用性: 不可靠 | 预测误差可能导致约束被错误触发 | 建议: 使用保守约束，增加15%安全裕量

  [特征] pi_DA
    精度: MAE=7.95, RMSE=9.80, MAPE=2.53%, MBE=-6.29, R2=0.974
    分布: 标准差=7.52, 偏度=+0.11, 峰度=-0.35, Shapiro-Wilk检验 p=0.1069, 正态=True
    分位数: P5=-18.70, P50=-6.46, P95=6.10, 厚尾=True (极端比例=14.10%)
    时序: 序列相关=False, 趋势=稳定 (+0.13)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=2.53%, 方向准确率=94.55%
    可用性: 降级 | 存在轻微系统性偏差，需修正后使用 | 建议: 对MBE进行偏差修正，引入5%安全裕量

[批量汇总明细行]

  时段: 20240906
    objective_pred: 215455
    objective_true: 122189
    objective_diff: -93265.7
    objective_diff_pct: -43.29
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_monotone_1
    top_sensitivity_score: 0.36
    total_binding_change: 1068
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 117.95
    overall_diagnosis: pi_RT 系统性偏差最大（-46.06），是约束敏感性的主要触发因素
    top1_constraint: C11_monotone_1
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13a_clear_14_0
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13a_clear_14_1
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20240907
    objective_pred: 331846
    objective_true: 282031
    objective_diff: -49815.5
    objective_diff_pct: -15.01
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_monotone_0
    top_sensitivity_score: 0.36
    total_binding_change: 674
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 102.92
    overall_diagnosis: pi_RT 系统性偏差最大（-16.18），是约束敏感性的主要触发因素
    top1_constraint: C11_monotone_0
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13a_clear_0_9
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13b_clear_14_0
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20240908
    objective_pred: 154355
    objective_true: 98990.1
    objective_diff: -55364.8
    objective_diff_pct: -35.87
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_monotone_1
    top_sensitivity_score: 0.36
    total_binding_change: 154
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 87.31
    overall_diagnosis: p_RT_hat 系统性偏差最大（+8.24），是约束敏感性的主要触发因素
    top1_constraint: C11_monotone_1
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_p_ub_clear_5_0
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: c_cap_up_d_0
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20240909
    objective_pred: 222615
    objective_true: 175261
    objective_diff: -47354.1
    objective_diff_pct: -21.27
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_monotone_8
    top_sensitivity_score: 0.36
    total_binding_change: 168
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 80.17
    overall_diagnosis: p_RT_hat 系统性偏差最大（+8.24），是约束敏感性的主要触发因素
    top1_constraint: C11_monotone_8
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13b_clear_20_0
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13b_clear_20_1
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20240910
    objective_pred: 604685
    objective_true: 632934
    objective_diff: 28249.6
    objective_diff_pct: 4.67
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13b_clear_23_5
    top_sensitivity_score: 0.36
    total_binding_change: 32
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 89.43
    overall_diagnosis: pi_RT 系统性偏差最大（+17.19），是约束敏感性的主要触发因素
    top1_constraint: C13b_clear_23_5
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13b_clear_23_6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13b_clear_23_7
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20240911
    objective_pred: 316689
    objective_true: 207627
    objective_diff: -109062
    objective_diff_pct: -34.44
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13b_clear_10_0
    top_sensitivity_score: 0.36
    total_binding_change: 1008
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 115.14
    overall_diagnosis: pi_RT 系统性偏差最大（-38.15），是约束敏感性的主要触发因素
    top1_constraint: C13b_clear_10_0
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13b_clear_10_1
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13b_clear_10_2
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20240912
    objective_pred: 371977
    objective_true: 353483
    objective_diff: -18493.9
    objective_diff_pct: -4.97
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_monotone_8
    top_sensitivity_score: 0.36
    total_binding_change: 119
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 86.44
    overall_diagnosis: pi_RT 系统性偏差最大（-35.89），是约束敏感性的主要触发因素
    top1_constraint: C11_monotone_8
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13b_clear_1_0
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13b_clear_1_1
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20240913
    objective_pred: 588638
    objective_true: 557652
    objective_diff: -30986
    objective_diff_pct: -5.26
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13a_clear_9_9
    top_sensitivity_score: 0.36
    total_binding_change: 339
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 85.51
    overall_diagnosis: pi_RT 系统性偏差最大（-37.24），是约束敏感性的主要触发因素
    top1_constraint: C13a_clear_9_9
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13b_clear_12_0
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13b_clear_12_1
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20240914
    objective_pred: 484166
    objective_true: 236701
    objective_diff: -247465
    objective_diff_pct: -51.11
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_monotone_3
    top_sensitivity_score: 0.36
    total_binding_change: 295
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 114.28
    overall_diagnosis: pi_RT 系统性偏差最大（+74.88），是约束敏感性的主要触发因素
    top1_constraint: C11_monotone_3
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C14a_marginal_15_0
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C14a_marginal_16_0
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20240915
    objective_pred: 252574
    objective_true: 180388
    objective_diff: -72186.4
    objective_diff_pct: -28.58
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_p_ub_clear_10_0
    top_sensitivity_score: 0.36
    total_binding_change: 174
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 98.16
    overall_diagnosis: pi_RT 系统性偏差最大（+37.75），是约束敏感性的主要触发因素
    top1_constraint: C15_p_ub_clear_10_0
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_p_ub_clear_11_0
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_p_ub_clear_15_0
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20240916
    objective_pred: 478900
    objective_true: 470325
    objective_diff: -8574.79
    objective_diff_pct: -1.79
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C14a_marginal_21_0
    top_sensitivity_score: 0.36
    total_binding_change: 68
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 88.27
    overall_diagnosis: pi_RT 系统性偏差最大（-42.82），是约束敏感性的主要触发因素
    top1_constraint: C14a_marginal_21_0
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C14b_marginal_unique_21
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_p_ub_clear_17_0
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20240917
    objective_pred: 254396
    objective_true: 241517
    objective_diff: -12879.1
    objective_diff_pct: -5.06
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_monotone_3
    top_sensitivity_score: 0.36
    total_binding_change: 269
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 114.09
    overall_diagnosis: pi_RT 系统性偏差最大（-24.39），是约束敏感性的主要触发因素
    top1_constraint: C11_monotone_3
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_p_ub_clear_13_0
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_p_ub_clear_14_0
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20240918
    objective_pred: 369479
    objective_true: 454014
    objective_diff: 84534.5
    objective_diff_pct: 22.88
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_p_ub_clear_19_0
    top_sensitivity_score: 0.36
    total_binding_change: 88
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 89.91
    overall_diagnosis: pi_RT 系统性偏差最大（-44.82），是约束敏感性的主要触发因素
    top1_constraint: C15_p_ub_clear_19_0
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_p_ub_clear_6_0
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C17b_p_rt_inc_ub2_16
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

[目标影响 Top 6 时段详细归因报告]

------------------------------------------------------------
时段 20240914 详细归因报告 (|目标值差异|=247,465.25)
------------------------------------------------------------

[目标值对比]
  预测场景: 484,166.17
  真实场景: 236,700.92
  差异: -247,465.25 (-51.1%)

[约束敏感性排名 (Top 5)]

  [1] C11_monotone_3
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [2] C14a_marginal_15_0
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [3] C14a_marginal_16_0
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [4] C14a_marginal_18_0
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [5] C14b_marginal_unique_15
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

[决策变化归因]

  u:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  v:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  w:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  c_E:
    最大变化: 1101.60, 平均变化: 220.32
    主导约束: 未知 (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  r_up:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  r_dn:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  z:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  delta:
    最大变化: 1.00, 平均变化: 0.04
    主导约束: 未知 (贡献占比 0.0%)

  p_seg:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  p:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  p_rt:
    最大变化: 88.91, 平均变化: 28.32
    主导约束: 未知 (贡献占比 0.0%)

  p_rt_inc:
    最大变化: 88.91, 平均变化: 28.32
    主导约束: 未知 (贡献占比 0.0%)

  Q_over:
    最大变化: 88.91, 平均变化: 28.32
    主导约束: 未知 (贡献占比 0.0%)

  Q_under:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  comp_up_spread:
    最大变化: 123.11, 平均变化: 34.54
    主导约束: 未知 (贡献占比 0.0%)

  comp_dn_spread:
    最大变化: 385.65, 平均变化: 105.83
    主导约束: 未知 (贡献占比 0.0%)

  c_marginal:
    最大变化: 398.40, 平均变化: 149.40
    主导约束: 未知 (贡献占比 0.0%)

  c_cap_up:
    最大变化: 398.40, 平均变化: 149.40
    主导约束: 未知 (贡献占比 0.0%)

  c_floor_dn:
    最大变化: 116.20, 平均变化: 43.58
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_up:
    最大变化: 20267.56, 平均变化: 3285.54
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_dn:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  b_dev_pos:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  phi_price:
    最大变化: 398.40, 平均变化: 14.94
    主导约束: 未知 (贡献占比 0.0%)

  y_up:
    最大变化: 1.00, 平均变化: 0.46
    主导约束: 未知 (贡献占比 0.0%)

  y_dn:
    最大变化: 1.00, 平均变化: 0.38
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_up:
    最大变化: 1.00, 平均变化: 0.50
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_dn:
    最大变化: 1.00, 平均变化: 0.50
    主导约束: 未知 (贡献占比 0.0%)

[改进建议]
  展示前 150 / 423 条建议

  🟢 [低] C11_monotone_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C11_monotone_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_15_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_15_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_16_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_16_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_18_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_18_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C14b_marginal_unique_15 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14b_marginal_unique_15 的边界，为预测误差留出缓冲空间

  🟢 [低] C14b_marginal_unique_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14b_marginal_unique_16 的边界，为预测误差留出缓冲空间

  🟢 [低] C14b_marginal_unique_18 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14b_marginal_unique_18 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_14_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_14_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_19_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_19_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_20_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_20_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_5_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_5_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_6_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_6_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_8_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_8_0 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_b_15 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_b_15 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_b_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_b_16 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_b_18 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_b_18 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_c_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_c_11 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_c_20 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_c_20 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_c_22 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_c_22 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_c_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_c_4 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_c_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_c_6 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_12 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_12 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_13 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_13 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_16 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_2 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_21 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_21 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_3 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_a_15 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_a_15 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_a_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_a_16 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_a_18 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_a_18 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_14 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_14 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_19 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_19 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_20 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_20 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_5 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_6 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_8 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_c_15 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_c_15 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_c_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_c_16 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_c_18 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_c_18 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_14 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_14 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_19 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_19 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_20 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_20 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_5 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_6 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_8 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_0 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_13 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_13 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_14 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_14 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_19 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_19 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_20 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_20 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_3 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_4 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_5 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_6 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_7 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_8 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_0 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_13 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_13 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_14 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_14 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_19 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_19 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_20 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_20 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_3 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_4 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_5 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_6 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_7 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_8 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_zero_18 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_zero_18 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_lb_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_lb_1 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_lb_10 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_lb_10 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_lb_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_lb_11 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_lb_12 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_lb_12 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_lb_18 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_lb_18 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_lb_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_lb_2 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_lb_21 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_lb_21 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_lb_22 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_lb_22 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_lb_23 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_lb_23 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_lb_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_lb_9 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_ub_18 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_ub_18 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_0 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_13 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_13 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_14 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_14 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_19 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_19 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_20 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_20 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_3 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_4 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_5 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_6 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_7 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_8 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_0_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_0_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_0_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_0_2 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_0_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_0_3 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_10_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_10_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_10_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_10_2 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_10_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_10_3 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_11_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_11_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_11_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_11_2 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_11_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_11_3 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_12_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_12_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_12_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_12_2 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_12_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_12_3 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_13_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_13_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_13_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_13_2 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_13_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_13_3 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_14_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_14_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_14_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_14_2 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_14_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_14_3 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_15_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_15_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_15_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_15_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_15_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_15_2 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_15_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_15_3 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_16_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_16_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_16_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_16_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_16_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_16_2 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_16_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_16_3 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_17_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_17_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_17_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_17_2 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_17_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_17_3 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_18_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_18_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_18_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_18_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_18_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_18_2 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_18_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_18_3 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_19_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_19_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_19_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_19_2 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_19_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_19_3 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_1_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_1_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_1_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_1_2 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_1_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_1_3 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_20_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_20_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_20_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_20_2 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_20_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_20_3 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_21_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_21_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_21_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_21_2 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_21_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_21_3 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_22_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_22_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_22_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_22_2 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_22_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_22_3 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_23_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_23_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_23_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_23_2 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_23_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_23_3 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_2_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_2_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_2_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_2_2 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_2_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_2_3 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_3_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_3_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_3_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_3_2 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_3_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_3_3 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_4_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_4_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_4_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_4_2 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_4_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_4_3 的边界，为预测误差留出缓冲空间

[总体诊断]
  pi_RT 系统性偏差最大（+74.88），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240911 详细归因报告 (|目标值差异|=109,062.20)
------------------------------------------------------------

[目标值对比]
  预测场景: 316,689.34
  真实场景: 207,627.14
  差异: -109,062.20 (-34.4%)

[约束敏感性排名 (Top 5)]

  [1] C13b_clear_10_0
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [2] C13b_clear_10_1
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [3] C13b_clear_10_2
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [4] C13b_clear_10_3
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [5] C13b_clear_10_4
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

[决策变化归因]

  u:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  v:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  w:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  c_E:
    最大变化: 1193.38, 平均变化: 1193.38
    主导约束: 未知 (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  r_up:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  r_dn:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  z:
    最大变化: 1.00, 平均变化: 0.83
    主导约束: 未知 (贡献占比 0.0%)

  delta:
    最大变化: 1.00, 平均变化: 0.07
    主导约束: 未知 (贡献占比 0.0%)

  p_seg:
    最大变化: 21.00, 平均变化: 17.50
    主导约束: 未知 (贡献占比 0.0%)

  p:
    最大变化: 210.00, 平均变化: 175.00
    主导约束: 未知 (贡献占比 0.0%)

  p_rt:
    最大变化: 94.39, 平均变化: 28.59
    主导约束: 未知 (贡献占比 0.0%)

  p_rt_inc:
    最大变化: 94.39, 平均变化: 28.59
    主导约束: 未知 (贡献占比 0.0%)

  Q_over:
    最大变化: 116.47, 平均变化: 81.22
    主导约束: 未知 (贡献占比 0.0%)

  Q_under:
    最大变化: 179.83, 平均变化: 98.82
    主导约束: 未知 (贡献占比 0.0%)

  comp_up_spread:
    最大变化: 90.65, 平均变化: 43.53
    主导约束: 未知 (贡献占比 0.0%)

  comp_dn_spread:
    最大变化: 396.50, 平均变化: 67.96
    主导约束: 未知 (贡献占比 0.0%)

  c_marginal:
    最大变化: 1500.00, 平均变化: 1274.17
    主导约束: 未知 (贡献占比 0.0%)

  c_cap_up:
    最大变化: 398.40, 平均变化: 310.27
    主导约束: 未知 (贡献占比 0.0%)

  c_floor_dn:
    最大变化: 1217.80, 平均变化: 1062.52
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_up:
    最大变化: 9264.77, 平均变化: 3927.58
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_dn:
    最大变化: 38992.13, 平均变化: 8128.88
    主导约束: 未知 (贡献占比 0.0%)

  b_dev_pos:
    最大变化: 1.00, 平均变化: 0.83
    主导约束: 未知 (贡献占比 0.0%)

  phi_price:
    最大变化: 1500.00, 平均变化: 127.42
    主导约束: 未知 (贡献占比 0.0%)

  y_up:
    最大变化: 1.00, 平均变化: 0.87
    主导约束: 未知 (贡献占比 0.0%)

  y_dn:
    最大变化: 1.00, 平均变化: 0.75
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_up:
    最大变化: 1.00, 平均变化: 0.67
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_dn:
    最大变化: 1.00, 平均变化: 0.29
    主导约束: 未知 (贡献占比 0.0%)

[改进建议]
  展示前 150 / 1526 条建议

  🟢 [低] C13b_clear_10_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_10_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_10_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_10_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_10_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_10_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_10_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_10_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_10_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_10_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_10_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_10_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_10_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_10_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_10_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_10_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_10_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_10_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_10_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_10_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_0_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_0_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_0_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_0_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_0_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_0_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_0_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_0_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_0_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_0_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_0_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_0_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_0_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_0_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_0_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_0_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_0_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_0_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_0_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_0_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_10_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_10_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_10_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_10_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_10_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_10_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_10_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_10_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_10_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_10_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_10_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_10_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_10_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_10_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_10_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_10_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_10_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_10_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_15_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_15_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_15_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_15_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_15_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_15_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_15_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_15_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_15_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_15_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_15_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_15_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_15_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_15_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_15_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_15_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_15_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_15_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_16_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_16_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_16_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_16_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_16_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_16_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_16_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_16_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_16_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_16_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_16_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_16_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_16_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_16_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_16_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_16_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_16_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_16_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_17_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_17_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_17_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_17_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_17_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_17_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_17_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_17_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_17_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_17_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_17_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_17_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_17_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_17_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_17_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_17_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_17_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_17_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_18_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_18_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_18_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_18_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_18_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_18_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_18_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_18_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_18_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_18_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_18_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_18_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_18_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_18_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_18_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_18_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_18_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_18_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_19_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_19_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_19_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_19_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_19_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_19_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_19_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_19_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_19_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_19_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_19_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_19_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_19_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_19_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_19_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_19_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_19_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_19_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_1_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_1_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_1_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_1_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_1_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_1_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_1_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_1_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_1_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_1_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_1_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_1_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_1_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_1_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_1_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_1_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_1_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_1_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_20_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_20_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_20_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_20_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_20_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_20_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_20_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_20_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_20_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_20_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_20_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_20_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_20_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_20_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_20_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_20_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_20_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_20_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_21_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_21_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_21_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_21_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_21_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_21_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_21_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_21_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_21_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_21_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_21_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_21_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_21_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_21_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_21_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_21_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_21_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_21_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_22_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_22_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_22_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_22_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_22_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_22_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_22_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_22_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_22_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_22_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_22_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_22_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_22_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_22_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_22_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_22_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_22_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_22_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_23_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_23_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_23_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_23_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_23_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_23_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_23_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_23_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_23_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_23_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_23_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_23_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_23_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_23_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_23_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_23_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_23_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_23_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_2_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_2_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_2_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_2_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_2_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_2_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_2_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_2_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_2_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_2_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_2_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_2_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_2_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_2_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_2_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_2_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_2_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_2_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_2_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_2_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_3_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_3_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_3_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_3_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_3_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_3_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_3_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_3_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_3_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_3_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_3_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_3_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_3_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_3_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_3_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_3_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_3_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_3_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_3_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_3_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_4_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_4_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_4_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_4_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_4_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_4_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_4_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_4_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_4_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_4_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_4_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_4_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_4_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_4_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_4_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_4_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_4_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_4_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_5_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_5_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_5_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_5_2 的边界，为预测误差留出缓冲空间

[总体诊断]
  pi_RT 系统性偏差最大（-38.15），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240906 详细归因报告 (|目标值差异|=93,265.73)
------------------------------------------------------------

[目标值对比]
  预测场景: 215,455.15
  真实场景: 122,189.42
  差异: -93,265.73 (-43.3%)

[约束敏感性排名 (Top 5)]

  [1] C11_monotone_1
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [2] C13a_clear_14_0
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [3] C13a_clear_14_1
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [4] C13a_clear_14_2
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [5] C13a_clear_14_3
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

[决策变化归因]

  u:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  v:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  w:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  c_E:
    最大变化: 1232.53, 平均变化: 1119.49
    主导约束: 未知 (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  r_up:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  r_dn:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  z:
    最大变化: 1.00, 平均变化: 0.85
    主导约束: 未知 (贡献占比 0.0%)

  delta:
    最大变化: 1.00, 平均变化: 0.12
    主导约束: 未知 (贡献占比 0.0%)

  p_seg:
    最大变化: 21.00, 平均变化: 18.37
    主导约束: 未知 (贡献占比 0.0%)

  p:
    最大变化: 210.00, 平均变化: 183.75
    主导约束: 未知 (贡献占比 0.0%)

  p_rt:
    最大变化: 93.36, 平均变化: 21.81
    主导约束: 未知 (贡献占比 0.0%)

  p_rt_inc:
    最大变化: 93.36, 平均变化: 21.81
    主导约束: 未知 (贡献占比 0.0%)

  Q_over:
    最大变化: 112.38, 平均变化: 79.11
    主导约束: 未知 (贡献占比 0.0%)

  Q_under:
    最大变化: 150.68, 平均变化: 97.68
    主导约束: 未知 (贡献占比 0.0%)

  comp_up_spread:
    最大变化: 110.28, 平均变化: 74.68
    主导约束: 未知 (贡献占比 0.0%)

  comp_dn_spread:
    最大变化: 219.08, 平均变化: 46.99
    主导约束: 未知 (贡献占比 0.0%)

  c_marginal:
    最大变化: 398.40, 平均变化: 337.61
    主导约束: 未知 (贡献占比 0.0%)

  c_cap_up:
    最大变化: 398.40, 平均变化: 337.61
    主导约束: 未知 (贡献占比 0.0%)

  c_floor_dn:
    最大变化: 116.20, 平均变化: 114.20
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_up:
    最大变化: 8447.95, 平均变化: 7029.14
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_dn:
    最大变化: 21347.42, 平均变化: 3711.47
    主导约束: 未知 (贡献占比 0.0%)

  b_dev_pos:
    最大变化: 1.00, 平均变化: 0.88
    主导约束: 未知 (贡献占比 0.0%)

  phi_price:
    最大变化: 398.40, 平均变化: 45.92
    主导约束: 未知 (贡献占比 0.0%)

  y_up:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  y_dn:
    最大变化: 1.00, 平均变化: 0.79
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_up:
    最大变化: 1.00, 平均变化: 0.79
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_dn:
    最大变化: 1.00, 平均变化: 0.42
    主导约束: 未知 (贡献占比 0.0%)

[改进建议]
  展示前 150 / 1552 条建议

  🟢 [低] C11_monotone_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C11_monotone_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C13a_clear_14_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13a_clear_14_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C13a_clear_14_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13a_clear_14_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C13a_clear_14_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13a_clear_14_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C13a_clear_14_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13a_clear_14_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C13a_clear_14_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13a_clear_14_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_11_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_11_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_11_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_11_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_11_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_11_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_11_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_11_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_0_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_0_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_0_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_0_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_0_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_0_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_0_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_0_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_0_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_0_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_0_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_0_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_0_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_0_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_0_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_0_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_0_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_0_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_10_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_10_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_10_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_10_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_10_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_10_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_10_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_10_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_10_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_10_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_10_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_10_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_10_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_10_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_10_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_10_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_10_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_10_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_11_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_11_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_11_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_11_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_11_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_11_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_11_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_11_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_11_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_11_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_11_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_11_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_11_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_11_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_11_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_11_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_11_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_11_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_15_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_15_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_15_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_15_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_15_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_15_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_15_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_15_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_15_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_15_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_15_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_15_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_15_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_15_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_15_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_15_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_15_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_15_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_16_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_16_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_16_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_16_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_16_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_16_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_16_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_16_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_16_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_16_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_16_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_16_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_16_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_16_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_16_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_16_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_16_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_16_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_17_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_17_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_17_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_17_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_17_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_17_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_17_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_17_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_17_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_17_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_17_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_17_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_17_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_17_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_17_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_17_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_17_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_17_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_18_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_18_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_18_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_18_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_18_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_18_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_18_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_18_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_18_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_18_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_18_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_18_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_18_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_18_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_18_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_18_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_18_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_18_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_19_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_19_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_19_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_19_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_19_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_19_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_19_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_19_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_19_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_19_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_19_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_19_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_19_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_19_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_19_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_19_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_19_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_19_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_1_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_1_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_1_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_1_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_1_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_1_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_1_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_1_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_1_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_1_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_1_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_1_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_1_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_1_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_1_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_1_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_1_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_1_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_20_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_20_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_20_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_20_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_20_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_20_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_20_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_20_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_20_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_20_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_20_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_20_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_20_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_20_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_20_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_20_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_20_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_20_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_21_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_21_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_21_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_21_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_21_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_21_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_21_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_21_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_21_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_21_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_21_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_21_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_21_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_21_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_21_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_21_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_21_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_21_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_22_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_22_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_22_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_22_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_22_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_22_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_22_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_22_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_22_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_22_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_22_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_22_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_22_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_22_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_22_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_22_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_22_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_22_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_23_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_23_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_23_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_23_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_23_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_23_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_23_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_23_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_23_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_23_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_23_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_23_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_23_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_23_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_23_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_23_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_23_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_23_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_2_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_2_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_2_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_2_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_2_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_2_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_2_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_2_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_2_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_2_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_2_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_2_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_2_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_2_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_2_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_2_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_2_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_2_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_3_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_3_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_3_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_3_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_3_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_3_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_3_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_3_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_3_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_3_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_3_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_3_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_3_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_3_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_3_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_3_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_3_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_3_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_4_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_4_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_4_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_4_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_4_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_4_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_4_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_4_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_4_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_4_5 的边界，为预测误差留出缓冲空间

[总体诊断]
  pi_RT 系统性偏差最大（-46.06），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240918 详细归因报告 (|目标值差异|=84,534.49)
------------------------------------------------------------

[目标值对比]
  预测场景: 369,479.11
  真实场景: 454,013.60
  差异: +84,534.49 (+22.9%)

[约束敏感性排名 (Top 5)]

  [1] C15_p_ub_clear_19_0
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [2] C15_p_ub_clear_6_0
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [3] C17b_p_rt_inc_ub2_16
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [4] C17b_p_rt_ub_u_16
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [5] c_cap_up_c_19
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

[决策变化归因]

  u:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  v:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  w:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  c_E:
    最大变化: 1101.60, 平均变化: 550.80
    主导约束: 未知 (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  r_up:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  r_dn:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  z:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  delta:
    最大变化: 1.00, 平均变化: 0.01
    主导约束: 未知 (贡献占比 0.0%)

  p_seg:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  p:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  p_rt:
    最大变化: 100.46, 平均变化: 32.99
    主导约束: 未知 (贡献占比 0.0%)

  p_rt_inc:
    最大变化: 100.46, 平均变化: 32.99
    主导约束: 未知 (贡献占比 0.0%)

  Q_over:
    最大变化: 100.46, 平均变化: 32.99
    主导约束: 未知 (贡献占比 0.0%)

  Q_under:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  comp_up_spread:
    最大变化: 174.45, 平均变化: 67.27
    主导约束: 未知 (贡献占比 0.0%)

  comp_dn_spread:
    最大变化: 169.09, 平均变化: 22.64
    主导约束: 未知 (贡献占比 0.0%)

  c_marginal:
    最大变化: 398.40, 平均变化: 33.20
    主导约束: 未知 (贡献占比 0.0%)

  c_cap_up:
    最大变化: 398.40, 平均变化: 33.20
    主导约束: 未知 (贡献占比 0.0%)

  c_floor_dn:
    最大变化: 116.20, 平均变化: 9.68
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_up:
    最大变化: 37077.32, 平均变化: 6347.02
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_dn:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  b_dev_pos:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  phi_price:
    最大变化: 398.40, 平均变化: 3.32
    主导约束: 未知 (贡献占比 0.0%)

  y_up:
    最大变化: 1.00, 平均变化: 0.50
    主导约束: 未知 (贡献占比 0.0%)

  y_dn:
    最大变化: 1.00, 平均变化: 0.08
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_up:
    最大变化: 1.00, 平均变化: 0.12
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_dn:
    最大变化: 1.00, 平均变化: 0.12
    主导约束: 未知 (贡献占比 0.0%)

[改进建议]
  展示前 112 / 112 条建议

  🟢 [低] C15_p_ub_clear_19_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_19_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_6_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_6_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_16 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_16 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_c_19 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_c_19 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_c_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_c_3 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_c_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_c_4 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_c_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_c_6 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_10 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_10 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_11 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_12 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_12 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_15 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_15 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_20 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_20 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_21 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_21 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_22 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_22 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_8 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_19 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_19 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_6 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_19 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_19 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_6 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_3 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_4 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_6 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_3 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_4 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_6 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_3 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_4 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_6 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_19_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_19_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_6_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_6_0 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_a_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_a_3 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_a_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_a_4 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_b_10 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_b_10 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_b_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_b_11 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_b_12 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_b_12 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_b_15 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_b_15 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_b_20 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_b_20 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_b_21 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_b_21 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_b_22 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_b_22 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_b_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_b_8 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_zero_3 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_3 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_3 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_3 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_4 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_4 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_4 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_4 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_10 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_10 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_11 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_11 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_12 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_12 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_15 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_15 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_20 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_20 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_21 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_21 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_22 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_22 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_8 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_8 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_d_3 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_d_3 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_d_4 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_d_4 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_10 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_10 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_11 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_11 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_12 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_12 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_15 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_15 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_20 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_20 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_21 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_21 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_22 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_22 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_8 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_8 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_b_3 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_b_3 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_b_4 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_b_4 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_19 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_19 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_d_19 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_d_19 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_d_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_d_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_b_19 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_b_19 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_b_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_b_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_19_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_19_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_6_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_6_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_b_19 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_b_19 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_b_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_b_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_ub2_19_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_ub2_19_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_ub2_6_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_ub2_6_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_a_19 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_a_19 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_a_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_a_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_4 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_4 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_3 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_3 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C14a_marginal_19_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C14a_marginal_19_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C14a_marginal_6_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C14a_marginal_6_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C14b_marginal_unique_19 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C14b_marginal_unique_19 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C14b_marginal_unique_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C14b_marginal_unique_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C17b_p_rt_inc_ub2_13 (敏感性=0.300)

  🟢 [低] C17b_p_rt_ub_u_13 (敏感性=0.300)

  🟢 [低] Q_over_ub_sign_16 (敏感性=0.300)

  🟢 [低] Q_under_lb_10 (敏感性=0.300)

  🟢 [低] b_dev_pos_a_16 (敏感性=0.300)

  🟢 [低] b_dev_pos_b_10 (敏感性=0.300)

  🟢 [低] comp_dn_spread_lb_11 (敏感性=0.300)

  🟢 [低] comp_dn_spread_lb_23 (敏感性=0.300)

  🟢 [低] comp_dn_spread_lb_5 (敏感性=0.300)

  🟢 [低] comp_up_spread_cap_1 (敏感性=0.300)

  🟢 [低] comp_up_spread_cap_10 (敏感性=0.300)

  🟢 [低] comp_up_spread_cap_13 (敏感性=0.300)

  🟢 [低] comp_up_spread_cap_2 (敏感性=0.300)

  🟢 [低] comp_up_spread_cap_8 (敏感性=0.300)

  🟢 [低] w_comp_dn_link_11 (敏感性=0.300)

  🟢 [低] w_comp_dn_link_23 (敏感性=0.300)

  🟢 [低] w_comp_dn_link_5 (敏感性=0.300)

  🟢 [低] w_comp_up_link_3 (敏感性=0.300)

  🟢 [低] w_comp_up_link_4 (敏感性=0.300)

  🟢 [低] w_comp_up_link_6 (敏感性=0.300)

  🟢 [低] y_dn_a_19 (敏感性=0.300)

  🟢 [低] y_dn_a_6 (敏感性=0.300)

  🟢 [低] y_up_a_19 (敏感性=0.300)

  🟢 [低] y_up_a_6 (敏感性=0.300)

[总体诊断]
  pi_RT 系统性偏差最大（-44.82），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240915 详细归因报告 (|目标值差异|=72,186.40)
------------------------------------------------------------

[目标值对比]
  预测场景: 252,573.92
  真实场景: 180,387.52
  差异: -72,186.40 (-28.6%)

[约束敏感性排名 (Top 5)]

  [1] C15_p_ub_clear_10_0
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [2] C15_p_ub_clear_11_0
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [3] C15_p_ub_clear_15_0
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [4] C15_p_ub_clear_16_0
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [5] C15_p_ub_clear_17_0
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

[决策变化归因]

  u:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  v:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  w:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  c_E:
    最大变化: 1101.60, 平均变化: 330.48
    主导约束: 未知 (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  r_up:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  r_dn:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  z:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  delta:
    最大变化: 1.00, 平均变化: 0.03
    主导约束: 未知 (贡献占比 0.0%)

  p_seg:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  p:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  p_rt:
    最大变化: 79.02, 平均变化: 27.22
    主导约束: 未知 (贡献占比 0.0%)

  p_rt_inc:
    最大变化: 79.02, 平均变化: 27.22
    主导约束: 未知 (贡献占比 0.0%)

  Q_over:
    最大变化: 79.02, 平均变化: 27.22
    主导约束: 未知 (贡献占比 0.0%)

  Q_under:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  comp_up_spread:
    最大变化: 127.33, 平均变化: 76.00
    主导约束: 未知 (贡献占比 0.0%)

  comp_dn_spread:
    最大变化: 267.66, 平均变化: 60.89
    主导约束: 未知 (贡献占比 0.0%)

  c_marginal:
    最大变化: 398.40, 平均变化: 132.80
    主导约束: 未知 (贡献占比 0.0%)

  c_cap_up:
    最大变化: 398.40, 平均变化: 132.80
    主导约束: 未知 (贡献占比 0.0%)

  c_floor_dn:
    最大变化: 116.20, 平均变化: 38.73
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_up:
    最大变化: 21067.13, 平均变化: 7961.02
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_dn:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  b_dev_pos:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  phi_price:
    最大变化: 398.40, 平均变化: 13.28
    主导约束: 未知 (贡献占比 0.0%)

  y_up:
    最大变化: 1.00, 平均变化: 0.42
    主导约束: 未知 (贡献占比 0.0%)

  y_dn:
    最大变化: 1.00, 平均变化: 0.33
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_up:
    最大变化: 1.00, 平均变化: 0.33
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_dn:
    最大变化: 1.00, 平均变化: 0.33
    主导约束: 未知 (贡献占比 0.0%)

[改进建议]
  展示前 150 / 219 条建议

  🟢 [低] C15_p_ub_clear_10_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_10_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_11_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_11_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_15_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_15_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_16_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_16_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_17_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_17_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_1_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_1_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_6_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_6_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_8_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_8_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_18 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_18 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_21 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_21 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_18 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_18 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_21 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_21 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_c_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_c_1 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_c_10 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_c_10 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_c_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_c_11 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_c_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_c_16 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_c_17 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_c_17 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_c_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_c_2 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_c_21 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_c_21 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_c_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_c_6 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_c_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_c_7 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_c_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_c_8 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_1 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_10 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_10 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_11 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_15 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_15 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_16 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_17 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_17 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_6 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_8 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_1 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_10 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_10 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_11 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_15 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_15 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_16 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_17 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_17 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_6 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_8 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_1 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_10 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_10 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_11 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_15 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_15 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_16 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_17 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_17 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_6 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_8 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_1 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_10 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_10 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_11 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_15 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_15 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_16 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_17 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_17 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_6 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_8 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_1 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_10 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_10 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_11 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_15 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_15 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_16 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_17 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_17 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_6 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_8 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_10_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_10_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_11_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_11_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_15_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_15_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_16_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_16_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_17_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_17_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_1_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_1_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_6_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_6_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_8_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_8_0 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_a_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_a_2 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_a_21 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_a_21 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_a_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_a_7 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_2 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_d_2 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_d_21 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_d_21 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_d_7 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_d_7 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_b_2 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_b_2 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_b_21 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_b_21 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_b_7 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_b_7 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_15 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_15 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_10 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_10 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_11 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_11 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_17 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_17 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_8 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_8 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_16 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_16 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_1 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_1 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_1 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_1 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_10 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_10 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_11 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_11 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_15 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_15 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_16 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_16 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_17 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_17 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_8 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_8 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_d_1 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_d_1 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_d_10 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_d_10 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_d_11 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_d_11 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_d_16 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_d_16 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_d_17 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_d_17 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_d_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_d_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_d_8 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_d_8 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_b_1 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_b_1 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_b_10 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_b_10 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_b_11 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_b_11 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_b_16 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_b_16 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_b_17 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_b_17 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_b_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_b_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_b_8 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_b_8 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_15 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_15 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_10 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_10 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_11 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_11 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_17 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_17 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_8 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_8 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_10_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_10_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_11_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_11_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_15_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_15_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_16_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_16_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_17_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_17_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_1_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_1_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_6_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_6_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_8_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_8_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_16 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_16 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_1 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_1 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_1 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_1 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_16 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_16 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_8 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_8 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_17 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_17 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_11 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_11 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_10 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_10 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_15 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_15 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_b_15 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_b_15 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_b_1 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_b_1 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_b_10 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_b_10 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_b_11 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_b_11 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_b_16 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_b_16 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_b_17 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_b_17 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_b_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_b_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_b_8 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_b_8 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_ub2_10_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_ub2_10_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_ub2_11_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_ub2_11_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_ub2_15_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_ub2_15_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_ub2_16_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_ub2_16_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_ub2_17_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_ub2_17_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_ub2_1_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_ub2_1_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_ub2_6_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_ub2_6_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_ub2_8_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_ub2_8_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_15 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_15 中增加安全裕量，防止预测误差导致约束被忽视

[总体诊断]
  pi_RT 系统性偏差最大（+37.75），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240908 详细归因报告 (|目标值差异|=55,364.81)
------------------------------------------------------------

[目标值对比]
  预测场景: 154,354.92
  真实场景: 98,990.11
  差异: -55,364.81 (-35.9%)

[约束敏感性排名 (Top 5)]

  [1] C11_monotone_1
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [2] C15_p_ub_clear_5_0
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [3] c_cap_up_d_0
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [4] c_cap_up_d_1
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [5] c_cap_up_d_10
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

[决策变化归因]

  u:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  v:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  w:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  c_E:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  x:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  r_up:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  r_dn:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  z:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  delta:
    最大变化: 1.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  p_seg:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  p:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  p_rt:
    最大变化: 55.23, 平均变化: 24.08
    主导约束: 未知 (贡献占比 0.0%)

  p_rt_inc:
    最大变化: 55.23, 平均变化: 24.08
    主导约束: 未知 (贡献占比 0.0%)

  Q_over:
    最大变化: 55.23, 平均变化: 24.08
    主导约束: 未知 (贡献占比 0.0%)

  Q_under:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  comp_up_spread:
    最大变化: 137.98, 平均变化: 73.44
    主导约束: 未知 (贡献占比 0.0%)

  comp_dn_spread:
    最大变化: 199.36, 平均变化: 18.71
    主导约束: 未知 (贡献占比 0.0%)

  c_marginal:
    最大变化: 398.40, 平均变化: 16.60
    主导约束: 未知 (贡献占比 0.0%)

  c_cap_up:
    最大变化: 398.40, 平均变化: 16.60
    主导约束: 未知 (贡献占比 0.0%)

  c_floor_dn:
    最大变化: 116.20, 平均变化: 4.84
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_up:
    最大变化: 15049.06, 平均变化: 6347.25
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_dn:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  b_dev_pos:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  phi_price:
    最大变化: 398.40, 平均变化: 1.66
    主导约束: 未知 (贡献占比 0.0%)

  y_up:
    最大变化: 1.00, 平均变化: 0.83
    主导约束: 未知 (贡献占比 0.0%)

  y_dn:
    最大变化: 1.00, 平均变化: 0.04
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_up:
    最大变化: 1.00, 平均变化: 0.25
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_dn:
    最大变化: 1.00, 平均变化: 0.25
    主导约束: 未知 (贡献占比 0.0%)

[改进建议]
  展示前 150 / 193 条建议

  🟢 [低] C11_monotone_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C11_monotone_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_5_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_5_0 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_0 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_1 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_10 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_10 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_11 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_12 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_12 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_13 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_13 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_14 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_14 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_15 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_15 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_17 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_17 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_18 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_18 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_19 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_19 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_2 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_20 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_20 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_21 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_21 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_22 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_22 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_23 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_23 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_4 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_7 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_8 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_9 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_5 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_5 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_11 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_12 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_12 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_13 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_13 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_16 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_5 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_6 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_11 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_12 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_12 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_13 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_13 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_16 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_5 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_6 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_11 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_12 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_12 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_13 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_13 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_16 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_5 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_6 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_0_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_0_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_10_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_10_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_11_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_11_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_12_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_12_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_13_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_13_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_14_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_14_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_15_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_15_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_16_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_16_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_17_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_17_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_18_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_18_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_19_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_19_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_1_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_1_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_20_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_20_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_21_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_21_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_22_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_22_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_23_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_23_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_2_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_2_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_3_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_3_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_4_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_4_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_5_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_5_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_6_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_6_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_7_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_7_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_8_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_8_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_9_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_9_1 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_5_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_5_0 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_b_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_b_0 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_b_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_b_1 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_b_10 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_b_10 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_b_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_b_11 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_b_12 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_b_12 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_b_13 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_b_13 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_b_14 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_b_14 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_b_15 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_b_15 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_b_17 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_b_17 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_b_18 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_b_18 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_b_19 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_b_19 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_b_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_b_2 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_b_20 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_b_20 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_b_21 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_b_21 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_b_22 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_b_22 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_b_23 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_b_23 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_b_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_b_4 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_b_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_b_7 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_b_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_b_8 的边界，为预测误差留出缓冲空间

  🟢 [低] y_up_b_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 y_up_b_9 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_c_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_1 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_1 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_10 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_10 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_11 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_11 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_12 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_12 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_13 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_13 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_14 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_14 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_15 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_15 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_17 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_17 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_18 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_18 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_19 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_19 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_2 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_2 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_20 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_20 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_21 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_21 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_22 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_22 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_23 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_23 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_4 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_4 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_7 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_7 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_8 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_8 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_9 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_9 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_1 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_1 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_10 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_10 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_11 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_11 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_12 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_12 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_13 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_13 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_14 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_14 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_15 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_15 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_17 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_17 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_18 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_18 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_19 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_19 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_2 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_2 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_20 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_20 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_21 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_21 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_22 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_22 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_23 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_23 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_4 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_4 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_7 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_7 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_8 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_8 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_9 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_9 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_13 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_13 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_13 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_13 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_11 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_11 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_11 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_11 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_12 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_12 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_12 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_12 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_16 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_16 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_16 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_16 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_5 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_5 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_5 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_5 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_5 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_5 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C11_monotone_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C11_monotone_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_5_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_5_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_5 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_5 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_b_5 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_b_5 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_ub2_5_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_ub2_5_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_5 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_5 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_a_5 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_a_5 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_16 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_16 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_12 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_12 中增加安全裕量，防止预测误差导致约束被忽视

[总体诊断]
  p_RT_hat 系统性偏差最大（+8.24），是约束敏感性的主要触发因素

[其余时段 Top 150 约束归因汇总]
  汇总自 7 个其余时段；按平均敏感性展示前 150 / 3523 个约束。

  [1] comp_dn_spread_zero_20
    平均敏感性: 0.260 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.714, 松弛最大比=651290319.898, 松弛平均比=651290319.898
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [2] comp_dn_spread_ub_20
    平均敏感性: 0.257 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.714, 松弛最大比=453885714.714, 松弛平均比=453885714.714
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [3] C11_monotone_8
    平均敏感性: 0.257 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.714, 松弛最大比=747.334, 松弛平均比=747.334
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [4] comp_dn_spread_lb_3
    平均敏感性: 0.250 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=14048581.945, 松弛平均比=14048581.945
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [5] comp_dn_spread_lb_20
    平均敏感性: 0.249 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=3257142.561, 松弛平均比=3257142.561
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [6] comp_dn_spread_lb_21
    平均敏感性: 0.237 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=0.706, 松弛平均比=0.706
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [7] comp_dn_spread_lb_13
    平均敏感性: 0.236 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=29108932.155, 松弛平均比=29108932.155
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [8] comp_up_spread_lb_20
    平均敏感性: 0.230 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=0.737, 松弛平均比=0.737
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [9] w_comp_up_link_20
    平均敏感性: 0.221 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=1.135, 松弛平均比=1.135
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [10] c_floor_dn_b_16
    平均敏感性: 0.221 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=37713309.825, 松弛平均比=37713309.825
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [11] comp_dn_spread_lb_16
    平均敏感性: 0.217 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=8515113.818, 松弛平均比=8515113.818
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [12] w_comp_dn_link_20
    平均敏感性: 0.216 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=6.931, 松弛平均比=6.931
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [13] w_comp_dn_link_21
    平均敏感性: 0.214 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=32.270, 松弛平均比=32.270
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [14] w_comp_dn_link_3
    平均敏感性: 0.213 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=4.174, 松弛平均比=4.174
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [15] w_comp_dn_link_13
    平均敏感性: 0.213 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=3.851, 松弛平均比=3.851
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [16] comp_dn_spread_ub_3
    平均敏感性: 0.212 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=443094275.782, 松弛平均比=443094275.782
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [17] comp_dn_spread_ub_21
    平均敏感性: 0.210 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.586, 松弛平均比=0.586
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [18] comp_dn_spread_lb_7
    平均敏感性: 0.209 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=28301784.913, 松弛平均比=28301784.913
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [19] phi_price_ub1_16_0
    平均敏感性: 0.208 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=484202064.309, 松弛平均比=484202064.309
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [20] comp_dn_spread_zero_21
    平均敏感性: 0.208 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=845862933.235, 松弛平均比=845862933.235
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [21] comp_dn_spread_zero_3
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=438842857.429, 松弛平均比=438842857.429
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [22] comp_dn_spread_lb_19
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=40.990, 松弛平均比=40.990
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [23] comp_dn_spread_lb_1
    平均敏感性: 0.205 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=13547856.022, 松弛平均比=13547856.022
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [24] C17b_p_rt_inc_ub2_17
    平均敏感性: 0.200 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.939, 松弛平均比=0.939
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [25] C17b_p_rt_ub_u_17
    平均敏感性: 0.200 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.939, 松弛平均比=0.939
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [26] comp_dn_spread_lb_14
    平均敏感性: 0.197 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=15950000.605, 松弛平均比=15950000.605
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [27] C15_p_ub_clear_16_0
    平均敏感性: 0.197 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=9000013.900, 松弛平均比=9000013.900
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [28] Q_over_lb_21
    平均敏感性: 0.194 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=15547115.045, 松弛平均比=15547115.045
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [29] b_dev_pos_a_21
    平均敏感性: 0.193 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=2.094, 松弛平均比=2.094
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [30] comp_dn_spread_lb_8
    平均敏感性: 0.191 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=7128571.355, 松弛平均比=7128571.355
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [31] w_comp_dn_link_7
    平均敏感性: 0.190 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=18264286.178, 松弛平均比=18264286.178
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [32] comp_up_spread_lb_16
    平均敏感性: 0.183 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=0.524, 松弛平均比=0.524
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [33] w_comp_dn_link_1
    平均敏感性: 0.182 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=8.786, 松弛平均比=8.786
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [34] w_comp_dn_link_14
    平均敏感性: 0.182 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=2.474, 松弛平均比=2.474
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [35] C13b_clear_3_2
    平均敏感性: 0.181 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=8.748, 松弛平均比=8.748
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [36] C13b_clear_3_3
    平均敏感性: 0.181 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=8.748, 松弛平均比=8.748
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [37] C13b_clear_3_1
    平均敏感性: 0.181 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=8.748, 松弛平均比=8.748
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [38] comp_dn_spread_lb_23
    平均敏感性: 0.180 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=18966785.944, 松弛平均比=18966785.944
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [39] comp_up_spread_lb_3
    平均敏感性: 0.180 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=0.571, 松弛平均比=0.571
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [40] comp_up_spread_ub_16
    平均敏感性: 0.180 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=0.514, 松弛平均比=0.514
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [41] w_comp_dn_link_8
    平均敏感性: 0.178 | 最大敏感性: 0.299 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.594, 松弛平均比=0.594
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [42] w_comp_up_link_3
    平均敏感性: 0.176 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=1.001, 松弛平均比=1.001
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [43] C13b_clear_1_2
    平均敏感性: 0.175 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=1285726.743, 松弛平均比=1285726.743
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [44] C13b_clear_1_3
    平均敏感性: 0.175 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=1285726.743, 松弛平均比=1285726.743
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [45] C13b_clear_1_1
    平均敏感性: 0.175 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=1285726.743, 松弛平均比=1285726.743
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [46] comp_dn_spread_lb_15
    平均敏感性: 0.175 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=8980357.626, 松弛平均比=8980357.626
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [47] C13b_clear_4_2
    平均敏感性: 0.173 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=11.194, 松弛平均比=11.194
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [48] C13b_clear_4_3
    平均敏感性: 0.173 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=11.194, 松弛平均比=11.194
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [49] C13b_clear_4_1
    平均敏感性: 0.173 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=11.194, 松弛平均比=11.194
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [50] comp_dn_spread_lb_12
    平均敏感性: 0.172 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=11057143.232, 松弛平均比=11057143.232
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [51] C13b_clear_4_9
    平均敏感性: 0.172 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=379.857, 松弛平均比=379.857
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [52] y_up_a_16
    平均敏感性: 0.171 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=0.541, 松弛平均比=0.541
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [53] phi_price_ub2_20_0
    平均敏感性: 0.171 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=0.483, 松弛平均比=0.483
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [54] phi_price_ub2_21_0
    平均敏感性: 0.170 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=117655711.439, 松弛平均比=117655711.439
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [55] phi_price_ub2_1_0
    平均敏感性: 0.170 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=0.482, 松弛平均比=0.482
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [56] C13b_clear_0_1
    平均敏感性: 0.170 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=11.449, 松弛平均比=11.449
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [57] C13b_clear_0_2
    平均敏感性: 0.170 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=11.449, 松弛平均比=11.449
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [58] C13b_clear_0_3
    平均敏感性: 0.170 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=11.449, 松弛平均比=11.449
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [59] comp_up_spread_lb_8
    平均敏感性: 0.169 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=0.478, 松弛平均比=0.478
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [60] C13b_clear_21_1
    平均敏感性: 0.169 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=14.958, 松弛平均比=14.958
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [61] C13b_clear_21_2
    平均敏感性: 0.169 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=14.958, 松弛平均比=14.958
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [62] C13b_clear_21_3
    平均敏感性: 0.169 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=14.958, 松弛平均比=14.958
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [63] phi_price_ub2_16_0
    平均敏感性: 0.169 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=0.477, 松弛平均比=0.477
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [64] w_comp_dn_link_15
    平均敏感性: 0.168 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.633, 松弛平均比=0.633
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [65] C13b_clear_2_2
    平均敏感性: 0.168 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=16.875, 松弛平均比=16.875
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [66] C13b_clear_2_3
    平均敏感性: 0.168 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=16.875, 松弛平均比=16.875
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [67] C13b_clear_2_1
    平均敏感性: 0.168 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=16.875, 松弛平均比=16.875
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [68] Q_under_lb_7
    平均敏感性: 0.166 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=20874649.455, 松弛平均比=20874649.455
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [69] w_comp_dn_link_16
    平均敏感性: 0.166 | 最大敏感性: 0.296 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.552, 松弛平均比=0.552
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [70] c_floor_dn_b_12
    平均敏感性: 0.165 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=16600000.969, 松弛平均比=16600000.969
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [71] comp_up_spread_zero_8
    平均敏感性: 0.164 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=664676785.748, 松弛平均比=664676785.748
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [72] comp_up_spread_lb_21
    平均敏感性: 0.164 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=108249990.464, 松弛平均比=108249990.464
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [73] comp_dn_spread_ub_1
    平均敏感性: 0.162 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=443595000.169, 松弛平均比=443595000.169
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [74] comp_up_spread_ub_8
    平均敏感性: 0.162 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=0.454, 松弛平均比=0.454
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [75] comp_up_spread_lb_23
    平均敏感性: 0.162 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=0.481, 松弛平均比=0.481
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [76] c_floor_dn_b_21
    平均敏感性: 0.161 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=0.613, 松弛平均比=0.613
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [77] C13b_clear_20_1
    平均敏感性: 0.161 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=607146.308, 松弛平均比=607146.308
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [78] C13b_clear_20_2
    平均敏感性: 0.161 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=607146.308, 松弛平均比=607146.308
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [79] C13b_clear_20_3
    平均敏感性: 0.161 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=607146.308, 松弛平均比=607146.308
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [80] Q_under_lb_14
    平均敏感性: 0.161 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=23064622.304, 松弛平均比=23064622.304
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [81] C13a_clear_16_1
    平均敏感性: 0.161 | 最大敏感性: 0.299 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.536, 松弛平均比=0.536
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [82] C13a_clear_16_2
    平均敏感性: 0.161 | 最大敏感性: 0.299 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.536, 松弛平均比=0.536
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [83] C13a_clear_16_3
    平均敏感性: 0.161 | 最大敏感性: 0.299 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.536, 松弛平均比=0.536
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [84] comp_dn_spread_zero_1
    平均敏感性: 0.160 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=222385714.592, 松弛平均比=222385714.592
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [85] C13b_clear_4_5
    平均敏感性: 0.160 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=10.921, 松弛平均比=10.921
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [86] C13b_clear_4_6
    平均敏感性: 0.160 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=10.921, 松弛平均比=10.921
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [87] C13b_clear_4_7
    平均敏感性: 0.160 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=10.921, 松弛平均比=10.921
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [88] C13b_clear_4_8
    平均敏感性: 0.160 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=10.921, 松弛平均比=10.921
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [89] comp_dn_spread_zero_23
    平均敏感性: 0.160 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=216028571.733, 松弛平均比=216028571.733
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [90] comp_up_spread_zero_7
    平均敏感性: 0.160 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=664619642.875, 松弛平均比=664619642.875
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [91] w_comp_up_link_16
    平均敏感性: 0.159 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=1.921, 松弛平均比=1.921
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [92] Q_under_lb_15
    平均敏感性: 0.158 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=25123792.019, 松弛平均比=25123792.019
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [93] phi_price_lb_20_0
    平均敏感性: 0.158 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=0.441, 松弛平均比=0.441
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [94] phi_price_lb_16_0
    平均敏感性: 0.158 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=0.441, 松弛平均比=0.441
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [95] phi_price_lb_21_0
    平均敏感性: 0.158 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=310915714.441, 松弛平均比=310915714.441
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [96] phi_price_lb_1_0
    平均敏感性: 0.158 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=0.441, 松弛平均比=0.441
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [97] Q_under_lb_8
    平均敏感性: 0.158 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=20166327.229, 松弛平均比=20166327.229
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [98] phi_price_ub1_9_0
    平均敏感性: 0.157 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=477356785.724, 松弛平均比=477356785.724
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [99] comp_dn_spread_ub_23
    平均敏感性: 0.157 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=438176071.581, 松弛平均比=438176071.581
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [100] phi_price_ub1_21_0
    平均敏感性: 0.157 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=157371428.866, 松弛平均比=157371428.866
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [101] w_comp_dn_link_23
    平均敏感性: 0.156 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=3.470, 松弛平均比=3.470
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [102] c_floor_dn_d_16
    平均敏感性: 0.156 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=648001071.435, 松弛平均比=648001071.435
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [103] C17b_p_rt_inc_ub2_21
    平均敏感性: 0.156 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=3.016, 松弛平均比=3.016
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [104] C17b_p_rt_ub_u_21
    平均敏感性: 0.156 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=3.016, 松弛平均比=3.016
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [105] comp_up_spread_zero_16
    平均敏感性: 0.156 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=673933214.291, 松弛平均比=673933214.291
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [106] comp_up_spread_lb_7
    平均敏感性: 0.156 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=0.433, 松弛平均比=0.433
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [107] Q_over_ub_sign_16
    平均敏感性: 0.155 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=58264513.580, 松弛平均比=58264513.580
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [108] c_floor_dn_b_9
    平均敏感性: 0.155 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=13220001.097, 松弛平均比=13220001.097
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [109] w_comp_dn_link_10
    平均敏感性: 0.155 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=15982151.459, 松弛平均比=15982151.459
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [110] comp_up_spread_ub_7
    平均敏感性: 0.155 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=0.430, 松弛平均比=0.430
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [111] phi_price_ub1_1_0
    平均敏感性: 0.155 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=475494285.715, 松弛平均比=475494285.715
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [112] c_floor_dn_a_16
    平均敏感性: 0.154 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=0.429, 松弛平均比=0.429
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [113] C14b_marginal_unique_16
    平均敏感性: 0.154 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=0.429, 松弛平均比=0.429
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [114] c_floor_dn_c_16
    平均敏感性: 0.154 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=0.429, 松弛平均比=0.429
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [115] c_floor_dn_b_20
    平均敏感性: 0.154 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=57007141.504, 松弛平均比=57007141.504
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [116] phi_price_ub2_9_0
    平均敏感性: 0.154 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=0.429, 松弛平均比=0.429
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [117] C15_p_ub_clear_1_0
    平均敏感性: 0.154 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=9000000.000, 松弛平均比=9000000.000
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [118] C15_p_ub_clear_9_0
    平均敏感性: 0.154 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=9000000.000, 松弛平均比=9000000.000
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [119] C15_p_ub_clear_20_0
    平均敏感性: 0.154 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=8999999.870, 松弛平均比=8999999.870
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [120] c_floor_dn_d_20
    平均敏感性: 0.154 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=628707142.857, 松弛平均比=628707142.857
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [121] phi_price_ub1_20_0
    平均敏感性: 0.154 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=464907133.590, 松弛平均比=464907133.590
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [122] c_floor_dn_c_20
    平均敏感性: 0.154 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=0.429, 松弛平均比=0.429
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [123] phi_price_lb_9_0
    平均敏感性: 0.154 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=0.429, 松弛平均比=0.429
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [124] c_cap_up_b_20
    平均敏感性: 0.154 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=0.429, 松弛平均比=0.429
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [125] c_floor_dn_a_20
    平均敏感性: 0.154 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=0.429, 松弛平均比=0.429
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [126] C15_p_ub_clear_21_0
    平均敏感性: 0.154 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=3000000.286, 松弛平均比=3000000.286
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [127] C14a_marginal_16_0
    平均敏感性: 0.154 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=142856.767, 松弛平均比=142856.767
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [128] C14b_marginal_unique_20
    平均敏感性: 0.154 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=0.429, 松弛平均比=0.429
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [129] comp_dn_spread_lb_2
    平均敏感性: 0.154 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=2.979, 松弛平均比=2.979
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [130] w_comp_up_link_8
    平均敏感性: 0.153 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=9.779, 松弛平均比=9.779
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [131] b_dev_pos_a_17
    平均敏感性: 0.153 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.754, 松弛平均比=0.754
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [132] w_comp_dn_link_12
    平均敏感性: 0.153 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=1.744, 松弛平均比=1.744
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [133] Q_under_lb_16
    平均敏感性: 0.153 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=27449772.477, 松弛平均比=27449772.477
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [134] comp_dn_spread_lb_10
    平均敏感性: 0.153 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=15982151.451, 松弛平均比=15982151.451
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [135] C13b_clear_3_5
    平均敏感性: 0.153 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=8.423, 松弛平均比=8.423
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [136] C13b_clear_3_6
    平均敏感性: 0.153 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=8.423, 松弛平均比=8.423
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [137] C13b_clear_3_7
    平均敏感性: 0.153 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=8.423, 松弛平均比=8.423
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [138] C13b_clear_3_8
    平均敏感性: 0.153 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=8.423, 松弛平均比=8.423
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [139] c_cap_up_b_13
    平均敏感性: 0.151 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=0.445, 松弛平均比=0.445
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [140] c_floor_dn_b_13
    平均敏感性: 0.150 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=31337500.712, 松弛平均比=31337500.712
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [141] c_floor_dn_b_14
    平均敏感性: 0.150 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=16600000.918, 松弛平均比=16600000.918
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [142] w_comp_up_link_23
    平均敏感性: 0.149 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=1.037, 松弛平均比=1.037
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [143] Q_under_lb_9
    平均敏感性: 0.148 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=19730121.476, 松弛平均比=19730121.476
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [144] c_floor_dn_b_1
    平均敏感性: 0.148 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=29820000.282, 松弛平均比=29820000.282
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [145] C13b_clear_17_1
    平均敏感性: 0.147 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=2.605, 松弛平均比=2.605
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [146] C13b_clear_17_2
    平均敏感性: 0.147 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=2.605, 松弛平均比=2.605
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [147] C13b_clear_17_3
    平均敏感性: 0.147 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=2.605, 松弛平均比=2.605
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [148] w_comp_dn_link_0
    平均敏感性: 0.146 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=4.463, 松弛平均比=4.463
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [149] c_floor_dn_d_19
    平均敏感性: 0.146 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=416735717.451, 松弛平均比=416735717.451
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

  [150] c_cap_up_b_21
    平均敏感性: 0.146 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 28,050.42
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=56914287.839, 松弛平均比=56914287.839
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240907', '20240909', '20240913', '20240910', '20240912']

============================================================
