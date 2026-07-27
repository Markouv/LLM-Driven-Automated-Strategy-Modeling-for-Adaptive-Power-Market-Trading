
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (31 periods)
  20250301: objective_diff=-4,414.68, top_constraint=R162, worst_forecast=P_E_hat
  20250302: objective_diff=-3,624.76, top_constraint=R164, worst_forecast=P_E_hat
  20250303: objective_diff=+127.64, top_constraint=R157, worst_forecast=P_E_hat
  20250304: objective_diff=-5,632.89, top_constraint=R160, worst_forecast=P_E_hat
  20250305: objective_diff=+1,189.80, top_constraint=R162, worst_forecast=P_E_hat
  20250306: objective_diff=+751.13, top_constraint=R154, worst_forecast=P_E_hat
  20250307: objective_diff=+179.17, top_constraint=R411, worst_forecast=P_E_hat
  20250308: objective_diff=-4,976.62, top_constraint=R143, worst_forecast=P_E_hat
  20250309: objective_diff=-3,376.54, top_constraint=R147, worst_forecast=P_E_hat
  20250310: objective_diff=-2,845.09, top_constraint=R141, worst_forecast=P_E_hat
  20250311: objective_diff=-1,970.50, top_constraint=R542, worst_forecast=P_E_hat
  20250312: objective_diff=-2,186.61, top_constraint=R706, worst_forecast=P_E_hat
  20250313: objective_diff=+1,529.87, top_constraint=R706, worst_forecast=P_E_hat
  20250314: objective_diff=-487.75, top_constraint=R420, worst_forecast=P_E_hat
  20250315: objective_diff=+4,392.34, top_constraint=R708, worst_forecast=P_E_hat
  20250316: objective_diff=-6,711.68, top_constraint=R380, worst_forecast=P_E_hat
  20250317: objective_diff=-2,504.60, top_constraint=R155, worst_forecast=P_E_hat
  20250318: objective_diff=-4,381.42, top_constraint=R135, worst_forecast=P_E_hat
  20250319: objective_diff=-1,028.29, top_constraint=R418, worst_forecast=P_E_hat
  20250320: objective_diff=-1,773.27, top_constraint=R151, worst_forecast=P_E_hat
  20250321: objective_diff=+2,928.07, top_constraint=R147, worst_forecast=P_E_hat
  20250322: objective_diff=+2,420.41, top_constraint=R707, worst_forecast=P_E_hat
  20250323: objective_diff=-1,876.14, top_constraint=R152, worst_forecast=P_E_hat
  20250324: objective_diff=+1,808.69, top_constraint=R480, worst_forecast=P_E_hat
  20250325: objective_diff=-2,225.64, top_constraint=R115, worst_forecast=P_E_hat
  20250326: objective_diff=-718.00, top_constraint=R111, worst_forecast=P_E_hat
  20250327: objective_diff=-965.27, top_constraint=R159, worst_forecast=P_E_hat
  20250328: objective_diff=+272.23, top_constraint=R612, worst_forecast=P_E_hat
  20250329: objective_diff=-1,122.23, top_constraint=R470, worst_forecast=P_E_hat
  20250330: objective_diff=-4,724.78, top_constraint=R420, worst_forecast=P_E_hat
  20250331: objective_diff=-3,871.58, top_constraint=R145, worst_forecast=P_E_hat

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[High-Frequency Sensitive Constraints Across Periods] (31 periods)

[Objective Difference Statistics]
  Mean: -1478.03
  Standard deviation: 2673.64
  Max: +4392.34
  Min: -6711.68

[Batch Forecast Bias Summary]
  P_E_hat: avg_MAE=36.11, avg_RMSE=41.03, avg_MBE=-33.67, normal_ratio=0.48, heavy_tail_ratio=1.00, 

[Pooled Forecast-vs-Actual Statistical Analysis Across All Periods]

[Forecast Error Statistics]
  P_E_hat: MAE=36.11, bias=-33.67, MAPE=96.1%

[Forecast-vs-Actual Bias Statistical Analysis]
  Features analyzed: 1
  Worst feature by RMSE: P_E_hat (RMSE=41.66)
  Non-normal features: ['P_E_hat']
  Heavy-tail features: ['P_E_hat']
  Unreliable features: ['P_E_hat']
  Showing top 1 of 1 feature bias reports

  [Feature] P_E_hat
    Accuracy: MAE=36.11, RMSE=41.66, MAPE=96.08%, MBE=-33.67, R2=0.970
    Distribution: std=24.54, skew=-0.07, kurtosis=+4.40, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-70.81, P50=-34.12, P95=2.91, heavy_tail=True (extreme_ratio=20.43%)
    Temporal: serial_corr=True, trend=改善 (-46.33)
    Conditional: high_vol_mape=0.00%, calm_mape=96.08%, direction_acc=80.17%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

[Batch Summary Rows]

  Period: 20250301
    objective_pred: 17672
    objective_true: 13257.3
    objective_diff: -4414.68
    objective_diff_pct: -24.98
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R162
    top_sensitivity_score: 0.383
    total_binding_change: 61
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 48.35
    overall_diagnosis: P_E_hat has the largest systematic bias (-44.96) and is the main trigger of constraint sensitivity
    top1_constraint: R162
    top1_sensitivity: 0.382556
    top1_binding_change: 1
    top1_dual_max_change: 5.63905
    top2_constraint: R154
    top2_sensitivity: 0.381396
    top2_binding_change: 1
    top2_dual_max_change: 5.34905
    top3_constraint: R152
    top3_sensitivity: 0.379122
    top3_binding_change: 1
    top3_dual_max_change: 4.78041

  Period: 20250302
    objective_pred: 11329.5
    objective_true: 7704.77
    objective_diff: -3624.76
    objective_diff_pct: -31.99
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R164
    top_sensitivity_score: 0.379
    total_binding_change: 86
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 33.82
    overall_diagnosis: P_E_hat has the largest systematic bias (-33.58) and is the main trigger of constraint sensitivity
    top1_constraint: R164
    top1_sensitivity: 0.379182
    top1_binding_change: 1
    top1_dual_max_change: 4.79562
    top2_constraint: R156
    top2_sensitivity: 0.370772
    top2_binding_change: 1
    top2_dual_max_change: 2.69312
    top3_constraint: R158
    top3_sensitivity: 0.370032
    top3_binding_change: 1
    top3_dual_max_change: 2.50812

  Period: 20250303
    objective_pred: 13989.7
    objective_true: 14117.3
    objective_diff: 127.64
    objective_diff_pct: 0.91
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R157
    top_sensitivity_score: 0.384
    total_binding_change: 124
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 48.33
    overall_diagnosis: P_E_hat has the largest systematic bias (-48.33) and is the main trigger of constraint sensitivity
    top1_constraint: R157
    top1_sensitivity: 0.384323
    top1_binding_change: 1
    top1_dual_max_change: 6.08063
    top2_constraint: R150
    top2_sensitivity: 0.374321
    top2_binding_change: 1
    top2_dual_max_change: 3.58017
    top3_constraint: R138
    top3_sensitivity: 0.372437
    top3_binding_change: 1
    top3_dual_max_change: 3.10934

  Period: 20250304
    objective_pred: 19358.5
    objective_true: 13725.6
    objective_diff: -5632.89
    objective_diff_pct: -29.1
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R160
    top_sensitivity_score: 0.385
    total_binding_change: 129
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 44.85
    overall_diagnosis: P_E_hat has the largest systematic bias (-41.12) and is the main trigger of constraint sensitivity
    top1_constraint: R160
    top1_sensitivity: 0.384854
    top1_binding_change: 1
    top1_dual_max_change: 6.21362
    top2_constraint: R148
    top2_sensitivity: 0.378698
    top2_binding_change: 1
    top2_dual_max_change: 4.67461
    top3_constraint: R146
    top3_sensitivity: 0.377338
    top3_binding_change: 1
    top3_dual_max_change: 4.33461

  Period: 20250305
    objective_pred: 15092.4
    objective_true: 16282.2
    objective_diff: 1189.8
    objective_diff_pct: 7.88
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R162
    top_sensitivity_score: 0.374
    total_binding_change: 78
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 34.05
    overall_diagnosis: P_E_hat has the largest systematic bias (-30.59) and is the main trigger of constraint sensitivity
    top1_constraint: R162
    top1_sensitivity: 0.37363
    top1_binding_change: 1
    top1_dual_max_change: 3.4075
    top2_constraint: R164
    top2_sensitivity: 0.369444
    top2_binding_change: 1
    top2_dual_max_change: 2.36104
    top3_constraint: R163
    top3_sensitivity: 0.364821
    top3_binding_change: 1
    top3_dual_max_change: 1.20537

  Period: 20250306
    objective_pred: 13662.4
    objective_true: 14413.5
    objective_diff: 751.13
    objective_diff_pct: 5.5
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R154
    top_sensitivity_score: 0.369
    total_binding_change: 73
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 27.95
    overall_diagnosis: P_E_hat has the largest systematic bias (-27.19) and is the main trigger of constraint sensitivity
    top1_constraint: R154
    top1_sensitivity: 0.369491
    top1_binding_change: 1
    top1_dual_max_change: 2.37277
    top2_constraint: R156
    top2_sensitivity: 0.368504
    top2_binding_change: 1
    top2_dual_max_change: 2.12611
    top3_constraint: R162
    top3_sensitivity: 0.364575
    top3_binding_change: 1
    top3_dual_max_change: 1.14378

  Period: 20250307
    objective_pred: 11076.5
    objective_true: 11255.7
    objective_diff: 179.17
    objective_diff_pct: 1.62
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R411
    top_sensitivity_score: 0.372
    total_binding_change: 54
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 27.42
    overall_diagnosis: P_E_hat has the largest systematic bias (-24.63) and is the main trigger of constraint sensitivity
    top1_constraint: R411
    top1_sensitivity: 0.371859
    top1_binding_change: 1
    top1_dual_max_change: 2.96465
    top2_constraint: R479
    top2_sensitivity: 0.369264
    top2_binding_change: 1
    top2_dual_max_change: 2.31601
    top3_constraint: R160
    top3_sensitivity: 0.368263
    top3_binding_change: 1
    top3_dual_max_change: 2.06581

  Period: 20250308
    objective_pred: 14491
    objective_true: 9514.42
    objective_diff: -4976.62
    objective_diff_pct: -34.34
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R143
    top_sensitivity_score: 0.386
    total_binding_change: 88
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 28.45
    overall_diagnosis: P_E_hat has the largest systematic bias (-26.35) and is the main trigger of constraint sensitivity
    top1_constraint: R143
    top1_sensitivity: 0.385695
    top1_binding_change: 1
    top1_dual_max_change: 6.42365
    top2_constraint: R530
    top2_sensitivity: 0.36838
    top2_binding_change: -1
    top2_dual_max_change: 2.095
    top3_constraint: R398
    top3_sensitivity: 0.367884
    top3_binding_change: -1
    top3_dual_max_change: 1.97109

  Period: 20250309
    objective_pred: 10008.3
    objective_true: 6631.76
    objective_diff: -3376.54
    objective_diff_pct: -33.74
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R147
    top_sensitivity_score: 0.372
    total_binding_change: 83
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 26.52
    overall_diagnosis: P_E_hat has the largest systematic bias (-19.11) and is the main trigger of constraint sensitivity
    top1_constraint: R147
    top1_sensitivity: 0.371957
    top1_binding_change: 1
    top1_dual_max_change: 2.98917
    top2_constraint: R448
    top2_sensitivity: 0.371957
    top2_binding_change: -1
    top2_dual_max_change: 2.98917
    top3_constraint: R152
    top3_sensitivity: 0.365864
    top3_binding_change: 1
    top3_dual_max_change: 1.4661

  Period: 20250310
    objective_pred: 4618.05
    objective_true: 1772.95
    objective_diff: -2845.09
    objective_diff_pct: -61.61
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R141
    top_sensitivity_score: 0.364
    total_binding_change: 55
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 26.1
    overall_diagnosis: P_E_hat has the largest systematic bias (-19.87) and is the main trigger of constraint sensitivity
    top1_constraint: R141
    top1_sensitivity: 0.363747
    top1_binding_change: 1
    top1_dual_max_change: 0.936643
    top2_constraint: R418
    top2_sensitivity: 0.362013
    top2_binding_change: -1
    top2_dual_max_change: 0.503333
    top3_constraint: R139
    top3_sensitivity: 0.36196
    top3_binding_change: 1
    top3_dual_max_change: 0.49

  Period: 20250311
    objective_pred: 9446.74
    objective_true: 7476.24
    objective_diff: -1970.5
    objective_diff_pct: -20.86
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R542
    top_sensitivity_score: 0.37
    total_binding_change: 98
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 35.28
    overall_diagnosis: P_E_hat has the largest systematic bias (-33.21) and is the main trigger of constraint sensitivity
    top1_constraint: R542
    top1_sensitivity: 0.370069
    top1_binding_change: -1
    top1_dual_max_change: 2.51729
    top2_constraint: R149
    top2_sensitivity: 0.36695
    top2_binding_change: 1
    top2_dual_max_change: 1.7375
    top3_constraint: R460
    top3_sensitivity: 0.36695
    top3_binding_change: -1
    top3_dual_max_change: 1.7375

  Period: 20250312
    objective_pred: 12153.2
    objective_true: 9966.64
    objective_diff: -2186.61
    objective_diff_pct: -17.99
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R706
    top_sensitivity_score: 0.4
    total_binding_change: 109
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 38.3
    overall_diagnosis: P_E_hat has the largest systematic bias (-34.78) and is the main trigger of constraint sensitivity
    top1_constraint: R706
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 101.683
    top2_constraint: R142
    top2_sensitivity: 0.373963
    top2_binding_change: 1
    top2_dual_max_change: 3.4908
    top3_constraint: R148
    top3_sensitivity: 0.372583
    top3_binding_change: 1
    top3_dual_max_change: 3.1458

  Period: 20250313
    objective_pred: 73546.9
    objective_true: 75076.8
    objective_diff: 1529.87
    objective_diff_pct: 2.08
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R706
    top_sensitivity_score: 0.386
    total_binding_change: 79
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 35.68
    overall_diagnosis: P_E_hat has the largest systematic bias (-32.70) and is the main trigger of constraint sensitivity
    top1_constraint: R706
    top1_sensitivity: 0.38581
    top1_binding_change: 0
    top1_dual_max_change: 96.4526
    top2_constraint: R458
    top2_sensitivity: 0.365567
    top2_binding_change: 1
    top2_dual_max_change: 1.39167
    top3_constraint: R149
    top3_sensitivity: 0.365567
    top3_binding_change: -1
    top3_dual_max_change: 1.39167

  Period: 20250314
    objective_pred: 20590.6
    objective_true: 20102.8
    objective_diff: -487.75
    objective_diff_pct: -2.37
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R420
    top_sensitivity_score: 0.379
    total_binding_change: 105
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 43.86
    overall_diagnosis: P_E_hat has the largest systematic bias (-41.34) and is the main trigger of constraint sensitivity
    top1_constraint: R420
    top1_sensitivity: 0.379001
    top1_binding_change: 1
    top1_dual_max_change: 4.75032
    top2_constraint: R150
    top2_sensitivity: 0.375803
    top2_binding_change: 1
    top2_dual_max_change: 3.95084
    top3_constraint: R129
    top3_sensitivity: 0.367544
    top3_binding_change: -1
    top3_dual_max_change: 1.88614

  Period: 20250315
    objective_pred: 294607
    objective_true: 298999
    objective_diff: 4392.34
    objective_diff_pct: 1.49
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R708
    top_sensitivity_score: 0.4
    total_binding_change: 83
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 39.83
    overall_diagnosis: P_E_hat has the largest systematic bias (-38.64) and is the main trigger of constraint sensitivity
    top1_constraint: R708
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 164.516
    top2_constraint: R709
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 164.516
    top3_constraint: R152
    top3_sensitivity: 0.378087
    top3_binding_change: 1
    top3_dual_max_change: 4.52167

  Period: 20250316
    objective_pred: 16712.9
    objective_true: 10001.2
    objective_diff: -6711.68
    objective_diff_pct: -40.16
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R380
    top_sensitivity_score: 0.366
    total_binding_change: 60
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 32.37
    overall_diagnosis: P_E_hat has the largest systematic bias (-18.21) and is the main trigger of constraint sensitivity
    top1_constraint: R380
    top1_sensitivity: 0.365857
    top1_binding_change: -1
    top1_dual_max_change: 1.46414
    top2_constraint: R420
    top2_sensitivity: 0.365092
    top2_binding_change: 1
    top2_dual_max_change: 1.27295
    top3_constraint: R143
    top3_sensitivity: 0.363069
    top3_binding_change: 1
    top3_dual_max_change: 0.767199

  Period: 20250317
    objective_pred: 17300.9
    objective_true: 14796.3
    objective_diff: -2504.6
    objective_diff_pct: -14.48
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R155
    top_sensitivity_score: 0.383
    total_binding_change: 58
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 36.39
    overall_diagnosis: P_E_hat has the largest systematic bias (-34.98) and is the main trigger of constraint sensitivity
    top1_constraint: R155
    top1_sensitivity: 0.382723
    top1_binding_change: -1
    top1_dual_max_change: 5.6808
    top2_constraint: R490
    top2_sensitivity: 0.376
    top2_binding_change: 1
    top2_dual_max_change: 4
    top3_constraint: R489
    top3_sensitivity: 0.374043
    top3_binding_change: 1
    top3_dual_max_change: 3.51083

  Period: 20250318
    objective_pred: 11835.8
    objective_true: 7454.39
    objective_diff: -4381.42
    objective_diff_pct: -37.02
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R135
    top_sensitivity_score: 0.366
    total_binding_change: 83
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 38.37
    overall_diagnosis: P_E_hat has the largest systematic bias (-35.47) and is the main trigger of constraint sensitivity
    top1_constraint: R135
    top1_sensitivity: 0.366201
    top1_binding_change: -1
    top1_dual_max_change: 1.55022
    top2_constraint: R137
    top2_sensitivity: 0.364181
    top2_binding_change: -1
    top2_dual_max_change: 1.04533
    top3_constraint: R151
    top3_sensitivity: 0.364176
    top3_binding_change: 1
    top3_dual_max_change: 1.04411

  Period: 20250319
    objective_pred: 23212.7
    objective_true: 22184.4
    objective_diff: -1028.29
    objective_diff_pct: -4.43
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R418
    top_sensitivity_score: 0.372
    total_binding_change: 69
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 35.02
    overall_diagnosis: P_E_hat has the largest systematic bias (-34.70) and is the main trigger of constraint sensitivity
    top1_constraint: R418
    top1_sensitivity: 0.372264
    top1_binding_change: 1
    top1_dual_max_change: 3.06591
    top2_constraint: R133
    top2_sensitivity: 0.363857
    top2_binding_change: 1
    top2_dual_max_change: 0.964167
    top3_constraint: R380
    top3_sensitivity: 0.363857
    top3_binding_change: -1
    top3_dual_max_change: 0.964167

  Period: 20250320
    objective_pred: 13657.3
    objective_true: 11884
    objective_diff: -1773.27
    objective_diff_pct: -12.98
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R151
    top_sensitivity_score: 0.364
    total_binding_change: 69
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 34.9
    overall_diagnosis: P_E_hat has the largest systematic bias (-29.33) and is the main trigger of constraint sensitivity
    top1_constraint: R151
    top1_sensitivity: 0.363807
    top1_binding_change: 1
    top1_dual_max_change: 0.951828
    top2_constraint: R467
    top2_sensitivity: 0.362753
    top2_binding_change: -1
    top2_dual_max_change: 0.688333
    top3_constraint: R469
    top3_sensitivity: 0.36237
    top3_binding_change: -1
    top3_dual_max_change: 0.5925

  Period: 20250321
    objective_pred: 16011.9
    objective_true: 18940
    objective_diff: 2928.07
    objective_diff_pct: 18.29
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R147
    top_sensitivity_score: 0.379
    total_binding_change: 85
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 36.81
    overall_diagnosis: P_E_hat has the largest systematic bias (-34.62) and is the main trigger of constraint sensitivity
    top1_constraint: R147
    top1_sensitivity: 0.379333
    top1_binding_change: 1
    top1_dual_max_change: 4.83333
    top2_constraint: R448
    top2_sensitivity: 0.379333
    top2_binding_change: -1
    top2_dual_max_change: 4.83333
    top3_constraint: R149
    top3_sensitivity: 0.371567
    top3_binding_change: 1
    top3_dual_max_change: 2.89165

  Period: 20250322
    objective_pred: 19695.9
    objective_true: 22116.3
    objective_diff: 2420.41
    objective_diff_pct: 12.29
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R707
    top_sensitivity_score: 0.392
    total_binding_change: 82
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 50.99
    overall_diagnosis: P_E_hat has the largest systematic bias (-50.99) and is the main trigger of constraint sensitivity
    top1_constraint: R707
    top1_sensitivity: 0.392079
    top1_binding_change: 0
    top1_dual_max_change: 98.0198
    top2_constraint: R708
    top2_sensitivity: 0.392079
    top2_binding_change: 0
    top2_dual_max_change: 98.0198
    top3_constraint: R709
    top3_sensitivity: 0.392079
    top3_binding_change: 0
    top3_dual_max_change: 98.0198

  Period: 20250323
    objective_pred: 6228.61
    objective_true: 4352.47
    objective_diff: -1876.14
    objective_diff_pct: -30.12
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R152
    top_sensitivity_score: 0.371
    total_binding_change: 108
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 41.75
    overall_diagnosis: P_E_hat has the largest systematic bias (-41.75) and is the main trigger of constraint sensitivity
    top1_constraint: R152
    top1_sensitivity: 0.370992
    top1_binding_change: 1
    top1_dual_max_change: 2.74805
    top2_constraint: R428
    top2_sensitivity: 0.369764
    top2_binding_change: -1
    top2_dual_max_change: 2.44111
    top3_constraint: R156
    top3_sensitivity: 0.367762
    top3_binding_change: 1
    top3_dual_max_change: 1.94055

  Period: 20250324
    objective_pred: 10085.9
    objective_true: 11894.6
    objective_diff: 1808.69
    objective_diff_pct: 17.93
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R480
    top_sensitivity_score: 0.364
    total_binding_change: 86
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 31.28
    overall_diagnosis: P_E_hat has the largest systematic bias (-28.34) and is the main trigger of constraint sensitivity
    top1_constraint: R480
    top1_sensitivity: 0.364133
    top1_binding_change: 1
    top1_dual_max_change: 1.03333
    top2_constraint: R153
    top2_sensitivity: 0.364133
    top2_binding_change: -1
    top2_dual_max_change: 1.03333
    top3_constraint: R478
    top3_sensitivity: 0.3627
    top3_binding_change: 1
    top3_dual_max_change: 0.675

  Period: 20250325
    objective_pred: 7575.13
    objective_true: 5349.49
    objective_diff: -2225.64
    objective_diff_pct: -29.38
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R115
    top_sensitivity_score: 0.366
    total_binding_change: 100
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 40.43
    overall_diagnosis: P_E_hat has the largest systematic bias (-40.09) and is the main trigger of constraint sensitivity
    top1_constraint: R115
    top1_sensitivity: 0.365953
    top1_binding_change: 1
    top1_dual_max_change: 1.48833
    top2_constraint: R290
    top2_sensitivity: 0.365953
    top2_binding_change: -1
    top2_dual_max_change: 1.48833
    top3_constraint: R470
    top3_sensitivity: 0.36424
    top3_binding_change: 1
    top3_dual_max_change: 1.06

  Period: 20250326
    objective_pred: 10582.2
    objective_true: 9864.17
    objective_diff: -718
    objective_diff_pct: -6.78
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R111
    top_sensitivity_score: 0.362
    total_binding_change: 72
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 26.05
    overall_diagnosis: P_E_hat has the largest systematic bias (-23.62) and is the main trigger of constraint sensitivity
    top1_constraint: R111
    top1_sensitivity: 0.361793
    top1_binding_change: -1
    top1_dual_max_change: 0.448348
    top2_constraint: R545
    top2_sensitivity: 0.361344
    top2_binding_change: -1
    top2_dual_max_change: 0.335943
    top3_constraint: R113
    top3_sensitivity: 0.36108
    top3_binding_change: 1
    top3_dual_max_change: 0.27

  Period: 20250327
    objective_pred: 5216.21
    objective_true: 4250.95
    objective_diff: -965.27
    objective_diff_pct: -18.51
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R159
    top_sensitivity_score: 0.363
    total_binding_change: 95
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 32.2
    overall_diagnosis: P_E_hat has the largest systematic bias (-32.20) and is the main trigger of constraint sensitivity
    top1_constraint: R159
    top1_sensitivity: 0.362827
    top1_binding_change: 1
    top1_dual_max_change: 0.706667
    top2_constraint: R510
    top2_sensitivity: 0.362827
    top2_binding_change: -1
    top2_dual_max_change: 0.706667
    top3_constraint: R460
    top3_sensitivity: 0.36249
    top3_binding_change: -1
    top3_dual_max_change: 0.622432

  Period: 20250328
    objective_pred: 3979.19
    objective_true: 4251.43
    objective_diff: 272.23
    objective_diff_pct: 6.84
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R612
    top_sensitivity_score: 0.37
    total_binding_change: 64
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 29.62
    overall_diagnosis: P_E_hat has the largest systematic bias (-29.62) and is the main trigger of constraint sensitivity
    top1_constraint: R612
    top1_sensitivity: 0.369919
    top1_binding_change: -1
    top1_dual_max_change: 2.4797
    top2_constraint: R440
    top2_sensitivity: 0.362223
    top2_binding_change: 1
    top2_dual_max_change: 0.555833
    top3_constraint: R145
    top3_sensitivity: 0.362223
    top3_binding_change: -1
    top3_dual_max_change: 0.555833

  Period: 20250329
    objective_pred: 4471.36
    objective_true: 3349.13
    objective_diff: -1122.23
    objective_diff_pct: -25.1
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R470
    top_sensitivity_score: 0.367
    total_binding_change: 64
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 32.02
    overall_diagnosis: P_E_hat has the largest systematic bias (-31.39) and is the main trigger of constraint sensitivity
    top1_constraint: R470
    top1_sensitivity: 0.366505
    top1_binding_change: 1
    top1_dual_max_change: 1.62621
    top2_constraint: R147
    top2_sensitivity: 0.363
    top2_binding_change: 1
    top2_dual_max_change: 0.75
    top3_constraint: R450
    top3_sensitivity: 0.363
    top3_binding_change: -1
    top3_dual_max_change: 0.75

  Period: 20250330
    objective_pred: 15965.4
    objective_true: 11240.6
    objective_diff: -4724.78
    objective_diff_pct: -29.59
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R420
    top_sensitivity_score: 0.366
    total_binding_change: 76
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 41.75
    overall_diagnosis: P_E_hat has the largest systematic bias (-41.13) and is the main trigger of constraint sensitivity
    top1_constraint: R420
    top1_sensitivity: 0.366085
    top1_binding_change: -1
    top1_dual_max_change: 1.5212
    top2_constraint: R163
    top2_sensitivity: 0.36574
    top2_binding_change: 1
    top2_dual_max_change: 1.435
    top3_constraint: R528
    top3_sensitivity: 0.36574
    top3_binding_change: -1
    top3_dual_max_change: 1.435

  Period: 20250331
    objective_pred: 11259.1
    objective_true: 7387.54
    objective_diff: -3871.58
    objective_diff_pct: -34.39
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R145
    top_sensitivity_score: 0.373
    total_binding_change: 116
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 40.82
    overall_diagnosis: P_E_hat has the largest systematic bias (-40.82) and is the main trigger of constraint sensitivity
    top1_constraint: R145
    top1_sensitivity: 0.37263
    top1_binding_change: 1
    top1_dual_max_change: 3.1576
    top2_constraint: R438
    top2_sensitivity: 0.366243
    top2_binding_change: -1
    top2_dual_max_change: 1.56083
    top3_constraint: R440
    top3_sensitivity: 0.36619
    top3_binding_change: -1
    top3_dual_max_change: 1.5475

[Detailed Attribution Reports for Top 6 Objective-Impact Periods]

------------------------------------------------------------
Detailed Attribution Report for Period 20250316 (|objective_diff|=6,711.68)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 16,712.90
  Actual scenario: 10,001.23
  Difference: -6,711.68 (-40.2%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R380
      Sensitivity score: 0.366 | Priority: LOW
      Dual change: max=1.46, mean=1.46
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [2] R420
      Sensitivity score: 0.365 | Priority: LOW
      Dual change: max=1.27, mean=1.27
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [3] R143
      Sensitivity score: 0.363 | Priority: LOW
      Dual change: max=0.77, mean=0.77
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [4] R418
      Sensitivity score: 0.362 | Priority: LOW
      Dual change: max=0.56, mean=0.56
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [5] R378
      Sensitivity score: 0.361 | Priority: LOW
      Dual change: max=0.25, mean=0.25
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 4.12
    Dominant constraint: R708 (contribution 4.2%)

  P_c:
    Maximum change: 33.33, mean change: 4.14
    Dominant constraint: R380 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 1.25
    Dominant constraint: R708 (contribution 4.2%)

  u:
    Maximum change: 1.00, mean change: 0.19
    Dominant constraint: R380 (contribution 0.0%)

  E:
    Maximum change: 26.97, mean change: 4.70
    Dominant constraint: R708 (contribution 4.2%)

[Improvement Suggestions]
  Showing top 77 of 77 suggestions

  🟢 [LOW] R380 (sensitivity=0.366)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R380 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R420 (sensitivity=0.365)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R420 moderately to leave buffer against forecast error

  🟢 [LOW] R143 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R143 moderately to leave buffer against forecast error

  🟢 [LOW] R418 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R418 moderately to leave buffer against forecast error

  🟢 [LOW] R378 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R378 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R131 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R131 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R427 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R427 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R367 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R367 moderately to leave buffer against forecast error

  🟢 [LOW] R159 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R159 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R507 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R507 moderately to leave buffer against forecast error

  🟢 [LOW] R429 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R429 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R369 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R369 moderately to leave buffer against forecast error

  🟢 [LOW] R528 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R528 moderately to leave buffer against forecast error

  🟢 [LOW] R348 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R348 moderately to leave buffer against forecast error

  🟢 [LOW] R347 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R347 moderately to leave buffer against forecast error

  🟢 [LOW] R349 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R349 moderately to leave buffer against forecast error

  🟢 [LOW] R16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R16 moderately to leave buffer against forecast error

  🟢 [LOW] R241 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R241 moderately to leave buffer against forecast error

  🟢 [LOW] R321 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R321 moderately to leave buffer against forecast error

  🟢 [LOW] R37 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R37 moderately to leave buffer against forecast error

  🟢 [LOW] R511 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R511 moderately to leave buffer against forecast error

  🟢 [LOW] R58 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R58 moderately to leave buffer against forecast error

  🟢 [LOW] R583 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R583 moderately to leave buffer against forecast error

  🟢 [LOW] R584 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R584 moderately to leave buffer against forecast error

  🟢 [LOW] R585 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R585 moderately to leave buffer against forecast error

  🟢 [LOW] R586 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R586 moderately to leave buffer against forecast error

  🟢 [LOW] R70 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R70 moderately to leave buffer against forecast error

  🟢 [LOW] R72 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R72 moderately to leave buffer against forecast error

  🟢 [LOW] R74 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R74 moderately to leave buffer against forecast error

  🟢 [LOW] R77 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R77 moderately to leave buffer against forecast error

  🟢 [LOW] R79 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R79 moderately to leave buffer against forecast error

  🟢 [LOW] R94 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R94 moderately to leave buffer against forecast error

  🟢 [LOW] R59 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R59 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R593 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R593 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R594 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R594 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R595 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R595 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R596 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R596 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R73 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R73 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R75 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R75 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R81 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R81 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R71 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R71 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R95 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R95 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R17 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R17 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R45 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R45 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R67 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R67 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R431 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R431 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R76 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R76 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R441 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R441 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R481 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R481 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R361 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R361 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R391 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R391 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R631 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R631 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R281 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R281 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R301 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R301 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R331 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R331 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R551 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R551 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R611 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R611 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R621 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R621 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R661 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R661 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R671 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R671 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R129 (sensitivity=0.300)

  🟢 [LOW] R145 (sensitivity=0.300)

  🟢 [LOW] R153 (sensitivity=0.300)

  🟢 [LOW] R271 (sensitivity=0.300)

  🟢 [LOW] R351 (sensitivity=0.300)

  🟢 [LOW] R417 (sensitivity=0.300)

  🟢 [LOW] R419 (sensitivity=0.300)

  🟢 [LOW] R421 (sensitivity=0.300)

  🟢 [LOW] R470 (sensitivity=0.300)

  🟢 [LOW] R527 (sensitivity=0.300)

  🟢 [LOW] R529 (sensitivity=0.300)

  🟢 [LOW] R530 (sensitivity=0.300)

  🟢 [LOW] R531 (sensitivity=0.300)

  🟢 [LOW] R573 (sensitivity=0.300)

  🟢 [LOW] R574 (sensitivity=0.300)

  🟢 [LOW] R575 (sensitivity=0.300)

  🟢 [LOW] R576 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-18.21) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250304 (|objective_diff|=5,632.89)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 19,358.53
  Actual scenario: 13,725.65
  Difference: -5,632.89 (-29.1%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R160
      Sensitivity score: 0.385 | Priority: LOW
      Dual change: max=6.21, mean=6.21
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [2] R148
      Sensitivity score: 0.379 | Priority: LOW
      Dual change: max=4.67, mean=4.67
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [3] R146
      Sensitivity score: 0.377 | Priority: LOW
      Dual change: max=4.33, mean=4.33
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [4] R150
      Sensitivity score: 0.377 | Priority: LOW
      Dual change: max=4.24, mean=4.24
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [5] R140
      Sensitivity score: 0.375 | Priority: LOW
      Dual change: max=3.71, mean=3.71
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 3.48
    Dominant constraint: R160 (contribution 0.0%)

  P_c:
    Maximum change: 50.00, mean change: 8.09
    Dominant constraint: R160 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 3.41
    Dominant constraint: R707 (contribution 3.9%)

  u:
    Maximum change: 1.00, mean change: 0.21
    Dominant constraint: R160 (contribution 0.0%)

  E:
    Maximum change: 45.00, mean change: 8.69
    Dominant constraint: R707 (contribution 3.9%)

[Improvement Suggestions]
  Showing top 143 of 143 suggestions

  🟢 [LOW] R160 (sensitivity=0.385)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R160 moderately to leave buffer against forecast error

  🟢 [LOW] R148 (sensitivity=0.379)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R148 moderately to leave buffer against forecast error

  🟢 [LOW] R146 (sensitivity=0.377)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R146 moderately to leave buffer against forecast error

  🟢 [LOW] R150 (sensitivity=0.377)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R150 moderately to leave buffer against forecast error

  🟢 [LOW] R140 (sensitivity=0.375)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R140 moderately to leave buffer against forecast error

  🟢 [LOW] R152 (sensitivity=0.374)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R152 moderately to leave buffer against forecast error

  🟢 [LOW] R136 (sensitivity=0.374)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R136 moderately to leave buffer against forecast error

  🟢 [LOW] R139 (sensitivity=0.372)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R139 moderately to leave buffer against forecast error

  🟢 [LOW] R360 (sensitivity=0.366)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R360 moderately to leave buffer against forecast error

  🟢 [LOW] R500 (sensitivity=0.366)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R500 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R143 (sensitivity=0.366)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R143 moderately to leave buffer against forecast error

  🟢 [LOW] R408 (sensitivity=0.364)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R408 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R149 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R149 moderately to leave buffer against forecast error

  🟢 [LOW] R458 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R458 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R107 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R107 moderately to leave buffer against forecast error

  🟢 [LOW] R250 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R250 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R498 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R498 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R438 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R438 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R135 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R135 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R410 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R410 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R460 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R460 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R528 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R528 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R368 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R368 moderately to leave buffer against forecast error

  🟢 [LOW] R131 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R131 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R509 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R509 moderately to leave buffer against forecast error

  🟢 [LOW] R457 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R457 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R507 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R507 moderately to leave buffer against forecast error

  🟢 [LOW] R387 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R387 moderately to leave buffer against forecast error

  🟢 [LOW] R459 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R459 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R529 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R529 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R427 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R427 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R407 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R407 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R113 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R113 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R147 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R147 moderately to leave buffer against forecast error

  🟢 [LOW] R527 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R527 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R367 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R367 moderately to leave buffer against forecast error

  🟢 [LOW] R278 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R278 moderately to leave buffer against forecast error

  🟢 [LOW] R389 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R389 moderately to leave buffer against forecast error

  🟢 [LOW] R369 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R369 moderately to leave buffer against forecast error

  🟢 [LOW] R248 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R248 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R117 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R117 moderately to leave buffer against forecast error

  🟢 [LOW] R277 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R277 moderately to leave buffer against forecast error

  🟢 [LOW] R297 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R297 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R237 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R237 moderately to leave buffer against forecast error

  🟢 [LOW] R105 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R105 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R409 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R409 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R247 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R247 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R429 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R429 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R109 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R109 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R532 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R532 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R249 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R249 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R299 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R299 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R259 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R259 moderately to leave buffer against forecast error

  🟢 [LOW] R292 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R292 moderately to leave buffer against forecast error

  🟢 [LOW] R272 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R272 moderately to leave buffer against forecast error

  🟢 [LOW] R432 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R432 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R202 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R202 moderately to leave buffer against forecast error

  🟢 [LOW] R262 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R262 moderately to leave buffer against forecast error

  🟢 [LOW] R232 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R232 moderately to leave buffer against forecast error

  🟢 [LOW] R239 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R239 moderately to leave buffer against forecast error

  🟢 [LOW] R192 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R192 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R279 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R279 moderately to leave buffer against forecast error

  🟢 [LOW] R281 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R281 moderately to leave buffer against forecast error

  🟢 [LOW] R282 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R282 moderately to leave buffer against forecast error

  🟢 [LOW] R104 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R104 moderately to leave buffer against forecast error

  🟢 [LOW] R11 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R11 moderately to leave buffer against forecast error

  🟢 [LOW] R110 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R110 moderately to leave buffer against forecast error

  🟢 [LOW] R112 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R112 moderately to leave buffer against forecast error

  🟢 [LOW] R114 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R114 moderately to leave buffer against forecast error

  🟢 [LOW] R116 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R116 moderately to leave buffer against forecast error

  🟢 [LOW] R195 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R195 moderately to leave buffer against forecast error

  🟢 [LOW] R2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R2 moderately to leave buffer against forecast error

  🟢 [LOW] R20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R20 moderately to leave buffer against forecast error

  🟢 [LOW] R23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R23 moderately to leave buffer against forecast error

  🟢 [LOW] R241 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R241 moderately to leave buffer against forecast error

  🟢 [LOW] R261 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R261 moderately to leave buffer against forecast error

  🟢 [LOW] R29 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R29 moderately to leave buffer against forecast error

  🟢 [LOW] R311 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R311 moderately to leave buffer against forecast error

  🟢 [LOW] R339 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R339 moderately to leave buffer against forecast error

  🟢 [LOW] R341 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R341 moderately to leave buffer against forecast error

  🟢 [LOW] R371 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R371 moderately to leave buffer against forecast error

  🟢 [LOW] R391 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R391 moderately to leave buffer against forecast error

  🟢 [LOW] R395 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R395 moderately to leave buffer against forecast error

  🟢 [LOW] R40 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R40 moderately to leave buffer against forecast error

  🟢 [LOW] R415 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R415 moderately to leave buffer against forecast error

  🟢 [LOW] R43 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R43 moderately to leave buffer against forecast error

  🟢 [LOW] R435 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R435 moderately to leave buffer against forecast error

  🟢 [LOW] R44 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R44 moderately to leave buffer against forecast error

  🟢 [LOW] R445 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R445 moderately to leave buffer against forecast error

  🟢 [LOW] R455 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R455 moderately to leave buffer against forecast error

  🟢 [LOW] R465 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R465 moderately to leave buffer against forecast error

  🟢 [LOW] R475 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R475 moderately to leave buffer against forecast error

  🟢 [LOW] R49 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R49 moderately to leave buffer against forecast error

  🟢 [LOW] R515 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R515 moderately to leave buffer against forecast error

  🟢 [LOW] R535 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R535 moderately to leave buffer against forecast error

  🟢 [LOW] R583 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R583 moderately to leave buffer against forecast error

  🟢 [LOW] R584 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R584 moderately to leave buffer against forecast error

  🟢 [LOW] R585 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R585 moderately to leave buffer against forecast error

  🟢 [LOW] R586 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R586 moderately to leave buffer against forecast error

  🟢 [LOW] R6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R6 moderately to leave buffer against forecast error

  🟢 [LOW] R77 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R77 moderately to leave buffer against forecast error

  🟢 [LOW] R79 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R79 moderately to leave buffer against forecast error

  🟢 [LOW] R98 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R98 moderately to leave buffer against forecast error

  🟢 [LOW] R22 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R22 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R251 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R251 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R28 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R28 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R3 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R3 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R41 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R41 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R411 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R411 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R45 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R45 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R553 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R553 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R554 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R554 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R555 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R555 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R556 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R556 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R7 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R7 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R73 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R73 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R21 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R21 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R33 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R33 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R461 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R461 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R37 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R37 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R431 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R431 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R76 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R76 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R301 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R301 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R451 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R451 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R471 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R471 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R551 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R551 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R561 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R561 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R611 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R611 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R671 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R671 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R707 (sensitivity=0.322)
    Evidence: Maximum dual change is 80.5, mean dual change is 80.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R707 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R151 (sensitivity=0.300)

  🟢 [LOW] R165 (sensitivity=0.300)

  🟢 [LOW] R357 (sensitivity=0.300)

  🟢 [LOW] R358 (sensitivity=0.300)

  🟢 [LOW] R359 (sensitivity=0.300)

  🟢 [LOW] R361 (sensitivity=0.300)

  🟢 [LOW] R380 (sensitivity=0.300)

  🟢 [LOW] R511 (sensitivity=0.300)

  🟢 [LOW] R53 (sensitivity=0.300)

  🟢 [LOW] R573 (sensitivity=0.300)

  🟢 [LOW] R574 (sensitivity=0.300)

  🟢 [LOW] R575 (sensitivity=0.300)

  🟢 [LOW] R576 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-41.12) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250308 (|objective_diff|=4,976.62)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 14,491.04
  Actual scenario: 9,514.42
  Difference: -4,976.62 (-34.3%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R143
      Sensitivity score: 0.386 | Priority: LOW
      Dual change: max=6.42, mean=6.42
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [2] R530
      Sensitivity score: 0.368 | Priority: LOW
      Dual change: max=2.10, mean=2.10
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [3] R398
      Sensitivity score: 0.368 | Priority: LOW
      Dual change: max=1.97, mean=1.97
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [4] R155
      Sensitivity score: 0.367 | Priority: LOW
      Dual change: max=1.73, mean=1.73
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [5] R370
      Sensitivity score: 0.366 | Priority: LOW
      Dual change: max=1.60, mean=1.60
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

[Decision Change Attribution]

  P_d:
    Maximum change: 11.93, mean change: 0.25
    Dominant constraint: R706 (contribution 5.1%)

  P_c:
    Maximum change: 50.00, mean change: 7.66
    Dominant constraint: R143 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 1.70
    Dominant constraint: R706 (contribution 5.1%)

  u:
    Maximum change: 1.00, mean change: 0.17
    Dominant constraint: R706 (contribution 5.1%)

  E:
    Maximum change: 41.73, mean change: 7.04
    Dominant constraint: R706 (contribution 5.1%)

[Improvement Suggestions]
  Showing top 94 of 94 suggestions

  🟢 [LOW] R143 (sensitivity=0.386)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R143 moderately to leave buffer against forecast error

  🟢 [LOW] R530 (sensitivity=0.368)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R530 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R398 (sensitivity=0.368)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R398 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R155 (sensitivity=0.367)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R155 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R370 (sensitivity=0.366)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R370 moderately to leave buffer against forecast error

  🟢 [LOW] R131 (sensitivity=0.366)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R131 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R430 (sensitivity=0.366)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R430 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R135 (sensitivity=0.365)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R135 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R428 (sensitivity=0.364)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R428 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R360 (sensitivity=0.364)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R360 moderately to leave buffer against forecast error

  🟢 [LOW] R400 (sensitivity=0.364)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R400 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R390 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R390 moderately to leave buffer against forecast error

  🟢 [LOW] R159 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R159 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R153 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R153 moderately to leave buffer against forecast error

  🟢 [LOW] R368 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R368 moderately to leave buffer against forecast error

  🟢 [LOW] R133 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R133 moderately to leave buffer against forecast error

  🟢 [LOW] R378 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R378 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R145 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R145 moderately to leave buffer against forecast error

  🟢 [LOW] R488 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R488 moderately to leave buffer against forecast error

  🟢 [LOW] R508 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R508 moderately to leave buffer against forecast error

  🟢 [LOW] R127 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R127 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R118 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R118 moderately to leave buffer against forecast error

  🟢 [LOW] R119 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R119 moderately to leave buffer against forecast error

  🟢 [LOW] R367 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R367 moderately to leave buffer against forecast error

  🟢 [LOW] R479 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R479 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R477 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R477 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R387 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R387 moderately to leave buffer against forecast error

  🟢 [LOW] R487 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R487 moderately to leave buffer against forecast error

  🟢 [LOW] R377 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R377 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R427 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R427 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R369 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R369 moderately to leave buffer against forecast error

  🟢 [LOW] R489 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R489 moderately to leave buffer against forecast error

  🟢 [LOW] R348 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R348 moderately to leave buffer against forecast error

  🟢 [LOW] R437 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R437 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R507 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R507 moderately to leave buffer against forecast error

  🟢 [LOW] R509 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R509 moderately to leave buffer against forecast error

  🟢 [LOW] R429 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R429 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R379 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R379 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R149 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R149 moderately to leave buffer against forecast error

  🟢 [LOW] R307 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R307 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R389 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R389 moderately to leave buffer against forecast error

  🟢 [LOW] R349 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R349 moderately to leave buffer against forecast error

  🟢 [LOW] R347 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R347 moderately to leave buffer against forecast error

  🟢 [LOW] R439 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R439 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R309 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R309 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R242 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R242 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R282 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R282 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R542 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R542 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R481 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R481 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R0 moderately to leave buffer against forecast error

  🟢 [LOW] R11 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R11 moderately to leave buffer against forecast error

  🟢 [LOW] R16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R16 moderately to leave buffer against forecast error

  🟢 [LOW] R245 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R245 moderately to leave buffer against forecast error

  🟢 [LOW] R285 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R285 moderately to leave buffer against forecast error

  🟢 [LOW] R305 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R305 moderately to leave buffer against forecast error

  🟢 [LOW] R36 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R36 moderately to leave buffer against forecast error

  🟢 [LOW] R371 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R371 moderately to leave buffer against forecast error

  🟢 [LOW] R391 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R391 moderately to leave buffer against forecast error

  🟢 [LOW] R41 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R41 moderately to leave buffer against forecast error

  🟢 [LOW] R47 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R47 moderately to leave buffer against forecast error

  🟢 [LOW] R48 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R48 moderately to leave buffer against forecast error

  🟢 [LOW] R491 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R491 moderately to leave buffer against forecast error

  🟢 [LOW] R511 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R511 moderately to leave buffer against forecast error

  🟢 [LOW] R545 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R545 moderately to leave buffer against forecast error

  🟢 [LOW] R67 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R67 moderately to leave buffer against forecast error

  🟢 [LOW] R8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R8 moderately to leave buffer against forecast error

  🟢 [LOW] R82 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R82 moderately to leave buffer against forecast error

  🟢 [LOW] R91 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R91 moderately to leave buffer against forecast error

  🟢 [LOW] R1 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R1 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R10 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R10 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R17 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R17 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R431 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R431 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R83 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R83 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R9 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R9 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R90 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R90 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R49 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R49 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R33 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R33 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R37 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R37 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R381 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R381 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R311 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R311 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R441 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R441 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R61 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R61 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R461 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R461 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R551 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R551 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R192 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R192 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R641 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R641 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R561 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R561 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R671 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R671 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R167 (sensitivity=0.300)

  🟢 [LOW] R351 (sensitivity=0.300)

  🟢 [LOW] R357 (sensitivity=0.300)

  🟢 [LOW] R358 (sensitivity=0.300)

  🟢 [LOW] R359 (sensitivity=0.300)

  🟢 [LOW] R361 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-26.35) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250330 (|objective_diff|=4,724.78)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 15,965.39
  Actual scenario: 11,240.61
  Difference: -4,724.78 (-29.6%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R420
      Sensitivity score: 0.366 | Priority: LOW
      Dual change: max=1.52, mean=1.52
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [2] R163
      Sensitivity score: 0.366 | Priority: LOW
      Dual change: max=1.43, mean=1.43
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [3] R528
      Sensitivity score: 0.366 | Priority: LOW
      Dual change: max=1.43, mean=1.43
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [4] R418
      Sensitivity score: 0.366 | Priority: LOW
      Dual change: max=1.39, mean=1.39
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [5] R530
      Sensitivity score: 0.365 | Priority: LOW
      Dual change: max=1.24, mean=1.24
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 1.92
    Dominant constraint: R420 (contribution 0.0%)

  P_c:
    Maximum change: 28.91, mean change: 3.36
    Dominant constraint: R420 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 3.47
    Dominant constraint: R420 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.17
    Dominant constraint: R420 (contribution 0.0%)

  E:
    Maximum change: 31.56, mean change: 6.84
    Dominant constraint: R420 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 83 of 83 suggestions

  🟢 [LOW] R420 (sensitivity=0.366)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R420 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R163 (sensitivity=0.366)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R163 moderately to leave buffer against forecast error

  🟢 [LOW] R528 (sensitivity=0.366)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R528 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R418 (sensitivity=0.366)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R418 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R530 (sensitivity=0.365)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R530 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R135 (sensitivity=0.365)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R135 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R430 (sensitivity=0.364)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R430 moderately to leave buffer against forecast error

  🟢 [LOW] R390 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R390 moderately to leave buffer against forecast error

  🟢 [LOW] R149 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R149 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R478 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R478 moderately to leave buffer against forecast error

  🟢 [LOW] R562 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R562 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R457 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R457 moderately to leave buffer against forecast error

  🟢 [LOW] R429 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R429 moderately to leave buffer against forecast error

  🟢 [LOW] R459 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R459 moderately to leave buffer against forecast error

  🟢 [LOW] R427 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R427 moderately to leave buffer against forecast error

  🟢 [LOW] R529 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R529 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R527 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R527 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R387 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R387 moderately to leave buffer against forecast error

  🟢 [LOW] R342 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R342 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R272 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R272 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R642 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R642 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R652 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R652 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R352 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R352 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R572 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R572 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R582 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R582 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R662 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R662 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R181 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R181 moderately to leave buffer against forecast error

  🟢 [LOW] R592 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R592 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R389 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R389 moderately to leave buffer against forecast error

  🟢 [LOW] R282 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R282 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R619 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R619 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R292 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R292 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R151 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R151 moderately to leave buffer against forecast error

  🟢 [LOW] R511 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R511 moderately to leave buffer against forecast error

  🟢 [LOW] R159 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R159 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R461 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R461 moderately to leave buffer against forecast error

  🟢 [LOW] R531 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R531 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R471 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R471 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R13 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R13 moderately to leave buffer against forecast error

  🟢 [LOW] R14 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R14 moderately to leave buffer against forecast error

  🟢 [LOW] R26 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R26 moderately to leave buffer against forecast error

  🟢 [LOW] R275 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R275 moderately to leave buffer against forecast error

  🟢 [LOW] R285 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R285 moderately to leave buffer against forecast error

  🟢 [LOW] R295 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R295 moderately to leave buffer against forecast error

  🟢 [LOW] R345 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R345 moderately to leave buffer against forecast error

  🟢 [LOW] R355 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R355 moderately to leave buffer against forecast error

  🟢 [LOW] R49 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R49 moderately to leave buffer against forecast error

  🟢 [LOW] R565 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R565 moderately to leave buffer against forecast error

  🟢 [LOW] R571 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R571 moderately to leave buffer against forecast error

  🟢 [LOW] R575 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R575 moderately to leave buffer against forecast error

  🟢 [LOW] R581 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R581 moderately to leave buffer against forecast error

  🟢 [LOW] R585 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R585 moderately to leave buffer against forecast error

  🟢 [LOW] R595 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R595 moderately to leave buffer against forecast error

  🟢 [LOW] R645 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R645 moderately to leave buffer against forecast error

  🟢 [LOW] R655 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R655 moderately to leave buffer against forecast error

  🟢 [LOW] R665 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R665 moderately to leave buffer against forecast error

  🟢 [LOW] R70 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R70 moderately to leave buffer against forecast error

  🟢 [LOW] R79 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R79 moderately to leave buffer against forecast error

  🟢 [LOW] R90 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R90 moderately to leave buffer against forecast error

  🟢 [LOW] R95 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R95 moderately to leave buffer against forecast error

  🟢 [LOW] R12 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R12 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R15 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R15 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R27 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R27 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R532 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R532 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R533 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R533 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R534 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R534 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R536 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R536 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R69 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R69 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R71 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R71 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R91 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R91 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R94 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R94 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R78 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R78 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R621 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R621 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R361 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R361 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R401 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R401 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R301 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R301 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R117 (sensitivity=0.300)

  🟢 [LOW] R129 (sensitivity=0.300)

  🟢 [LOW] R137 (sensitivity=0.300)

  🟢 [LOW] R391 (sensitivity=0.300)

  🟢 [LOW] R431 (sensitivity=0.300)

  🟢 [LOW] R45 (sensitivity=0.300)

  🟢 [LOW] R67 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-41.13) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250301 (|objective_diff|=4,414.68)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 17,671.95
  Actual scenario: 13,257.27
  Difference: -4,414.68 (-25.0%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R162
      Sensitivity score: 0.383 | Priority: LOW
      Dual change: max=5.64, mean=5.64
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [2] R154
      Sensitivity score: 0.381 | Priority: LOW
      Dual change: max=5.35, mean=5.35
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [3] R152
      Sensitivity score: 0.379 | Priority: LOW
      Dual change: max=4.78, mean=4.78
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [4] R160
      Sensitivity score: 0.379 | Priority: LOW
      Dual change: max=4.74, mean=4.74
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [5] R448
      Sensitivity score: 0.368 | Priority: LOW
      Dual change: max=2.00, mean=2.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 3.83
    Dominant constraint: R162 (contribution 0.0%)

  P_c:
    Maximum change: 23.18, mean change: 2.38
    Dominant constraint: R162 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 2.13
    Dominant constraint: R706 (contribution 3.7%)

  u:
    Maximum change: 1.00, mean change: 0.19
    Dominant constraint: R162 (contribution 0.0%)

  E:
    Maximum change: 44.97, mean change: 3.88
    Dominant constraint: R706 (contribution 3.7%)

[Improvement Suggestions]
  Showing top 73 of 73 suggestions

  🟢 [LOW] R162 (sensitivity=0.383)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R162 moderately to leave buffer against forecast error

  🟢 [LOW] R154 (sensitivity=0.381)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R154 moderately to leave buffer against forecast error

  🟢 [LOW] R152 (sensitivity=0.379)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R152 moderately to leave buffer against forecast error

  🟢 [LOW] R160 (sensitivity=0.379)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R160 moderately to leave buffer against forecast error

  🟢 [LOW] R448 (sensitivity=0.368)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R448 moderately to leave buffer against forecast error

  🟢 [LOW] R166 (sensitivity=0.367)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R166 moderately to leave buffer against forecast error

  🟢 [LOW] R428 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R428 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R398 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R398 moderately to leave buffer against forecast error

  🟢 [LOW] R137 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R137 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R530 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R530 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R397 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R397 moderately to leave buffer against forecast error

  🟢 [LOW] R358 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R358 moderately to leave buffer against forecast error

  🟢 [LOW] R129 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R129 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R399 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R399 moderately to leave buffer against forecast error

  🟢 [LOW] R192 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R192 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R312 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R312 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R222 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R222 moderately to leave buffer against forecast error

  🟢 [LOW] R357 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R357 moderately to leave buffer against forecast error

  🟢 [LOW] R359 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R359 moderately to leave buffer against forecast error

  🟢 [LOW] R102 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R102 moderately to leave buffer against forecast error

  🟢 [LOW] R17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R17 moderately to leave buffer against forecast error

  🟢 [LOW] R195 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R195 moderately to leave buffer against forecast error

  🟢 [LOW] R315 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R315 moderately to leave buffer against forecast error

  🟢 [LOW] R345 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R345 moderately to leave buffer against forecast error

  🟢 [LOW] R475 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R475 moderately to leave buffer against forecast error

  🟢 [LOW] R485 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R485 moderately to leave buffer against forecast error

  🟢 [LOW] R515 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R515 moderately to leave buffer against forecast error

  🟢 [LOW] R525 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R525 moderately to leave buffer against forecast error

  🟢 [LOW] R545 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R545 moderately to leave buffer against forecast error

  🟢 [LOW] R573 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R573 moderately to leave buffer against forecast error

  🟢 [LOW] R574 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R574 moderately to leave buffer against forecast error

  🟢 [LOW] R575 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R575 moderately to leave buffer against forecast error

  🟢 [LOW] R576 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R576 moderately to leave buffer against forecast error

  🟢 [LOW] R58 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R58 moderately to leave buffer against forecast error

  🟢 [LOW] R591 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R591 moderately to leave buffer against forecast error

  🟢 [LOW] R60 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R60 moderately to leave buffer against forecast error

  🟢 [LOW] R72 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R72 moderately to leave buffer against forecast error

  🟢 [LOW] R77 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R77 moderately to leave buffer against forecast error

  🟢 [LOW] R79 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R79 moderately to leave buffer against forecast error

  🟢 [LOW] R80 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R80 moderately to leave buffer against forecast error

  🟢 [LOW] R90 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R90 moderately to leave buffer against forecast error

  🟢 [LOW] R16 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R16 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R342 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R342 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R563 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R563 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R564 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R564 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R565 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R565 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R566 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R566 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R59 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R59 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R61 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R61 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R73 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R73 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R75 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R75 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R81 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R81 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R91 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R91 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R78 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R78 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R371 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R371 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R411 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R411 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R481 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R481 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R551 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R551 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R641 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R641 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R631 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R631 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R671 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R671 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R706 (sensitivity=0.352)
    Evidence: Maximum dual change is 88.0, mean dual change is 88.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R706 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R127 (sensitivity=0.300)

  🟢 [LOW] R131 (sensitivity=0.300)

  🟢 [LOW] R139 (sensitivity=0.300)

  🟢 [LOW] R153 (sensitivity=0.300)

  🟢 [LOW] R167 (sensitivity=0.300)

  🟢 [LOW] R583 (sensitivity=0.300)

  🟢 [LOW] R584 (sensitivity=0.300)

  🟢 [LOW] R585 (sensitivity=0.300)

  🟢 [LOW] R586 (sensitivity=0.300)

  🟢 [LOW] R621 (sensitivity=0.300)

  🟢 [LOW] R67 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-44.96) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250315 (|objective_diff|=4,392.34)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 294,607.09
  Actual scenario: 298,999.43
  Difference: +4,392.34 (+1.5%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R708
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=164.52, mean=164.52
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 164.5, indicating that forecast error materially changed the marginal value of this constraint

  [2] R709
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=164.52, mean=164.52
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 164.5, indicating that forecast error materially changed the marginal value of this constraint

  [3] R152
      Sensitivity score: 0.378 | Priority: LOW
      Dual change: max=4.52, mean=4.52
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [4] R148
      Sensitivity score: 0.375 | Priority: LOW
      Dual change: max=3.73, mean=3.73
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [5] R146
      Sensitivity score: 0.374 | Priority: LOW
      Dual change: max=3.40, mean=3.40
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

[Decision Change Attribution]

  P_d:
    Maximum change: 36.80, mean change: 2.26
    Dominant constraint: R708 (contribution 0.0%)

  P_c:
    Maximum change: 50.00, mean change: 5.02
    Dominant constraint: R708 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 2.70
    Dominant constraint: R708 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.21
    Dominant constraint: R708 (contribution 0.0%)

  E:
    Maximum change: 23.24, mean change: 2.84
    Dominant constraint: R708 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 95 of 95 suggestions

  🟢 [LOW] R708 (sensitivity=0.400)
    Evidence: Maximum dual change is 164.5, mean dual change is 164.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R708 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R709 (sensitivity=0.400)
    Evidence: Maximum dual change is 164.5, mean dual change is 164.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R709 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R152 (sensitivity=0.378)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R152 moderately to leave buffer against forecast error

  🟢 [LOW] R148 (sensitivity=0.375)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R148 moderately to leave buffer against forecast error

  🟢 [LOW] R146 (sensitivity=0.374)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R146 moderately to leave buffer against forecast error

  🟢 [LOW] R530 (sensitivity=0.373)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R530 moderately to leave buffer against forecast error

  🟢 [LOW] R154 (sensitivity=0.373)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R154 moderately to leave buffer against forecast error

  🟢 [LOW] R147 (sensitivity=0.367)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R147 moderately to leave buffer against forecast error

  🟢 [LOW] R450 (sensitivity=0.366)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R450 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R448 (sensitivity=0.365)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R448 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R129 (sensitivity=0.364)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R129 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R133 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R133 moderately to leave buffer against forecast error

  🟢 [LOW] R380 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R380 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R149 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R149 moderately to leave buffer against forecast error

  🟢 [LOW] R428 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R428 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R528 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R528 moderately to leave buffer against forecast error

  🟢 [LOW] R459 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R459 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R457 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R457 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R135 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R135 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R387 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R387 moderately to leave buffer against forecast error

  🟢 [LOW] R529 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R529 moderately to leave buffer against forecast error

  🟢 [LOW] R377 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R377 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R161 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R161 moderately to leave buffer against forecast error

  🟢 [LOW] R519 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R519 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R518 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R518 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R522 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R522 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R449 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R449 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R527 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R527 moderately to leave buffer against forecast error

  🟢 [LOW] R447 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R447 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R389 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R389 moderately to leave buffer against forecast error

  🟢 [LOW] R358 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R358 moderately to leave buffer against forecast error

  🟢 [LOW] R492 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R492 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R131 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R131 moderately to leave buffer against forecast error

  🟢 [LOW] R357 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R357 moderately to leave buffer against forecast error

  🟢 [LOW] R359 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R359 moderately to leave buffer against forecast error

  🟢 [LOW] R379 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R379 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R517 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R517 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R409 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R409 moderately to leave buffer against forecast error

  🟢 [LOW] R407 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R407 moderately to leave buffer against forecast error

  🟢 [LOW] R402 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R402 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R422 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R422 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R451 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R451 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R14 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R14 moderately to leave buffer against forecast error

  🟢 [LOW] R23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R23 moderately to leave buffer against forecast error

  🟢 [LOW] R24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R24 moderately to leave buffer against forecast error

  🟢 [LOW] R27 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R27 moderately to leave buffer against forecast error

  🟢 [LOW] R39 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R39 moderately to leave buffer against forecast error

  🟢 [LOW] R391 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R391 moderately to leave buffer against forecast error

  🟢 [LOW] R405 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R405 moderately to leave buffer against forecast error

  🟢 [LOW] R415 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R415 moderately to leave buffer against forecast error

  🟢 [LOW] R425 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R425 moderately to leave buffer against forecast error

  🟢 [LOW] R441 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R441 moderately to leave buffer against forecast error

  🟢 [LOW] R445 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R445 moderately to leave buffer against forecast error

  🟢 [LOW] R455 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R455 moderately to leave buffer against forecast error

  🟢 [LOW] R475 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R475 moderately to leave buffer against forecast error

  🟢 [LOW] R485 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R485 moderately to leave buffer against forecast error

  🟢 [LOW] R49 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R49 moderately to leave buffer against forecast error

  🟢 [LOW] R495 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R495 moderately to leave buffer against forecast error

  🟢 [LOW] R51 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R51 moderately to leave buffer against forecast error

  🟢 [LOW] R515 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R515 moderately to leave buffer against forecast error

  🟢 [LOW] R525 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R525 moderately to leave buffer against forecast error

  🟢 [LOW] R62 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R62 moderately to leave buffer against forecast error

  🟢 [LOW] R64 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R64 moderately to leave buffer against forecast error

  🟢 [LOW] R7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R7 moderately to leave buffer against forecast error

  🟢 [LOW] R92 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R92 moderately to leave buffer against forecast error

  🟢 [LOW] R15 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R15 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R22 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R22 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R25 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R25 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R38 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R38 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R412 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R412 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R48 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R48 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R512 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R512 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R63 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R63 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R93 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R93 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R67 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R67 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R65 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R65 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R521 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R521 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R381 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R381 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R461 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R461 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R26 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R26 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R481 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R481 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R491 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R491 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R641 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R641 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R631 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R631 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R702 (sensitivity=0.336)
    Evidence: Maximum dual change is 83.9, mean dual change is 83.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R702 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R153 (sensitivity=0.300)

  🟢 [LOW] R155 (sensitivity=0.300)

  🟢 [LOW] R157 (sensitivity=0.300)

  🟢 [LOW] R323 (sensitivity=0.300)

  🟢 [LOW] R324 (sensitivity=0.300)

  🟢 [LOW] R325 (sensitivity=0.300)

  🟢 [LOW] R326 (sensitivity=0.300)

  🟢 [LOW] R361 (sensitivity=0.300)

  🟢 [LOW] R531 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-38.64) and is the main trigger of constraint sensitivity

[Top 150 Constraint Attribution Report Across Remaining Periods]
  Aggregated from 25 remaining periods; showing top 150 of 720 constraints by average sensitivity.

  [1] R575
    Average sensitivity: 0.251 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=16664592.128, slack_mean_ratio=16664592.128
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [2] R573
    Average sensitivity: 0.237 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.360, slack_max_ratio=14664592.128, slack_mean_ratio=14664592.128
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [3] R574
    Average sensitivity: 0.237 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.360, slack_max_ratio=14664592.128, slack_mean_ratio=14664592.128
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [4] R531
    Average sensitivity: 0.230 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.006, dual_mean=0.006, binding=0.400, slack_max_ratio=24.307, slack_mean_ratio=24.307
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [5] R576
    Average sensitivity: 0.222 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.320, slack_max_ratio=12664592.128, slack_mean_ratio=12664592.128
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [6] R76
    Average sensitivity: 0.222 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.520, slack_max_ratio=8664591.920, slack_mean_ratio=8664591.920
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [7] R491
    Average sensitivity: 0.210 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.005, dual_mean=0.005, binding=0.320, slack_max_ratio=313691.349, slack_mean_ratio=313691.349
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [8] R381
    Average sensitivity: 0.205 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.400, slack_max_ratio=1285.259, slack_mean_ratio=1285.259
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [9] R541
    Average sensitivity: 0.204 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.003, dual_mean=0.003, binding=0.440, slack_max_ratio=1285.223, slack_mean_ratio=1285.223
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [10] R495
    Average sensitivity: 0.202 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.560, slack_max_ratio=27937364.548, slack_mean_ratio=27937364.548
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [11] R471
    Average sensitivity: 0.201 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=1538978.366, slack_mean_ratio=1538978.366
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [12] R565
    Average sensitivity: 0.199 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=8327515.670, slack_mean_ratio=8327515.670
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [13] R155
    Average sensitivity: 0.196 | Max sensitivity: 0.383 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.442, dual_mean=0.442, binding=0.440, slack_max_ratio=14022896.101, slack_mean_ratio=14022896.101
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [14] R529
    Average sensitivity: 0.193 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.098, dual_mean=0.098, binding=0.480, slack_max_ratio=276950.073, slack_mean_ratio=276950.073
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [15] R527
    Average sensitivity: 0.193 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.081, dual_mean=0.081, binding=0.480, slack_max_ratio=758983.630, slack_mean_ratio=758983.630
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [16] R461
    Average sensitivity: 0.193 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.320, slack_max_ratio=1903393.509, slack_mean_ratio=1903393.509
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [17] R515
    Average sensitivity: 0.193 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.520, slack_max_ratio=26000000.019, slack_mean_ratio=26000000.019
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [18] R564
    Average sensitivity: 0.193 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=8327515.650, slack_mean_ratio=8327515.650
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [19] R485
    Average sensitivity: 0.192 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.520, slack_max_ratio=26000000.017, slack_mean_ratio=26000000.017
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [20] R47
    Average sensitivity: 0.188 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.440, slack_max_ratio=10420761.810, slack_mean_ratio=10420761.810
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [21] R75
    Average sensitivity: 0.187 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.520, slack_max_ratio=8000000.360, slack_mean_ratio=8000000.360
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [22] R551
    Average sensitivity: 0.187 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.003, dual_mean=0.003, binding=0.440, slack_max_ratio=0.574, slack_mean_ratio=0.574
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [23] R24
    Average sensitivity: 0.181 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.480, slack_max_ratio=11313618.905, slack_mean_ratio=11313618.905
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [24] R441
    Average sensitivity: 0.180 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.360, slack_max_ratio=1553166.558, slack_mean_ratio=1553166.558
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [25] R78
    Average sensitivity: 0.180 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=6000000.483, slack_mean_ratio=6000000.483
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [26] R563
    Average sensitivity: 0.179 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.039, dual_mean=0.039, binding=0.360, slack_max_ratio=8327515.610, slack_mean_ratio=8327515.610
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [27] R566
    Average sensitivity: 0.179 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.360, slack_max_ratio=8327515.610, slack_mean_ratio=8327515.610
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [28] R554
    Average sensitivity: 0.177 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.320, slack_max_ratio=0.525, slack_mean_ratio=0.525
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [29] R467
    Average sensitivity: 0.175 | Max sensitivity: 0.363 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.097, dual_mean=0.097, binding=0.440, slack_max_ratio=6761321.449, slack_mean_ratio=6761321.449
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [30] R53
    Average sensitivity: 0.175 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.360, slack_max_ratio=10333333.603, slack_mean_ratio=10333333.603
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [31] R73
    Average sensitivity: 0.175 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.432, dual_mean=0.432, binding=0.480, slack_max_ratio=0.480, slack_mean_ratio=0.480
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [32] R482
    Average sensitivity: 0.173 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.049, dual_mean=0.049, binding=0.480, slack_max_ratio=0.480, slack_mean_ratio=0.480
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [33] R25
    Average sensitivity: 0.173 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.480, slack_max_ratio=10000000.280, slack_mean_ratio=10000000.280
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [34] R705
    Average sensitivity: 0.173 | Max sensitivity: 0.316 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=43.152, dual_mean=43.152, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [35] R706
    Average sensitivity: 0.171 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=42.868, dual_mean=42.868, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [36] R149
    Average sensitivity: 0.171 | Max sensitivity: 0.372 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.775, dual_mean=0.775, binding=0.400, slack_max_ratio=14060148.453, slack_mean_ratio=14060148.453
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [37] R74
    Average sensitivity: 0.170 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.440, slack_max_ratio=9193552.134, slack_mean_ratio=9193552.134
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [38] R556
    Average sensitivity: 0.169 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.320, slack_max_ratio=0.501, slack_mean_ratio=0.501
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [39] R553
    Average sensitivity: 0.169 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.004, dual_mean=0.004, binding=0.320, slack_max_ratio=0.498, slack_mean_ratio=0.498
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [40] R165
    Average sensitivity: 0.168 | Max sensitivity: 0.364 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.597, dual_mean=0.597, binding=0.360, slack_max_ratio=17984587.117, slack_mean_ratio=17984587.117
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [41] R157
    Average sensitivity: 0.168 | Max sensitivity: 0.384 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.310, dual_mean=0.310, binding=0.320, slack_max_ratio=13048653.833, slack_mean_ratio=13048653.833
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [42] R528
    Average sensitivity: 0.167 | Max sensitivity: 0.366 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.222, dual_mean=0.222, binding=0.440, slack_max_ratio=2758983.442, slack_mean_ratio=2758983.442
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [43] R133
    Average sensitivity: 0.167 | Max sensitivity: 0.364 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.110, dual_mean=0.110, binding=0.280, slack_max_ratio=13928062.990, slack_mean_ratio=13928062.990
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [44] R501
    Average sensitivity: 0.166 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.320, slack_max_ratio=400000.449, slack_mean_ratio=400000.449
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [45] R481
    Average sensitivity: 0.165 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.320, slack_max_ratio=2860318.194, slack_mean_ratio=2860318.194
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [46] R5
    Average sensitivity: 0.162 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=9741182.929, slack_mean_ratio=9741182.929
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [47] R704
    Average sensitivity: 0.162 | Max sensitivity: 0.316 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=40.451, dual_mean=40.451, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [48] R163
    Average sensitivity: 0.161 | Max sensitivity: 0.366 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.389, dual_mean=0.389, binding=0.400, slack_max_ratio=17985869.735, slack_mean_ratio=17985869.735
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [49] R281
    Average sensitivity: 0.161 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.280, slack_max_ratio=1432641.775, slack_mean_ratio=1432641.775
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [50] R469
    Average sensitivity: 0.159 | Max sensitivity: 0.365 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.182, dual_mean=0.182, binding=0.360, slack_max_ratio=5219717.454, slack_mean_ratio=5219717.454
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [51] R512
    Average sensitivity: 0.159 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.071, dual_mean=0.071, binding=0.440, slack_max_ratio=0.440, slack_mean_ratio=0.440
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [52] R79
    Average sensitivity: 0.158 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.440, slack_max_ratio=17992292.060, slack_mean_ratio=17992292.060
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [53] R385
    Average sensitivity: 0.158 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.440, slack_max_ratio=22000000.000, slack_mean_ratio=22000000.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [54] R475
    Average sensitivity: 0.158 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.440, slack_max_ratio=22000000.000, slack_mean_ratio=22000000.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [55] R535
    Average sensitivity: 0.158 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.440, slack_max_ratio=22000000.000, slack_mean_ratio=22000000.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [56] R375
    Average sensitivity: 0.158 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.440, slack_max_ratio=20813311.037, slack_mean_ratio=20813311.037
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [57] R511
    Average sensitivity: 0.156 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.360, slack_max_ratio=774656.336, slack_mean_ratio=774656.336
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [58] R641
    Average sensitivity: 0.154 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.360, slack_max_ratio=14131.730, slack_mean_ratio=14131.730
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [59] R525
    Average sensitivity: 0.152 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.104, dual_mean=0.104, binding=0.400, slack_max_ratio=19618361.231, slack_mean_ratio=19618361.231
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [60] R417
    Average sensitivity: 0.152 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.046, dual_mean=0.046, binding=0.320, slack_max_ratio=3333333.665, slack_mean_ratio=3333333.665
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [61] R419
    Average sensitivity: 0.152 | Max sensitivity: 0.362 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.044, dual_mean=0.044, binding=0.320, slack_max_ratio=3333333.664, slack_mean_ratio=3333333.664
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [62] R67
    Average sensitivity: 0.151 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.120, slack_max_ratio=0.478, slack_mean_ratio=0.478
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [63] R151
    Average sensitivity: 0.150 | Max sensitivity: 0.364 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.598, dual_mean=0.598, binding=0.360, slack_max_ratio=12000001.197, slack_mean_ratio=12000001.197
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [64] R145
    Average sensitivity: 0.150 | Max sensitivity: 0.373 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=1.441, dual_mean=1.441, binding=0.400, slack_max_ratio=16622865.882, slack_mean_ratio=16622865.882
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [65] R703
    Average sensitivity: 0.150 | Max sensitivity: 0.316 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=37.475, dual_mean=37.475, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [66] R335
    Average sensitivity: 0.150 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.360, slack_max_ratio=12623902.257, slack_mean_ratio=12623902.257
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [67] R427
    Average sensitivity: 0.149 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.178, dual_mean=0.178, binding=0.320, slack_max_ratio=2651695.474, slack_mean_ratio=2651695.474
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [68] R555
    Average sensitivity: 0.148 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.240, slack_max_ratio=0.445, slack_mean_ratio=0.445
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [69] R521
    Average sensitivity: 0.147 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.320, slack_max_ratio=385401.396, slack_mean_ratio=385401.396
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [70] R261
    Average sensitivity: 0.147 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.280, slack_max_ratio=1900000.398, slack_mean_ratio=1900000.398
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [71] R371
    Average sensitivity: 0.146 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.320, slack_max_ratio=2260223.104, slack_mean_ratio=2260223.104
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [72] R505
    Average sensitivity: 0.144 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=16273685.422, slack_mean_ratio=16273685.422
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [73] R707
    Average sensitivity: 0.144 | Max sensitivity: 0.392 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=36.006, dual_mean=36.006, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [74] R77
    Average sensitivity: 0.144 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=20000000.000, slack_mean_ratio=20000000.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [75] R4
    Average sensitivity: 0.144 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=10000000.200, slack_mean_ratio=10000000.200
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [76] R431
    Average sensitivity: 0.144 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.200, slack_max_ratio=651695.561, slack_mean_ratio=651695.561
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [77] R457
    Average sensitivity: 0.143 | Max sensitivity: 0.365 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.118, dual_mean=0.118, binding=0.320, slack_max_ratio=3902108.475, slack_mean_ratio=3902108.475
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [78] R28
    Average sensitivity: 0.142 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.360, slack_max_ratio=4623902.390, slack_mean_ratio=4623902.390
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [79] R291
    Average sensitivity: 0.139 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.320, slack_max_ratio=213815.581, slack_mean_ratio=213815.581
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [80] R72
    Average sensitivity: 0.138 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.320, slack_max_ratio=5619386.748, slack_mean_ratio=5619386.748
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [81] R421
    Average sensitivity: 0.138 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.200, slack_max_ratio=2666667.014, slack_mean_ratio=2666667.014
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [82] R109
    Average sensitivity: 0.137 | Max sensitivity: 0.363 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.113, dual_mean=0.113, binding=0.360, slack_max_ratio=9980730.133, slack_mean_ratio=9980730.133
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [83] R49
    Average sensitivity: 0.137 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.200, slack_max_ratio=4035360.871, slack_mean_ratio=4035360.871
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [84] R301
    Average sensitivity: 0.137 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.280, slack_max_ratio=400006.632, slack_mean_ratio=400006.632
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [85] R702
    Average sensitivity: 0.135 | Max sensitivity: 0.316 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=33.766, dual_mean=33.766, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [86] R372
    Average sensitivity: 0.135 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.030, dual_mean=0.030, binding=0.360, slack_max_ratio=0.376, slack_mean_ratio=0.376
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [87] R437
    Average sensitivity: 0.134 | Max sensitivity: 0.365 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.111, dual_mean=0.111, binding=0.280, slack_max_ratio=1553166.419, slack_mean_ratio=1553166.419
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [88] R678
    Average sensitivity: 0.134 | Max sensitivity: 0.203 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=33.464, dual_mean=33.464, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [89] R271
    Average sensitivity: 0.134 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.240, slack_max_ratio=2557563.956, slack_mean_ratio=2557563.956
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [90] R159
    Average sensitivity: 0.134 | Max sensitivity: 0.370 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.196, dual_mean=0.196, binding=0.240, slack_max_ratio=11976877.107, slack_mean_ratio=11976877.107
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [91] R57
    Average sensitivity: 0.133 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.240, slack_max_ratio=5332048.940, slack_mean_ratio=5332048.940
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [92] R677
    Average sensitivity: 0.133 | Max sensitivity: 0.203 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=33.290, dual_mean=33.290, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [93] R679
    Average sensitivity: 0.133 | Max sensitivity: 0.214 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=33.261, dual_mean=33.261, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [94] R680
    Average sensitivity: 0.133 | Max sensitivity: 0.214 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=33.222, dual_mean=33.222, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [95] R439
    Average sensitivity: 0.132 | Max sensitivity: 0.364 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.085, dual_mean=0.085, binding=0.240, slack_max_ratio=1553166.422, slack_mean_ratio=1553166.422
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [96] R672
    Average sensitivity: 0.132 | Max sensitivity: 0.203 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=33.100, dual_mean=33.100, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [97] R673
    Average sensitivity: 0.132 | Max sensitivity: 0.203 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=33.100, dual_mean=33.100, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [98] R674
    Average sensitivity: 0.132 | Max sensitivity: 0.203 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=33.100, dual_mean=33.100, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [99] R675
    Average sensitivity: 0.132 | Max sensitivity: 0.203 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=33.100, dual_mean=33.100, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [100] R676
    Average sensitivity: 0.132 | Max sensitivity: 0.203 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=33.100, dual_mean=33.100, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [101] R55
    Average sensitivity: 0.132 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.120, slack_max_ratio=3000000.548, slack_mean_ratio=3000000.548
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [102] R681
    Average sensitivity: 0.132 | Max sensitivity: 0.214 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=32.994, dual_mean=32.994, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [103] R611
    Average sensitivity: 0.132 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.360, slack_max_ratio=5138.887, slack_mean_ratio=5138.887
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [104] R701
    Average sensitivity: 0.130 | Max sensitivity: 0.278 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=32.537, dual_mean=32.537, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [105] R382
    Average sensitivity: 0.130 | Max sensitivity: 0.365 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.083, dual_mean=0.083, binding=0.360, slack_max_ratio=0.360, slack_mean_ratio=0.360
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [106] R465
    Average sensitivity: 0.130 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.003, dual_mean=0.003, binding=0.360, slack_max_ratio=16141471.572, slack_mean_ratio=16141471.572
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [107] R455
    Average sensitivity: 0.130 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.360, slack_max_ratio=18000000.000, slack_mean_ratio=18000000.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [108] R71
    Average sensitivity: 0.129 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.280, slack_max_ratio=1000000.334, slack_mean_ratio=1000000.334
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [109] R459
    Average sensitivity: 0.129 | Max sensitivity: 0.363 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.116, dual_mean=0.116, binding=0.280, slack_max_ratio=3902108.435, slack_mean_ratio=3902108.435
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [110] R682
    Average sensitivity: 0.128 | Max sensitivity: 0.214 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=32.113, dual_mean=32.113, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [111] R361
    Average sensitivity: 0.128 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.240, slack_max_ratio=1000000.364, slack_mean_ratio=1000000.364
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [112] R698
    Average sensitivity: 0.128 | Max sensitivity: 0.311 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=32.064, dual_mean=32.064, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [113] R696
    Average sensitivity: 0.128 | Max sensitivity: 0.244 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=32.024, dual_mean=32.024, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [114] R113
    Average sensitivity: 0.128 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.055, dual_mean=0.055, binding=0.320, slack_max_ratio=7980730.194, slack_mean_ratio=7980730.194
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [115] R492
    Average sensitivity: 0.127 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.036, dual_mean=0.036, binding=0.320, slack_max_ratio=0.359, slack_mean_ratio=0.359
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [116] R429
    Average sensitivity: 0.127 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.033, dual_mean=0.033, binding=0.200, slack_max_ratio=606780.870, slack_mean_ratio=606780.870
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [117] R401
    Average sensitivity: 0.126 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.160, slack_max_ratio=667951.811, slack_mean_ratio=667951.811
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [118] R1
    Average sensitivity: 0.125 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.320, slack_max_ratio=4000000.271, slack_mean_ratio=4000000.271
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [119] R708
    Average sensitivity: 0.124 | Max sensitivity: 0.392 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=31.112, dual_mean=31.112, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [120] R585
    Average sensitivity: 0.124 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.160, slack_max_ratio=8000000.386, slack_mean_ratio=8000000.386
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [121] R451
    Average sensitivity: 0.124 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.003, dual_mean=0.003, binding=0.240, slack_max_ratio=0.404, slack_mean_ratio=0.404
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [122] R336
    Average sensitivity: 0.123 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.320, slack_max_ratio=10623902.195, slack_mean_ratio=10623902.195
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [123] R695
    Average sensitivity: 0.123 | Max sensitivity: 0.270 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=30.823, dual_mean=30.823, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [124] R683
    Average sensitivity: 0.123 | Max sensitivity: 0.214 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=30.811, dual_mean=30.811, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [125] R621
    Average sensitivity: 0.123 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.280, slack_max_ratio=353515.813, slack_mean_ratio=353515.813
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [126] R700
    Average sensitivity: 0.123 | Max sensitivity: 0.287 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=30.684, dual_mean=30.684, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [127] R709
    Average sensitivity: 0.122 | Max sensitivity: 0.392 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=30.570, dual_mean=30.570, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [128] R710
    Average sensitivity: 0.122 | Max sensitivity: 0.392 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=30.570, dual_mean=30.570, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [129] R325
    Average sensitivity: 0.122 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.280, slack_max_ratio=2528960.804, slack_mean_ratio=2528960.804
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [130] R26
    Average sensitivity: 0.122 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.280, slack_max_ratio=528960.844, slack_mean_ratio=528960.844
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [131] R699
    Average sensitivity: 0.122 | Max sensitivity: 0.263 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=30.395, dual_mean=30.395, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [132] R153
    Average sensitivity: 0.122 | Max sensitivity: 0.364 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.575, dual_mean=0.575, binding=0.240, slack_max_ratio=3969170.217, slack_mean_ratio=3969170.217
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [133] R487
    Average sensitivity: 0.121 | Max sensitivity: 0.363 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.090, dual_mean=0.090, binding=0.280, slack_max_ratio=1666666.974, slack_mean_ratio=1666666.974
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [134] R694
    Average sensitivity: 0.121 | Max sensitivity: 0.285 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=30.356, dual_mean=30.356, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [135] R690
    Average sensitivity: 0.121 | Max sensitivity: 0.302 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=30.306, dual_mean=30.306, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [136] R719
    Average sensitivity: 0.121 | Max sensitivity: 0.228 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=30.299, dual_mean=30.299, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [137] R333
    Average sensitivity: 0.121 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.280, slack_max_ratio=8623902.257, slack_mean_ratio=8623902.257
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [138] R334
    Average sensitivity: 0.121 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.280, slack_max_ratio=8623902.257, slack_mean_ratio=8623902.257
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [139] R697
    Average sensitivity: 0.121 | Max sensitivity: 0.263 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=30.254, dual_mean=30.254, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [140] R111
    Average sensitivity: 0.121 | Max sensitivity: 0.362 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.113, dual_mean=0.113, binding=0.320, slack_max_ratio=7966598.755, slack_mean_ratio=7966598.755
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [141] R448
    Average sensitivity: 0.118 | Max sensitivity: 0.379 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.720, dual_mean=0.720, binding=0.320, slack_max_ratio=2000000.280, slack_mean_ratio=2000000.280
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [142] R397
    Average sensitivity: 0.118 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.048, dual_mean=0.048, binding=0.280, slack_max_ratio=4079238.665, slack_mean_ratio=4079238.665
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [143] R147
    Average sensitivity: 0.117 | Max sensitivity: 0.379 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.829, dual_mean=0.829, binding=0.280, slack_max_ratio=10042162.998, slack_mean_ratio=10042162.998
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [144] R718
    Average sensitivity: 0.117 | Max sensitivity: 0.236 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=29.245, dual_mean=29.245, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [145] R472
    Average sensitivity: 0.117 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.030, dual_mean=0.030, binding=0.320, slack_max_ratio=0.325, slack_mean_ratio=0.325
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [146] R684
    Average sensitivity: 0.116 | Max sensitivity: 0.234 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=29.075, dual_mean=29.075, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [147] R712
    Average sensitivity: 0.116 | Max sensitivity: 0.373 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=28.947, dual_mean=28.947, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [148] R532
    Average sensitivity: 0.116 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.086, dual_mean=0.086, binding=0.320, slack_max_ratio=0.320, slack_mean_ratio=0.320
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [149] R502
    Average sensitivity: 0.115 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.037, dual_mean=0.037, binding=0.320, slack_max_ratio=0.320, slack_mean_ratio=0.320
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

  [150] R442
    Average sensitivity: 0.115 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 1,846.59
    Average changes: dual_max=0.032, dual_mean=0.032, binding=0.320, slack_max_ratio=2000000.280, slack_mean_ratio=2000000.280
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250318', '20250331', '20250302', '20250309', '20250321']

============================================================
