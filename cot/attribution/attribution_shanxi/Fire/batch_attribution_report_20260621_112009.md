
============================================================
批量归因分析报告
============================================================

[各时段目标值汇总] (14 个时段)
  20241212: 目标值差异=-94,420.40, 最敏感约束=C13b_clear_9_0, 最差预测=pi_RT
  20241213: 目标值差异=-63,558.37, 最敏感约束=C13a_clear_17_9, 最差预测=pi_RT
  20241214: 目标值差异=-2,334.01, 最敏感约束=C14a_marginal_10_0, 最差预测=pi_RT
  20241215: 目标值差异=-86,635.96, 最敏感约束=C14a_marginal_10_0, 最差预测=pi_RT
  20241216: 目标值差异=-151,201.25, 最敏感约束=C13a_clear_22_0, 最差预测=pi_RT
  20241217: 目标值差异=-180,165.20, 最敏感约束=C11_monotone_0, 最差预测=pi_RT
  20241218: 目标值差异=-42,907.86, 最敏感约束=C11_monotone_0, 最差预测=pi_RT
  20241219: 目标值差异=-129,852.60, 最敏感约束=C11_monotone_1, 最差预测=pi_RT
  20241220: 目标值差异=-49,860.94, 最敏感约束=C11_monotone_3, 最差预测=pi_RT
  20241221: 目标值差异=-13,778.94, 最敏感约束=C13a_clear_21_1, 最差预测=pi_RT
  20241222: 目标值差异=-24,756.33, 最敏感约束=C11_monotone_0, 最差预测=pi_RT
  20241223: 目标值差异=-118,821.44, 最敏感约束=C13a_clear_23_0, 最差预测=pi_RT
  20241224: 目标值差异=-128,457.68, 最敏感约束=C13a_clear_20_9, 最差预测=pi_RT
  20241225: 目标值差异=-889.42, 最敏感约束=C10_ramp_down_1, 最差预测=pi_RT

[跨时段优化模型归因]

============================================================
批量归因汇总
============================================================

[跨时段高频敏感约束] (14 个时段)

[目标值差异统计]
  均值: -77688.60
  标准差: 58112.96
  最大值: -889.42
  最小值: -180165.20

[批量预测偏差汇总]
  pi_RT: 平均MAE=141.01, 平均RMSE=174.13, 平均MBE=+10.44, 正态比例=1.00, 厚尾比例=0.21, 最差等级=失效
  p_RT_hat: 平均MAE=71.51, 平均RMSE=80.43, 平均MBE=+2.53, 正态比例=0.43, 厚尾比例=0.00, 最差等级=失效
  pi_DA: 平均MAE=2.38, 平均RMSE=2.94, 平均MBE=-0.01, 正态比例=1.00, 厚尾比例=0.50, 最差等级=降级

[全时段汇总预测-真实统计分析]

[预测误差统计]
  p_RT_hat: MAE=71.51, 偏差=+2.53, MAPE=38.5%
  pi_DA: MAE=2.38, 偏差=-0.01, MAPE=1.5%
  pi_RT: MAE=141.01, 偏差=+10.44, MAPE=104.9%

[预测-真实偏差统计分析]
  分析特征数: 3
  RMSE 最差特征: pi_RT (RMSE=176.69)
  非正态特征: ['p_RT_hat']
  厚尾特征: ['pi_DA']
  不可靠特征: ['p_RT_hat', 'pi_RT']
  展示前 3 / 3 个特征偏差报告

  [特征] pi_RT
    精度: MAE=141.01, RMSE=176.69, MAPE=104.94%, MBE=+10.44, R2=0.520
    分布: 标准差=176.38, 偏度=+0.04, 峰度=-0.12, Shapiro-Wilk检验 p=0.8849, 正态=True
    分位数: P5=-261.07, P50=7.50, P95=301.90, 厚尾=False (极端比例=4.17%)
    时序: 序列相关=False, 趋势=改善 (-34.73)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=104.94%, 方向准确率=71.73%
    可用性: 失效 | 预测完全失效，套利逻辑不可用 | 建议: 立即切换至规则驱动策略，删除目标函数套利项

  [特征] p_RT_hat
    精度: MAE=71.51, RMSE=80.68, MAPE=38.47%, MBE=+2.53, R2=-21.645
    分布: 标准差=80.64, 偏度=+0.10, 峰度=-1.38, Shapiro-Wilk检验 p=0.0000, 正态=False
    分位数: P5=-112.64, P50=0.26, P95=124.36, 厚尾=False (极端比例=0.00%)
    时序: 序列相关=False, 趋势=稳定 (+0.32)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=38.47%, 方向准确率=55.65%
    可用性: 失效 | 预测失效，约束阈值无法可靠构建 | 建议: 切换至鲁棒约束或区间约束

  [特征] pi_DA
    精度: MAE=2.38, RMSE=2.97, MAPE=1.46%, MBE=-0.01, R2=1.000
    分布: 标准差=2.97, 偏度=+0.02, 峰度=-0.03, Shapiro-Wilk检验 p=0.2845, 正态=True
    分位数: P5=-5.08, P50=-0.28, P95=4.93, 厚尾=True (极端比例=5.65%)
    时序: 序列相关=False, 趋势=稳定 (+0.16)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=1.46%, 方向准确率=98.81%
    可用性: 可靠 | MAPE和MBE均满足目标函数系数的使用要求 | 建议: 可直接用于优化模型，无需特殊处理

[批量汇总明细行]

  时段: 20241212
    objective_pred: 313407
    objective_true: 218987
    objective_diff: -94420.4
    objective_diff_pct: -30.13
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13b_clear_9_0
    top_sensitivity_score: 0.36
    total_binding_change: 216
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 131.53
    overall_diagnosis: p_RT_hat 系统性偏差最大（+4.95），是约束敏感性的主要触发因素
    top1_constraint: C13b_clear_9_0
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13b_clear_9_1
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13b_clear_9_2
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20241213
    objective_pred: 44509.9
    objective_true: -19048.4
    objective_diff: -63558.4
    objective_diff_pct: -142.8
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13a_clear_17_9
    top_sensitivity_score: 0.36
    total_binding_change: 546
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 122.4
    overall_diagnosis: pi_RT 系统性偏差最大（+39.63），是约束敏感性的主要触发因素
    top1_constraint: C13a_clear_17_9
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13b_clear_17_1
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13b_clear_17_2
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20241214
    objective_pred: 10600.3
    objective_true: 8266.3
    objective_diff: -2334.01
    objective_diff_pct: -22.02
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C14a_marginal_10_0
    top_sensitivity_score: 0.36
    total_binding_change: 137
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 142.9
    overall_diagnosis: pi_RT 系统性偏差最大（+125.38），是约束敏感性的主要触发因素
    top1_constraint: C14a_marginal_10_0
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C14b_marginal_unique_10
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_p_ub_clear_1_0
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20241215
    objective_pred: 105776
    objective_true: 19140.3
    objective_diff: -86636
    objective_diff_pct: -81.9
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C14a_marginal_10_0
    top_sensitivity_score: 0.36
    total_binding_change: 191
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 137.8
    overall_diagnosis: pi_RT 系统性偏差最大（+99.18），是约束敏感性的主要触发因素
    top1_constraint: C14a_marginal_10_0
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C14a_marginal_11_0
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C14a_marginal_12_0
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20241216
    objective_pred: 1.75839e+06
    objective_true: 1.60719e+06
    objective_diff: -151201
    objective_diff_pct: -8.6
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13a_clear_22_0
    top_sensitivity_score: 0.36
    total_binding_change: 216
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 130.4
    overall_diagnosis: pi_RT 系统性偏差最大（+22.17），是约束敏感性的主要触发因素
    top1_constraint: C13a_clear_22_0
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13b_clear_16_1
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13b_clear_16_2
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20241217
    objective_pred: 468055
    objective_true: 287890
    objective_diff: -180165
    objective_diff_pct: -38.49
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_monotone_0
    top_sensitivity_score: 0.36
    total_binding_change: 245
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 154.75
    overall_diagnosis: pi_RT 系统性偏差最大（+41.33），是约束敏感性的主要触发因素
    top1_constraint: C11_monotone_0
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13a_clear_21_9
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13b_clear_19_0
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20241218
    objective_pred: 2.08018e+06
    objective_true: 2.03727e+06
    objective_diff: -42907.9
    objective_diff_pct: -2.06
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_monotone_0
    top_sensitivity_score: 0.36
    total_binding_change: 528
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 201.69
    overall_diagnosis: pi_RT 系统性偏差最大（-87.65），是约束敏感性的主要触发因素
    top1_constraint: C11_monotone_0
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13a_clear_11_0
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13a_clear_11_1
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20241219
    objective_pred: 330829
    objective_true: 200976
    objective_diff: -129853
    objective_diff_pct: -39.25
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_monotone_1
    top_sensitivity_score: 0.36
    total_binding_change: 591
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 133.93
    overall_diagnosis: pi_RT 系统性偏差最大（+6.15），是约束敏感性的主要触发因素
    top1_constraint: C11_monotone_1
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13a_clear_18_9
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13b_clear_18_0
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20241220
    objective_pred: 54809.3
    objective_true: 4948.4
    objective_diff: -49860.9
    objective_diff_pct: -90.97
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_monotone_3
    top_sensitivity_score: 0.36
    total_binding_change: 231
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 99.3
    overall_diagnosis: pi_RT 系统性偏差最大（-1.34），是约束敏感性的主要触发因素
    top1_constraint: C11_monotone_3
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C14a_marginal_10_0
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C14a_marginal_16_0
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20241221
    objective_pred: 169589
    objective_true: 155810
    objective_diff: -13778.9
    objective_diff_pct: -8.12
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13a_clear_21_1
    top_sensitivity_score: 0.36
    total_binding_change: 351
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 122.66
    overall_diagnosis: pi_RT 系统性偏差最大（-25.34），是约束敏感性的主要触发因素
    top1_constraint: C13a_clear_21_1
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13a_clear_21_2
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13a_clear_21_3
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20241222
    objective_pred: 2.11357e+06
    objective_true: 2.08882e+06
    objective_diff: -24756.3
    objective_diff_pct: -1.17
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_monotone_0
    top_sensitivity_score: 0.36
    total_binding_change: 233
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 148.1
    overall_diagnosis: pi_RT 系统性偏差最大（-40.26），是约束敏感性的主要触发因素
    top1_constraint: C11_monotone_0
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13a_clear_14_9
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13b_clear_14_0
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20241223
    objective_pred: 2.1571e+06
    objective_true: 2.03828e+06
    objective_diff: -118821
    objective_diff_pct: -5.51
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13a_clear_23_0
    top_sensitivity_score: 0.36
    total_binding_change: 133
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 181.56
    overall_diagnosis: pi_RT 系统性偏差最大（-30.99），是约束敏感性的主要触发因素
    top1_constraint: C13a_clear_23_0
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13b_clear_4_1
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13b_clear_4_2
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20241224
    objective_pred: 282053
    objective_true: 153596
    objective_diff: -128458
    objective_diff_pct: -45.54
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13a_clear_20_9
    top_sensitivity_score: 0.36
    total_binding_change: 628
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 146.22
    overall_diagnosis: pi_RT 系统性偏差最大（-31.13），是约束敏感性的主要触发因素
    top1_constraint: C13a_clear_20_9
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13b_clear_23_0
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13b_clear_23_1
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20241225
    objective_pred: 11112.1
    objective_true: 10222.6
    objective_diff: -889.42
    objective_diff_pct: -8
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_ramp_down_1
    top_sensitivity_score: 0.36
    total_binding_change: 529
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 120.87
    overall_diagnosis: pi_RT 系统性偏差最大（+33.23），是约束敏感性的主要触发因素
    top1_constraint: C10_ramp_down_1
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C10_ramp_down_2
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C10_ramp_down_3
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

[目标影响 Top 6 时段详细归因报告]

------------------------------------------------------------
时段 20241217 详细归因报告 (|目标值差异|=180,165.20)
------------------------------------------------------------

[目标值对比]
  预测场景: 468,055.22
  真实场景: 287,890.02
  差异: -180,165.20 (-38.5%)

[约束敏感性排名 (Top 5)]

  [1] C11_monotone_0
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [2] C13a_clear_21_9
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [3] C13b_clear_19_0
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [4] C13b_clear_19_1
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [5] C13b_clear_19_2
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
    最大变化: 18.21, 平均变化: 16.55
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
    最大变化: 1.00, 平均变化: 0.04
    主导约束: 未知 (贡献占比 0.0%)

  delta:
    最大变化: 1.00, 平均变化: 0.03
    主导约束: 未知 (贡献占比 0.0%)

  p_seg:
    最大变化: 21.00, 平均变化: 1.23
    主导约束: 未知 (贡献占比 0.0%)

  p:
    最大变化: 210.00, 平均变化: 12.25
    主导约束: 未知 (贡献占比 0.0%)

  p_rt:
    最大变化: 128.10, 平均变化: 74.29
    主导约束: 未知 (贡献占比 0.0%)

  p_rt_inc:
    最大变化: 128.10, 平均变化: 74.29
    主导约束: 未知 (贡献占比 0.0%)

  Q_over:
    最大变化: 131.24, 平均变化: 61.81
    主导约束: 未知 (贡献占比 0.0%)

  Q_under:
    最大变化: 161.87, 平均变化: 24.74
    主导约束: 未知 (贡献占比 0.0%)

  comp_up_spread:
    最大变化: 375.96, 平均变化: 94.85
    主导约束: 未知 (贡献占比 0.0%)

  comp_dn_spread:
    最大变化: 365.47, 平均变化: 77.82
    主导约束: 未知 (贡献占比 0.0%)

  c_marginal:
    最大变化: 398.40, 平均变化: 108.39
    主导约束: 未知 (贡献占比 0.0%)

  c_cap_up:
    最大变化: 398.40, 平均变化: 107.95
    主导约束: 未知 (贡献占比 0.0%)

  c_floor_dn:
    最大变化: 116.20, 平均变化: 37.84
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_up:
    最大变化: 32737.48, 平均变化: 10264.21
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_dn:
    最大变化: 23579.95, 平均变化: 1974.40
    主导约束: 未知 (贡献占比 0.0%)

  b_dev_pos:
    最大变化: 1.00, 平均变化: 0.25
    主导约束: 未知 (贡献占比 0.0%)

  phi_price:
    最大变化: 409.11, 平均变化: 14.16
    主导约束: 未知 (贡献占比 0.0%)

  y_up:
    最大变化: 1.00, 平均变化: 0.08
    主导约束: 未知 (贡献占比 0.0%)

  y_dn:
    最大变化: 1.00, 平均变化: 0.25
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_up:
    最大变化: 1.00, 平均变化: 0.29
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_dn:
    最大变化: 1.00, 平均变化: 0.33
    主导约束: 未知 (贡献占比 0.0%)

[改进建议]
  展示前 150 / 320 条建议

  🟢 [低] C11_monotone_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C11_monotone_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C13a_clear_21_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13a_clear_21_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_19_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_19_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_19_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_19_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_19_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_19_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_19_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_19_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_19_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_19_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_19_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_19_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_19_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_19_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_19_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_19_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_19_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_19_8 的边界，为预测误差留出缓冲空间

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

  🟢 [低] C15_p_ub_clear_0_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_0_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_11_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_11_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_13_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_13_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_16_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_16_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_19_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_19_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_22_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_22_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_2_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_2_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_4_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_4_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_5_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_5_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_6_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_6_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_13_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_13_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_19_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_19_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_19_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_19_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_19_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_19_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_19_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_19_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_19_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_19_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_19_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_19_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_19_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_19_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_19_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_19_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_19_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_19_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_19_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_19_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_5_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_5_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_6_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_6_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_12 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_12 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_16 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_22 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_22 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_23 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_23 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_12 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_12 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_16 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_22 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_22 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_23 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_23 的边界，为预测误差留出缓冲空间

  🟢 [低] C6_p_ub_19 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C6_p_ub_19 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_lb_21 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_lb_21 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_ub_sign_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_ub_sign_11 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_ub_sign_13 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_ub_sign_13 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_ub_sign_19 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_ub_sign_19 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_ub_sign_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_ub_sign_5 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_ub_sign_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_ub_sign_6 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_under_lb_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_under_lb_11 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_under_lb_13 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_under_lb_13 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_under_lb_19 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_under_lb_19 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_under_lb_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_under_lb_5 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_under_lb_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_under_lb_6 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_under_ub_sign_21 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_under_ub_sign_21 的边界，为预测误差留出缓冲空间

  🟢 [低] b_dev_pos_a_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 b_dev_pos_a_11 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_c_22 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_c_22 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_c_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_c_6 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_0 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_11 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_16 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_2 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_22 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_22 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_4 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_0 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_11 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_16 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_2 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_22 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_22 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_4 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_0 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_15 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_15 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_16 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_2 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_22 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_22 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_4 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_0 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_15 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_15 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_16 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_2 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_22 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_22 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_4 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_zero_20 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_zero_20 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_zero_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_zero_8 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_0 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_11 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_15 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_15 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_16 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_2 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_22 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_22 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_4 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_19_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_19_9 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_0_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_0_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_11_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_11_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_16_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_16_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_19_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_19_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_22_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_22_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_2_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_2_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_4_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_4_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub2_19_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub2_19_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_21_9 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_21_9 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_d_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_d_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_b_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_b_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_15 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_15 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_15 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_15 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_ub_20 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_ub_20 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_22 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_22 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_ub_8 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_ub_8 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_4 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_4 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_2 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_2 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_11 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_11 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_11 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_11 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_16 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_16 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_2 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_2 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_22 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_22 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_4 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_4 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_16 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_16 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_d_22 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_d_22 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_b_22 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_b_22 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_22 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_22 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_0_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_0_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_11_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_11_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_16_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_16_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_19_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_19_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_22_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_22_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_2_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_2_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_4_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_4_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_4 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_4 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_ub1_19_9 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_ub1_19_9 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_2 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_2 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_16 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_16 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_16 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_16 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_2 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_2 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_4 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_4 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_22 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_22 中增加安全裕量，防止预测误差导致约束被忽视

[总体诊断]
  pi_RT 系统性偏差最大（+41.33），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20241216 详细归因报告 (|目标值差异|=151,201.25)
------------------------------------------------------------

[目标值对比]
  预测场景: 1,758,393.23
  真实场景: 1,607,191.98
  差异: -151,201.25 (-8.6%)

[约束敏感性排名 (Top 5)]

  [1] C13a_clear_22_0
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [2] C13b_clear_16_1
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [3] C13b_clear_16_2
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [4] C13b_clear_16_3
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [5] C13b_clear_16_4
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
    最大变化: 571.13, 平均变化: 428.25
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
    最大变化: 1.00, 平均变化: 0.04
    主导约束: 未知 (贡献占比 0.0%)

  delta:
    最大变化: 1.00, 平均变化: 0.01
    主导约束: 未知 (贡献占比 0.0%)

  p_seg:
    最大变化: 21.00, 平均变化: 1.09
    主导约束: 未知 (贡献占比 0.0%)

  p:
    最大变化: 210.00, 平均变化: 10.92
    主导约束: 未知 (贡献占比 0.0%)

  p_rt:
    最大变化: 129.44, 平均变化: 78.41
    主导约束: 未知 (贡献占比 0.0%)

  p_rt_inc:
    最大变化: 129.44, 平均变化: 78.41
    主导约束: 未知 (贡献占比 0.0%)

  Q_over:
    最大变化: 210.00, 平均变化: 60.38
    主导约束: 未知 (贡献占比 0.0%)

  Q_under:
    最大变化: 129.44, 平均变化: 28.95
    主导约束: 未知 (贡献占比 0.0%)

  comp_up_spread:
    最大变化: 232.36, 平均变化: 54.50
    主导约束: 未知 (贡献占比 0.0%)

  comp_dn_spread:
    最大变化: 435.62, 平均变化: 72.77
    主导约束: 未知 (贡献占比 0.0%)

  c_marginal:
    最大变化: 608.75, 平均变化: 181.32
    主导约束: 未知 (贡献占比 0.0%)

  c_cap_up:
    最大变化: 398.40, 平均变化: 49.85
    主导约束: 未知 (贡献占比 0.0%)

  c_floor_dn:
    最大变化: 326.55, 平均变化: 146.04
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_up:
    最大变化: 31855.97, 平均变化: 9303.81
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_dn:
    最大变化: 109793.82, 平均变化: 21139.43
    主导约束: 未知 (贡献占比 0.0%)

  b_dev_pos:
    最大变化: 1.00, 平均变化: 0.29
    主导约束: 未知 (贡献占比 0.0%)

  phi_price:
    最大变化: 608.75, 平均变化: 18.13
    主导约束: 未知 (贡献占比 0.0%)

  y_up:
    最大变化: 1.00, 平均变化: 0.62
    主导约束: 未知 (贡献占比 0.0%)

  y_dn:
    最大变化: 1.00, 平均变化: 0.12
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_up:
    最大变化: 1.00, 平均变化: 0.25
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_dn:
    最大变化: 1.00, 平均变化: 0.12
    主导约束: 未知 (贡献占比 0.0%)

[改进建议]
  展示前 150 / 311 条建议

  🟢 [低] C13a_clear_22_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13a_clear_22_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_16_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_16_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_16_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_16_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_16_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_16_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_16_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_16_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_16_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_16_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_16_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_16_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_16_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_16_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_16_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_16_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_16_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_16_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_7_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_7_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C14b_marginal_unique_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14b_marginal_unique_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_0_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_0_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_10_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_10_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_13_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_13_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_1_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_1_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_10_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_10_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_13_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_13_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_11 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_16 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_20 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_20 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_22 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_22 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_11 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_16 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_20 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_20 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_22 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_22 的边界，为预测误差留出缓冲空间

  🟢 [低] C6_p_lb_22 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C6_p_lb_22 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_lb_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_lb_16 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_lb_20 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_lb_20 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_lb_22 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_lb_22 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_ub_sign_10 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_ub_sign_10 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_ub_sign_13 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_ub_sign_13 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_ub_sign_23 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_ub_sign_23 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_ub_sign_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_ub_sign_3 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_ub_sign_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_ub_sign_7 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_ub_sign_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_ub_sign_9 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_under_lb_10 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_under_lb_10 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_under_lb_13 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_under_lb_13 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_under_lb_23 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_under_lb_23 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_under_lb_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_under_lb_3 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_under_lb_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_under_lb_7 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_under_lb_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_under_lb_9 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_under_ub_sign_22 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_under_ub_sign_22 的边界，为预测误差留出缓冲空间

  🟢 [低] b_dev_pos_a_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 b_dev_pos_a_16 的边界，为预测误差留出缓冲空间

  🟢 [低] b_dev_pos_a_20 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 b_dev_pos_a_20 的边界，为预测误差留出缓冲空间

  🟢 [低] b_dev_pos_a_23 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 b_dev_pos_a_23 的边界，为预测误差留出缓冲空间

  🟢 [低] b_dev_pos_a_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 b_dev_pos_a_3 的边界，为预测误差留出缓冲空间

  🟢 [低] b_dev_pos_a_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 b_dev_pos_a_7 的边界，为预测误差留出缓冲空间

  🟢 [低] b_dev_pos_a_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 b_dev_pos_a_9 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_b_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_b_7 的边界，为预测误差留出缓冲空间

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

  🟢 [低] c_cap_up_d_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_2 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_23 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_23 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_3 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_4 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_5 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_6 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_7 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_8 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_9 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_a_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_a_7 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_0 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_1 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_c_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_c_7 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_0 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_1 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_0 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_1 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_0 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_1 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_zero_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_zero_7 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_0 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_1 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_23 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_23 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_4 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_8 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_9 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_7_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_7_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_0_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_0_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_1_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_1_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub2_7_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub2_7_0 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_ub_4 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_4 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_ub_7 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_ub_7 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_23 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_23 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_8 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_8 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_9 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_9 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_0 中增加安全裕量，防止预测误差导致约束被忽视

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

  🟢 [低] c_cap_up_c_2 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_2 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_23 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_23 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_3 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_3 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_4 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_4 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_5 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_5 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_7 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_7 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_8 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_8 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_9 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_9 中增加安全裕量，防止预测误差导致约束被忽视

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

  🟢 [低] y_up_a_2 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_2 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_23 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_23 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_3 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_3 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_4 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_4 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_5 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_5 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_8 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_8 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_9 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_9 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_1 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_1 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_1 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_1 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_d_7 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_d_7 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_22_1 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_22_1 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_22_2 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_22_2 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_22_3 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_22_3 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_22_4 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_22_4 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_22_5 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_22_5 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_22_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_22_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_22_7 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_22_7 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_22_8 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_22_8 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_22_9 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_22_9 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_1 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_1 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_0_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_0_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_1_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_1_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_ub1_7_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_ub1_7_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_1 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_1 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_ub2_0_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_ub2_0_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_ub2_1_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_ub2_1_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_b_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_b_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_b_1 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_b_1 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_0 中增加安全裕量，防止预测误差导致约束被忽视

[总体诊断]
  pi_RT 系统性偏差最大（+22.17），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20241219 详细归因报告 (|目标值差异|=129,852.60)
------------------------------------------------------------

[目标值对比]
  预测场景: 330,828.66
  真实场景: 200,976.06
  差异: -129,852.60 (-39.2%)

[约束敏感性排名 (Top 5)]

  [1] C11_monotone_1
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [2] C13a_clear_18_9
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [3] C13b_clear_18_0
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [4] C13b_clear_18_1
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [5] C13b_clear_18_2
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
    最大变化: 47.49, 平均变化: 47.48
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
    最大变化: 1.00, 平均变化: 0.25
    主导约束: 未知 (贡献占比 0.0%)

  delta:
    最大变化: 1.00, 平均变化: 0.05
    主导约束: 未知 (贡献占比 0.0%)

  p_seg:
    最大变化: 21.00, 平均变化: 5.25
    主导约束: 未知 (贡献占比 0.0%)

  p:
    最大变化: 210.00, 平均变化: 52.50
    主导约束: 未知 (贡献占比 0.0%)

  p_rt:
    最大变化: 121.53, 平均变化: 60.73
    主导约束: 未知 (贡献占比 0.0%)

  p_rt_inc:
    最大变化: 121.53, 平均变化: 60.73
    主导约束: 未知 (贡献占比 0.0%)

  Q_over:
    最大变化: 121.53, 平均变化: 66.67
    主导约束: 未知 (贡献占比 0.0%)

  Q_under:
    最大变化: 210.00, 平均变化: 31.60
    主导约束: 未知 (贡献占比 0.0%)

  comp_up_spread:
    最大变化: 235.95, 平均变化: 72.40
    主导约束: 未知 (贡献占比 0.0%)

  comp_dn_spread:
    最大变化: 299.98, 平均变化: 76.47
    主导约束: 未知 (贡献占比 0.0%)

  c_marginal:
    最大变化: 398.40, 平均变化: 179.08
    主导约束: 未知 (贡献占比 0.0%)

  c_cap_up:
    最大变化: 398.40, 平均变化: 179.08
    主导约束: 未知 (贡献占比 0.0%)

  c_floor_dn:
    最大变化: 116.20, 平均变化: 73.25
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_up:
    最大变化: 22026.70, 平均变化: 6889.40
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_dn:
    最大变化: 61264.10, 平均变化: 3442.55
    主导约束: 未知 (贡献占比 0.0%)

  b_dev_pos:
    最大变化: 1.00, 平均变化: 0.38
    主导约束: 未知 (贡献占比 0.0%)

  phi_price:
    最大变化: 398.40, 平均变化: 20.83
    主导约束: 未知 (贡献占比 0.0%)

  y_up:
    最大变化: 1.00, 平均变化: 0.13
    主导约束: 未知 (贡献占比 0.0%)

  y_dn:
    最大变化: 1.00, 平均变化: 0.38
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_up:
    最大变化: 1.00, 平均变化: 0.54
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_dn:
    最大变化: 1.00, 平均变化: 0.46
    主导约束: 未知 (贡献占比 0.0%)

[改进建议]
  展示前 150 / 1071 条建议

  🟢 [低] C11_monotone_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C11_monotone_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C13a_clear_18_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13a_clear_18_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_18_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_18_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_18_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_18_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_18_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_18_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_18_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_18_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_18_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_18_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_18_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_18_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_18_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_18_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_18_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_18_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_18_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_18_8 的边界，为预测误差留出缓冲空间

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

  🟢 [低] C14a_marginal_7_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_7_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_7_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_7_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_7_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_7_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_7_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_7_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_7_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_7_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_7_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_7_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_7_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_7_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_7_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_7_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_7_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_7_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_8_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_8_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_8_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_8_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_8_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_8_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_8_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_8_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_8_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_8_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_8_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_8_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_8_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_8_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_8_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_8_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_8_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_8_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_9_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_9_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_9_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_9_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_9_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_9_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_9_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_9_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_9_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_9_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_9_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_9_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_9_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_9_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_9_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_9_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_9_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_9_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_10_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_10_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_16_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_16_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_17_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_17_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_18_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_18_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_20_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_20_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_23_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_23_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_5_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_5_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_7_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_7_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_8_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_8_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_9_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_9_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_16_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_16_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_16_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_16_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_16_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_16_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_16_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_16_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_16_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_16_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_16_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_16_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_16_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_16_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_16_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_16_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_16_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_16_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_16_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_16_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_17_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_17_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_17_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_17_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_17_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_17_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_17_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_17_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_17_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_17_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_17_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_17_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_17_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_17_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_17_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_17_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_17_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_17_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_17_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_17_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_18_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_18_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_18_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_18_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_18_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_18_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_18_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_18_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_18_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_18_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_18_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_18_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_18_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_18_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_18_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_18_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_18_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_18_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_18_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_18_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_7_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_7_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_7_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_7_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_7_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_7_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_7_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_7_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_7_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_7_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_7_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_7_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_7_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_7_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_7_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_7_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_7_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_7_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_7_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_7_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_8_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_8_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_8_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_8_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_8_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_8_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_8_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_8_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_8_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_8_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_8_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_8_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_8_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_8_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_8_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_8_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_8_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_8_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_8_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_8_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_9_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_9_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_9_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_9_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_9_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_9_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_9_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_9_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_9_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_9_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_9_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_9_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_9_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_9_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_9_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_9_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_9_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_9_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_9_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_9_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_12 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_12 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_15 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_15 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_23 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_23 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_12 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_12 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_15 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_15 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_23 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_23 的边界，为预测误差留出缓冲空间

  🟢 [低] C6_p_ub_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C6_p_ub_16 的边界，为预测误差留出缓冲空间

  🟢 [低] C6_p_ub_17 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C6_p_ub_17 的边界，为预测误差留出缓冲空间

  🟢 [低] C6_p_ub_18 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C6_p_ub_18 的边界，为预测误差留出缓冲空间

  🟢 [低] C6_p_ub_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C6_p_ub_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C6_p_ub_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C6_p_ub_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C6_p_ub_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C6_p_ub_9 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_ub_sign_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_ub_sign_1 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_ub_sign_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_ub_sign_16 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_ub_sign_17 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_ub_sign_17 的边界，为预测误差留出缓冲空间

[总体诊断]
  pi_RT 系统性偏差最大（+6.15），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20241224 详细归因报告 (|目标值差异|=128,457.68)
------------------------------------------------------------

[目标值对比]
  预测场景: 282,053.18
  真实场景: 153,595.50
  差异: -128,457.68 (-45.5%)

[约束敏感性排名 (Top 5)]

  [1] C13a_clear_20_9
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [2] C13b_clear_23_0
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [3] C13b_clear_23_1
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [4] C13b_clear_23_2
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [5] C13b_clear_23_3
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

[决策变化归因]

  u:
    最大变化: 1.00, 平均变化: 0.58
    主导约束: 未知 (贡献占比 0.0%)

  v:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  w:
    最大变化: 1.00, 平均变化: 0.04
    主导约束: 未知 (贡献占比 0.0%)

  c_E:
    最大变化: 79.12, 平均变化: 74.72
    主导约束: 未知 (贡献占比 0.0%)

  x:
    最大变化: 1.00, 平均变化: 0.80
    主导约束: 未知 (贡献占比 0.0%)

  r_up:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  r_dn:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  z:
    最大变化: 1.00, 平均变化: 0.27
    主导约束: 未知 (贡献占比 0.0%)

  delta:
    最大变化: 1.00, 平均变化: 0.04
    主导约束: 未知 (贡献占比 0.0%)

  p_seg:
    最大变化: 21.00, 平均变化: 7.79
    主导约束: 未知 (贡献占比 0.0%)

  p:
    最大变化: 300.00, 平均变化: 130.38
    主导约束: 未知 (贡献占比 0.0%)

  p_rt:
    最大变化: 300.00, 平均变化: 132.82
    主导约束: 未知 (贡献占比 0.0%)

  p_rt_inc:
    最大变化: 210.00, 平均变化: 80.32
    主导约束: 未知 (贡献占比 0.0%)

  Q_over:
    最大变化: 210.00, 平均变化: 28.31
    主导约束: 未知 (贡献占比 0.0%)

  Q_under:
    最大变化: 189.00, 平均变化: 75.09
    主导约束: 未知 (贡献占比 0.0%)

  comp_up_spread:
    最大变化: 290.53, 平均变化: 54.77
    主导约束: 未知 (贡献占比 0.0%)

  comp_dn_spread:
    最大变化: 434.83, 平均变化: 88.83
    主导约束: 未知 (贡献占比 0.0%)

  c_marginal:
    最大变化: 347.49, 平均变化: 111.07
    主导约束: 未知 (贡献占比 0.0%)

  c_cap_up:
    最大变化: 347.49, 平均变化: 111.07
    主导约束: 未知 (贡献占比 0.0%)

  c_floor_dn:
    最大变化: 65.29, 平均变化: 17.58
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_up:
    最大变化: 3334.15, 平均变化: 199.46
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_dn:
    最大变化: 60377.34, 平均变化: 9787.84
    主导约束: 未知 (贡献占比 0.0%)

  b_dev_pos:
    最大变化: 1.00, 平均变化: 0.25
    主导约束: 未知 (贡献占比 0.0%)

  phi_price:
    最大变化: 347.49, 平均变化: 13.71
    主导约束: 未知 (贡献占比 0.0%)

  y_up:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  y_dn:
    最大变化: 1.00, 平均变化: 0.29
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_up:
    最大变化: 1.00, 平均变化: 0.29
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_dn:
    最大变化: 1.00, 平均变化: 0.50
    主导约束: 未知 (贡献占比 0.0%)

[改进建议]
  展示前 150 / 764 条建议

  🟢 [低] C13a_clear_20_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13a_clear_20_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_23_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_23_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_23_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_23_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_23_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_23_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_23_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_23_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_23_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_23_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_23_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_23_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_23_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_23_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_23_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_23_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_23_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_23_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_10_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_10_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_12_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_12_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_13_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_13_0 的边界，为预测误差留出缓冲空间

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

  🟢 [低] C14a_marginal_19_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_19_0 的边界，为预测误差留出缓冲空间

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

  🟢 [低] C14a_marginal_20_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_20_0 的边界，为预测误差留出缓冲空间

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

  🟢 [低] C14a_marginal_23_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_23_0 的边界，为预测误差留出缓冲空间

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

  🟢 [低] C14a_marginal_9_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_9_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_9_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_9_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_9_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_9_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_9_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_9_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_9_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_9_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_9_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_9_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_9_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_9_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_9_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_9_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14b_marginal_unique_10 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14b_marginal_unique_10 的边界，为预测误差留出缓冲空间

  🟢 [低] C14b_marginal_unique_12 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14b_marginal_unique_12 的边界，为预测误差留出缓冲空间

  🟢 [低] C14b_marginal_unique_13 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14b_marginal_unique_13 的边界，为预测误差留出缓冲空间

  🟢 [低] C14b_marginal_unique_20 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14b_marginal_unique_20 的边界，为预测误差留出缓冲空间

  🟢 [低] C14b_marginal_unique_23 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14b_marginal_unique_23 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_10_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_10_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_10_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_10_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_10_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_10_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_10_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_10_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_10_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_10_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_10_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_10_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_10_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_10_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_10_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_10_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_10_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_10_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_10_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_10_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_11_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_11_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_11_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_11_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_11_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_11_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_11_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_11_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_11_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_11_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_11_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_11_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_11_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_11_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_11_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_11_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_11_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_11_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_11_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_11_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_12_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_12_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_12_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_12_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_12_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_12_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_12_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_12_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_12_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_12_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_12_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_12_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_12_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_12_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_12_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_12_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_12_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_12_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_12_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_12_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_13_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_13_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_13_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_13_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_13_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_13_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_13_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_13_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_13_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_13_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_13_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_13_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_13_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_13_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_13_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_13_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_13_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_13_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_14_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_14_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_14_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_14_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_14_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_14_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_14_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_14_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_14_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_14_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_14_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_14_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_14_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_14_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_14_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_14_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_14_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_14_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_14_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_14_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_15_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_15_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_15_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_15_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_15_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_15_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_15_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_15_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_15_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_15_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_15_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_15_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_15_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_15_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_15_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_15_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_15_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_15_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_15_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_15_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_16_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_16_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_16_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_16_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_16_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_16_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_16_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_16_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_16_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_16_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_16_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_16_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_16_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_16_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_16_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_16_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_lb_16_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_lb_16_8 的边界，为预测误差留出缓冲空间

[总体诊断]
  pi_RT 系统性偏差最大（-31.13），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20241223 详细归因报告 (|目标值差异|=118,821.44)
------------------------------------------------------------

[目标值对比]
  预测场景: 2,157,096.74
  真实场景: 2,038,275.30
  差异: -118,821.44 (-5.5%)

[约束敏感性排名 (Top 5)]

  [1] C13a_clear_23_0
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [2] C13b_clear_4_1
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [3] C13b_clear_4_2
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [4] C13b_clear_4_3
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [5] C13b_clear_4_4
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
    最大变化: 76.28, 平均变化: 46.91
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
    最大变化: 1.00, 平均变化: 0.04
    主导约束: 未知 (贡献占比 0.0%)

  delta:
    最大变化: 1.00, 平均变化: 0.01
    主导约束: 未知 (贡献占比 0.0%)

  p_seg:
    最大变化: 21.00, 平均变化: 0.88
    主导约束: 未知 (贡献占比 0.0%)

  p:
    最大变化: 210.00, 平均变化: 8.75
    主导约束: 未知 (贡献占比 0.0%)

  p_rt:
    最大变化: 131.04, 平均变化: 84.46
    主导约束: 未知 (贡献占比 0.0%)

  p_rt_inc:
    最大变化: 131.04, 平均变化: 84.46
    主导约束: 未知 (贡献占比 0.0%)

  Q_over:
    最大变化: 202.22, 平均变化: 30.77
    主导约束: 未知 (贡献占比 0.0%)

  Q_under:
    最大变化: 124.14, 平均变化: 62.44
    主导约束: 未知 (贡献占比 0.0%)

  comp_up_spread:
    最大变化: 231.32, 平均变化: 41.71
    主导约束: 未知 (贡献占比 0.0%)

  comp_dn_spread:
    最大变化: 473.35, 平均变化: 154.38
    主导约束: 未知 (贡献占比 0.0%)

  c_marginal:
    最大变化: 398.40, 平均变化: 62.51
    主导约束: 未知 (贡献占比 0.0%)

  c_cap_up:
    最大变化: 398.40, 平均变化: 49.80
    主导约束: 未知 (贡献占比 0.0%)

  c_floor_dn:
    最大变化: 116.20, 平均变化: 27.24
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_up:
    最大变化: 29710.89, 平均变化: 5502.40
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_dn:
    最大变化: 111623.51, 平均变化: 24169.36
    主导约束: 未知 (贡献占比 0.0%)

  b_dev_pos:
    最大变化: 1.00, 平均变化: 0.08
    主导约束: 未知 (贡献占比 0.0%)

  phi_price:
    最大变化: 398.40, 平均变化: 6.25
    主导约束: 未知 (贡献占比 0.0%)

  y_up:
    最大变化: 1.00, 平均变化: 0.08
    主导约束: 未知 (贡献占比 0.0%)

  y_dn:
    最大变化: 1.00, 平均变化: 0.12
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_up:
    最大变化: 1.00, 平均变化: 0.12
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_dn:
    最大变化: 1.00, 平均变化: 0.12
    主导约束: 未知 (贡献占比 0.0%)

[改进建议]
  展示前 150 / 219 条建议

  🟢 [低] C13a_clear_23_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13a_clear_23_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_4_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_4_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_4_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_4_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_4_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_4_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_4_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_4_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_4_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_4_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_4_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_4_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_4_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_4_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_4_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_4_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_4_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_4_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_11_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_11_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_12_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_12_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_13_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_13_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_11 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_13 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_13 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_15 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_15 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_18 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_18 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_22 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_22 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_11 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_13 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_13 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_15 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_15 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_18 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_18 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_22 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_22 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C6_p_lb_23 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C6_p_lb_23 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_lb_18 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_lb_18 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_lb_22 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_lb_22 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_lb_23 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_lb_23 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_lb_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_lb_6 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_ub_sign_12 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_ub_sign_12 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_under_lb_12 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_under_lb_12 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_under_ub_sign_23 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_under_ub_sign_23 的边界，为预测误差留出缓冲空间

  🟢 [低] b_dev_pos_a_12 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 b_dev_pos_a_12 的边界，为预测误差留出缓冲空间

  🟢 [低] b_dev_pos_a_18 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 b_dev_pos_a_18 的边界，为预测误差留出缓冲空间

  🟢 [低] b_dev_pos_a_22 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 b_dev_pos_a_22 的边界，为预测误差留出缓冲空间

  🟢 [低] b_dev_pos_a_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 b_dev_pos_a_6 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_10 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_10 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_9 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_11 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_12 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_12 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_13 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_13 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_11 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_12 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_12 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_13 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_13 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_11 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_12 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_12 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_13 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_13 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_11 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_12 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_12 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_13 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_13 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_11 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_12 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_12 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_13 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_13 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_11_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_11_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_12_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_12_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_13_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_13_0 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_zero_12 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_12 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_10 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_10 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_9 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_9 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_10 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_10 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_9 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_9 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_23_1 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_23_1 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_23_2 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_23_2 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_23_3 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_23_3 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_23_4 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_23_4 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_23_5 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_23_5 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_23_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_23_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_23_7 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_23_7 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_23_8 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_23_8 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_23_9 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_23_9 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_11 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_11 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_13 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_13 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_11 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_11 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_12 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_12 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_13 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_13 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_12 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_12 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_11 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_11 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_13 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_13 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_11_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_11_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_12_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_12_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_13_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_13_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_13 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_13 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_ub2_11_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_ub2_11_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_ub2_12_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_ub2_12_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_ub2_13_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_ub2_13_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_11 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_11 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_b_11 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_b_11 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_b_12 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_b_12 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_b_13 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_b_13 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_11 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_11 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_12 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_12 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_a_13 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_a_13 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_12 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_12 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] Q_under_ub_sign_12 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 Q_under_ub_sign_12 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_a_11 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_a_11 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_a_12 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_a_12 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_a_13 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_a_13 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C6_p_ub_23 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C6_p_ub_23 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] Q_under_lb_23 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 Q_under_lb_23 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] Q_over_ub_sign_23 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 Q_over_ub_sign_23 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_a_10 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_a_10 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_a_14 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_a_14 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_a_15 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_a_15 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_a_9 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_a_9 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_b_14 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_b_14 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] y_up_b_15 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 y_up_b_15 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C15_p_ub_u_23_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C15_p_ub_u_23_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C15_p_ub_u_23_1 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C15_p_ub_u_23_1 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C15_p_ub_u_23_2 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C15_p_ub_u_23_2 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C15_p_ub_u_23_3 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C15_p_ub_u_23_3 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C15_p_ub_u_23_4 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C15_p_ub_u_23_4 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C15_p_ub_u_23_5 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C15_p_ub_u_23_5 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C15_p_ub_u_23_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C15_p_ub_u_23_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C15_p_ub_u_23_7 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C15_p_ub_u_23_7 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C15_p_ub_u_23_8 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C15_p_ub_u_23_8 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C15_p_ub_u_23_9 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C15_p_ub_u_23_9 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C14a_marginal_11_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C14a_marginal_11_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C14a_marginal_12_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C14a_marginal_12_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C14a_marginal_13_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C14a_marginal_13_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C14a_marginal_23_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C14a_marginal_23_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C14a_marginal_23_1 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C14a_marginal_23_1 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C14a_marginal_23_2 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C14a_marginal_23_2 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C14a_marginal_23_3 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C14a_marginal_23_3 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C14a_marginal_23_4 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C14a_marginal_23_4 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C14a_marginal_23_5 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C14a_marginal_23_5 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C14a_marginal_23_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C14a_marginal_23_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C14a_marginal_23_7 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C14a_marginal_23_7 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C14a_marginal_23_8 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C14a_marginal_23_8 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C14a_marginal_23_9 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C14a_marginal_23_9 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C14b_marginal_unique_11 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C14b_marginal_unique_11 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C14b_marginal_unique_12 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C14b_marginal_unique_12 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C14b_marginal_unique_13 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C14b_marginal_unique_13 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C10_ramp_down_23 (敏感性=0.300)

  🟢 [低] C13a_clear_23_1 (敏感性=0.300)

  🟢 [低] C13a_clear_23_2 (敏感性=0.300)

  🟢 [低] C13a_clear_23_3 (敏感性=0.300)

  🟢 [低] C13a_clear_23_4 (敏感性=0.300)

  🟢 [低] C13a_clear_23_5 (敏感性=0.300)

  🟢 [低] C13a_clear_23_6 (敏感性=0.300)

  🟢 [低] C13a_clear_23_7 (敏感性=0.300)

  🟢 [低] C13a_clear_23_8 (敏感性=0.300)

  🟢 [低] C13a_clear_23_9 (敏感性=0.300)

  🟢 [低] C13b_clear_16_1 (敏感性=0.300)

  🟢 [低] C13b_clear_16_2 (敏感性=0.300)

  🟢 [低] C13b_clear_16_3 (敏感性=0.300)

  🟢 [低] C13b_clear_16_4 (敏感性=0.300)

  🟢 [低] C13b_clear_16_5 (敏感性=0.300)

  🟢 [低] C13b_clear_16_6 (敏感性=0.300)

  🟢 [低] C13b_clear_16_7 (敏感性=0.300)

[总体诊断]
  pi_RT 系统性偏差最大（-30.99），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20241212 详细归因报告 (|目标值差异|=94,420.40)
------------------------------------------------------------

[目标值对比]
  预测场景: 313,407.27
  真实场景: 218,986.87
  差异: -94,420.40 (-30.1%)

[约束敏感性排名 (Top 5)]

  [1] C13b_clear_9_0
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [2] C13b_clear_9_1
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [3] C13b_clear_9_2
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [4] C13b_clear_9_3
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [5] C13b_clear_9_4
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
    最大变化: 3.71, 平均变化: 3.71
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
    最大变化: 1.00, 平均变化: 0.04
    主导约束: 未知 (贡献占比 0.0%)

  delta:
    最大变化: 1.00, 平均变化: 0.03
    主导约束: 未知 (贡献占比 0.0%)

  p_seg:
    最大变化: 21.00, 平均变化: 1.14
    主导约束: 未知 (贡献占比 0.0%)

  p:
    最大变化: 210.00, 平均变化: 11.38
    主导约束: 未知 (贡献占比 0.0%)

  p_rt:
    最大变化: 141.43, 平均变化: 75.04
    主导约束: 未知 (贡献占比 0.0%)

  p_rt_inc:
    最大变化: 141.43, 平均变化: 75.04
    主导约束: 未知 (贡献占比 0.0%)

  Q_over:
    最大变化: 210.00, 平均变化: 69.47
    主导约束: 未知 (贡献占比 0.0%)

  Q_under:
    最大变化: 141.43, 平均变化: 16.94
    主导约束: 未知 (贡献占比 0.0%)

  comp_up_spread:
    最大变化: 264.49, 平均变化: 77.34
    主导约束: 未知 (贡献占比 0.0%)

  comp_dn_spread:
    最大变化: 308.85, 平均变化: 91.49
    主导约束: 未知 (贡献占比 0.0%)

  c_marginal:
    最大变化: 395.51, 平均变化: 132.61
    主导约束: 未知 (贡献占比 0.0%)

  c_cap_up:
    最大变化: 395.51, 平均变化: 132.61
    主导约束: 未知 (贡献占比 0.0%)

  c_floor_dn:
    最大变化: 113.31, 平均变化: 38.54
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_up:
    最大变化: 62521.25, 平均变化: 9018.13
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_dn:
    最大变化: 40396.99, 平均变化: 3189.68
    主导约束: 未知 (贡献占比 0.0%)

  b_dev_pos:
    最大变化: 1.00, 平均变化: 0.25
    主导约束: 未知 (贡献占比 0.0%)

  phi_price:
    最大变化: 395.51, 平均变化: 13.26
    主导约束: 未知 (贡献占比 0.0%)

  y_up:
    最大变化: 0.00, 平均变化: 0.00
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
  展示前 150 / 303 条建议

  🟢 [低] C13b_clear_9_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_9_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_9_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_9_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_9_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_9_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_9_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_9_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_9_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_9_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_9_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_9_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_9_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_9_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_9_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_9_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_9_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_9_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_9_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_9_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_10_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_10_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_11_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_11_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C14b_marginal_unique_10 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14b_marginal_unique_10 的边界，为预测误差留出缓冲空间

  🟢 [低] C14b_marginal_unique_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14b_marginal_unique_11 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_0_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_0_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_13_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_13_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_14_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_14_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_16_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_16_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_1_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_1_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_2_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_2_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_3_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_3_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_4_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_4_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_0_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_0_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_10_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_10_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_13_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_13_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_15 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_15 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_17 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_17 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_15 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_15 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_17 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_17 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C6_p_lb_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C6_p_lb_7 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_lb_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_lb_7 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_ub_sign_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_ub_sign_0 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_ub_sign_10 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_ub_sign_10 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_ub_sign_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_ub_sign_11 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_ub_sign_13 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_ub_sign_13 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_ub_sign_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_ub_sign_5 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_under_lb_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_under_lb_0 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_under_lb_10 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_under_lb_10 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_under_lb_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_under_lb_11 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_under_lb_13 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_under_lb_13 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_under_lb_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_under_lb_5 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_under_ub_sign_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_under_ub_sign_7 的边界，为预测误差留出缓冲空间

  🟢 [低] b_dev_pos_a_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 b_dev_pos_a_11 的边界，为预测误差留出缓冲空间

  🟢 [低] b_dev_pos_a_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 b_dev_pos_a_5 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_a_10 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_a_10 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_a_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_a_11 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_1 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_14 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_14 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_16 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_2 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_3 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_4 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_c_10 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_c_10 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_c_11 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_c_11 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_1 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_14 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_14 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_16 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_2 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_3 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_4 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_1 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_14 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_14 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_16 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_18 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_18 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_2 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_3 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_4 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_7 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_1 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_14 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_14 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_16 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_18 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_18 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_2 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_3 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_4 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_zero_10 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_zero_10 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_lb_10 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_lb_10 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_ub_10 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_ub_10 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_1 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_14 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_14 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_16 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_18 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_18 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_2 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_3 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_4 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_10_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_10_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_11_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_11_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_14_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_14_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_16_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_16_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_1_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_1_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_2_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_2_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_3_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_3_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_4_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_4_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub2_10_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub2_10_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub2_11_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub2_11_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_7_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_7_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_7_1 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_7_1 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_7_2 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_7_2 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_7_3 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_7_3 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_7_4 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_7_4 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_7_5 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_7_5 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_7_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_7_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_7_7 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_7_7 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_7_8 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_7_8 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_7_9 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_7_9 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_18 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_18 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_18 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_18 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_d_10 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_d_10 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_d_11 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_d_11 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_2 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_2 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_14 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_14 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_16 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_16 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_ub_10 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_ub_10 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_zero_10 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_zero_10 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_4 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_4 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_3 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_3 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_1 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_1 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_1 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_1 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_14 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_14 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_16 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_16 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_2 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_2 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_3 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_3 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_4 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_4 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_2 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_2 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_14 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_14 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_16 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_16 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_4 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_4 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_14_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_14_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_16_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_16_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_1_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_1_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_2_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_2_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_3_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_3_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_lb_4_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_lb_4_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_ub1_10_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_ub1_10_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_ub1_11_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_ub1_11_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_3 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_3 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_1 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_1 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_1 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_1 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_3 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_3 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_4 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_4 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_16 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_16 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_14 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_14 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_lb_2 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_lb_2 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] phi_price_ub2_14_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 phi_price_ub2_14_0 中增加安全裕量，防止预测误差导致约束被忽视

[总体诊断]
  p_RT_hat 系统性偏差最大（+4.95），是约束敏感性的主要触发因素

[其余时段 Top 150 约束归因汇总]
  汇总自 8 个其余时段；按平均敏感性展示前 150 / 3523 个约束。

  [1] phi_price_ub1_10_0
    平均敏感性: 0.360 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=1.000, 松弛最大比=707998125.375, 松弛平均比=707998125.375
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [2] phi_price_lb_10_0
    平均敏感性: 0.360 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=1.000, 松弛最大比=413100000.625, 松弛平均比=413100000.625
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [3] phi_price_ub2_10_0
    平均敏感性: 0.360 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=1.000, 松弛最大比=149400000.625, 松弛平均比=149400000.625
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [4] C15_p_ub_clear_10_0
    平均敏感性: 0.360 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=1.000, 松弛最大比=13125000.375, 松弛平均比=13125000.375
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [5] c_cap_up_b_10
    平均敏感性: 0.338 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.875, 松弛最大比=149399994.914, 松弛平均比=149399994.914
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [6] comp_up_spread_zero_10
    平均敏感性: 0.315 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.875, 松弛最大比=667665937.877, 松弛平均比=667665937.877
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [7] y_up_a_10
    平均敏感性: 0.315 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=149400001.330, 松弛平均比=149400001.330
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [8] comp_up_spread_ub_10
    平均敏感性: 0.315 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.875, 松弛最大比=592295313.000, 松弛平均比=592295313.000
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [9] comp_up_spread_lb_10
    平均敏感性: 0.315 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.875, 松弛最大比=7704687.873, 松弛平均比=7704687.873
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [10] C14a_marginal_10_0
    平均敏感性: 0.315 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.875, 松弛最大比=375000.500, 松弛平均比=375000.500
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [11] C14b_marginal_unique_10
    平均敏感性: 0.315 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.875, 松弛最大比=375000.500, 松弛平均比=375000.500
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [12] c_floor_dn_b_10
    平均敏感性: 0.307 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.750, 松弛最大比=43938125.651, 松弛平均比=43938125.651
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [13] c_floor_dn_a_10
    平均敏感性: 0.302 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.750, 松弛最大比=105825000.481, 松弛平均比=105825000.481
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [14] y_up_a_1
    平均敏感性: 0.300 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=449800001.004, 松弛平均比=449800001.004
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [15] c_floor_dn_c_10
    平均敏感性: 0.277 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.750, 松弛最大比=494175000.398, 松弛平均比=494175000.398
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [16] Q_over_ub_sign_9
    平均敏感性: 0.277 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.750, 松弛最大比=131915046.612, 松弛平均比=131915046.612
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [17] c_floor_dn_d_10
    平均敏感性: 0.272 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.750, 松弛最大比=556061875.381, 松弛平均比=556061875.381
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [18] comp_up_spread_lb_13
    平均敏感性: 0.272 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=2789063.022, 松弛平均比=2789063.022
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [19] phi_price_ub1_14_0
    平均敏感性: 0.270 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.750, 松弛最大比=707998125.125, 松弛平均比=707998125.125
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [20] phi_price_lb_14_0
    平均敏感性: 0.270 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.750, 松弛最大比=137700000.625, 松弛平均比=137700000.625
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [21] phi_price_ub2_14_0
    平均敏感性: 0.270 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.750, 松弛最大比=49800000.625, 松弛平均比=49800000.625
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [22] Q_under_ub_sign_9
    平均敏感性: 0.270 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.750, 松弛最大比=75000000.500, 松弛平均比=75000000.500
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [23] C15_p_ub_clear_14_0
    平均敏感性: 0.270 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.750, 松弛最大比=13125000.125, 松弛平均比=13125000.125
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [24] C15_p_ub_clear_12_0
    平均敏感性: 0.270 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.750, 松弛最大比=10500000.250, 松弛平均比=10500000.250
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [25] b_dev_pos_a_4
    平均敏感性: 0.266 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.375, 松弛最大比=54290878.432, 松弛平均比=54290878.432
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [26] Q_over_ub_sign_4
    平均敏感性: 0.264 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=107242859.110, 松弛平均比=107242859.110
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [27] c_cap_up_b_12
    平均敏感性: 0.262 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=49799997.927, 松弛平均比=49799997.927
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [28] c_floor_dn_a_12
    平均敏感性: 0.262 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=35275002.902, 松弛平均比=35275002.902
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [29] w_comp_up_link_10
    平均敏感性: 0.261 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=11.738, 松弛平均比=11.738
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [30] b_dev_pos_a_5
    平均敏感性: 0.259 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=79246100.643, 松弛平均比=79246100.643
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [31] y_dn_b_10
    平均敏感性: 0.259 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=4.518, 松弛平均比=4.518
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [32] C11_monotone_0
    平均敏感性: 0.255 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=26283480.429, 松弛平均比=26283480.429
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [33] C17b_p_rt_inc_ub2_1
    平均敏感性: 0.254 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.375, 松弛最大比=27309776.526, 松弛平均比=27309776.526
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [34] C17b_p_rt_ub_u_1
    平均敏感性: 0.254 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.375, 松弛最大比=27309776.526, 松弛平均比=27309776.526
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [35] phi_price_ub2_1_0
    平均敏感性: 0.254 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=80101875.472, 松弛平均比=80101875.472
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [36] b_dev_pos_a_18
    平均敏感性: 0.254 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=122541661.989, 松弛平均比=122541661.989
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [37] Q_under_ub_sign_20
    平均敏感性: 0.254 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=37500000.655, 松弛平均比=37500000.655
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [38] c_cap_up_b_14
    平均敏感性: 0.248 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=49799997.744, 松弛平均比=49799997.744
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [39] c_cap_up_b_11
    平均敏感性: 0.248 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=49800000.575, 松弛平均比=49800000.575
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [40] c_cap_up_b_13
    平均敏感性: 0.248 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=49800000.575, 松弛平均比=49800000.575
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [41] b_dev_pos_b_9
    平均敏感性: 0.246 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=75000000.683, 松弛平均比=75000000.683
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [42] w_comp_up_link_13
    平均敏感性: 0.241 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=15.316, 松弛平均比=15.316
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [43] comp_dn_spread_lb_5
    平均敏感性: 0.241 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.125, 松弛最大比=9800002.341, 松弛平均比=9800002.341
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [44] comp_up_spread_lb_14
    平均敏感性: 0.241 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=2849063.037, 松弛平均比=2849063.037
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [45] comp_dn_spread_lb_19
    平均敏感性: 0.241 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=2644375.427, 松弛平均比=2644375.427
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [46] Q_under_ub_sign_4
    平均敏感性: 0.240 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=37500000.552, 松弛平均比=37500000.552
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [47] y_up_a_12
    平均敏感性: 0.240 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.250, 松弛最大比=49800002.161, 松弛平均比=49800002.161
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [48] comp_up_spread_lb_11
    平均敏感性: 0.238 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=4958125.325, 松弛平均比=4958125.325
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [49] comp_up_spread_ub_13
    平均敏感性: 0.238 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=197210938.044, 松弛平均比=197210938.044
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [50] b_dev_pos_a_19
    平均敏感性: 0.238 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=84759135.537, 松弛平均比=84759135.537
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [51] Q_under_lb_4
    平均敏感性: 0.238 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=42757141.312, 松弛平均比=42757141.312
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [52] y_dn_a_10
    平均敏感性: 0.237 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=2.012, 松弛平均比=2.012
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [53] comp_up_spread_lb_9
    平均敏感性: 0.236 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=69.386, 松弛平均比=69.386
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [54] w_comp_dn_link_5
    平均敏感性: 0.235 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=3.028, 松弛平均比=3.028
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [55] b_dev_pos_a_16
    平均敏感性: 0.235 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=64845201.137, 松弛平均比=64845201.137
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [56] b_dev_pos_b_2
    平均敏感性: 0.233 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.375, 松弛最大比=34145948.555, 松弛平均比=34145948.555
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [57] comp_up_spread_zero_11
    平均敏感性: 0.232 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=513764852.644, 松弛平均比=513764852.644
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [58] b_dev_pos_b_20
    平均敏感性: 0.231 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.375, 松弛最大比=37500000.606, 松弛平均比=37500000.606
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [59] c_floor_dn_c_12
    平均敏感性: 0.231 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=164725000.521, 松弛平均比=164725000.521
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [60] phi_price_ub1_12_0
    平均敏感性: 0.230 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=412736875.267, 松弛平均比=412736875.267
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [61] phi_price_lb_1_0
    平均敏感性: 0.230 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=294898125.392, 松弛平均比=294898125.392
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [62] b_dev_pos_a_22
    平均敏感性: 0.230 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=50481024.140, 松弛平均比=50481024.140
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [63] y_up_a_4
    平均敏感性: 0.226 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=400000000.655, 松弛平均比=400000000.655
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [64] comp_up_spread_ub_11
    平均敏感性: 0.226 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=395041650.977, 松弛平均比=395041650.977
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [65] comp_up_spread_zero_13
    平均敏感性: 0.226 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=679251724.064, 松弛平均比=679251724.064
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [66] y_up_a_14
    平均敏感性: 0.225 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.250, 松弛最大比=49800001.978, 松弛平均比=49800001.978
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [67] c_cap_up_b_1
    平均敏感性: 0.225 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=49800000.500, 松弛平均比=49800000.500
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [68] c_floor_dn_d_12
    平均敏感性: 0.225 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=741536875.125, 松弛平均比=741536875.125
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [69] c_floor_dn_d_1
    平均敏感性: 0.225 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=741900000.125, 松弛平均比=741900000.125
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [70] phi_price_ub1_1_0
    平均敏感性: 0.225 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=413099997.175, 松弛平均比=413099997.175
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [71] phi_price_lb_12_0
    平均敏感性: 0.225 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=295261250.375, 松弛平均比=295261250.375
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [72] c_floor_dn_c_1
    平均敏感性: 0.225 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=164725000.500, 松弛平均比=164725000.500
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [73] Q_over_ub_sign_13
    平均敏感性: 0.225 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=120964846.612, 松弛平均比=120964846.612
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [74] c_floor_dn_b_1
    平均敏感性: 0.225 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=58099997.648, 松弛平均比=58099997.648
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [75] c_floor_dn_b_12
    平均敏感性: 0.225 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=58463124.299, 松弛平均比=58463124.299
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [76] phi_price_ub2_12_0
    平均敏感性: 0.225 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=79738750.375, 松弛平均比=79738750.375
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [77] Q_under_ub_sign_13
    平均敏感性: 0.225 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=37500000.500, 松弛平均比=37500000.500
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [78] C15_p_ub_clear_13_0
    平均敏感性: 0.225 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=10500000.125, 松弛平均比=10500000.125
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [79] c_floor_dn_a_1
    平均敏感性: 0.225 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=35275000.500, 松弛平均比=35275000.500
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [80] C15_p_ub_clear_1_0
    平均敏感性: 0.225 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=7875000.207, 松弛平均比=7875000.207
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [81] C14a_marginal_12_0
    平均敏感性: 0.225 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=250000.375, 松弛平均比=250000.375
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [82] C14b_marginal_unique_12
    平均敏感性: 0.225 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.625, 松弛最大比=250000.375, 松弛平均比=250000.375
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [83] Q_over_ub_sign_2
    平均敏感性: 0.224 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.375, 松弛最大比=51111011.021, 松弛平均比=51111011.021
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [84] w_comp_dn_link_19
    平均敏感性: 0.223 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=2.417, 松弛平均比=2.417
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [85] b_dev_pos_a_20
    平均敏感性: 0.223 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=97856687.044, 松弛平均比=97856687.044
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [86] C13b_clear_3_1
    平均敏感性: 0.220 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.125, 松弛最大比=3.186, 松弛平均比=3.186
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [87] C13b_clear_3_2
    平均敏感性: 0.220 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.125, 松弛最大比=3.186, 松弛平均比=3.186
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [88] C13b_clear_3_3
    平均敏感性: 0.220 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.125, 松弛最大比=3.186, 松弛平均比=3.186
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [89] y_dn_a_12
    平均敏感性: 0.218 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=7.186, 松弛平均比=7.186
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [90] c_cap_up_c_13
    平均敏感性: 0.217 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=599636884.286, 松弛平均比=599636884.286
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [91] b_dev_pos_a_13
    平均敏感性: 0.217 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=92375518.060, 松弛平均比=92375518.060
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [92] c_floor_dn_b_14
    平均敏感性: 0.217 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=43938125.401, 松弛平均比=43938125.401
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [93] w_comp_up_link_14
    平均敏感性: 0.217 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=4.579, 松弛平均比=4.579
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [94] b_dev_pos_a_21
    平均敏感性: 0.215 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=87253989.188, 松弛平均比=87253989.188
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [95] w_comp_up_link_11
    平均敏感性: 0.215 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=20.409, 松弛平均比=20.409
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [96] Q_over_ub_sign_5
    平均敏感性: 0.214 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.375, 松弛最大比=63420256.342, 松弛平均比=63420256.342
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [97] b_dev_pos_b_4
    平均敏感性: 0.214 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.125, 松弛最大比=37500000.578, 松弛平均比=37500000.578
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [98] comp_up_spread_lb_12
    平均敏感性: 0.214 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=5140937.863, 松弛平均比=5140937.863
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [99] b_dev_pos_a_23
    平均敏感性: 0.214 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.375, 松弛最大比=60804617.084, 松弛平均比=60804617.084
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [100] comp_up_spread_cap_10
    平均敏感性: 0.213 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=1.514, 松弛平均比=1.514
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [101] b_dev_pos_a_9
    平均敏感性: 0.213 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=75000000.359, 松弛平均比=75000000.359
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [102] c_floor_dn_a_11
    平均敏感性: 0.212 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=35275000.481, 松弛平均比=35275000.481
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [103] c_floor_dn_a_13
    平均敏感性: 0.212 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=35275000.481, 松弛平均比=35275000.481
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [104] c_floor_dn_a_14
    平均敏感性: 0.212 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=35275000.481, 松弛平均比=35275000.481
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [105] comp_dn_spread_lb_18
    平均敏感性: 0.212 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=902812.878, 松弛平均比=902812.878
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [106] comp_dn_spread_lb_23
    平均敏感性: 0.209 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.250, 松弛最大比=1412813.711, 松弛平均比=1412813.711
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [107] comp_up_spread_lb_0
    平均敏感性: 0.209 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=79.929, 松弛平均比=79.929
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [108] b_dev_pos_b_22
    平均敏感性: 0.208 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=101770783.597, 松弛平均比=101770783.597
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [109] y_up_a_11
    平均敏感性: 0.208 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.125, 松弛最大比=18.289, 松弛平均比=18.289
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [110] y_up_a_13
    平均敏感性: 0.208 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.125, 松弛最大比=18.289, 松弛平均比=18.289
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [111] C13b_clear_1_1
    平均敏感性: 0.208 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.125, 松弛最大比=3.123, 松弛平均比=3.123
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [112] C13b_clear_1_2
    平均敏感性: 0.208 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.125, 松弛最大比=3.123, 松弛平均比=3.123
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [113] C13b_clear_1_3
    平均敏感性: 0.208 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.125, 松弛最大比=3.123, 松弛平均比=3.123
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [114] comp_up_spread_lb_15
    平均敏感性: 0.208 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.375, 松弛最大比=9135625.493, 松弛平均比=9135625.493
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [115] Q_under_lb_2
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=35562906.218, 松弛平均比=35562906.218
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [116] b_dev_pos_a_17
    平均敏感性: 0.205 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=50796053.816, 松弛平均比=50796053.816
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [117] C13b_clear_2_1
    平均敏感性: 0.205 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=3.119, 松弛平均比=3.119
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [118] C13b_clear_2_2
    平均敏感性: 0.205 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=3.119, 松弛平均比=3.119
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [119] C13b_clear_2_3
    平均敏感性: 0.205 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=3.119, 松弛平均比=3.119
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [120] c_cap_up_d_1
    平均敏感性: 0.205 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=0.584, 松弛平均比=0.584
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [121] y_up_b_1
    平均敏感性: 0.205 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=0.584, 松弛平均比=0.584
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [122] w_comp_dn_link_18
    平均敏感性: 0.204 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=5.398, 松弛平均比=5.398
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [123] Q_over_ub_sign_22
    平均敏感性: 0.203 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=37500000.451, 松弛平均比=37500000.451
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [124] comp_dn_spread_zero_18
    平均敏感性: 0.203 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=578579687.701, 松弛平均比=578579687.701
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [125] w_comp_dn_link_23
    平均敏感性: 0.203 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=2.199, 松弛平均比=2.199
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [126] c_cap_up_b_9
    平均敏感性: 0.203 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=0.575, 松弛平均比=0.575
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [127] y_up_a_0
    平均敏感性: 0.202 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.250, 松弛最大比=200000017.472, 松弛平均比=200000017.472
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [128] comp_up_spread_lb_7
    平均敏感性: 0.200 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.375, 松弛最大比=0.596, 松弛平均比=0.596
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [129] c_cap_up_d_11
    平均敏感性: 0.200 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=150200000.441, 松弛平均比=150200000.441
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [130] c_cap_up_d_13
    平均敏感性: 0.200 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=150200000.441, 松弛平均比=150200000.441
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [131] b_dev_pos_b_19
    平均敏感性: 0.199 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.375, 松弛最大比=37500000.497, 松弛平均比=37500000.497
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [132] comp_dn_spread_lb_12
    平均敏感性: 0.197 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.125, 松弛最大比=16619687.639, 松弛平均比=16619687.639
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [133] comp_dn_spread_lb_8
    平均敏感性: 0.197 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.375, 松弛最大比=43104374.709, 松弛平均比=43104374.709
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [134] b_dev_pos_a_6
    平均敏感性: 0.195 | 最大敏感性: 0.359 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.125, 松弛最大比=0.757, 松弛平均比=0.757
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [135] comp_dn_spread_ub_19
    平均敏感性: 0.194 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=197355625.422, 松弛平均比=197355625.422
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [136] w_comp_up_link_12
    平均敏感性: 0.194 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=1.717, 松弛平均比=1.717
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [137] C13a_clear_11_1
    平均敏感性: 0.193 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.125, 松弛最大比=40632501.139, 松弛平均比=40632501.139
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [138] C13a_clear_11_2
    平均敏感性: 0.193 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.125, 松弛最大比=40632501.139, 松弛平均比=40632501.139
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [139] C13a_clear_11_3
    平均敏感性: 0.193 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.125, 松弛最大比=40632501.139, 松弛平均比=40632501.139
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [140] c_cap_up_d_4
    平均敏感性: 0.193 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=200000000.419, 松弛平均比=200000000.419
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [141] y_up_b_4
    平均敏感性: 0.193 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=199999989.050, 松弛平均比=199999989.050
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [142] b_dev_pos_b_5
    平均敏感性: 0.193 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.250, 松弛最大比=37500000.468, 松弛平均比=37500000.468
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [143] Q_under_ub_sign_22
    平均敏感性: 0.193 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=101770783.546, 松弛平均比=101770783.546
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [144] comp_dn_spread_zero_19
    平均敏感性: 0.193 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=574154060.471, 松弛平均比=574154060.471
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [145] c_cap_up_d_0
    平均敏感性: 0.192 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.500, 松弛最大比=0.541, 松弛平均比=0.541
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [146] y_up_b_11
    平均敏感性: 0.192 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.375, 松弛最大比=150199991.903, 松弛平均比=150199991.903
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [147] y_up_b_13
    平均敏感性: 0.192 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.375, 松弛最大比=150199991.903, 松弛平均比=150199991.903
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [148] comp_up_spread_lb_19
    平均敏感性: 0.191 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.375, 松弛最大比=121204681.700, 松弛平均比=121204681.700
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [149] C13b_clear_0_1
    平均敏感性: 0.191 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=2.744, 松弛平均比=2.744
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

  [150] C13b_clear_0_2
    平均敏感性: 0.191 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 8 | 平均 |目标值差异|: 35,590.23
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=2.744, 松弛平均比=2.744
    优先级计数: 高=0, 中=0, 低=8
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20241215', '20241213', '20241220', '20241218', '20241222']

============================================================
