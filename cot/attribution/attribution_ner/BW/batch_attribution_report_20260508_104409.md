
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (30 periods)
  20250401: objective_diff=+1,901,633.94, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat
  20250402: objective_diff=+4,701,299.96, top_constraint=C11_load_mono_BW01_p4, worst_forecast=P_E_hat
  20250403: objective_diff=+3,788,132.25, top_constraint=C11_load_mono_BW01_p2, worst_forecast=P_E_hat
  20250404: objective_diff=+4,551,700.31, top_constraint=C11_load_mono_BW01_p5, worst_forecast=P_E_hat
  20250405: objective_diff=+3,662,295.71, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat
  20250406: objective_diff=-17,430,220.14, top_constraint=C15_ramp_up_BW01_t35, worst_forecast=P_E_hat
  20250407: objective_diff=-21,756,701.94, top_constraint=C16_ramp_dn_BW01_t18, worst_forecast=P_E_hat
  20250408: objective_diff=+5,673,237.26, top_constraint=C11_load_mono_BW01_p4, worst_forecast=P_E_hat
  20250409: objective_diff=-23,041,257.62, top_constraint=C15_ramp_up_BW01_t29, worst_forecast=P_E_hat
  20250410: objective_diff=-33,490,163.37, top_constraint=C22b_en_ub_BW01_t16_f3, worst_forecast=P_E_hat
  20250411: objective_diff=-42,678,474.65, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat
  20250412: objective_diff=+3,360,452.59, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat
  20250413: objective_diff=+2,559,660.36, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat
  20250414: objective_diff=-42,948,884.65, top_constraint=C11_load_mono_BW01_p2, worst_forecast=P_E_hat
  20250415: objective_diff=+3,172,488.41, top_constraint=C11_load_mono_BW01_p2, worst_forecast=P_E_hat
  20250416: objective_diff=-33,292,209.33, top_constraint=C11_load_mono_BW01_p4, worst_forecast=P_E_hat
  20250417: objective_diff=-19,643,217.97, top_constraint=C15_ramp_up_BW01_t28, worst_forecast=P_E_hat
  20250418: objective_diff=-5,046,402.69, top_constraint=C11_load_mono_BW01_p2, worst_forecast=P_E_hat
  20250419: objective_diff=+2,543,025.90, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat
  20250420: objective_diff=+1,110,922.43, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat
  20250421: objective_diff=+1,020,059.01, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat
  20250422: objective_diff=+1,691,640.30, top_constraint=C11_load_mono_BW01_p2, worst_forecast=P_E_hat
  20250423: objective_diff=-5,572,849.90, top_constraint=C15_ramp_up_BW01_t39, worst_forecast=P_E_hat
  20250424: objective_diff=-10,617,285.53, top_constraint=C11_load_mono_BW01_p2, worst_forecast=P_E_hat
  20250425: objective_diff=-4,599,245.28, top_constraint=C15_ramp_up_BW01_t29, worst_forecast=P_E_hat
  20250426: objective_diff=+39,006.68, top_constraint=C11_load_mono_BW01_p4, worst_forecast=P_E_hat
  20250427: objective_diff=+4,345,716.63, top_constraint=C11_load_mono_BW01_p4, worst_forecast=P_E_hat
  20250428: objective_diff=-18,782,184.33, top_constraint=C22b_en_ub_BW01_t16_f3, worst_forecast=P_E_hat
  20250429: objective_diff=-10,070,975.42, top_constraint=C11_load_mono_BW01_p2, worst_forecast=P_E_hat
  20250430: objective_diff=+2,797,457.08, top_constraint=C11_load_mono_BW01_p5, worst_forecast=P_E_hat

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[High-Frequency Sensitive Constraints Across Periods] (30 periods)

[Objective Difference Statistics]
  Mean: -8068378.13
  Standard deviation: 14918385.59
  Max: +5673237.26
  Min: -42948884.65

[Batch Forecast Bias Summary]
  P_E_hat: avg_MAE=264.15, avg_RMSE=943.67, avg_MBE=+116.23, normal_ratio=0.00, heavy_tail_ratio=1.00, worst_grade=INVALID

[Pooled Forecast-vs-Actual Statistical Analysis Across All Periods]

[Forecast Error Statistics]
  P_E_hat: MAE=264.15, bias=+116.23, MAPE=177.8%

[Forecast-vs-Actual Bias Statistical Analysis]
  Features analyzed: 1
  Worst feature by RMSE: P_E_hat (RMSE=1146.08)
  Non-normal features: ['P_E_hat']
  Heavy-tail features: ['P_E_hat']
  Unreliable features: ['P_E_hat']
  Showing top 1 of 1 feature bias reports

  [Feature] P_E_hat
    Accuracy: MAE=264.15, RMSE=1146.08, MAPE=177.76%, MBE=+116.23, R2=-25.774
    Distribution: std=1140.17, skew=+4.82, kurtosis=+43.73, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-48.90, P50=13.89, P95=254.60, heavy_tail=True (extreme_ratio=3.75%)
    Temporal: serial_corr=True, trend=改善 (-57.69)
    Conditional: high_vol_mape=0.00%, calm_mape=177.76%, direction_acc=84.93%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

[Batch Summary Rows]

  Period: 20250401
    objective_pred: -0
    objective_true: 1.90163e+06
    objective_diff: 1.90163e+06
    objective_diff_pct: 1.90163e+14
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 11040
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 239.73
    overall_diagnosis: P_E_hat has the largest systematic bias (-212.71) and is the main trigger of constraint sensitivity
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

  Period: 20250402
    objective_pred: -0
    objective_true: 4.7013e+06
    objective_diff: 4.7013e+06
    objective_diff_pct: 4.7013e+14
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p4
    top_sensitivity_score: 0.36
    total_binding_change: 10705
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 246.67
    overall_diagnosis: P_E_hat has the largest systematic bias (-218.24) and is the main trigger of constraint sensitivity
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

  Period: 20250403
    objective_pred: -0
    objective_true: 3.78813e+06
    objective_diff: 3.78813e+06
    objective_diff_pct: 3.78813e+14
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p2
    top_sensitivity_score: 0.36
    total_binding_change: 10615
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 364.48
    overall_diagnosis: P_E_hat has the largest systematic bias (-339.73) and is the main trigger of constraint sensitivity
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

  Period: 20250404
    objective_pred: -0
    objective_true: 4.5517e+06
    objective_diff: 4.5517e+06
    objective_diff_pct: 4.5517e+14
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p5
    top_sensitivity_score: 0.36
    total_binding_change: 10836
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 169.88
    overall_diagnosis: P_E_hat has the largest systematic bias (+10.24) and is the main trigger of constraint sensitivity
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

  Period: 20250405
    objective_pred: -0
    objective_true: 3.6623e+06
    objective_diff: 3.6623e+06
    objective_diff_pct: 3.6623e+14
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 8799
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 102.4
    overall_diagnosis: P_E_hat has the largest systematic bias (+43.04) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p3
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW02_p3
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p6
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250406
    objective_pred: 2.01733e+07
    objective_true: 2.74304e+06
    objective_diff: -1.74302e+07
    objective_diff_pct: -86.4
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t35
    top_sensitivity_score: 0.36
    total_binding_change: 731
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 310.96
    overall_diagnosis: P_E_hat has the largest systematic bias (+270.93) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t35
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t36
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW02_t35
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250407
    objective_pred: 3.31753e+07
    objective_true: 1.14186e+07
    objective_diff: -2.17567e+07
    objective_diff_pct: -65.58
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C16_ramp_dn_BW01_t18
    top_sensitivity_score: 0.36
    total_binding_change: 603
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 452.31
    overall_diagnosis: P_E_hat has the largest systematic bias (+345.21) and is the main trigger of constraint sensitivity
    top1_constraint: C16_ramp_dn_BW01_t18
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C16_ramp_dn_BW02_t18
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C16_ramp_dn_BW03_t18
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250408
    objective_pred: -0
    objective_true: 5.67324e+06
    objective_diff: 5.67324e+06
    objective_diff_pct: 5.67324e+14
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p4
    top_sensitivity_score: 0.36
    total_binding_change: 10301
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 435.42
    overall_diagnosis: P_E_hat has the largest systematic bias (+364.88) and is the main trigger of constraint sensitivity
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

  Period: 20250409
    objective_pred: 3.98319e+07
    objective_true: 1.67907e+07
    objective_diff: -2.30413e+07
    objective_diff_pct: -57.85
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t29
    top_sensitivity_score: 0.36
    total_binding_change: 327
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 484.03
    overall_diagnosis: P_E_hat has the largest systematic bias (+362.28) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t29
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW02_t29
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW03_t29
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250410
    objective_pred: 3.82665e+07
    objective_true: 4.77638e+06
    objective_diff: -3.34902e+07
    objective_diff_pct: -87.52
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C22b_en_ub_BW01_t16_f3
    top_sensitivity_score: 0.36
    total_binding_change: 469
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 531.16
    overall_diagnosis: P_E_hat has the largest systematic bias (+528.37) and is the main trigger of constraint sensitivity
    top1_constraint: C22b_en_ub_BW01_t16_f3
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C22b_en_ub_BW01_t16_f5
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C22b_en_ub_BW01_t16_f7
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250411
    objective_pred: 4.62317e+07
    objective_true: 3.5532e+06
    objective_diff: -4.26785e+07
    objective_diff_pct: -92.31
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 1027
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 676.15
    overall_diagnosis: P_E_hat has the largest systematic bias (+674.92) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p3
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW02_p3
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW03_p3
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250412
    objective_pred: -0
    objective_true: 3.36045e+06
    objective_diff: 3.36045e+06
    objective_diff_pct: 3.36045e+14
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 9750
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 149.9
    overall_diagnosis: P_E_hat has the largest systematic bias (-114.52) and is the main trigger of constraint sensitivity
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

  Period: 20250413
    objective_pred: -0
    objective_true: 2.55966e+06
    objective_diff: 2.55966e+06
    objective_diff_pct: 2.55966e+14
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 9479
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 138.44
    overall_diagnosis: P_E_hat has the largest systematic bias (-99.23) and is the main trigger of constraint sensitivity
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

  Period: 20250414
    objective_pred: 4.5886e+07
    objective_true: 2.93707e+06
    objective_diff: -4.29489e+07
    objective_diff_pct: -93.6
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p2
    top_sensitivity_score: 0.36
    total_binding_change: 1425
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 679.28
    overall_diagnosis: P_E_hat has the largest systematic bias (+676.47) and is the main trigger of constraint sensitivity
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

  Period: 20250415
    objective_pred: -0
    objective_true: 3.17249e+06
    objective_diff: 3.17249e+06
    objective_diff_pct: 3.17249e+14
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p2
    top_sensitivity_score: 0.36
    total_binding_change: 10367
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 204.39
    overall_diagnosis: P_E_hat has the largest systematic bias (+0.70) and is the main trigger of constraint sensitivity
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

  Period: 20250416
    objective_pred: 3.75268e+07
    objective_true: 4.23458e+06
    objective_diff: -3.32922e+07
    objective_diff_pct: -88.72
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p4
    top_sensitivity_score: 0.36
    total_binding_change: 1256
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 532.58
    overall_diagnosis: P_E_hat has the largest systematic bias (+525.11) and is the main trigger of constraint sensitivity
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

  Period: 20250417
    objective_pred: 2.53648e+07
    objective_true: 5.72159e+06
    objective_diff: -1.96432e+07
    objective_diff_pct: -77.44
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t28
    top_sensitivity_score: 0.36
    total_binding_change: 440
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 318.66
    overall_diagnosis: P_E_hat has the largest systematic bias (+308.33) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t28
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t32
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW02_t28
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250418
    objective_pred: 9.12485e+06
    objective_true: 4.07845e+06
    objective_diff: -5.0464e+06
    objective_diff_pct: -55.3
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p2
    top_sensitivity_score: 0.36
    total_binding_change: 831
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 128.8
    overall_diagnosis: P_E_hat has the largest systematic bias (+77.79) and is the main trigger of constraint sensitivity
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

  Period: 20250419
    objective_pred: -0
    objective_true: 2.54303e+06
    objective_diff: 2.54303e+06
    objective_diff_pct: 2.54303e+14
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 10015
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 74.26
    overall_diagnosis: P_E_hat has the largest systematic bias (-46.37) and is the main trigger of constraint sensitivity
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

  Period: 20250420
    objective_pred: -0
    objective_true: 1.11092e+06
    objective_diff: 1.11092e+06
    objective_diff_pct: 1.11092e+14
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 9609
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 184.17
    overall_diagnosis: P_E_hat has the largest systematic bias (-159.70) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p3
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW02_p3
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p6
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250421
    objective_pred: -0
    objective_true: 1.02006e+06
    objective_diff: 1.02006e+06
    objective_diff_pct: 1.02006e+14
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 9868
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 137.04
    overall_diagnosis: P_E_hat has the largest systematic bias (-86.89) and is the main trigger of constraint sensitivity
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

  Period: 20250422
    objective_pred: -0
    objective_true: 1.69164e+06
    objective_diff: 1.69164e+06
    objective_diff_pct: 1.69164e+14
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p2
    top_sensitivity_score: 0.36
    total_binding_change: 9932
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 224.69
    overall_diagnosis: P_E_hat has the largest systematic bias (-191.15) and is the main trigger of constraint sensitivity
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

  Period: 20250423
    objective_pred: 7.28193e+06
    objective_true: 1.70908e+06
    objective_diff: -5.57285e+06
    objective_diff_pct: -76.53
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t39
    top_sensitivity_score: 0.36
    total_binding_change: 1430
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 108.12
    overall_diagnosis: P_E_hat has the largest systematic bias (+88.45) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t39
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW02_t39
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW03_t39
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250424
    objective_pred: 1.26484e+07
    objective_true: 2.03111e+06
    objective_diff: -1.06173e+07
    objective_diff_pct: -83.94
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p2
    top_sensitivity_score: 0.36
    total_binding_change: 1616
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 172.96
    overall_diagnosis: P_E_hat has the largest systematic bias (+168.15) and is the main trigger of constraint sensitivity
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

  Period: 20250425
    objective_pred: 7.33722e+06
    objective_true: 2.73798e+06
    objective_diff: -4.59925e+06
    objective_diff_pct: -62.68
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t29
    top_sensitivity_score: 0.36
    total_binding_change: 365
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 79.24
    overall_diagnosis: P_E_hat has the largest systematic bias (+71.30) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t29
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW02_t29
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW02_t33
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250426
    objective_pred: 3.60784e+06
    objective_true: 3.64684e+06
    objective_diff: 39006.7
    objective_diff_pct: 1.08
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p4
    top_sensitivity_score: 0.36
    total_binding_change: 1781
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 66.09
    overall_diagnosis: P_E_hat has the largest systematic bias (-15.75) and is the main trigger of constraint sensitivity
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

  Period: 20250427
    objective_pred: -0
    objective_true: 4.34572e+06
    objective_diff: 4.34572e+06
    objective_diff_pct: 4.34572e+14
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p4
    top_sensitivity_score: 0.36
    total_binding_change: 10295
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 90.58
    overall_diagnosis: P_E_hat has the largest systematic bias (-68.75) and is the main trigger of constraint sensitivity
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

  Period: 20250428
    objective_pred: 2.2502e+07
    objective_true: 3.7198e+06
    objective_diff: -1.87822e+07
    objective_diff_pct: -83.47
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C22b_en_ub_BW01_t16_f3
    top_sensitivity_score: 0.36
    total_binding_change: 424
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 297.29
    overall_diagnosis: P_E_hat has the largest systematic bias (+295.55) and is the main trigger of constraint sensitivity
    top1_constraint: C22b_en_ub_BW01_t16_f3
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C22b_en_ub_BW01_t16_f5
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C22b_en_ub_BW01_t16_f7
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250429
    objective_pred: 1.30519e+07
    objective_true: 2.98096e+06
    objective_diff: -1.0071e+07
    objective_diff_pct: -77.16
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p2
    top_sensitivity_score: 0.36
    total_binding_change: 1211
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 164.01
    overall_diagnosis: P_E_hat has the largest systematic bias (+161.16) and is the main trigger of constraint sensitivity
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

  Period: 20250430
    objective_pred: -0
    objective_true: 2.79746e+06
    objective_diff: 2.79746e+06
    objective_diff_pct: 2.79746e+14
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p5
    top_sensitivity_score: 0.36
    total_binding_change: 10497
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 160.69
    overall_diagnosis: P_E_hat has the largest systematic bias (+67.05) and is the main trigger of constraint sensitivity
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

[Detailed Attribution Reports for Top 6 Objective-Impact Periods]

------------------------------------------------------------
Detailed Attribution Report for Period 20250414 (|objective_diff|=42,948,884.65)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 45,885,957.65
  Actual scenario: 2,937,073.00
  Difference: -42,948,884.65 (-93.6%)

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
    Maximum change: 1.00, mean change: 0.09
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 130.00, mean change: 16.08
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 130.00, mean change: 1.61
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 0.94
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
    Maximum change: 130.00, mean change: 16.08
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 130.00, mean change: 16.08
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 4008.72, mean change: 424.79
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 0.33
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.07
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 1694 suggestions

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

  🟢 [LOW] C11b_load_zero_BW01_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11b_load_zero_BW01_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C11b_load_zero_BW02_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11b_load_zero_BW02_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C11b_load_zero_BW02_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11b_load_zero_BW02_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C11b_load_zero_BW03_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11b_load_zero_BW03_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C11b_load_zero_BW03_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11b_load_zero_BW03_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C11b_load_zero_BW04_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11b_load_zero_BW04_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C11b_load_zero_BW04_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11b_load_zero_BW04_p4 moderately to leave buffer against forecast error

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

  🟢 [LOW] C15_ramp_up_BW01_t33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t33 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t15_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t15_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t15_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t15_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t15_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t15_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t47_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t47_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t47_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t47_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t47_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t47_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t15_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t15_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t15_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t15_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t15_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t15_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t44_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t44_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t44_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t44_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t44_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t44_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t47_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t47_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t47_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t47_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t47_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t47_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t15_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t15_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t15_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t15_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t15_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t15_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t44_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t44_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t44_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t44_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t44_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t44_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t47_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t47_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t47_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t47_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t47_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t47_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t15_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t15_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t15_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t15_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t15_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t15_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t44_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t44_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t44_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t44_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t44_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t44_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t47_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t47_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t47_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t47_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t47_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t47_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t15_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t15_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t47_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t47_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t15_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t15_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t44_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t44_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t47_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t47_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t15_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t15_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t44_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t44_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t47_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t47_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t0_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t0_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t0_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t0_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t0_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t0_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t10_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t10_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t10_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t10_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t10_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t10_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t11_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t11_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t11_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t11_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t11_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t11_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t12_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t12_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t12_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t12_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t12_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t12_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t13_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t13_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t13_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t13_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t13_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t13_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t14_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t14_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t14_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t14_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t14_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t14_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t15_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t15_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t1_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t1_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t1_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t1_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t1_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t1_f6 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22c_AS_z_BW04_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t2_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t2_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t2_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t2_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t2_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t2_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t34_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t34_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t34_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t34_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t34_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t34_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t35_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t35_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t35_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t35_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t35_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t35_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t36_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t36_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t36_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t36_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t36_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t36_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t37_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t37_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t37_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t37_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t37_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t37_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t38_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t38_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t38_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t38_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t38_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t38_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t39_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t39_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t39_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t39_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t39_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t39_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t3_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t3_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t3_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t3_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t3_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t3_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t40_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t40_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t40_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t40_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t40_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t40_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t41_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t41_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t41_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t41_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t41_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t41_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t42_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t42_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t42_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t42_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t42_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t42_f6 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (+676.47) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250411 (|objective_diff|=42,678,474.65)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 46,231,677.64
  Actual scenario: 3,553,202.99
  Difference: -42,678,474.65 (-92.3%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C11_load_mono_BW01_p3
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C11_load_mono_BW02_p3
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C11_load_mono_BW03_p3
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C11_load_mono_BW04_p3
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C11b_load_zero_BW01_p4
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
    Maximum change: 976.20, mean change: 390.48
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
    Maximum change: 1.00, mean change: 0.09
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 188.00, mean change: 23.95
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 188.00, mean change: 2.39
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 0.92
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
    Maximum change: 188.00, mean change: 23.95
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 188.00, mean change: 23.95
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 5547.27, mean change: 598.48
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 0.31
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.08
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 1364 suggestions

  🟢 [LOW] C11_load_mono_BW01_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW01_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW02_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW02_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW03_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW03_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW04_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW04_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C11b_load_zero_BW01_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11b_load_zero_BW01_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C11b_load_zero_BW02_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11b_load_zero_BW02_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C11b_load_zero_BW03_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11b_load_zero_BW03_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C11b_load_zero_BW04_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11b_load_zero_BW04_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t27 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t27 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t27 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t27 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t27 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t27 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t27 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t27 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t15_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t15_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t15_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t15_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t15_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t15_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t15_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t15_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t15_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t15_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t15_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t15_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t15_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t15_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t15_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t15_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t15_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t15_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t15_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t15_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t15_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t15_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t15_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t15_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t15_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t15_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t16_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t16_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t16_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t16_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t15_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t15_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t15_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t15_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t0_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t0_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t0_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t0_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t0_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t0_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t10_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t10_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t10_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t10_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t10_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t10_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t11_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t11_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t11_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t11_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t11_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t11_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t12_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t12_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t12_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t12_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t12_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t12_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t13_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t13_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t13_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t13_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t13_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t13_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t14_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t14_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t14_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t14_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t14_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t14_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t15_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t15_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t1_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t1_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t1_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t1_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t1_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t1_f6 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22c_AS_z_BW04_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t2_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t2_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t2_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t2_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t2_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t2_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t31_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t31_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t31_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t31_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t32_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t32_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t32_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t32_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t32_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t32_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t33_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t33_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t33_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t33_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t33_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t33_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t34_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t34_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t34_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t34_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t34_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t34_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t35_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t35_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t35_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t35_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t35_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t35_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t36_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t36_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t36_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t36_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t36_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t36_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t37_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t37_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t37_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t37_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t37_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t37_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t38_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t38_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t38_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t38_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t38_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t38_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t39_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t39_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t39_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t39_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t39_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t39_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t3_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t3_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t3_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t3_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t3_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t3_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t40_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t40_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t40_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t40_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t40_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t40_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t41_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t41_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t41_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t41_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t41_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t41_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t42_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t42_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t42_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t42_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t42_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t42_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t43_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t43_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t43_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t43_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t43_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t43_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t44_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t44_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t44_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t44_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t44_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t44_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t45_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t45_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t45_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t45_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t45_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t45_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t46_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t46_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t46_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t46_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t46_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t46_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t47_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t47_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t47_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t47_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t47_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t47_f6 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (+674.92) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250410 (|objective_diff|=33,490,163.37)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 38,266,538.51
  Actual scenario: 4,776,375.15
  Difference: -33,490,163.37 (-87.5%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C22b_en_ub_BW01_t16_f3
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C22b_en_ub_BW01_t16_f5
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C22b_en_ub_BW01_t16_f7
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C22b_en_ub_BW01_t7_f3
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C22b_en_ub_BW01_t7_f5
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
    Maximum change: 1.00, mean change: 0.02
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 94.00, mean change: 13.89
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 94.00, mean change: 1.39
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
    Maximum change: 94.00, mean change: 13.89
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 94.00, mean change: 13.89
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 3126.00, mean change: 373.55
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 0.30
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.07
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 642 suggestions

  🟢 [LOW] C22b_en_ub_BW01_t16_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t16_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t16_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t16_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t16_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t16_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t7_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t7_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t7_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t7_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t7_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t7_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t16_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t16_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t16_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t16_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t16_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t16_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t17_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t17_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t17_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t17_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t17_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t17_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t5_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t5_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t5_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t5_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t5_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t5_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t7_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t7_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t7_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t7_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t7_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t7_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t16_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t16_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t16_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t16_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t16_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t16_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t17_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t17_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t17_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t17_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t17_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t17_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t5_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t5_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t5_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t5_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t5_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t5_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t7_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t7_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t7_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t7_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t7_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t7_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t16_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t16_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t16_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t16_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t16_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t16_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t17_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t17_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t17_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t17_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t17_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t17_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t5_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t5_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t5_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t5_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t5_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t5_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t7_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t7_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t7_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t7_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t7_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t7_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t16_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t16_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t32_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t32_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t32_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t32_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t7_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t7_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t16_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t16_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t17_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t17_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t32_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t32_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t32_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t32_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t5_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t5_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t7_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t7_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t16_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t16_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t17_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t17_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t32_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t32_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t32_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t32_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t5_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t5_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t7_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t7_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t0_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t0_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t0_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t0_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t0_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t0_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t10_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t10_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t10_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t10_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t10_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t10_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t11_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t11_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t11_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t11_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t11_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t11_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t12_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t12_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t12_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t12_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t12_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t12_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t13_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t13_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t13_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t13_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t13_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t13_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t14_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t14_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t14_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t14_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t14_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t14_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t15_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t15_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t16_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t16_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t16_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t16_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t16_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t16_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t17_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t17_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t17_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t17_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t17_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t17_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t1_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t1_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t1_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t1_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t1_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t1_f6 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22c_AS_z_BW04_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t2_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t2_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t2_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t2_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t2_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t2_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t32_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t32_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t32_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t32_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t33_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t33_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t33_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t33_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t33_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t33_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t34_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t34_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t34_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t34_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t34_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t34_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t35_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t35_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t35_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t35_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t35_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t35_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t36_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t36_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t36_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t36_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t36_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t36_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t37_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t37_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t37_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t37_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t37_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t37_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t38_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t38_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t38_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t38_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t38_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t38_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t39_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t39_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t39_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t39_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t39_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t39_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t3_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t3_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t3_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t3_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t3_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t3_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t40_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t40_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t40_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t40_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t40_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t40_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t41_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t41_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t41_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t41_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t41_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t41_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t42_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t42_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t42_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t42_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t42_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t42_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t43_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t43_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t43_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t43_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t43_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t43_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t44_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t44_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t44_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t44_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t44_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t44_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t45_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t45_f2 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (+528.37) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250416 (|objective_diff|=33,292,209.33)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 37,526,792.12
  Actual scenario: 4,234,582.79
  Difference: -33,292,209.33 (-88.7%)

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
    Maximum change: 1.00, mean change: 0.09
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 340.00, mean change: 62.62
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 340.00, mean change: 6.26
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 0.08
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
    Maximum change: 340.00, mean change: 62.62
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 340.00, mean change: 62.62
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 7696.80, mean change: 1472.40
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 0.85
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.09
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 1694 suggestions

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

  🟢 [LOW] C15_ramp_up_BW01_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t28 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t28 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t28 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t28 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t28 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t28 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t25 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t28 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t28 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t27 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t27 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t30 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t30 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t27 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t27 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t30 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t30 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t27 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t27 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t30 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t30 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t27 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t27 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t30 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t30 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t15_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t15_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t15_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t15_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t15_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t15_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t16_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t16_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t16_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t16_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t16_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t16_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t17_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t17_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t17_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t17_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t17_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t17_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t15_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t15_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t15_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t15_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t15_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t15_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t16_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t16_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t16_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t16_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t16_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t16_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t17_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t17_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t17_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t17_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t17_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t17_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t15_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t15_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t15_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t15_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t15_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t15_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t16_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t16_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t16_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t16_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t16_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t16_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t17_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t17_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t17_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t17_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t17_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t17_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t15_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t15_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t15_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t15_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t15_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t15_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t16_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t16_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t16_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t16_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t16_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t16_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t17_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t17_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t17_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t17_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t17_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t17_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t15_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t15_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t16_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t16_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t16_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t16_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t16_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t16_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t17_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t17_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t17_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t17_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t17_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t17_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t15_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t15_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t16_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t16_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t16_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t16_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t16_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t16_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t17_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t17_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t17_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t17_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t17_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t17_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t15_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t15_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t16_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t16_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t16_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t16_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t16_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t16_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t17_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t17_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t17_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t17_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t17_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t17_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t0_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t0_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t0_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t0_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t0_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t0_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t10_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t10_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t10_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t10_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t10_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t10_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t11_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t11_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t11_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t11_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t11_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t11_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t12_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t12_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t12_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t12_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t12_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t12_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t13_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t13_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t13_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t13_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t13_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t13_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t14_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t14_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t14_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t14_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t14_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t14_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t15_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t15_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t16_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t16_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t16_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t16_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t16_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t16_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t17_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t17_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t17_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t17_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t17_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t17_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t1_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t1_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t1_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t1_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t1_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t1_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t2_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t2_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t2_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t2_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t2_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t2_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t33_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t33_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t33_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t33_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t33_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t33_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t34_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t34_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t34_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t34_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t34_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t34_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t35_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t35_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t35_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t35_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t35_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t35_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t36_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t36_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t36_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t36_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t36_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t36_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t37_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t37_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t37_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t37_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t37_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t37_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t38_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t38_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t38_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t38_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t38_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t38_f6 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (+525.11) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250409 (|objective_diff|=23,041,257.62)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 39,831,908.82
  Actual scenario: 16,790,651.19
  Difference: -23,041,257.62 (-57.9%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C15_ramp_up_BW01_t29
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C15_ramp_up_BW02_t29
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C15_ramp_up_BW03_t29
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C15_ramp_up_BW04_t29
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C16_ramp_dn_BW01_t23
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
    Maximum change: 236.00, mean change: 9.66
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 515.00, mean change: 45.48
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 236.00, mean change: 0.97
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
    Maximum change: 375.00, mean change: 45.64
    Dominant constraint: unknown (contribution 0.0%)

  Q_off_t:
    Maximum change: 236.00, mean change: 9.66
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 311.00, mean change: 36.57
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 6699.53, mean change: 864.12
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 0.36
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.03
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 860 suggestions

  🟢 [LOW] C15_ramp_up_BW01_t29 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t29 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t29 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t29 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t29 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t29 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t29 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t29 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t17_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t17_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t17_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t17_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t23_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t23_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t23_f5 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22c_AS_z_BW02_t16_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t16_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t16_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t16_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t17_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t17_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t17_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t17_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t23_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t16_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t16_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t16_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t16_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t17_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t17_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t17_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t17_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t23_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t16_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t16_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t16_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t16_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t17_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t17_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t17_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t17_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t23_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW01_t20_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW01_t20_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW01_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW01_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW02_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW02_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW03_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW03_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW04_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW04_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t29_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t29_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t29_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t29_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW01_t32_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW01_t32_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t29_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t29_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t29_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t29_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW02_t32_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW02_t32_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t29_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t29_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t29_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t29_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW03_t32_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW03_t32_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t29_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t29_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t29_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t29_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C23_raise_ramp_BW04_t32_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_raise_ramp_BW04_t32_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW01_t17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW01_t17 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW02_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW02_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW02_t17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW02_t17 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW03_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW03_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW03_t17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW03_t17 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW04_t16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW04_t16 moderately to leave buffer against forecast error

  🟢 [LOW] C24_raise_coopt_BW04_t17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C24_raise_coopt_BW04_t17 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW02_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW02_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW02_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW02_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW03_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW03_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW03_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW03_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW04_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW04_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C25_lower_coopt_BW04_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C25_lower_coopt_BW04_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t23_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t23_p5 moderately to leave buffer against forecast error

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

  🟢 [LOW] C3a_load_accept_BW01_t24_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t24_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t24_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t24_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t24_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t24_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t24_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t24_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t24_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t24_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t26_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t26_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t26_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t26_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t26_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t26_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t26_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t26_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t26_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t26_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t23_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t23_p5 moderately to leave buffer against forecast error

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

  🟢 [LOW] C3a_load_accept_BW02_t24_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t24_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t24_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t24_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t24_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t24_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t24_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t24_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t24_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t24_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t26_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t26_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t26_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t26_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t26_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t26_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t26_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t26_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t26_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t26_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t23_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t23_p5 moderately to leave buffer against forecast error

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

  🟢 [LOW] C3a_load_accept_BW03_t24_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t24_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t24_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t24_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t24_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t24_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t24_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t24_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t24_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t24_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t26_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t26_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t26_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t26_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t26_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t26_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t26_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t26_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t26_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t26_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t23_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t23_p5 moderately to leave buffer against forecast error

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

  🟢 [LOW] C3a_load_accept_BW04_t24_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t24_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t24_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t24_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t24_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t24_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t24_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t24_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t24_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t24_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t26_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t26_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t26_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t26_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t26_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t26_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t26_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t26_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t26_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t26_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW01_t27_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW01_t27_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW01_t27_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW01_t27_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW01_t27_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW01_t27_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW02_t27_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW02_t27_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW02_t27_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW02_t27_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW02_t27_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW02_t27_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW03_t27_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW03_t27_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW03_t27_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW03_t27_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW03_t27_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW03_t27_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW04_t27_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW04_t27_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW04_t27_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW04_t27_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW04_t27_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW04_t27_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C4a_self_lb_BW02_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4a_self_lb_BW02_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C4a_self_lb_BW02_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4a_self_lb_BW02_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C4a_self_lb_BW02_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4a_self_lb_BW02_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C4a_self_lb_BW03_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4a_self_lb_BW03_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C4a_self_lb_BW03_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4a_self_lb_BW03_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C4a_self_lb_BW03_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4a_self_lb_BW03_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C4a_self_lb_BW04_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4a_self_lb_BW04_t18 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (+362.28) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250407 (|objective_diff|=21,756,701.94)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 33,175,314.71
  Actual scenario: 11,418,612.77
  Difference: -21,756,701.94 (-65.6%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C16_ramp_dn_BW01_t18
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C16_ramp_dn_BW02_t18
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C16_ramp_dn_BW03_t18
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C16_ramp_dn_BW04_t18
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C22b_en_ub_BW01_t0_f2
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
    Maximum change: 1.00, mean change: 0.07
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 135.00, mean change: 12.53
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 135.00, mean change: 1.25
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 0.89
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
    Maximum change: 135.00, mean change: 12.53
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 135.00, mean change: 12.53
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 4292.10, mean change: 320.98
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 0.30
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.06
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 1010 suggestions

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

  🟢 [LOW] C22b_en_ub_BW01_t10_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t10_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t10_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t10_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t10_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t10_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t10_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t10_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t10_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t10_f7 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22b_en_ub_BW01_t13_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t13_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t13_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t13_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t13_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t13_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t13_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t13_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t13_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t13_f7 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22b_en_ub_BW01_t35_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t35_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t35_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t35_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t35_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t35_f6 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22b_en_ub_BW01_t46_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t46_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t46_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t46_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t46_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t46_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t47_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t47_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t47_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t47_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t47_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t47_f6 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22b_en_ub_BW02_t10_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t10_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t10_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t10_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t10_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t10_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t10_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t10_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t10_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t10_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t10_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t10_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t13_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t13_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t13_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t13_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t13_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t13_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t13_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t13_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t13_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t13_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t13_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t13_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t9_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t9_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t9_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t9_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t9_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t9_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t9_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t9_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t9_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t9_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t9_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t9_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t10_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t10_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t10_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t10_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t10_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t10_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t10_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t10_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t10_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t10_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t10_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t10_f7 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22b_en_ub_BW03_t9_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t9_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t9_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t9_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t9_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t9_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t9_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t9_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t9_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t9_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t9_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t9_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t10_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t10_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t10_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t10_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t10_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t10_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t10_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t10_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t10_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t10_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t10_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t10_f7 moderately to leave buffer against forecast error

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

  🟢 [LOW] C22b_en_ub_BW04_t9_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t9_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t9_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t9_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t9_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t9_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t9_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t9_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t9_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t9_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t9_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t9_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW01_t17_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW01_t17_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C23_lower_ramp_BW01_t17_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C23_lower_ramp_BW01_t17_f5 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (+345.21) and is the main trigger of constraint sensitivity

[Top 150 Constraint Attribution Report Across Remaining Periods]
  Aggregated from 24 remaining periods; showing top 150 of 65252 constraints by average sensitivity.

  [1] C13_load_floor_BW02_p8
    Average sensitivity: 0.326 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.625, slack_max_ratio=4327137.513, slack_mean_ratio=4327137.513
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [2] C13_load_floor_BW03_p8
    Average sensitivity: 0.326 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.625, slack_max_ratio=4327137.513, slack_mean_ratio=4327137.513
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [3] C13_load_floor_BW04_p8
    Average sensitivity: 0.326 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.625, slack_max_ratio=4327137.513, slack_mean_ratio=4327137.513
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [4] C13_load_floor_BW02_p9
    Average sensitivity: 0.315 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.542, slack_max_ratio=3691171.093, slack_mean_ratio=3691171.093
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [5] C13_load_floor_BW03_p9
    Average sensitivity: 0.315 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.542, slack_max_ratio=3691171.093, slack_mean_ratio=3691171.093
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [6] C13_load_floor_BW04_p9
    Average sensitivity: 0.315 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.542, slack_max_ratio=3691171.093, slack_mean_ratio=3691171.093
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [7] C13_load_floor_BW01_p8
    Average sensitivity: 0.308 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.542, slack_max_ratio=3644365.980, slack_mean_ratio=3644365.980
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [8] C13_load_floor_BW01_p9
    Average sensitivity: 0.308 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.542, slack_max_ratio=3644365.980, slack_mean_ratio=3644365.980
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [9] C13_load_floor_BW02_p7
    Average sensitivity: 0.296 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.542, slack_max_ratio=3876310.055, slack_mean_ratio=3876310.055
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [10] C13_load_floor_BW03_p7
    Average sensitivity: 0.296 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.542, slack_max_ratio=3876310.055, slack_mean_ratio=3876310.055
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [11] C13_load_floor_BW04_p7
    Average sensitivity: 0.296 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.542, slack_max_ratio=3876310.055, slack_mean_ratio=3876310.055
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [12] C3c_load_price_clear_BW01_t37_p8
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.980, slack_mean_ratio=0.980
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [13] C3c_load_price_clear_BW01_t37_p9
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.980, slack_mean_ratio=0.980
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [14] C3c_load_price_clear_BW01_t37_p7
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.980, slack_mean_ratio=0.980
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [15] C3c_load_price_clear_BW01_t37_p6
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.980, slack_mean_ratio=0.980
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [16] C3c_load_price_clear_BW02_t37_p8
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.980, slack_mean_ratio=0.980
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [17] C3c_load_price_clear_BW03_t37_p8
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.980, slack_mean_ratio=0.980
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [18] C3c_load_price_clear_BW04_t37_p8
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.980, slack_mean_ratio=0.980
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [19] C3c_load_price_clear_BW02_t37_p9
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.980, slack_mean_ratio=0.980
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [20] C3c_load_price_clear_BW03_t37_p9
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.980, slack_mean_ratio=0.980
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [21] C3c_load_price_clear_BW04_t37_p9
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.980, slack_mean_ratio=0.980
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [22] C3c_load_price_clear_BW02_t37_p7
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.980, slack_mean_ratio=0.980
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [23] C3c_load_price_clear_BW03_t37_p7
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.980, slack_mean_ratio=0.980
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [24] C3c_load_price_clear_BW04_t37_p7
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.980, slack_mean_ratio=0.980
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [25] C3c_load_price_clear_BW02_t37_p6
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.980, slack_mean_ratio=0.980
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [26] C3c_load_price_clear_BW03_t37_p6
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.980, slack_mean_ratio=0.980
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [27] C3c_load_price_clear_BW04_t37_p6
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.980, slack_mean_ratio=0.980
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [28] C3c_load_price_clear_BW01_t37_p5
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.980, slack_mean_ratio=0.980
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [29] C3c_load_price_clear_BW02_t37_p5
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.980, slack_mean_ratio=0.980
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [30] C3c_load_price_clear_BW03_t37_p5
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.980, slack_mean_ratio=0.980
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [31] C3c_load_price_clear_BW04_t37_p5
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.980, slack_mean_ratio=0.980
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [32] C3c_load_price_clear_BW01_t38_p8
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.979, slack_mean_ratio=0.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [33] C3c_load_price_clear_BW01_t38_p9
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.979, slack_mean_ratio=0.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [34] C3c_load_price_clear_BW01_t38_p7
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.979, slack_mean_ratio=0.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [35] C3c_load_price_clear_BW02_t38_p8
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.979, slack_mean_ratio=0.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [36] C3c_load_price_clear_BW03_t38_p8
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.979, slack_mean_ratio=0.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [37] C3c_load_price_clear_BW04_t38_p8
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.979, slack_mean_ratio=0.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [38] C3c_load_price_clear_BW02_t38_p9
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.979, slack_mean_ratio=0.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [39] C3c_load_price_clear_BW03_t38_p9
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.979, slack_mean_ratio=0.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [40] C3c_load_price_clear_BW04_t38_p9
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.979, slack_mean_ratio=0.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [41] C3c_load_price_clear_BW02_t38_p7
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.979, slack_mean_ratio=0.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [42] C3c_load_price_clear_BW03_t38_p7
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.979, slack_mean_ratio=0.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [43] C3c_load_price_clear_BW04_t38_p7
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.979, slack_mean_ratio=0.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [44] C3c_load_price_clear_BW01_t38_p6
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.979, slack_mean_ratio=0.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [45] C3c_load_price_clear_BW02_t38_p6
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.979, slack_mean_ratio=0.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [46] C3c_load_price_clear_BW03_t38_p6
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.979, slack_mean_ratio=0.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [47] C3c_load_price_clear_BW04_t38_p6
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.979, slack_mean_ratio=0.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [48] C3c_load_price_clear_BW01_t37_p4
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.979, slack_mean_ratio=0.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [49] C3c_load_price_clear_BW02_t37_p4
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.979, slack_mean_ratio=0.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [50] C3c_load_price_clear_BW03_t37_p4
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.979, slack_mean_ratio=0.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [51] C3c_load_price_clear_BW04_t37_p4
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.979, slack_mean_ratio=0.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [52] C3c_load_price_clear_BW01_t38_p5
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.979, slack_mean_ratio=0.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [53] C3c_load_price_clear_BW02_t38_p5
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.979, slack_mean_ratio=0.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [54] C3c_load_price_clear_BW03_t38_p5
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.979, slack_mean_ratio=0.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [55] C3c_load_price_clear_BW04_t38_p5
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.979, slack_mean_ratio=0.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [56] C3c_load_price_clear_BW01_t37_p3
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.979, slack_mean_ratio=0.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [57] C3c_load_price_clear_BW02_t37_p3
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.979, slack_mean_ratio=0.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [58] C3c_load_price_clear_BW03_t37_p3
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.979, slack_mean_ratio=0.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [59] C3c_load_price_clear_BW04_t37_p3
    Average sensitivity: 0.294 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.979, slack_mean_ratio=0.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [60] C3c_load_price_clear_BW01_t38_p4
    Average sensitivity: 0.293 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.975, slack_mean_ratio=0.975
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [61] C3c_load_price_clear_BW02_t38_p4
    Average sensitivity: 0.293 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.975, slack_mean_ratio=0.975
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [62] C3c_load_price_clear_BW03_t38_p4
    Average sensitivity: 0.293 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.975, slack_mean_ratio=0.975
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [63] C3c_load_price_clear_BW04_t38_p4
    Average sensitivity: 0.293 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.975, slack_mean_ratio=0.975
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [64] C3c_load_price_clear_BW01_t38_p3
    Average sensitivity: 0.292 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.975, slack_mean_ratio=0.975
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [65] C3c_load_price_clear_BW02_t38_p3
    Average sensitivity: 0.292 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.975, slack_mean_ratio=0.975
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [66] C3c_load_price_clear_BW03_t38_p3
    Average sensitivity: 0.292 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.975, slack_mean_ratio=0.975
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [67] C3c_load_price_clear_BW04_t38_p3
    Average sensitivity: 0.292 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.975, slack_mean_ratio=0.975
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [68] C3c_load_price_clear_BW01_t37_p0
    Average sensitivity: 0.292 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.975, slack_mean_ratio=0.975
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [69] C3c_load_price_clear_BW01_t37_p1
    Average sensitivity: 0.292 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.975, slack_mean_ratio=0.975
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [70] C3c_load_price_clear_BW01_t37_p2
    Average sensitivity: 0.292 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.975, slack_mean_ratio=0.975
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [71] C3c_load_price_clear_BW02_t37_p0
    Average sensitivity: 0.292 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.975, slack_mean_ratio=0.975
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [72] C3c_load_price_clear_BW02_t37_p1
    Average sensitivity: 0.292 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.975, slack_mean_ratio=0.975
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [73] C3c_load_price_clear_BW02_t37_p2
    Average sensitivity: 0.292 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.975, slack_mean_ratio=0.975
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [74] C3c_load_price_clear_BW03_t37_p0
    Average sensitivity: 0.292 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.975, slack_mean_ratio=0.975
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [75] C3c_load_price_clear_BW03_t37_p1
    Average sensitivity: 0.292 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.975, slack_mean_ratio=0.975
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [76] C3c_load_price_clear_BW03_t37_p2
    Average sensitivity: 0.292 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.975, slack_mean_ratio=0.975
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [77] C3c_load_price_clear_BW04_t37_p0
    Average sensitivity: 0.292 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.975, slack_mean_ratio=0.975
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [78] C3c_load_price_clear_BW04_t37_p1
    Average sensitivity: 0.292 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.975, slack_mean_ratio=0.975
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [79] C3c_load_price_clear_BW04_t37_p2
    Average sensitivity: 0.292 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.975, slack_mean_ratio=0.975
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [80] C25_lower_coopt_BW04_t31
    Average sensitivity: 0.292 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.708, slack_max_ratio=180458333.456, slack_mean_ratio=180458333.456
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [81] C3c_load_price_clear_BW01_t38_p0
    Average sensitivity: 0.292 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.972, slack_mean_ratio=0.972
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [82] C3c_load_price_clear_BW01_t38_p1
    Average sensitivity: 0.292 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.972, slack_mean_ratio=0.972
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [83] C3c_load_price_clear_BW01_t38_p2
    Average sensitivity: 0.292 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.972, slack_mean_ratio=0.972
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [84] C3c_load_price_clear_BW02_t38_p0
    Average sensitivity: 0.292 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.972, slack_mean_ratio=0.972
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [85] C3c_load_price_clear_BW02_t38_p1
    Average sensitivity: 0.292 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.972, slack_mean_ratio=0.972
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [86] C3c_load_price_clear_BW02_t38_p2
    Average sensitivity: 0.292 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.972, slack_mean_ratio=0.972
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [87] C3c_load_price_clear_BW03_t38_p0
    Average sensitivity: 0.292 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.972, slack_mean_ratio=0.972
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [88] C3c_load_price_clear_BW03_t38_p1
    Average sensitivity: 0.292 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.972, slack_mean_ratio=0.972
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [89] C3c_load_price_clear_BW03_t38_p2
    Average sensitivity: 0.292 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.972, slack_mean_ratio=0.972
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [90] C3c_load_price_clear_BW04_t38_p0
    Average sensitivity: 0.292 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.972, slack_mean_ratio=0.972
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [91] C3c_load_price_clear_BW04_t38_p1
    Average sensitivity: 0.292 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.972, slack_mean_ratio=0.972
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [92] C3c_load_price_clear_BW04_t38_p2
    Average sensitivity: 0.292 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.972, slack_mean_ratio=0.972
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [93] C25_lower_coopt_BW02_t31
    Average sensitivity: 0.291 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.708, slack_max_ratio=181083333.454, slack_mean_ratio=181083333.454
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [94] C25_lower_coopt_BW03_t31
    Average sensitivity: 0.291 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.708, slack_max_ratio=181083333.454, slack_mean_ratio=181083333.454
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [95] C22b_en_ub_BW04_t16_f3
    Average sensitivity: 0.290 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=22958334.108, slack_mean_ratio=22958334.108
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [96] C22b_en_ub_BW04_t16_f5
    Average sensitivity: 0.290 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=22958334.108, slack_mean_ratio=22958334.108
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [97] C22b_en_ub_BW04_t16_f7
    Average sensitivity: 0.290 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=22958334.108, slack_mean_ratio=22958334.108
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [98] C3c_load_price_clear_BW01_t36_p5
    Average sensitivity: 0.289 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.962, slack_mean_ratio=0.962
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [99] C3c_load_price_clear_BW02_t36_p5
    Average sensitivity: 0.289 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.962, slack_mean_ratio=0.962
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [100] C3c_load_price_clear_BW03_t36_p5
    Average sensitivity: 0.289 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.962, slack_mean_ratio=0.962
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [101] C3c_load_price_clear_BW04_t36_p5
    Average sensitivity: 0.289 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.962, slack_mean_ratio=0.962
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [102] C3c_load_price_clear_BW01_t36_p8
    Average sensitivity: 0.288 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.961, slack_mean_ratio=0.961
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [103] C3c_load_price_clear_BW01_t36_p9
    Average sensitivity: 0.288 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.961, slack_mean_ratio=0.961
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [104] C3c_load_price_clear_BW01_t36_p7
    Average sensitivity: 0.288 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.961, slack_mean_ratio=0.961
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [105] C3c_load_price_clear_BW02_t36_p8
    Average sensitivity: 0.288 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.961, slack_mean_ratio=0.961
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [106] C3c_load_price_clear_BW03_t36_p8
    Average sensitivity: 0.288 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.961, slack_mean_ratio=0.961
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [107] C3c_load_price_clear_BW04_t36_p8
    Average sensitivity: 0.288 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.961, slack_mean_ratio=0.961
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [108] C3c_load_price_clear_BW02_t36_p9
    Average sensitivity: 0.288 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.961, slack_mean_ratio=0.961
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [109] C3c_load_price_clear_BW03_t36_p9
    Average sensitivity: 0.288 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.961, slack_mean_ratio=0.961
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [110] C3c_load_price_clear_BW04_t36_p9
    Average sensitivity: 0.288 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.961, slack_mean_ratio=0.961
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [111] C3c_load_price_clear_BW02_t36_p7
    Average sensitivity: 0.288 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.961, slack_mean_ratio=0.961
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [112] C3c_load_price_clear_BW03_t36_p7
    Average sensitivity: 0.288 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.961, slack_mean_ratio=0.961
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [113] C3c_load_price_clear_BW04_t36_p7
    Average sensitivity: 0.288 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.961, slack_mean_ratio=0.961
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [114] C3c_load_price_clear_BW01_t36_p6
    Average sensitivity: 0.288 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.961, slack_mean_ratio=0.961
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [115] C3c_load_price_clear_BW02_t36_p6
    Average sensitivity: 0.288 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.961, slack_mean_ratio=0.961
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [116] C3c_load_price_clear_BW03_t36_p6
    Average sensitivity: 0.288 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.961, slack_mean_ratio=0.961
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [117] C3c_load_price_clear_BW04_t36_p6
    Average sensitivity: 0.288 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.961, slack_mean_ratio=0.961
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [118] C13_load_floor_BW01_p7
    Average sensitivity: 0.288 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.542, slack_max_ratio=3829504.941, slack_mean_ratio=3829504.941
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [119] C22a_en_lb_BW04_t18_f6
    Average sensitivity: 0.287 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=0.880, slack_mean_ratio=0.880
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [120] C3c_load_price_clear_BW01_t36_p4
    Average sensitivity: 0.286 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.954, slack_mean_ratio=0.954
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [121] C3c_load_price_clear_BW02_t36_p4
    Average sensitivity: 0.286 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.954, slack_mean_ratio=0.954
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [122] C3c_load_price_clear_BW03_t36_p4
    Average sensitivity: 0.286 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.954, slack_mean_ratio=0.954
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [123] C3c_load_price_clear_BW04_t36_p4
    Average sensitivity: 0.286 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.954, slack_mean_ratio=0.954
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [124] C3c_load_price_clear_BW02_t36_p3
    Average sensitivity: 0.286 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.954, slack_mean_ratio=0.954
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [125] C3c_load_price_clear_BW03_t36_p3
    Average sensitivity: 0.286 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.954, slack_mean_ratio=0.954
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [126] C3c_load_price_clear_BW04_t36_p3
    Average sensitivity: 0.286 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.954, slack_mean_ratio=0.954
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [127] C3c_load_price_clear_BW01_t36_p3
    Average sensitivity: 0.286 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.954, slack_mean_ratio=0.954
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [128] C3c_load_price_clear_BW01_t36_p0
    Average sensitivity: 0.286 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.954, slack_mean_ratio=0.954
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [129] C3c_load_price_clear_BW01_t36_p1
    Average sensitivity: 0.286 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.954, slack_mean_ratio=0.954
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [130] C3c_load_price_clear_BW01_t36_p2
    Average sensitivity: 0.286 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.954, slack_mean_ratio=0.954
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [131] C3c_load_price_clear_BW02_t36_p0
    Average sensitivity: 0.286 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.954, slack_mean_ratio=0.954
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [132] C3c_load_price_clear_BW02_t36_p1
    Average sensitivity: 0.286 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.954, slack_mean_ratio=0.954
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [133] C3c_load_price_clear_BW02_t36_p2
    Average sensitivity: 0.286 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.954, slack_mean_ratio=0.954
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [134] C3c_load_price_clear_BW03_t36_p0
    Average sensitivity: 0.286 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.954, slack_mean_ratio=0.954
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [135] C3c_load_price_clear_BW03_t36_p1
    Average sensitivity: 0.286 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.954, slack_mean_ratio=0.954
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [136] C3c_load_price_clear_BW03_t36_p2
    Average sensitivity: 0.286 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.954, slack_mean_ratio=0.954
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [137] C3c_load_price_clear_BW04_t36_p0
    Average sensitivity: 0.286 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.954, slack_mean_ratio=0.954
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [138] C3c_load_price_clear_BW04_t36_p1
    Average sensitivity: 0.286 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.954, slack_mean_ratio=0.954
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [139] C3c_load_price_clear_BW04_t36_p2
    Average sensitivity: 0.286 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.954, slack_mean_ratio=0.954
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [140] C22b_en_ub_BW01_t15_f3
    Average sensitivity: 0.285 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=22625000.759, slack_mean_ratio=22625000.759
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [141] C22b_en_ub_BW01_t15_f5
    Average sensitivity: 0.285 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=22625000.759, slack_mean_ratio=22625000.759
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [142] C22b_en_ub_BW01_t15_f7
    Average sensitivity: 0.285 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=22625000.759, slack_mean_ratio=22625000.759
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [143] C4a_self_lb_BW04_t31
    Average sensitivity: 0.285 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.708, slack_max_ratio=211625000.099, slack_mean_ratio=211625000.099
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [144] C6a_QE_lb_BW04_t31
    Average sensitivity: 0.285 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.708, slack_max_ratio=211625000.099, slack_mean_ratio=211625000.099
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [145] C4a_self_lb_BW02_t31
    Average sensitivity: 0.284 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.708, slack_max_ratio=212250000.097, slack_mean_ratio=212250000.097
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [146] C4a_self_lb_BW03_t31
    Average sensitivity: 0.284 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.708, slack_max_ratio=212250000.097, slack_mean_ratio=212250000.097
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [147] C6a_QE_lb_BW02_t31
    Average sensitivity: 0.284 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.708, slack_max_ratio=212250000.097, slack_mean_ratio=212250000.097
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [148] C6a_QE_lb_BW03_t31
    Average sensitivity: 0.284 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.708, slack_max_ratio=212250000.097, slack_mean_ratio=212250000.097
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [149] C3d_off_price_clear_BW02_t36_p6
    Average sensitivity: 0.284 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.945, slack_mean_ratio=0.945
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

  [150] C3d_off_price_clear_BW02_t36_p7
    Average sensitivity: 0.284 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 5,778,379.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.945, slack_mean_ratio=0.945
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250417', '20250428', '20250406', '20250424', '20250429']

============================================================
