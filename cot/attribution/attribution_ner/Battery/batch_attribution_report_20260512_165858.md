
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (28 periods)
  20250201: objective_diff=-4,788.77, top_constraint=R445, worst_forecast=P_E_hat
  20250202: objective_diff=-2,009.26, top_constraint=R708, worst_forecast=P_E_hat
  20250203: objective_diff=+2,129.16, top_constraint=R708, worst_forecast=P_E_hat
  20250204: objective_diff=-797.57, top_constraint=R711, worst_forecast=P_E_hat
  20250205: objective_diff=+4,859.91, top_constraint=R542, worst_forecast=P_E_hat
  20250206: objective_diff=-7,342.98, top_constraint=R435, worst_forecast=P_E_hat
  20250207: objective_diff=-1,183.45, top_constraint=R314, worst_forecast=P_E_hat
  20250208: objective_diff=-1,578.48, top_constraint=R493, worst_forecast=P_E_hat
  20250209: objective_diff=-6,644.57, top_constraint=R583, worst_forecast=P_E_hat
  20250210: objective_diff=+2,289.18, top_constraint=R39, worst_forecast=P_E_hat
  20250211: objective_diff=-3,838.69, top_constraint=R435, worst_forecast=P_E_hat
  20250212: objective_diff=-1,054.78, top_constraint=R323, worst_forecast=P_E_hat
  20250213: objective_diff=-1,395.38, top_constraint=R425, worst_forecast=P_E_hat
  20250214: objective_diff=-3,051.71, top_constraint=R552, worst_forecast=P_E_hat
  20250215: objective_diff=-4,452.96, top_constraint=R583, worst_forecast=P_E_hat
  20250216: objective_diff=-16,859.91, top_constraint=R707, worst_forecast=P_E_hat
  20250217: objective_diff=-10,779.44, top_constraint=R156, worst_forecast=P_E_hat
  20250218: objective_diff=-9,826.62, top_constraint=R708, worst_forecast=P_E_hat
  20250219: objective_diff=-5,796.51, top_constraint=R323, worst_forecast=P_E_hat
  20250220: objective_diff=-6,811.62, top_constraint=R555, worst_forecast=P_E_hat
  20250221: objective_diff=-2,367.43, top_constraint=R515, worst_forecast=P_E_hat
  20250222: objective_diff=-7,442.82, top_constraint=R154, worst_forecast=P_E_hat
  20250223: objective_diff=-9,024.13, top_constraint=R515, worst_forecast=P_E_hat
  20250224: objective_diff=-5,495.97, top_constraint=R535, worst_forecast=P_E_hat
  20250225: objective_diff=-4,883.90, top_constraint=R455, worst_forecast=P_E_hat
  20250226: objective_diff=-5,713.81, top_constraint=R515, worst_forecast=P_E_hat
  20250227: objective_diff=-2,333.91, top_constraint=R707, worst_forecast=P_E_hat
  20250228: objective_diff=-3,351.48, top_constraint=R563, worst_forecast=P_E_hat

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[High-Frequency Sensitive Constraints Across Periods] (28 periods)

  R583:
    Frequency: 2/28 (7.1%)
    Average sensitivity: 0.417
    Average dual change: 14.34
    Cumulative active-set change: 2 intervals

  R323:
    Frequency: 2/28 (7.1%)
    Average sensitivity: 0.413
    Average dual change: 13.22
    Cumulative active-set change: 2 intervals

  R314:
    Frequency: 1/28 (3.6%)
    Average sensitivity: 0.408
    Average dual change: 12.09
    Cumulative active-set change: 1 intervals

  R39:
    Frequency: 1/28 (3.6%)
    Average sensitivity: 0.448
    Average dual change: 21.97
    Cumulative active-set change: 1 intervals

  R563:
    Frequency: 1/28 (3.6%)
    Average sensitivity: 0.423
    Average dual change: 15.74
    Cumulative active-set change: 1 intervals

[Objective Difference Statistics]
  Mean: -4269.57
  Standard deviation: 4398.28
  Max: +4859.91
  Min: -16859.91

[Batch Forecast Bias Summary]
  P_E_hat: avg_MAE=38.04, avg_RMSE=43.43, avg_MBE=-34.90, normal_ratio=0.18, heavy_tail_ratio=0.96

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
    objective_pred: 13667.8
    objective_true: 8879.06
    objective_diff: -4788.77
    objective_diff_pct: -35.04
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R445
    top_sensitivity_score: 0.379
    total_binding_change: 105
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 52.25
    overall_diagnosis: P_E_hat has the largest systematic bias (-50.86) and is the main trigger of constraint sensitivity
    top1_constraint: R445
    top1_sensitivity: 0.378596
    top1_binding_change: 1
    top1_dual_max_change: 4.64888
    top2_constraint: R535
    top2_sensitivity: 0.377525
    top2_binding_change: 1
    top2_dual_max_change: 4.38125
    top3_constraint: R465
    top3_sensitivity: 0.37748
    top3_binding_change: 1
    top3_dual_max_change: 4.36995

  Period: 20250202
    objective_pred: 15697.8
    objective_true: 13688.5
    objective_diff: -2009.26
    objective_diff_pct: -12.8
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R708
    top_sensitivity_score: 0.4
    total_binding_change: 121
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 43.36
    overall_diagnosis: P_E_hat has the largest systematic bias (-42.94) and is the main trigger of constraint sensitivity
    top1_constraint: R708
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 105.916
    top2_constraint: R147
    top2_sensitivity: 0.383945
    top2_binding_change: -1
    top2_dual_max_change: 5.98634
    top3_constraint: R525
    top3_sensitivity: 0.375942
    top3_binding_change: 1
    top3_dual_max_change: 3.98549

  Period: 20250203
    objective_pred: 14975.7
    objective_true: 17104.8
    objective_diff: 2129.16
    objective_diff_pct: 14.22
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R708
    top_sensitivity_score: 0.4
    total_binding_change: 79
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 50.98
    overall_diagnosis: P_E_hat has the largest systematic bias (-50.98) and is the main trigger of constraint sensitivity
    top1_constraint: R708
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 121.13
    top2_constraint: R709
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 121.13
    top3_constraint: R710
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 121.13

  Period: 20250204
    objective_pred: 58357.6
    objective_true: 57560.1
    objective_diff: -797.57
    objective_diff_pct: -1.37
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R711
    top_sensitivity_score: 0.4
    total_binding_change: 63
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 28.11
    overall_diagnosis: P_E_hat has the largest systematic bias (-12.30) and is the main trigger of constraint sensitivity
    top1_constraint: R711
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 109.276
    top2_constraint: R155
    top2_sensitivity: 0.366883
    top2_binding_change: -1
    top2_dual_max_change: 1.72073
    top3_constraint: R400
    top3_sensitivity: 0.365154
    top3_binding_change: -1
    top3_dual_max_change: 1.28861

  Period: 20250205
    objective_pred: 163455
    objective_true: 168315
    objective_diff: 4859.91
    objective_diff_pct: 2.97
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R542
    top_sensitivity_score: 0.4
    total_binding_change: 64
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 42.26
    overall_diagnosis: P_E_hat has the largest systematic bias (-31.22) and is the main trigger of constraint sensitivity
    top1_constraint: R542
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 2168.09
    top2_constraint: R543
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 2161.84
    top3_constraint: R707
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 137.727

  Period: 20250206
    objective_pred: 23080.2
    objective_true: 15737.2
    objective_diff: -7342.98
    objective_diff_pct: -31.82
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R435
    top_sensitivity_score: 0.37
    total_binding_change: 88
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 44.41
    overall_diagnosis: P_E_hat has the largest systematic bias (-35.78) and is the main trigger of constraint sensitivity
    top1_constraint: R435
    top1_sensitivity: 0.370355
    top1_binding_change: 1
    top1_dual_max_change: 2.58875
    top2_constraint: R425
    top2_sensitivity: 0.369714
    top2_binding_change: 1
    top2_dual_max_change: 2.4284
    top3_constraint: R455
    top3_sensitivity: 0.367435
    top3_binding_change: 1
    top3_dual_max_change: 1.85875

  Period: 20250207
    objective_pred: 19662.2
    objective_true: 18478.8
    objective_diff: -1183.45
    objective_diff_pct: -6.02
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: R314
    top_sensitivity_score: 0.408
    total_binding_change: 81
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 52.37
    overall_diagnosis: P_E_hat has the largest systematic bias (-47.95) and is the main trigger of constraint sensitivity
    top1_constraint: R314
    top1_sensitivity: 0.408374
    top1_binding_change: -1
    top1_dual_max_change: 12.0935
    top2_constraint: R425
    top2_sensitivity: 0.382366
    top2_binding_change: 1
    top2_dual_max_change: 5.59157
    top3_constraint: R405
    top3_sensitivity: 0.382125
    top3_binding_change: 1
    top3_dual_max_change: 5.53127

  Period: 20250208
    objective_pred: 80335.4
    objective_true: 78756.9
    objective_diff: -1578.48
    objective_diff_pct: -1.96
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R493
    top_sensitivity_score: 0.4
    total_binding_change: 106
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 41.71
    overall_diagnosis: P_E_hat has the largest systematic bias (-41.07) and is the main trigger of constraint sensitivity
    top1_constraint: R493
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 1434.67
    top2_constraint: R495
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 1456.41
    top3_constraint: R405
    top3_sensitivity: 0.380249
    top3_binding_change: 1
    top3_dual_max_change: 5.06219

  Period: 20250209
    objective_pred: 17685.8
    objective_true: 11041.2
    objective_diff: -6644.57
    objective_diff_pct: -37.57
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: R583
    top_sensitivity_score: 0.403
    total_binding_change: 73
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 28.13
    overall_diagnosis: P_E_hat has the largest systematic bias (-27.00) and is the main trigger of constraint sensitivity
    top1_constraint: R583
    top1_sensitivity: 0.402822
    top1_binding_change: 1
    top1_dual_max_change: 10.7056
    top2_constraint: R429
    top2_sensitivity: 0.373755
    top2_binding_change: 1
    top2_dual_max_change: 3.43886
    top3_constraint: R535
    top3_sensitivity: 0.370447
    top3_binding_change: 1
    top3_dual_max_change: 2.61177

  Period: 20250210
    objective_pred: 18805.1
    objective_true: 21094.2
    objective_diff: 2289.18
    objective_diff_pct: 12.17
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 2
    top_sensitive_constraint: R39
    top_sensitivity_score: 0.448
    total_binding_change: 65
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 39.21
    overall_diagnosis: P_E_hat has the largest systematic bias (-36.42) and is the main trigger of constraint sensitivity
    top1_constraint: R39
    top1_sensitivity: 0.44787
    top1_binding_change: -1
    top1_dual_max_change: 21.9675
    top2_constraint: R583
    top2_sensitivity: 0.431936
    top2_binding_change: 1
    top2_dual_max_change: 17.984
    top3_constraint: R689
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 106.746

  Period: 20250211
    objective_pred: 14214.7
    objective_true: 10376
    objective_diff: -3838.69
    objective_diff_pct: -27.01
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R435
    top_sensitivity_score: 0.37
    total_binding_change: 86
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 32.21
    overall_diagnosis: P_E_hat has the largest systematic bias (-26.70) and is the main trigger of constraint sensitivity
    top1_constraint: R435
    top1_sensitivity: 0.369961
    top1_binding_change: 1
    top1_dual_max_change: 2.4902
    top2_constraint: R455
    top2_sensitivity: 0.369872
    top2_binding_change: 1
    top2_dual_max_change: 2.46804
    top3_constraint: R515
    top3_sensitivity: 0.369275
    top3_binding_change: 1
    top3_dual_max_change: 2.31869

  Period: 20250212
    objective_pred: 18189.2
    objective_true: 17134.5
    objective_diff: -1054.78
    objective_diff_pct: -5.8
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: R323
    top_sensitivity_score: 0.402
    total_binding_change: 96
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 37.2
    overall_diagnosis: P_E_hat has the largest systematic bias (-36.24) and is the main trigger of constraint sensitivity
    top1_constraint: R323
    top1_sensitivity: 0.40223
    top1_binding_change: 1
    top1_dual_max_change: 10.5574
    top2_constraint: R525
    top2_sensitivity: 0.378758
    top2_binding_change: 1
    top2_dual_max_change: 4.68958
    top3_constraint: R535
    top3_sensitivity: 0.370738
    top3_binding_change: 1
    top3_dual_max_change: 2.68439

  Period: 20250213
    objective_pred: 10975.7
    objective_true: 9580.31
    objective_diff: -1395.38
    objective_diff_pct: -12.71
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R425
    top_sensitivity_score: 0.375
    total_binding_change: 84
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 29.11
    overall_diagnosis: P_E_hat has the largest systematic bias (-23.71) and is the main trigger of constraint sensitivity
    top1_constraint: R425
    top1_sensitivity: 0.375241
    top1_binding_change: 1
    top1_dual_max_change: 3.81022
    top2_constraint: R385
    top2_sensitivity: 0.372617
    top2_binding_change: -1
    top2_dual_max_change: 3.15427
    top3_constraint: R445
    top3_sensitivity: 0.367092
    top3_binding_change: 1
    top3_dual_max_change: 1.77311

  Period: 20250214
    objective_pred: 9197.11
    objective_true: 6145.4
    objective_diff: -3051.71
    objective_diff_pct: -33.18
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R552
    top_sensitivity_score: 0.371
    total_binding_change: 83
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 34.21
    overall_diagnosis: P_E_hat has the largest systematic bias (-30.52) and is the main trigger of constraint sensitivity
    top1_constraint: R552
    top1_sensitivity: 0.370886
    top1_binding_change: -1
    top1_dual_max_change: 2.7214
    top2_constraint: R405
    top2_sensitivity: 0.367434
    top2_binding_change: 1
    top2_dual_max_change: 1.85847
    top3_constraint: R265
    top3_sensitivity: 0.36431
    top3_binding_change: 1
    top3_dual_max_change: 1.07748

  Period: 20250215
    objective_pred: 19900.9
    objective_true: 15447.9
    objective_diff: -4452.96
    objective_diff_pct: -22.38
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R583
    top_sensitivity_score: 0.396
    total_binding_change: 110
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 36.59
    overall_diagnosis: P_E_hat has the largest systematic bias (-35.87) and is the main trigger of constraint sensitivity
    top1_constraint: R583
    top1_sensitivity: 0.395728
    top1_binding_change: 1
    top1_dual_max_change: 8.9319
    top2_constraint: R154
    top2_sensitivity: 0.375308
    top2_binding_change: 1
    top2_dual_max_change: 3.8271
    top3_constraint: R147
    top3_sensitivity: 0.373617
    top3_binding_change: 1
    top3_dual_max_change: 3.40418

  Period: 20250216
    objective_pred: 36409.3
    objective_true: 19549.4
    objective_diff: -16859.9
    objective_diff_pct: -46.31
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R707
    top_sensitivity_score: 0.4
    total_binding_change: 69
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 49.87
    overall_diagnosis: P_E_hat has the largest systematic bias (-48.73) and is the main trigger of constraint sensitivity
    top1_constraint: R707
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 105.647
    top2_constraint: R694
    top2_sensitivity: 0.396284
    top2_binding_change: 0
    top2_dual_max_change: 99.071
    top3_constraint: R695
    top3_sensitivity: 0.384461
    top3_binding_change: 0
    top3_dual_max_change: 96.1153

  Period: 20250217
    objective_pred: 25055.7
    objective_true: 14276.3
    objective_diff: -10779.4
    objective_diff_pct: -43.02
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R156
    top_sensitivity_score: 0.376
    total_binding_change: 93
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 38.23
    overall_diagnosis: P_E_hat has the largest systematic bias (-33.98) and is the main trigger of constraint sensitivity
    top1_constraint: R156
    top1_sensitivity: 0.3757
    top1_binding_change: 1
    top1_dual_max_change: 3.92489
    top2_constraint: R545
    top2_sensitivity: 0.373327
    top2_binding_change: 1
    top2_dual_max_change: 3.33187
    top3_constraint: R506
    top3_sensitivity: 0.372442
    top3_binding_change: 1
    top3_dual_max_change: 3.11041

  Period: 20250218
    objective_pred: 24056.9
    objective_true: 14230.2
    objective_diff: -9826.62
    objective_diff_pct: -40.85
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R708
    top_sensitivity_score: 0.4
    total_binding_change: 103
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 41.55
    overall_diagnosis: P_E_hat has the largest systematic bias (-39.73) and is the main trigger of constraint sensitivity
    top1_constraint: R708
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 108.924
    top2_constraint: R525
    top2_sensitivity: 0.382305
    top2_binding_change: 1
    top2_dual_max_change: 5.57634
    top3_constraint: R535
    top3_sensitivity: 0.382273
    top3_binding_change: 1
    top3_dual_max_change: 5.56833

  Period: 20250219
    objective_pred: 14574.1
    objective_true: 8777.57
    objective_diff: -5796.51
    objective_diff_pct: -39.77
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: R323
    top_sensitivity_score: 0.424
    total_binding_change: 102
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 39.18
    overall_diagnosis: P_E_hat has the largest systematic bias (-39.11) and is the main trigger of constraint sensitivity
    top1_constraint: R323
    top1_sensitivity: 0.423551
    top1_binding_change: 1
    top1_dual_max_change: 15.8877
    top2_constraint: R475
    top2_sensitivity: 0.378599
    top2_binding_change: 1
    top2_dual_max_change: 4.64985
    top3_constraint: R485
    top3_sensitivity: 0.372263
    top3_binding_change: 1
    top3_dual_max_change: 3.06583

  Period: 20250220
    objective_pred: 16931.5
    objective_true: 10119.9
    objective_diff: -6811.62
    objective_diff_pct: -40.23
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R555
    top_sensitivity_score: 0.373
    total_binding_change: 95
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 33.82
    overall_diagnosis: P_E_hat has the largest systematic bias (-33.82) and is the main trigger of constraint sensitivity
    top1_constraint: R555
    top1_sensitivity: 0.373217
    top1_binding_change: 1
    top1_dual_max_change: 3.30417
    top2_constraint: R168
    top2_sensitivity: 0.371281
    top2_binding_change: 1
    top2_dual_max_change: 2.8202
    top3_constraint: R84
    top3_sensitivity: 0.366694
    top3_binding_change: -1
    top3_dual_max_change: 1.67346

  Period: 20250221
    objective_pred: 15580
    objective_true: 13212.6
    objective_diff: -2367.43
    objective_diff_pct: -15.2
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R515
    top_sensitivity_score: 0.369
    total_binding_change: 108
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 21.39
    overall_diagnosis: P_E_hat has the largest systematic bias (-20.40) and is the main trigger of constraint sensitivity
    top1_constraint: R515
    top1_sensitivity: 0.36907
    top1_binding_change: 1
    top1_dual_max_change: 2.26751
    top2_constraint: R149
    top2_sensitivity: 0.367727
    top2_binding_change: -1
    top2_dual_max_change: 1.93174
    top3_constraint: R153
    top3_sensitivity: 0.364903
    top3_binding_change: 1
    top3_dual_max_change: 1.22583

  Period: 20250222
    objective_pred: 21295.3
    objective_true: 13852.5
    objective_diff: -7442.82
    objective_diff_pct: -34.95
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R154
    top_sensitivity_score: 0.375
    total_binding_change: 79
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 29.56
    overall_diagnosis: P_E_hat has the largest systematic bias (-27.77) and is the main trigger of constraint sensitivity
    top1_constraint: R154
    top1_sensitivity: 0.374778
    top1_binding_change: 1
    top1_dual_max_change: 3.69441
    top2_constraint: R161
    top2_sensitivity: 0.370076
    top2_binding_change: -1
    top2_dual_max_change: 2.51891
    top3_constraint: R141
    top3_sensitivity: 0.364354
    top3_binding_change: -1
    top3_dual_max_change: 1.08839

  Period: 20250223
    objective_pred: 20698.8
    objective_true: 11674.7
    objective_diff: -9024.13
    objective_diff_pct: -43.6
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R515
    top_sensitivity_score: 0.384
    total_binding_change: 114
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 41.58
    overall_diagnosis: P_E_hat has the largest systematic bias (-40.21) and is the main trigger of constraint sensitivity
    top1_constraint: R515
    top1_sensitivity: 0.384033
    top1_binding_change: 1
    top1_dual_max_change: 6.00833
    top2_constraint: R585
    top2_sensitivity: 0.37536
    top2_binding_change: 1
    top2_dual_max_change: 3.84012
    top3_constraint: R505
    top3_sensitivity: 0.374267
    top3_binding_change: 1
    top3_dual_max_change: 3.56667

  Period: 20250224
    objective_pred: 19933.4
    objective_true: 14437.5
    objective_diff: -5495.97
    objective_diff_pct: -27.57
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R535
    top_sensitivity_score: 0.383
    total_binding_change: 104
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 40.45
    overall_diagnosis: P_E_hat has the largest systematic bias (-39.04) and is the main trigger of constraint sensitivity
    top1_constraint: R535
    top1_sensitivity: 0.383348
    top1_binding_change: 1
    top1_dual_max_change: 5.83691
    top2_constraint: R515
    top2_sensitivity: 0.379696
    top2_binding_change: 1
    top2_dual_max_change: 4.92395
    top3_constraint: R138
    top3_sensitivity: 0.3723
    top3_binding_change: 1
    top3_dual_max_change: 3.07499

  Period: 20250225
    objective_pred: 10150.6
    objective_true: 5266.66
    objective_diff: -4883.9
    objective_diff_pct: -48.11
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R455
    top_sensitivity_score: 0.375
    total_binding_change: 113
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 33.37
    overall_diagnosis: P_E_hat has the largest systematic bias (-33.37) and is the main trigger of constraint sensitivity
    top1_constraint: R455
    top1_sensitivity: 0.37501
    top1_binding_change: 1
    top1_dual_max_change: 3.7525
    top2_constraint: R545
    top2_sensitivity: 0.373097
    top2_binding_change: 1
    top2_dual_max_change: 3.27422
    top3_constraint: R395
    top3_sensitivity: 0.372928
    top3_binding_change: 1
    top3_dual_max_change: 3.23212

  Period: 20250226
    objective_pred: 19432.3
    objective_true: 13718.5
    objective_diff: -5713.81
    objective_diff_pct: -29.4
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R515
    top_sensitivity_score: 0.372
    total_binding_change: 86
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 25.13
    overall_diagnosis: P_E_hat has the largest systematic bias (-18.64) and is the main trigger of constraint sensitivity
    top1_constraint: R515
    top1_sensitivity: 0.372166
    top1_binding_change: 1
    top1_dual_max_change: 3.04153
    top2_constraint: R545
    top2_sensitivity: 0.365329
    top2_binding_change: 1
    top2_dual_max_change: 1.33232
    top3_constraint: R143
    top3_sensitivity: 0.365005
    top3_binding_change: -1
    top3_dual_max_change: 1.25115

  Period: 20250227
    objective_pred: 17443.4
    objective_true: 15109.5
    objective_diff: -2333.91
    objective_diff_pct: -13.38
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R707
    top_sensitivity_score: 0.4
    total_binding_change: 74
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 35.24
    overall_diagnosis: P_E_hat has the largest systematic bias (-33.65) and is the main trigger of constraint sensitivity
    top1_constraint: R707
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 106.771
    top2_constraint: R415
    top2_sensitivity: 0.372891
    top2_binding_change: 1
    top2_dual_max_change: 3.22281
    top3_constraint: R385
    top3_sensitivity: 0.369387
    top3_binding_change: 1
    top3_dual_max_change: 2.34682

  Period: 20250228
    objective_pred: 15419.7
    objective_true: 12068.2
    objective_diff: -3351.48
    objective_diff_pct: -21.74
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: R563
    top_sensitivity_score: 0.423
    total_binding_change: 109
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 43.69
    overall_diagnosis: P_E_hat has the largest systematic bias (-39.32) and is the main trigger of constraint sensitivity
    top1_constraint: R563
    top1_sensitivity: 0.422948
    top1_binding_change: -1
    top1_dual_max_change: 15.7371
    top2_constraint: R535
    top2_sensitivity: 0.374713
    top2_binding_change: 1
    top2_dual_max_change: 3.67836
    top3_constraint: R493
    top3_sensitivity: 0.372883
    top3_binding_change: -1
    top3_dual_max_change: 3.22071

[Detailed Attribution Reports for Top 6 Objective-Impact Periods]

------------------------------------------------------------
Detailed Attribution Report for Period 20250216 (|objective_diff|=16,859.91)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 36,409.32
  Actual scenario: 19,549.41
  Difference: -16,859.91 (-46.3%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R707
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=105.65, mean=105.65
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 105.6, indicating that forecast error materially changed the marginal value of this constraint

  [2] R694
      Sensitivity score: 0.396 | Priority: LOW
      Dual change: max=99.07, mean=99.07
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 99.1, indicating that forecast error materially changed the marginal value of this constraint

  [3] R695
      Sensitivity score: 0.384 | Priority: LOW
      Dual change: max=96.12, mean=96.12
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 96.1, indicating that forecast error materially changed the marginal value of this constraint

  [4] R708
      Sensitivity score: 0.379 | Priority: LOW
      Dual change: max=94.65, mean=94.65
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 94.7, indicating that forecast error materially changed the marginal value of this constraint

  [5] R166
      Sensitivity score: 0.366 | Priority: LOW
      Dual change: max=1.48, mean=1.48
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

[Decision Change Attribution]

  P_d:
    Maximum change: 16.72, mean change: 1.04
    Dominant constraint: R707 (contribution 0.0%)

  P_c:
    Maximum change: 85.31, mean change: 8.75
    Dominant constraint: R707 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 2.65
    Dominant constraint: R707 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.19
    Dominant constraint: R707 (contribution 0.0%)

  E:
    Maximum change: 34.34, mean change: 5.25
    Dominant constraint: R707 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 87 of 87 suggestions

  🟢 [LOW] R707 (sensitivity=0.400)
    Evidence: Maximum dual change is 105.6, mean dual change is 105.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R707 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R694 (sensitivity=0.396)
    Evidence: Maximum dual change is 99.1, mean dual change is 99.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R694 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R695 (sensitivity=0.384)
    Evidence: Maximum dual change is 96.1, mean dual change is 96.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R695 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R708 (sensitivity=0.379)
    Evidence: Maximum dual change is 94.7, mean dual change is 94.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R708 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R166 (sensitivity=0.366)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R166 moderately to leave buffer against forecast error

  🟢 [LOW] R700 (sensitivity=0.364)
    Evidence: Maximum dual change is 91.1, mean dual change is 91.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R700 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R450 (sensitivity=0.364)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R450 moderately to leave buffer against forecast error

  🟢 [LOW] R147 (sensitivity=0.364)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R147 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R529 (sensitivity=0.364)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R529 moderately to leave buffer against forecast error

  🟢 [LOW] R460 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R460 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R168 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R168 moderately to leave buffer against forecast error

  🟢 [LOW] R141 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R141 moderately to leave buffer against forecast error

  🟢 [LOW] R420 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R420 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R325 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R325 moderately to leave buffer against forecast error

  🟢 [LOW] R528 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R528 moderately to leave buffer against forecast error

  🟢 [LOW] R449 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R449 moderately to leave buffer against forecast error

  🟢 [LOW] R509 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R509 moderately to leave buffer against forecast error

  🟢 [LOW] R159 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R159 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R418 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R418 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R153 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R153 moderately to leave buffer against forecast error

  🟢 [LOW] R448 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R448 moderately to leave buffer against forecast error

  🟢 [LOW] R478 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R478 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R507 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R507 moderately to leave buffer against forecast error

  🟢 [LOW] R527 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R527 moderately to leave buffer against forecast error

  🟢 [LOW] R447 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R447 moderately to leave buffer against forecast error

  🟢 [LOW] R315 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R315 moderately to leave buffer against forecast error

  🟢 [LOW] R477 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R477 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R367 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R367 moderately to leave buffer against forecast error

  🟢 [LOW] R122 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R122 moderately to leave buffer against forecast error

  🟢 [LOW] R358 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R358 moderately to leave buffer against forecast error

  🟢 [LOW] R417 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R417 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R419 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R419 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R202 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R202 moderately to leave buffer against forecast error

  🟢 [LOW] R292 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R292 moderately to leave buffer against forecast error

  🟢 [LOW] R479 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R479 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R10 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R10 moderately to leave buffer against forecast error

  🟢 [LOW] R12 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R12 moderately to leave buffer against forecast error

  🟢 [LOW] R120 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R120 moderately to leave buffer against forecast error

  🟢 [LOW] R14 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R14 moderately to leave buffer against forecast error

  🟢 [LOW] R16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R16 moderately to leave buffer against forecast error

  🟢 [LOW] R431 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R431 moderately to leave buffer against forecast error

  🟢 [LOW] R441 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R441 moderately to leave buffer against forecast error

  🟢 [LOW] R451 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R451 moderately to leave buffer against forecast error

  🟢 [LOW] R47 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R47 moderately to leave buffer against forecast error

  🟢 [LOW] R471 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R471 moderately to leave buffer against forecast error

  🟢 [LOW] R53 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R53 moderately to leave buffer against forecast error

  🟢 [LOW] R546 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R546 moderately to leave buffer against forecast error

  🟢 [LOW] R55 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R55 moderately to leave buffer against forecast error

  🟢 [LOW] R556 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R556 moderately to leave buffer against forecast error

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

  🟢 [LOW] R64 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R64 moderately to leave buffer against forecast error

  🟢 [LOW] R70 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R70 moderately to leave buffer against forecast error

  🟢 [LOW] R81 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R81 moderately to leave buffer against forecast error

  🟢 [LOW] R11 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R11 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R13 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R13 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R15 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R15 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R17 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R17 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R46 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R46 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R54 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R54 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R80 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R80 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R65 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R65 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R71 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R71 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R391 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R391 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R501 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R501 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R551 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R551 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R521 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R521 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R574 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R574 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R575 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R575 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R576 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R576 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R661 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R661 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R571 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R571 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R696 (sensitivity=0.347)
    Evidence: Maximum dual change is 86.7, mean dual change is 86.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R696 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R697 (sensitivity=0.341)
    Evidence: Maximum dual change is 85.4, mean dual change is 85.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R697 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R698 (sensitivity=0.341)
    Evidence: Maximum dual change is 85.4, mean dual change is 85.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R698 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R701 (sensitivity=0.340)
    Evidence: Maximum dual change is 85.1, mean dual change is 85.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R701 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R699 (sensitivity=0.338)
    Evidence: Maximum dual change is 84.5, mean dual change is 84.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R699 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R693 (sensitivity=0.327)
    Evidence: Maximum dual change is 81.7, mean dual change is 81.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R693 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R702 (sensitivity=0.315)
    Evidence: Maximum dual change is 78.8, mean dual change is 78.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R702 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R135 (sensitivity=0.300)

  🟢 [LOW] R157 (sensitivity=0.300)

  🟢 [LOW] R161 (sensitivity=0.300)

  🟢 [LOW] R167 (sensitivity=0.300)

  🟢 [LOW] R45 (sensitivity=0.300)

  🟢 [LOW] R531 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-48.73) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250217 (|objective_diff|=10,779.44)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 25,055.74
  Actual scenario: 14,276.30
  Difference: -10,779.44 (-43.0%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R156
      Sensitivity score: 0.376 | Priority: LOW
      Dual change: max=3.92, mean=3.92
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [2] R545
      Sensitivity score: 0.373 | Priority: LOW
      Dual change: max=3.33, mean=3.33
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [3] R506
      Sensitivity score: 0.372 | Priority: LOW
      Dual change: max=3.11, mean=3.11
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [4] R516
      Sensitivity score: 0.372 | Priority: LOW
      Dual change: max=2.95, mean=2.95
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [5] R526
      Sensitivity score: 0.369 | Priority: LOW
      Dual change: max=2.35, mean=2.35
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 5.29
    Dominant constraint: R156 (contribution 0.0%)

  P_c:
    Maximum change: 75.00, mean change: 8.08
    Dominant constraint: R156 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 3.91
    Dominant constraint: R156 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.27
    Dominant constraint: R156 (contribution 0.0%)

  E:
    Maximum change: 44.79, mean change: 7.06
    Dominant constraint: R156 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 101 of 101 suggestions

  🟢 [LOW] R156 (sensitivity=0.376)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R156 moderately to leave buffer against forecast error

  🟢 [LOW] R545 (sensitivity=0.373)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R545 moderately to leave buffer against forecast error

  🟢 [LOW] R506 (sensitivity=0.372)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R506 moderately to leave buffer against forecast error

  🟢 [LOW] R516 (sensitivity=0.372)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R516 moderately to leave buffer against forecast error

  🟢 [LOW] R526 (sensitivity=0.369)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R526 moderately to leave buffer against forecast error

  🟢 [LOW] R510 (sensitivity=0.366)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R510 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R438 (sensitivity=0.364)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R438 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R133 (sensitivity=0.364)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R133 moderately to leave buffer against forecast error

  🟢 [LOW] R380 (sensitivity=0.364)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R380 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R508 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R508 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R160 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R160 moderately to leave buffer against forecast error

  🟢 [LOW] R162 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R162 moderately to leave buffer against forecast error

  🟢 [LOW] R555 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R555 moderately to leave buffer against forecast error

  🟢 [LOW] R536 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R536 moderately to leave buffer against forecast error

  🟢 [LOW] R470 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R470 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R428 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R428 moderately to leave buffer against forecast error

  🟢 [LOW] R143 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R143 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R378 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R378 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R172 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R172 moderately to leave buffer against forecast error

  🟢 [LOW] R427 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R427 moderately to leave buffer against forecast error

  🟢 [LOW] R509 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R509 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R164 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R164 moderately to leave buffer against forecast error

  🟢 [LOW] R507 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R507 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R468 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R468 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R147 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R147 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R139 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R139 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R467 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R467 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R449 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R449 moderately to leave buffer against forecast error

  🟢 [LOW] R377 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R377 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R429 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R429 moderately to leave buffer against forecast error

  🟢 [LOW] R379 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R379 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R409 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R409 moderately to leave buffer against forecast error

  🟢 [LOW] R124 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R124 moderately to leave buffer against forecast error

  🟢 [LOW] R493 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R493 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R503 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R503 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R165 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R165 moderately to leave buffer against forecast error

  🟢 [LOW] R541 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R541 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R10 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R10 moderately to leave buffer against forecast error

  🟢 [LOW] R12 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R12 moderately to leave buffer against forecast error

  🟢 [LOW] R14 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R14 moderately to leave buffer against forecast error

  🟢 [LOW] R16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R16 moderately to leave buffer against forecast error

  🟢 [LOW] R168 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R168 moderately to leave buffer against forecast error

  🟢 [LOW] R323 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R323 moderately to leave buffer against forecast error

  🟢 [LOW] R324 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R324 moderately to leave buffer against forecast error

  🟢 [LOW] R325 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R325 moderately to leave buffer against forecast error

  🟢 [LOW] R326 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R326 moderately to leave buffer against forecast error

  🟢 [LOW] R333 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R333 moderately to leave buffer against forecast error

  🟢 [LOW] R391 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R391 moderately to leave buffer against forecast error

  🟢 [LOW] R401 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R401 moderately to leave buffer against forecast error

  🟢 [LOW] R431 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R431 moderately to leave buffer against forecast error

  🟢 [LOW] R451 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R451 moderately to leave buffer against forecast error

  🟢 [LOW] R461 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R461 moderately to leave buffer against forecast error

  🟢 [LOW] R486 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R486 moderately to leave buffer against forecast error

  🟢 [LOW] R491 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R491 moderately to leave buffer against forecast error

  🟢 [LOW] R496 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R496 moderately to leave buffer against forecast error

  🟢 [LOW] R55 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R55 moderately to leave buffer against forecast error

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

  🟢 [LOW] R60 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R60 moderately to leave buffer against forecast error

  🟢 [LOW] R64 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R64 moderately to leave buffer against forecast error

  🟢 [LOW] R74 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R74 moderately to leave buffer against forecast error

  🟢 [LOW] R8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R8 moderately to leave buffer against forecast error

  🟢 [LOW] R83 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R83 moderately to leave buffer against forecast error

  🟢 [LOW] R91 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R91 moderately to leave buffer against forecast error

  🟢 [LOW] R93 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R93 moderately to leave buffer against forecast error

  🟢 [LOW] R94 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R94 moderately to leave buffer against forecast error

  🟢 [LOW] R13 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R13 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R15 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R15 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R17 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R17 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R61 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R61 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R7 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R7 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R82 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R82 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R9 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R9 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R90 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R90 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R92 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R92 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R75 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R75 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R95 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R95 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R11 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R11 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R65 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R65 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R484 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R484 to prevent forecast error from causing the constraint to be overlooked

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

  🟢 [LOW] R521 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R521 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R251 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R251 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R561 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R561 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R631 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R631 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R571 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R571 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R671 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R671 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R107 (sensitivity=0.300)

  🟢 [LOW] R161 (sensitivity=0.300)

  🟢 [LOW] R167 (sensitivity=0.300)

  🟢 [LOW] R418 (sensitivity=0.300)

  🟢 [LOW] R593 (sensitivity=0.300)

  🟢 [LOW] R594 (sensitivity=0.300)

  🟢 [LOW] R595 (sensitivity=0.300)

  🟢 [LOW] R596 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-33.98) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250218 (|objective_diff|=9,826.62)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 24,056.87
  Actual scenario: 14,230.25
  Difference: -9,826.62 (-40.9%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R708
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=108.92, mean=108.92
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 108.9, indicating that forecast error materially changed the marginal value of this constraint

  [2] R525
      Sensitivity score: 0.382 | Priority: LOW
      Dual change: max=5.58, mean=5.58
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [3] R535
      Sensitivity score: 0.382 | Priority: LOW
      Dual change: max=5.57, mean=5.57
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [4] R545
      Sensitivity score: 0.377 | Priority: LOW
      Dual change: max=4.32, mean=4.32
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [5] R495
      Sensitivity score: 0.375 | Priority: LOW
      Dual change: max=3.78, mean=3.78
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 3.06
    Dominant constraint: R708 (contribution 0.0%)

  P_c:
    Maximum change: 50.00, mean change: 9.80
    Dominant constraint: R708 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 5.35
    Dominant constraint: R708 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.17
    Dominant constraint: R708 (contribution 0.0%)

  E:
    Maximum change: 26.88, mean change: 6.97
    Dominant constraint: R708 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 122 of 122 suggestions

  🟢 [LOW] R708 (sensitivity=0.400)
    Evidence: Maximum dual change is 108.9, mean dual change is 108.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R708 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R525 (sensitivity=0.382)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R525 moderately to leave buffer against forecast error

  🟢 [LOW] R535 (sensitivity=0.382)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R535 moderately to leave buffer against forecast error

  🟢 [LOW] R545 (sensitivity=0.377)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R545 moderately to leave buffer against forecast error

  🟢 [LOW] R495 (sensitivity=0.375)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R495 moderately to leave buffer against forecast error

  🟢 [LOW] R438 (sensitivity=0.374)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R438 moderately to leave buffer against forecast error

  🟢 [LOW] R156 (sensitivity=0.373)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R156 moderately to leave buffer against forecast error

  🟢 [LOW] R515 (sensitivity=0.372)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R515 moderately to leave buffer against forecast error

  🟢 [LOW] R555 (sensitivity=0.368)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R555 moderately to leave buffer against forecast error

  🟢 [LOW] R506 (sensitivity=0.367)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R506 moderately to leave buffer against forecast error

  🟢 [LOW] R164 (sensitivity=0.367)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R164 moderately to leave buffer against forecast error

  🟢 [LOW] R526 (sensitivity=0.366)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R526 moderately to leave buffer against forecast error

  🟢 [LOW] R516 (sensitivity=0.366)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R516 moderately to leave buffer against forecast error

  🟢 [LOW] R107 (sensitivity=0.365)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R107 moderately to leave buffer against forecast error

  🟢 [LOW] R145 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R145 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R480 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R480 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R160 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R160 moderately to leave buffer against forecast error

  🟢 [LOW] R162 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R162 moderately to leave buffer against forecast error

  🟢 [LOW] R450 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R450 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R163 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R163 moderately to leave buffer against forecast error

  🟢 [LOW] R528 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R528 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R139 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R139 moderately to leave buffer against forecast error

  🟢 [LOW] R408 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R408 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R527 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R527 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R529 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R529 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R478 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R478 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R477 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R477 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R248 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R248 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R387 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R387 moderately to leave buffer against forecast error

  🟢 [LOW] R135 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R135 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R437 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R437 moderately to leave buffer against forecast error

  🟢 [LOW] R407 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R407 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R439 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R439 moderately to leave buffer against forecast error

  🟢 [LOW] R247 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R247 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R552 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R552 moderately to leave buffer against forecast error

  🟢 [LOW] R126 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R126 moderately to leave buffer against forecast error

  🟢 [LOW] R448 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R448 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R389 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R389 moderately to leave buffer against forecast error

  🟢 [LOW] R249 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R249 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R165 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R165 moderately to leave buffer against forecast error

  🟢 [LOW] R541 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R541 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R512 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R512 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R492 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R492 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R409 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R409 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R542 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R542 moderately to leave buffer against forecast error

  🟢 [LOW] R166 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R166 moderately to leave buffer against forecast error

  🟢 [LOW] R622 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R622 moderately to leave buffer against forecast error

  🟢 [LOW] R531 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R531 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R642 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R642 moderately to leave buffer against forecast error

  🟢 [LOW] R10 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R10 moderately to leave buffer against forecast error

  🟢 [LOW] R12 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R12 moderately to leave buffer against forecast error

  🟢 [LOW] R14 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R14 moderately to leave buffer against forecast error

  🟢 [LOW] R168 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R168 moderately to leave buffer against forecast error

  🟢 [LOW] R20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R20 moderately to leave buffer against forecast error

  🟢 [LOW] R313 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R313 moderately to leave buffer against forecast error

  🟢 [LOW] R314 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R314 moderately to leave buffer against forecast error

  🟢 [LOW] R315 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R315 moderately to leave buffer against forecast error

  🟢 [LOW] R316 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R316 moderately to leave buffer against forecast error

  🟢 [LOW] R343 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R343 moderately to leave buffer against forecast error

  🟢 [LOW] R356 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R356 moderately to leave buffer against forecast error

  🟢 [LOW] R366 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R366 moderately to leave buffer against forecast error

  🟢 [LOW] R391 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R391 moderately to leave buffer against forecast error

  🟢 [LOW] R421 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R421 moderately to leave buffer against forecast error

  🟢 [LOW] R441 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R441 moderately to leave buffer against forecast error

  🟢 [LOW] R461 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R461 moderately to leave buffer against forecast error

  🟢 [LOW] R47 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R47 moderately to leave buffer against forecast error

  🟢 [LOW] R471 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R471 moderately to leave buffer against forecast error

  🟢 [LOW] R486 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R486 moderately to leave buffer against forecast error

  🟢 [LOW] R496 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R496 moderately to leave buffer against forecast error

  🟢 [LOW] R536 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R536 moderately to leave buffer against forecast error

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

  🟢 [LOW] R64 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R64 moderately to leave buffer against forecast error

  🟢 [LOW] R661 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R661 moderately to leave buffer against forecast error

  🟢 [LOW] R74 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R74 moderately to leave buffer against forecast error

  🟢 [LOW] R86 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R86 moderately to leave buffer against forecast error

  🟢 [LOW] R90 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R90 moderately to leave buffer against forecast error

  🟢 [LOW] R65 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R65 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R87 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R87 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R91 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R91 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R15 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R15 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R75 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R75 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R21 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R21 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R13 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R13 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R11 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R11 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R251 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R251 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R352 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R352 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R362 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R362 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R482 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R482 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R502 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R502 to prevent forecast error from causing the constraint to be overlooked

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

  🟢 [LOW] R411 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R411 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R401 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R401 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R561 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R561 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R261 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R261 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R301 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R301 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R641 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R641 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R271 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R271 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R571 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R571 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R702 (sensitivity=0.328)
    Evidence: Maximum dual change is 81.9, mean dual change is 81.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R702 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R706 (sensitivity=0.325)
    Evidence: Maximum dual change is 81.2, mean dual change is 81.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R706 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R129 (sensitivity=0.300)

  🟢 [LOW] R131 (sensitivity=0.300)

  🟢 [LOW] R137 (sensitivity=0.300)

  🟢 [LOW] R155 (sensitivity=0.300)

  🟢 [LOW] R157 (sensitivity=0.300)

  🟢 [LOW] R159 (sensitivity=0.300)

  🟢 [LOW] R167 (sensitivity=0.300)

  🟢 [LOW] R323 (sensitivity=0.300)

  🟢 [LOW] R324 (sensitivity=0.300)

  🟢 [LOW] R325 (sensitivity=0.300)

  🟢 [LOW] R326 (sensitivity=0.300)

  🟢 [LOW] R378 (sensitivity=0.300)

  🟢 [LOW] R583 (sensitivity=0.300)

  🟢 [LOW] R584 (sensitivity=0.300)

  🟢 [LOW] R585 (sensitivity=0.300)

  🟢 [LOW] R586 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-39.73) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250223 (|objective_diff|=9,024.13)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 20,698.81
  Actual scenario: 11,674.69
  Difference: -9,024.13 (-43.6%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R515
      Sensitivity score: 0.384 | Priority: LOW
      Dual change: max=6.01, mean=6.01
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [2] R585
      Sensitivity score: 0.375 | Priority: LOW
      Dual change: max=3.84, mean=3.84
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [3] R505
      Sensitivity score: 0.374 | Priority: LOW
      Dual change: max=3.57, mean=3.57
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [4] R535
      Sensitivity score: 0.371 | Priority: LOW
      Dual change: max=2.67, mean=2.67
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [5] R545
      Sensitivity score: 0.369 | Priority: LOW
      Dual change: max=2.37, mean=2.37
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 4.21
    Dominant constraint: R515 (contribution 0.0%)

  P_c:
    Maximum change: 82.69, mean change: 9.62
    Dominant constraint: R515 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 4.81
    Dominant constraint: R515 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.23
    Dominant constraint: R515 (contribution 0.0%)

  E:
    Maximum change: 44.84, mean change: 7.59
    Dominant constraint: R704 (contribution 5.4%)

[Improvement Suggestions]
  Showing top 130 of 130 suggestions

  🟢 [LOW] R515 (sensitivity=0.384)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R515 moderately to leave buffer against forecast error

  🟢 [LOW] R585 (sensitivity=0.375)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R585 moderately to leave buffer against forecast error

  🟢 [LOW] R505 (sensitivity=0.374)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R505 moderately to leave buffer against forecast error

  🟢 [LOW] R535 (sensitivity=0.371)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R535 moderately to leave buffer against forecast error

  🟢 [LOW] R545 (sensitivity=0.369)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R545 moderately to leave buffer against forecast error

  🟢 [LOW] R495 (sensitivity=0.369)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R495 moderately to leave buffer against forecast error

  🟢 [LOW] R156 (sensitivity=0.368)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R156 moderately to leave buffer against forecast error

  🟢 [LOW] R158 (sensitivity=0.368)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R158 moderately to leave buffer against forecast error

  🟢 [LOW] R225 (sensitivity=0.367)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R225 moderately to leave buffer against forecast error

  🟢 [LOW] R235 (sensitivity=0.367)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R235 moderately to leave buffer against forecast error

  🟢 [LOW] R195 (sensitivity=0.366)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R195 moderately to leave buffer against forecast error

  🟢 [LOW] R215 (sensitivity=0.366)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R215 moderately to leave buffer against forecast error

  🟢 [LOW] R285 (sensitivity=0.365)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R285 moderately to leave buffer against forecast error

  🟢 [LOW] R255 (sensitivity=0.364)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R255 moderately to leave buffer against forecast error

  🟢 [LOW] R275 (sensitivity=0.364)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R275 moderately to leave buffer against forecast error

  🟢 [LOW] R295 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R295 moderately to leave buffer against forecast error

  🟢 [LOW] R103 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R103 moderately to leave buffer against forecast error

  🟢 [LOW] R230 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R230 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R665 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R665 moderately to leave buffer against forecast error

  🟢 [LOW] R151 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R151 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R566 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R566 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R139 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R139 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R468 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R468 moderately to leave buffer against forecast error

  🟢 [LOW] R133 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R133 moderately to leave buffer against forecast error

  🟢 [LOW] R478 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R478 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R408 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R408 moderately to leave buffer against forecast error

  🟢 [LOW] R143 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R143 moderately to leave buffer against forecast error

  🟢 [LOW] R428 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R428 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R378 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R378 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R163 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R163 moderately to leave buffer against forecast error

  🟢 [LOW] R527 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R527 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R529 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R529 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R467 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R467 moderately to leave buffer against forecast error

  🟢 [LOW] R479 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R479 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R129 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R129 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R162 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R162 moderately to leave buffer against forecast error

  🟢 [LOW] R469 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R469 moderately to leave buffer against forecast error

  🟢 [LOW] R407 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R407 moderately to leave buffer against forecast error

  🟢 [LOW] R205 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R205 moderately to leave buffer against forecast error

  🟢 [LOW] R228 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R228 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R427 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R427 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R377 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R377 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R104 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R104 moderately to leave buffer against forecast error

  🟢 [LOW] R357 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R357 moderately to leave buffer against forecast error

  🟢 [LOW] R147 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R147 moderately to leave buffer against forecast error

  🟢 [LOW] R449 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R449 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R229 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R229 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R227 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R227 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R108 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R108 moderately to leave buffer against forecast error

  🟢 [LOW] R160 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R160 moderately to leave buffer against forecast error

  🟢 [LOW] R409 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R409 moderately to leave buffer against forecast error

  🟢 [LOW] R379 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R379 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R360 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R360 moderately to leave buffer against forecast error

  🟢 [LOW] R98 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R98 moderately to leave buffer against forecast error

  🟢 [LOW] R429 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R429 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R137 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R137 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R492 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R492 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R482 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R482 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R359 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R359 moderately to leave buffer against forecast error

  🟢 [LOW] R531 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R531 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R100 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R100 moderately to leave buffer against forecast error

  🟢 [LOW] R102 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R102 moderately to leave buffer against forecast error

  🟢 [LOW] R112 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R112 moderately to leave buffer against forecast error

  🟢 [LOW] R114 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R114 moderately to leave buffer against forecast error

  🟢 [LOW] R116 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R116 moderately to leave buffer against forecast error

  🟢 [LOW] R164 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R164 moderately to leave buffer against forecast error

  🟢 [LOW] R166 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R166 moderately to leave buffer against forecast error

  🟢 [LOW] R190 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R190 moderately to leave buffer against forecast error

  🟢 [LOW] R2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R2 moderately to leave buffer against forecast error

  🟢 [LOW] R20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R20 moderately to leave buffer against forecast error

  🟢 [LOW] R346 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R346 moderately to leave buffer against forecast error

  🟢 [LOW] R401 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R401 moderately to leave buffer against forecast error

  🟢 [LOW] R45 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R45 moderately to leave buffer against forecast error

  🟢 [LOW] R471 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R471 moderately to leave buffer against forecast error

  🟢 [LOW] R48 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R48 moderately to leave buffer against forecast error

  🟢 [LOW] R486 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R486 moderately to leave buffer against forecast error

  🟢 [LOW] R496 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R496 moderately to leave buffer against forecast error

  🟢 [LOW] R506 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R506 moderately to leave buffer against forecast error

  🟢 [LOW] R526 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R526 moderately to leave buffer against forecast error

  🟢 [LOW] R583 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R583 moderately to leave buffer against forecast error

  🟢 [LOW] R584 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R584 moderately to leave buffer against forecast error

  🟢 [LOW] R586 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R586 moderately to leave buffer against forecast error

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

  🟢 [LOW] R8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R8 moderately to leave buffer against forecast error

  🟢 [LOW] R81 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R81 moderately to leave buffer against forecast error

  🟢 [LOW] R92 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R92 moderately to leave buffer against forecast error

  🟢 [LOW] R94 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R94 moderately to leave buffer against forecast error

  🟢 [LOW] R96 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R96 moderately to leave buffer against forecast error

  🟢 [LOW] R21 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R21 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R3 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R3 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R49 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R49 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R61 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R61 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R80 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R80 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R9 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R9 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R93 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R93 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R73 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R73 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R95 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R95 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R231 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R231 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R76 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R76 to prevent forecast error from causing the constraint to be overlooked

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

  🟢 [LOW] R78 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R78 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R451 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R451 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R371 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R371 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R551 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R551 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R671 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R671 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R641 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R641 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R621 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R621 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R561 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R561 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R704 (sensitivity=0.329)
    Evidence: Maximum dual change is 82.3, mean dual change is 82.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R704 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R705 (sensitivity=0.329)
    Evidence: Maximum dual change is 82.3, mean dual change is 82.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R705 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R127 (sensitivity=0.300)

  🟢 [LOW] R131 (sensitivity=0.300)

  🟢 [LOW] R155 (sensitivity=0.300)

  🟢 [LOW] R165 (sensitivity=0.300)

  🟢 [LOW] R361 (sensitivity=0.300)

  🟢 [LOW] R391 (sensitivity=0.300)

  🟢 [LOW] R411 (sensitivity=0.300)

  🟢 [LOW] R508 (sensitivity=0.300)

  🟢 [LOW] R514 (sensitivity=0.300)

  🟢 [LOW] R573 (sensitivity=0.300)

  🟢 [LOW] R574 (sensitivity=0.300)

  🟢 [LOW] R575 (sensitivity=0.300)

  🟢 [LOW] R576 (sensitivity=0.300)

  🟢 [LOW] R7 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-40.21) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250222 (|objective_diff|=7,442.82)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 21,295.30
  Actual scenario: 13,852.47
  Difference: -7,442.82 (-35.0%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R154
      Sensitivity score: 0.375 | Priority: LOW
      Dual change: max=3.69, mean=3.69
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [2] R161
      Sensitivity score: 0.370 | Priority: LOW
      Dual change: max=2.52, mean=2.52
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [3] R141
      Sensitivity score: 0.364 | Priority: LOW
      Dual change: max=1.09, mean=1.09
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [4] R484
      Sensitivity score: 0.363 | Priority: LOW
      Dual change: max=0.83, mean=0.83
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [5] R420
      Sensitivity score: 0.363 | Priority: LOW
      Dual change: max=0.67, mean=0.67
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 2.85
    Dominant constraint: R154 (contribution 0.0%)

  P_c:
    Maximum change: 66.67, mean change: 7.65
    Dominant constraint: R154 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 2.84
    Dominant constraint: R154 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.29
    Dominant constraint: R154 (contribution 0.0%)

  E:
    Maximum change: 28.58, mean change: 4.46
    Dominant constraint: R154 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 86 of 86 suggestions

  🟢 [LOW] R154 (sensitivity=0.375)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R154 moderately to leave buffer against forecast error

  🟢 [LOW] R161 (sensitivity=0.370)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R161 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R141 (sensitivity=0.364)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R141 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R484 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R484 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R420 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R420 moderately to leave buffer against forecast error

  🟢 [LOW] R360 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R360 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R410 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R410 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R408 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R408 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R428 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R428 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R430 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R430 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R145 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R145 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R137 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R137 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R518 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R518 moderately to leave buffer against forecast error

  🟢 [LOW] R519 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R519 moderately to leave buffer against forecast error

  🟢 [LOW] R467 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R467 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R469 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R469 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R417 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R417 moderately to leave buffer against forecast error

  🟢 [LOW] R517 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R517 moderately to leave buffer against forecast error

  🟢 [LOW] R419 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R419 moderately to leave buffer against forecast error

  🟢 [LOW] R439 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R439 moderately to leave buffer against forecast error

  🟢 [LOW] R397 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R397 moderately to leave buffer against forecast error

  🟢 [LOW] R457 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R457 moderately to leave buffer against forecast error

  🟢 [LOW] R149 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R149 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R399 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R399 moderately to leave buffer against forecast error

  🟢 [LOW] R532 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R532 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R437 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R437 moderately to leave buffer against forecast error

  🟢 [LOW] R174 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R174 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R483 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R483 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R357 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R357 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R302 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R302 moderately to leave buffer against forecast error

  🟢 [LOW] R482 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R482 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R612 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R612 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R10 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R10 moderately to leave buffer against forecast error

  🟢 [LOW] R12 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R12 moderately to leave buffer against forecast error

  🟢 [LOW] R14 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R14 moderately to leave buffer against forecast error

  🟢 [LOW] R16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R16 moderately to leave buffer against forecast error

  🟢 [LOW] R18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R18 moderately to leave buffer against forecast error

  🟢 [LOW] R20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R20 moderately to leave buffer against forecast error

  🟢 [LOW] R24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R24 moderately to leave buffer against forecast error

  🟢 [LOW] R371 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R371 moderately to leave buffer against forecast error

  🟢 [LOW] R4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R4 moderately to leave buffer against forecast error

  🟢 [LOW] R421 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R421 moderately to leave buffer against forecast error

  🟢 [LOW] R43 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R43 moderately to leave buffer against forecast error

  🟢 [LOW] R521 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R521 moderately to leave buffer against forecast error

  🟢 [LOW] R536 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R536 moderately to leave buffer against forecast error

  🟢 [LOW] R58 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R58 moderately to leave buffer against forecast error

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

  🟢 [LOW] R8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R8 moderately to leave buffer against forecast error

  🟢 [LOW] R81 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R81 moderately to leave buffer against forecast error

  🟢 [LOW] R82 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R82 moderately to leave buffer against forecast error

  🟢 [LOW] R94 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R94 moderately to leave buffer against forecast error

  🟢 [LOW] R11 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R11 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R13 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R13 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R17 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R17 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R19 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R19 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R21 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R21 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R25 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R25 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R5 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R5 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R59 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R59 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R7 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R7 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R80 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R80 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R83 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R83 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R9 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R9 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R15 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R15 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R95 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R95 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R481 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R481 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R574 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R574 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R575 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R575 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R576 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R576 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R621 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R621 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R641 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R641 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R271 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R271 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R561 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R561 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R651 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R651 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R661 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R661 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R671 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R671 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R153 (sensitivity=0.300)

  🟢 [LOW] R159 (sensitivity=0.300)

  🟢 [LOW] R165 (sensitivity=0.300)

  🟢 [LOW] R441 (sensitivity=0.300)

  🟢 [LOW] R461 (sensitivity=0.300)

  🟢 [LOW] R498 (sensitivity=0.300)

  🟢 [LOW] R528 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-27.77) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250206 (|objective_diff|=7,342.98)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 23,080.23
  Actual scenario: 15,737.24
  Difference: -7,342.98 (-31.8%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R435
      Sensitivity score: 0.370 | Priority: LOW
      Dual change: max=2.59, mean=2.59
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [2] R425
      Sensitivity score: 0.370 | Priority: LOW
      Dual change: max=2.43, mean=2.43
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [3] R455
      Sensitivity score: 0.367 | Priority: LOW
      Dual change: max=1.86, mean=1.86
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [4] R355
      Sensitivity score: 0.366 | Priority: LOW
      Dual change: max=1.58, mean=1.58
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [5] R105
      Sensitivity score: 0.366 | Priority: LOW
      Dual change: max=1.42, mean=1.42
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 1.19
    Dominant constraint: R435 (contribution 0.0%)

  P_c:
    Maximum change: 53.83, mean change: 7.45
    Dominant constraint: R435 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 3.44
    Dominant constraint: R703 (contribution 4.1%)

  u:
    Maximum change: 1.00, mean change: 0.19
    Dominant constraint: R703 (contribution 4.1%)

  E:
    Maximum change: 26.91, mean change: 4.94
    Dominant constraint: R703 (contribution 4.1%)

[Improvement Suggestions]
  Showing top 95 of 95 suggestions

  🟢 [LOW] R435 (sensitivity=0.370)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R435 moderately to leave buffer against forecast error

  🟢 [LOW] R425 (sensitivity=0.370)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R425 moderately to leave buffer against forecast error

  🟢 [LOW] R455 (sensitivity=0.367)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R455 moderately to leave buffer against forecast error

  🟢 [LOW] R355 (sensitivity=0.366)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R355 moderately to leave buffer against forecast error

  🟢 [LOW] R105 (sensitivity=0.366)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R105 moderately to leave buffer against forecast error

  🟢 [LOW] R240 (sensitivity=0.366)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R240 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R470 (sensitivity=0.364)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R470 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R465 (sensitivity=0.364)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R465 moderately to leave buffer against forecast error

  🟢 [LOW] R375 (sensitivity=0.364)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R375 moderately to leave buffer against forecast error

  🟢 [LOW] R475 (sensitivity=0.364)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R475 moderately to leave buffer against forecast error

  🟢 [LOW] R365 (sensitivity=0.364)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R365 moderately to leave buffer against forecast error

  🟢 [LOW] R415 (sensitivity=0.364)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R415 moderately to leave buffer against forecast error

  🟢 [LOW] R169 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R169 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R558 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R558 moderately to leave buffer against forecast error

  🟢 [LOW] R478 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R478 moderately to leave buffer against forecast error

  🟢 [LOW] R153 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R153 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R345 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R345 moderately to leave buffer against forecast error

  🟢 [LOW] R479 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R479 moderately to leave buffer against forecast error

  🟢 [LOW] R522 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R522 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R101 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R101 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R485 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R485 moderately to leave buffer against forecast error

  🟢 [LOW] R238 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R238 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R218 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R218 moderately to leave buffer against forecast error

  🟢 [LOW] R477 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R477 moderately to leave buffer against forecast error

  🟢 [LOW] R557 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R557 moderately to leave buffer against forecast error

  🟢 [LOW] R217 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R217 moderately to leave buffer against forecast error

  🟢 [LOW] R559 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R559 moderately to leave buffer against forecast error

  🟢 [LOW] R237 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R237 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R129 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R129 moderately to leave buffer against forecast error

  🟢 [LOW] R359 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R359 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R219 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R219 moderately to leave buffer against forecast error

  🟢 [LOW] R357 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R357 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R282 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R282 moderately to leave buffer against forecast error

  🟢 [LOW] R192 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R192 moderately to leave buffer against forecast error

  🟢 [LOW] R239 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R239 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R154 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R154 moderately to leave buffer against forecast error

  🟢 [LOW] R402 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R402 moderately to leave buffer against forecast error

  🟢 [LOW] R262 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R262 moderately to leave buffer against forecast error

  🟢 [LOW] R412 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R412 moderately to leave buffer against forecast error

  🟢 [LOW] R382 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R382 moderately to leave buffer against forecast error

  🟢 [LOW] R292 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R292 moderately to leave buffer against forecast error

  🟢 [LOW] R432 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R432 moderately to leave buffer against forecast error

  🟢 [LOW] R128 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R128 moderately to leave buffer against forecast error

  🟢 [LOW] R452 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R452 moderately to leave buffer against forecast error

  🟢 [LOW] R512 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R512 moderately to leave buffer against forecast error

  🟢 [LOW] R0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R0 moderately to leave buffer against forecast error

  🟢 [LOW] R126 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R126 moderately to leave buffer against forecast error

  🟢 [LOW] R140 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R140 moderately to leave buffer against forecast error

  🟢 [LOW] R144 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R144 moderately to leave buffer against forecast error

  🟢 [LOW] R148 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R148 moderately to leave buffer against forecast error

  🟢 [LOW] R2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R2 moderately to leave buffer against forecast error

  🟢 [LOW] R20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R20 moderately to leave buffer against forecast error

  🟢 [LOW] R22 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R22 moderately to leave buffer against forecast error

  🟢 [LOW] R221 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R221 moderately to leave buffer against forecast error

  🟢 [LOW] R231 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R231 moderately to leave buffer against forecast error

  🟢 [LOW] R352 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R352 moderately to leave buffer against forecast error

  🟢 [LOW] R38 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R38 moderately to leave buffer against forecast error

  🟢 [LOW] R47 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R47 moderately to leave buffer against forecast error

  🟢 [LOW] R481 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R481 moderately to leave buffer against forecast error

  🟢 [LOW] R66 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R66 moderately to leave buffer against forecast error

  🟢 [LOW] R68 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R68 moderately to leave buffer against forecast error

  🟢 [LOW] R7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R7 moderately to leave buffer against forecast error

  🟢 [LOW] R80 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R80 moderately to leave buffer against forecast error

  🟢 [LOW] R1 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R1 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R3 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R3 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R67 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R67 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R69 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R69 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R23 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R23 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R39 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R39 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R81 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R81 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R21 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R21 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R241 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R241 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R523 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R523 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R524 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R524 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R525 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R525 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R526 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R526 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R361 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R361 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R421 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R421 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R299 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R299 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R301 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R301 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R551 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R551 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R311 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R311 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R391 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R391 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R411 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R411 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R521 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R521 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R601 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R601 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R611 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R611 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R703 (sensitivity=0.335)
    Evidence: Maximum dual change is 83.6, mean dual change is 83.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R703 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R704 (sensitivity=0.314)
    Evidence: Maximum dual change is 78.5, mean dual change is 78.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R704 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R141 (sensitivity=0.300)

  🟢 [LOW] R155 (sensitivity=0.300)

  🟢 [LOW] R55 (sensitivity=0.300)

  🟢 [LOW] R561 (sensitivity=0.300)

  🟢 [LOW] R9 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-35.78) and is the main trigger of constraint sensitivity

[Top 150 Constraint Attribution Report Across Remaining Periods]
  Aggregated from 22 remaining periods; showing top 150 of 720 constraints by average sensitivity.

  [1] R585
    Average sensitivity: 0.245 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.455, slack_max_ratio=17392472.117, slack_mean_ratio=17392472.117
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [2] R584
    Average sensitivity: 0.229 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=15119744.844, slack_mean_ratio=15119744.844
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [3] R586
    Average sensitivity: 0.229 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=15119744.844, slack_mean_ratio=15119744.844
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [4] R73
    Average sensitivity: 0.220 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=0.614, slack_mean_ratio=0.614
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [5] R78
    Average sensitivity: 0.217 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=0.659, slack_mean_ratio=0.659
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [6] R707
    Average sensitivity: 0.213 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=55.295, dual_mean=55.295, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [7] R575
    Average sensitivity: 0.210 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.036, dual_mean=0.036, binding=0.545, slack_max_ratio=7799506.631, slack_mean_ratio=7799506.631
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [8] R561
    Average sensitivity: 0.210 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=0.657, slack_mean_ratio=0.657
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [9] R708
    Average sensitivity: 0.204 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=53.944, dual_mean=53.944, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [10] R160
    Average sensitivity: 0.203 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.186, dual_mean=0.186, binding=0.409, slack_max_ratio=25000000.182, slack_mean_ratio=25000000.182
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [11] R431
    Average sensitivity: 0.202 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=3787879.270, slack_mean_ratio=3787879.270
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [12] R565
    Average sensitivity: 0.201 | Max sensitivity: 0.374 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.219, dual_mean=0.219, binding=0.409, slack_max_ratio=5289302.585, slack_mean_ratio=5289302.585
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [13] R72
    Average sensitivity: 0.200 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=51500328.476, slack_mean_ratio=51500328.476
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [14] R706
    Average sensitivity: 0.198 | Max sensitivity: 0.384 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=49.403, dual_mean=49.403, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [15] R138
    Average sensitivity: 0.197 | Max sensitivity: 0.372 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.926, dual_mean=0.926, binding=0.500, slack_max_ratio=36363636.409, slack_mean_ratio=36363636.409
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [16] R129
    Average sensitivity: 0.197 | Max sensitivity: 0.366 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.318, dual_mean=0.318, binding=0.364, slack_max_ratio=1207708.380, slack_mean_ratio=1207708.380
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [17] R583
    Average sensitivity: 0.195 | Max sensitivity: 0.432 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=1.802, dual_mean=1.802, binding=0.409, slack_max_ratio=13610339.403, slack_mean_ratio=13610339.403
    Priority counts: HIGH=0, MEDIUM=2, LOW=20
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [18] R576
    Average sensitivity: 0.195 | Max sensitivity: 0.392 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.359, dual_mean=0.359, binding=0.500, slack_max_ratio=5526779.358, slack_mean_ratio=5526779.358
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [19] R141
    Average sensitivity: 0.195 | Max sensitivity: 0.370 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.549, dual_mean=0.549, binding=0.409, slack_max_ratio=25061051.450, slack_mean_ratio=25061051.450
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [20] R162
    Average sensitivity: 0.194 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.189, dual_mean=0.189, binding=0.500, slack_max_ratio=31818181.864, slack_mean_ratio=31818181.864
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [21] R43
    Average sensitivity: 0.194 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.455, slack_max_ratio=13636364.057, slack_mean_ratio=13636364.057
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [22] R574
    Average sensitivity: 0.194 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=5526779.358, slack_mean_ratio=5526779.358
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [23] R9
    Average sensitivity: 0.192 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.455, slack_max_ratio=22724353.353, slack_mean_ratio=22724353.353
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [24] R421
    Average sensitivity: 0.191 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=1960202.626, slack_mean_ratio=1960202.626
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [25] R705
    Average sensitivity: 0.190 | Max sensitivity: 0.384 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=47.396, dual_mean=47.396, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [26] R133
    Average sensitivity: 0.189 | Max sensitivity: 0.363 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.090, dual_mean=0.090, binding=0.227, slack_max_ratio=9378912.878, slack_mean_ratio=9378912.878
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [27] R3
    Average sensitivity: 0.187 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=8919844.029, slack_mean_ratio=8919844.029
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [28] R361
    Average sensitivity: 0.186 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=26.716, slack_mean_ratio=26.716
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [29] R47
    Average sensitivity: 0.186 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=4545456.577, slack_mean_ratio=4545456.577
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [30] R451
    Average sensitivity: 0.182 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=3527427.090, slack_mean_ratio=3527427.090
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [31] R147
    Average sensitivity: 0.181 | Max sensitivity: 0.384 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.568, dual_mean=0.568, binding=0.318, slack_max_ratio=13885694.649, slack_mean_ratio=13885694.649
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [32] R2
    Average sensitivity: 0.180 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=39218181.909, slack_mean_ratio=39218181.909
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [33] R441
    Average sensitivity: 0.178 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=6673014.895, slack_mean_ratio=6673014.895
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [34] R399
    Average sensitivity: 0.177 | Max sensitivity: 0.362 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.044, dual_mean=0.044, binding=0.364, slack_max_ratio=4624783.402, slack_mean_ratio=4624783.402
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [35] R323
    Average sensitivity: 0.175 | Max sensitivity: 0.424 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=1.206, dual_mean=1.206, binding=0.409, slack_max_ratio=10464147.103, slack_mean_ratio=10464147.103
    Priority counts: HIGH=0, MEDIUM=2, LOW=20
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [36] R13
    Average sensitivity: 0.175 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=26585429.075, slack_mean_ratio=26585429.075
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [37] R142
    Average sensitivity: 0.174 | Max sensitivity: 0.371 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=1.197, dual_mean=1.197, binding=0.318, slack_max_ratio=27272727.455, slack_mean_ratio=27272727.455
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [38] R564
    Average sensitivity: 0.173 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=1.470, dual_mean=1.470, binding=0.318, slack_max_ratio=743848.040, slack_mean_ratio=743848.040
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [39] R704
    Average sensitivity: 0.173 | Max sensitivity: 0.384 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=43.195, dual_mean=43.195, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [40] R694
    Average sensitivity: 0.171 | Max sensitivity: 0.324 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=42.873, dual_mean=42.873, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [41] R351
    Average sensitivity: 0.171 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=2185134.765, slack_mean_ratio=2185134.765
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [42] R143
    Average sensitivity: 0.171 | Max sensitivity: 0.365 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.353, dual_mean=0.353, binding=0.364, slack_max_ratio=27272727.657, slack_mean_ratio=27272727.657
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [43] R401
    Average sensitivity: 0.170 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=2424242.998, slack_mean_ratio=2424242.998
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [44] R134
    Average sensitivity: 0.170 | Max sensitivity: 0.371 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.644, dual_mean=0.644, binding=0.409, slack_max_ratio=29545454.614, slack_mean_ratio=29545454.614
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [45] R158
    Average sensitivity: 0.170 | Max sensitivity: 0.371 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.289, dual_mean=0.289, binding=0.318, slack_max_ratio=18181818.364, slack_mean_ratio=18181818.364
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [46] R695
    Average sensitivity: 0.170 | Max sensitivity: 0.286 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=42.471, dual_mean=42.471, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [47] R29
    Average sensitivity: 0.170 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.455, slack_max_ratio=36505884.439, slack_mean_ratio=36505884.439
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [48] R5
    Average sensitivity: 0.169 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.455, slack_max_ratio=17503279.120, slack_mean_ratio=17503279.120
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [49] R80
    Average sensitivity: 0.169 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.455, slack_max_ratio=0.473, slack_mean_ratio=0.473
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [50] R461
    Average sensitivity: 0.167 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=2272727.726, slack_mean_ratio=2272727.726
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [51] R566
    Average sensitivity: 0.167 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=743848.040, slack_mean_ratio=743848.040
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [52] R429
    Average sensitivity: 0.164 | Max sensitivity: 0.374 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.745, dual_mean=0.745, binding=0.409, slack_max_ratio=3787879.151, slack_mean_ratio=3787879.151
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [53] R81
    Average sensitivity: 0.164 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.455, slack_max_ratio=45454545.455, slack_mean_ratio=45454545.455
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [54] R4
    Average sensitivity: 0.164 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.455, slack_max_ratio=27272727.455, slack_mean_ratio=27272727.455
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [55] R8
    Average sensitivity: 0.164 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.455, slack_max_ratio=22727272.955, slack_mean_ratio=22727272.955
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [56] R136
    Average sensitivity: 0.161 | Max sensitivity: 0.371 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.783, dual_mean=0.783, binding=0.364, slack_max_ratio=27272727.364, slack_mean_ratio=27272727.364
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [57] R709
    Average sensitivity: 0.160 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=40.947, dual_mean=40.947, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [58] R153
    Average sensitivity: 0.160 | Max sensitivity: 0.365 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.126, dual_mean=0.126, binding=0.227, slack_max_ratio=9422706.334, slack_mean_ratio=9422706.334
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [59] R693
    Average sensitivity: 0.158 | Max sensitivity: 0.324 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=39.511, dual_mean=39.511, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [60] R63
    Average sensitivity: 0.157 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=0.480, slack_mean_ratio=0.480
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [61] R148
    Average sensitivity: 0.157 | Max sensitivity: 0.370 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.993, dual_mean=0.993, binding=0.273, slack_max_ratio=20521666.848, slack_mean_ratio=20521666.848
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [62] R696
    Average sensitivity: 0.156 | Max sensitivity: 0.286 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=38.959, dual_mean=38.959, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [63] R381
    Average sensitivity: 0.154 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=1515151.930, slack_mean_ratio=1515151.930
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [64] R28
    Average sensitivity: 0.154 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=4545454.932, slack_mean_ratio=4545454.932
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [65] R7
    Average sensitivity: 0.154 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=18181818.432, slack_mean_ratio=18181818.432
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [66] R515
    Average sensitivity: 0.154 | Max sensitivity: 0.380 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=1.695, dual_mean=1.695, binding=0.409, slack_max_ratio=20454545.455, slack_mean_ratio=20454545.455
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [67] R481
    Average sensitivity: 0.154 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=1460687.781, slack_mean_ratio=1460687.781
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [68] R151
    Average sensitivity: 0.154 | Max sensitivity: 0.362 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.265, dual_mean=0.265, binding=0.273, slack_max_ratio=13636366.275, slack_mean_ratio=13636366.275
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [69] R371
    Average sensitivity: 0.153 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=5196169.370, slack_mean_ratio=5196169.370
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [70] R641
    Average sensitivity: 0.153 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=1460.254, slack_mean_ratio=1460.254
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [71] R11
    Average sensitivity: 0.152 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=13636363.926, slack_mean_ratio=13636363.926
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [72] R140
    Average sensitivity: 0.152 | Max sensitivity: 0.372 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=1.153, dual_mean=1.153, binding=0.318, slack_max_ratio=18181818.291, slack_mean_ratio=18181818.291
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [73] R161
    Average sensitivity: 0.152 | Max sensitivity: 0.367 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.095, dual_mean=0.095, binding=0.273, slack_max_ratio=16973646.552, slack_mean_ratio=16973646.552
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [74] R15
    Average sensitivity: 0.152 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=18181818.433, slack_mean_ratio=18181818.433
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [75] R397
    Average sensitivity: 0.151 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.029, dual_mean=0.029, binding=0.273, slack_max_ratio=4025309.553, slack_mean_ratio=4025309.553
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [76] R692
    Average sensitivity: 0.151 | Max sensitivity: 0.324 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=37.761, dual_mean=37.761, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [77] R521
    Average sensitivity: 0.151 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.273, slack_max_ratio=1221388.784, slack_mean_ratio=1221388.784
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [78] R51
    Average sensitivity: 0.150 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=9630803.662, slack_mean_ratio=9630803.662
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [79] R541
    Average sensitivity: 0.150 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=1460.251, slack_mean_ratio=1460.251
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [80] R419
    Average sensitivity: 0.147 | Max sensitivity: 0.364 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.051, dual_mean=0.051, binding=0.409, slack_max_ratio=5369293.272, slack_mean_ratio=5369293.272
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [81] R10
    Average sensitivity: 0.147 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=27272727.409, slack_mean_ratio=27272727.409
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [82] R6
    Average sensitivity: 0.147 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=22727272.909, slack_mean_ratio=22727272.909
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [83] R12
    Average sensitivity: 0.147 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=13636363.909, slack_mean_ratio=13636363.909
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [84] R702
    Average sensitivity: 0.147 | Max sensitivity: 0.327 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=36.764, dual_mean=36.764, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [85] R127
    Average sensitivity: 0.147 | Max sensitivity: 0.364 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.108, dual_mean=0.108, binding=0.227, slack_max_ratio=3839441.078, slack_mean_ratio=3839441.078
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [86] R59
    Average sensitivity: 0.147 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=4543995.074, slack_mean_ratio=4543995.074
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [87] R17
    Average sensitivity: 0.147 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=13636363.916, slack_mean_ratio=13636363.916
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [88] R573
    Average sensitivity: 0.147 | Max sensitivity: 0.376 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.508, dual_mean=0.508, binding=0.364, slack_max_ratio=4762696.723, slack_mean_ratio=4762696.723
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [89] R315
    Average sensitivity: 0.146 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=741321.335, slack_mean_ratio=741321.335
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [90] R691
    Average sensitivity: 0.145 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=36.492, dual_mean=36.492, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [91] R703
    Average sensitivity: 0.145 | Max sensitivity: 0.327 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=36.187, dual_mean=36.187, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [92] R358
    Average sensitivity: 0.145 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.050, dual_mean=0.050, binding=0.364, slack_max_ratio=15949383.082, slack_mean_ratio=15949383.082
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [93] R155
    Average sensitivity: 0.144 | Max sensitivity: 0.367 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.142, dual_mean=0.142, binding=0.364, slack_max_ratio=13960859.786, slack_mean_ratio=13960859.786
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [94] R690
    Average sensitivity: 0.143 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=36.157, dual_mean=36.157, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [95] R22
    Average sensitivity: 0.143 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=13636363.903, slack_mean_ratio=13636363.903
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [96] R551
    Average sensitivity: 0.143 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.182, slack_max_ratio=0.439, slack_mean_ratio=0.439
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [97] R164
    Average sensitivity: 0.142 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.142, dual_mean=0.142, binding=0.318, slack_max_ratio=25000000.091, slack_mean_ratio=25000000.091
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [98] R471
    Average sensitivity: 0.142 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=3233795.092, slack_mean_ratio=3233795.092
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [99] R357
    Average sensitivity: 0.142 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.026, dual_mean=0.026, binding=0.364, slack_max_ratio=15949382.961, slack_mean_ratio=15949382.961
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [100] R391
    Average sensitivity: 0.142 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=6507321.140, slack_mean_ratio=6507321.140
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [101] R137
    Average sensitivity: 0.141 | Max sensitivity: 0.363 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.323, dual_mean=0.323, binding=0.364, slack_max_ratio=15104522.718, slack_mean_ratio=15104522.718
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [102] R427
    Average sensitivity: 0.141 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.049, dual_mean=0.049, binding=0.364, slack_max_ratio=3787879.095, slack_mean_ratio=3787879.095
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [103] R146
    Average sensitivity: 0.141 | Max sensitivity: 0.364 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=1.041, dual_mean=1.041, binding=0.227, slack_max_ratio=18181818.364, slack_mean_ratio=18181818.364
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [104] R525
    Average sensitivity: 0.140 | Max sensitivity: 0.379 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=2.263, dual_mean=2.263, binding=0.364, slack_max_ratio=18181818.182, slack_mean_ratio=18181818.182
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [105] R49
    Average sensitivity: 0.139 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=3082376.333, slack_mean_ratio=3082376.333
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [106] R501
    Average sensitivity: 0.138 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=2393982.776, slack_mean_ratio=2393982.776
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [107] R563
    Average sensitivity: 0.138 | Max sensitivity: 0.423 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.720, dual_mean=0.720, binding=0.273, slack_max_ratio=1502855.426, slack_mean_ratio=1502855.426
    Priority counts: HIGH=0, MEDIUM=1, LOW=21
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [108] R314
    Average sensitivity: 0.138 | Max sensitivity: 0.408 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.550, dual_mean=0.550, binding=0.227, slack_max_ratio=741321.300, slack_mean_ratio=741321.300
    Priority counts: HIGH=0, MEDIUM=1, LOW=21
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [109] R39
    Average sensitivity: 0.137 | Max sensitivity: 0.448 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.999, dual_mean=0.999, binding=0.318, slack_max_ratio=4692082.401, slack_mean_ratio=4692082.401
    Priority counts: HIGH=0, MEDIUM=1, LOW=21
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [110] R150
    Average sensitivity: 0.137 | Max sensitivity: 0.363 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.778, dual_mean=0.778, binding=0.227, slack_max_ratio=14879697.144, slack_mean_ratio=14879697.144
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [111] R710
    Average sensitivity: 0.137 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=35.171, dual_mean=35.171, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [112] R405
    Average sensitivity: 0.136 | Max sensitivity: 0.382 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=1.392, dual_mean=1.392, binding=0.364, slack_max_ratio=18181818.182, slack_mean_ratio=18181818.182
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [113] R425
    Average sensitivity: 0.136 | Max sensitivity: 0.382 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=1.391, dual_mean=1.391, binding=0.364, slack_max_ratio=18181818.182, slack_mean_ratio=18181818.182
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [114] R435
    Average sensitivity: 0.136 | Max sensitivity: 0.373 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=1.311, dual_mean=1.311, binding=0.364, slack_max_ratio=18181818.182, slack_mean_ratio=18181818.182
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [115] R445
    Average sensitivity: 0.136 | Max sensitivity: 0.379 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=1.297, dual_mean=1.297, binding=0.364, slack_max_ratio=18181818.182, slack_mean_ratio=18181818.182
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [116] R385
    Average sensitivity: 0.136 | Max sensitivity: 0.373 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=1.267, dual_mean=1.267, binding=0.364, slack_max_ratio=15909090.955, slack_mean_ratio=15909090.955
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [117] R465
    Average sensitivity: 0.136 | Max sensitivity: 0.377 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=1.355, dual_mean=1.355, binding=0.273, slack_max_ratio=12606969.853, slack_mean_ratio=12606969.853
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [118] R455
    Average sensitivity: 0.136 | Max sensitivity: 0.376 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=1.249, dual_mean=1.249, binding=0.364, slack_max_ratio=15976212.121, slack_mean_ratio=15976212.121
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [119] R313
    Average sensitivity: 0.135 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=741321.300, slack_mean_ratio=741321.300
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [120] R316
    Average sensitivity: 0.135 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=741321.300, slack_mean_ratio=741321.300
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [121] R531
    Average sensitivity: 0.135 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.182, slack_max_ratio=1460.227, slack_mean_ratio=1460.227
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [122] R57
    Average sensitivity: 0.135 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=4282506.297, slack_mean_ratio=4282506.297
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [123] R545
    Average sensitivity: 0.135 | Max sensitivity: 0.375 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.954, dual_mean=0.954, binding=0.364, slack_max_ratio=18181818.182, slack_mean_ratio=18181818.182
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [124] R411
    Average sensitivity: 0.135 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=3262463.637, slack_mean_ratio=3262463.637
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [125] R711
    Average sensitivity: 0.134 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=34.962, dual_mean=34.962, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [126] R93
    Average sensitivity: 0.134 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=18181818.375, slack_mean_ratio=18181818.375
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [127] R359
    Average sensitivity: 0.134 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.012, dual_mean=0.012, binding=0.318, slack_max_ratio=15949382.943, slack_mean_ratio=15949382.943
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [128] R677
    Average sensitivity: 0.132 | Max sensitivity: 0.224 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=33.111, dual_mean=33.111, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [129] R678
    Average sensitivity: 0.132 | Max sensitivity: 0.224 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=33.027, dual_mean=33.027, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [130] R676
    Average sensitivity: 0.132 | Max sensitivity: 0.214 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=32.951, dual_mean=32.951, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [131] R149
    Average sensitivity: 0.132 | Max sensitivity: 0.368 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.235, dual_mean=0.235, binding=0.227, slack_max_ratio=2355678.735, slack_mean_ratio=2355678.735
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [132] R679
    Average sensitivity: 0.132 | Max sensitivity: 0.213 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=32.908, dual_mean=32.908, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [133] R680
    Average sensitivity: 0.131 | Max sensitivity: 0.215 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=32.867, dual_mean=32.867, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [134] R697
    Average sensitivity: 0.131 | Max sensitivity: 0.260 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=32.811, dual_mean=32.811, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [135] R92
    Average sensitivity: 0.131 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.069, dual_mean=0.069, binding=0.364, slack_max_ratio=18181818.364, slack_mean_ratio=18181818.364
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [136] R417
    Average sensitivity: 0.131 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.056, dual_mean=0.056, binding=0.364, slack_max_ratio=4232929.636, slack_mean_ratio=4232929.636
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [137] R42
    Average sensitivity: 0.131 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=31200545.500, slack_mean_ratio=31200545.500
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [138] R16
    Average sensitivity: 0.131 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=22727272.864, slack_mean_ratio=22727272.864
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [139] R23
    Average sensitivity: 0.131 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=22727272.864, slack_mean_ratio=22727272.864
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [140] R14
    Average sensitivity: 0.131 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=18181818.364, slack_mean_ratio=18181818.364
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [141] R675
    Average sensitivity: 0.131 | Max sensitivity: 0.213 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=32.726, dual_mean=32.726, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [142] R491
    Average sensitivity: 0.130 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=1620588.271, slack_mean_ratio=1620588.271
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [143] R144
    Average sensitivity: 0.130 | Max sensitivity: 0.371 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=1.216, dual_mean=1.216, binding=0.273, slack_max_ratio=25000000.091, slack_mean_ratio=25000000.091
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [144] R674
    Average sensitivity: 0.130 | Max sensitivity: 0.213 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=32.491, dual_mean=32.491, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [145] R74
    Average sensitivity: 0.130 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=17398049.581, slack_mean_ratio=17398049.581
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [146] R130
    Average sensitivity: 0.130 | Max sensitivity: 0.371 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.374, dual_mean=0.374, binding=0.318, slack_max_ratio=18181818.227, slack_mean_ratio=18181818.227
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [147] R673
    Average sensitivity: 0.129 | Max sensitivity: 0.213 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=32.304, dual_mean=32.304, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [148] R166
    Average sensitivity: 0.129 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.141, dual_mean=0.141, binding=0.318, slack_max_ratio=18181818.227, slack_mean_ratio=18181818.227
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [149] R672
    Average sensitivity: 0.129 | Max sensitivity: 0.213 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=32.171, dual_mean=32.171, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

  [150] R611
    Average sensitivity: 0.128 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 3,492.20
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=2919.977, slack_mean_ratio=2919.977
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250220', '20250209', '20250219', '20250226', '20250224']

============================================================
