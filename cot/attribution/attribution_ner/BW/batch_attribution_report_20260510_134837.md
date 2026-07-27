
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (30 periods)
  20251101: objective_diff=-650,290.65, top_constraint=C15_ramp_up_BW01_t30, worst_forecast=P_E_hat
  20251102: objective_diff=-112,959.99, top_constraint=C11_load_mono_BW01_p2, worst_forecast=P_E_hat
  20251103: objective_diff=-85,210.14, top_constraint=C15_ramp_up_BW01_t28, worst_forecast=P_E_hat
  20251104: objective_diff=+181,848.28, top_constraint=C22a_en_lb_BW02_t17_f2, worst_forecast=P_E_hat
  20251105: objective_diff=-602,493.53, top_constraint=C11_load_mono_BW01_p2, worst_forecast=P_E_hat
  20251106: objective_diff=+211,412.77, top_constraint=C15_ramp_up_BW01_t36, worst_forecast=P_E_hat
  20251107: objective_diff=+317,430.67, top_constraint=C11_load_mono_BW01_p2, worst_forecast=P_E_hat
  20251108: objective_diff=+120,886.99, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat
  20251109: objective_diff=-432,934.32, top_constraint=C15_ramp_up_BW01_t36, worst_forecast=P_E_hat
  20251110: objective_diff=+234,600.63, top_constraint=C15_ramp_up_BW01_t36, worst_forecast=P_E_hat
  20251111: objective_diff=+171,968.77, top_constraint=C22a_en_lb_BW02_t22_f7, worst_forecast=P_E_hat
  20251112: objective_diff=+357,168.52, top_constraint=C15_ramp_up_BW01_t38, worst_forecast=P_E_hat
  20251113: objective_diff=+447,804.83, top_constraint=C15_ramp_up_BW01_t37, worst_forecast=P_E_hat
  20251114: objective_diff=+549,041.59, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat
  20251115: objective_diff=-334,425.82, top_constraint=C16_ramp_dn_BW01_t15, worst_forecast=P_E_hat
  20251116: objective_diff=+173,500.18, top_constraint=C22a_en_lb_BW03_t18_f3, worst_forecast=P_E_hat
  20251117: objective_diff=+112,540.67, top_constraint=C15_ramp_up_BW01_t37, worst_forecast=P_E_hat
  20251118: objective_diff=+584,116.88, top_constraint=C16_ramp_dn_BW01_t15, worst_forecast=P_E_hat
  20251119: objective_diff=+601,216.12, top_constraint=C15_ramp_up_BW01_t35, worst_forecast=P_E_hat
  20251120: objective_diff=+109,496.50, top_constraint=C15_ramp_up_BW01_t25, worst_forecast=P_E_hat
  20251121: objective_diff=+141,757.89, top_constraint=C15_ramp_up_BW01_t36, worst_forecast=P_E_hat
  20251122: objective_diff=+748,290.22, top_constraint=C11_load_mono_BW01_p4, worst_forecast=P_E_hat
  20251123: objective_diff=+801,265.60, top_constraint=C11_load_mono_BW01_p2, worst_forecast=P_E_hat
  20251124: objective_diff=+532,469.85, top_constraint=C15_ramp_up_BW01_t37, worst_forecast=P_E_hat
  20251125: objective_diff=-555,753.80, top_constraint=C16_ramp_dn_BW01_t13, worst_forecast=P_E_hat
  20251126: objective_diff=+320,695.82, top_constraint=C15_ramp_up_BW04_t10, worst_forecast=P_E_hat
  20251127: objective_diff=+277,465.62, top_constraint=C11_load_mono_BW01_p2, worst_forecast=P_E_hat
  20251128: objective_diff=+705,515.23, top_constraint=C15_ramp_up_BW01_t35, worst_forecast=P_E_hat
  20251129: objective_diff=+280,355.74, top_constraint=C11_load_mono_BW01_p2, worst_forecast=P_E_hat
  20251130: objective_diff=+672,379.82, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[High-Frequency Sensitive Constraints Across Periods] (30 periods)

[Objective Difference Statistics]
  Mean: +195972.03
  Standard deviation: 400019.42
  Max: +801265.60
  Min: -650290.65

[Batch Forecast Bias Summary]
  P_E_hat: avg_MAE=17.43, avg_RMSE=22.53, avg_MBE=-7.39, normal_ratio=0.23, heavy_tail_ratio=0.93, worst_grade=INVALID

[Pooled Forecast-vs-Actual Statistical Analysis Across All Periods]

[Forecast Error Statistics]
  P_E_hat: MAE=17.43, bias=-7.39, MAPE=559025.6%

[Forecast-vs-Actual Bias Statistical Analysis]
  Features analyzed: 1
  Worst feature by RMSE: P_E_hat (RMSE=23.16)
  Non-normal features: ['P_E_hat']
  Heavy-tail features: ['P_E_hat']
  Unreliable features: ['P_E_hat']
  Showing top 1 of 1 feature bias reports

  [Feature] P_E_hat
    Accuracy: MAE=17.43, RMSE=23.16, MAPE=92.97%, MBE=-7.39, R2=0.995
    Distribution: std=21.95, skew=+0.97, kurtosis=+4.79, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-34.91, P50=-10.04, P95=29.63, heavy_tail=True (extreme_ratio=5.21%)
    Temporal: serial_corr=True, trend=退化 (+11178654332.23)
    Conditional: high_vol_mape=0.00%, calm_mape=5589327253.38%, direction_acc=92.78%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

[Batch Summary Rows]

  Period: 20251101
    objective_pred: 2.58601e+06
    objective_true: 1.93572e+06
    objective_diff: -650291
    objective_diff_pct: -25.15
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t30
    top_sensitivity_score: 0.36
    total_binding_change: 857
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 23.17
    overall_diagnosis: P_E_hat has the largest systematic bias (+4.66) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t30
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW02_t30
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW03_t30
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20251102
    objective_pred: 2.01469e+06
    objective_true: 1.90173e+06
    objective_diff: -112960
    objective_diff_pct: -5.61
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p2
    top_sensitivity_score: 0.36
    total_binding_change: 753
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 18.76
    overall_diagnosis: P_E_hat has the largest systematic bias (-3.49) and is the main trigger of constraint sensitivity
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

  Period: 20251103
    objective_pred: 4.0142e+06
    objective_true: 3.92899e+06
    objective_diff: -85210.1
    objective_diff_pct: -2.12
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t28
    top_sensitivity_score: 0.36
    total_binding_change: 323
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 20.03
    overall_diagnosis: P_E_hat has the largest systematic bias (+1.08) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t28
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW02_t28
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW03_t28
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20251104
    objective_pred: 1.87643e+06
    objective_true: 2.05828e+06
    objective_diff: 181848
    objective_diff_pct: 9.69
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C22a_en_lb_BW02_t17_f2
    top_sensitivity_score: 0.36
    total_binding_change: 608
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 21.54
    overall_diagnosis: P_E_hat has the largest systematic bias (-8.74) and is the main trigger of constraint sensitivity
    top1_constraint: C22a_en_lb_BW02_t17_f2
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C22a_en_lb_BW02_t17_f4
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C22a_en_lb_BW02_t17_f6
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20251105
    objective_pred: 1.81015e+06
    objective_true: 1.20765e+06
    objective_diff: -602494
    objective_diff_pct: -33.28
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p2
    top_sensitivity_score: 0.36
    total_binding_change: 825
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 21.71
    overall_diagnosis: P_E_hat has the largest systematic bias (+5.34) and is the main trigger of constraint sensitivity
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

  Period: 20251106
    objective_pred: 3.11277e+06
    objective_true: 3.32418e+06
    objective_diff: 211413
    objective_diff_pct: 6.79
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t36
    top_sensitivity_score: 0.36
    total_binding_change: 261
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 19.79
    overall_diagnosis: P_E_hat has the largest systematic bias (-7.91) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t36
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW02_t36
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW03_t36
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20251107
    objective_pred: 1.73778e+06
    objective_true: 2.05521e+06
    objective_diff: 317431
    objective_diff_pct: 18.27
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p2
    top_sensitivity_score: 0.36
    total_binding_change: 1755
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 13.83
    overall_diagnosis: P_E_hat has the largest systematic bias (-9.14) and is the main trigger of constraint sensitivity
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

  Period: 20251108
    objective_pred: 661833
    objective_true: 782720
    objective_diff: 120887
    objective_diff_pct: 18.27
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 1332
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 12.17
    overall_diagnosis: P_E_hat has the largest systematic bias (-5.67) and is the main trigger of constraint sensitivity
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

  Period: 20251109
    objective_pred: 2.25546e+06
    objective_true: 1.82253e+06
    objective_diff: -432934
    objective_diff_pct: -19.19
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t36
    top_sensitivity_score: 0.36
    total_binding_change: 661
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 19.02
    overall_diagnosis: P_E_hat has the largest systematic bias (+2.92) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t36
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t37
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW02_t36
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20251110
    objective_pred: 2.75117e+06
    objective_true: 2.98577e+06
    objective_diff: 234601
    objective_diff_pct: 8.53
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t36
    top_sensitivity_score: 0.36
    total_binding_change: 555
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 20.55
    overall_diagnosis: P_E_hat has the largest systematic bias (-9.81) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t36
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t37
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW02_t36
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20251111
    objective_pred: 927994
    objective_true: 1.09996e+06
    objective_diff: 171969
    objective_diff_pct: 18.53
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C22a_en_lb_BW02_t22_f7
    top_sensitivity_score: 0.36
    total_binding_change: 561
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 15.83
    overall_diagnosis: P_E_hat has the largest systematic bias (-9.40) and is the main trigger of constraint sensitivity
    top1_constraint: C22a_en_lb_BW02_t22_f7
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C22a_en_lb_BW02_t27_f7
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C22a_en_lb_BW02_t32_f7
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20251112
    objective_pred: 997141
    objective_true: 1.35431e+06
    objective_diff: 357169
    objective_diff_pct: 35.82
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t38
    top_sensitivity_score: 0.36
    total_binding_change: 679
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 19.86
    overall_diagnosis: P_E_hat has the largest systematic bias (-13.31) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t38
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW02_t38
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW03_t38
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20251113
    objective_pred: 595788
    objective_true: 1.04359e+06
    objective_diff: 447805
    objective_diff_pct: 75.16
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t37
    top_sensitivity_score: 0.36
    total_binding_change: 673
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 16.66
    overall_diagnosis: P_E_hat has the largest systematic bias (-13.28) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t37
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW02_t37
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW03_t37
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20251114
    objective_pred: 1.45659e+06
    objective_true: 2.00563e+06
    objective_diff: 549042
    objective_diff_pct: 37.69
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 1402
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 10.45
    overall_diagnosis: P_E_hat has the largest systematic bias (-9.83) and is the main trigger of constraint sensitivity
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

  Period: 20251115
    objective_pred: 1.99762e+06
    objective_true: 1.66319e+06
    objective_diff: -334426
    objective_diff_pct: -16.74
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C16_ramp_dn_BW01_t15
    top_sensitivity_score: 0.36
    total_binding_change: 704
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 19.49
    overall_diagnosis: P_E_hat has the largest systematic bias (+1.17) and is the main trigger of constraint sensitivity
    top1_constraint: C16_ramp_dn_BW01_t15
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C16_ramp_dn_BW01_t31
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C16_ramp_dn_BW02_t15
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20251116
    objective_pred: 1.17991e+06
    objective_true: 1.35341e+06
    objective_diff: 173500
    objective_diff_pct: 14.7
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C22a_en_lb_BW03_t18_f3
    top_sensitivity_score: 0.36
    total_binding_change: 510
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 7.76
    overall_diagnosis: P_E_hat has the largest systematic bias (-3.44) and is the main trigger of constraint sensitivity
    top1_constraint: C22a_en_lb_BW03_t18_f3
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C22a_en_lb_BW03_t18_f5
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C22a_en_lb_BW03_t18_f7
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20251117
    objective_pred: 408548
    objective_true: 521088
    objective_diff: 112541
    objective_diff_pct: 27.55
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t37
    top_sensitivity_score: 0.36
    total_binding_change: 324
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 15.73
    overall_diagnosis: P_E_hat has the largest systematic bias (-7.50) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t37
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW02_t37
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW03_t37
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20251118
    objective_pred: 923360
    objective_true: 1.50748e+06
    objective_diff: 584117
    objective_diff_pct: 63.26
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C16_ramp_dn_BW01_t15
    top_sensitivity_score: 0.36
    total_binding_change: 925
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 18.53
    overall_diagnosis: P_E_hat has the largest systematic bias (-14.35) and is the main trigger of constraint sensitivity
    top1_constraint: C16_ramp_dn_BW01_t15
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C16_ramp_dn_BW02_t15
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C16_ramp_dn_BW03_t15
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20251119
    objective_pred: 1.78444e+06
    objective_true: 2.38566e+06
    objective_diff: 601216
    objective_diff_pct: 33.69
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t35
    top_sensitivity_score: 0.36
    total_binding_change: 670
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 18.58
    overall_diagnosis: P_E_hat has the largest systematic bias (-14.29) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t35
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW02_t35
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW03_t35
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20251120
    objective_pred: 4.26199e+06
    objective_true: 4.37149e+06
    objective_diff: 109496
    objective_diff_pct: 2.57
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t25
    top_sensitivity_score: 0.36
    total_binding_change: 621
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 16.18
    overall_diagnosis: P_E_hat has the largest systematic bias (-5.71) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t25
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t35
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW02_t25
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20251121
    objective_pred: 3.21381e+06
    objective_true: 3.35557e+06
    objective_diff: 141758
    objective_diff_pct: 4.41
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t36
    top_sensitivity_score: 0.36
    total_binding_change: 666
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 10.73
    overall_diagnosis: P_E_hat has the largest systematic bias (-3.56) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t36
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t37
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW01_t5
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20251122
    objective_pred: 782597
    objective_true: 1.53089e+06
    objective_diff: 748290
    objective_diff_pct: 95.62
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p4
    top_sensitivity_score: 0.36
    total_binding_change: 1590
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 17.71
    overall_diagnosis: P_E_hat has the largest systematic bias (-15.73) and is the main trigger of constraint sensitivity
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

  Period: 20251123
    objective_pred: 2.52607e+06
    objective_true: 3.32733e+06
    objective_diff: 801266
    objective_diff_pct: 31.72
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p2
    top_sensitivity_score: 0.36
    total_binding_change: 784
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 21.46
    overall_diagnosis: P_E_hat has the largest systematic bias (-17.77) and is the main trigger of constraint sensitivity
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

  Period: 20251124
    objective_pred: 1.04043e+06
    objective_true: 1.5729e+06
    objective_diff: 532470
    objective_diff_pct: 51.18
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t37
    top_sensitivity_score: 0.36
    total_binding_change: 594
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 12.7
    overall_diagnosis: P_E_hat has the largest systematic bias (-11.66) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t37
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW02_t37
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW03_t37
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20251125
    objective_pred: 9.77589e+06
    objective_true: 9.22014e+06
    objective_diff: -555754
    objective_diff_pct: -5.68
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C16_ramp_dn_BW01_t13
    top_sensitivity_score: 0.36
    total_binding_change: 430
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 18.33
    overall_diagnosis: P_E_hat has the largest systematic bias (+9.15) and is the main trigger of constraint sensitivity
    top1_constraint: C16_ramp_dn_BW01_t13
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C16_ramp_dn_BW01_t27
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C16_ramp_dn_BW02_t13
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20251126
    objective_pred: 1.8803e+07
    objective_true: 1.91236e+07
    objective_diff: 320696
    objective_diff_pct: 1.71
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW04_t10
    top_sensitivity_score: 0.36
    total_binding_change: 849
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 17.48
    overall_diagnosis: P_E_hat has the largest systematic bias (-6.51) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW04_t10
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C16_ramp_dn_BW02_t5
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C16_ramp_dn_BW03_t5
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20251127
    objective_pred: 1.79512e+06
    objective_true: 2.07259e+06
    objective_diff: 277466
    objective_diff_pct: 15.46
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p2
    top_sensitivity_score: 0.36
    total_binding_change: 1013
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 23.75
    overall_diagnosis: P_E_hat has the largest systematic bias (-9.28) and is the main trigger of constraint sensitivity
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

  Period: 20251128
    objective_pred: 2.3728e+06
    objective_true: 3.07831e+06
    objective_diff: 705515
    objective_diff_pct: 29.73
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t35
    top_sensitivity_score: 0.36
    total_binding_change: 523
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 17.64
    overall_diagnosis: P_E_hat has the largest systematic bias (-15.15) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t35
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW02_t35
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW03_t35
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20251129
    objective_pred: 965677
    objective_true: 1.24603e+06
    objective_diff: 280356
    objective_diff_pct: 29.03
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p2
    top_sensitivity_score: 0.36
    total_binding_change: 856
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 12.56
    overall_diagnosis: P_E_hat has the largest systematic bias (-9.60) and is the main trigger of constraint sensitivity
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

  Period: 20251130
    objective_pred: 25981.8
    objective_true: 698362
    objective_diff: 672380
    objective_diff_pct: 2587.88
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 1155
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 20.96
    overall_diagnosis: P_E_hat has the largest systematic bias (-20.96) and is the main trigger of constraint sensitivity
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

[Detailed Attribution Reports for Top 6 Objective-Impact Periods]

------------------------------------------------------------
Detailed Attribution Report for Period 20251123 (|objective_diff|=801,265.60)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 2,526,069.00
  Actual scenario: 3,327,334.61
  Difference: +801,265.60 (+31.7%)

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
    Maximum change: 1.00, mean change: 0.06
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 135.00, mean change: 18.57
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 135.00, mean change: 1.86
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 0.87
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
    Maximum change: 135.00, mean change: 18.57
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 135.00, mean change: 18.57
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 4092.05, mean change: 463.28
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 0.24
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.03
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 1027 suggestions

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

  🟢 [LOW] C15_ramp_up_BW01_t37 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t37 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t37 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t37 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t37 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t37 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t37 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t37 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t13 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t13 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t12 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t12 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t12 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t12 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t12 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t12 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t18_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t18_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t18_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t18_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t19_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t19_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t19_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t19_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t20_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t20_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t22_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t22_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t22_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t22_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t28_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t28_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t28_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t28_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t29_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t29_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t29_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t29_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t33_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t33_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t33_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t33_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t33_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t33_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t33_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t33_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t33_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t33_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t33_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t33_f6 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22c_AS_z_BW01_t33_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t33_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t33_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t33_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t33_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t33_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t16_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t16_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t32_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t32_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t33_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t33_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t33_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t33_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t33_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t33_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t16_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t16_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t32_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t32_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t33_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t33_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t33_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t33_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t33_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t33_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t12_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t12_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t12_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t12_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t36_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t36_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t36_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t36_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t37_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t37_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t37_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t37_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t12_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t12_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t12_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t12_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t37_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t37_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t37_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t37_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t37_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t37_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t12_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t12_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t12_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t12_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t37_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t37_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t37_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t37_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t37_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t37_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t12_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t12_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t12_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t12_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t37_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t37_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t37_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t37_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t37_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t37_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW02_t15 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW02_t15 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW02_t33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW02_t33 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW03_t15 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW03_t15 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW03_t33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW03_t33 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW04_t15 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW04_t15 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW04_t33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW04_t33 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t15_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t15_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t15_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t15_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t15_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t15_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t15_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t15_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t15_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t15_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t15_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t15_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t16_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t16_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t16_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t16_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t16_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t16_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t17_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t17_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t17_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t17_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t17_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t17_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t31_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t31_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t31_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t31_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t31_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t31_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t32_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t32_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t32_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t32_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t32_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t32_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t33_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t33_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t33_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t33_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t33_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t33_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t34_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t34_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t34_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t34_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t34_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t34_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t35_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t35_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t35_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t35_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t35_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t35_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t35_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t35_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t35_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t35_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t35_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t35_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t15_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t15_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t15_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t15_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t15_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t15_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t15_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t15_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t15_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t15_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t15_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t15_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t16_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t16_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t16_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t16_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t16_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t16_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t17_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t17_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t17_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t17_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t17_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t17_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t31_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t31_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t31_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t31_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t31_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t31_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t32_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t32_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t32_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t32_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t32_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t32_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t33_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t33_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t33_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t33_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t33_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t33_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t34_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t34_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t34_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t34_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t34_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t34_p2 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-17.77) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20251122 (|objective_diff|=748,290.22)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 782,596.99
  Actual scenario: 1,530,887.22
  Difference: +748,290.22 (+95.6%)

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
    Maximum change: 1.00, mean change: 0.16
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 220.00, mean change: 41.98
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 220.00, mean change: 4.20
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 1.07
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
    Maximum change: 220.00, mean change: 41.98
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 220.00, mean change: 41.98
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 5734.53, mean change: 994.71
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 0.39
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.07
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 2397 suggestions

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

  🟢 [LOW] C15_ramp_up_BW01_t10 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t10 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t33 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t34 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t34 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t10 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t10 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t33 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t34 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t34 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t10 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t10 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t33 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t34 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t34 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t10 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t10 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t33 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t34 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t34 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t13 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t13 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t3 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t13 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t13 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t3 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t13 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t13 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t3 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t13 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t13 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t3 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22a_en_lb_BW02_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f6 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22a_en_lb_BW03_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t30_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t30_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t13_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t13_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t13_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t13_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t13_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t13_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t14_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t14_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t14_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t14_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t14_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t14_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t15_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t15_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t15_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t15_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t15_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t15_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t15_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t15_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t16_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t16_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t16_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t16_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t16_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t16_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t17_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t17_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t17_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t17_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t17_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t17_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t18_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t18_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t18_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t18_f5 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22a_en_lb_BW04_t20_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t20_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t20_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t20_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t21_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t21_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t22_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t22_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t22_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t22_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t22_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t22_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t23_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t23_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t23_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t23_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t23_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t27_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t27_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t27_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t27_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t27_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t27_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t28_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t28_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t28_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t28_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t28_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t28_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t29_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t29_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t29_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t29_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t29_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t29_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t30_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t30_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t30_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t30_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t35_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t35_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t35_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t35_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t35_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t35_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t36_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t36_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t36_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t36_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t36_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t36_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t37_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t37_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t37_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t37_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t37_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t37_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t38_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t38_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t38_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t38_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t38_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t38_f6 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22b_en_ub_BW04_t41_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t41_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t41_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t41_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t41_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t41_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t42_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t42_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t42_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t42_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t42_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t42_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t43_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t43_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t43_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t43_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t43_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t43_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t44_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t44_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t44_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t44_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t44_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t44_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t45_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t45_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t45_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t45_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t45_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t45_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t46_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t46_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t46_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t46_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t46_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t46_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t47_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t47_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t47_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t47_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t47_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t47_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t15_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t15_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t15_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t15_f5 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-15.73) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20251128 (|objective_diff|=705,515.23)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 2,372,799.29
  Actual scenario: 3,078,314.52
  Difference: +705,515.23 (+29.7%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C15_ramp_up_BW01_t35
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C15_ramp_up_BW02_t35
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C15_ramp_up_BW03_t35
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C15_ramp_up_BW04_t35
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C22a_en_lb_BW02_t31_f2
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

[Decision Change Attribution]

  p_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  p_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  p_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  delta_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  delta_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_load:
    Maximum change: 1.00, mean change: 0.05
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 193.00, mean change: 17.09
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 193.00, mean change: 1.71
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 0.87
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
    Maximum change: 193.00, mean change: 17.09
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 193.00, mean change: 17.09
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 5675.47, mean change: 428.76
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 0.26
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.08
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 826 suggestions

  🟢 [LOW] C15_ramp_up_BW01_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t31_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t31_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t31_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t31_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t31_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t31_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t16_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t16_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t16_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t16_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t16_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t16_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t17_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t17_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t17_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t17_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t17_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t17_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t18_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t18_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t18_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t18_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t18_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t18_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t19_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t19_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t19_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t19_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t19_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t19_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t20_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t20_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t20_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t20_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t21_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t21_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t22_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t22_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t22_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t22_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t22_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t22_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t23_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t23_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t23_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t23_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t23_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t27_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t27_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t27_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t27_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t27_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t27_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t28_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t28_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t28_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t28_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t28_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t28_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t29_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t29_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t29_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t29_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t29_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t29_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t30_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t30_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t30_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t31_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t31_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t31_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t31_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t31_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t31_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t31_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t31_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t31_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t31_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t31_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t31_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t0_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t0_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t0_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t0_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t0_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t0_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t10_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t10_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t10_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t10_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t10_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t10_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t1_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t1_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t1_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t1_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t1_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t1_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t2_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t2_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t2_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t2_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t2_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t2_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t36_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t36_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t36_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t36_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t36_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t36_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t37_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t37_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t37_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t37_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t37_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t37_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t38_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t38_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t38_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t38_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t38_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t38_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t39_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t39_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t39_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t39_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t39_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t39_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t3_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t3_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t3_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t3_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t3_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t3_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t40_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t40_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t40_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t40_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t40_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t40_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t41_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t41_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t41_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t41_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t41_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t41_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t42_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t42_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t42_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t42_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t42_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t42_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t43_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t43_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t43_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t43_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t43_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t43_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t44_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t44_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t44_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t44_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t44_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t44_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t45_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t45_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t45_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t45_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t45_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t45_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t46_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t46_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t46_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t46_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t46_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t46_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t47_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t47_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t47_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t47_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t47_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t47_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t4_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t4_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t4_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t4_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t4_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t4_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t5_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t5_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t5_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t5_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t5_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t5_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t6_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t6_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t6_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t6_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t6_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t6_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t7_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t7_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t7_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t7_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t7_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t7_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t8_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t8_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t8_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t8_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t8_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t8_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t9_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t9_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t9_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t9_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t9_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t9_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t31_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t31_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t31_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t31_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t31_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t31_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t11_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t11_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t11_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t11_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t31_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t31_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t31_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t31_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t31_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t31_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t11_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t11_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t11_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t11_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t31_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t31_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t31_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t31_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t31_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t31_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t34_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t34_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t34_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t34_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t35_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t35_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t35_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t35_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t35_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t35_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t34_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t34_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t35_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t35_f2 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-15.15) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20251130 (|objective_diff|=672,379.82)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 25,981.83
  Actual scenario: 698,361.65
  Difference: +672,379.82 (+2587.9%)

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
    Maximum change: 1.00, mean change: 0.07
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 462.00, mean change: 64.76
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 462.00, mean change: 6.48
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 1.02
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
    Maximum change: 462.00, mean change: 64.76
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 462.00, mean change: 64.76
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 11897.58, mean change: 1658.39
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 0.92
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.05
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 1629 suggestions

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

  🟢 [LOW] C15_ramp_up_BW01_t42 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t42 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t43 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t43 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t42 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t42 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t43 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t43 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t42 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t42 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t43 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t43 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t42 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t42 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t43 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t43 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t10 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t10 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t10 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t10 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t10 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t10 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t36_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t36_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t36_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t36_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t36_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t36_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t37_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t37_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t37_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t37_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t37_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t37_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t38_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t38_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t38_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t38_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t38_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t38_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t36_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t36_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t36_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t36_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t36_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t36_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t37_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t37_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t37_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t37_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t37_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t37_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t38_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t38_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t38_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t38_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t38_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t38_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t36_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t36_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t36_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t36_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t36_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t36_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t36_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t36_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t36_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t36_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t36_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t36_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t37_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t37_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t37_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t37_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t37_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t37_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t37_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t37_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t37_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t37_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t37_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t37_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t38_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t38_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t38_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t38_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t38_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t38_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t38_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t38_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t38_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t38_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t38_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t38_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t9_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t9_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t9_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t9_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t36_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t36_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t36_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t36_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t36_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t36_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t37_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t37_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t37_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t37_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t37_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t37_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t38_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t38_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t38_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t38_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t38_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t38_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t39_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t39_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t39_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t39_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t36_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t36_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t36_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t36_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t36_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t36_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t37_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t37_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t37_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t37_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t37_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t37_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t38_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t38_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t38_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t38_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t38_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t38_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t39_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t39_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t39_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t39_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t36_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t36_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t36_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t36_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t36_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t36_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t37_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t37_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t37_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t37_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t37_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t37_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t38_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t38_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t38_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t38_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t38_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t38_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t39_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t39_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t39_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t39_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t10_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t10_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t40_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t40_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t40_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t40_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t40_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t40_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t41_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t41_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t41_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t41_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t41_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t41_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t43_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t43_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t43_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t43_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t43_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t43_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t44_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t44_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t44_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t44_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t44_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t44_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t45_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t45_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t45_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t45_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t45_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t45_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t46_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t46_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t46_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t46_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t46_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t46_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t6_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t6_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t8_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t8_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t40_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t40_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t40_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t40_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t40_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t40_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t41_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t41_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t41_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t41_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t41_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t41_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t43_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t43_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t43_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t43_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t43_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t43_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t44_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t44_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t44_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t44_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t45_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t45_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t45_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t45_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t46_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t46_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t46_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t46_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t46_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t46_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t6_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t6_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t8_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t8_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t40_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t40_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t40_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t40_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t40_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t40_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t41_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t41_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t41_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t41_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t41_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t41_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t43_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t43_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t43_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t43_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t43_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t43_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t44_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t44_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t44_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t44_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t45_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t45_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t45_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t45_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t46_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t46_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t46_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t46_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t46_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t46_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t6_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t6_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t8_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t8_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t40_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t40_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t40_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t40_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t40_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t40_f6 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-20.96) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20251101 (|objective_diff|=650,290.65)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 2,586,013.75
  Actual scenario: 1,935,723.09
  Difference: -650,290.65 (-25.1%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C15_ramp_up_BW01_t30
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C15_ramp_up_BW02_t30
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C15_ramp_up_BW03_t30
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C15_ramp_up_BW04_t30
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C16_ramp_dn_BW01_t16
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

[Decision Change Attribution]

  p_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  p_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  p_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  delta_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  delta_off:
    Maximum change: 0.00, mean change: 0.00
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
    Maximum change: 240.00, mean change: 28.09
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 240.00, mean change: 2.81
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 0.97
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
    Maximum change: 240.00, mean change: 28.09
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 240.00, mean change: 28.09
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 4915.99, mean change: 610.89
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 0.66
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.08
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 1080 suggestions

  🟢 [LOW] C15_ramp_up_BW01_t30 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t30 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t30 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t30 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t30 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t30 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t30 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t30 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t16 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22a_en_lb_BW02_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f6 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22a_en_lb_BW03_t17_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t17_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t17_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t17_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t17_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t17_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f6 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22a_en_lb_BW04_t17_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t17_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t17_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t17_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t17_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t17_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t17_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t17_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t17_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t17_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t17_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t17_f7 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22a_en_lb_BW04_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t27_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t27_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t27_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t27_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t27_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t27_f7 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22b_en_ub_BW01_t12_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t12_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t12_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t12_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t12_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t12_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t12_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t12_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t12_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t12_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t12_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t12_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t16_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t16_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t16_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t16_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t17_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t17_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t17_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t17_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t17_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t17_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t21_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t21_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t27_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t27_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t28_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t28_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t28_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t28_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t28_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t28_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t29_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t29_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t29_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t29_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t29_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t29_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t12_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t12_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t12_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t12_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t16_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t16_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t16_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t16_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t17_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t17_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t17_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t17_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t17_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t17_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t21_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t21_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t27_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t27_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t28_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t28_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t28_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t28_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t28_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t28_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t29_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t29_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t29_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t29_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t29_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t29_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t0_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t0_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t0_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t0_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t0_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t0_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t10_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t10_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t10_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t10_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t10_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t10_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t11_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t11_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t11_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t11_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t11_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t11_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t12_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t12_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t12_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t12_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t16_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t16_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t16_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t16_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t17_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t17_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t17_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t17_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t17_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t17_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t18_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t18_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t18_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t18_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t18_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t18_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t19_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t19_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t19_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t19_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t19_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t19_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t1_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t1_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t1_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t1_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t1_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t1_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t20_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t20_f3 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (+4.66) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20251105 (|objective_diff|=602,493.53)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 1,810,147.74
  Actual scenario: 1,207,654.21
  Difference: -602,493.53 (-33.3%)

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
    Maximum change: 1.00, mean change: 0.10
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 120.00, mean change: 23.08
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 120.00, mean change: 2.31
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 0.50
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
    Maximum change: 120.00, mean change: 23.08
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 120.00, mean change: 23.08
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 3016.64, mean change: 541.69
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 0.31
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.02
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 1174 suggestions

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

  🟢 [LOW] C15_ramp_up_BW01_t1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t1 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t1 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t1 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t1 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t14 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t14 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t14 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t14 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t14 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t14 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t14 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t14 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t33_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t33_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t33_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t33_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t33_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t33_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t33_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t33_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t33_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t33_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t33_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t33_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t33_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t33_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t33_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t33_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t33_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t33_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t33_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t33_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t33_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t33_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t33_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t33_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t33_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t33_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t33_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t33_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t33_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t33_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t33_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t33_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t33_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t33_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t33_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t33_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t33_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t33_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW01_t13_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW01_t13_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW01_t13_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW01_t13_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW01_t13_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW01_t13_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW01_t6_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW01_t6_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW01_t6_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW01_t6_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW01_t6_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW01_t6_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW02_t13_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW02_t13_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW02_t13_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW02_t13_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW02_t13_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW02_t13_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW02_t6_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW02_t6_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW02_t6_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW02_t6_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW02_t6_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW02_t6_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW03_t13_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW03_t13_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW03_t13_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW03_t13_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW03_t13_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW03_t13_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW03_t6_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW03_t6_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW03_t6_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW03_t6_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW03_t6_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW03_t6_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW04_t13_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW04_t13_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW04_t13_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW04_t13_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW04_t13_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW04_t13_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW04_t6_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW04_t6_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW04_t6_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW04_t6_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW04_t6_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW04_t6_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t37_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t37_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t37_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t37_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t37_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t37_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t37_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t37_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t37_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t37_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t37_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t37_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t34_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t34_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t34_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t34_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t34_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t34_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t35_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t35_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t35_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t35_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t35_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t35_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t35_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t35_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t35_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t35_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t35_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t35_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t34_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t34_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t34_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t34_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t34_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t34_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t35_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t35_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t35_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t35_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t35_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t35_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t35_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t35_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t35_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t35_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t35_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t35_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t34_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t34_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t34_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t34_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t34_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t34_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t35_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t35_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t35_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t35_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t35_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t35_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t35_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t35_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t35_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t35_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t35_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t35_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t34_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t34_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t34_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t34_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t34_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t34_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t35_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t35_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t35_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t35_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t35_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t35_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t35_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t35_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t35_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t35_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t35_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t35_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t0_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t0_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t10_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t10_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t11_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t11_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t12_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t12_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t13_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t13_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t14_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t14_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t15_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t15_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t16_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t16_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t17_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t17_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t18_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t18_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t19_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t19_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t1_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t1_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t20_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t20_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t21_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t21_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t22_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t22_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t23_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t23_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t24_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t24_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t25_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t25_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t26_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t26_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t27_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t27_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t28_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t28_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t29_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t29_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t2_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t2_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t30_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t30_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t31_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t31_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t32_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t32_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t33_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t33_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t34_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t34_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t35_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t35_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t36_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t36_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t37_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t37_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t38_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t38_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t39_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t39_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t3_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t3_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t40_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t40_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t41_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t41_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t42_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t42_p3 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (+5.34) and is the main trigger of constraint sensitivity

[Top 150 Constraint Attribution Report Across Remaining Periods]
  Aggregated from 24 remaining periods; showing top 150 of 65252 constraints by average sensitivity.

  [1] C22a_en_lb_BW04_t32_f5
    Average sensitivity: 0.262 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=125005375000.768, slack_mean_ratio=125005375000.768
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [2] C22a_en_lb_BW04_t32_f7
    Average sensitivity: 0.262 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=125005375000.768, slack_mean_ratio=125005375000.768
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [3] C22a_en_lb_BW04_t32_f3
    Average sensitivity: 0.237 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=166672041667.351, slack_mean_ratio=166672041667.351
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [4] C22a_en_lb_BW04_t33_f3
    Average sensitivity: 0.236 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=83347000000.870, slack_mean_ratio=83347000000.870
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [5] C22a_en_lb_BW04_t33_f5
    Average sensitivity: 0.236 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=83347000000.870, slack_mean_ratio=83347000000.870
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [6] C22a_en_lb_BW04_t33_f7
    Average sensitivity: 0.236 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=83347000000.870, slack_mean_ratio=83347000000.870
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [7] C22b_en_ub_BW04_t41_f2
    Average sensitivity: 0.225 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.625, slack_max_ratio=333341333333.500, slack_mean_ratio=333341333333.500
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [8] C22b_en_ub_BW04_t41_f4
    Average sensitivity: 0.225 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.625, slack_max_ratio=333341333333.500, slack_mean_ratio=333341333333.500
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [9] C22b_en_ub_BW04_t41_f6
    Average sensitivity: 0.225 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.625, slack_max_ratio=333341333333.500, slack_mean_ratio=333341333333.500
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [10] C3b_off_accept_BW01_t7_p0
    Average sensitivity: 0.222 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=22333334.869, slack_mean_ratio=22333334.869
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [11] C3b_off_assign_BW01_t7_p0
    Average sensitivity: 0.222 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=22333334.869, slack_mean_ratio=22333334.869
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [12] C4b_self_ub_BW01_t7
    Average sensitivity: 0.222 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=22333334.869, slack_mean_ratio=22333334.869
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [13] C22b_en_ub_BW04_t6_f6
    Average sensitivity: 0.219 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=125000838231.248, slack_mean_ratio=125000838231.248
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [14] C13_load_floor_BW02_p7
    Average sensitivity: 0.218 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=9.174, slack_mean_ratio=9.174
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [15] C13_load_floor_BW02_p8
    Average sensitivity: 0.218 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=9.174, slack_mean_ratio=9.174
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [16] C13_load_floor_BW02_p9
    Average sensitivity: 0.218 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=9.174, slack_mean_ratio=9.174
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [17] C13_load_floor_BW03_p7
    Average sensitivity: 0.218 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=9.174, slack_mean_ratio=9.174
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [18] C13_load_floor_BW03_p8
    Average sensitivity: 0.218 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=9.174, slack_mean_ratio=9.174
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [19] C13_load_floor_BW03_p9
    Average sensitivity: 0.218 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=9.174, slack_mean_ratio=9.174
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [20] C13_load_floor_BW04_p7
    Average sensitivity: 0.218 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=9.174, slack_mean_ratio=9.174
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [21] C13_load_floor_BW04_p8
    Average sensitivity: 0.218 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=9.174, slack_mean_ratio=9.174
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [22] C13_load_floor_BW04_p9
    Average sensitivity: 0.218 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=9.174, slack_mean_ratio=9.174
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [23] C22b_en_ub_BW01_t7_f5
    Average sensitivity: 0.215 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=1666667.303, slack_mean_ratio=1666667.303
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [24] C13_load_floor_BW01_p7
    Average sensitivity: 0.214 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=10.391, slack_mean_ratio=10.391
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [25] C13_load_floor_BW01_p8
    Average sensitivity: 0.214 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=10.391, slack_mean_ratio=10.391
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [26] C13_load_floor_BW01_p9
    Average sensitivity: 0.214 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=10.391, slack_mean_ratio=10.391
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [27] C22b_en_ub_BW04_t43_f2
    Average sensitivity: 0.211 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=250007127083.479, slack_mean_ratio=250007127083.479
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [28] C22b_en_ub_BW04_t43_f4
    Average sensitivity: 0.211 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=250007127083.479, slack_mean_ratio=250007127083.479
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [29] C22b_en_ub_BW04_t43_f6
    Average sensitivity: 0.211 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=250007127083.479, slack_mean_ratio=250007127083.479
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [30] C22b_en_ub_BW01_t7_f7
    Average sensitivity: 0.210 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=1666667.289, slack_mean_ratio=1666667.289
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [31] C6b_QE_ub_BW01_t7
    Average sensitivity: 0.210 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=1666667.289, slack_mean_ratio=1666667.289
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [32] C7_load_ub_BW01_t7
    Average sensitivity: 0.210 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=1666667.289, slack_mean_ratio=1666667.289
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [33] C22a_en_lb_BW04_t31_f7
    Average sensitivity: 0.209 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=250000833334.074, slack_mean_ratio=250000833334.074
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [34] C22b_en_ub_BW04_t6_f2
    Average sensitivity: 0.209 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=166667503289.580, slack_mean_ratio=166667503289.580
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [35] C22b_en_ub_BW04_t6_f4
    Average sensitivity: 0.209 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=166667503289.580, slack_mean_ratio=166667503289.580
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [36] C22b_en_ub_BW01_t7_f6
    Average sensitivity: 0.205 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.083, slack_max_ratio=845265.273, slack_mean_ratio=845265.273
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [37] C11_load_mono_BW01_p6
    Average sensitivity: 0.204 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=45086.370, slack_mean_ratio=45086.370
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [38] C11_load_mono_BW02_p6
    Average sensitivity: 0.204 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=35676.171, slack_mean_ratio=35676.171
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [39] C11_load_mono_BW03_p6
    Average sensitivity: 0.204 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=35676.171, slack_mean_ratio=35676.171
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [40] C11_load_mono_BW04_p6
    Average sensitivity: 0.204 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=35676.171, slack_mean_ratio=35676.171
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [41] C22b_en_ub_BW04_t0_f6
    Average sensitivity: 0.202 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.458, slack_max_ratio=333333333333.583, slack_mean_ratio=333333333333.583
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [42] C22b_en_ub_BW04_t44_f2
    Average sensitivity: 0.202 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=208335713962.068, slack_mean_ratio=208335713962.068
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [43] C22b_en_ub_BW04_t44_f4
    Average sensitivity: 0.202 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=208335713962.068, slack_mean_ratio=208335713962.068
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [44] C22b_en_ub_BW04_t4_f6
    Average sensitivity: 0.200 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=208333340530.413, slack_mean_ratio=208333340530.413
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [45] C22a_en_lb_BW04_t18_f3
    Average sensitivity: 0.200 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=250011708333.524, slack_mean_ratio=250011708333.524
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [46] C22a_en_lb_BW04_t18_f5
    Average sensitivity: 0.200 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=250011708333.524, slack_mean_ratio=250011708333.524
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [47] C22a_en_lb_BW04_t18_f7
    Average sensitivity: 0.200 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=250011708333.524, slack_mean_ratio=250011708333.524
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [48] C22b_en_ub_BW01_t7_f3
    Average sensitivity: 0.200 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=833333.970, slack_mean_ratio=833333.970
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [49] C22a_en_lb_BW03_t32_f5
    Average sensitivity: 0.199 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=41670083334.077, slack_mean_ratio=41670083334.077
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [50] C22a_en_lb_BW03_t32_f7
    Average sensitivity: 0.199 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=41670083334.077, slack_mean_ratio=41670083334.077
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [51] C3d_off_price_clear_BW01_t27_p6
    Average sensitivity: 0.199 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=431088.000, slack_mean_ratio=431088.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [52] C3d_off_price_clear_BW01_t27_p7
    Average sensitivity: 0.199 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=431088.000, slack_mean_ratio=431088.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [53] C3d_off_price_clear_BW01_t27_p8
    Average sensitivity: 0.199 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=431088.000, slack_mean_ratio=431088.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [54] C3d_off_price_clear_BW01_t27_p9
    Average sensitivity: 0.199 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=431088.000, slack_mean_ratio=431088.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [55] C3d_off_price_clear_BW02_t27_p6
    Average sensitivity: 0.199 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=431088.000, slack_mean_ratio=431088.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [56] C3d_off_price_clear_BW02_t27_p7
    Average sensitivity: 0.199 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=431088.000, slack_mean_ratio=431088.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [57] C3d_off_price_clear_BW02_t27_p8
    Average sensitivity: 0.199 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=431088.000, slack_mean_ratio=431088.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [58] C3d_off_price_clear_BW02_t27_p9
    Average sensitivity: 0.199 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=431088.000, slack_mean_ratio=431088.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [59] C3d_off_price_clear_BW03_t27_p6
    Average sensitivity: 0.199 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=431088.000, slack_mean_ratio=431088.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [60] C3d_off_price_clear_BW03_t27_p7
    Average sensitivity: 0.199 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=431088.000, slack_mean_ratio=431088.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [61] C3d_off_price_clear_BW03_t27_p8
    Average sensitivity: 0.199 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=431088.000, slack_mean_ratio=431088.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [62] C3d_off_price_clear_BW03_t27_p9
    Average sensitivity: 0.199 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=431088.000, slack_mean_ratio=431088.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [63] C3d_off_price_clear_BW04_t27_p6
    Average sensitivity: 0.199 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=431088.000, slack_mean_ratio=431088.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [64] C3d_off_price_clear_BW04_t27_p7
    Average sensitivity: 0.199 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=431088.000, slack_mean_ratio=431088.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [65] C3d_off_price_clear_BW04_t27_p8
    Average sensitivity: 0.199 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=431088.000, slack_mean_ratio=431088.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [66] C3d_off_price_clear_BW04_t27_p9
    Average sensitivity: 0.199 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=431088.000, slack_mean_ratio=431088.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [67] C22b_en_ub_BW03_t6_f6
    Average sensitivity: 0.198 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.167, slack_max_ratio=125000842397.704, slack_mean_ratio=125000842397.704
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [68] C22a_en_lb_BW04_t31_f3
    Average sensitivity: 0.197 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=250000833334.008, slack_mean_ratio=250000833334.008
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [69] C22a_en_lb_BW04_t31_f5
    Average sensitivity: 0.197 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=250000833334.008, slack_mean_ratio=250000833334.008
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [70] C22b_en_ub_BW04_t1_f2
    Average sensitivity: 0.197 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=333333333333.557, slack_mean_ratio=333333333333.557
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [71] C22b_en_ub_BW04_t1_f4
    Average sensitivity: 0.197 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=333333333333.557, slack_mean_ratio=333333333333.557
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [72] C22b_en_ub_BW04_t1_f6
    Average sensitivity: 0.197 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=333333333333.557, slack_mean_ratio=333333333333.557
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [73] C22b_en_ub_BW04_t2_f2
    Average sensitivity: 0.196 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=250000837500.153, slack_mean_ratio=250000837500.153
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [74] C22b_en_ub_BW04_t2_f4
    Average sensitivity: 0.196 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=250000837500.153, slack_mean_ratio=250000837500.153
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [75] C3c_load_price_clear_BW01_t7_p7
    Average sensitivity: 0.195 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.083, slack_max_ratio=0.891, slack_mean_ratio=0.891
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [76] C3c_load_price_clear_BW01_t7_p8
    Average sensitivity: 0.195 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.083, slack_max_ratio=0.891, slack_mean_ratio=0.891
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [77] C3c_load_price_clear_BW01_t7_p9
    Average sensitivity: 0.195 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.083, slack_max_ratio=0.891, slack_mean_ratio=0.891
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [78] C22c_AS_z_BW04_t44_f4
    Average sensitivity: 0.195 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.542, slack_max_ratio=166665000000.375, slack_mean_ratio=166665000000.375
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [79] C22c_AS_z_BW04_t44_f2
    Average sensitivity: 0.195 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.542, slack_max_ratio=166666333333.708, slack_mean_ratio=166666333333.708
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [80] C22c_AS_z_BW04_t0_f6
    Average sensitivity: 0.195 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.542, slack_max_ratio=208331666667.000, slack_mean_ratio=208331666667.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [81] C22b_en_ub_BW04_t45_f6
    Average sensitivity: 0.194 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=250002377083.841, slack_mean_ratio=250002377083.841
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [82] C22b_en_ub_BW04_t45_f2
    Average sensitivity: 0.194 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=250002379166.822, slack_mean_ratio=250002379166.822
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [83] C22b_en_ub_BW04_t45_f4
    Average sensitivity: 0.194 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=250002379166.822, slack_mean_ratio=250002379166.822
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [84] C22a_en_lb_BW04_t17_f7
    Average sensitivity: 0.194 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=208338333333.694, slack_mean_ratio=208338333333.694
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [85] C22a_en_lb_BW02_t33_f4
    Average sensitivity: 0.194 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=28041776.981, slack_mean_ratio=28041776.981
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [86] C22a_en_lb_BW03_t33_f4
    Average sensitivity: 0.194 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=28041776.981, slack_mean_ratio=28041776.981
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [87] C4a_self_lb_BW02_t33
    Average sensitivity: 0.193 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=44500000.643, slack_mean_ratio=44500000.643
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [88] C4a_self_lb_BW03_t33
    Average sensitivity: 0.193 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=44500000.643, slack_mean_ratio=44500000.643
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [89] C3c_load_price_clear_BW02_t7_p7
    Average sensitivity: 0.193 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.042, slack_max_ratio=0.891, slack_mean_ratio=0.891
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [90] C3c_load_price_clear_BW02_t7_p8
    Average sensitivity: 0.193 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.042, slack_max_ratio=0.891, slack_mean_ratio=0.891
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [91] C3c_load_price_clear_BW02_t7_p9
    Average sensitivity: 0.193 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.042, slack_max_ratio=0.891, slack_mean_ratio=0.891
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [92] C3c_load_price_clear_BW03_t7_p7
    Average sensitivity: 0.193 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.042, slack_max_ratio=0.891, slack_mean_ratio=0.891
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [93] C3c_load_price_clear_BW03_t7_p8
    Average sensitivity: 0.193 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.042, slack_max_ratio=0.891, slack_mean_ratio=0.891
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [94] C3c_load_price_clear_BW03_t7_p9
    Average sensitivity: 0.193 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.042, slack_max_ratio=0.891, slack_mean_ratio=0.891
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [95] C3c_load_price_clear_BW04_t7_p7
    Average sensitivity: 0.193 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.042, slack_max_ratio=0.891, slack_mean_ratio=0.891
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [96] C3c_load_price_clear_BW04_t7_p8
    Average sensitivity: 0.193 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.042, slack_max_ratio=0.891, slack_mean_ratio=0.891
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [97] C3c_load_price_clear_BW04_t7_p9
    Average sensitivity: 0.193 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.042, slack_max_ratio=0.891, slack_mean_ratio=0.891
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [98] C22a_en_lb_BW04_t33_f4
    Average sensitivity: 0.193 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=28041776.977, slack_mean_ratio=28041776.977
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [99] C22b_en_ub_BW04_t40_f2
    Average sensitivity: 0.192 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=333338083333.500, slack_mean_ratio=333338083333.500
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [100] C22b_en_ub_BW04_t40_f4
    Average sensitivity: 0.192 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=333338083333.500, slack_mean_ratio=333338083333.500
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [101] C22b_en_ub_BW04_t40_f6
    Average sensitivity: 0.192 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=333338083333.500, slack_mean_ratio=333338083333.500
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [102] C22b_en_ub_BW04_t5_f2
    Average sensitivity: 0.192 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.167, slack_max_ratio=125000003655.116, slack_mean_ratio=125000003655.116
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [103] C22b_en_ub_BW04_t5_f4
    Average sensitivity: 0.192 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.167, slack_max_ratio=125000003655.116, slack_mean_ratio=125000003655.116
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [104] C4a_self_lb_BW04_t33
    Average sensitivity: 0.192 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=44500000.639, slack_mean_ratio=44500000.639
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [105] C22b_en_ub_BW04_t5_f6
    Average sensitivity: 0.192 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.167, slack_max_ratio=125000003545.623, slack_mean_ratio=125000003545.623
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [106] C22a_en_lb_BW02_t33_f7
    Average sensitivity: 0.190 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.125, slack_max_ratio=11958334.207, slack_mean_ratio=11958334.207
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [107] C22a_en_lb_BW03_t33_f7
    Average sensitivity: 0.190 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.125, slack_max_ratio=11958334.207, slack_mean_ratio=11958334.207
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [108] C22b_en_ub_BW04_t0_f2
    Average sensitivity: 0.190 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.458, slack_max_ratio=333333333333.542, slack_mean_ratio=333333333333.542
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [109] C22b_en_ub_BW04_t0_f4
    Average sensitivity: 0.190 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.458, slack_max_ratio=333333333333.542, slack_mean_ratio=333333333333.542
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [110] C3b_off_accept_BW04_t6_p0
    Average sensitivity: 0.190 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=22291667.459, slack_mean_ratio=22291667.459
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [111] C3b_off_assign_BW04_t6_p0
    Average sensitivity: 0.190 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=22291667.459, slack_mean_ratio=22291667.459
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [112] C4b_self_ub_BW04_t6
    Average sensitivity: 0.190 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=22291667.459, slack_mean_ratio=22291667.459
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [113] C3b_off_accept_BW03_t6_p0
    Average sensitivity: 0.189 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=22291667.457, slack_mean_ratio=22291667.457
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [114] C3b_off_assign_BW03_t6_p0
    Average sensitivity: 0.189 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=22291667.457, slack_mean_ratio=22291667.457
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [115] C4b_self_ub_BW03_t6
    Average sensitivity: 0.189 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=22291667.457, slack_mean_ratio=22291667.457
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [116] C3b_off_accept_BW02_t6_p0
    Average sensitivity: 0.189 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=22291667.457, slack_mean_ratio=22291667.457
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [117] C3b_off_assign_BW02_t6_p0
    Average sensitivity: 0.189 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=22291667.457, slack_mean_ratio=22291667.457
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [118] C4b_self_ub_BW02_t6
    Average sensitivity: 0.189 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=22291667.457, slack_mean_ratio=22291667.457
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [119] C22a_en_lb_BW03_t33_f3
    Average sensitivity: 0.188 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.083, slack_max_ratio=6958334.249, slack_mean_ratio=6958334.249
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [120] C22a_en_lb_BW03_t33_f5
    Average sensitivity: 0.188 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.083, slack_max_ratio=6958334.249, slack_mean_ratio=6958334.249
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [121] C22b_en_ub_BW04_t42_f2
    Average sensitivity: 0.187 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=291666668750.167, slack_mean_ratio=291666668750.167
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [122] C22b_en_ub_BW04_t42_f4
    Average sensitivity: 0.187 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=291666668750.167, slack_mean_ratio=291666668750.167
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [123] C22b_en_ub_BW04_t42_f6
    Average sensitivity: 0.187 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=291666668750.167, slack_mean_ratio=291666668750.167
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [124] C22b_en_ub_BW04_t44_f6
    Average sensitivity: 0.185 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=208335711147.866, slack_mean_ratio=208335711147.866
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [125] C22b_en_ub_BW04_t37_f2
    Average sensitivity: 0.185 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=208333336061.592, slack_mean_ratio=208333336061.592
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [126] C22b_en_ub_BW04_t37_f4
    Average sensitivity: 0.185 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=208333336061.592, slack_mean_ratio=208333336061.592
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [127] C22b_en_ub_BW04_t37_f6
    Average sensitivity: 0.185 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=208333336061.592, slack_mean_ratio=208333336061.592
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [128] C3c_load_price_clear_BW01_t15_p0
    Average sensitivity: 0.185 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=18.370, slack_mean_ratio=18.370
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [129] C3c_load_price_clear_BW01_t15_p1
    Average sensitivity: 0.185 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=18.370, slack_mean_ratio=18.370
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [130] C3c_load_price_clear_BW01_t15_p2
    Average sensitivity: 0.185 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=18.370, slack_mean_ratio=18.370
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [131] C3c_load_price_clear_BW02_t15_p0
    Average sensitivity: 0.185 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=18.370, slack_mean_ratio=18.370
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [132] C3c_load_price_clear_BW02_t15_p1
    Average sensitivity: 0.185 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=18.370, slack_mean_ratio=18.370
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [133] C3c_load_price_clear_BW02_t15_p2
    Average sensitivity: 0.185 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=18.370, slack_mean_ratio=18.370
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [134] C3c_load_price_clear_BW03_t15_p0
    Average sensitivity: 0.185 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=18.370, slack_mean_ratio=18.370
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [135] C3c_load_price_clear_BW03_t15_p1
    Average sensitivity: 0.185 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=18.370, slack_mean_ratio=18.370
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [136] C3c_load_price_clear_BW03_t15_p2
    Average sensitivity: 0.185 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=18.370, slack_mean_ratio=18.370
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [137] C3c_load_price_clear_BW04_t15_p0
    Average sensitivity: 0.185 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=18.370, slack_mean_ratio=18.370
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [138] C3c_load_price_clear_BW04_t15_p1
    Average sensitivity: 0.185 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=18.370, slack_mean_ratio=18.370
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [139] C3c_load_price_clear_BW04_t15_p2
    Average sensitivity: 0.185 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=18.370, slack_mean_ratio=18.370
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [140] C22a_en_lb_BW02_t33_f6
    Average sensitivity: 0.185 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=28041667.332, slack_mean_ratio=28041667.332
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [141] C22a_en_lb_BW03_t33_f6
    Average sensitivity: 0.185 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=28041667.332, slack_mean_ratio=28041667.332
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [142] C6a_QE_lb_BW02_t33
    Average sensitivity: 0.185 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=28041667.332, slack_mean_ratio=28041667.332
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [143] C6a_QE_lb_BW03_t33
    Average sensitivity: 0.185 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=28041667.332, slack_mean_ratio=28041667.332
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [144] C22a_en_lb_BW02_t33_f3
    Average sensitivity: 0.185 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.042, slack_max_ratio=0.957, slack_mean_ratio=0.957
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [145] C22a_en_lb_BW02_t33_f5
    Average sensitivity: 0.185 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.042, slack_max_ratio=0.957, slack_mean_ratio=0.957
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [146] C22a_en_lb_BW04_t33_f6
    Average sensitivity: 0.184 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=28041667.328, slack_mean_ratio=28041667.328
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [147] C6a_QE_lb_BW04_t33
    Average sensitivity: 0.184 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=28041667.328, slack_mean_ratio=28041667.328
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [148] C22b_en_ub_BW04_t2_f6
    Average sensitivity: 0.183 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=250000835416.855, slack_mean_ratio=250000835416.855
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [149] C3d_off_price_clear_BW01_t25_p6
    Average sensitivity: 0.183 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.125, slack_max_ratio=484033.328, slack_mean_ratio=484033.328
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

  [150] C3d_off_price_clear_BW01_t25_p7
    Average sensitivity: 0.183 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 301,960.93
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.125, slack_max_ratio=484033.328, slack_mean_ratio=484033.328
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251119', '20251118', '20251125', '20251114', '20251124']

============================================================
