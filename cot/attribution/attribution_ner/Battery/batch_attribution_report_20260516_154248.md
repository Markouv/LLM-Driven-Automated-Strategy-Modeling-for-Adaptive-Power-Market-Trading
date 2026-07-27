
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (28 periods)
  20250201: objective_diff=-4,599.95, top_constraint=R146, worst_forecast=P_E_hat
  20250202: objective_diff=-868.04, top_constraint=R147, worst_forecast=P_E_hat
  20250203: objective_diff=+2,724.73, top_constraint=R708, worst_forecast=P_E_hat
  20250204: objective_diff=-1,030.20, top_constraint=R711, worst_forecast=P_E_hat
  20250205: objective_diff=+4,901.55, top_constraint=R707, worst_forecast=P_E_hat
  20250206: objective_diff=-6,971.93, top_constraint=R144, worst_forecast=P_E_hat
  20250207: objective_diff=-1,431.23, top_constraint=R142, worst_forecast=P_E_hat
  20250208: objective_diff=-1,181.87, top_constraint=R138, worst_forecast=P_E_hat
  20250209: objective_diff=-4,017.08, top_constraint=R24, worst_forecast=P_E_hat
  20250210: objective_diff=+2,137.65, top_constraint=R164, worst_forecast=P_E_hat
  20250211: objective_diff=-3,677.91, top_constraint=R148, worst_forecast=P_E_hat
  20250212: objective_diff=-860.92, top_constraint=R360, worst_forecast=P_E_hat
  20250213: objective_diff=-1,565.09, top_constraint=R142, worst_forecast=P_E_hat
  20250214: objective_diff=-2,855.61, top_constraint=R168, worst_forecast=P_E_hat
  20250215: objective_diff=-3,089.46, top_constraint=R158, worst_forecast=P_E_hat
  20250216: objective_diff=-10,519.08, top_constraint=R707, worst_forecast=P_E_hat
  20250217: objective_diff=-7,324.99, top_constraint=R166, worst_forecast=P_E_hat
  20250218: objective_diff=-6,614.97, top_constraint=R708, worst_forecast=P_E_hat
  20250219: objective_diff=-4,425.46, top_constraint=R150, worst_forecast=P_E_hat
  20250220: objective_diff=-3,801.87, top_constraint=R159, worst_forecast=P_E_hat
  20250221: objective_diff=-1,441.78, top_constraint=R160, worst_forecast=P_E_hat
  20250222: objective_diff=-4,991.56, top_constraint=R161, worst_forecast=P_E_hat
  20250223: objective_diff=-6,362.41, top_constraint=R160, worst_forecast=P_E_hat
  20250224: objective_diff=-3,063.24, top_constraint=R164, worst_forecast=P_E_hat
  20250225: objective_diff=-4,834.18, top_constraint=R158, worst_forecast=P_E_hat
  20250226: objective_diff=-4,527.07, top_constraint=R540, worst_forecast=P_E_hat
  20250227: objective_diff=-2,262.63, top_constraint=R707, worst_forecast=P_E_hat
  20250228: objective_diff=-3,218.76, top_constraint=R164, worst_forecast=P_E_hat

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[High-Frequency Sensitive Constraints Across Periods] (28 periods)

  R147:
    Frequency: 1/28 (3.6%)
    Average sensitivity: 0.401
    Average dual change: 10.36
    Cumulative active-set change: 1 intervals

  R24:
    Frequency: 1/28 (3.6%)
    Average sensitivity: 0.422
    Average dual change: 15.56
    Cumulative active-set change: 1 intervals

[Objective Difference Statistics]
  Mean: -3063.33
  Standard deviation: 3203.89
  Max: +4901.55
  Min: -10519.08

[Batch Forecast Bias Summary]
  P_E_hat: avg_MAE=38.04, avg_RMSE=43.43, avg_MBE=-34.90, normal_ratio=0.18, heavy_tail_ratio=0.96, 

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
    objective_pred: 12970.6
    objective_true: 8370.61
    objective_diff: -4599.95
    objective_diff_pct: -35.46
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R146
    top_sensitivity_score: 0.378
    total_binding_change: 115
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 52.25
    overall_diagnosis: P_E_hat has the largest systematic bias (-50.86) and is the main trigger of constraint sensitivity
    top1_constraint: R146
    top1_sensitivity: 0.37826
    top1_binding_change: 1
    top1_dual_max_change: 4.56506
    top2_constraint: R150
    top2_sensitivity: 0.377539
    top2_binding_change: 1
    top2_dual_max_change: 4.38481
    top3_constraint: R148
    top3_sensitivity: 0.376473
    top3_binding_change: 1
    top3_dual_max_change: 4.11826

  Period: 20250202
    objective_pred: 13988.7
    objective_true: 13120.6
    objective_diff: -868.04
    objective_diff_pct: -6.21
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: R147
    top_sensitivity_score: 0.401
    total_binding_change: 94
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 43.36
    overall_diagnosis: P_E_hat has the largest systematic bias (-42.94) and is the main trigger of constraint sensitivity
    top1_constraint: R147
    top1_sensitivity: 0.401447
    top1_binding_change: -1
    top1_dual_max_change: 10.3617
    top2_constraint: R708
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 105.916
    top3_constraint: R162
    top3_sensitivity: 0.375554
    top3_binding_change: 1
    top3_dual_max_change: 3.8885

  Period: 20250203
    objective_pred: 13719.1
    objective_true: 16443.8
    objective_diff: 2724.73
    objective_diff_pct: 19.86
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R708
    top_sensitivity_score: 0.4
    total_binding_change: 87
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 50.98
    overall_diagnosis: P_E_hat has the largest systematic bias (-50.98) and is the main trigger of constraint sensitivity
    top1_constraint: R708
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 120.992
    top2_constraint: R709
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 120.992
    top3_constraint: R710
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 120.992

  Period: 20250204
    objective_pred: 57939.6
    objective_true: 56909.4
    objective_diff: -1030.2
    objective_diff_pct: -1.78
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R711
    top_sensitivity_score: 0.4
    total_binding_change: 57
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
    top3_constraint: R410
    top3_sensitivity: 0.364013
    top3_binding_change: 1
    top3_dual_max_change: 1.00333

  Period: 20250205
    objective_pred: 163246
    objective_true: 168148
    objective_diff: 4901.55
    objective_diff_pct: 3
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R707
    top_sensitivity_score: 0.4
    total_binding_change: 57
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 42.26
    overall_diagnosis: P_E_hat has the largest systematic bias (-31.22) and is the main trigger of constraint sensitivity
    top1_constraint: R707
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 137.727
    top2_constraint: R708
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 137.727
    top3_constraint: R530
    top3_sensitivity: 0.366435
    top3_binding_change: -1
    top3_dual_max_change: 1.60881

  Period: 20250206
    objective_pred: 22506.9
    objective_true: 15535
    objective_diff: -6971.93
    objective_diff_pct: -30.98
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R144
    top_sensitivity_score: 0.37
    total_binding_change: 112
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 44.41
    overall_diagnosis: P_E_hat has the largest systematic bias (-35.78) and is the main trigger of constraint sensitivity
    top1_constraint: R144
    top1_sensitivity: 0.369766
    top1_binding_change: 1
    top1_dual_max_change: 2.44156
    top2_constraint: R142
    top2_sensitivity: 0.367496
    top2_binding_change: 1
    top2_dual_max_change: 1.87406
    top3_constraint: R129
    top3_sensitivity: 0.365937
    top3_binding_change: 1
    top3_dual_max_change: 1.48417

  Period: 20250207
    objective_pred: 19348.1
    objective_true: 17916.9
    objective_diff: -1431.23
    objective_diff_pct: -7.4
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R142
    top_sensitivity_score: 0.382
    total_binding_change: 87
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 52.37
    overall_diagnosis: P_E_hat has the largest systematic bias (-47.95) and is the main trigger of constraint sensitivity
    top1_constraint: R142
    top1_sensitivity: 0.381908
    top1_binding_change: 1
    top1_dual_max_change: 5.47691
    top2_constraint: R138
    top2_sensitivity: 0.379485
    top2_binding_change: 1
    top2_dual_max_change: 4.87122
    top3_constraint: R136
    top3_sensitivity: 0.377812
    top3_binding_change: 1
    top3_dual_max_change: 4.45289

  Period: 20250208
    objective_pred: 78983.7
    objective_true: 77801.8
    objective_diff: -1181.87
    objective_diff_pct: -1.5
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R138
    top_sensitivity_score: 0.377
    total_binding_change: 103
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 41.71
    overall_diagnosis: P_E_hat has the largest systematic bias (-41.07) and is the main trigger of constraint sensitivity
    top1_constraint: R138
    top1_sensitivity: 0.376558
    top1_binding_change: 1
    top1_dual_max_change: 4.13954
    top2_constraint: R144
    top2_sensitivity: 0.370941
    top2_binding_change: 1
    top2_dual_max_change: 2.73526
    top3_constraint: R148
    top3_sensitivity: 0.36679
    top3_binding_change: 1
    top3_dual_max_change: 1.69745

  Period: 20250209
    objective_pred: 14120
    objective_true: 10102.9
    objective_diff: -4017.08
    objective_diff_pct: -28.45
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: R24
    top_sensitivity_score: 0.422
    total_binding_change: 83
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 28.13
    overall_diagnosis: P_E_hat has the largest systematic bias (-27.00) and is the main trigger of constraint sensitivity
    top1_constraint: R24
    top1_sensitivity: 0.422224
    top1_binding_change: -1
    top1_dual_max_change: 15.5561
    top2_constraint: R94
    top2_sensitivity: 0.388195
    top2_binding_change: -1
    top2_dual_max_change: 7.04884
    top3_constraint: R430
    top3_sensitivity: 0.373279
    top3_binding_change: 1
    top3_dual_max_change: 3.31969

  Period: 20250210
    objective_pred: 17795.8
    objective_true: 19933.4
    objective_diff: 2137.65
    objective_diff_pct: 12.01
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R164
    top_sensitivity_score: 0.375
    total_binding_change: 62
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 39.21
    overall_diagnosis: P_E_hat has the largest systematic bias (-36.42) and is the main trigger of constraint sensitivity
    top1_constraint: R164
    top1_sensitivity: 0.374631
    top1_binding_change: 1
    top1_dual_max_change: 3.65776
    top2_constraint: R470
    top2_sensitivity: 0.373907
    top2_binding_change: 1
    top2_dual_max_change: 3.47685
    top3_constraint: R166
    top3_sensitivity: 0.373011
    top3_binding_change: 1
    top3_dual_max_change: 3.25276

  Period: 20250211
    objective_pred: 13860.3
    objective_true: 10182.4
    objective_diff: -3677.91
    objective_diff_pct: -26.54
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R148
    top_sensitivity_score: 0.368
    total_binding_change: 106
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 32.21
    overall_diagnosis: P_E_hat has the largest systematic bias (-26.70) and is the main trigger of constraint sensitivity
    top1_constraint: R148
    top1_sensitivity: 0.368479
    top1_binding_change: 1
    top1_dual_max_change: 2.1198
    top2_constraint: R144
    top2_sensitivity: 0.368071
    top2_binding_change: 1
    top2_dual_max_change: 2.01768
    top3_constraint: R145
    top3_sensitivity: 0.367397
    top3_binding_change: 1
    top3_dual_max_change: 1.84917

  Period: 20250212
    objective_pred: 17478.9
    objective_true: 16618
    objective_diff: -860.92
    objective_diff_pct: -4.93
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R360
    top_sensitivity_score: 0.372
    total_binding_change: 115
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 37.2
    overall_diagnosis: P_E_hat has the largest systematic bias (-36.24) and is the main trigger of constraint sensitivity
    top1_constraint: R360
    top1_sensitivity: 0.37161
    top1_binding_change: 1
    top1_dual_max_change: 2.9025
    top2_constraint: R158
    top2_sensitivity: 0.369738
    top2_binding_change: 1
    top2_dual_max_change: 2.43459
    top3_constraint: R148
    top3_sensitivity: 0.365182
    top3_binding_change: 1
    top3_dual_max_change: 1.29546

  Period: 20250213
    objective_pred: 10414.1
    objective_true: 8848.99
    objective_diff: -1565.09
    objective_diff_pct: -15.03
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R142
    top_sensitivity_score: 0.367
    total_binding_change: 72
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 29.11
    overall_diagnosis: P_E_hat has the largest systematic bias (-23.71) and is the main trigger of constraint sensitivity
    top1_constraint: R142
    top1_sensitivity: 0.367201
    top1_binding_change: 1
    top1_dual_max_change: 1.80018
    top2_constraint: R360
    top2_sensitivity: 0.365983
    top2_binding_change: 1
    top2_dual_max_change: 1.49583
    top3_constraint: R129
    top3_sensitivity: 0.365983
    top3_binding_change: -1
    top3_dual_max_change: 1.49583

  Period: 20250214
    objective_pred: 8795.7
    objective_true: 5940.09
    objective_diff: -2855.61
    objective_diff_pct: -32.47
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R168
    top_sensitivity_score: 0.371
    total_binding_change: 96
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 34.21
    overall_diagnosis: P_E_hat has the largest systematic bias (-30.52) and is the main trigger of constraint sensitivity
    top1_constraint: R168
    top1_sensitivity: 0.370886
    top1_binding_change: -1
    top1_dual_max_change: 2.7214
    top2_constraint: R129
    top2_sensitivity: 0.365621
    top2_binding_change: -1
    top2_dual_max_change: 1.40519
    top3_constraint: R113
    top3_sensitivity: 0.363791
    top3_binding_change: 1
    top3_dual_max_change: 0.947698

  Period: 20250215
    objective_pred: 17293.5
    objective_true: 14204
    objective_diff: -3089.46
    objective_diff_pct: -17.86
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R158
    top_sensitivity_score: 0.381
    total_binding_change: 92
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 36.59
    overall_diagnosis: P_E_hat has the largest systematic bias (-35.87) and is the main trigger of constraint sensitivity
    top1_constraint: R158
    top1_sensitivity: 0.381386
    top1_binding_change: 1
    top1_dual_max_change: 5.3466
    top2_constraint: R143
    top2_sensitivity: 0.368738
    top2_binding_change: 1
    top2_dual_max_change: 2.18439
    top3_constraint: R135
    top3_sensitivity: 0.368641
    top3_binding_change: -1
    top3_dual_max_change: 2.16031

  Period: 20250216
    objective_pred: 27435.3
    objective_true: 16916.2
    objective_diff: -10519.1
    objective_diff_pct: -38.34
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
    top1_dual_max_change: 105.899
    top2_constraint: R166
    top2_sensitivity: 0.397957
    top2_binding_change: 1
    top2_dual_max_change: 9.48918
    top3_constraint: R694
    top3_sensitivity: 0.3799
    top3_binding_change: 0
    top3_dual_max_change: 94.9751

  Period: 20250217
    objective_pred: 20858
    objective_true: 13533
    objective_diff: -7324.99
    objective_diff_pct: -35.12
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R166
    top_sensitivity_score: 0.373
    total_binding_change: 70
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 38.23
    overall_diagnosis: P_E_hat has the largest systematic bias (-33.98) and is the main trigger of constraint sensitivity
    top1_constraint: R166
    top1_sensitivity: 0.373308
    top1_binding_change: 1
    top1_dual_max_change: 3.32706
    top2_constraint: R528
    top2_sensitivity: 0.365243
    top2_binding_change: 1
    top2_dual_max_change: 1.31083
    top3_constraint: R133
    top3_sensitivity: 0.363803
    top3_binding_change: 1
    top3_dual_max_change: 0.950833

  Period: 20250218
    objective_pred: 20230.4
    objective_true: 13615.4
    objective_diff: -6614.97
    objective_diff_pct: -32.7
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R708
    top_sensitivity_score: 0.4
    total_binding_change: 90
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 41.55
    overall_diagnosis: P_E_hat has the largest systematic bias (-39.73) and is the main trigger of constraint sensitivity
    top1_constraint: R708
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 105.585
    top2_constraint: R164
    top2_sensitivity: 0.389114
    top2_binding_change: 1
    top2_dual_max_change: 7.27848
    top3_constraint: R162
    top3_sensitivity: 0.383945
    top3_binding_change: 1
    top3_dual_max_change: 5.98625

  Period: 20250219
    objective_pred: 12451.3
    objective_true: 8025.8
    objective_diff: -4425.46
    objective_diff_pct: -35.54
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R150
    top_sensitivity_score: 0.383
    total_binding_change: 77
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 39.18
    overall_diagnosis: P_E_hat has the largest systematic bias (-39.11) and is the main trigger of constraint sensitivity
    top1_constraint: R150
    top1_sensitivity: 0.382532
    top1_binding_change: 1
    top1_dual_max_change: 5.63294
    top2_constraint: R152
    top2_sensitivity: 0.380428
    top2_binding_change: 1
    top2_dual_max_change: 5.10711
    top3_constraint: R154
    top3_sensitivity: 0.378664
    top3_binding_change: 1
    top3_dual_max_change: 4.66607

  Period: 20250220
    objective_pred: 12964.8
    objective_true: 9162.92
    objective_diff: -3801.87
    objective_diff_pct: -29.32
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R159
    top_sensitivity_score: 0.364
    total_binding_change: 77
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 33.82
    overall_diagnosis: P_E_hat has the largest systematic bias (-33.82) and is the main trigger of constraint sensitivity
    top1_constraint: R159
    top1_sensitivity: 0.364061
    top1_binding_change: 1
    top1_dual_max_change: 1.01523
    top2_constraint: R190
    top2_sensitivity: 0.363783
    top2_binding_change: 1
    top2_dual_max_change: 0.945841
    top3_constraint: R529
    top3_sensitivity: 0.363183
    top3_binding_change: 1
    top3_dual_max_change: 0.795833

  Period: 20250221
    objective_pred: 13550.5
    objective_true: 12108.7
    objective_diff: -1441.78
    objective_diff_pct: -10.64
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R160
    top_sensitivity_score: 0.368
    total_binding_change: 98
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 21.39
    overall_diagnosis: P_E_hat has the largest systematic bias (-20.40) and is the main trigger of constraint sensitivity
    top1_constraint: R160
    top1_sensitivity: 0.368423
    top1_binding_change: 1
    top1_dual_max_change: 2.10569
    top2_constraint: R153
    top2_sensitivity: 0.364903
    top2_binding_change: 1
    top2_dual_max_change: 1.22583
    top3_constraint: R478
    top3_sensitivity: 0.364903
    top3_binding_change: -1
    top3_dual_max_change: 1.22583

  Period: 20250222
    objective_pred: 17289.6
    objective_true: 12298
    objective_diff: -4991.56
    objective_diff_pct: -28.87
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R161
    top_sensitivity_score: 0.373
    total_binding_change: 68
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 29.56
    overall_diagnosis: P_E_hat has the largest systematic bias (-27.77) and is the main trigger of constraint sensitivity
    top1_constraint: R161
    top1_sensitivity: 0.372705
    top1_binding_change: -1
    top1_dual_max_change: 3.17632
    top2_constraint: R141
    top2_sensitivity: 0.366116
    top2_binding_change: -1
    top2_dual_max_change: 1.52902
    top3_constraint: R417
    top3_sensitivity: 0.365216
    top3_binding_change: 1
    top3_dual_max_change: 1.30407

  Period: 20250223
    objective_pred: 17017.7
    objective_true: 10655.3
    objective_diff: -6362.41
    objective_diff_pct: -37.39
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R160
    top_sensitivity_score: 0.384
    total_binding_change: 107
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 41.58
    overall_diagnosis: P_E_hat has the largest systematic bias (-40.21) and is the main trigger of constraint sensitivity
    top1_constraint: R160
    top1_sensitivity: 0.384138
    top1_binding_change: 1
    top1_dual_max_change: 6.03445
    top2_constraint: R158
    top2_sensitivity: 0.382224
    top2_binding_change: 1
    top2_dual_max_change: 5.55591
    top3_constraint: R139
    top3_sensitivity: 0.363239
    top3_binding_change: -1
    top3_dual_max_change: 0.809709

  Period: 20250224
    objective_pred: 17124.8
    objective_true: 14061.6
    objective_diff: -3063.24
    objective_diff_pct: -17.89
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R164
    top_sensitivity_score: 0.383
    total_binding_change: 79
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 40.45
    overall_diagnosis: P_E_hat has the largest systematic bias (-39.04) and is the main trigger of constraint sensitivity
    top1_constraint: R164
    top1_sensitivity: 0.383355
    top1_binding_change: 1
    top1_dual_max_change: 5.83881
    top2_constraint: R160
    top2_sensitivity: 0.38111
    top2_binding_change: 1
    top2_dual_max_change: 5.27744
    top3_constraint: R159
    top3_sensitivity: 0.365853
    top3_binding_change: 1
    top3_dual_max_change: 1.46333

  Period: 20250225
    objective_pred: 9729.07
    objective_true: 4894.89
    objective_diff: -4834.18
    objective_diff_pct: -49.69
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R158
    top_sensitivity_score: 0.376
    total_binding_change: 105
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 33.37
    overall_diagnosis: P_E_hat has the largest systematic bias (-33.37) and is the main trigger of constraint sensitivity
    top1_constraint: R158
    top1_sensitivity: 0.376097
    top1_binding_change: 1
    top1_dual_max_change: 4.02436
    top2_constraint: R146
    top2_sensitivity: 0.374334
    top2_binding_change: 1
    top2_dual_max_change: 3.58352
    top3_constraint: R148
    top3_sensitivity: 0.374001
    top3_binding_change: 1
    top3_dual_max_change: 3.50019

  Period: 20250226
    objective_pred: 17847.3
    objective_true: 13320.2
    objective_diff: -4527.07
    objective_diff_pct: -25.37
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R540
    top_sensitivity_score: 0.369
    total_binding_change: 55
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 25.13
    overall_diagnosis: P_E_hat has the largest systematic bias (-18.64) and is the main trigger of constraint sensitivity
    top1_constraint: R540
    top1_sensitivity: 0.369107
    top1_binding_change: -1
    top1_dual_max_change: 2.27667
    top2_constraint: R468
    top2_sensitivity: 0.36192
    top2_binding_change: 1
    top2_dual_max_change: 0.48
    top3_constraint: R151
    top3_sensitivity: 0.36192
    top3_binding_change: -1
    top3_dual_max_change: 0.48

  Period: 20250227
    objective_pred: 16998.3
    objective_true: 14735.7
    objective_diff: -2262.63
    objective_diff_pct: -13.31
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R707
    top_sensitivity_score: 0.4
    total_binding_change: 82
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 35.24
    overall_diagnosis: P_E_hat has the largest systematic bias (-33.65) and is the main trigger of constraint sensitivity
    top1_constraint: R707
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 106.771
    top2_constraint: R140
    top2_sensitivity: 0.371276
    top2_binding_change: 1
    top2_dual_max_change: 2.81902
    top3_constraint: R134
    top3_sensitivity: 0.369183
    top3_binding_change: 1
    top3_dual_max_change: 2.29569

  Period: 20250228
    objective_pred: 14874.6
    objective_true: 11655.8
    objective_diff: -3218.76
    objective_diff_pct: -21.64
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R164
    top_sensitivity_score: 0.375
    total_binding_change: 102
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 43.69
    overall_diagnosis: P_E_hat has the largest systematic bias (-39.32) and is the main trigger of constraint sensitivity
    top1_constraint: R164
    top1_sensitivity: 0.374713
    top1_binding_change: 1
    top1_dual_max_change: 3.67833
    top2_constraint: R143
    top2_sensitivity: 0.374024
    top2_binding_change: 1
    top2_dual_max_change: 3.50606
    top3_constraint: R132
    top3_sensitivity: 0.373291
    top3_binding_change: 1
    top3_dual_max_change: 3.32272

[Detailed Attribution Reports for Top 6 Objective-Impact Periods]

------------------------------------------------------------
Detailed Attribution Report for Period 20250216 (|objective_diff|=10,519.08)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 27,435.28
  Actual scenario: 16,916.20
  Difference: -10,519.08 (-38.3%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R707
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=105.90, mean=105.90
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 105.9, indicating that forecast error materially changed the marginal value of this constraint

  [2] R166
      Sensitivity score: 0.398 | Priority: LOW
      Dual change: max=9.49, mean=9.49
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [3] R694
      Sensitivity score: 0.380 | Priority: LOW
      Dual change: max=94.98, mean=94.98
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 95.0, indicating that forecast error materially changed the marginal value of this constraint

  [4] R708
      Sensitivity score: 0.380 | Priority: LOW
      Dual change: max=94.90, mean=94.90
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 94.9, indicating that forecast error materially changed the marginal value of this constraint

  [5] R141
      Sensitivity score: 0.370 | Priority: LOW
      Dual change: max=2.53, mean=2.53
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

[Decision Change Attribution]

  P_d:
    Maximum change: 16.67, mean change: 1.04
    Dominant constraint: R707 (contribution 0.0%)

  P_c:
    Maximum change: 40.36, mean change: 4.33
    Dominant constraint: R707 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 1.77
    Dominant constraint: R707 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.15
    Dominant constraint: R707 (contribution 0.0%)

  E:
    Maximum change: 18.77, mean change: 3.46
    Dominant constraint: R707 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 87 of 87 suggestions

  🟢 [LOW] R707 (sensitivity=0.400)
    Evidence: Maximum dual change is 105.9, mean dual change is 105.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R707 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R166 (sensitivity=0.398)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R166 moderately to leave buffer against forecast error

  🟢 [LOW] R694 (sensitivity=0.380)
    Evidence: Maximum dual change is 95.0, mean dual change is 95.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R694 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R708 (sensitivity=0.380)
    Evidence: Maximum dual change is 94.9, mean dual change is 94.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R708 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R141 (sensitivity=0.370)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R141 moderately to leave buffer against forecast error

  🟢 [LOW] R695 (sensitivity=0.368)
    Evidence: Maximum dual change is 92.0, mean dual change is 92.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R695 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R529 (sensitivity=0.364)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R529 moderately to leave buffer against forecast error

  🟢 [LOW] R153 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R153 moderately to leave buffer against forecast error

  🟢 [LOW] R420 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R420 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R528 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R528 moderately to leave buffer against forecast error

  🟢 [LOW] R450 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R450 moderately to leave buffer against forecast error

  🟢 [LOW] R145 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R145 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R509 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R509 moderately to leave buffer against forecast error

  🟢 [LOW] R159 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R159 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R438 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R438 moderately to leave buffer against forecast error

  🟢 [LOW] R418 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R418 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R478 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R478 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R507 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R507 moderately to leave buffer against forecast error

  🟢 [LOW] R527 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R527 moderately to leave buffer against forecast error

  🟢 [LOW] R437 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R437 moderately to leave buffer against forecast error

  🟢 [LOW] R477 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R477 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R367 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R367 moderately to leave buffer against forecast error

  🟢 [LOW] R322 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R322 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R439 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R439 moderately to leave buffer against forecast error

  🟢 [LOW] R358 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R358 moderately to leave buffer against forecast error

  🟢 [LOW] R417 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R417 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R312 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R312 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R468 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R468 moderately to leave buffer against forecast error

  🟢 [LOW] R169 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R169 to prevent forecast error from causing the constraint to be overlooked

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

  🟢 [LOW] R116 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R116 moderately to leave buffer against forecast error

  🟢 [LOW] R3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R3 moderately to leave buffer against forecast error

  🟢 [LOW] R315 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R315 moderately to leave buffer against forecast error

  🟢 [LOW] R325 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R325 moderately to leave buffer against forecast error

  🟢 [LOW] R37 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R37 moderately to leave buffer against forecast error

  🟢 [LOW] R431 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R431 moderately to leave buffer against forecast error

  🟢 [LOW] R441 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R441 moderately to leave buffer against forecast error

  🟢 [LOW] R45 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R45 moderately to leave buffer against forecast error

  🟢 [LOW] R53 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R53 moderately to leave buffer against forecast error

  🟢 [LOW] R545 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R545 moderately to leave buffer against forecast error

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

  🟢 [LOW] R78 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R78 moderately to leave buffer against forecast error

  🟢 [LOW] R82 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R82 moderately to leave buffer against forecast error

  🟢 [LOW] R98 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R98 moderately to leave buffer against forecast error

  🟢 [LOW] R11 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R11 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R2 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R2 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R36 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R36 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R7 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R7 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R83 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R83 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R65 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R65 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R61 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R61 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R51 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R51 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R573 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R573 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R574 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R574 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R575 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R575 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R576 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R576 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R76 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R76 to prevent forecast error from causing the constraint to be overlooked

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

  🟢 [LOW] R661 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R661 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R571 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R571 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R700 (sensitivity=0.357)
    Evidence: Maximum dual change is 89.1, mean dual change is 89.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R700 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R701 (sensitivity=0.340)
    Evidence: Maximum dual change is 85.1, mean dual change is 85.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R701 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R696 (sensitivity=0.339)
    Evidence: Maximum dual change is 84.7, mean dual change is 84.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R696 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R697 (sensitivity=0.339)
    Evidence: Maximum dual change is 84.7, mean dual change is 84.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R697 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R698 (sensitivity=0.339)
    Evidence: Maximum dual change is 84.7, mean dual change is 84.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R698 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R699 (sensitivity=0.339)
    Evidence: Maximum dual change is 84.7, mean dual change is 84.7, indicating that forecast error materially changed the marginal value of this constraint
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

  🟢 [LOW] R467 (sensitivity=0.300)

  🟢 [LOW] R531 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-48.73) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250217 (|objective_diff|=7,324.99)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 20,857.95
  Actual scenario: 13,532.96
  Difference: -7,324.99 (-35.1%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R166
      Sensitivity score: 0.373 | Priority: LOW
      Dual change: max=3.33, mean=3.33
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [2] R528
      Sensitivity score: 0.365 | Priority: LOW
      Dual change: max=1.31, mean=1.31
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [3] R133
      Sensitivity score: 0.364 | Priority: LOW
      Dual change: max=0.95, mean=0.95
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [4] R380
      Sensitivity score: 0.364 | Priority: LOW
      Dual change: max=0.95, mean=0.95
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [5] R529
      Sensitivity score: 0.363 | Priority: LOW
      Dual change: max=0.84, mean=0.84
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 5.29
    Dominant constraint: R166 (contribution 0.0%)

  P_c:
    Maximum change: 33.33, mean change: 4.76
    Dominant constraint: R166 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 1.98
    Dominant constraint: R166 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.19
    Dominant constraint: R166 (contribution 0.0%)

  E:
    Maximum change: 44.88, mean change: 5.14
    Dominant constraint: R166 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 82 of 82 suggestions

  🟢 [LOW] R166 (sensitivity=0.373)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R166 moderately to leave buffer against forecast error

  🟢 [LOW] R528 (sensitivity=0.365)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R528 moderately to leave buffer against forecast error

  🟢 [LOW] R133 (sensitivity=0.364)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R133 moderately to leave buffer against forecast error

  🟢 [LOW] R380 (sensitivity=0.364)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R380 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R529 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R529 moderately to leave buffer against forecast error

  🟢 [LOW] R510 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R510 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R438 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R438 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R408 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R408 moderately to leave buffer against forecast error

  🟢 [LOW] R139 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R139 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R147 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R147 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R470 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R470 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R448 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R448 moderately to leave buffer against forecast error

  🟢 [LOW] R527 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R527 moderately to leave buffer against forecast error

  🟢 [LOW] R378 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R378 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R407 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R407 moderately to leave buffer against forecast error

  🟢 [LOW] R447 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R447 moderately to leave buffer against forecast error

  🟢 [LOW] R149 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R149 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R410 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R410 moderately to leave buffer against forecast error

  🟢 [LOW] R552 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R552 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R449 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R449 moderately to leave buffer against forecast error

  🟢 [LOW] R377 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R377 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R379 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R379 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R409 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R409 moderately to leave buffer against forecast error

  🟢 [LOW] R107 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R107 moderately to leave buffer against forecast error

  🟢 [LOW] R459 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R459 moderately to leave buffer against forecast error

  🟢 [LOW] R167 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R167 moderately to leave buffer against forecast error

  🟢 [LOW] R551 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R551 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R468 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R468 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R22 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R22 moderately to leave buffer against forecast error

  🟢 [LOW] R27 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R27 moderately to leave buffer against forecast error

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

  🟢 [LOW] R391 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R391 moderately to leave buffer against forecast error

  🟢 [LOW] R4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R4 moderately to leave buffer against forecast error

  🟢 [LOW] R401 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R401 moderately to leave buffer against forecast error

  🟢 [LOW] R461 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R461 moderately to leave buffer against forecast error

  🟢 [LOW] R49 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R49 moderately to leave buffer against forecast error

  🟢 [LOW] R491 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R491 moderately to leave buffer against forecast error

  🟢 [LOW] R53 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R53 moderately to leave buffer against forecast error

  🟢 [LOW] R545 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R545 moderately to leave buffer against forecast error

  🟢 [LOW] R55 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R55 moderately to leave buffer against forecast error

  🟢 [LOW] R555 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R555 moderately to leave buffer against forecast error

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

  🟢 [LOW] R76 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R76 moderately to leave buffer against forecast error

  🟢 [LOW] R79 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R79 moderately to leave buffer against forecast error

  🟢 [LOW] R83 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R83 moderately to leave buffer against forecast error

  🟢 [LOW] R90 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R90 moderately to leave buffer against forecast error

  🟢 [LOW] R23 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R23 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R5 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R5 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R52 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R52 to prevent forecast error from causing the constraint to be overlooked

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

  🟢 [LOW] R77 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R77 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R82 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R82 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R91 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R91 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R75 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R75 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R251 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R251 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R521 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R521 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R561 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R561 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R281 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R281 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R631 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R631 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R571 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R571 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R671 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R671 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R704 (sensitivity=0.316)
    Evidence: Maximum dual change is 78.9, mean dual change is 78.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R704 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R113 (sensitivity=0.300)

  🟢 [LOW] R161 (sensitivity=0.300)

  🟢 [LOW] R169 (sensitivity=0.300)

  🟢 [LOW] R411 (sensitivity=0.300)

  🟢 [LOW] R451 (sensitivity=0.300)

  🟢 [LOW] R531 (sensitivity=0.300)

  🟢 [LOW] R593 (sensitivity=0.300)

  🟢 [LOW] R594 (sensitivity=0.300)

  🟢 [LOW] R595 (sensitivity=0.300)

  🟢 [LOW] R596 (sensitivity=0.300)

  🟢 [LOW] R80 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-33.98) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250206 (|objective_diff|=6,971.93)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 22,506.89
  Actual scenario: 15,534.96
  Difference: -6,971.93 (-31.0%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R144
      Sensitivity score: 0.370 | Priority: LOW
      Dual change: max=2.44, mean=2.44
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [2] R142
      Sensitivity score: 0.367 | Priority: LOW
      Dual change: max=1.87, mean=1.87
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [3] R129
      Sensitivity score: 0.366 | Priority: LOW
      Dual change: max=1.48, mean=1.48
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [4] R360
      Sensitivity score: 0.366 | Priority: LOW
      Dual change: max=1.48, mean=1.48
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [5] R105
      Sensitivity score: 0.366 | Priority: LOW
      Dual change: max=1.42, mean=1.42
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 1.64
    Dominant constraint: R144 (contribution 0.0%)

  P_c:
    Maximum change: 50.00, mean change: 6.83
    Dominant constraint: R144 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 2.61
    Dominant constraint: R709 (contribution 3.5%)

  u:
    Maximum change: 1.00, mean change: 0.12
    Dominant constraint: R144 (contribution 0.0%)

  E:
    Maximum change: 26.91, mean change: 6.41
    Dominant constraint: R709 (contribution 3.5%)

[Improvement Suggestions]
  Showing top 123 of 123 suggestions

  🟢 [LOW] R144 (sensitivity=0.370)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R144 moderately to leave buffer against forecast error

  🟢 [LOW] R142 (sensitivity=0.367)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R142 moderately to leave buffer against forecast error

  🟢 [LOW] R129 (sensitivity=0.366)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R129 moderately to leave buffer against forecast error

  🟢 [LOW] R360 (sensitivity=0.366)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R360 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R105 (sensitivity=0.366)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R105 moderately to leave buffer against forecast error

  🟢 [LOW] R240 (sensitivity=0.366)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R240 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R480 (sensitivity=0.365)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R480 moderately to leave buffer against forecast error

  🟢 [LOW] R153 (sensitivity=0.365)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R153 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R101 (sensitivity=0.365)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R101 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R103 (sensitivity=0.364)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R103 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R128 (sensitivity=0.364)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R128 moderately to leave buffer against forecast error

  🟢 [LOW] R148 (sensitivity=0.364)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R148 moderately to leave buffer against forecast error

  🟢 [LOW] R149 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R149 moderately to leave buffer against forecast error

  🟢 [LOW] R152 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R152 moderately to leave buffer against forecast error

  🟢 [LOW] R459 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R459 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R132 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R132 moderately to leave buffer against forecast error

  🟢 [LOW] R140 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R140 moderately to leave buffer against forecast error

  🟢 [LOW] R130 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R130 moderately to leave buffer against forecast error

  🟢 [LOW] R169 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R169 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R458 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R458 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R558 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R558 moderately to leave buffer against forecast error

  🟢 [LOW] R478 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R478 moderately to leave buffer against forecast error

  🟢 [LOW] R457 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R457 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R141 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R141 moderately to leave buffer against forecast error

  🟢 [LOW] R418 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R418 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R420 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R420 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R479 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R479 moderately to leave buffer against forecast error

  🟢 [LOW] R162 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R162 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R145 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R145 moderately to leave buffer against forecast error

  🟢 [LOW] R439 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R439 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R155 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R155 moderately to leave buffer against forecast error

  🟢 [LOW] R238 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R238 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R358 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R358 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R218 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R218 moderately to leave buffer against forecast error

  🟢 [LOW] R437 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R437 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R139 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R139 moderately to leave buffer against forecast error

  🟢 [LOW] R477 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R477 moderately to leave buffer against forecast error

  🟢 [LOW] R557 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R557 moderately to leave buffer against forecast error

  🟢 [LOW] R228 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R228 moderately to leave buffer against forecast error

  🟢 [LOW] R342 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R342 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R217 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R217 moderately to leave buffer against forecast error

  🟢 [LOW] R559 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R559 moderately to leave buffer against forecast error

  🟢 [LOW] R407 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R407 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R237 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R237 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R419 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R419 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R359 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R359 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R227 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R227 moderately to leave buffer against forecast error

  🟢 [LOW] R417 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R417 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R219 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R219 moderately to leave buffer against forecast error

  🟢 [LOW] R357 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R357 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R114 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R114 moderately to leave buffer against forecast error

  🟢 [LOW] R192 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R192 moderately to leave buffer against forecast error

  🟢 [LOW] R239 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R239 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R402 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R402 moderately to leave buffer against forecast error

  🟢 [LOW] R262 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R262 moderately to leave buffer against forecast error

  🟢 [LOW] R382 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R382 moderately to leave buffer against forecast error

  🟢 [LOW] R292 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R292 moderately to leave buffer against forecast error

  🟢 [LOW] R512 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R512 moderately to leave buffer against forecast error

  🟢 [LOW] R229 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R229 moderately to leave buffer against forecast error

  🟢 [LOW] R482 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R482 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R110 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R110 moderately to leave buffer against forecast error

  🟢 [LOW] R116 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R116 moderately to leave buffer against forecast error

  🟢 [LOW] R134 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R134 moderately to leave buffer against forecast error

  🟢 [LOW] R138 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R138 moderately to leave buffer against forecast error

  🟢 [LOW] R160 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R160 moderately to leave buffer against forecast error

  🟢 [LOW] R19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R19 moderately to leave buffer against forecast error

  🟢 [LOW] R20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R20 moderately to leave buffer against forecast error

  🟢 [LOW] R22 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R22 moderately to leave buffer against forecast error

  🟢 [LOW] R231 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R231 moderately to leave buffer against forecast error

  🟢 [LOW] R282 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R282 moderately to leave buffer against forecast error

  🟢 [LOW] R345 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R345 moderately to leave buffer against forecast error

  🟢 [LOW] R355 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R355 moderately to leave buffer against forecast error

  🟢 [LOW] R365 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R365 moderately to leave buffer against forecast error

  🟢 [LOW] R371 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R371 moderately to leave buffer against forecast error

  🟢 [LOW] R375 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R375 moderately to leave buffer against forecast error

  🟢 [LOW] R38 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R38 moderately to leave buffer against forecast error

  🟢 [LOW] R415 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R415 moderately to leave buffer against forecast error

  🟢 [LOW] R425 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R425 moderately to leave buffer against forecast error

  🟢 [LOW] R435 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R435 moderately to leave buffer against forecast error

  🟢 [LOW] R45 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R45 moderately to leave buffer against forecast error

  🟢 [LOW] R455 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R455 moderately to leave buffer against forecast error

  🟢 [LOW] R475 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R475 moderately to leave buffer against forecast error

  🟢 [LOW] R481 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R481 moderately to leave buffer against forecast error

  🟢 [LOW] R55 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R55 moderately to leave buffer against forecast error

  🟢 [LOW] R74 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R74 moderately to leave buffer against forecast error

  🟢 [LOW] R9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R9 moderately to leave buffer against forecast error

  🟢 [LOW] R96 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R96 moderately to leave buffer against forecast error

  🟢 [LOW] R18 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R18 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R421 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R421 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R522 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R522 to prevent forecast error from causing the constraint to be overlooked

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

  🟢 [LOW] R57 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R57 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R67 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R67 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R75 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R75 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R23 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R23 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R39 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R39 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R21 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R21 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R361 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R361 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R461 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R461 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R441 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R441 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R411 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R411 to prevent forecast error from causing the constraint to be overlooked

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

  🟢 [LOW] R521 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R521 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R601 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R601 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R611 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R611 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R127 (sensitivity=0.300)

  🟢 [LOW] R150 (sensitivity=0.300)

  🟢 [LOW] R221 (sensitivity=0.300)

  🟢 [LOW] R33 (sensitivity=0.300)

  🟢 [LOW] R465 (sensitivity=0.300)

  🟢 [LOW] R561 (sensitivity=0.300)

  🟢 [LOW] R583 (sensitivity=0.300)

  🟢 [LOW] R584 (sensitivity=0.300)

  🟢 [LOW] R585 (sensitivity=0.300)

  🟢 [LOW] R586 (sensitivity=0.300)

  🟢 [LOW] R78 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-35.78) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250218 (|objective_diff|=6,614.97)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 20,230.41
  Actual scenario: 13,615.44
  Difference: -6,614.97 (-32.7%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R708
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=105.59, mean=105.59
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 105.6, indicating that forecast error materially changed the marginal value of this constraint

  [2] R164
      Sensitivity score: 0.389 | Priority: LOW
      Dual change: max=7.28, mean=7.28
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [3] R162
      Sensitivity score: 0.384 | Priority: LOW
      Dual change: max=5.99, mean=5.99
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [4] R707
      Sensitivity score: 0.380 | Priority: LOW
      Dual change: max=95.07, mean=95.07
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 95.1, indicating that forecast error materially changed the marginal value of this constraint

  [5] R166
      Sensitivity score: 0.377 | Priority: LOW
      Dual change: max=4.33, mean=4.33
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 3.06
    Dominant constraint: R708 (contribution 0.0%)

  P_c:
    Maximum change: 25.00, mean change: 5.29
    Dominant constraint: R708 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 2.53
    Dominant constraint: R708 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.15
    Dominant constraint: R708 (contribution 0.0%)

  E:
    Maximum change: 26.88, mean change: 5.86
    Dominant constraint: R708 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 106 of 106 suggestions

  🟢 [LOW] R708 (sensitivity=0.400)
    Evidence: Maximum dual change is 105.6, mean dual change is 105.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R708 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R164 (sensitivity=0.389)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R164 moderately to leave buffer against forecast error

  🟢 [LOW] R162 (sensitivity=0.384)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R162 moderately to leave buffer against forecast error

  🟢 [LOW] R707 (sensitivity=0.380)
    Evidence: Maximum dual change is 95.1, mean dual change is 95.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R707 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R166 (sensitivity=0.377)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R166 moderately to leave buffer against forecast error

  🟢 [LOW] R168 (sensitivity=0.368)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R168 moderately to leave buffer against forecast error

  🟢 [LOW] R107 (sensitivity=0.367)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R107 moderately to leave buffer against forecast error

  🟢 [LOW] R480 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R480 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R109 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R109 moderately to leave buffer against forecast error

  🟢 [LOW] R163 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R163 moderately to leave buffer against forecast error

  🟢 [LOW] R528 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R528 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R450 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R450 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R258 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R258 to prevent forecast error from causing the constraint to be overlooked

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

  🟢 [LOW] R407 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R407 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R477 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R477 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R440 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R440 moderately to leave buffer against forecast error

  🟢 [LOW] R248 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R248 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R257 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R257 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R387 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R387 moderately to leave buffer against forecast error

  🟢 [LOW] R135 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R135 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R247 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R247 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R389 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R389 moderately to leave buffer against forecast error

  🟢 [LOW] R141 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R141 to prevent forecast error from causing the constraint to be overlooked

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

  🟢 [LOW] R622 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R622 moderately to leave buffer against forecast error

  🟢 [LOW] R531 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R531 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R259 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R259 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R167 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R167 moderately to leave buffer against forecast error

  🟢 [LOW] R551 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R551 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R642 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R642 moderately to leave buffer against forecast error

  🟢 [LOW] R10 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R10 moderately to leave buffer against forecast error

  🟢 [LOW] R182 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R182 moderately to leave buffer against forecast error

  🟢 [LOW] R186 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R186 moderately to leave buffer against forecast error

  🟢 [LOW] R20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R20 moderately to leave buffer against forecast error

  🟢 [LOW] R24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R24 moderately to leave buffer against forecast error

  🟢 [LOW] R27 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R27 moderately to leave buffer against forecast error

  🟢 [LOW] R3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R3 moderately to leave buffer against forecast error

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

  🟢 [LOW] R391 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R391 moderately to leave buffer against forecast error

  🟢 [LOW] R421 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R421 moderately to leave buffer against forecast error

  🟢 [LOW] R461 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R461 moderately to leave buffer against forecast error

  🟢 [LOW] R471 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R471 moderately to leave buffer against forecast error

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

  🟢 [LOW] R535 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R535 moderately to leave buffer against forecast error

  🟢 [LOW] R545 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R545 moderately to leave buffer against forecast error

  🟢 [LOW] R555 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R555 moderately to leave buffer against forecast error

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

  🟢 [LOW] R661 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R661 moderately to leave buffer against forecast error

  🟢 [LOW] R76 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R76 moderately to leave buffer against forecast error

  🟢 [LOW] R79 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R79 moderately to leave buffer against forecast error

  🟢 [LOW] R86 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R86 moderately to leave buffer against forecast error

  🟢 [LOW] R2 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R2 to prevent forecast error from causing the constraint to be overlooked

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

  🟢 [LOW] R87 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R87 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R75 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R75 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R21 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R21 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R11 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R11 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R251 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R251 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R261 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R261 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R49 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R49 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R411 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R411 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R26 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R26 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R78 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R78 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R401 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R401 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R561 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R561 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R231 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R231 to prevent forecast error from causing the constraint to be overlooked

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

  🟢 [LOW] R137 (sensitivity=0.300)

  🟢 [LOW] R157 (sensitivity=0.300)

  🟢 [LOW] R169 (sensitivity=0.300)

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
Detailed Attribution Report for Period 20250223 (|objective_diff|=6,362.41)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 17,017.68
  Actual scenario: 10,655.27
  Difference: -6,362.41 (-37.4%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R160
      Sensitivity score: 0.384 | Priority: LOW
      Dual change: max=6.03, mean=6.03
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [2] R158
      Sensitivity score: 0.382 | Priority: LOW
      Dual change: max=5.56, mean=5.56
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [3] R139
      Sensitivity score: 0.363 | Priority: LOW
      Dual change: max=0.81, mean=0.81
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [4] R103
      Sensitivity score: 0.363 | Priority: LOW
      Dual change: max=0.81, mean=0.81
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [5] R230
      Sensitivity score: 0.363 | Priority: LOW
      Dual change: max=0.81, mean=0.81
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 3.75
    Dominant constraint: R160 (contribution 0.0%)

  P_c:
    Maximum change: 50.00, mean change: 6.10
    Dominant constraint: R160 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 4.11
    Dominant constraint: R705 (contribution 5.7%)

  u:
    Maximum change: 1.00, mean change: 0.17
    Dominant constraint: R160 (contribution 0.0%)

  E:
    Maximum change: 44.84, mean change: 5.52
    Dominant constraint: R705 (contribution 5.7%)

[Improvement Suggestions]
  Showing top 121 of 121 suggestions

  🟢 [LOW] R160 (sensitivity=0.384)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R160 moderately to leave buffer against forecast error

  🟢 [LOW] R158 (sensitivity=0.382)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R158 moderately to leave buffer against forecast error

  🟢 [LOW] R139 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R139 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R103 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R103 moderately to leave buffer against forecast error

  🟢 [LOW] R230 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R230 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R151 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R151 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R460 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R460 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R468 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R468 moderately to leave buffer against forecast error

  🟢 [LOW] R458 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R458 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R430 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R430 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R408 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R408 moderately to leave buffer against forecast error

  🟢 [LOW] R163 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R163 moderately to leave buffer against forecast error

  🟢 [LOW] R528 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R528 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R378 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R378 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R527 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R527 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R137 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R137 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R129 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R129 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R529 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R529 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R467 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R467 moderately to leave buffer against forecast error

  🟢 [LOW] R478 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R478 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R469 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R469 moderately to leave buffer against forecast error

  🟢 [LOW] R407 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R407 moderately to leave buffer against forecast error

  🟢 [LOW] R397 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R397 moderately to leave buffer against forecast error

  🟢 [LOW] R228 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R228 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R428 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R428 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R377 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R377 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R357 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R357 moderately to leave buffer against forecast error

  🟢 [LOW] R399 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R399 moderately to leave buffer against forecast error

  🟢 [LOW] R229 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R229 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R135 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R135 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R227 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R227 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R109 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R109 moderately to leave buffer against forecast error

  🟢 [LOW] R389 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R389 moderately to leave buffer against forecast error

  🟢 [LOW] R479 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R479 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R409 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R409 moderately to leave buffer against forecast error

  🟢 [LOW] R252 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R252 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R449 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R449 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R257 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R257 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R360 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R360 moderately to leave buffer against forecast error

  🟢 [LOW] R379 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R379 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R192 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R192 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R272 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R272 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R212 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R212 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R292 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R292 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R542 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R542 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R222 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R222 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R662 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R662 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R532 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R532 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R359 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R359 moderately to leave buffer against forecast error

  🟢 [LOW] R165 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R165 moderately to leave buffer against forecast error

  🟢 [LOW] R531 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R531 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R259 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R259 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R541 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R541 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R16 moderately to leave buffer against forecast error

  🟢 [LOW] R18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R18 moderately to leave buffer against forecast error

  🟢 [LOW] R195 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R195 moderately to leave buffer against forecast error

  🟢 [LOW] R215 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R215 moderately to leave buffer against forecast error

  🟢 [LOW] R225 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R225 moderately to leave buffer against forecast error

  🟢 [LOW] R235 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R235 moderately to leave buffer against forecast error

  🟢 [LOW] R255 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R255 moderately to leave buffer against forecast error

  🟢 [LOW] R275 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R275 moderately to leave buffer against forecast error

  🟢 [LOW] R285 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R285 moderately to leave buffer against forecast error

  🟢 [LOW] R295 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R295 moderately to leave buffer against forecast error

  🟢 [LOW] R401 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R401 moderately to leave buffer against forecast error

  🟢 [LOW] R441 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R441 moderately to leave buffer against forecast error

  🟢 [LOW] R47 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R47 moderately to leave buffer against forecast error

  🟢 [LOW] R471 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R471 moderately to leave buffer against forecast error

  🟢 [LOW] R49 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R49 moderately to leave buffer against forecast error

  🟢 [LOW] R495 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R495 moderately to leave buffer against forecast error

  🟢 [LOW] R505 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R505 moderately to leave buffer against forecast error

  🟢 [LOW] R515 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R515 moderately to leave buffer against forecast error

  🟢 [LOW] R535 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R535 moderately to leave buffer against forecast error

  🟢 [LOW] R545 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R545 moderately to leave buffer against forecast error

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

  🟢 [LOW] R60 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R60 moderately to leave buffer against forecast error

  🟢 [LOW] R665 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R665 moderately to leave buffer against forecast error

  🟢 [LOW] R7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R7 moderately to leave buffer against forecast error

  🟢 [LOW] R72 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R72 moderately to leave buffer against forecast error

  🟢 [LOW] R79 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R79 moderately to leave buffer against forecast error

  🟢 [LOW] R92 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R92 moderately to leave buffer against forecast error

  🟢 [LOW] R17 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R17 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R19 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R19 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R231 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R231 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R282 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R282 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R48 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R48 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R492 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R492 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R54 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R54 to prevent forecast error from causing the constraint to be overlooked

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

  🟢 [LOW] R61 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R61 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R74 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R74 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R93 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R93 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R73 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R73 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R261 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R261 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R371 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R371 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R551 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R551 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R671 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R671 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R251 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R251 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R641 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R641 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R621 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R621 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R561 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R561 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R705 (sensitivity=0.328)
    Evidence: Maximum dual change is 82.1, mean dual change is 82.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R705 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R107 (sensitivity=0.300)

  🟢 [LOW] R131 (sensitivity=0.300)

  🟢 [LOW] R167 (sensitivity=0.300)

  🟢 [LOW] R191 (sensitivity=0.300)

  🟢 [LOW] R361 (sensitivity=0.300)

  🟢 [LOW] R391 (sensitivity=0.300)

  🟢 [LOW] R411 (sensitivity=0.300)

  🟢 [LOW] R508 (sensitivity=0.300)

  🟢 [LOW] R573 (sensitivity=0.300)

  🟢 [LOW] R574 (sensitivity=0.300)

  🟢 [LOW] R575 (sensitivity=0.300)

  🟢 [LOW] R576 (sensitivity=0.300)

  🟢 [LOW] R76 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-40.21) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250222 (|objective_diff|=4,991.56)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 17,289.56
  Actual scenario: 12,297.99
  Difference: -4,991.56 (-28.9%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R161
      Sensitivity score: 0.373 | Priority: LOW
      Dual change: max=3.18, mean=3.18
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [2] R141
      Sensitivity score: 0.366 | Priority: LOW
      Dual change: max=1.53, mean=1.53
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [3] R417
      Sensitivity score: 0.365 | Priority: LOW
      Dual change: max=1.30, mean=1.30
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [4] R420
      Sensitivity score: 0.363 | Priority: LOW
      Dual change: max=0.67, mean=0.67
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [5] R137
      Sensitivity score: 0.363 | Priority: LOW
      Dual change: max=0.65, mean=0.65
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 2.95
    Dominant constraint: R700 (contribution 4.1%)

  P_c:
    Maximum change: 33.33, mean change: 4.10
    Dominant constraint: R161 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 1.78
    Dominant constraint: R161 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.15
    Dominant constraint: R161 (contribution 0.0%)

  E:
    Maximum change: 24.10, mean change: 3.58
    Dominant constraint: R700 (contribution 4.1%)

[Improvement Suggestions]
  Showing top 76 of 76 suggestions

  🟢 [LOW] R161 (sensitivity=0.373)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R161 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R141 (sensitivity=0.366)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R141 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R417 (sensitivity=0.365)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R417 moderately to leave buffer against forecast error

  🟢 [LOW] R420 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R420 moderately to leave buffer against forecast error

  🟢 [LOW] R137 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R137 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R360 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R360 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R159 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R159 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R149 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R149 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R398 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R398 moderately to leave buffer against forecast error

  🟢 [LOW] R410 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R410 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R518 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R518 moderately to leave buffer against forecast error

  🟢 [LOW] R509 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R509 moderately to leave buffer against forecast error

  🟢 [LOW] R519 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R519 moderately to leave buffer against forecast error

  🟢 [LOW] R508 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R508 moderately to leave buffer against forecast error

  🟢 [LOW] R507 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R507 moderately to leave buffer against forecast error

  🟢 [LOW] R517 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R517 moderately to leave buffer against forecast error

  🟢 [LOW] R419 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R419 moderately to leave buffer against forecast error

  🟢 [LOW] R459 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R459 moderately to leave buffer against forecast error

  🟢 [LOW] R202 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R202 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R397 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R397 moderately to leave buffer against forecast error

  🟢 [LOW] R457 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R457 moderately to leave buffer against forecast error

  🟢 [LOW] R408 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R408 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R399 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R399 moderately to leave buffer against forecast error

  🟢 [LOW] R467 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R467 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R357 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R357 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R448 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R448 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R469 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R469 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R302 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R302 moderately to leave buffer against forecast error

  🟢 [LOW] R180 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R180 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R118 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R118 moderately to leave buffer against forecast error

  🟢 [LOW] R14 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R14 moderately to leave buffer against forecast error

  🟢 [LOW] R215 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R215 moderately to leave buffer against forecast error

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

  🟢 [LOW] R47 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R47 moderately to leave buffer against forecast error

  🟢 [LOW] R521 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R521 moderately to leave buffer against forecast error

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

  🟢 [LOW] R6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R6 moderately to leave buffer against forecast error

  🟢 [LOW] R74 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R74 moderately to leave buffer against forecast error

  🟢 [LOW] R79 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R79 moderately to leave buffer against forecast error

  🟢 [LOW] R82 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R82 moderately to leave buffer against forecast error

  🟢 [LOW] R212 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R212 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R5 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R5 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R59 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R59 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R612 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R612 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R7 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R7 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R75 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R75 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R83 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R83 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R15 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R15 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R573 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R573 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R574 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R574 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R575 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R575 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R576 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R576 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R76 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R76 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R481 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R481 to prevent forecast error from causing the constraint to be overlooked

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

  🟢 [LOW] R181 (sensitivity=0.300)

  🟢 [LOW] R185 (sensitivity=0.300)

  🟢 [LOW] R401 (sensitivity=0.300)

  🟢 [LOW] R461 (sensitivity=0.300)

  🟢 [LOW] R498 (sensitivity=0.300)

  🟢 [LOW] R511 (sensitivity=0.300)

  🟢 [LOW] R528 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-27.77) and is the main trigger of constraint sensitivity

[Top 150 Constraint Attribution Report Across Remaining Periods]
  Aggregated from 22 remaining periods; showing top 150 of 720 constraints by average sensitivity.

  [1] R24
    Average sensitivity: 0.281 | Max sensitivity: 0.422 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.707, dual_mean=0.707, binding=0.773, slack_max_ratio=4438441.518, slack_mean_ratio=4438441.518
    Priority counts: HIGH=0, MEDIUM=1, LOW=21
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [2] R78
    Average sensitivity: 0.240 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.591, slack_max_ratio=12076406.647, slack_mean_ratio=12076406.647
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [3] R25
    Average sensitivity: 0.229 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.636, slack_max_ratio=22727272.909, slack_mean_ratio=22727272.909
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [4] R583
    Average sensitivity: 0.226 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=12076406.884, slack_mean_ratio=12076406.884
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [5] R584
    Average sensitivity: 0.226 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=12076406.884, slack_mean_ratio=12076406.884
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [6] R585
    Average sensitivity: 0.226 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=12076406.884, slack_mean_ratio=12076406.884
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [7] R586
    Average sensitivity: 0.226 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=12076406.884, slack_mean_ratio=12076406.884
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [8] R421
    Average sensitivity: 0.223 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.455, slack_max_ratio=1929326.757, slack_mean_ratio=1929326.757
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [9] R561
    Average sensitivity: 0.210 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=0.591, slack_mean_ratio=0.591
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [10] R708
    Average sensitivity: 0.207 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=54.576, dual_mean=54.576, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [11] R74
    Average sensitivity: 0.206 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.545, slack_max_ratio=11296427.476, slack_mean_ratio=11296427.476
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [12] R707
    Average sensitivity: 0.206 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=53.414, dual_mean=53.414, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [13] R141
    Average sensitivity: 0.204 | Max sensitivity: 0.374 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=1.471, dual_mean=1.471, binding=0.455, slack_max_ratio=15879895.319, slack_mean_ratio=15879895.319
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [14] R451
    Average sensitivity: 0.201 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=2729668.906, slack_mean_ratio=2729668.906
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [15] R47
    Average sensitivity: 0.197 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.455, slack_max_ratio=17578716.864, slack_mean_ratio=17578716.864
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [16] R573
    Average sensitivity: 0.194 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=6790894.298, slack_mean_ratio=6790894.298
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [17] R574
    Average sensitivity: 0.194 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=6790894.298, slack_mean_ratio=6790894.298
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [18] R575
    Average sensitivity: 0.194 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=6790894.298, slack_mean_ratio=6790894.298
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [19] R576
    Average sensitivity: 0.194 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=6790894.298, slack_mean_ratio=6790894.298
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [20] R706
    Average sensitivity: 0.193 | Max sensitivity: 0.384 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=48.162, dual_mean=48.162, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [21] R361
    Average sensitivity: 0.189 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.136, slack_max_ratio=24.494, slack_mean_ratio=24.494
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [22] R419
    Average sensitivity: 0.188 | Max sensitivity: 0.364 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.059, dual_mean=0.059, binding=0.500, slack_max_ratio=2840909.480, slack_mean_ratio=2840909.480
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [23] R129
    Average sensitivity: 0.187 | Max sensitivity: 0.366 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.489, dual_mean=0.489, binding=0.364, slack_max_ratio=2869285.316, slack_mean_ratio=2869285.316
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [24] R565
    Average sensitivity: 0.186 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=5289302.549, slack_mean_ratio=5289302.549
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [25] R147
    Average sensitivity: 0.185 | Max sensitivity: 0.401 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=1.349, dual_mean=1.349, binding=0.500, slack_max_ratio=11446585.399, slack_mean_ratio=11446585.399
    Priority counts: HIGH=0, MEDIUM=1, LOW=21
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [26] R705
    Average sensitivity: 0.184 | Max sensitivity: 0.384 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=46.075, dual_mean=46.075, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [27] R430
    Average sensitivity: 0.184 | Max sensitivity: 0.373 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.614, dual_mean=0.614, binding=0.500, slack_max_ratio=1136364.097, slack_mean_ratio=1136364.097
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [28] R461
    Average sensitivity: 0.182 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=2272728.002, slack_mean_ratio=2272728.002
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [29] R449
    Average sensitivity: 0.178 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.070, dual_mean=0.070, binding=0.455, slack_max_ratio=4746826.846, slack_mean_ratio=4746826.846
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [30] R151
    Average sensitivity: 0.174 | Max sensitivity: 0.365 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.380, dual_mean=0.380, binding=0.455, slack_max_ratio=9090909.393, slack_mean_ratio=9090909.393
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [31] R417
    Average sensitivity: 0.172 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.176, dual_mean=0.176, binding=0.455, slack_max_ratio=2272727.662, slack_mean_ratio=2272727.662
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [32] R501
    Average sensitivity: 0.172 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=3604644.184, slack_mean_ratio=3604644.184
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [33] R391
    Average sensitivity: 0.172 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=3820962.342, slack_mean_ratio=3820962.342
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [34] R26
    Average sensitivity: 0.170 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.455, slack_max_ratio=5918692.407, slack_mean_ratio=5918692.407
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [35] R75
    Average sensitivity: 0.170 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.455, slack_max_ratio=0.476, slack_mean_ratio=0.476
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [36] R641
    Average sensitivity: 0.169 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=1460.299, slack_mean_ratio=1460.299
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [37] R541
    Average sensitivity: 0.169 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=356467.137, slack_mean_ratio=356467.137
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [38] R471
    Average sensitivity: 0.169 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=1212121.734, slack_mean_ratio=1212121.734
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [39] R704
    Average sensitivity: 0.168 | Max sensitivity: 0.384 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=42.065, dual_mean=42.065, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [40] R153
    Average sensitivity: 0.168 | Max sensitivity: 0.365 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.198, dual_mean=0.198, binding=0.318, slack_max_ratio=6984082.009, slack_mean_ratio=6984082.009
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [41] R694
    Average sensitivity: 0.168 | Max sensitivity: 0.308 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=41.913, dual_mean=41.913, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [42] R143
    Average sensitivity: 0.167 | Max sensitivity: 0.374 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.883, dual_mean=0.883, binding=0.455, slack_max_ratio=16713199.504, slack_mean_ratio=16713199.504
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [43] R431
    Average sensitivity: 0.166 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=1136364.073, slack_mean_ratio=1136364.073
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [44] R427
    Average sensitivity: 0.163 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.052, dual_mean=0.052, binding=0.409, slack_max_ratio=1136364.052, slack_mean_ratio=1136364.052
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [45] R709
    Average sensitivity: 0.163 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=41.588, dual_mean=41.588, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [46] R693
    Average sensitivity: 0.162 | Max sensitivity: 0.308 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=40.436, dual_mean=40.436, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [47] R467
    Average sensitivity: 0.162 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.058, dual_mean=0.058, binding=0.409, slack_max_ratio=4403995.205, slack_mean_ratio=4403995.205
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [48] R45
    Average sensitivity: 0.161 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=12187702.856, slack_mean_ratio=12187702.856
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [49] R447
    Average sensitivity: 0.161 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.066, dual_mean=0.066, binding=0.409, slack_max_ratio=4734848.758, slack_mean_ratio=4734848.758
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [50] R531
    Average sensitivity: 0.161 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.008, dual_mean=0.008, binding=0.273, slack_max_ratio=256928.564, slack_mean_ratio=256928.564
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [51] R695
    Average sensitivity: 0.161 | Max sensitivity: 0.286 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=40.191, dual_mean=40.191, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [52] R429
    Average sensitivity: 0.160 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.034, dual_mean=0.034, binding=0.409, slack_max_ratio=1136364.043, slack_mean_ratio=1136364.043
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [53] R399
    Average sensitivity: 0.159 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.025, dual_mean=0.025, binding=0.318, slack_max_ratio=3074529.586, slack_mean_ratio=3074529.586
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [54] R441
    Average sensitivity: 0.159 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=1460.331, slack_mean_ratio=1460.331
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [55] R133
    Average sensitivity: 0.159 | Max sensitivity: 0.364 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.152, dual_mean=0.152, binding=0.364, slack_max_ratio=4877252.269, slack_mean_ratio=4877252.269
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [56] R397
    Average sensitivity: 0.159 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.028, dual_mean=0.028, binding=0.273, slack_max_ratio=1704545.857, slack_mean_ratio=1704545.857
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [57] R358
    Average sensitivity: 0.158 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.051, dual_mean=0.051, binding=0.364, slack_max_ratio=9090909.718, slack_mean_ratio=9090909.718
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [58] R357
    Average sensitivity: 0.158 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.021, dual_mean=0.021, binding=0.364, slack_max_ratio=9090909.372, slack_mean_ratio=9090909.372
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [59] R515
    Average sensitivity: 0.158 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=15909091.088, slack_mean_ratio=15909091.088
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [60] R1
    Average sensitivity: 0.158 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=2272727.682, slack_mean_ratio=2272727.682
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [61] R465
    Average sensitivity: 0.158 | Max sensitivity: 0.368 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.086, dual_mean=0.086, binding=0.364, slack_max_ratio=15762272.910, slack_mean_ratio=15762272.910
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [62] R418
    Average sensitivity: 0.157 | Max sensitivity: 0.362 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.130, dual_mean=0.130, binding=0.409, slack_max_ratio=1136364.032, slack_mean_ratio=1136364.032
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [63] R148
    Average sensitivity: 0.156 | Max sensitivity: 0.376 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=2.132, dual_mean=2.132, binding=0.409, slack_max_ratio=20024090.909, slack_mean_ratio=20024090.909
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [64] R696
    Average sensitivity: 0.156 | Max sensitivity: 0.286 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=38.948, dual_mean=38.948, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [65] R157
    Average sensitivity: 0.156 | Max sensitivity: 0.367 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.314, dual_mean=0.314, binding=0.318, slack_max_ratio=4628404.823, slack_mean_ratio=4628404.823
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [66] R469
    Average sensitivity: 0.154 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.048, dual_mean=0.048, binding=0.409, slack_max_ratio=4666374.315, slack_mean_ratio=4666374.315
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [67] R563
    Average sensitivity: 0.153 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=743848.004, slack_mean_ratio=743848.004
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [68] R564
    Average sensitivity: 0.153 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=743848.004, slack_mean_ratio=743848.004
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [69] R566
    Average sensitivity: 0.153 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=743848.004, slack_mean_ratio=743848.004
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [70] R428
    Average sensitivity: 0.153 | Max sensitivity: 0.365 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.272, dual_mean=0.272, binding=0.409, slack_max_ratio=0.425, slack_mean_ratio=0.425
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [71] R692
    Average sensitivity: 0.151 | Max sensitivity: 0.308 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=37.676, dual_mean=37.676, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [72] R359
    Average sensitivity: 0.150 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.012, dual_mean=0.012, binding=0.318, slack_max_ratio=9090909.355, slack_mean_ratio=9090909.355
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [73] R481
    Average sensitivity: 0.149 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=1356445.551, slack_mean_ratio=1356445.551
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [74] R378
    Average sensitivity: 0.148 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.072, dual_mean=0.072, binding=0.409, slack_max_ratio=2272727.591, slack_mean_ratio=2272727.591
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [75] R135
    Average sensitivity: 0.147 | Max sensitivity: 0.369 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.168, dual_mean=0.168, binding=0.182, slack_max_ratio=2272733.453, slack_mean_ratio=2272733.453
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [76] R377
    Average sensitivity: 0.147 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.022, dual_mean=0.022, binding=0.409, slack_max_ratio=2272727.591, slack_mean_ratio=2272727.591
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [77] R79
    Average sensitivity: 0.147 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=15907631.148, slack_mean_ratio=15907631.148
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [78] R445
    Average sensitivity: 0.147 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=20454545.455, slack_mean_ratio=20454545.455
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [79] R455
    Average sensitivity: 0.147 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=20024090.909, slack_mean_ratio=20024090.909
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [80] R505
    Average sensitivity: 0.147 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.409, slack_max_ratio=19150681.818, slack_mean_ratio=19150681.818
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [81] R41
    Average sensitivity: 0.147 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.182, slack_max_ratio=1931390.832, slack_mean_ratio=1931390.832
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [82] R703
    Average sensitivity: 0.146 | Max sensitivity: 0.351 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=36.543, dual_mean=36.543, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [83] R401
    Average sensitivity: 0.146 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.182, slack_max_ratio=568182.295, slack_mean_ratio=568182.295
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [84] R551
    Average sensitivity: 0.146 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.004, dual_mean=0.004, binding=0.182, slack_max_ratio=0.449, slack_mean_ratio=0.449
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [85] R80
    Average sensitivity: 0.145 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=9090909.366, slack_mean_ratio=9090909.366
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [86] R150
    Average sensitivity: 0.143 | Max sensitivity: 0.383 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=1.908, dual_mean=1.908, binding=0.318, slack_max_ratio=15762272.845, slack_mean_ratio=15762272.845
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [87] R351
    Average sensitivity: 0.143 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=2182214.853, slack_mean_ratio=2182214.853
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [88] R142
    Average sensitivity: 0.142 | Max sensitivity: 0.382 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=2.674, dual_mean=2.674, binding=0.364, slack_max_ratio=18181818.182, slack_mean_ratio=18181818.182
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [89] R146
    Average sensitivity: 0.140 | Max sensitivity: 0.378 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=2.225, dual_mean=2.225, binding=0.364, slack_max_ratio=18181818.182, slack_mean_ratio=18181818.182
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [90] R400
    Average sensitivity: 0.139 | Max sensitivity: 0.365 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.279, dual_mean=0.279, binding=0.318, slack_max_ratio=3876332.485, slack_mean_ratio=3876332.485
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [91] R702
    Average sensitivity: 0.138 | Max sensitivity: 0.351 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=34.612, dual_mean=34.612, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [92] R710
    Average sensitivity: 0.138 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=35.374, dual_mean=35.374, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [93] R163
    Average sensitivity: 0.137 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.263, dual_mean=0.263, binding=0.227, slack_max_ratio=6013618.368, slack_mean_ratio=6013618.368
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [94] R94
    Average sensitivity: 0.137 | Max sensitivity: 0.388 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=1.623, dual_mean=1.623, binding=0.364, slack_max_ratio=4545454.818, slack_mean_ratio=4545454.818
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [95] R697
    Average sensitivity: 0.136 | Max sensitivity: 0.265 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=34.049, dual_mean=34.049, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [96] R379
    Average sensitivity: 0.136 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.012, dual_mean=0.012, binding=0.364, slack_max_ratio=2272727.561, slack_mean_ratio=2272727.561
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [97] R22
    Average sensitivity: 0.135 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.838, dual_mean=0.838, binding=0.364, slack_max_ratio=10278867.282, slack_mean_ratio=10278867.282
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [98] R711
    Average sensitivity: 0.135 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=35.165, dual_mean=35.165, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [99] R680
    Average sensitivity: 0.134 | Max sensitivity: 0.213 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=33.541, dual_mean=33.541, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [100] R690
    Average sensitivity: 0.134 | Max sensitivity: 0.238 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=33.441, dual_mean=33.441, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [101] R691
    Average sensitivity: 0.134 | Max sensitivity: 0.238 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=33.394, dual_mean=33.394, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [102] R679
    Average sensitivity: 0.133 | Max sensitivity: 0.212 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=33.249, dual_mean=33.249, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [103] R420
    Average sensitivity: 0.132 | Max sensitivity: 0.364 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.250, dual_mean=0.250, binding=0.364, slack_max_ratio=1136363.955, slack_mean_ratio=1136363.955
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [104] R158
    Average sensitivity: 0.132 | Max sensitivity: 0.381 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=4.277, dual_mean=4.277, binding=0.318, slack_max_ratio=14605227.273, slack_mean_ratio=14605227.273
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [105] R76
    Average sensitivity: 0.131 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=4518166.841, slack_mean_ratio=4518166.841
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [106] R95
    Average sensitivity: 0.131 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=13634903.875, slack_mean_ratio=13634903.875
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [107] R425
    Average sensitivity: 0.131 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=18181818.182, slack_mean_ratio=18181818.182
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [108] R525
    Average sensitivity: 0.131 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=18181818.182, slack_mean_ratio=18181818.182
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [109] R545
    Average sensitivity: 0.131 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=18181818.182, slack_mean_ratio=18181818.182
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [110] R21
    Average sensitivity: 0.131 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=10606060.742, slack_mean_ratio=10606060.742
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [111] R23
    Average sensitivity: 0.131 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.364, slack_max_ratio=4545454.818, slack_mean_ratio=4545454.818
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [112] R677
    Average sensitivity: 0.131 | Max sensitivity: 0.212 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=32.643, dual_mean=32.643, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [113] R681
    Average sensitivity: 0.130 | Max sensitivity: 0.220 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=32.577, dual_mean=32.577, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [114] R381
    Average sensitivity: 0.130 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=1136364.007, slack_mean_ratio=1136364.007
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [115] R676
    Average sensitivity: 0.130 | Max sensitivity: 0.212 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=32.482, dual_mean=32.482, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [116] R678
    Average sensitivity: 0.130 | Max sensitivity: 0.212 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=32.394, dual_mean=32.394, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [117] R675
    Average sensitivity: 0.129 | Max sensitivity: 0.212 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=32.258, dual_mean=32.258, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [118] R33
    Average sensitivity: 0.129 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=0.384, slack_mean_ratio=0.384
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [119] R409
    Average sensitivity: 0.129 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.048, dual_mean=0.048, binding=0.318, slack_max_ratio=4166666.896, slack_mean_ratio=4166666.896
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [120] R672
    Average sensitivity: 0.129 | Max sensitivity: 0.212 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=32.193, dual_mean=32.193, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [121] R673
    Average sensitivity: 0.129 | Max sensitivity: 0.212 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=32.193, dual_mean=32.193, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [122] R435
    Average sensitivity: 0.128 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=15909092.252, slack_mean_ratio=15909092.252
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [123] R611
    Average sensitivity: 0.128 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=2919.977, slack_mean_ratio=2919.977
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [124] R674
    Average sensitivity: 0.128 | Max sensitivity: 0.212 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=32.023, dual_mean=32.023, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [125] R398
    Average sensitivity: 0.128 | Max sensitivity: 0.362 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.090, dual_mean=0.090, binding=0.227, slack_max_ratio=1369984.191, slack_mean_ratio=1369984.191
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [126] R698
    Average sensitivity: 0.128 | Max sensitivity: 0.251 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=31.895, dual_mean=31.895, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [127] R521
    Average sensitivity: 0.127 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.227, slack_max_ratio=0.377, slack_mean_ratio=0.377
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [128] R155
    Average sensitivity: 0.126 | Max sensitivity: 0.367 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.239, dual_mean=0.239, binding=0.273, slack_max_ratio=3816537.142, slack_mean_ratio=3816537.142
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [129] R341
    Average sensitivity: 0.125 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=8759.318, slack_mean_ratio=8759.318
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [130] R271
    Average sensitivity: 0.125 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.273, slack_max_ratio=978650.224, slack_mean_ratio=978650.224
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [131] R682
    Average sensitivity: 0.124 | Max sensitivity: 0.212 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=31.013, dual_mean=31.013, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [132] R325
    Average sensitivity: 0.124 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=4233159.912, slack_mean_ratio=4233159.912
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [133] R144
    Average sensitivity: 0.123 | Max sensitivity: 0.371 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=2.237, dual_mean=2.237, binding=0.318, slack_max_ratio=15909090.909, slack_mean_ratio=15909090.909
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [134] R138
    Average sensitivity: 0.123 | Max sensitivity: 0.379 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=2.231, dual_mean=2.231, binding=0.318, slack_max_ratio=15909090.909, slack_mean_ratio=15909090.909
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [135] R313
    Average sensitivity: 0.123 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=741321.304, slack_mean_ratio=741321.304
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [136] R314
    Average sensitivity: 0.123 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=741321.304, slack_mean_ratio=741321.304
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [137] R315
    Average sensitivity: 0.123 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=741321.304, slack_mean_ratio=741321.304
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [138] R316
    Average sensitivity: 0.123 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=741321.304, slack_mean_ratio=741321.304
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [139] R161
    Average sensitivity: 0.123 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.149, dual_mean=0.149, binding=0.227, slack_max_ratio=10739844.449, slack_mean_ratio=10739844.449
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [140] R0
    Average sensitivity: 0.123 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.318, slack_max_ratio=11960937.969, slack_mean_ratio=11960937.969
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [141] R131
    Average sensitivity: 0.123 | Max sensitivity: 0.363 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.096, dual_mean=0.096, binding=0.227, slack_max_ratio=75653.325, slack_mean_ratio=75653.325
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [142] R699
    Average sensitivity: 0.123 | Max sensitivity: 0.261 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=30.778, dual_mean=30.778, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [143] R9
    Average sensitivity: 0.123 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=4371469.620, slack_mean_ratio=4371469.620
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [144] R684
    Average sensitivity: 0.123 | Max sensitivity: 0.212 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=30.632, dual_mean=30.632, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [145] R55
    Average sensitivity: 0.122 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.182, slack_max_ratio=2272727.614, slack_mean_ratio=2272727.614
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [146] R371
    Average sensitivity: 0.122 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.227, slack_max_ratio=3150098.735, slack_mean_ratio=3150098.735
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [147] R683
    Average sensitivity: 0.122 | Max sensitivity: 0.212 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=30.428, dual_mean=30.428, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [148] R348
    Average sensitivity: 0.121 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.031, dual_mean=0.031, binding=0.273, slack_max_ratio=3314974.453, slack_mean_ratio=3314974.453
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [149] R509
    Average sensitivity: 0.121 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=0.040, dual_mean=0.040, binding=0.318, slack_max_ratio=1491370.770, slack_mean_ratio=1491370.770
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

  [150] R701
    Average sensitivity: 0.121 | Max sensitivity: 0.265 | Dominant priority: HIGH
    Covered periods: 22 | Average |objective_diff|: 2,841.65
    Average changes: dual_max=30.173, dual_mean=30.173, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250205', '20250225', '20250201', '20250226', '20250219']

============================================================
