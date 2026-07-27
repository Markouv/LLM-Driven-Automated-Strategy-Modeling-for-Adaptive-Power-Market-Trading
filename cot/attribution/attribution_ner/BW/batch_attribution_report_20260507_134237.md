
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (28 periods)
  20250201: objective_diff=+1,282,241.68, top_constraint=C11_load_mono_BW01_p7, worst_forecast=P_E_hat
  20250202: objective_diff=+750,691.25, top_constraint=C15_ramp_up_BW01_t37, worst_forecast=P_E_hat
  20250203: objective_diff=+2,406,173.37, top_constraint=C15_ramp_up_BW01_t22, worst_forecast=P_E_hat
  20250204: objective_diff=-173,525,457.90, top_constraint=C22b_en_ub_BW01_t24_f3, worst_forecast=P_E_hat
  20250205: objective_diff=+7,380,284.71, top_constraint=C22b_en_ub_BW02_t31_f3, worst_forecast=P_E_hat
  20250206: objective_diff=-11,849,421.62, top_constraint=C15_ramp_up_BW01_t27, worst_forecast=P_E_hat
  20250207: objective_diff=+1,448,929.31, top_constraint=C11_load_mono_BW01_p7, worst_forecast=P_E_hat
  20250208: objective_diff=+4,543,512.17, top_constraint=C11_load_mono_BW01_p7, worst_forecast=P_E_hat
  20250209: objective_diff=-455,572.86, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat
  20250210: objective_diff=+1,067,927.00, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat
  20250211: objective_diff=-730,353.39, top_constraint=C15_ramp_up_BW01_t25, worst_forecast=P_E_hat
  20250212: objective_diff=+619,416.22, top_constraint=C11_load_mono_BW01_p4, worst_forecast=P_E_hat
  20250213: objective_diff=-734,987.97, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat
  20250214: objective_diff=-443,056.46, top_constraint=C22b_en_ub_BW01_t24_f3, worst_forecast=P_E_hat
  20250215: objective_diff=+197,224.94, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat
  20250216: objective_diff=+1,319,024.45, top_constraint=C11_load_mono_BW01_p2, worst_forecast=P_E_hat
  20250217: objective_diff=-164,450.81, top_constraint=C15_ramp_up_BW01_t37, worst_forecast=P_E_hat
  20250218: objective_diff=+285,754.43, top_constraint=C15_ramp_up_BW01_t36, worst_forecast=P_E_hat
  20250219: objective_diff=+185,033.53, top_constraint=C15_ramp_up_BW01_t34, worst_forecast=P_E_hat
  20250220: objective_diff=+101,297.09, top_constraint=C11_load_mono_BW01_p2, worst_forecast=P_E_hat
  20250221: objective_diff=-492,057.78, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat
  20250222: objective_diff=-288,796.13, top_constraint=C16_ramp_dn_BW01_t15, worst_forecast=P_E_hat
  20250223: objective_diff=+610,736.34, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat
  20250224: objective_diff=+436,820.80, top_constraint=C15_ramp_up_BW01_t36, worst_forecast=P_E_hat
  20250225: objective_diff=-168,193.42, top_constraint=C11_load_mono_BW01_p4, worst_forecast=P_E_hat
  20250226: objective_diff=-1,430,659.86, top_constraint=C15_ramp_up_BW01_t34, worst_forecast=P_E_hat
  20250227: objective_diff=+365,263.30, top_constraint=C15_ramp_up_BW01_t26, worst_forecast=P_E_hat
  20250228: objective_diff=+614,445.91, top_constraint=C11_load_mono_BW01_p2, worst_forecast=P_E_hat

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[High-Frequency Sensitive Constraints Across Periods] (28 periods)

[Objective Difference Statistics]
  Mean: -5952436.85
  Standard deviation: 32971945.97
  Max: +7380284.71
  Min: -173525457.90

[Batch Forecast Bias Summary]
  P_E_hat: avg_MAE=142.86, avg_RMSE=373.51, avg_MBE=+89.52, normal_ratio=0.04, heavy_tail_ratio=0.93, worst_grade=INVALID

[Pooled Forecast-vs-Actual Statistical Analysis Across All Periods]

[Forecast Error Statistics]
  P_E_hat: MAE=142.86, bias=+89.52, MAPE=114.0%

[Forecast-vs-Actual Bias Statistical Analysis]
  Features analyzed: 1
  Worst feature by RMSE: P_E_hat (RMSE=1302.16)
  Non-normal features: ['P_E_hat']
  Heavy-tail features: ['P_E_hat']
  Unreliable features: ['P_E_hat']
  Showing top 1 of 1 feature bias reports

  [Feature] P_E_hat
    Accuracy: MAE=142.86, RMSE=1302.16, MAPE=114.01%, MBE=+89.52, R2=-41.392
    Distribution: std=1299.08, skew=+12.08, kurtosis=+151.68, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-84.49, P50=-2.83, P95=69.26, heavy_tail=True (extreme_ratio=0.82%)
    Temporal: serial_corr=True, trend=改善 (-60.76)
    Conditional: high_vol_mape=0.00%, calm_mape=114.01%, direction_acc=81.62%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

[Batch Summary Rows]

  Period: 20250201
    objective_pred: 1.11849e+06
    objective_true: 2.40073e+06
    objective_diff: 1.28224e+06
    objective_diff_pct: 114.64
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p7
    top_sensitivity_score: 0.36
    total_binding_change: 3320
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 39.29
    overall_diagnosis: P_E_hat has the largest systematic bias (-34.83) and is the main trigger of constraint sensitivity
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
    objective_pred: 1.16186e+06
    objective_true: 1.91255e+06
    objective_diff: 750691
    objective_diff_pct: 64.61
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t37
    top_sensitivity_score: 0.36
    total_binding_change: 940
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 22.95
    overall_diagnosis: P_E_hat has the largest systematic bias (-16.24) and is the main trigger of constraint sensitivity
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

  Period: 20250203
    objective_pred: 2.06096e+06
    objective_true: 4.46713e+06
    objective_diff: 2.40617e+06
    objective_diff_pct: 116.75
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t22
    top_sensitivity_score: 0.36
    total_binding_change: 1285
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 43.61
    overall_diagnosis: P_E_hat has the largest systematic bias (-38.84) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t22
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t23
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW01_t27
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250204
    objective_pred: 1.81388e+08
    objective_true: 7.86246e+06
    objective_diff: -1.73525e+08
    objective_diff_pct: -95.67
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C22b_en_ub_BW01_t24_f3
    top_sensitivity_score: 0.36
    total_binding_change: 218
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 2772.54
    overall_diagnosis: P_E_hat has the largest systematic bias (+2728.27) and is the main trigger of constraint sensitivity
    top1_constraint: C22b_en_ub_BW01_t24_f3
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C22b_en_ub_BW01_t24_f5
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C22b_en_ub_BW01_t24_f7
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250205
    objective_pred: 6.64214e+06
    objective_true: 1.40224e+07
    objective_diff: 7.38028e+06
    objective_diff_pct: 111.11
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C22b_en_ub_BW02_t31_f3
    top_sensitivity_score: 0.36
    total_binding_change: 460
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 193.79
    overall_diagnosis: P_E_hat has the largest systematic bias (-116.04) and is the main trigger of constraint sensitivity
    top1_constraint: C22b_en_ub_BW02_t31_f3
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C22b_en_ub_BW02_t31_f5
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C22b_en_ub_BW02_t31_f7
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250206
    objective_pred: 1.85166e+07
    objective_true: 6.66715e+06
    objective_diff: -1.18494e+07
    objective_diff_pct: -63.99
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t27
    top_sensitivity_score: 0.36
    total_binding_change: 741
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 248.19
    overall_diagnosis: P_E_hat has the largest systematic bias (+183.48) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t27
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t28
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW01_t31
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250207
    objective_pred: 4.01106e+06
    objective_true: 5.45999e+06
    objective_diff: 1.44893e+06
    objective_diff_pct: 36.12
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p7
    top_sensitivity_score: 0.36
    total_binding_change: 2761
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 50.11
    overall_diagnosis: P_E_hat has the largest systematic bias (-32.07) and is the main trigger of constraint sensitivity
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
    objective_pred: 1.5906e+06
    objective_true: 6.13411e+06
    objective_diff: 4.54351e+06
    objective_diff_pct: 285.65
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p7
    top_sensitivity_score: 0.36
    total_binding_change: 3001
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 94.31
    overall_diagnosis: P_E_hat has the largest systematic bias (-80.03) and is the main trigger of constraint sensitivity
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
    objective_pred: 1.36304e+06
    objective_true: 907472
    objective_diff: -455573
    objective_diff_pct: -33.42
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 1183
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 13.18
    overall_diagnosis: P_E_hat has the largest systematic bias (+8.72) and is the main trigger of constraint sensitivity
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

  Period: 20250210
    objective_pred: 2.15302e+06
    objective_true: 3.22095e+06
    objective_diff: 1.06793e+06
    objective_diff_pct: 49.6
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 2003
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 39.77
    overall_diagnosis: P_E_hat has the largest systematic bias (-14.62) and is the main trigger of constraint sensitivity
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
    objective_pred: 3.88015e+06
    objective_true: 3.14979e+06
    objective_diff: -730353
    objective_diff_pct: -18.82
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t25
    top_sensitivity_score: 0.36
    total_binding_change: 540
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 23.49
    overall_diagnosis: P_E_hat has the largest systematic bias (+11.19) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t25
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW02_t25
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW02_t30
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250212
    objective_pred: 3.43708e+06
    objective_true: 4.05649e+06
    objective_diff: 619416
    objective_diff_pct: 18.02
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p4
    top_sensitivity_score: 0.36
    total_binding_change: 1220
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 25.26
    overall_diagnosis: P_E_hat has the largest systematic bias (-7.79) and is the main trigger of constraint sensitivity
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
    objective_pred: 3.22506e+06
    objective_true: 2.49007e+06
    objective_diff: -734988
    objective_diff_pct: -22.79
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 2069
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 26.37
    overall_diagnosis: P_E_hat has the largest systematic bias (+14.55) and is the main trigger of constraint sensitivity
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
    objective_pred: 4.12469e+06
    objective_true: 3.68163e+06
    objective_diff: -443056
    objective_diff_pct: -10.74
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C22b_en_ub_BW01_t24_f3
    top_sensitivity_score: 0.36
    total_binding_change: 831
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 32.15
    overall_diagnosis: P_E_hat has the largest systematic bias (+7.00) and is the main trigger of constraint sensitivity
    top1_constraint: C22b_en_ub_BW01_t24_f3
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C22b_en_ub_BW01_t24_f5
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C22b_en_ub_BW01_t24_f7
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250215
    objective_pred: 1.4479e+06
    objective_true: 1.64512e+06
    objective_diff: 197225
    objective_diff_pct: 13.62
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 1821
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 25.02
    overall_diagnosis: P_E_hat has the largest systematic bias (-4.12) and is the main trigger of constraint sensitivity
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
    total_binding_change: 5372
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 83.66
    overall_diagnosis: P_E_hat has the largest systematic bias (-79.31) and is the main trigger of constraint sensitivity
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
    objective_pred: 1.88577e+06
    objective_true: 1.72132e+06
    objective_diff: -164451
    objective_diff_pct: -8.72
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t37
    top_sensitivity_score: 0.36
    total_binding_change: 895
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 23.51
    overall_diagnosis: P_E_hat has the largest systematic bias (-2.14) and is the main trigger of constraint sensitivity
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

  Period: 20250218
    objective_pred: 1.8505e+06
    objective_true: 2.13625e+06
    objective_diff: 285754
    objective_diff_pct: 15.44
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t36
    top_sensitivity_score: 0.36
    total_binding_change: 898
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 26.7
    overall_diagnosis: P_E_hat has the largest systematic bias (-12.59) and is the main trigger of constraint sensitivity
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
    objective_pred: 1.33195e+06
    objective_true: 1.51698e+06
    objective_diff: 185034
    objective_diff_pct: 13.89
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t34
    top_sensitivity_score: 0.36
    total_binding_change: 1378
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 21.23
    overall_diagnosis: P_E_hat has the largest systematic bias (-11.55) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t34
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW02_t34
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW03_t34
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250220
    objective_pred: 210680
    objective_true: 311978
    objective_diff: 101297
    objective_diff_pct: 48.08
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p2
    top_sensitivity_score: 0.36
    total_binding_change: 1163
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 13.41
    overall_diagnosis: P_E_hat has the largest systematic bias (-2.06) and is the main trigger of constraint sensitivity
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

  Period: 20250221
    objective_pred: 1.24829e+06
    objective_true: 756228
    objective_diff: -492058
    objective_diff_pct: -39.42
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 1455
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 24.82
    overall_diagnosis: P_E_hat has the largest systematic bias (+19.87) and is the main trigger of constraint sensitivity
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
    objective_pred: 934807
    objective_true: 646011
    objective_diff: -288796
    objective_diff_pct: -30.89
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C16_ramp_dn_BW01_t15
    top_sensitivity_score: 0.36
    total_binding_change: 574
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 11.52
    overall_diagnosis: P_E_hat has the largest systematic bias (+5.45) and is the main trigger of constraint sensitivity
    top1_constraint: C16_ramp_dn_BW01_t15
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C16_ramp_dn_BW02_t12
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C16_ramp_dn_BW02_t15
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250223
    objective_pred: 379325
    objective_true: 990061
    objective_diff: 610736
    objective_diff_pct: 161.01
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 1779
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 24.48
    overall_diagnosis: P_E_hat has the largest systematic bias (-16.26) and is the main trigger of constraint sensitivity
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
    objective_pred: 1.24486e+06
    objective_true: 1.68168e+06
    objective_diff: 436821
    objective_diff_pct: 35.09
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t36
    top_sensitivity_score: 0.36
    total_binding_change: 914
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 22.44
    overall_diagnosis: P_E_hat has the largest systematic bias (-11.92) and is the main trigger of constraint sensitivity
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

  Period: 20250225
    objective_pred: 1.51177e+06
    objective_true: 1.34358e+06
    objective_diff: -168193
    objective_diff_pct: -11.13
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p4
    top_sensitivity_score: 0.36
    total_binding_change: 2028
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 14.11
    overall_diagnosis: P_E_hat has the largest systematic bias (-1.57) and is the main trigger of constraint sensitivity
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
    objective_pred: 3.30335e+06
    objective_true: 1.87269e+06
    objective_diff: -1.43066e+06
    objective_diff_pct: -43.31
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t34
    top_sensitivity_score: 0.36
    total_binding_change: 807
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 31.64
    overall_diagnosis: P_E_hat has the largest systematic bias (+26.57) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t34
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t35
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW02_t34
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250227
    objective_pred: 3.71474e+06
    objective_true: 4.08e+06
    objective_diff: 365263
    objective_diff_pct: 9.83
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t26
    top_sensitivity_score: 0.36
    total_binding_change: 685
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 23.54
    overall_diagnosis: P_E_hat has the largest systematic bias (-4.49) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t26
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t27
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW02_t26
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250228
    objective_pred: 3.27605e+06
    objective_true: 3.89049e+06
    objective_diff: 614446
    objective_diff_pct: 18.76
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p2
    top_sensitivity_score: 0.36
    total_binding_change: 1562
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 29.01
    overall_diagnosis: P_E_hat has the largest systematic bias (-12.10) and is the main trigger of constraint sensitivity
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
Detailed Attribution Report for Period 20250204 (|objective_diff|=173,525,457.90)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 181,387,921.09
  Actual scenario: 7,862,463.19
  Difference: -173,525,457.90 (-95.7%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C22b_en_ub_BW01_t24_f3
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C22b_en_ub_BW01_t24_f5
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C22b_en_ub_BW01_t24_f7
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C22b_en_ub_BW02_t24_f3
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C22b_en_ub_BW02_t24_f5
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
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 209.00, mean change: 14.49
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 209.00, mean change: 1.45
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 0.04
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
    Maximum change: 209.00, mean change: 14.49
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 209.00, mean change: 14.49
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 6233.30, mean change: 456.51
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 0.37
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.03
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 574 suggestions

  🟢 [LOW] C22b_en_ub_BW01_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t25_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t25_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t25_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t25_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t25_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t25_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t24_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t24_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t24_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t24_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t24_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t24_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t24_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t24_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW01_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW01_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW01_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW01_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW01_t21 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW01_t21 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW01_t22 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW01_t22 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW01_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW01_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW01_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW01_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW02_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW02_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW02_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW02_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW02_t21 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW02_t21 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW02_t22 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW02_t22 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW02_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW02_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW02_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW02_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW03_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW03_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW03_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW03_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW03_t21 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW03_t21 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW03_t22 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW03_t22 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW03_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW03_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW03_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW03_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW04_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW04_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW04_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW04_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW04_t21 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW04_t21 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW04_t22 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW04_t22 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW04_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW04_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW04_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW04_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C3b_off_accept_BW01_t24_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3b_off_accept_BW01_t24_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3b_off_accept_BW02_t24_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3b_off_accept_BW02_t24_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3b_off_accept_BW02_t25_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3b_off_accept_BW02_t25_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3b_off_accept_BW03_t24_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3b_off_accept_BW03_t24_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3b_off_accept_BW03_t25_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3b_off_accept_BW03_t25_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3b_off_accept_BW04_t24_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3b_off_accept_BW04_t24_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3b_off_accept_BW04_t25_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3b_off_accept_BW04_t25_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3b_off_assign_BW01_t24_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3b_off_assign_BW01_t24_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3b_off_assign_BW02_t24_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3b_off_assign_BW02_t24_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3b_off_assign_BW02_t25_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3b_off_assign_BW02_t25_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3b_off_assign_BW03_t24_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3b_off_assign_BW03_t24_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3b_off_assign_BW03_t25_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3b_off_assign_BW03_t25_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3b_off_assign_BW04_t24_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3b_off_assign_BW04_t24_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3b_off_assign_BW04_t25_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3b_off_assign_BW04_t25_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW01_t22_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW01_t22_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW01_t22_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW01_t22_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW01_t22_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW01_t22_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW02_t22_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW02_t22_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW02_t22_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW02_t22_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW02_t22_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW02_t22_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW03_t22_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW03_t22_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW03_t22_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW03_t22_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW03_t22_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW03_t22_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW04_t22_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW04_t22_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW04_t22_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW04_t22_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW04_t22_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW04_t22_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C4b_self_ub_BW01_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4b_self_ub_BW01_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C4b_self_ub_BW02_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4b_self_ub_BW02_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C4b_self_ub_BW02_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4b_self_ub_BW02_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C4b_self_ub_BW03_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4b_self_ub_BW03_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C4b_self_ub_BW03_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4b_self_ub_BW03_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C4b_self_ub_BW04_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4b_self_ub_BW04_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C4b_self_ub_BW04_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4b_self_ub_BW04_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C6b_QE_ub_BW01_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C6b_QE_ub_BW01_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C6b_QE_ub_BW02_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C6b_QE_ub_BW02_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C6b_QE_ub_BW02_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C6b_QE_ub_BW02_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C6b_QE_ub_BW03_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C6b_QE_ub_BW03_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C6b_QE_ub_BW03_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C6b_QE_ub_BW03_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C6b_QE_ub_BW04_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C6b_QE_ub_BW04_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C6b_QE_ub_BW04_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C6b_QE_ub_BW04_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C7_load_ub_BW01_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C7_load_ub_BW01_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C7_load_ub_BW02_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C7_load_ub_BW02_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C7_load_ub_BW02_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C7_load_ub_BW02_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C7_load_ub_BW03_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C7_load_ub_BW03_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C7_load_ub_BW03_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C7_load_ub_BW03_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C7_load_ub_BW04_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C7_load_ub_BW04_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C7_load_ub_BW04_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C7_load_ub_BW04_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t20 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C16_ramp_dn_BW01_t20 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C16_ramp_dn_BW02_t20 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C16_ramp_dn_BW02_t20 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C16_ramp_dn_BW03_t20 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C16_ramp_dn_BW03_t20 to prevent forecast error from causing the constraint to be overlooked

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (+2728.27) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250206 (|objective_diff|=11,849,421.62)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 18,516,567.12
  Actual scenario: 6,667,145.50
  Difference: -11,849,421.62 (-64.0%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C15_ramp_up_BW01_t27
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C15_ramp_up_BW01_t28
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C15_ramp_up_BW01_t31
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C15_ramp_up_BW02_t27
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C15_ramp_up_BW02_t28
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
    Maximum change: 1.00, mean change: 0.09
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 515.00, mean change: 89.88
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 515.00, mean change: 8.99
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 0.09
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
    Maximum change: 515.00, mean change: 89.88
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 515.00, mean change: 89.88
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 12936.33, mean change: 2275.94
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 0.94
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.07
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 1407 suggestions

  🟢 [LOW] C15_ramp_up_BW01_t27 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t27 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t28 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t28 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t31 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t31 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t27 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t27 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t28 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t28 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t31 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t31 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t32 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t32 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t27 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t27 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t28 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t28 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t31 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t31 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t32 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t32 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t27 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t27 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t28 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t28 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t31 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t31 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t32 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t32 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t20 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22c_AS_z_BW03_t25_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t25_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t21_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t21_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t22_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t22_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t22_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t22_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t22_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t22_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t23_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t23_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t23_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t23_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t23_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t25_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t25_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t24_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t24_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t30_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t30_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t31_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t31_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t31_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t31_f4 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (+183.48) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250205 (|objective_diff|=7,380,284.71)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 6,642,138.56
  Actual scenario: 14,022,423.27
  Difference: +7,380,284.71 (+111.1%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C22b_en_ub_BW02_t31_f3
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C22b_en_ub_BW02_t31_f5
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C22b_en_ub_BW02_t31_f7
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C22b_en_ub_BW03_t31_f3
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C22b_en_ub_BW03_t31_f5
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
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 20.00, mean change: 4.17
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 20.00, mean change: 0.42
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 0.04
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
    Maximum change: 20.00, mean change: 4.17
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 20.00, mean change: 4.17
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 711.59, mean change: 147.55
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 0.42
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.02
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 911 suggestions

  🟢 [LOW] C22b_en_ub_BW02_t31_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t31_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t31_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t31_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t31_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t31_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t31_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t31_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t31_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t31_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t31_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t31_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t31_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t31_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t31_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t31_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t31_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t31_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t31_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t31_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t31_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t31_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t31_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t31_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t16_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t16_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t7_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t7_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t8_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t8_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t9_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t9_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t10_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t10_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t14_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t14_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t16_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t16_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t1_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t1_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t4_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t4_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t5_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t5_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t6_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t6_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t7_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t7_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t8_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t8_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t9_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t9_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t10_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t10_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t14_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t14_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t16_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t16_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t1_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t1_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t4_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t4_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t5_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t5_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t6_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t6_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t7_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t7_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t8_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t8_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t9_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t9_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t10_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t10_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t14_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t14_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t16_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t16_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t1_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t1_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t4_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t4_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t5_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t5_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t6_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t6_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t7_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t7_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t8_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t8_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t9_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t9_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C3b_off_accept_BW02_t31_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3b_off_accept_BW02_t31_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3b_off_accept_BW03_t31_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3b_off_accept_BW03_t31_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3b_off_accept_BW04_t31_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3b_off_accept_BW04_t31_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3b_off_assign_BW02_t31_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3b_off_assign_BW02_t31_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3b_off_assign_BW03_t31_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3b_off_assign_BW03_t31_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3b_off_assign_BW04_t31_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3b_off_assign_BW04_t31_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW01_t16_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW01_t16_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW01_t16_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW01_t16_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW01_t16_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW01_t16_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW01_t6_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW01_t6_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW01_t6_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW01_t6_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW01_t6_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW01_t6_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW01_t7_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW01_t7_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW01_t7_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW01_t7_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW01_t7_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW01_t7_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW01_t8_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW01_t8_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW01_t8_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW01_t8_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW01_t8_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW01_t8_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW02_t16_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW02_t16_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW02_t16_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW02_t16_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW02_t16_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW02_t16_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW02_t6_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW02_t6_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW02_t6_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW02_t6_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW02_t6_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW02_t6_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW02_t7_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW02_t7_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW02_t7_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW02_t7_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW02_t7_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW02_t7_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW02_t8_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW02_t8_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW02_t8_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW02_t8_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW02_t8_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW02_t8_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW03_t16_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW03_t16_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW03_t16_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW03_t16_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW03_t16_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW03_t16_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW03_t6_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW03_t6_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW03_t6_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW03_t6_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW03_t6_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW03_t6_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW03_t7_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW03_t7_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW03_t7_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW03_t7_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW03_t7_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW03_t7_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW03_t8_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW03_t8_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW03_t8_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW03_t8_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW03_t8_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW03_t8_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW04_t16_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW04_t16_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW04_t16_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW04_t16_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW04_t16_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW04_t16_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW04_t6_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW04_t6_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW04_t6_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW04_t6_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW04_t6_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW04_t6_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW04_t7_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW04_t7_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW04_t7_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW04_t7_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW04_t7_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW04_t7_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW04_t8_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW04_t8_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW04_t8_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW04_t8_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW04_t8_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW04_t8_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C4b_self_ub_BW02_t31 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4b_self_ub_BW02_t31 moderately to leave buffer against forecast error

  🟢 [LOW] C4b_self_ub_BW03_t31 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4b_self_ub_BW03_t31 moderately to leave buffer against forecast error

  🟢 [LOW] C4b_self_ub_BW04_t31 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4b_self_ub_BW04_t31 moderately to leave buffer against forecast error

  🟢 [LOW] C6b_QE_ub_BW02_t31 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C6b_QE_ub_BW02_t31 moderately to leave buffer against forecast error

  🟢 [LOW] C6b_QE_ub_BW03_t31 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C6b_QE_ub_BW03_t31 moderately to leave buffer against forecast error

  🟢 [LOW] C6b_QE_ub_BW04_t31 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C6b_QE_ub_BW04_t31 moderately to leave buffer against forecast error

  🟢 [LOW] C7_load_ub_BW02_t31 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C7_load_ub_BW02_t31 moderately to leave buffer against forecast error

  🟢 [LOW] C7_load_ub_BW03_t31 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C7_load_ub_BW03_t31 moderately to leave buffer against forecast error

  🟢 [LOW] C7_load_ub_BW04_t31 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C7_load_ub_BW04_t31 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t16_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW01_t16_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW01_t7_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW01_t7_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW01_t8_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW01_t8_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW01_t9_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW01_t9_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW02_t10_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW02_t10_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW02_t14_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW02_t14_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW02_t16_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW02_t16_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW02_t19_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW02_t19_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW02_t1_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW02_t1_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW02_t4_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW02_t4_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW02_t5_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW02_t5_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW02_t6_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW02_t6_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW02_t7_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW02_t7_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW02_t8_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW02_t8_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW02_t9_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW02_t9_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW03_t10_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW03_t10_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW03_t14_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW03_t14_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW03_t16_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW03_t16_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW03_t19_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW03_t19_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW03_t1_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW03_t1_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW03_t4_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW03_t4_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW03_t5_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW03_t5_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW03_t6_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW03_t6_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW03_t7_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW03_t7_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW03_t8_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW03_t8_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW03_t9_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW03_t9_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW04_t10_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW04_t10_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW04_t14_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW04_t14_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW04_t16_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW04_t16_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW04_t19_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW04_t19_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW04_t1_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW04_t1_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW04_t4_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW04_t4_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW04_t5_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW04_t5_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW04_t6_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW04_t6_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW04_t7_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW04_t7_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW04_t8_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW04_t8_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C22c_AS_z_BW04_t9_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C22c_AS_z_BW04_t9_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW01_t31_p7 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW01_t31_p7 to prevent forecast error from causing the constraint to be overlooked

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-116.04) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250208 (|objective_diff|=4,543,512.17)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 1,590,598.29
  Actual scenario: 6,134,110.45
  Difference: +4,543,512.17 (+285.6%)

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

  [5] C15_ramp_up_BW01_t26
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
    Maximum change: 515.00, mean change: 138.21
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 515.00, mean change: 13.82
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
    Maximum change: 515.00, mean change: 138.21
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 515.00, mean change: 138.21
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 12936.33, mean change: 3526.28
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 1.97
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.15
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 3854 suggestions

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

  🟢 [LOW] C15_ramp_up_BW01_t26 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t26 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t27 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t27 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t28 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t28 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t26 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t26 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t27 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t27 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t26 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t26 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t27 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t27 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t26 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t26 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t27 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t27 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t13 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t13 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t15 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t15 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t13 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t13 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t15 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t15 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t13 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t13 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t15 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t15 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t13 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t13 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t15 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t15 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t16_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t16_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t16_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t16_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t16_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t16_f6 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22a_en_lb_BW02_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t16_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t16_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t16_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t16_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t16_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t16_f6 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22a_en_lb_BW03_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t16_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t16_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t16_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t16_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t16_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t16_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t16_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t16_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t16_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t16_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t16_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t16_f7 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22a_en_lb_BW04_t23_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t23_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t23_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t23_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t23_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t9_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t9_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t9_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t9_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t9_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t9_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t9_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t9_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t9_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t9_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t9_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t9_f7 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22b_en_ub_BW04_t11_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t11_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t11_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t11_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t11_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t11_f6 moderately to leave buffer against forecast error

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

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-80.03) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250203 (|objective_diff|=2,406,173.37)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 2,060,959.31
  Actual scenario: 4,467,132.68
  Difference: +2,406,173.37 (+116.8%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C15_ramp_up_BW01_t22
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C15_ramp_up_BW01_t23
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C15_ramp_up_BW01_t27
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C15_ramp_up_BW02_t22
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C15_ramp_up_BW02_t23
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
    Maximum change: 1.00, mean change: 0.04
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 515.00, mean change: 464.00
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 515.00, mean change: 42.09
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 515.00, mean change: 46.40
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 0.10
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
    Maximum change: 515.00, mean change: 420.85
    Dominant constraint: unknown (contribution 0.0%)

  Q_off_t:
    Maximum change: 515.00, mean change: 464.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 331.00, mean change: 52.81
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 7092.07, mean change: 1453.64
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 1.04
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.11
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 2702 suggestions

  🟢 [LOW] C15_ramp_up_BW01_t22 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t22 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t27 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t27 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t22 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t22 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t22 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t22 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t22 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t22 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t0_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t0_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t0_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t0_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t0_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t0_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t10_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t10_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t10_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t10_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t10_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t10_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t11_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t11_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t11_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t11_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t11_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t11_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t12_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t12_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t12_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t12_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t12_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t12_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t13_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t13_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t13_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t13_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t13_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t13_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t14_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t14_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t14_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t14_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t14_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t14_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t15_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t15_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t15_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t15_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t15_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t15_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t15_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t15_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t1_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t1_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t1_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t1_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t1_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t1_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t2_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t2_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t2_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t2_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t2_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t2_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t34_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t34_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t34_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t34_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t34_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t34_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t36_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t36_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t36_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t36_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t36_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t36_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t37_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t37_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t37_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t37_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t37_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t37_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t38_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t38_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t38_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t38_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t38_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t38_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t39_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t39_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t39_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t39_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t39_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t39_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t3_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t3_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t3_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t3_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t3_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t3_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t40_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t40_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t40_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t40_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t40_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t40_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t41_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t41_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t41_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t41_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t41_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t41_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t42_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t42_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t42_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t42_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t42_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t42_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t43_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t43_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t43_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t43_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t43_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t43_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t44_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t44_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t44_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t44_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t44_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t44_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t45_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t45_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t45_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t45_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t45_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t45_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t4_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t4_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t4_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t4_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t4_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t4_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t5_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t5_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t5_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t5_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t5_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t5_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t6_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t6_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t6_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t6_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t6_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t6_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t7_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t7_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t7_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t7_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t7_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t7_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t8_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t8_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t8_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t8_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t8_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t8_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t9_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t9_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t9_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t9_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t9_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t9_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t10_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t10_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t10_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t10_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t10_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t10_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t2_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t2_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t2_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t2_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t2_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t2_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t3_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t3_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t3_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t3_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t3_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t3_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t5_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t5_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t5_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t5_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t5_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t5_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t6_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t6_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t6_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t6_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t6_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t6_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t7_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t7_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t7_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t7_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t7_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t7_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t8_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t8_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t8_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t8_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t8_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t8_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t9_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t9_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t9_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t9_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t9_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t9_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t10_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t10_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t10_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t10_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t10_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t10_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t2_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t2_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t2_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t2_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t2_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t2_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t3_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t3_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t3_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t3_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t3_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t3_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t5_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t5_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t5_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t5_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t5_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t5_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t6_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t6_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t6_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t6_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t6_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t6_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t7_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t7_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t7_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t7_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t7_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t7_f7 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-38.84) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250207 (|objective_diff|=1,448,929.31)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 4,011,061.18
  Actual scenario: 5,459,990.49
  Difference: +1,448,929.31 (+36.1%)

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
    Maximum change: 515.00, mean change: 118.42
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 515.00, mean change: 11.84
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 0.91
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
    Maximum change: 515.00, mean change: 118.42
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 515.00, mean change: 118.42
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 12936.33, mean change: 2947.55
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 1.63
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.14
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 3746 suggestions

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

  🟢 [LOW] C16_ramp_dn_BW01_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t17 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t17 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t17 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t17 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t19 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22a_en_lb_BW04_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t23_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t23_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f7 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22b_en_ub_BW04_t11_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t11_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t11_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t11_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t11_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t11_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t12_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t12_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t12_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t12_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t12_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t12_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t13_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t13_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t13_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t13_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t13_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t13_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t14_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t14_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t14_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t14_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t14_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t14_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t1_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t1_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t1_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t1_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t1_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t1_f6 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-32.07) and is the main trigger of constraint sensitivity

[Top 150 Constraint Attribution Report Across Remaining Periods]
  Aggregated from 22 remaining periods; showing top 150 of 65252 constraints by average sensitivity.

  [1] C3d_off_price_clear_BW01_t26_p6
    Average sensitivity: 0.269 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=852805.565, slack_mean_ratio=852805.565
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [2] C3d_off_price_clear_BW01_t26_p7
    Average sensitivity: 0.269 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=852805.565, slack_mean_ratio=852805.565
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [3] C3d_off_price_clear_BW01_t26_p8
    Average sensitivity: 0.269 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=852805.565, slack_mean_ratio=852805.565
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [4] C3d_off_price_clear_BW01_t26_p9
    Average sensitivity: 0.269 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=852805.565, slack_mean_ratio=852805.565
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [5] C3d_off_price_clear_BW02_t26_p6
    Average sensitivity: 0.269 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=852805.565, slack_mean_ratio=852805.565
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [6] C3d_off_price_clear_BW02_t26_p7
    Average sensitivity: 0.269 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=852805.565, slack_mean_ratio=852805.565
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [7] C3d_off_price_clear_BW02_t26_p8
    Average sensitivity: 0.269 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=852805.565, slack_mean_ratio=852805.565
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [8] C3d_off_price_clear_BW02_t26_p9
    Average sensitivity: 0.269 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=852805.565, slack_mean_ratio=852805.565
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [9] C3d_off_price_clear_BW03_t26_p6
    Average sensitivity: 0.269 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=852805.565, slack_mean_ratio=852805.565
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [10] C3d_off_price_clear_BW03_t26_p7
    Average sensitivity: 0.269 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=852805.565, slack_mean_ratio=852805.565
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [11] C3d_off_price_clear_BW03_t26_p8
    Average sensitivity: 0.269 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=852805.565, slack_mean_ratio=852805.565
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [12] C3d_off_price_clear_BW03_t26_p9
    Average sensitivity: 0.269 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=852805.565, slack_mean_ratio=852805.565
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [13] C3d_off_price_clear_BW04_t26_p6
    Average sensitivity: 0.269 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=852805.565, slack_mean_ratio=852805.565
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [14] C3d_off_price_clear_BW04_t26_p7
    Average sensitivity: 0.269 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=852805.565, slack_mean_ratio=852805.565
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [15] C3d_off_price_clear_BW04_t26_p8
    Average sensitivity: 0.269 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=852805.565, slack_mean_ratio=852805.565
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [16] C3d_off_price_clear_BW04_t26_p9
    Average sensitivity: 0.269 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=852805.565, slack_mean_ratio=852805.565
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [17] C22a_en_lb_BW04_t33_f6
    Average sensitivity: 0.265 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=64363838.714, slack_mean_ratio=64363838.714
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [18] C22a_en_lb_BW04_t33_f2
    Average sensitivity: 0.259 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=64364110.877, slack_mean_ratio=64364110.877
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [19] C22a_en_lb_BW04_t33_f4
    Average sensitivity: 0.259 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=64364110.877, slack_mean_ratio=64364110.877
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [20] C22a_en_lb_BW04_t32_f2
    Average sensitivity: 0.243 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=90591100.763, slack_mean_ratio=90591100.763
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [21] C22a_en_lb_BW04_t32_f4
    Average sensitivity: 0.243 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=90591100.763, slack_mean_ratio=90591100.763
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [22] C22a_en_lb_BW02_t33_f6
    Average sensitivity: 0.238 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=64363928.660, slack_mean_ratio=64363928.660
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [23] C22a_en_lb_BW03_t33_f6
    Average sensitivity: 0.238 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=64363928.660, slack_mean_ratio=64363928.660
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [24] C22a_en_lb_BW02_t30_f4
    Average sensitivity: 0.237 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=60818314.770, slack_mean_ratio=60818314.770
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [25] C22a_en_lb_BW03_t30_f4
    Average sensitivity: 0.237 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=60818314.770, slack_mean_ratio=60818314.770
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [26] C3c_load_price_clear_BW01_t35_p8
    Average sensitivity: 0.236 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=7830497.921, slack_mean_ratio=7830497.921
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [27] C3c_load_price_clear_BW01_t35_p9
    Average sensitivity: 0.236 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=7830497.921, slack_mean_ratio=7830497.921
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [28] C3c_load_price_clear_BW02_t35_p8
    Average sensitivity: 0.236 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=7830497.921, slack_mean_ratio=7830497.921
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [29] C3c_load_price_clear_BW02_t35_p9
    Average sensitivity: 0.236 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=7830497.921, slack_mean_ratio=7830497.921
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [30] C3c_load_price_clear_BW03_t35_p8
    Average sensitivity: 0.236 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=7830497.921, slack_mean_ratio=7830497.921
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [31] C3c_load_price_clear_BW03_t35_p9
    Average sensitivity: 0.236 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=7830497.921, slack_mean_ratio=7830497.921
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [32] C3c_load_price_clear_BW04_t35_p8
    Average sensitivity: 0.236 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=7830497.921, slack_mean_ratio=7830497.921
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [33] C3c_load_price_clear_BW04_t35_p9
    Average sensitivity: 0.236 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=7830497.921, slack_mean_ratio=7830497.921
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [34] C11_load_mono_BW02_p5
    Average sensitivity: 0.235 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=1092811.152, slack_mean_ratio=1092811.152
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [35] C11_load_mono_BW03_p5
    Average sensitivity: 0.235 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=1092811.152, slack_mean_ratio=1092811.152
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [36] C11_load_mono_BW04_p5
    Average sensitivity: 0.235 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=1092811.152, slack_mean_ratio=1092811.152
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [37] C3d_off_price_clear_BW01_t21_p6
    Average sensitivity: 0.233 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=7.736, slack_mean_ratio=7.736
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [38] C3d_off_price_clear_BW01_t21_p7
    Average sensitivity: 0.233 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=7.736, slack_mean_ratio=7.736
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [39] C3d_off_price_clear_BW01_t21_p8
    Average sensitivity: 0.233 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=7.736, slack_mean_ratio=7.736
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [40] C3d_off_price_clear_BW01_t21_p9
    Average sensitivity: 0.233 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=7.736, slack_mean_ratio=7.736
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [41] C3d_off_price_clear_BW02_t21_p6
    Average sensitivity: 0.233 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=7.736, slack_mean_ratio=7.736
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [42] C3d_off_price_clear_BW02_t21_p7
    Average sensitivity: 0.233 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=7.736, slack_mean_ratio=7.736
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [43] C3d_off_price_clear_BW02_t21_p8
    Average sensitivity: 0.233 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=7.736, slack_mean_ratio=7.736
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [44] C3d_off_price_clear_BW02_t21_p9
    Average sensitivity: 0.233 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=7.736, slack_mean_ratio=7.736
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [45] C3d_off_price_clear_BW03_t21_p6
    Average sensitivity: 0.233 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=7.736, slack_mean_ratio=7.736
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [46] C3d_off_price_clear_BW03_t21_p7
    Average sensitivity: 0.233 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=7.736, slack_mean_ratio=7.736
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [47] C3d_off_price_clear_BW03_t21_p8
    Average sensitivity: 0.233 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=7.736, slack_mean_ratio=7.736
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [48] C3d_off_price_clear_BW03_t21_p9
    Average sensitivity: 0.233 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=7.736, slack_mean_ratio=7.736
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [49] C3d_off_price_clear_BW04_t21_p6
    Average sensitivity: 0.233 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=7.736, slack_mean_ratio=7.736
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [50] C3d_off_price_clear_BW04_t21_p7
    Average sensitivity: 0.233 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=7.736, slack_mean_ratio=7.736
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [51] C3d_off_price_clear_BW04_t21_p8
    Average sensitivity: 0.233 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=7.736, slack_mean_ratio=7.736
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [52] C3d_off_price_clear_BW04_t21_p9
    Average sensitivity: 0.233 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=7.736, slack_mean_ratio=7.736
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [53] C3c_load_price_clear_BW02_t35_p7
    Average sensitivity: 0.232 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=4738162.648, slack_mean_ratio=4738162.648
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [54] C3c_load_price_clear_BW03_t35_p7
    Average sensitivity: 0.232 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=4738162.648, slack_mean_ratio=4738162.648
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [55] C3c_load_price_clear_BW04_t35_p7
    Average sensitivity: 0.232 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=4738162.648, slack_mean_ratio=4738162.648
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [56] C3c_load_price_clear_BW01_t35_p7
    Average sensitivity: 0.232 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=4738162.649, slack_mean_ratio=4738162.649
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [57] C22a_en_lb_BW02_t33_f2
    Average sensitivity: 0.232 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=45518909655.368, slack_mean_ratio=45518909655.368
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [58] C22a_en_lb_BW02_t33_f4
    Average sensitivity: 0.232 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=64364200.823, slack_mean_ratio=64364200.823
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [59] C22a_en_lb_BW03_t33_f2
    Average sensitivity: 0.232 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=64364200.823, slack_mean_ratio=64364200.823
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [60] C22a_en_lb_BW03_t33_f4
    Average sensitivity: 0.232 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=64364200.823, slack_mean_ratio=64364200.823
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [61] C22a_en_lb_BW02_t32_f6
    Average sensitivity: 0.230 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=90591273.700, slack_mean_ratio=90591273.700
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [62] C22a_en_lb_BW03_t32_f6
    Average sensitivity: 0.230 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=90591273.700, slack_mean_ratio=90591273.700
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [63] C22a_en_lb_BW04_t32_f6
    Average sensitivity: 0.230 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=90591001.517, slack_mean_ratio=90591001.517
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [64] C3c_load_price_clear_BW01_t35_p6
    Average sensitivity: 0.230 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=4727187.565, slack_mean_ratio=4727187.565
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [65] C3c_load_price_clear_BW02_t35_p6
    Average sensitivity: 0.230 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=4731105.529, slack_mean_ratio=4731105.529
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [66] C3c_load_price_clear_BW03_t35_p6
    Average sensitivity: 0.230 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=4731105.529, slack_mean_ratio=4731105.529
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [67] C3c_load_price_clear_BW04_t35_p6
    Average sensitivity: 0.230 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=4731105.529, slack_mean_ratio=4731105.529
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [68] C3d_off_price_clear_BW01_t25_p6
    Average sensitivity: 0.230 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=405586.890, slack_mean_ratio=405586.890
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [69] C3d_off_price_clear_BW01_t25_p7
    Average sensitivity: 0.230 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=405586.890, slack_mean_ratio=405586.890
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [70] C3d_off_price_clear_BW01_t25_p8
    Average sensitivity: 0.230 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=405586.890, slack_mean_ratio=405586.890
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [71] C3d_off_price_clear_BW01_t25_p9
    Average sensitivity: 0.230 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=405586.890, slack_mean_ratio=405586.890
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [72] C3d_off_price_clear_BW02_t25_p6
    Average sensitivity: 0.230 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=405586.890, slack_mean_ratio=405586.890
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [73] C3d_off_price_clear_BW02_t25_p7
    Average sensitivity: 0.230 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=405586.890, slack_mean_ratio=405586.890
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [74] C3d_off_price_clear_BW02_t25_p8
    Average sensitivity: 0.230 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=405586.890, slack_mean_ratio=405586.890
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [75] C3d_off_price_clear_BW02_t25_p9
    Average sensitivity: 0.230 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=405586.890, slack_mean_ratio=405586.890
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [76] C3d_off_price_clear_BW03_t25_p6
    Average sensitivity: 0.230 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=405586.890, slack_mean_ratio=405586.890
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [77] C3d_off_price_clear_BW03_t25_p7
    Average sensitivity: 0.230 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=405586.890, slack_mean_ratio=405586.890
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [78] C3d_off_price_clear_BW03_t25_p8
    Average sensitivity: 0.230 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=405586.890, slack_mean_ratio=405586.890
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [79] C3d_off_price_clear_BW03_t25_p9
    Average sensitivity: 0.230 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=405586.890, slack_mean_ratio=405586.890
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [80] C3d_off_price_clear_BW04_t25_p6
    Average sensitivity: 0.230 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=405586.890, slack_mean_ratio=405586.890
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [81] C3d_off_price_clear_BW04_t25_p7
    Average sensitivity: 0.230 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=405586.890, slack_mean_ratio=405586.890
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [82] C3d_off_price_clear_BW04_t25_p8
    Average sensitivity: 0.230 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=405586.890, slack_mean_ratio=405586.890
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [83] C3d_off_price_clear_BW04_t25_p9
    Average sensitivity: 0.230 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=405586.890, slack_mean_ratio=405586.890
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [84] C22a_en_lb_BW02_t32_f2
    Average sensitivity: 0.229 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=90591281.117, slack_mean_ratio=90591281.117
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [85] C22a_en_lb_BW02_t32_f4
    Average sensitivity: 0.229 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=90591281.117, slack_mean_ratio=90591281.117
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [86] C22a_en_lb_BW03_t32_f2
    Average sensitivity: 0.229 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=90591281.117, slack_mean_ratio=90591281.117
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [87] C22a_en_lb_BW03_t32_f4
    Average sensitivity: 0.229 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=90591281.117, slack_mean_ratio=90591281.117
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [88] C22a_en_lb_BW01_t33_f6
    Average sensitivity: 0.229 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=613.424, slack_mean_ratio=613.424
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [89] C3d_off_price_clear_BW01_t27_p6
    Average sensitivity: 0.227 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=802407.767, slack_mean_ratio=802407.767
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [90] C3d_off_price_clear_BW01_t27_p7
    Average sensitivity: 0.227 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=802407.767, slack_mean_ratio=802407.767
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [91] C3d_off_price_clear_BW01_t27_p8
    Average sensitivity: 0.227 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=802407.767, slack_mean_ratio=802407.767
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [92] C3d_off_price_clear_BW01_t27_p9
    Average sensitivity: 0.227 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=802407.767, slack_mean_ratio=802407.767
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [93] C3d_off_price_clear_BW02_t27_p6
    Average sensitivity: 0.227 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=802407.767, slack_mean_ratio=802407.767
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [94] C3d_off_price_clear_BW02_t27_p7
    Average sensitivity: 0.227 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=802407.767, slack_mean_ratio=802407.767
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [95] C3d_off_price_clear_BW02_t27_p8
    Average sensitivity: 0.227 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=802407.767, slack_mean_ratio=802407.767
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [96] C3d_off_price_clear_BW02_t27_p9
    Average sensitivity: 0.227 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=802407.767, slack_mean_ratio=802407.767
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [97] C3d_off_price_clear_BW03_t27_p6
    Average sensitivity: 0.227 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=802407.767, slack_mean_ratio=802407.767
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [98] C3d_off_price_clear_BW03_t27_p7
    Average sensitivity: 0.227 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=802407.767, slack_mean_ratio=802407.767
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [99] C3d_off_price_clear_BW03_t27_p8
    Average sensitivity: 0.227 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=802407.767, slack_mean_ratio=802407.767
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [100] C3d_off_price_clear_BW03_t27_p9
    Average sensitivity: 0.227 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=802407.767, slack_mean_ratio=802407.767
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [101] C3d_off_price_clear_BW04_t27_p6
    Average sensitivity: 0.227 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=802407.767, slack_mean_ratio=802407.767
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [102] C3d_off_price_clear_BW04_t27_p7
    Average sensitivity: 0.227 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=802407.767, slack_mean_ratio=802407.767
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [103] C3d_off_price_clear_BW04_t27_p8
    Average sensitivity: 0.227 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=802407.767, slack_mean_ratio=802407.767
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [104] C3d_off_price_clear_BW04_t27_p9
    Average sensitivity: 0.227 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=802407.767, slack_mean_ratio=802407.767
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [105] C22b_en_ub_BW04_t37_f4
    Average sensitivity: 0.227 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.455, slack_max_ratio=136365229275.103, slack_mean_ratio=136365229275.103
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [106] C22b_en_ub_BW04_t37_f6
    Average sensitivity: 0.227 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.455, slack_max_ratio=136365229275.103, slack_mean_ratio=136365229275.103
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [107] C22b_en_ub_BW04_t35_f6
    Average sensitivity: 0.227 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=45454548742.426, slack_mean_ratio=45454548742.426
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [108] C22b_en_ub_BW01_t33_f3
    Average sensitivity: 0.227 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.182, slack_max_ratio=11818279.142, slack_mean_ratio=11818279.142
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [109] C22b_en_ub_BW01_t33_f5
    Average sensitivity: 0.227 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.182, slack_max_ratio=11818279.142, slack_mean_ratio=11818279.142
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [110] C22b_en_ub_BW03_t30_f7
    Average sensitivity: 0.223 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.182, slack_max_ratio=8681911.148, slack_mean_ratio=8681911.148
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [111] C22a_en_lb_BW04_t30_f4
    Average sensitivity: 0.223 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=60818182.227, slack_mean_ratio=60818182.227
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [112] C3c_load_price_clear_BW02_t36_p6
    Average sensitivity: 0.222 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=906.716, slack_mean_ratio=906.716
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [113] C3c_load_price_clear_BW03_t36_p6
    Average sensitivity: 0.222 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=906.716, slack_mean_ratio=906.716
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [114] C3c_load_price_clear_BW04_t36_p6
    Average sensitivity: 0.222 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=906.716, slack_mean_ratio=906.716
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [115] C3c_load_price_clear_BW01_t36_p6
    Average sensitivity: 0.222 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=906.716, slack_mean_ratio=906.716
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [116] C22a_en_lb_BW04_t31_f2
    Average sensitivity: 0.221 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=64818281.525, slack_mean_ratio=64818281.525
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [117] C11_load_mono_BW01_p5
    Average sensitivity: 0.220 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.455, slack_max_ratio=1081028.003, slack_mean_ratio=1081028.003
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [118] C3c_load_price_clear_BW01_t36_p5
    Average sensitivity: 0.219 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=906.500, slack_mean_ratio=906.500
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [119] C3c_load_price_clear_BW02_t36_p5
    Average sensitivity: 0.219 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=876.559, slack_mean_ratio=876.559
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [120] C3c_load_price_clear_BW03_t36_p5
    Average sensitivity: 0.219 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=876.559, slack_mean_ratio=876.559
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [121] C3c_load_price_clear_BW04_t36_p5
    Average sensitivity: 0.219 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=876.559, slack_mean_ratio=876.559
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [122] C22b_en_ub_BW02_t35_f3
    Average sensitivity: 0.218 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=0.647, slack_mean_ratio=0.647
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [123] C22b_en_ub_BW02_t35_f5
    Average sensitivity: 0.218 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=0.647, slack_mean_ratio=0.647
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [124] C22b_en_ub_BW02_t35_f7
    Average sensitivity: 0.218 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=0.647, slack_mean_ratio=0.647
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [125] C22b_en_ub_BW03_t35_f3
    Average sensitivity: 0.218 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=0.647, slack_mean_ratio=0.647
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [126] C22b_en_ub_BW03_t35_f5
    Average sensitivity: 0.218 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=0.647, slack_mean_ratio=0.647
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [127] C22b_en_ub_BW03_t35_f7
    Average sensitivity: 0.218 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=0.647, slack_mean_ratio=0.647
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [128] C22a_en_lb_BW02_t30_f6
    Average sensitivity: 0.218 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=60818314.710, slack_mean_ratio=60818314.710
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [129] C22a_en_lb_BW03_t30_f6
    Average sensitivity: 0.218 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=60818314.710, slack_mean_ratio=60818314.710
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [130] C22b_en_ub_BW04_t44_f6
    Average sensitivity: 0.218 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.455, slack_max_ratio=181826866706.807, slack_mean_ratio=181826866706.807
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [131] C4b_self_ub_BW02_t35
    Average sensitivity: 0.218 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.455, slack_max_ratio=12500000.590, slack_mean_ratio=12500000.590
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [132] C4b_self_ub_BW03_t35
    Average sensitivity: 0.218 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.455, slack_max_ratio=12500000.590, slack_mean_ratio=12500000.590
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [133] C4b_self_ub_BW04_t35
    Average sensitivity: 0.218 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.455, slack_max_ratio=12500000.590, slack_mean_ratio=12500000.590
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [134] C3c_load_price_clear_BW01_t36_p8
    Average sensitivity: 0.217 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=906.724, slack_mean_ratio=906.724
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [135] C3c_load_price_clear_BW01_t36_p9
    Average sensitivity: 0.217 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=906.724, slack_mean_ratio=906.724
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [136] C3c_load_price_clear_BW02_t36_p8
    Average sensitivity: 0.217 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=906.724, slack_mean_ratio=906.724
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [137] C3c_load_price_clear_BW02_t36_p9
    Average sensitivity: 0.217 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=906.724, slack_mean_ratio=906.724
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [138] C3c_load_price_clear_BW03_t36_p8
    Average sensitivity: 0.217 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=906.724, slack_mean_ratio=906.724
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [139] C3c_load_price_clear_BW03_t36_p9
    Average sensitivity: 0.217 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=906.724, slack_mean_ratio=906.724
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [140] C3c_load_price_clear_BW04_t36_p8
    Average sensitivity: 0.217 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=906.724, slack_mean_ratio=906.724
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [141] C3c_load_price_clear_BW04_t36_p9
    Average sensitivity: 0.217 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=906.724, slack_mean_ratio=906.724
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [142] C3d_off_price_clear_BW01_t23_p6
    Average sensitivity: 0.216 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=6133496.750, slack_mean_ratio=6133496.750
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [143] C3d_off_price_clear_BW01_t23_p7
    Average sensitivity: 0.216 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=6133496.750, slack_mean_ratio=6133496.750
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [144] C3d_off_price_clear_BW01_t23_p8
    Average sensitivity: 0.216 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=6133496.750, slack_mean_ratio=6133496.750
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [145] C3d_off_price_clear_BW01_t23_p9
    Average sensitivity: 0.216 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=6133496.750, slack_mean_ratio=6133496.750
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [146] C3d_off_price_clear_BW02_t23_p6
    Average sensitivity: 0.216 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=6133496.750, slack_mean_ratio=6133496.750
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [147] C3d_off_price_clear_BW02_t23_p7
    Average sensitivity: 0.216 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=6133496.750, slack_mean_ratio=6133496.750
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [148] C3d_off_price_clear_BW02_t23_p8
    Average sensitivity: 0.216 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=6133496.750, slack_mean_ratio=6133496.750
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [149] C3d_off_price_clear_BW02_t23_p9
    Average sensitivity: 0.216 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=6133496.750, slack_mean_ratio=6133496.750
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

  [150] C3d_off_price_clear_BW03_t23_p6
    Average sensitivity: 0.216 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 579,272.98
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=6133496.750, slack_mean_ratio=6133496.750
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250226', '20250216', '20250201', '20250210', '20250202']

============================================================
