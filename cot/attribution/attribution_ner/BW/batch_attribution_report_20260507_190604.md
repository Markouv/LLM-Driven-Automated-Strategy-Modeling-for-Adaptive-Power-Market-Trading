
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (28 periods)
  20250201: objective_diff=+1,969,912.02, top_constraint=C11_load_mono_BW01_p7, worst_forecast=P_E_hat
  20250202: objective_diff=+1,592,801.55, top_constraint=C15_ramp_up_BW01_t11, worst_forecast=P_E_hat
  20250203: objective_diff=+2,753,007.95, top_constraint=C11_load_mono_BW01_p4, worst_forecast=P_E_hat
  20250204: objective_diff=+680,666.30, top_constraint=C11_load_mono_BW01_p4, worst_forecast=P_E_hat
  20250205: objective_diff=+1,904,282.25, top_constraint=C11_load_mono_BW01_p4, worst_forecast=P_E_hat
  20250206: objective_diff=+1,906,020.09, top_constraint=C11_load_mono_BW01_p4, worst_forecast=P_E_hat
  20250207: objective_diff=+2,460,951.00, top_constraint=C11_load_mono_BW01_p7, worst_forecast=P_E_hat
  20250208: objective_diff=+1,890,626.54, top_constraint=C11_load_mono_BW01_p7, worst_forecast=P_E_hat
  20250209: objective_diff=+907,471.85, top_constraint=C21_AS_cap_BW01_t0_f0, worst_forecast=P_E_hat
  20250210: objective_diff=+2,009,463.45, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat
  20250211: objective_diff=+1,300,896.96, top_constraint=C11_load_mono_BW01_p7, worst_forecast=P_E_hat
  20250212: objective_diff=+1,978,478.56, top_constraint=C11_load_mono_BW01_p4, worst_forecast=P_E_hat
  20250213: objective_diff=+1,132,521.05, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat
  20250214: objective_diff=+1,836,117.26, top_constraint=C11_load_mono_BW01_p4, worst_forecast=P_E_hat
  20250215: objective_diff=+1,461,975.31, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat
  20250216: objective_diff=+1,319,024.45, top_constraint=C11_load_mono_BW01_p2, worst_forecast=P_E_hat
  20250217: objective_diff=+1,213,110.09, top_constraint=C15_ramp_up_BW01_t37, worst_forecast=P_E_hat
  20250218: objective_diff=+1,531,012.33, top_constraint=C15_ramp_up_BW01_t36, worst_forecast=P_E_hat
  20250219: objective_diff=+1,415,319.48, top_constraint=C15_ramp_up_BW01_t11, worst_forecast=P_E_hat
  20250220: objective_diff=+311,977.50, top_constraint=C21_AS_cap_BW01_t0_f0, worst_forecast=P_E_hat
  20250221: objective_diff=+756,228.41, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat
  20250222: objective_diff=+646,010.79, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat
  20250223: objective_diff=+990,060.91, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat
  20250224: objective_diff=+1,483,117.95, top_constraint=C11_load_mono_BW01_p2, worst_forecast=P_E_hat
  20250225: objective_diff=+1,164,157.15, top_constraint=C11_load_mono_BW01_p4, worst_forecast=P_E_hat
  20250226: objective_diff=+704,807.11, top_constraint=C15_ramp_up_BW01_t34, worst_forecast=P_E_hat
  20250227: objective_diff=+1,747,762.42, top_constraint=C11_load_mono_BW01_p4, worst_forecast=P_E_hat
  20250228: objective_diff=+1,953,746.93, top_constraint=C11_load_mono_BW01_p2, worst_forecast=P_E_hat

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[High-Frequency Sensitive Constraints Across Periods] (28 periods)

[Objective Difference Statistics]
  Mean: +1465054.56
  Standard deviation: 579251.51
  Max: +2753007.95
  Min: +311977.50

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
    objective_pred: 430821
    objective_true: 2.40073e+06
    objective_diff: 1.96991e+06
    objective_diff_pct: 457.25
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p7
    top_sensitivity_score: 0.36
    total_binding_change: 3911
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 52.25
    overall_diagnosis: P_E_hat has the largest systematic bias (-50.86) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p7
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW02_p7
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW03_p7
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250202
    objective_pred: 319750
    objective_true: 1.91255e+06
    objective_diff: 1.5928e+06
    objective_diff_pct: 498.14
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t11
    top_sensitivity_score: 0.36
    total_binding_change: 2033
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 43.36
    overall_diagnosis: P_E_hat has the largest systematic bias (-42.94) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t11
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t37
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW01_t38
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250203
    objective_pred: 1.71412e+06
    objective_true: 4.46713e+06
    objective_diff: 2.75301e+06
    objective_diff_pct: 160.61
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p4
    top_sensitivity_score: 0.36
    total_binding_change: 2662
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 50.98
    overall_diagnosis: P_E_hat has the largest systematic bias (-50.98) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p4
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p4
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250204
    objective_pred: 7.1818e+06
    objective_true: 7.86246e+06
    objective_diff: 680666
    objective_diff_pct: 9.48
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p4
    top_sensitivity_score: 0.36
    total_binding_change: 1391
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 28.11
    overall_diagnosis: P_E_hat has the largest systematic bias (-12.30) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p4
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p4
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250205
    objective_pred: 1.21181e+07
    objective_true: 1.40224e+07
    objective_diff: 1.90428e+06
    objective_diff_pct: 15.71
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p4
    top_sensitivity_score: 0.36
    total_binding_change: 1733
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 42.26
    overall_diagnosis: P_E_hat has the largest systematic bias (-31.22) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p4
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p4
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250206
    objective_pred: 4.76113e+06
    objective_true: 6.66715e+06
    objective_diff: 1.90602e+06
    objective_diff_pct: 40.03
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p4
    top_sensitivity_score: 0.36
    total_binding_change: 2292
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 44.41
    overall_diagnosis: P_E_hat has the largest systematic bias (-35.78) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p4
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p4
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250207
    objective_pred: 2.99904e+06
    objective_true: 5.45999e+06
    objective_diff: 2.46095e+06
    objective_diff_pct: 82.06
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p7
    top_sensitivity_score: 0.36
    total_binding_change: 3277
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 52.37
    overall_diagnosis: P_E_hat has the largest systematic bias (-47.95) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p7
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW02_p7
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW03_p7
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250208
    objective_pred: 4.24348e+06
    objective_true: 6.13411e+06
    objective_diff: 1.89063e+06
    objective_diff_pct: 44.55
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p7
    top_sensitivity_score: 0.36
    total_binding_change: 4197
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 41.71
    overall_diagnosis: P_E_hat has the largest systematic bias (-41.07) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p7
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW02_p7
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW03_p7
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250209
    objective_pred: -0
    objective_true: 907472
    objective_diff: 907472
    objective_diff_pct: 9.07472e+13
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C21_AS_cap_BW01_t0_f0
    top_sensitivity_score: 0.36
    total_binding_change: 5238
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 28.13
    overall_diagnosis: P_E_hat has the largest systematic bias (-27.00) and is the main trigger of constraint sensitivity
    top1_constraint: C21_AS_cap_BW01_t0_f0
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C21_AS_cap_BW01_t0_f1
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C21_AS_cap_BW01_t0_f2
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250210
    objective_pred: 1.21148e+06
    objective_true: 3.22095e+06
    objective_diff: 2.00946e+06
    objective_diff_pct: 165.87
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 2731
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 39.21
    overall_diagnosis: P_E_hat has the largest systematic bias (-36.42) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p3
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p3
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250211
    objective_pred: 1.8489e+06
    objective_true: 3.14979e+06
    objective_diff: 1.3009e+06
    objective_diff_pct: 70.36
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p7
    top_sensitivity_score: 0.36
    total_binding_change: 2977
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 32.21
    overall_diagnosis: P_E_hat has the largest systematic bias (-26.70) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p7
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW02_p7
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW03_p7
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250212
    objective_pred: 2.07801e+06
    objective_true: 4.05649e+06
    objective_diff: 1.97848e+06
    objective_diff_pct: 95.21
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p4
    top_sensitivity_score: 0.36
    total_binding_change: 2506
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 37.2
    overall_diagnosis: P_E_hat has the largest systematic bias (-36.24) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p4
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p4
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250213
    objective_pred: 1.35755e+06
    objective_true: 2.49007e+06
    objective_diff: 1.13252e+06
    objective_diff_pct: 83.42
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 1982
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 29.11
    overall_diagnosis: P_E_hat has the largest systematic bias (-23.71) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p3
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p3
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250214
    objective_pred: 1.84552e+06
    objective_true: 3.68163e+06
    objective_diff: 1.83612e+06
    objective_diff_pct: 99.49
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p4
    top_sensitivity_score: 0.36
    total_binding_change: 2077
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 34.21
    overall_diagnosis: P_E_hat has the largest systematic bias (-30.52) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p4
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p4
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250215
    objective_pred: 183148
    objective_true: 1.64512e+06
    objective_diff: 1.46198e+06
    objective_diff_pct: 798.25
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 2305
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 36.59
    overall_diagnosis: P_E_hat has the largest systematic bias (-35.87) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p3
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p3
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250216
    objective_pred: -0
    objective_true: 1.31902e+06
    objective_diff: 1.31902e+06
    objective_diff_pct: 1.31902e+14
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p2
    top_sensitivity_score: 0.36
    total_binding_change: 5404
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 49.87
    overall_diagnosis: P_E_hat has the largest systematic bias (-48.73) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p2
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p5
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p2
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250217
    objective_pred: 508213
    objective_true: 1.72132e+06
    objective_diff: 1.21311e+06
    objective_diff_pct: 238.7
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t37
    top_sensitivity_score: 0.36
    total_binding_change: 1356
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 38.23
    overall_diagnosis: P_E_hat has the largest systematic bias (-33.98) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t37
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t38
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW01_t9
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250218
    objective_pred: 605239
    objective_true: 2.13625e+06
    objective_diff: 1.53101e+06
    objective_diff_pct: 252.96
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t36
    top_sensitivity_score: 0.36
    total_binding_change: 1711
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 41.55
    overall_diagnosis: P_E_hat has the largest systematic bias (-39.73) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t36
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t37
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW01_t38
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250219
    objective_pred: 101663
    objective_true: 1.51698e+06
    objective_diff: 1.41532e+06
    objective_diff_pct: 1392.16
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t11
    top_sensitivity_score: 0.36
    total_binding_change: 2319
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 39.18
    overall_diagnosis: P_E_hat has the largest systematic bias (-39.11) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t11
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t35
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW01_t36
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250220
    objective_pred: -0
    objective_true: 311978
    objective_diff: 311978
    objective_diff_pct: 3.11978e+13
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C21_AS_cap_BW01_t0_f0
    top_sensitivity_score: 0.36
    total_binding_change: 5556
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 33.82
    overall_diagnosis: P_E_hat has the largest systematic bias (-33.82) and is the main trigger of constraint sensitivity
    top1_constraint: C21_AS_cap_BW01_t0_f0
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C21_AS_cap_BW01_t0_f1
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C21_AS_cap_BW01_t0_f2
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250221
    objective_pred: -0
    objective_true: 756228
    objective_diff: 756228
    objective_diff_pct: 7.56228e+13
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 6142
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 21.39
    overall_diagnosis: P_E_hat has the largest systematic bias (-20.40) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p3
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p3
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250222
    objective_pred: -0
    objective_true: 646011
    objective_diff: 646011
    objective_diff_pct: 6.46011e+13
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 5779
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 29.56
    overall_diagnosis: P_E_hat has the largest systematic bias (-27.77) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p3
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p3
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250223
    objective_pred: -0
    objective_true: 990061
    objective_diff: 990061
    objective_diff_pct: 9.90061e+13
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 6048
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 41.58
    overall_diagnosis: P_E_hat has the largest systematic bias (-40.21) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p3
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p3
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250224
    objective_pred: 198564
    objective_true: 1.68168e+06
    objective_diff: 1.48312e+06
    objective_diff_pct: 746.92
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p2
    top_sensitivity_score: 0.36
    total_binding_change: 1842
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 40.45
    overall_diagnosis: P_E_hat has the largest systematic bias (-39.04) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p2
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p5
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p2
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250225
    objective_pred: 179423
    objective_true: 1.34358e+06
    objective_diff: 1.16416e+06
    objective_diff_pct: 648.83
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p4
    top_sensitivity_score: 0.36
    total_binding_change: 2829
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 33.37
    overall_diagnosis: P_E_hat has the largest systematic bias (-33.37) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p4
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p4
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250226
    objective_pred: 1.16789e+06
    objective_true: 1.87269e+06
    objective_diff: 704807
    objective_diff_pct: 60.35
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t34
    top_sensitivity_score: 0.36
    total_binding_change: 1262
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 25.13
    overall_diagnosis: P_E_hat has the largest systematic bias (-18.64) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t34
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t35
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW01_t36
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250227
    objective_pred: 2.33224e+06
    objective_true: 4.08e+06
    objective_diff: 1.74776e+06
    objective_diff_pct: 74.94
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p4
    top_sensitivity_score: 0.36
    total_binding_change: 2829
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 35.24
    overall_diagnosis: P_E_hat has the largest systematic bias (-33.65) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p4
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p4
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250228
    objective_pred: 1.93674e+06
    objective_true: 3.89049e+06
    objective_diff: 1.95375e+06
    objective_diff_pct: 100.88
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p2
    top_sensitivity_score: 0.36
    total_binding_change: 2095
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 43.69
    overall_diagnosis: P_E_hat has the largest systematic bias (-39.32) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p2
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p5
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p2
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

[Detailed Attribution Reports for Top 6 Objective-Impact Periods]

------------------------------------------------------------
Detailed Attribution Report for Period 20250203 (|objective_diff|=2,753,007.95)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 1,714,124.73
  Actual scenario: 4,467,132.68
  Difference: +2,753,007.95 (+160.6%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C11_load_mono_BW01_p4
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C11_load_mono_BW01_p6
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C11_load_mono_BW02_p4
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C11_load_mono_BW02_p6
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C11_load_mono_BW03_p4
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

[Decision Change Attribution]

  p_load:
    Maximum change: 38.54, mean change: 7.69
    Dominant constraint: unknown (contribution 0.0%)

  p_off:
    Maximum change: 976.20, mean change: 390.48
    Dominant constraint: unknown (contribution 0.0%)

  p_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  delta_load:
    Maximum change: 1.00, mean change: 0.20
    Dominant constraint: unknown (contribution 0.0%)

  delta_off:
    Maximum change: 1.00, mean change: 0.20
    Dominant constraint: unknown (contribution 0.0%)

  accept_load:
    Maximum change: 1.00, mean change: 0.23
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 495.00, mean change: 180.60
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 495.00, mean change: 18.06
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 1.09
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

  Q_load_t:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_off_t:
    Maximum change: 495.00, mean change: 180.60
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 495.00, mean change: 180.60
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 12224.74, mean change: 4666.70
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 2.57
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.18
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 4523 suggestions

  🟢 [LOW] C11_load_mono_BW01_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW01_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW01_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW01_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW02_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW02_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW02_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW02_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW03_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW03_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW03_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW03_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW04_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW04_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW04_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW04_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t11 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t11 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t2 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t29 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t29 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t31 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t31 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t32 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t32 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t11 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t11 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t29 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t29 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t31 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t31 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t32 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t32 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t33 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t11 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t11 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t29 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t29 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t31 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t31 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t32 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t32 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t33 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t11 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t11 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t29 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t29 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t31 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t31 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t32 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t32 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t33 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t14 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t14 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t15 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t15 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t14 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t14 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t15 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t15 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t14 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t14 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t15 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t15 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t14 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t14 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t15 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t15 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t17_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t17_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t17_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t17_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t17_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t17_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t18_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t18_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t18_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t18_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t18_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t18_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t17_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t17_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t17_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t17_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t17_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t17_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t18_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t18_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t18_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t18_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t18_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t18_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t17_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t17_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t17_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t17_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t17_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t17_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t18_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t18_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t18_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t18_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t18_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t18_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t17_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t17_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t17_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t17_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t17_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t17_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t18_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t18_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t18_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t18_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t18_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t18_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t19_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t19_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t19_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t19_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t19_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t19_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t20_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t20_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t20_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t20_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t21_f5 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-50.98) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250207 (|objective_diff|=2,460,951.00)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 2,999,039.49
  Actual scenario: 5,459,990.49
  Difference: +2,460,951.00 (+82.1%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C11_load_mono_BW01_p7
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C11_load_mono_BW02_p7
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C11_load_mono_BW03_p7
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C11_load_mono_BW04_p7
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C15_ramp_up_BW01_t29
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

[Decision Change Attribution]

  p_load:
    Maximum change: 38.54, mean change: 11.54
    Dominant constraint: unknown (contribution 0.0%)

  p_off:
    Maximum change: 976.20, mean change: 390.48
    Dominant constraint: unknown (contribution 0.0%)

  p_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  delta_load:
    Maximum change: 1.00, mean change: 0.30
    Dominant constraint: unknown (contribution 0.0%)

  delta_off:
    Maximum change: 1.00, mean change: 0.30
    Dominant constraint: unknown (contribution 0.0%)

  accept_load:
    Maximum change: 1.00, mean change: 0.21
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 515.00, mean change: 155.17
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 515.00, mean change: 15.52
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 0.98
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

  Q_load_t:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_off_t:
    Maximum change: 515.00, mean change: 155.17
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 515.00, mean change: 155.17
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 12936.33, mean change: 4025.88
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 2.36
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.20
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 4774 suggestions

  🟢 [LOW] C11_load_mono_BW01_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW01_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW02_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW02_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW03_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW03_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW04_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW04_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t29 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t29 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t30 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t30 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t31 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t31 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t32 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t32 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t47 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t47 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t29 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t29 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t30 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t30 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t31 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t31 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t32 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t32 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t47 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t47 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t29 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t29 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t30 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t30 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t31 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t31 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t32 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t32 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t47 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t47 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t29 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t29 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t30 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t30 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t31 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t31 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t32 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t32 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t47 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t47 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t15 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t15 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t17 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t15 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t15 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t17 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t15 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t15 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t17 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t15 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t15 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t17 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t22_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t22_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t23_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t23_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t27_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t27_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t19_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t19_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t19_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t19_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t19_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t19_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t20_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t20_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t20_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t20_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t19_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t19_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t19_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t19_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t19_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t19_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t20_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t20_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t20_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t20_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t21_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t21_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t22_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t22_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t22_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t22_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t22_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t22_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t23_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t23_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t23_f5 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-47.95) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250210 (|objective_diff|=2,009,463.45)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 1,211,484.01
  Actual scenario: 3,220,947.46
  Difference: +2,009,463.45 (+165.9%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C11_load_mono_BW01_p3
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C11_load_mono_BW01_p6
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C11_load_mono_BW02_p3
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C11_load_mono_BW02_p6
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C11_load_mono_BW03_p3
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

[Decision Change Attribution]

  p_load:
    Maximum change: 38.54, mean change: 3.85
    Dominant constraint: unknown (contribution 0.0%)

  p_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  p_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  delta_load:
    Maximum change: 1.00, mean change: 0.10
    Dominant constraint: unknown (contribution 0.0%)

  delta_off:
    Maximum change: 1.00, mean change: 0.10
    Dominant constraint: unknown (contribution 0.0%)

  accept_load:
    Maximum change: 1.00, mean change: 0.13
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 495.00, mean change: 184.40
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 495.00, mean change: 18.44
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 0.32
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

  Q_load_t:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_off_t:
    Maximum change: 495.00, mean change: 184.40
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 495.00, mean change: 184.40
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 12250.21, mean change: 5041.27
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 3.24
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.22
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 4889 suggestions

  🟢 [LOW] C11_load_mono_BW01_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW01_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW01_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW01_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW02_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW02_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW02_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW02_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW03_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW03_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW03_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW03_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW04_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW04_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW04_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW04_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t10 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t10 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t17 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t21 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t21 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t30 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t30 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t36 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t36 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t37 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t37 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t38 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t38 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t39 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t39 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t8 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t9 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t21 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t21 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t36 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t36 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t37 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t37 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t38 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t38 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t39 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t39 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t8 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t9 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t21 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t21 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t36 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t36 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t37 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t37 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t38 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t38 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t39 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t39 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t8 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t9 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t21 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t21 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t36 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t36 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t37 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t37 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t38 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t38 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t39 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t39 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t5 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t8 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t9 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t14 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t14 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t28 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t28 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t41 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t41 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t44 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t44 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t14 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t14 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t28 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t28 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t41 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t41 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t44 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t44 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t14 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t14 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t28 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t28 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t41 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t41 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t44 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t44 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t14 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t14 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t28 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t28 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t4 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t41 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t41 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t44 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t44 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t28_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t28_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t28_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t28_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t29_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t29_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t29_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t29_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t29_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t29_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t29_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t29_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t32_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t32_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t32_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t32_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t32_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t32_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t32_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t32_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t33_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t33_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t33_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t33_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t33_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t33_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t33_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t33_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t4_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t4_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t4_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t4_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t4_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t4_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t28_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t28_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t28_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t28_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t29_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t29_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t29_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t29_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t29_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t29_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t32_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t32_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t32_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t32_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t32_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t32_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t33_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t33_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t33_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t33_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t33_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t33_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t4_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t4_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t4_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t4_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t4_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t4_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t28_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t28_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t28_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t28_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t28_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t28_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t28_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t28_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t28_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t28_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t29_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t29_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t29_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t29_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t29_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t29_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t29_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t29_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t29_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t29_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t29_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t29_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t32_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t32_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t32_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t32_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t32_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t32_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t32_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t32_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t32_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t32_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t32_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t32_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t33_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t33_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t33_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t33_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t33_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t33_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t33_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t33_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t33_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t33_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t33_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t33_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t34_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t34_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t34_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t34_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t34_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t34_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t34_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t34_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t34_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t34_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t34_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t34_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t4_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t4_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t4_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t4_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t4_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t4_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t4_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t4_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t4_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t4_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t4_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t4_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t39_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t39_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t39_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t39_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t39_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t39_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t40_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t40_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t40_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t40_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t40_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t40_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t28_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t28_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t28_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t28_f5 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-36.42) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250212 (|objective_diff|=1,978,478.56)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 2,078,013.62
  Actual scenario: 4,056,492.18
  Difference: +1,978,478.56 (+95.2%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C11_load_mono_BW01_p4
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C11_load_mono_BW01_p6
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C11_load_mono_BW02_p4
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C11_load_mono_BW02_p6
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C11_load_mono_BW03_p4
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

[Decision Change Attribution]

  p_load:
    Maximum change: 38.54, mean change: 7.69
    Dominant constraint: unknown (contribution 0.0%)

  p_off:
    Maximum change: 976.20, mean change: 390.48
    Dominant constraint: unknown (contribution 0.0%)

  p_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  delta_load:
    Maximum change: 1.00, mean change: 0.20
    Dominant constraint: unknown (contribution 0.0%)

  delta_off:
    Maximum change: 1.00, mean change: 0.20
    Dominant constraint: unknown (contribution 0.0%)

  accept_load:
    Maximum change: 1.00, mean change: 0.15
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 475.00, mean change: 106.55
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 475.00, mean change: 10.65
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 1.06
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

  Q_load_t:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_off_t:
    Maximum change: 475.00, mean change: 106.55
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 475.00, mean change: 106.55
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 11832.47, mean change: 2743.21
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 2.27
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.16
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 4028 suggestions

  🟢 [LOW] C11_load_mono_BW01_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW01_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW01_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW01_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW02_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW02_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW02_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW02_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW03_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW03_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW03_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW03_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW04_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW04_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW04_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW04_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t33 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t8 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t33 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t8 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t33 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t8 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t33 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t8 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t24_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t24_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t24_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t24_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t28_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t28_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t28_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t28_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t29_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t29_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t29_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t29_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t29_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t29_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t45_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t45_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t45_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t45_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t21_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t21_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t22_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t22_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t22_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t22_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t22_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t22_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t23_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t23_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t23_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t23_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t23_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t25_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t25_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t27_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t27_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t27_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t27_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t27_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t27_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t28_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t28_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t28_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t28_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t21_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t21_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t22_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t22_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t22_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t22_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t22_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t22_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t23_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t23_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t23_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t23_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t23_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t25_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t25_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t27_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t27_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t27_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t27_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t27_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t27_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t28_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t28_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t28_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t28_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t21_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t21_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t22_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t22_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t22_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t22_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t22_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t22_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t23_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t23_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t23_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t23_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t23_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t25_f5 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-36.24) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250201 (|objective_diff|=1,969,912.02)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 430,821.12
  Actual scenario: 2,400,733.14
  Difference: +1,969,912.02 (+457.2%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C11_load_mono_BW01_p7
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C11_load_mono_BW02_p7
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C11_load_mono_BW03_p7
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C11_load_mono_BW04_p7
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C15_ramp_up_BW01_t1
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

[Decision Change Attribution]

  p_load:
    Maximum change: 38.54, mean change: 11.54
    Dominant constraint: unknown (contribution 0.0%)

  p_off:
    Maximum change: 976.20, mean change: 390.48
    Dominant constraint: unknown (contribution 0.0%)

  p_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  delta_load:
    Maximum change: 1.00, mean change: 0.30
    Dominant constraint: unknown (contribution 0.0%)

  delta_off:
    Maximum change: 1.00, mean change: 0.30
    Dominant constraint: unknown (contribution 0.0%)

  accept_load:
    Maximum change: 1.00, mean change: 0.44
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 515.00, mean change: 396.34
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 515.00, mean change: 16.52
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 515.00, mean change: 39.63
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 1.20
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

  Q_load_t:
    Maximum change: 515.00, mean change: 165.23
    Dominant constraint: unknown (contribution 0.0%)

  Q_off_t:
    Maximum change: 515.00, mean change: 396.34
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 458.00, mean change: 231.11
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 11233.88, mean change: 5669.30
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 3.07
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.20
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 5987 suggestions

  🟢 [LOW] C11_load_mono_BW01_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW01_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW02_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW02_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW03_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW03_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW04_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW04_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t1 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t10 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t10 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t17 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t36 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t36 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t37 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t37 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t38 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t38 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t4 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t6 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t8 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t1 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t17 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t36 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t36 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t37 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t37 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t38 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t38 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t6 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t8 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t1 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t17 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t36 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t36 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t37 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t37 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t38 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t38 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t6 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t8 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t1 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t17 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t36 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t36 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t37 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t37 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t38 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t38 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t6 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t8 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t12 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t12 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t3 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t12 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t12 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t3 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t12 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t12 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t3 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t12 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t12 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t14_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t14_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t14_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t14_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t14_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t14_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t15_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t15_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t24_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t24_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t28_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t28_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t28_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t28_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t29_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t29_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t29_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t29_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t29_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t29_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t32_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t32_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t32_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t32_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t32_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t32_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t33_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t33_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t33_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t33_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t33_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t33_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t34_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t34_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t34_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t34_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t34_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t34_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t3_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t3_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t3_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t3_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t3_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t3_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t14_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t14_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t14_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t14_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t14_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t14_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t15_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t15_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t28_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t28_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t28_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t28_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t29_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t29_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t29_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t29_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t29_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t29_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t30_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t30_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t31_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t31_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t31_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t31_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t31_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t31_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t32_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t32_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t32_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t32_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t32_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t32_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t33_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t33_f2 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-50.86) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250228 (|objective_diff|=1,953,746.93)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 1,936,744.58
  Actual scenario: 3,890,491.52
  Difference: +1,953,746.93 (+100.9%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C11_load_mono_BW01_p2
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C11_load_mono_BW01_p5
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C11_load_mono_BW02_p2
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C11_load_mono_BW02_p5
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C11_load_mono_BW03_p2
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

[Decision Change Attribution]

  p_load:
    Maximum change: 38.54, mean change: 3.85
    Dominant constraint: unknown (contribution 0.0%)

  p_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  p_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  delta_load:
    Maximum change: 1.00, mean change: 0.10
    Dominant constraint: unknown (contribution 0.0%)

  delta_off:
    Maximum change: 1.00, mean change: 0.10
    Dominant constraint: unknown (contribution 0.0%)

  accept_load:
    Maximum change: 1.00, mean change: 0.13
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 405.00, mean change: 81.11
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 405.00, mean change: 8.11
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 0.99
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

  Q_load_t:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_off_t:
    Maximum change: 405.00, mean change: 81.11
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 405.00, mean change: 81.11
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 10772.73, mean change: 2224.71
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 1.92
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.12
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 3282 suggestions

  🟢 [LOW] C11_load_mono_BW01_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW01_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW01_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW01_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW02_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW02_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW02_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW02_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW03_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW03_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW03_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW03_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW04_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW04_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW04_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW04_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C11b_load_zero_BW01_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11b_load_zero_BW01_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C11b_load_zero_BW02_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11b_load_zero_BW02_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C11b_load_zero_BW03_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11b_load_zero_BW03_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C11b_load_zero_BW04_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11b_load_zero_BW04_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_load_floor_BW01_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_load_floor_BW01_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_load_floor_BW02_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_load_floor_BW02_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_load_floor_BW03_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_load_floor_BW03_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_load_floor_BW04_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_load_floor_BW04_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t11 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t11 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t32 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t32 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t36 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t36 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t11 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t11 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t32 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t32 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t36 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t36 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t11 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t11 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t32 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t32 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t36 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t36 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t11 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t11 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t32 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t32 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t36 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t36 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t31 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t31 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t31 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t31 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t31 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t31 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t31 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t31 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t18_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t18_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t18_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t18_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t18_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t18_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t28_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t28_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t18_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t18_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t18_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t18_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t18_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t18_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t18_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t18_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t18_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t18_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t18_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t18_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t19_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t19_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t19_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t19_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t19_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t19_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t20_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t20_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t20_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t20_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t28_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t28_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t28_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t28_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t28_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t28_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t28_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t28_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t18_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t18_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t18_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t18_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t18_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t18_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t18_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t18_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t18_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t18_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t18_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t18_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t19_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t19_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t19_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t19_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t19_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t19_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t27_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t27_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t27_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t27_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t27_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t27_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t28_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t28_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t28_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t28_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t28_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t28_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t28_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t28_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t0_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t0_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t0_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t0_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t0_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t0_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t12_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t12_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t12_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t12_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t12_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t12_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t13_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t13_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t13_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t13_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t13_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t13_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t1_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t1_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t1_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t1_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t1_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t1_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t36_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t36_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t36_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t36_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t36_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t36_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t37_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t37_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t37_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t37_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t37_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t37_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t38_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t38_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t38_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t38_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t38_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t38_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t39_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t39_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t39_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t39_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t39_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t39_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t40_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t40_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t40_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t40_f4 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-39.32) and is the main trigger of constraint sensitivity

[Top 150 Constraint Attribution Report Across Remaining Periods]
  Aggregated from 22 remaining periods; showing top 150 of 65252 constraints by average sensitivity.

  [1] C22b_en_ub_BW02_t2_f3
    Average sensitivity: 0.336 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.993, slack_mean_ratio=0.993
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [2] C22b_en_ub_BW02_t2_f5
    Average sensitivity: 0.336 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.993, slack_mean_ratio=0.993
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [3] C22b_en_ub_BW02_t2_f7
    Average sensitivity: 0.336 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.993, slack_mean_ratio=0.993
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [4] C22b_en_ub_BW03_t2_f3
    Average sensitivity: 0.336 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.993, slack_mean_ratio=0.993
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [5] C22b_en_ub_BW03_t2_f5
    Average sensitivity: 0.336 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.993, slack_mean_ratio=0.993
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [6] C22b_en_ub_BW03_t2_f7
    Average sensitivity: 0.336 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.993, slack_mean_ratio=0.993
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [7] C22b_en_ub_BW04_t2_f3
    Average sensitivity: 0.336 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.993, slack_mean_ratio=0.993
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [8] C22b_en_ub_BW04_t2_f5
    Average sensitivity: 0.336 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.993, slack_mean_ratio=0.993
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [9] C22b_en_ub_BW04_t2_f7
    Average sensitivity: 0.336 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.993, slack_mean_ratio=0.993
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [10] C22b_en_ub_BW01_t6_f3
    Average sensitivity: 0.336 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.993, slack_mean_ratio=0.993
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [11] C4b_self_ub_BW02_t2
    Average sensitivity: 0.333 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=13090909.811, slack_mean_ratio=13090909.811
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [12] C4b_self_ub_BW03_t2
    Average sensitivity: 0.333 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=13090909.811, slack_mean_ratio=13090909.811
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [13] C6b_QE_ub_BW02_t2
    Average sensitivity: 0.333 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=13090909.811, slack_mean_ratio=13090909.811
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [14] C6b_QE_ub_BW03_t2
    Average sensitivity: 0.333 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=13090909.811, slack_mean_ratio=13090909.811
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [15] C4b_self_ub_BW04_t2
    Average sensitivity: 0.333 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=13090909.811, slack_mean_ratio=13090909.811
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [16] C6b_QE_ub_BW04_t2
    Average sensitivity: 0.333 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=13090909.811, slack_mean_ratio=13090909.811
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [17] C22b_en_ub_BW04_t4_f3
    Average sensitivity: 0.331 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=0.986, slack_mean_ratio=0.986
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [18] C22b_en_ub_BW04_t4_f5
    Average sensitivity: 0.331 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=0.986, slack_mean_ratio=0.986
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [19] C22b_en_ub_BW04_t4_f7
    Average sensitivity: 0.331 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=0.986, slack_mean_ratio=0.986
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [20] C22b_en_ub_BW02_t4_f3
    Average sensitivity: 0.331 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=0.986, slack_mean_ratio=0.986
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [21] C22b_en_ub_BW02_t4_f5
    Average sensitivity: 0.331 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=0.986, slack_mean_ratio=0.986
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [22] C22b_en_ub_BW02_t4_f7
    Average sensitivity: 0.331 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=0.986, slack_mean_ratio=0.986
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [23] C22b_en_ub_BW03_t4_f3
    Average sensitivity: 0.331 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=0.986, slack_mean_ratio=0.986
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [24] C22b_en_ub_BW03_t4_f5
    Average sensitivity: 0.331 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=0.986, slack_mean_ratio=0.986
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [25] C22b_en_ub_BW03_t4_f7
    Average sensitivity: 0.331 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=0.986, slack_mean_ratio=0.986
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [26] C22b_en_ub_BW02_t1_f3
    Average sensitivity: 0.331 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=0.948, slack_mean_ratio=0.948
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [27] C22b_en_ub_BW02_t1_f5
    Average sensitivity: 0.331 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=0.948, slack_mean_ratio=0.948
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [28] C22b_en_ub_BW02_t1_f7
    Average sensitivity: 0.331 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=0.948, slack_mean_ratio=0.948
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [29] C22b_en_ub_BW04_t1_f3
    Average sensitivity: 0.331 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=0.948, slack_mean_ratio=0.948
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [30] C22b_en_ub_BW04_t1_f5
    Average sensitivity: 0.331 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=0.948, slack_mean_ratio=0.948
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [31] C22b_en_ub_BW04_t1_f7
    Average sensitivity: 0.331 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=0.948, slack_mean_ratio=0.948
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [32] C22b_en_ub_BW03_t1_f3
    Average sensitivity: 0.331 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=0.948, slack_mean_ratio=0.948
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [33] C22b_en_ub_BW03_t1_f5
    Average sensitivity: 0.331 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=0.948, slack_mean_ratio=0.948
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [34] C22b_en_ub_BW03_t1_f7
    Average sensitivity: 0.331 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=0.948, slack_mean_ratio=0.948
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [35] C22b_en_ub_BW01_t1_f3
    Average sensitivity: 0.330 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=0.947, slack_mean_ratio=0.947
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [36] C22b_en_ub_BW01_t1_f5
    Average sensitivity: 0.330 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=0.947, slack_mean_ratio=0.947
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [37] C22b_en_ub_BW01_t1_f7
    Average sensitivity: 0.330 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=0.947, slack_mean_ratio=0.947
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [38] C3b_off_accept_BW02_t2_p0
    Average sensitivity: 0.330 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.974, slack_mean_ratio=0.974
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [39] C3b_off_accept_BW03_t2_p0
    Average sensitivity: 0.330 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.974, slack_mean_ratio=0.974
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [40] C3b_off_assign_BW02_t2_p0
    Average sensitivity: 0.330 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.974, slack_mean_ratio=0.974
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [41] C3b_off_assign_BW03_t2_p0
    Average sensitivity: 0.330 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.974, slack_mean_ratio=0.974
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [42] C7_load_ub_BW02_t2
    Average sensitivity: 0.330 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.974, slack_mean_ratio=0.974
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [43] C7_load_ub_BW03_t2
    Average sensitivity: 0.330 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.974, slack_mean_ratio=0.974
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [44] C3b_off_accept_BW04_t2_p0
    Average sensitivity: 0.330 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.974, slack_mean_ratio=0.974
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [45] C3b_off_assign_BW04_t2_p0
    Average sensitivity: 0.330 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.974, slack_mean_ratio=0.974
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [46] C7_load_ub_BW04_t2
    Average sensitivity: 0.330 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.974, slack_mean_ratio=0.974
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [47] C22b_en_ub_BW01_t10_f3
    Average sensitivity: 0.330 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.955, slack_mean_ratio=0.955
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [48] C22b_en_ub_BW01_t10_f7
    Average sensitivity: 0.330 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.955, slack_mean_ratio=0.955
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [49] C22b_en_ub_BW02_t10_f3
    Average sensitivity: 0.330 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.955, slack_mean_ratio=0.955
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [50] C22b_en_ub_BW02_t10_f7
    Average sensitivity: 0.330 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.955, slack_mean_ratio=0.955
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [51] C22b_en_ub_BW03_t10_f3
    Average sensitivity: 0.330 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.955, slack_mean_ratio=0.955
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [52] C22b_en_ub_BW03_t10_f7
    Average sensitivity: 0.330 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.955, slack_mean_ratio=0.955
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [53] C22b_en_ub_BW01_t9_f3
    Average sensitivity: 0.329 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.950, slack_mean_ratio=0.950
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [54] C22b_en_ub_BW01_t9_f5
    Average sensitivity: 0.329 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.950, slack_mean_ratio=0.950
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [55] C22b_en_ub_BW01_t9_f7
    Average sensitivity: 0.329 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.950, slack_mean_ratio=0.950
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [56] C22b_en_ub_BW04_t10_f3
    Average sensitivity: 0.328 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.949, slack_mean_ratio=0.949
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [57] C22b_en_ub_BW04_t10_f7
    Average sensitivity: 0.328 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.949, slack_mean_ratio=0.949
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [58] C22b_en_ub_BW01_t3_f3
    Average sensitivity: 0.328 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.948, slack_mean_ratio=0.948
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [59] C22b_en_ub_BW01_t3_f7
    Average sensitivity: 0.328 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.948, slack_mean_ratio=0.948
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [60] C3b_off_accept_BW01_t1_p0
    Average sensitivity: 0.328 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=0.938, slack_mean_ratio=0.938
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [61] C3b_off_assign_BW01_t1_p0
    Average sensitivity: 0.328 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=0.938, slack_mean_ratio=0.938
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [62] C7_load_ub_BW01_t1
    Average sensitivity: 0.328 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=0.938, slack_mean_ratio=0.938
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [63] C3b_off_accept_BW02_t1_p0
    Average sensitivity: 0.327 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=0.936, slack_mean_ratio=0.936
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [64] C3b_off_assign_BW02_t1_p0
    Average sensitivity: 0.327 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=0.936, slack_mean_ratio=0.936
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [65] C7_load_ub_BW02_t1
    Average sensitivity: 0.327 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=0.936, slack_mean_ratio=0.936
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [66] C3b_off_accept_BW04_t1_p0
    Average sensitivity: 0.327 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=0.936, slack_mean_ratio=0.936
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [67] C3b_off_assign_BW04_t1_p0
    Average sensitivity: 0.327 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=0.936, slack_mean_ratio=0.936
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [68] C7_load_ub_BW04_t1
    Average sensitivity: 0.327 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=0.936, slack_mean_ratio=0.936
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [69] C3b_off_accept_BW03_t1_p0
    Average sensitivity: 0.327 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=0.936, slack_mean_ratio=0.936
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [70] C3b_off_assign_BW03_t1_p0
    Average sensitivity: 0.327 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=0.936, slack_mean_ratio=0.936
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [71] C7_load_ub_BW03_t1
    Average sensitivity: 0.327 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.773, slack_max_ratio=0.936, slack_mean_ratio=0.936
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [72] C3b_off_accept_BW01_t6_p0
    Average sensitivity: 0.327 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.963, slack_mean_ratio=0.963
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [73] C3b_off_assign_BW01_t6_p0
    Average sensitivity: 0.327 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.963, slack_mean_ratio=0.963
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [74] C7_load_ub_BW01_t6
    Average sensitivity: 0.327 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.963, slack_mean_ratio=0.963
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [75] C22b_en_ub_BW04_t0_f3
    Average sensitivity: 0.326 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.941, slack_mean_ratio=0.941
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [76] C22b_en_ub_BW04_t0_f5
    Average sensitivity: 0.326 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.941, slack_mean_ratio=0.941
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [77] C22b_en_ub_BW04_t0_f7
    Average sensitivity: 0.326 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.941, slack_mean_ratio=0.941
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [78] C22b_en_ub_BW02_t0_f3
    Average sensitivity: 0.326 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.941, slack_mean_ratio=0.941
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [79] C22b_en_ub_BW02_t0_f5
    Average sensitivity: 0.326 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.941, slack_mean_ratio=0.941
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [80] C22b_en_ub_BW02_t0_f7
    Average sensitivity: 0.326 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.941, slack_mean_ratio=0.941
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [81] C22b_en_ub_BW03_t0_f3
    Average sensitivity: 0.326 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.941, slack_mean_ratio=0.941
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [82] C22b_en_ub_BW03_t0_f5
    Average sensitivity: 0.326 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.941, slack_mean_ratio=0.941
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [83] C22b_en_ub_BW03_t0_f7
    Average sensitivity: 0.326 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.941, slack_mean_ratio=0.941
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [84] C3b_off_accept_BW04_t4_p0
    Average sensitivity: 0.325 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=0.965, slack_mean_ratio=0.965
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [85] C3b_off_assign_BW04_t4_p0
    Average sensitivity: 0.325 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=0.965, slack_mean_ratio=0.965
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [86] C7_load_ub_BW04_t4
    Average sensitivity: 0.325 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=0.965, slack_mean_ratio=0.965
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [87] C22b_en_ub_BW01_t8_f3
    Average sensitivity: 0.325 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.682, slack_max_ratio=0.946, slack_mean_ratio=0.946
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [88] C22b_en_ub_BW01_t8_f5
    Average sensitivity: 0.325 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.682, slack_max_ratio=0.946, slack_mean_ratio=0.946
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [89] C22b_en_ub_BW01_t8_f7
    Average sensitivity: 0.325 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.682, slack_max_ratio=0.946, slack_mean_ratio=0.946
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [90] C3b_off_accept_BW02_t4_p0
    Average sensitivity: 0.325 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=0.964, slack_mean_ratio=0.964
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [91] C3b_off_accept_BW03_t4_p0
    Average sensitivity: 0.325 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=0.964, slack_mean_ratio=0.964
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [92] C3b_off_assign_BW02_t4_p0
    Average sensitivity: 0.325 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=0.964, slack_mean_ratio=0.964
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [93] C3b_off_assign_BW03_t4_p0
    Average sensitivity: 0.325 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=0.964, slack_mean_ratio=0.964
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [94] C7_load_ub_BW02_t4
    Average sensitivity: 0.325 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=0.964, slack_mean_ratio=0.964
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [95] C7_load_ub_BW03_t4
    Average sensitivity: 0.325 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=0.964, slack_mean_ratio=0.964
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [96] C22b_en_ub_BW02_t3_f3
    Average sensitivity: 0.324 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=0.972, slack_mean_ratio=0.972
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [97] C22b_en_ub_BW02_t3_f7
    Average sensitivity: 0.324 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=0.972, slack_mean_ratio=0.972
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [98] C22b_en_ub_BW03_t3_f3
    Average sensitivity: 0.324 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=0.972, slack_mean_ratio=0.972
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [99] C22b_en_ub_BW03_t3_f7
    Average sensitivity: 0.324 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=0.972, slack_mean_ratio=0.972
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [100] C22b_en_ub_BW04_t3_f3
    Average sensitivity: 0.324 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=0.972, slack_mean_ratio=0.972
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [101] C22b_en_ub_BW04_t3_f7
    Average sensitivity: 0.324 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=0.972, slack_mean_ratio=0.972
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [102] C22b_en_ub_BW01_t4_f3
    Average sensitivity: 0.324 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.682, slack_max_ratio=0.943, slack_mean_ratio=0.943
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [103] C22b_en_ub_BW01_t4_f5
    Average sensitivity: 0.324 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.682, slack_max_ratio=0.943, slack_mean_ratio=0.943
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [104] C22b_en_ub_BW01_t4_f7
    Average sensitivity: 0.324 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.682, slack_max_ratio=0.943, slack_mean_ratio=0.943
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [105] C22b_en_ub_BW02_t6_f3
    Average sensitivity: 0.323 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=0.977, slack_mean_ratio=0.977
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [106] C22b_en_ub_BW03_t6_f3
    Average sensitivity: 0.323 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=0.977, slack_mean_ratio=0.977
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [107] C22b_en_ub_BW01_t2_f3
    Average sensitivity: 0.323 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.949, slack_mean_ratio=0.949
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [108] C22b_en_ub_BW01_t2_f5
    Average sensitivity: 0.323 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.949, slack_mean_ratio=0.949
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [109] C22b_en_ub_BW01_t2_f7
    Average sensitivity: 0.323 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.949, slack_mean_ratio=0.949
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [110] C3b_off_accept_BW01_t3_p0
    Average sensitivity: 0.323 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.930, slack_mean_ratio=0.930
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [111] C3b_off_assign_BW01_t3_p0
    Average sensitivity: 0.323 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.930, slack_mean_ratio=0.930
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [112] C7_load_ub_BW01_t3
    Average sensitivity: 0.323 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.930, slack_mean_ratio=0.930
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [113] C3b_off_accept_BW04_t0_p0
    Average sensitivity: 0.322 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.929, slack_mean_ratio=0.929
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [114] C3b_off_assign_BW04_t0_p0
    Average sensitivity: 0.322 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.929, slack_mean_ratio=0.929
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [115] C7_load_ub_BW04_t0
    Average sensitivity: 0.322 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.929, slack_mean_ratio=0.929
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [116] C3b_off_accept_BW02_t0_p0
    Average sensitivity: 0.322 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.929, slack_mean_ratio=0.929
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [117] C3b_off_assign_BW02_t0_p0
    Average sensitivity: 0.322 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.929, slack_mean_ratio=0.929
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [118] C7_load_ub_BW02_t0
    Average sensitivity: 0.322 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.929, slack_mean_ratio=0.929
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [119] C3b_off_accept_BW03_t0_p0
    Average sensitivity: 0.322 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.929, slack_mean_ratio=0.929
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [120] C3b_off_assign_BW03_t0_p0
    Average sensitivity: 0.322 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.929, slack_mean_ratio=0.929
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [121] C7_load_ub_BW03_t0
    Average sensitivity: 0.322 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.727, slack_max_ratio=0.929, slack_mean_ratio=0.929
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [122] C22b_en_ub_BW01_t7_f3
    Average sensitivity: 0.322 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.946, slack_mean_ratio=0.946
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [123] C22b_en_ub_BW01_t7_f5
    Average sensitivity: 0.322 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.946, slack_mean_ratio=0.946
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [124] C22b_en_ub_BW01_t7_f7
    Average sensitivity: 0.322 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.946, slack_mean_ratio=0.946
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [125] C22b_en_ub_BW02_t9_f3
    Average sensitivity: 0.321 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.942, slack_mean_ratio=0.942
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [126] C22b_en_ub_BW02_t9_f5
    Average sensitivity: 0.321 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.942, slack_mean_ratio=0.942
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [127] C22b_en_ub_BW02_t9_f7
    Average sensitivity: 0.321 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.942, slack_mean_ratio=0.942
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [128] C22b_en_ub_BW03_t9_f3
    Average sensitivity: 0.321 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.942, slack_mean_ratio=0.942
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [129] C22b_en_ub_BW03_t9_f5
    Average sensitivity: 0.321 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.942, slack_mean_ratio=0.942
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [130] C22b_en_ub_BW03_t9_f7
    Average sensitivity: 0.321 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.942, slack_mean_ratio=0.942
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [131] C22b_en_ub_BW01_t5_f3
    Average sensitivity: 0.320 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.941, slack_mean_ratio=0.941
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [132] C22b_en_ub_BW01_t5_f7
    Average sensitivity: 0.320 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.941, slack_mean_ratio=0.941
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [133] C4b_self_ub_BW01_t2
    Average sensitivity: 0.320 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=11136364.313, slack_mean_ratio=11136364.313
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [134] C6b_QE_ub_BW01_t2
    Average sensitivity: 0.320 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.818, slack_max_ratio=11136364.313, slack_mean_ratio=11136364.313
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [135] C22b_en_ub_BW01_t6_f5
    Average sensitivity: 0.320 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=0.947, slack_mean_ratio=0.947
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [136] C22b_en_ub_BW01_t6_f7
    Average sensitivity: 0.320 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=0.947, slack_mean_ratio=0.947
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [137] C22b_en_ub_BW04_t9_f3
    Average sensitivity: 0.319 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.937, slack_mean_ratio=0.937
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [138] C22b_en_ub_BW04_t9_f5
    Average sensitivity: 0.319 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.937, slack_mean_ratio=0.937
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [139] C22b_en_ub_BW04_t9_f7
    Average sensitivity: 0.319 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=0.937, slack_mean_ratio=0.937
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [140] C3b_off_accept_BW01_t4_p0
    Average sensitivity: 0.319 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.682, slack_max_ratio=0.928, slack_mean_ratio=0.928
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [141] C3b_off_assign_BW01_t4_p0
    Average sensitivity: 0.319 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.682, slack_max_ratio=0.928, slack_mean_ratio=0.928
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [142] C7_load_ub_BW01_t4
    Average sensitivity: 0.319 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.682, slack_max_ratio=0.928, slack_mean_ratio=0.928
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [143] C3b_off_accept_BW04_t3_p0
    Average sensitivity: 0.319 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=0.953, slack_mean_ratio=0.953
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [144] C3b_off_assign_BW04_t3_p0
    Average sensitivity: 0.319 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=0.953, slack_mean_ratio=0.953
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [145] C7_load_ub_BW04_t3
    Average sensitivity: 0.319 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=0.953, slack_mean_ratio=0.953
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [146] C3b_off_accept_BW02_t3_p0
    Average sensitivity: 0.319 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=0.953, slack_mean_ratio=0.953
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [147] C3b_off_accept_BW03_t3_p0
    Average sensitivity: 0.319 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=0.953, slack_mean_ratio=0.953
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [148] C3b_off_assign_BW02_t3_p0
    Average sensitivity: 0.319 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=0.953, slack_mean_ratio=0.953
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [149] C3b_off_assign_BW03_t3_p0
    Average sensitivity: 0.319 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=0.953, slack_mean_ratio=0.953
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

  [150] C7_load_ub_BW02_t3
    Average sensitivity: 0.319 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 1,267,998.53
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=0.953, slack_mean_ratio=0.953
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250206', '20250205', '20250208', '20250214', '20250227']

============================================================
