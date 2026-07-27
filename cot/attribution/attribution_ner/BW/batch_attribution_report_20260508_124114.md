
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (28 periods)
  20250201: objective_diff=+2,035,568.45, top_constraint=C13_en_lb_BW01_t14_f2, worst_forecast=P_E_hat
  20250202: objective_diff=+1,629,667.22, top_constraint=C13_en_lb_BW01_t10_f2, worst_forecast=P_E_hat
  20250203: objective_diff=+2,799,822.29, top_constraint=C13_en_lb_BW01_t18_f2, worst_forecast=P_E_hat
  20250204: objective_diff=+698,663.64, top_constraint=C14_en_ub_BW02_t26_f6, worst_forecast=P_E_hat
  20250205: objective_diff=+1,920,304.46, top_constraint=C14_en_ub_BW01_t33_f6, worst_forecast=P_E_hat
  20250206: objective_diff=+1,942,176.89, top_constraint=C13_en_lb_BW01_t18_f2, worst_forecast=P_E_hat
  20250207: objective_diff=+2,502,867.33, top_constraint=C13_en_lb_BW01_t19_f2, worst_forecast=P_E_hat
  20250208: objective_diff=+1,950,093.53, top_constraint=C13_en_lb_BW01_t15_f2, worst_forecast=P_E_hat
  20250209: objective_diff=+1,015,981.07, top_constraint=C13_en_lb_BW01_t14_f2, worst_forecast=P_E_hat
  20250210: objective_diff=+2,054,737.03, top_constraint=C13_en_lb_BW01_t29_f2, worst_forecast=P_E_hat
  20250211: objective_diff=+1,341,708.30, top_constraint=C13_en_lb_BW01_t20_f2, worst_forecast=P_E_hat
  20250212: objective_diff=+2,000,234.53, top_constraint=C13_en_lb_BW01_t20_f2, worst_forecast=P_E_hat
  20250213: objective_diff=+1,166,592.57, top_constraint=C13_en_lb_BW01_t17_f3, worst_forecast=P_E_hat
  20250214: objective_diff=+1,854,707.57, top_constraint=C14_en_ub_BW01_t15_f6, worst_forecast=P_E_hat
  20250215: objective_diff=+1,486,204.31, top_constraint=C13_en_lb_BW01_t17_f2, worst_forecast=P_E_hat
  20250216: objective_diff=+1,420,156.26, top_constraint=C12_AS_cap_BW01_t0_f0, worst_forecast=P_E_hat
  20250217: objective_diff=+1,233,302.98, top_constraint=C13_en_lb_BW01_t30_f2, worst_forecast=P_E_hat
  20250218: objective_diff=+1,553,625.48, top_constraint=C13_en_lb_BW01_t17_f2, worst_forecast=P_E_hat
  20250219: objective_diff=+1,453,046.20, top_constraint=C13_en_lb_BW01_t17_f2, worst_forecast=P_E_hat
  20250220: objective_diff=+408,492.01, top_constraint=C12_AS_cap_BW01_t0_f0, worst_forecast=P_E_hat
  20250221: objective_diff=+797,389.60, top_constraint=C13_en_lb_BW01_t0_f2, worst_forecast=P_E_hat
  20250222: objective_diff=+746,174.72, top_constraint=C12_AS_cap_BW01_t0_f0, worst_forecast=P_E_hat
  20250223: objective_diff=+1,108,368.98, top_constraint=C12_AS_cap_BW01_t0_f0, worst_forecast=P_E_hat
  20250224: objective_diff=+1,514,755.42, top_constraint=C13_en_lb_BW01_t17_f3, worst_forecast=P_E_hat
  20250225: objective_diff=+1,204,654.13, top_constraint=C13_en_lb_BW01_t18_f2, worst_forecast=P_E_hat
  20250226: objective_diff=+724,840.35, top_constraint=C13_en_lb_BW01_t17_f2, worst_forecast=P_E_hat
  20250227: objective_diff=+1,766,094.52, top_constraint=C13_en_lb_BW01_t18_f2, worst_forecast=P_E_hat
  20250228: objective_diff=+1,969,107.01, top_constraint=C13_en_lb_BW01_t18_f2, worst_forecast=P_E_hat

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[High-Frequency Sensitive Constraints Across Periods] (28 periods)

[Objective Difference Statistics]
  Mean: +1510690.60
  Standard deviation: 568804.57
  Max: +2799822.29
  Min: +408492.01

[Batch Forecast Bias Summary]
  P_E_hat: avg_MAE=38.04, avg_RMSE=43.43, avg_MBE=-34.90, normal_ratio=0.18, heavy_tail_ratio=0.96, worst_grade=INVALID

[Pooled Forecast-vs-Actual Statistical Analysis Across All Periods]

[Forecast Error Statistics]
  P_E_hat: MAE=38.04, bias=-34.90, MAPE=104.7%

[Forecast-vs-Actual Bias Statistical Analysis]
  Features analyzed: 1
  Worst feature by RMSE: P_E_hat (RMSE=44.27)
  Non-normal features: ['P_E_hat']
  Heavy-tail features: ['P_E_hat']
  Unreliable features: ['P_E_hat']
  Showing top 1 of 1 feature bias reports

  [Feature] P_E_hat
    Accuracy: MAE=38.04, RMSE=44.27, MAPE=104.66%, MBE=-34.90, R2=0.951
    Distribution: std=27.23, skew=+0.12, kurtosis=+3.06, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-79.98, P50=-34.64, P95=5.58, heavy_tail=True (extreme_ratio=18.08%)
    Temporal: serial_corr=True, trend=退化 (+82.60)
    Conditional: high_vol_mape=0.00%, calm_mape=104.66%, direction_acc=77.46%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

[Batch Summary Rows]

  Period: 20250201
    objective_pred: 512632
    objective_true: 2.5482e+06
    objective_diff: 2.03557e+06
    objective_diff_pct: 397.08
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13_en_lb_BW01_t14_f2
    top_sensitivity_score: 0.36
    total_binding_change: 1777
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 52.25
    overall_diagnosis: P_E_hat has the largest systematic bias (-50.86) and is the main trigger of constraint sensitivity
    top1_constraint: C13_en_lb_BW01_t14_f2
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13_en_lb_BW01_t14_f4
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13_en_lb_BW01_t14_f6
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250202
    objective_pred: 396283
    objective_true: 2.02595e+06
    objective_diff: 1.62967e+06
    objective_diff_pct: 411.24
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13_en_lb_BW01_t10_f2
    top_sensitivity_score: 0.36
    total_binding_change: 1297
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 43.36
    overall_diagnosis: P_E_hat has the largest systematic bias (-42.94) and is the main trigger of constraint sensitivity
    top1_constraint: C13_en_lb_BW01_t10_f2
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13_en_lb_BW01_t10_f4
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13_en_lb_BW01_t10_f6
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250203
    objective_pred: 1.82901e+06
    objective_true: 4.62883e+06
    objective_diff: 2.79982e+06
    objective_diff_pct: 153.08
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13_en_lb_BW01_t18_f2
    top_sensitivity_score: 0.36
    total_binding_change: 1507
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 50.98
    overall_diagnosis: P_E_hat has the largest systematic bias (-50.98) and is the main trigger of constraint sensitivity
    top1_constraint: C13_en_lb_BW01_t18_f2
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13_en_lb_BW01_t18_f4
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13_en_lb_BW01_t18_f6
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250204
    objective_pred: 7.32959e+06
    objective_true: 8.02825e+06
    objective_diff: 698664
    objective_diff_pct: 9.53
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C14_en_ub_BW02_t26_f6
    top_sensitivity_score: 0.36
    total_binding_change: 843
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 28.11
    overall_diagnosis: P_E_hat has the largest systematic bias (-12.30) and is the main trigger of constraint sensitivity
    top1_constraint: C14_en_ub_BW02_t26_f6
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C14_en_ub_BW03_t26_f6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C14_en_ub_BW04_t16_f6
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250205
    objective_pred: 1.22725e+07
    objective_true: 1.41928e+07
    objective_diff: 1.9203e+06
    objective_diff_pct: 15.65
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C14_en_ub_BW01_t33_f6
    top_sensitivity_score: 0.36
    total_binding_change: 1272
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 42.26
    overall_diagnosis: P_E_hat has the largest systematic bias (-31.22) and is the main trigger of constraint sensitivity
    top1_constraint: C14_en_ub_BW01_t33_f6
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C14_en_ub_BW01_t47_f6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C14_en_ub_BW02_t14_f6
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250206
    objective_pred: 4.89011e+06
    objective_true: 6.83229e+06
    objective_diff: 1.94218e+06
    objective_diff_pct: 39.72
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13_en_lb_BW01_t18_f2
    top_sensitivity_score: 0.36
    total_binding_change: 814
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 44.41
    overall_diagnosis: P_E_hat has the largest systematic bias (-35.78) and is the main trigger of constraint sensitivity
    top1_constraint: C13_en_lb_BW01_t18_f2
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13_en_lb_BW01_t18_f4
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13_en_lb_BW01_t18_f6
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250207
    objective_pred: 3.12448e+06
    objective_true: 5.62734e+06
    objective_diff: 2.50287e+06
    objective_diff_pct: 80.11
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13_en_lb_BW01_t19_f2
    top_sensitivity_score: 0.36
    total_binding_change: 1289
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 52.37
    overall_diagnosis: P_E_hat has the largest systematic bias (-47.95) and is the main trigger of constraint sensitivity
    top1_constraint: C13_en_lb_BW01_t19_f2
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13_en_lb_BW01_t19_f4
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13_en_lb_BW01_t19_f6
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250208
    objective_pred: 4.34736e+06
    objective_true: 6.29745e+06
    objective_diff: 1.95009e+06
    objective_diff_pct: 44.86
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13_en_lb_BW01_t15_f2
    top_sensitivity_score: 0.36
    total_binding_change: 2096
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 41.71
    overall_diagnosis: P_E_hat has the largest systematic bias (-41.07) and is the main trigger of constraint sensitivity
    top1_constraint: C13_en_lb_BW01_t15_f2
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13_en_lb_BW01_t15_f4
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13_en_lb_BW01_t15_f6
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250209
    objective_pred: 4229.27
    objective_true: 1.02021e+06
    objective_diff: 1.01598e+06
    objective_diff_pct: 24022.6
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13_en_lb_BW01_t14_f2
    top_sensitivity_score: 0.36
    total_binding_change: 1192
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 28.13
    overall_diagnosis: P_E_hat has the largest systematic bias (-27.00) and is the main trigger of constraint sensitivity
    top1_constraint: C13_en_lb_BW01_t14_f2
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13_en_lb_BW01_t14_f4
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13_en_lb_BW01_t14_f6
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250210
    objective_pred: 1.31696e+06
    objective_true: 3.3717e+06
    objective_diff: 2.05474e+06
    objective_diff_pct: 156.02
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13_en_lb_BW01_t29_f2
    top_sensitivity_score: 0.36
    total_binding_change: 1782
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 39.21
    overall_diagnosis: P_E_hat has the largest systematic bias (-36.42) and is the main trigger of constraint sensitivity
    top1_constraint: C13_en_lb_BW01_t29_f2
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13_en_lb_BW01_t29_f4
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13_en_lb_BW01_t29_f6
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250211
    objective_pred: 1.96865e+06
    objective_true: 3.31036e+06
    objective_diff: 1.34171e+06
    objective_diff_pct: 68.15
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13_en_lb_BW01_t20_f2
    top_sensitivity_score: 0.36
    total_binding_change: 1398
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 32.21
    overall_diagnosis: P_E_hat has the largest systematic bias (-26.70) and is the main trigger of constraint sensitivity
    top1_constraint: C13_en_lb_BW01_t20_f2
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13_en_lb_BW01_t20_f4
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13_en_lb_BW01_t20_f6
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250212
    objective_pred: 2.19853e+06
    objective_true: 4.19877e+06
    objective_diff: 2.00023e+06
    objective_diff_pct: 90.98
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13_en_lb_BW01_t20_f2
    top_sensitivity_score: 0.36
    total_binding_change: 1261
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 37.2
    overall_diagnosis: P_E_hat has the largest systematic bias (-36.24) and is the main trigger of constraint sensitivity
    top1_constraint: C13_en_lb_BW01_t20_f2
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13_en_lb_BW01_t20_f4
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13_en_lb_BW01_t20_f6
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250213
    objective_pred: 1.46086e+06
    objective_true: 2.62745e+06
    objective_diff: 1.16659e+06
    objective_diff_pct: 79.86
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13_en_lb_BW01_t17_f3
    top_sensitivity_score: 0.36
    total_binding_change: 1272
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 29.11
    overall_diagnosis: P_E_hat has the largest systematic bias (-23.71) and is the main trigger of constraint sensitivity
    top1_constraint: C13_en_lb_BW01_t17_f3
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13_en_lb_BW01_t17_f5
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13_en_lb_BW01_t17_f7
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250214
    objective_pred: 1.99526e+06
    objective_true: 3.84997e+06
    objective_diff: 1.85471e+06
    objective_diff_pct: 92.96
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C14_en_ub_BW01_t15_f6
    top_sensitivity_score: 0.36
    total_binding_change: 1579
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 34.21
    overall_diagnosis: P_E_hat has the largest systematic bias (-30.52) and is the main trigger of constraint sensitivity
    top1_constraint: C14_en_ub_BW01_t15_f6
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C14_en_ub_BW01_t45_f6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C14_en_ub_BW02_t15_f6
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250215
    objective_pred: 280579
    objective_true: 1.76678e+06
    objective_diff: 1.4862e+06
    objective_diff_pct: 529.69
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13_en_lb_BW01_t17_f2
    top_sensitivity_score: 0.36
    total_binding_change: 1360
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 36.59
    overall_diagnosis: P_E_hat has the largest systematic bias (-35.87) and is the main trigger of constraint sensitivity
    top1_constraint: C13_en_lb_BW01_t17_f2
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13_en_lb_BW01_t17_f4
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13_en_lb_BW01_t17_f6
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250216
    objective_pred: -0
    objective_true: 1.42016e+06
    objective_diff: 1.42016e+06
    objective_diff_pct: 1.42016e+14
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C12_AS_cap_BW01_t0_f0
    top_sensitivity_score: 0.36
    total_binding_change: 4064
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 49.87
    overall_diagnosis: P_E_hat has the largest systematic bias (-48.73) and is the main trigger of constraint sensitivity
    top1_constraint: C12_AS_cap_BW01_t0_f0
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C12_AS_cap_BW01_t0_f1
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C12_AS_cap_BW01_t0_f2
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250217
    objective_pred: 599907
    objective_true: 1.83321e+06
    objective_diff: 1.2333e+06
    objective_diff_pct: 205.58
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13_en_lb_BW01_t30_f2
    top_sensitivity_score: 0.36
    total_binding_change: 1257
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 38.23
    overall_diagnosis: P_E_hat has the largest systematic bias (-33.98) and is the main trigger of constraint sensitivity
    top1_constraint: C13_en_lb_BW01_t30_f2
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13_en_lb_BW01_t30_f4
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13_en_lb_BW01_t30_f6
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250218
    objective_pred: 700185
    objective_true: 2.25381e+06
    objective_diff: 1.55363e+06
    objective_diff_pct: 221.89
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13_en_lb_BW01_t17_f2
    top_sensitivity_score: 0.36
    total_binding_change: 1401
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 41.55
    overall_diagnosis: P_E_hat has the largest systematic bias (-39.73) and is the main trigger of constraint sensitivity
    top1_constraint: C13_en_lb_BW01_t17_f2
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13_en_lb_BW01_t17_f4
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13_en_lb_BW01_t17_f6
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250219
    objective_pred: 192995
    objective_true: 1.64604e+06
    objective_diff: 1.45305e+06
    objective_diff_pct: 752.89
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13_en_lb_BW01_t17_f2
    top_sensitivity_score: 0.36
    total_binding_change: 1832
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 39.18
    overall_diagnosis: P_E_hat has the largest systematic bias (-39.11) and is the main trigger of constraint sensitivity
    top1_constraint: C13_en_lb_BW01_t17_f2
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13_en_lb_BW01_t17_f4
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13_en_lb_BW01_t17_f6
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250220
    objective_pred: -0
    objective_true: 408492
    objective_diff: 408492
    objective_diff_pct: 4.08492e+13
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C12_AS_cap_BW01_t0_f0
    top_sensitivity_score: 0.36
    total_binding_change: 4820
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 33.82
    overall_diagnosis: P_E_hat has the largest systematic bias (-33.82) and is the main trigger of constraint sensitivity
    top1_constraint: C12_AS_cap_BW01_t0_f0
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C12_AS_cap_BW01_t0_f1
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C12_AS_cap_BW01_t0_f2
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250221
    objective_pred: 61332.7
    objective_true: 858722
    objective_diff: 797390
    objective_diff_pct: 1300.1
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13_en_lb_BW01_t0_f2
    top_sensitivity_score: 0.36
    total_binding_change: 1262
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 21.39
    overall_diagnosis: P_E_hat has the largest systematic bias (-20.40) and is the main trigger of constraint sensitivity
    top1_constraint: C13_en_lb_BW01_t0_f2
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13_en_lb_BW01_t0_f4
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13_en_lb_BW01_t0_f6
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250222
    objective_pred: -0
    objective_true: 746175
    objective_diff: 746175
    objective_diff_pct: 7.46175e+13
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C12_AS_cap_BW01_t0_f0
    top_sensitivity_score: 0.36
    total_binding_change: 4527
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 29.56
    overall_diagnosis: P_E_hat has the largest systematic bias (-27.77) and is the main trigger of constraint sensitivity
    top1_constraint: C12_AS_cap_BW01_t0_f0
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C12_AS_cap_BW01_t0_f1
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C12_AS_cap_BW01_t0_f2
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250223
    objective_pred: -0
    objective_true: 1.10837e+06
    objective_diff: 1.10837e+06
    objective_diff_pct: 1.10837e+14
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C12_AS_cap_BW01_t0_f0
    top_sensitivity_score: 0.36
    total_binding_change: 4420
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 41.58
    overall_diagnosis: P_E_hat has the largest systematic bias (-40.21) and is the main trigger of constraint sensitivity
    top1_constraint: C12_AS_cap_BW01_t0_f0
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C12_AS_cap_BW01_t0_f1
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C12_AS_cap_BW01_t0_f2
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250224
    objective_pred: 282657
    objective_true: 1.79741e+06
    objective_diff: 1.51476e+06
    objective_diff_pct: 535.9
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13_en_lb_BW01_t17_f3
    top_sensitivity_score: 0.36
    total_binding_change: 1091
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 40.45
    overall_diagnosis: P_E_hat has the largest systematic bias (-39.04) and is the main trigger of constraint sensitivity
    top1_constraint: C13_en_lb_BW01_t17_f3
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13_en_lb_BW01_t17_f5
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13_en_lb_BW01_t20_f7
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250225
    objective_pred: 265845
    objective_true: 1.4705e+06
    objective_diff: 1.20465e+06
    objective_diff_pct: 453.14
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13_en_lb_BW01_t18_f2
    top_sensitivity_score: 0.36
    total_binding_change: 1526
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 33.37
    overall_diagnosis: P_E_hat has the largest systematic bias (-33.37) and is the main trigger of constraint sensitivity
    top1_constraint: C13_en_lb_BW01_t18_f2
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13_en_lb_BW01_t18_f4
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13_en_lb_BW01_t18_f6
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250226
    objective_pred: 1.26983e+06
    objective_true: 1.99467e+06
    objective_diff: 724840
    objective_diff_pct: 57.08
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13_en_lb_BW01_t17_f2
    top_sensitivity_score: 0.36
    total_binding_change: 990
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 25.13
    overall_diagnosis: P_E_hat has the largest systematic bias (-18.64) and is the main trigger of constraint sensitivity
    top1_constraint: C13_en_lb_BW01_t17_f2
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13_en_lb_BW01_t17_f4
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13_en_lb_BW01_t17_f6
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250227
    objective_pred: 2.45821e+06
    objective_true: 4.22431e+06
    objective_diff: 1.76609e+06
    objective_diff_pct: 71.84
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13_en_lb_BW01_t18_f2
    top_sensitivity_score: 0.36
    total_binding_change: 1127
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 35.24
    overall_diagnosis: P_E_hat has the largest systematic bias (-33.65) and is the main trigger of constraint sensitivity
    top1_constraint: C13_en_lb_BW01_t18_f2
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13_en_lb_BW01_t18_f3
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13_en_lb_BW01_t18_f4
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250228
    objective_pred: 2.05897e+06
    objective_true: 4.02808e+06
    objective_diff: 1.96911e+06
    objective_diff_pct: 95.64
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C13_en_lb_BW01_t18_f2
    top_sensitivity_score: 0.36
    total_binding_change: 1134
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 43.69
    overall_diagnosis: P_E_hat has the largest systematic bias (-39.32) and is the main trigger of constraint sensitivity
    top1_constraint: C13_en_lb_BW01_t18_f2
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C13_en_lb_BW01_t18_f4
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C13_en_lb_BW01_t18_f6
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

[Detailed Attribution Reports for Top 6 Objective-Impact Periods]

------------------------------------------------------------
Detailed Attribution Report for Period 20250203 (|objective_diff|=2,799,822.29)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 1,829,006.79
  Actual scenario: 4,628,829.08
  Difference: +2,799,822.29 (+153.1%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C13_en_lb_BW01_t18_f2
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C13_en_lb_BW01_t18_f4
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C13_en_lb_BW01_t18_f6
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C13_en_lb_BW01_t19_f2
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C13_en_lb_BW01_t19_f4
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

[Decision Change Attribution]

  p_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 0.40
    Dominant constraint: unknown (contribution 0.0%)

  u:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  v:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  w:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 495.00, mean change: 173.26
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 12224.74, mean change: 4536.62
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 4.02
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.28
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 2571 suggestions

  🟢 [LOW] C13_en_lb_BW01_t18_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t18_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t18_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t18_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t18_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t18_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t19_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t19_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t20_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t20_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t18_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t18_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t18_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t18_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t18_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t18_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t18_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t18_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t18_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t18_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t18_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t18_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t18_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t18_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t18_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t18_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t18_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t18_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C14_en_ub_BW02_t47_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C14_en_ub_BW02_t47_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C14_en_ub_BW03_t47_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C14_en_ub_BW03_t47_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C14_en_ub_BW04_t47_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C14_en_ub_BW04_t47_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t17_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t17_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t17_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t17_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t18_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t18_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t18_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t18_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t18_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t18_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t19_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t19_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t19_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t19_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t20_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t20_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t21_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t21_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t22_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t22_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t22_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t22_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t22_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t22_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t23_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t23_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t23_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t23_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t23_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t25_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t25_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t27_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t27_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t27_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t27_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t27_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t27_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW02_t17_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW02_t17_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW02_t17_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW02_t17_f5 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-50.98) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250207 (|objective_diff|=2,502,867.33)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 3,124,476.58
  Actual scenario: 5,627,343.90
  Difference: +2,502,867.33 (+80.1%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C13_en_lb_BW01_t19_f2
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C13_en_lb_BW01_t19_f4
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C13_en_lb_BW01_t19_f6
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C13_en_lb_BW01_t20_f2
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C13_en_lb_BW01_t20_f4
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

[Decision Change Attribution]

  p_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 0.34
    Dominant constraint: unknown (contribution 0.0%)

  u:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  v:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  w:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 515.00, mean change: 148.53
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 12936.33, mean change: 3879.47
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 3.41
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.22
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 2176 suggestions

  🟢 [LOW] C13_en_lb_BW01_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t19_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t19_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t19_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t19_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t19_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t19_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t20_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t20_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t20_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t20_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t21_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t21_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t22_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t22_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t22_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t22_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t22_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t22_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t23_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t23_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t23_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t23_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t23_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t25_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t25_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t27_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t27_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t27_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t27_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t27_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t27_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C14_en_ub_BW04_t32_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C14_en_ub_BW04_t32_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t19_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t19_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t19_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t19_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t19_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t19_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t20_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t20_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t20_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t20_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t21_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t21_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t22_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t22_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t22_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t22_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t22_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t22_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t23_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t23_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t23_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t23_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t23_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t24_f7 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-47.95) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250210 (|objective_diff|=2,054,737.03)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 1,316,964.95
  Actual scenario: 3,371,701.98
  Difference: +2,054,737.03 (+156.0%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C13_en_lb_BW01_t29_f2
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C13_en_lb_BW01_t29_f4
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C13_en_lb_BW01_t29_f6
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C13_en_lb_BW01_t33_f2
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C13_en_lb_BW01_t33_f4
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

[Decision Change Attribution]

  p_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 0.53
    Dominant constraint: unknown (contribution 0.0%)

  u:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  v:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  w:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 432.00, mean change: 158.76
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 11305.95, mean change: 4431.11
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 5.33
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.36
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 3578 suggestions

  🟢 [LOW] C13_en_lb_BW01_t29_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t29_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t29_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t29_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t29_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t29_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t33_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t33_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t33_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t33_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t33_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t33_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t29_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t29_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t29_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t29_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t29_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t29_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t33_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t33_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t33_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t33_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t33_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t33_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t29_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t29_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t29_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t29_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t29_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t29_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t33_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t33_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t33_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t33_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t33_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t33_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t29_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t29_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t29_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t29_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t29_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t29_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t32_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t32_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t32_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t32_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t32_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t32_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t33_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t33_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t33_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t33_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t33_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t33_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C14_en_ub_BW01_t10_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C14_en_ub_BW01_t10_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C14_en_ub_BW01_t12_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C14_en_ub_BW01_t12_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C14_en_ub_BW01_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C14_en_ub_BW01_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C14_en_ub_BW02_t13_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C14_en_ub_BW02_t13_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C14_en_ub_BW02_t13_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C14_en_ub_BW02_t13_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C14_en_ub_BW02_t13_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C14_en_ub_BW02_t13_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C14_en_ub_BW03_t13_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C14_en_ub_BW03_t13_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C14_en_ub_BW03_t13_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C14_en_ub_BW03_t13_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C14_en_ub_BW03_t13_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C14_en_ub_BW03_t13_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C14_en_ub_BW04_t13_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C14_en_ub_BW04_t13_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C14_en_ub_BW04_t13_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C14_en_ub_BW04_t13_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C14_en_ub_BW04_t13_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C14_en_ub_BW04_t13_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t29_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t29_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t29_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t29_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t29_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t29_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t32_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t32_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t32_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t32_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t33_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t33_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t33_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t33_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t33_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t33_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW02_t29_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW02_t29_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW02_t29_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW02_t29_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW02_t29_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW02_t29_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW02_t32_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW02_t32_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW02_t32_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW02_t32_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW02_t33_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW02_t33_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW02_t33_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW02_t33_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW02_t33_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW02_t33_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW03_t29_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW03_t29_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW03_t29_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW03_t29_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW03_t29_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW03_t29_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW03_t32_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW03_t32_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW03_t32_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW03_t32_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW03_t33_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW03_t33_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW03_t33_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW03_t33_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW03_t33_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW03_t33_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW04_t29_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW04_t29_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW04_t29_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW04_t29_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW04_t29_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW04_t29_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW04_t32_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW04_t32_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW04_t32_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW04_t32_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW04_t32_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW04_t32_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW04_t33_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW04_t33_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW04_t33_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW04_t33_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW04_t33_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW04_t33_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t0_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t0_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t0_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t0_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t0_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t0_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t11_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t11_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t11_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t11_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t11_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t11_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t14_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t14_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t14_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t14_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t14_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t14_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t15_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t15_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t17_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t17_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t17_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t17_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t17_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t17_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t18_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t18_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t18_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t18_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t18_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t18_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t1_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t1_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t1_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t1_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t1_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t1_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t2_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t2_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t2_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t2_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t2_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t2_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t31_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t31_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t31_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t31_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t31_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t31_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t35_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t35_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t35_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t35_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t35_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t35_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t36_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t36_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t36_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t36_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t36_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t36_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t37_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t37_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t37_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t37_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t37_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t37_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t38_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t38_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t38_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t38_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t38_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t38_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t3_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t3_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t3_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t3_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t3_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t3_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t41_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t41_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t41_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t41_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t41_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t41_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t42_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t42_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t42_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t42_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t42_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t42_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t43_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t43_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t43_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t43_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t43_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t43_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t44_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t44_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t44_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t44_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t44_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t44_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t45_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t45_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t45_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t45_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t45_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t45_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t46_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t46_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t46_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t46_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t46_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t46_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t47_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t47_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t47_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t47_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t47_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t47_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t4_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t4_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t4_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t4_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t4_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t4_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t5_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t5_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t5_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t5_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t5_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t5_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t6_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t6_f2 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-36.42) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250201 (|objective_diff|=2,035,568.45)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 512,631.51
  Actual scenario: 2,548,199.95
  Difference: +2,035,568.45 (+397.1%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C13_en_lb_BW01_t14_f2
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C13_en_lb_BW01_t14_f4
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C13_en_lb_BW01_t14_f6
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C13_en_lb_BW01_t15_f2
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C13_en_lb_BW01_t15_f4
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

[Decision Change Attribution]

  p_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 0.46
    Dominant constraint: unknown (contribution 0.0%)

  u:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  v:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  w:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 476.20, mean change: 234.66
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 11462.22, mean change: 5824.92
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 4.58
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.31
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 2962 suggestions

  🟢 [LOW] C13_en_lb_BW01_t14_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t14_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t14_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t14_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t14_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t14_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t15_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t15_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t24_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t24_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t28_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t28_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t28_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t28_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t29_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t29_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t29_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t29_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t29_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t29_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t30_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t30_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t31_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t31_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t31_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t31_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t31_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t31_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t32_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t32_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t32_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t32_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t32_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t32_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t33_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t33_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t33_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t33_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t33_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t33_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t14_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t14_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t14_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t14_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t14_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t14_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t15_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t15_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t24_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t24_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t28_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t28_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t28_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t28_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t29_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t29_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t29_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t29_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t29_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t29_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t30_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t30_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t31_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t31_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t31_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t31_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t31_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t31_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t32_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t32_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t32_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t32_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t32_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t32_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t33_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t33_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t33_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t33_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t33_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t33_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t14_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t14_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t14_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t14_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t14_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t14_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t15_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t15_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t24_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t24_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t28_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t28_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t28_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t28_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t29_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t29_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t29_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t29_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t29_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t29_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t30_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t30_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t31_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t31_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t31_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t31_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t31_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t31_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t32_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t32_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t32_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t32_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t32_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t32_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t33_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t33_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t33_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t33_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t33_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t33_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t34_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t34_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t34_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t34_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t34_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t34_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t14_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t14_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t14_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t14_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t14_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t14_f6 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-50.86) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250212 (|objective_diff|=2,000,234.53)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 2,198,532.21
  Actual scenario: 4,198,766.74
  Difference: +2,000,234.53 (+91.0%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C13_en_lb_BW01_t20_f2
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C13_en_lb_BW01_t20_f4
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C13_en_lb_BW01_t20_f6
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C13_en_lb_BW01_t21_f2
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C13_en_lb_BW01_t21_f4
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

[Decision Change Attribution]

  p_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 0.36
    Dominant constraint: unknown (contribution 0.0%)

  u:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  v:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  w:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 386.20, mean change: 95.98
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 8787.76, mean change: 2474.68
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 3.55
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.23
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 2297 suggestions

  🟢 [LOW] C13_en_lb_BW01_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t24_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t24_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t24_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t24_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t18_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t18_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t18_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t18_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t18_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t18_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t19_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t19_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t19_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t19_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t19_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t19_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t20_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t20_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t20_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t20_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t21_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t21_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t22_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t22_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t22_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t22_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t22_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t22_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t23_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t23_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t23_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t23_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t23_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t24_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t24_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t25_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t25_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t27_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t27_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t27_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t27_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t27_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t27_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t18_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t18_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t18_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t18_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t18_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t18_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t19_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t19_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t19_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t19_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t19_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t19_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t20_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t20_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t20_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t20_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t21_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t21_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t22_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t22_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t22_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t22_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t22_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t22_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t23_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t23_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t23_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t23_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t23_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t24_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t24_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t25_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t25_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t27_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t27_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t27_f4 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-36.24) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250228 (|objective_diff|=1,969,107.01)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 2,058,973.09
  Actual scenario: 4,028,080.10
  Difference: +1,969,107.01 (+95.6%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C13_en_lb_BW01_t18_f2
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C13_en_lb_BW01_t18_f4
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C13_en_lb_BW01_t18_f6
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C13_en_lb_BW01_t19_f2
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C13_en_lb_BW01_t19_f4
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

[Decision Change Attribution]

  p_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 0.31
    Dominant constraint: unknown (contribution 0.0%)

  u:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  v:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  w:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 393.42, mean change: 79.66
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 10539.75, mean change: 2152.79
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 3.11
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.21
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 2082 suggestions

  🟢 [LOW] C13_en_lb_BW01_t18_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t18_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t18_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t18_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t18_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t18_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW01_t28_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW01_t28_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t18_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t18_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t18_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t18_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t18_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t18_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW02_t28_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW02_t28_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t18_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t18_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t18_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t18_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t18_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t18_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t18_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t18_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t18_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t18_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t18_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t18_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t19_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t19_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t19_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t19_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t19_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t19_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t20_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t20_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t20_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t20_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t21_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t21_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t22_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t22_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t22_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t22_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t22_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t22_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t23_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t23_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t23_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t23_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t23_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t25_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t25_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t27_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t27_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t27_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t27_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t27_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t27_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t28_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t28_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t28_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t28_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t28_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t28_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW03_t28_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW03_t28_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t18_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t18_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t18_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t18_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t18_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t18_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t18_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t18_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t18_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t18_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t18_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t18_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t19_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t19_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t19_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t19_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t19_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t19_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t20_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t20_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t20_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t20_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t21_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t21_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t22_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t22_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t22_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t22_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t22_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t22_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t23_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t23_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t23_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t23_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t23_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t25_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t25_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t27_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t27_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t27_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t27_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t27_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t27_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t28_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t28_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t28_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t28_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t28_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t28_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_en_lb_BW04_t28_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_en_lb_BW04_t28_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C14_en_ub_BW01_t11_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C14_en_ub_BW01_t11_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t18_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t18_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t18_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t18_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t18_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t18_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t19_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t19_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t19_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t19_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t19_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t19_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t27_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t27_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t27_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t27_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t27_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t27_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t28_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t28_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t28_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t28_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW01_t28_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW01_t28_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW02_t18_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW02_t18_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW02_t18_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW02_t18_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW02_t18_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW02_t18_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW02_t19_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW02_t19_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW02_t19_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW02_t19_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW02_t19_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW02_t19_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW02_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW02_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW02_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW02_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW02_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW02_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW02_t27_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW02_t27_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW02_t27_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW02_t27_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW02_t27_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW02_t27_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW02_t28_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW02_t28_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW02_t28_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW02_t28_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_AS_z_BW02_t28_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_AS_z_BW02_t28_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t10_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t10_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t10_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t10_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t10_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t10_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t14_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t14_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C16_raise_ramp_BW01_t14_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_raise_ramp_BW01_t14_f4 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-39.32) and is the main trigger of constraint sensitivity

[Top 150 Constraint Attribution Report Across Remaining Periods]
  Aggregated from 22 remaining periods; showing top 150 of 14176 constraints by average sensitivity.

  [1] C1b_QE_ub_BW02_t2
    Average sensitivity: 0.329 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=3636364.388, slack_mean_ratio=3636364.388
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [2] C1b_QE_ub_BW03_t2
    Average sensitivity: 0.329 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=3636364.388, slack_mean_ratio=3636364.388
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [3] C1b_QE_ub_BW04_t2
    Average sensitivity: 0.326 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=3636364.385, slack_mean_ratio=3636364.385
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [4] C1b_QE_ub_BW01_t2
    Average sensitivity: 0.314 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=2500000.757, slack_mean_ratio=2500000.757
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [5] C1b_QE_ub_BW01_t7
    Average sensitivity: 0.314 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=8409091.664, slack_mean_ratio=8409091.664
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [6] C1b_QE_ub_BW01_t5
    Average sensitivity: 0.311 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=3863637.119, slack_mean_ratio=3863637.119
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [7] C15_AS_z_BW01_t7_f3
    Average sensitivity: 0.311 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.864, slack_max_ratio=227271818182.455, slack_mean_ratio=227271818182.455
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [8] C15_AS_z_BW01_t7_f5
    Average sensitivity: 0.311 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.864, slack_max_ratio=227268181818.818, slack_mean_ratio=227268181818.818
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [9] C15_AS_z_BW01_t7_f7
    Average sensitivity: 0.311 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.864, slack_max_ratio=227268181818.818, slack_mean_ratio=227268181818.818
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [10] C15_AS_z_BW02_t2_f3
    Average sensitivity: 0.311 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.864, slack_max_ratio=227271818182.455, slack_mean_ratio=227271818182.455
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [11] C15_AS_z_BW02_t2_f5
    Average sensitivity: 0.311 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.864, slack_max_ratio=227268181818.818, slack_mean_ratio=227268181818.818
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [12] C15_AS_z_BW02_t2_f7
    Average sensitivity: 0.311 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.864, slack_max_ratio=227268181818.818, slack_mean_ratio=227268181818.818
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [13] C15_AS_z_BW03_t2_f3
    Average sensitivity: 0.311 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.864, slack_max_ratio=227271818182.455, slack_mean_ratio=227271818182.455
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [14] C15_AS_z_BW03_t2_f5
    Average sensitivity: 0.311 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.864, slack_max_ratio=227268181818.818, slack_mean_ratio=227268181818.818
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [15] C15_AS_z_BW03_t2_f7
    Average sensitivity: 0.311 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.864, slack_max_ratio=227268181818.818, slack_mean_ratio=227268181818.818
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [16] C15_AS_z_BW01_t10_f3
    Average sensitivity: 0.311 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.864, slack_max_ratio=181817454546.136, slack_mean_ratio=181817454546.136
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [17] C15_AS_z_BW01_t10_f7
    Average sensitivity: 0.311 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.864, slack_max_ratio=181814545455.227, slack_mean_ratio=181814545455.227
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [18] C17_lower_ramp_BW01_t10_f7
    Average sensitivity: 0.311 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.864, slack_max_ratio=13636363.818, slack_mean_ratio=13636363.818
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [19] C17_lower_ramp_BW01_t7_f5
    Average sensitivity: 0.311 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.864, slack_max_ratio=12727272.955, slack_mean_ratio=12727272.955
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [20] C17_lower_ramp_BW01_t7_f7
    Average sensitivity: 0.311 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.864, slack_max_ratio=12727272.955, slack_mean_ratio=12727272.955
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [21] C17_lower_ramp_BW02_t2_f5
    Average sensitivity: 0.311 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.864, slack_max_ratio=12727272.955, slack_mean_ratio=12727272.955
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [22] C17_lower_ramp_BW02_t2_f7
    Average sensitivity: 0.311 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.864, slack_max_ratio=12727272.955, slack_mean_ratio=12727272.955
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [23] C17_lower_ramp_BW03_t2_f5
    Average sensitivity: 0.311 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.864, slack_max_ratio=12727272.955, slack_mean_ratio=12727272.955
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [24] C17_lower_ramp_BW03_t2_f7
    Average sensitivity: 0.311 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.864, slack_max_ratio=12727272.955, slack_mean_ratio=12727272.955
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [25] C17_lower_ramp_BW01_t10_f3
    Average sensitivity: 0.311 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.864, slack_max_ratio=2727272.909, slack_mean_ratio=2727272.909
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [26] C17_lower_ramp_BW01_t7_f3
    Average sensitivity: 0.311 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.864, slack_max_ratio=2545454.773, slack_mean_ratio=2545454.773
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [27] C17_lower_ramp_BW02_t2_f3
    Average sensitivity: 0.311 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.864, slack_max_ratio=2545454.773, slack_mean_ratio=2545454.773
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [28] C17_lower_ramp_BW03_t2_f3
    Average sensitivity: 0.311 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.864, slack_max_ratio=2545454.773, slack_mean_ratio=2545454.773
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [29] C1b_QE_ub_BW02_t8
    Average sensitivity: 0.302 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.682, slack_max_ratio=8693182.552, slack_mean_ratio=8693182.552
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [30] C1b_QE_ub_BW03_t8
    Average sensitivity: 0.302 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.682, slack_max_ratio=8693182.552, slack_mean_ratio=8693182.552
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [31] C1b_QE_ub_BW04_t8
    Average sensitivity: 0.302 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.682, slack_max_ratio=8693182.552, slack_mean_ratio=8693182.552
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [32] C1b_QE_ub_BW02_t7
    Average sensitivity: 0.301 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=8693182.559, slack_mean_ratio=8693182.559
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [33] C1b_QE_ub_BW03_t7
    Average sensitivity: 0.301 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=8693182.559, slack_mean_ratio=8693182.559
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [34] C1b_QE_ub_BW02_t6
    Average sensitivity: 0.300 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=7007576.495, slack_mean_ratio=7007576.495
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [35] C1b_QE_ub_BW03_t6
    Average sensitivity: 0.300 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=7007576.495, slack_mean_ratio=7007576.495
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [36] C1b_QE_ub_BW02_t5
    Average sensitivity: 0.298 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=4412879.526, slack_mean_ratio=4412879.526
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [37] C1b_QE_ub_BW04_t4
    Average sensitivity: 0.298 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=4185606.799, slack_mean_ratio=4185606.799
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [38] C1b_QE_ub_BW04_t7
    Average sensitivity: 0.297 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=8693182.555, slack_mean_ratio=8693182.555
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [39] C1b_QE_ub_BW02_t4
    Average sensitivity: 0.297 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=4185606.797, slack_mean_ratio=4185606.797
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [40] C1b_QE_ub_BW03_t4
    Average sensitivity: 0.297 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=4185606.797, slack_mean_ratio=4185606.797
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [41] C1b_QE_ub_BW01_t3
    Average sensitivity: 0.296 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=1818182.568, slack_mean_ratio=1818182.568
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [42] C1b_QE_ub_BW01_t9
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=8318182.565, slack_mean_ratio=8318182.565
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [43] C1b_QE_ub_BW01_t6
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=5681818.929, slack_mean_ratio=5681818.929
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [44] C1b_QE_ub_BW01_t8
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=5909091.655, slack_mean_ratio=5909091.655
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [45] C15_AS_z_BW01_t5_f3
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=227271818182.409, slack_mean_ratio=227271818182.409
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [46] C15_AS_z_BW01_t5_f5
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=227268181818.773, slack_mean_ratio=227268181818.773
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [47] C15_AS_z_BW04_t2_f3
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=227271818182.409, slack_mean_ratio=227271818182.409
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [48] C15_AS_z_BW04_t2_f5
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=227268181818.773, slack_mean_ratio=227268181818.773
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [49] C15_AS_z_BW04_t2_f7
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=227268181818.773, slack_mean_ratio=227268181818.773
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [50] C15_AS_z_BW01_t2_f3
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=181817454546.091, slack_mean_ratio=181817454546.091
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [51] C15_AS_z_BW01_t2_f5
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=181814545455.182, slack_mean_ratio=181814545455.182
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [52] C15_AS_z_BW01_t2_f7
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=181814545455.182, slack_mean_ratio=181814545455.182
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [53] C15_AS_z_BW01_t6_f3
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=181817454546.091, slack_mean_ratio=181817454546.091
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [54] C15_AS_z_BW01_t6_f5
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=181814545455.182, slack_mean_ratio=181814545455.182
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [55] C15_AS_z_BW01_t6_f7
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=181814545455.182, slack_mean_ratio=181814545455.182
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [56] C15_AS_z_BW01_t8_f3
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=181817454546.091, slack_mean_ratio=181817454546.091
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [57] C15_AS_z_BW01_t8_f5
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=181814545455.182, slack_mean_ratio=181814545455.182
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [58] C15_AS_z_BW01_t8_f7
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=181814545455.182, slack_mean_ratio=181814545455.182
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [59] C15_AS_z_BW01_t9_f3
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=181817454546.091, slack_mean_ratio=181817454546.091
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [60] C15_AS_z_BW01_t9_f5
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=181814545455.182, slack_mean_ratio=181814545455.182
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [61] C15_AS_z_BW01_t9_f7
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=181814545455.182, slack_mean_ratio=181814545455.182
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [62] C15_AS_z_BW02_t2_f6
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=181814545455.182, slack_mean_ratio=181814545455.182
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [63] C15_AS_z_BW03_t2_f6
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=181814545455.182, slack_mean_ratio=181814545455.182
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [64] C15_AS_z_BW04_t2_f6
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=181814545455.182, slack_mean_ratio=181814545455.182
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [65] C15_AS_z_BW01_t10_f5
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=136360909091.591, slack_mean_ratio=136360909091.591
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [66] C17_lower_ramp_BW01_t10_f5
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=13636363.773, slack_mean_ratio=13636363.773
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [67] C17_lower_ramp_BW01_t8_f5
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=12727272.909, slack_mean_ratio=12727272.909
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [68] C17_lower_ramp_BW01_t8_f7
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=12727272.909, slack_mean_ratio=12727272.909
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [69] C17_lower_ramp_BW01_t9_f5
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=12727272.909, slack_mean_ratio=12727272.909
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [70] C17_lower_ramp_BW01_t9_f7
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=12727272.909, slack_mean_ratio=12727272.909
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [71] C16_raise_ramp_BW02_t2_f6
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=12727272.909, slack_mean_ratio=12727272.909
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [72] C16_raise_ramp_BW03_t2_f6
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=12727272.909, slack_mean_ratio=12727272.909
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [73] C16_raise_ramp_BW04_t2_f6
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=12727272.909, slack_mean_ratio=12727272.909
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [74] C17_lower_ramp_BW01_t2_f5
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=12727272.909, slack_mean_ratio=12727272.909
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [75] C17_lower_ramp_BW01_t2_f7
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=12727272.909, slack_mean_ratio=12727272.909
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [76] C17_lower_ramp_BW01_t5_f5
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=11818182.045, slack_mean_ratio=11818182.045
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [77] C17_lower_ramp_BW04_t2_f5
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=11818182.045, slack_mean_ratio=11818182.045
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [78] C17_lower_ramp_BW04_t2_f7
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=11818182.045, slack_mean_ratio=11818182.045
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [79] C17_lower_ramp_BW01_t8_f3
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=2545454.727, slack_mean_ratio=2545454.727
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [80] C17_lower_ramp_BW01_t2_f3
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=2545454.727, slack_mean_ratio=2545454.727
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [81] C17_lower_ramp_BW01_t9_f3
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=2545454.727, slack_mean_ratio=2545454.727
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [82] C17_lower_ramp_BW01_t5_f3
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=2363636.591, slack_mean_ratio=2363636.591
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [83] C17_lower_ramp_BW04_t2_f3
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=2363636.591, slack_mean_ratio=2363636.591
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [84] C1b_QE_ub_BW04_t3
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=2500000.727, slack_mean_ratio=2500000.727
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [85] C1b_QE_ub_BW03_t5
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=4412879.524, slack_mean_ratio=4412879.524
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [86] C1b_QE_ub_BW04_t5
    Average sensitivity: 0.295 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=4412879.524, slack_mean_ratio=4412879.524
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [87] C1b_QE_ub_BW02_t3
    Average sensitivity: 0.294 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=2500000.725, slack_mean_ratio=2500000.725
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [88] C1b_QE_ub_BW03_t3
    Average sensitivity: 0.294 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=2500000.725, slack_mean_ratio=2500000.725
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [89] C1b_QE_ub_BW04_t0
    Average sensitivity: 0.293 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.682, slack_max_ratio=909091.705, slack_mean_ratio=909091.705
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [90] C1b_QE_ub_BW04_t6
    Average sensitivity: 0.293 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=7007576.489, slack_mean_ratio=7007576.489
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [91] C1b_QE_ub_BW01_t10
    Average sensitivity: 0.293 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=7500000.740, slack_mean_ratio=7500000.740
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [92] C1b_QE_ub_BW02_t0
    Average sensitivity: 0.293 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.682, slack_max_ratio=909091.703, slack_mean_ratio=909091.703
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [93] C1b_QE_ub_BW03_t0
    Average sensitivity: 0.293 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.682, slack_max_ratio=909091.703, slack_mean_ratio=909091.703
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [94] C16_raise_ramp_BW01_t9_f6
    Average sensitivity: 0.292 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=12272727.500, slack_mean_ratio=12272727.500
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [95] C16_raise_ramp_BW01_t7_f6
    Average sensitivity: 0.292 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=12045454.818, slack_mean_ratio=12045454.818
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [96] C13_en_lb_BW03_t33_f6
    Average sensitivity: 0.291 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=116576068.482, slack_mean_ratio=116576068.482
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [97] C13_en_lb_BW02_t33_f6
    Average sensitivity: 0.290 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=116576068.479, slack_mean_ratio=116576068.479
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [98] C13_en_lb_BW02_t33_f2
    Average sensitivity: 0.289 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=45571121716.367, slack_mean_ratio=45571121716.367
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [99] C13_en_lb_BW02_t33_f4
    Average sensitivity: 0.289 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=45571121716.367, slack_mean_ratio=45571121716.367
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [100] C13_en_lb_BW03_t33_f2
    Average sensitivity: 0.289 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=45571121722.911, slack_mean_ratio=45571121722.911
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [101] C13_en_lb_BW03_t33_f4
    Average sensitivity: 0.289 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=45571121722.911, slack_mean_ratio=45571121722.911
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [102] C13_en_lb_BW04_t33_f2
    Average sensitivity: 0.289 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=45571121722.911, slack_mean_ratio=45571121722.911
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [103] C13_en_lb_BW04_t33_f4
    Average sensitivity: 0.289 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=45571121722.911, slack_mean_ratio=45571121722.911
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [104] C13_en_lb_BW02_t2_f6
    Average sensitivity: 0.289 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=15626900.254, slack_mean_ratio=15626900.254
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [105] C13_en_lb_BW03_t2_f6
    Average sensitivity: 0.289 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=15626900.254, slack_mean_ratio=15626900.254
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [106] C13_en_lb_BW04_t2_f6
    Average sensitivity: 0.289 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=15626900.253, slack_mean_ratio=15626900.253
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [107] C14_en_ub_BW04_t2_f3
    Average sensitivity: 0.288 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=11305.001, slack_mean_ratio=11305.001
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [108] C14_en_ub_BW04_t2_f5
    Average sensitivity: 0.288 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=11305.001, slack_mean_ratio=11305.001
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [109] C14_en_ub_BW04_t2_f7
    Average sensitivity: 0.288 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=11305.001, slack_mean_ratio=11305.001
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [110] C18_raise_coopt_BW02_t4
    Average sensitivity: 0.288 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=594697.730, slack_mean_ratio=594697.730
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [111] C18_raise_coopt_BW03_t4
    Average sensitivity: 0.288 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=594697.730, slack_mean_ratio=594697.730
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [112] C13_en_lb_BW01_t33_f6
    Average sensitivity: 0.288 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.455, slack_max_ratio=92974441.303, slack_mean_ratio=92974441.303
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [113] C18_raise_coopt_BW01_t9
    Average sensitivity: 0.287 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=4318182.528, slack_mean_ratio=4318182.528
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [114] C1b_QE_ub_BW04_t9
    Average sensitivity: 0.286 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=12693182.555, slack_mean_ratio=12693182.555
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [115] C13_en_lb_BW02_t2_f3
    Average sensitivity: 0.286 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1900.300, slack_mean_ratio=1900.300
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [116] C13_en_lb_BW02_t2_f5
    Average sensitivity: 0.286 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1900.300, slack_mean_ratio=1900.300
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [117] C13_en_lb_BW02_t2_f7
    Average sensitivity: 0.286 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1900.300, slack_mean_ratio=1900.300
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [118] C13_en_lb_BW03_t2_f3
    Average sensitivity: 0.286 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1900.300, slack_mean_ratio=1900.300
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [119] C13_en_lb_BW03_t2_f5
    Average sensitivity: 0.286 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1900.300, slack_mean_ratio=1900.300
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [120] C13_en_lb_BW03_t2_f7
    Average sensitivity: 0.286 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1900.300, slack_mean_ratio=1900.300
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [121] C1b_QE_ub_BW02_t10
    Average sensitivity: 0.286 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.682, slack_max_ratio=7784091.636, slack_mean_ratio=7784091.636
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [122] C1b_QE_ub_BW03_t10
    Average sensitivity: 0.286 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.682, slack_max_ratio=7784091.636, slack_mean_ratio=7784091.636
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [123] C1b_QE_ub_BW04_t10
    Average sensitivity: 0.286 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.682, slack_max_ratio=7784091.636, slack_mean_ratio=7784091.636
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [124] C12_AS_cap_BW01_t10_f7
    Average sensitivity: 0.286 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.182, slack_max_ratio=4363637.391, slack_mean_ratio=4363637.391
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [125] C1b_QE_ub_BW02_t9
    Average sensitivity: 0.286 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=12693182.553, slack_mean_ratio=12693182.553
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [126] C1b_QE_ub_BW03_t9
    Average sensitivity: 0.286 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=12693182.553, slack_mean_ratio=12693182.553
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [127] C14_en_ub_BW02_t2_f3
    Average sensitivity: 0.285 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=11586.796, slack_mean_ratio=11586.796
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [128] C14_en_ub_BW02_t2_f5
    Average sensitivity: 0.285 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=11586.796, slack_mean_ratio=11586.796
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [129] C14_en_ub_BW02_t2_f7
    Average sensitivity: 0.285 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=11586.796, slack_mean_ratio=11586.796
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [130] C14_en_ub_BW03_t2_f3
    Average sensitivity: 0.285 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=11586.796, slack_mean_ratio=11586.796
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [131] C14_en_ub_BW03_t2_f5
    Average sensitivity: 0.285 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=11586.796, slack_mean_ratio=11586.796
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [132] C14_en_ub_BW03_t2_f7
    Average sensitivity: 0.285 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=11586.796, slack_mean_ratio=11586.796
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [133] C18_raise_coopt_BW02_t9
    Average sensitivity: 0.285 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=8693182.523, slack_mean_ratio=8693182.523
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [134] C18_raise_coopt_BW03_t9
    Average sensitivity: 0.285 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=8693182.523, slack_mean_ratio=8693182.523
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [135] C13_en_lb_BW04_t32_f2
    Average sensitivity: 0.284 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=102121870.322, slack_mean_ratio=102121870.322
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [136] C13_en_lb_BW04_t32_f4
    Average sensitivity: 0.284 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=102121870.322, slack_mean_ratio=102121870.322
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [137] C13_en_lb_BW04_t32_f6
    Average sensitivity: 0.284 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=102121615.912, slack_mean_ratio=102121615.912
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [138] C13_en_lb_BW02_t32_f2
    Average sensitivity: 0.284 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=102121853.886, slack_mean_ratio=102121853.886
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [139] C13_en_lb_BW02_t32_f4
    Average sensitivity: 0.284 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=102121853.886, slack_mean_ratio=102121853.886
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [140] C13_en_lb_BW02_t32_f6
    Average sensitivity: 0.284 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=102121615.904, slack_mean_ratio=102121615.904
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [141] C13_en_lb_BW03_t32_f2
    Average sensitivity: 0.284 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=102121870.322, slack_mean_ratio=102121870.322
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [142] C13_en_lb_BW03_t32_f4
    Average sensitivity: 0.284 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=102121870.322, slack_mean_ratio=102121870.322
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [143] C13_en_lb_BW03_t32_f6
    Average sensitivity: 0.284 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=102121615.912, slack_mean_ratio=102121615.912
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [144] C13_en_lb_BW04_t32_f3
    Average sensitivity: 0.284 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=45909494.973, slack_mean_ratio=45909494.973
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [145] C13_en_lb_BW04_t32_f5
    Average sensitivity: 0.284 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=45909494.973, slack_mean_ratio=45909494.973
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [146] C13_en_lb_BW04_t32_f7
    Average sensitivity: 0.284 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=45909494.973, slack_mean_ratio=45909494.973
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [147] C1b_QE_ub_BW04_t47
    Average sensitivity: 0.284 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=11287879.498, slack_mean_ratio=11287879.498
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [148] C13_en_lb_BW01_t32_f2
    Average sensitivity: 0.284 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=99965499.099, slack_mean_ratio=99965499.099
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [149] C13_en_lb_BW01_t32_f4
    Average sensitivity: 0.284 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=99965499.099, slack_mean_ratio=99965499.099
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

  [150] C13_en_lb_BW01_t32_f6
    Average sensitivity: 0.284 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,315,318.19
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=99965235.142, slack_mean_ratio=99965235.142
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250208', '20250206', '20250205', '20250214', '20250227']

============================================================
