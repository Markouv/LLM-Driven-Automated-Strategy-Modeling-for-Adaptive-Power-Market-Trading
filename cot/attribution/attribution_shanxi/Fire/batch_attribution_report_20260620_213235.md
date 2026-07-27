
============================================================
批量归因分析报告
============================================================

[各时段目标值汇总] (13 个时段)
  20240906: 目标值差异=-255,712.62, 最敏感约束=C11_monotone_1, 最差预测=pi_RT
  20240907: 目标值差异=-185,706.81, 最敏感约束=C11_monotone_0, 最差预测=pi_RT
  20240908: 目标值差异=-134,507.98, 最敏感约束=C11_monotone_1, 最差预测=pi_RT
  20240909: 目标值差异=-127,039.13, 最敏感约束=C13a_clear_15_9, 最差预测=pi_RT
  20240910: 目标值差异=-35,574.87, 最敏感约束=C17b_p_rt_inc_ub2_20, 最差预测=pi_RT
  20240911: 目标值差异=-271,533.21, 最敏感约束=C13b_clear_15_0, 最差预测=pi_RT
  20240912: 目标值差异=-160,945.06, 最敏感约束=C13a_clear_23_9, 最差预测=pi_RT
  20240913: 目标值差异=-138,866.46, 最敏感约束=C13b_clear_11_5, 最差预测=pi_RT
  20240914: 目标值差异=-375,133.65, 最敏感约束=C11_monotone_3, 最差预测=pi_RT
  20240915: 目标值差异=-132,013.09, 最敏感约束=C15_p_ub_clear_10_0, 最差预测=pi_RT
  20240916: 目标值差异=-4,755.01, 最敏感约束=C14a_marginal_21_0, 最差预测=pi_RT
  20240917: 目标值差异=-66,212.01, 最敏感约束=C11_monotone_3, 最差预测=pi_RT
  20240918: 目标值差异=+29,006.57, 最敏感约束=C11_monotone_0, 最差预测=pi_RT

[跨时段优化模型归因]

============================================================
批量归因汇总
============================================================

[跨时段高频敏感约束] (13 个时段)

[目标值差异统计]
  均值: -142999.49
  标准差: 112492.96
  最大值: +29006.57
  最小值: -375133.65

[批量预测偏差汇总]
  pi_RT: 平均MAE=146.68, 平均RMSE=174.68, 平均MBE=-18.47, 正态比例=0.77, 厚尾比例=0.08, 最差等级=失效
  p_RT_hat: 平均MAE=54.90, 平均RMSE=64.80, 平均MBE=+2.25, 正态比例=0.92, 厚尾比例=0.00, 最差等级=失效
  pi_DA: 平均MAE=2.58, 平均RMSE=3.10, 平均MBE=-0.84, 正态比例=0.92, 厚尾比例=0.38, 最差等级=降级

[全时段汇总预测-真实统计分析]

[预测误差统计]
  p_RT_hat: MAE=54.90, 偏差=+2.25, MAPE=29.9%
  pi_DA: MAE=2.58, 偏差=-0.84, MAPE=0.8%
  pi_RT: MAE=146.68, 偏差=-18.47, MAPE=44.6%

[预测-真实偏差统计分析]
  分析特征数: 3
  RMSE 最差特征: pi_RT (RMSE=175.95)
  非正态特征: ['p_RT_hat', 'pi_RT']
  不可靠特征: ['p_RT_hat', 'pi_RT']
  展示前 3 / 3 个特征偏差报告

  [特征] pi_RT
    精度: MAE=146.68, RMSE=175.95, MAPE=44.60%, MBE=-18.47, R2=-1.155
    分布: 标准差=174.98, 偏度=+0.46, 峰度=-0.37, Shapiro-Wilk检验 p=0.0000, 正态=False
    分位数: P5=-259.21, P50=-43.45, P95=278.00, 厚尾=False (极端比例=2.88%)
    时序: 序列相关=False, 趋势=退化 (+2.00)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=44.60%, 方向准确率=59.29%
    可用性: 失效 | 预测完全失效，套利逻辑不可用 | 建议: 立即切换至规则驱动策略，删除目标函数套利项

  [特征] p_RT_hat
    精度: MAE=54.90, RMSE=65.04, MAPE=29.93%, MBE=+2.25, R2=-12.822
    分布: 标准差=65.01, 偏度=+0.05, 峰度=-0.94, Shapiro-Wilk检验 p=0.0001, 正态=False
    分位数: P5=-94.62, P50=1.93, P95=109.33, 厚尾=False (极端比例=1.28%)
    时序: 序列相关=False, 趋势=稳定 (-1.52)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=29.93%, 方向准确率=56.09%
    可用性: 失效 | 预测失效，约束阈值无法可靠构建 | 建议: 切换至鲁棒约束或区间约束

  [特征] pi_DA
    精度: MAE=2.58, RMSE=3.15, MAPE=0.83%, MBE=-0.84, R2=0.997
    分布: 标准差=3.03, 偏度=+0.11, 峰度=-0.35, Shapiro-Wilk检验 p=0.1069, 正态=True
    分位数: P5=-5.84, P50=-0.91, P95=4.16, 厚尾=False (极端比例=4.17%)
    时序: 序列相关=False, 趋势=稳定 (-0.02)
    条件精度: 高波动MAPE=0.00%, 平稳MAPE=0.83%, 方向准确率=98.40%
    可用性: 降级 | 存在轻微系统性偏差，需修正后使用 | 建议: 对MBE进行偏差修正，引入5%安全裕量

[批量汇总明细行]

  时段: 20240906
    objective_pred: 377902
    objective_true: 122189
    objective_diff: -255713
    objective_diff_pct: -67.67
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_monotone_1
    top_sensitivity_score: 0.36
    total_binding_change: 1090
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 177.43
    overall_diagnosis: pi_RT 系统性偏差最大（-70.60），是约束敏感性的主要触发因素
    top1_constraint: C11_monotone_1
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13a_clear_13_0
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13b_clear_11_1
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20240907
    objective_pred: 467738
    objective_true: 282031
    objective_diff: -185707
    objective_diff_pct: -39.7
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_monotone_0
    top_sensitivity_score: 0.36
    total_binding_change: 699
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 154.75
    overall_diagnosis: pi_RT 系统性偏差最大（-25.77），是约束敏感性的主要触发因素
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

  时段: 20240908
    objective_pred: 233498
    objective_true: 98990.1
    objective_diff: -134508
    objective_diff_pct: -57.61
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_monotone_1
    top_sensitivity_score: 0.36
    total_binding_change: 170
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 131.09
    overall_diagnosis: p_RT_hat 系统性偏差最大（+6.18），是约束敏感性的主要触发因素
    top1_constraint: C11_monotone_1
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_p_ub_clear_11_0
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_p_ub_clear_12_0
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20240909
    objective_pred: 302300
    objective_true: 175261
    objective_diff: -127039
    objective_diff_pct: -42.02
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13a_clear_15_9
    top_sensitivity_score: 0.36
    total_binding_change: 298
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 120.38
    overall_diagnosis: pi_RT 系统性偏差最大（+4.98），是约束敏感性的主要触发因素
    top1_constraint: C13a_clear_15_9
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13b_clear_15_0
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13b_clear_15_1
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20240910
    objective_pred: 668509
    objective_true: 632934
    objective_diff: -35574.9
    objective_diff_pct: -5.32
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C17b_p_rt_inc_ub2_20
    top_sensitivity_score: 0.36
    total_binding_change: 13
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 133.9
    overall_diagnosis: pi_RT 系统性偏差最大（+24.28），是约束敏感性的主要触发因素
    top1_constraint: C17b_p_rt_inc_ub2_20
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C17b_p_rt_ub_u_20
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: Q_over_lb_20
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20240911
    objective_pred: 479160
    objective_true: 207627
    objective_diff: -271533
    objective_diff_pct: -56.67
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13b_clear_15_0
    top_sensitivity_score: 0.36
    total_binding_change: 964
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 173.59
    overall_diagnosis: pi_RT 系统性偏差最大（-58.72），是约束敏感性的主要触发因素
    top1_constraint: C13b_clear_15_0
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13b_clear_15_1
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13b_clear_15_2
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20240912
    objective_pred: 514428
    objective_true: 353483
    objective_diff: -160945
    objective_diff_pct: -31.29
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13a_clear_23_9
    top_sensitivity_score: 0.36
    total_binding_change: 263
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 130.28
    overall_diagnosis: pi_RT 系统性偏差最大（-55.34），是约束敏感性的主要触发因素
    top1_constraint: C13a_clear_23_9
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
    objective_pred: 696518
    objective_true: 557652
    objective_diff: -138866
    objective_diff_pct: -19.94
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13b_clear_11_5
    top_sensitivity_score: 0.36
    total_binding_change: 475
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 128.76
    overall_diagnosis: pi_RT 系统性偏差最大（-57.36），是约束敏感性的主要触发因素
    top1_constraint: C13b_clear_11_5
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13b_clear_11_6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13b_clear_11_7
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20240914
    objective_pred: 611835
    objective_true: 236701
    objective_diff: -375134
    objective_diff_pct: -61.31
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_monotone_3
    top_sensitivity_score: 0.36
    total_binding_change: 315
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 170.79
    overall_diagnosis: pi_RT 系统性偏差最大（+110.82），是约束敏感性的主要触发因素
    top1_constraint: C11_monotone_3
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C14a_marginal_15_0
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C14a_marginal_18_0
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20240915
    objective_pred: 312401
    objective_true: 180388
    objective_diff: -132013
    objective_diff_pct: -42.26
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_p_ub_clear_10_0
    top_sensitivity_score: 0.36
    total_binding_change: 274
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 146.74
    overall_diagnosis: pi_RT 系统性偏差最大（+55.12），是约束敏感性的主要触发因素
    top1_constraint: C15_p_ub_clear_10_0
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_p_ub_clear_11_0
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_p_ub_clear_12_0
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20240916
    objective_pred: 475080
    objective_true: 470325
    objective_diff: -4755.01
    objective_diff_pct: -1
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C14a_marginal_21_0
    top_sensitivity_score: 0.36
    total_binding_change: 112
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 132.77
    overall_diagnosis: pi_RT 系统性偏差最大（-65.74），是约束敏感性的主要触发因素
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
    objective_pred: 307729
    objective_true: 241517
    objective_diff: -66212
    objective_diff_pct: -21.52
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_monotone_3
    top_sensitivity_score: 0.36
    total_binding_change: 928
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 171.26
    overall_diagnosis: pi_RT 系统性偏差最大（-38.08），是约束敏感性的主要触发因素
    top1_constraint: C11_monotone_3
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13b_clear_15_0
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13b_clear_15_1
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  时段: 20240918
    objective_pred: 425007
    objective_true: 454014
    objective_diff: 29006.6
    objective_diff_pct: 6.82
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_monotone_0
    top_sensitivity_score: 0.36
    total_binding_change: 1047
    worst_forecast_variable: pi_RT
    worst_forecast_mae: 135.12
    overall_diagnosis: pi_RT 系统性偏差最大（-68.73），是约束敏感性的主要触发因素
    top1_constraint: C11_monotone_0
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13a_clear_16_9
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13b_clear_14_0
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

[目标影响 Top 6 时段详细归因报告]

------------------------------------------------------------
时段 20240914 详细归因报告 (|目标值差异|=375,133.65)
------------------------------------------------------------

[目标值对比]
  预测场景: 611,834.57
  真实场景: 236,700.92
  差异: -375,133.65 (-61.3%)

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

  [3] C14a_marginal_18_0
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [4] C14b_marginal_unique_15
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [5] C14b_marginal_unique_18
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
    最大变化: 21.00, 平均变化: 0.09
    主导约束: 未知 (贡献占比 0.0%)

  p:
    最大变化: 21.00, 平均变化: 0.88
    主导约束: 未知 (贡献占比 0.0%)

  p_rt:
    最大变化: 123.44, 平均变化: 58.19
    主导约束: 未知 (贡献占比 0.0%)

  p_rt_inc:
    最大变化: 123.44, 平均变化: 58.19
    主导约束: 未知 (贡献占比 0.0%)

  Q_over:
    最大变化: 123.44, 平均变化: 58.19
    主导约束: 未知 (贡献占比 0.0%)

  Q_under:
    最大变化: 21.00, 平均变化: 0.88
    主导约束: 未知 (贡献占比 0.0%)

  comp_up_spread:
    最大变化: 186.16, 平均变化: 46.03
    主导约束: 未知 (贡献占比 0.0%)

  comp_dn_spread:
    最大变化: 521.44, 平均变化: 163.49
    主导约束: 未知 (贡献占比 0.0%)

  c_marginal:
    最大变化: 398.40, 平均变化: 166.00
    主导约束: 未知 (贡献占比 0.0%)

  c_cap_up:
    最大变化: 398.40, 平均变化: 166.00
    主导约束: 未知 (贡献占比 0.0%)

  c_floor_dn:
    最大变化: 116.20, 平均变化: 48.42
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_up:
    最大变化: 35073.71, 平均变化: 4337.91
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_dn:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  b_dev_pos:
    最大变化: 1.00, 平均变化: 0.04
    主导约束: 未知 (贡献占比 0.0%)

  phi_price:
    最大变化: 398.40, 平均变化: 16.60
    主导约束: 未知 (贡献占比 0.0%)

  y_up:
    最大变化: 1.00, 平均变化: 0.38
    主导约束: 未知 (贡献占比 0.0%)

  y_dn:
    最大变化: 1.00, 平均变化: 0.42
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_up:
    最大变化: 1.00, 平均变化: 0.54
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_dn:
    最大变化: 1.00, 平均变化: 0.54
    主导约束: 未知 (贡献占比 0.0%)

[改进建议]
  展示前 150 / 460 条建议

  🟢 [低] C11_monotone_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C11_monotone_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_15_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_15_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_18_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_18_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C14b_marginal_unique_15 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14b_marginal_unique_15 的边界，为预测误差留出缓冲空间

  🟢 [低] C14b_marginal_unique_18 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14b_marginal_unique_18 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_0_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_0_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_19_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_19_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_22_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_22_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_2_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_2_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_3_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_3_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_4_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_4_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_5_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_5_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_6_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_6_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_7_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_7_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_22_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_22_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_19 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_19 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_19 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_19 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_4 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_ub_sign_22 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_ub_sign_22 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_under_lb_22 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_under_lb_22 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_b_15 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_b_15 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_b_18 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_b_18 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_c_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_c_0 的边界，为预测误差留出缓冲空间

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

  🟢 [低] c_cap_up_d_10 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_10 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_14 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_14 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_21 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_21 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_8 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_a_15 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_a_15 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_a_18 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_a_18 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_0 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_19 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_19 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_2 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_3 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_4 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_5 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_6 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_7 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_c_15 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_c_15 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_c_18 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_c_18 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_0 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_19 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_19 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_2 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_3 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_4 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_5 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_6 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_7 的边界，为预测误差留出缓冲空间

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

  🟢 [低] comp_dn_spread_lb_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_2 的边界，为预测误差留出缓冲空间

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

  🟢 [低] comp_dn_spread_ub_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_2 的边界，为预测误差留出缓冲空间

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

  🟢 [低] comp_up_spread_zero_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_2 的边界，为预测误差留出缓冲空间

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

[总体诊断]
  pi_RT 系统性偏差最大（+110.82），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240911 详细归因报告 (|目标值差异|=271,533.21)
------------------------------------------------------------

[目标值对比]
  预测场景: 479,160.35
  真实场景: 207,627.14
  差异: -271,533.21 (-56.7%)

[约束敏感性排名 (Top 5)]

  [1] C13b_clear_15_0
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [2] C13b_clear_15_1
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [3] C13b_clear_15_2
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [4] C13b_clear_15_3
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [5] C13b_clear_15_4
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
    最大变化: 1190.54, 平均变化: 1186.37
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
    最大变化: 1.00, 平均变化: 0.79
    主导约束: 未知 (贡献占比 0.0%)

  delta:
    最大变化: 1.00, 平均变化: 0.12
    主导约束: 未知 (贡献占比 0.0%)

  p_seg:
    最大变化: 21.00, 平均变化: 17.41
    主导约束: 未知 (贡献占比 0.0%)

  p:
    最大变化: 210.00, 平均变化: 174.12
    主导约束: 未知 (贡献占比 0.0%)

  p_rt:
    最大变化: 128.59, 平均变化: 53.64
    主导约束: 未知 (贡献占比 0.0%)

  p_rt_inc:
    最大变化: 128.59, 平均变化: 53.64
    主导约束: 未知 (贡献占比 0.0%)

  Q_over:
    最大变化: 128.59, 平均变化: 83.33
    主导约束: 未知 (贡献占比 0.0%)

  Q_under:
    最大变化: 210.00, 平均变化: 107.36
    主导约束: 未知 (贡献占比 0.0%)

  comp_up_spread:
    最大变化: 204.04, 平均变化: 70.62
    主导约束: 未知 (贡献占比 0.0%)

  comp_dn_spread:
    最大变化: 580.48, 平均变化: 88.19
    主导约束: 未知 (贡献占比 0.0%)

  c_marginal:
    最大变化: 1500.00, 平均变化: 1127.47
    主导约束: 未知 (贡献占比 0.0%)

  c_cap_up:
    最大变化: 398.40, 平均变化: 163.57
    主导约束: 未知 (贡献占比 0.0%)

  c_floor_dn:
    最大变化: 1217.80, 平均变化: 1033.40
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_up:
    最大变化: 20610.58, 平均变化: 4277.95
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_dn:
    最大变化: 73020.18, 平均变化: 10165.75
    主导约束: 未知 (贡献占比 0.0%)

  b_dev_pos:
    最大变化: 1.00, 平均变化: 0.79
    主导约束: 未知 (贡献占比 0.0%)

  phi_price:
    最大变化: 1500.00, 平均变化: 142.02
    主导约束: 未知 (贡献占比 0.0%)

  y_up:
    最大变化: 1.00, 平均变化: 0.87
    主导约束: 未知 (贡献占比 0.0%)

  y_dn:
    最大变化: 1.00, 平均变化: 0.33
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_up:
    最大变化: 1.00, 平均变化: 0.25
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_dn:
    最大变化: 1.00, 平均变化: 0.25
    主导约束: 未知 (贡献占比 0.0%)

[改进建议]
  展示前 150 / 1505 条建议

  🟢 [低] C13b_clear_15_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_15_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_15_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_15_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_15_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_15_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_15_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_15_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_15_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_15_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_15_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_15_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_15_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_15_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_15_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_15_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_15_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_15_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_4_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_4_9 的边界，为预测误差留出缓冲空间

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
  pi_RT 系统性偏差最大（-58.72），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240906 详细归因报告 (|目标值差异|=255,712.62)
------------------------------------------------------------

[目标值对比]
  预测场景: 377,902.04
  真实场景: 122,189.42
  差异: -255,712.62 (-67.7%)

[约束敏感性排名 (Top 5)]

  [1] C11_monotone_1
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [2] C13a_clear_13_0
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [3] C13b_clear_11_1
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [4] C13b_clear_11_2
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [5] C13b_clear_11_3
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
    最大变化: 1225.64, 平均变化: 1112.92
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
    最大变化: 1.00, 平均变化: 0.89
    主导约束: 未知 (贡献占比 0.0%)

  delta:
    最大变化: 1.00, 平均变化: 0.12
    主导约束: 未知 (贡献占比 0.0%)

  p_seg:
    最大变化: 21.00, 平均变化: 19.16
    主导约束: 未知 (贡献占比 0.0%)

  p:
    最大变化: 210.00, 平均变化: 191.62
    主导约束: 未知 (贡献占比 0.0%)

  p_rt:
    最大变化: 130.66, 平均变化: 47.52
    主导约束: 未知 (贡献占比 0.0%)

  p_rt_inc:
    最大变化: 130.66, 平均变化: 47.52
    主导约束: 未知 (贡献占比 0.0%)

  Q_over:
    最大变化: 112.38, 平均变化: 82.24
    主导约束: 未知 (贡献占比 0.0%)

  Q_under:
    最大变化: 179.64, 平均变化: 109.36
    主导约束: 未知 (贡献占比 0.0%)

  comp_up_spread:
    最大变化: 136.63, 平均变化: 87.53
    主导约束: 未知 (贡献占比 0.0%)

  comp_dn_spread:
    最大变化: 307.47, 平均变化: 63.94
    主导约束: 未知 (贡献占比 0.0%)

  c_marginal:
    最大变化: 398.40, 平均变化: 324.47
    主导约束: 未知 (贡献占比 0.0%)

  c_cap_up:
    最大变化: 398.40, 平均变化: 324.47
    主导约束: 未知 (贡献占比 0.0%)

  c_floor_dn:
    最大变化: 116.20, 平均变化: 112.50
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_up:
    最大变化: 8447.95, 平均变化: 7029.14
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_dn:
    最大变化: 33870.36, 平均变化: 5868.40
    主导约束: 未知 (贡献占比 0.0%)

  b_dev_pos:
    最大变化: 1.00, 平均变化: 0.92
    主导约束: 未知 (贡献占比 0.0%)

  phi_price:
    最大变化: 398.40, 平均变化: 44.95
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
  展示前 150 / 1569 条建议

  🟢 [低] C11_monotone_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C11_monotone_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C13a_clear_13_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13a_clear_13_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_11_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_11_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_11_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_11_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_11_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_11_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_11_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_11_4 的边界，为预测误差留出缓冲空间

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

  🟢 [低] C14a_marginal_14_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_14_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_14_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_14_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_14_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_14_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_14_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_14_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_14_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_14_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_14_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_14_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_14_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_14_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_14_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_14_8 的边界，为预测误差留出缓冲空间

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

[总体诊断]
  pi_RT 系统性偏差最大（-70.60），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240907 详细归因报告 (|目标值差异|=185,706.81)
------------------------------------------------------------

[目标值对比]
  预测场景: 467,737.65
  真实场景: 282,030.84
  差异: -185,706.81 (-39.7%)

[约束敏感性排名 (Top 5)]

  [1] C11_monotone_0
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [2] C13a_clear_14_9
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [3] C13b_clear_14_0
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [4] C13b_clear_14_1
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [5] C13b_clear_14_2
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
    最大变化: 92.93, 平均变化: 92.65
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
    最大变化: 1.00, 平均变化: 0.66
    主导约束: 未知 (贡献占比 0.0%)

  delta:
    最大变化: 1.00, 平均变化: 0.07
    主导约束: 未知 (贡献占比 0.0%)

  p_seg:
    最大变化: 21.00, 平均变化: 14.00
    主导约束: 未知 (贡献占比 0.0%)

  p:
    最大变化: 210.00, 平均变化: 140.00
    主导约束: 未知 (贡献占比 0.0%)

  p_rt:
    最大变化: 125.45, 平均变化: 58.54
    主导约束: 未知 (贡献占比 0.0%)

  p_rt_inc:
    最大变化: 125.45, 平均变化: 58.54
    主导约束: 未知 (贡献占比 0.0%)

  Q_over:
    最大变化: 125.45, 平均变化: 71.38
    主导约束: 未知 (贡献占比 0.0%)

  Q_under:
    最大变化: 210.00, 平均变化: 95.67
    主导约束: 未知 (贡献占比 0.0%)

  comp_up_spread:
    最大变化: 187.78, 平均变化: 34.37
    主导约束: 未知 (贡献占比 0.0%)

  comp_dn_spread:
    最大变化: 334.82, 平均变化: 104.60
    主导约束: 未知 (贡献占比 0.0%)

  c_marginal:
    最大变化: 398.40, 平均变化: 265.72
    主导约束: 未知 (贡献占比 0.0%)

  c_cap_up:
    最大变化: 398.40, 平均变化: 265.72
    主导约束: 未知 (贡献占比 0.0%)

  c_floor_dn:
    最大变化: 116.20, 平均变化: 77.58
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_up:
    最大变化: 8763.35, 平均变化: 2637.14
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_dn:
    最大变化: 81053.12, 平均变化: 13734.96
    主导约束: 未知 (贡献占比 0.0%)

  b_dev_pos:
    最大变化: 1.00, 平均变化: 0.67
    主导约束: 未知 (贡献占比 0.0%)

  phi_price:
    最大变化: 398.40, 平均变化: 26.57
    主导约束: 未知 (贡献占比 0.0%)

  y_up:
    最大变化: 1.00, 平均变化: 0.25
    主导约束: 未知 (贡献占比 0.0%)

  y_dn:
    最大变化: 1.00, 平均变化: 0.67
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_up:
    最大变化: 1.00, 平均变化: 0.67
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_dn:
    最大变化: 1.00, 平均变化: 0.38
    主导约束: 未知 (贡献占比 0.0%)

[改进建议]
  展示前 150 / 981 条建议

  🟢 [低] C11_monotone_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C11_monotone_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C13a_clear_14_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13a_clear_14_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_14_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_14_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_14_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_14_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_14_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_14_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_14_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_14_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_14_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_14_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_14_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_14_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_14_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_14_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_14_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_14_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_14_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_14_8 的边界，为预测误差留出缓冲空间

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

  🟢 [低] C14a_marginal_14_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_14_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_14_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_14_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_14_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_14_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_14_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_14_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_14_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_14_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_14_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_14_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_14_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_14_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_14_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_14_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_14_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_14_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_14_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_14_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_15_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_15_0 的边界，为预测误差留出缓冲空间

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

  🟢 [低] C14a_marginal_16_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_16_0 的边界，为预测误差留出缓冲空间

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

  🟢 [低] C14a_marginal_5_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_5_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_5_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_5_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_5_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_5_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_5_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_5_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_5_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_5_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_5_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_5_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_5_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_5_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_5_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_5_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_5_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_5_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_5_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_5_9 的边界，为预测误差留出缓冲空间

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

[总体诊断]
  pi_RT 系统性偏差最大（-25.77），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240912 详细归因报告 (|目标值差异|=160,945.06)
------------------------------------------------------------

[目标值对比]
  预测场景: 514,428.39
  真实场景: 353,483.33
  差异: -160,945.06 (-31.3%)

[约束敏感性排名 (Top 5)]

  [1] C13a_clear_23_9
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [2] C13b_clear_1_0
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [3] C13b_clear_1_1
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [4] C13b_clear_1_2
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [5] C13b_clear_1_3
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
    最大变化: 85.49, 平均变化: 14.35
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
    最大变化: 1.00, 平均变化: 0.15
    主导约束: 未知 (贡献占比 0.0%)

  delta:
    最大变化: 1.00, 平均变化: 0.03
    主导约束: 未知 (贡献占比 0.0%)

  p_seg:
    最大变化: 21.00, 平均变化: 2.63
    主导约束: 未知 (贡献占比 0.0%)

  p:
    最大变化: 210.00, 平均变化: 26.25
    主导约束: 未知 (贡献占比 0.0%)

  p_rt:
    最大变化: 121.34, 平均变化: 60.26
    主导约束: 未知 (贡献占比 0.0%)

  p_rt_inc:
    最大变化: 121.34, 平均变化: 60.26
    主导约束: 未知 (贡献占比 0.0%)

  Q_over:
    最大变化: 210.00, 平均变化: 33.55
    主导约束: 未知 (贡献占比 0.0%)

  Q_under:
    最大变化: 126.75, 平均变化: 45.96
    主导约束: 未知 (贡献占比 0.0%)

  comp_up_spread:
    最大变化: 313.66, 平均变化: 84.57
    主导约束: 未知 (贡献占比 0.0%)

  comp_dn_spread:
    最大变化: 161.39, 平均变化: 65.44
    主导约束: 未知 (贡献占比 0.0%)

  c_marginal:
    最大变化: 435.98, 平均变化: 137.60
    主导约束: 未知 (贡献占比 0.0%)

  c_cap_up:
    最大变化: 398.40, 平均变化: 129.77
    主导约束: 未知 (贡献占比 0.0%)

  c_floor_dn:
    最大变化: 153.78, 平均变化: 43.53
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_up:
    最大变化: 22616.94, 平均变化: 4032.58
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_dn:
    最大变化: 13828.71, 平均变化: 5494.40
    主导约束: 未知 (贡献占比 0.0%)

  b_dev_pos:
    最大变化: 1.00, 平均变化: 0.17
    主导约束: 未知 (贡献占比 0.0%)

  phi_price:
    最大变化: 435.98, 平均变化: 13.76
    主导约束: 未知 (贡献占比 0.0%)

  y_up:
    最大变化: 1.00, 平均变化: 0.21
    主导约束: 未知 (贡献占比 0.0%)

  y_dn:
    最大变化: 1.00, 平均变化: 0.33
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_up:
    最大变化: 1.00, 平均变化: 0.37
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_dn:
    最大变化: 1.00, 平均变化: 0.54
    主导约束: 未知 (贡献占比 0.0%)

[改进建议]
  展示前 150 / 386 条建议

  🟢 [低] C13a_clear_23_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13a_clear_23_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_1_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_1_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_1_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_1_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_1_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_1_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_1_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_1_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_1_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_1_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_1_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_1_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_1_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_1_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_1_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_1_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_1_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_1_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14b_marginal_unique_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14b_marginal_unique_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C14b_marginal_unique_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14b_marginal_unique_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14b_marginal_unique_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14b_marginal_unique_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14b_marginal_unique_23 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14b_marginal_unique_23 的边界，为预测误差留出缓冲空间

  🟢 [低] C14b_marginal_unique_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14b_marginal_unique_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14b_marginal_unique_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14b_marginal_unique_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14b_marginal_unique_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14b_marginal_unique_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_14_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_14_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_16_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_16_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_14_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_14_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_inc_ub2_21 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_inc_ub2_21 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C17b_p_rt_ub_u_21 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C17b_p_rt_ub_u_21 的边界，为预测误差留出缓冲空间

  🟢 [低] C6_p_lb_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C6_p_lb_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C6_p_lb_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C6_p_lb_4 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_lb_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_lb_2 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_lb_21 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_lb_21 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_lb_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_lb_4 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_over_ub_sign_14 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_over_ub_sign_14 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_under_lb_14 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_under_lb_14 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_under_ub_sign_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_under_ub_sign_2 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_under_ub_sign_21 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_under_ub_sign_21 的边界，为预测误差留出缓冲空间

  🟢 [低] Q_under_ub_sign_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 Q_under_ub_sign_4 的边界，为预测误差留出缓冲空间

  🟢 [低] b_dev_pos_b_21 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 b_dev_pos_b_21 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_b_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_b_1 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_b_23 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_b_23 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_b_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_b_3 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_b_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_b_5 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_b_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_b_6 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_1 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_23 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_23 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_3 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_5 的边界，为预测误差留出缓冲空间

  🟢 [低] c_cap_up_d_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_cap_up_d_6 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_a_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_a_0 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_a_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_a_1 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_a_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_a_2 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_a_23 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_a_23 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_a_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_a_3 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_a_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_a_5 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_a_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_a_6 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_b_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_b_16 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_c_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_c_0 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_c_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_c_1 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_c_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_c_2 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_c_23 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_c_23 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_c_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_c_3 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_c_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_c_5 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_c_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_c_6 的边界，为预测误差留出缓冲空间

  🟢 [低] c_floor_dn_d_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 c_floor_dn_d_16 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_13 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_13 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_lb_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_lb_16 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_13 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_13 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_ub_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_ub_16 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_zero_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_zero_0 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_zero_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_zero_1 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_zero_18 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_zero_18 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_zero_19 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_zero_19 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_zero_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_zero_2 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_zero_20 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_zero_20 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_zero_22 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_zero_22 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_zero_23 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_zero_23 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_zero_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_zero_3 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_zero_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_zero_5 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_dn_spread_zero_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_dn_spread_zero_6 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_lb_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_lb_0 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_lb_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_lb_1 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_lb_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_lb_2 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_lb_23 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_lb_23 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_lb_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_lb_3 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_lb_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_lb_5 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_lb_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_lb_6 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_ub_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_ub_0 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_ub_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_ub_1 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_ub_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_ub_2 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_ub_23 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_ub_23 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_ub_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_ub_3 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_ub_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_ub_5 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_ub_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_ub_6 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_13 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_13 的边界，为预测误差留出缓冲空间

  🟢 [低] comp_up_spread_zero_16 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 comp_up_spread_zero_16 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_0_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_0_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_1_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_1_9 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_23_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_23_9 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_2_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_2_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_3_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_3_9 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_5_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_5_9 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_lb_6_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_lb_6_9 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_0_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_0_9 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub1_16_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub1_16_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub2_0_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub2_0_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub2_1_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub2_1_9 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub2_23_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub2_23_9 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub2_2_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub2_2_0 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub2_3_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub2_3_9 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub2_5_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub2_5_9 的边界，为预测误差留出缓冲空间

  🟢 [低] phi_price_ub2_6_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 phi_price_ub2_6_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C13b_clear_0_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_0_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_0_1 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_0_1 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_0_2 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_0_2 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_0_3 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_0_3 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_0_4 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_0_4 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_0_5 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_0_5 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_0_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_0_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_0_7 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_0_7 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_0_8 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_0_8 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_ub_2 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_ub_2 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_zero_2 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_zero_2 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_ub_22 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_ub_22 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_1 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_1 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_23 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_23 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_3 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_3 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_5 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_5 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_cap_up_c_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_cap_up_c_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_ub_18 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_ub_18 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_d_2 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_d_2 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_ub_0 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_ub_0 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_ub_19 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_ub_19 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] C13b_clear_0_9 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 C13b_clear_0_9 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_13 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_13 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_ub_13 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_ub_13 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_zero_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_zero_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_d_3 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_d_3 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_d_1 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_d_1 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_d_23 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_d_23 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_d_5 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_d_5 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_d_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_d_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_ub_6 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_ub_6 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_zero_16 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_zero_16 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_zero_1 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_zero_1 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_ub_20 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_ub_20 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_ub_1 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_ub_1 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_zero_5 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_zero_5 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_zero_23 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_zero_23 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_ub_5 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_ub_5 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] c_floor_dn_c_16 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 c_floor_dn_c_16 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_ub_23 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_ub_23 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_up_spread_zero_3 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_up_spread_zero_3 中增加安全裕量，防止预测误差导致约束被忽视

  🟢 [低] comp_dn_spread_ub_3 (敏感性=0.360)
    依据: 真实场景额外紧约束 1 个时段（时段 [0]），预测误差掩盖了该约束的必要性
    -> [收紧约束] 在 comp_dn_spread_ub_3 中增加安全裕量，防止预测误差导致约束被忽视

[总体诊断]
  pi_RT 系统性偏差最大（-55.34），是约束敏感性的主要触发因素

------------------------------------------------------------
时段 20240913 详细归因报告 (|目标值差异|=138,866.46)
------------------------------------------------------------

[目标值对比]
  预测场景: 696,518.07
  真实场景: 557,651.60
  差异: -138,866.46 (-19.9%)

[约束敏感性排名 (Top 5)]

  [1] C13b_clear_11_5
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [2] C13b_clear_11_6
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [3] C13b_clear_11_7
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [4] C13b_clear_11_8
      敏感性评分: 0.360 | 优先级: 低
      对偶变化: 最大=0.00, 平均=0.00
      活跃集变化: +1 个时段
      预测场景新增紧约束时段: [0]
      诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算

  [5] C13b_clear_7_9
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
    最大变化: 385.36, 平均变化: 238.75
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
    最大变化: 1.00, 平均变化: 0.38
    主导约束: 未知 (贡献占比 0.0%)

  delta:
    最大变化: 1.00, 平均变化: 0.07
    主导约束: 未知 (贡献占比 0.0%)

  p_seg:
    最大变化: 21.00, 平均变化: 8.40
    主导约束: 未知 (贡献占比 0.0%)

  p:
    最大变化: 210.00, 平均变化: 84.00
    主导约束: 未知 (贡献占比 0.0%)

  p_rt:
    最大变化: 136.18, 平均变化: 59.02
    主导约束: 未知 (贡献占比 0.0%)

  p_rt_inc:
    最大变化: 136.18, 平均变化: 59.02
    主导约束: 未知 (贡献占比 0.0%)

  Q_over:
    最大变化: 95.56, 平均变化: 29.48
    主导约束: 未知 (贡献占比 0.0%)

  Q_under:
    最大变化: 210.00, 平均变化: 78.95
    主导约束: 未知 (贡献占比 0.0%)

  comp_up_spread:
    最大变化: 135.78, 平均变化: 27.19
    主导约束: 未知 (贡献占比 0.0%)

  comp_dn_spread:
    最大变化: 254.22, 平均变化: 69.15
    主导约束: 未知 (贡献占比 0.0%)

  c_marginal:
    最大变化: 385.36, 平均变化: 72.20
    主导约束: 未知 (贡献占比 0.0%)

  c_cap_up:
    最大变化: 385.36, 平均变化: 72.20
    主导约束: 未知 (贡献占比 0.0%)

  c_floor_dn:
    最大变化: 103.16, 平均变化: 25.17
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_up:
    最大变化: 7461.27, 平均变化: 2184.19
    主导约束: 未知 (贡献占比 0.0%)

  R_comp_dn:
    最大变化: 23938.07, 平均变化: 6827.47
    主导约束: 未知 (贡献占比 0.0%)

  b_dev_pos:
    最大变化: 1.00, 平均变化: 0.33
    主导约束: 未知 (贡献占比 0.0%)

  phi_price:
    最大变化: 385.36, 平均变化: 24.89
    主导约束: 未知 (贡献占比 0.0%)

  y_up:
    最大变化: 0.00, 平均变化: 0.00
    主导约束: 未知 (贡献占比 0.0%)

  y_dn:
    最大变化: 1.00, 平均变化: 0.17
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_up:
    最大变化: 1.00, 平均变化: 0.17
    主导约束: 未知 (贡献占比 0.0%)

  w_comp_dn:
    最大变化: 1.00, 平均变化: 0.33
    主导约束: 未知 (贡献占比 0.0%)

[改进建议]
  展示前 150 / 615 条建议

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

  🟢 [低] C13b_clear_7_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C13b_clear_7_9 的边界，为预测误差留出缓冲空间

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

  🟢 [低] C14a_marginal_12_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_12_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_12_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_12_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_12_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_12_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_12_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_12_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_12_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_12_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_12_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_12_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_12_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_12_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_12_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_12_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_12_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_12_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_13_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_13_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_13_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_13_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_13_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_13_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_13_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_13_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_13_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_13_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_13_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_13_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_13_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_13_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_13_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_13_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_14_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_14_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_14_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_14_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_14_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_14_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_14_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_14_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_14_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_14_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_14_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_14_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_14_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_14_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_14_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_14_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C14a_marginal_14_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C14a_marginal_14_9 的边界，为预测误差留出缓冲空间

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

  🟢 [低] C15_p_ub_clear_11_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_11_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_12_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_12_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_13_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_13_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_14_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_14_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_15_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_15_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_16_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_16_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_7_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_7_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_8_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_8_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_clear_9_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_clear_9_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_10_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_10_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_10_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_10_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_10_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_10_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_10_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_10_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_10_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_10_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_10_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_10_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_10_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_10_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_10_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_10_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_10_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_10_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_10_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_10_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_11_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_11_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_11_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_11_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_11_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_11_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_11_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_11_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_11_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_11_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_11_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_11_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_11_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_11_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_11_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_11_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_11_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_11_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_12_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_12_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_12_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_12_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_12_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_12_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_12_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_12_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_12_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_12_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_12_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_12_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_12_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_12_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_12_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_12_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_12_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_12_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_12_9 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_12_9 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_13_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_13_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_13_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_13_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_13_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_13_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_13_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_13_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_13_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_13_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_13_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_13_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_13_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_13_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_13_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_13_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_13_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_13_8 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_14_0 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_14_0 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_14_1 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_14_1 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_14_2 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_14_2 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_14_3 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_14_3 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_14_4 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_14_4 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_14_5 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_14_5 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_14_6 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_14_6 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_14_7 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_14_7 的边界，为预测误差留出缓冲空间

  🟢 [低] C15_p_ub_u_14_8 (敏感性=0.360)
    依据: 预测场景额外紧约束 1 个时段（时段 [0]），预测误差导致约束被过早触发
    -> [放宽约束] 适度放宽 C15_p_ub_u_14_8 的边界，为预测误差留出缓冲空间

[总体诊断]
  pi_RT 系统性偏差最大（-57.36），是约束敏感性的主要触发因素

[其余时段 Top 150 约束归因汇总]
  汇总自 7 个其余时段；按平均敏感性展示前 150 / 3523 个约束。

  [1] C17b_p_rt_inc_ub2_17
    平均敏感性: 0.276 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=13417127.064, 松弛平均比=13417127.064
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [2] C17b_p_rt_ub_u_17
    平均敏感性: 0.276 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=13417127.064, 松弛平均比=13417127.064
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [3] Q_under_ub_sign_7
    平均敏感性: 0.269 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.714, 松弛最大比=0.753, 松弛平均比=0.753
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [4] comp_up_spread_lb_6
    平均敏感性: 0.267 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.714, 松弛最大比=0.747, 松弛平均比=0.747
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [5] comp_dn_spread_lb_6
    平均敏感性: 0.266 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=41126426.748, 松弛平均比=41126426.748
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [6] comp_dn_spread_lb_21
    平均敏感性: 0.266 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=5486390.703, 松弛平均比=5486390.703
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [7] comp_up_spread_zero_6
    平均敏感性: 0.264 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.714, 松弛最大比=1095673571.450, 松弛平均比=1095673571.450
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [8] comp_up_spread_ub_6
    平均敏感性: 0.261 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.714, 松弛最大比=0.727, 松弛平均比=0.727
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [9] b_dev_pos_a_17
    平均敏感性: 0.259 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=3.187, 松弛平均比=3.187
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [10] Q_under_lb_7
    平均敏感性: 0.258 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.714, 松弛最大比=58089444.448, 松弛平均比=58089444.448
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [11] c_floor_dn_b_6
    平均敏感性: 0.258 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.714, 松弛最大比=79620000.003, 松弛平均比=79620000.003
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [12] Q_over_ub_sign_7
    平均敏感性: 0.258 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.714, 松弛最大比=156196269.843, 松弛平均比=156196269.843
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [13] phi_price_ub1_6_0
    平均敏感性: 0.257 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.714, 松弛最大比=790237142.858, 松弛平均比=790237142.858
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [14] c_floor_dn_d_6
    平均敏感性: 0.257 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.714, 松弛最大比=1063237142.857, 松弛平均比=1063237142.857
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [15] C15_p_ub_clear_6_0
    平均敏感性: 0.257 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.714, 松弛最大比=15000000.000, 松弛平均比=15000000.000
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [16] C15_p_ub_clear_8_0
    平均敏感性: 0.257 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.714, 松弛最大比=15000000.000, 松弛平均比=15000000.000
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [17] c_floor_dn_c_6
    平均敏感性: 0.257 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.714, 松弛最大比=0.714, 松弛平均比=0.714
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [18] phi_price_lb_6_0
    平均敏感性: 0.257 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.714, 松弛最大比=0.714, 松弛平均比=0.714
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [19] phi_price_ub2_6_0
    平均敏感性: 0.257 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.714, 松弛最大比=0.714, 松弛平均比=0.714
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [20] c_floor_dn_a_6
    平均敏感性: 0.257 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.714, 松弛最大比=0.714, 松弛平均比=0.714
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [21] C14b_marginal_unique_6
    平均敏感性: 0.257 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.714, 松弛最大比=0.714, 松弛平均比=0.714
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [22] comp_dn_spread_lb_11
    平均敏感性: 0.255 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=62042854.685, 松弛平均比=62042854.685
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [23] Q_under_lb_15
    平均敏感性: 0.250 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=39588429.688, 松弛平均比=39588429.688
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [24] b_dev_pos_a_7
    平均敏感性: 0.248 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=61940519.349, 松弛平均比=61940519.349
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [25] c_cap_up_b_6
    平均敏感性: 0.246 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.706, 松弛平均比=0.706
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [26] comp_dn_spread_lb_13
    平均敏感性: 0.245 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=56151425.422, 松弛平均比=56151425.422
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [27] comp_dn_spread_lb_1
    平均敏感性: 0.244 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=24747856.011, 松弛平均比=24747856.011
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [28] comp_dn_spread_lb_5
    平均敏感性: 0.243 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=42768568.584, 松弛平均比=42768568.584
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [29] comp_dn_spread_lb_12
    平均敏感性: 0.233 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=28703928.307, 松弛平均比=28703928.307
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [30] comp_dn_spread_lb_17
    平均敏感性: 0.232 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=8795713.332, 松弛平均比=8795713.332
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [31] comp_dn_spread_zero_17
    平均敏感性: 0.232 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=634721391.263, 松弛平均比=634721391.263
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [32] Q_under_lb_1
    平均敏感性: 0.232 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=29745786.970, 松弛平均比=29745786.970
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [33] comp_dn_spread_lb_23
    平均敏感性: 0.231 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=29886784.957, 松弛平均比=29886784.957
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [34] c_cap_up_b_11
    平均敏感性: 0.231 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.656, 松弛平均比=0.656
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [35] Q_over_ub_sign_23
    平均敏感性: 0.231 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=113961827.785, 松弛平均比=113961827.785
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [36] w_comp_dn_link_17
    平均敏感性: 0.231 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=7.661, 松弛平均比=7.661
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [37] w_comp_up_link_6
    平均敏感性: 0.231 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=3.192, 松弛平均比=3.192
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [38] Q_over_lb_23
    平均敏感性: 0.229 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.650, 松弛平均比=0.650
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [39] w_comp_dn_link_6
    平均敏感性: 0.226 | 最大敏感性: 0.291 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.752, 松弛平均比=0.752
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [40] comp_up_spread_lb_5
    平均敏感性: 0.225 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.636, 松弛平均比=0.636
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [41] Q_under_lb_23
    平均敏感性: 0.225 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=57466743.791, 松弛平均比=57466743.791
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [42] c_floor_dn_b_11
    平均敏感性: 0.223 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=49800001.518, 松弛平均比=49800001.518
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [43] C17b_p_rt_ub_u_21
    平均敏感性: 0.223 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=21569576.592, 松弛平均比=21569576.592
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [44] C17b_p_rt_inc_ub2_21
    平均敏感性: 0.223 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=21569576.592, 松弛平均比=21569576.592
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [45] y_up_a_12
    平均敏感性: 0.222 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=228571430.962, 松弛平均比=228571430.962
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [46] Q_under_lb_3
    平均敏感性: 0.222 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=50267419.242, 松弛平均比=50267419.242
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [47] Q_under_ub_sign_3
    平均敏感性: 0.222 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.625, 松弛平均比=0.625
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [48] comp_up_spread_cap_2
    平均敏感性: 0.220 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=1.083, 松弛平均比=1.083
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [49] y_up_a_6
    平均敏感性: 0.220 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=1.570, 松弛平均比=1.570
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [50] comp_up_spread_lb_11
    平均敏感性: 0.220 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.620, 松弛平均比=0.620
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [51] phi_price_ub2_16_0
    平均敏感性: 0.220 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.618, 松弛平均比=0.618
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [52] Q_under_lb_6
    平均敏感性: 0.219 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=39381911.582, 松弛平均比=39381911.582
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [53] c_cap_up_d_9
    平均敏感性: 0.219 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.615, 松弛平均比=0.615
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [54] comp_up_spread_ub_5
    平均敏感性: 0.217 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.610, 松弛平均比=0.610
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [55] comp_dn_spread_lb_22
    平均敏感性: 0.217 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=18135357.861, 松弛平均比=18135357.861
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [56] comp_dn_spread_ub_6
    平均敏感性: 0.217 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=873159285.751, 松弛平均比=873159285.751
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [57] Q_over_ub_sign_9
    平均敏感性: 0.216 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=95747276.770, 松弛平均比=95747276.770
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [58] comp_dn_spread_zero_5
    平均敏感性: 0.215 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.602, 松弛平均比=0.602
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [59] comp_up_spread_zero_1
    平均敏感性: 0.215 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=879786071.459, 松弛平均比=879786071.459
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [60] Q_under_lb_2
    平均敏感性: 0.215 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=39276729.523, 松弛平均比=39276729.523
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [61] comp_dn_spread_ub_11
    平均敏感性: 0.215 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=852242857.173, 松弛平均比=852242857.173
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [62] comp_up_spread_zero_11
    平均敏感性: 0.214 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=852242857.172, 松弛平均比=852242857.172
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [63] comp_dn_spread_lb_0
    平均敏感性: 0.214 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=10735713.972, 松弛平均比=10735713.972
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [64] y_dn_a_6
    平均敏感性: 0.214 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=3.054, 松弛平均比=3.054
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [65] w_comp_dn_link_11
    平均敏感性: 0.214 | 最大敏感性: 0.285 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.713, 松弛平均比=0.713
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [66] y_up_a_11
    平均敏感性: 0.214 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=2.821, 松弛平均比=2.821
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [67] w_comp_dn_link_1
    平均敏感性: 0.214 | 最大敏感性: 0.297 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.713, 松弛平均比=0.713
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [68] Q_under_ub_sign_23
    平均敏感性: 0.214 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.598, 松弛平均比=0.598
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [69] comp_up_spread_lb_20
    平均敏感性: 0.213 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=0.763, 松弛平均比=0.763
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [70] comp_dn_spread_ub_5
    平均敏感性: 0.213 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=871517142.882, 松弛平均比=871517142.882
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [71] comp_up_spread_ub_11
    平均敏感性: 0.213 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.596, 松弛平均比=0.596
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [72] comp_up_spread_zero_5
    平均敏感性: 0.213 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=871517142.882, 松弛平均比=871517142.882
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [73] comp_up_spread_lb_17
    平均敏感性: 0.213 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=0.775, 松弛平均比=0.775
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [74] comp_dn_spread_lb_10
    平均敏感性: 0.212 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=35872854.616, 松弛平均比=35872854.616
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [75] C17b_p_rt_inc_ub2_18
    平均敏感性: 0.212 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=26855937.816, 松弛平均比=26855937.816
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [76] C17b_p_rt_ub_u_18
    平均敏感性: 0.212 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=26855937.816, 松弛平均比=26855937.816
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [77] C17b_p_rt_inc_ub2_16
    平均敏感性: 0.212 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=45106780.592, 松弛平均比=45106780.592
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [78] C17b_p_rt_ub_u_16
    平均敏感性: 0.212 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=45106780.592, 松弛平均比=45106780.592
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [79] comp_dn_spread_zero_11
    平均敏感性: 0.212 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.591, 松弛平均比=0.591
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [80] comp_dn_spread_lb_3
    平均敏感性: 0.211 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=21405711.941, 松弛平均比=21405711.941
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [81] Q_over_ub_sign_3
    平均敏感性: 0.211 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=121161152.258, 松弛平均比=121161152.258
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [82] comp_dn_spread_ub_17
    平均敏感性: 0.210 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=219775714.729, 松弛平均比=219775714.729
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [83] comp_dn_spread_ub_13
    平均敏感性: 0.210 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=858134285.729, 松弛平均比=858134285.729
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [84] phi_price_ub2_20_0
    平均敏感性: 0.210 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.586, 松弛平均比=0.586
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [85] comp_up_spread_zero_13
    平均敏感性: 0.210 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=858134285.728, 松弛平均比=858134285.728
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [86] comp_dn_spread_lb_14
    平均敏感性: 0.210 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=39957140.082, 松弛平均比=39957140.082
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [87] w_comp_dn_link_5
    平均敏感性: 0.210 | 最大敏感性: 0.291 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.698, 松弛平均比=0.698
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [88] comp_up_spread_lb_1
    平均敏感性: 0.209 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.584, 松弛平均比=0.584
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [89] phi_price_lb_16_0
    平均敏感性: 0.209 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.583, 松弛平均比=0.583
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [90] comp_up_spread_lb_13
    平均敏感性: 0.209 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.582, 松弛平均比=0.582
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [91] comp_dn_spread_zero_6
    平均敏感性: 0.209 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.581, 松弛平均比=0.581
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [92] w_comp_up_link_17
    平均敏感性: 0.208 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.936, 松弛平均比=0.936
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [93] comp_up_spread_ub_16
    平均敏感性: 0.208 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=0.608, 松弛平均比=0.608
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [94] Q_under_lb_9
    平均敏感性: 0.208 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=32824152.241, 松弛平均比=32824152.241
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [95] phi_price_lb_20_0
    平均敏感性: 0.207 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.576, 松弛平均比=0.576
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [96] comp_up_spread_ub_1
    平均敏感性: 0.207 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.576, 松弛平均比=0.576
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [97] comp_up_spread_ub_13
    平均敏感性: 0.207 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.575, 松弛平均比=0.575
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [98] comp_dn_spread_zero_13
    平均敏感性: 0.207 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.574, 松弛平均比=0.574
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [99] c_floor_dn_b_1
    平均敏感性: 0.207 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=63020000.003, 松弛平均比=63020000.003
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [100] phi_price_ub1_15_0
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=632865714.286, 松弛平均比=632865714.286
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [101] phi_price_ub1_1_0
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=632865714.286, 松弛平均比=632865714.286
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [102] phi_price_ub1_8_0
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=632865714.286, 松弛平均比=632865714.286
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [103] c_floor_dn_d_1
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=851265714.286, 松弛平均比=851265714.286
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [104] C6_p_lb_23
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.571, 松弛平均比=0.571
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [105] c_floor_dn_b_20
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=73607142.857, 松弛平均比=73607142.857
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [106] C15_p_ub_clear_7_0
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=12000000.000, 松弛平均比=12000000.000
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [107] C15_p_ub_clear_23_0
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=12000000.000, 松弛平均比=12000000.000
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [108] C15_p_ub_u_23_0
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=12000000.000, 松弛平均比=12000000.000
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [109] C15_p_ub_clear_11_0
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=12000000.000, 松弛平均比=12000000.000
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [110] C15_p_ub_clear_16_0
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=12000000.000, 松弛平均比=12000000.000
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [111] phi_price_ub1_16_0
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=632865714.286, 松弛平均比=632865714.286
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [112] C15_p_ub_clear_15_0
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=12000000.000, 松弛平均比=12000000.000
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [113] C15_p_ub_clear_1_0
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=12000000.000, 松弛平均比=12000000.000
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [114] C15_p_ub_clear_20_0
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=12000000.000, 松弛平均比=12000000.000
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [115] c_floor_dn_d_20
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=840678571.429, 松弛平均比=840678571.429
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [116] phi_price_ub1_20_0
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=622278571.429, 松弛平均比=622278571.429
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 预测场景比真实场景多 1 个时段处于紧约束状态；新增紧约束时段: [0]；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 约束可能过紧，建议适度放宽
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [117] c_floor_dn_d_21
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=423943533.529, 松弛平均比=423943533.529
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [118] c_floor_dn_c_1
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.571, 松弛平均比=0.571
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [119] c_floor_dn_c_20
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.571, 松弛平均比=0.571
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [120] phi_price_lb_15_0
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.571, 松弛平均比=0.571
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [121] phi_price_lb_1_0
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.571, 松弛平均比=0.571
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [122] phi_price_lb_8_0
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.571, 松弛平均比=0.571
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [123] c_cap_up_b_20
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.571, 松弛平均比=0.571
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [124] phi_price_ub2_1_0
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.571, 松弛平均比=0.571
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [125] phi_price_ub2_8_0
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.571, 松弛平均比=0.571
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [126] phi_price_ub2_15_0
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.571, 松弛平均比=0.571
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [127] c_floor_dn_a_1
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.571, 松弛平均比=0.571
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [128] c_floor_dn_a_20
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.571, 松弛平均比=0.571
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [129] C14b_marginal_unique_1
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.571, 松弛平均比=0.571
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [130] C14b_marginal_unique_20
    平均敏感性: 0.206 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.571, 松弛平均比=0.571
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [131] w_comp_dn_link_0
    平均敏感性: 0.206 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=1.659, 松弛平均比=1.659
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [132] phi_price_ub2_9_0
    平均敏感性: 0.205 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.571, 松弛最大比=0.570, 松弛平均比=0.570
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 真实场景比预测场景多 1 个时段处于紧约束状态；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 预测误差掩盖了该约束的必要性，建议增加安全裕量
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [133] b_dev_pos_a_3
    平均敏感性: 0.205 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.143, 松弛最大比=32240848.972, 松弛平均比=32240848.972
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [134] comp_dn_spread_lb_8
    平均敏感性: 0.205 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=17678570.492, 松弛平均比=17678570.492
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [135] Q_under_lb_5
    平均敏感性: 0.205 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=26537253.114, 松弛平均比=26537253.114
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [136] w_comp_dn_link_23
    平均敏感性: 0.203 | 最大敏感性: 0.289 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.678, 松弛平均比=0.678
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [137] C17b_p_rt_inc_ub2_13
    平均敏感性: 0.203 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=35402787.924, 松弛平均比=35402787.924
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [138] C17b_p_rt_ub_u_13
    平均敏感性: 0.203 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.286, 松弛最大比=35402787.924, 松弛平均比=35402787.924
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [139] w_comp_dn_link_12
    平均敏感性: 0.202 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=1.821, 松弛平均比=1.821
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [140] comp_up_spread_lb_21
    平均敏感性: 0.201 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=63107141.623, 松弛平均比=63107141.623
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [141] Q_over_ub_sign_15
    平均敏感性: 0.201 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=88982999.901, 松弛平均比=88982999.901
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [142] w_comp_dn_link_13
    平均敏感性: 0.200 | 最大敏感性: 0.288 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.665, 松弛平均比=0.665
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [143] w_comp_dn_link_22
    平均敏感性: 0.198 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=2.524, 松弛平均比=2.524
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [144] w_comp_up_link_5
    平均敏感性: 0.198 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=9.001, 松弛平均比=9.001
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [145] c_floor_dn_b_16
    平均敏感性: 0.197 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=46420000.202, 松弛平均比=46420000.202
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [146] Q_over_lb_3
    平均敏感性: 0.197 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=0.829, 松弛平均比=0.829
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [147] comp_up_spread_lb_12
    平均敏感性: 0.197 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=0.681, 松弛平均比=0.681
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [148] y_dn_b_6
    平均敏感性: 0.197 | 最大敏感性: 0.279 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=0.657, 松弛平均比=0.657
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [149] w_comp_up_link_11
    平均敏感性: 0.195 | 最大敏感性: 0.300 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.000, 松弛最大比=2.962, 松弛平均比=2.962
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

  [150] c_cap_up_b_1
    平均敏感性: 0.195 | 最大敏感性: 0.360 | 主导优先级: 高
    覆盖时段数: 7 | 平均 |目标值差异|: 75,586.95
    平均变化: 对偶最大=0.000, 对偶平均=0.000, 活跃集=0.429, 松弛最大比=0.563, 松弛平均比=0.563
    优先级计数: 高=0, 中=0, 低=7
    代表性诊断: 敏感性较低；LP 固定后无法获取对偶乘子，敏感性仅依据活跃集与松弛量变化估算
    代表性建议: 当前阶段暂无建议
    示例时段: ['20240908', '20240915', '20240909', '20240917', '20240910']

============================================================
