
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (28 periods)
  20250201: objective_diff=+854,502.44, top_constraint=C11_load_mono_BW01_p5, worst_forecast=P_E_hat
  20250202: objective_diff=+516,406.93, top_constraint=C15_ramp_up_BW01_t37, worst_forecast=P_E_hat
  20250203: objective_diff=+1,211,316.79, top_constraint=C15_ramp_up_BW01_t22, worst_forecast=P_E_hat
  20250204: objective_diff=-1,105,510.22, top_constraint=C22b_en_ub_BW01_t24_f3, worst_forecast=P_E_hat
  20250205: objective_diff=+31,591.95, top_constraint=C22b_en_ub_BW02_t31_f3, worst_forecast=P_E_hat
  20250206: objective_diff=+409,257.38, top_constraint=C11_load_mono_BW01_p4, worst_forecast=P_E_hat
  20250207: objective_diff=+910,575.02, top_constraint=C15_ramp_up_BW01_t25, worst_forecast=P_E_hat
  20250208: objective_diff=+482,902.44, top_constraint=C11_load_mono_BW01_p5, worst_forecast=P_E_hat
  20250209: objective_diff=-229,653.12, top_constraint=C15_ramp_up_BW01_t30, worst_forecast=P_E_hat
  20250210: objective_diff=+410,650.93, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat
  20250211: objective_diff=-303,907.46, top_constraint=C15_ramp_up_BW01_t25, worst_forecast=P_E_hat
  20250212: objective_diff=+525,362.59, top_constraint=C11_load_mono_BW01_p4, worst_forecast=P_E_hat
  20250213: objective_diff=-278,644.72, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat
  20250214: objective_diff=+53,652.77, top_constraint=C22b_en_ub_BW01_t25_f3, worst_forecast=P_E_hat
  20250215: objective_diff=+239,820.54, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat
  20250216: objective_diff=+474,226.38, top_constraint=C11_load_mono_BW01_p2, worst_forecast=P_E_hat
  20250217: objective_diff=+26,317.51, top_constraint=C15_ramp_up_BW01_t37, worst_forecast=P_E_hat
  20250218: objective_diff=+190,522.32, top_constraint=C15_ramp_up_BW01_t36, worst_forecast=P_E_hat
  20250219: objective_diff=+183,553.24, top_constraint=C15_ramp_up_BW01_t34, worst_forecast=P_E_hat
  20250220: objective_diff=+110,041.01, top_constraint=C11_load_mono_BW01_p2, worst_forecast=P_E_hat
  20250221: objective_diff=-180,745.23, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat
  20250222: objective_diff=-190,984.62, top_constraint=C11_load_mono_BW02_p3, worst_forecast=P_E_hat
  20250223: objective_diff=+376,933.33, top_constraint=C15_ramp_up_BW01_t34, worst_forecast=P_E_hat
  20250224: objective_diff=+321,360.97, top_constraint=C11_load_mono_BW01_p2, worst_forecast=P_E_hat
  20250225: objective_diff=-70,366.03, top_constraint=C15_ramp_up_BW01_t37, worst_forecast=P_E_hat
  20250226: objective_diff=-653,057.43, top_constraint=C15_ramp_up_BW01_t34, worst_forecast=P_E_hat
  20250227: objective_diff=+261,399.71, top_constraint=C15_ramp_up_BW01_t27, worst_forecast=P_E_hat
  20250228: objective_diff=+470,642.26, top_constraint=C16_ramp_dn_BW01_t16, worst_forecast=P_E_hat

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[High-Frequency Sensitive Constraints Across Periods] (28 periods)

[Objective Difference Statistics]
  Mean: +180291.70
  Standard deviation: 474466.71
  Max: +1211316.79
  Min: -1105510.22

[Batch Forecast Bias Summary]
  P_E_hat: avg_MAE=18.73, avg_RMSE=26.15, avg_MBE=-4.67, normal_ratio=0.11, heavy_tail_ratio=0.89, worst_grade=INVALID

[Pooled Forecast-vs-Actual Statistical Analysis Across All Periods]

[Forecast Error Statistics]
  P_E_hat: MAE=18.73, bias=-4.67, MAPE=43.7%

[Forecast-vs-Actual Bias Statistical Analysis]
  Features analyzed: 1
  Worst feature by RMSE: P_E_hat (RMSE=27.08)
  Non-normal features: ['P_E_hat']
  Heavy-tail features: ['P_E_hat']
  Unreliable features: ['P_E_hat']
  Showing top 1 of 1 feature bias reports

  [Feature] P_E_hat
    Accuracy: MAE=18.73, RMSE=27.08, MAPE=43.65%, MBE=-4.67, R2=0.982
    Distribution: std=26.68, skew=+0.09, kurtosis=+3.38, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-50.70, P50=-4.37, P95=34.75, heavy_tail=True (extreme_ratio=6.77%)
    Temporal: serial_corr=True, trend=退化 (+22.99)
    Conditional: high_vol_mape=0.00%, calm_mape=43.65%, direction_acc=89.51%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

[Batch Summary Rows]

  Period: 20250201
    objective_pred: 1.54623e+06
    objective_true: 2.40073e+06
    objective_diff: 854502
    objective_diff_pct: 55.26
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p5
    top_sensitivity_score: 0.36
    total_binding_change: 1733
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 24.81
    overall_diagnosis: P_E_hat has the largest systematic bias (-21.40) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p5
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p7
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p5
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250202
    objective_pred: 1.39614e+06
    objective_true: 1.91255e+06
    objective_diff: 516407
    objective_diff_pct: 36.99
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t37
    top_sensitivity_score: 0.36
    total_binding_change: 832
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 16.85
    overall_diagnosis: P_E_hat has the largest systematic bias (-11.82) and is the main trigger of constraint sensitivity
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
    objective_pred: 3.25582e+06
    objective_true: 4.46713e+06
    objective_diff: 1.21132e+06
    objective_diff_pct: 37.2
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t22
    top_sensitivity_score: 0.36
    total_binding_change: 916
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 22.58
    overall_diagnosis: P_E_hat has the largest systematic bias (-19.87) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t22
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t23
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW01_t24
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250204
    objective_pred: 8.96797e+06
    objective_true: 7.86246e+06
    objective_diff: -1.10551e+06
    objective_diff_pct: -12.33
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C22b_en_ub_BW01_t24_f3
    top_sensitivity_score: 0.36
    total_binding_change: 113
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 24.63
    overall_diagnosis: P_E_hat has the largest systematic bias (+17.57) and is the main trigger of constraint sensitivity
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
    objective_pred: 1.39908e+07
    objective_true: 1.40224e+07
    objective_diff: 31592
    objective_diff_pct: 0.23
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C22b_en_ub_BW02_t31_f3
    top_sensitivity_score: 0.36
    total_binding_change: 174
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 28.56
    overall_diagnosis: P_E_hat has the largest systematic bias (-0.50) and is the main trigger of constraint sensitivity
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
    objective_pred: 6.25789e+06
    objective_true: 6.66715e+06
    objective_diff: 409257
    objective_diff_pct: 6.54
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p4
    top_sensitivity_score: 0.36
    total_binding_change: 534
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 27.38
    overall_diagnosis: P_E_hat has the largest systematic bias (-7.29) and is the main trigger of constraint sensitivity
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
    objective_pred: 4.54942e+06
    objective_true: 5.45999e+06
    objective_diff: 910575
    objective_diff_pct: 20.02
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t25
    top_sensitivity_score: 0.36
    total_binding_change: 792
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 28.87
    overall_diagnosis: P_E_hat has the largest systematic bias (-17.57) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t25
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t28
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW01_t29
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250208
    objective_pred: 5.65121e+06
    objective_true: 6.13411e+06
    objective_diff: 482902
    objective_diff_pct: 8.55
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p5
    top_sensitivity_score: 0.36
    total_binding_change: 1260
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 20.51
    overall_diagnosis: P_E_hat has the largest systematic bias (-10.40) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p5
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p7
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p5
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250209
    objective_pred: 1.13712e+06
    objective_true: 907472
    objective_diff: -229653
    objective_diff_pct: -20.2
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t30
    top_sensitivity_score: 0.36
    total_binding_change: 526
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 9.73
    overall_diagnosis: P_E_hat has the largest systematic bias (+4.25) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t30
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t35
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C22b_en_ub_BW01_t10_f3
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250210
    objective_pred: 2.8103e+06
    objective_true: 3.22095e+06
    objective_diff: 410651
    objective_diff_pct: 14.61
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 1374
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 18.07
    overall_diagnosis: P_E_hat has the largest systematic bias (-5.35) and is the main trigger of constraint sensitivity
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
    objective_pred: 3.4537e+06
    objective_true: 3.14979e+06
    objective_diff: -303907
    objective_diff_pct: -8.8
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t25
    top_sensitivity_score: 0.36
    total_binding_change: 470
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 15.87
    overall_diagnosis: P_E_hat has the largest systematic bias (+4.45) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t25
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t30
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW02_t25
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250212
    objective_pred: 3.53113e+06
    objective_true: 4.05649e+06
    objective_diff: 525363
    objective_diff_pct: 14.88
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p4
    top_sensitivity_score: 0.36
    total_binding_change: 1127
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 17.95
    overall_diagnosis: P_E_hat has the largest systematic bias (-7.08) and is the main trigger of constraint sensitivity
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
    objective_pred: 2.76872e+06
    objective_true: 2.49007e+06
    objective_diff: -278645
    objective_diff_pct: -10.06
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 1689
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 17.13
    overall_diagnosis: P_E_hat has the largest systematic bias (+6.32) and is the main trigger of constraint sensitivity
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
    objective_pred: 3.62798e+06
    objective_true: 3.68163e+06
    objective_diff: 53652.8
    objective_diff_pct: 1.48
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C22b_en_ub_BW01_t25_f3
    top_sensitivity_score: 0.36
    total_binding_change: 510
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 15.38
    overall_diagnosis: P_E_hat has the largest systematic bias (-0.79) and is the main trigger of constraint sensitivity
    top1_constraint: C22b_en_ub_BW01_t25_f3
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C22b_en_ub_BW01_t25_f5
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C22b_en_ub_BW01_t25_f7
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250215
    objective_pred: 1.4053e+06
    objective_true: 1.64512e+06
    objective_diff: 239821
    objective_diff_pct: 17.07
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 1356
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 15.7
    overall_diagnosis: P_E_hat has the largest systematic bias (-5.49) and is the main trigger of constraint sensitivity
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
    objective_pred: 844798
    objective_true: 1.31902e+06
    objective_diff: 474226
    objective_diff_pct: 56.13
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p2
    top_sensitivity_score: 0.36
    total_binding_change: 688
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 24.68
    overall_diagnosis: P_E_hat has the largest systematic bias (-19.87) and is the main trigger of constraint sensitivity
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
    objective_pred: 1.69501e+06
    objective_true: 1.72132e+06
    objective_diff: 26317.5
    objective_diff_pct: 1.55
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t37
    top_sensitivity_score: 0.36
    total_binding_change: 793
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 17.91
    overall_diagnosis: P_E_hat has the largest systematic bias (-4.50) and is the main trigger of constraint sensitivity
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
    objective_pred: 1.94573e+06
    objective_true: 2.13625e+06
    objective_diff: 190522
    objective_diff_pct: 9.79
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t36
    top_sensitivity_score: 0.36
    total_binding_change: 786
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 20.76
    overall_diagnosis: P_E_hat has the largest systematic bias (-8.78) and is the main trigger of constraint sensitivity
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
    objective_pred: 1.33343e+06
    objective_true: 1.51698e+06
    objective_diff: 183553
    objective_diff_pct: 13.77
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t34
    top_sensitivity_score: 0.36
    total_binding_change: 1035
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 17.03
    overall_diagnosis: P_E_hat has the largest systematic bias (-8.85) and is the main trigger of constraint sensitivity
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
    objective_pred: 201936
    objective_true: 311978
    objective_diff: 110041
    objective_diff_pct: 54.49
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p2
    top_sensitivity_score: 0.36
    total_binding_change: 970
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 11.28
    overall_diagnosis: P_E_hat has the largest systematic bias (-3.16) and is the main trigger of constraint sensitivity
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
    objective_pred: 936974
    objective_true: 756228
    objective_diff: -180745
    objective_diff_pct: -19.29
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 1141
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 14.17
    overall_diagnosis: P_E_hat has the largest systematic bias (+8.81) and is the main trigger of constraint sensitivity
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
    objective_pred: 836995
    objective_true: 646011
    objective_diff: -190985
    objective_diff_pct: -22.82
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW02_p3
    top_sensitivity_score: 0.36
    total_binding_change: 469
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 9.69
    overall_diagnosis: P_E_hat has the largest systematic bias (+2.30) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW02_p3
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW02_p6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW03_p3
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250223
    objective_pred: 613128
    objective_true: 990061
    objective_diff: 376933
    objective_diff_pct: 61.48
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t34
    top_sensitivity_score: 0.36
    total_binding_change: 1009
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 18
    overall_diagnosis: P_E_hat has the largest systematic bias (-9.65) and is the main trigger of constraint sensitivity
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

  Period: 20250224
    objective_pred: 1.36032e+06
    objective_true: 1.68168e+06
    objective_diff: 321361
    objective_diff_pct: 23.62
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p2
    top_sensitivity_score: 0.36
    total_binding_change: 1298
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 17.8
    overall_diagnosis: P_E_hat has the largest systematic bias (-9.07) and is the main trigger of constraint sensitivity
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
    objective_pred: 1.41395e+06
    objective_true: 1.34358e+06
    objective_diff: -70366
    objective_diff_pct: -4.98
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t37
    top_sensitivity_score: 0.36
    total_binding_change: 864
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 12.7
    overall_diagnosis: P_E_hat has the largest systematic bias (-2.66) and is the main trigger of constraint sensitivity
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

  Period: 20250226
    objective_pred: 2.52575e+06
    objective_true: 1.87269e+06
    objective_diff: -653057
    objective_diff_pct: -25.86
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t34
    top_sensitivity_score: 0.36
    total_binding_change: 947
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 17.99
    overall_diagnosis: P_E_hat has the largest systematic bias (+12.14) and is the main trigger of constraint sensitivity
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
    objective_pred: 3.8186e+06
    objective_true: 4.08e+06
    objective_diff: 261400
    objective_diff_pct: 6.85
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t27
    top_sensitivity_score: 0.36
    total_binding_change: 565
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 17.75
    overall_diagnosis: P_E_hat has the largest systematic bias (-3.65) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t27
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW02_t27
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW03_t27
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250228
    objective_pred: 3.41985e+06
    objective_true: 3.89049e+06
    objective_diff: 470642
    objective_diff_pct: 13.76
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C16_ramp_dn_BW01_t16
    top_sensitivity_score: 0.36
    total_binding_change: 480
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 20.52
    overall_diagnosis: P_E_hat has the largest systematic bias (-8.87) and is the main trigger of constraint sensitivity
    top1_constraint: C16_ramp_dn_BW01_t16
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C22a_en_lb_BW02_t19_f2
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C22a_en_lb_BW02_t19_f4
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

[Detailed Attribution Reports for Top 6 Objective-Impact Periods]

------------------------------------------------------------
Detailed Attribution Report for Period 20250203 (|objective_diff|=1,211,316.79)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 3,255,815.89
  Actual scenario: 4,467,132.68
  Difference: +1,211,316.79 (+37.2%)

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

  [3] C15_ramp_up_BW01_t24
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C15_ramp_up_BW01_t27
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C15_ramp_up_BW02_t22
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
    Maximum change: 515.00, mean change: 464.04
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 515.00, mean change: 42.89
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 515.00, mean change: 46.40
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 0.07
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
    Maximum change: 515.00, mean change: 428.90
    Dominant constraint: unknown (contribution 0.0%)

  Q_off_t:
    Maximum change: 515.00, mean change: 464.04
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 324.00, mean change: 43.03
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 7085.52, mean change: 1151.83
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 0.71
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.05
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 300 of 1565 suggestions

  🟢 [LOW] C15_ramp_up_BW01_t22 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t22 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t24 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22b_en_ub_BW01_t15_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t15_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t15_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t15_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t15_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t15_f7 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22b_en_ub_BW03_t8_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t8_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t8_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t8_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t8_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t8_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t9_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t9_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t9_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t9_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t9_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t9_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t2_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t2_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t2_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t2_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t2_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t2_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t3_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t3_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t3_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t3_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t3_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t3_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t5_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t5_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t5_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t5_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t5_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t5_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t6_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t6_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t6_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t6_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t6_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t6_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t7_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t7_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t7_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t7_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t7_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t7_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t8_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t8_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t8_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t8_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t8_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t8_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t9_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t9_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t9_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t9_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t9_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t9_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t15_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t15_f6 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22c_AS_z_BW02_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t20_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t20_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t20_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t20_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t2_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t2_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t3_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t3_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t5_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t5_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t6_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t6_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t7_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t7_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t8_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t8_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t9_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t9_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t20_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t20_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t20_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t20_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t2_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t2_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t3_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t3_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t5_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t5_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t6_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t6_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t7_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t7_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t8_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t8_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t9_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t9_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t20_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t20_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t20_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t20_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t2_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t2_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t3_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t3_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t5_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t5_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t6_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t6_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t7_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t7_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t8_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t8_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t9_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t9_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t28_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t28_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t28_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t28_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t29_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t29_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t30_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t30_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t28_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t28_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t29_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t29_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t29_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t29_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t28_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t28_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t29_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t29_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t29_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t29_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t28_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t28_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t29_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t29_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t29_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t29_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW01_t15 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW01_t15 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW02_t15 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW02_t15 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW03_t15 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW03_t15 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW04_t15 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW04_t15 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW02_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW02_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW02_t21 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW02_t21 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW03_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW03_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW03_t21 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW03_t21 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW04_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW04_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW04_t21 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW04_t21 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t19_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t19_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t19_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t19_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t19_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t19_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t19_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t19_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t19_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t19_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t20_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t20_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t20_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t20_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t20_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t20_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t20_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t20_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t20_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t20_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t21_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t21_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t21_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t21_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t21_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t21_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t21_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t21_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t21_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t21_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t22_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t22_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t22_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t22_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t22_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t22_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t22_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t22_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t22_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t22_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t19_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t19_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t19_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t19_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t19_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t19_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t19_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t19_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t19_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t19_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t20_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t20_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t20_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t20_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t20_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t20_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t20_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t20_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t20_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t20_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t21_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t21_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t21_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t21_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t21_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t21_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t21_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t21_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t21_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t21_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t22_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t22_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t22_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t22_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t22_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t22_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t22_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t22_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t22_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t22_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t19_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t19_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t19_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t19_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t19_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t19_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t19_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t19_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t19_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t19_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t20_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t20_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t20_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t20_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t20_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t20_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t20_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t20_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t20_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t20_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t21_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t21_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t21_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t21_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t21_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t21_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t21_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t21_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t21_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t21_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t22_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t22_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t22_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t22_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t22_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t22_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t22_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t22_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t22_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t22_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t19_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t19_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t19_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t19_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t19_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t19_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t19_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t19_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t19_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t19_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t20_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t20_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t20_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t20_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t20_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t20_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t20_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t20_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t20_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t20_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t21_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t21_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t21_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t21_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t21_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t21_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t21_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t21_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t21_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t21_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t22_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t22_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t22_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t22_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t22_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t22_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t22_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t22_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t22_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t22_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW01_t25_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW01_t25_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW01_t25_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW01_t25_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW01_t25_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW01_t25_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW02_t25_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW02_t25_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW02_t25_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW02_t25_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW02_t25_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW02_t25_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW03_t25_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW03_t25_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW03_t25_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW03_t25_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW03_t25_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW03_t25_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW04_t25_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW04_t25_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW04_t25_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW04_t25_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW04_t25_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW04_t25_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C4a_self_lb_BW02_t0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4a_self_lb_BW02_t0 moderately to leave buffer against forecast error

  🟢 [LOW] C4a_self_lb_BW02_t1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4a_self_lb_BW02_t1 moderately to leave buffer against forecast error

  🟢 [LOW] C4a_self_lb_BW02_t10 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4a_self_lb_BW02_t10 moderately to leave buffer against forecast error

  🟢 [LOW] C4a_self_lb_BW02_t11 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4a_self_lb_BW02_t11 moderately to leave buffer against forecast error

  🟢 [LOW] C4a_self_lb_BW02_t12 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4a_self_lb_BW02_t12 moderately to leave buffer against forecast error

  🟢 [LOW] C4a_self_lb_BW02_t13 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4a_self_lb_BW02_t13 moderately to leave buffer against forecast error

  🟢 [LOW] C4a_self_lb_BW02_t14 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4a_self_lb_BW02_t14 moderately to leave buffer against forecast error

  🟢 [LOW] C4a_self_lb_BW02_t15 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4a_self_lb_BW02_t15 moderately to leave buffer against forecast error

  🟢 [LOW] C4a_self_lb_BW02_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4a_self_lb_BW02_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C4a_self_lb_BW02_t17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4a_self_lb_BW02_t17 moderately to leave buffer against forecast error

  🟢 [LOW] C4a_self_lb_BW02_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4a_self_lb_BW02_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C4a_self_lb_BW02_t2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4a_self_lb_BW02_t2 moderately to leave buffer against forecast error

  🟢 [LOW] C4a_self_lb_BW02_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4a_self_lb_BW02_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C4a_self_lb_BW02_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4a_self_lb_BW02_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C4a_self_lb_BW02_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4a_self_lb_BW02_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C4a_self_lb_BW02_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4a_self_lb_BW02_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C4a_self_lb_BW02_t26 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4a_self_lb_BW02_t26 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-19.87) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250204 (|objective_diff|=1,105,510.22)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 8,967,973.41
  Actual scenario: 7,862,463.19
  Difference: -1,105,510.22 (-12.3%)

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

  [4] C22b_en_ub_BW02_t25_f3
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C22b_en_ub_BW02_t25_f5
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
    Maximum change: 165.00, mean change: 8.08
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 165.00, mean change: 0.81
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 0.02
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
    Maximum change: 165.00, mean change: 8.08
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 165.00, mean change: 8.08
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 4547.93, mean change: 242.33
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 0.15
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.01
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 227 of 227 suggestions

  🟢 [LOW] C22b_en_ub_BW01_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t25_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t25_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t25_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t25_f7 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22c_AS_z_BW02_t24_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t24_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t24_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t24_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t24_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t24_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW01_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW01_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW01_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW01_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW01_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW01_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW02_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW02_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW02_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW02_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW03_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW03_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW03_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW03_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW04_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW04_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW04_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW04_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C3b_off_accept_BW01_t24_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3b_off_accept_BW01_t24_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3b_off_accept_BW02_t25_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3b_off_accept_BW02_t25_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3b_off_accept_BW03_t25_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3b_off_accept_BW03_t25_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3b_off_accept_BW04_t25_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3b_off_accept_BW04_t25_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3b_off_assign_BW01_t24_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3b_off_assign_BW01_t24_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3b_off_assign_BW02_t25_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3b_off_assign_BW02_t25_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3b_off_assign_BW03_t25_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3b_off_assign_BW03_t25_p0 moderately to leave buffer against forecast error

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

  🟢 [LOW] C4b_self_ub_BW02_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4b_self_ub_BW02_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C4b_self_ub_BW03_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4b_self_ub_BW03_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C4b_self_ub_BW04_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4b_self_ub_BW04_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C6b_QE_ub_BW01_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C6b_QE_ub_BW01_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C6b_QE_ub_BW02_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C6b_QE_ub_BW02_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C6b_QE_ub_BW03_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C6b_QE_ub_BW03_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C6b_QE_ub_BW04_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C6b_QE_ub_BW04_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C7_load_ub_BW01_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C7_load_ub_BW01_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C7_load_ub_BW02_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C7_load_ub_BW02_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C7_load_ub_BW03_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C7_load_ub_BW03_t25 moderately to leave buffer against forecast error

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

  🟢 [LOW] C16_ramp_dn_BW04_t20 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C16_ramp_dn_BW04_t20 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C23_raise_ramp_BW01_t19_f4 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C23_raise_ramp_BW01_t19_f4 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C23_raise_ramp_BW01_t23_f4 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C23_raise_ramp_BW01_t23_f4 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C23_raise_ramp_BW01_t24_f4 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C23_raise_ramp_BW01_t24_f4 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C23_raise_ramp_BW01_t24_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C23_raise_ramp_BW01_t24_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C23_raise_ramp_BW02_t19_f4 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C23_raise_ramp_BW02_t19_f4 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C23_raise_ramp_BW02_t24_f4 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C23_raise_ramp_BW02_t24_f4 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C23_raise_ramp_BW02_t25_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C23_raise_ramp_BW02_t25_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C23_raise_ramp_BW03_t19_f4 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C23_raise_ramp_BW03_t19_f4 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C23_raise_ramp_BW03_t24_f4 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C23_raise_ramp_BW03_t24_f4 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C23_raise_ramp_BW03_t25_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C23_raise_ramp_BW03_t25_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C23_raise_ramp_BW04_t19_f4 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C23_raise_ramp_BW04_t19_f4 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C23_raise_ramp_BW04_t24_f4 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C23_raise_ramp_BW04_t24_f4 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C23_raise_ramp_BW04_t25_f6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C23_raise_ramp_BW04_t25_f6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C23_raise_ramp_BW01_t19_f2 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C23_raise_ramp_BW01_t19_f2 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C23_raise_ramp_BW01_t23_f2 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C23_raise_ramp_BW01_t23_f2 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C23_raise_ramp_BW01_t24_f2 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C23_raise_ramp_BW01_t24_f2 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C23_raise_ramp_BW02_t19_f2 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C23_raise_ramp_BW02_t19_f2 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C23_raise_ramp_BW02_t24_f2 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C23_raise_ramp_BW02_t24_f2 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C23_raise_ramp_BW03_t19_f2 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C23_raise_ramp_BW03_t19_f2 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C23_raise_ramp_BW03_t24_f2 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C23_raise_ramp_BW03_t24_f2 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C23_raise_ramp_BW04_t19_f2 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C23_raise_ramp_BW04_t19_f2 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C23_raise_ramp_BW04_t24_f2 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C23_raise_ramp_BW04_t24_f2 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW01_t21_p7 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW01_t21_p7 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW01_t21_p8 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW01_t21_p8 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW01_t21_p9 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW01_t21_p9 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW02_t21_p7 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW02_t21_p7 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW02_t21_p8 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW02_t21_p8 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW02_t21_p9 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW02_t21_p9 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW03_t21_p7 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW03_t21_p7 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW03_t21_p8 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW03_t21_p8 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW03_t21_p9 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW03_t21_p9 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW04_t21_p7 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW04_t21_p7 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW04_t21_p8 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW04_t21_p8 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW04_t21_p9 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW04_t21_p9 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C15_ramp_up_BW01_t21 (sensitivity=0.300)

  🟢 [LOW] C15_ramp_up_BW02_t24 (sensitivity=0.300)

  🟢 [LOW] C15_ramp_up_BW03_t24 (sensitivity=0.300)

  🟢 [LOW] C15_ramp_up_BW04_t24 (sensitivity=0.300)

  🟢 [LOW] C16_ramp_dn_BW01_t22 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW01_t19_f3 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW01_t19_f5 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW01_t19_f6 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW01_t19_f7 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW01_t21_f2 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW01_t21_f3 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW01_t21_f4 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW01_t21_f5 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW01_t21_f6 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW01_t21_f7 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW01_t23_f3 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW01_t23_f5 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW01_t23_f6 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW01_t23_f7 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW02_t19_f3 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW02_t19_f5 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW02_t19_f6 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW02_t19_f7 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW02_t21_f2 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW02_t21_f3 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW02_t21_f4 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW02_t21_f5 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW02_t21_f6 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW02_t21_f7 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW02_t24_f3 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW02_t24_f5 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW02_t24_f6 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW02_t24_f7 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW03_t19_f3 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW03_t19_f5 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW03_t19_f6 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW03_t19_f7 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW03_t21_f2 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW03_t21_f3 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW03_t21_f4 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW03_t21_f5 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW03_t21_f6 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW03_t21_f7 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW03_t24_f3 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW03_t24_f5 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW03_t24_f6 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW03_t24_f7 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW04_t19_f3 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW04_t19_f5 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW04_t19_f6 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW04_t19_f7 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW04_t24_f3 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW04_t24_f5 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW04_t24_f6 (sensitivity=0.300)

  🟢 [LOW] C22b_en_ub_BW04_t24_f7 (sensitivity=0.300)

  🟢 [LOW] C24_raise_coopt_BW01_t21 (sensitivity=0.300)

  🟢 [LOW] C24_raise_coopt_BW02_t21 (sensitivity=0.300)

  🟢 [LOW] C24_raise_coopt_BW03_t21 (sensitivity=0.300)

  🟢 [LOW] C24_raise_coopt_BW04_t21 (sensitivity=0.300)

  🟢 [LOW] C3b_off_accept_BW01_t19_p0 (sensitivity=0.300)

  🟢 [LOW] C3b_off_accept_BW01_t21_p0 (sensitivity=0.300)

  🟢 [LOW] C3b_off_accept_BW01_t23_p0 (sensitivity=0.300)

  🟢 [LOW] C3b_off_accept_BW02_t19_p0 (sensitivity=0.300)

  🟢 [LOW] C3b_off_accept_BW02_t21_p0 (sensitivity=0.300)

  🟢 [LOW] C3b_off_accept_BW02_t24_p0 (sensitivity=0.300)

  🟢 [LOW] C3b_off_accept_BW03_t19_p0 (sensitivity=0.300)

  🟢 [LOW] C3b_off_accept_BW03_t21_p0 (sensitivity=0.300)

  🟢 [LOW] C3b_off_accept_BW03_t24_p0 (sensitivity=0.300)

  🟢 [LOW] C3b_off_accept_BW04_t19_p0 (sensitivity=0.300)

  🟢 [LOW] C3b_off_accept_BW04_t24_p0 (sensitivity=0.300)

  🟢 [LOW] C3b_off_assign_BW01_t19_p0 (sensitivity=0.300)

  🟢 [LOW] C3b_off_assign_BW01_t21_p0 (sensitivity=0.300)

  🟢 [LOW] C3b_off_assign_BW01_t23_p0 (sensitivity=0.300)

  🟢 [LOW] C3b_off_assign_BW02_t19_p0 (sensitivity=0.300)

  🟢 [LOW] C3b_off_assign_BW02_t21_p0 (sensitivity=0.300)

  🟢 [LOW] C3b_off_assign_BW02_t24_p0 (sensitivity=0.300)

  🟢 [LOW] C3b_off_assign_BW03_t19_p0 (sensitivity=0.300)

  🟢 [LOW] C3b_off_assign_BW03_t21_p0 (sensitivity=0.300)

  🟢 [LOW] C3b_off_assign_BW03_t24_p0 (sensitivity=0.300)

  🟢 [LOW] C3b_off_assign_BW04_t19_p0 (sensitivity=0.300)

  🟢 [LOW] C3b_off_assign_BW04_t24_p0 (sensitivity=0.300)

  🟢 [LOW] C4b_self_ub_BW01_t19 (sensitivity=0.300)

  🟢 [LOW] C4b_self_ub_BW01_t21 (sensitivity=0.300)

  🟢 [LOW] C4b_self_ub_BW01_t23 (sensitivity=0.300)

  🟢 [LOW] C4b_self_ub_BW02_t19 (sensitivity=0.300)

  🟢 [LOW] C4b_self_ub_BW02_t21 (sensitivity=0.300)

  🟢 [LOW] C4b_self_ub_BW02_t24 (sensitivity=0.300)

  🟢 [LOW] C4b_self_ub_BW03_t19 (sensitivity=0.300)

  🟢 [LOW] C4b_self_ub_BW03_t21 (sensitivity=0.300)

  🟢 [LOW] C4b_self_ub_BW03_t24 (sensitivity=0.300)

  🟢 [LOW] C4b_self_ub_BW04_t19 (sensitivity=0.300)

  🟢 [LOW] C4b_self_ub_BW04_t24 (sensitivity=0.300)

  🟢 [LOW] C6b_QE_ub_BW01_t19 (sensitivity=0.300)

  🟢 [LOW] C6b_QE_ub_BW01_t21 (sensitivity=0.300)

  🟢 [LOW] C6b_QE_ub_BW01_t23 (sensitivity=0.300)

  🟢 [LOW] C6b_QE_ub_BW02_t19 (sensitivity=0.300)

  🟢 [LOW] C6b_QE_ub_BW02_t21 (sensitivity=0.300)

  🟢 [LOW] C6b_QE_ub_BW02_t24 (sensitivity=0.300)

  🟢 [LOW] C6b_QE_ub_BW03_t19 (sensitivity=0.300)

  🟢 [LOW] C6b_QE_ub_BW03_t21 (sensitivity=0.300)

  🟢 [LOW] C6b_QE_ub_BW03_t24 (sensitivity=0.300)

  🟢 [LOW] C6b_QE_ub_BW04_t19 (sensitivity=0.300)

  🟢 [LOW] C6b_QE_ub_BW04_t24 (sensitivity=0.300)

  🟢 [LOW] C7_load_ub_BW01_t19 (sensitivity=0.300)

  🟢 [LOW] C7_load_ub_BW01_t21 (sensitivity=0.300)

  🟢 [LOW] C7_load_ub_BW01_t23 (sensitivity=0.300)

  🟢 [LOW] C7_load_ub_BW02_t19 (sensitivity=0.300)

  🟢 [LOW] C7_load_ub_BW02_t21 (sensitivity=0.300)

  🟢 [LOW] C7_load_ub_BW02_t24 (sensitivity=0.300)

  🟢 [LOW] C7_load_ub_BW03_t19 (sensitivity=0.300)

  🟢 [LOW] C7_load_ub_BW03_t21 (sensitivity=0.300)

  🟢 [LOW] C7_load_ub_BW03_t24 (sensitivity=0.300)

  🟢 [LOW] C7_load_ub_BW04_t19 (sensitivity=0.300)

  🟢 [LOW] C7_load_ub_BW04_t24 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (+17.57) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250207 (|objective_diff|=910,575.02)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 4,549,415.47
  Actual scenario: 5,459,990.49
  Difference: +910,575.02 (+20.0%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C15_ramp_up_BW01_t25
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

  [3] C15_ramp_up_BW01_t29
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C15_ramp_up_BW02_t25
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
    Maximum change: 1.00, mean change: 0.04
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 476.00, mean change: 75.15
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 476.00, mean change: 7.52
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
    Maximum change: 476.00, mean change: 75.15
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 476.00, mean change: 75.15
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 11458.13, mean change: 1890.35
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 0.90
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.11
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 300 of 1563 suggestions

  🟢 [LOW] C15_ramp_up_BW01_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t28 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t28 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t29 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t29 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t28 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t28 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t29 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t29 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t28 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t28 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t29 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t29 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t28 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t28 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t29 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t29 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t17 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t17 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t19 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22b_en_ub_BW04_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t15_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t15_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t1_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t1_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t1_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t1_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t1_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t1_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t29_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t29_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t29_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t29_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t29_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t29_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t2_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t2_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t2_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t2_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t2_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t2_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t31_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t31_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t31_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t31_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t31_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t31_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t32_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t32_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t32_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t32_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t32_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t32_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t33_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t33_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t33_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t33_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t33_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t33_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t34_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t34_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t34_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t34_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t34_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t34_f6 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22c_AS_z_BW02_t20_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t20_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t20_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t20_f7 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22c_AS_z_BW03_t20_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t20_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t20_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t20_f7 moderately to leave buffer against forecast error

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

  🟢 [LOW] C23_raise_ramp_BW01_t16_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t16_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t18_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t18_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t18_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t18_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t28_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t28_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t28_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t28_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t30_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t30_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t28_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t28_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t28_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t28_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t30_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t30_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t28_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t28_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t28_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t28_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t30_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t30_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t28_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t28_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t28_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t28_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t30_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t30_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW02_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW02_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW02_t21 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW02_t21 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW02_t22 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW02_t22 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW02_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW02_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW02_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW02_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW03_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW03_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW03_t21 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW03_t21 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW03_t22 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW03_t22 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW03_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW03_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW03_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW03_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW04_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW04_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW04_t21 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW04_t21 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW04_t22 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW04_t22 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW04_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW04_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW04_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW04_t24 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-17.57) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250201 (|objective_diff|=854,502.44)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 1,546,230.70
  Actual scenario: 2,400,733.14
  Difference: +854,502.44 (+55.3%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C11_load_mono_BW01_p5
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C11_load_mono_BW01_p7
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C11_load_mono_BW02_p5
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C11_load_mono_BW02_p7
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C11_load_mono_BW03_p5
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
    Maximum change: 1.00, mean change: 0.17
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 458.00, mean change: 108.09
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 458.00, mean change: 10.81
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 0.18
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
    Maximum change: 458.00, mean change: 108.09
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 458.00, mean change: 108.09
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 10908.29, mean change: 2599.04
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 1.82
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.13
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 300 of 2896 suggestions

  🟢 [LOW] C11_load_mono_BW01_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW01_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW01_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW01_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW02_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW02_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW02_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW02_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW03_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW03_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW03_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW03_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW04_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW04_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW04_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW04_p7 moderately to leave buffer against forecast error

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

  🟢 [LOW] C16_ramp_dn_BW01_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t15 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t15 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t3 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t15 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t15 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t3 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t15 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t15 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t3 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22a_en_lb_BW03_t33_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t33_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t33_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t33_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t21_f6 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22a_en_lb_BW04_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t30_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t31_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t31_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t31_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t31_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t31_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t31_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t32_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t32_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t32_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t32_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t32_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t32_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t33_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t33_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t33_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t33_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t33_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t33_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t2_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t2_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t2_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t2_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t2_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t2_f7 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22c_AS_z_BW01_t2_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t2_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t30_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t30_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t30_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t30_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t30_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t30_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t31_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t31_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t31_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t31_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t31_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t31_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t32_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t32_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t32_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t32_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t32_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t32_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t33_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t33_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t33_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t33_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t33_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t33_f7 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22c_AS_z_BW02_t2_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t2_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t2_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t2_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t30_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t30_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t30_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t30_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t30_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t30_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t31_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t31_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t31_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t31_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t31_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t31_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t32_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t32_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t32_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t32_f5 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22c_AS_z_BW02_t8_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t8_f2 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22c_AS_z_BW03_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t27_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t27_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t27_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t27_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t28_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t28_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t28_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t28_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t28_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t28_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t29_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t29_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t29_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t29_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t29_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t29_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t2_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t2_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t2_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t2_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t30_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t30_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t30_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t30_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t30_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t30_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t31_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t31_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t31_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t31_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t31_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t31_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t32_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t32_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t32_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t32_f5 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22c_AS_z_BW03_t8_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t8_f2 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22c_AS_z_BW04_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t28_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t28_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t28_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t28_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t28_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t28_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t29_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t29_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t29_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t29_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t29_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t29_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t2_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t2_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t2_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t2_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t30_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t30_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t30_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t30_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t30_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t30_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t31_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t31_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t31_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t31_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t31_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t31_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t32_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t32_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t32_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t32_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t32_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t32_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t33_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t33_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t33_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t33_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t33_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t33_f7 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-21.40) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250226 (|objective_diff|=653,057.43)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 2,525,751.52
  Actual scenario: 1,872,694.09
  Difference: -653,057.43 (-25.9%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C15_ramp_up_BW01_t34
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C15_ramp_up_BW01_t35
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C15_ramp_up_BW02_t34
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C15_ramp_up_BW03_t34
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C15_ramp_up_BW04_t34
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
    Maximum change: 1.00, mean change: 0.06
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 240.00, mean change: 27.02
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 240.00, mean change: 2.70
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 0.95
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
    Maximum change: 240.00, mean change: 27.02
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 240.00, mean change: 27.02
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 6486.54, mean change: 699.41
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 0.59
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.12
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 300 of 1247 suggestions

  🟢 [LOW] C15_ramp_up_BW01_t34 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t34 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t34 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t34 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t34 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t34 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t34 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t34 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t30_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t30_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t30_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t30_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t30_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t30_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t30_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t30_f7 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22b_en_ub_BW01_t13_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t13_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t13_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t13_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t13_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t13_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t4_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t4_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t4_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t4_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t4_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t4_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t5_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t5_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t5_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t5_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t5_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t5_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t9_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t9_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t9_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t9_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t9_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t9_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t13_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t13_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t13_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t13_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t13_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t13_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t3_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t3_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t3_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t3_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t3_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t3_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t4_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t4_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t4_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t4_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t4_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t4_f7 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22b_en_ub_BW03_t13_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t13_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t13_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t13_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t13_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t13_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t13_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t13_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t13_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t13_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t13_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t13_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t3_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t3_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t3_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t3_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t3_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t3_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t3_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t3_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t3_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t3_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t3_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t3_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t4_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t4_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t4_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t4_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t4_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t4_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t4_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t4_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t4_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t4_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t4_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t4_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t5_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t5_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t5_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t5_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t5_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t5_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t5_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t5_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t5_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t5_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t5_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t5_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t6_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t6_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t6_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t6_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t6_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t6_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t6_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t6_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t6_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t6_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t6_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t6_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t7_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t7_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t7_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t7_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t7_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t7_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t7_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t7_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t7_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t7_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t7_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t7_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t8_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t8_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t8_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t8_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t8_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t8_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t8_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t8_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t8_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t8_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t8_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t8_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t13_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t13_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t13_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t13_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t13_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t13_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t13_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t13_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t13_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t13_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t13_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t13_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t3_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t3_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t3_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t3_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t3_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t3_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t3_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t3_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t3_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t3_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t3_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t3_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t4_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t4_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t4_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t4_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t4_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t4_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t4_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t4_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t4_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t4_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t4_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t4_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t5_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t5_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t5_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t5_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t5_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t5_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t5_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t5_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t5_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t5_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t5_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t5_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t6_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t6_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t6_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t6_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t6_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t6_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t6_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t6_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t6_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t6_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t6_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t6_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t7_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t7_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t7_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t7_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t7_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t7_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t7_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t7_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t7_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t7_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t7_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t7_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t8_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t8_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t8_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t8_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t8_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t8_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t8_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t8_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t8_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t8_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t8_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t8_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t0_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t0_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t0_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t0_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t0_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t0_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t10_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t10_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t10_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t10_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t10_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t10_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t11_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t11_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t11_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t11_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t11_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t11_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t12_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t12_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t12_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t12_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t12_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t12_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t13_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t13_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t13_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t13_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t13_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t13_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t14_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t14_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t14_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t14_f4 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22c_AS_z_BW01_t1_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t1_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t1_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t1_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t1_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t1_f6 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22c_AS_z_BW01_t2_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t2_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t2_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t2_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t2_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t2_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t30_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t30_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t30_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t30_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t30_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t30_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t36_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t36_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t36_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t36_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t36_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t36_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t37_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t37_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t37_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t37_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t37_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t37_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t38_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t38_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t38_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t38_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t38_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t38_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t39_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t39_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t39_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t39_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t39_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t39_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t3_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t3_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t3_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t3_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t3_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t3_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t40_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t40_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t40_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t40_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t40_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t40_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t41_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t41_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t41_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t41_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t41_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t41_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t42_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t42_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t42_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t42_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t42_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t42_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t43_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t43_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t43_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t43_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t43_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t43_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t44_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t44_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t44_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t44_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t44_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t44_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t45_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t45_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t45_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t45_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t45_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t45_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t46_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t46_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t46_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t46_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t46_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t46_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t47_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t47_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t47_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t47_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t47_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t47_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t4_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t4_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t4_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t4_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t4_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t4_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t5_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t5_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t5_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t5_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t5_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t5_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t6_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t6_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t6_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t6_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t6_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t6_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t7_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t7_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t7_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t7_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t7_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t7_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t8_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t8_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t8_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t8_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t8_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t8_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t9_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t9_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t9_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t9_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t9_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t9_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t0_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t0_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t0_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t0_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t0_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t0_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t10_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t10_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t10_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t10_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t10_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t10_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t11_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t11_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t11_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t11_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t11_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t11_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t12_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t12_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t12_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t12_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t12_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t12_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t13_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t13_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t13_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t13_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t13_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t13_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t14_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t14_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t18_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t18_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t18_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t18_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t19_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t19_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t19_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t19_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t1_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t1_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t1_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t1_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t1_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t1_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t20_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t20_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t21_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t21_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t22_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t22_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t22_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t22_f7 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22c_AS_z_BW02_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t27_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t27_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t27_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t27_f5 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (+12.14) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250212 (|objective_diff|=525,362.59)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 3,531,129.59
  Actual scenario: 4,056,492.18
  Difference: +525,362.59 (+14.9%)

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
    Maximum change: 1.00, mean change: 0.11
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 331.00, mean change: 59.27
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 331.00, mean change: 5.93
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
    Maximum change: 331.00, mean change: 59.27
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 331.00, mean change: 59.27
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 7092.07, mean change: 1384.66
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 0.87
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.06
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 300 of 1749 suggestions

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

  🟢 [LOW] C11b_load_zero_BW01_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11b_load_zero_BW01_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C11b_load_zero_BW02_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11b_load_zero_BW02_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C11b_load_zero_BW03_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11b_load_zero_BW03_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C11b_load_zero_BW04_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11b_load_zero_BW04_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C13_load_floor_BW01_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_load_floor_BW01_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_load_floor_BW02_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_load_floor_BW02_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_load_floor_BW03_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_load_floor_BW03_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C13_load_floor_BW04_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_load_floor_BW04_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t21 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t21 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t21 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t21 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t21 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t21 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t21 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t21 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22b_en_ub_BW01_t14_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t14_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t14_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t14_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t14_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t14_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t14_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t14_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t14_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t14_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t14_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t14_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t14_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t14_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t14_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t14_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t14_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t14_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t14_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t14_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t14_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t14_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t14_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t14_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t14_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t14_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t14_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t14_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t14_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t14_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t15_f4 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22c_AS_z_BW02_t14_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t14_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t14_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t14_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t14_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t14_f6 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22c_AS_z_BW03_t14_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t14_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t14_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t14_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t14_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t14_f6 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22c_AS_z_BW04_t14_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t14_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t14_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t14_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t14_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t14_f6 moderately to leave buffer against forecast error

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

  🟢 [LOW] C23_lower_ramp_BW01_t17_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW01_t17_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW01_t17_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW01_t17_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW01_t17_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW01_t17_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW01_t18_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW01_t18_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW01_t18_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW01_t18_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW01_t18_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW01_t18_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW01_t19_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW01_t19_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW01_t19_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW01_t19_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW01_t19_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW01_t19_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW01_t20_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW01_t20_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW01_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW01_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW01_t20_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW01_t20_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW02_t17_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW02_t17_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW02_t18_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW02_t18_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW02_t18_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW02_t18_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW02_t18_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW02_t18_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW02_t19_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW02_t19_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW02_t19_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW02_t19_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW02_t19_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW02_t19_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW02_t20_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW02_t20_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW02_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW02_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW02_t20_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW02_t20_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW03_t17_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW03_t17_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW03_t18_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW03_t18_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW03_t18_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW03_t18_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW03_t18_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW03_t18_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW03_t19_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW03_t19_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW03_t19_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW03_t19_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW03_t19_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW03_t19_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW03_t20_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW03_t20_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW03_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW03_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW03_t20_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW03_t20_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW04_t17_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW04_t17_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW04_t18_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW04_t18_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW04_t18_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW04_t18_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW04_t18_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW04_t18_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW04_t19_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW04_t19_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW04_t19_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW04_t19_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW04_t19_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW04_t19_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW04_t20_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW04_t20_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW04_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW04_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW04_t20_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW04_t20_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t31_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t31_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t31_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t31_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t32_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t32_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t32_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t32_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t33_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t33_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t34_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t34_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t31_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t31_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t31_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t31_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t32_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t32_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t32_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t32_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t33_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t33_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t34_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t34_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t31_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t31_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t31_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t31_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t32_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t32_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t32_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t32_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t33_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t33_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t34_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t34_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t31_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t31_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t31_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t31_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t32_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t32_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t32_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t32_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t33_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t33_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t34_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t34_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW01_t14 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW01_t14 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW01_t15 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW01_t15 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW02_t14 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW02_t14 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW03_t14 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW03_t14 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW04_t14 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW04_t14 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW02_t21 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW02_t21 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW02_t22 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW02_t22 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW02_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW02_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW03_t21 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW03_t21 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW03_t22 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW03_t22 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW03_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW03_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW04_t21 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW04_t21 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW04_t22 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW04_t22 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW04_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW04_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t21_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t21_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t21_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t21_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t21_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t21_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t21_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t21_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t22_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t22_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t22_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t22_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t22_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t22_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t22_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t22_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t23_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t23_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t23_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t23_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t23_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t23_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t23_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t23_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t21_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t21_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t21_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t21_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t21_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t21_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t21_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t21_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t22_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t22_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t22_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t22_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t22_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t22_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t22_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t22_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t23_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t23_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t23_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t23_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t23_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t23_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t23_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t23_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t21_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t21_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t21_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t21_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t21_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t21_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t21_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t21_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t22_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t22_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t22_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t22_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t22_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t22_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t22_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t22_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t23_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t23_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t23_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t23_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t23_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t23_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t23_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t23_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t21_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t21_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t21_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t21_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t21_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t21_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t21_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t21_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t22_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t22_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t22_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t22_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t22_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t22_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t22_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t22_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t23_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t23_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t23_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t23_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t23_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t23_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t23_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t23_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t0_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t0_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t10_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t10_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t11_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t11_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t12_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t12_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t13_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t13_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t14_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t14_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t15_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t15_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t16_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t16_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t17_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t17_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t18_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t18_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t19_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t19_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t1_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t1_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t20_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t20_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t21_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t21_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t22_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t22_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t23_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t23_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t24_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t24_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t25_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t25_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t26_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t26_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t27_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t27_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t28_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t28_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t29_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t29_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t2_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t2_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t30_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t30_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t31_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t31_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t32_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t32_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t33_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t33_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t34_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t34_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t35_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t35_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t36_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t36_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t37_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t37_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t38_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t38_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t39_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t39_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t3_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t3_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t40_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t40_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t41_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t41_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t42_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t42_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t43_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t43_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t44_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t44_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t45_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t45_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t46_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t46_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t47_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t47_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t4_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t4_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t5_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t5_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t6_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t6_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t7_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t7_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t8_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t8_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW01_t9_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW01_t9_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW02_t0_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW02_t0_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW02_t10_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW02_t10_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_assign_BW02_t11_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_assign_BW02_t11_p5 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-7.08) and is the main trigger of constraint sensitivity

[Top 300 Constraint Attribution Report Across Remaining Periods]
  Aggregated from 22 remaining periods; showing top 300 of 65252 constraints by average sensitivity.

  [1] C11_load_mono_BW02_p6
    Average sensitivity: 0.245 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.455, slack_max_ratio=1483866.719, slack_mean_ratio=1483866.719
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [2] C11_load_mono_BW03_p6
    Average sensitivity: 0.245 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.455, slack_max_ratio=1483866.719, slack_mean_ratio=1483866.719
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [3] C11_load_mono_BW04_p6
    Average sensitivity: 0.245 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.455, slack_max_ratio=1483866.719, slack_mean_ratio=1483866.719
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [4] C11_load_mono_BW01_p6
    Average sensitivity: 0.233 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=691876.907, slack_mean_ratio=691876.907
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [5] C13_load_floor_BW01_p7
    Average sensitivity: 0.223 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.182, slack_max_ratio=252145.474, slack_mean_ratio=252145.474
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [6] C13_load_floor_BW02_p7
    Average sensitivity: 0.221 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.182, slack_max_ratio=263928.557, slack_mean_ratio=263928.557
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [7] C13_load_floor_BW03_p7
    Average sensitivity: 0.221 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.182, slack_max_ratio=263928.557, slack_mean_ratio=263928.557
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [8] C13_load_floor_BW04_p7
    Average sensitivity: 0.221 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.182, slack_max_ratio=263928.557, slack_mean_ratio=263928.557
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [9] C3d_off_price_clear_BW01_t21_p6
    Average sensitivity: 0.213 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.815, slack_mean_ratio=0.815
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [10] C3d_off_price_clear_BW01_t21_p7
    Average sensitivity: 0.213 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.815, slack_mean_ratio=0.815
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [11] C3d_off_price_clear_BW01_t21_p8
    Average sensitivity: 0.213 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.815, slack_mean_ratio=0.815
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [12] C3d_off_price_clear_BW01_t21_p9
    Average sensitivity: 0.213 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.815, slack_mean_ratio=0.815
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [13] C3d_off_price_clear_BW02_t21_p6
    Average sensitivity: 0.213 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.815, slack_mean_ratio=0.815
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [14] C3d_off_price_clear_BW02_t21_p7
    Average sensitivity: 0.213 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.815, slack_mean_ratio=0.815
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [15] C3d_off_price_clear_BW02_t21_p8
    Average sensitivity: 0.213 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.815, slack_mean_ratio=0.815
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [16] C3d_off_price_clear_BW02_t21_p9
    Average sensitivity: 0.213 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.815, slack_mean_ratio=0.815
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [17] C3d_off_price_clear_BW03_t21_p6
    Average sensitivity: 0.213 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.815, slack_mean_ratio=0.815
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [18] C3d_off_price_clear_BW03_t21_p7
    Average sensitivity: 0.213 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.815, slack_mean_ratio=0.815
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [19] C3d_off_price_clear_BW03_t21_p8
    Average sensitivity: 0.213 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.815, slack_mean_ratio=0.815
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [20] C3d_off_price_clear_BW03_t21_p9
    Average sensitivity: 0.213 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.815, slack_mean_ratio=0.815
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [21] C3d_off_price_clear_BW04_t21_p6
    Average sensitivity: 0.213 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.815, slack_mean_ratio=0.815
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [22] C3d_off_price_clear_BW04_t21_p7
    Average sensitivity: 0.213 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.815, slack_mean_ratio=0.815
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [23] C3d_off_price_clear_BW04_t21_p8
    Average sensitivity: 0.213 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.815, slack_mean_ratio=0.815
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [24] C3d_off_price_clear_BW04_t21_p9
    Average sensitivity: 0.213 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.815, slack_mean_ratio=0.815
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [25] C3d_off_price_clear_BW01_t23_p6
    Average sensitivity: 0.212 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=596666.124, slack_mean_ratio=596666.124
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [26] C3d_off_price_clear_BW01_t23_p7
    Average sensitivity: 0.212 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=596666.124, slack_mean_ratio=596666.124
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [27] C3d_off_price_clear_BW01_t23_p8
    Average sensitivity: 0.212 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=596666.124, slack_mean_ratio=596666.124
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [28] C3d_off_price_clear_BW01_t23_p9
    Average sensitivity: 0.212 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=596666.124, slack_mean_ratio=596666.124
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [29] C3d_off_price_clear_BW02_t23_p6
    Average sensitivity: 0.212 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=596666.124, slack_mean_ratio=596666.124
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [30] C3d_off_price_clear_BW02_t23_p7
    Average sensitivity: 0.212 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=596666.124, slack_mean_ratio=596666.124
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [31] C3d_off_price_clear_BW02_t23_p8
    Average sensitivity: 0.212 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=596666.124, slack_mean_ratio=596666.124
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [32] C3d_off_price_clear_BW02_t23_p9
    Average sensitivity: 0.212 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=596666.124, slack_mean_ratio=596666.124
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [33] C3d_off_price_clear_BW03_t23_p6
    Average sensitivity: 0.212 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=596666.124, slack_mean_ratio=596666.124
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [34] C3d_off_price_clear_BW03_t23_p7
    Average sensitivity: 0.212 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=596666.124, slack_mean_ratio=596666.124
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [35] C3d_off_price_clear_BW03_t23_p8
    Average sensitivity: 0.212 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=596666.124, slack_mean_ratio=596666.124
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [36] C3d_off_price_clear_BW03_t23_p9
    Average sensitivity: 0.212 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=596666.124, slack_mean_ratio=596666.124
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [37] C3d_off_price_clear_BW04_t23_p6
    Average sensitivity: 0.212 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=596666.124, slack_mean_ratio=596666.124
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [38] C3d_off_price_clear_BW04_t23_p7
    Average sensitivity: 0.212 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=596666.124, slack_mean_ratio=596666.124
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [39] C3d_off_price_clear_BW04_t23_p8
    Average sensitivity: 0.212 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=596666.124, slack_mean_ratio=596666.124
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [40] C3d_off_price_clear_BW04_t23_p9
    Average sensitivity: 0.212 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=596666.124, slack_mean_ratio=596666.124
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [41] C3d_off_price_clear_BW01_t22_p6
    Average sensitivity: 0.211 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=1.436, slack_mean_ratio=1.436
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [42] C3d_off_price_clear_BW01_t22_p7
    Average sensitivity: 0.211 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=1.436, slack_mean_ratio=1.436
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [43] C3d_off_price_clear_BW01_t22_p8
    Average sensitivity: 0.211 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=1.436, slack_mean_ratio=1.436
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [44] C3d_off_price_clear_BW01_t22_p9
    Average sensitivity: 0.211 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=1.436, slack_mean_ratio=1.436
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [45] C3d_off_price_clear_BW02_t22_p6
    Average sensitivity: 0.211 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=1.436, slack_mean_ratio=1.436
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [46] C3d_off_price_clear_BW02_t22_p7
    Average sensitivity: 0.211 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=1.436, slack_mean_ratio=1.436
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [47] C3d_off_price_clear_BW02_t22_p8
    Average sensitivity: 0.211 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=1.436, slack_mean_ratio=1.436
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [48] C3d_off_price_clear_BW02_t22_p9
    Average sensitivity: 0.211 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=1.436, slack_mean_ratio=1.436
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [49] C3d_off_price_clear_BW03_t22_p6
    Average sensitivity: 0.211 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=1.436, slack_mean_ratio=1.436
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [50] C3d_off_price_clear_BW03_t22_p7
    Average sensitivity: 0.211 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=1.436, slack_mean_ratio=1.436
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [51] C3d_off_price_clear_BW03_t22_p8
    Average sensitivity: 0.211 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=1.436, slack_mean_ratio=1.436
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [52] C3d_off_price_clear_BW03_t22_p9
    Average sensitivity: 0.211 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=1.436, slack_mean_ratio=1.436
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [53] C3d_off_price_clear_BW04_t22_p6
    Average sensitivity: 0.211 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=1.436, slack_mean_ratio=1.436
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [54] C3d_off_price_clear_BW04_t22_p7
    Average sensitivity: 0.211 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=1.436, slack_mean_ratio=1.436
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [55] C3d_off_price_clear_BW04_t22_p8
    Average sensitivity: 0.211 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=1.436, slack_mean_ratio=1.436
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [56] C3d_off_price_clear_BW04_t22_p9
    Average sensitivity: 0.211 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=1.436, slack_mean_ratio=1.436
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [57] C13_load_floor_BW01_p8
    Average sensitivity: 0.202 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.343, slack_mean_ratio=1.343
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [58] C13_load_floor_BW01_p9
    Average sensitivity: 0.202 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.343, slack_mean_ratio=1.343
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [59] C3c_load_price_clear_BW02_t35_p7
    Average sensitivity: 0.201 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=4722590.256, slack_mean_ratio=4722590.256
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [60] C3c_load_price_clear_BW03_t35_p7
    Average sensitivity: 0.201 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=4722590.256, slack_mean_ratio=4722590.256
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [61] C3c_load_price_clear_BW04_t35_p7
    Average sensitivity: 0.201 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=4722590.256, slack_mean_ratio=4722590.256
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [62] C22a_en_lb_BW04_t32_f2
    Average sensitivity: 0.201 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=72363927.129, slack_mean_ratio=72363927.129
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [63] C22a_en_lb_BW04_t32_f4
    Average sensitivity: 0.201 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=72363927.129, slack_mean_ratio=72363927.129
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [64] C3c_load_price_clear_BW01_t35_p7
    Average sensitivity: 0.201 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=4722590.256, slack_mean_ratio=4722590.256
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [65] C13_load_floor_BW02_p8
    Average sensitivity: 0.198 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.041, slack_mean_ratio=1.041
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [66] C13_load_floor_BW02_p9
    Average sensitivity: 0.198 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.041, slack_mean_ratio=1.041
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [67] C13_load_floor_BW03_p8
    Average sensitivity: 0.198 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.041, slack_mean_ratio=1.041
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [68] C13_load_floor_BW03_p9
    Average sensitivity: 0.198 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.041, slack_mean_ratio=1.041
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [69] C13_load_floor_BW04_p8
    Average sensitivity: 0.198 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.041, slack_mean_ratio=1.041
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [70] C13_load_floor_BW04_p9
    Average sensitivity: 0.198 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.041, slack_mean_ratio=1.041
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [71] C3c_load_price_clear_BW01_t35_p6
    Average sensitivity: 0.198 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=2.156, slack_mean_ratio=2.156
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [72] C3c_load_price_clear_BW02_t35_p6
    Average sensitivity: 0.197 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.999, slack_mean_ratio=1.999
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [73] C3c_load_price_clear_BW03_t35_p6
    Average sensitivity: 0.197 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.999, slack_mean_ratio=1.999
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [74] C3c_load_price_clear_BW04_t35_p6
    Average sensitivity: 0.197 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.999, slack_mean_ratio=1.999
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [75] C3c_load_price_clear_BW01_t35_p8
    Average sensitivity: 0.196 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=4722590.268, slack_mean_ratio=4722590.268
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [76] C3c_load_price_clear_BW01_t35_p9
    Average sensitivity: 0.196 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=4722590.268, slack_mean_ratio=4722590.268
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [77] C3c_load_price_clear_BW02_t35_p8
    Average sensitivity: 0.196 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=4722590.268, slack_mean_ratio=4722590.268
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [78] C3c_load_price_clear_BW02_t35_p9
    Average sensitivity: 0.196 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=4722590.268, slack_mean_ratio=4722590.268
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [79] C3c_load_price_clear_BW03_t35_p8
    Average sensitivity: 0.196 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=4722590.268, slack_mean_ratio=4722590.268
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [80] C3c_load_price_clear_BW03_t35_p9
    Average sensitivity: 0.196 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=4722590.268, slack_mean_ratio=4722590.268
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [81] C3c_load_price_clear_BW04_t35_p8
    Average sensitivity: 0.196 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=4722590.268, slack_mean_ratio=4722590.268
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [82] C3c_load_price_clear_BW04_t35_p9
    Average sensitivity: 0.196 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=4722590.268, slack_mean_ratio=4722590.268
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [83] C11_load_mono_BW02_p5
    Average sensitivity: 0.195 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.455, slack_max_ratio=2494279.376, slack_mean_ratio=2494279.376
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [84] C11_load_mono_BW03_p5
    Average sensitivity: 0.195 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.455, slack_max_ratio=2494279.376, slack_mean_ratio=2494279.376
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [85] C11_load_mono_BW04_p5
    Average sensitivity: 0.195 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.455, slack_max_ratio=2494279.376, slack_mean_ratio=2494279.376
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [86] C22a_en_lb_BW02_t32_f6
    Average sensitivity: 0.191 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=72363919.675, slack_mean_ratio=72363919.675
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [87] C22a_en_lb_BW03_t32_f6
    Average sensitivity: 0.191 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=72363919.675, slack_mean_ratio=72363919.675
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [88] C22b_en_ub_BW02_t32_f3
    Average sensitivity: 0.190 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=0.789, slack_mean_ratio=0.789
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [89] C22b_en_ub_BW02_t32_f7
    Average sensitivity: 0.190 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=0.789, slack_mean_ratio=0.789
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [90] C22b_en_ub_BW03_t32_f3
    Average sensitivity: 0.190 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=0.789, slack_mean_ratio=0.789
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [91] C3d_off_price_clear_BW01_t20_p6
    Average sensitivity: 0.188 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.958, slack_mean_ratio=0.958
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [92] C3d_off_price_clear_BW01_t20_p7
    Average sensitivity: 0.188 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.958, slack_mean_ratio=0.958
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [93] C3d_off_price_clear_BW01_t20_p8
    Average sensitivity: 0.188 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.958, slack_mean_ratio=0.958
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [94] C3d_off_price_clear_BW01_t20_p9
    Average sensitivity: 0.188 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.958, slack_mean_ratio=0.958
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [95] C3d_off_price_clear_BW02_t20_p6
    Average sensitivity: 0.188 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.958, slack_mean_ratio=0.958
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [96] C3d_off_price_clear_BW02_t20_p7
    Average sensitivity: 0.188 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.958, slack_mean_ratio=0.958
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [97] C3d_off_price_clear_BW02_t20_p8
    Average sensitivity: 0.188 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.958, slack_mean_ratio=0.958
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [98] C3d_off_price_clear_BW02_t20_p9
    Average sensitivity: 0.188 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.958, slack_mean_ratio=0.958
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [99] C3d_off_price_clear_BW03_t20_p6
    Average sensitivity: 0.188 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.958, slack_mean_ratio=0.958
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [100] C3d_off_price_clear_BW03_t20_p7
    Average sensitivity: 0.188 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.958, slack_mean_ratio=0.958
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [101] C3d_off_price_clear_BW03_t20_p8
    Average sensitivity: 0.188 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.958, slack_mean_ratio=0.958
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [102] C3d_off_price_clear_BW03_t20_p9
    Average sensitivity: 0.188 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.958, slack_mean_ratio=0.958
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [103] C3d_off_price_clear_BW04_t20_p6
    Average sensitivity: 0.188 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.958, slack_mean_ratio=0.958
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [104] C3d_off_price_clear_BW04_t20_p7
    Average sensitivity: 0.188 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.958, slack_mean_ratio=0.958
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [105] C3d_off_price_clear_BW04_t20_p8
    Average sensitivity: 0.188 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.958, slack_mean_ratio=0.958
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [106] C3d_off_price_clear_BW04_t20_p9
    Average sensitivity: 0.188 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.958, slack_mean_ratio=0.958
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [107] C22a_en_lb_BW02_t32_f2
    Average sensitivity: 0.187 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=72363835.298, slack_mean_ratio=72363835.298
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [108] C22a_en_lb_BW02_t32_f4
    Average sensitivity: 0.187 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=72363835.298, slack_mean_ratio=72363835.298
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [109] C22a_en_lb_BW03_t32_f2
    Average sensitivity: 0.187 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=72363835.298, slack_mean_ratio=72363835.298
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [110] C22a_en_lb_BW03_t32_f4
    Average sensitivity: 0.187 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=72363835.298, slack_mean_ratio=72363835.298
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [111] C3c_load_price_clear_BW01_t36_p5
    Average sensitivity: 0.185 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.750, slack_mean_ratio=0.750
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [112] C3c_load_price_clear_BW02_t36_p5
    Average sensitivity: 0.185 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.749, slack_mean_ratio=0.749
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [113] C3c_load_price_clear_BW03_t36_p5
    Average sensitivity: 0.185 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.749, slack_mean_ratio=0.749
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [114] C3c_load_price_clear_BW04_t36_p5
    Average sensitivity: 0.185 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.749, slack_mean_ratio=0.749
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [115] C3c_load_price_clear_BW02_t32_p7
    Average sensitivity: 0.183 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.746, slack_mean_ratio=0.746
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [116] C3c_load_price_clear_BW03_t32_p7
    Average sensitivity: 0.183 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.746, slack_mean_ratio=0.746
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [117] C3c_load_price_clear_BW04_t32_p7
    Average sensitivity: 0.183 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.746, slack_mean_ratio=0.746
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [118] C3c_load_price_clear_BW01_t32_p7
    Average sensitivity: 0.183 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.745, slack_mean_ratio=0.745
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [119] C22b_en_ub_BW03_t32_f7
    Average sensitivity: 0.181 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=0.757, slack_mean_ratio=0.757
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [120] C3c_load_price_clear_BW01_t32_p8
    Average sensitivity: 0.180 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.731, slack_mean_ratio=0.731
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [121] C3c_load_price_clear_BW01_t32_p9
    Average sensitivity: 0.180 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.731, slack_mean_ratio=0.731
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [122] C3c_load_price_clear_BW02_t32_p8
    Average sensitivity: 0.180 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.731, slack_mean_ratio=0.731
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [123] C3c_load_price_clear_BW02_t32_p9
    Average sensitivity: 0.180 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.731, slack_mean_ratio=0.731
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [124] C3c_load_price_clear_BW03_t32_p8
    Average sensitivity: 0.180 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.731, slack_mean_ratio=0.731
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [125] C3c_load_price_clear_BW03_t32_p9
    Average sensitivity: 0.180 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.731, slack_mean_ratio=0.731
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [126] C3c_load_price_clear_BW04_t32_p8
    Average sensitivity: 0.180 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.731, slack_mean_ratio=0.731
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [127] C3c_load_price_clear_BW04_t32_p9
    Average sensitivity: 0.180 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.731, slack_mean_ratio=0.731
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [128] C3c_load_price_clear_BW02_t36_p6
    Average sensitivity: 0.180 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.447, slack_mean_ratio=1.447
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [129] C3c_load_price_clear_BW03_t36_p6
    Average sensitivity: 0.180 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.447, slack_mean_ratio=1.447
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [130] C3c_load_price_clear_BW04_t36_p6
    Average sensitivity: 0.180 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.447, slack_mean_ratio=1.447
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [131] C3c_load_price_clear_BW01_t35_p5
    Average sensitivity: 0.179 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.928, slack_mean_ratio=1.928
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [132] C3c_load_price_clear_BW02_t35_p5
    Average sensitivity: 0.179 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.768, slack_mean_ratio=1.768
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [133] C3c_load_price_clear_BW03_t35_p5
    Average sensitivity: 0.179 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.768, slack_mean_ratio=1.768
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [134] C3c_load_price_clear_BW04_t35_p5
    Average sensitivity: 0.179 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.768, slack_mean_ratio=1.768
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [135] C11_load_mono_BW01_p5
    Average sensitivity: 0.179 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=2486423.916, slack_mean_ratio=2486423.916
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [136] C3d_off_price_clear_BW01_t19_p6
    Average sensitivity: 0.178 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.723, slack_mean_ratio=0.723
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [137] C3d_off_price_clear_BW01_t19_p7
    Average sensitivity: 0.178 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.723, slack_mean_ratio=0.723
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [138] C3d_off_price_clear_BW01_t19_p8
    Average sensitivity: 0.178 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.723, slack_mean_ratio=0.723
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [139] C3d_off_price_clear_BW01_t19_p9
    Average sensitivity: 0.178 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.723, slack_mean_ratio=0.723
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [140] C3d_off_price_clear_BW02_t19_p6
    Average sensitivity: 0.178 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.723, slack_mean_ratio=0.723
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [141] C3d_off_price_clear_BW02_t19_p7
    Average sensitivity: 0.178 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.723, slack_mean_ratio=0.723
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [142] C3d_off_price_clear_BW02_t19_p8
    Average sensitivity: 0.178 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.723, slack_mean_ratio=0.723
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [143] C3d_off_price_clear_BW02_t19_p9
    Average sensitivity: 0.178 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.723, slack_mean_ratio=0.723
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [144] C3d_off_price_clear_BW03_t19_p6
    Average sensitivity: 0.178 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.723, slack_mean_ratio=0.723
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [145] C3d_off_price_clear_BW03_t19_p7
    Average sensitivity: 0.178 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.723, slack_mean_ratio=0.723
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [146] C3d_off_price_clear_BW03_t19_p8
    Average sensitivity: 0.178 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.723, slack_mean_ratio=0.723
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [147] C3d_off_price_clear_BW03_t19_p9
    Average sensitivity: 0.178 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.723, slack_mean_ratio=0.723
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [148] C3d_off_price_clear_BW04_t19_p6
    Average sensitivity: 0.178 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.723, slack_mean_ratio=0.723
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [149] C3d_off_price_clear_BW04_t19_p7
    Average sensitivity: 0.178 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.723, slack_mean_ratio=0.723
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [150] C3d_off_price_clear_BW04_t19_p8
    Average sensitivity: 0.178 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.723, slack_mean_ratio=0.723
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [151] C3d_off_price_clear_BW04_t19_p9
    Average sensitivity: 0.178 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=0.723, slack_mean_ratio=0.723
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [152] C22a_en_lb_BW04_t32_f6
    Average sensitivity: 0.178 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=72363827.847, slack_mean_ratio=72363827.847
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [153] C3c_load_price_clear_BW01_t34_p7
    Average sensitivity: 0.177 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.182, slack_max_ratio=148650.836, slack_mean_ratio=148650.836
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [154] C3c_load_price_clear_BW02_t34_p7
    Average sensitivity: 0.177 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.182, slack_max_ratio=148650.837, slack_mean_ratio=148650.837
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [155] C3c_load_price_clear_BW03_t34_p7
    Average sensitivity: 0.177 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.182, slack_max_ratio=148650.837, slack_mean_ratio=148650.837
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [156] C3c_load_price_clear_BW04_t34_p7
    Average sensitivity: 0.177 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.182, slack_max_ratio=148650.837, slack_mean_ratio=148650.837
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [157] C22b_en_ub_BW02_t32_f5
    Average sensitivity: 0.177 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=0.743, slack_mean_ratio=0.743
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [158] C22b_en_ub_BW03_t32_f5
    Average sensitivity: 0.177 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=0.743, slack_mean_ratio=0.743
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [159] C3c_load_price_clear_BW01_t34_p8
    Average sensitivity: 0.177 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.182, slack_max_ratio=148650.805, slack_mean_ratio=148650.805
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [160] C3c_load_price_clear_BW01_t34_p9
    Average sensitivity: 0.177 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.182, slack_max_ratio=148650.805, slack_mean_ratio=148650.805
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [161] C3c_load_price_clear_BW02_t34_p8
    Average sensitivity: 0.177 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.182, slack_max_ratio=148650.805, slack_mean_ratio=148650.805
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [162] C3c_load_price_clear_BW02_t34_p9
    Average sensitivity: 0.177 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.182, slack_max_ratio=148650.805, slack_mean_ratio=148650.805
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [163] C3c_load_price_clear_BW03_t34_p8
    Average sensitivity: 0.177 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.182, slack_max_ratio=148650.805, slack_mean_ratio=148650.805
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [164] C3c_load_price_clear_BW03_t34_p9
    Average sensitivity: 0.177 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.182, slack_max_ratio=148650.805, slack_mean_ratio=148650.805
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [165] C3c_load_price_clear_BW04_t34_p8
    Average sensitivity: 0.177 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.182, slack_max_ratio=148650.805, slack_mean_ratio=148650.805
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [166] C3c_load_price_clear_BW04_t34_p9
    Average sensitivity: 0.177 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.182, slack_max_ratio=148650.805, slack_mean_ratio=148650.805
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [167] C3c_load_price_clear_BW01_t32_p5
    Average sensitivity: 0.174 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.647, slack_mean_ratio=0.647
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [168] C3c_load_price_clear_BW02_t32_p5
    Average sensitivity: 0.174 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.647, slack_mean_ratio=0.647
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [169] C3c_load_price_clear_BW03_t32_p5
    Average sensitivity: 0.174 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.647, slack_mean_ratio=0.647
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [170] C3c_load_price_clear_BW04_t32_p5
    Average sensitivity: 0.174 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.647, slack_mean_ratio=0.647
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [171] C3c_load_price_clear_BW01_t32_p6
    Average sensitivity: 0.174 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.698, slack_mean_ratio=0.698
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [172] C22b_en_ub_BW03_t31_f7
    Average sensitivity: 0.174 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=909179.633, slack_mean_ratio=909179.633
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [173] C3c_load_price_clear_BW02_t32_p6
    Average sensitivity: 0.174 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.698, slack_mean_ratio=0.698
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [174] C3c_load_price_clear_BW03_t32_p6
    Average sensitivity: 0.174 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.698, slack_mean_ratio=0.698
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [175] C3c_load_price_clear_BW04_t32_p6
    Average sensitivity: 0.174 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.698, slack_mean_ratio=0.698
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [176] C3c_load_price_clear_BW01_t36_p8
    Average sensitivity: 0.173 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=3371736.411, slack_mean_ratio=3371736.411
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [177] C3c_load_price_clear_BW01_t36_p9
    Average sensitivity: 0.173 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=3371736.411, slack_mean_ratio=3371736.411
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [178] C3c_load_price_clear_BW02_t36_p8
    Average sensitivity: 0.173 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=3371736.411, slack_mean_ratio=3371736.411
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [179] C3c_load_price_clear_BW02_t36_p9
    Average sensitivity: 0.173 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=3371736.411, slack_mean_ratio=3371736.411
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [180] C3c_load_price_clear_BW03_t36_p8
    Average sensitivity: 0.173 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=3371736.411, slack_mean_ratio=3371736.411
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [181] C3c_load_price_clear_BW03_t36_p9
    Average sensitivity: 0.173 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=3371736.411, slack_mean_ratio=3371736.411
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [182] C3c_load_price_clear_BW04_t36_p8
    Average sensitivity: 0.173 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=3371736.411, slack_mean_ratio=3371736.411
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [183] C3c_load_price_clear_BW04_t36_p9
    Average sensitivity: 0.173 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=3371736.411, slack_mean_ratio=3371736.411
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [184] C22b_en_ub_BW01_t30_f3
    Average sensitivity: 0.173 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=5000092.132, slack_mean_ratio=5000092.132
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [185] C22b_en_ub_BW01_t30_f5
    Average sensitivity: 0.173 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=5000092.132, slack_mean_ratio=5000092.132
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [186] C3c_load_price_clear_BW02_t36_p7
    Average sensitivity: 0.172 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.398, slack_mean_ratio=1.398
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [187] C3c_load_price_clear_BW03_t36_p7
    Average sensitivity: 0.172 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.398, slack_mean_ratio=1.398
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [188] C3c_load_price_clear_BW04_t36_p7
    Average sensitivity: 0.172 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.398, slack_mean_ratio=1.398
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [189] C3c_load_price_clear_BW01_t36_p7
    Average sensitivity: 0.172 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.410, slack_mean_ratio=1.410
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [190] C3c_load_price_clear_BW01_t36_p6
    Average sensitivity: 0.172 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.388, slack_mean_ratio=1.388
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [191] C3c_load_price_clear_BW01_t32_p3
    Average sensitivity: 0.171 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=7392.677, slack_mean_ratio=7392.677
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [192] C3c_load_price_clear_BW02_t32_p3
    Average sensitivity: 0.171 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=7392.677, slack_mean_ratio=7392.677
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [193] C3c_load_price_clear_BW03_t32_p3
    Average sensitivity: 0.171 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=7392.677, slack_mean_ratio=7392.677
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [194] C3c_load_price_clear_BW04_t32_p3
    Average sensitivity: 0.171 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=7392.677, slack_mean_ratio=7392.677
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [195] C22b_en_ub_BW01_t32_f3
    Average sensitivity: 0.171 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=5000000.522, slack_mean_ratio=5000000.522
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [196] C22b_en_ub_BW01_t32_f7
    Average sensitivity: 0.171 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=5000000.522, slack_mean_ratio=5000000.522
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [197] C22a_en_lb_BW04_t33_f2
    Average sensitivity: 0.170 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=30000460.913, slack_mean_ratio=30000460.913
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [198] C22a_en_lb_BW04_t33_f4
    Average sensitivity: 0.170 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=30000460.913, slack_mean_ratio=30000460.913
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [199] C3c_load_price_clear_BW02_t35_p3
    Average sensitivity: 0.169 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=7.947, slack_mean_ratio=7.947
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [200] C3c_load_price_clear_BW03_t35_p3
    Average sensitivity: 0.169 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=7.947, slack_mean_ratio=7.947
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [201] C3c_load_price_clear_BW04_t35_p3
    Average sensitivity: 0.169 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=7.947, slack_mean_ratio=7.947
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [202] C22b_en_ub_BW04_t36_f2
    Average sensitivity: 0.169 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=45454547232.266, slack_mean_ratio=45454547232.266
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [203] C22b_en_ub_BW04_t36_f4
    Average sensitivity: 0.169 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=45454547232.266, slack_mean_ratio=45454547232.266
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [204] C22b_en_ub_BW04_t36_f6
    Average sensitivity: 0.169 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=45454547232.266, slack_mean_ratio=45454547232.266
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [205] C3c_load_price_clear_BW01_t7_p8
    Average sensitivity: 0.168 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=53766.019, slack_mean_ratio=53766.019
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [206] C3c_load_price_clear_BW01_t7_p9
    Average sensitivity: 0.168 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=53766.019, slack_mean_ratio=53766.019
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [207] C3c_load_price_clear_BW02_t7_p8
    Average sensitivity: 0.168 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=53766.019, slack_mean_ratio=53766.019
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [208] C3c_load_price_clear_BW02_t7_p9
    Average sensitivity: 0.168 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=53766.019, slack_mean_ratio=53766.019
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [209] C3c_load_price_clear_BW03_t7_p8
    Average sensitivity: 0.168 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=53766.019, slack_mean_ratio=53766.019
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [210] C3c_load_price_clear_BW03_t7_p9
    Average sensitivity: 0.168 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=53766.019, slack_mean_ratio=53766.019
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [211] C3c_load_price_clear_BW04_t7_p8
    Average sensitivity: 0.168 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=53766.019, slack_mean_ratio=53766.019
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [212] C3c_load_price_clear_BW04_t7_p9
    Average sensitivity: 0.168 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=53766.019, slack_mean_ratio=53766.019
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [213] C3d_off_price_clear_BW01_t26_p6
    Average sensitivity: 0.167 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=0.694, slack_mean_ratio=0.694
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [214] C3d_off_price_clear_BW01_t26_p7
    Average sensitivity: 0.167 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=0.694, slack_mean_ratio=0.694
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [215] C3d_off_price_clear_BW01_t26_p8
    Average sensitivity: 0.167 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=0.694, slack_mean_ratio=0.694
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [216] C3d_off_price_clear_BW01_t26_p9
    Average sensitivity: 0.167 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=0.694, slack_mean_ratio=0.694
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [217] C3d_off_price_clear_BW02_t26_p6
    Average sensitivity: 0.167 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=0.694, slack_mean_ratio=0.694
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [218] C3d_off_price_clear_BW02_t26_p7
    Average sensitivity: 0.167 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=0.694, slack_mean_ratio=0.694
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [219] C3d_off_price_clear_BW02_t26_p8
    Average sensitivity: 0.167 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=0.694, slack_mean_ratio=0.694
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [220] C3d_off_price_clear_BW02_t26_p9
    Average sensitivity: 0.167 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=0.694, slack_mean_ratio=0.694
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [221] C3d_off_price_clear_BW03_t26_p6
    Average sensitivity: 0.167 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=0.694, slack_mean_ratio=0.694
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [222] C3d_off_price_clear_BW03_t26_p7
    Average sensitivity: 0.167 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=0.694, slack_mean_ratio=0.694
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [223] C3d_off_price_clear_BW03_t26_p8
    Average sensitivity: 0.167 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=0.694, slack_mean_ratio=0.694
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [224] C3d_off_price_clear_BW03_t26_p9
    Average sensitivity: 0.167 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=0.694, slack_mean_ratio=0.694
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [225] C3d_off_price_clear_BW04_t26_p6
    Average sensitivity: 0.167 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=0.694, slack_mean_ratio=0.694
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [226] C3d_off_price_clear_BW04_t26_p7
    Average sensitivity: 0.167 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=0.694, slack_mean_ratio=0.694
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [227] C3d_off_price_clear_BW04_t26_p8
    Average sensitivity: 0.167 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=0.694, slack_mean_ratio=0.694
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [228] C3d_off_price_clear_BW04_t26_p9
    Average sensitivity: 0.167 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=0.694, slack_mean_ratio=0.694
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [229] C3c_load_price_clear_BW01_t32_p4
    Average sensitivity: 0.166 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.609, slack_mean_ratio=0.609
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [230] C3c_load_price_clear_BW02_t32_p4
    Average sensitivity: 0.166 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.608, slack_mean_ratio=0.608
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [231] C3c_load_price_clear_BW03_t32_p4
    Average sensitivity: 0.166 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.608, slack_mean_ratio=0.608
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [232] C3c_load_price_clear_BW04_t32_p4
    Average sensitivity: 0.166 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.608, slack_mean_ratio=0.608
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [233] C3d_off_price_clear_BW01_t24_p6
    Average sensitivity: 0.166 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=186884.880, slack_mean_ratio=186884.880
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [234] C3d_off_price_clear_BW01_t24_p7
    Average sensitivity: 0.166 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=186884.880, slack_mean_ratio=186884.880
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [235] C3d_off_price_clear_BW01_t24_p8
    Average sensitivity: 0.166 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=186884.880, slack_mean_ratio=186884.880
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [236] C3d_off_price_clear_BW01_t24_p9
    Average sensitivity: 0.166 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=186884.880, slack_mean_ratio=186884.880
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [237] C3d_off_price_clear_BW02_t24_p6
    Average sensitivity: 0.166 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=186884.880, slack_mean_ratio=186884.880
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [238] C3d_off_price_clear_BW02_t24_p7
    Average sensitivity: 0.166 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=186884.880, slack_mean_ratio=186884.880
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [239] C3d_off_price_clear_BW02_t24_p8
    Average sensitivity: 0.166 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=186884.880, slack_mean_ratio=186884.880
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [240] C3d_off_price_clear_BW02_t24_p9
    Average sensitivity: 0.166 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=186884.880, slack_mean_ratio=186884.880
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [241] C3d_off_price_clear_BW03_t24_p6
    Average sensitivity: 0.166 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=186884.880, slack_mean_ratio=186884.880
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [242] C3d_off_price_clear_BW03_t24_p7
    Average sensitivity: 0.166 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=186884.880, slack_mean_ratio=186884.880
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [243] C3d_off_price_clear_BW03_t24_p8
    Average sensitivity: 0.166 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=186884.880, slack_mean_ratio=186884.880
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [244] C3d_off_price_clear_BW03_t24_p9
    Average sensitivity: 0.166 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=186884.880, slack_mean_ratio=186884.880
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [245] C3d_off_price_clear_BW04_t24_p6
    Average sensitivity: 0.166 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=186884.880, slack_mean_ratio=186884.880
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [246] C3d_off_price_clear_BW04_t24_p7
    Average sensitivity: 0.166 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=186884.880, slack_mean_ratio=186884.880
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [247] C3d_off_price_clear_BW04_t24_p8
    Average sensitivity: 0.166 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=186884.880, slack_mean_ratio=186884.880
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [248] C3d_off_price_clear_BW04_t24_p9
    Average sensitivity: 0.166 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=186884.880, slack_mean_ratio=186884.880
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [249] C15_ramp_up_BW01_t32
    Average sensitivity: 0.166 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=0.507, slack_mean_ratio=0.507
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [250] C22a_en_lb_BW03_t21_f7
    Average sensitivity: 0.165 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=379.248, slack_mean_ratio=379.248
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [251] C22b_en_ub_BW02_t30_f7
    Average sensitivity: 0.165 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=2590997.998, slack_mean_ratio=2590997.998
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [252] C22b_en_ub_BW03_t30_f7
    Average sensitivity: 0.165 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=2590909.782, slack_mean_ratio=2590909.782
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [253] C22b_en_ub_BW04_t45_f6
    Average sensitivity: 0.164 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=136366863636.661, slack_mean_ratio=136366863636.661
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [254] C3c_load_price_clear_BW02_t36_p3
    Average sensitivity: 0.164 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.987, slack_mean_ratio=0.987
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [255] C3c_load_price_clear_BW03_t36_p3
    Average sensitivity: 0.164 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.987, slack_mean_ratio=0.987
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [256] C3c_load_price_clear_BW04_t36_p3
    Average sensitivity: 0.164 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.987, slack_mean_ratio=0.987
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [257] C3c_load_price_clear_BW01_t6_p8
    Average sensitivity: 0.163 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=1.009, slack_mean_ratio=1.009
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [258] C3c_load_price_clear_BW01_t6_p9
    Average sensitivity: 0.163 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=1.009, slack_mean_ratio=1.009
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [259] C3c_load_price_clear_BW02_t6_p8
    Average sensitivity: 0.163 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=1.009, slack_mean_ratio=1.009
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [260] C3c_load_price_clear_BW02_t6_p9
    Average sensitivity: 0.163 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=1.009, slack_mean_ratio=1.009
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [261] C3c_load_price_clear_BW03_t6_p8
    Average sensitivity: 0.163 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=1.009, slack_mean_ratio=1.009
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [262] C3c_load_price_clear_BW03_t6_p9
    Average sensitivity: 0.163 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=1.009, slack_mean_ratio=1.009
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [263] C3c_load_price_clear_BW04_t6_p8
    Average sensitivity: 0.163 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=1.009, slack_mean_ratio=1.009
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [264] C3c_load_price_clear_BW04_t6_p9
    Average sensitivity: 0.163 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=1.009, slack_mean_ratio=1.009
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [265] C3d_off_price_clear_BW01_t30_p6
    Average sensitivity: 0.163 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.672, slack_mean_ratio=0.672
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [266] C3d_off_price_clear_BW01_t30_p7
    Average sensitivity: 0.163 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.672, slack_mean_ratio=0.672
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [267] C3d_off_price_clear_BW01_t30_p8
    Average sensitivity: 0.163 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.672, slack_mean_ratio=0.672
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [268] C3d_off_price_clear_BW01_t30_p9
    Average sensitivity: 0.163 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.672, slack_mean_ratio=0.672
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [269] C3d_off_price_clear_BW02_t30_p6
    Average sensitivity: 0.163 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.672, slack_mean_ratio=0.672
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [270] C3d_off_price_clear_BW02_t30_p7
    Average sensitivity: 0.163 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.672, slack_mean_ratio=0.672
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [271] C3d_off_price_clear_BW02_t30_p8
    Average sensitivity: 0.163 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.672, slack_mean_ratio=0.672
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [272] C3d_off_price_clear_BW02_t30_p9
    Average sensitivity: 0.163 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.672, slack_mean_ratio=0.672
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [273] C3d_off_price_clear_BW03_t30_p6
    Average sensitivity: 0.163 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.672, slack_mean_ratio=0.672
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [274] C3d_off_price_clear_BW03_t30_p7
    Average sensitivity: 0.163 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.672, slack_mean_ratio=0.672
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [275] C3d_off_price_clear_BW03_t30_p8
    Average sensitivity: 0.163 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.672, slack_mean_ratio=0.672
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [276] C3d_off_price_clear_BW03_t30_p9
    Average sensitivity: 0.163 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.672, slack_mean_ratio=0.672
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [277] C3d_off_price_clear_BW04_t30_p6
    Average sensitivity: 0.163 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.672, slack_mean_ratio=0.672
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [278] C3d_off_price_clear_BW04_t30_p7
    Average sensitivity: 0.163 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.672, slack_mean_ratio=0.672
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [279] C3d_off_price_clear_BW04_t30_p8
    Average sensitivity: 0.163 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.672, slack_mean_ratio=0.672
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [280] C3d_off_price_clear_BW04_t30_p9
    Average sensitivity: 0.163 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.672, slack_mean_ratio=0.672
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [281] C22a_en_lb_BW04_t34_f2
    Average sensitivity: 0.163 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=5454792.989, slack_mean_ratio=5454792.989
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [282] C22a_en_lb_BW04_t34_f4
    Average sensitivity: 0.163 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=5454792.989, slack_mean_ratio=5454792.989
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [283] C22b_en_ub_BW03_t28_f7
    Average sensitivity: 0.162 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=2590909.559, slack_mean_ratio=2590909.559
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [284] C15_ramp_up_BW02_t32
    Average sensitivity: 0.162 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=0.614, slack_mean_ratio=0.614
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [285] C15_ramp_up_BW03_t32
    Average sensitivity: 0.162 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=0.614, slack_mean_ratio=0.614
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [286] C15_ramp_up_BW04_t32
    Average sensitivity: 0.162 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=0.614, slack_mean_ratio=0.614
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [287] C3c_load_price_clear_BW01_t9_p8
    Average sensitivity: 0.161 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=492759.789, slack_mean_ratio=492759.789
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [288] C3c_load_price_clear_BW01_t9_p9
    Average sensitivity: 0.161 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=492759.789, slack_mean_ratio=492759.789
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [289] C3c_load_price_clear_BW02_t9_p8
    Average sensitivity: 0.161 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=492759.789, slack_mean_ratio=492759.789
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [290] C3c_load_price_clear_BW02_t9_p9
    Average sensitivity: 0.161 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=492759.789, slack_mean_ratio=492759.789
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [291] C3c_load_price_clear_BW03_t9_p8
    Average sensitivity: 0.161 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=492759.789, slack_mean_ratio=492759.789
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [292] C3c_load_price_clear_BW03_t9_p9
    Average sensitivity: 0.161 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=492759.789, slack_mean_ratio=492759.789
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [293] C3c_load_price_clear_BW04_t9_p8
    Average sensitivity: 0.161 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=492759.789, slack_mean_ratio=492759.789
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [294] C3c_load_price_clear_BW04_t9_p9
    Average sensitivity: 0.161 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=492759.789, slack_mean_ratio=492759.789
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [295] C22b_en_ub_BW04_t35_f2
    Average sensitivity: 0.161 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.182, slack_max_ratio=45454546318.630, slack_mean_ratio=45454546318.630
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [296] C22b_en_ub_BW04_t35_f4
    Average sensitivity: 0.161 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.182, slack_max_ratio=45454546318.630, slack_mean_ratio=45454546318.630
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [297] C22b_en_ub_BW04_t35_f6
    Average sensitivity: 0.161 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.182, slack_max_ratio=45454546318.630, slack_mean_ratio=45454546318.630
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [298] C22b_en_ub_BW02_t19_f7
    Average sensitivity: 0.161 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=88.759, slack_mean_ratio=88.759
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [299] C22b_en_ub_BW03_t19_f7
    Average sensitivity: 0.161 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.091, slack_max_ratio=0.543, slack_mean_ratio=0.543
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

  [300] C3c_load_price_clear_BW01_t7_p7
    Average sensitivity: 0.161 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 264,253.67
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.045, slack_max_ratio=53765.997, slack_mean_ratio=53765.997
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250202', '20250208', '20250216', '20250228', '20250210']

============================================================
